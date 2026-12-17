#!/usr/bin/env python3
"""Build the public OpenAPI file of the docs site from the backend's full spec (#1433).

The backend spec maps every endpoint, platform administration included, so it is not
served on LIVE. Customers read this filtered copy instead:

  kept     operations under /v1/{tenant-id}/ that a USER or CHATBOT may call
           (an API key works as a USER of its workspace)
  dropped  ADMIN-only operations, unauthenticated ones (webhooks, tracking pixel,
           public forms and event pages) and everything outside a workspace

Usage, from the backend worktree:
  mvn -o -pl web-api -am package -DskipTests \
      -Dquarkus.smallrye-openapi.store-schema-directory=/tmp/gb-openapi
  python3 scripts/export_public_openapi.py /tmp/gb-openapi/openapi.json docs/api/openapi.json \
      --version 2026.12.17

It fails, and writes nothing, if an administration or internal path survives the filter,
if an operation has no operationId, if two operations share one, if a response has no
description, or if two schema names differ only by case.
"""
import argparse
import json
import re
import sys

HTTP_METHODS = ("get", "put", "post", "delete", "patch", "options", "head", "trace")
WORKSPACE_PREFIX = "/v1/{tenant-id}/"
CALLER_ROLES = {"USER", "CHATBOT"}
FORBIDDEN_FRAGMENTS = ("/admin", "/iam/", "/d-a/", "/www/")
PRODUCTION_SERVER = {"url": "https://api.goodbards.ai", "description": "Production"}
DESCRIPTION = """The GoodBards API: the endpoints your workspace's API key can call.

**Authentication.** Send your API key in the `Authorization` header:
`Authorization: Bearer <your API key>`. An administrator creates keys in
**Tenant Settings → Security → API Keys**.

**Workspace.** Every path starts with `/v1/{tenant-id}/`: replace `{tenant-id}` with
your company ID.

Guide, client generation and examples: [Use the API](https://docs.goodbards.ai/pages/guides/use-the-api.html).
"""


TICKET_IN_PARENTHESES = re.compile(r"\s*\(#\d{3,5}(?:\s*[,/]\s*#?\d{3,5})*\)")
TICKET = re.compile(r"(?<![\w/&])#\d{3,5}\b[:,]?\s*")


def without_ticket_numbers(node):
    """Our ticket numbers (#1262) in summaries and descriptions mean nothing to a customer."""
    if isinstance(node, dict):
        return {key: (TICKET.sub("", TICKET_IN_PARENTHESES.sub("", value)).strip()
                      if key in ("summary", "description") and isinstance(value, str)
                      else without_ticket_numbers(value))
                for key, value in node.items()}
    if isinstance(node, list):
        return [without_ticket_numbers(value) for value in node]
    return node


def roles_of(operation):
    return {role for requirement in operation.get("security", []) for roles in requirement.values() for role in roles}


def is_public(path, operation):
    return path.startswith(WORKSPACE_PREFIX) and bool(roles_of(operation) & CALLER_ROLES)


def collect_refs(node, found):
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str) and ref.startswith("#/components/"):
            found.add(ref)
        for value in node.values():
            collect_refs(value, found)
    elif isinstance(node, list):
        for value in node:
            collect_refs(value, found)


def resolve(spec, ref):
    node = spec
    for part in ref[2:].split("/"):
        node = node[part.replace("~1", "/").replace("~0", "~")]
    return node


def prune_components(spec, kept_paths):
    """Keep only the components the kept paths reach, following $refs transitively."""
    todo = set()
    collect_refs(kept_paths, todo)
    reached = set()
    while todo:
        ref = todo.pop()
        if ref in reached:
            continue
        reached.add(ref)
        collect_refs(resolve(spec, ref), todo)
    components = {}
    for section, entries in spec.get("components", {}).items():
        if section == "securitySchemes":
            components[section] = entries
            continue
        kept = {name: value for name, value in entries.items() if f"#/components/{section}/{name}" in reached}
        if kept:
            components[section] = kept
    return components


def path_parameter_names(node):
    return {p["name"] for p in node.get("parameters", []) if p.get("in") == "path"}


def missing_path_parameters(path, item, operation):
    """The {names} of the path neither the path nor the operation declares. It happens when
    the Java method does not take one as @PathParam because it does not read it
    (TenantScopeFilter checks the workspace from the path); openapi-generator then refuses
    the whole file."""
    return sorted(set(re.findall(r"{([^}]+)}", path)) - path_parameter_names(item) - path_parameter_names(operation))


def build_public_spec(spec, version=None, report=None):
    """report, a list, receives one line per path parameter this had to declare."""
    paths = {}
    for path, item in spec.get("paths", {}).items():
        operations = {}
        for method, operation in item.items():
            if method in HTTP_METHODS and is_public(path, operation):
                operation = dict(operation)
                # Roles mean nothing to a customer: an API key is a USER of its workspace.
                operation["security"] = [{name: [] for name in requirement} for requirement in operation.get("security", [])]
                missing = missing_path_parameters(path, item, operation)
                if missing:
                    operation["parameters"] = operation.get("parameters", []) + [
                        {"name": name, "in": "path", "required": True, "schema": {"type": "string"}} for name in missing]
                    if report is not None:
                        report.extend(f"{method.upper()} {path}: {name}" for name in missing)
                operations[method] = operation
        if operations:
            shared = {key: value for key, value in item.items() if key not in HTTP_METHODS}
            paths[path] = {**shared, **operations}

    used_tags = {tag for item in paths.values() for method, op in item.items() if method in HTTP_METHODS for tag in op.get("tags", [])}
    info = {**spec.get("info", {}), "title": "GoodBards API", "description": DESCRIPTION}
    if version:
        info["version"] = version

    public = {"openapi": spec["openapi"], "info": info, "servers": [PRODUCTION_SERVER]}
    if "tags" in spec:
        public["tags"] = [tag for tag in spec["tags"] if tag["name"] in used_tags]
    public["paths"] = without_ticket_numbers(paths)
    public["components"] = without_ticket_numbers(prune_components(spec, paths))
    for scheme in public["components"].get("securitySchemes", {}).values():
        scheme["description"] = "Your API key: `Authorization: Bearer <your API key>`."
    return public


def check(public):
    """The reasons this file may be published. Returns the problems, empty when it may."""
    problems = []
    seen = {}
    for path, item in public["paths"].items():
        if not path.startswith(WORKSPACE_PREFIX) or any(fragment in path for fragment in FORBIDDEN_FRAGMENTS):
            problems.append(f"not a public path: {path}")
        for method, operation in item.items():
            if method not in HTTP_METHODS:
                continue
            operation_id = operation.get("operationId")
            if not operation_id:
                problems.append(f"no operationId: {method.upper()} {path}")
            elif operation_id in seen:
                problems.append(f"operationId {operation_id} used by {seen[operation_id]} and {method.upper()} {path}")
            else:
                seen[operation_id] = f"{method.upper()} {path}"
            # Required by OpenAPI; openapi-python-client refuses the whole file without it.
            for code, response in operation.get("responses", {}).items():
                if "$ref" not in response and "description" not in response:
                    problems.append(f"response {code} has no description: {method.upper()} {path}")
    # KPIs and Kpis become one file on macOS and Windows: the Java client does not compile.
    by_lower_name = {}
    for name in public.get("components", {}).get("schemas", {}):
        other = by_lower_name.setdefault(name.lower(), name)
        if other != name:
            problems.append(f"schemas {other} and {name} differ only by case: name one with @Schema(name = ...)")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", help="the backend's openapi.json")
    parser.add_argument("target", help="where to write the public openapi.json")
    parser.add_argument("--version", help="the API version shown in the reference, e.g. the release")
    args = parser.parse_args()

    with open(args.source, encoding="utf-8") as handle:
        spec = json.load(handle)
    declared = []
    public = build_public_spec(spec, args.version, declared)
    if declared:
        print(f"declared {len(declared)} path parameter(s) the backend leaves out "
              "(add @PathParam to the Java method to remove the line):", *declared, sep="\n  ")
    problems = check(public)
    if problems:
        print(f"{len(problems)} problem(s), nothing written:", *problems[:50], sep="\n  ", file=sys.stderr)
        return 1

    with open(args.target, "w", encoding="utf-8") as handle:
        json.dump(public, handle, indent=1, ensure_ascii=False)
        handle.write("\n")
    operations = sum(1 for item in public["paths"].values() for method in item if method in HTTP_METHODS)
    print(f"{args.target}: {len(public['paths'])} paths, {operations} operations, "
          f"{len(public['components'].get('schemas', {}))} schemas (from {len(spec['paths'])} paths)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
