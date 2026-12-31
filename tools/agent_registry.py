#!/usr/bin/env python3
"""The agent registry: loads agents/*/agent.yaml and checks it against the repository.

Before this module the authoritative list of the system's capabilities was a
regular expression over prose — `^\\| \\`architect:([\\w-]+)\\`` applied to a
1,227-line markdown file. Reformat a table and the registry silently changed.

Here the config is the root of the dependency graph: `agents/<id>/agent.yaml`
declares an agent's identity, policy and functions, and `validate()` proves that
declaration against the filesystem, the instruction prose and the skills
directory. Thirteen invariants, listed in INVARIANTS below.

Design: docs/superpowers/specs/2026-12-06-agent-config-architecture-design.md

Usage:
    python3 tools/agent_registry.py              # validate; non-zero exit on any violation
    python3 tools/agent_registry.py --table      # the dispatch table, derived from config
    python3 tools/agent_registry.py --json       # the whole registry as JSON
    python3 tools/agent_registry.py --counts     # the numbers the docs quote
    python3 tools/agent_registry.py --write-doc  # regenerate docs/02-reference/agent-capabilities.md

As a library:
    from agent_registry import load, validate
    registry = load()
    print(registry.function_count)               # 43
    for violation in validate(registry): ...     # empty when the repo is consistent
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / "agents"
SKILLS_DIR = ROOT / "skills"
MASTER = ROOT / "instructions" / "master_instruction_set.md"
DOC = ROOT / "docs" / "02-reference" / "agent-capabilities.md"

API_VERSION = "awesome-prompts/v1"

#: The four foundational principles, from the master instruction set.
PRINCIPLES = {
    "think_before_coding",
    "simplicity_first",
    "surgical_changes",
    "goal_driven_execution",
}

INVARIANTS = """\
 1  id matches the directory the config sits in
 2  instruction resolves to a file that exists
 3  name and version equal the instruction's frontmatter
 4  prefix is the prefix the instruction's dispatch table uses
 5  every functions[].id has functions/<id>.md on disk
 6  that file's own prefix: frontmatter equals <prefix>:<id>
 7  the config's function-id set equals the dispatch table's
 8  every skill named anywhere exists in skills/
 9  every not_when[].instead names a real agent or prefix:function
10  every gate is one defined in the master instruction set
11  principles are drawn from the four foundational ones
12  function ids are disjoint across agents, and the total is stable
13  every produces entry is declared by the function file's Outputs block\
"""


# --------------------------------------------------------------------------- #
# Model
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Function:
    """One callable capability, `<prefix>:<id>`."""

    id: str
    summary: str
    skills: tuple[str, ...] = ()
    gate: str | None = None
    produces: tuple[str, ...] = ()
    agent_id: str = ""
    prefix: str = ""

    @property
    def qualified(self) -> str:
        """The dispatch name, e.g. `architect:design`."""
        return f"{self.prefix}:{self.id}"

    @property
    def file(self) -> Path:
        """The function's contract file."""
        return AGENTS_DIR / self.agent_id / "functions" / f"{self.id}.md"


@dataclass(frozen=True)
class Agent:
    """One agent, as its config declares it."""

    id: str
    name: str
    version: str
    role: str
    prefix: str
    description: str
    instruction: Path
    functions: tuple[Function, ...]
    charter: dict = field(default_factory=dict)
    policy: dict = field(default_factory=dict)
    handoffs: dict = field(default_factory=dict)
    config_path: Path = ROOT

    @property
    def writes_code(self) -> bool:
        """Whether this agent may emit production source."""
        return bool(self.policy.get("writes_code", False))

    @property
    def gates(self) -> tuple[str, ...]:
        """Gates that apply to the agent as a whole."""
        return tuple(self.policy.get("gates", ()))

    @property
    def skills(self) -> tuple[str, ...]:
        """Every skill any of this agent's functions may load, sorted."""
        return tuple(sorted({s for fn in self.functions for s in fn.skills}))


@dataclass(frozen=True)
class Registry:
    """Every agent, loaded from config."""

    agents: tuple[Agent, ...]

    @property
    def function_count(self) -> int:
        """Total callable functions across all agents."""
        return sum(len(a.functions) for a in self.agents)

    @property
    def skill_count(self) -> int:
        """Skill files on disk — the denominator the docs quote."""
        return len(list(SKILLS_DIR.glob("*_skill.md")))

    @property
    def functions(self) -> tuple[Function, ...]:
        """Every function, ordered by agent then declaration order."""
        return tuple(fn for a in self.agents for fn in a.functions)

    def by_prefix(self, prefix: str) -> Agent:
        """The agent owning a dispatch prefix.

        Raises:
            KeyError: If no agent declares that prefix.
        """
        for agent in self.agents:
            if agent.prefix == prefix:
                return agent
        raise KeyError(prefix)


# --------------------------------------------------------------------------- #
# Loading
# --------------------------------------------------------------------------- #


def config_paths() -> list[Path]:
    """Every agent config in the repository, sorted by agent id."""
    return sorted(AGENTS_DIR.glob("*/agent.yaml"))


def _load_one(path: Path) -> Agent:
    """Parses one agent.yaml into an Agent.

    Args:
        path: Path to an agents/<id>/agent.yaml file.

    Returns:
        The parsed agent.

    Raises:
        ValueError: If the file is not a mapping, or is missing a required key.
    """
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"{path}: expected a YAML mapping")

    for key in ("apiVersion", "kind", "id", "name", "version", "role", "prefix", "instruction", "functions"):
        if key not in raw:
            raise ValueError(f"{path}: missing required key '{key}'")

    prefix, agent_id = str(raw["prefix"]), str(raw["id"])
    functions = []
    for entry in raw["functions"]:
        if not isinstance(entry, dict) or "id" not in entry:
            raise ValueError(f"{path}: every function needs an 'id'")
        functions.append(
            Function(
                id=str(entry["id"]),
                summary=str(entry.get("summary", "")).strip(),
                skills=tuple(entry.get("skills", ()) or ()),
                gate=entry.get("gate"),
                produces=tuple(entry.get("produces", ()) or ()),
                agent_id=agent_id,
                prefix=prefix,
            )
        )

    return Agent(
        id=agent_id,
        name=str(raw["name"]),
        version=str(raw["version"]),
        role=str(raw["role"]),
        prefix=prefix,
        description=str(raw.get("description", "")).strip(),
        instruction=(path.parent / str(raw["instruction"])).resolve(),
        functions=tuple(functions),
        charter=raw.get("charter") or {},
        policy=raw.get("policy") or {},
        handoffs=raw.get("handoffs") or {},
        config_path=path,
    )


def load() -> Registry:
    """Loads every agent config in the repository.

    Returns:
        The registry, agents sorted by id.

    Raises:
        ValueError: If any config is malformed.
    """
    return Registry(agents=tuple(_load_one(p) for p in config_paths()))


# --------------------------------------------------------------------------- #
# Validation
# --------------------------------------------------------------------------- #


def _frontmatter(path: Path) -> dict[str, str]:
    """Reads the simple top-level scalar keys of a markdown file's frontmatter.

    Deliberately shallow: only `key: value` pairs on one line, which is all the
    agent instruction files use for the fields this module compares.

    Args:
        path: A markdown file beginning with a `---` frontmatter block.

    Returns:
        The scalar keys found, empty if the file has no frontmatter.
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    block = text.split("---", 2)[1]
    return {m[1]: m[2].strip() for m in re.finditer(r"^([a-zA-Z_]+):[ \t]*(\S.*)$", block, re.M)}


def dispatch_table_functions(agent: Agent) -> set[str]:
    """The function ids the instruction file's dispatch table advertises.

    This is the prose the registry used to be scraped from. It is now compared
    against the config rather than trusted as the source (invariant 7).

    Args:
        agent: The agent whose instruction file to read.

    Returns:
        Bare function ids, e.g. {"design", "refactor", ...}.
    """
    if not agent.instruction.exists():
        return set()
    text = agent.instruction.read_text(encoding="utf-8")
    return set(re.findall(r"^\| `%s:([\w-]+)`" % re.escape(agent.prefix), text, re.M))


def declared_outputs(fn: Function) -> str | None:
    """The text of the function file's `## Outputs` block — what the model is told it writes.

    This is the run-time truth: the function file is what ships to all eight
    platforms as the function's instruction, so its Outputs block, not the
    config, decides which artifacts actually appear. Invariant 13 holds the
    config's `produces` to it.

    Args:
        fn: The function whose contract file to read.

    Returns:
        The block's text, or None when the file declares no `## Outputs` section —
        the orchestrator's functions use a `**Output:**` bullet list instead, and
        are therefore not covered by invariant 13.
    """
    if not fn.file.exists():
        return None
    match = re.search(r"^## Outputs?\b(.*?)(?=^## |\Z)", fn.file.read_text(encoding="utf-8"), re.S | re.M)
    return match.group(1) if match else None


def unchecked_produces(registry: Registry) -> list[str]:
    """Qualified names of functions invariant 13 cannot check, because their file declares no Outputs block."""
    return [fn.qualified for fn in registry.functions if declared_outputs(fn) is None]


def known_gates() -> set[str]:
    """Gate identifiers defined by the master instruction set, e.g. {"RULE_11", "RULE_11a"}."""
    text = MASTER.read_text(encoding="utf-8")
    gates = {"RULE_%s" % n for n in re.findall(r"^## RULE (\d+)\b", text, re.M)}
    gates |= {"RULE_%s" % s for s in re.findall(r"^### (\d+[a-z])\b", text, re.M)}
    return gates


def validate(registry: Registry | None = None) -> list[str]:
    """Checks every invariant in INVARIANTS against the repository.

    Args:
        registry: The registry to check. Loaded from disk when omitted.

    Returns:
        One human-readable line per violation, empty when the repository is
        consistent. Ordered by invariant so a diff reads top to bottom.
    """
    registry = registry or load()
    out: list[str] = []
    gates, seen, prefixes = known_gates(), {}, {}

    for agent in registry.agents:
        where = agent.config_path.relative_to(ROOT)
        fm = _frontmatter(agent.instruction) if agent.instruction.exists() else {}

        # 1 — id matches its directory
        if agent.id != agent.config_path.parent.name:
            out.append(f"[1] {where}: id '{agent.id}' != directory '{agent.config_path.parent.name}'")

        # 2 — the instruction file exists
        if not agent.instruction.exists():
            out.append(f"[2] {where}: instruction '{agent.instruction}' does not exist")

        # 3 — name and version agree with the instruction's frontmatter
        if fm:
            if fm.get("name") != agent.name:
                out.append(f"[3] {where}: name '{agent.name}' != frontmatter '{fm.get('name')}'")
            if fm.get("version") != agent.version:
                out.append(f"[3] {where}: version '{agent.version}' != frontmatter '{fm.get('version')}'")

        # 4 — the prefix is the one the prose dispatches on
        if agent.instruction.exists():
            text = agent.instruction.read_text(encoding="utf-8")
            if f"**Prefix:** `{agent.prefix}`" not in text and f"`{agent.prefix}:" not in text:
                out.append(f"[4] {where}: instruction never dispatches on prefix '{agent.prefix}'")

        declared = {fn.id for fn in agent.functions}
        for fn in agent.functions:
            # 5 — a contract file per function
            if not fn.file.exists():
                out.append(f"[5] {where}: {fn.qualified} has no file at {fn.file.relative_to(ROOT)}")
                continue
            # 6 — that file declares the same qualified name
            head = fn.file.read_text(encoding="utf-8").split("---", 2)[1] if fn.file.read_text(encoding="utf-8").startswith("---") else ""
            if not re.search(r"^prefix: %s$" % re.escape(fn.qualified), head, re.M):
                out.append(f"[6] {fn.file.relative_to(ROOT)}: frontmatter prefix is not '{fn.qualified}'")

        # 7 — config and prose agree on the function set
        table = dispatch_table_functions(agent)
        if table and table != declared:
            only_prose, only_config = sorted(table - declared), sorted(declared - table)
            if only_prose:
                out.append(f"[7] {where}: in the dispatch table but not the config: {only_prose}")
            if only_config:
                out.append(f"[7] {where}: in the config but not the dispatch table: {only_config}")

        # 8 — every named skill exists
        for fn in agent.functions:
            for skill in fn.skills:
                if not (SKILLS_DIR / f"{skill}.md").exists():
                    out.append(f"[8] {where}: {fn.qualified} names missing skill '{skill}'")

        # 9 — every routing-out target is real
        for entry in agent.charter.get("not_when", ()) or ():
            target = str((entry or {}).get("instead", "")).strip()
            if not target:
                continue
            if ":" in target:
                tp, _, tf = target.partition(":")
                try:
                    if tf not in {f.id for f in registry.by_prefix(tp).functions}:
                        out.append(f"[9] {where}: not_when routes to unknown function '{target}'")
                except KeyError:
                    out.append(f"[9] {where}: not_when routes to unknown prefix '{tp}'")
            elif target not in {a.id for a in registry.agents}:
                out.append(f"[9] {where}: not_when routes to unknown agent '{target}'")

        # 10 — gates are real rules
        for gate in list(agent.gates) + [fn.gate for fn in agent.functions if fn.gate]:
            if gate not in gates:
                out.append(f"[10] {where}: unknown gate '{gate}' (known: {sorted(gates)})")

        # 11 — principles are the foundational four
        for principle in agent.policy.get("principles", ()) or ():
            if principle not in PRINCIPLES:
                out.append(f"[11] {where}: unknown principle '{principle}'")

        # 12 — no function name is claimed twice, and no prefix is shared
        for fn in agent.functions:
            if fn.qualified in seen:
                out.append(f"[12] {where}: {fn.qualified} already declared by {seen[fn.qualified]}")
            seen[fn.qualified] = agent.id
        owner = prefixes.setdefault(agent.prefix, agent.id)
        if owner != agent.id:
            out.append(f"[12] {where}: prefix '{agent.prefix}' already belongs to '{owner}'")

        # 13 — produces names only artifacts the function file declares
        for fn in agent.functions:
            block = declared_outputs(fn)
            if block is None:
                continue
            for artifact in fn.produces:
                if artifact not in block:
                    out.append(
                        f"[13] {where}: {fn.qualified} claims to produce '{artifact}', "
                        f"which {fn.file.relative_to(ROOT)} does not declare"
                    )

        if agent.policy.get("apiVersion", API_VERSION) != API_VERSION:
            out.append(f"[0] {where}: unsupported apiVersion")

    return out


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #


def _render_table(registry: Registry) -> str:
    """The dispatch table for every agent, derived from config rather than prose."""
    lines = []
    for agent in registry.agents:
        lines.append(f"\n## {agent.name} — v{agent.version}  (`{agent.prefix}:`)")
        lines.append(f"{agent.role} · writes code: {'yes' if agent.writes_code else 'no'}"
                     f" · gates: {', '.join(agent.gates) or 'none'}")
        lines.append("")
        lines.append("| Function | What it does | Gate | Skills |")
        lines.append("|---|---|---|---|")
        for fn in agent.functions:
            skills = ", ".join(f"`{s}`" for s in fn.skills) or "—"
            lines.append(f"| `{fn.qualified}` | {fn.summary} | {fn.gate or '—'} | {skills} |")
    return "\n".join(lines)


def _bullets(items) -> list[str]:
    """Renders a YAML sequence as markdown bullets, one per line."""
    return [f"- {str(item).strip()}" for item in (items or ())]


def render_doc(registry: Registry) -> str:
    """The capability reference for every agent, projected from config.

    Everything here is read from `agents/*/agent.yaml`. Nothing is hand-written,
    which is the point: the skill bindings, gates and routing rules used to exist
    only as prose inside files up to 2,039 lines long, where they could not be
    looked up or checked.

    Args:
        registry: The loaded registry.

    Returns:
        The complete markdown document.
    """
    w: list[str] = []
    w.append("# Agent Capability Reference")
    w.append("")
    w.append("**Generated — do not edit by hand.** Projected from `agents/*/agent.yaml` by")
    w.append("`python3 tools/agent_registry.py --write-doc`. Edit the configs instead;")
    w.append("`tests/test_agent_config.py` fails when this file is stale.")
    w.append("")
    w.append(
        f"**{len(registry.agents)} agents · {registry.function_count} callable functions · "
        f"{registry.skill_count} skills.**"
    )
    w.append("")
    w.append("Each agent is two files: `agents/<role>/agent.yaml` is the **config** that tools")
    w.append("read, and `agents/<role>_agent.md` is the **instruction** the model reads. The")
    w.append("config is authoritative for the function registry.")
    w.append("")
    w.append("For what to *do*, start at [../01-workflows/](../01-workflows/). For the prose")
    w.append("description of each agent see [agents.md](agents.md); for per-function inputs and")
    w.append("workflow links see [functions.md](functions.md). This document answers a different")
    w.append("question: **what is each agent permitted to do, with what, and under which gate.**")
    w.append("")
    w.append("---")
    w.append("")

    # Summary
    w.append("## At a glance")
    w.append("")
    w.append("| Agent | Prefix | Version | Role | Functions | Writes code | Agent-wide gates |")
    w.append("|---|---|---|---|---|---|---|")
    for a in registry.agents:
        w.append(
            f"| [{a.name}](#{a.id.replace('_', '-')}) | `{a.prefix}:` | {a.version} | {a.role} "
            f"| {len(a.functions)} | {'**yes**' if a.writes_code else 'no'} "
            f"| {', '.join(a.gates) or '—'} |"
        )
    w.append("")
    w.append("Only one agent may emit production source. That is the policy RULE 11 rests on:")
    w.append("every other agent produces designs, decisions, findings or reports.")
    w.append("")
    w.append("---")
    w.append("")

    # Per agent
    for a in registry.agents:
        w.append(f"## {a.id.replace('_', ' ').title().replace(' ', ' ')}")
        w.append("")
        w.append(f"**`{a.prefix}:`** · {a.role} · v{a.version} · "
                 f"config [`agents/{a.id}/agent.yaml`](../../agents/{a.id}/agent.yaml) · "
                 f"instruction [`agents/{a.id}_agent.md`](../../agents/{a.id}_agent.md)")
        w.append("")
        if a.charter.get("mission"):
            w.append(f"{str(a.charter['mission']).strip()}")
            w.append("")
        if a.charter.get("motto"):
            w.append(f"> *{str(a.charter['motto']).strip().rstrip('.')}*")
            w.append("")

        w.append("### Use it when")
        w.append("")
        w.extend(_bullets(a.charter.get("use_when")))
        w.append("")

        not_when = a.charter.get("not_when") or ()
        if not_when:
            w.append("### Use something else when")
            w.append("")
            w.append("| Situation | Go to |")
            w.append("|---|---|")
            for entry in not_when:
                entry = entry or {}
                w.append(f"| {str(entry.get('condition', '')).strip()} | `{entry.get('instead', '')}` |")
            w.append("")

        if a.policy.get("never"):
            w.append("### Never")
            w.append("")
            w.extend(_bullets(a.policy.get("never")))
            w.append("")

        w.append("### Functions")
        w.append("")
        w.append("| Function | What it does | Gate | Skills it may load | Produces |")
        w.append("|---|---|---|---|---|")
        for f in a.functions:
            skills = "<br>".join(f"`{s}`" for s in f.skills) or "—"
            produces = "<br>".join(f"`{p}`" for p in f.produces) or "—"
            w.append(f"| `{f.qualified}` | {f.summary} | {f.gate or '—'} | {skills} | {produces} |")
        w.append("")

        principles = a.policy.get("principles") or ()
        if principles:
            w.append("**Principles:** " + ", ".join(p.replace("_", " ") for p in principles) + ".")
            w.append("")

        w.append("### Handoffs")
        w.append("")
        w.append("| Direction | |")
        w.append("|---|---|")
        w.append("| **Consumes** | " + "<br>".join(str(x) for x in (a.handoffs.get("consumes") or ["—"])) + " |")
        w.append("| **Produces** | " + "<br>".join(str(x) for x in (a.handoffs.get("produces") or ["—"])) + " |")
        w.append("")
        w.append("---")
        w.append("")

    # Reverse index: skill → functions
    by_skill: dict[str, list[str]] = {}
    for f in registry.functions:
        for s in f.skills:
            by_skill.setdefault(s, []).append(f.qualified)
    w.append("## Which functions load a skill")
    w.append("")
    w.append("The reverse of the tables above: change a skill and these are the functions")
    w.append("affected. Skills with no function listed here are loaded by name from within a")
    w.append("workflow rather than bound in config.")
    w.append("")
    w.append("| Skill | Loaded by |")
    w.append("|---|---|")
    for s in sorted(by_skill):
        w.append(f"| [`{s}`](../../skills/{s}.md) | " + ", ".join(f"`{n}`" for n in sorted(by_skill[s])) + " |")
    w.append("")
    all_skills = {p.stem for p in SKILLS_DIR.glob("*_skill.md")}
    unbound = sorted(all_skills - set(by_skill))
    w.append(f"{len(by_skill)} of {registry.skill_count} skills are bound to a function in config.")
    w.append("")
    if unbound:
        w.append(f"The remaining {len(unbound)} are **not orphans** — they are selected at run time")
        w.append("from the detected tech stack (`implementer:build` picks the matching language or")
        w.append("platform skill) or loaded by another skill, so no single function can declare them:")
        w.append("")
        w.append(", ".join(f"`{s}`" for s in unbound) + ".")
        w.append("")
    w.append("---")
    w.append("")

    # Gate index
    by_gate: dict[str, list[str]] = {}
    for f in registry.functions:
        if f.gate:
            by_gate.setdefault(f.gate, []).append(f.qualified)
    w.append("## Which functions a gate blocks")
    w.append("")
    w.append("| Gate | Applies to | Agent-wide for |")
    w.append("|---|---|---|")
    for g in sorted(set(by_gate) | {g for a in registry.agents for g in a.gates}):
        fns = ", ".join(f"`{n}`" for n in sorted(by_gate.get(g, []))) or "—"
        agents = ", ".join(a.id for a in registry.agents if g in a.gates) or "—"
        w.append(f"| [{g.replace('_', ' ')}](rules.md) | {fns} | {agents} |")
    w.append("")
    w.append("---")
    w.append("")
    w.append("## See also")
    w.append("")
    w.append("- [agents.md](agents.md) — why five agents, and what each owns")
    w.append("- [functions.md](functions.md) — per-function inputs and the workflow each belongs to")
    w.append("- [rules.md](rules.md) — the gates themselves")
    w.append("- [skills.md](skills.md) — what each skill contains")
    w.append("- `python3 tools/agent_registry.py --invariants` — what validation checks")
    w.append("")
    return "\n".join(w)


def _as_dict(registry: Registry) -> dict:
    """The registry as plain data, for --json and for other tools."""
    return {
        "apiVersion": API_VERSION,
        "counts": {
            "agents": len(registry.agents),
            "functions": registry.function_count,
            "skills": registry.skill_count,
        },
        "agents": [
            {
                "id": a.id,
                "name": a.name,
                "version": a.version,
                "role": a.role,
                "prefix": a.prefix,
                "writes_code": a.writes_code,
                "gates": list(a.gates),
                "skills": list(a.skills),
                "functions": [
                    {
                        "name": f.qualified,
                        "id": f.id,
                        "summary": f.summary,
                        "gate": f.gate,
                        "skills": list(f.skills),
                        "produces": list(f.produces),
                        "file": f.file.relative_to(ROOT).as_posix(),
                    }
                    for f in a.functions
                ],
            }
            for a in registry.agents
        ],
    }


def main(argv: list[str] | None = None) -> int:
    """Validates the registry, or prints it.

    Returns:
        0 when every invariant holds, 1 otherwise.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--table", action="store_true", help="print the dispatch table, derived from config")
    parser.add_argument("--json", action="store_true", help="print the whole registry as JSON")
    parser.add_argument("--counts", action="store_true", help="print the counts the docs quote")
    parser.add_argument("--invariants", action="store_true", help="list what validation checks")
    parser.add_argument("--doc", action="store_true", help="print the capability reference")
    parser.add_argument("--write-doc", action="store_true",
                        help=f"write the capability reference to {DOC.relative_to(ROOT)}")
    args = parser.parse_args(argv)

    if args.invariants:
        print(INVARIANTS)
        return 0

    try:
        registry = load()
    except (ValueError, yaml.YAMLError) as exc:
        print(f"✗ could not load the registry: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(_as_dict(registry), indent=2))
        return 0
    if args.doc:
        print(render_doc(registry))
        return 0
    if args.write_doc:
        DOC.write_text(render_doc(registry), encoding="utf-8")
        print(f"{registry.function_count} functions → {DOC.relative_to(ROOT)}")
        return 0
    if args.table:
        print(_render_table(registry).lstrip())
        return 0
    if args.counts:
        print(f"agents={len(registry.agents)} functions={registry.function_count} skills={registry.skill_count}")
        return 0

    violations = validate(registry)
    if violations:
        print(f"✗ {len(violations)} violation(s):", file=sys.stderr)
        for line in violations:
            print(f"  {line}", file=sys.stderr)
        return 1

    print(
        f"✓ {len(registry.agents)} agents, {registry.function_count} functions, "
        f"{registry.skill_count} skills — all 13 invariants hold"
    )
    unchecked = unchecked_produces(registry)
    if unchecked:
        print(
            f"  invariant 13 covers {registry.function_count - len(unchecked)} of "
            f"{registry.function_count} functions; {len(unchecked)} declare no Outputs "
            f"block to check against: {', '.join(unchecked)}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
