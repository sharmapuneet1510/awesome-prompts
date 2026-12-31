# Credits

## Content Inspired by External Sources

The following files were **inspired by** ideas and personas found in [ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts) (GPL-3.0 License, curated by ai-boost). Content was **rewritten from scratch** in this repo's own voice, structure, and format — no text was copied verbatim from the source repository.

| File | Inspired by (source repo persona) |
|---|---|
| `skills/debugging_skill.md` | `debugging_agent.txt` |
| `skills/refactoring_skill.md` | `refactoring_coach.txt` |
| `skills/security_audit_skill.md` | `owasp_secure_application_architect.txt`, `threat_detection_engineer.txt` |
| `skills/mcp_server_skill.md` | `mcp_server_architect.txt`, `tool_schema_architect.txt` |
| `skills/agent_skill_design_skill.md` | `agent_skill_designer.txt` |
| `prompts/spec-driven-development/RequirementsDraft.md` | `spec_driven_development_architect.txt` |
| `prompts/devops-sre/IncidentRunbook.md` | `sre.md`, `release_engineer.txt`, `platform_engineer_iac.txt` |
| `prompts/meta-prompt-engineering/PromptSelfCritique.md` | `prompt_engineer.txt`, `meta_prompt.txt` |
| `prompts/technical-writing/PlainLanguageRewrite.md` | `technical_writer.txt`, `simple_english_ste_technical_writer.txt` |

If you believe any of the above too closely resembles the original source text rather than an independent rewrite, please open an issue — the intent is inspiration and attribution, not reproduction.

## Content Adapted from a Claude Code Skill

| File | Adapted from |
|---|---|
| `skills/layered_glass_ui_skill.md` | The `layered-glass-ui` Claude Code skill (plugin `layered-glass-ui`, no licence or author declared in its `plugin.json`) |

The five visual rules, the token block, and the ten named interactions come from that
skill. This repo's version restructures them into the local skill format — frontmatter,
Quick Card, numbered sections, an anti-pattern table, and a checklist — and adds the
light-theme token override, the anti-patterns, and the note that reduced-motion handling
must also cover JavaScript effects. If the original author objects to its inclusion here,
please open an issue and it will be removed.

## License Note

The source repository is licensed under GPL-3.0. Because the files above are original rewrites rather than derivative copies, they do not carry the source repository's license obligations. This repository's own licensing is unaffected: it is released under the MIT License — see [LICENSE](LICENSE).
