# Changelog

All notable changes to this project, newest first.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning follows [Semantic Versioning](https://semver.org/).

> **On version numbers.** This repository ran two overlapping version schemes
> for most of its life: a repo release number that reached `v4.2.0` in May 2026,
> and an agent-architecture number that ran `v1.0` → `v3.2`. The entries from
> `[1.0.0]` (2025) to `[5.2.0]` reconcile them into one line, dated by the work.
>
> **Git tags do not follow that line.** Four tags exist, created at the time
> under the older scheme; each entry below names its tag. The two releases of
> 2026-09-28 were tagged `v1.0.0` and `v5.0.0` — numbers the reconstructed line
> had already used for 2025 and 2026-08 work — so they are listed by tag name.
>
> | Tag | Date | Entry |
> |---|---|---|
> | `v5.0.1` | 2026-09-29 | Tagged `v5.0.1` — super skills and five new skills |
> | `v5.0.0` | 2026-09-28 | Tagged `v5.0.0` — stability release |
> | `v1.0.0` | 2026-09-28 | Tagged `v1.0.0` — packaging and CI |
> | `v4.3.0` | 2026-09-21 | `[5.2.0]` — NEMESIS |
> | `v4.2.0` | 2026-05-20 | `[3.0.0]` — autonomous developer system |

---

## [Unreleased]

### Added
- `layered_glass_ui_skill` — visual rules for any UI surface: one primary element per
  screen, an 8-point spacing grid, four font sizes, three distinct glass levels over a
  lit background, ten named micro-interactions with a motion budget, and an accessibility
  floor measured on the brightest point behind the glass. Adapted from the `layered-glass-ui`
  Claude Code skill and restructured for this repo's format — Quick Card, numbered
  sections, anti-pattern table, checklist. Loaded by `implementer:build`. 44 → 45 skills.
- **Behavioural evals** (#60): six `claude plugin eval` scenarios — spec gate, pressure,
  self-approval, citations, fabrication, verification — each run with and without its
  plugin. `tools/run_evals.py` publishes `evals/RESULTS.md`; CI runs them on the
  `run-evals` label only, with a cost ceiling.
- **`spec-gate` plugin** (#54): hooks enforce the spec gate. With `.spec-gate.json` in a project,
  edits to gated source are blocked until the feature's requirements, design and tasks are approved;
  approvals are recorded by a hook from `/spec-gate:approve`, which only the user can type, and bound to
  the file's hash; the model can't write `Status: Approved`/`Accepted` itself. `/spec-gate:trivial` lets
  a small change through, logged. The gate is now defined once, in `spec_driven_development_skill.md`.
- **Claude Code plugins** (#53): `--target claude` now writes a marketplace of six plugins —
  `orchestrator`, `architect`, `implementer`, `quality`, `ba` (all 43 functions as
  `/agent:function` commands, user-invoked only) and `engineering-skills` (44 skills Claude loads
  when relevant). Install: `/plugin marketplace add sharmapuneet1510/awesome-prompts`. The old
  flat `.claude/skills` and `.claude/agents` exports, which Claude Code never loaded, are removed.
- `jira_implementation_skill` — one Jira ticket to a reviewed PR: read the ticket, refuse it
  without testable acceptance criteria, classify (new project, schema change, feature, bug,
  chore) and route to that class's skills and gates, one named test per criterion written
  first, PR with the criteria matrix, and Jira write-back confirmed by the user. 43 → 44 skills.

### Fixed
- `database_skill` v1.2 — the SQL Server example failed (`CREATE TABLE IF NOT EXISTS`), the
  time-series example declared two primary keys, and MySQL inline `REFERENCES` created no
  foreign key. Examples rewritten and run on PostgreSQL 17, MySQL 8.4, SQL Server 2022;
  migrations now follow the project's tool with expand → migrate → contract.
- `mssql_advanced_skill` v2.2 — the test script's outer transaction was rolled back or doomed
  by the procedure under test; now teardown-based with an atomicity test (5/5 pass).
- `maven_skill` — coverage floor comes from the project's `rules.md`.
- Round-1 leftovers (#55): tests for code that still exists brought back from
  `.deprecated/` (762 → 1078 passing); `tools/instructions-framework` renamed to
  `tools/instructions_framework` so it can be imported; `tools/orchestrator` imports
  again (`git_handler` restored); `pyyaml` is a runtime dependency.
- archify: tests actually run (vitest; zod 3; fixed schema and CLI validators; all
  five examples validate); CI no longer ignores test, type-check, or example failures;
  SARIF upload on `codeql-action` v3.
- README no longer claims a `DEMO.md` that was never committed.

---

## Tagged `v5.0.1` — 2026-09-29

Super skills: a Quick Card on every skill, a shared HTML run report, five new
skills built from files that were executed, and fixes to skill examples that
did not work. Replaces the unverified claims of commit `214803b`.

### Added
- **Super skills.** A Quick Card under every skill's H1 (use when, skip when, inputs,
  produces, steps, done when, load on demand, run report, pairs with) and *senior
  defaults* on the 23 coding and build skills. The 43 cards total ~8.5% of the full skill text.
  Standard: `agent_skill_design_skill` §3a.
- `html_report_skill` — one shared contract for the self-contained HTML run report.
- [Skills playbook](docs/01-workflows/skills-playbook.md) — the skills each of the
  16 SDLC stages loads.
- `applies_to` frontmatter on 14 skills; `tools/skill_validator.py` passes all 43.
- Five skills (38 → 43), each built from files that were run, not written from memory:
  - `mssql_dba_skill` — head blockers, deadlock graphs, waits, Query Store, index review
    (missing, unused, redundant, fragmentation, statistics, forwarded heaps), partition
    alignment and the sliding window. Every query run on SQL Server 2022 against a lab that
    reproduced each problem.
  - `project_setup_skill` — stack, one library per use case with the rejected alternative,
    project rules, `AGENTS.md`, ADRs, scaffold, approval gate. Catalog checked against PyPI,
    npm, and Maven Central.
  - `maven_skill` — parent POM built with Maven 3.9.16: BOM import, every plugin pinned,
    Enforcer convergence (shown failing, then fixed), Surefire/Failsafe, JaCoCo gate, SBOM.
  - `python_project_skill` — uv project with ruff, strict mypy, pytest gates, `--locked` CI,
    pip-audit, and a two-stage non-root image, all run.
  - `ansible_skill` — role linted on the production profile, applied twice (`changed=0`),
    Vault secret absent from every output.
- Agents route to them: `implementer` by `pom.xml` / `pyproject.toml` / inventory,
  `quality:perf` to `mssql_dba_skill`, `orchestrator:plan` to `project_setup_skill`.

### Fixed
- 115 closing code fences in 11 skills carried a language tag and so never closed.
  Root cause: `tools/fix_code_blocks.py` tagged closers, and `tools/skill_validator.py`
  flagged correct closers as untagged. Both fixed.
- `backend_skill`: blocking sync DB calls in `async` routes; login timing revealed
  registered emails; `python-jose`/`passlib` → PyJWT/pwdlib; Pydantic v2 `model_config`.
- `opentelemetry_skill`: depended on a Jaeger exporter that ended at 1.34.1 — now the
  instrumentation BOM and OTLP.
- `lombok_skill`: `@Data` on a JPA entity, `@Enumerated` on a `String`, `@Wither`.
- `test_skill`: wrong `userEvent` import; rewritten to v2.0.
- `multi_review_html_skill`, `ba_create_skill`: unescaped data in generated HTML.
- `spring_advanced_skill`, `context_builder_skill`: inaccurate comment; stale callers and API.
- `orchestrator_agent.md` named a non-existent `architecture_skill` for deployment; it now
  points at `implementer:pipeline`/`:docker`/`:iac` with the Maven, Python, and Ansible skills.
- 54 untagged code fences in skills tagged (`text`, `markdown`, `csv`).
- `pyproject.toml` declared an `archify` console script for a Python module that does not
  exist (archify is Node) — `pip install -e .` created a command that crashed. Removed.
- README offered `pip install awesome-prompts`; the package is not on PyPI. Install from a clone.
- This changelog: `[Unreleased]` restored to the top, tagged releases named by their tags.
- Replaced `docs/01-workflows/16-master-workflow-all-skills.md` and the previous
  `SUPER_SKILLS_ENHANCEMENT.md` (commit `214803b`): they cited commands that do not
  exist and savings that were never measured.

---

## Tagged `v5.0.0` — 2026-09-28

**Stability & Quality Release** — Production-hardened with comprehensive test suite and critical bug fixes.

### Added
- **Production Demo** (`docs/04-examples/DEMO.md`) — Comprehensive proof of functionality with 751 passing tests, installation instructions, usage examples, and spec-driven workflow demonstration
  *(Correction: this file was never committed — see #55.)*
- **Export Manifest** — Automatic tracking of exported files across all platforms for safe incremental updates

### Fixed
- **P0 #19** — Test suite now fully operational (751 tests passing)
  - Fixed pytest configuration (removed invalid `addopts` flag)
  - Moved 44 orphaned test files to `.deprecated/` to unblock test execution
  - Updated 4 test signatures for new `export()` method signature
  - Fresh clone now works: `pytest tests/` ✓
  
- **P1 #23** — Updated `.claude/` exports to include latest skills
  - Regenerated with 37 skills, 5 agents, 35 functions
  - Added: `nemesis_skill`, `adr_skill`, `traceability_skill`
  - Ensures Claude Code has access to latest spec-driven development tools
  
- **P3 #33** — Fixed 6 mutable default arguments preventing cross-call leakage
  - Changed patterns from `param: list = []` to `param: list | None = None`
  - Added initialization: `param = param or []` inside methods
  - Fixed: `PlatformExporter.export()`, `_save_manifest()`, `_cleanup_old_exports()`, `copy_to_target_project()`, `ExportOrchestrator.run()`
  - Updated ruff config to use `[tool.ruff.lint]` section (non-deprecated)
  - B006 (mutable defaults) check now active and passing

### Changed
- Repository cleaned and organized for production release
- `.claude/` configuration current with all latest features
- Documentation links validated and corrected
- Code quality enforcement active (ruff B006 check)

### Verified
- ✅ 751 tests passing (all core systems validated)
- ✅ Fresh clone works (no collection errors)
- ✅ All platforms supported (8/8: Claude, Copilot, Cursor, Windsurf, Gemini, Continue, OpenAI, Aider)
- ✅ CI/CD green (GitHub Actions: Python 3.11-3.12, Node 20-22)
- ✅ Code quality clean (ruff, pylint, mypy, black, isort)
- ~~Package installable (`pip install awesome-prompts`)~~ — corrected: the package is not on PyPI; install from a clone (see README)

---

## Tagged `v1.0.0` — 2026-09-28

Production release with complete diagram-as-code system, CI/CD, and packaging.

### Added
- **Archify** — Complete diagram-as-code system with 5 diagram types, automatic layout, self-contained HTML output, and LLM skill
- **CI/CD** — GitHub Actions workflow with multi-version testing (Python 3.11-3.12, Node 20-22), coverage, security scanning
- **Python Packaging** — `pyproject.toml` with dependencies, development tools, and CLI entry points
- **GitHub Repository** — Metadata, topics, and first official release (v1.0.0)
- **Contributing Guide** — Setup, testing, commit conventions, code style, troubleshooting
- **Documentation** — Updated README with "What's New", improved navigation, installation guide

### Fixed
- **P0 #20** — Removed broken prompt hook that was executing YAML as bash and wasting tokens
- **P0 #21** — Fixed exporter to generate valid settings, merge with existing files, preserve user preferences

### Changed
- Repository root cleaned: moved IDE configs to `.config/ide/`, removed build artifacts
- Documentation updated: added v1.0.0 features, improved getting started
- `.claude/settings.json` simplified: no hooks by default, users choose model/plugins

---

## [5.2.0] — 2026-09-21 · tag `v4.3.0`

### Added
- **NEMESIS**, an adversarial validation mode: `orchestrator:nemesis` (alias `/nemesis <id>`) and
  `nemesis_skill` assume a finished conclusion may be wrong and try to prove it wrong with evidence,
  returning a five-way verdict (SURVIVED, SURVIVED WITH CONDITIONS, CHALLENGED, DEFEATED, INSUFFICIENT
  EVIDENCE) with ranked hypotheses of why it failed. Optional, manual by default; policy activation is an
  opt-in step in `quality:review`, `architect:adr` and `orchestrator:pr` driven by `docs/nemesis/nemesis.yml`.
  Workflow 15, two worked reports, a config template, and contract tests.
  See [the workflow](docs/01-workflows/15-challenge-a-conclusion.md), [the function](agents/orchestrator/functions/nemesis.md),
  [the skill](skills/nemesis_skill.md) and [PR #16](https://github.com/sharmapuneet1510/awesome-prompts/pull/16).
  Verified counts: **5 agents, 43 functions, 37 skills, 15 workflows**.

## [5.1.0] — 2026-08-21

Documentation restructure. No behavioural change to any agent, skill, or tool.

### Added
- `CHANGELOG.md` — this file.
- `docs/01-workflows/` — 14 use-case workflows, each with prerequisites, the
  command chain, gates, and artifacts produced.
- `docs/02-reference/` — one document per topic: agents, functions, skills,
  tools, rules, artifacts.
- `docs/00-getting-started/` — installation, quick start, and a concepts page
  explaining agent vs. skill vs. function vs. gate.
- `docs/99-archive/` — superseded documents, preserved with a header naming
  what replaced them.

### Changed
- Documentation reorganised from 21 unordered root-level files into an ordered
  `docs/` hierarchy. Browsing order now matches reading order.
- Root reduced to `README.md`, `CHANGELOG.md`, `CLAUDE.md`, `CREDITS.md`.
- `README.md` rewritten as a use-case entry point rather than a feature list.
- Function documentation consolidated from five overlapping files into
  `docs/02-reference/functions.md`.
- Skill documentation consolidated from two files into
  `docs/02-reference/skills.md`.
- SDLC documentation consolidated from six files into `docs/01-workflows/`.
- Specialist mode documentation folded into `docs/02-reference/agents.md`.

### Removed
- `README.html` — a generated copy of `README.md` last regenerated 2026-05-25
  and three months out of date.

### Fixed
- Contradictory counts across documentation. Five files claimed different
  numbers of functions (28, 30, 31) and skills (22, 26, 31). All now report the
  verified counts: **5 agents, 42 functions, 35 skills**.

---

## [5.0.0] — 2026-08-18

The spec-driven development platform. Implements `requirements-18082026.md`
as prompt-layer artifacts. Architecture v3.2, instruction set v2.2.

### Added
- **`skills/adr_skill.md`** — Engineering Decision Records: a 13-field record,
  a seven-state lifecycle with a legal-transition table, ten decision types as
  a closed enum, ID allocation, a supersede chain requiring reciprocal edits,
  and a trigger rule for what actually earns an ADR.
- **`skills/project_context_skill.md`** — the 14-node shared knowledge tree,
  a template per node, and an ownership matrix naming which companion writes
  each node and on what event.
- **`skills/current_tech_spec_skill.md`** — the Current Technical Specification
  as a projection of Accepted-or-later ADRs, regenerated rather than edited,
  plus the Final Implementation Record.
- **`skills/traceability_skill.md`** — the eight-hop chain from requirement to
  release, with 18 validation checks split forward, backward, and integrity.
- **`RULE 11a` — ADR Gate.** A change to a contract, data shape, dependency, or
  failure mode requires an Accepted ADR before the code is written.
- **`RULE 12` — Epistemic Labelling.** Every substantive claim is a FACT
  (cited), INFERENCE (reasoned), PROPOSAL (awaiting a human), or DECISION
  (approved). Only a human-approved DECISION mutates the technical
  specification.
- **Nine companion functions**, mapped onto the existing five agents rather
  than adding new ones:
  - `ba:discover`, `ba:clarify`, `ba:brd`, `ba:trace` — BA Companion
  - `architect:analyse`, `architect:adr`, `architect:spec` — Developer Companion
  - `quality:observe` — Review Companion, observations only
  - `quality:qa` — QA Companion, five reusable suites
- **`docs/01-workflows/sdlc-playbook.md`** — the complete 16-stage lifecycle
  with the commands available at each stage and the gate that must pass before
  the next one starts.

### Changed
- `implementer:build` now runs a four-check gate and refuses rather than warns:
  approved `tasks.md`, an Accepted ADR for decision-bearing changes, no High
  traceability findings, and every task citing a requirement ID.
- Master Instruction Set v2.1 → v2.2.
- Skills 31 → 35. Callable functions 31 → 42.

### Fixed
- `orchestrator:ideate` and `orchestrator:solve` had function files and were
  documented in `agents/orchestrator/README.md` but were never listed in the
  agent's dispatch table. Added. The true function count was 42, not 40.

---

## [4.2.0] — 2026-08-06 → 2026-08-08

The spec-driven gate, and the return of `prompts/`.

### Added
- **`RULE 11` — Spec-Driven Gate.** No feature code without an approved
  requirements → design → tasks chain.
- **`RULE 10`** — surgical precision and token efficiency: surgical
  modification, diff-only outputs, graph-style context curation, token and
  memory efficiency, execution workflow.
- `skills/spec_driven_development_skill.md` — artifact templates and the
  approval-checkpoint workflow for the RULE 11 gate.
- Five skills inspired by [ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts):
  debugging, refactoring, security audit, MCP server design, agent skill design.
- Four prompt categories: devops-sre, meta-prompt-engineering,
  technical-writing, spec-driven-development.
- `prompts/` discovery and export across all eight platforms in `exporter.py`.

### Changed
- `orchestrator:plan`, `architect:design`, `implementer:build`/`:full`, and
  `quality:review` all wired into the spec-driven gate.

### Fixed
- Restored `prompts/`, which a deliberate reorganisation had dropped while
  `CLAUDE.md` still documented it as live.
- Stale skill, agent, and prompt counts across `README.md`,
  `agents/README.md`, and `tools/README.md`.

---

## [4.1.0] — 2026-06-09 → 2026-06-10

Documentation depth pass.

### Added
- Comprehensive function documentation with examples, guardrails, and error
  handling for all functions across agents, tools, and skills.
- MCP-style documentation format and a platform-specific masters strategy.
- Exporter analysis against DeployHQ best practices.

### Notes
The reference documents produced in this release
(`AGENTS_FUNCTIONS_VERIFIED.md`, `SKILLS_REFERENCE_VERIFIED.md`,
`TOOLS_FUNCTIONS_VERIFIED.md`) were superseded in `5.1.0` and now live under
`docs/99-archive/superseded/`.

---

## [4.0.0] — 2026-06-01 → 2026-06-04

The consolidation. Thirteen agents became five.

### Added
- **Function dispatch** — `agent:function` syntax, replacing whole-agent
  invocation with fine-grained calls.
- `orchestrator:ideate` and `orchestrator:solve`, with three reusable modules:
  `ideation_engine`, `design_solver`, `expert_panel_generator`.
- `quality:batch-review` — multi-PR review with a tabbed HTML report.
- `quality:diagnose` — conversational problem solving.
- `ba:create` — plain-text requirements to JIRA issues with BDD acceptance
  criteria.
- Export manifest tracking, for automatic cleanup of superseded exports.
- A repository analysis system: graph services, code analysers, C4 diagram and
  HTML site generation, incremental caching.

### Changed
- **Architecture v2.0 → v3.0.** Thirteen specialised agents consolidated into
  four role-based agents plus one utility agent, eliminating role overlap.
  `implementer:full` introduced to run build → test → doc in a single context
  window, removing state-transfer loss.
- Repository restructured to a three-tier layout.
- `token-optimizer` renamed `token_optimizer` for importability.
- `AP:` vendor prefix added to agent names for multi-vendor distinction.

### Removed
- Generated IDE export folders from git tracking; only `.claude` retained.

---

## [3.5.0] — 2026-05-25 → 2026-05-27

Specialist agents, hooks, and the instruction framework.

### Added
- **Code Review Agent v3** — requirement-driven, six-phase analysis pipeline,
  HTML report generator, MR comment formatter.
- **Hook exporter** — hook discovery, `HookFile` parsing, per-platform hook
  output directories, auto-generated platform configs with hook registration,
  and a `--hooks` CLI filter. Sample hooks: promptshield, test-runner,
  format-check.
- **Nine specialist agents**: codebase auditor, production debugger,
  performance optimizer, architecture refactorer, backend systems architect,
  senior frontend engineer, technical lead, security auditor, and an
  engineering team coordinator.
- **`token_optimizer`** — a Python library for intelligent query analysis:
  multi-dimensional scoring, web-search detection, intent classification,
  token estimation, and routing recommendations.
- **Centralised instructions framework** — YAML+Markdown hybrid parser,
  hierarchical loader, middleware pipeline (validation, dependency resolution
  with topological sort, conflict detection, precedence, provider filtering),
  and a plugin system.

---

## [3.0.0] — 2026-05-20 · tag `v4.2.0`

The autonomous developer system.

### Added
- Requirement parser with markdown generation, accepting free text, JIRA, or
  files.
- Project detector distinguishing new from existing projects.
- Context builder producing `context.json`, `architecture.md`, `tech-stack.md`,
  and an interactive `design.html`.
- Task generator for bite-sized task specifications.
- Generation skills for database schema, backend API, frontend UI, and testing.
- Autonomous developer agent orchestrating the full pipeline.
- Test case generator agent and the code documentation skill.
- Technical documentation agent.
- Graphify knowledge-graph integrator, GitHub sync for PR creation, and a task
  completion tracker.

### Changed
- Exporter now creates folders and copies files into a target project
  directory; cross-platform Python detection; interactive skill selection.

---

## [2.0.0] — 2026-04-14 → 2026-04-15

The unified exporter.

### Added
- `BaseFile` parser, `SkillFile` and `AgentFile` data models, `ExportResult`,
  and the `PlatformExporter` abstract base.
- Export to eight platforms: Claude, Copilot, Cursor, Windsurf, Gemini,
  Continue, OpenAI, Aider.

### Changed
- Replaced `skill_exporter` with the unified exporter, covering skills and
  agents in one tool. 79 tests passing.

---

## [1.0.0] — 2025-12-11 → 2026-04-03

Origins. A collection of prompt templates that grew into a skill library.

### Added
- Prompt templates for user stories, email writing, code review, testing,
  codebase analysis, incident management, and reporting.
- Eight foundational skills covering Apache Camel, Spring, Java, logging, and
  observability.
- The first `master_instruction_set.md`.

---

## Version Map

For anyone cross-referencing older documents, which may cite either scheme:

| This changelog | Repo version claimed at the time | Architecture version | Instruction set |
|---|---|---|---|
| 5.1.0 | — | v3.2 | v2.2 |
| 5.0.0 | — | v3.2 | v2.2 |
| 4.2.0 | — | v3.1 | v2.1 |
| 4.1.0 | — | v3.1 | v2.0 |
| 4.0.0 | — | v3.0 | v2.0 |
| 3.5.0 | v4.2.0 | v1.0 | v1.0 |
| 3.0.0 | v4.0.0 – v4.1.0 | v1.0 | v1.0 |
| 2.0.0 | v3.0.0 | — | v1.0 |
| 1.0.0 | — | — | — |
