# Account Dashboard

## What it's for

The Account Dashboard is the home page of CRM. It answers four questions: which
accounts engaged with you, which ones are new, which ones are going quiet, and
what is coming up.

![The Account Dashboard: the period at the top right, three figures (engaged accounts, newly engaged, going quiet) and the list of engaged accounts](../../img/screenshots/crm-home.png)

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

![The period menu: Last 3 months, This quarter, Last quarter, This year, Custom dates](../../img/screenshots/crm-dashboard-period.png){ width="25%" }

The period is part of the page's address: reload it, bookmark it or send it to a
colleague, and the same period opens.

!!! note "What the period changes"
    **Engaged accounts** and **Newly engaged** follow the period. **Going
    quiet**, **Upcoming** and **Breakdown** are always as of today.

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

## How to see who engaged

The **Engaged accounts** list has one line per account, with what it did in the
period.

- Click a column title to sort: **Events** if you run events, **Activities** to
  see who your team talked to.
- Switch on **New only** to keep the newly engaged accounts.
- Click an account to open [its page](accounts.md).

Under the number of events, you see how many of them someone from the account
attended. The **Purchases** column appears only when there are some.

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

## How to download a list

Click **CSV** on a card. The file holds every line, not only those on the
screen, with the period, the order and the **New only** filter you chose. It
opens in Excel or Google Sheets.

## Good to know

- **Contact ownership applies.** If your workspace limits contacts to their
  owner, the figures cover only the accounts and contacts you can see. A line at
  the top of the page says so.
- **An activity counts once**, even when several contacts of the account took
  part.
- **Figures are live.** They are counted when you open the page.
