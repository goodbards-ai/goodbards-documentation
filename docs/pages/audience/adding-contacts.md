# Adding contacts

Bring people into your audience: one at a time, from a spreadsheet, or from a
business card.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#audience/import){ .md-button }

## What it's for

Most contacts arrive on their own, from your forms, events and chatbot. The rest
you add yourself: the list from a trade show, a client's customer file, the cards
you collected at a meeting. Each way below creates proper contacts, with their
consent and where they came from recorded.

## Before you start

- The **Access sensitive data** permission. Without it, **Add Contact** and
  **Bulk Add Contacts** are greyed out. Importing also requires being an
  administrator. Ask an administrator to give it to you under **Tenant Settings
  → Security**; see
  [Additional permissions](../settings/users-roles.md#additional-permissions).
- Your company's **privacy statement**, under **Brand & Context → General
  Information → Privacy Statements**. Every import is linked to the statement the
  people agreed to.

## How to add one contact

1. In the sidebar, choose **Audience → Contacts**.
2. On the **Details List** tab, choose **Add Contact** and fill in the form.
   Only the **Email Address** is required; the **Customer Code** is filled in
   for you.

    ![The Create Contact form, Personal Details: Customer Code, first and last name, date of birth, email addresses, phone numbers, country, state, city, street, postal code and timezone](../../img/screenshots/contact-create.png)

## How to import a spreadsheet

!!! warning "Only import people who agreed to hear from you"
    Set the **Default Status** to match what they agreed to: choose
    **Subscribed** only for people who gave marketing consent. Under
    Singapore's PDPA and similar laws, consent cannot be assumed.

1. In the sidebar, choose **Audience → Contacts**, open the **Import Jobs**
   tab, then choose **Bulk Add Contacts → From a CSV file**.
2. Choose **Download Template** and put your contacts in it, one per row. The
   columns and the values they accept are explained in
   [Contacts → Prepare your CSV file](contacts.md#prepare-your-csv-file).
3. Upload the file, give the import a **Title**, and choose:
    - **Choose Conflict Action**: what to do when an email address already exists
      (for example **Ignore** it).
    - **Default Status**: the status of the imported contacts.

    ![Bulk Add Contacts: Download Template, the CSV upload area, Title, Choose Conflict Action and Default Status](../../img/screenshots/contacts-bulk-add.png)

4. With the CRM, you can also record that you met these people: see
   [Log the people you met](#log-the-people-you-met).
5. Under **Additional Details**, say where the contacts come from (a campaign and
   tactic, or another source), add **Tags** and **Owners**, and pick the
   **Privacy Statement** they agreed to. Choose **Upload**.
6. The job appears on the **Import Jobs** tab as **READY TO START**. Check the
   job, then choose **Start** and confirm with **Start import**.
7. When the job shows **COMPLETED**, your contacts are in. If it shows
   **INCOMPLETE**, open it with **View** and choose **Download logs** to see
   which rows were rejected and why. See
   [Import Jobs](contacts.md#import-jobs).

!!! info "Nothing is imported until you choose Start"
    Uploading only creates the job, so you can check it before any contact is
    added.

## How to import from Pipedrive

Once Pipedrive is connected (see [Pipedrive](../settings/connectors/pipedrive.md)),
**Bulk Add Contacts → From Pipedrive** imports your Pipedrive contacts directly,
with the same choices as a spreadsheet: conflict action, default status, tags
and privacy statement. Until Pipedrive is connected, the option shows as **Not
connected**.

## How to scan a business card

1. In the sidebar, choose **Audience → Contacts**, then the **Card Scanner** tab.
2. Choose **Take Photo**, or **Choose File** for a picture you already have.
3. GoodBards reads the card and fills in the **Contact Information**. Check it,
   correct anything misread, and save.

![The Card Scanner: Scan Name Card with Choose File and Take Photo on the left, and the contact information to check on the right](../../img/screenshots/contacts-card-scanner.png)

## Log the people you met

When your workspace has the CRM and your role can open it, the import page and
the Card Scanner show a **Log an interaction** card. Use it after a trade show
or a day of meetings, so each person's history says you met them, and when.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#crm/interactions){ .md-button }

1. Turn on **Log an interaction for each contact**.
2. Choose the **Type**: **Met at an event**, **Meeting** or **Call**.
3. Set the **Date and time**. It starts at now.

    ![The Log an interaction card: the switch turned on, its explanation, the type Met at an event and the date and time](../../img/screenshots/contacts-import-interaction.png)

Each contact then gets this interaction in its
[activity log](activity-log.md), under your name: new contacts and those already
in your audience alike. On an import, the text of the interaction is the
import's **Title**, or the file name when there is no title. Where your
workspace also has Marketing OS, the interaction is linked to the campaign and
tactic you chose under **Additional Details**, so an event gets the credit on
the [deals](../crm/deals.md) it leads to. On the Card Scanner, the switch and
the type are kept for your next scans; the date starts at now each time.

![The Log an interaction card on the Card Scanner, under the scanned card: the switch on, Met at an event, and the date and time](../../img/screenshots/contacts-scan-interaction.png){ width="50%" }

!!! info "A file imported twice is logged once"
    Importing the same file again, with the same type and date, adds no second
    interaction. A row with its own `engagementDate` uses that date instead of
    the one on the form.

## Good to know

- **The conflict action handles existing contacts.** It decides what happens to a
  row whose contact is already in your audience.

!!! tip "Tag every import"
    A tag such as `trade-show-2026` lets you find, segment and follow up that
    group later.

---

*Still stuck? [Contact support](../contact.md).*
