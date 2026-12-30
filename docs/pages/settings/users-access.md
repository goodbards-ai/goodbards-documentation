# Sub-Workspaces

Run separate workspaces underneath your own: one per client, brand or business
unit.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#foundation/organization){ .md-button }

!!! note "The app calls these sub tenants"
    You will see the word **tenant** on this screen. A *tenant* is simply a
    workspace: a self-contained account with its own data. This page says
    "workspace", but the buttons say "tenant".

## What it's for

An agency running marketing for several clients does not want all that work in
one pile. A sub-workspace is a self-contained space with its own contacts,
campaigns and content, sitting under your main account.

Each has its own plan tier and its own credit allowance, so one client's heavy
month does not consume another's.

!!! info "Data never crosses between workspaces"
    Contacts and campaigns in one workspace are invisible to another. That is
    what makes the separation safe for client work.

If you run marketing for a single business, you will not need this.

## Before you start

- Your plan must include sub-workspaces. If not, the **Sub Tenants** tab shows a
  crown.
- Open it from your main workspace: a sub-workspace cannot have sub-workspaces
  of its own.

## How to create a sub-workspace

1. Open your account menu (your picture, top right), then choose **Tenant Settings**.
2. Open the **Sub Tenants** tab.
3. Choose **Create Sub Tenant**.
4. Give it a name and set its tier.

## Reading the list

Each row shows:

| Column | What it tells you |
| --- | --- |
| **Name** | The sub-workspace. Choose it to open. |
| **Tier** | Its plan, for example **Pro**. |
| **Users** | Who has access. |
| **Credit Usage** | Consumption against that workspace's own allowance. |

The bar at the top right shows how many sub-workspaces you have against your
limit, for example *1 / 5 tenants*.

## How to switch between workspaces

Use the workspace name at the top of the screen. Anything you then do, such as
creating a campaign or adding contacts, happens inside the workspace you have
selected.

!!! warning "Check which workspace you are in"
    The name at the top is the only thing distinguishing one from another.
    Before sending an email or publishing a post, confirm you are in the right
    workspace: content sent from the wrong one goes to the wrong audience.

## The other tabs

| Tab | What it holds |
| --- | --- |
| **Preferences** | The workspace's name, timezone and engagement decay (below). |
| **Events** | The attendee badge every event starts from, and the patterns of the day for time slots (below). |
| **Automations** | The email limit per contact (below; explained in [Flow settings](../automations/settings.md#email-limit-per-contact)). |
| **Security** | Users, roles, contact ownership and API keys. See [Users, roles & permissions](users-roles.md). |
| **Sub Tenants** | The sub-workspaces described on this page. |

### Preferences

![Tenant Settings › Preferences: the organisation name, the timezone and the engagement decay velocity](../../img/screenshots/tenant-preferences.png){ width="80%" }

- **Organisation Name:** the workspace name everyone sees in the top bar.
- **Timezone:** the workspace's timezone, used for schedules and reports.
- **Engagement Decay Velocity:** how fast old engagement stops counting in the
  decay score, for example *8 weeks (Normal)*. Shorter suits fast buying cycles,
  longer suits long B2B ones. See [Lead scoring](../audience/lead-scoring.md).

### Events

- **Attendee Badge Format:** the badge design every event prints unless it
  picks its own, with a preview and **Print Test Badge**. With no design, the
  standard badge prints on the label size chosen here; badges under 80 mm wide
  print a compact layout. See [Check-in and badges](../events/check-in.md).
- **Patterns of the day:** the saved sets of time slots offered when you add
  ticket types to an event. See [Tickets and waitlist](../events/tickets-waitlist.md).

### Automations

- **Email limit per contact:** at most N marketing emails per contact in D
  days (3 in 7 by default), campaigns and automation flows together. Switch it
  off, or change the numbers and choose **Save**. Administrators only; others
  see it read-only. See
  [Email limit per contact](../automations/settings.md#email-limit-per-contact).

## Good to know

- **Each has its own credits.** Check usage per workspace rather than assuming a
  shared pool.
- **Your limit depends on your plan.** The counter at the top right shows how many
  more you may create.

---

*Still stuck? [Contact support](../contact.md).*
