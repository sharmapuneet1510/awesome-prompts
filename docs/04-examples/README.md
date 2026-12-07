# Examples

**Worked scenarios**, organised by the agent doing the work.

For *what to run*, see [../01-workflows/](../01-workflows/). These show a full
run in detail, including the output.

---

## New to this? Start here

[**walkthroughs/**](walkthroughs/) — five agents, one feature, from a manager's
email to a reviewed pull request. Written for someone who has never used an AI
coding assistant: the exact words you type, what the agent does with them, which
files appear, what is inside them, and what to do when the result is wrong.

| # | Agent | Functions shown |
|---|---|---|
| 1 | [Business Analyst](walkthroughs/01-business-analyst.md) | `ba:discover`, `ba:clarify` |
| 2 | [Orchestrator](walkthroughs/02-orchestrator.md) | `orchestrator:plan` |
| 3 | [Architect](walkthroughs/03-architect.md) | `architect:adr`, `architect:design` |
| 4 | [Implementer](walkthroughs/04-implementer.md) | `implementer:full` |
| 5 | [Quality](walkthroughs/05-quality.md) | `quality:review` |

Each one also maps that agent's remaining functions to the real-life situation
that calls for them. The files below are the reference-grade version, for readers
who already know the system.

---

## Every example

| File | Scenarios |
|---|---|
| [walkthroughs/](walkthroughs/) | Membership hold at a gym chain, carried through all five agents with every prompt, file and correction spelled out |
| [orchestrator.md](orchestrator.md) | E-Commerce MVP (greenfield, requirements → launch) · Legacy system modernisation (monolith → microservices) |
| [architect.md](architect.md) | Real-Time Chat (C4 topology, OpenAPI, PostgreSQL DDL, React hierarchy, WCAG audit) · Monolith → microservices with strangler pattern and zero-downtime migration |
| [implementer.md](implementer.md) | Auth service: build → test → doc, then pipeline → Docker → Kubernetes |
| [quality.md](quality.md) | PR review · Codebase audit · Security audit · Performance analysis · Bug RCA · Batch review |
| [general.md](general.md) | Assorted shorter examples across the system |
| [nemesis-defeated.md](nemesis-defeated.md) · [nemesis-survived.md](nemesis-survived.md) | NEMESIS worked reports: a `PASS` that is defeated, and one that survives · config template: [nemesis-config.example.yml](nemesis-config.example.yml) |
| [html-run-report.html](html-run-report.html) | A filled `html_report_skill` run report — the super-skills upgrade itself: steps, artifacts, labelled claims, gates, open items |

---

## By workflow

| Workflow | Example |
|---|---|
| [01 New project](../01-workflows/01-start-new-project.md) | [orchestrator.md](orchestrator.md) — E-Commerce MVP; [architect.md](architect.md) — Chat design |
| [02 From a conversation](../01-workflows/02-feature-from-conversation.md) | [walkthroughs/](walkthroughs/) — membership hold, all five agents |
| [03 From a requirement](../01-workflows/03-feature-from-requirement.md) | [implementer.md](implementer.md) — Auth service |
| [05 Record a decision](../01-workflows/05-record-a-decision.md) | [walkthroughs/03-architect.md](walkthroughs/03-architect.md) — ADR-0007, options and all |
| [04 Understand a codebase](../01-workflows/04-understand-a-codebase.md) | [quality.md](quality.md) — Codebase audit |
| [06 Review a PR](../01-workflows/06-review-a-pull-request.md) | [quality.md](quality.md) — PR review |
| [07 Production incident](../01-workflows/07-fix-production-incident.md) | [quality.md](quality.md) — Bug RCA |
| [08 Audit security](../01-workflows/08-audit-security.md) | [quality.md](quality.md) — Security audit |
| [09 Optimise performance](../01-workflows/09-optimise-performance.md) | [quality.md](quality.md) — Performance analysis |
| [10 Modernise legacy](../01-workflows/10-modernise-legacy-system.md) | [orchestrator.md](orchestrator.md) · [architect.md](architect.md) — brownfield |
| [11 Set up CI/CD](../01-workflows/11-set-up-cicd.md) | [implementer.md](implementer.md) — pipeline, Docker, K8s |

---

## Gaps

Of the companion functions added in v5.0.0, three now have worked examples in
[walkthroughs/](walkthroughs/): `ba:discover`, `ba:clarify` and `architect:adr`.

**Still without one:** `ba:brd`, `ba:trace`, `architect:analyse`,
`architect:spec`, `quality:observe`, `quality:qa`. Walkthroughs 3 and 5 show
where four of those six sit in the chain and what to type, but not their output.
Until a full example exists, the function files are the closest thing:
`agents/business_analyst/functions/`, `agents/architect/functions/`, and
`agents/quality/functions/`.

Listed here rather than left as a dead link.

---

## Age

[walkthroughs/](walkthroughs/) dates from December 2026 and matches the current
function set.

The four per-agent files — [orchestrator.md](orchestrator.md),
[architect.md](architect.md), [implementer.md](implementer.md),
[quality.md](quality.md) — and [general.md](general.md) date from June 2026 and
describe the system as it was at 28–31 functions. The command chains they show
still work; they simply do not cover the newer functions. Counts inside them are
stale — the verified numbers are in
[../02-reference/README.md](../02-reference/README.md).
