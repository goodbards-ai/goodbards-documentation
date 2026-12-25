# Exporting data

Download a list as a file, in CSV or Excel, with only the columns you need.

## What it's for

You sometimes need a list outside GoodBards: a report in Excel, a file for a
partner, a check of your data. Every list that has an **Export** button works
the same way: you choose the file format and the columns, and the file is
downloaded.

## Where you can export

| List | Where |
|---|---|
| Contacts | **Audience → Contacts**, **Export** |
| Companies | **Audience → Companies**, **Export** |
| The contacts of a segment | The segment page, **Export** in the contact list |
| The members of a mailing list | The mailing list page, **Export** |
| The companies of a company segment | The company segment page, **Export** in the company list |
| Deals | **CRM → Deals**, **Export** (the deals of the list, with its filters) |
| Event registrations | The event page: **Export attendees** in the header menu or on the Overview |
| Form answers | The form's **Submissions** page, and the survey results of an event: **Export** |

## How to export a list

1. Choose **Export**.

    ![The contact list with the Export button at the top right, next to Add Contact](../../img/screenshots/export-contacts-button.png)

2. Choose the **File format**:
    - **CSV**: opens everywhere, and can be imported into another tool.
    - **Excel (.xlsx)**: numbers and dates are real numbers and dates, ready to
      sort and to sum.
3. Choose the **Columns**. Every column is ticked when the window opens. Untick
   the ones you do not want, or use **Clear all** and tick the few you need.
   Columns are grouped: the standard fields, then your custom fields, then the
   answers of a form.

    ![The Export to a file window: File format with CSV and Excel, then the columns, all ticked, with Select All and Clear All](../../img/screenshots/export-window.png){ width="40%" }

4. Choose **Export**. The file is downloaded by your browser.

On a segment or a mailing list, **Export** is above the list of its members:

![The Contact List of a segment page with its Export button](../../img/screenshots/export-segment-button.png)

The column names are the ones written in the first row of the file.

## Save a selection for the next export

When you export the same columns regularly, for example a monthly file for a
partner, save them once. This is available on the exports of contacts,
companies and deals, and on the segments and mailing lists made of them.

1. In the export window, tick the columns and choose the file format.
2. Type a name next to **Save selection**, for example `Monthly partner file`,
   and choose **Save selection**.
3. The next time, choose it under **Use a saved selection**: its columns are
   ticked and its file format is chosen. You can still tick or untick a column
   before you export.

    ![The export window with the saved selection Monthly partner file chosen: five columns ticked, Excel chosen, and the pencil and bin next to its name](../../img/screenshots/export-saved-selection.png){ width="40%" }

A selection is never applied by itself: every column is ticked when the window
opens, until you choose one. When a selection names a column that no longer
exists, such as a custom field deleted since, the window says which one and
exports the others.

Next to **Use a saved selection**, the pencil renames the chosen selection and
the bin deletes it. Saving under a name that already exists replaces that
selection.

Saved selections are shared in your workspace. Everyone who can open a list can
use its selections; saving, renaming and deleting one needs the right to
change that list (Audience for contacts and companies, CRM for deals). The
selections of contacts, of companies and of deals are separate.

## Exporting a mailing list

The file of a mailing list holds **every member**, whatever its status. Its
first column, `mailingListStatus`, says where each member stands in this list:
`subscribed`, `unsubscribed` or `pending`. Filter on it in your spreadsheet to
keep the people who may still receive what the list sends.

## Good to know

- **Nothing is remembered unless you save it.** Every column is ticked again
  the next time. A file never misses a column unless you unticked it, or chose
  a saved selection, just before.
- **The order of the columns** is always the same, whatever the order you tick
  them in.
- **Dates** are written in the time zone of your workspace: `2026-12-25` for a
  day, `2026-12-25 14:30` for a date and time.
- **You export what you can see.** Contacts and companies you do not own, and
  fields you are not allowed to read, are left out or masked as on the screen.
- **A value that starts with `=`, `+`, `-` or `@`** is written with an
  apostrophe in front in a CSV file (`'+65 9123 4567`), so that a spreadsheet
  does not run it as a formula. The contact import removes it again.
- **A list of more than 100,000 rows** is not exported (10,000 for deals).
- A CSV file is in UTF-8: accents and Asian scripts open correctly in Excel.
