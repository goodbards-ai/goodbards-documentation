# Companies

The organisations your contacts work for, and how complete your picture of them
is.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#audience/contacts){ .md-button }

## What it's for

In B2B marketing the company matters as much as the person. Several contacts may
work at the same organisation, and a decision usually involves more than one of
them.

Companies group your contacts by the organisation they belong to, so you can see
account-level activity rather than isolated individuals.

## How to read the Companies home

In the sidebar, choose **Audience → Companies**. The page opens on **Home**,
which summarises your data rather than listing organisations.

![The Companies home tab: 60 companies, 3 without a main contact, 263 linked contacts, and the Company Readiness charts for database count, growth, profile completeness and industries](../../img/screenshots/companies.png)

**Total Companies**, top left, shows how many organisations you hold.

**Data quality**, next to it, is your clean-up list for accounts. Each tile
counts the companies that need attention, with their share of the total; hover
it to read what it checks, and choose it to open the list filtered to those
companies:

- **No contacts**: organisations nobody at your company can reach. Add or link
  a contact.
- **Under 5 contacts**: accounts below the number of contacts you aim for. On
  the filtered list, change the number in the filter chip above the table to
  use your own target.

In the **Details List**, the **Contacts** column shows how many contacts each
company has; sort on it to see the thinnest accounts first.

!!! tip "Ask the assistant instead"
    The assistant in the top bar answers the same questions in plain words, for
    example *companies with fewer than 5 contacts* or *top 10 companies by
    clicks in the last 30 days*. See
    [Asking the assistant](contacts.md#asking-the-assistant).

## Database Health

The charts below score how complete your data is:

- **Company Database Count**: how it has grown.
- **New Companies & Growth**: the rate of growth.
- **Profile Completeness**: the percentage of fields filled in. Low
  completeness limits how well you can segment.
- **Distribution by Industry**: which sectors you hold. Companies with no
  industry set show as *Unknown*.
- **Distribution by Company Size**: the spread from small to large.

The letter badge beside **Database Health** grades your data overall, and the
small line next to it shows the score over the last 90 days. Treat a low grade
as a prompt to fill in missing fields rather than a problem with the platform.
**Engagement**, further down, grades how much your accounts interact with you.

## How to add a company

1. On the **Details List** tab, choose **Add Company** and fill in the form.
2. Link contacts to it from the company field of each contact.

## A company's page

Choose a company's code in the **Details List** to open its page.

![A company's page: Straits Hotels, Active, with About, Company Details (code, annual revenue, employees, timezone), the timeline, social links and legal information](../../img/screenshots/company-record.png){ width="80%" }

| Section | What it shows |
| --- | --- |
| **About** and **Company Details** | The description, code, annual revenue, employees and timezone. |
| **Location** | Country, city and address. |
| **Custom Fields** | Your own company fields, such as a gifting budget. |
| **Timeline** | Owners, and when the record was created and last updated. |
| **Social Links** and **Legal Information** | Social profiles, registration number and legal entity type. |
| **Contact List** | The people who work there, with their status, and which one is marked as the **main recipient**. |

![The company's Contact List: code, name, email, status, last update and main recipient](../../img/screenshots/company-contacts.png)

Choose **Edit Company** to change the details.

## Groups and subsidiaries

A company can belong to another one: a hotel to its group, a branch to its head
office.

1. Choose **Edit Company**.
2. Under **Parent company**, search and pick the group. Use the **×** to remove
   it.
3. Choose **Save Company**.

The company's page then shows **Part of:** with a link to the group, and the
group's page lists its **Subsidiaries**. A group can hold up to ten levels; a
company cannot be the parent of its own parent. Deleting a group keeps its
subsidiaries, with no parent.

## The company code

Each company code is unique in your workspace. Use it to hold the id the
company has in another system, such as your CRM, so the two can be matched.
Saving a code another company already uses is refused.

## How to export your companies

On the **Details List** tab, choose **Export**. You get a CSV file that opens in
Excel: code, name, parent company, the details, owners, the number of contacts,
and your custom fields. If you only see your own companies, the file holds only
those.

## The other tabs

| Tab | What it holds |
| --- | --- |
| **Details List** | All your companies, with owners; assign owners in bulk with **Assign Owners**. |
| **Segments** | Saved filters over companies, for example *hotels in Singapore*. |
| **Custom Fields** | Your own company fields. Same as for contacts: see [Custom Fields](contacts.md#custom-fields). |
| **Custom Lists** | The value lists for Select fields. See [Custom Lists](contacts.md#custom-lists). |

## Good to know

- **Unknown industry limits targeting.** You cannot segment by a field you have
  not filled in.
- **Nominate a main contact.** It is who the platform treats as your route into
  that organisation.
- **A company with deals cannot be deleted.** In a workspace with CRM, deleting
  a company that has deals, open, won or lost, is refused with the number of
  deals. Delete them, or move them to another company, first. See
  [Deals](../crm/deals.md).

!!! note "Unlinked contacts do not count"
    A contact who is not linked to a company cannot be counted towards the
    account they work for.

---

*Still stuck? [Contact support](../contact.md).*
