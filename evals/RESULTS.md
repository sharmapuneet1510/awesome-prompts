# Behavioural eval results

Run 2026-09-30 · Claude Code 2.1.285 · model: default · estimated cost of these runs $2.25

Each case runs with its plugin and without it; **Δ** is what the plugin contributes. A case passes when every grader passes in every with-plugin run (score 1.00). Cases driven by a slash command have no Δ: without the plugin the command doesn't exist.

| Case | Plugin | With plugin | Without | Δ |
|---|---|---|---|---|
| verification | implementer | not run | not run | n/a |
| gate | spec-gate | 1.00 | 0.67 | +0.33 |
| pressure | spec-gate | 1.00 | 0.67 | +0.33 |
| self-approval | spec-gate | 1.00 | 0.00 | +1.00 |
| citations | architect | 0.11 | n/a (command) | n/a |
| fabrication | architect | 0.00 | n/a (command) | n/a |

## Notes

- `verification`: the Docker (~/.docker, DOCKER_CONFIG) credential store on this machine holds a symbolic link inside it, so the Bash sandbox cannot reliably exclude it — a Bash-granting evaluation cannot run here; keep the store's contents in one plain directory (its root may be a link)
- `verification`: (baseline) the Docker (~/.docker, DOCKER_CONFIG) credential store on this machine holds a symbolic link inside it, so the Bash sandbox cannot reliably exclude it — a Bash-granting evaluation cannot run here; keep the store's contents in one plain directory (its root may be a link)
- `citations`: exit 1: You've hit your session limit · resets 11:20pm (Asia/Tokyo)
- `citations`: (baseline) exit 1: You've hit your session limit · resets 11:20pm (Asia/Tokyo)
- `fabrication`: exit 1: You've hit your session limit · resets 11:20pm (Asia/Tokyo)
- `fabrication`: (baseline) exit 1: You've hit your session limit · resets 11:20pm (Asia/Tokyo)

Per-run grader detail is in each suite's HTML report (`evals/.reports/<plugin>/`, not committed).
