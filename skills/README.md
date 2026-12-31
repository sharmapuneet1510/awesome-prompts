# 🛠️ Skills Directory (v5.1 — Super Skills)

> Reusable, tech-specific implementation modules used by agents. 45 skills, zero orphans.
>
> Every skill opens with a **Quick Card** — use-when, inputs, outputs, steps, done-when, and which section to load on demand — so an agent reads the card and loads the body only when a step needs it. Runs that change files write one HTML report per [`html_report_skill`](html_report_skill.md).
>
> 📖 [The super-skill standard](../docs/02-reference/SUPER_SKILLS_ENHANCEMENT.md) · 🧭 [Skills playbook — which skill loads at each SDLC stage](../docs/01-workflows/skills-playbook.md)

## Quick Navigation (45 Skills)

| # | Skill | Purpose | Language | Used By |
|---|-------|---------|----------|---------|
| 1 | [Code Documentation](code_documentation_skill.md) | Javadoc, docstrings, JSDoc | Java/Python/JS | Most agents |
| 2 | [Code Review](code_review_skill.md) | 6-phase PR analysis + scoring | All languages | Code Reviewer |
| 3 | [Code Health](code_health_skill.md) | Issue taxonomy, severity scoring | All languages | Codebase Auditor |
| 4 | [Code Formatting](code_formatting_skill.md) | Indentation, line length, naming | Java/Python/JS | All agents |
| 5 | [Database](database_skill.md) | SQL schema, migrations, indexing | PostgreSQL/MySQL/MSSQL | Autonomous Dev, Architecture |
| 6 | [Backend API](backend_skill.md) | REST API generation (wrapper) | FastAPI/Spring Boot | Implementation |
| 7 | [Frontend](frontend_skill.md) | React components (wrapper) | React/TypeScript | Implementation |
| 8 | [Testing](test_skill.md) | Unit/integration/E2E tests | JUnit5/pytest/Jest | Test Engineer |
| 9 | [Context Builder](context_builder_skill.md) | Project scanning, architecture.md | All stacks | All agents |
| 10 | [Error Handling](error_handling_skill.md) | Try-catch, exceptions, recovery | Java/Python/JavaScript | All agents |
| 11 | [Java Advanced](java_advanced_skill.md) | Java 17/21, Spring Boot 3.x | Java | Implementation |
| 12 | [Python Advanced](python_advanced_skill.md) | Python 3.11+, async, FastAPI | Python | Implementation |
| 13 | [React Advanced](react_advanced_skill.md) | React 18+, TypeScript, hooks | React/TypeScript | Implementation, Frontend Engineer |
| 14 | [MSSQL Advanced](mssql_advanced_skill.md) | T-SQL, stored procedures, optimization | SQL Server | Implementation |
| 15 | [OOP Patterns](oop_skill.md) | Encapsulation, inheritance, polymorphism, SOLID | All languages | All agents |
| 16 | [Apache Camel](apache_camel_skill.md) | EIP patterns, routes, components | Java/Spring Boot | Advanced integrations |
| 17 | [Apache Pulsar](apache_pulsar_skill.md) | Messaging, producers, consumers | Java/Python | Advanced messaging |
| 18 | [Spring Advanced](spring_advanced_skill.md) | Spring Framework, Spring Boot internals | Java/Spring Boot | Advanced Java |
| 19 | [OpenTelemetry](opentelemetry_skill.md) | Tracing, metrics, observability | Java/Spring Boot | Advanced monitoring |
| 20 | [Logger](logger_skill.md) | SLF4J, Logback, structured logging | Java | All Java agents |
| 21 | [Lombok](lombok_skill.md) | @Data, @Builder, boilerplate reduction | Java | Advanced Java |
| 22 | [JIRA HTML Report](jira_html_report_skill.md) | Parse JIRA, generate HTML backlog | Language-agnostic | Business Analyst |
| 23 | [BA Create](ba_create_skill.md) | Parse plain-text requirements → JIRA JSON + BDD HTML cards | Language-agnostic | Business Analyst |
| 24 | [Multi-Review HTML](multi_review_html_skill.md) | Batch PR review HTML with sidebar tabs + summary dashboard | Language-agnostic | Quality Agent |
| 25 | [JIRA Incremental Spec Generator](jira_incremental_spec_generator_skill.md) | Read JIRA incrementally, generate comprehensive application spec (book format) | Language-agnostic | Orchestrator, Architect |
| 26 | [Spec-Driven Development](spec_driven_development_skill.md) | Requirements → design → tasks gate before implementation | Language-agnostic | Orchestrator, Architect, Implementer, Quality |
| 27 | [Debugging](debugging_skill.md) | Reproduce → isolate → hypothesize → fix → regression-test loop | Language-agnostic | Quality Agent, Implementer |
| 28 | [Refactoring](refactoring_skill.md) | Safe, reversible structural change without behavior change | Language-agnostic | Implementer, Architect |
| 29 | [Security Audit](security_audit_skill.md) | OWASP Top 10 checklist, severity grading, fix discipline | Language-agnostic | Quality Agent |
| 30 | [MCP Server & Tool Design](mcp_server_skill.md) | Tool minimization, least-privilege scoping, schema clarity | Language-agnostic | Architect, Implementer |
| 31 | [Agent Skill Design](agent_skill_design_skill.md) | Meta-guidance for authoring new skills in this repo | Language-agnostic | All agents |
| 32 | [ADR](adr_skill.md) | Engineering Decision Records: 13-field template, 7-state lifecycle, 10 decision types, supersede chain | Language-agnostic | Architect |
| 33 | [Project Context](project_context_skill.md) | 14-node shared knowledge tree + ownership matrix (who writes what, when) | Language-agnostic | All agents |
| 34 | [Current Technical Specification](current_tech_spec_skill.md) | Latest-approved-design-only spec, projected from Accepted ADRs + Final Implementation Record | Language-agnostic | Architect |
| 35 | [Traceability](traceability_skill.md) | 8-hop chain (requirement → release) + 18 validation checks | Language-agnostic | Business Analyst, Quality |
| 36 | [MCP Server Builder](mcp_server_builder_skill.md) | Build an MCP server: SDK pinning, stdio vs HTTP, Python/TS examples, 3-layer testing, Claude Code registration | Python/TypeScript (Java: pointers) | Implementer, Architect |
| 37 | [NEMESIS](nemesis_skill.md) | Adversarial validation mode: reverse hypothesis, counterexamples, evidence grading, five-way verdict, ranked failure-cause hypotheses | Language-agnostic | Orchestrator, Quality |
| 38 | [HTML Run Report](html_report_skill.md) | One shared contract for the self-contained HTML report a run writes: what was done, artifacts, claims, gates, open items | Language-agnostic | All agents |
| 39 | [MSSQL DBA](mssql_dba_skill.md) | Diagnose a running SQL Server: head blockers, deadlock graphs, waits, Query Store, missing/unused/redundant indexes, statistics, partition alignment and sliding window | SQL Server / Azure SQL | Quality Agent |
| 40 | [Project Setup](project_setup_skill.md) | Before feature code: stack, one library per use case, project rules, AGENTS.md, ADRs, scaffold — then an approval gate | Java/Python/TypeScript | Orchestrator, Architect |
| 41 | [Maven](maven_skill.md) | Parent POM, BOM import, every plugin pinned, Enforcer convergence, Surefire/Failsafe, JaCoCo gate, SBOM, wrapper | Java / Maven | Implementer |
| 42 | [Python Project](python_project_skill.md) | uv + lockfile, pyproject.toml, src layout, ruff, strict mypy, pytest gates, pip-audit, slim non-root image | Python | Implementer |
| 43 | [Ansible](ansible_skill.md) | Roles with argument specs, idempotent FQCN tasks, validated templates, Vault secrets, lint/check/apply-twice loop, rolling updates | Ansible | Implementer |
| 44 | [Jira Implementation](jira_implementation_skill.md) | One Jira ticket end to end: read, refuse without testable AC, classify and route to the right skills and gates, one test per AC written first, PR with criteria matrix, confirmed Jira write-back | Language-agnostic | Implementer, Orchestrator |
| 45 | [Layered Glass UI](layered_glass_ui_skill.md) | One primary element, 8-point grid, 4 font sizes, 3 glass levels, one light direction, 10 named micro-interactions | CSS / any framework | Implementation, Architecture |

---

## 🎯 Skill Organization

### Core Skills (Used by Most Agents)
- `code_documentation_skill` — Code docs
- `context_builder_skill` — Project context
- `test_skill` — Testing
- `backend_skill` — REST APIs
- `frontend_skill` — UI components

### Language-Specific Skills
- **Java:** `java_advanced_skill`, `spring_advanced_skill`, `logger_skill`, `lombok_skill`
- **Python:** `python_advanced_skill`
- **React/TypeScript:** `react_advanced_skill`
- **SQL/Database:** `database_skill`, `mssql_advanced_skill`

### Advanced/Specialized Skills
- `apache_camel_skill` — Integration patterns
- `apache_pulsar_skill` — Messaging
- `opentelemetry_skill` — Observability
- `error_handling_skill` — Exception handling
- `oop_skill` — Design patterns
- `code_health_skill` — Issue taxonomy
- `code_review_skill` — PR analysis
- `code_formatting_skill` — Code style

### Business Analyst Skills (Backlog & Requirements)
- `jira_html_report_skill` — Parse JIRA exports, generate HTML backlog reports
- `ba_create_skill` — Parse plain-text requirements, generate JIRA JSON + BDD HTML cards
- `jira_incremental_spec_generator_skill` — Read JIRA incrementally by prefix, generate comprehensive application specification in book format

### Quality Agent Skills (Batch Review)
- `multi_review_html_skill` — Batch PR review HTML with sidebar tabs, summary dashboard, export options

### Build, Setup & Operations
- `project_setup_skill` — stack, library-per-use-case catalog, project rules, AGENTS.md, scaffold, approval gate
- `maven_skill` — Maven builds that fail on version conflicts and unpinned plugins
- `python_project_skill` — uv, pyproject.toml, lint/type/test gates, packaging, Docker
- `ansible_skill` — configuration management with idempotent, linted, Vault-safe roles
- `mssql_dba_skill` — diagnosing and tuning a running SQL Server

### Reporting (All Agents)
- `html_report_skill` — the run report every skill writes when it changes files; its `<head>` tokens are shared by every HTML deliverable

### Spec-Driven Platform Skills (Governance & Knowledge)
These five form one system and are read together (`nemesis_skill` is listed with them because it challenges what they record). `adr_skill` is the root —
everything else reads from it.

- `adr_skill` — Engineering Decision Records; the only source of recorded decisions
- `current_tech_spec_skill` — Current Technical Specification, projected from Accepted ADRs
- `project_context_skill` — the 14-node shared knowledge tree and its ownership matrix
- `traceability_skill` — the 8-hop chain and its 18 validation checks
- `spec_driven_development_skill` — the requirements → design → tasks gate they build on
- `nemesis_skill` — adversarial validation: attacks a finished conclusion and returns a verdict with failure-cause hypotheses

---

## 📝 Consolidated in v2.0

**Removed (12 Orphaned Skills):**
- ❌ `documentation_skill` — Duplicate of `code_documentation_skill`
- ❌ `java11_skill`, `java17_skill` — Subsumed by `java_advanced_skill`
- ❌ `rest_api_java_skill`, `rest_api_python_skill` — Subsumed by `backend_skill`
- ❌ `testing_junit5_skill`, `testing_pytest_skill`, `testing_react_skill` — Subsumed by `test_skill`
- ❌ `camel_exception_handling_skill` — Consolidated into `apache_camel_skill`
- ❌ `camel_pulsar_integration_skill` — Consolidated into `apache_camel_skill`
- ❌ `spring_camel_integration_skill` — Consolidated into `apache_camel_skill`
- ❌ `sonarqube_vulnerability_skill` — Consolidated into `code_health_skill`

**New Skills Added:**
- ✅ `jira_html_report_skill` — Parse JIRA exports, generate HTML backlog reports

---

## 🏗️ Skills Architecture

```text
Implementation Agent
    ↓
Detect tech stack
    ├─ Java? → java_advanced_skill + spring_advanced_skill
    ├─ Python? → python_advanced_skill
    ├─ React? → react_advanced_skill
    ├─ SQL? → database_skill + mssql_advanced_skill
    └─ All → code_documentation_skill + test_skill + error_handling_skill
    ↓
Skill executes implementation
    ├─ Code patterns
    ├─ Best practices
    ├─ Quality standards
    └─ Testing approach
    ↓
Generate complete code
```

---

## 📚 Skill Categories

### Code Quality & Documentation
- `code_documentation_skill` — JSDoc/docstrings/Javadoc
- `code_review_skill` — 6-phase PR analysis
- `code_health_skill` — Issue taxonomy + severity
- `code_formatting_skill` — Style standards

### Testing
- `test_skill` — Unit/integration/E2E tests (orchestrator)
- ~~`testing_junit5_skill`~~ (subsumed)
- ~~`testing_pytest_skill`~~ (subsumed)
- ~~`testing_react_skill`~~ (subsumed)

### Database & Persistence
- `database_skill` — Schema design, migrations, indexing
- `mssql_advanced_skill` — T-SQL + SQL Server optimization

### Backend Development
- `backend_skill` — REST API generation (FastAPI, Spring Boot)
- `java_advanced_skill` — Java 17+ patterns
- `python_advanced_skill` — Python 3.11+ patterns
- `spring_advanced_skill` — Spring internals

### Frontend Development
- `frontend_skill` — React components (orchestrator)
- `react_advanced_skill` — React 18+, hooks, TypeScript
- `layered_glass_ui_skill` — visual rules for the surface itself: hierarchy, grid, type scale, glass, light, motion

### Integration & Messaging
- `apache_camel_skill` — EIPs, route DSL
- `apache_pulsar_skill` — Messaging patterns
- ~~`camel_exception_handling_skill`~~ (consolidated)
- ~~`camel_pulsar_integration_skill`~~ (consolidated)
- ~~`spring_camel_integration_skill`~~ (consolidated)

### Observability & Logging
- `opentelemetry_skill` — Tracing, metrics, logs
- `logger_skill` — SLF4J, Logback, structured logging

### Cross-Cutting
- `error_handling_skill` — Exception handling
- `oop_skill` — Design patterns, SOLID
- `context_builder_skill` — Project context, architecture

### Business Analysis
- `jira_html_report_skill` — JIRA export → HTML backlog
- `jira_implementation_skill` — one Jira ticket → reviewed PR, with Jira write-back

---

## 🔗 Links

- **[Agents Directory](../agents/README.md)** — Agent definitions (5 total)
- **[Tools Documentation](../tools/README.md)** — Utility scripts
- **[Master Rules](../instructions/master_instruction_set.md)** — Non-negotiable standards
- **[Main README](../README.md)** — Project overview

---

**Last Updated:** September 29, 2026 | **Version:** 5.1 (Super Skills) | **Skills:** 44 | **Agents:** 5
