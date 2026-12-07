# 4 — Implementer: the agent that refuses to start

**The only agent that writes production code**, and the strictest one. It checks
four things before it writes a single line, and if any of them is missing it
stops and tells you which. Most first encounters with this agent are a refusal.
A refusal is the feature.

Function shown: `implementer:full`.
Before: [3 — Architect](03-architect.md). Next: [5 — Quality](05-quality.md).

---

## The situation

Behind you: approved requirements, an Accepted `ADR-0007`, an approved
`design.md`. Ahead: six tasks, a Django codebase, and a billing module nobody
wants to break.

---

## First, what happens if you skip a step

This is the single most useful thing to see early, so here it is before the
successful run. You type:

```
/implementer:full path="specs/membership-freeze/" tech_stack="Python, Django, Postgres"
```

And nothing gets built:

```
Blocked by spec-gate: specs/membership-freeze/tasks.md is not approved. When
you have reviewed it, type: /spec-gate:approve specs/membership-freeze/tasks.md.
For a trivial change, type: /spec-gate:trivial <reason>.
```

**That is not an error.** Nothing crashed, nothing is misconfigured, and the
agent did not misunderstand you. The chain is requirements → design → tasks, each
approved in that order, and `tasks.md` has not been written yet, let alone
approved.

Read the message as a to-do list. It names the exact file and the exact command.

Generate the task breakdown — the design is approved, so this is now unlocked:

```
Generate the task breakdown for membership-freeze from the approved design.
```

You get `specs/membership-freeze/tasks.md`:

```markdown
# Membership Hold — Tasks

**Status:** Draft
**Feature:** membership-freeze
**Design:** specs/membership-freeze/design.md (Approved)

- [ ] task-01-hold-model.md — satisfies REQ-1, REQ-2
- [ ] task-02-hold-service.md — satisfies REQ-1, REQ-2
- [ ] task-03-billing-swap.md — satisfies REQ-1, REQ-2 · ADR-0007
- [ ] task-04-staff-screen.md — satisfies REQ-1, REQ-3
- [ ] task-05-audit-trail.md — satisfies REQ-4
- [ ] task-06-integration-tests.md — satisfies REQ-1, REQ-2, REQ-3, REQ-4
```

Every row cites a requirement. A row with no ID is a traceability violation and
will fail the release check later, so check that column before approving.

```
/spec-gate:approve specs/membership-freeze/tasks.md
```

Now the gate is open. Confirm it if you like:

```
/spec-gate:status
```

> **The four checks it runs** — the spec chain (requirements, design, tasks, all
> approved), the ADR gate (an Accepted ADR for any decision-bearing change),
> traceability (every task cites a requirement), and requirement citations in the
> code it is about to write. It refuses on any one of them, and it names which.

---

## What you type

```
/implementer:full path="specs/membership-freeze/" tech_stack="Python, Django, Postgres"
```

| The piece | What it does | Must you? |
|---|---|---|
| `path=` | The approved spec folder, or a single design file | Yes |
| `tech_stack=` | What to build it in. Omit it and the agent infers from the codebase — usually right, occasionally not | No, but say it anyway |
| `include_pipeline=false` | Skip the CI workflow. Default is on | No |
| `include_docker=false` | Skip the container files. Default is on | No |

On this feature both extras are worth switching off — Ridgeline's Django app
already has a pipeline and a Dockerfile, and regenerating them is noise:

```
/implementer:full path="specs/membership-freeze/" tech_stack="Python, Django, Postgres" include_pipeline=false include_docker=false
```

**On another assistant:**

> Use implementer:full on specs/membership-freeze/. Python, Django, Postgres.
> Don't regenerate the pipeline or the Dockerfile, they already exist.

### Why `full` and not `build` then `test` then `doc`

`implementer:full` runs code → tests → docs → pipeline → container in **one
pass, in one conversation**. Running them separately looks tidier and produces
worse output: by the time you invoke `implementer:test`, the conversation that
produced the code is gone, so the agent re-reads the finished files and writes
tests against what the code *does* rather than what it was *supposed to do*.

Tests written from the implementation always pass. That is their problem.

Use the separate functions when you are adding tests to code that already
exists — which is a different job, and a real one.

---

## What happens next

Seven phases, in one conversation:

| Phase | Does | Watch for |
|---|---|---|
| 1 | Parse the spec and tasks | It should restate the tasks back; if the restatement is wrong, stop it now |
| 2 | Generate the code | Files appear under `src/` |
| 3 | Generate the tests | RULE 2: happy path, edge case, error case, boundary values — for everything it wrote |
| 4 | Generate the docs | Docstrings in the code, plus `docs/` |
| 5 | Pipeline | Skipped here |
| 6 | Container | Skipped here |
| 7 | Package for review | `IMPLEMENTATION.md`, ready for a pull request |

It works task by task, in the dependency order the plan set — task 01 first,
because everything depends on the model.

Expect it to pause and ask. "Task 03 says proration must be off; the existing
`swap_price` helper doesn't take a proration argument. Add the parameter, or add
a new function?" An implementer that never asks anything on a six-task feature
is not being efficient.

---

## What it creates

| Path | Holds |
|---|---|
| `src/` | The feature code. Here: the `Hold` model, the service, the billing swap, the staff view, the audit writer |
| `tests/` | Tests for all of it, at 95%+ coverage with the four RULE 2 cases |
| `docs/` | `API.md`, `ARCHITECTURE.md`, `SETUP.md`, and docstrings in the source |
| `IMPLEMENTATION.md` | What was built, which requirement each piece satisfies, what is left |
| `.github/workflows/`, `Dockerfile`, `docker-compose.yml` | Only when the extras are on |

---

## What the output looks like

The code, abridged — note the citation in the docstring:

```python
# src/membership/models.py

class MembershipState(models.TextChoices):
    ACTIVE = "active", "Active"
    HELD = "held", "Held"            # REQ-1
    CANCELLED = "cancelled", "Cancelled"


class Hold(models.Model):
    """A period during which a membership is held.

    Satisfies REQ-1 (place a hold) and REQ-2 (resume at the original rate).
    The pre-hold rate is stored here because the subscription's own price is
    overwritten during the hold — see ADR-0007.
    """

    MAX_DAYS = 92                    # REQ-1: up to 3 months
    MAX_PER_YEAR = 2                 # REQ-1: twice per calendar year

    membership = models.ForeignKey(Membership, on_delete=models.PROTECT,
                                   related_name="holds")
    starts_on = models.DateField()
    ends_on = models.DateField()
    pre_hold_rate = models.DecimalField(max_digits=7, decimal_places=2)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT)
    ended_at = models.DateTimeField(null=True, blank=True)

    def clean(self):
        if (self.ends_on - self.starts_on).days > self.MAX_DAYS:
            raise ValidationError(
                f"A hold may not exceed {self.MAX_DAYS} days."     # REQ-1
            )
        if self.membership.holds_in_year(self.starts_on.year) >= self.MAX_PER_YEAR:
            raise ValidationError(
                f"A membership may be held {self.MAX_PER_YEAR} times "
                f"per calendar year."                               # REQ-1
            )
```

The tests, abridged — the names are the `given_when_then` form RULE 2 requires:

```python
# tests/membership/test_hold_rules.py

def given_a_93_day_range_when_validating_then_rejects():
    # Arrange
    hold = make_hold(starts_on=date(2026, 1, 1), ends_on=date(2026, 4, 4))
    # Act / Assert
    with pytest.raises(ValidationError, match="may not exceed 92 days"):
        hold.clean()


def given_two_holds_this_year_when_placing_a_third_then_rejects():
    membership = make_membership()
    make_hold(membership, starts_on=date(2026, 1, 1), ends_on=date(2026, 2, 1))
    make_hold(membership, starts_on=date(2026, 5, 1), ends_on=date(2026, 6, 1))

    with pytest.raises(ValidationError, match="2 times per calendar year"):
        make_hold(membership, starts_on=date(2026, 9, 1),
                  ends_on=date(2026, 10, 1)).clean()


def given_a_hold_at_exactly_92_days_when_validating_then_accepts():
    # Boundary: 92 is allowed, 93 is not.
    hold = make_hold(starts_on=date(2026, 1, 1), ends_on=date(2026, 4, 3))
    hold.clean()        # does not raise


def given_a_billing_failure_on_place_when_holding_then_nothing_persists():
    # The error case ADR-0007 was chosen for.
    with mock_billing_failure():
        with pytest.raises(BillingUnavailable):
            place_hold(membership, starts_on=TODAY, ends_on=TODAY + 30)
    assert membership.holds.count() == 0
    assert membership.state == MembershipState.ACTIVE
```

`IMPLEMENTATION.md`:

```markdown
# Membership Hold — Implementation Record

**Feature:** membership-freeze · **Jira:** RF-417 · **Decisions:** ADR-0007

| Task | Requirement | Files | Tests |
|---|---|---|---|
| 01 Hold model | REQ-1, REQ-2 | src/membership/models.py, migrations/0014 | tests/membership/test_hold_rules.py |
| 02 Hold service | REQ-1, REQ-2 | src/membership/holds.py | tests/membership/test_hold_service.py |
| 03 Billing swap | REQ-1, REQ-2 | src/billing/subscriptions.py | tests/billing/test_hold_billing.py |
| 04 Staff screen | REQ-1, REQ-3 | src/staff/views/holds.py, templates/ | tests/staff/test_hold_views.py |
| 05 Audit trail | REQ-4 | src/audit/writers.py | tests/audit/test_hold_audit.py |
| 06 Integration | all | — | tests/integration/test_hold_lifecycle.py |

Coverage: 96% on changed files (pytest --cov, output below).

## Not done
- The nightly end-of-hold job is written but not scheduled. Scheduling is
  deployment configuration — see docs/SETUP.md.
- TD-7 from ADR-0007 (proration assumption) is asserted in
  tests/billing/test_hold_billing.py::given_a_price_swap_when_billing_then_charges_8_exactly.
```

Two details that distinguish good output from plausible output:

- **The requirement IDs are in the code**, in docstrings and beside constants.
  That is what lets the reviewer check conformance without guessing.
- **"Not done" exists.** An implementation record with no open items is usually
  incomplete rather than perfect.

---

## How to tell it went wrong

| Sign | What it means |
|---|---|
| **It wrote code and the gate was never approved** | The most serious failure in the system. Read [../../02-reference/rules.md](../../02-reference/rules.md), and install `spec-gate` so it cannot happen again |
| **Files changed that no task mentioned** | A surgical-changes violation. It tidied something on the way past. Revert those files |
| **Every test passes first time, including the error cases** | Suspicious. Break one deliberately and confirm the test fails |
| **Tests assert on mocks** — `assert mock_billing.called` | It tested that the code calls a function, not that the behaviour is right. Ask for an assertion on the charged amount |
| **"95% coverage" with no output** | A claim, not a measurement. Ask for the `pytest --cov` output. Claims must be checkable |
| **No requirement IDs anywhere in the code** | Nothing connects this code to what was agreed. The reviewer cannot do their job, and `ba:trace` will flag it |
| **A decision appears that no ADR covers** — a new library, a changed contract | Stop. That needed `architect:adr` first |
| **It changed the spec or the ADR to match the code** | Backwards. The spec is the contract; code that disagrees with it is the thing that is wrong |

The last one is worth saying twice. If an agent "fixes" a mismatch by editing the
requirement, the project has lost its only record of what was agreed.

---

## How to correct it

**1. If it refused: read the refusal and do what it says.** It names the file and
the command. Nine times in ten, that is the whole fix.

The refusals you will meet, and what each means:

| Refusal | Means | Do |
|---|---|---|
| `tasks.md is not approved` | The chain is incomplete | Approve it, in order |
| No Accepted ADR for a decision-bearing change | Billing/contract/dependency change with no record | Walkthrough 3, then come back |
| A task cites no requirement | Traceability break | Fix `tasks.md`, re-approve |
| `only the user approves` | It tried to approve its own work and was blocked | Approve it yourself. Do not work around this |

**2. Scope it down, explicitly.** The most common real problem is an agent that
did more than it was asked:

> You reformatted `src/billing/rates.py` and renamed two variables in it. Only
> the `pre_hold_rate` read was in scope. Revert that file to HEAD and reapply
> just that change.

`git diff --stat` before accepting anything is a good habit. If the diff touches
files no task mentions, that is the conversation to have.

**3. Reject a test for the right reason.** Be specific about what you want
asserted:

> `test_hold_billing.py` asserts that `swap_price` was called. That is not the
> requirement. Assert that the member is charged exactly £8.00 on the next
> billing date, and that proration did not add a line.

**4. Fix the plan, not the code.** If the code is wrong because the task was
wrong, do not patch the code:

```
1. Correct specs/membership-freeze/design.md
2. /spec-gate:approve specs/membership-freeze/design.md    ← the edit voided it
3. Regenerate tasks.md, approve it
4. Re-run implementer:full for that task only
```

Slower, and the only version that leaves the project consistent. Patching the
code leaves a design on disk that describes software you no longer have.

**5. Re-run one task, not all six.**

> Task 03 only. Leave tasks 01, 02, 04, 05 and 06 alone — they're reviewed and I
> don't want them regenerated.

**6. When you are genuinely stuck**, the fastest way out is usually not another
instruction to the implementer. Two other agents are better at this:

- `/quality:diagnose` — conversational investigation of what is actually
  happening, across code, config and database.
- `/quality:debug` — root cause, failure mechanism, and a regression test.

---

## What to do next

The code exists, the tests pass, the record is written. Open a pull request —
`/orchestrator:pr` will package it — and then have it checked by somebody whose
job is not to be pleased with it.

**[5 — Quality](05-quality.md)** — `/quality:review pr=128`

---

## The Implementer's other functions

Seven in total. The narrowest remit in the system, deliberately.

| Function | Use it when | Produces |
|---|---|---|
| `implementer:full` | The chain is approved and you want the whole task built in one pass | Code, tests, docs, and optionally pipeline and container |
| `implementer:build` | You want the code only — tests and docs are coming from elsewhere | `src/` |
| `implementer:test` | Code already exists and needs tests. A real job, and a different one | `tests/`, a coverage report |
| `implementer:doc` | Code exists and is undocumented | Docstrings, `docs/API.md`, `docs/ARCHITECTURE.md`, `docs/SETUP.md` |
| `implementer:pipeline` | The project needs CI — Actions, GitLab CI, Jenkins, CircleCI, Azure | Workflow files |
| `implementer:docker` | The project needs containerising | `Dockerfile`, `docker-compose.yml` |
| `implementer:iac` | The infrastructure needs defining as code | Terraform, CloudFormation, or Kubernetes manifests |

**What this agent may never do:** write feature code before the chain is
approved, implement a decision-bearing change with no Accepted ADR, refactor
outside the change's blast radius, or ship code without the tests RULE 2
requires. Full list:
[../../02-reference/agent-capabilities.md](../../02-reference/agent-capabilities.md).
