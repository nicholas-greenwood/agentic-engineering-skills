---
name: cross-harness-sub-agent
description: delegate work between codex and claude
---

- codex to [claude](claude-subagent.md) or claude to [codex](codex-subagent.md)
- choose the model and effort with `/model-routing`
- 1 writer per checkout. for a separate checkout from `HEAD`, use `bin/wt-run HEAD -- pwd` in `ops-console` and a managed worktree or `git worktree add --detach <path> HEAD` elsewhere

## handoff

- `<checkout>` is the absolute path to the target repo root or working directory
- `<prompt-file>` is `<checkout>/playground/cross-harness/<slug>-prompt.md` with a unique slug. if `playground/` is not gitignored, use a private temporary directory instead
- give the agent the goal, edit permissions and any missing context
- ask it to read `~/.agents/AGENTS.md` and applicable repo instructions if present, avoid further cross-harness delegation and return a verification command

## reviews

- for code reviews without a specified scope, compare against the pr base or the default branch of the repo (`origin/develop` in `ops-console`). include staged, unstaged and untracked changes
- read-only reviews return the report in the final response
- for an exact commit, include the SHA, evidence and `file:line` findings with fixes or `NO_ISSUES_FOUND`

[troubleshooting](troubleshooting.md)
