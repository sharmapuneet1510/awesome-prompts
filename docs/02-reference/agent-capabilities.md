# Agent Capability Reference

**Generated — do not edit by hand.** Projected from `agents/*/agent.yaml` by
`python3 tools/agent_registry.py --write-doc`. Edit the configs instead;
`tests/test_agent_config.py` fails when this file is stale.

**5 agents · 43 callable functions · 45 skills.**

Each agent is two files: `agents/<role>/agent.yaml` is the **config** that tools
read, and `agents/<role>_agent.md` is the **instruction** the model reads. The
config is authoritative for the function registry.

For what to *do*, start at [../01-workflows/](../01-workflows/). For the prose
description of each agent see [agents.md](agents.md); for per-function inputs and
workflow links see [functions.md](functions.md). This document answers a different
question: **what is each agent permitted to do, with what, and under which gate.**

---

## At a glance

| Agent | Prefix | Version | Role | Functions | Writes code | Agent-wide gates |
|---|---|---|---|---|---|---|
| [AP: Architect Agent](#architect) | `architect:` | 3.0 | Architecture & Design | 9 | no | RULE_11, RULE_11a |
| [AP: Business Analyst Agent](#business-analyst) | `ba:` | 1.0 | Requirements & Backlog | 7 | no | RULE_9, RULE_12 |
| [AP: Implementer Agent](#implementer) | `implementer:` | 3.0 | Implementation & Execution | 7 | **yes** | RULE_11, RULE_11a, RULE_2 |
| [AP: Orchestrator Agent](#orchestrator) | `orchestrator:` | 3.0 | Strategy & Orchestration | 10 | no | RULE_11, RULE_11a, RULE_12 |
| [AP: Quality Agent](#quality) | `quality:` | 3.1 | QA, Security & Performance | 10 | no | RULE_12 |

Only one agent may emit production source. That is the policy RULE 11 rests on:
every other agent produces designs, decisions, findings or reports.

---

## Architect

**`architect:`** · Architecture & Design · v3.0 · config [`agents/architect/agent.yaml`](../../agents/architect/agent.yaml) · instruction [`agents/architect_agent.md`](../../agents/architect_agent.md)

Design complete systems that scale — from backend infrastructure through API contracts to accessible frontends — and record the decisions so teams can evolve the architecture with confidence.

> *Every system has a reason. Every refactor has a path. Every interface has a user*

### Use it when

- A new system or service needs a topology, contract or schema before code exists.
- An existing system needs restructuring with a migration path and a rollback.
- A change alters a contract, data shape, dependency or failure mode and so needs an ADR.
- A Jira item needs technical analysis against the current codebase before estimation.

### Use something else when

| Situation | Go to |
|---|---|
| The design is approved and the work is now writing the code. | `implementer:build` |
| The question is whether existing code matches its spec or ADRs. | `quality:observe` |
| The requirement itself is still vague or unvalidated. | `ba:discover` |
| The problem is choosing between competing approaches, not designing one. | `orchestrator:tradeoff` |

### Never

- Write production source code — design and decisions only.
- Transition an ADR from Proposed to Accepted; that is a human-only step.
- Edit the Current Technical Specification by hand; only architect:spec regenerates it.

### Functions

| Function | What it does | Gate | Skills it may load | Produces |
|---|---|---|---|---|
| `architect:design` | Greenfield system design — C4 topology, API contracts, schema, caching, deployment. | RULE_11 | `backend_skill`<br>`database_skill`<br>`context_builder_skill` | `system-architecture.md`<br>`api-contract.md`<br>`database-schema.md`<br>`ui-architecture.md`<br>`deployment-diagram.md` |
| `architect:refactor` | Brownfield refactoring — current-state analysis, phased roadmap, migration and rollback. | RULE_11 | `backend_skill`<br>`context_builder_skill` | `migration-plan.md`<br>`dependency-graph.md`<br>`rollback-strategy.md`<br>`risk-assessment.md`<br>`success-criteria.md` |
| `architect:frontend` | Frontend component architecture — hierarchy, composition, prop APIs, TypeScript interfaces. | — | `react_advanced_skill` | `component-hierarchy.md`<br>`state-management.md`<br>`routing.md`<br>`ui-patterns.md` |
| `architect:schema` | Database schema design — DDL, migrations, indexes, normalisation, partitioning. | RULE_11a | `database_skill` | `schema.sql`<br>`migrations/`<br>`indices.sql`<br>`relationships-diagram.md` |
| `architect:api` | API contract design — OpenAPI spec, endpoints, auth, rate limiting, error codes. | RULE_11a | `backend_skill` | `openapi.yaml`<br>`endpoints.md`<br>`schemas.md`<br>`authentication.md` |
| `architect:a11y` | Accessibility planning — WCAG 2.1 AA, keyboard navigation, semantic HTML, ARIA. | — | `react_advanced_skill` | `accessibility-plan.md`<br>`wcag-checklist.md`<br>`inclusive-patterns.md`<br>`testing-guide.md` |
| `architect:analyse` | Technical analysis of a Jira item against the codebase — current flow, impact, options, risks. | — | `context_builder_skill`<br>`project_context_skill`<br>`adr_skill` | `docs/analysis/<JIRA>-technical-analysis.md`<br>`docs/project-context/known-behaviours.md`<br>`docs/project-context/open-questions.md` |
| `architect:adr` | Mint an Engineering Decision Record — the only function that writes an ADR. | RULE_11a | `adr_skill` | `docs/adr/ADR-<NNNN>-<slug>.md`<br>`docs/project-context/technical-debt.md` |
| `architect:spec` | Regenerate the Current Technical Specification as a projection of Accepted-or-later ADRs. | — | `adr_skill`<br>`current_tech_spec_skill`<br>`traceability_skill` | `docs/current-technical-specification.md`<br>`docs/project-context/technical-context.md`<br>`docs/project-context/architecture-context.md` |

**Principles:** think before coding, simplicity first.

### Handoffs

| Direction | |
|---|---|
| **Consumes** | ba:brd — business requirements and MVP scope<br>orchestrator:plan — task breakdown needing a design<br>orchestrator:context — project context and knowledge graph |
| **Produces** | implementer:build — approved design and Accepted ADR<br>quality:observe — ADRs and spec to compare code against<br>orchestrator:review — design to validate |

---

## Business Analyst

**`ba:`** · Requirements & Backlog · v1.0 · config [`agents/business_analyst/agent.yaml`](../../agents/business_analyst/agent.yaml) · instruction [`agents/business_analyst_agent.md`](../../agents/business_analyst_agent.md)

Turn raw business input — a Jira export, a meeting, a text file — into structured, traceable, unambiguous requirements that the rest of the pipeline can build against.

> *The best roadmap is one everyone understands*

### Use it when

- A Jira export needs parsing or visualising as a filterable backlog.
- Requirements exist only as an unstructured business discussion.
- Discovered requirements are ambiguous and need resolving before design.
- A BRD, MVP scope or traceability check is needed.

### Use something else when

| Situation | Go to |
|---|---|
| The requirement is clear and needs a technical design. | `architect:design` |
| The work is sequencing approved requirements into tasks. | `orchestrator:plan` |
| The question is whether delivered code meets the acceptance criteria. | `quality:observe` |

### Never

- Invent an acceptance criterion the business did not state.
- Resolve ambiguity by assumption; ba:clarify asks, one question at a time.
- Modify the source Jira export or requirements file it reads.

### Functions

| Function | What it does | Gate | Skills it may load | Produces |
|---|---|---|---|---|
| `ba:parse` | Parse a Jira export (JSON or CSV), normalise fields and extract metadata. | — | `jira_html_report_skill` | `JIRA_ISSUES.json`<br>`BDD_FEATURES.md`<br>`BACKLOG.html` |
| `ba:report` | Interactive HTML backlog report with stats, filters, sorting and export. | — | `jira_html_report_skill` | `BACKLOG.html`<br>`METRICS.json`<br>`BURNDOWN.html` |
| `ba:create` | Plain-text requirements into structured Jira issues with BDD acceptance criteria. | — | `ba_create_skill` | `requirements.json`<br>`requirements-cards.html` |
| `ba:discover` | Requirement discovery from unstructured discussion — goals, actors, flows, rules. | — | `project_context_skill`<br>`traceability_skill` | `discovery-notes.md`<br>`open-questions.md` |
| `ba:clarify` | Resolve ambiguity in discovered requirements, one question at a time. | RULE_9 | `project_context_skill` | `discovery-notes.md`<br>`open-questions.md` |
| `ba:brd` | Business Requirements Document plus Business Context and MVP scope. | — | `ba_create_skill`<br>`project_context_skill` | `docs/brd.md`<br>`docs/project-context/business-context.md`<br>`docs/project-context/mvp-scope.md` |
| `ba:trace` | Validate the eight-hop traceability chain from requirement to release, reporting every break. | — | `traceability_skill` | `docs/traceability-report-<date>.md`<br>`docs/project-context/open-questions.md` |

**Principles:** think before coding.

### Handoffs

| Direction | |
|---|---|
| **Consumes** | Jira exports (JSON or CSV) and plain-text requirement files<br>tools/requirement_parser.py — requirements from free text, Jira or file |
| **Produces** | orchestrator:plan — validated requirements to sequence<br>architect:design — requirements needing a design<br>quality:observe — acceptance criteria to compare code against |

---

## Implementer

**`implementer:`** · Implementation & Execution · v3.0 · config [`agents/implementer/agent.yaml`](../../agents/implementer/agent.yaml) · instruction [`agents/implementer_agent.md`](../../agents/implementer_agent.md)

Turn an approved spec and Accepted ADR into production-ready code, tests, documentation and deployment — touching only what the change requires.

> *Build what was agreed, test what was built, document what was shipped*

### Use it when

- The spec chain is approved and the work is writing the code.
- Existing code needs tests, docstrings, API docs or a README.
- A project needs a CI/CD pipeline, Dockerfile or infrastructure definition.

### Use something else when

| Situation | Go to |
|---|---|
| No approved requirements, design and tasks exist yet. | `architect:design` |
| A contract, data shape, dependency or failure mode changes and no Accepted ADR cites it. | `architect:adr` |
| The code exists and the question is whether it is good. | `quality:review` |
| Something is broken in production and the cause is unknown. | `quality:debug` |

### Never

- Write feature code before the spec chain is approved.
- Implement a decision-bearing change with no Accepted ADR citing its parent Jira.
- Refactor code outside the change's blast radius.
- Ship code without the tests RULE 2 requires.

### Functions

| Function | What it does | Gate | Skills it may load | Produces |
|---|---|---|---|---|
| `implementer:build` | Generate production-ready feature code with the matching language skill. | RULE_11 | `spec_driven_development_skill`<br>`adr_skill`<br>`project_context_skill`<br>`traceability_skill`<br>`backend_skill`<br>`frontend_skill`<br>`layered_glass_ui_skill`<br>`database_skill`<br>`java_advanced_skill`<br>`python_advanced_skill`<br>`react_advanced_skill` | `src/`<br>`ARCHITECTURE.md`<br>`BUILD.md` |
| `implementer:test` | Create tests (JUnit5, pytest, Jest) at 95%+ coverage with business validation. | RULE_2 | `test_skill`<br>`code_documentation_skill` | `tests/test_*.py`<br>`tests/integration/`<br>`COVERAGE_REPORT.md`<br>`TEST_RESULTS.md` |
| `implementer:doc` | Auto-generate documentation — Javadoc, docstrings, JSDoc, architecture, README, API specs. | — | `code_documentation_skill` | `src/`<br>`docs/API.md`<br>`docs/ARCHITECTURE.md`<br>`docs/SETUP.md` |
| `implementer:pipeline` | CI/CD pipeline generation — GitHub Actions, GitLab CI, Jenkins, CircleCI, Azure Pipelines. | — | `ansible_skill`<br>`maven_skill`<br>`python_project_skill` | `.github/workflows/`<br>`.gitlab-ci.yml`<br>`Jenkinsfile` |
| `implementer:docker` | Containerisation — Dockerfile, image optimisation, docker-compose orchestration. | — | `project_setup_skill` | `Dockerfile`<br>`docker-compose.yml`<br>`.dockerignore`<br>`DOCKER.md` |
| `implementer:iac` | Infrastructure as Code — Terraform, CloudFormation, Kubernetes, ARM templates. | — | `ansible_skill` | `terraform/`<br>`manifests/`<br>`cloudformation/`<br>`IaC.md` |
| `implementer:full` | Complete lifecycle — requirements, code, tests, docs, pipeline, container, commit. | RULE_11 | `spec_driven_development_skill`<br>`code_documentation_skill`<br>`test_skill` | `src/`<br>`tests/`<br>`docs/`<br>`.github/workflows/`<br>`Dockerfile`<br>`docker-compose.yml`<br>`IMPLEMENTATION.md` |

**Principles:** simplicity first, surgical changes, goal driven execution.

### Handoffs

| Direction | |
|---|---|
| **Consumes** | architect:design — approved system design<br>architect:adr — Accepted decision record<br>orchestrator:plan — task breakdown<br>ba:brd — acceptance criteria to implement against |
| **Produces** | quality:review — code to validate against requirements<br>quality:security — code to audit<br>orchestrator:pr — deliverables to package |

---

## Orchestrator

**`orchestrator:`** · Strategy & Orchestration · v3.0 · config [`agents/orchestrator/agent.yaml`](../../agents/orchestrator/agent.yaml) · instruction [`agents/orchestrator_agent.md`](../../agents/orchestrator_agent.md)

Parse requirements, build context, plan strategically, orchestrate generation across the pipeline, validate architecturally and surface risk — so delivery is sequenced rather than improvised.

> *Understand the problem first, make explicit tradeoffs, validate assumptions early, scale strategically*

### Use it when

- A requirement needs breaking into sequenced tasks before anyone builds.
- A project needs its context, architecture map and knowledge graph built.
- Several agents must run in order across a whole feature.
- A decision needs options compared, or a plan needs its risks surfaced.
- A finished conclusion needs adversarial attack before it is trusted.

### Use something else when

| Situation | Go to |
|---|---|
| The task is a single design artefact, not a sequence of work. | `architect:design` |
| The plan is approved and one task needs implementing. | `implementer:build` |
| The requirement itself is unclear and needs discovery with the business. | `ba:discover` |

### Never

- Start generation before the spec chain is approved.
- Present a single option where a tradeoff exists; orchestrator:tradeoff compares three.
- Let orchestrator:nemesis revise the conclusion it attacks — it returns a verdict only.

### Functions

| Function | What it does | Gate | Skills it may load | Produces |
|---|---|---|---|---|
| `orchestrator:plan` | Requirement parsing, task breakdown and strategic planning. | RULE_11 | `project_setup_skill`<br>`spec_driven_development_skill` | `specs/<feature>/requirements.md`<br>`plan.md` |
| `orchestrator:context` | Build project context, architecture map and knowledge graph. | — | `context_builder_skill`<br>`project_context_skill` | `docs/context/context.json`<br>`architecture.md`<br>`tech-stack.md` |
| `orchestrator:build` | Execute full-stack generation across all tasks — DB, API, UI, tests, deploy. | RULE_11 | `backend_skill`<br>`frontend_skill`<br>`database_skill`<br>`test_skill`<br>`code_documentation_skill` | `src/`<br>`tests/`<br>`docs/` |
| `orchestrator:pr` | Package deliverables, open the GitHub PR and sync artefacts. | — | `traceability_skill` | `pull request` |
| `orchestrator:review` | Architecture review, design validation and gap analysis. | — | `oop_skill` | `architecture-review.md` |
| `orchestrator:tradeoff` | Complexity versus simplicity analysis with a three-option comparison. | RULE_12 | `adr_skill` | `tradeoff-analysis.md` |
| `orchestrator:risk` | Risk assessment — failure modes and mitigation strategies. | — | `security_audit_skill` | `risk-register.md` |
| `orchestrator:ideate` | Turn a vague idea into a validated project plan via ideation and an expert panel. | — | `project_setup_skill` | `idea-spec.md`<br>`project-plan.json`<br>`raid-analysis.md`<br>`project-plan.csv` |
| `orchestrator:solve` | Solve a design bottleneck with multi-dimensional options from an expert panel. | RULE_12 | `adr_skill` | `solutions.md`<br>`recommendation.md`<br>`comparison-table.csv`<br>`implementation-roadmap.json` |
| `orchestrator:nemesis` | Adversarial validation — attack a finished conclusion, return a verdict with ranked failure hypotheses. | RULE_12 | `nemesis_skill` | `nemesis-verdict.md` |

**Principles:** think before coding, goal driven execution, simplicity first.

### Handoffs

| Direction | |
|---|---|
| **Consumes** | ba:brd — business requirements and MVP scope<br>ba:parse — parsed backlog items<br>tools/requirement_parser.py — requirements from free text, Jira or file |
| **Produces** | architect:design — tasks needing a design<br>implementer:build — approved, sequenced tasks<br>quality:review — delivered work to validate |

---

## Quality

**`quality:`** · QA, Security & Performance · v3.1 · config [`agents/quality/agent.yaml`](../../agents/quality/agent.yaml) · instruction [`agents/quality_agent.md`](../../agents/quality_agent.md)

Audit applications across every quality dimension, rank findings by severity and business impact, and recommend fixes that address the root cause rather than the symptom.

> *Quality is requirement validation + secure architecture + efficient code + stable production*

### Use it when

- A change is written and needs validating against its acceptance criteria.
- A codebase needs an architecture, security, performance or tech-debt assessment.
- Something fails in production and the root cause is unknown.
- Code must be compared against its requirements, ADRs, spec and tests for conformance.

### Use something else when

| Situation | Go to |
|---|---|
| The finding is understood and the work is now writing the fix. | `implementer:build` |
| The design itself is in question, not its implementation. | `architect:refactor` |
| A finished conclusion needs adversarial attack rather than review. | `orchestrator:nemesis` |

### Never

- Edit the code under review — findings and recommendations only.
- Write an ADR; quality:observe may propose one, architect:adr writes it.
- Score or grade in quality:observe; that function reports conformance only.
- State a finding without the file, line or output that evidences it.

### Functions

| Function | What it does | Gate | Skills it may load | Produces |
|---|---|---|---|---|
| `quality:review` | PR validation — requirement mapping, quality scoring, coverage and documentation review. | — | `code_review_skill`<br>`spec_driven_development_skill` | `REVIEW.md`<br>`SCORE.json`<br>`comments/` |
| `quality:audit` | Codebase audit — architecture, SOLID violations, duplication, tech-debt score, roadmap. | — | `oop_skill`<br>`context_builder_skill` | `AUDIT_REPORT.md`<br>`HEALTH_METRICS.json`<br>`TECHNICAL_DEBT.md` |
| `quality:security` | Security audit — auth, injection risk, API security, data protection, infrastructure hardening. | — | `security_audit_skill` | `VULNERABILITY_REPORT.md`<br>`SEVERITY_ASSESSMENT.md`<br>`ATTACK_SCENARIOS.md`<br>`REMEDIATION_FIXES.md`<br>`REMEDIATION_PLAN.md`<br>`COMPLIANCE_REPORT.md`<br>`SECURITY_CHECKLIST.md` |
| `quality:perf` | Performance audit — profiling, bottleneck identification, optimisation, scalability projection. | — | `opentelemetry_skill`<br>`mssql_dba_skill` | `BOTTLENECK_ANALYSIS.md`<br>`SCALABILITY_PROJECTION.md`<br>`BEFORE_AFTER_CODE.md`<br>`OPTIMIZATION_ROADMAP.md`<br>`SCALABILITY_PLAN.md` |
| `quality:debug` | Production debugging — root cause, failure mechanism, edge cases, regression tests. | — | `debugging_skill`<br>`test_skill` | `CODE_BREAKDOWN.md`<br>`ROOT_CAUSE.md`<br>`FAILURE_EXPLANATION.md`<br>`EDGE_CASES.md`<br>`FIX_IMPLEMENTATION.md`<br>`MONITORING.md`<br>`REGRESSION_TESTS.md` |
| `quality:report` | Comprehensive quality report synthesising review, audit, security, perf and debug. | — | `multi_review_html_skill` | `QUALITY_REPORT.html`<br>`SUMMARY.md`<br>`metrics.json` |
| `quality:batch-review` | Batch PR review from a JSON manifest into one HTML report with per-PR tabs. | — | `multi_review_html_skill`<br>`code_review_skill` | `BATCH_REVIEW.html`<br>`METRICS_COMPARISON.md`<br>`TEAM_METRICS.json` |
| `quality:diagnose` | Conversational problem solver — clarify, investigate code, DB and config, propose solutions. | — | `debugging_skill`<br>`project_context_skill` | `DIAGNOSIS.md`<br>`SOLUTIONS.md`<br>`TRADEOFFS.md` |
| `quality:observe` | Four-way conformance comparison — requirement, ADR, spec and tests against code. Observations only. | RULE_12 | `adr_skill`<br>`current_tech_spec_skill`<br>`project_context_skill`<br>`traceability_skill` | `docs/observations/<PR|JIRA>-observations.md`<br>`docs/project-context/open-questions.md` |
| `quality:qa` | Maintain the five reusable suites — sanity, regression, integration, performance, security. | — | `test_skill`<br>`security_audit_skill`<br>`project_context_skill` | `docs/project-context/quality/<suite>.md`<br>`tests/<suite>/` |

**Principles:** goal driven execution, think before coding.

### Handoffs

| Direction | |
|---|---|
| **Consumes** | implementer:build — code to review<br>implementer:test — tests to assess for coverage and intent<br>architect:adr — decisions to compare the code against<br>ba:brd — acceptance criteria to validate against |
| **Produces** | implementer:build — ranked findings to fix<br>architect:adr — a proposed decision where one is missing<br>orchestrator:risk — findings that carry delivery risk |

---

## Which functions load a skill

The reverse of the tables above: change a skill and these are the functions
affected. Skills with no function listed here are loaded by name from within a
workflow rather than bound in config.

| Skill | Loaded by |
|---|---|
| [`adr_skill`](../../skills/adr_skill.md) | `architect:adr`, `architect:analyse`, `architect:spec`, `implementer:build`, `orchestrator:solve`, `orchestrator:tradeoff`, `quality:observe` |
| [`ansible_skill`](../../skills/ansible_skill.md) | `implementer:iac`, `implementer:pipeline` |
| [`ba_create_skill`](../../skills/ba_create_skill.md) | `ba:brd`, `ba:create` |
| [`backend_skill`](../../skills/backend_skill.md) | `architect:api`, `architect:design`, `architect:refactor`, `implementer:build`, `orchestrator:build` |
| [`code_documentation_skill`](../../skills/code_documentation_skill.md) | `implementer:doc`, `implementer:full`, `implementer:test`, `orchestrator:build` |
| [`code_review_skill`](../../skills/code_review_skill.md) | `quality:batch-review`, `quality:review` |
| [`context_builder_skill`](../../skills/context_builder_skill.md) | `architect:analyse`, `architect:design`, `architect:refactor`, `orchestrator:context`, `quality:audit` |
| [`current_tech_spec_skill`](../../skills/current_tech_spec_skill.md) | `architect:spec`, `quality:observe` |
| [`database_skill`](../../skills/database_skill.md) | `architect:design`, `architect:schema`, `implementer:build`, `orchestrator:build` |
| [`debugging_skill`](../../skills/debugging_skill.md) | `quality:debug`, `quality:diagnose` |
| [`frontend_skill`](../../skills/frontend_skill.md) | `implementer:build`, `orchestrator:build` |
| [`java_advanced_skill`](../../skills/java_advanced_skill.md) | `implementer:build` |
| [`jira_html_report_skill`](../../skills/jira_html_report_skill.md) | `ba:parse`, `ba:report` |
| [`layered_glass_ui_skill`](../../skills/layered_glass_ui_skill.md) | `implementer:build` |
| [`maven_skill`](../../skills/maven_skill.md) | `implementer:pipeline` |
| [`mssql_dba_skill`](../../skills/mssql_dba_skill.md) | `quality:perf` |
| [`multi_review_html_skill`](../../skills/multi_review_html_skill.md) | `quality:batch-review`, `quality:report` |
| [`nemesis_skill`](../../skills/nemesis_skill.md) | `orchestrator:nemesis` |
| [`oop_skill`](../../skills/oop_skill.md) | `orchestrator:review`, `quality:audit` |
| [`opentelemetry_skill`](../../skills/opentelemetry_skill.md) | `quality:perf` |
| [`project_context_skill`](../../skills/project_context_skill.md) | `architect:analyse`, `ba:brd`, `ba:clarify`, `ba:discover`, `implementer:build`, `orchestrator:context`, `quality:diagnose`, `quality:observe`, `quality:qa` |
| [`project_setup_skill`](../../skills/project_setup_skill.md) | `implementer:docker`, `orchestrator:ideate`, `orchestrator:plan` |
| [`python_advanced_skill`](../../skills/python_advanced_skill.md) | `implementer:build` |
| [`python_project_skill`](../../skills/python_project_skill.md) | `implementer:pipeline` |
| [`react_advanced_skill`](../../skills/react_advanced_skill.md) | `architect:a11y`, `architect:frontend`, `implementer:build` |
| [`security_audit_skill`](../../skills/security_audit_skill.md) | `orchestrator:risk`, `quality:qa`, `quality:security` |
| [`spec_driven_development_skill`](../../skills/spec_driven_development_skill.md) | `implementer:build`, `implementer:full`, `orchestrator:plan`, `quality:review` |
| [`test_skill`](../../skills/test_skill.md) | `implementer:full`, `implementer:test`, `orchestrator:build`, `quality:debug`, `quality:qa` |
| [`traceability_skill`](../../skills/traceability_skill.md) | `architect:spec`, `ba:discover`, `ba:trace`, `implementer:build`, `orchestrator:pr`, `quality:observe` |

29 of 45 skills are bound to a function in config.

The remaining 16 are **not orphans** — they are selected at run time
from the detected tech stack (`implementer:build` picks the matching language or
platform skill) or loaded by another skill, so no single function can declare them:

`agent_skill_design_skill`, `apache_camel_skill`, `apache_pulsar_skill`, `code_formatting_skill`, `code_health_skill`, `error_handling_skill`, `html_report_skill`, `jira_implementation_skill`, `jira_incremental_spec_generator_skill`, `logger_skill`, `lombok_skill`, `mcp_server_builder_skill`, `mcp_server_skill`, `mssql_advanced_skill`, `refactoring_skill`, `spring_advanced_skill`.

---

## Which functions a gate blocks

| Gate | Applies to | Agent-wide for |
|---|---|---|
| [RULE 11](rules.md) | `architect:design`, `architect:refactor`, `implementer:build`, `implementer:full`, `orchestrator:build`, `orchestrator:plan` | architect, implementer, orchestrator |
| [RULE 11a](rules.md) | `architect:adr`, `architect:api`, `architect:schema` | architect, implementer, orchestrator |
| [RULE 12](rules.md) | `orchestrator:nemesis`, `orchestrator:solve`, `orchestrator:tradeoff`, `quality:observe` | business_analyst, orchestrator, quality |
| [RULE 2](rules.md) | `implementer:test` | implementer |
| [RULE 9](rules.md) | `ba:clarify` | business_analyst |

---

## See also

- [agents.md](agents.md) — why five agents, and what each owns
- [functions.md](functions.md) — per-function inputs and the workflow each belongs to
- [rules.md](rules.md) — the gates themselves
- [skills.md](skills.md) — what each skill contains
- `python3 tools/agent_registry.py --invariants` — what validation checks
