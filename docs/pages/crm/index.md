# CRM

CRM is a Good Bards product of its own, beside Marketing OS. It works on the
same contacts and companies as your marketing, so sales and marketing see one
audience.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#crm/oneaudience){ .md-button }

**Who sees it:** workspaces where CRM is switched on, and in them everyone who
was given the **CRM** access. A colleague with the **CRM: Sales** role sees CRM
only.

![The CRM home, the Account Dashboard: the period, three figures and the chart of engaged accounts per month](../../img/screenshots/crm-home.png)

## Opening CRM

When your workspace has both Marketing OS and CRM, a **product switch** sits in
the top bar, next to the workspace name.

1. Click the product switch.
2. Choose **CRM**.

The menu changes to the CRM screens. Choose **Marketing OS** in the same switch
to come back. Good Bards remembers the product you used last.

A workspace with CRM only (no Marketing OS) opens on CRM directly, and has no
switch.

## What CRM has today

CRM has your accounts, contacts, deals and pipelines, the attribution of each
deal to the campaigns and touches that brought it, and reports on what
marketing brought in. More arrives step by step.

The menu shows CRM's own screens first, then, under a line, the screens it
shares with Marketing OS.

| Screen | What you do there |
| --- | --- |
| **Home** | Who engages with you, who is going quiet and what is coming up. See [Account Dashboard](dashboard.md). |
| **Accounts** | Your companies, each with the full history of everything its contacts did. See [Accounts](accounts.md). |
| **Contacts** | The people you sell to, with the card scanner and the import history. The same contacts as in Marketing OS. See [Contacts](contacts.md). |
| **Deals** | The business you are working on, on a board by stage or in a list. See [Deals](deals.md). |
| **Reports** | What campaigns and events brought, and how complete the data behind it is. See [Reports](reports.md). |
| **Pipelines** | The stages your deals move through, your own deal fields, and the attribution settings. Shown to people who can change them. See [Pipelines](pipelines.md) and [Attribution](attribution.md). |
| **Actions** | What needs your attention today. See [Actions](../workspace/actions.md). |
| **Calendar** | The marketing calendar, to see what is going out. See [Calendar](../workspace/calendar.md). |
| **Content Repository** | Your shared files. See [Content Repository](../workspace/drive.md). |

Segments, mailing lists and custom fields stay in Marketing OS, under
**Audience**.

## How it fits together

Four things, and how they relate:

- An **account** is a company. It is the same company as in your audience.
- A **contact** is a person, usually linked to an account.
- A **deal** is business with one account: an amount, owners, and the contacts
  involved, each with a role.
- A **pipeline** is the list of stages a deal moves through.

```mermaid
flowchart LR
    A[Account<br/>Straits Hotels] -->|has| C[Contacts<br/>Hafiz, Ethan]
    A -->|has| D[Deal<br/>Annual sponsorship 2027]
    D -->|involves, with a role| C
    D -->|sits in a stage of| P[Pipeline<br/>Sales]
```

A deal's life:

```mermaid
flowchart LR
    N[Open stages<br/>Lead → Qualified → Proposal → Negotiation] --> W[Won]
    N --> L[Lost<br/>with a reason]
    W --> T[Active, then Renewal due<br/>from its dates]
    T -->|Renew| R[Next term<br/>a new deal, back in Lead]
    T -->|not renewed| E[Expired]
```

1. **Create the deal** on the account, in the first stage.
2. **Move it** through the stages as the sale progresses: drag it on the board,
   or click the stage on its page.
3. **Close it**: won, or lost with the reason.
4. **For an agreement with a term**, its status follows its dates once won:
   **Upcoming**, **Active**, **Renewal due**, then **Renewed** or **Expired**.
   **Renew** starts the next term as a new deal.

Everything the contacts do, emails clicked, events, purchases, calls logged,
shows on the account. See [Accounts](accounts.md).

## Who can use CRM

Access is given per person, in **Tenant Settings**, **Users**.

| Role | What they get |
| --- | --- |
| **CRM: Sales** | CRM, the audience and Home, deal amounts included. They see the contacts and deals they own. |
| **Marketing OS: Marketer** | Marketing OS, and CRM without the deal amounts. They can change the pipelines. |
| **Administrator**, **Owner** | Everything in the workspace. |

To give or remove CRM for one person, open **Edit permissions** on their row
and tick **CRM** under the **CRM** group. Deal amounts need the permission
**CRM — deal amounts**, in a role.
See [Users, roles & permissions](../settings/users-roles.md).

## Getting CRM

CRM is added per workspace, on any paid plan.

- **You pay by card:** an owner adds it on the **Organization** page, with
  **Add a product**. See [Organization](../settings/organization.md).
- **You are billed by invoice:** contact Good Bards Sales.

Adding CRM raises the workspace's limits: more users, more contacts and more AI
credits.

## Good to know

- **One audience.** A contact edited in CRM is the same contact in Marketing
  OS: there is nothing to synchronise.
- **Contact ownership applies.** If your workspace limits contacts to their
  owner, a Sales colleague sees only theirs.
- **QR codes and short links** stay available to everyone, in both products.
