# Skill Reference

**45 skills.** Reusable implementation modules that agents dispatch to. A skill
knows *how*; an [agent](agents.md) decides *what*.

Skills are never invoked directly by users — agents load them. Source:
`skills/*.md`.

Every skill opens with a **Quick Card**: use when, skip when, inputs, produces,
steps, done when, and which section to load on demand — plus *senior defaults*
for coding skills. An agent reads the card and loads the body only when a step
needs it. See [SUPER_SKILLS_ENHANCEMENT.md](SUPER_SKILLS_ENHANCEMENT.md).

---

## Governance & knowledge

These five form one system and are read together (`nemesis_skill` is listed here because it challenges what they record). `adr_skill` is the root —
everything else reads from it.

| Skill | Owns |
|---|---|
| `adr_skill` | Engineering Decision Records: 13-field template, seven-state lifecycle, ten decision types, supersede chain, ID allocation, trigger rule |
| `current_tech_spec_skill` | Current Technical Specification as a projection of Accepted ADRs; Final Implementation Record |
| `project_context_skill` | The 14-node shared knowledge tree and its ownership matrix |
| `traceability_skill` | The eight-hop chain and its 18 validation checks |
| `spec_driven_development_skill` | The requirements → design → tasks gate (RULE 11) |
| `nemesis_skill` | Adversarial validation mode: reverse hypothesis, counterexamples, evidence grading, five-way verdict, ranked failure-cause hypotheses |

See [../01-workflows/05-record-a-decision.md](../01-workflows/05-record-a-decision.md).

---

## Generation

| Skill | Produces |
|---|---|
| `backend_skill` | REST APIs (FastAPI, Spring Boot) |
| `frontend_skill` | React components and hooks |
| `layered_glass_ui_skill` | A styled surface: token block, 8-point layout, glass levels 1–3, named micro-interactions |
| `database_skill` | SQL schema and migrations (PostgreSQL, MySQL, MSSQL) |
| `test_skill` | Unit, integration, and E2E tests (JUnit 5, pytest, Jest) |
| `code_documentation_skill` | Javadoc, docstrings, JSDoc |

---

## Language & framework standards

| Skill | Covers |
|---|---|
| `java_advanced_skill` | Java 17/21 idioms and patterns |
| `spring_advanced_skill` | Spring Framework and Spring Boot internals |
| `python_advanced_skill` | Python 3.11+, async, typing |
| `react_advanced_skill` | React 18+, TypeScript, hooks |
| `mssql_advanced_skill` | T-SQL patterns and optimisation |
| `mssql_dba_skill` | Running-server diagnosis: blocking, deadlocks, waits, Query Store, index and partition review |
| `apache_camel_skill` | Integration and EIP patterns |
| `apache_pulsar_skill` | Messaging, producers, consumers |
| `logger_skill` | SLF4J, Logback, structured logging |
| `lombok_skill` | Annotations and boilerplate reduction |
| `opentelemetry_skill` | Tracing, metrics, observability |

---

## Quality & analysis

| Skill | Covers |
|---|---|
| `code_review_skill` | Six-phase PR analysis with scoring |
| `code_health_skill` | Issue taxonomy and severity scoring |
| `code_formatting_skill` | Style standards |
| `security_audit_skill` | OWASP Top 10, severity grading, fix discipline |
| `debugging_skill` | Reproduce → isolate → hypothesise → fix → regression-test |
| `refactoring_skill` | Safe, reversible structural change |
| `error_handling_skill` | Exception handling and recovery patterns |
| `oop_skill` | OOP pillars, SOLID, design patterns |
| `multi_review_html_skill` | Batch PR review HTML with sidebar tabs |

---

## Build, setup & operations

| Skill | Covers |
|---|---|
| `project_setup_skill` | Stack, one library per use case, project rules, `AGENTS.md`, scaffold, approval gate — before feature code |
| `maven_skill` | Parent POM, BOM import, pinned plugins, Enforcer convergence, test and coverage gates, SBOM, wrapper |
| `python_project_skill` | uv and lockfile, `pyproject.toml`, ruff, strict mypy, pytest gates, pip-audit, Docker image |
| `ansible_skill` | Roles, inventories, Vault, idempotency, lint/check/apply loop, rolling updates |

---

## Reporting

| Skill | Covers |
|---|---|
| `html_report_skill` | The self-contained HTML run report: what was done, artifacts, claims, gates, open items. Written only when a run changes files |

---

## Context & requirements

| Skill | Covers |
|---|---|
| `context_builder_skill` | Project architecture and tech-stack analysis |
| `ba_create_skill` | Plain-text requirements → Jira JSON + BDD HTML cards |
| `jira_html_report_skill` | Parse Jira exports → HTML backlog |
| `jira_implementation_skill` | One Jira ticket → classified, gated, test-first implementation → PR with criteria matrix → Jira write-back |
| `jira_incremental_spec_generator_skill` | Read Jira incrementally → book-format specification |

---

## Meta

| Skill | Covers |
|---|---|
| `agent_skill_design_skill` | Authoring new skills in this repository |
| `mcp_server_skill` | Tool minimisation, least-privilege scoping, schema clarity |
| `mcp_server_builder_skill` | Building an MCP server: SDK pinning, transport choice, testing, Claude Code registration |

---

## Why skills instead of tech-specific agents

Before v4.0.0 there was an agent per stack. Each duplicated the others' testing
guidance, documentation rules, and error handling.

Now one implementer detects the stack and loads the matching skill:

```
implementer:build
    ↓ detect stack
    ├─ Java?       → java_advanced_skill + spring_advanced_skill
    ├─ Python?     → python_advanced_skill
    ├─ React?      → react_advanced_skill
    ├─ SQL?        → database_skill + mssql_advanced_skill (+ mssql_dba_skill to diagnose)
    ├─ Build?      → maven_skill / python_project_skill; ansible_skill for hosts
    └─ all         → code_documentation_skill + test_skill + error_handling_skill
```

Adding a language means adding a skill, not an agent.

---

## Writing a new skill

Read `skills/agent_skill_design_skill.md` first. In short: YAML frontmatter with
`name`, `version`, `description`, and `applies_to`; a Quick Card under the H1
(`agent_skill_design_skill` §3a); state what the skill owns and what it refuses;
embed templates inline rather than in a separate directory; register it in
`skills/README.md`. `python3 tools/skill_validator.py` checks the frontmatter
and code fences.

Skills export to all eight platforms automatically — see
[../01-workflows/14-export-to-platforms.md](../01-workflows/14-export-to-platforms.md).

---

## See also

- `skills/README.md` — the canonical index with per-skill "used by"
- [agents.md](agents.md) · [functions.md](functions.md)
