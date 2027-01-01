# Attribution

Attribution answers "which campaigns and which touches brought this deal?".
Good Bards gives each touch of a deal a share of the credit, names the source
of the deal, and keeps the figure as it stood when the deal was won or lost.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#deals/attribution){ .md-button }

**Who sees it:** everyone with the **CRM** access sees the attribution of the
deals they can open. The amount of each share shows only to people allowed to
see amounts (see [Who sees the amounts](deals.md#who-sees-the-amounts)).
Changing the credit by hand and changing the settings need the CRM access and
the right to change settings, as for [pipelines](pipelines.md):
administrators, owners and Marketers can; a **Sales** colleague reads the
attribution on the deals, and does not see the settings in the menu.

## Where to find it

Open a deal, then the **Touchpoints** tab. The **Attribution** section sits
above the list of touchpoints (see
[See what led to a deal](deals.md#see-what-led-to-a-deal)).

![The Attribution section of an open deal: Live, the label "No deal contact: the account's contacts", Sourced by Tropika Monthly with Change Primary Campaign, the W-shaped model, and four touches with their positions, share and amount](../../img/screenshots/crm-deal-attribution-live.png)

At the top:

- **Live** while the deal is open: the figure is computed when you open it,
  from the touches up to now.
- **Locked on** a date once the deal is won or lost: the figure as it stood
  when the deal closed. Later clicks, events or calls do not change it.
  Reopen the deal and it is live again.
- **Model**: how the credit is shared (see below). Switch it to compare; this
  changes nothing for anyone else.
- **Sourced by**: the campaign that brought the deal, **Sales** when the first
  touch was a call, meeting or email of your team, **No campaign** when the
  touches belong to no campaign, or **No touch**.

![The same section on a won deal: Locked on Dec 17, 2026, the credit as it stood when the deal closed, Sourced by Tropika Rewards Appreciation Week](../../img/screenshots/crm-deal-attribution-locked.png)

When the deal's type is left out of the attribution (renewals, by default), the
section says so instead, and the deal has no figure. See [Settings](#settings).

![The Attribution section of a renewal: "This deal's type is not attributed in this workspace"](../../img/screenshots/crm-deal-not-attributed.png)

## Which touches count

A touch is what a contact did, as on the Touchpoints tab: an email, post or
message clicked, a form filled, an event registered for or attended, a call,
meeting or email your team logged. A meeting with several contacts is one
touch.

**Met at an event**, logged by hand, by an import or by the Card Scanner (see
[Log the people you met](../audience/adding-contacts.md#log-the-people-you-met)),
is an event touch: it counts for marketing, like an event attended, and gets the
campaign the import was linked to.

**A visit of your website** by a contact you already know is a touch too, for
workspaces with [Website visitors](../audience/website-visitors.md): one touch
per day visited, whatever the number of pages, under the channel **Website**.
It counts for marketing and has no campaign: it shows under "Without a
campaign". It also moves the contact's and its company's last engagement date.

- **Whose touches:** the contacts of the deal. When the deal has none, every
  contact of its company; the section says so. A workspace can choose to
  always read every contact of the company (see [Settings](#settings)).
- **When:** from 365 days before the deal was created (the *lookback*) up to
  the close date, or up to now while the deal is open.
- **Sales touches:** the first call, meeting or email of your team counts.
  The ones after it are part of working the deal, not of bringing it: they
  show greyed, "Not counted".
- Touch types your workspace leaves out never count.

## The four positions

Each counted touch can hold one or more positions:

| Position | The touch |
|---|---|
| **First** | The first touch of the window. |
| **Lead creation** | The last touch before the first of the deal's contacts was added to Good Bards. |
| **Opportunity creation** | The last touch before the deal was created. |
| **Closing** | The last touch before the deal was won or lost. While the deal is open, the latest touch so far. |

## The models

| Model | How the credit is shared |
|---|---|
| **W-shaped** (the default) | 30 % to the first touch, 30 % to the lead creation, 30 % to the opportunity creation, the last 10 % shared by the other touches. When one touch holds two positions, it gets both shares; when a position has no touch, its share goes to the others. |
| **First touch** | Everything to the first touch. |
| **Last touch** | Everything to the closing touch. |
| **Linear** | The same share for every counted touch. |

The shares of a deal always add up to 100 %. The amount column shows each
share applied to the deal's amount.

## Change the credit by hand

Sometimes you know better than the data: a partner introduced the customer, or
a click came from a colleague forwarding an email. Both changes need a note,
which stays with the deal for whoever reads the figure later.

- **Change primary campaign** (next to *Sourced by*): credit the deal's source
  to another campaign among its touches. The shares of the touches do not
  change.
- **Leave this touch out** (the button on a touch): the touch no longer counts
  for this deal, and the other touches share its credit.

**Changes by hand** lists them with who made them, when, and the note.
**Withdraw** one to undo it; it stays in the list, marked as withdrawn.

![Changes by hand: "Left out: Registered for an event, Sep 21, 2026", its note, who made it and who withdrew it, above the deal's touchpoints](../../img/screenshots/crm-deal-changes-by-hand.png)
 A
change on a won or lost deal applies to the figure it closed with, and the
deal stays locked.

## Settings

In CRM, open **Pipelines**, then the **Attribution** tab at the top (the page
reads *CRM › Settings › Attribution*). Only people who can change the CRM
settings see **Pipelines** in the menu.

![The Attribution tab of Pipelines: lookback 365 days, W-shaped shown first, fiscal year starting in January, and the contacts read](../../img/screenshots/crm-attribution-settings.png)

![The rest of the tab: deal types attributed (all but Renewal) and touch types left out (none), with Save](../../img/screenshots/crm-attribution-settings-types.png)

| Setting | What it does |
|---|---|
| **Lookback (days)** | How far before the deal's creation touches count. 1 to 1,095; 365 by default. |
| **Model shown first** | The model the deal pages open on. Changing it recomputes nothing. |
| **Contacts read** | The deal's contacts (the company's when the deal has none), or always every contact of the company. |
| **Deal types attributed** | New business, upsell / cross-sell and deals without a type by default. Renewals are left out: the customer is already won. |
| **Touch types left out** | Touch types that never count, on any deal. |
| **Fiscal year starts in** | The first month of your fiscal year; January by default. **This quarter**, **Last quarter** and **This year** follow it, on the CRM home and in [Reports](reports.md). |

Saving says how many open deals are recomputed; they are, within minutes. Won
and lost deals keep the figure they closed with. Changing the fiscal year
recomputes nothing.

To add up the attribution of many deals (per campaign, per channel, sourced
or influenced), see [Reports](reports.md).

## The deal list and the export

- In the deals **List**, **Columns** → **Sourced by** adds the source of each
  deal: a campaign name, *Sales*, *No campaign*, *No touch*, or "—" for a deal
  whose type is not attributed.

    ![The deals list with the Sourced by column: Tropika Monthly, Mid-Year Home Refresh Sale, Tropika Rewards Appreciation Week, and — for a renewal](../../img/screenshots/crm-deals-sourced-by.png)
- The **Export** has two columns after the customer type: `sourcedBy` (a
  campaign name, `sales`, `no_campaign` or `no_touch`) and `attribution`
  (`counted`, `fallback` when the deal had no contact with touches and the
  company's contacts were read instead, `no_touch`, or empty when the deal's
  type is not attributed). With **Contacts read** set to every contact of the
  company, the deals read that way show `counted`: it is the chosen rule, not
  a fallback.

## Good to know

- **Every night** Good Bards recomputes the open deals with the day's touches,
  and locks the won and lost deals that have no figure yet. The deal page does
  not wait for it: an open deal is always computed when you open it.
- **A member who sees only their own contacts** sees the whole credit of a
  deal, with the contacts outside their scope shown as *Another contact*.
- **A deleted contact** leaves the credit as it was, shown as *Deleted
  contact*. No name or email is kept in the figure.
- **A deleted campaign** keeps its name in a locked figure.
