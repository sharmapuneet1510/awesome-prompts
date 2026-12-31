# 5 — Quality: the agent that will not fix anything

**It finds problems and refuses to solve them.** No edits, no commits, no quiet
cleanups. Every finding comes with the file and line that evidences it, ranked by
severity, and handing a finding back to the implementer is your decision, not
its own.

That restraint is the design. A reviewer allowed to fix things fixes the easy
ones and stops reporting the hard ones.

Function shown: `quality:review`.
Before: [4 — Implementer](04-implementer.md).

---

## The situation

Pull request **#128** is open: the `Hold` model, the service, the £8 billing
swap, the staff screen, the audit trail, and 41 new tests. All green. Coverage
96%.

Everything looks finished. This is exactly when a review earns its keep.

---

## What you type

```
/quality:review pr=128
```

With a depth, for a change that touches billing:

```
/quality:review pr=128 depth=high
```

| The piece | What it does | Must you? |
|---|---|---|
| `pr=128` | The GitHub PR number | Yes |
| `depth=` | `low`, `medium` or `high`. High reads the surrounding code, not only the diff | No — default is medium |

**Use `depth=high` when the change touches money, auth, or data migration.** The
difference is scope: a medium review reads what changed, a high review reads what
the change assumes. The second finding below could only be found by the second
kind.

**On another assistant**, where there is no GitHub integration:

> Use quality:review on the current branch against specs/membership-freeze/ and
> ADR-0007. Review depth high.

---

## What happens next

Six phases, in order:

| Phase | Asks |
|---|---|
| 1 Correctness | Logic errors, unhandled edge cases, type safety |
| 2 Security | OWASP Top 10, injection, auth, secrets |
| 3 Performance | Query patterns, caching, algorithmic cost |
| 4 Testing | Coverage, and whether the tests assert the behaviour or just the calls |
| 5 Documentation | Docstrings, examples, whether a newcomer could follow it |
| 6 Requirements | Does this satisfy `REQ-1` … `REQ-4`, and does anything here satisfy nothing |

Phase 6 is the one that distinguishes this from a linter. It reads
`specs/membership-freeze/requirements.md` and `ADR-0007` and compares them
against the code — so it can find a requirement with **no implementation at
all**, which no amount of reading the diff will reveal.

It also runs the Traceability Rule: every changed file should trace to a task,
every task to a requirement.

---

## What it creates

| File | Holds |
|---|---|
| `REVIEW.md` | The findings, ranked, each with evidence |
| `SCORE.json` | The numbers — per-phase scores, coverage, counts |
| `comments/` | The same findings formatted as inline PR comments, ready to post |

It does **not** change the code. Not a formatting fix, not a typo.

---

## What the output looks like

`REVIEW.md`, abridged:

```markdown
# Review — PR #128: Membership hold

**Verdict:** CHANGES REQUESTED · **Jira:** RF-417 · **Decisions:** ADR-0007
**Coverage:** 96% on changed files · **Tests:** 41 added, 41 passing

## Requirement conformance

| Requirement | Criterion | Status | Evidence |
|---|---|---|---|
| REQ-1 | Record hold, set state Held | Satisfied | src/membership/holds.py:34 |
| REQ-1 | Refuse gym entry while Held | **Not implemented** | F-2 |
| REQ-1 | Bill £8 instead of full rate | Satisfied | src/billing/subscriptions.py:102 |
| REQ-1 | Reject holds over 3 months | Satisfied | src/membership/models.py:51 |
| REQ-1 | Reject a third hold in a year | Satisfied | src/membership/models.py:56 |
| REQ-2 | Resume at the pre-hold rate | Satisfied | src/membership/holds.py:71 |
| REQ-2 | Extend contract by days held | Satisfied, with F-1 | src/membership/holds.py:88 |
| REQ-3 | Hold visible to staff | Satisfied | src/staff/views/holds.py:22 |
| REQ-4 | Audit every hold action | Satisfied | src/audit/writers.py:19 |

## Findings

### F-1 · HIGH · Correctness
**The end-of-hold job double-extends the contract when it retries.**

Evidence: `src/membership/holds.py:88`

    membership.contract_ends_on += timedelta(days=hold.days_held())
    hold.ended_at = timezone.now()
    membership.save()

The extension is applied before `ended_at` is set, and the two writes are not in
a transaction. A failure between them leaves `ended_at` null, so the next run of
the nightly job selects the same hold and extends the contract again.

`design.md` states the job is idempotent. It is not.

Impact: a member whose resume partially fails gets free membership — one extra
day per retry, silently, with no error anywhere.

Required: wrap both writes in one transaction, and select on `ended_at IS NULL`
with a row lock. Add a test that runs the job twice and asserts the contract end
date is unchanged on the second run.

### F-2 · HIGH · Requirement gap
**Nothing stops a held member entering the gym.**

Evidence: `src/access/turnstile.py:34`

    if membership.state == MembershipState.CANCELLED:
        return deny("Membership cancelled")
    return allow()

Access control tests one state. `HELD` was added in this PR and never added
here, so held members keep full access while paying £8.

REQ-1 requires: "WHEN a membership is Held THE SYSTEM SHALL refuse gym entry for
that member."

No task covered this. `tasks.md` has no task for access control — the gap is in
the plan, not only the code.

Required: deny entry when state is not ACTIVE, rather than when it is CANCELLED.
Add the test. Consider whether `tasks.md` should have caught this.

### F-3 · MEDIUM · Testing
**The billing test asserts the call, not the charge.**

Evidence: `tests/billing/test_hold_billing.py:48`

    assert mock_stripe.Subscription.modify.called

This passes if the price swapped to £80 instead of £8. ADR-0007 names proration
as technical debt TD-7 and says the charged amount is asserted — it is not.

Required: assert the resulting charge is exactly £8.00 and that no proration
line was added.

### F-4 · LOW · Documentation
`Hold.MAX_DAYS = 92` has no comment explaining why 92 and not 90.
Evidence: `src/membership/models.py:28`. REQ-1 says "3 months"; 92 is the longest
three consecutive months. Worth one line, for whoever reads it in a year.

## Summary

| Severity | Count |
|---|---|
| HIGH | 2 |
| MEDIUM | 1 |
| LOW | 1 |

Two HIGH findings block. F-2 is a requirement with no implementation and was not
caught by the tests, because the tests were written from the tasks and no task
covered it.
```

`SCORE.json`:

```json
{
  "pr": 128,
  "verdict": "CHANGES_REQUESTED",
  "scores": {
    "correctness": 6, "security": 9, "performance": 9,
    "testing": 7, "documentation": 8, "requirements": 6
  },
  "coverage_changed_files": 0.96,
  "findings": {"high": 2, "medium": 1, "low": 1},
  "requirements_satisfied": 8,
  "requirements_total": 9
}
```

**Look at what the two HIGH findings have in common.** Both passed the tests.
Both passed 96% coverage. F-2 is a requirement that nobody implemented, and the
only reason it surfaced is that the reviewer read `requirements.md` rather than
only the diff. "All tests green" and "does what we agreed" are different claims.

---

## How to tell it went wrong

| Sign | What it means |
|---|---|
| **It edited the code** | A boundary violation. Revert it. This agent reports; `implementer` fixes |
| **A finding has no file and line** | Not a finding, an opinion. Ask for the evidence or drop it |
| **"Looks good to me"** with nothing else | It did not do the work. Re-run with `depth=high` and name the requirements file |
| **`PASS` with unresolved HIGH findings** | Contradictory. A HIGH finding blocks until it is fixed or explicitly accepted by you |
| **Findings are all style** — naming, imports, formatting | It ran out of depth at phase 1. Those belong to a linter |
| **The requirement table is missing** | Phase 6 did not run, which is the phase that matters most. Point it at `specs/membership-freeze/requirements.md` |
| **It wrote an ADR** | Not allowed. It may *propose* one; only `architect:adr` writes one |
| **It scored a `quality:observe` run** | Wrong function. `observe` reports conformance and never scores — see below |

---

## How to correct it

### Acting on a finding

The reviewer does not fix. Hand the finding over, by ID:

```
/implementer:build Fix F-1 and F-2 from REVIEW.md. F-1: one transaction around both writes, select on ended_at IS NULL with a row lock, plus a test that runs the job twice. F-2: deny entry unless the state is ACTIVE, plus a test. Do not touch anything else in the PR.
```

Then re-review only what changed:

```
/quality:review pr=128 depth=high
```

F-2 also exposed a planning gap — no task covered access control. That is worth
fixing where it happened:

> Add a task to specs/membership-freeze/tasks.md for the access-control change,
> citing REQ-1.

Editing `tasks.md` voids its approval, so approve it again. That is the gate
working.

### Disagreeing with a finding

Reviews are wrong sometimes. Push back with specifics, and ask for the mechanism
rather than arguing about the conclusion:

> F-3: the charge amount is asserted, in
> `tests/integration/test_hold_lifecycle.py:112`. Check that file before keeping
> this finding.

Or:

> F-1: show me the sequence of events that produces the double extension. If the
> job runs under `select_for_update` in `jobs/nightly.py`, it cannot, and the
> finding is a false positive.

A good review withdraws a finding when shown the counterexample, and says which
evidence changed its mind. One that restates the finding more forcefully, or
agrees instantly without checking, is not reviewing — it is matching your tone.
Both failures are worth noticing, because both feel like being listened to.

### Accepting a finding without fixing it

Legitimate, and better recorded than ignored:

> F-4 accepted, not fixing now. Add it to technical-debt.md as a TD row against
> RF-417.

### When you want conformance without a score

`quality:review` scores and proposes fixes. Its sibling `quality:observe` does
neither:

```
/quality:observe
```

It compares four things — the requirement, the ADR, the specification and the
tests — against the code, and reports only what differs. No scores, no severity,
no suggested fixes, no ADR. Use it when you want to know whether the code matches
what was agreed and specifically do not want an opinion about whether the code is
any good.

Run `observe` **before** `review` when both are planned. Conformance first,
judgement second; the other order lets a quality score colour the question of
whether the thing does what was asked.

---

## Before you ship

Two steps close the loop:

```
/ba:trace
```

Follows the chain end to end — requirement → Jira → ADR → specification → code →
tests → PR → release — and reports every break. It is what catches an orphan: a
requirement with no code, or code satisfying nothing anybody asked for.

```
/quality:qa
```

Folds what this feature taught into the five reusable suites, so the next release
still checks it. F-1 in particular belongs in the regression suite with its
incident cited.

---

## The Quality agent's other functions

Ten in total, split across two jobs that are deliberately kept apart.

**Conformance** — does the code match what was agreed? Reports only.

| Function | Use it when | Produces |
|---|---|---|
| `quality:observe` | You want the four-way comparison with no opinion attached | Observations, and sometimes a proposed ADR |

**Judgement** — is the code any good? Scores and proposes.

| Function | Use it when | Produces |
|---|---|---|
| `quality:review` | A pull request needs checking against its requirements | `REVIEW.md`, `SCORE.json`, `comments/` |
| `quality:audit` | A whole codebase needs assessing — architecture, duplication, tech debt | Audit report, health metrics, a debt roadmap |
| `quality:security` | Before launch, or after a scare: auth, injection, data protection | Findings by severity, attack scenarios, remediation |
| `quality:perf` | Something is slow and you need the cause, not a guess | Bottleneck analysis, optimisations, scalability projection |
| `quality:report` | A stakeholder wants one document covering all of the above | A combined quality report |
| `quality:batch-review` | Several PRs need reviewing together — a release, or a contractor handover | One report with per-PR tabs |

**Production and upkeep.**

| Function | Use it when | Produces |
|---|---|---|
| `quality:debug` | Something is broken in production and the cause is unknown | Root cause, failure mechanism, regression tests |
| `quality:diagnose` | You cannot describe the problem well enough to debug it yet | A conversational investigation, then options |
| `quality:qa` | After a release: keep the five reusable suites current | `docs/project-context/quality/*.md` |

**What this agent may never do:** edit the code under review, write an ADR, score
anything in `quality:observe`, or state a finding without the file, line or
output that evidences it. Full list:
[../../02-reference/agent-capabilities.md](../../02-reference/agent-capabilities.md).

---

## That is the whole loop

```
Dana's email
  → ba:discover, ba:clarify     discovery-notes.md, open-questions.md
  → orchestrator:plan           requirements.md          ◆ you approve
  → architect:adr               ADR-0007                 ◆ you accept
  → architect:design            design.md                ◆ you approve
  → task generation             tasks.md                 ◆ you approve
  → implementer:full            src/, tests/, docs/
  → quality:review              REVIEW.md — two HIGH findings
  → implementer:build           the fixes
  → ba:trace                    the chain holds
```

Four approvals, each of which stopped something from happening until a person
read it. One decision record that will still explain the billing behaviour after
everyone involved has left. And two serious bugs found by comparing code against
a document rather than against itself.

Shorter version of all five walkthroughs, for when you no longer need the
explanations: [../../01-workflows/02-feature-from-conversation.md](../../01-workflows/02-feature-from-conversation.md).
