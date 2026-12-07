"""Every agent has a config, and the config is the truth about it.

The registry used to be a regex over a dispatch table inside a 1,200-line prose
file, so reformatting the table changed what the system claimed to be able to do.
`agents/<id>/agent.yaml` now declares it, and these tests prove the declaration
against the filesystem, the prose and the skills directory.

Two halves:
  * the repository satisfies all thirteen invariants (test_*_holds / the registry tests)
  * each invariant actually fires when violated (TestInvariantsBite)

The second half matters most. A validator that only ever passes is decoration.

Design: docs/superpowers/specs/2026-12-06-agent-config-architecture-design.md
"""
import dataclasses
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import agent_registry as reg  # noqa: E402

EXPECTED_AGENTS = {"architect", "business_analyst", "implementer", "orchestrator", "quality"}
EXPECTED_PREFIXES = {"architect", "ba", "implementer", "orchestrator", "quality"}


@pytest.fixture(scope="module")
def registry():
    return reg.load()


# --------------------------------------------------------------------------- #
# The repository is consistent
# --------------------------------------------------------------------------- #


def test_every_agent_has_a_config():
    found = {p.parent.name for p in reg.config_paths()}
    assert found == EXPECTED_AGENTS


def test_every_agent_markdown_has_a_config_beside_it():
    # An agent added as prose only would be invisible to every tool that reads the registry.
    prose = {p.stem.removesuffix("_agent") for p in (ROOT / "agents").glob("*_agent.md")}
    assert prose == {p.parent.name for p in reg.config_paths()}


def test_all_thirteen_invariants_hold(registry):
    violations = reg.validate(registry)
    assert violations == [], "\n".join(violations)


def test_the_registry_reproduces_the_documented_counts(registry):
    # These are the numbers tests/nemesis/test_nemesis_registration.py pins across 14 documents.
    # Derived here from config alone, so the two arrive at them independently.
    assert len(registry.agents) == 5
    assert registry.function_count == 43
    assert registry.skill_count == 44


def test_prefixes_are_the_five_real_ones(registry):
    assert {a.prefix for a in registry.agents} == EXPECTED_PREFIXES


def test_only_the_implementer_writes_code(registry):
    # The policy that gates RULE 11 enforcement. If this changes, it changes deliberately.
    assert {a.id for a in registry.agents if a.writes_code} == {"implementer"}


def test_every_function_name_is_unique(registry):
    names = [f.qualified for f in registry.functions]
    assert len(names) == len(set(names))


def test_every_function_declares_a_summary(registry):
    assert [f.qualified for f in registry.functions if not f.summary] == []


def test_every_agent_declares_a_charter_and_a_policy(registry):
    for agent in registry.agents:
        assert agent.charter.get("mission"), agent.id
        assert agent.charter.get("use_when"), agent.id
        assert agent.charter.get("not_when"), agent.id
        assert agent.policy.get("never"), agent.id
        assert agent.policy.get("principles"), agent.id


def test_every_agent_declares_its_handoffs(registry):
    for agent in registry.agents:
        assert agent.handoffs.get("consumes"), agent.id
        assert agent.handoffs.get("produces"), agent.id


def test_the_gates_named_are_defined_in_the_master_instruction_set(registry):
    known = reg.known_gates()
    assert "RULE_11" in known and "RULE_11a" in known
    used = {g for a in registry.agents for g in a.gates} | {f.gate for f in registry.functions if f.gate}
    assert used <= known


def test_the_spec_gate_applies_to_everyone_who_builds(registry):
    for agent in registry.agents:
        if agent.writes_code:
            assert "RULE_11" in agent.gates, f"{agent.id} writes code without the spec gate"


def test_only_the_architect_mints_an_adr(registry):
    minters = [f.qualified for f in registry.functions
               if any(p.startswith("docs/adr/") for p in f.produces)]
    assert minters == ["architect:adr"]


def test_the_config_and_the_prose_agree_on_every_function(registry):
    # Invariant 7, stated per agent so a failure names the agent.
    for agent in registry.agents:
        assert reg.dispatch_table_functions(agent) == {f.id for f in agent.functions}, agent.id


def test_every_function_declares_what_it_produces(registry):
    assert [f.qualified for f in registry.functions if not f.produces] == []


def test_every_declared_artifact_is_one_the_function_file_promises(registry):
    # Invariant 13, stated per function so a failure names the function.
    #
    # Until 2026-12-07 the configs paraphrased these filenames rather than copying
    # them, and 34 of 43 disagreed with the function file the model actually follows:
    # quality:review claimed a `review-report.html` that no run writes (it writes
    # REVIEW.md, SCORE.json and comments/), and architect:spec named
    # `docs/current-tech-spec.md` for the file the rest of the repository calls
    # `docs/current-technical-specification.md`. agent-capabilities.md is generated
    # from these entries, so every one of them was published as fact.
    for fn in registry.functions:
        outputs = reg.declared_outputs(fn)
        if outputs is None:
            continue
        for artifact in fn.produces:
            assert artifact in outputs, f"{fn.qualified}: '{artifact}' is not in {fn.file.name}"


def test_the_functions_invariant_13_cannot_check_are_the_known_eight(registry):
    # These function files declare outputs as a `**Output:**` bullet list instead of
    # an `## Outputs` block, so their produces entries are unverified. Pinned so the
    # exemption cannot quietly grow; shrink it by giving those files an Outputs block.
    assert reg.unchecked_produces(registry) == [
        "orchestrator:plan", "orchestrator:context", "orchestrator:build", "orchestrator:pr",
        "orchestrator:review", "orchestrator:tradeoff", "orchestrator:risk", "orchestrator:nemesis",
    ]


def test_the_reference_doc_states_each_agents_real_function_count(registry):
    # This row drifted once already: docs/02-reference/agents.md said the orchestrator
    # had 9 functions after orchestrator:nemesis made it 10, so the rows summed to 42
    # while the rest of the repository asserted 43.
    doc = (ROOT / "docs" / "02-reference" / "agents.md").read_text(encoding="utf-8")
    labels = {
        "orchestrator": "Orchestrator",
        "architect": "Architect",
        "implementer": "Implementer",
        "quality": "Quality",
        "business_analyst": "Business Analyst",
    }
    for agent in registry.agents:
        row = next(
            line for line in doc.splitlines()
            if line.startswith("|") and f"| {labels[agent.id]} |" in line
        )
        assert f"| {len(agent.functions)} |" in row, f"{agent.id}: {row}"
    assert f"{registry.function_count} in total" in doc


def test_the_cli_validates_clean():
    assert reg.main([]) == 0


@pytest.mark.parametrize("flag", ["--table", "--json", "--counts", "--invariants", "--doc"])
def test_every_cli_mode_runs(flag):
    assert reg.main([flag]) == 0


# --------------------------------------------------------------------------- #
# The generated capability reference
# --------------------------------------------------------------------------- #


def test_the_capability_doc_is_committed():
    assert reg.DOC.exists(), f"{reg.DOC.relative_to(ROOT)} is missing — run --write-doc"


def test_the_capability_doc_is_fresh(registry):
    # A generated document that drifts is worse than no document: it is quoted as
    # though it were checked. Regenerate with: python3 tools/agent_registry.py --write-doc
    assert reg.DOC.read_text(encoding="utf-8") == reg.render_doc(registry), (
        "docs/02-reference/agent-capabilities.md is stale — "
        "run: python3 tools/agent_registry.py --write-doc"
    )


def test_the_capability_doc_documents_every_agent_and_function(registry):
    doc = reg.DOC.read_text(encoding="utf-8")
    for agent in registry.agents:
        assert agent.name in doc, agent.id
        assert f"agents/{agent.id}/agent.yaml" in doc, agent.id
    for fn in registry.functions:
        assert f"`{fn.qualified}`" in doc, fn.qualified


def test_the_capability_doc_states_what_each_function_may_load(registry):
    # The binding that existed nowhere before: skill allow-list and gate, per function.
    doc = reg.DOC.read_text(encoding="utf-8")
    for fn in registry.functions:
        for skill in fn.skills:
            assert f"`{skill}`" in doc, f"{fn.qualified} -> {skill}"
    for agent in registry.agents:
        for rule in agent.gates:
            assert rule.replace("_", " ") in doc or rule in doc, rule


def test_the_capability_doc_accounts_for_every_skill(registry):
    # Every skill is either bound to a function or named as run-time selected.
    doc = reg.DOC.read_text(encoding="utf-8")
    for path in sorted((ROOT / "skills").glob("*_skill.md")):
        assert f"`{path.stem}`" in doc, path.stem


def test_the_capability_doc_warns_against_hand_editing():
    assert "do not edit by hand" in reg.DOC.read_text(encoding="utf-8").lower()


def test_the_capability_doc_is_registered_as_generated():
    # CLAUDE.md and artifacts.md both list what must not be hand-edited.
    artifacts = (ROOT / "docs" / "02-reference" / "artifacts.md").read_text(encoding="utf-8")
    assert "agent-capabilities.md" in artifacts


def test_the_capability_doc_is_linked_from_the_reference_index():
    index = (ROOT / "docs" / "02-reference" / "README.md").read_text(encoding="utf-8")
    assert "agent-capabilities.md" in index


def test_every_relative_link_in_the_capability_doc_resolves():
    import re as _re

    doc = reg.DOC.read_text(encoding="utf-8")
    base = reg.DOC.parent
    missing = []
    for target in _re.findall(r"\]\(([^)\s#]+)", doc):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if not (base / target).exists():
            missing.append(target)
    assert missing == []


# --------------------------------------------------------------------------- #
# The invariants bite
# --------------------------------------------------------------------------- #


class TestInvariantsBite:
    """Each invariant fires on a registry mutated to violate exactly that one."""

    @staticmethod
    def _one(registry, agent_id, **changes):
        """Returns the registry with one agent's fields replaced."""
        agents = tuple(
            dataclasses.replace(a, **changes) if a.id == agent_id else a for a in registry.agents
        )
        return dataclasses.replace(registry, agents=agents)

    @staticmethod
    def _codes(violations):
        return {v.split("]")[0].lstrip("[") for v in violations}

    def test_2_a_missing_instruction_file_is_caught(self, registry):
        broken = self._one(registry, "quality", instruction=ROOT / "agents" / "nope_agent.md")
        assert "2" in self._codes(reg.validate(broken))

    def test_3_a_version_that_disagrees_with_the_prose_is_caught(self, registry):
        # This is the drift that went unnoticed: agents/README.md said v3.2, frontmatter said 3.0.
        broken = self._one(registry, "architect", version="9.9")
        assert "3" in self._codes(reg.validate(broken))

    def test_3_a_name_that_disagrees_with_the_prose_is_caught(self, registry):
        broken = self._one(registry, "architect", name="AP: Something Else")
        assert "3" in self._codes(reg.validate(broken))

    def test_4_a_prefix_the_instruction_never_dispatches_on_is_caught(self, registry):
        broken = self._one(registry, "quality", prefix="zzz")
        assert "4" in self._codes(reg.validate(broken))

    def test_5_a_function_with_no_contract_file_is_caught(self, registry):
        agent = registry.by_prefix("architect")
        ghost = dataclasses.replace(agent.functions[0], id="ghost")
        broken = self._one(registry, "architect", functions=agent.functions + (ghost,))
        assert "5" in self._codes(reg.validate(broken))

    def test_7_a_function_the_prose_does_not_advertise_is_caught(self, registry):
        # Invariant 7 compares sets, so order must not matter — but dropping a
        # function the dispatch table still advertises must fail.
        agent = registry.by_prefix("quality")
        reordered = agent.functions[1:] + agent.functions[:1]
        clean = self._one(registry, "quality", functions=reordered)
        assert reg.validate(clean) == []  # same set, reordered — still fine

        dropped = self._one(registry, "quality", functions=reordered[:-1])
        assert "7" in self._codes(reg.validate(dropped))

    def test_8_a_skill_that_does_not_exist_is_caught(self, registry):
        agent = registry.by_prefix("architect")
        fn = dataclasses.replace(agent.functions[0], skills=("no_such_skill",))
        broken = self._one(registry, "architect", functions=(fn,) + agent.functions[1:])
        assert "8" in self._codes(reg.validate(broken))

    def test_9_a_handoff_to_a_function_that_does_not_exist_is_caught(self, registry):
        agent = registry.by_prefix("architect")
        charter = dict(agent.charter) | {"not_when": [{"condition": "x", "instead": "quality:nope"}]}
        broken = self._one(registry, "architect", charter=charter)
        assert "9" in self._codes(reg.validate(broken))

    def test_9_a_handoff_to_an_unknown_prefix_is_caught(self, registry):
        agent = registry.by_prefix("architect")
        charter = dict(agent.charter) | {"not_when": [{"condition": "x", "instead": "ghost:fn"}]}
        broken = self._one(registry, "architect", charter=charter)
        assert "9" in self._codes(reg.validate(broken))

    def test_10_an_invented_gate_is_caught(self, registry):
        agent = registry.by_prefix("quality")
        policy = dict(agent.policy) | {"gates": ["RULE_99"]}
        broken = self._one(registry, "quality", policy=policy)
        assert "10" in self._codes(reg.validate(broken))

    def test_11_an_invented_principle_is_caught(self, registry):
        agent = registry.by_prefix("quality")
        policy = dict(agent.policy) | {"principles": ["move_fast_break_things"]}
        broken = self._one(registry, "quality", policy=policy)
        assert "11" in self._codes(reg.validate(broken))

    def test_12_the_same_function_declared_twice_is_caught(self, registry):
        # The realistic failure: copy-paste inside one config. Both the file and the
        # dispatch row exist, so invariants 5 and 7 are satisfied and only 12 can see it.
        agent = registry.by_prefix("architect")
        broken = self._one(registry, "architect", functions=agent.functions + (agent.functions[0],))
        assert self._codes(reg.validate(broken)) == {"12"}

    def test_12_two_agents_sharing_a_prefix_is_caught(self, registry):
        # Would make dispatch ambiguous: `quality:review` could mean either agent.
        broken = self._one(registry, "quality", prefix="architect")
        assert "12" in self._codes(reg.validate(broken))

    def test_13_an_artifact_the_function_file_never_mentions_is_caught(self, registry):
        # The real drift: a config that paraphrases the filename instead of copying
        # it, so the generated capability doc publishes a path no run ever writes.
        agent = registry.by_prefix("quality")
        fn = dataclasses.replace(agent.functions[0], produces=("review-report.html",))
        broken = self._one(registry, "quality", functions=(fn,) + agent.functions[1:])
        assert self._codes(reg.validate(broken)) == {"13"}

    def test_13_a_function_whose_file_declares_no_outputs_is_skipped_not_failed(self, registry):
        # orchestrator:plan's file has no `## Outputs` block, so there is nothing to
        # check against. The invariant must skip it rather than invent a failure —
        # which is also why test_the_functions_invariant_13_cannot_check_* pins the list.
        agent = registry.by_prefix("orchestrator")
        plan = next(f for f in agent.functions if f.id == "plan")
        fn = dataclasses.replace(plan, produces=("totally-invented.md",))
        lenient = self._one(
            registry, "orchestrator",
            functions=(fn,) + tuple(f for f in agent.functions if f.id != "plan"),
        )
        assert "13" not in self._codes(reg.validate(lenient))


# --------------------------------------------------------------------------- #
# Loading rejects malformed config
# --------------------------------------------------------------------------- #


class TestLoaderRejectsBadConfig:
    def test_a_config_that_is_not_a_mapping_is_rejected(self, tmp_path):
        path = tmp_path / "agent.yaml"
        path.write_text("- just\n- a list\n", encoding="utf-8")
        with pytest.raises(ValueError, match="mapping"):
            reg._load_one(path)

    @pytest.mark.parametrize("missing", ["id", "name", "version", "prefix", "instruction", "functions"])
    def test_a_config_missing_a_required_key_is_rejected(self, tmp_path, missing):
        body = {
            "apiVersion": reg.API_VERSION,
            "kind": "Agent",
            "id": "x",
            "name": "X",
            "version": "1.0",
            "role": "R",
            "prefix": "x",
            "instruction": "../x_agent.md",
            "functions": [{"id": "a", "summary": "s"}],
        }
        del body[missing]
        path = tmp_path / "agent.yaml"
        path.write_text(
            "\n".join(f"{k}: {v!r}" if not isinstance(v, list) else f"{k}: []" for k, v in body.items()),
            encoding="utf-8",
        )
        with pytest.raises(ValueError, match=missing):
            reg._load_one(path)

    def test_a_function_without_an_id_is_rejected(self, tmp_path):
        path = tmp_path / "agent.yaml"
        path.write_text(
            "apiVersion: awesome-prompts/v1\nkind: Agent\nid: x\nname: X\nversion: '1.0'\n"
            "role: R\nprefix: x\ninstruction: ../x_agent.md\nfunctions:\n  - summary: no id\n",
            encoding="utf-8",
        )
        with pytest.raises(ValueError, match="needs an 'id'"):
            reg._load_one(path)
