# Deals

A deal is a piece of business you are working on with a company: a sale, a
sponsorship, a retainer, a licence. It has an amount, owners, the contacts
involved, and a stage that moves through a [pipeline](pipelines.md) until it is
won or lost.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#deals/deals){ .md-button }

**Who sees it:** workspaces with CRM, and in them everyone with the **CRM**
access. Amounts are shown only to people allowed to see them: see
[Who sees the amounts](#who-sees-the-amounts).

## Before you start

- **A deal is always on a company.** The company must exist in your audience
  first. Add it from **Accounts** if needed.
- **Check your pipeline.** A workspace starts with one pipeline, **Sales**:
  Lead, Qualified, Proposal, Negotiation, Won, Lost. To change the stages or
  add another pipeline, see [Pipelines](pipelines.md).

## The board

In CRM, open **Deals** in the menu. The board shows one pipeline, chosen top
left, with one column per stage.

![The deals board: one column per stage, Lead to Lost, each with its count and total, and the deal cards with company, amount, close date and owners](../../img/screenshots/crm-deals-board.png)

- **Each column** shows how many deals it holds and their total, per currency.
- **Each card** shows the deal, its company, its amount, its expected close
  date and its owners. Won deals also show their status, such as
  **Renewal due**.
- **Drag a card** to another column to move the deal to that stage.
- **Won** and **Lost** show only the deals closed in the last 30 days. The
  older ones are in the list.
- A column loads 50 deals; **Show more** loads the next ones.

## The list

Click **List**, next to **Board**, to see every deal of the pipeline, closed or
not.

![The deals list: search, stage, status, owner, deal type and customer type filters, close and end dates, a custom field filter, Export and Columns, above a table of deals with company, stage, status, amount, close date, deal type and customer type](../../img/screenshots/crm-deals-list.png)

- **Search** by deal name, company or external id.
- **Filter** by stage, status, deal type, customer type, owner, close dates or
  end dates, and by each of your own list and yes/no fields. See
  [Custom fields](#custom-fields) and
  [New or existing customer](#new-or-existing-customer-and-the-kind-of-deal).
- **Columns** adds or removes columns, such as the end date, the last update,
  the deal type, the customer type, the campaign that
  [sourced the deal](attribution.md#the-deal-list-and-the-export) or any of
  your own fields.
- Click a column title to sort. The list shows 25 deals a page.
- **Export** downloads the deals of the list as a CSV file. See below.
- **Opened from [Reports](reports.md)**, the list keeps the deals behind the
  number you clicked, such as *Sourced by: Marketing* or *Lost, no reason
  given*. The filter shows as a button next to the others: click its **×** to
  remove it.

![The deals list filtered on a yes/no field, Tax receipt sent: the close-date and end-date filters, Clear, Export and Columns, and one deal with the Endowment and Tax receipt sent columns](../../img/screenshots/crm-deals-list-fields.png)

### Export the list

1. Set the filters and the order you want.
2. Click **Export**.

The file holds every deal that matches, not only the page on the screen, up to
10,000 deals. It opens in Excel or Google Sheets.

- The columns are the name, company, pipeline, stage, status, amount, currency,
  close date, start date, end date, owners, external id, deal type, customer
  type, `sourcedBy` and `attribution` (see
  [Attribution](attribution.md#the-deal-list-and-the-export)), then one column
  for each of your own fields.
- The deal type is written as `new_business`, `renewal` or `expansion` (empty
  when not set), the customer type as `new` or `existing`.
- The column of one of your own fields is headed by the field's key, and a list
  field holds the code of the entry, not its label.
- If you do not see amounts, the file has no amount, no currency and none of
  your amount fields.
- If your workspace limits records to their owner, the file holds the deals you
  own.

## Create a deal

1. Click **New deal**, top right of the board or the list.
2. Give the deal a **Name** and choose its **Company**.
3. Check the **Pipeline** and the **Stage**. A deal can start in any stage,
   **Won** or **Lost** included, for a deal you are recording after the fact.
4. Check the **Deal type** and the **Customer type**. Both are filled in for
   you: see [New or existing customer](#new-or-existing-customer-and-the-kind-of-deal).
5. Optional: the **Amount** and its **Currency**, the **Expected close date**,
   the **Main contact** and the **Owners**.
6. For an agreement with a term (a sponsorship, a licence, a retainer), add its
   **Start date** and **End date**.
7. Optional: fill in **More details**, the fields your workspace added to its
   deals. See [Custom fields](#custom-fields).
8. Click **Create deal**.

![The New deal dialog: name, company, pipeline and stage, amount and currency, expected close date, start and end dates, main contact](../../img/screenshots/crm-deal-new.png)

You become an owner of the deals you create. An administrator can choose other
owners.

!!! tip "New deal from the account"
    The **Deals** card of an account page has its own **New deal** button: the
    company is filled in for you.

## The deal page

Click a deal to open its page.

![A deal page: the stage steps, the status, amount, company, close date, term and owners, the Add task and Delete buttons, and the terms of the agreement](../../img/screenshots/crm-deal-page.png)

- **The stage steps**, at the top: click a stage to move the deal there.
- **The header**: the status, the amount, the company, the expected close date
  (or the date it closed), the term and the owners.
- **Add task** creates a task on the deal. It shows in [Actions](../workspace/actions.md)
  and on the deal's **Tasks** tab.
- **Terms of the agreement** lists each term of a renewed agreement. See
  [Renewals](#renewals).

The page has up to nine tabs.

| Tab | What it holds |
| --- | --- |
| **Details** | Name, company, deal type, customer type, amount, currency, dates and the **External id**: the deal's id in another system, if any. Under them, **More details** holds your workspace's [custom fields](#custom-fields). Change a value, then **Save**. |
| **Payments** | The instalments the customer pays, with their due dates. See [Payments and reminders](#payments-and-reminders). |
| **Contacts** | The people involved, from the deal's company. Star one as the **main contact**, give each a role such as *Decision maker*. |
| **Touchpoints** | Every interaction of the deal's contacts, oldest first. See [See what led to a deal](#see-what-led-to-a-deal). |
| **Marketing content** | The marketing content made for the stage the deal is in. Shown only when that stage is linked to a marketing stage. See [Content for the stage of a deal](#content-for-the-stage-of-a-deal). |
| **Attachments** | The files and written documents of this deal only: the offer, the signed contract, meeting minutes. Shown to people who see amounts. See [Attachments on a deal](#attachments-on-a-deal). |
| **Activities** | Calls, meetings, emails and notes logged on the deal. They also show on the company and its contacts. |
| **Tasks** | The tasks of the deal. |
| **History** | Who changed what, and when: stages, amounts, dates, contacts, payments, attachments, custom fields. |

![The deal's Contacts tab: Hafiz Kumar, starred as main contact, Finance director, and Ethan Mendoza, Decision maker](../../img/screenshots/crm-deal-contacts.png)

## Content for the stage of a deal

The **Marketing content** tab answers "what can I send this customer now?". It lists the
articles, documents, images and videos of the
[Content Repository](../workspace/drive.md#marketing-stage) made for the
marketing stage linked to the deal's sales stage, then the content marked
**Any stage**.

- **The list follows the deal.** Move the deal to another stage and the list
  changes with it.
- **Preview** opens the content without leaving the deal. It is read-only.
- **Copy link** copies a link to the content:
    - for an image, a PDF or a video with public access, the public link,
      which anyone can open;
    - for everything else, a link that opens for a colleague who can see the
      deal.
- Social posts are not listed.

The tab is not shown when the deal's stage has no marketing stage, as for a won
or lost deal. To choose which marketing stage a sales stage points to, see
[Link a stage to a marketing stage](pipelines.md#link-a-stage-to-a-marketing-stage).

!!! tip "To send a file to a customer"
    Make the PDF public in the Content Repository first: see
    [How to share a PDF with a public link](../workspace/drive.md#how-to-share-a-pdf-with-a-public-link).
    The deal's **Copy link** then gives the public link.

## Attachments on a deal

The **Attachments** tab keeps what belongs to one deal: the offer you sent, the
signed contract, a purchase order, the minutes of a meeting. It is one list,
newest first, with who added each item and when.

![The deal's Attachments tab: 3 of 20, the Upload a file and Write a document buttons, and a list with a written document, a Word file and a PDF, each with who added it and when](../../img/screenshots/crm-deal-attachments.png)

It is different from **Marketing content**: marketing content is the same for
every deal in a stage, an attachment belongs to this deal.

### Upload a file

1. Open the deal, then the **Attachments** tab.
2. Click **Upload a file** and choose the file.

- Accepted: PDF, Word, Excel, PowerPoint and images (PNG, JPEG, GIF, WebP).
- A file is 20 MB at most. A deal holds 20 attachments at most, files and
  documents together.
- Click a PDF or an image to see it without leaving the deal. Other files are
  downloaded.
- The pencil renames a file; it keeps its type.

### Write a document

1. Click **Write a document**.
2. Give it a title, write the text, then **Save**.

![The document window: a title, a toolbar for bold, italic, headings and lists, the text, and Save](../../img/screenshots/crm-deal-attachment-document.png)

The editor has headings, bold, italic, lists and links. Click the document in
the list to read or change it. The last save wins: there are no versions.

!!! tip "Short note or document?"
    A short note about a call belongs in the **Activities** tab. Use a written
    document for something longer that you will come back to: meeting minutes,
    a draft proposal.

### Who sees the attachments

An offer holds prices, so attachments follow the amounts: they are seen by
people who can see the deal **and** have the permission **CRM — deal amounts**
(see [Who sees the amounts](#who-sees-the-amounts)). A Marketer does not see
the tab.

- Attachments are **not** in the Content Repository and cannot be found there.
- They have no public link.
- They are not given to the AI as background.

!!! warning "Deleting cannot be undone"
    Anyone who can edit the deal can delete an attachment. Deleting a deal
    deletes its attachments with it.

Each addition, rename and deletion shows in the deal's **History** tab.

## See what led to a deal

The **Touchpoints** tab lists everything the deal's contacts did, oldest
first: the emails they clicked, the posts and messages they clicked, the forms
they filled, the events they registered for or attended, the people your team
met at an event, and the calls, meetings and emails your team logged with them.

![The Touchpoints tab of the Straits Hotels sponsorship: 4 touchpoints, 3 marketing and 1 sales. Hafiz Kumar clicked an email (First touch), registered for and attended the Rewards Styling Hour event, then a call with Hafiz Kumar and Ethan Mendoza (Last touch, Sales outbound)](../../img/screenshots/crm-deal-touchpoints.png)

Each line shows the date, what happened, who, and the campaign or event it
came from. A label gives its channel: **Email**, **Social**, **Messaging**,
**Event**, **Form**, or **Sales outbound** for a call, meeting or email your
team logged. Sales outbound lines are marked in amber; the others are
marketing. **Met at an event**, even logged by your team, is an **Event** line:
see [Log the people you met](../audience/adding-contacts.md#log-the-people-you-met).
A call or meeting with several contacts is one line that names them all.

The first and the last touchpoint are marked **First touch** and
**Last touch**. Hover over a line, or move to it with the keyboard, to see its
details: the contact's email address, the campaign, the tactic, the link that
was clicked with its UTM values, and who logged a call or meeting.

Whose interactions:

- The **contacts of the deal**, when the deal has some.
- When the deal has none, **every contact of its company**. The tab says so.
  Add the people involved on the **Contacts** tab to narrow the list.

Only what a person did counts: emails sent, delivered or opened, and clicks
made by a mail server's security scanner, are left out. A purchase is not a
touchpoint either. This is the same rule as the
[Account Dashboard](dashboard.md), so the figures agree.

!!! note "Corrections show at once"
    Nothing is copied: the tab reads the contacts' interactions as they are
    now. Change the date of a logged meeting and it moves; a click found to
    come from a scanner leaves the list; a deleted contact takes their
    interactions with them.

    Deleting a campaign tactic keeps what people did in it: their clicks,
    forms and registrations stay, without the tactic. Sends and opens of the
    tactic are deleted, as before.

A member who sees only their own contacts sees only their contacts'
touchpoints. The tab shows the 500 most recent; it says so when there are
more.

Above the touchpoints, the **Attribution** section shares the credit of the
deal between its touches and names the campaign that sourced it. See
[Attribution](attribution.md).

## Win or lose a deal

- **To win**, move the deal to the **Won** stage, on the board or on its page.
- **To lose**, move it to **Lost**. Good Bards asks why: the reason is
  optional, and shows on the deal page under **Lost because**.

![The Mark as lost dialog, with the reason "Chose a local supplier, 12% cheaper"](../../img/screenshots/crm-deal-lost.png)

The close date becomes today, unless you had already set it.

![A lost deal's History tab: created by Ada Admin, then moved from Proposal to Lost, with the reason and the close date](../../img/screenshots/crm-deal-history.png)

## Statuses

The stage says where the sale is. The **status** also says where a won
agreement stands, from its dates. Good Bards works it out each time you look:
there is nothing to update by hand.

| Status | When |
| --- | --- |
| **Open** | The deal is in an open stage. |
| **Lost** | The deal is in a lost stage. |
| **Won** | The deal is won and has no start date. |
| **Upcoming** | Won, and its start date is still to come. |
| **Active** | Won, and its term is running. |
| **Renewal due** | Won, and its end date is near: within the pipeline's **renewal notice** (90 days unless changed). |
| **Renewal in progress** | Won, and its renewal deal is open. |
| **Renewed** | Won, and its renewal deal is won too. |
| **Expired** | Won, its end date has passed and it was not renewed. |

Dates are your workspace's dates: a status changes at midnight in your
workspace's time zone.

## Renewals

A renewal is a new deal, for the next term. Each term keeps its own amount,
contacts and history.

1. Open a won deal that has a start and an end date.
2. Click **Renew**.

Good Bards creates the next deal on the same company, with the same contacts,
owners, amount and currency, in the first stage of the pipeline. The next term
starts the day after this one ends and lasts as long. A term in whole months,
such as Feb 1 to Jan 31, renews for the same months.

Work the renewal like any deal. While it is open, the first term reads
**Renewal in progress**; once won, **Renewed**. The **Terms of the agreement**
card, on both deals, lists every term with its dates and status.

![The Terms of the agreement card: Term 1, Feb 1, 2027 to Jan 31, 2028, SGD 12,000.00, Renewal in progress; Term 2, the next year, Open](../../img/screenshots/crm-deal-terms.png)

!!! note "One renewal per deal"
    **Renew** is offered once per term. To renew again next year, renew the
    new term.

## New or existing customer, and the kind of deal

Each deal says whether it is business with a new customer or with one you
already have, and what kind of deal it is. Use them to filter the list, in the
export, and to keep renewals apart from new business.

**Deal type** is one of:

| Deal type | For |
| --- | --- |
| **New business** | A first sale to this company. |
| **Renewal** | The next term of an agreement. |
| **Upsell / cross-sell** | More, or something else, for a customer you already have. |

It can also stay **Not set**. In the **New deal** dialog it is suggested for
you: **New business** for a new customer, **Upsell / cross-sell** for an
existing one. Change it if it is wrong.

A deal made with **Renew** is a **Renewal** and stays one: its type cannot be
changed. A renewal you record by hand, because the earlier term is not in Good
Bards, can be set to **Renewal** like any other type.

**Customer type** is **New customer** or **Existing customer**. Good Bards works
it out: a customer is existing when the company already has a won deal, closed
before this one. A renewal is an existing customer, unless you set the
customer type yourself.

- **Automatic** shows what Good Bards found, for example *Automatic (New
  customer)*.
- Choose **New customer** or **Existing customer** to set it yourself, then
  **Automatic** to give it back to Good Bards.
- When you add older won deals later, for example from an import, the deals
  that came after them turn to **Existing customer** by themselves.

Each change of either field shows on the deal's **History** tab.

!!! tip "Your own categories"
    To record *what* was sold, such as *Services only* or *Training only*, add a
    list field to your deals, for example **Offering**. See
    [Custom fields](#custom-fields).

## Payments and reminders

A deal paid in several instalments, such as a sponsorship in three tranches,
keeps its schedule on the **Payments** tab.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#deals/payments){ .md-button }

### Record the schedule

1. Open the deal, then its **Payments** tab.
2. Click **Add line**, then give the **Due date** and the **Amount**. The
   amount is in the deal's currency. A **Note**, such as *Tranche 2 of 3*, is
   optional.
3. Repeat for each instalment. A deal holds up to 24 lines.
4. Click **Save**.

When a payment arrives, click **Mark received** on its line, check the date,
then **Save**. The date cannot be later than today.

### What each line shows

| Status | When |
| --- | --- |
| **Upcoming** | Not received, and the due date is today or later. |
| **Late** | Not received, and the due date has passed. |
| **Received on** *date* | You marked it received. |

Good Bards works the status out each time you look, on your workspace's date.

Under the lines, the totals show what is **Received**, what is **Outstanding**
(the deal's amount minus what is received) and what is **Late**. When the lines
do not add up to the deal's amount, the page also reads
**Scheduled** *X* **of** *Y*, so you can see the gap. Nothing is refused: fix
the lines or the amount when you are ready.

### Reminders

Good Bards creates a task for the deal's first owner, on the day:

| Reminder | When | The task reads |
| --- | --- | --- |
| **Renewal** | A won deal reaches its pipeline's **renewal notice**, such as 90 days before its end date. | *Renewal due in 90 days: deal name* |
| **Second renewal reminder** | The deal reaches the pipeline's **second reminder**, such as 45 days before the end. Only for pipelines that set one. | *Renewal due in 45 days: deal name* |
| **Late payment** | A line of a won deal is not received the day after its due date. | *Payment late since date: deal name* |

- The task shows on the deal's **Tasks** tab and in
  [Actions](../workspace/actions.md). Its owner gets the usual "task due
  today" email at 08:00 in their own time zone.
- Each reminder is created once. Marking the payment received, or renewing
  the deal, stops the ones that have not been created yet.
- A deal that is renewed, or whose renewal is open, gets no renewal reminder.
- A deal without an owner gets no reminder.

To choose the days, see [Pipelines](pipelines.md#set-up-a-pipeline).

!!! note "Who can change the schedule"
    Changing the schedule needs the permission **CRM — deal amounts**. A
    colleague without it sees the due dates and the status of each line, but no
    amount and no total, and cannot edit the lines.

## Custom fields

Every team keeps a few facts of its own on its deals: a contract type, a
region, a product line, a budget split. Add them once as **deal fields**; they
then show on every deal of the workspace.

### Add a field

1. In CRM, open **Pipelines** in the menu, then the **Deal fields** tab.

    ![The Deal fields tab: two fields, Endowment, a number marked Amount, and Tax receipt sent, a yes/no field, with the Add Field button](../../img/screenshots/crm-deal-fields.png)

2. Click **Add Field**.
3. Give it a **name** and choose its **type**:

    | Type | What it holds |
    | --- | --- |
    | **Text** | A free text |
    | **Number** | A number. Tick **This is an amount** for money |
    | **Date** | A day |
    | **Boolean** | Yes or no |
    | **Select** | One entry of a list of values. Create the list first in the **Reference Lists** tab |

4. Tick **Allow multiple values** if a deal can hold several values.
5. Save.

Only an **administrator** or the **owner** of the workspace adds, changes or
deletes a field, as for the custom fields of contacts and companies. Everyone
with the CRM access fills them in on the deals they can edit.

### Use the fields

- **On a deal**: the **Details** tab, and the **New deal** dialog, show the
  fields under **More details**. Fill them in, then **Save**.

    ![More details on a deal: Endowment (SGD) with 250, and Tax receipt sent switched to Yes](../../img/screenshots/crm-deal-more-details.png)

- **In the list**: **Columns** offers every field as a column. Each list field
  and each yes/no field also has its own filter: tick one or more values to
  keep the deals that have one of them.
- **In the history**: each change of a value is one line, with the name of the
  field.
- **On a renewal**: **Renew** copies the values to the new term.

### Amount fields

A number field marked **This is an amount** is money: it is shown in the
deal's currency. Like the deal's amount, it needs the permission
**CRM — deal amounts**: without it, a colleague does not see the field, on the
deal, in the list or in the history. See [Who sees the amounts](#who-sees-the-amounts).

### Good to know

- **Deleting a field deletes its values** on every deal of the workspace. The
  history keeps the past changes.
- Deal fields are separate from the custom fields of contacts and companies:
  they are not listed in Audience, and a deal field cannot be shared with
  contacts or companies.
- The board does not show custom fields; the list does not sort by them.

## Deals on accounts and contacts

The page of an [account](accounts.md) and the CRM page of a
[contact](contacts.md) both have a **Deals** card: their deals, newest first,
with stage, amount and status. It shows up to 50 deals.

![The Deals card of the Straits Hotels account: the 2027 sponsorship, Renewal in progress, and its renewal, Open](../../img/screenshots/crm-account-deals.png)

## Delete a deal

Click **Delete** on the deal page. The deal goes with its contacts, its stage
history, its change history, its tasks and its attachments. Its activities stay on the company
and its contacts. This cannot be undone.

- An **open** deal can be deleted by anyone who can edit deals.
- A **won** or **lost** deal can be deleted by an administrator only.

## Who sees the amounts

Amounts need the permission **CRM — deal amounts**. Without it, a colleague
sees the deals, but no amount, no total and no currency, none of the
[custom fields](#custom-fields) marked as an amount, and no
[attachment](#attachments-on-a-deal).

| Role | Deals | Amounts |
| --- | --- | --- |
| **Sales** | ✓ | ✓ |
| **Marketer** | ✓ | – |
| **Administrator**, **Owner** | ✓ | ✓ |

To show amounts to a Marketer, give them a role that has **CRM — deal amounts**.
See [Users, roles & permissions](../settings/users-roles.md).

## Good to know

- **Contact ownership applies.** If your workspace limits contacts to their
  owner, a Sales colleague sees only the deals they own. Seeing a company does
  not show its deals.
- **A company with deals cannot be deleted.** Delete or move its deals first.
- **Amounts are per deal currency.** Totals are shown per currency, never
  converted.
