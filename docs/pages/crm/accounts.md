# Accounts

An account is a company seen from sales: one page that answers "when did we
last talk to them, who did, and what came out of it". It is the same company
as in Marketing OS, not a copy: a change made on the account shows on the
company, and the other way round.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#crm/accounts){ .md-button }

**Who sees it:** workspaces with CRM, and in them everyone with the **CRM**
access. Editing an account needs the right to edit the audience.

## The accounts list

In CRM, open **Accounts** in the menu. The newest companies come first.

![The Accounts list: search, owner filter, export and Add account above the companies, with their code, contacts, creation date and last engagement](../../img/screenshots/crm-accounts-list.png)

| Column | What it shows |
| --- | --- |
| **Code** | The company code. Click it to open the account. |
| **Name**, **Contacts**, **Owners** | The company, how many contacts it has, who owns it. |
| **Last engagement** | When one of its contacts last took part: a click, a form, an event, a call, a meeting, a purchase. |

You can search, sort, add an account, export the list, filter by owner, and
select accounts to assign owners, as on the [Companies](../audience/companies.md)
list.

## The account page

The page has four tabs.

### Overview

![An account's Overview tab: the header with the last engagement, the Engagement card with its two charts, the tasks and the events](../../img/screenshots/crm-account-overview.png)

- **The header:** the sector, the parent company, the **last engagement** and
  with whom, and the owners. **Add task** and **Log activity** work for the
  company or one of its contacts.
- **Engagement:** two charts, by category and over time (30 days, 90 days or
  everything), for the company and all its contacts. They count every
  engagement, opens and sends included, like the charts of a contact.
- **Account history:** everything the company and its contacts did, newest
  first: emails clicked, forms filled, events, purchases, calls, meetings,
  emails and notes logged by your team. The menu above it keeps one kind only.
  Scroll down to load more.

  ![The account history: a purchase, then email clicks, each with the contact who made it and the date](../../img/screenshots/crm-account-history.png)

- **Deals:** the deals of the company, with stage, amount and status, and
  **New deal** to add one on this company. See [Deals](deals.md).

  ![The Deals card of an account: two deals, the won 2027 sponsorship reading Renewal in progress, and its renewal, Open](../../img/screenshots/crm-account-deals.png)

- **Events:** each event its contacts registered for, with how many came and
  who.
- **Tasks:** the open tasks of the account.

### Details

The company's information: about, details, location, custom fields, social
links, legal information. To change it, click **Edit company** at the top.

![An account's Details tab: About, Company details, Timeline, Social links and Legal information](../../img/screenshots/crm-account-details.png)

### Contacts

The people of the company. Click one to open their page; you stay in CRM, and
the company name on their page brings you back to the account.

### Changes

Who changed what on the company, and when. See
[Activity log](../audience/activity-log.md).

## What counts as engagement

The **last engagement** date and the **account history** count what a person
did, not what you sent:

| Counts | Does not count |
| --- | --- |
| A link clicked in an email, a social post or a message | An email sent, delivered or opened |
| A form filled | A bounce, an unsubscribe |
| An event registration or attendance | A click made by a security scanner |
| A purchase | |
| A call, meeting or email logged by your team | |

The date updates at once. In segments, the condition **Last engagement** finds,
for example, the companies with no engagement in the last 90 days.

## Good to know

- **Contact ownership applies.** If your workspace limits contacts to their
  owner, a Sales colleague sees the history, charts and events of their own
  contacts only, plus what was logged on the company itself.
- **Event registrations find the company.** When someone registers for an
  event and types a company name that matches exactly one of your companies,
  their contact is linked to it.
- **Dates on the charts** are counted per day in UTC.
