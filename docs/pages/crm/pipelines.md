# Pipelines

A pipeline is the sequence of stages your [deals](deals.md) move through, from
the first conversation to won or lost. Use one pipeline per way of selling: new
business, sponsorships, renewals, partnerships.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#deals/pipelines){ .md-button }

**Who sees it:** everyone with the **CRM** access sees the pipelines. Changing
them needs the CRM access and the right to change settings: administrators,
owners and Marketers can; a **Sales** colleague moves deals but does not change
the stages for everyone.

## Before you start

Every workspace starts with one pipeline, **Sales**:

| Stage | Kind |
| --- | --- |
| Lead, Qualified, Proposal, Negotiation | Open |
| Won | Won |
| Lost | Lost |

Its names show in each user's language until someone renames them. If it suits
you, you only need to choose its currency.

## Open the pipelines

In CRM, open **Pipelines** in the menu, or click **Pipelines** above the deals
board. Each pipeline has a tab. Both entries show only to people who can change
the pipelines.

The page has three tabs at the top:

- **Pipelines**, described here;
- **Deal fields**, where you add your own fields to the deals. See
  [Custom fields](deals.md#custom-fields);
- **Attribution**, how the credit of a deal is shared, and your fiscal year.
  See [Attribution settings](attribution.md#settings).

![The Pipelines page: the Pipelines, Deal fields and Attribution tabs, then the Sales pipeline with its name, its default currency, SGD, its renewal notice, 90 days, and the optional second reminder](../../img/screenshots/crm-pipelines.png)

## Set up a pipeline

| Setting | What it does |
| --- | --- |
| **Name** | Leave it empty to keep the default name, shown in each user's language. |
| **Default currency** | New deals of this pipeline start in it. Each deal can still use another currency. |
| **Renewal notice (days)** | How long before a won deal ends it reads **Renewal due**. 90 unless you change it; 0 to 730. On that day the deal's owner also gets a reminder task. |
| **Second reminder (days before the end)** | Optional. A second reminder task for the owner, closer to the end than the renewal notice: 45 for a notice of 90, for example. **None** removes it. |

Change a value, then click **Save**.

The reminders are tasks on the deal. See
[Payments and reminders](deals.md#payments-and-reminders).

!!! warning "Choose the currency first"
    Until the pipeline has a default currency, the page shows a reminder, and
    the first new deal asks for one.

## Stages

Stages sit in three columns, by kind:

- **Open:** the deal is in progress. They appear in this order on the board.
- **Won:** moving a deal here closes it as won.
- **Lost:** moving a deal here closes it as lost, and asks why.

![The stages of the Sales pipeline: Lead, Qualified, Proposal and Negotiation in Open, Won in Won, Lost in Lost, with Add a stage below](../../img/screenshots/crm-pipeline-stages.png)

- **To add a stage**, type its name under **Add a stage**, choose its kind,
  then click **Add**.
- **To reorder**, drag a stage by its handle, within its column.
- **For the other actions**, click **⋯** on the stage.

![The actions of a stage: Rename, Make it a won stage, Make it a lost stage, Retire, Delete](../../img/screenshots/crm-pipeline-stage-actions.png)

| Action | What it does |
| --- | --- |
| **Rename** | Changes the name for everyone. |
| **Make it an open / won / lost stage** | Moves the stage to another kind. |
| **Retire** | Removes the stage from the board and from the stage lists. Deals already in it keep it until you move them. Retired stages are listed below, with **Restore**. |
| **Delete** | Removes a stage that never held a deal. A stage that holds deals, or ever did, can only be retired. |

!!! note "The rules a pipeline keeps"
    - At least one open, one won and one lost stage.
    - At most 20 active stages.

## Link a stage to a marketing stage

Each **open** stage can point to one of the eight
[marketing stages](../workspace/drive.md#marketing-stage). A deal in that stage
then lists the marketing content made for it. See
[Content for the stage of a deal](deals.md#content-for-the-stage-of-a-deal).

- Under each open stage, choose its **Marketing stage**, or
  **No marketing stage**.
- The **Sales** pipeline starts with Lead → Awareness, Qualified → Engagement,
  Proposal → Consideration and Negotiation → Purchase. Change them freely.
- Won and lost stages have no marketing stage.
- Several stages can point to the same marketing stage.

When the links go backwards along the pipeline, for example Proposal on
Awareness after Qualified on Engagement, the page shows a warning. Nothing is
refused: keep the links if this is intended.

## Add a pipeline

1. Click **New pipeline**.
2. Give it a name and a default currency.
3. Click **Create**.

It starts with three stages, **New**, **Won** and **Lost**. Add your own open
stages, then rename or delete **New**.

A workspace has at most 10 active pipelines.

## Archive a pipeline

At the bottom of a pipeline, click **Archive this pipeline**. It leaves the
deals board and the new-deal dialog; its deals stay. Archived pipelines are
under the **Archived** tab, with **Restore**.

The last active pipeline cannot be archived.
