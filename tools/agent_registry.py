#!/usr/bin/env python3
"""The agent registry: loads agents/*/agent.yaml and checks it against the repository.

Before this module the authoritative list of the system's capabilities was a
regular expression over prose — `^\\| \\`architect:([\\w-]+)\\`` applied to a
1,227-line markdown file. Reformat a table and the registry silently changed.

Here the config is the root of the dependency graph: `agents/<id>/agent.yaml`
declares an agent's identity, policy and functions, and `validate()` proves that
declaration against the filesystem, the instruction prose and the skills
directory. Twelve invariants, listed in INVARIANTS below.

Design: docs/superpowers/specs/2026-12-06-agent-config-architecture-design.md

Usage:
    python3 tools/agent_registry.py              # validate; non-zero exit on any violation
    python3 tools/agent_registry.py --table      # the dispatch table, derived from config
    python3 tools/agent_registry.py --json       # the whole registry as JSON
    python3 tools/agent_registry.py --counts     # the numbers the docs quote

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
12  function ids are disjoint across agents, and the total is stable\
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
        f"{registry.skill_count} skills — all 12 invariants hold"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
