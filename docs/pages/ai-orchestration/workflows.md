# Workflows

A workflow is a sequence of steps that runs from start to end: an agent
answers, a model writes, a person approves, and the run takes one path or
another on what came before. You draw it in the designer, activate it, then run
it and follow each step.

**Who sees it:** workspaces where AI Orchestration is switched on, and in them
everyone who was given the **AI studio** access.

## Before you start

- **AI Orchestration is switched on** for your workspace. If the product
  switch of the top bar does not list it, ask your administrator.
- **AI credits.** The Agent and Prompt steps spend the AI credits of the
  workspace. See [AI credits of a workflow](#ai-credits-of-a-workflow).
- **An approver.** A workflow with an Approval step waits for a person: the
  one who starts the run answers in the action queue.

!!! tip "Start from a sample"
    The quickest way to learn the designer is to create a workflow from a
    sample, run it once, then change one step.

## Where to find it

1. In the product switch of the top bar, choose **AI Orchestration**.
2. In the menu, click **Workflows**.

The page has two views:

| View | What it shows |
| --- | --- |
| **Run** | The active workflows as cards: icon, name, what each is for. Click a card to [run it](#run-a-workflow). |
| **Manage** | Every workflow with its status (**Draft**, **Active**, **Archived**), the active revision, the AI credits of the month and the last change. **Show archived** brings back the archived ones. |

![The Workflows page in its Run view: one card for each active workflow, with the Run and Manage views and New Workflow](../../img/screenshots/workflows-list.png)

![The Manage view: every workflow with its status, its active revision, the AI credits of the month and the last change](../../img/screenshots/workflows-manage.png)

## Create a workflow

1. Click **New workflow**.
2. Under **Start from**, keep **An empty workflow** or choose a sample: Deep
   Search, Marketing Plan, Marketing Content or Press Release. A sample is
   copied into your workspace: it is yours to change.
3. Give it a **Name** and, if you wish, a **Description**.
4. Click **Create**. The designer opens.

![The New workflow dialog with the Start from list open: an empty workflow and the four samples](../../img/screenshots/workflows-new.png)

## The designer

![The designer of a workflow: the steps to add on the left, the workflow from Start to End in the middle, the settings of the selected step on the right](../../img/screenshots/workflows-designer.png)

| Part | What it is for |
| --- | --- |
| **Steps** (left) | The steps you can add. Drag one onto a **+** or a path, or click it to add it after the selected step. |
| **Canvas** (middle) | The workflow, from **Start** down to **End**. Click a card to select it. A card can be moved; **Tidy up** puts every card back in place. |
| **Settings** (right) | What the selected step does. |
| **Views** | **Designer**, **AI** (see [Draft with AI](#draft-with-ai)), **Runs** and **JSON** (the same workflow as a document, for those who prefer to edit it as text). |

![The JSON view: the workflow as a document on the left, its drawing on the right](../../img/screenshots/workflows-json.png)

### What a run starts with

Click the **Start** card. Every run has a **message**: what the person typed in
the chat, or the message given with the run. Under **Inputs**, add one input
for each other value a run needs, such as a topic or a language. An input has a
label, a name used in the steps, a default value and can be required.

An input can also be a **Yes or no** choice. The person who starts the run sees
a switch, and a **Branch** step reads the answer as `yes` or `no`: this is how
a run decides, for example, whether its result is saved as an asset.

On the same card, **Icon and colour** sets how the workflow looks on its card
in the **Run** view.

### The steps

![A Prompt step selected in the designer: its name and icon, its instructions shown formatted, and the values that can be inserted](../../img/screenshots/workflows-step-prompt.png)

Each step has a name and, next to it, a button to choose its **icon** and its
**colour**. They change nothing in what the step does: they make a long
workflow easier to read, in the designer and on the run page.

| Step | What it does | AI credits |
| --- | --- | --- |
| **Agent** | One of the workspace's agents answers, with its own instructions, tools and knowledge. | Yes |
| **Prompt** | One question to a model, with the instructions you write in the step. No tools. The model is the workspace's default text model unless you choose another. | Yes |
| **Text** | Puts values together into a text, written as it is. | No |
| **Approval** | Stops and asks a person to approve, edit or reject, in the action queue. | No |
| **Save as asset** | Saves a text as a document in the Drive of the person who started the run. | No |
| **Branch** | Takes one path or another, on a value from the inputs or an earlier step. | No |
| **At the same time** | Runs 2 to 5 paths at the same time and goes on when all have finished. | No (its steps do) |
| **End** | Ends the run and says what it answers. Always the last step. | No |

### Using an earlier result

Each step that produces something has a **Result name**. A later step reads it
by inserting it in its text: under each text field, **Insert:** lists the
values the step can use.

| Written in a step | What it is replaced with |
| --- | --- |
| `{{inputs.message}}` | The message of the run. |
| `{{inputs.topic}}` | The input named *topic*. |
| `{{steps.draft}}` | The result of the step whose result name is *draft*. |
| `{{steps.review.outcome}}` | For an approval named *review*: `approved`, `rejected` or `timed_out`. |
| `{{steps.review.text}}` | The text as it was approved, or the reason of a rejection. |
| `{{steps.questions.line2}}` | The second line of the result named *questions* (empty lines are not counted). |

A step can read what is certain to have run before it. After a branch, a result
can be read only when every path produced it under the same result name.

### Search the web first

A **Prompt** step can look something up on the web before it asks the model:
fill **Search the web first** with what to search for, for example
`{{inputs.message}}`. The results are added to the question. Left empty, the
step does no search.

### At the same time

The step **At the same time** opens 2 to 5 paths that run together. The steps
after it start once every path has finished.

![The Marketing Plan sample in the designer: after the company research, three paths (Competitors, Audience, Market) run at the same time, then join](../../img/screenshots/workflows-parallel.png)

- A path holds Agent, Prompt and Text steps.
- A step in a path reads what came before the paths and the earlier steps of
  its own path. It does not read the path beside it.
- After the paths, every result can be read, so each needs its own result
  name.
- When a step of one path fails, the run fails and the other paths stop.

To give each path one part of an earlier result, ask the earlier step for one
item per line and read `line1`, `line2`… in the paths.

### Start from the Deep Search sample

In **New workflow**, choose **Start from: Deep Search**. The workflow is
created with its steps: a first step turns the question into 5 questions, 5
paths research one question each on the web at the same time, and a last step
writes one report. It is yours to change: the instructions, the model of each
step, the number of paths.

The report opens with a direct answer, gives the source of each figure as a
number in brackets, and ends with the list of links. The sources are the pages
the web search returned: read the ones a decision depends on. The research
steps use a small, fast model and the report a stronger one.

The run form has a switch **Save the report as an asset**, on by default. When
it is on, the report is saved in your Drive and the run shows a link to it.

### Start from the Marketing Plan sample

In **New workflow**, choose **Start from: Marketing Plan**. In the message of
the run, name the company and say what it wants to achieve, for example
*"Acme, a maker of office chairs in Singapore. Goal: grow sales to companies
in Southeast Asia over the next 12 months."*

The workflow researches the company and its two main competitors on the web,
then the competitors, the audience and the market at the same time. It then
writes the SWOT, the positioning, an action plan for 90 days and a summary, and
puts them together as one document with its sources. A run takes about one
minute.

The plan rests on what the web search found and on what you typed: it does not
read the company profile of the workspace. Read the sources a decision depends
on. The switch **Save the plan as an asset**, on by default, saves the plan in
your Drive.

### Start from the Marketing Content sample

In **New workflow**, choose **Start from: Marketing Content**. In the message
of the run, say what to write, for whom and why, for example *"A blog post for
marketing managers of mid-size retailers about keeping one brand voice on five
social networks, supporting our platform. Goal: lead generation."*

The workflow writes the purpose of the content, the pain points of the
audience, an outline, a draft and a polished version, then the SEO elements
(keywords, title, meta description, on-page recommendations). The document is
the polished content followed by its SEO section. A run takes about one minute.

Where a proof point or a figure is not in your message, the content carries a
placeholder in brackets, such as *[customer result]*: replace each one before
publishing. The switch **Save the content as an asset**, on by default, saves
the document in your Drive.

### Start from the Press Release sample

In **New workflow**, choose **Start from: Press Release**. In the message of
the run, give the announcement: who, what, when and where. The run form also
asks for the **Spokesperson** and the **Media contact**; both can stay empty.

The workflow writes the brief, with two or three industry figures found on the
web and their source, then the goals and the quote, a draft, a review, and the
final release. The document is the release followed by the reviewer's notes. A
run takes about half a minute.

What you did not give (spokesperson, media contact, company boilerplate) is a
placeholder in brackets in the release: replace each one, and check the quote
and the figures with their sources before sending it. The switch **Save the
press release as an asset**, on by default, saves the document in your Drive.

### Choose the model of a Prompt step

Under **Model**, choose a provider, then one of its models. **Workspace
default** uses the default text model of the workspace, set in AI Settings. A
stronger model writes better and uses more AI credits: the run view shows the
credits of each step.

### Save as asset

The step saves a text as a document in **My assets** of the person who started
the run. Give it a **title** and a **content**, usually the result of an
earlier step, such as `{{steps.report}}`. Markdown is kept. The run view then
shows a link that opens the document.

To save only when asked, add a **Yes or no** input on the Start card, then put
the step in the first path of a **Branch** whose condition is: the input *is*
`yes`.

### Branch

A branch has one or more conditions and an **Otherwise** path. Each condition
tests a value: *contains*, *is*, *is not*, *is empty*, *is not empty*, *is
greater than*, *is less than*. The first condition that holds takes its path.
The steps placed after the branch run whatever the path.

![A Branch step: the path Yes is taken when the input "Save the press release as an asset" is yes, with an Otherwise path named No](../../img/screenshots/workflows-step-branch.png)

#### A branch the AI decides

At the top of the step, choose **The AI decides** when the path depends on a
judgement and not on a value: *is this draft ready to be published?*, *is this
comment positive, neutral or negative?*

| Field | What to enter |
| --- | --- |
| **Question** | What the AI is asked. |
| **About this text** | What the question is about, usually the result of an earlier step. |
| **Answers** | 2 to 5 answers. Each answer is a path: the run takes the path of the answer the AI gives. |
| **Otherwise path** | Steps for the rare case where the AI gives no answer at all, a refusal for instance. Without this path, the run fails in that case. |
| **Result name** | Optional. Later steps read the answer given under this name. |

The AI always picks one of the answers, even when none fits well. When none
may fit, add an answer for that case, such as *None of these*.

The AI does not write a text: it chooses one of the answers and says how sure
it is. A run shows both on the step, for instance *Needs work 87%*. The
decision uses AI credits and counts in the monthly allowance of the workflow.

Switching a branch from a condition to the AI keeps its paths and their steps.

!!! note
    The decision is made by the platform's decision model, reached through
    OpenRouter. It is not the text model chosen for the workspace or for a
    **Prompt** step.

### Approval

Fill in the **Title of the task**, **What is asked** and the **Text to
review**, usually the result of an earlier step. **Wait at most** sets how long
the workflow waits: from 1 hour to 14 days. After that the step ends as timed
out and the workflow goes on.

Put a **Branch** after the approval to do one thing when it was approved and
another when it was rejected.

## Draft with AI

Instead of adding the steps one by one, describe the work and let the
assistant propose the workflow.

1. In the designer, open the **AI** view.
2. Describe the work in your own words: what goes in, what the AI does step
   by step, who approves, what comes out. Or click one of the examples.
3. The assistant may ask up to three questions, each with a default. Answer
   them, or write "use the defaults".
4. The proposal is drawn on the right. Read the steps.

    ![The AI view: the conversation with the assistant on the left, the proposed workflow drawn on the right with Discard and Apply to the designer](../../img/screenshots/workflows-ai.png)

5. Click **Apply to the designer**, or **Discard** to keep what you had.
6. Review the steps in the **Designer** view, then **Save**.

To change a workflow you already have, open the **AI** view and say what to
change, for example "add an approval before the end". The assistant returns
the whole workflow with that change only.

!!! note "Nothing is saved or activated by the assistant"
    Apply loads the proposal in the designer. It replaces the steps that were
    there, and nothing is stored until you click **Save**.

!!! tip "Check what the assistant chose"
    Look at the agent of each Agent step, at who approves, and at the inputs.
    A red list under the proposal names what still stops the activation: fix
    it in the designer, or ask the assistant to fix it.

Each answer of the assistant takes about ten seconds and uses about 10,000 AI
credits of the workspace.
They are counted for the workspace, not in the monthly allowance of the
workflow. The assistant knows the names of the agents of your workspace and
nothing else about it: it reads no document and no contact.

## Save and activate

- **Save** keeps the draft as it is, even unfinished.
- **Activate** checks the workflow and makes it the active revision. The cards
  in red must be completed first; each says what is missing.
- After a change, the designer shows **Draft differs from the active
  revision**. Runs keep using the active revision until you click **Activate
  changes**.
- **Deactivate** stops the workflow: it no longer runs.

A run that has started finishes on the revision it started with.

![A workflow just activated: the status Active and Revision 1 at the top, with Deactivate and Run](../../img/screenshots/workflows-activated.png)

## Run a workflow

![The run page of a workflow: the message and the inputs on the left, the steps of the workflow on the right, the latest runs below](../../img/screenshots/workflows-run.png)

| From | How |
| --- | --- |
| The **Run** view | Click the card of the workflow. Its run page opens: fill in the message and the inputs, then **Run**. |
| The designer | Click **Run**, fill in the message and the inputs, then **Run**. |
| The chat | Once activated, the workflow is listed among the agents under its name. What you type is the message, and the answer of the run comes back in the chat. |

The run is queued and starts within a few seconds.

### The run page

The run page is made for the people who use a workflow, without the designer.
It has its own address: copy it from the browser to send the workflow to a
colleague of the workspace.

| Part | What it is for |
| --- | --- |
| **Form** (left) | The message and the inputs of the run, then **Run**. |
| **Latest runs** (left) | The last five runs. Click one to see it again. |
| **Canvas** (right) | The workflow as in the designer, from **Start** down to **End**, not editable. During a run each step shows whether it is running, done or failed, with its duration and AI credits; the steps the run did not reach are dimmed. Click a step to read what it wrote. |
| **Answer** (below) | The answer of the run, formatted, with a link to the document when the run saved one. |

**Open in the designer** goes to the workflow itself, to change it.

## Follow a run

Open the **Runs** view. The list on the left shows each run with its status:

![The Runs view: three completed runs started from a schedule, the chat and the Run button; the steps of the selected run in green; its working time, AI credits, saved asset and answer on the right](../../img/screenshots/workflows-runs.png)

| Status | Meaning |
| --- | --- |
| **Queued** | Waiting to start. |
| **Running** | A step is being carried out. |
| **Waiting for approval** | A person has to answer in the action queue. |
| **Completed** | The run reached its end. |
| **Failed** | A step failed; the run shows the error. |
| **Cancelled** | Someone cancelled it. |

Click a run. The canvas shows it step by step: the steps done with their
duration and AI credits, the step running or waiting, the path each branch
took, and the steps the run did not reach, dimmed. Click a step to see what
went in and what came out. The top of the run shows when it started, who
started it and from where, its working time, its AI credits and its answer.

A run keeps the workflow as it was when it ran: after you change and activate
the workflow again, an older run is still drawn with the steps it had. On an
approval step, the run says who answered and when.

**Export** downloads a finished run as a file: who started it, each step with
what went in and came out, and the workflow as it ran.

**Variables** lists every input and every result written so far, each under
the name a step uses to read it, such as `{{steps.draft}}`. Use it to see why a
step answered what it answered.

**Cancel the run** stops a run that has not finished.

## Approve or reject

When a run reaches an **Approval** step, a task appears in the action queue of
the person who started the run. From the run, **Open the task** goes straight
to it.

![A run waiting for an approval: the status Waiting for approval, the link Open the task, and the Approval step outlined in amber](../../img/screenshots/workflows-run-waiting.png)

![The task in the action queue: the workflow it comes from, the text to review, Approve and continue, and Reject](../../img/screenshots/workflows-approval-task.png){ width="60%" }

1. Read the text. You can edit it.
2. Click **Approve and continue**: the workflow goes on with the text as you
   left it.
3. Or click **Reject** and say why. The workflow goes on too, with the outcome
   `rejected` and your reason.

## AI credits of a workflow

The **Agent** and **Prompt** steps spend AI credits of the workspace. The list
of workflows shows what each one has spent this month, and a run shows the
credits of each step.

To cap what one workflow may spend:

1. Open the workflow and click the **Start** card.
2. Under **AI credits**, fill in the **Monthly allowance**.
3. Click **Save**. The allowance applies at once; there is no need to activate
   again.

Once the allowance is used, the workflow starts no run, and a run in progress
stops before its next AI step with a message that says so. It runs again on the
first day of the next month, or as soon as you raise the allowance. Leave the
field empty for no limit: the workflow is then only held by the AI credits of
the workspace.

## Run a workflow on a schedule, from the chat or from Claude

An active workflow can also be started without its run page:

- **On a schedule.** In **Scheduled Tasks**, create an **Agent run** task and
  choose the workflow's agent. The run belongs to the person the task runs as:
  they own the assets it saves and receive its approvals. The task's history
  opens the runs of the workflow. See [Scheduled Tasks](../tool-box/scheduler.md).

    ![A scheduled task of type Agent run: the workflow chosen as the agent, and the message each run receives as its prompt](../../img/screenshots/workflows-schedule-task.png){ width="65%" }

    ![The run history of a scheduled task: one successful run with the start of its answer and a link to the run of the workflow](../../img/screenshots/workflows-schedule-history.png){ width="50%" }
- **From the chat**, in [Workflow Agents](../agentic-ai/workflow-agents.md).
- **From Claude or another MCP client**, by asking it to call the agent.

In these three cases the workflow receives one text only: the task's prompt or
the message typed. It arrives in `{{inputs.message}}`; the other inputs take
their default value. A workflow meant to be started this way reads
`{{inputs.message}}`, and its other inputs have a default or are optional.

Each run shows where it came from: Run page, Chat, Schedule, MCP or API.

## How long runs are kept, and who reads them

- A run is kept 90 days after it ends, then deleted with its steps. A run that
  waits for an approval is not deleted.
- What a run was given, its result and what each step read and wrote can hold
  personal data. They are shown to the person who started the run and to the
  users with the **Access sensitive data** permission. Other users see the
  states, the timings, the errors and the AI credits.

## Limits

- A run stops after 15 minutes of working time; the time spent waiting for an
  approval does not count.
- A step stops after 3 minutes.
- At most 5 paths at the same time in one step.
- A workspace runs two workflows at the same time; the others wait in the queue.

## Archive a workflow

In the list, open the menu of the workflow and choose **Archive**. It can no
longer be run. Its runs are kept.

## Workflows and Workflow Agents

**Workflows** is where you build and run a workflow.
[Workflow Agents](../agentic-ai/workflow-agents.md) lists your active workflows
so that you can chat with one as with an agent.

The workflows that Good Bards used to deliver ready-made (Deep Search behind the
Research Assistant, Marketing Content, Press Release) are now samples: choose
one under **New workflow → Start from**, change it as you like and activate it.
The Research Assistant page is gone; the Deep Search sample does the same work.
