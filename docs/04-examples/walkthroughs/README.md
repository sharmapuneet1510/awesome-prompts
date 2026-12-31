# Walkthroughs

**Five agents, one feature, from a manager's email to a reviewed pull request.**

Written for someone who has never used an AI coding assistant. Every walkthrough
shows the exact words you type, what the agent does with them, which files appear
on disk, what is inside those files, and what to do when the result is wrong.

The other files in [../](../) are reference-grade transcripts for people who
already know the system. These five are the slow version.

---

## Read them in order

The five walkthroughs are one continuous story. Each picks up the files the
previous one left behind.

| # | Agent | The job in this story | Function shown |
|---|---|---|---|
| 1 | [Business Analyst](01-business-analyst.md) | Turn a manager's email into written requirements | `ba:discover`, `ba:clarify` |
| 2 | [Orchestrator](02-orchestrator.md) | Turn requirements into a sequenced plan | `orchestrator:plan` |
| 3 | [Architect](03-architect.md) | Record the decision, then design the thing | `architect:adr`, `architect:design` |
| 4 | [Implementer](04-implementer.md) | Write the code, the tests and the docs | `implementer:full` |
| 5 | [Quality](05-quality.md) | Check the code against what was agreed | `quality:review` |

Each one also ends with a table mapping that agent's **other** functions to the
real-life situation that calls for them, so you can find your own job in the list.

---

## The story

**Ridgeline Fitness** runs 40 gyms. Members who travel for work or pick up an
injury cancel their membership rather than pay for months they cannot use, then
rejoin later at a higher price. Everybody loses.

Dana, the operations manager, wants members to be able to **put a membership on
hold** instead of cancelling. She writes this up in an email. That email is the
only input the system starts with.

By the end of walkthrough 5 there is working code, a test suite, a decision
record explaining why billing behaves the way it does, and a review that found
two things wrong with the first attempt.

The Jira ticket is `RF-417` throughout.

> The outputs in these pages are abridged examples — real runs are longer and the
> wording varies. The **shape** is what to learn: the headings, the IDs, the
> labels, the file paths. Those are fixed by the templates in
> [../../../skills/](../../../skills/) and they do not vary between runs.

---

## Five things that confuse everyone at first

**1. You type these into a chat, not a terminal.**
`/ba:discover` is not a shell command. It goes in the message box of your AI
assistant — Claude Code, Cursor, Copilot Chat — in the window where you would
normally type "fix this bug". Nothing is installed on a server and no process
runs in the background.

**2. A refusal is the system working.**
Agents stop and refuse, often. "I cannot start: `specs/membership-freeze/tasks.md`
is not approved" is not a crash and not a failure of understanding. It is the
one feature that stops an assistant from confidently building the wrong thing.
Walkthrough 4 shows a refusal in full and what to type next.

**3. The agent writes files; you approve them.**
Every agent's real output is a file in your project, not the text in the chat
window. The chat is a receipt. Read the file.

**4. There is no software here.**
Each agent is a markdown file of instructions that your assistant reads. See
*What this is not* in [../../00-getting-started/concepts.md](../../00-getting-started/concepts.md).
The gates work because the agent follows its instructions — except for the
spec-gate plugin, which is real code and really does block edits.

**5. Two runs will not be identical.**
Ask twice and the prose differs. The file paths, the ID formats, the required
fields and the refusals do not. When a walkthrough says "a table with five
columns", expect five columns; when it quotes a sentence, expect a different
sentence saying the same thing.

---

## The four words you need

Full definitions in [../../00-getting-started/concepts.md](../../00-getting-started/concepts.md).

| Word | Means | In this story |
|---|---|---|
| **Agent** | A role that decides and delegates | The Business Analyst |
| **Function** | One thing an agent can do | `ba:discover` |
| **Skill** | The know-how a function loads to do it | `traceability_skill` |
| **Gate** | A refusal that waits for your approval | Nobody writes code until `tasks.md` is approved |

You will also meet:

| Word | Means |
|---|---|
| **Artifact** | Any file an agent produces. A requirements document is an artifact; so is a Dockerfile |
| **ADR** | Engineering Decision Record. A short, permanent note saying what was decided and why. Never edited, never deleted |
| **Traceability** | Being able to follow a line from Dana's email to the code that satisfies it, and back |
| **FACT / INFERENCE / PROPOSAL / DECISION** | Labels the agents put on their own claims, so you can see what is verified and what is a guess |

---

## Before you start

You need the plugins installed once, in the project you are working on:

```bash
/plugin marketplace add sharmapuneet1510/awesome-prompts
/plugin install ba@awesome-prompts
/plugin install orchestrator@awesome-prompts
/plugin install architect@awesome-prompts
/plugin install implementer@awesome-prompts
/plugin install quality@awesome-prompts
/plugin install spec-gate@awesome-prompts
```

Type `/` afterwards and you should see `/ba:discover`, `/architect:adr` and the
rest in the menu. If you do not, nothing in these walkthroughs will work — go to
[../../03-guides/exporting-to-platforms.md](../../03-guides/exporting-to-platforms.md).

On Cursor, Copilot or another assistant there is no `/` menu. Write the same
thing in plain language instead: *"Use ba:discover on the text below."* Each
walkthrough gives both forms.

**`spec-gate` is optional but recommended for a first run.** It is the one piece
of real software in the set: it blocks edits to your source files until you have
approved the plan, so a gate cannot be talked around. It does nothing until you
add a `.spec-gate.json` file to your project root —
[../../../plugins/spec-gate/README.md](../../../plugins/spec-gate/README.md)
shows what goes in it.

---

## If you read only one

Read [04-implementer.md](04-implementer.md). It is the agent that writes code,
the one that refuses most often, and the one where a beginner is most likely to
assume something has gone wrong when it has not.

---

## See also

- [../../01-workflows/02-feature-from-conversation.md](../../01-workflows/02-feature-from-conversation.md) — this same journey as a one-page checklist, once you no longer need the explanations
- [../../02-reference/agent-capabilities.md](../../02-reference/agent-capabilities.md) — every function of every agent, with its gate and its skills
- [../../02-reference/artifacts.md](../../02-reference/artifacts.md) — every file the system can produce, and which ones you must never hand-edit
- [../../02-reference/rules.md](../../02-reference/rules.md) — the rules behind the refusals
