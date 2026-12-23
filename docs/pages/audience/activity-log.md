# Activity log

Calls, meetings, emails and notes your team records on a contact or a company,
kept in one history with everything GoodBards already tracks.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#crm/interactions){ .md-button }

## What it's for

Campaigns tell you what a person opened and clicked. They do not tell you that
a colleague called them yesterday, or what was agreed in last month's meeting.
The activity log keeps that in the same place, so anyone on your team can open a
contact or a company and see the whole story before they get in touch.

Logging an activity does not change a contact's score: the score keeps
measuring what the person did, not what your team did.

## Before you start

- A [contact](contacts.md) or a [company](companies.md) to log the activity on.
- A role that can edit the Audience module.

## How to log an activity

1. Open a contact's page or a company's page and choose **Log activity** at the
   top right.
2. Choose the **Type**: **Call**, **Meeting**, **Met at an event**, **Email** or
   **Note**.

    ![The Log activity dialog: the four types with Meeting selected, the date and time, the details, the company and the contacts](../../img/screenshots/activity-log-dialog.png){ width="40%" }

3. Set the **Date and time**. It starts at now and can be in the past, for a
   call you log the day after. A note has no date to set: it keeps the moment
   you write it.
4. Write the **Details**: what was said or agreed.
5. Check the **Company** and the **Contacts**. A meeting with three people is
   one activity with three contacts, and it shows on each of their pages. From a
   company's page, its contacts are offered first; search to add anyone else.
6. Choose **Save**.

## How to read the history

The **History** card is at the bottom of the contact's page and of the
company's page, newest first.

![The History card of a company: a meeting with its time, who logged it, the details and the two contacts it was with](../../img/screenshots/activity-log-history.png)

- On a contact, it shows the activities next to the engagement GoodBards
  records by itself: emails opened, links clicked, forms sent, events attended.
- On a company, it shows the activities logged on the company and on its
  contacts' meetings with it.
- Each activity shows who logged it, the other people it was with, and the
  company.

!!! info "Notes you already had"
    The notes written on contacts before the activity log are in the history,
    as notes. Nothing was lost, and **Contact Notes** on the edit page still
    works.

## How to change or delete an activity

1. In the **History** card, choose the **⋮** menu next to the activity.
2. Choose **Edit** to change it, or **Delete** and confirm.

!!! warning "Deleting removes it everywhere"
    An activity logged with several contacts is one activity. Deleting it
    removes it from every contact and from the company.

## Who changed what

The **History** card has two tabs. **Activity** is what is described above.
**Changes** lists every change to the contact's or the company's fields, newest
first: the field, the old value struck through, the new value, who made it, and
where it came from.

| Where it came from | Meaning |
| --- | --- |
| **In the app** | Someone edited the record |
| **Import** | A CSV import, by the person who ran it |
| **Form** or **Event** | A form or an event registration filled an empty field |
| **Automation** | An automation step, with the automation's name |
| **Email** | A bounce, a complaint or an unsubscribe changed the status |
| **API** or **Agent** | A connected tool, or Claude through GoodBards |
| **System** | GoodBards itself, for example when a user is removed |

The line under the name, at the top of the page, says when the record was last
changed and by whom.

!!! info "From the day it was switched on"
    Changes are recorded from 2026-12 onwards, and kept for 24 months. A
    colleague who cannot see sensitive data sees that a phone or an email
    changed, with the values masked. Deleting a contact or a company deletes
    its changes too.

## Who can do what

| | Who |
|---|---|
| Log an activity | Anyone who can edit Audience and can see the contact or the company |
| Edit or delete a call, a meeting or an email | The person who logged it, or an administrator |
| Edit or delete a note | Anyone who can edit the contact |

When [contact ownership](../settings/users-roles.md#contact-ownership) is on, a
colleague who cannot see one of the contacts of a meeting sees the meeting with
"and 1 other" in place of the name.

## Good to know

- Deleting a contact removes the activities that were only about them. A
  meeting that also involved a colleague of theirs, or their company, stays.
- An activity can only be turned into another of the dated types: a call into a
  meeting, a met at an event or an email. A note stays a note.
- A contact import or the Card Scanner can log one for each contact at once: see
  [Log the people you met](adding-contacts.md#log-the-people-you-met).
