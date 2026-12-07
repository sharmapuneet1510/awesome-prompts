# 3 — Architect: record the decision, then design the thing

**The agent that writes down why.** It produces designs and decision records and
never a line of production code. It owns the one function in the entire system
that can write an Engineering Decision Record — and that record is what unblocks
the implementer in walkthrough 4.

Functions shown: `architect:adr`, then `architect:design`.
Before: [2 — Orchestrator](02-orchestrator.md). Next: [4 — Implementer](04-implementer.md).

---

## The situation

The plan flagged task 03:

> ⚠ Task 03 changes how billing is calculated and adds a state that did not
> exist before. That is a contract and data-shape change, so RULE 11a applies:
> it needs an Accepted ADR before implementation.

Ridgeline bills members monthly through a payment provider. A held membership has
to be charged £8 instead of the full rate, then put back on the original rate
afterwards. There is more than one way to make that happen, and the one you pick
is visible on members' bank statements for years.

That is what an ADR is for.

### What an ADR actually is, in one paragraph

A short, permanent note that says: here is what was true, here is the question we
faced, here are the options we really considered, here is what we chose, here is
why, and here is what got worse as a result. It is **never edited and never
deleted.** When a decision is replaced, you write a new ADR that supersedes the
old one, and the old one stays on disk.

That sounds like bureaucracy until the first time somebody asks "why on earth
does billing work like this?" eighteen months later — and there is an answer,
with the rejected alternatives still listed, so nobody wastes a week
re-discovering why the obvious approach does not work.

Full reasoning: *Why decisions are separate from state* in
[../../00-getting-started/concepts.md](../../00-getting-started/concepts.md).

---

## What you type

```
/architect:adr decision="bill a held membership at the £8 holding rate by swapping the subscription price, not by cancelling and recreating it" jira=RF-417
```

| The piece | What it does | Must you? |
|---|---|---|
| `decision=` | The decision, stated as an outcome. Write it as the thing you would say out loud | Effectively yes |
| `jira=RF-417` | The parent ticket. **Required** — the function refuses without it | Yes |
| `from=` | A technical analysis to source the options from, if you ran `architect:analyse` first | No |
| `supersede=ADR-0004` | The ADR this one replaces, if you are reversing an old decision | Only when reversing |

Write `decision=` as an **outcome**, not a topic. "Billing during holds" is a
subject heading; the version above is a decision. If you only have the topic, say
so in plain words and let it draft the options:

> Use architect:adr for Jira RF-417. We need to decide how billing works while a
> membership is held — I know the £8 figure but not how to implement it against
> the payment provider. Draft the options.

---

## What happens next

1. **It applies the trigger rule first, and may refuse.** Does this change a
   contract, a data shape, a dependency, or a failure mode? If not, it says so
   and stops without writing anything. A decision log full of trivia is a
   decision log nobody reads.
2. **It allocates the next ID** by scanning `docs/adr/`. Ridgeline had six, so
   this one is `ADR-0007`. IDs are never reused, even if an ADR is abandoned.
3. **It reads the context** — the Jira ticket, the existing ADRs, the current
   specification. If `ADR-0004` already decided which payment provider you use,
   this ADR has to live with that.
4. **It drafts all 13 fields.** Every one is mandatory. `none` is a valid value;
   blank is not.
5. **It states at least two genuine options.** This is the rule that makes ADRs
   worth keeping. If the second option is obviously bad, the decision was never
   actually made — and the function is instructed to go and find the real
   alternative rather than pad the file.
6. **It fills in what gets worse.** An ADR with only upside is marketing.
7. **It sets `Status: Proposed` and stops.** It gives you the file path and asks
   for approval.
8. **It waits.** Proposed → Accepted is a human-only step. It will not infer your
   approval from silence, from "ok", or from you asking a follow-up question.

---

## What it creates

| File | Holds | Who may change it |
|---|---|---|
| `docs/adr/ADR-0007-hold-billing-via-price-swap.md` | The decision, its options, and its consequences | Nobody, once Accepted. Supersede it instead |
| `docs/project-context/technical-debt.md` | A new `TD-n` row, if the decision knowingly incurs debt | The architect, by writing another ADR |

---

## What the output looks like

```markdown
# ADR-0007: Bill held memberships by swapping the subscription price

**Status:** Proposed
**Decision Type:** Business Logic
**Parent Jira:** RF-417
**Date:** 2026-12-07
**Supersedes:** none
**Superseded By:** none
**Related ADRs:** ADR-0004 (payment provider selection)

## Context
FACT: Each member has exactly one active subscription at the provider, created
at join time (src/billing/subscriptions.py:41).
FACT: The subscription price is the member's joining rate and is never changed
after creation; rate rises apply to new joiners only (src/billing/rates.py:17).
FACT: Membership has two states today, Active and Cancelled
(src/membership/models.py:28).

## Problem
A held membership must be charged £8/month for up to 3 months and then return
to the member's original rate. The provider offers no native "hold" concept, so
we must choose how to represent one.

## Options
### Option A — Cancel and recreate
Cancel the subscription at hold start; create a new one at £8; cancel that at
hold end; create a third at the original rate.
· Pros: uses only operations we already call.
· Cons: three subscription records per hold; the member's original rate exists
  only in our database, so a failed recreate loses it permanently; the bank
  statement shows a cancellation, which reads as "you cancelled my membership".

### Option B — Swap the price on the existing subscription
Keep one subscription for the member's lifetime. Swap its price to the £8 hold
rate at hold start, swap it back at hold end, with proration disabled.
· Pros: one subscription per member for life; the original rate stays on the
  record we are editing, so resume cannot lose it; resume is a single call.
· Cons: the invoice shows a price change rather than a line reading "hold", so
  support staff need to recognise it; depends on the provider keeping
  swap-without-proration semantics.

## Decision
DECISION: Swap the price on the existing subscription (Option B). The hold
record in our database is the source of truth for dates and limits; the
provider holds only the current price.

## Rationale
The deciding trade-off is what happens when the second provider call fails.
Under Option A a failure between "cancel" and "recreate" leaves the member with
no subscription and their original rate recoverable only from our own history.
Under Option B a failure leaves the member on the wrong price — wrong, but
visible, reversible, and never a loss of service. Billing reads worse under B;
failure behaves better. We optimised for the failure.

## Consequences
**Accepted:** Members' invoices will show a price change with no explanatory
line item, and support will field questions about it. We accept this in exchange
for the failure behaviour, and will add a note to the hold confirmation email.
**Enabled:** Resume becomes one call, so an end-of-hold job can retry safely.
Holds become auditable against a single subscription timeline.
**Technical Debt:** TD-7 — we rely on the provider disabling proration on price
swap. If that behaviour changes, holds mis-bill silently. Mitigation: assert the
charged amount in the end-of-month billing test.

## Affected Components
- `src/billing/subscriptions.py` — new `swap_price()`; proration explicitly off
- `src/membership/models.py` — new `Held` state and a `Hold` record
- `src/billing/rates.py` — read the pre-hold rate from the subscription

## Affected Tests
- `tests/billing/test_hold_billing.py` — new
- `tests/billing/test_subscriptions.py` — modified
- `tests/membership/test_states.py` — modified
```

What makes that a usable ADR rather than a form someone filled in:

- **Option A is a real option.** It is what most teams would do first, and the
  pros are honestly stated. The file is only valuable because the rejected option
  is credible.
- **The Rationale names the deciding trade-off** — failure behaviour versus
  invoice readability — rather than listing every pro and con again.
- **The Consequences admit the cost.** Support will get confused calls. That is
  written down, so nobody is surprised and nobody re-litigates it.
- **`Affected Components` and `Affected Tests` are specific paths.** These are
  how the reviewer in walkthrough 5 knows where to look.

### Approve it

```
/spec-gate:approve docs/adr/ADR-0007-hold-billing-via-price-swap.md
```

That flips `Status: Proposed` to `Status: Accepted`. Without the plugin, say
*"Accepted"* explicitly and the agent writes it.

Until that happens, the implementer in walkthrough 4 **will refuse to write the
billing code.** That is the point of the gate.

---

## The second half: the design

An ADR records one decision. It is not a design. With the decision Accepted, the
feature still needs a shape:

```
/architect:design requirements="specs/membership-freeze/requirements.md" context="existing Django monolith, Postgres, Stripe billing. ADR-0007 is Accepted."
```

This needs `requirements.md` at `Status: Approved` — the gate from walkthrough 2.
It produces `specs/membership-freeze/design.md`, the second gated artifact:

```markdown
# Membership Hold — Design

**Status:** Draft
**Feature:** membership-freeze
**Requirements:** specs/membership-freeze/requirements.md (Approved)
**Decisions:** ADR-0007 (Accepted)

## Architecture
A `Hold` record is added alongside `Membership`, holding the date range and the
pre-hold rate. Membership gains a `Held` state. A nightly job ends holds that
have reached their end date. Billing changes are confined to a new
`swap_price()` in the existing billing module — *Decided by: ADR-0007*.

## Components
### Hold model
Responsibility: the dates, the limits, and the pre-hold rate.
Fields: membership_id, starts_on, ends_on, pre_hold_rate, created_by, ended_at.
Rejects: overlapping holds, ranges over 3 months, a third hold in one year.

### Hold service
Responsibility: place, end, and resume. Calls billing. Writes the audit row.

### End-of-hold job
Responsibility: resume every hold whose end date has passed. Idempotent, so a
retry after a partial failure cannot double-resume.

## Data Flow
staff screen → hold service → (hold record, billing swap, audit row) → ...

## Error Handling
| Fails | Then |
|---|---|
| Billing swap fails on place | Hold is not created; staff see why; nothing partial persists |
| Billing swap fails on resume | Hold stays open, flagged `resume_failed`; the job retries; alert after 2 failures |
| Nightly job does not run | Members stay on £8 longer than agreed. Detected by a daily check for holds past their end date |
```

Then approve it, in order:

```
/spec-gate:approve specs/membership-freeze/design.md
```

> **Greenfield is different.** On a brand-new system `architect:design` also
> produces `system-architecture.md`, `api-contract.md`, `database-schema.md`,
> `ui-architecture.md` and `deployment-diagram.md`. Here we are adding a feature
> to a codebase that already has all of those, so `design.md` is the artifact
> that matters.

---

## How to tell it went wrong

| Sign | What it means |
|---|---|
| **The second option is a strawman** — "Option B: do nothing" | No decision was made; a preference was justified. Ask for the real alternative |
| **Consequences are all upside** | It is selling, not recording. Every real decision costs something |
| **`Status: Accepted` and you never approved it** | A rule violation. Set it back to `Proposed` and find out why |
| **An ADR for a variable rename** | ADR spam. The trigger rule exists to prevent this; say the change is not decision-bearing |
| **`Context` has no file citations** | `FACT:` without a path is an assertion. The claims about today's system must be checkable |
| **`Affected Components` says "the billing system"** | Too vague to review against. It should name files |
| **The design contradicts an Accepted ADR** | Stop. Either the design is wrong, or the ADR needs superseding — never both quietly |
| **It edited `current-technical-specification.md` directly** | That file is generated. See below |

---

## How to correct it

**1. Attack the options.** This is the highest-value correction available:

> Option A isn't the real alternative — nobody would cancel and recreate. The
> actual competing approach is a separate £8 subscription running in parallel
> with the main one paused. Redraft with that as Option A.

**2. Reject the reasoning, keep the decision.** Common, and worth doing:

> The decision is right but the Rationale is hand-waving. The reason we chose
> this is the failed-second-call case. Say that, and say what the member sees in
> each failure.

**3. To change an Accepted ADR, supersede it. Never edit it.**

```
/architect:adr supersede=ADR-0007 decision="bill holds through a separate £8 subscription; the provider changed price-swap proration in their March release" jira=RF-612
```

That writes `ADR-0013`, sets `ADR-0007` to `Superseded By: ADR-0013`, and leaves
ADR-0007's body untouched. A superseded ADR is not wrong — it was right when it
was written, and that record is what stops somebody re-introducing the design it
replaced.

**4. Never hand-edit the specification.** `docs/current-technical-specification.md`
is a projection of the Accepted ADRs, rebuilt from scratch each time. Editing it
is the most common way this system's guarantees get quietly broken: your text
survives until the next regeneration, then vanishes, and in the meantime the spec
disagrees with the decisions and nothing detects it. The correct sequence is:

```
1. Write or supersede the ADR
2. Approve it
3. /architect:spec          ← regenerates the specification
```

**5. If it refused, read the refusal.** `architect:adr` refuses when there is no
parent Jira, when the supersede target does not exist or is already superseded,
when the change does not meet the trigger rule, or when the decision contradicts
an Accepted ADR that you are not superseding. Each of those is a real problem in
the request, not an obstacle to work around.

---

## What to do next

You now have an Accepted ADR and an approved design. One gate remains before
code: the task breakdown.

**[4 — Implementer](04-implementer.md)** — `/implementer:full`

---

## The Architect's other functions

Nine in total — the busiest agent, because design and decision-recording both
live here.

| Function | Use it when | Produces |
|---|---|---|
| `architect:design` | A new system or feature needs a shape before code exists | `design.md`; on greenfield, the full architecture set |
| `architect:adr` | A change touches a contract, data shape, dependency or failure mode | `docs/adr/ADR-NNNN-….md` |
| `architect:spec` | An ADR was accepted and the specification must catch up | `docs/current-technical-specification.md`, regenerated |
| `architect:analyse` | A Jira ticket needs technical analysis against the real codebase before anyone estimates it | A technical analysis with options and risks |
| `architect:refactor` | An existing system needs restructuring, with a migration path and a way back | Migration plan, rollback strategy, risk assessment |
| `architect:schema` | The database design is the work: tables, indexes, migrations | DDL, migrations, index strategy |
| `architect:api` | The API contract is the work: endpoints, auth, errors, versioning | An OpenAPI contract |
| `architect:frontend` | The component structure needs deciding before anyone writes components | Component hierarchy, state management, prop APIs |
| `architect:a11y` | The interface must meet WCAG 2.1 AA and you need a plan, not an audit | An accessibility plan |

**What this agent may never do:** write production code, flip an ADR to Accepted
by itself, or hand-edit the current specification. Full list:
[../../02-reference/agent-capabilities.md](../../02-reference/agent-capabilities.md).
