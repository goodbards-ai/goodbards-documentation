# Organization

See every workspace of your organization in one place: what each one has, and
what the organization pays for.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#foundation/organization){ .md-button }

**Who sees it:** the **owners** of the parent workspace, and its members who were
given the **Organization, billing** permission. Nobody else has the menu entry.

## What an organization is

An organization is a **parent workspace** together with its **sub-workspaces**.
A workspace with no sub-workspace is an organization of one.

The organization is who pays. One bill covers the parent, every sub-workspace
and the products switched on in each of them.

## How to open it

1. Open your account menu (your picture, top right).
2. Choose **Organization**.

You get the same page from any workspace of the organization, as long as you are
an owner of the parent.

![The Organization page: the list of workspaces with their type, products and state, then the lines the organization pays for, and its billing](../../img/screenshots/organization.png)

## Workspaces

One row per workspace, the parent first.

| Column | What it tells you |
| --- | --- |
| **Workspace** | Its name. |
| **Type** | **Parent**, or what a sub-workspace is to the parent: Internal, Partner, Client or External. |
| **Products** | What the workspace has: Marketing OS with its plan (Lite, Pro, Enterprise), CRM, AI Orchestration. |
| **State** | **Active**, or **Frozen** when it has been stopped. |

## What the organization pays for

One line per plan and per product in use. The number beside it is how many
workspaces are on it.

For example, a parent on Pro with two sub-workspaces on Lite, and CRM switched on
in two of the three, gives:

| Item | Workspaces |
| --- | --- |
| Marketing OS Lite | 2 |
| Marketing OS Pro | 1 |
| CRM | 2 |

The lines follow your workspaces. Adding a sub-workspace, changing a plan or
switching a product on or off updates them straight away.

## Upgrading a workspace

Each workspace on Free or Lite has an **Upgrade** button on its row.

1. Click **Upgrade** and choose the new plan: Lite or Pro.
2. What happens next depends on how you pay:
    - **You do not pay by card yet:** choose **Monthly** or **Annual**, then
      **Continue to payment**. The workspace moves to its new plan as soon as
      the payment is confirmed.
    - **You already pay by card:** the window shows the amount charged today,
      for the rest of the current period. Confirm, and the workspace moves at
      once.

The top bar and the menu follow the new plan straight away.

!!! note "Smaller plans and Enterprise"
    Moving to a smaller plan, or to Enterprise, is done by Good Bards. Contact us.

## Adding a product

When your organization pays by card, each workspace on Lite or above has an
**Add a product** button: CRM or AI Orchestration.

1. Click **Add a product** and choose the product.
2. The window shows the amount charged today, for the rest of the current
   period.
3. Confirm. The product is on for that workspace at once.

Switching a product off is done by Good Bards.

!!! note "Billed by invoice"
    When your organization is billed by invoice, **Upgrade** and **Add a
    product** are greyed out. Contact Good Bards Sales to change a plan or add
    a product.

## A new sub-workspace

When you create a sub-workspace you choose its plan, up to the plan of the
parent workspace. If you pay by card, its price for the rest of the current
period is charged at once.

## Billing

What you see here depends on how your organization pays.

| You see | It means |
| --- | --- |
| **Billed by invoice** | You receive invoices from Good Bards, as before. Contact us if you would like to pay by card. |
| **Monthly / Annual** and **Subscribe** | You can pay by card. Pick the period, then **Subscribe** opens a secure payment page. |
| **Billed monthly (or annually) by card** | You pay by card. The date is until when your workspaces run. |

### Paying by card

1. Choose **Monthly** or **Annual**, then **Subscribe**.
2. On the payment page, check the lines and the total, enter your card and your
   billing address, then confirm.
3. You come back to the Organization page, which now shows your billing period
   and the date your workspaces run until.

Prices are in US dollars. No tax is added.

### Card, invoices and billing details

**Manage billing** opens a page where you change the card, download invoices and
edit the name, address and tax number shown on them.

### Cancelling

**Cancel subscription** stops the subscription at the end of the period you have
already paid. Until that date nothing changes, and **Keep my subscription** undoes
it. After that date the workspaces are frozen. Your data is kept, and you can
subscribe again.

!!! warning "If a payment fails"
    The owners receive an email with a link to pay the invoice. The workspaces
    keep running for 7 days after the payment was due, then they are frozen
    until it is paid.

### If your organization is frozen

A frozen workspace cannot be used, and your data is kept.

- **Owners of the parent workspace** (and members with the **Organization,
  billing** permission) can still sign in. They see one screen: the
  organization, what is due, and **Subscribe**. Once the payment is confirmed,
  every workspace runs again.
- **Everyone else** cannot sign in until an owner has paid.

## Owners and sub-workspaces

The owners of the parent workspace are the administrators of the organization:

- They are owners of every **Internal** sub-workspace, without being invited.
- They get nothing in a Partner, Client or External sub-workspace.
- Someone who stops being an owner of the parent loses that access in the
  Internal sub-workspaces too.

Owners are managed in the parent workspace, under **Tenant Settings**, **Security**.
See [Users, roles & permissions](users-roles.md).

## Good to know

- **Freezing covers the whole organization.** When the parent is frozen, its
  sub-workspaces are too.
- **A sub-workspace never pays.** Its users do not see this page unless they are
  also owners of the parent.
- **To give billing to a finance colleague** without making them an owner, tick
  **Organization, billing** for them in the parent's permissions.
