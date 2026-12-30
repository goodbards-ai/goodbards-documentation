# Chat Agents

Assistants you can hold a conversation with, each one set up for a particular
kind of marketing work.

[:material-play-circle-outline: See it in 30 seconds](../../concepts/index.html#agents/agents){ .md-button } [:material-play-circle-outline: Create your own agent](../../concepts/index.html#agents/ownagent){ .md-button }

## What it's for

A chat agent is an AI assistant you talk to in plain language. Every workspace
has **Good Bard**, the general assistant that knows your business: it draws on
your Brand Kit, your knowledge base and your marketing data. Beside it, you can
create agents of your own, each with its own instructions.

!!! note "Two levels"
    In Marketing OS you get Good Bard and the agents you create with a short
    form. Workspaces with [AI Orchestration](../ai-orchestration/index.md) also
    see the full catalogue of agents provided by GoodBards, and build agents
    with a model, tools and memory of their choice. Parts of this page that
    apply only to them are marked **AI Orchestration**.

## Before you start

- **Your plan.** Chat agents are included in the **Pro** and **Full** plans. If
  **Chat Agents** shows a crown in the sidebar, your plan does not include them:
  speak to your account contact.
- **Access.** If **Agentic AI** is missing from your sidebar, ask your
  administrator for the **AI studio** access.

## How to start a chat

1. In the sidebar, choose **Agentic AI → Chat Agents**.
2. Choose **Good Bard** or one of your own agents, and start typing. Use
   **Search agents…** to find one by name.
3. To move to another agent from a chat, click the agent's name at the top.

![The Chat Agents screen: the card of Good Bard between two agents of the workspace, Customer care assistant and Product launch assistant, each with its picture, with Search agents and Create New Agent at the top](../../img/screenshots/chat-agents.png)

## Reading an agent card

Each card tells you what the agent is and what it can reach:

| On the card | What it means |
| --- | --- |
| **Global** / **Local** | *Global* agents are provided by GoodBards. *Local* agents were created inside your own account. |
| **Category** | The kind of work it is for: General, Data Analysis, Content and Post, Research, Chatbot. |
| **Description** | What the agent is designed to do. |
| **Features** | Capabilities switched on for it. Some agents show *No feature enabled yet*. |
| **Tools** | What it can actually reach: Marketing Campaigns, Google Analytics, Google Trends and so on. |

!!! tip "Tools are the part that matters"
    Two agents with similar descriptions can behave very differently depending on
    their tools. An agent with **Google Analytics** in its tool list can answer
    questions about your traffic; one without it cannot.

## Filtering by category

The buttons under the title narrow the list: **All**, **Content and Post**,
**Data Analysis**, **General**, **Research**, **Chatbot**. A greyed-out category
has no agents in it.

## How to create your own agent

1. On **Chat Agents**, choose **+ Create New Agent**.
2. Fill in the form:

    | Field | What to write |
    | --- | --- |
    | **Change avatar** | A picture for the agent, shown on its card. Without one, the card shows the agent's initials. |
    | **Name** | The name your team sees on the card. |
    | **Description** | What the agent is for, in one line. |
    | **Instructions** | What the agent does, for whom, in which tone, and what it must never do. |
    | **Answer from your knowledge base** | On: the agent reads the files of your Content Repository that are in the knowledge base. |

    ![The New agent form: a picture with Change avatar, then Name, Description, Instructions, the Answer from your knowledge base switch, Cancel and Create Agent](../../img/screenshots/chat-agents-new.png){ width="70%" }

3. Choose **Create agent**. Its chat opens, and the agent appears on **Chat
   Agents** as **Local**.

To change it later, use the pencil on its card or at the top of its chat. Only
administrators can create and edit agents. Your plan sets how many agents of
your own you may have.

You can also put one of your agents on your website: see
[External Chatbot](../tool-box/external-chatbot.md).

### The full editor (AI Orchestration)

With AI Orchestration, **+ Create New Agent** opens the full editor, and the
**Tutorial** button at the top walks you through it.

| Part | What to set |
| --- | --- |
| **General Information** | A name, an avatar, the agent type and its category, and a short description your team will see on its card. |
| **Prompt Definition** | The AI model, and the **System Prompt**: who the agent is and how it should behave. A good starting prompt is already filled in; adapt it to the agent's job. Optional: a **User Prompt** added to every conversation, a **Welcome Message** and **Sample Requests** shown when a chat starts. |
| **Data Retrievers** | **Search Knowledge Base**: let the agent read your Content Repository files marked for AI. **Web Search**: let it search the web. |
| **Tools** | The actions the agent may take inside GoodBards, and outside tools connected under [AI Settings → MCP Tools](../settings/ai-settings.md#mcp-tools-give-your-agents-outside-tools). As you pick internal tools, a table under the selector lists what each one lets the agent do: one row per tool, one chip per operation (for example `listMarketingCampaigns` or `createMarketingAsset`). Hover a chip to read what the operation does and what it needs. The last rows, marked **Always on**, are the core abilities every agent has, such as web search and the current date. |
| **Agent Skills** | Ready-made expertise, assigned once the agent exists. |
| **Memory** | **Persistent Memory** lets the agent remember facts from past conversations; **Promote Facts to Tenant** shares important ones with all your agents. Leave the numbers at their defaults unless support asks you to change them. |

!!! note "Agents provided by GoodBards cannot be edited"
    Good Bard and the other Global agents are maintained for you and may gain
    capabilities over time. To change how one behaves, create your own.

## Good to know

- **Agents are not identical.** Pick by tools, not by name.
- **An agent only knows what its tools reach.** If it cannot see your contacts, it
  cannot answer questions about them.
- **Conversations use credits.** See [Usage & Billing](../settings/tenant-usage.md).

---

*Still stuck? [Contact support](../contact.md).*
