---
name: helper-sub-agents
description: shared rules for the helper sub-agents an orchestrating skill spawns
disable-model-invocation: true
---

how an orchestrator such as `/loop` or `/orchestrate-multi-pr-work` uses helpers. the calling skill names when to spawn one, its output dir, its single code writer and how many run at once

do quick searches yourself. delegate independent investigations, such as reproducing a flaky test and isolating its trigger while you review the change. use `/model-routing` for each helper

- give each helper its question, what you already know and an output path under the caller's output dir; it writes the full result there and returns a short gist. read the file only when the gist could change a decision
- helpers contribute intelligence while writes stay single-threaded: they leave the checkout, commits and pushes alone unless the calling skill names an exception
- a helper that needs another commit runs in its own worktree from `bin/wt-run <ref> -- pwd`, or, for a native claude code helper that edits files, in one set up per `.agents/skills/claude-parallel-writers/sub-agents.md`, and confirms its `HEAD` before starting. remove that worktree once the helper is done
- start a consumer of a file (a helper, `gh pr edit --body-file`, a script) only after the write that produces it has succeeded, never in the same batch of parallel tool calls
- side effects stay in local dev, apart from `/file-issue` and any the calling skill names. helpers spawn no helpers of their own
- decisions stay with you; a helper's result is evidence for them
