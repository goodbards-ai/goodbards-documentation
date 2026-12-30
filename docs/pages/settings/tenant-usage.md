# Usage & Billing

Track what your team has used against your plan, so nothing stops working
unexpectedly.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#foundation/credits){ .md-button }

## What it's for

AI features consume **credits**. Generating copy, creating an image, running an
agent: each uses some of your monthly allowance. This screen shows how much you
have used and what has been driving it.

Worth checking monthly. Running out mid-campaign is avoidable if you can see it
coming.

## How to check your usage

1. Open your account menu (your picture, top right), then choose **Tenant Usage**.
2. Pick a period: **24h**, **7d**, **30d** or **90d**.

![The usage dashboard, showing credits used, token counts, a monthly credit quota dial and a daily usage chart](../../img/screenshots/tenant-usage.png)

## What the numbers mean

| Figure | What it tells you |
| --- | --- |
| **Credits Used** | Your consumption in the selected period. |
| **Total Requests** | How many times an AI feature was called. |
| **Monthly Credit Quota** | The percentage of your monthly allowance used, with consumed and limit below. |
| **Daily Token Usage** | Day-by-day consumption, so you can see which days were heavy. |

The **Monthly Credit Quota** dial is the one to watch. At 5% with three weeks to
go you have plenty of room; at 80% with a week left, plan accordingly.

!!! note "Tokens are a unit of AI text"
    Input tokens are what you send the AI, output tokens are what it returns.
    Longer prompts and longer responses both cost more. You do not need to manage
    tokens directly: the credit quota is the number that matters.

## The other tabs

| Tab | What it shows |
| --- | --- |
| **AI Overview** | The summary described above. |
| **AI Request Details** | Individual requests, useful for tracing a spike. |
| **Guardrails** | Your plan's limits and how much of each you use: monthly AI credits, messages per conversation, storage, users, API keys, sub-workspaces, posts published, contacts, emails sent this month, chat agents and WhatsApp messages. |

The models of each plan and the credits they use are listed on
[AI models](ai-models.md).

!!! warning "Sending stops at the limit"
    Check **Guardrails** before a big campaign. When a limit is reached (for
    example emails or WhatsApp messages this month), the send stops. Each limit
    shows **Healthy**, **Warning** (80% used) or **Exceeded**.

![The Guardrails tab: 13 guardrails, 9 healthy and 3 at risk or exceeded, then one card per limit, such as Monthly Credits, Drive Storage, Rate Limit, Users, API Keys and Sub-Tenants, each with its use against the limit](../../img/screenshots/tenant-usage-guardrails.png)

## Good to know

- **Usage is shared across your team.** The quota belongs to your company, not to
  each person, so a colleague's heavy week shows here too.
- **Check before a big campaign.** Generating a large batch of content uses
  noticeably more than day-to-day work.
- **Investigate spikes.** A sudden jump usually means a bulk generation job;
  **AI Request Details** will show what it was.

---

*Still stuck? [Contact support](../contact.md).*
