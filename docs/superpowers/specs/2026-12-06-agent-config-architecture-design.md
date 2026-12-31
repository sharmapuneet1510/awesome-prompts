# Agent Config Architecture — Design

**Date:** 2026-12-06
**Status:** Accepted
**Author:** solution architecture review of the repository as a whole

---

## Intent

Give every agent a **declarative config** alongside its prose instruction, and
make that config the single source of truth for the agent registry.

Today an agent *is* a markdown file. Everything a machine needs to know about it
— its dispatch prefix, its callable functions, the skills it may load, the gates
it must honour — exists only as prose inside that file, and is recovered by
regular expression. This design separates the two concerns that are currently
fused:

| Concern | Audience | Today | After |
|---|---|---|---|
| **Config** — what this agent *is* and may do | tools, tests, exporter, CI | prose, scraped by regex | `agents/<role>/agent.yaml` |
| **Instruction** — how it behaves | the model | prose | `agents/<role>_agent.md` |

---

## Current state, measured

FACT — counted from the filesystem on 2026-12-06:

| | |
|---|---|
| Agents | 5 |
| Callable functions | 43, across 5 dispatch prefixes |
| Function contract files | 43 (`agents/*/functions/*.md`) |
| Skills | 44 |
| Agent instruction files | 10,034 lines total |
| Largest | `agents/implementer_agent.md`, 2,039 lines |
| Agent frontmatter keys | 3 — `name`, `version`, `description` |

The five instruction files are 6,052 of those 10,034 lines. The dispatch tables
that define the registry are 43 rows inside them.

---

## Problems, with the evidence for each

### P1 — The registry is a regex over prose

`tests/test_function_files.py:24` and `tests/nemesis/test_nemesis_registration.py:17`
both recover the function list this way:

```python
re.findall(r"^\| `%s:([\w-]+)`" % prefix, agent_markdown, re.M)
```

The authoritative list of this system's capabilities is therefore a function of
markdown table formatting. Change a pipe, lose a function. Nothing declares the
registry; it is inferred.

### P2 — Counts are hand-replicated across 14 documents

`test_the_documents_state_the_real_counts` asserts the numbers 43 and 44 appear,
in the right phrasing, in: `README.md` (two badges), `CLAUDE.md` (twice),
`agents/README.md`, `skills/README.md` (twice), `docs/README.md`,
`docs/02-reference/functions.md`, `.../skills.md`, `.../agents.md`,
`.../README.md` (twice), `docs/00-getting-started/concepts.md` (twice),
`docs/01-workflows/14-export-to-platforms.md` (twice),
`docs/99-archive/README.md`.

That test is a tripwire, not a source. Adding one function means editing
fourteen files by hand, and the test tells you only *that* you missed one.

### P3 — Each function has two representations and neither is authoritative

`implementer:build` exists twice:

- `agents/implementer/functions/build.md` — frontmatter, inputs, outputs, example
- `agents/implementer_agent.md:330` — `## Function 1: implementer:build`, the full procedure

Nothing checks that the two agree. The contract can say one thing and the
procedure another.

### P4 — Identity metadata has already drifted

`agents/README.md` lists all five agents at `v3.2`. Their frontmatter says
`3.0`, `3.0`, `3.0`, `3.1`, `1.0`. No test catches this, because the version is
not a contract anywhere. The exporter ships the frontmatter value, so the
published artefacts and the documentation disagree today.

### P5 — The interesting policy is unvalidatable

Nowhere in a machine-readable form does an agent declare:

- which skills it is allowed to load
- whether it may write production code
- which gates apply to which of its functions (RULE 11, RULE 11a)
- what it hands off, and to whom
- what it must never do

All five are prose, buried at varying depths in files up to 2,039 lines long. A
policy that cannot be read by a tool cannot be enforced by one — so RULE 11
compliance is, at present, a matter of the model having read far enough.

### P6 — One file, four concerns

Each instruction file mixes identity, routing, policy, and procedure. Procedure
is roughly 90% of the bytes, and identity is what most callers actually need.
A platform exporting an agent must ship all 2,039 lines to convey a 40-line
contract.

---

## Goals

1. One declarative config per agent, authoritative for the registry.
2. Config and prose cannot drift: a test fails when they disagree.
3. Policy that was prose becomes data — gates, skill allow-lists, code-write
   permission, handoffs.
4. Additive. No existing test changes behaviour, no generated artefact changes
   bytes, no instruction file is rewritten in this step.
5. Counts become derivable, so P2 can be closed mechanically later.

## Non-goals

- Rewriting or splitting the five instruction monoliths (that is the next step,
  and it needs this layer first).
- Changing the exporter's output. Platform projections stay byte-identical.
- Changing how a model is invoked at runtime. This is repository architecture,
  not a runtime scheduler.

## Anti-goals

Things that would make this a failure even if it worked:

- **A second place to maintain the same list.** If `agent.yaml` and the dispatch
  table must both be hand-edited and merely agree, the change has added work
  rather than removed it. Mitigation: the config is authoritative and the test
  compares against prose, so the prose becomes the derived copy; a generator
  closes the loop in step 2.
- **A schema nobody can satisfy.** Config that demands facts the repository does
  not have invites placeholder values, which are worse than absence.
- **Ceremony.** Five YAML files that no tool reads would be pure overhead.

## Constraints

- Python ≥ 3.11; `pyyaml>=6.0` is already a declared dependency (`pyproject.toml:38`).
- `CLAUDE.md` must stay under 6,000 characters (`test_stays_small`) and every
  backticked path in it must exist (`test_every_backticked_path_exists`).
- `plugins/` and `.claude-plugin/` are committed and must stay fresh
  (`tests/test_plugins_repo.py`).
- Every discovery glob in `tools/exporter.py` and in the tests matches `*.md`
  only (`exporter.py:1481`, `:1522`), so adding `*.yaml` under `agents/` is
  inert by construction.

---

## Approaches considered

### A — Frontmatter expansion

Add the new keys to the existing YAML frontmatter of each `*_agent.md`.

*For:* no new files; one place per agent; the exporter already parses frontmatter.
*Against:* the exporter's parser is hand-rolled and supports a narrow subset — it
cannot read nested lists of mappings, which the function registry needs. The
frontmatter would also become longer than some whole function files, and it ships
to every platform inside the prompt, spending context on data the model does not
need.

### B — One config file per agent *(chosen)*

`agents/<role>/agent.yaml`, next to that agent's existing `functions/` and
`modules/` directories.

*For:* config and instruction are separable by audience — tools read the YAML,
the model reads the markdown. Full YAML, so nesting is free. It lands beside the
per-agent directory structure that already exists. Inert to every current glob.
*Against:* two files per agent; the registry and the prose dispatch table coexist
until step 2 generates the latter.

### C — One central registry file

A single `agents/registry.yaml` describing all five.

*For:* one file to read; counts trivially derivable.
*Against:* every agent change touches one shared file, so concurrent work
conflicts there; it separates an agent's config from the agent, which is the
coupling this design is trying to establish. Rejected.

### D — JSON Schema plus a validator dependency

B, plus `jsonschema` for validation.

*For:* declarative validation, machine-readable schema artefact.
*Against:* a new runtime dependency for five files, and the checks that actually
matter here are cross-file (does this function's file exist, does its declared
prefix match, does this skill exist) which JSON Schema cannot express anyway.
Validation lives in Python instead.

**Chosen: B.** It matches the repository's existing shape, needs no new
dependency, and keeps the model's context free of the machine's bookkeeping.

---

## The target architecture

Six layers, each with one owner and one audience:

```
L0  instructions/master_instruction_set.md    rules every agent obeys (RULES 0–12)
L1  agents/<role>/agent.yaml                  CONFIG   — read by tools  ← new
L2  agents/<role>_agent.md                    INSTRUCTION — read by the model
L3  agents/<role>/functions/<fn>.md           one callable contract + procedure
L4  skills/<name>_skill.md                    reusable implementation knowledge
L5  plugins/, .cursor/, .gemini/, …           generated platform projections
```

The dependency rule is one-directional: **L5 derives from L1–L4; L1 derives from
nothing.** Config is the root. Nothing above it is scraped.

```
                    ┌──────────────────────────────┐
                    │  agents/<role>/agent.yaml    │  L1  authoritative
                    └──────────────┬───────────────┘
                 ┌─────────────────┼─────────────────┐
                 ▼                 ▼                 ▼
        tools/agent_registry   tests/            tools/exporter.py
        (loader + CLI)         test_agent_config  (projections, L5)
                 │                 │
                 ▼                 ▼
        derived counts      config ↔ prose ↔ filesystem
        for the 14 docs     agreement
```

### The schema

```yaml
apiVersion: awesome-prompts/v1      # schema version, for migration
kind: Agent

id: architect                        # directory name under agents/
name: "AP: Architect Agent"          # must equal the instruction's frontmatter name
version: "3.0"                       # must equal the instruction's frontmatter version
role: Architecture & Design          # one line, for nav tables
prefix: architect                    # the dispatch prefix; functions are <prefix>:<id>
instruction: ../architect_agent.md   # relative to this file; must exist

charter:
  mission: >                         # why this agent exists
  motto: >                           # optional
  use_when:  [...]                   # routing in
  not_when:                          # routing out — every target must be a real agent or function
    - condition: ...
      instead: quality:review

policy:
  principles: [...]                  # subset of the four foundational principles
  writes_code: false                 # may this agent emit production source?
  gates: [RULE_11, RULE_11a]         # gates that apply agent-wide
  never: [...]                       # hard prohibitions, prose, one line each

functions:                           # THE REGISTRY
  - id: design                       # file must be functions/<id>.md
    summary: >                       # one line
    skills: [backend_skill, ...]     # allow-list; each must exist in skills/
    gate: RULE_11                    # optional, per-function
    produces: [...]                  # artefacts

handoffs:
  consumes: [...]                    # upstream producers
  produces: [...]                    # downstream consumers
```

### What the validator enforces

Cross-file invariants, which is the whole point:

| # | Invariant |
|---|---|
| 1 | `id` matches the directory the config sits in |
| 2 | `instruction` resolves to a file that exists |
| 3 | `name` and `version` equal the instruction's frontmatter — closes **P4** |
| 4 | `prefix` is the prefix the instruction's dispatch table uses |
| 5 | every `functions[].id` has `functions/<id>.md` on disk |
| 6 | that file's own `prefix:` frontmatter equals `<prefix>:<id>` |
| 7 | the config's function-id set equals the dispatch table's — closes **P1** |
| 8 | every skill named anywhere exists in `skills/` |
| 9 | every `not_when[].instead` names a real agent or a real `prefix:function` |
| 10 | every gate is one defined in the master instruction set |
| 11 | `principles` are drawn from the four foundational ones |
| 12 | the five configs' function ids are disjoint and total 43 |
| 13 | every `produces` entry is declared by the function file's `Outputs` block |

Invariant 7 is the load-bearing one: it makes the prose table a *checked copy* of
the config rather than the source.

**Invariant 13 was added on 2026-12-07, not in this change.** Writing the
beginner walkthroughs in `docs/04-examples/walkthroughs/` meant stating which
file each function creates, and the two sources disagreed: 34 of the 43
`produces` lists written here paraphrased the filenames instead of copying them
from the function file. `quality:review` claimed a `review-report.html` that no
run writes, and `architect:spec` named `docs/current-tech-spec.md` for the file
the rest of the repository calls `docs/current-technical-specification.md` —
and `agent-capabilities.md`, generated from these entries, published all of it
as fact. The function file is the run-time truth, because it is what ships to
all eight platforms as the function's instruction, so the configs were corrected
to match it and invariant 13 now holds them there. It covers 35 of 43
functions; the orchestrator's eight declare outputs as a `**Output:**` bullet
list rather than an `## Outputs` block, so they are unchecked and
`tests/test_agent_config.py` pins that list so the exemption cannot grow.

---

## Migration path

**Step 1 — this change.** Add the config layer, the loader, and the test. Nothing
else moves. The repository gains a declarative registry and twelve enforced
invariants; the generated artefacts are untouched.

**Step 2 — generate what is currently copied.** Teach the loader to emit the
dispatch tables and the count strings, and have the exporter and docs consume
them. Closes P2 (fourteen hand-maintained numbers) and demotes the prose tables
to generated output.

**Step 3 — dissolve the monoliths.** With the registry authoritative, each
`## Function N:` section in an instruction file moves into the matching
`functions/<id>.md`, which already exists and already holds its contract. The
instruction file keeps identity, routing, and policy — roughly 200 lines instead
of 2,039. Closes P3 and P6.

**Step 4 — enforce policy at runtime.** `writes_code` and `gates` become
inputs to the spec-gate hook, so RULE 11 is checked by a tool instead of trusted
to the model's attention span. Closes P5.

Steps 2–4 are each independently shippable and each needs step 1 first. That
ordering is the reason this change is additive: the value is in having a root for
the dependency graph, and a root is worth having before anything is rebuilt on it.

---

## What is left to the builder

- Exact wording of `charter.mission` and `policy.never` per agent: taken from the
  existing instruction prose, condensed, not invented.
- Whether `tools/agent_registry.py` grows a `--table` renderer in step 1 or step 2.
  Built in step 1, unused by docs until step 2 — it is how the invariant-7 diff is
  made legible when it fails.
- `version` values stay as the frontmatter has them (`3.0`/`3.1`/`1.0`), not as
  `agents/README.md` claims (`v3.2`). The frontmatter is what ships, so it wins;
  the README is corrected to match.
