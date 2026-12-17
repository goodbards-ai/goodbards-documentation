"""Run: python3 -I -m unittest discover -s scripts   (from the docs repo root)"""
import unittest

from export_public_openapi import build_public_spec, check, without_ticket_numbers


def op(operation_id, *roles, ref=None):
    operation = {"operationId": operation_id, "tags": [operation_id.split("_")[0]], "responses": {}}
    if roles:
        operation["security"] = [{"SecurityScheme": list(roles)}]
    if ref:
        operation["responses"]["200"] = {"description": "OK", "content": {"application/json": {"schema": {"$ref": ref}}}}
    return operation


SPEC = {
    "openapi": "3.1.0",
    "info": {"title": "GoodBards Backend API", "version": "1.0", "description": "internal"},
    "servers": [{"url": "http://localhost:8082"}, {"url": "https://api-qa.goodbards.ai"}],
    "tags": [{"name": "Contacts"}, {"name": "Admin"}, {"name": "Forms"}, {"name": "Chats"}],
    "paths": {
        "/v1/{tenant-id}/cdp/contacts": {
            "parameters": [{"name": "tenant-id", "in": "path"}],
            "get": op("Contacts_list", "USER", ref="#/components/schemas/ContactPage"),
            "delete": op("Contacts_purge", "ADMIN"),
        },
        "/v1/{tenant-id}/chats": {"post": op("Chats_create", "USER", "CHATBOT")},
        "/v1/{tenant-id}/campaigns/{case-id}/tactics": {"get": {
            **op("Tactics_list", "USER"),
            "parameters": [{"name": "tenant-id", "in": "path", "required": True}]}},
        "/v1/{tenant-id}/email/form-templates/{id}/submit": {"post": op("Forms_submit")},
        "/v1/admin/tenants/{tenant-id}": {"delete": op("Admin_delete", "ADMIN", ref="#/components/schemas/Secret")},
        "/v1/iam/users": {"get": op("Admin_users", "USER")},
    },
    "components": {
        "schemas": {
            "ContactPage": {"properties": {"items": {"items": {"$ref": "#/components/schemas/Contact"}}}},
            "Contact": {"type": "object"},
            "Secret": {"type": "object"},
        },
        "securitySchemes": {"SecurityScheme": {"type": "http", "scheme": "bearer"}},
    },
}


class PublicSpecTest(unittest.TestCase):
    def setUp(self):
        self.declared = []
        self.public = build_public_spec(SPEC, "2026.12.17", self.declared)

    def test_keeps_only_workspace_operations_a_user_or_chatbot_may_call(self):
        self.assertEqual(list(self.public["paths"]), [
            "/v1/{tenant-id}/cdp/contacts", "/v1/{tenant-id}/chats", "/v1/{tenant-id}/campaigns/{case-id}/tactics"])
        self.assertEqual(set(self.public["paths"]["/v1/{tenant-id}/cdp/contacts"]), {"parameters", "get"})

    def test_drops_components_only_dropped_operations_used_and_keeps_nested_ones(self):
        self.assertEqual(set(self.public["components"]["schemas"]), {"ContactPage", "Contact"})
        self.assertIn("SecurityScheme", self.public["components"]["securitySchemes"])

    def test_lists_production_only_and_only_the_tags_in_use(self):
        self.assertEqual([s["url"] for s in self.public["servers"]], ["https://api.goodbards.ai"])
        self.assertEqual([t["name"] for t in self.public["tags"]], ["Contacts", "Chats"])
        self.assertEqual(self.public["info"]["version"], "2026.12.17")

    def test_hides_role_names(self):
        operation = self.public["paths"]["/v1/{tenant-id}/chats"]["post"]
        self.assertEqual(operation["security"], [{"SecurityScheme": []}])

    def test_declares_path_parameters_the_backend_leaves_out(self):
        # tenant-id is declared at path level on contacts, on the operation for tactics.
        self.assertNotIn("parameters", self.public["paths"]["/v1/{tenant-id}/cdp/contacts"]["get"])
        tactics = self.public["paths"]["/v1/{tenant-id}/campaigns/{case-id}/tactics"]["get"]["parameters"]
        self.assertEqual([p["name"] for p in tactics], ["tenant-id", "case-id"])
        chats = self.public["paths"]["/v1/{tenant-id}/chats"]["post"]["parameters"]
        self.assertEqual(chats, [{"name": "tenant-id", "in": "path", "required": True, "schema": {"type": "string"}}])
        self.assertEqual(self.declared, [
            "POST /v1/{tenant-id}/chats: tenant-id", "GET /v1/{tenant-id}/campaigns/{case-id}/tactics: case-id"])

    def test_does_not_change_the_source(self):
        self.assertEqual(SPEC["paths"]["/v1/{tenant-id}/chats"]["post"]["security"], [{"SecurityScheme": ["USER", "CHATBOT"]}])
        self.assertNotIn("parameters", SPEC["paths"]["/v1/{tenant-id}/chats"]["post"])
        self.assertEqual(len(SPEC["paths"]["/v1/{tenant-id}/campaigns/{case-id}/tactics"]["get"]["parameters"]), 1)

    def test_removes_ticket_numbers_from_summaries_and_descriptions_only(self):
        node = {"summary": "Get a contact by email (#1262)", "examples": ["#1262"], "properties": {"a": {
            "description": "#1302 The tenant. FR5 #1261, sent emails (#961, #1045). See https://x.y/#1234 and &#8211;"}}}
        self.assertEqual(without_ticket_numbers(node), {
            "summary": "Get a contact by email", "examples": ["#1262"], "properties": {"a": {
                "description": "The tenant. FR5 sent emails. See https://x.y/#1234 and &#8211;"}}})

    def test_passes_its_own_check(self):
        self.assertEqual(check(self.public), [])

    def test_check_refuses_admin_paths_and_missing_or_shared_operation_ids(self):
        bad = {"paths": {
            "/v1/admin/tenants": {"get": {"operationId": "A"}},
            "/v1/{tenant-id}/a": {"get": {"operationId": "A"}, "post": {"responses": {"201": {"content": {}}}}},
        }, "components": {"schemas": {"KPIs": {}, "Kpis": {}}}}
        problems = check(bad)
        self.assertTrue(any("not a public path" in p for p in problems))
        self.assertTrue(any("no operationId" in p for p in problems))
        self.assertTrue(any("operationId A used by" in p for p in problems))
        self.assertTrue(any("response 201 has no description" in p for p in problems))
        self.assertTrue(any("schemas KPIs and Kpis differ only by case" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
