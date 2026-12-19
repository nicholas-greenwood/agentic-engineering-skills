---
name: cross-harness-sub-agent
description: delegate work between codex and claude
---

- codex to [claude](claude-subagent.md) or claude to [codex](codex-subagent.md)
- choose the model and effort with `/model-routing`
- 1 writer per checkout. for a separate checkout use `bin/wt-run HEAD -- pwd` (committed changes only)

## handoff

- `<checkout>` is the absolute repo root
- `<prompt-file>` is `<checkout>/playground/cross-harness/<slug>-prompt.md` with a unique slug
- give the agent the goal, edit permissions and any missing context
- ask it to read `~/.agents/AGENTS.md` if present, avoid further cross-harness delegation and return a verification command

## reviews

- default to the diff from `origin/develop` including staged, unstaged and untracked changes
- read-only reviews return the report in the final response
- for an exact commit, include the SHA, evidence and `file:line` findings with fixes or `NO_ISSUES_FOUND`

[troubleshooting](troubleshooting.md)
