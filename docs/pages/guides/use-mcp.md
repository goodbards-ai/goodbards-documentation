# Use GoodBards from your AI assistant (MCP)

Work with GoodBards from the AI assistant you already use, such as Claude: ask
your GoodBards agents to write or research, read your reports, keep your
contacts up to date and start your automations, without opening GoodBards.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#agents/assistant){ .md-button }

## What MCP is

MCP (Model Context Protocol) is a standard way for an AI assistant to use outside
tools. GoodBards offers an MCP server: once your assistant is connected, it can
call GoodBards' tools for you, in your company's workspace, with your brand and
your data.

You talk to your assistant in plain words; it picks the right GoodBards tool,
shows you what it is about to do, and tells you the result.

## How the connection works

You paste one address into your assistant and sign in to GoodBards once. From
then on the assistant works **as you**, in **one workspace**.

```mermaid
sequenceDiagram
    actor You
    participant A as Your assistant<br/>(Claude, Codex…)
    participant G as GoodBards

    Note over You,G: Once, to connect
    You->>A: Paste the GoodBards address
    A->>G: Asks to connect
    G-->>You: Opens the GoodBards sign-in page
    You->>G: Sign in, pick your workspace, choose Authorize
    G-->>A: Access as you, in that workspace

    Note over You,G: Every time you ask something
    You->>A: "How did last week's email do?"
    A->>G: Calls the GoodBards tool it needs
    G-->>A: The result, limited to what your role allows
    A-->>You: The answer
```

!!! info "Your password stays with GoodBards"
    You sign in on a GoodBards page. The assistant never sees your password,
    and no key or secret is copied into it.

## What your assistant can do

The assistant can do what **your role** allows in GoodBards, and nothing more:
if you cannot see contacts in GoodBards, neither can it. When you connect, you
also choose how much this connection may do:

| Level | What the assistant can do |
| --- | --- |
| **Read only** | Read your reports, contacts and companies, and ask your AI agents. It changes nothing. |
| **Read and prepare** (preselected) | Also create and change campaigns, content and contacts, schedule posts and send test emails. It cannot send a campaign email or enroll contacts in an automation. |
| **Everything my role allows** | Also send campaign emails to their audience, after showing you who receives them, and enroll contacts in automations. |

!!! warning "Read and prepare still reaches people"
    A post the assistant schedules is published on its date, and a tag it adds
    can start one of your automations. Choose **Read only** if the assistant
    must change nothing.

To change the level of a connection, remove the connector in your assistant
and connect again.

Each level is a set of these permissions:

| Permission | What the assistant can do |
| --- | --- |
| **agents:invoke** (always) | List your GoodBards agents and ask one to write, research or analyse; check a text, an email or a page against your brand guidelines. |
| **reports:read** | Read your social and Google Analytics reports, campaigns and their results, sent emails and their engagement, events and registrations, Organic Visibility (SEO) results and the Daily Pulse. |
| **reports:write** | Start a new social report. |
| **content:write** | Create and change campaigns, tactics and content; start and stop a campaign; schedule a post; send a test email; create a tracked short link. |
| **emails:send** | Send a campaign email to its audience, after showing you who receives it. |
| **audience:read** | Find, count and rank your contacts and companies; read engagement. |
| **audience:write** | Create a contact, or update one by email (fields, custom fields); add and remove tags; add a note. |
| **automation:write** | List your marketing automations, and enroll contacts in one by email. |
| **actions:write** | Mark items of your action queue as done. |

## Before you start

- **A GoodBards account** in the workspace you want to use. You do not need to
  be an administrator.
- **An assistant from the list below**: Claude (claude.ai or the Claude apps),
  Claude Code or Codex. For another assistant, see
  [Connect another assistant](#connect-another-assistant).

The setup takes about a minute. Each person connects their own assistant.

## 1. Copy the GoodBards address

1. In GoodBards, open **Personal Settings** from your account menu, then the
   **AI assistants** tab.
2. Under **GoodBards address to paste into your assistant**, choose **Copy**.

![Connect your AI assistant: the GoodBards address with its Copy button, the Claude, Claude Code, Codex and Other tabs, and the three steps for Claude](../../img/screenshots/mcp-connect-card.png)

The tabs under the address show the steps for each assistant.

## 2. Add GoodBards in your assistant

=== "Claude"

    1. In Claude, open **Settings**, then **Plugins**, choose **Browse
       plugins**, then **Add connector**.
    2. Paste the address. Leave the advanced settings empty.
    3. Choose **Connect** on the new connector.

    !!! info "In a Claude team, each person connects once"
        An owner adds the connector for the team; each person then chooses
        **Connect** and signs in to GoodBards (step 3).

=== "Claude Code"

    1. Run this command in your terminal:

        ```
        claude mcp add --transport http goodbards https://mcp.goodbards.ai/mcp
        ```

    2. In Claude Code, type `/mcp` and choose **goodbards**.

=== "Codex"

    1. Run this command in your terminal to add GoodBards:

        ```
        codex mcp add goodbards --url https://mcp.goodbards.ai/mcp
        ```

    2. Then run:

        ```
        codex mcp login goodbards
        ```

## 3. Sign in and authorize

Your assistant opens a GoodBards page in your browser.

1. Sign in with your GoodBards email and password. If your account uses a
   verification code, GoodBards asks for it next.

    ![Sign in to GoodBards: Claude asks to connect to your GoodBards workspace, with the Email and Password fields and the Cancel and Sign in buttons](../../img/screenshots/mcp-sign-in.png){ width="40%" }

2. Under **Workspace**, pick the workspace the assistant will work in. With
   only one workspace, there is nothing to pick.
3. Under **What it may do**, keep **Read and prepare** or pick another level
   (see [What your assistant can do](#what-your-assistant-can-do)), then
   choose **Authorize**.

    ![Authorize access: signed in as a demo user, the workspaces Tropika Home and Tropika Home Events to pick from, the three levels Read only, Read and prepare (selected) and Everything my role allows, and the Deny and Authorize buttons](../../img/screenshots/mcp-authorize.png){ width="40%" }

The page closes and the GoodBards tools appear in your assistant. In Claude,
they are listed under the connector, in the tools menu of the chat.

!!! note "One connection, one workspace"
    To use another workspace, remove the GoodBards connector in your
    assistant, add it again and pick the other workspace.

## 4. Try it

Ask in plain words, for example:

- *"List my GoodBards automations and how many people are in each."*
- *"Add bob@example.com, first name Bob, quiz archetype Titan. He has not
  agreed to marketing emails."*
- *"Tag alice@example.com as `status: customer`."*
- *"Enroll alice@example.com and bob@example.com in the Quiz follow-up
  automation."*
- *"Add a note to alice@example.com: called today, sending the kit on
  Monday."*
- *"Ask the Brand Marketing Agent for three LinkedIn post ideas about our
  festive gifting guide."*
- *"Get the latest LinkedIn report for Tropika Home and summarise it."*

Good to know:

- **The assistant checks with you before it changes anything.** GoodBards' tools
  tell it to confirm the contact, the tags or the automation with you first.
  Read what it proposes before you say yes.
- **Contacts are created as "regular"** (no marketing emails) unless you tell
  the assistant the person agreed to receive them.
- **Tags start your automations.** A tag added by the assistant starts the
  **Tag added** automations within a minute, and a stop-rule tag such as
  `status: customer` stops a running automation before its next email, exactly
  as a tag added in GoodBards.
- **Only subscribed contacts are enrolled** in an automation. The assistant
  tells you who was left out and why (not a contact yet, not subscribed); it
  also counts those already in the automation.
- **Custom fields** are named by their key; ask *"which custom fields do we
  have?"* if you are not sure.

To continue a conversation with the same agent, keep asking in the same chat:
the assistant reuses the session.

## See and disconnect your assistants

On **Personal Settings → AI assistants**, **Your connected assistants** lists
the assistants you connected to this workspace and when each was last active.

![Your connected assistants: Claude and Claude Code, each with its last active time and a Disconnect button](../../img/screenshots/mcp-connected-assistants.png){ width="65%" }

To stop one, choose **Disconnect**, then confirm.

!!! note "It can take up to one hour"
    A disconnected assistant loses access within one hour. To use it again,
    connect it again and sign in.

**Administrators** see the assistants of everybody in the company on
**Tenant Settings → Security**, under **Connected AI assistants**, and can
disconnect any of them.

## Connect only one module

`https://mcp.goodbards.ai/mcp` gives every tool your permissions allow. To give
an assistant a shorter list, use one module instead:

| URL | Tools |
| --- | --- |
| `…/mcp/ai` | Your agents and the brand check |
| `…/mcp/social` | Social and Google Analytics reports |
| `…/mcp/campaign` | Campaigns, content, short links, email engagement |
| `…/mcp/events` | Events: registrations, outcome, settings, publication, ticket types |
| `…/mcp/audience` | Contacts, companies, engagement, tags, notes and automations |
| `…/mcp/seo` | Organic Visibility |
| `…/mcp/home` | Daily Pulse and the action queue |

You connect to a module the same way as to the main address.

## Connect another assistant

An assistant that is not in the list asks for a **client ID** and a **client
secret** with the address. A company administrator creates them once; they work
for that company only.

1. In GoodBards, open **Tenant Settings** from your account menu, then the
   **Security** tab.
2. Under **API Keys**, choose **Create API Key**, give it a **Description**
   that says what it is for, keep the **Scope** on **FULL** and choose
   **Generate Key**.

    ![The Generate New API Key dialog: Description "Claude AI connector", Scope FULL, Language English, an expiry date five years ahead, and the Generate Key button](../../img/screenshots/mcp-api-key-create.png){ width="50%" }

3. In the list of API keys, choose the **OAuth** button on the row of that key.

    ![The API Keys list: each key with its scope, dates, and the Key, OAuth and Revoke buttons; the pointer is on the OAuth button of the Claude AI connector key](../../img/screenshots/mcp-api-keys-oauth.png)

4. Choose **Create OAuth App** and give it a name. In **Callback address**,
   enter the address your assistant gives for the return after sign-in (its
   documentation calls it the *redirect URI* or *callback URL*), then choose
   **Create**. The app accepts a sign-in from that address only. It starts
   with `https://`, or with `http://localhost` for an assistant that runs on
   your computer.
5. Copy the **Client ID** and the **Client Secret**.

    ![OAuth App Created: the Client ID and the Client Secret (hidden here) with a copy button each, and the warning that the secret is shown only once](../../img/screenshots/mcp-oauth-app-created.png){ width="50%" }

6. In your assistant, enter the address `https://mcp.goodbards.ai/mcp`, the
   client ID and the client secret, then sign in and authorize as in
   [step 3](#3-sign-in-and-authorize).

!!! warning "The secret is shown only once"
    Copy the **Client Secret** before you choose **Done**. If you lose it,
    create a new OAuth app on the same key.

See [Use the GoodBards API](use-the-api.md) for more on API keys.

## For developers: connect with the API key

Instead of signing in, an MCP client can send the API key itself, as
`Authorization: Bearer <your API key>`. The assistant then gets the agent tools
only. The list of tools and an example configuration are on
[mcp.goodbards.ai](https://mcp.goodbards.ai).

## Stay in control

!!! info "The assistant is you, in one workspace"
    Everything it reads or changes is done with your account and your role,
    in the workspace you picked.

- **Check before anything is saved, scheduled or started.** Read what the
  assistant proposes before you say yes.
- **Disconnect at any time** on **Personal Settings → AI assistants**.
- **Leaving the company ends the access.** A person removed from the workspace
  can no longer use it from their assistant.

## If something does not work

| What you see | What to do |
| --- | --- |
| Your assistant asks for a client ID and a client secret. | In Claude, leave the advanced settings empty. For an assistant that is not in the list, see [Connect another assistant](#connect-another-assistant). |
| The sign-in page says the email or the password is not correct. | Use the email and password you use for GoodBards. After several wrong attempts, wait a minute and try again. |
| You do not see the workspace you want on the **Authorize access** page. | Only the workspaces you are a member of are listed. Ask an administrator to add you. |
| Claude says it could not detect the sign-in method. | Check that the address ends with `/mcp`: `https://mcp.goodbards.ai/mcp`. |
| The assistant says it has no GoodBards tool for what you asked. | The level you chose does not include it, or your role does not allow it. Remove the connector in your assistant, connect again and pick a wider level; if it still fails, ask an administrator to check your role. |
| The assistant asks you to connect again. | Access lasts 30 days; sign in and authorize again. |
| A contact is "not subscribed" when you enroll it. | Only contacts who agreed to marketing emails are enrolled. Update its status in GoodBards if they did. |
| A custom field is "not a contact custom field of this workspace". | Use the field's key as listed in **Audience → Custom Fields**. |

## Good to know

- **Access renews on its own** for up to 30 days; after that, sign in and
  authorize again.
- **Your agents work as in GoodBards**, with your brand voice and knowledge, and
  their usage counts toward your plan.

---

*Still stuck? [Contact support](../contact.md).*
