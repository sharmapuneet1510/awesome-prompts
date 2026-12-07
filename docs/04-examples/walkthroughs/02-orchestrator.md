# 2 — Orchestrator: from requirements to a plan you approve

**The agent that decides what happens in what order.** It writes no code and
designs nothing. It turns an agreed requirement into numbered, testable
statements and a sequence of work — and that document becomes the thing every
later agent is measured against.

Function shown: `orchestrator:plan`.
Before: [1 — Business Analyst](01-business-analyst.md). Next: [3 — Architect](03-architect.md).

---

## The situation

From walkthrough 1 you have `discovery-notes.md` with Dana's goals and
`open-questions.md` with the answers:

- Members pay a **£8 holding fee** per month while on hold (Q-2).
- **Maximum 3 months** in one hold, **twice a year** (Q-3).
- **Front desk staff** start a hold; members cannot do it themselves yet (Q-4).
- The contract end date **moves** by the length of the hold (Q-5).

At this point the temptation is to open the chat and type "build the membership
hold feature". Resist it for one reason: nothing above is written as something
you could test. "Maximum 3 months, twice a year" is a sentence. "WHEN a member
requests a third hold in a calendar year THE SYSTEM SHALL refuse it and state
why" is a thing you can check.

That translation is this step.

---

## What you type

```
/orchestrator:plan feature="membership-freeze" path=./discovery-notes.md
```

Unlike most functions, `plan` declares no formal parameters — so plain words
work equally well, and are often clearer:

```
/orchestrator:plan Plan the membership hold feature. The agreed requirements are in ./discovery-notes.md and the answered questions are in ./open-questions.md. The Jira ticket is RF-417. This is an existing Django codebase.
```

| The piece | Why include it |
|---|---|
| `feature="membership-freeze"` | Names the folder your plan lands in. Pick it now, because every file for the next two weeks lives under that name |
| `path=` / the file names | Points at the agreed input. Without it the agent plans from your one-line summary, which is thinner than the discovery notes |
| The Jira ticket | Hop 1 of traceability. Later, `ba:trace` follows this ID from requirement to release |
| "existing Django codebase" | Changes the plan. A new project gets a project-setup stage first; an existing one does not |

**On another assistant:**

> Use the orchestrator:plan function. Plan the membership hold feature from
> ./discovery-notes.md and ./open-questions.md, Jira RF-417, existing Django
> codebase. Call the feature membership-freeze.

---

## What happens next

1. **It parses your input into structured requirements** — one numbered
   requirement per distinct capability, not one per sentence.
2. **It asks clarifying questions if anything is still ambiguous.** Expect one or
   two even after `ba:clarify`; planning surfaces different gaps than discovery
   does. "Does a hold starting mid-month pro-rate the current month's fee?" is a
   typical one.
3. **It detects whether this is a new or existing project.** A new project with
   no approved setup runs `project_setup_skill` first, so you are not planning
   features into an empty folder.
4. **It breaks the work into 5–7 concrete tasks.** Not 30. If it produces 30, the
   feature is too big and should be split — that is a planning finding, not an
   achievement.
5. **It writes acceptance criteria per task**, in EARS format:
   `WHEN <trigger> THE SYSTEM SHALL <behaviour>`. Stiff to read, deliberately
   so — it has no room for "should handle errors gracefully".
6. **It maps each task to the skills that will do it**, so the implementer is not
   choosing its own approach later.
7. **It estimates scope and dependencies** — which task blocks which.
8. **It sets `Status: Draft` and stops**, asking you to approve.

Steps 7 and 8 are where beginners expect code to start appearing. It will not.
Nothing downstream runs until you approve this document.

---

## What it creates

| File | Holds | Who may change it |
|---|---|---|
| `specs/membership-freeze/requirements.md` | Numbered requirements with testable acceptance criteria. **The gated artifact** | You. It is the contract |
| A strategic plan | Sequence, dependencies, scope estimate, the skills each task needs | Advisory — reshape it freely |

`specs/<feature>/` sits at the root of the project you are building, not in the
awesome-prompts repository. The next two files in that folder — `design.md` and
`tasks.md` — arrive in walkthroughs 3 and 4, and in that order. The gate enforces
the order.

---

## What the output looks like

`specs/membership-freeze/requirements.md`, abridged:

```markdown
# Membership Hold — Requirements

**Status:** Draft
**Feature:** membership-freeze
**Jira:** RF-417

## REQ-1: Place a membership on hold

**User Story:** As a front desk staff member, I want to place a member's
membership on hold for a stated period, so that the member stops paying full
price for months they cannot attend and does not cancel instead.

**Acceptance Criteria:**
- WHEN staff submit a hold with a start date and an end date up to 3 months
  apart THE SYSTEM SHALL record the hold and set the membership to Held.
- WHEN a membership is Held THE SYSTEM SHALL refuse gym entry for that member.
- WHEN a membership is Held THE SYSTEM SHALL bill £8 per month instead of the
  full rate.
- WHEN staff submit a hold longer than 3 months THE SYSTEM SHALL reject it and
  state the maximum.
- WHEN a member already has 2 holds in the current calendar year THE SYSTEM
  SHALL reject a third and state the limit.

## REQ-2: Resume a held membership

**User Story:** As a member, I want my membership to resume at the price I was
on, so that taking a hold does not cost me my rate.

**Acceptance Criteria:**
- WHEN a hold reaches its end date THE SYSTEM SHALL return the membership to
  Active at the rate held before the hold began.
- WHEN a membership returns to Active THE SYSTEM SHALL extend the contract end
  date by the number of days held.
- WHEN staff end a hold early THE SYSTEM SHALL resume billing from that date
  and extend the contract by the days actually held.

## REQ-3: Hold visibility
...

## REQ-4: Audit
...
```

And the plan:

```
Tasks, in order:

  01  Membership state model and hold records        → REQ-1, REQ-2
      database_skill · blocks everything below
  02  Hold and resume operations, with the limits    → REQ-1, REQ-2
      backend_skill · depends on 01
  03  Billing adjustment at £8 and contract extension → REQ-1, REQ-2
      backend_skill · depends on 01 · ⚠ decision needed
  04  Staff screen to place and end a hold           → REQ-1, REQ-3
      frontend_skill · depends on 02
  05  Audit trail for every hold action              → REQ-4
      backend_skill · depends on 01
  06  Integration tests across the five above        → REQ-1 … REQ-4
      test_skill · depends on 02, 03, 04, 05

Scope: 6 tasks, one of them decision-bearing.
Dependency: task 01 blocks all others. Do not parallelise before it lands.

⚠ Task 03 changes how billing is calculated and adds a state that did not
  exist before. That is a contract and data-shape change, so RULE 11a applies:
  it needs an Accepted ADR before implementation. Run architect:adr.

PROPOSAL: approve requirements.md to unblock the design stage.
```

Three things to notice in that output:

- **Every task cites a requirement ID.** A task with no ID is work nobody asked
  for. Later, `ba:trace` fails the release if it finds one.
- **It flagged task 03 itself.** The plan tells you a decision record is needed
  before any code exists. That warning is why walkthrough 3 is about the ADR.
- **It ends with `PROPOSAL`, not a claim of completion.** The label matters — see
  [../../00-getting-started/concepts.md](../../00-getting-started/concepts.md).

---

## Then you approve it — and this is the important part

Read `requirements.md` properly. This is the document the implementer will be
held to and the one the reviewer will score against. Twenty minutes here is
cheaper than anything that happens later.

With the `spec-gate` plugin installed:

```
/spec-gate:approve specs/membership-freeze/requirements.md
```

The hook writes `Status: Approved` into the file and records a hash of its
contents. Three consequences nobody expects the first time:

| Behaviour | Why |
|---|---|
| **The agent cannot approve its own work.** If Claude tries to write `Status: Approved` itself, the edit is blocked | An assistant approving its own plan is the failure the whole system exists to prevent |
| **Editing the file afterwards voids the approval.** Change one word and the gate closes again | Otherwise "approved" would mean "was approved once, in some earlier version" |
| **Approval is per file, in order.** Requirements, then design, then tasks | Approving a design built on requirements you have not read is not approval |

Without `spec-gate`, you say so in the conversation — *"Approved, go ahead"* — and
the agent writes the marker. That works, and it relies on the agent being honest
about whether you really said it.

Check the state at any time:

```
/spec-gate:status
```

---

## How to tell it went wrong

| Sign | What it means |
|---|---|
| **A requirement describes a solution** — "add a `hold_status` column" | It designed instead of specifying. Requirements say what must be true, not how. The column belongs in walkthrough 3 |
| **An acceptance criterion is not checkable** — "SHALL handle errors gracefully" | Nobody can tell whether the code satisfies it, so the reviewer cannot either. Make it name the error and the response |
| **A requirement has no ID, or IDs are reused** | IDs are permanent citation targets. A reused `REQ-2` breaks every reference to the old one |
| **A task cites no requirement** | It is work nobody asked for. Either find the requirement or drop the task |
| **30 tasks** | The feature is too big for one spec chain. Split it into two features and plan each |
| **`Status: Approved` and you never approved it** | A rule violation, not a convenience. Set it back to `Draft` and ask why |
| **A number you never gave** — "up to 5 holds per year" | It filled a gap silently. Every number in here should be traceable to an answer in `open-questions.md` |

---

## How to correct it

**1. Correct it in conversation, before approving.** Nothing is locked yet.

> REQ-1's third criterion is wrong — the £8 fee is charged in place of the full
> rate on the normal billing date, not pro-rated on the hold start date. And
> REQ-3 is really part of REQ-1; fold it in.

**2. Reject the sequence, keep the requirements.** The two halves are separable:

> Requirements are right. The order is wrong — the audit trail (task 05) has to
> land with task 02, not after it, because we cannot ship hold operations with no
> record of who made them. Re-sequence.

**3. Edit the file yourself.** Legitimate, and often fastest for wording. But:

- If you edit **before** approving, tell the agent to re-read the file.
- If you edit **after** approving, the approval is void and you must approve
  again. That is the gate working, not a bug.

**4. Replan from a better input.** If the plan is wrong because the requirement
was wrong, you are in the wrong walkthrough. Go back to
[`ba:clarify`](01-business-analyst.md), fix it there, and plan again.

**5. The escape hatch, used sparingly.** For genuinely trivial work — a typo, a
config value — the whole chain is overkill:

```
/spec-gate:trivial fixing a typo in the hold confirmation email
```

That opens the gate until your next message, and the reason is logged. It is not
a way to skip planning on real features; the log exists because someone will try.

---

## What to do next

You have approved requirements. That unlocks exactly one thing: the design stage.

**[3 — Architect](03-architect.md)** — `/architect:adr`, then `/architect:design`

The ADR comes first here because the plan flagged task 03 as decision-bearing.
If no task had been flagged, you would go straight to `/architect:design`.

---

## The Orchestrator's other functions

Ten in total — the largest agent, because strategy and technical leadership both
live here.

| Function | Use it when | Produces |
|---|---|---|
| `orchestrator:plan` | A requirement needs breaking into sequenced, testable tasks | `specs/<feature>/requirements.md`, the plan |
| `orchestrator:context` | You have inherited a codebase and nobody can explain it | `architecture.md`, `tech-stack.md`, `context.json`, a browsable page |
| `orchestrator:build` | The plan is approved and you want the whole feature generated in one pass | Code, tests, docs across all tasks |
| `orchestrator:pr` | The work is done and needs packaging into a pull request | A pull request with the artifacts attached |
| `orchestrator:review` | You want the architecture checked for gaps before building | An architecture review |
| `orchestrator:tradeoff` | Two or three approaches are viable and you need them compared properly | A three-option comparison |
| `orchestrator:risk` | Before committing to a plan: what can go wrong, and what would you do | A risk register |
| `orchestrator:ideate` | The idea is still vague — "something for member retention" | Idea validation, a project plan |
| `orchestrator:solve` | A specific design bottleneck has you stuck | Ranked solution options |
| `orchestrator:nemesis` | A conclusion looks finished and you want it attacked before you trust it | A verdict with ranked failure hypotheses |

`orchestrator:nemesis` is the unusual one: it exists to argue with results the
other agents produced. Worked examples in
[../nemesis-survived.md](../nemesis-survived.md) and
[../nemesis-defeated.md](../nemesis-defeated.md).

Full detail per function: `agents/orchestrator/functions/`.
