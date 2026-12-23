# Reports

**CRM → Reports** answers "what did our campaigns and events bring?" and "how
far can we trust the answer?". It reads the [attribution](attribution.md) of
every deal of a period and adds it up.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#deals/reports){ .md-button }

**Who sees it:** everyone with the **CRM** access. Each person counts the deals
they can open: a **Sales** colleague who sees only their own deals sees their
own figures. Amounts, costs and returns show only to people allowed to see
amounts (see [Who sees the amounts](deals.md#who-sees-the-amounts)); the others
see the counts and the win rates.

## Choose what you look at

![The Reports page: the Campaigns, Sourced & influenced, Event impact and Data quality tabs, the period, model, comparison and owner choices, and the Campaigns report with one line per campaign](../../img/screenshots/crm-reports-campaigns.png)

The bar above the reports:

| Choice | What it does |
|---|---|
| **Period** | **Last 3 months**, **This quarter**, **Last quarter**, **This year** or **Custom dates**. A deal belongs to the period by its close date: the day it was won or lost, or the expected close date while it is open. Quarters and years follow your [fiscal year](attribution.md#settings). |
| **Model** | How the credit is shared, as on a deal page. **Workspace model** is the one set in the attribution settings. *Campaigns* tab only. |
| **Compare with** | A second model, shown in two more columns, each with its difference from the first model. *Campaigns* tab only. |
| **Currency** | Shown when your deals use several currencies and you see amounts; not on *Data quality*. Nothing is converted: each report is in one currency and says how many deals in other currencies it left out. |
| **Pipeline** | When you have several. |
| **Owner** | The deals of one colleague. Not shown when you see only your own deals. |

Your choices are part of the page's address: bookmark it or send it to a
colleague, and the same report opens.

The *Campaigns*, *Sourced & influenced* and *Event impact* tabs have a **CSV**
button: the report as you see it, with the same choices. *Data quality* has
none: its links open the deals themselves, which the deal list exports.

## Campaigns

One line per campaign that touched a deal of the period:

| Column | What it counts |
|---|---|
| **Sourced** | Deals this campaign started: their source is the campaign, from the first touch or set by hand. |
| **Influenced** | Deals with at least one counted touch of the campaign. |
| **Won** | The influenced deals that are won. |
| **Pipeline** | The campaign's share of the open deals, under the model. |
| **Revenue** | The campaign's share of the won deals, under the model. |
| **Cost** | The cost lines of the campaign dated in the period, in the report's currency. |
| **Return** | Revenue divided by cost: **5×** means 5 for every 1 spent. |

**Without a campaign** gathers the touches that belong to no campaign, such as
the calls and meetings of your team. It is always the last line. Point at a
campaign's name to see its tactics.

With **Compare with** set, two more columns give the pipeline and the revenue
under the second model, and under each figure its difference from the first:

![The Campaigns report compared with First touch: Pipeline (First touch) and Revenue (First touch) columns, each figure with its difference, for example SGD 62,000.00 and +SGD 35,428.60 for Tropika Monthly](../../img/screenshots/crm-reports-compare.png)

- **Group by → By channel** gives the same figures per channel (email, social,
  event, form, sales outbound…). A channel has no cost.

    ![The report grouped by channel: Event, Email and Sales outbound, each with sourced, influenced and won deals, pipeline and revenue](../../img/screenshots/crm-reports-by-channel.png)

- **Events only** counts the event touches alone: registrations, attendance and
  people met at an event.

### Enter what a campaign cost

Good Bards does not know what you spent. Enter it once, line by line, and the
return follows.

1. In the **Cost** column, click the amount, or **Add a cost**.
2. Enter the **Day**, what it was **for** (optional), the **Amount** and the
   **Currency**.
3. Click **Add**.

![The Costs of Tropika Rewards Appreciation Week window: one line, Venue, SGD 2,000.00, with its day and who entered it, and the form to add another line: Day, What for, Amount, Currency](../../img/screenshots/crm-reports-costs.png){ width="60%" }

The pencil changes a line, the bin deletes it. A report counts only the lines
dated in its period and in its currency.

**Who can change costs:** people who see deal amounts and can also change the
CRM settings (pipelines and attribution), usually administrators and owners.
Everyone who sees amounts reads them; people who do not see amounts see no
costs and no return.

## Sourced & influenced

The deals of the period in four groups, with their win rate (won out of won and
lost), pipeline and revenue:

| Group | The deal |
|---|---|
| **Marketing** | Its first touch was a campaign or another marketing touch. |
| **Sales, influenced by marketing** | Your team started it, and marketing touched it on the way. |
| **Sales** | Only calls, meetings and emails of your team. |
| **No touch** | Nothing logged for its contacts. |

![The Sourced & influenced tab: Marketing with 2 deals, 1 won, a 100% win rate, SGD 62,000.00 of pipeline and SGD 12,000.00 of revenue; the three other groups empty](../../img/screenshots/crm-reports-sourced.png)

Click a number of deals to open those deals in the [deal list](deals.md). The
list shows every currency and every owner: it can hold more deals than the
report when you chose a currency or an owner.

## Event impact

The deals won or lost in the period, side by side: those with a counted event
touch and the others. For each side, the number of deals, how many were won,
the win rate, the average won amount and the average number of days from the
deal's creation to its win.

![The Event impact tab: deals closed, won, win rate, average won amount and average days to win, with an event and without](../../img/screenshots/crm-reports-event-impact.png)

!!! note "A comparison, not a proof"
    Deals that reach an event may already be the more promising ones. A higher
    win rate with an event says the two go together, not that the event alone
    made the difference.

## Data quality

How much of the period's attribution rests on complete data. Each line shows a
count, its share, and a link that opens the [deal list](deals.md) on the deals
concerned:

![The Data quality tab: six lines, each with a bar, a count such as 1 / 6 and its share, and Open the deals or Open the campaigns](../../img/screenshots/crm-reports-data-quality.png)

| Line | What it tells you |
|---|---|
| **Credited through the deal's own contacts** | The most precise case. |
| **Credited through the account's contacts** | The deal had no contact with touches, so the contacts of its company were read. Add the people you deal with to the deal. |
| **No touch at all** | Nothing is logged for these deals' contacts. |
| **Not attributed** | Their deal type is left out in the [attribution settings](attribution.md#settings), renewals by default. |
| **Lost deals with a reason** | The link opens the lost deals with no reason yet. |
| **Campaigns with a cost** | Campaigns credited in the period with at least one cost line. The link opens the *Campaigns* tab. |

The deal list shows one pipeline at a time: choose a pipeline in the bar first
when you have several.

## Good to know

- **The figures are always current**: each report is computed when you open
  it, from the attribution of each deal. A won or lost deal counts with the
  figure it closed with.
- **A deal changes period** when its close date moves: an open deal whose
  expected close date is pushed to next quarter leaves this quarter's report.
- **Several currencies:** the report opens on the currency most of your deals
  use. Choose another in **Currency** to see the rest.
