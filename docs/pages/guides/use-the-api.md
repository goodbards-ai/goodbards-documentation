# Use the GoodBards API

Connect your own tools to GoodBards: push contacts from your website or CRM, and
pull campaigns and results into your own reports.

This guide is for the developer who writes the connection. It takes about an
hour for a first call. Every endpoint is listed in the
[API reference](api-reference.md), with the request ready to copy:

[![The API reference open on "Create or update a contact by email": the endpoint list on the left, the description and parameters in the middle, and the curl request with its example answer on the right](../../img/screenshots/api-reference.png){ .no-lightbox }](api-reference.md)

## Before you start

- **An administrator.** Only a company administrator can create keys.
- **Your company ID.** Every call includes it (written `{tenant-id}` below). Ask
  support for it if you do not have it.

## 1. Create an API key

1. Open your account menu (your picture, top right) and choose **Tenant Settings**.

    ![The account menu: Personal Settings, Brand & Context, Tenant Settings, AI Settings, Connections, Tenant Usage and Organization](../../img/screenshots/api-account-menu.png){ width="25%" }

2. Open the **Security** tab.

    ![Tenant Settings with its three tabs, Preferences, Security and Sub Tenants; Security is selected](../../img/screenshots/api-tenant-settings-security.png){ width="30%" }

3. Scroll down to **API Keys** and choose **Create API Key**. Fill in:

    ![The Generate New API Key dialog: Description "Website sign-up form", Scope FULL, Language English, Restrict to a specific origin unticked, Expires at December 16, 2031, and the Generate Key button](../../img/screenshots/api-key-create.png){ width="40%" }

    | Field | What to put |
    | --- | --- |
    | **Description** | What the key is for, for example *Website sign-up form*. |
    | **Scope** | **FULL** for the API, or **CHATBOT** for a key that only drives the website chatbot. |
    | **Language** | The language of reference data and generated content in the answers. English by default. |
    | **Restrict to a specific origin** | For a key used from a web page: the only website allowed to use it. |
    | **Expires at** | When the key stops working. Five years ahead by default. |

4. Choose **Generate Key**. The key appears in the list: copy it with the
   button in the **Key** column and save it in your tool's secret store.

    ![The API Keys list with one key, "Website sign-up form", scope FULL, created 17/12/2026, expiring 16/12/2031, and its Key, OAuth and Revoke buttons; 1 of 2 API keys used](../../img/screenshots/api-keys-list.png)

The number of keys your plan allows is shown above the list.

!!! warning "Treat the key like a password"
    A FULL key reaches all of your company's data through the API, whoever
    created it. Keep it on a server, never in a web page or a mobile app, and
    give each integration its own key so you can revoke one without breaking the
    others.

## 2. Authenticate your requests

The API uses your API key, nothing else: no sign-in, no session. Send it in the
`Authorization` header of every request:

```http
GET https://api.goodbards.ai/v1/{tenant-id}/campaigns
Authorization: Bearer <your API key>
```

Every path starts with `/v1/` and your company ID.

```mermaid
sequenceDiagram
    actor Admin as Your administrator
    participant S as Your secret store
    participant I as Your integration
    participant G as GoodBards API

    Note over Admin,G: Once
    Admin->>G: Creates the key in Tenant Settings → Security
    G-->>Admin: The API key
    Admin->>S: Saves it

    Note over Admin,G: Every request
    I->>S: Reads the key
    I->>G: Request with Authorization: Bearer <key>
    G->>G: Checks the key: genuine, not expired, not revoked,<br/>the right website if restricted
    alt Key accepted
        G-->>I: 200 and the data of your company only
    else Key missing, wrong, revoked or expired
        G-->>I: 401
    else Key valid but not allowed (website, plan limit)
        G-->>I: 403
    end
```

The key is tied to your company: it never reaches another company's data,
whatever ID you put in the path.

## 3. Find your endpoints

The [API reference](api-reference.md) lists every endpoint your key can call:
the fields of each request and answer, and the request ready to copy in curl,
JavaScript, Python, Java and other languages.

The same list is a file in the OpenAPI format:
[openapi.json](https://docs.goodbards.ai/api/openapi.json). Tools read it to
write the calls for you.

### Generate a client

Instead of writing each call by hand, generate a client library for your
language from the file. The examples create or update a contact by email.

=== "TypeScript"

    ```bash
    npx openapi-typescript https://docs.goodbards.ai/api/openapi.json -o goodbards.d.ts
    npm install openapi-fetch
    ```

    ```typescript
    import createClient from "openapi-fetch";
    import type { paths } from "./goodbards";

    const api = createClient<paths>({
      baseUrl: "https://api.goodbards.ai",
      headers: { Authorization: `Bearer ${process.env.GOODBARDS_API_KEY}` },
    });

    const { data, error } = await api.PUT("/v1/{tenant-id}/cdp/contacts/by-email/{email}", {
      params: { path: { "tenant-id": process.env.GOODBARDS_TENANT_ID!, email: "alice@example.com" } },
      body: { firstName: "Alice", status: "regular", tagsAdd: ["status: customer"] },
    });
    ```

    Your editor then completes paths, parameters and fields.

=== "Python"

    ```bash
    pip install openapi-python-client
    openapi-python-client generate --url https://docs.goodbards.ai/api/openapi.json
    pip install ./good-bards-api-client
    ```

    ```python
    import os
    from good_bards_api_client import AuthenticatedClient
    from good_bards_api_client.api.customer_data_platform import (
        cdp_contacts_resource_upsert_contact_by_email as upsert_contact_by_email,
    )
    from good_bards_api_client.models import CdpContactUpsertRequest

    client = AuthenticatedClient(base_url="https://api.goodbards.ai", token=os.environ["GOODBARDS_API_KEY"])

    response = upsert_contact_by_email.sync_detailed(
        os.environ["GOODBARDS_TENANT_ID"],
        "alice@example.com",
        client=client,
        body=CdpContactUpsertRequest(first_name="Alice", status="regular", tags_add=["status: customer"]),
    )
    print(response.status_code, response.parsed)
    ```

=== "Java"

    ```bash
    npx @openapitools/openapi-generator-cli generate \
      -i https://docs.goodbards.ai/api/openapi.json \
      -g java --library native -o goodbards-client \
      --additional-properties=invokerPackage=com.example.goodbards,apiPackage=com.example.goodbards.api,modelPackage=com.example.goodbards.model
    ```

    ```java
    ApiClient client = new ApiClient(); // https://api.goodbards.ai
    client.setRequestInterceptor(request ->
        request.header("Authorization", "Bearer " + System.getenv("GOODBARDS_API_KEY")));

    CustomerDataPlatformApi contacts = new CustomerDataPlatformApi(client);
    var result = contacts.cdpContactsResourceUpsertContactByEmail(
        "alice@example.com",
        UUID.fromString(System.getenv("GOODBARDS_TENANT_ID")),
        new CdpContactUpsertRequest().firstName("Alice").status("regular").tagsAdd(List.of("status: customer")));
    ```

    The same command writes clients for C#, Go, PHP, Ruby, Kotlin and
    [many other languages](https://openapi-generator.tech/docs/generators):
    change `-g`.

Method names come from the operation IDs in the file: the operation
`CdpContactsResource_upsertContactByEmail` is
`cdpContactsResourceUpsertContactByEmail` in Java and
`cdp_contacts_resource_upsert_contact_by_email` in Python.

!!! tip "Generate again when the API changes"
    The file grows as GoodBards adds endpoints: generate your client again to
    use the new ones.

### Try the API without code

Free API tools import the file, or its link, and give you a list of every
endpoint to send requests from. [Postman](https://www.postman.com),
[Bruno](https://www.usebruno.com) and [Insomnia](https://insomnia.rest) all
read OpenAPI. After the import, set the collection's authorization to
**Bearer token** with your API key, and give `tenant-id` your company ID.

## 4. Common jobs

### Add a contact

```http
POST https://api.goodbards.ai/v1/{tenant-id}/cdp/contacts/
Authorization: Bearer <your API key>
Content-Type: application/json
```

!!! warning "A contact without a status is added as subscribed"
    Always send a status for people who did not agree to receive marketing
    emails. Only contacts with marketing consent should be **subscribed**; see
    [Adding contacts](../audience/adding-contacts.md).

To change some fields of a contact, use the call below
(**create or update by email**): only the fields you send change.

!!! warning "`PUT /cdp/contacts/{contact-id}` replaces the whole contact"
    It is the call the app's own edit form uses. Every field you leave out is
    emptied: names, phone, address, job title. Only the email, tags, status,
    `customFields`, `policies` and `companyIds` keep their value when you leave
    them out. Use it only after reading the full contact
    (`GET /v1/{tenant-id}/cdp/contacts/{contact-id}`) and sending it back with
    your changes.

### Sync contacts from your backend (create or update by email)

One call creates the contact, or updates it when the email is already there:

```http
PUT https://api.goodbards.ai/v1/{tenant-id}/cdp/contacts/by-email/{email}
Authorization: Bearer <your API key>
Content-Type: application/json

{
  "firstName": "Alice",
  "status": "regular",
  "customFields": { "quiz_archetype": "Titan" },
  "tagsAdd": ["status: customer"],
  "tagsRemove": ["path: A"]
}
```

- `201` = created, `200` = updated; the answer holds `created` and the contact.
- **Only what you send changes.** Tags are added and removed, never replaced;
  custom fields are merged (`null` clears one).
- **Tags start automations.** An added tag starts the **Tag added** automations
  and the stop rules within a minute, as a tag added in the app does. Adding
  `status: customer` stops a nurture flow with that stop rule before its next
  email.
- A new contact without a status is **subscribed**: send `regular` for people
  who did not agree to marketing emails.
- `GET .../cdp/contacts/by-email/{email}` reads a contact.
- A `400` lists every field it refused:

```json
{
  "message": "Some fields were not accepted",
  "errors": [
    { "field": "customFields.quiz_sid", "message": "not a contact custom field of this workspace" },
    { "field": "status", "message": "one of [do-not-contact, invalid-email, regular, subscribed, unsubscribed]" }
  ]
}
```

### List your campaigns

```http
GET https://api.goodbards.ai/v1/{tenant-id}/campaigns
```

### Read a campaign's results

| Call | What it does |
| --- | --- |
| `GET /v1/{tenant-id}/campaigns/{campaign-id}/analytics/reports` | Lists the campaign's reports. |
| `GET /v1/{tenant-id}/campaigns/{campaign-id}/analytics/reports/{report-id}` | Reads one report. |
| `POST /v1/{tenant-id}/campaigns/{campaign-id}/analytics/reports` | Starts a new report. It answers `202` at once; read it a little later. |
| `GET /v1/{tenant-id}/campaigns/{campaign-id}/tactics/{tactic-id}/emails/{email-id}/analytics` | One email's totals: sent, delivered, opened, clicked, unsubscribed, bounced, spam complaints, and the rates. Opens and clicks count real people; add `?traffic=all` to include machines. |
| `GET /v1/{tenant-id}/campaigns/{campaign-id}/tactics/{tactic-id}/emails/{email-id}/recipients-status` | One row per recipient: when it was sent, delivered, opened and clicked (real people), opened and clicked by machines, bounced, unsubscribed, spam complaint. `/export` gives the CSV. |
| `GET /v1/{tenant-id}/campaigns/{campaign-id}/tactics/{tactic-id}/ab-test` | An email tactic's [A/B test](../marketing/ab-testing.md): settings, state, each version's figures, the verdict and the hourly series. |

### Read an automation's results

| Call | What it does |
| --- | --- |
| `GET /v1/{tenant-id}/marketing/automation/flows` | Lists your automation flows (find the id). |
| `GET /v1/{tenant-id}/marketing/automation/flows/{flow-id}/report` | The flow's report: contacts per status, then per step how many reached it; for an email step sent, delivered, opened and clicked by real people, opened and clicked by machines, bounced, unsubscribed and spam complaints; per [random split](../automations/branches.md#random-split) the lanes compared. |
| `GET /v1/{tenant-id}/marketing/automation/flows/{flow-id}/recipients?page=0&size=50` | One row per contact and email step: sent, delivered, opened, machine opened, clicked, machine clicked, bounced, unsubscribed, spam complaint, and the split lane. Add `stepId=` for one email. Times in UTC. |
| `GET /v1/{tenant-id}/marketing/automation/flows/{flow-id}/recipients/export` | The same rows as a CSV, times in your workspace's timezone. |

For a weekly file by email instead, set up a scheduled task
[Email a report](../tool-box/scheduler.md#email-a-report).

## 5. Errors

Errors come back with an HTTP status and a JSON body:

```json
{
  "code": "CONTACT_NOT_FOUND",
  "message": "Contact not found",
  "timestamp": "2026-10-11T09:30:00"
}
```

| Status | Usually means |
| --- | --- |
| `400` | Something in the request is missing or invalid; `code` says what. |
| `401` | The key is missing, wrong, revoked or expired. |
| `403` | The key may not do this, or a plan limit is reached. |
| `404` | The contact, campaign or report does not exist in your company. |
| `409` | The request conflicts with the current state, for example an email already used. |
| `5xx` | Our side. Retry later; if it persists, contact support with the time of the call. |

## 6. Revoke a key

On the same **Security** tab, choose the red button in the key's **Revoke**
column, check that it is the right key, then choose **Revoke**.

![The Revoke API Key dialog for "Website sign-up form": the warning that this cannot be undone, the key (hidden here), its creation and expiry dates, and the Cancel and Revoke buttons](../../img/screenshots/api-key-revoke.png){ width="40%" }

Revoking cannot be undone. Calls with that key fail with `401` within five
minutes. To replace a key, create the new one first, switch your integration to
it, then revoke the old one.

## Good to know

- **One key per integration.** A leaked key is then one key to revoke.
- **Set an expiry date** and put a reminder in your calendar to renew it.
- **Every endpoint** is in the [API reference](api-reference.md).

---

*Still stuck? [Contact support](../contact.md).*
