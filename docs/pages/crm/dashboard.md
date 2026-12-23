# Account Dashboard

## What it's for

The Account Dashboard is the home page of CRM. It answers four questions: which
accounts engaged with you, which ones are new, which ones are going quiet, and
what is coming up. A second view, **Deals**, shows where your deals stand: see
[How to follow your deals](#how-to-follow-your-deals).

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#crm/accountdash){ .md-button }

![The Account Dashboard: the Engagement and Deals views, the period at the top right, three figures (engaged accounts, newly engaged, going quiet) and the chart of engaged accounts per month](../../img/screenshots/crm-home.png)

## Before you start

- Your workspace has CRM, and you have the **CRM** access.
- Your contacts are linked to their company. What a contact does counts for its
  account.

!!! info "A new workspace"
    Until a first account engages with you, the page shows three first steps
    instead: **Import contacts**, **Add an account** and **Log an activity**.

## How to choose the period

1. In the menu, choose **Home**.
2. Open the period at the top right.
3. Choose **Last 3 months**, **This quarter**, **Last quarter**, **This year**
   or **Custom dates**.
4. For custom dates, set the first and the last day, then click **Apply**.

Quarters and years follow your fiscal year, set in **Pipelines →
Attribution** (see [Settings](attribution.md#settings)); January by default.

![The period menu: Last 3 months, This quarter, Last quarter, This year, Custom dates](../../img/screenshots/crm-dashboard-period.png){ width="25%" }

The period is part of the page's address: reload it, bookmark it or send it to a
colleague, and the same period opens.

!!! note "What the period changes"
    **Engaged accounts** and **Newly engaged** follow the period. **Engaged
    accounts per month**, **Going quiet**, **Upcoming** and **Breakdown** are
    always as of today.

## How to read the figures

| Figure | What it counts |
| --- | --- |
| **Engaged accounts** | Accounts with at least one engagement in the period, their own or their contacts'. |
| **Newly engaged** | Engaged accounts whose very first engagement is in the period. |
| **Going quiet** | Accounts engaged before, but not in the last 90 days. Under it: how many have never engaged. |

An engagement is something a person did: a call, a meeting or an email logged by
your team, an event, a form, a click, a purchase. An email that was only opened
does not count. See [What counts as engagement](accounts.md#what-counts-as-engagement).

!!! tip "Many new accounts at first?"
    In the first months, nearly every engaged account shows as new: the history
    starts with your workspace.

## How to see the trend from month to month

The **Engaged accounts per month** chart shows whether you engage more accounts
than before. It has one bar per month for the last 12 months.

![The chart of engaged accounts per month: twelve bars, the newly engaged accounts in the darker colour, and the details of November under the pointer](../../img/screenshots/crm-dashboard-per-month.png)

- The height of a bar is the number of engaged accounts of the month.
- The darker part is the **newly engaged** accounts: their very first
  engagement is in that month.
- Move the pointer over a bar to read both numbers.

The chart is always the last 12 months, whatever the period chosen at the top.
The last bar is the current month, which is not over yet: its details say
*so far*.

!!! info "A recent workspace"
    The months before your first engagement have no bar, and a line under the
    chart says when your history starts. During your very first month, the
    chart is replaced by a sentence: there is nothing to compare yet.

## How to see who engaged

The **Engaged accounts** list has one line per account, with what it did in the
period.

- Click a column title to sort: **Events** if you run events, **Activities** to
  see who your team talked to.
- Switch on **New only** to keep the newly engaged accounts.
- Click an account to open [its page](accounts.md).

Under the number of events, you see how many of them someone from the account
attended. The **Purchases** column appears only when there are some.

## How to find an account or a salesperson's accounts

![The Engaged accounts list with "bank" typed in the search box and the owner choice next to it: four accounts are listed](../../img/screenshots/crm-dashboard-search-owner.png)

1. In **Search an account**, type at least two letters of the account's name.
   Capitals do not matter, and the letters can be in the middle of the name.
2. In the choice next to it, pick **Mine**, **Unowned** or a colleague to keep
   the accounts they own. **All owners** shows them all again.
3. Click **CSV** to download exactly the list you see, all its pages included
   (up to 10,000 lines).

The search looks in the whole list, not only in the page shown. The three
figures at the top do not change: they stay those of the whole period.

!!! note "No owner choice?"
    When you only see your own accounts, there is nobody else to pick, so the
    choice is not shown.

## How to see who needs attention

![The Going quiet card with two accounts, and the Upcoming card with an overdue task, a task and an event](../../img/screenshots/crm-dashboard-quiet-upcoming.png)

- **Going quiet** lists the accounts to call back, the most recently lost first,
  with their owners.
- **Upcoming** lists the overdue tasks first, in red, then the tasks of the next
  30 days, and the events where contacts of your accounts are expected.

## How to count accounts and contacts by field

The **Breakdown** shows how many accounts or contacts hold each value of a
field: by industry, by country, or by one of your own lists.

![The Breakdown card: accounts by industry and country, contacts by country, with a bar and a number for each value](../../img/screenshots/crm-dashboard-breakdown.png)

1. On the **Breakdown** card, click **Choose Fields**.
2. Tick the fields to count, 8 at most.
3. Click **Save**.

![The Fields to count window, with the fields of the accounts on the left and those of the contacts on the right](../../img/screenshots/crm-dashboard-fields.png){ width="40%" }

!!! note "The same choice for everyone"
    The fields are saved for the whole workspace. Only people who can edit in
    CRM can change them.

Custom fields appear in the window when they are a list or a yes/no.

## How to follow your deals

At the top of the page, choose **Deals** instead of **Engagement**. The view is
part of the page's address, like the period.

![The Deals view of the dashboard: the Engagement and Deals tabs, the Open deals by stage card with a bar per stage, and the Renewals due card with two agreements](../../img/screenshots/crm-dashboard-deals.png)

![The Renewal rate card, 100%, 1 of 1 agreements renewed, and the Payments card with one line in SGD: received, still due, and late in red](../../img/screenshots/crm-dashboard-deals-rate-payments.png)

- **Open deals by stage** shows how many deals are in progress at each stage of
  a pipeline, and their total per currency if you see amounts. With several
  pipelines, choose one at the top right of the card. **Open the board** takes
  you to the deals.
- **Renewals due** lists the agreements that end soon or are being renewed, the
  soonest first. Click a deal to open it.
- **Renewal rate** looks at the agreements that ended in the period: how many
  were renewed, how many are being renewed, and how many were not. **See these
  deals** opens the deals list on the agreements that ended in the period. The
  rate counts every pipeline; the list shows one pipeline at a time.
- **Payments** shows, per currency, what you received in the period, what is
  still due on won deals and what is late.

!!! note "What the period changes"
    **Renewal rate** and the **Received** column follow the period. **Open deals
    by stage**, **Renewals due**, **Still due** and **Late** are always as of
    today.

How the figures are counted:

- An agreement is a won deal with a start date and an end date. It counts in
  the renewal rate once its end date is past. **Renewed** means its renewal was
  won; **Renewal in progress** means the renewal is still open; anything else is
  **Not renewed**. See [Renewals](deals.md#renewals).
- **Still due** adds the payment lines not yet received on won deals. **Late**
  is the part whose due date is past. See
  [Payments and reminders](deals.md#payments-and-reminders).
- Amounts are never converted: each currency has its own line.
- The **Payments** card shows only if you see amounts. See
  [Who sees the amounts](deals.md#who-sees-the-amounts).

To get the deals themselves in a file, use **Export** on the
[deals list](deals.md#the-list).

## How to download a list

Click **CSV** on a card. The file holds every line, not only those on the
screen, up to 10,000, with the period, the order and the **New only** filter
you chose. It opens in Excel or Google Sheets.

## Good to know

- **Contact ownership applies.** If your workspace limits contacts to their
  owner, the figures cover only the accounts and contacts you can see. A line at
  the top of the page says so. In the **Deals** view, the figures then cover the
  deals you own.
- **An activity counts once**, even when several contacts of the account took
  part.
- **Figures are live.** They are counted when you open the page.
