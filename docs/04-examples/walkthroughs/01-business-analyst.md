# 1 — Business Analyst: from an email to written requirements

**The agent that writes nothing down that nobody said.** It reads messy human
input and produces a structured record of what the business wants, with every
gap it found listed as a question rather than filled in with a guess.

Functions shown: `ba:discover`, then `ba:clarify`.
Next: [2 — Orchestrator](02-orchestrator.md).

---

## The situation

Dana manages operations at Ridgeline Fitness. She sends this:

> **Subject: pausing memberships**
>
> We keep losing people who travel or get injured. They cancel rather than pay
> for a month at the gym they can't visit, and about half never come back. Can we
> let them put the membership on hold instead and pick it up when they're back?
> Marcus in finance is nervous about the revenue hit. Front desk staff get asked
> about this constantly — Priya says it's the top question after opening hours.

That is the entire input. Notice what it does **not** say: how long a hold can
last, whether the member still pays something, how many times a year they can do
it, whether their contract end date moves, and who is allowed to start one.

A normal assistant will invent answers to all five, because the request reads as
complete. This agent will not.

---

## What you type

Save Dana's email as `dana-email.md` in your project, then:

```
/ba:discover path=./dana-email.md domain="gym membership management"
```

Or paste the text directly, which is fine for something this short:

```
/ba:discover source="We keep losing people who travel or get injured. They cancel rather than pay for a month at the gym they can't visit, and about half never come back. Can we let them put the membership on hold instead and pick it up when they're back? Marcus in finance is nervous about the revenue hit. Front desk staff get asked about this constantly — Priya says it's the top question after opening hours."
```

| The piece | What it does | Must you? |
|---|---|---|
| `/ba:discover` | Picks the agent (`ba`) and the function (`discover`) | Yes |
| `path=` | A file holding the raw discussion | One of `path` or `source` |
| `source=` | The raw text inline, in quotes | One of `path` or `source` |
| `domain=` | Seeds the glossary, so "membership" and "freeze" get defined in your business's terms | No, but it helps |

**On another assistant**, where there is no `/` menu:

> Use the ba:discover function on `./dana-email.md`. The business domain is gym
> membership management.

**Do not** tidy the email up first. Hedges, contradictions and half-sentences are
the signal. "Marcus is nervous about the revenue hit" is how you find out there
are two stakeholders who want different things, and that is worth more than a
polished paragraph.

---

## What happens next

1. **It looks for what is already known.** It reads
   `docs/project-context/business-context.md` if your project has one, so it does
   not re-discover facts you recorded last month.
2. **It loads two skills** — `project_context_skill` (where business facts live)
   and `traceability_skill` (this is hop 1 of the chain that will eventually
   connect Dana's email to a line of code).
3. **It extracts five things**, keeping Dana's own words wherever it can: goals,
   actors, business flows, business rules, constraints.
4. **It separates what was said from what was meant.** Dana said "on hold". She
   did not say whether billing stops. Where those differ, the difference becomes
   a question, not a decision made on her behalf.
5. **It labels every claim.** Something Dana stated is `FACT` with a line
   citation. Something deduced from context is `INFERENCE`.
6. **It proposes no solution.** No schema, no screens, no API. A solution offered
   at this stage anchors every decision after it, so the function is forbidden
   from suggesting one.

On screen you will see a short summary and a list of the questions it logged. The
real output is the two files.

---

## What it creates

| File | Holds | After this |
|---|---|---|
| `discovery-notes.md` | Goals, actors, flows, rules, constraints, unknowns | Read it. Correct anything it misheard |
| `open-questions.md` | Every ambiguity, as `Q-1`, `Q-2`, … | Answer these in step two, below |

Both land in the project you are working on, not in the awesome-prompts
repository. If your project has a `docs/project-context/` folder, that is where
they go.

---

## What the output looks like

`discovery-notes.md`, abridged:

```markdown
# Discovery — Membership hold

**Source:** dana-email.md (2026-12-07) · **Domain:** gym membership management

## Goals
- FACT: Reduce cancellations driven by temporary inability to attend
  (dana-email.md:1).
- FACT: Recover members who currently cancel and rejoin at a higher price
  (dana-email.md:2).
- INFERENCE: Success would be measured as a fall in cancellations with no
  equivalent fall in monthly revenue. Dana did not state a target. → Q-1

## Actors
| Actor | Does | Present in the discussion? |
|---|---|---|
| Member | Requests the hold, resumes afterwards | No — described, not consulted |
| Front desk staff (Priya) | Fields the question today | No |
| Finance (Marcus) | Owns the revenue impact | No — his position is reported second-hand |

## Business flows
**Hold a membership**
1. Member realises they cannot attend for a period.
2. Member requests a hold — channel unspecified. → Q-4
3. ... outcome: membership inactive, member not lost.

## Business rules
- BR-1 (candidate): A held membership does not permit gym access.
  INFERENCE — implied by "can't visit", not stated.
- BR-2 (candidate): A member may resume a held membership at the price they
  were on. FACT, implied by "pick it up when they're back" read against
  "rejoin at a higher price".

## Constraints
- FACT: Revenue impact is a stated concern of finance (dana-email.md:3).

## Unknowns
Five questions logged in open-questions.md: Q-1 … Q-5.
No solution is proposed here. See ba:clarify.
```

`open-questions.md`:

```markdown
| ID | Question | Why it matters | Owner | Status |
|---|---|---|---|---|
| Q-1 | How do we measure success? | Decides what we report after launch | Dana | Open |
| Q-2 | Does the member pay anything while on hold? | Changes billing, not just the UI | Marcus | Open |
| Q-3 | Maximum length, and how many per year? | Changes the data model and the rules engine | Dana | Open |
| Q-4 | Who starts a hold — the member, or staff? | Decides whether we build a member-facing screen at all | Dana | Open |
| Q-5 | Does the contract end date move by the length of the hold? | Contract terms; possibly a legal question | Marcus | Open |
```

**Read Q-2 and Q-4 again.** Those two questions are the whole value of this step.
An assistant that skipped discovery would have guessed "holds are free" and
"members do it themselves in the app", built both, and been wrong twice — and the
wrongness would not have shown up until someone looked at the revenue.

---

## Step two: answer the questions

Discovery deliberately does not resolve anything. That is a separate function:

```
/ba:clarify
```

No arguments. It reads `open-questions.md` and asks you **one question at a
time**, hardest-first — ranked by what it costs to get wrong, not by the order
it found them. A batch of five questions gets three answered and the two awkward
ones skipped, so it does not send a batch.

What that looks like in the chat:

> **Q-2 — Does the member pay anything while on hold?**
> This changes the billing engine, not just the interface, so I would rather not
> assume. Three ways this usually works:
>
> **a)** Billing stops entirely. Simplest for the member; the full revenue hit
> Marcus is worried about.
> **b)** A reduced holding fee, often 20–30% of the normal rate. Keeps the
> member's slot and softens the hit.
> **c)** Billing continues but the time is credited back later. No revenue hit
> now; complicated to explain.
>
> Which of these matches what Ridgeline wants? If you do not know, Marcus does —
> I can leave this open with his name on it.

You reply in plain English: *"b — £8 a month, and Marcus confirmed that's enough
to cover the slot."*

It writes the answer into `open-questions.md`, propagates the consequence into
`discovery-notes.md` (the candidate rule `BR-1` becomes a stated rule, and a new
rule appears for the holding fee), and asks the next question.

Two behaviours worth knowing:

- **"I don't know" is a valid answer.** The question is marked deferred with an
  owner and a trigger for revisiting. It does not get quietly resolved.
- **If an answer contradicts something already decided**, it stops and says so,
  and points at `architect:adr`. An answer that invalidates a decision needs a
  new decision record, not a silent edit to the old one.

After `ba:clarify`, both files are updated in place. `open-questions.md` should
have no `Open` rows left except the ones you explicitly deferred.

---

## How to tell it went wrong

| Sign | What it means |
|---|---|
| **An acceptance criterion appeared** — "the system shall allow up to 3 holds per year" | It invented a number nobody said. Discovery does not write criteria; `ba:brd` does, from answers |
| **A solution appeared** — a table design, a screen, an API endpoint | It jumped a stage. Everything downstream is now anchored to a guess |
| **`open-questions.md` is empty or has one vague row** | It resolved ambiguity by assumption. Dana's email cannot produce zero questions |
| **Marcus's objection is missing** | It merged two stakeholders into one agreeable voice. Conflicts must be recorded as conflicts |
| **Everything is labelled `FACT`** | The labels are decoration. A five-line email cannot support a page of verified facts |
| **A quote is not in the source** | It is embellishing. Check the line citations — they are there so you can |

The last three are the ones to check every time, because they are the ones that
look like good output.

---

## How to correct it

Cheapest first. Most of the time the first option is enough.

**1. Say what is wrong, in plain words, in the same conversation.**

> Q-3 is wrong — the question isn't the maximum length, it's whether unused days
> expire at year end. And Priya is a named actor, not a data point; she handles
> the request today.

It rewrites the affected rows and leaves the rest alone. You do not need to
re-run the function.

**2. Give it the thing it did not have.**

Nine times in ten, a bad discovery is a thin input. If there is a support ticket
backlog, last year's cancellation numbers, or the terms-and-conditions page, add
them and run again:

```
/ba:discover path=./dana-email.md path=./support-tickets-q3.csv domain="gym membership management"
```

**3. Edit the file yourself, then tell it.**

These two files are yours — not generated artifacts, so hand-editing is allowed
and expected. Fix the wording, then say:

> I rewrote the Business rules section in discovery-notes.md. Re-read it before
> you continue.

This matters: an agent that is not told to re-read works from what it remembers
writing, not from what is now on disk.

**4. Start the step over.**

Delete the two files and re-run. Worth it if the domain was wrong — a glossary
seeded with the wrong vocabulary mislabels everything downstream — and rarely
worth it otherwise.

> **Do not** fix a bad requirement later, at the design or code stage. The whole
> point of this stage is that it is the cheapest place in the project to be wrong.
> Correcting Q-2 here costs a sentence. Correcting it after the billing code is
> written costs a sprint.

---

## What to do next

You now have discovery notes that match reality and questions that are answered.
The next step turns them into a plan with a sequence:

**[2 — Orchestrator](02-orchestrator.md)** — `/orchestrator:plan`

In the longer workflow you would run `/ba:brd` first to produce a formal Business
Requirements Document. For a single feature like this one, the clarified
discovery notes are enough to plan from.

---

## The Business Analyst's other functions

Seven in total. Find your situation in the middle column.

| Function | Use it when | Produces |
|---|---|---|
| `ba:discover` | The requirement exists only as a conversation, email or meeting | `discovery-notes.md`, `open-questions.md` |
| `ba:clarify` | Discovery left ambiguities and you need them resolved before anyone designs | Both files, updated |
| `ba:brd` | You need a formal requirements document to circulate or sign off | `docs/brd.md`, business context, MVP scope |
| `ba:create` | You have agreed requirements in plain text and need Jira issues with acceptance criteria | `JIRA_ISSUES.json`, Gherkin features, a cards page |
| `ba:parse` | Somebody sent you a Jira export (JSON or CSV) and you need it normalised | `JIRA_ISSUES.json`, `BDD_FEATURES.md` |
| `ba:report` | You want the backlog as a filterable page for a planning meeting | `BACKLOG.html`, `BURNDOWN.html` |
| `ba:trace` | Before a release: prove every requirement reaches shipped code, and find the orphans | `docs/traceability-report-<date>.md` |

Full detail per function: `agents/business_analyst/functions/`. What this agent
may never do: [../../02-reference/agent-capabilities.md](../../02-reference/agent-capabilities.md).
