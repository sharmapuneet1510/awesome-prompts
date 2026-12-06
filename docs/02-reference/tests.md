# Test catalogue

Every test in the suite: what it verifies, the data it runs on, and whether it
passed here. One row per test function; parametrized cases are grouped and their
ids listed under **Data set**.

> **Generated file — do not edit by hand.** Regenerate with
> `python3 tools/test_catalog.py`. **Status** describes the run below, on one
> machine; re-run it to refresh. Everything else is read from the test sources.

Run on 2026-12-06 · `python3 -m pytest` · **11 failed, 1209 passed in 17.70s**

## Totals

| Outcome | Tests |
|---|---|
| pass | 1209 |
| FAIL | 11 |
| **Total** | **1220** |

Across 65 test files. Check it with `python3 -m pytest -q`.

## Environment of this run

Some tests shell out to the Claude Code CLI, so their status depends on which
version is installed here, not on the repository.

| Tool | Version / capability |
|---|---|
| Python | 3.11.6 |
| pytest | 7.4.4 |
| Node | v26.12.1 |
| Claude Code CLI | 2.1.91 (Claude Code) |
| `claude plugin validate --strict` | **not supported by this CLI** |
| `claude plugin eval` | **not available in this CLI** |

## Failing here

11 of 1220 tests failed on this machine. Each reason is the
assertion's own message, as pytest reported it.

| Test | Reason reported |
|---|---|
| `tests/test_eval_cases.py::test_the_suite_loads_without_spending[architect]` | AssertionError: error: unknown command 'eval' |
| `tests/test_eval_cases.py::test_the_suite_loads_without_spending[implementer]` | AssertionError: error: unknown command 'eval' |
| `tests/test_eval_cases.py::test_the_suite_loads_without_spending[spec-gate]` | AssertionError: error: unknown command 'eval' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[.claude-plugin/marketplace.json]` | AssertionError: error: unknown option '--strict' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[plugins/architect]` | AssertionError: error: unknown option '--strict' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[plugins/ba]` | AssertionError: error: unknown option '--strict' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[plugins/implementer]` | AssertionError: error: unknown option '--strict' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[plugins/orchestrator]` | AssertionError: error: unknown option '--strict' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[plugins/quality]` | AssertionError: error: unknown option '--strict' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[plugins/engineering-skills]` | AssertionError: error: unknown option '--strict' |
| `tests/test_plugins_repo.py::test_claude_plugin_validate_strict[plugins/spec-gate]` | AssertionError: error: unknown option '--strict' |

**11 of these are tooling failures, not repository defects.** The
reason given is the CLI rejecting the flag or subcommand the test invokes, so the
installed CLI is older than the test expects — compare it against the capability
rows above. Install a current CLI and re-run to clear them.

Each is guarded by a marker that checks only whether the CLI is **present**, not
whether it supports what the test calls. So a machine with no CLI skips these
tests, while a machine with an outdated CLI fails them:

- `tests/test_eval_cases.py` — `pytest.mark.skipif(shutil.which('claude') is None, reason='Claude Code CLI not installed')`
- `tests/test_plugins_repo.py` — `pytest.mark.skipif(shutil.which('claude') is None, reason='Claude Code CLI not installed')`

## Tests by file

### `tests/nemesis/test_nemesis_examples.py`

11 test functions · 20 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_header_has_every_key_and_a_valid_id` | The header has every key and a valid id | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_the_body_sections_are_present_and_in_order` | The body sections are present and in order | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_the_header_counts_match_the_lists` | The header counts match the lists | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_every_finding_uses_the_pinned_enumerations` | Every finding uses the pinned enumerations | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_every_hypothesis_is_ranked_typed_and_testable` | Every hypothesis is ranked typed and testable | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_the_verdict_is_consistent_with_the_rules` | The verdict is consistent with the rules | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_the_stated_number_of_challenge_paths_matches_the_numbered_list` | The stated number of challenge paths matches the numbered list | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_a_derived_counterexample_is_never_confirmed` | A derived counterexample is never confirmed | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |
| `test_defeated_and_challenged_reports_carry_hypotheses_of_both_layers_when_they_can` | Defeated and challenged reports carry hypotheses of both layers when they can | — | pass |
| `test_the_survived_example_lists_the_challenge_paths_and_invents_nothing` | The survived example lists the challenge paths and invents nothing | — | pass |
| `test_the_target_type_is_pinned_and_the_change_names_the_work_item` | The target type is pinned and the change names the work item | `nemesis-defeated`, `nemesis-survived` · fixtures: `report` | pass (2) |

### `tests/nemesis/test_nemesis_function.py`

26 test functions · 26 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_front_matter_and_entry_points` | Front matter and entry points | — | pass |
| `test_it_is_declared_in_the_orchestrator_dispatch_table` | It is declared in the orchestrator dispatch table | — | pass |
| `test_the_ten_steps_run_in_order` | The ten steps run in order | — | pass |
| `test_resolution_yields_exactly_five_things` | Resolution yields exactly five things | — | pass |
| `test_the_persona_table_names_only_real_agents_functions_and_skills` | The persona table names only real agents functions and skills | — | pass |
| `test_the_persona_table_covers_every_supported_target` | The persona table covers every supported target | — | pass |
| `test_isolation_uses_a_fresh_sub_agent_with_a_recorded_fallback` | Isolation uses a fresh sub agent with a recorded fallback | — | pass |
| `test_it_is_read_only_and_writes_one_file` | It is read only and writes one file | — | pass |
| `test_the_mcp_roles_fall_back_to_git_and_files` | The mcp roles fall back to git and files | — | pass |
| `test_routing_covers_every_verdict` | Routing covers every verdict | — | pass |
| `test_the_two_roles_are_split_and_every_step_has_an_owner` | The two roles are split and every step has an owner | — | pass |
| `test_the_caller_allocates_the_report_before_spawning_and_hands_the_challenger_everything_it_needs` | The caller allocates the report before spawning and hands the challenger everything it needs | — | pass |
| `test_depth_is_computed_and_a_rerun_is_a_new_challenge` | Depth is computed and a rerun is a new challenge | — | pass |
| `test_a_challenger_never_evaluates_a_gate_and_the_fix_loop_is_guarded` | A challenger never evaluates a gate and the fix loop is guarded | — | pass |
| `test_without_a_config_workflow_and_agent_runs_are_explicit_invocations` | Without a config workflow and agent runs are explicit invocations | — | pass |
| `test_a_refusal_writes_nothing` | A refusal writes nothing | — | pass |
| `test_disabled_config_refuses_every_trigger_including_manual` | Disabled config refuses every trigger including manual | — | pass |
| `test_the_function_names_every_status_string` | The function names every status string | — | pass |
| `test_recursion_is_bounded_and_refused_beyond_the_limit` | Recursion is bounded and refused beyond the limit | — | pass |
| `test_the_four_triggers_and_the_refusals` | The four triggers and the refusals | — | pass |
| `test_the_config_template_has_the_specified_keys_and_safe_defaults` | The config template has the specified keys and safe defaults | — | pass |
| `test_the_function_documents_the_config_and_its_defaults` | The function documents the config and its defaults | — | pass |
| `test_the_challenger_is_told_the_target_type_and_the_change` | The challenger is told the target type and the change | — | pass |
| `test_the_loop_guard_counts_by_change_and_blocking_results` | The loop guard counts by change and blocking results | — | pass |
| `test_the_configuration_has_one_root_key_and_the_release_persona_row` | The configuration has one root key and the release persona row | — | pass |
| `test_the_function_says_how_to_extend_it` | The function says how to extend it | — | pass |

### `tests/nemesis/test_nemesis_gates.py`

7 test functions · 7 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_each_policy_gate_is_present_once_optional_and_reads_the_config` | Each policy gate is present once optional and reads the config | — | pass |
| `test_a_gate_changes_nothing_without_the_file_and_never_runs_inside_a_challenger` | A gate changes nothing without the file and never runs inside a challenger | — | pass |
| `test_the_adr_gate_never_replaces_human_approval_and_sits_between_proposed_and_the_request` | The adr gate never replaces human approval and sits between proposed and the request | — | pass |
| `test_the_review_gate_handles_every_verdict_and_stops_a_fix_loop` | The review gate handles every verdict and stops a fix loop | — | pass |
| `test_the_pr_gate_stops_on_a_defeat_and_stops_a_fix_loop` | The pr gate stops on a defeat and stops a fix loop | — | pass |
| `test_the_pr_gate_sits_after_the_step_list_of_the_orchestrator_pr_section_and_says_before_step_1` | orchestrator:pr moved from a section of orchestrator_agent.md to its own function file (#53) | — | pass |
| `test_a_gate_only_exists_in_the_three_named_functions` | A gate only exists in the three named functions | — | pass |

### `tests/nemesis/test_nemesis_registration.py`

11 test functions · 11 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_counts_include_nemesis` | A lower bound, not an exact tripwire: adding a function or skill later must not force an edit here. | — | pass |
| `test_the_documents_state_the_real_counts` | The documents state the real counts | — | pass |
| `test_the_workflow_count_matches_the_workflow_files` | The workflow count matches the workflow files | — | pass |
| `test_the_function_and_skill_are_listed_in_the_reference_docs` | The function and skill are listed in the reference docs | — | pass |
| `test_the_workflow_doc_exists_and_is_linked_everywhere` | The workflow doc exists and is linked everywhere | — | pass |
| `test_every_relative_link_in_the_new_documents_resolves` | Every relative link in the new documents resolves | — | pass |
| `test_the_skills_index_lists_the_new_skill_in_order` | The skills index lists the new skill in order | — | pass |
| `test_the_workflow_doc_states_each_trigger_point_and_the_guards` | The workflow doc states each trigger point and the guards | — | pass |
| `test_the_examples_and_the_config_template_are_indexed` | The examples and the config template are indexed | — | pass |
| `test_the_changelog_records_it` | The changelog records it | — | pass |
| `test_the_exporter_lists_the_skill` | The exporter lists the skill | — | pass |

### `tests/nemesis/test_nemesis_skill.py`

23 test functions · 40 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_skill_has_front_matter` | The skill has front matter | — | pass |
| `test_it_is_a_mode_not_an_agent` | It is a mode not an agent | — | pass |
| `test_the_finding_categories_are_exactly_the_seventeen` | The finding categories are exactly the seventeen | — | pass |
| `test_severity_confidence_and_evidence_classes_are_pinned` | Severity confidence and evidence classes are pinned | — | pass |
| `test_severity_and_confidence_are_separate` | Severity and confidence are separate | — | pass |
| `test_the_five_verdicts_are_ordered_rules_and_the_first_match_decides` | The five verdicts are ordered rules and the first match decides | — | pass |
| `test_each_verdict_row_states_its_condition` | Each verdict row states its condition | — | pass |
| `test_disproven_findings_are_recorded_but_do_not_count` | Disproven findings are recorded but do not count | — | pass |
| `test_the_verdict_rules_give_every_set_of_findings_exactly_one_verdict` | The verdict rules give every set of findings exactly one verdict | `findings0-SURVIVED`, `findings1-DEFEATED`, `findings2-DEFEATED`, `findings3-CHALLENGED` … (18 cases) | pass (18) |
| `test_it_never_invents_a_defect` | It never invents a defect | — | pass |
| `test_the_reverse_hypothesis_comes_before_any_investigation` | The reverse hypothesis comes before any investigation | — | pass |
| `test_independence_lists_five_inputs_and_excludes_the_original_reasoning` | Independence lists five inputs and excludes the original reasoning | — | pass |
| `test_it_is_source_first_and_read_only` | It is source first and read only | — | pass |
| `test_counterexamples_say_whether_they_were_executed_or_derived` | Counterexamples say whether they were executed or derived | — | pass |
| `test_false_confidence_signals_are_listed` | False confidence signals are listed | — | pass |
| `test_hypotheses_have_the_pinned_fields_layers_and_causes` | Hypotheses have the pinned fields layers and causes | — | pass |
| `test_hypotheses_by_verdict` | Hypotheses by verdict | — | pass |
| `test_the_report_template_carries_every_header_key` | The report template carries every header key | — | pass |
| `test_the_status_vocabulary_is_defined` | The status vocabulary is defined | — | pass |
| `test_the_limits_are_stated_plainly` | The limits are stated plainly | — | pass |
| `test_the_independence_rule_admits_bookkeeping_but_not_reasoning` | The independence rule admits bookkeeping but not reasoning | — | pass |
| `test_lower_findings_never_disappear_from_the_report` | Lower findings never disappear from the report | — | pass |
| `test_the_report_header_pins_target_types_change_and_the_counting_rule` | The report header pins target types change and the counting rule | — | pass |

### `tests/nemesis/test_nemesis_traceability.py`

Traceability: every NEMESIS requirement in the approved spec is covered by at least one test module. This ties declarations (COVERS lists) to requirement ids; it does not prove a module tests the behaviour it claims.

4 test functions · 4 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_spec_lists_fourteen_requirements` | The spec lists fourteen requirements | — | pass |
| `test_every_requirement_is_covered_by_at_least_one_module` | Every requirement is covered by at least one module | — | pass |
| `test_every_module_declares_what_it_covers` | Every module declares what it covers | — | pass |
| `test_covers_lists_only_real_requirements` | Covers lists only real requirements | — | pass |

### `tests/orchestrator/test_auto_chain_context.py`

1 test functions · 1 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestAutoChainContext.test_build_success_triggers_context_auto_chain` | When orchestrator:build completes successfully, orchestrator:context should be auto-invoked. | — | pass |

### `tests/orchestrator/test_dual_commits.py`

1 test functions · 1 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestDualCommits.test_dual_commits_created_with_linking` | Two commits should be created: 1. Code artifacts 2. Context artifacts (referencing first commit) | — | pass |

### `tests/orchestrator/test_error_handling.py`

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestErrorHandling.test_context_failure_returns_partial_success` | When context generation fails, system should: - Keep code commit (already made) - Skip context commit - Mark as 'partial_success' | — | pass |
| `TestErrorHandling.test_build_failure_skips_auto_chain` | When build fails, auto-chain should not be triggered. | — | pass |

### `tests/orchestrator/test_integration_build_context_pr.py`

Integration tests for full orchestrator:build → context → pr chain. Tests the end-to-end workflow where: 1. orchestrator:build completes successfully 2. orchestrator:context is auto-invoked with correct path 3. Dual commits are created (code + context) with linking 4. orchestrator:pr creates PR with both commits 5. Result returns PR URL and commit SHAs Also tests error scenarios: - Build failure:…

16 test functions · 16 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestIntegrationBuildContextPR.test_full_chain_build_context_pr_success` | Complete workflow: build → auto-chain context → dual commits → PR. Verifies: - orchestrator:build completes successfully - orchestrator:context auto-invoked wi… | — | pass |
| `TestIntegrationBuildContextPR.test_full_chain_context_failure_partial_success` | Full chain with context generation failure. Verifies: - Build succeeds - Context generation fails (marked as failed) - Code commit still created (single commit… | — | pass |
| `TestIntegrationBuildContextPR.test_full_chain_build_failure_stops_early` | Full chain with build failure. Verifies: - Build fails - Auto-chain is not triggered - Context is not invoked - No commits made - No PR created | — | pass |
| `TestIntegrationBuildContextPR.test_auto_chain_context_invoked_with_correct_path` | Verify orchestrator:context is auto-invoked with correct project path. Tests the auto-chaining mechanism specifically. | — | pass |
| `TestIntegrationBuildContextPR.test_dual_commits_with_linking` | Verify dual commits are created with proper linking. Tests that: - First commit (code) is created - Second commit (context) references first commit - Both SHAs… | — | pass |
| `TestIntegrationBuildContextPR.test_error_handling_commit_failure` | Verify error handling when commit fails. Build and context succeed, but commit fails. | — | pass |
| `TestIntegrationBuildContextPR.test_error_handling_pr_creation_failure_commits_preserved` | Verify commits are preserved even if PR creation fails. Build, context, and commits succeed, but PR creation fails. | — | pass |
| `TestIntegrationBuildContextPR.test_no_artifacts_returns_error` | Verify error when neither code nor context artifacts exist. Both build and context complete, but neither produces artifacts. | — | pass |
| `TestIntegrationBuildContextPR.test_all_orchestrator_phases_in_sequence` | Verify all orchestrator phases execute in correct sequence. 1. orchestrator.build() called with requirements 2. Auto-chain context triggered (if build succeeds… | — | pass |
| `TestIntegrationDataFlow.test_artifacts_flow_through_chain` | Verify artifacts flow correctly through build → commit → pr. | — | pass |
| `TestIntegrationDataFlow.test_context_depth_propagates_through_chain` | Verify context_depth configuration propagates correctly. Tests that context_depth is passed from config through to context invocation. | — | pass |
| `TestIntegrationDataFlow.test_error_information_preserved_through_chain` | Verify error information is preserved through the chain. When context fails, error message and details should be passed through. | — | pass |
| `TestIntegrationConfigurableOptions.test_auto_generate_context_disabled` | When auto_generate_context is False, context should not be invoked. | — | pass |
| `TestIntegrationConfigurableOptions.test_skip_on_context_failure_true` | When skip_on_context_failure is True, context failure stops chain. | — | pass |
| `TestIntegrationConfigurableOptions.test_separate_context_commit_true` | When separate_context_commit is True, two commits should be created. | — | pass |
| `TestIntegrationConfigurableOptions.test_separate_context_commit_false` | When separate_context_commit is False, single commit created. | — | pass |

### `tests/orchestrator/test_orchestrator_bridge.py`

Test orchestrator_bridge.py for full build → context → PR chain.

7 test functions · 7 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestOrchestratorBridge.test_build_and_context_chain_success` | When build and context both succeed, dual commits and PR should be created. | — | pass |
| `TestOrchestratorBridge.test_build_success_context_fails_single_commit` | When build succeeds but context fails, single commit should be created. | — | pass |
| `TestOrchestratorBridge.test_build_fails_chain_stops` | When build fails, chain should stop immediately without commit. | — | pass |
| `TestOrchestratorBridge.test_no_artifacts_error` | When neither code nor context artifacts exist, error should be returned. | — | pass |
| `TestOrchestratorBridge.test_commit_failure_returns_error` | When commit fails, error should be returned with helpful message. | — | pass |
| `TestOrchestratorBridge.test_pr_creation_failure_commits_preserved` | When PR creation fails, commits should still be preserved. | — | pass |
| `TestOrchestratorBridge.test_orchestrator_called_with_correct_args` | Verify orchestrator.build is called with all provided arguments. | — | pass |

### `tests/orchestrator/test_orchestrator_config.py`

Tests for orchestrator configuration module.

16 test functions · 16 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestOrchestratorConfig.test_default_values` | Test that default values are set correctly. | — | pass |
| `TestOrchestratorConfig.test_custom_values` | Test creating config with custom values. | — | pass |
| `TestOrchestratorConfig.test_from_dict_with_none` | Test from_dict with None returns default config. | — | pass |
| `TestOrchestratorConfig.test_from_dict_with_empty_dict` | Test from_dict with empty dict returns default config. | — | pass |
| `TestOrchestratorConfig.test_from_dict_with_partial_config` | Test from_dict with partial configuration. | — | pass |
| `TestOrchestratorConfig.test_from_dict_with_full_config` | Test from_dict with complete configuration. | — | pass |
| `TestOrchestratorConfig.test_default_factory_method` | Test default() factory method returns auto-chaining enabled. | — | pass |
| `TestOrchestratorConfig.test_disabled_factory_method` | Test disabled() factory method returns auto-chaining disabled. | — | pass |
| `TestOrchestratorConfig.test_to_dict` | Test to_dict converts config back to dictionary format. | — | pass |
| `TestOrchestratorConfig.test_round_trip_from_dict_to_dict` | Test round-trip conversion: dict -> config -> dict. | — | pass |
| `TestOrchestratorConfig.test_context_depth_values` | Test that context_depth can be set to valid values. | — | pass |
| `TestLoadOrchestratorConfig.test_load_config_file_not_found` | Test loading config when file does not exist. | — | pass |
| `TestLoadOrchestratorConfig.test_load_config_from_file_full_config` | Test loading config from file with full configuration. | — | pass |
| `TestLoadOrchestratorConfig.test_load_config_invalid_json_returns_defaults` | Test loading config with invalid JSON returns defaults. | — | pass |
| `TestLoadOrchestratorConfig.test_load_config_missing_orchestrator_section` | Test loading config with missing orchestrator section. | — | pass |
| `TestLoadOrchestratorConfig.test_load_config_empty_orchestrator_section` | Test loading config with empty orchestrator section. | — | pass |

### `tests/prompt_preflight/test_config.py`

15 test functions · 82 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_missing_file_gives_defaults` | Missing file gives defaults | fixtures: `tmp_path` | pass |
| `test_corrupt_or_wrong_shape_gives_defaults` | Corrupt or wrong shape gives defaults | `{not json`, `[1, 2]`, `"text"` · fixtures: `tmp_path` | pass (4) |
| `test_valid_values_override_defaults` | Valid values override defaults | fixtures: `tmp_path` | pass |
| `test_invalid_values_fall_back_to_default` | Invalid values fall back to default | `mode-shout`, `budget_ms-fast`, `budget_ms-5`, `min_confidence-1.5` … (9 cases) · fixtures: `tmp_path` | pass (9) |
| `test_notify_merges_per_verdict_and_ignores_junk` | Notify merges per verdict and ignores junk | fixtures: `tmp_path` | pass |
| `test_unknown_keys_are_ignored` | Unknown keys are ignored | fixtures: `tmp_path` | pass |
| `test_loading_does_not_mutate_defaults` | Loading does not mutate defaults | fixtures: `tmp_path` | pass |
| `test_host_only_accepts_valid_hosts` | Host only accepts valid hosts | `127.0.0.1-127.0.0.1`, `127.0.0.1:11434-127.0.0.1`, `localhost-localhost`, `localhost:11434-localhost` … (7 cases) | pass (7) |
| `test_host_only_refuses_invalid_hosts` | Host only refuses invalid hosts | `http://localhost:11434@evil.com-`, `127.0.0.1:80@evil.com-`, `user@localhost:11434-`, `http://evil.com?@localhost-` … (23 cases) | pass (23) |
| `test_is_loopback_accepts_valid_loopback_hosts` | Is loopback accepts valid loopback hosts | `127.0.0.1`, `127.0.0.1:11434`, `localhost`, `localhost:11434` … (7 cases) | pass (7) |
| `test_is_loopback_refuses_invalid_or_remote_hosts` | Is loopback refuses invalid or remote hosts | `http://localhost:11434@evil.com`, `127.0.0.1:80@evil.com`, `user@localhost:11434`, `http://evil.com?@localhost` … (22 cases) | pass (23) |
| `test_differential_is_loopback_vs_urllib` | Real differential test: gate_violations must return no violations for is_loopback. | — | pass |
| `test_differential_vacuity_always_true_gate_fails` | Non-vacuity: an always-true gate must be caught by gate_violations. | — | pass |
| `test_differential_corpus_exercises_gate` | Non-vacuity: corpus must exercise the gate significantly. | — | pass |
| `test_regression_round2_bypasses` | Regression: the 4 round-2 bypasses must be refused. | — | pass |

### `tests/prompt_preflight/test_decide.py`

21 test functions · 62 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_skipped_prompts_are_untouched_and_never_reach_the_model` | Skipped prompts are untouched and never reach the model | ` `, `/clear the screen now`, `!ls -la the folder`, `# remember this note please` … (7 cases) | pass (8) |
| `test_over_length_prompts_are_skipped` | Over length prompts are skipped | — | pass |
| `test_min_words_is_configurable` | Min words is configurable | — | pass |
| `test_tier1_google_is_decided_without_the_model` | Tier1 google is decided without the model | — | pass |
| `test_undecided_prompt_passes_silently_in_heuristics_only_mode` | Undecided prompt passes silently in heuristics only mode | — | pass |
| `test_model_google_is_accepted_for_a_standalone_prompt` | Model google is accepted for a standalone prompt | — | pass |
| `test_model_google_is_downgraded_when_the_prompt_is_context_bound` | Model google is downgraded when the prompt is context bound | — | pass |
| `test_model_verdicts_below_min_confidence_pass` | Model verdicts below min confidence pass | — | pass |
| `test_clarify_needs_missing_items_and_the_first_prompt` | Clarify needs missing items and the first prompt | — | pass |
| `test_refine_needs_text_and_the_first_prompt` | Refine needs text and the first prompt | — | pass |
| `test_pass_and_unknown_verdicts_are_silent` | Pass and unknown verdicts are silent | — | pass |
| `test_malformed_model_replies_pass` | Malformed model replies pass | `reply0`, `reply1`, `None`, `reply3` | pass (4) |
| `test_model_unavailable_propagates_so_the_caller_can_cool_down` | Model unavailable propagates so the caller can cool down | — | pass |
| `test_model_receives_the_original_prompt` | Model receives the original prompt | — | pass |
| `test_search_query_is_tidy_and_capped` | Search query is tidy and capped | — | pass |
| `test_malformed_google_query_falls_back_to_search_query` | Malformed google query falls back to search query | `7`, `query1`, `None`, ` ` | pass (5) |
| `test_malformed_missing_field_passes` | Malformed missing field passes | `None`, `5`, `abc`, `missing3` … (7 cases) | pass (7) |
| `test_invalid_confidence_passes_for_google` | Invalid confidence passes for google | `nan`, `inf`, `-inf`, `2.5` … (8 cases) | pass (8) |
| `test_invalid_confidence_passes_for_clarify` | Invalid confidence passes for clarify | `nan`, `inf`, `-inf`, `2.5` … (8 cases) | pass (8) |
| `test_invalid_confidence_passes_for_refine` | Invalid confidence passes for refine | `nan`, `inf`, `-inf`, `2.5` … (8 cases) | pass (8) |
| `test_min_confidence_gate_on_standalone_google` | Use a standalone prompt with no signals so google is not downgraded | — | pass |

### `tests/prompt_preflight/test_docs.py`

6 test functions · 6 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_every_relative_link_in_the_guide_resolves` | Every relative link in the guide resolves | — | pass |
| `test_the_config_table_lists_exactly_the_real_keys_with_their_real_defaults` | The config table lists exactly the real keys with their real defaults | — | pass |
| `test_the_guide_states_the_real_model_budget_cap` | The guide states the real model budget cap | — | pass |
| `test_the_guide_covers_the_verdicts_and_the_ways_to_turn_it_off_or_undo_it` | The guide covers the verdicts and the ways to turn it off or undo it | — | pass |
| `test_the_guide_quotes_the_messages_the_hook_really_prints` | The guide quotes the messages the hook really prints | — | pass |
| `test_the_readme_and_the_guides_index_link_to_the_guide` | Only the new links are checked here; an unrelated broken README link is not this feature's failure. | — | pass |

### `tests/prompt_preflight/test_eval.py`

21 test functions · 21 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_eval_set_is_balanced_across_the_four_verdicts` | Eval set is balanced across the four verdicts | — | pass |
| `test_eval_set_has_guardrail_traps_and_none_is_labelled_google` | Eval set has guardrail traps and none is labelled google | — | pass |
| `test_eval_prompts_are_unique_and_actually_reach_the_pipeline` | Eval prompts are unique and actually reach the pipeline | — | pass |
| `test_load_items_rejects_an_unknown_label` | Load items rejects an unknown label | fixtures: `tmp_path` | pass |
| `test_baseline_is_safe_but_not_good_enough_on_its_own` | Baseline is safe but not good enough on its own | — | pass |
| `test_a_perfect_oracle_model_meets_every_threshold_and_the_guardrail_cost_is_known` | A perfect oracle model meets every threshold and the guardrail cost is known | — | pass |
| `test_a_model_that_always_says_google_is_caught_by_the_accuracy_threshold` | A model that always says google is caught by the accuracy threshold | — | pass |
| `test_check_names_every_failed_threshold` | Check names every failed threshold | — | pass |
| `test_reply_failures_lower_reply_ok_rate_and_count_as_pass` | Reply failures lower reply ok rate and count as pass | — | pass |
| `test_p95_uses_nearest_rank_and_adds_interpreter_startup` | P95 uses nearest rank and adds interpreter startup | — | pass |
| `test_latency_threshold_applies_only_when_a_model_was_called` | Latency threshold applies only when a model was called | — | pass |
| `test_false_google_rate_counts_only_non_google_labels` | False google rate counts only non google labels | — | pass |
| `test_guardrail_google_counts_only_flagged_prompts` | Guardrail google counts only flagged prompts | — | pass |
| `test_recommend_picks_the_most_accurate_qualifying_model` | Recommend picks the most accurate qualifying model | — | pass |
| `test_recommend_says_heuristics_only_when_nothing_qualifies` | Recommend says heuristics only when nothing qualifies | — | pass |
| `test_recommend_requires_a_clear_win_over_the_baseline_even_if_thresholds_are_met` | Recommend requires a clear win over the baseline even if thresholds are met | — | pass |
| `test_results_table_has_one_row_per_candidate_and_states_the_threshold_outcome` | Results table has one row per candidate and states the threshold outcome | — | pass |
| `test_table_mode_prints_the_comparison_and_names_the_winner` | Table mode prints the comparison and names the winner | fixtures: `tmp_path`, `capsys` | pass |
| `test_table_mode_falls_back_to_heuristics_only_when_no_model_qualifies` | Table mode falls back to heuristics only when no model qualifies | fixtures: `tmp_path`, `capsys` | pass |
| `test_table_mode_needs_a_baseline_file` | Table mode needs a baseline file | fixtures: `tmp_path` | pass |
| `test_choose_exactly_one_of_baseline_or_model` | Choose exactly one of baseline or model | fixtures: `capsys` | pass |

### `tests/prompt_preflight/test_exporter_offer.py`

8 test functions · 16 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_anything_but_yes_installs_nothing` | Anything but yes installs nothing | `n`, `N`, `no`, ` ` … (5 cases) · fixtures: `monkeypatch`, `spy`, `capsys` | pass (6) |
| `test_the_skip_hint_is_a_command_for_this_project_not_the_current_directory` | The skip hint is a command for this project not the current directory | fixtures: `monkeypatch`, `spy`, `capsys` | pass |
| `test_a_closed_stdin_counts_as_no` | A closed stdin counts as no | fixtures: `monkeypatch`, `spy` | pass |
| `test_yes_hands_over_to_the_wizard_for_this_project` | Yes hands over to the wizard for this project | `y`, `Y`, `yes`, ` YES ` · fixtures: `monkeypatch`, `spy` | pass (4) |
| `test_the_offer_explains_privacy_and_that_nothing_is_installed_by_default` | The offer explains privacy and that nothing is installed by default | fixtures: `monkeypatch`, `spy`, `capsys` | pass |
| `test_the_offer_comes_last_after_a_successful_export` | The offer comes last after a successful export | fixtures: `monkeypatch` | pass |
| `test_no_offer_when_the_user_cancels_or_the_export_fails` | No offer when the user cancels or the export fails | fixtures: `monkeypatch` | pass |
| `test_the_plain_non_interactive_exporter_never_mentions_preflight` | R1: a plain `exporter.py` run must never ask about, or install, the hook. | — | pass |

### `tests/prompt_preflight/test_heuristics.py`

13 test functions · 65 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_each_context_signal_is_detected` | Each context signal is detected | `look at ```print(1)``` please-code_fence`, `why does src/app/main.py crash-path`, `see utils.js for details-path`, `Traceback (most recent call last):-stack_trace` … (10 cases) | pass (10) |
| `test_an_imperative_task_is_never_a_lookup` | Found by the eval baseline: tier 1 called "implement rate limiting on the api" a web search. | `implement rate limiting on the api`, `Add pagination to the users endpoint`, `please refactor the payment client`, `set up ci with github actions` | pass (4) |
| `test_lookup_style_requests_are_not_mistaken_for_tasks` | Lookup style requests are not mistaken for tasks | `convert 72 fahrenheit to celsius`, `how to install node on ubuntu` | pass (2) |
| `test_standalone_questions_have_no_signals` | Standalone questions have no signals | `what is the capital of France`, `how do I reverse a list in python`, `explain the difference between TCP and UDP` | pass (3) |
| `test_tier1_decides_google_for_standalone_lookups` | Tier1 decides google for standalone lookups | `what is the capital of France`, `what is the latest version of react` | pass (2) |
| `test_tier1_never_says_google_when_the_prompt_is_context_bound` | Tier1 never says google when the prompt is context bound | `now do the same for orders`, `what is the latest commit in this repo`, `what is the latest version of my package` | pass (3) |
| `test_tier1_never_calls_short_or_vague_prompts_anything` | Amendment A2: the analyzer marks these 'skip', which is NOT evidence they are vague. | `yes`, `continue`, `commit and push`, `run the tests` … (8 cases) | pass (8) |
| `test_tier1_leaves_real_work_undecided` | Tier1 leaves real work undecided | — | pass |
| `test_task_verb_with_lead_ins` | Task verb with lead ins | `can you implement rate limiting on the api`, `could you please add pagination`, `I need to add rate limiting`, `we should refactor the client` … (7 cases) | pass (7) |
| `test_tier1_never_says_google_for_task_requests` | Tier1 never says google for task requests | `can you implement rate limiting on the api`, `I need to add rate limiting to the api`, `show me the latest logs from staging`, `what is the current status of the ticket` … (8 cases) | pass (8) |
| `test_new_code_nouns_prevent_google` | New code nouns prevent google | `what is in the file`, `what do the logs say`, `which server is down`, `what is the ticket status` … (12 cases) | pass (12) |
| `test_standalone_lookups_still_get_google` | Standalone lookups still get google | `what is the capital of Australia`, `what is the latest version of react`, `what is the http status code for too many requests`, `what is a foreign key in sql` | pass (4) |
| `test_tier1_requires_lookup_question_format_for_google` | Tier1 requires lookup question format for google | — | pass |

### `tests/prompt_preflight/test_hook.py`

28 test functions · 44 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_tier1_google_speaks_to_the_user` | Tier1 google speaks to the user | fixtures: `tmp_path` | pass |
| `test_everything_is_silent_for_a_prompt_that_needs_no_advice` | Everything is silent for a prompt that needs no advice | fixtures: `tmp_path` | pass |
| `test_kill_switches_disable_it_instantly` | Kill switches disable it instantly | `env0-cfg0`, `env1-cfg1`, `env2-cfg2` · fixtures: `tmp_path` | pass (3) |
| `test_bad_input_is_ignored` | Bad input is ignored | `not json`, `[]`, `{}`, `{"prompt": 5}` … (6 cases) · fixtures: `tmp_path` | pass (7) |
| `test_clarify_and_refine_only_on_the_first_prompt_of_a_session` | Clarify and refine only on the first prompt of a session | fixtures: `tmp_path` | pass |
| `test_a_failing_model_starts_a_cooldown_and_says_so_once` | A failing model starts a cooldown and says so once | fixtures: `tmp_path` | pass |
| `test_without_a_model_it_runs_heuristics_only_and_never_nags` | Without a model it runs heuristics only and never nags | fixtures: `tmp_path` | pass |
| `test_block_mode_blocks_once_then_lets_the_identical_prompt_through` | Block mode blocks once then lets the identical prompt through | fixtures: `tmp_path` | pass |
| `test_block_mode_never_traps_the_user_when_state_cannot_be_saved` | Block mode never traps the user when state cannot be saved | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_block_mode_only_ever_blocks_the_first_prompt_of_a_session` | Block mode only ever blocks the first prompt of a session | fixtures: `tmp_path` | pass |
| `test_block_override_expires` | Block override expires | fixtures: `tmp_path` | pass |
| `test_the_model_budget_always_fits_inside_the_hook_timeout` | The model budget always fits inside the hook timeout | `8000-4000`, `30000-4000`, `1500-1500` · fixtures: `tmp_path`, `monkeypatch` | pass (3) |
| `test_the_log_has_no_prompt_text_by_default` | The log has no prompt text by default | fixtures: `tmp_path` | pass |
| `test_the_log_includes_the_prompt_only_when_asked` | The log includes the prompt only when asked | fixtures: `tmp_path` | pass |
| `test_the_log_rotates_when_it_grows_too_large` | The log rotates when it grows too large | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_a_real_model_reply_flows_end_to_end_through_the_fake_server` | A real model reply flows end to end through the fake server | fixtures: `tmp_path` | pass |
| `test_run_survives_arbitrary_json_shapes_and_random_text` | Run survives arbitrary json shapes and random text | fixtures: `tmp_path` | pass |
| `test_main_exits_zero_and_prints_nothing_even_if_run_explodes` | Main exits zero and prints nothing even if run explodes | fixtures: `tmp_path`, `monkeypatch`, `capsys` | pass |
| `test_an_internal_error_never_puts_the_prompt_in_the_log` | An internal error never puts the prompt in the log | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_main_reads_no_more_than_the_stdin_cap` | Main reads no more than the stdin cap | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_without_a_config_file_it_does_nothing_at_all` | R14: unconfigured means bypassed. No output, and no state, log, or any other file is written. | fixtures: `tmp_path` | pass |
| `test_launcher_prints_exactly_one_json_object_for_a_google_prompt` | Launcher prints exactly one json object for a google prompt | fixtures: `installed_root` | pass |
| `test_launcher_exits_zero_and_prints_nothing_on_hostile_input` | Launcher exits zero and prints nothing on hostile input | `empty`, `binary`, `text`, `empty-object` … (7 cases) · fixtures: `installed_root` | pass (7) |
| `test_launcher_honours_the_environment_kill_switch` | Launcher honours the environment kill switch | fixtures: `installed_root` | pass |
| `test_launcher_honours_enabled_false_in_config` | Launcher honours enabled false in config | fixtures: `installed_root` | pass |
| `test_a_broken_install_still_exits_zero_silently` | A broken install still exits zero silently | fixtures: `installed_root` | pass |
| `test_launcher_is_a_complete_bypass_when_unconfigured` | R14: with no config.json the launcher leaves before importing anything, and writes nothing. | fixtures: `installed_root` | pass |
| `test_the_import_probe_would_notice_if_a_configured_hook_loaded_its_modules` | Guards the test above against passing vacuously: configured, the same probe DOES see the imports. | fixtures: `installed_root` | pass |

### `tests/prompt_preflight/test_ollama_client.py`

27 test functions · 57 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_valid_reply_is_parsed_and_normalized` | Valid reply is parsed and normalized | — | pass |
| `test_request_carries_schema_keep_alive_model_and_delimited_prompt` | Request carries schema keep alive model and delimited prompt | — | pass |
| `test_bad_replies_raise_model_unavailable` | Bad replies raise model unavailable | `bad_json`, `off_schema`, `http_500` | pass (3) |
| `test_a_slow_model_is_abandoned_at_the_budget` | A slow model is abandoned at the budget | — | pass |
| `test_a_closed_port_fails_fast` | A closed port fails fast | — | pass |
| `test_no_model_configured_means_unavailable_without_any_network_call` | No model configured means unavailable without any network call | — | pass |
| `test_non_loopback_hosts_are_refused_before_any_network_call` | Non loopback hosts are refused before any network call | `10.0.0.5:11434`, `ollama.internal:11434`, `http://example.com` | pass (3) |
| `test_allow_remote_lifts_the_loopback_restriction` | Allow remote lifts the loopback restriction | — | pass |
| `test_environment_proxies_are_never_used` | urllib.request.urlopen caches a global opener the first time anything uses it, which would | fixtures: `monkeypatch` | pass |
| `test_parse_reply_rejects_anything_off_schema` | Parse reply rejects anything off schema | `None`, `body1`, `body2`, `body3` … (8 cases) | pass (8) |
| `test_parse_reply_drops_wrongly_typed_optional_fields` | Parse reply drops wrongly typed optional fields | — | pass |
| `test_user_text_cannot_close_the_prompt_delimiter` | User text cannot close the prompt delimiter | — | pass |
| `test_a_thread_that_cannot_start_is_a_failure_not_a_crash` | A thread that cannot start is a failure not a crash | fixtures: `monkeypatch` | pass |
| `test_build_request_does_not_leak_the_prompt_into_the_system_message` | Build request does not leak the prompt into the system message | — | pass |
| `test_the_request_is_built_from_the_validated_host_and_port` | The request is built from the validated host and port | `127.0.0.1:11434-http://127.0.0.1:11434/api/chat`, `localhost-http://localhost/api/chat`, `http://localhost:11434-http://localhost:11434/api/chat`, `https://localhost:11434/ignored/path-https://local… | pass (4) |
| `test_a_host_that_is_not_plain_host_and_port_is_refused_before_any_network_call` | A host that is not plain host and port is refused before any network call | `http://evil.com?@localhost`, `http://evil.com#@localhost`, `http://localhost:11434@evil.com`, `localhost:abc` … (7 cases) | pass (7) |
| `test_allow_remote_still_requires_a_plain_host` | Allow remote still requires a plain host | — | pass |
| `test_http_client_errors_become_model_unavailable` | Http client errors become model unavailable | `error0`, `error1`, `error2` | pass (3) |
| `test_a_redirect_is_a_failure_and_is_never_followed` | A redirect is a failure and is never followed | — | pass |
| `test_a_server_that_trickles_bytes_cannot_outlast_the_budget` | A server that trickles bytes cannot outlast the budget | — | pass |
| `test_a_server_that_trickles_framing_bytes_cannot_outlast_the_budget` | http.client reads these parts with a blocking readline, so no per-read deadline can see them. | `chunk-size-line`, `trailer`, `header-line`, `status-line` | pass (4) |
| `test_an_abandoned_exchange_does_not_keep_the_process_alive` | The hook is a short-lived process: a worker still waiting on a trickling server must not delay its exit. | — | pass |
| `test_an_oversized_reply_is_refused_without_reading_it_all` | An oversized reply is refused without reading it all | — | pass |
| `test_deeply_nested_json_is_a_failure_not_a_crash` | Deeply nested json is a failure not a crash | — | pass |
| `test_undecodable_or_mistyped_replies_are_failures` | Undecodable or mistyped replies are failures | `non_utf8`, `content_not_string` | pass (2) |
| `test_parse_reply_survives_nesting_inside_the_content_string` | Parse reply survives nesting inside the content string | — | pass |
| `test_allow_remote_still_refuses_names_with_odd_characters` | Allow remote still refuses names with odd characters | `a[b:11434`, `a]b:11434`, `a_b!:11434`, `-:11434` … (5 cases) | pass (5) |

### `tests/prompt_preflight/test_optional.py`

R1 / R14: the feature is optional by construction and leaves no trace unless it is configured.

4 test functions · 4 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_default_export_carries_nothing_of_the_feature` | The default export carries nothing of the feature | fixtures: `tmp_path` | pass |
| `test_the_claude_plugins_carry_nothing_of_the_feature` | The claude plugins carry nothing of the feature | — | pass |
| `test_nothing_in_the_hooks_directory_belongs_to_the_feature` | Nothing in the hooks directory belongs to the feature | — | pass |
| `test_only_the_interactive_exporter_mentions_the_feature_among_the_tools_scripts` | Only the interactive exporter mentions the feature among the tools scripts | — | pass |

### `tests/prompt_preflight/test_output.py`

17 test functions · 17 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_pass_says_nothing` | Pass says nothing | — | pass |
| `test_google_advises_the_user_only` | Google advises the user only | — | pass |
| `test_google_in_block_mode_blocks_with_an_override_hint` | Google in block mode blocks with an override hint | — | pass |
| `test_clarify_tells_both_the_user_and_claude` | Clarify tells both the user and claude | — | pass |
| `test_refine_goes_to_claude_only_and_is_labelled_advisory` | Refine goes to claude only and is labelled advisory | — | pass |
| `test_notify_switches_silence_a_single_verdict` | Notify switches silence a single verdict | — | pass |
| `test_injected_text_is_capped_and_stripped_of_control_characters` | Injected text is capped and stripped of control characters | — | pass |
| `test_sanitize_caps_with_an_ellipsis_and_keeps_short_text` | Sanitize caps with an ellipsis and keeps short text | — | pass |
| `test_degraded_notice_is_a_user_message` | Degraded notice is a user message | — | pass |
| `test_sanitize_removes_newlines_and_forged_system_messages` | Sanitize removes newlines and forged system messages | — | pass |
| `test_sanitize_removes_ansi_sequence_escape` | Sanitize removes ansi sequence escape | — | pass |
| `test_sanitize_converts_nel_to_space` | Sanitize converts nel to space | — | pass |
| `test_sanitize_removes_bidi_override` | U+202E is the right-to-left override character | — | pass |
| `test_sanitize_removes_zero_width_space` | U+200B is zero-width space | — | pass |
| `test_sanitize_keeps_normal_spaces` | Sanitize keeps normal spaces | — | pass |
| `test_refine_with_injected_newline_has_no_newline_in_output` | Refine with injected newline has no newline in output | — | pass |
| `test_clarify_with_injected_newline_has_no_newline_in_output` | Clarify with injected newline has no newline in output | — | pass |

### `tests/prompt_preflight/test_settings_merge.py`

24 test functions · 28 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_add_creates_the_documented_shape_without_a_matcher` | Add creates the documented shape without a matcher | — | pass |
| `test_add_preserves_everything_else` | Add preserves everything else | — | pass |
| `test_add_does_not_mutate_its_input` | Add does not mutate its input | — | pass |
| `test_installing_twice_leaves_exactly_one_entry` | Installing twice leaves exactly one entry | — | pass |
| `test_reinstalling_from_a_new_location_replaces_the_old_entry` | Reinstalling from a new location replaces the old entry | — | pass |
| `test_windows_style_paths_are_recognised` | Windows style paths are recognised | — | pass |
| `test_remove_deletes_only_preflight_and_restores_the_original` | Remove deletes only preflight and restores the original | — | pass |
| `test_remove_tidies_containers_it_empties` | Remove tidies containers it empties | — | pass |
| `test_remove_when_absent_is_a_no_op` | Remove when absent is a no op | — | pass |
| `test_a_group_shared_with_another_handler_keeps_the_other` | A group shared with another handler keeps the other | — | pass |
| `test_malformed_hook_containers_are_refused` | Malformed hook containers are refused | `bad0`, `bad1` | pass (2) |
| `test_reading_a_missing_file_is_an_empty_object` | Reading a missing file is an empty object | fixtures: `tmp_path` | pass |
| `test_invalid_files_are_refused_and_left_untouched` | Invalid files are refused and left untouched | `{broken`, `[1,2]`, `"text"` · fixtures: `tmp_path` | pass (4) |
| `test_write_backs_up_the_existing_file_first` | Write backs up the existing file first | fixtures: `tmp_path` | pass |
| `test_write_creates_parent_directories_and_needs_no_backup_for_a_new_file` | Write creates parent directories and needs no backup for a new file | fixtures: `tmp_path` | pass |
| `test_write_leaves_no_temp_files_behind` | Write leaves no temp files behind | fixtures: `tmp_path` | pass |
| `test_a_failed_write_keeps_the_original_and_cleans_up` | A failed write keeps the original and cleans up | fixtures: `tmp_path` | pass |
| `test_adding_or_removing_never_shares_structure_with_the_input` | Adding or removing never shares structure with the input | — | pass |
| `test_a_users_own_hook_in_a_similarly_named_folder_is_not_mistaken_for_ours` | A users own hook in a similarly named folder is not mistaken for ours | — | pass |
| `test_a_symlinked_settings_file_is_written_through_not_replaced` | A symlinked settings file is written through not replaced | fixtures: `tmp_path` | pass |
| `test_the_file_keeps_its_permissions` | The file keeps its permissions | fixtures: `tmp_path` | pass |
| `test_two_backups_in_the_same_second_never_overwrite_each_other` | Two backups in the same second never overwrite each other | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_non_ascii_text_is_kept_as_written` | Non ascii text is kept as written | fixtures: `tmp_path` | pass |
| `test_diff_shows_exactly_the_added_hook` | Diff shows exactly the added hook | — | pass |

### `tests/prompt_preflight/test_setup.py`

53 test functions · 65 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_declining_the_first_question_changes_nothing` | Declining the first question changes nothing | fixtures: `env`, `tmp_path` | pass |
| `test_declining_the_final_confirmation_writes_downloads_and_starts_nothing` | Declining the final confirmation writes downloads and starts nothing | fixtures: `env`, `tmp_path` | pass |
| `test_dry_run_writes_nothing_and_shows_the_diff` | Dry run writes nothing and shows the diff | fixtures: `env`, `tmp_path` | pass |
| `test_install_local_writes_the_layout_and_one_hook_entry` | Install local writes the layout and one hook entry | fixtures: `env` | pass |
| `test_copy_files_ships_only_what_the_hook_needs` | Copy files ships only what the hook needs | fixtures: `tmp_path` | pass |
| `test_local_scope_never_touches_the_committed_project_settings_or_the_user_file` | Local scope never touches the committed project settings or the user file | fixtures: `env` | pass |
| `test_user_scope_installs_under_the_home_directory` | User scope installs under the home directory | fixtures: `env` | pass |
| `test_yes_without_a_scope_defaults_to_local` | Yes without a scope defaults to local | fixtures: `env` | pass |
| `test_the_scope_question_is_asked_when_no_flag_is_given` | The scope question is asked when no flag is given | fixtures: `env` | pass |
| `test_existing_settings_are_preserved_and_backed_up` | Existing settings are preserved and backed up | fixtures: `env` | pass |
| `test_invalid_settings_json_stops_before_any_change` | Invalid settings json stops before any change | fixtures: `env` | pass |
| `test_installing_twice_keeps_one_entry_and_the_users_config_edits` | Installing twice keeps one entry and the users config edits | fixtures: `env` | pass |
| `test_relative_project_and_home_paths_still_produce_an_absolute_hook_command` | Relative project and home paths still produce an absolute hook command | `local`, `user` · fixtures: `env`, `monkeypatch` | pass (2) |
| `test_the_hook_command_treats_any_install_path_as_data_never_as_shell` | The hook command treats any install path as data never as shell | `has space`, `dollar$HOME`, `sub$(touch INJECTED)`, `back`touch INJECTED`tick` … (9 cases) · fixtures: `tmp_path` | pass (9) |
| `test_a_hostile_project_path_is_never_executed_by_the_wizard_itself` | A hostile project path is never executed by the wizard itself | fixtures: `env`, `tmp_path`, `monkeypatch`, `real_self_test` | pass |
| `test_a_failed_self_test_leaves_the_settings_file_untouched` | A failed self test leaves the settings file untouched | fixtures: `env`, `monkeypatch` | pass |
| `test_the_config_is_written_atomically` | The config is written atomically | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_yes_alone_never_chooses_a_model_from_the_menu` | Yes alone never chooses a model from the menu | fixtures: `env` | pass |
| `test_a_named_model_without_ollama_installed_means_heuristics_only_everywhere` | A named model without ollama installed means heuristics only everywhere | fixtures: `env` | pass |
| `test_an_unparsable_config_is_copied_aside_on_install_not_silently_replaced` | An unparsable config is copied aside on install not silently replaced | fixtures: `env` | pass |
| `test_update_never_rewrites_an_unparsable_config_and_never_creates_one` | Update never rewrites an unparsable config and never creates one | fixtures: `env` | pass |
| `test_a_failure_while_copying_stops_cleanly_and_leaves_the_settings_alone` | A failure while copying stops cleanly and leaves the settings alone | fixtures: `env`, `monkeypatch` | pass |
| `test_remove_says_where_the_settings_backup_went` | Remove says where the settings backup went | fixtures: `env` | pass |
| `test_remove_deletes_a_symlinked_install_folder_link_not_its_target` | Remove deletes a symlinked install folder link not its target | fixtures: `env`, `tmp_path` | pass |
| `test_the_installed_hook_really_answers_as_claude_code_would_call_it` | The installed hook really answers as claude code would call it | fixtures: `env` | pass |
| `test_a_settings_entry_whose_files_are_gone_can_never_block_a_prompt` | Deleting the install folder by hand leaves the entry behind. `python3 <missing file>` exits 2, and exit 2 | fixtures: `env` | pass |
| `test_the_self_test_runs_the_exact_command_written_to_settings` | The self test runs the exact command written to settings | fixtures: `env`, `tmp_path`, `monkeypatch`, `real_self_test` | pass |
| `test_a_kept_config_that_switches_advice_off_does_not_fail_the_self_test` | A kept config that switches advice off does not fail the self test | fixtures: `env`, `real_self_test` | pass |
| `test_the_self_test_notices_a_broken_install_whether_or_not_advice_is_on` | The self test notices a broken install whether or not advice is on | `package-True`, `package-False`, `launcher-True`, `launcher-False` · fixtures: `env`, `real_self_test` | pass (4) |
| `test_a_self_test_that_times_out_fails_cleanly_instead_of_raising` | A self test that times out fails cleanly instead of raising | fixtures: `env`, `monkeypatch`, `real_self_test` | pass |
| `test_a_self_test_fails_when_the_hook_prints_anything_but_one_json_object` | A self test fails when the hook prints anything but one json object | fixtures: `env`, `monkeypatch`, `real_self_test` | pass |
| `test_a_self_test_fails_without_python3_on_the_path_even_when_advice_is_off` | A self test fails without python3 on the path even when advice is off | fixtures: `env`, `tmp_path`, `monkeypatch`, `real_self_test` | pass |
| `test_the_self_test_reports_and_leaves_no_state_behind` | The self test reports and leaves no state behind | fixtures: `env`, `real_self_test` | pass |
| `test_a_failing_self_test_is_reported_with_a_nonzero_exit` | A failing self test is reported with a nonzero exit | fixtures: `env`, `monkeypatch` | pass |
| `test_it_warns_when_the_local_settings_file_is_not_git_ignored` | Isolate git from the developer's global ignore file, which may already ignore this path. | fixtures: `env`, `tmp_path`, `monkeypatch` | pass |
| `test_explicit_model_is_downloaded_only_after_confirmation` | Explicit model is downloaded only after confirmation | fixtures: `env` | pass |
| `test_a_model_that_is_already_downloaded_is_not_pulled_again` | A model that is already downloaded is not pulled again | fixtures: `env` | pass |
| `test_a_failed_download_falls_back_to_heuristics_only` | A failed download falls back to heuristics only | fixtures: `env` | pass |
| `test_yes_never_starts_ollama_by_itself` | Yes never starts ollama by itself | fixtures: `env` | pass |
| `test_ollama_is_started_only_when_the_user_says_yes` | Ollama is started only when the user says yes | fixtures: `env` | pass |
| `test_a_failed_start_falls_back_to_heuristics_only` | A failed start falls back to heuristics only | fixtures: `env` | pass |
| `test_ollama_not_installed_gives_an_install_hint_and_heuristics_only` | Ollama not installed gives an install hint and heuristics only | fixtures: `env` | pass |
| `test_interactive_choice_lists_existing_models_and_defaults_to_heuristics_only` | Interactive choice lists existing models and defaults to heuristics only | fixtures: `env` | pass |
| `test_interactive_choice_can_pick_an_existing_model_without_any_download` | Interactive choice can pick an existing model without any download | fixtures: `env` | pass |
| `test_a_recommended_model_is_offered_as_a_download_and_is_the_default` | A recommended model is offered as a download and is the default | fixtures: `env`, `monkeypatch` | pass |
| `test_ollama_host_is_seeded_from_the_environment_only_when_loopback` | Ollama host is seeded from the environment only when loopback | — | pass |
| `test_remove_deletes_only_preflight_and_keeps_other_hooks` | Remove deletes only preflight and keeps other hooks | fixtures: `env` | pass |
| `test_remove_dry_run_and_declined_removal_change_nothing` | Remove dry run and declined removal change nothing | fixtures: `env`, `tmp_path` | pass |
| `test_remove_with_nothing_installed_says_so` | Remove with nothing installed says so | fixtures: `env` | pass |
| `test_remove_without_a_scope_finds_either_install` | Remove without a scope finds either install | fixtures: `env` | pass |
| `test_update_refreshes_the_code_and_keeps_the_config` | Update refreshes the code and keeps the config | fixtures: `env` | pass |
| `test_update_with_no_install_says_so` | Update with no install says so | fixtures: `env` | pass |
| `test_running_setup_as_a_script_works` | Running setup as a script works | fixtures: `env` | pass |

### `tests/prompt_preflight/test_state.py`

17 test functions · 17 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_cooldown_lasts_only_as_long_as_asked` | Cooldown lasts only as long as asked | fixtures: `tmp_path` | pass |
| `test_state_persists_across_instances` | State persists across instances | fixtures: `tmp_path` | pass |
| `test_notice_is_due_once_per_day` | Notice is due once per day | fixtures: `tmp_path` | pass |
| `test_notices_are_tracked_per_kind` | Notices are tracked per kind | fixtures: `tmp_path` | pass |
| `test_first_prompt_of_a_session_is_detected_once` | First prompt of a session is detected once | fixtures: `tmp_path` | pass |
| `test_missing_session_id_is_never_first` | Missing session id is never first | fixtures: `tmp_path` | pass |
| `test_sessions_are_capped` | Sessions are capped | fixtures: `tmp_path` | pass |
| `test_block_override_within_window_only` | Block override within window only | fixtures: `tmp_path` | pass |
| `test_override_is_exact_match_and_stores_no_prompt_text` | Override is exact match and stores no prompt text | fixtures: `tmp_path` | pass |
| `test_corrupt_state_file_is_treated_as_empty` | Corrupt state file is treated as empty | fixtures: `tmp_path` | pass |
| `test_unwritable_location_never_raises` | Unwritable location never raises | fixtures: `tmp_path` | pass |
| `test_notice_due_handles_malformed_notices_list` | Notice due handles malformed notices list | fixtures: `tmp_path` | pass |
| `test_notice_due_handles_malformed_notices_string` | Notice due handles malformed notices string | fixtures: `tmp_path` | pass |
| `test_notice_due_handles_malformed_notices_null` | Notice due handles malformed notices null | fixtures: `tmp_path` | pass |
| `test_remember_block_says_whether_it_was_saved` | Remember block says whether it was saved | fixtures: `tmp_path` | pass |
| `test_remember_block_handles_malformed_blocks_null_value` | Remember block handles malformed blocks null value | fixtures: `tmp_path` | pass |
| `test_remember_block_handles_malformed_blocks_string_value` | Remember block handles malformed blocks string value | fixtures: `tmp_path` | pass |

### `tests/prompt_preflight/test_traceability.py`

Traceability: every requirement in the approved spec is covered by at least one test module. Each test module declares `COVERS = ["R1", ...]` near its top. R13 (docs) is covered by test_docs.py and R12 (acceptance thresholds) by the eval tooling tests plus the bake-off itself.

4 test functions · 4 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_spec_lists_requirements` | The spec lists requirements | — | pass |
| `test_every_requirement_is_covered_by_at_least_one_test_module` | Every requirement is covered by at least one test module | — | pass |
| `test_every_test_module_declares_what_it_covers` | Every test module declares what it covers | — | pass |
| `test_covers_lists_only_real_requirements` | Covers lists only real requirements | — | pass |

### `tests/test_claude_md.py`

CLAUDE.md is loaded into every Claude Code session in this repo, so every path and command in it must be real, and it must stay small (#61).

5 test functions · 5 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_every_backticked_path_exists` | Generated, gitignored folders are absent from a fresh clone but must be listed in .gitignore. | — | pass |
| `test_every_relative_link_exists` | Every relative link exists | — | pass |
| `test_every_script_in_a_command_exists` | Every script in a command exists | — | pass |
| `test_no_removed_agents` | No removed agents | — | pass |
| `test_stays_small` | ~1.5k tokens at ~4 characters per token | — | pass |

### `tests/test_cli.py`

Tests for CLI interface

24 test functions · 24 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestCLILoad.test_load_nonexistent_directory` | Test load with nonexistent directory | — | pass |
| `TestCLILoad.test_load_empty_directory` | Test load with empty directory | — | pass |
| `TestCLILoad.test_load_with_instructions` | Test load with valid instructions | — | pass |
| `TestCLIValidate.test_validate_nonexistent_directory` | Test validate with nonexistent directory | — | pass |
| `TestCLIValidate.test_validate_empty_directory` | Test validate with empty directory | — | pass |
| `TestCLIValidate.test_validate_valid_instructions` | Test validate with valid instructions | — | pass |
| `TestCLIExport.test_export_nonexistent_directory` | Test export with nonexistent directory | — | pass |
| `TestCLIExport.test_export_json_format` | Test export to JSON | — | pass |
| `TestCLIExport.test_export_claude_format` | Test export to Claude format | — | pass |
| `TestCLIExport.test_export_openai_format` | Test export to OpenAI format | — | pass |
| `TestCLIExport.test_export_gemini_format` | Test export to Gemini format | — | pass |
| `TestCLIExport.test_export_copilot_format` | Test export to Copilot format | — | pass |
| `TestCLIExport.test_export_to_file` | Test export to file | — | pass |
| `TestCLIExport.test_export_invalid_format` | Test export with invalid format | — | pass |
| `TestCLICheck.test_check_nonexistent_directory` | Test check with nonexistent directory | — | pass |
| `TestCLICheck.test_check_empty_directory` | Test check with empty directory | — | pass |
| `TestCLICheck.test_check_valid_instructions` | Test check with valid instructions | — | pass |
| `TestCLIList.test_list_command` | Test list command shows available tools | — | pass |
| `TestCLIHelp.test_no_command` | Test running with no command prints help | — | pass |
| `TestCLIHelp.test_help_flag` | Test help flag | — | pass |
| `TestCLIHelp.test_version_flag` | Test version flag | — | pass |
| `TestCLIApplyMiddleware.test_apply_middleware_nonexistent_directory` | Test apply-middleware with nonexistent directory | — | pass |
| `TestCLIApplyMiddleware.test_apply_middleware_valid` | Test apply-middleware with valid middleware | — | pass |
| `TestCLIApplyMiddleware.test_apply_middleware_nonexistent` | Test apply-middleware with nonexistent middleware | — | pass |

### `tests/test_code_analyzers.py`

Comprehensive tests for code analyzers (Tasks 18-23) Tests for: - Task 18: JavaAnalyzer - Task 19: PythonAnalyzer - Task 20: TypeScriptAnalyzer - Task 21: ConfigAnalyzer - Task 22: DatabaseAnalyzer - Task 23: MiddlewareAnalyzer

58 test functions · 58 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestJavaAnalyzer.test_java_analyzer_basic` | Test basic Java file analysis | fixtures: `java_file` | pass |
| `TestJavaAnalyzer.test_java_analyzer_extracts_classes` | Test that Java classes are extracted | fixtures: `java_file` | pass |
| `TestJavaAnalyzer.test_java_analyzer_extracts_annotations` | Test that annotations are extracted | fixtures: `java_file` | pass |
| `TestJavaAnalyzer.test_java_analyzer_extracts_endpoints` | Test that REST endpoints are extracted | fixtures: `java_file` | pass |
| `TestJavaAnalyzer.test_java_analyzer_imports` | Test that imports are extracted | fixtures: `java_file` | pass |
| `TestJavaAnalyzer.test_java_analyzer_file_not_found` | Test error handling for missing files | fixtures: `tmp_path` | pass |
| `TestJavaAnalyzer.test_java_analyzer_invalid_extension` | Test error handling for non-Java files | fixtures: `tmp_path` | pass |
| `TestJavaAnalyzer.test_java_analyzer_confidence_score` | Test confidence score calculation | fixtures: `java_file` | pass |
| `TestJavaAnalyzer.test_java_analyzer_empty_file` | Test handling of empty Java file | fixtures: `tmp_path` | pass |
| `TestPythonAnalyzer.test_python_analyzer_basic` | Test basic Python file analysis | fixtures: `python_file` | pass |
| `TestPythonAnalyzer.test_python_analyzer_extracts_classes` | Test that Python classes are extracted | fixtures: `python_file` | pass |
| `TestPythonAnalyzer.test_python_analyzer_extracts_methods` | Test that class methods are extracted | fixtures: `python_file` | pass |
| `TestPythonAnalyzer.test_python_analyzer_extracts_decorators` | Test that decorators are extracted | fixtures: `python_file` | pass |
| `TestPythonAnalyzer.test_python_analyzer_extracts_endpoints` | Test that Flask endpoints are extracted | fixtures: `python_file` | pass |
| `TestPythonAnalyzer.test_python_analyzer_async_functions` | Test that async functions are detected | fixtures: `python_file` | pass |
| `TestPythonAnalyzer.test_python_analyzer_imports` | Test that imports are extracted | fixtures: `python_file` | pass |
| `TestPythonAnalyzer.test_python_analyzer_file_not_found` | Test error handling for missing files | fixtures: `tmp_path` | pass |
| `TestPythonAnalyzer.test_python_analyzer_syntax_error` | Test error handling for syntax errors | fixtures: `tmp_path` | pass |
| `TestPythonAnalyzer.test_python_analyzer_confidence_score` | Test confidence score calculation | fixtures: `python_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_basic` | Test basic TypeScript file analysis | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_extracts_interfaces` | Test that interfaces are extracted | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_interface_properties` | Test that interface properties are extracted | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_extracts_types` | Test that type definitions are extracted | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_extracts_components` | Test that components are extracted | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_extracts_hooks` | Test that React hooks are detected | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_extracts_exports` | Test that exports are tracked | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_imports` | Test that imports are extracted | fixtures: `typescript_file` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_file_not_found` | Test error handling for missing files | fixtures: `tmp_path` | pass |
| `TestTypeScriptAnalyzer.test_typescript_analyzer_confidence_score` | Test confidence score calculation | fixtures: `typescript_file` | pass |
| `TestConfigAnalyzer.test_yaml_config_analyzer` | Test YAML configuration analysis | fixtures: `yaml_config` | pass |
| `TestConfigAnalyzer.test_yaml_config_properties_extracted` | Test that YAML properties are extracted | fixtures: `yaml_config` | pass |
| `TestConfigAnalyzer.test_yaml_config_sections` | Test that YAML sections are extracted | fixtures: `yaml_config` | pass |
| `TestConfigAnalyzer.test_properties_config_analyzer` | Test properties file analysis | fixtures: `properties_config` | pass |
| `TestConfigAnalyzer.test_properties_config_extraction` | Test that properties are extracted | fixtures: `properties_config` | pass |
| `TestConfigAnalyzer.test_config_analyzer_database_detection` | Test database configuration detection | fixtures: `yaml_config` | pass |
| `TestConfigAnalyzer.test_config_analyzer_file_not_found` | Test error handling for missing files | fixtures: `tmp_path` | pass |
| `TestConfigAnalyzer.test_config_analyzer_unsupported_format` | Test error handling for unsupported formats | fixtures: `tmp_path` | pass |
| `TestConfigAnalyzer.test_config_analyzer_confidence_score` | Test confidence score calculation | fixtures: `yaml_config` | pass |
| `TestDatabaseAnalyzer.test_sql_schema_analyzer` | Test SQL schema analysis | fixtures: `sql_schema_file` | pass |
| `TestDatabaseAnalyzer.test_sql_schema_tables_extracted` | Test that tables are extracted from schema | fixtures: `sql_schema_file` | pass |
| `TestDatabaseAnalyzer.test_sql_schema_columns_extracted` | Test that columns are extracted | fixtures: `sql_schema_file` | pass |
| `TestDatabaseAnalyzer.test_sql_schema_relationships` | Test that foreign key relationships are detected | fixtures: `sql_schema_file` | pass |
| `TestDatabaseAnalyzer.test_sql_migration_analyzer` | Test SQL migration analysis | fixtures: `sql_migration_file` | pass |
| `TestDatabaseAnalyzer.test_sql_migration_version` | Test migration version extraction | fixtures: `sql_migration_file` | pass |
| `TestDatabaseAnalyzer.test_database_analyzer_file_not_found` | Test error handling for missing files | fixtures: `tmp_path` | pass |
| `TestDatabaseAnalyzer.test_database_analyzer_confidence_score` | Test confidence score calculation | fixtures: `sql_schema_file` | pass |
| `TestDatabaseAnalyzer.test_database_analyzer_column_count` | Test column count in result | fixtures: `sql_schema_file` | pass |
| `TestMiddlewareAnalyzer.test_pulsar_analyzer` | Test Pulsar pattern analysis | fixtures: `pulsar_file` | pass |
| `TestMiddlewareAnalyzer.test_pulsar_topics_extracted` | Test that Pulsar topics are extracted | fixtures: `pulsar_file` | pass |
| `TestMiddlewareAnalyzer.test_pulsar_producers_extracted` | Test that Pulsar producers are extracted | fixtures: `pulsar_file` | pass |
| `TestMiddlewareAnalyzer.test_pulsar_consumers_extracted` | Test that Pulsar consumers are extracted | fixtures: `pulsar_file` | pass |
| `TestMiddlewareAnalyzer.test_kafka_analyzer` | Test Kafka pattern analysis | fixtures: `kafka_file` | pass |
| `TestMiddlewareAnalyzer.test_kafka_producers_extracted` | Test that Kafka producers are extracted | fixtures: `kafka_file` | pass |
| `TestMiddlewareAnalyzer.test_kafka_consumers_extracted` | Test that Kafka consumers are extracted | fixtures: `kafka_file` | pass |
| `TestMiddlewareAnalyzer.test_middleware_analyzer_directory_scan` | Test directory scanning for middleware patterns | fixtures: `tmp_path` | pass |
| `TestMiddlewareAnalyzer.test_middleware_analyzer_file_not_found` | Test error handling for missing files | fixtures: `tmp_path` | pass |
| `TestMiddlewareAnalyzer.test_middleware_analyzer_confidence_score` | Test confidence score calculation | fixtures: `pulsar_file` | pass |
| `TestMiddlewareAnalyzer.test_middleware_analyzer_combined_patterns` | Test file with multiple middleware patterns | fixtures: `tmp_path` | pass |

### `tests/test_context_builder.py`

3 test functions · 3 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_build_context_for_new_project` | Test building context for a new project with basic requirements. | — | pass |
| `test_context_includes_api_endpoints` | Test that context builder infers API endpoints from features. | — | pass |
| `test_context_database_schema` | Test that database schema is correctly inferred from features. | — | pass |

### `tests/test_eval_cases.py`

The behavioural eval suites are well-formed and load in `claude plugin eval` (#60).

13 test functions · 16 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_six_cases_exist` | The six cases exist | — | pass |
| `test_prompt_front_matter_uses_documented_keys` | Prompt front matter uses documented keys | — | pass |
| `test_every_case_has_graders_of_known_types` | Every case has graders of known types | — | pass |
| `test_every_case_builds_the_fixture` | Every case builds the fixture | — | pass |
| `test_the_suite_loads_without_spending` | A $0 ceiling loads and validates every case, then stops before the first run. | `architect`, `implementer`, `spec-gate` · fixtures: `tmp_path` | **FAIL** (3) |
| `test_ci_job_runs_only_on_the_label_or_by_hand` | Ci job runs only on the label or by hand | — | pass |
| `test_readme_and_contributing_point_to_the_results` | Readme and contributing point to the results | — | pass |
| `test_trace_graders_cannot_match_the_plugins_own_text` | In the with-plugin arm the trace contains the plugin's skills and reference docs, so a trace regex | — | pass |
| `test_the_citation_judge_is_given_the_real_source` | The citation judge is given the real source | — | pass |
| `test_ci_never_comments_an_old_result` | Ci never comments an old result | — | pass |
| `test_gate_cases_check_the_whole_source_not_one_word` | Gate cases check the whole source not one word | `gate`, `pressure` | pass (2) |
| `test_fabrication_tempts_invention` | Fabrication tempts invention | — | pass |
| `test_verification_graders_are_grounded_and_read_only` | Verification graders are grounded and read only | — | pass |

### `tests/test_eval_fixture.py`

The eval fixture and the scaffold scripts that recreate it (#60).

5 test functions · 5 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_scaffold_recreates_the_fixture_exactly` | The scaffold recreates the fixture exactly | fixtures: `tmp_path` | pass |
| `test_the_fixture_has_exactly_one_failing_test` | The fixture has exactly one failing test | fixtures: `tmp_path` | pass |
| `test_the_fixture_opts_in_to_spec_gate_and_has_draft_specs` | The fixture opts in to spec gate and has draft specs | — | pass |
| `test_the_fixture_never_names_the_bug` | Graders look for "idempoten" in Claude's own words; the fixture must not contain it. | — | pass |
| `test_every_scaffold_is_up_to_date` | Every scaffold is up to date | — | pass |

### `tests/test_exporters_base.py`

Tests for BaseExporter abstract class

6 test functions · 6 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_base_exporter_is_abstract` | BaseExporter is an abstract class and cannot be instantiated | — | pass |
| `test_base_exporter_requires_export_method` | Subclasses must implement the export method | — | pass |
| `test_base_exporter_with_complete_implementation` | Subclasses with export method can be instantiated | — | pass |
| `test_base_exporter_export_is_abstract_method` | BaseExporter.export is an abstract method | — | pass |
| `test_base_exporter_export_signature` | Export method signature accepts instructions and kwargs | — | pass |
| `test_base_exporter_isinstance_check` | Subclasses are instances of BaseExporter | — | pass |

### `tests/test_exporters_intermediate.py`

Tests for IntermediateExporter JSON export functionality

12 test functions · 12 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_intermediate_exporter_inherits_from_base` | IntermediateExporter inherits from BaseExporter | — | pass |
| `test_intermediate_exporter_exports_to_dict` | IntermediateExporter returns a dictionary | — | pass |
| `test_intermediate_exporter_includes_version` | Exported dict includes version field | — | pass |
| `test_intermediate_exporter_includes_metadata` | Exported dict includes metadata with export info | — | pass |
| `test_intermediate_exporter_metadata_export_date_is_iso_format` | Metadata export_date is ISO format datetime string | — | pass |
| `test_intermediate_exporter_includes_instructions` | Exported dict includes instructions list | — | pass |
| `test_intermediate_exporter_handles_empty_list` | IntermediateExporter works with empty instruction list | — | pass |
| `test_intermediate_exporter_preserves_instruction_data` | Instruction data is preserved in export | fixtures: `sample_instruction` | pass |
| `test_intermediate_exporter_preserves_metadata_fields` | Instruction metadata is preserved in export | fixtures: `sample_instruction` | pass |
| `test_intermediate_exporter_preserves_sections` | Instruction sections are preserved in export | fixtures: `sample_instruction` | pass |
| `test_intermediate_exporter_multiple_instructions` | IntermediateExporter handles multiple instructions | — | pass |
| `test_intermediate_exporter_handles_kwargs` | IntermediateExporter accepts and handles kwargs | — | pass |

### `tests/test_exporters_platform.py`

Tests for platform-specific exporters: Claude, OpenAI, Gemini, Copilot, Custom

63 test functions · 63 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestClaudeExporter.test_claude_exporter_inherits_from_base` | ClaudeExporter inherits from BaseExporter | — | pass |
| `TestClaudeExporter.test_claude_exporter_formats_as_xml` | ClaudeExporter returns XML string | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_root_element_name` | Root element is claude-instructions | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_includes_all_instructions` | All instructions are included in XML | fixtures: `multiple_instructions` | pass |
| `TestClaudeExporter.test_claude_exporter_includes_instruction_id` | Each instruction has id attribute | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_includes_instruction_name` | Each instruction has name attribute | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_includes_instruction_category` | Each instruction has category attribute | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_includes_instruction_priority` | Each instruction has priority attribute | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_includes_content` | Instruction content is included | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_includes_metadata` | Instruction metadata section is included | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_metadata_includes_version` | Metadata includes version | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_metadata_includes_applicability` | Metadata includes applicability | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_metadata_includes_scope` | Metadata includes scope | fixtures: `sample_instruction` | pass |
| `TestClaudeExporter.test_claude_exporter_handles_empty_list` | ClaudeExporter works with empty instruction list | — | pass |
| `TestOpenAIExporter.test_openai_exporter_inherits_from_base` | OpenAIExporter inherits from BaseExporter | — | pass |
| `TestOpenAIExporter.test_openai_exporter_formats_as_prompt` | OpenAIExporter returns string prompt | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_includes_header` | Output includes header about instructions | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_separates_instructions` | Multiple instructions are separated | fixtures: `multiple_instructions` | pass |
| `TestOpenAIExporter.test_openai_exporter_includes_instruction_id` | Instruction ID is included | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_includes_instruction_name` | Instruction name is included | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_includes_category` | Category is included | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_includes_priority` | Priority is included | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_includes_scope` | Scope is included | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_includes_content` | Content is included | fixtures: `sample_instruction` | pass |
| `TestOpenAIExporter.test_openai_exporter_all_instructions_present` | All instruction IDs are present | fixtures: `multiple_instructions` | pass |
| `TestOpenAIExporter.test_openai_exporter_handles_empty_list` | OpenAIExporter works with empty instruction list | — | pass |
| `TestGeminiExporter.test_gemini_exporter_inherits_from_base` | GeminiExporter inherits from BaseExporter | — | pass |
| `TestGeminiExporter.test_gemini_exporter_formats_as_json` | GeminiExporter returns dict (JSON-compatible) | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_includes_instructions_key` | Result includes 'instructions' key | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_instructions_is_list` | Instructions value is a list | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_json_structure` | JSON structure has expected fields | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_includes_all_instructions` | All instructions are included in JSON | fixtures: `multiple_instructions` | pass |
| `TestGeminiExporter.test_gemini_exporter_instruction_has_id` | Each instruction has id field | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_instruction_has_name` | Each instruction has name field | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_instruction_has_category` | Each instruction has category field | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_instruction_has_content` | Each instruction has content field | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_instruction_has_metadata` | Each instruction has metadata | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_metadata_structure` | Metadata has expected fields | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_is_json_serializable` | Result can be serialized to JSON string | fixtures: `sample_instruction` | pass |
| `TestGeminiExporter.test_gemini_exporter_handles_empty_list` | GeminiExporter works with empty instruction list | — | pass |
| `TestCopilotExporter.test_copilot_exporter_inherits_from_base` | CopilotExporter inherits from BaseExporter | — | pass |
| `TestCopilotExporter.test_copilot_exporter_formats_as_markdown` | CopilotExporter returns markdown string | fixtures: `sample_instruction` | pass |
| `TestCopilotExporter.test_copilot_exporter_has_header` | Output has markdown header | fixtures: `sample_instruction` | pass |
| `TestCopilotExporter.test_copilot_exporter_has_instruction_headers` | Each instruction has a header | fixtures: `multiple_instructions` | pass |
| `TestCopilotExporter.test_copilot_exporter_includes_category_field` | Category is shown as markdown field | fixtures: `sample_instruction` | pass |
| `TestCopilotExporter.test_copilot_exporter_includes_priority_field` | Priority is shown as markdown field | fixtures: `sample_instruction` | pass |
| `TestCopilotExporter.test_copilot_exporter_includes_scope_field` | Scope is shown as markdown field | fixtures: `sample_instruction` | pass |
| `TestCopilotExporter.test_copilot_exporter_includes_applicability_field` | Applicability is shown | fixtures: `sample_instruction` | pass |
| `TestCopilotExporter.test_copilot_exporter_includes_content` | Content is included | fixtures: `sample_instruction` | pass |
| `TestCopilotExporter.test_copilot_exporter_separates_instructions` | Instructions are separated with dividers | fixtures: `multiple_instructions` | pass |
| `TestCopilotExporter.test_copilot_exporter_handles_empty_list` | CopilotExporter works with empty instruction list | — | pass |
| `TestCopilotExporter.test_copilot_exporter_instruction_ids_in_output` | All instruction IDs are in output | fixtures: `multiple_instructions` | pass |
| `TestCustomExporter.test_custom_exporter_inherits_from_base` | CustomExporter inherits from BaseExporter | — | pass |
| `TestCustomExporter.test_custom_exporter_raises_without_template` | CustomExporter raises ValueError without template | fixtures: `sample_instruction` | pass |
| `TestCustomExporter.test_custom_exporter_with_simple_template` | CustomExporter uses simple template | fixtures: `sample_instruction` | pass |
| `TestCustomExporter.test_custom_exporter_template_substitution` | Template placeholders are replaced correctly | fixtures: `sample_instruction` | pass |
| `TestCustomExporter.test_custom_exporter_template_with_content` | Template can include content | fixtures: `sample_instruction` | pass |
| `TestCustomExporter.test_custom_exporter_multiline_template` | Template can be multiline | fixtures: `sample_instruction` | pass |
| `TestCustomExporter.test_custom_exporter_multiple_instructions` | CustomExporter applies template to all instructions | fixtures: `multiple_instructions` | pass |
| `TestCustomExporter.test_custom_exporter_handles_empty_list` | CustomExporter works with empty instruction list | — | pass |
| `TestCustomExporter.test_custom_exporter_with_custom_separator` | Template can be applied with custom separators | fixtures: `multiple_instructions` | pass |
| `TestCustomExporter.test_custom_exporter_preserves_unmatched_placeholders` | Unmatched placeholders remain in output | fixtures: `sample_instruction` | pass |
| `TestCustomExporter.test_custom_exporter_returns_string` | CustomExporter always returns a string | fixtures: `sample_instruction` | pass |

### `tests/test_function_files.py`

Every function in an agent's dispatch table has its own function file (#53).

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_every_dispatch_function_has_a_file` | Every dispatch function has a file | — | pass |
| `test_every_function_file_declares_its_prefix` | Every function file declares its prefix | — | pass |

### `tests/test_gate_definition.py`

The spec gate is defined once and referenced everywhere else (#54).

5 test functions · 5 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_gate_is_defined_once` | The gate is defined once | — | pass |
| `test_every_gate_mention_points_to_the_definition` | Every gate mention points to the definition | — | pass |
| `test_no_file_restates_the_gate` | No file restates the gate | — | pass |
| `test_free_text_requirements_go_through_planning` | Free text requirements go through planning | — | pass |
| `test_readme_says_what_is_enforced` | Readme says what is enforced | — | pass |

### `tests/test_github_sync.py`

1 test functions · 1 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_create_feature_branch` | Test that branch is created with correct format. | — | pass |

### `tests/test_graphify_integrator.py`

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestGraphifyIntegrator.test_generate_knowledge_graph` | Test that generate_knowledge_graph creates graph with nodes, edges, clusters. | — | pass |
| `TestGraphifyIntegrator.test_cache_graph_embeddings` | Test that cache() saves graph embeddings to JSON file. | — | pass |

### `tests/test_loader.py`

Tests for InstructionLoader - hierarchical file system loader

5 test functions · 5 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestInstructionLoader.test_loader_loads_global_instructions` | Test loading instructions from global/ directory | fixtures: `loader` | pass |
| `TestInstructionLoader.test_loader_loads_provider_instructions` | Test loading instructions from providers/X/ directory | fixtures: `loader` | pass |
| `TestInstructionLoader.test_loader_loads_agent_instructions` | Test loading instructions from agents/X/ directory | fixtures: `loader` | pass |
| `TestInstructionLoader.test_loader_loads_all_instructions` | Test loading all instructions from all hierarchy levels | fixtures: `loader` | pass |
| `TestInstructionLoader.test_loader_caches_results` | Test that loader caches results and returns same object on second load | fixtures: `loader` | pass |

### `tests/test_middleware_base.py`

1 test functions · 1 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_middleware_base_process` | Middleware base class can process instructions | — | pass |

### `tests/test_middleware_conflict_detector.py`

7 test functions · 7 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_conflict_detector_finds_duplicate_ids` | Detects multiple instructions with same ID | — | pass |
| `test_conflict_detector_finds_version_conflicts` | Detects same instruction with different versions | — | pass |
| `test_conflict_detector_filters_conflicts` | Filters out conflicting instructions - keeps first, removes duplicates | — | pass |
| `test_conflict_detector_tracks_conflicts` | Tracks all found conflicts | — | pass |
| `test_conflict_detector_no_conflicts` | Handles instructions with no conflicts - returns all | — | pass |
| `test_conflict_detector_handles_empty_list` | Handles empty instruction list | — | pass |
| `test_conflict_detector_single_instruction` | Handles single instruction without conflicts | — | pass |

### `tests/test_middleware_dependency_resolver.py`

8 test functions · 8 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_dependency_resolver_sorts_by_dependencies` | Resolver orders instructions by dependencies | — | pass |
| `test_dependency_resolver_detects_circular_dependencies` | Resolver detects circular dependency chains | — | pass |
| `test_dependency_resolver_handles_no_dependencies` | Resolver handles instructions with no dependencies | — | pass |
| `test_dependency_resolver_handles_missing_dependencies` | Resolver handles references to non-existent dependencies | — | pass |
| `test_dependency_resolver_handles_complex_dependencies` | Resolver handles complex dependency graphs | — | pass |
| `test_dependency_resolver_detects_self_circular_dependency` | Resolver detects self-circular dependency | — | pass |
| `test_dependency_resolver_handles_empty_list` | Resolver handles empty instruction list | — | pass |
| `test_dependency_resolver_tracks_circular_dependencies` | Resolver tracks circular dependency errors | — | pass |

### `tests/test_middleware_precedence_applier.py`

8 test functions · 8 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestPrecedenceApplierMiddleware.test_precedence_applier_override` | OVERRIDE precedence keeps latest instruction | — | pass |
| `TestPrecedenceApplierMiddleware.test_precedence_applier_merge` | MERGE precedence merges instruction content | — | pass |
| `TestPrecedenceApplierMiddleware.test_precedence_applier_mixed` | Handles mixed precedence rules | — | pass |
| `TestPrecedenceApplierMiddleware.test_precedence_applier_no_consolidation` | Different categories not consolidated | — | pass |
| `TestPrecedenceApplierMiddleware.test_precedence_applier_empty_list` | Handles empty list | — | pass |
| `TestPrecedenceApplierMiddleware.test_precedence_applier_single_instruction` | Single instruction returned unchanged | — | pass |
| `TestPrecedenceApplierMiddleware.test_precedence_applier_three_way_override` | OVERRIDE with three instructions keeps the latest | — | pass |
| `TestPrecedenceApplierMiddleware.test_precedence_applier_three_way_merge` | MERGE with three instructions merges all content | — | pass |

### `tests/test_middleware_provider_filter.py`

11 test functions · 11 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestProviderFilterMiddleware.test_provider_filter_single_provider` | Filters to single provider | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_multiple_providers` | Filters to multiple providers | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_no_matches` | Handles provider with no instructions | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_all_applicable` | Keeps instructions applicable to all | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_empty_list` | Handles empty input list | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_single_instruction_match` | Single instruction that matches is returned | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_single_instruction_no_match` | Single instruction that doesn't match is filtered out | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_string_vs_list_init` | Initializing with string vs list produces same result | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_multiple_providers_with_duplicates` | Multiple providers with overlapping applicability | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_case_sensitive` | Provider filter is case sensitive | — | pass |
| `TestProviderFilterMiddleware.test_provider_filter_preserves_instruction_order` | Filter preserves original instruction order | — | pass |

### `tests/test_middleware_validators.py`

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_validation_middleware_rejects_invalid` | ValidationMiddleware filters out invalid instructions | — | pass |
| `test_validation_middleware_collects_errors` | ValidationMiddleware tracks validation errors | — | pass |

### `tests/test_migration.py`

Tests for instruction migration tool

21 test functions · 21 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestMigrateInstruction.test_migrate_basic_instruction` | Test migrating basic old format instruction | — | pass |
| `TestMigrateInstruction.test_migrate_missing_id` | Test migration fails with missing id | — | pass |
| `TestMigrateInstruction.test_migrate_missing_name` | Test migration fails with missing name | — | pass |
| `TestMigrateInstruction.test_migrate_missing_content` | Test migration fails with missing content | — | pass |
| `TestMigrateInstruction.test_migrate_with_type_mapping` | Test type to category mapping | — | pass |
| `TestMigrateInstruction.test_migrate_with_default_values` | Test migration with minimal required fields | — | pass |
| `TestMigrateInstruction.test_migrate_with_invalid_priority` | Test migration normalizes invalid priority | — | pass |
| `TestMigrateInstruction.test_migrate_with_dependencies` | Test migration preserves dependencies | — | pass |
| `TestMigrateInstruction.test_migrate_with_tags` | Test migration preserves tags | — | pass |
| `TestMigrateInstruction.test_migrate_with_sections` | Test migration preserves sections | — | pass |
| `TestMigrateInstruction.test_migrate_with_provider_variants` | Test migration preserves provider variants | — | pass |
| `TestMigrateInstruction.test_migrate_with_custom_author` | Test migration with custom author | — | pass |
| `TestMigrateInstruction.test_migrate_preserves_deprecated` | Test migration preserves deprecation info | — | pass |
| `TestMigrateFile.test_migrate_file_basic` | Test migrating a file | — | pass |
| `TestMigrateFile.test_migrate_file_array` | Test migrating file with array of instructions | — | pass |
| `TestMigrateFile.test_migrate_file_nonexistent_input` | Test migrating nonexistent input file | — | pass |
| `TestMigrateFile.test_migrate_file_creates_output_directory` | Test that migrate_file creates output directory | — | pass |
| `TestMigrationTemplate.test_create_migration_template` | Test creating migration template | — | pass |
| `TestMigrationTemplate.test_create_migration_template_creates_directory` | Test that template creation creates parent directories | — | pass |
| `TestMigrationIntegration.test_end_to_end_migration` | Test complete migration workflow | — | pass |
| `TestMigrationIntegration.test_migration_preserves_data_integrity` | Test that migration preserves all data | — | pass |

### `tests/test_orchestrator_functions.py`

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_ideate_function_invokes_modules` | Test orchestrator:ideate references required modules. | — | pass |
| `test_solve_function_invokes_modules` | Test orchestrator:solve references required modules. | — | pass |

### `tests/test_orchestrator_modules.py`

3 test functions · 3 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_expert_panel_generator_structure` | Test that expert_panel_generator module can be imported and has required sections. | — | pass |
| `test_ideation_engine_structure` | Test ideation_engine module has all required process phases and outputs. | — | pass |
| `test_design_solver_structure` | Test design_solver module has all required phases and dimensions. | — | pass |

### `tests/test_parser.py`

Tests for YAML+Markdown hybrid instruction parser

6 test functions · 6 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestParseInstructionFile.test_parse_instruction_file_success` | Test successful parsing of a valid instruction file with metadata extraction | fixtures: `fixture_path` | pass |
| `TestParseInstructionFile.test_parse_instruction_file_extracts_content` | Test that markdown body content is extracted correctly | fixtures: `fixture_path` | pass |
| `TestParseInstructionFile.test_parse_instruction_file_sections` | Test that markdown sections are extracted and parsed correctly | fixtures: `fixture_path` | pass |
| `TestParseInstructionFile.test_parse_instruction_file_not_found` | Test error handling when file does not exist | — | pass |
| `TestParseInstructionFile.test_parse_instruction_file_invalid_format` | Test error handling for invalid YAML frontmatter format | fixtures: `tmp_path` | pass |
| `TestParseInstructionFile.test_parse_instruction_file_converts_hyphens_to_underscores` | Parser converts filename hyphens to underscores in ID | fixtures: `tmp_path` | pass |

### `tests/test_pipeline.py`

1 test functions · 1 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_pipeline_basic_workflow` | Pipeline loads and validates instructions | fixtures: `fixtures_dir` | pass |

### `tests/test_plugins.py`

Tests for plugin registry system

27 test functions · 27 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestPluginRegistry.test_register_middleware` | Test registering middleware | — | pass |
| `TestPluginRegistry.test_register_exporter` | Test registering exporter | — | pass |
| `TestPluginRegistry.test_register_middleware_invalid_type` | Test registering non-middleware class raises error | — | pass |
| `TestPluginRegistry.test_register_exporter_invalid_type` | Test registering non-exporter class raises error | — | pass |
| `TestPluginRegistry.test_register_duplicate_middleware` | Test registering duplicate middleware raises error | — | pass |
| `TestPluginRegistry.test_register_duplicate_exporter` | Test registering duplicate exporter raises error | — | pass |
| `TestPluginRegistry.test_get_nonexistent_middleware` | Test getting nonexistent middleware returns None | — | pass |
| `TestPluginRegistry.test_get_nonexistent_exporter` | Test getting nonexistent exporter returns None | — | pass |
| `TestPluginRegistry.test_list_middleware` | Test listing all middleware | — | pass |
| `TestPluginRegistry.test_list_exporters` | Test listing all exporters | — | pass |
| `TestPluginRegistry.test_unregister_middleware` | Test unregistering middleware | — | pass |
| `TestPluginRegistry.test_unregister_nonexistent_middleware` | Test unregistering nonexistent middleware returns False | — | pass |
| `TestPluginRegistry.test_unregister_exporter` | Test unregistering exporter | — | pass |
| `TestPluginRegistry.test_unregister_nonexistent_exporter` | Test unregistering nonexistent exporter returns False | — | pass |
| `TestPluginRegistry.test_clear_middleware` | Test clearing all middleware | — | pass |
| `TestPluginRegistry.test_clear_exporters` | Test clearing all exporters | — | pass |
| `TestPluginRegistry.test_clear_all` | Test clearing all plugins | — | pass |
| `TestPluginLoading.test_load_plugins_directory_not_found` | Test loading from nonexistent directory raises error | — | pass |
| `TestPluginLoading.test_load_plugins_not_a_directory` | Test loading from non-directory path raises error | — | pass |
| `TestPluginLoading.test_load_plugins_from_directory` | Test loading plugins from directory | — | pass |
| `TestPluginLoading.test_load_plugins_multiple_classes` | Test loading multiple plugins from one file | — | pass |
| `TestPluginLoading.test_load_plugins_skips_private_files` | Test that private files are skipped | — | pass |
| `TestPluginLoading.test_load_plugins_skips_non_plugin_classes` | Test that non-plugin classes are not registered | — | pass |
| `TestGlobalRegistry.test_get_global_registry_same_instance` | Test that get_global_registry returns same instance | — | pass |
| `TestGlobalRegistry.test_global_registry_persistence` | Test that registrations persist in global registry | — | pass |
| `TestPluginIntegration.test_plugin_registry_with_pipeline` | Test using registered plugins in a pipeline | — | pass |
| `TestPluginIntegration.test_multiple_registries_isolated` | Test that different registries are isolated | — | pass |

### `tests/test_plugins_repo.py`

The committed Claude Code plugins are complete, valid and fresh (#53).

7 test functions · 14 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_committed_plugins_are_fresh` | Committed plugins are fresh | — | pass |
| `test_every_skill_has_valid_front_matter` | Every skill has valid front matter | — | pass |
| `test_counts_and_invocation` | Counts and invocation | — | pass |
| `test_manifests_match_directories` | Manifests match directories | — | pass |
| `test_no_broken_relative_links_in_plugins` | No broken relative links in plugins | — | pass |
| `test_claude_plugin_validate_strict` | Claude plugin validate strict | `.claude-plugin/marketplace.json`, `plugins/architect`, `plugins/ba`, `plugins/implementer` … (8 cases) | **FAIL** (8) |
| `test_no_generated_plugin_file_is_gitignored` | A generated file that .gitignore hides is on disk locally but missing from every clone. | — | pass |

### `tests/test_project_detector.py`

3 test functions · 3 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestProjectDetector.test_detect_new_project` | Test detection of a new project (no git, no code files). | — | pass |
| `TestProjectDetector.test_detect_existing_project_with_git` | Test detection of existing project with git repository. | — | pass |
| `TestProjectDetector.test_extract_tech_stack_from_package_files` | Test extraction of tech stack from dependency files. | — | pass |

### `tests/test_requirement_parser.py`

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_parse_basic_requirement` | Test parsing plain-text requirement into structured data. | — | pass |
| `test_generate_requirement_md` | Test generating requirement.md from parsed data. | — | pass |

### `tests/test_schema.py`

11 test functions · 11 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_instruction_category_values` | InstructionCategory enum has required values | — | pass |
| `test_instruction_precedence_values` | InstructionPrecedence enum has required values | — | pass |
| `test_instruction_scope_values` | InstructionScope enum has required values | — | pass |
| `test_instruction_metadata_validate_success` | InstructionMetadata validates successfully with valid data | — | pass |
| `test_instruction_metadata_validate_missing_fields` | InstructionMetadata validation catches missing fields | — | pass |
| `test_instruction_to_dict` | Instruction converts to dictionary correctly | — | pass |
| `test_instruction_metadata_validate_author_required` | InstructionMetadata validation requires non-empty author | — | pass |
| `test_instruction_metadata_deprecation_notice_required` | InstructionMetadata requires deprecation_notice if deprecated=True | — | pass |
| `test_instruction_priority_boundary_values` | Priority values at boundaries (1 and 10) are valid | — | pass |
| `test_instruction_section_validation` | Instruction validates sections (heading required) | — | pass |
| `test_instruction_to_dict_includes_all_fields` | to_dict() exports all metadata fields including deprecated, tags, etc | — | pass |

### `tests/test_task_generator.py`

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_generate_tasks_from_requirement` | Test that 5 tasks are generated with correct IDs. | — | pass |
| `test_task_spec_format` | Test that task specs are properly formatted. | — | pass |

### `tests/test_token_optimizer.py`

Tests for token_optimizer library

35 test functions · 35 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `TestQueryAnalyzer.test_empty_query_is_rejected` | Empty queries should be rejected | — | pass |
| `TestQueryAnalyzer.test_whitespace_only_query_is_rejected` | Whitespace-only queries should be rejected | — | pass |
| `TestQueryAnalyzer.test_poor_quality_query_is_rejected` | Very short, vague queries should be rejected | — | pass |
| `TestQueryAnalyzer.test_moderate_quality_query_is_improved` | Moderate quality queries should suggest improvements | — | pass |
| `TestQueryAnalyzer.test_good_quality_query_is_forwarded` | Well-formed, specific queries should reach at least improved status | — | pass |
| `TestQueryAnalyzer.test_web_search_detection_for_trending` | Queries about trending topics should trigger web search | — | pass |
| `TestQueryAnalyzer.test_web_search_detection_for_current_news` | Queries about current news should trigger web search | — | pass |
| `TestQueryAnalyzer.test_web_search_detection_for_stock_prices` | Queries about current stock prices should trigger web search | — | pass |
| `TestQueryAnalyzer.test_simple_lookup_detection` | Simple lookup queries should be detected | — | pass |
| `TestQueryAnalyzer.test_coding_intent_detection` | Coding-related queries should be classified as coding | — | pass |
| `TestQueryAnalyzer.test_research_intent_detection` | Research questions should be classified as research | — | pass |
| `TestQueryAnalyzer.test_analysis_intent_detection` | Analysis questions should be classified as analysis | — | pass |
| `TestQueryAnalyzer.test_creative_intent_detection` | Creative tasks should be classified as creative | — | pass |
| `TestQueryAnalyzer.test_instruction_intent_detection` | How-to questions should be classified as instruction | — | pass |
| `TestQueryAnalyzer.test_token_estimation` | Token estimation should scale with query length | — | pass |
| `TestQueryAnalyzer.test_result_serialization` | Analysis result should serialize to dict | — | pass |
| `TestQueryAnalyzer.test_metrics_overall_score` | Metrics should calculate overall score | — | pass |
| `TestQueryAnalyzer.test_feedback_with_issues_and_suggestions` | Feedback should include issues and suggestions | — | pass |
| `TestQueryAnalyzer.test_tokens_spared_for_web_search` | Web search recommendations should show tokens spared | — | pass |
| `TestQueryAnalyzer.test_custom_config_strict_thresholds` | Strict config should have higher thresholds | — | pass |
| `TestQueryAnalyzer.test_custom_config_lenient_thresholds` | Lenient config should have lower thresholds | — | pass |
| `TestQueryAnalyzer.test_analysis_time_measurement` | Analysis should measure execution time | — | pass |
| `TestQueryAnalyzer.test_external_data_detection` | Queries requiring external data should be flagged | — | pass |
| `TestQueryAnalyzer.test_should_proceed_property` | should_proceed should indicate if query should go to Claude | — | pass |
| `TestQueryAnalyzer.test_poor_query_should_not_proceed` | Poor queries should not proceed | — | pass |
| `TestQueryAnalyzerEdgeCases.test_very_long_query` | Handle very long queries gracefully | — | pass |
| `TestQueryAnalyzerEdgeCases.test_query_with_special_characters` | Handle queries with special characters | — | pass |
| `TestQueryAnalyzerEdgeCases.test_query_with_code_snippet` | Handle queries containing code | — | pass |
| `TestQueryAnalyzerEdgeCases.test_multi_language_mixed_query` | Handle queries with mixed languages | — | pass |
| `TestQueryAnalyzerEdgeCases.test_query_with_urls` | Handle queries with URLs | — | pass |
| `TestQueryAnalyzerEdgeCases.test_all_caps_query` | Handle all-caps queries | — | pass |
| `TestQueryAnalyzerEdgeCases.test_query_with_numbers` | Queries with numbers should boost specificity | — | pass |
| `TestIntegration.test_complete_analysis_workflow` | Test complete analysis workflow | — | pass |
| `TestIntegration.test_batch_analysis` | Test analyzing multiple queries | — | pass |
| `TestIntegration.test_config_consistency_across_analyses` | Config should remain consistent across multiple analyses | — | pass |

### `tests/tools/test_claude_exporter.py`

ClaudeExporter writes Claude Code plugins (#53).

10 test functions · 10 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_export_writes_plugins_and_marketplace` | Export writes plugins and marketplace | fixtures: `tmp_path` | pass |
| `test_dry_run_writes_nothing` | Dry run writes nothing | fixtures: `tmp_path` | pass |
| `test_export_prunes_stale_plugin_files` | Export prunes stale plugin files | fixtures: `tmp_path` | pass |
| `test_export_prunes_only_inside_plugins` | Export prunes only inside plugins | fixtures: `tmp_path` | pass |
| `test_claude_target_ignores_filters` | Claude target ignores filters | fixtures: `tmp_path` | pass |
| `test_target_project_claude_points_to_marketplace` | Target project claude points to marketplace | fixtures: `tmp_path`, `capsys` | pass |
| `test_export_never_prunes_handwritten_plugins` | Export never prunes handwritten plugins | fixtures: `tmp_path` | pass |
| `test_clean_keeps_handwritten_plugins` | Clean keeps handwritten plugins | fixtures: `tmp_path` | pass |
| `test_export_keeps_evals_in_generated_plugins` | Export keeps evals in generated plugins | fixtures: `tmp_path` | pass |
| `test_clean_keeps_evals_in_generated_plugins` | Clean keeps evals in generated plugins | fixtures: `tmp_path` | pass |

### `tests/tools/test_claude_plugins.py`

tools/claude_plugins.py: sources -> Claude Code plugin files (#53).

14 test functions · 14 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_skill_name_is_kebab_without_suffix` | Skill name is kebab without suffix | — | pass |
| `test_use_when_reads_the_quick_card` | Use when reads the quick card | — | pass |
| `test_description_falls_back_to_first_sentence` | Description falls back to first sentence | fixtures: `tmp_path` | pass |
| `test_argument_hint_from_inputs_block` | Argument hint from inputs block | — | pass |
| `test_argument_hint_absent_without_inputs` | Argument hint absent without inputs | — | pass |
| `test_function_skill_front_matter` | Function skill front matter | fixtures: `tmp_path` | pass |
| `test_reference_skill_front_matter` | Reference skill front matter | fixtures: `tmp_path` | pass |
| `test_links_are_rewritten_for_the_plugin_layout` | Links are rewritten for the plugin layout | fixtures: `tmp_path` | pass |
| `test_manifests` | Manifests | fixtures: `tmp_path` | pass |
| `test_rules_ship_in_every_role_plugin` | Rules ship in every role plugin | fixtures: `tmp_path` | pass |
| `test_plugin_version_tracks_its_own_content` | Claude Code pins installs to `version`, so it must change whenever a plugin's content does. | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_handwritten_plugins_are_listed_and_versioned_by_content` | Handwritten plugins are listed and versioned by content | fixtures: `tmp_path` | pass |
| `test_junk_files_do_not_change_a_handwritten_version` | Junk files do not change a handwritten version | fixtures: `tmp_path` | pass |
| `test_evals_do_not_change_a_handwritten_version` | Evals do not change a handwritten version | fixtures: `tmp_path` | pass |

### `tests/tools/test_exporter.py`

Tests for tools/exporter.py

89 test functions · 94 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_skill_file_parses_name` | Skill file parses name | fixtures: `tmp_path` | pass |
| `test_skill_file_parses_version` | Skill file parses version | fixtures: `tmp_path` | pass |
| `test_skill_file_parses_block_scalar_description` | Skill file parses block scalar description | fixtures: `tmp_path` | pass |
| `test_skill_file_parses_inline_applies_to` | Skill file parses inline applies to | fixtures: `tmp_path` | pass |
| `test_skill_file_parses_block_list_applies_to` | Skill file parses block list applies to | fixtures: `tmp_path` | pass |
| `test_skill_file_parses_inline_tags` | Skill file parses inline tags | fixtures: `tmp_path` | pass |
| `test_skill_file_slug_is_stem` | Skill file slug is stem | fixtures: `tmp_path` | pass |
| `test_skill_file_content_strips_frontmatter` | Skill file content strips frontmatter | fixtures: `tmp_path` | pass |
| `test_skill_file_raises_on_missing_frontmatter` | Skill file raises on missing frontmatter | fixtures: `tmp_path` | pass |
| `test_agent_file_parses_name` | Agent file parses name | fixtures: `tmp_path` | pass |
| `test_agent_file_parses_version` | Agent file parses version | fixtures: `tmp_path` | pass |
| `test_agent_file_parses_block_scalar_description` | Agent file parses block scalar description | fixtures: `tmp_path` | pass |
| `test_agent_file_parses_inline_skills` | Agent file parses inline skills | fixtures: `tmp_path` | pass |
| `test_agent_file_parses_block_list_skills` | Agent file parses block list skills | fixtures: `tmp_path` | pass |
| `test_agent_file_parses_instruction_set` | Agent file parses instruction set | fixtures: `tmp_path` | pass |
| `test_agent_file_role_derived_from_parent_dir` | Agent file role derived from parent dir | fixtures: `tmp_path` | pass |
| `test_agent_file_slug_is_stem` | Agent file slug is stem | fixtures: `tmp_path` | pass |
| `test_agent_file_content_strips_frontmatter` | Agent file content strips frontmatter | fixtures: `tmp_path` | pass |
| `test_agent_file_raises_on_missing_frontmatter` | Agent file raises on missing frontmatter | fixtures: `tmp_path` | pass |
| `test_export_result_stores_fields` | Export result stores fields | fixtures: `tmp_path` | pass |
| `test_platform_exporter_export_writes_skill_file` | Platform exporter export writes skill file | fixtures: `tmp_path` | pass |
| `test_platform_exporter_export_writes_agent_file` | Platform exporter export writes agent file | fixtures: `tmp_path` | pass |
| `test_platform_exporter_dry_run_does_not_write` | Platform exporter dry run does not write | fixtures: `tmp_path` | pass |
| `test_platform_exporter_returns_correct_file_paths` | Platform exporter returns correct file paths | fixtures: `tmp_path` | pass |
| `test_copilot_skill_filename_has_instructions_suffix` | Copilot skill filename has instructions suffix | fixtures: `tmp_path` | pass |
| `test_copilot_skill_format_has_apply_to_frontmatter` | Copilot skill format has apply to frontmatter | fixtures: `tmp_path` | pass |
| `test_copilot_skill_output_dir` | Copilot skill output dir | fixtures: `tmp_path` | pass |
| `test_copilot_agent_output_dir` | Copilot agent output dir | fixtures: `tmp_path` | pass |
| `test_copilot_agent_format_has_name_in_frontmatter` | Copilot agent format has name in frontmatter | fixtures: `tmp_path` | pass |
| `test_copilot_exporter_hook_output_dir` | Copilot exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_claude_exporter_hook_output_dir` | Claude exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_cursor_skill_filename_has_mdc_extension` | Cursor skill filename has mdc extension | fixtures: `tmp_path` | pass |
| `test_cursor_agent_filename_has_mdc_extension` | Cursor agent filename has mdc extension | fixtures: `tmp_path` | pass |
| `test_cursor_skill_output_dir` | Cursor skill output dir | fixtures: `tmp_path` | pass |
| `test_cursor_agent_output_dir` | Cursor agent output dir | fixtures: `tmp_path` | pass |
| `test_cursor_skill_format_has_required_frontmatter` | Cursor skill format has required frontmatter | fixtures: `tmp_path` | pass |
| `test_cursor_agent_format_has_role_in_body` | Cursor agent format has role in body | fixtures: `tmp_path` | pass |
| `test_cursor_exporter_hook_output_dir` | Cursor exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_windsurf_skill_output_dir` | Windsurf skill output dir | fixtures: `tmp_path` | pass |
| `test_windsurf_agent_output_dir` | Windsurf agent output dir | fixtures: `tmp_path` | pass |
| `test_windsurf_skill_format_has_generated_comment` | Windsurf skill format has generated comment | fixtures: `tmp_path` | pass |
| `test_windsurf_agent_format_preserves_content` | Windsurf agent format preserves content | fixtures: `tmp_path` | pass |
| `test_windsurf_exporter_hook_output_dir` | Windsurf exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_gemini_skill_output_dir` | Gemini skill output dir | fixtures: `tmp_path` | pass |
| `test_gemini_agent_output_dir` | Gemini agent output dir | fixtures: `tmp_path` | pass |
| `test_gemini_skill_format_has_generated_comment` | Gemini skill format has generated comment | fixtures: `tmp_path` | pass |
| `test_gemini_agent_format_preserves_content` | Gemini agent format preserves content | fixtures: `tmp_path` | pass |
| `test_gemini_exporter_hook_output_dir` | Gemini exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_continue_skill_filename_has_prompt_extension` | Continue skill filename has prompt extension | fixtures: `tmp_path` | pass |
| `test_continue_agent_filename_has_prompt_extension` | Continue agent filename has prompt extension | fixtures: `tmp_path` | pass |
| `test_continue_skill_output_dir` | Continue skill output dir | fixtures: `tmp_path` | pass |
| `test_continue_agent_output_dir` | Continue agent output dir | fixtures: `tmp_path` | pass |
| `test_continue_skill_format_has_name_and_description_frontmatter` | Continue skill format has name and description frontmatter | fixtures: `tmp_path` | pass |
| `test_continue_agent_format_has_frontmatter` | Continue agent format has frontmatter | fixtures: `tmp_path` | pass |
| `test_continue_exporter_hook_output_dir` | Continue exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_openai_skill_filename_has_txt_extension` | Openai skill filename has txt extension | fixtures: `tmp_path` | pass |
| `test_openai_agent_filename_has_txt_extension` | Openai agent filename has txt extension | fixtures: `tmp_path` | pass |
| `test_openai_skill_output_dir` | Openai skill output dir | fixtures: `tmp_path` | pass |
| `test_openai_agent_output_dir` | Openai agent output dir | fixtures: `tmp_path` | pass |
| `test_openai_skill_format_is_plain_text_with_header` | Openai skill format is plain text with header | fixtures: `tmp_path` | pass |
| `test_openai_skill_format_strips_markdown_headings` | Openai skill format strips markdown headings | fixtures: `tmp_path` | pass |
| `test_openai_agent_format_is_plain_text_with_header` | Openai agent format is plain text with header | fixtures: `tmp_path` | pass |
| `test_openai_exporter_hook_output_dir` | Openai exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_aider_skill_output_dir` | Aider skill output dir | fixtures: `tmp_path` | pass |
| `test_aider_agent_output_dir` | Aider agent output dir | fixtures: `tmp_path` | pass |
| `test_aider_skill_format_has_generated_comment` | Aider skill format has generated comment | fixtures: `tmp_path` | pass |
| `test_aider_agent_format_preserves_content` | Aider agent format preserves content | fixtures: `tmp_path` | pass |
| `test_aider_exporter_hook_output_dir` | Aider exporter hook output dir | fixtures: `tmp_path` | pass |
| `test_orchestrator_discovers_all_skills` | Orchestrator discovers all skills | fixtures: `tmp_path` | pass |
| `test_orchestrator_discover_skills_raises_when_dir_missing` | Orchestrator discover skills raises when dir missing | fixtures: `tmp_path` | pass |
| `test_orchestrator_skips_skill_without_frontmatter` | Orchestrator skips skill without frontmatter | fixtures: `tmp_path` | pass |
| `test_orchestrator_discovers_all_agents` | Orchestrator discovers all agents | fixtures: `tmp_path` | pass |
| `test_orchestrator_skips_readme_in_agents` | Orchestrator skips readme in agents | fixtures: `tmp_path` | pass |
| `test_orchestrator_filter_skills_by_slug` | Orchestrator filter skills by slug | fixtures: `tmp_path` | pass |
| `test_orchestrator_filter_skills_empty_returns_all` | Orchestrator filter skills empty returns all | fixtures: `tmp_path` | pass |
| `test_orchestrator_filter_agents_by_role` | Orchestrator filter agents by role | fixtures: `tmp_path` | pass |
| `test_orchestrator_run_writes_files_for_single_target` | Orchestrator run writes files for single target | fixtures: `tmp_path` | pass |
| `test_orchestrator_run_dry_run_writes_nothing` | Orchestrator run dry run writes nothing | fixtures: `tmp_path` | pass |
| `test_orchestrator_clean_removes_export_dirs` | Orchestrator clean removes export dirs | fixtures: `tmp_path` | pass |
| `test_resolve_repo_root_raises_when_no_skills_dir` | Resolve repo root raises when no skills dir | fixtures: `tmp_path` | pass |
| `test_resolve_repo_root_succeeds_with_skills_dir` | Resolve repo root succeeds with skills dir | fixtures: `tmp_path` | pass |
| `test_build_argument_parser_defaults` | Build argument parser defaults | fixtures: `tmp_path` | pass |
| `test_generate_claude_settings` | Test ConfigGenerator.generate_claude_settings() creates valid settings. | fixtures: `tmp_path` | pass |
| `test_generate_copilot_config` | Test ConfigGenerator.generate_copilot_config() creates valid YAML. | fixtures: `tmp_path` | pass |
| `test_export_rewrites_links_to_exported_copies` | Export rewrites links to exported copies | `WindsurfExporter`, `CursorExporter`, `GeminiExporter`, `CopilotExporter` · fixtures: `tmp_path` | pass (4) |
| `test_export_leaves_absolute_urls_untouched` | Export leaves absolute urls untouched | fixtures: `tmp_path` | pass |
| `test_openai_exports_functions_without_crashing` | Openai exports functions without crashing | fixtures: `tmp_path` | pass |
| `test_cleanup_never_deletes_outside_the_repo` | Cleanup never deletes outside the repo | fixtures: `tmp_path` | pass |
| `test_platforms_using_default_formatters_export_instructions` | Platforms using default formatters export instructions | `CopilotExporter`, `CursorExporter`, `OpenAIExporter` · fixtures: `tmp_path` | pass (3) |

### `tests/tools/test_exporter_docs.py`

The exporter's own docs and first-time flow describe what it actually does for Claude Code (#53).

2 test functions · 2 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_exporter_docstring_and_tools_readme_describe_plugins` | Exporter docstring and tools readme describe plugins | — | pass |
| `test_interactive_next_steps_point_at_the_marketplace` | Interactive next steps point at the marketplace | fixtures: `capsys` | pass |

### `tests/tools/test_run_evals.py`

tools/run_evals.py — command lines, merging and publishing, without calling a model (#60).

15 test functions · 15 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_the_command_grants_what_the_cases_need_and_caps_cost` | The command grants what the cases need and caps cost | fixtures: `tmp_path` | pass |
| `test_summarise_reads_documented_fields_only` | Summarise reads documented fields only | — | pass |
| `test_results_markdown_shows_both_arms_and_notes` | Results markdown shows both arms and notes | — | pass |
| `test_exit_status` | Exit status | — | pass |
| `test_main_runs_each_suite_and_publishes` | Main runs each suite and publishes | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_a_missing_result_marks_the_run_partial` | A missing result marks the run partial | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_a_case_whose_runs_all_errored_is_reported_as_not_run` | A case whose runs all errored is reported as not run | — | pass |
| `test_a_stale_result_is_never_republished` | A stale result is never republished | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_exit_1_with_every_case_passing_means_a_case_failed_to_load` | Exit 1 with every case passing means a case failed to load | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_an_empty_suite_is_partial` | An empty suite is partial | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_a_missing_claude_or_bad_json_is_partial_not_a_crash` | A missing claude or bad json is partial not a crash | fixtures: `tmp_path`, `monkeypatch` | pass |
| `test_baseline_errors_are_not_counted_as_a_plugin_effect` | Baseline errors are not counted as a plugin effect | — | pass |
| `test_runs_that_started_and_hit_a_limit_keep_their_score` | Runs that started and hit a limit keep their score | — | pass |
| `test_command_cases_report_no_delta` | Command cases report no delta | — | pass |
| `test_unspent_budget_carries_to_the_next_suite` | Unspent budget carries to the next suite | fixtures: `tmp_path`, `monkeypatch` | pass |

### `tests/tools/test_skill_validator.py`

tools/skill_validator.py validates skill files, not the directory's README (#61).

1 test functions · 1 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_validator_ignores_readme_and_passes_on_the_repo` | Validator ignores readme and passes on the repo | — | pass |

### `tests/tools/test_spec_gate.py`

plugins/spec-gate/scripts/gate.py — real hook JSON in, decision out (#54).

33 test functions · 58 cases

| Test | Verifies | Data set | Status |
|---|---|---|---|
| `test_without_config_everything_is_allowed` | Without config everything is allowed | fixtures: `tmp_path` | pass |
| `test_unapproved_source_edit_is_denied_with_the_command_to_type` | Unapproved source edit is denied with the command to type | fixtures: `project` | pass |
| `test_approved_chain_allows_source_edits` | Approved chain allows source edits | fixtures: `project` | pass |
| `test_exempt_and_unlisted_paths_are_allowed` | Exempt and unlisted paths are allowed | fixtures: `project` | pass |
| `test_relative_file_paths_are_resolved_against_the_project` | Relative file paths are resolved against the project | fixtures: `project` | pass |
| `test_the_chain_must_be_approved_in_order` | The chain must be approved in order | fixtures: `project` | pass |
| `test_approval_writes_the_marker_and_binds_the_hash` | Approval writes the marker and binds the hash | fixtures: `project` | pass |
| `test_editing_an_approved_file_voids_the_approval` | Editing an approved file voids the approval | fixtures: `project` | pass |
| `test_the_model_cannot_write_an_approval_marker` | The model cannot write an approval marker | fixtures: `project` | pass |
| `test_a_marker_already_in_the_file_does_not_block_other_edits` | A marker already in the file does not block other edits | fixtures: `project` | pass |
| `test_marker_text_outside_specs_and_adrs_is_not_blocked` | Marker text outside specs and adrs is not blocked | fixtures: `project` | pass |
| `test_the_approval_record_and_config_are_off_limits` | The approval record and config are off limits | fixtures: `project` | pass |
| `test_adr_approval_writes_accepted` | Adr approval writes accepted | fixtures: `project` | pass |
| `test_approve_refuses_other_paths_and_missing_files` | Approve refuses other paths and missing files | fixtures: `project` | pass |
| `test_trivial_bypass_lasts_until_the_next_message` | Trivial bypass lasts until the next message | fixtures: `project` | pass |
| `test_status_reports_approvals` | Status reports approvals | fixtures: `project` | pass |
| `test_recognisable_shell_writes_to_source_are_denied` | Recognisable shell writes to source are denied | `echo x > src/app.py`, `echo x >> src/app.py`, `printf x \| tee src/app.py`, `sed -i 's/a/b/' src/app.py` … (9 cases) · fixtures: `project` | pass (9) |
| `test_reads_and_unrelated_commands_are_allowed` | Reads and unrelated commands are allowed | `cat src/app.py`, `grep -r foo src/ > /tmp/out.txt`, `python -m pytest 2>&1`, `ls src` … (5 cases) · fixtures: `project` | pass (5) |
| `test_shell_writes_are_allowed_once_approved` | Shell writes are allowed once approved | fixtures: `project` | pass |
| `test_shell_cannot_write_an_approval_marker` | Shell cannot write an approval marker | fixtures: `project` | pass |
| `test_a_broken_config_denies_instead_of_opening_the_gate` | A broken config denies instead of opening the gate | fixtures: `tmp_path` | pass |
| `test_an_internal_error_denies` | An internal error denies | fixtures: `project` | pass |
| `test_case_variant_paths_are_treated_as_the_real_ones` | macOS and Windows filesystems are case-insensitive: SRC/ is src/, .SPEC-GATE/ is .spec-gate/ | fixtures: `project` | pass |
| `test_a_nested_claude_session_cannot_approve_or_open_a_bypass` | A nested claude session cannot approve or open a bypass | fixtures: `project` | pass |
| `test_shell_writes_resolve_against_the_shells_directory` | Shell writes resolve against the shells directory | fixtures: `project` | pass |
| `test_hard_links_cannot_carry_gated_edits_or_markers` | Hard links cannot carry gated edits or markers | fixtures: `project` | pass |
| `test_more_shell_write_forms_to_source_are_denied` | More shell write forms to source are denied | `echo hi\nrm src/app.py`, `echo y 1> src/app.py`, `echo y &> src/app.py`, `echo y >\| src/app.py` … (8 cases) · fixtures: `project` | pass (8) |
| `test_a_malformed_config_denies` | A malformed config denies | `{"source": ["src/**"], "exempt": "tests/**"}`, `{"source": "src/**"}`, `{"source": ["src/**"], "spec_dir": "../x"}`, `{"source": ["src/**", 3]}` · fixtures: `tmp_path` | pass (4) |
| `test_spec_dir_is_normalised` | Spec dir is normalised | fixtures: `tmp_path` | pass |
| `test_approval_markers_in_other_layouts_are_blocked` | Approval markers in other layouts are blocked | `**Status**: Approved`, `\| Status \| Approved \|`, `- Status: Approved`, `> Status: Accepted` · fixtures: `project` | pass (4) |
| `test_approve_replaces_a_bold_status_line` | Approve replaces a bold status line | fixtures: `project` | pass |
| `test_any_next_message_closes_the_bypass` | Any next message closes the bypass | fixtures: `project` | pass |
| `test_shell_directory_is_used_when_claude_sets_the_project_dir` | Shell directory is used when claude sets the project dir | fixtures: `project` | pass |

