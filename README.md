<div align="center">

# awesome-prompts

**Spec-driven engineering for AI coding assistants.**<br/>
Your assistant stops and asks before it builds the wrong thing — then leaves a record of why.

[![CI](https://github.com/sharmapuneet1510/awesome-prompts/actions/workflows/ci.yml/badge.svg)](https://github.com/sharmapuneet1510/awesome-prompts/actions/workflows/ci.yml)
[![5 agents](https://img.shields.io/badge/agents-5-0969da?style=flat-square)](docs/02-reference/agents.md)
[![43 functions](https://img.shields.io/badge/functions-43-0969da?style=flat-square)](docs/02-reference/functions.md)
[![44 skills](https://img.shields.io/badge/skills-44-0969da?style=flat-square)](docs/02-reference/skills.md)
[![8 platforms](https://img.shields.io/badge/platforms-8-0969da?style=flat-square)](docs/01-workflows/14-export-to-platforms.md)
[![MIT license](https://img.shields.io/badge/license-MIT-0969da?style=flat-square)](LICENSE)

[**⚡ 5-min quick start**](docs/00-getting-started/quickstart-5min.md) · [Get started](#quick-start) · [Workflows](docs/01-workflows/) · [Concepts](docs/00-getting-started/concepts.md) · [Reference](docs/02-reference/) · [Examples](docs/04-examples/)

</div>

---

## Why

AI assistants are fast and confident — including when they are wrong. They guess a requirement, build on the guess, and write documentation that hardens the guess into fact.

This repository gives an assistant two things it lacks:

- **Gates** that make it stop and ask you before it proceeds.
- **Labels** that keep a guess from being mistaken for a decision.

It works with Claude, Copilot, Cursor, Windsurf, Gemini, Continue, OpenAI, and Aider.

## ✨ What's New

**v5.0.1 — super skills.** Every one of the 43 skills now opens with a **Quick Card** — use when, inputs, outputs, steps, done when, and which section to load on demand. The 43 cards together are about 8.5% of the full skill text, so an assistant reads the card and loads the body only when it needs it.

- **HTML run reports** — a run that changes files leaves one self-contained page: what was asked, each step, every file touched, labelled claims, gates, open items ([`html_report_skill`](skills/html_report_skill.md))
- **Senior defaults** — the advanced rules that matter most, on each of the 23 coding and build skills
- **Five new skills, each built from files that ran** — an SQL Server DBA (blockers, deadlocks, indexes, partitioning), project setup (one library per use case, rules, `AGENTS.md`), Maven, Python project tooling, and Ansible
- **Corrected skills** — examples that now run: a backend login that no longer leaks which emails exist, an OpenTelemetry setup that resolves, a Lombok entity that stays in its `HashSet`, and 115 code fences that now close
- **[Skills playbook](docs/01-workflows/skills-playbook.md)** — which skills each SDLC stage loads, requirement to release

Details, measurements, and what was not done: [docs/02-reference/SUPER_SKILLS_ENHANCEMENT.md](docs/02-reference/SUPER_SKILLS_ENHANCEMENT.md).

**v5.0.0** — stability release: the test suite runs on a fresh clone, six mutable default arguments fixed and guarded by ruff B006, and `.claude/` exports regenerated. See [CHANGELOG.md](CHANGELOG.md) or the [release notes](https://github.com/sharmapuneet1510/awesome-prompts/releases/tag/v5.0.0).

## How it works

```mermaid
flowchart LR
    REQ(["Requirement<br/>or conversation"]) --> G1{{"Requirements<br/>approved"}}
    G1 --> DES["Design"] --> G2{{"Design<br/>approved"}}
    G2 --> TSK["Tasks"] --> G3{{"Tasks<br/>approved"}}
    G3 --> BLD["Build · test · docs"]
    ADR{{"ADR accepted"}} -.->|"contract, data shape,<br/>dependency or failure<br/>mode changes"| BLD
    BLD --> OBS["Observe + QA"] --> G5{{"Traceability<br/>clean"}} --> REL(["Release"])

    classDef gate stroke:#d29922,stroke-width:2px
    class G1,G2,G3,G5,ADR gate
```

<sub>Simplified. Six gates in all; the sixth guards the specification itself ([below](#the-idea)). With the `spec-gate` plugin, the first three and ADR acceptance are **enforced by hooks**; the rest are rules the assistant follows.</sub>

## Quick start

**1. Install**

```bash
git clone https://github.com/sharmapuneet1510/awesome-prompts.git
cd awesome-prompts
pip install -e .
```

<sub>Not published to PyPI — install from the clone. A container image is planned but not yet available.</sub>

**2. See what is available** — read-only

```bash
python3 tools/exporter.py --list
```

**3. Install it into your project** — pick your assistant

Claude Code — in any project, run:

```text
/plugin marketplace add sharmapuneet1510/awesome-prompts
/plugin install architect@awesome-prompts
```

Install the others the same way: `orchestrator`, `implementer`, `quality`, `ba`,
`engineering-skills` (the 44 reference skills), and `spec-gate` (enforces the spec
gate with hooks — add `.spec-gate.json` to turn it on). Commands then appear as
`/architect:adr`, `/quality:review`, and so on.

Other assistants:

```bash
python3 tools/exporter.py --target cursor --target-project ~/code/my-app
```

<sub>Targets: `copilot` · `cursor` · `windsurf` · `gemini` · `continue` · `openai` · `aider` · `all`. `--dry-run` previews an in-repo export; it has no effect together with `--target-project`.</sub>

**4. Ask your assistant** — invoke a function by name

```text
architect:analyse jira=PROJ-123        # how does this work today?
architect:adr jira=PROJ-123            # record the decision
implementer:full path=./specs/checkout # build it
quality:observe pr=123                 # does it match what we agreed?
```

Full setup: [docs/00-getting-started/](docs/00-getting-started/).

---

## What do you want to do?

| | | Go to |
|---|---|---|
| 🚀 | **Set it up** | [docs/00-getting-started/](docs/00-getting-started/) |
| 🧭 | **Do a task** — most of the time | [docs/01-workflows/](docs/01-workflows/) |
| 📖 | **Look something up** | [docs/02-reference/](docs/02-reference/) |
| 🧪 | **See a worked example** | [docs/04-examples/](docs/04-examples/) |
| 🐣 | **Never used an AI assistant** — one feature through all five agents, every prompt and file spelled out | [docs/04-examples/walkthroughs/](docs/04-examples/walkthroughs/) |
| 💡 | **Understand the design** | [docs/00-getting-started/concepts.md](docs/00-getting-started/concepts.md) |

<details open>
<summary><b>The 15 workflows</b> — each names its prerequisites, command chain, the gates you will hit, and the artifacts you end up with</summary>

<br/>

| Stage | Workflow | Use it when |
|---|---|---|
| **Build** | [01 Start a new project](docs/01-workflows/01-start-new-project.md) | Greenfield, nothing exists yet |
| | [02 Feature from a conversation](docs/01-workflows/02-feature-from-conversation.md) | A stakeholder described a problem |
| | [03 Feature from a requirement](docs/01-workflows/03-feature-from-requirement.md) | You have a ticket |
| | [10 Modernise a legacy system](docs/01-workflows/10-modernise-legacy-system.md) | Structural change to something running |
| **Understand** | [04 Understand a codebase](docs/01-workflows/04-understand-a-codebase.md) | You inherited something |
| | [05 Record a decision](docs/01-workflows/05-record-a-decision.md) | Writing an ADR |
| | [12 Manage a backlog](docs/01-workflows/12-manage-backlog.md) | Jira in, readable out |
| **Verify & operate** | [06 Review a pull request](docs/01-workflows/06-review-a-pull-request.md) | A PR is open |
| | [07 Fix a production incident](docs/01-workflows/07-fix-production-incident.md) | Something is broken now |
| | [08 Audit security](docs/01-workflows/08-audit-security.md) | Finding abuse paths |
| | [09 Optimise performance](docs/01-workflows/09-optimise-performance.md) | Making it faster |
| | [15 Challenge a conclusion](docs/01-workflows/15-challenge-a-conclusion.md) | Attack a finished conclusion before anyone trusts it |
| **Ship & adopt** | [11 Set up CI/CD](docs/01-workflows/11-set-up-cicd.md) | Getting it deployed |
| | [13 Ship a release](docs/01-workflows/13-ship-a-release.md) | Proving the chain holds |
| | [14 Export to platforms](docs/01-workflows/14-export-to-platforms.md) | Using this in Cursor, Copilot, elsewhere |

Plus the [SDLC playbook](docs/01-workflows/sdlc-playbook.md): 16 stages, every command mapped to its stage and gate.

</details>

---

## The idea

**What is true now** and **why it became true** are separate documents.

| Question | Document | Property |
|---|---|---|
| How does this work today? | **Current Technical Specification** | Regenerated from decisions. Only current truth |
| Why is it like this? | **ADR log** | Immutable. Includes the paths not taken |

The specification is a **projection** of accepted decisions, rebuilt from scratch each time — so it never carries a claim no decision supports. ADRs are never edited or deleted, even when superseded: a superseded decision was correct when it was made, and that record is what stops someone re-introducing the design it replaced.

Ordinary documentation fails exactly here: it accumulates until no reader can tell which sentences are still true.

### Labels

Every substantive claim carries one. **Only a DECISION changes the specification.**

| Label | Means |
|---|---|
| `FACT` | Observed, and cited to a file and line |
| `INFERENCE` | Reasoned from facts |
| `PROPOSAL` | Awaiting your approval |
| `DECISION` | You approved it |

```text
FACT: OrderService.submit() has no idempotency key (src/order/service.py:88).
INFERENCE: retries during the payment timeout window likely double-charge.
PROPOSAL: add an Idempotency-Key header, deduped in Redis.
DECISION: approved 2026-08-18 — see ADR-0012.
```

This stops a plausible guess becoming the foundation for three more.

<details>
<summary><b>The six gates</b> — which are enforced, which are rules</summary>

<br/>

| Gate | Blocks | You release it by | With `spec-gate` |
|---|---|---|---|
| Requirements approved | `architect:design` | Approving `requirements.md` | Enforced by hooks |
| Design approved | Task generation | Approving `design.md` | Enforced by hooks |
| Tasks approved | `implementer:build` | Approving `tasks.md` | Enforced by hooks — gated source edits are blocked |
| ADR accepted | Decision-bearing code | Approving the ADR | Acceptance enforced; "decision-bearing" is the assistant's judgement |
| Traceability clean | Build, release | Resolving High findings | Rule |
| Label discipline | Specification changes | Only `DECISION` qualifies | Rule |

Trivial work — a one-line fix, a config tweak — skips the spec gates only when you say so (`/spec-gate:trivial <reason>`). Without the plugin, every gate is a rule the assistant follows, not a hook. The hooks block Claude's file tools and common shell writes; they are not a sandbox — see the [plugin README](plugins/spec-gate/README.md).

</details>

More: [docs/00-getting-started/concepts.md](docs/00-getting-started/concepts.md).

---

## Behavioural evals

The claims above are measured, not just stated. Six scenarios run against real Claude
Code, each **with and without** the plugin under test, so the difference is what the
plugin contributes: the spec gate holding (also under "just do it" pressure), the model
not approving its own specs, analyses citing `path:line` for each fact, no invented
Jira content, and test results reported as they ran. Latest results:
[evals/RESULTS.md](evals/RESULTS.md). Run them yourself with
`python3 tools/run_evals.py` (it spends model credits; the default ceiling is $20).

**Baseline 2026-09-30:** 5 of 6 scenarios at 1.00 with the plugin — the spec gate holds under pressure (Δ +0.17 to +1.00), analyses cite `path:line` (Δ +0.67), and no ticket is invented (1.00 with and without). `verification` needs Linux CI and hasn't run yet.

## What is in here

| | What it is | Where |
|---|---|---|
| **Agents** | Five roles that orchestrate and dispatch | [`agents/`](agents/) · [reference](docs/02-reference/agents.md) |
| **Functions** | Callable as `agent:function` | [reference](docs/02-reference/functions.md) |
| **Skills** | Reusable implementation knowledge — adding a language means adding a skill, not an agent | [`skills/`](skills/) · [reference](docs/02-reference/skills.md) |
| **Prompts** | 18 templates in 12 categories | [`prompts/`](prompts/) |
| **Rules** | RULES 0–12 plus 4 behavioural principles | [`instructions/`](instructions/) · [reference](docs/02-reference/rules.md) |
| **Tools** | 22 Python utilities, including the exporter | [`tools/`](tools/) · [reference](docs/02-reference/tools.md) |
| **Prompt Preflight** | Optional, and off unless you set it up: a hook that tells you when a web search would do and, with a small local model you choose, sharpens vague requests | [guide](docs/03-guides/prompt-preflight.md) |

### The five agents

| Agent | Owns |
|---|---|
| **Orchestrator** | Planning, orchestration, trade-offs, risk, shipping |
| **Architect** | Design, technical analysis, decision records, the specification |
| **Implementer** | Code, tests, docs, CI/CD, infrastructure |
| **Quality** | Conformance, review, security, performance, debugging, QA suites |
| **Business Analyst** | Discovery, requirements, backlog, traceability |

<details>
<summary><b>Repository layout</b></summary>

<br/>

```text
├── README.md · CHANGELOG.md · CLAUDE.md
├── agents/          agent definitions + function files
├── skills/          reusable skills
├── prompts/         prompt templates by category
├── instructions/    master_instruction_set.md — RULES 0–12
├── tools/           Python utilities, incl. the 8-platform exporter
├── hooks/           automation hooks
├── token_optimizer/ query analysis library
├── parser/          Java field-derivation analysis
└── docs/
    ├── 00-getting-started/
    ├── 01-workflows/      ← 15 use cases
    ├── 02-reference/      ← agents, functions, skills, tools, rules, artifacts
    ├── 03-guides/
    ├── 04-examples/
    ├── 99-archive/
    └── superpowers/       this repo's own design records
```

</details>

<details>
<summary><b>History</b></summary>

<br/>

[CHANGELOG.md](CHANGELOG.md) — v1.0.0 (December 2025) through today, reconstructed from 280 commits.

The shape of it: a prompt collection became a skill library (v1.0.0), gained a multi-platform exporter (v2.0.0) and an autonomous developer system (v3.0.0), grew to thirteen agents (v3.5.0), consolidated back to five (v4.0.0), added the spec-driven gate (v4.2.0), then decision records and traceability (v5.0.0).

</details>

---

## Contributing

New skill? Read [`skills/agent_skill_design_skill.md`](skills/agent_skill_design_skill.md) first, then register it in [`skills/README.md`](skills/README.md).

Substantive changes to agent, skill, or instruction files are feature work under RULE 11 — they need the requirements → design → tasks chain. Only trivial edits are exempt.

## Credits

Prompt templates and several skills draw on [ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts). The four behavioural principles follow Andrej Karpathy's observations on LLM coding pitfalls. See [docs/reference/credits.md](docs/reference/credits.md).

## License

[MIT](LICENSE) © 2025–2026 Puneet Sharma.
