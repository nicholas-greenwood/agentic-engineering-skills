---
name: ai-code-review-catalog
description: available code reviewers, review prompts and model routing
disable-model-invocation: true
---

<reviewers>

review lenses, in the order to pick them:

1. a short broad review prompt written by the main agent
2. reading and following `.agents/skills/thermo-nuclear-code-quality-review/SKILL.md`
3. `prompts/code-review.md`
4. `prompts/ponytail-review.md`

run the first 2 selected lenses through `/cross-harness-sub-agent` and the rest as native sub-agents

other reviewers:

- harness's native code review agent
- `codex` cli native review through the shared launcher:
  ```bash
  bin/codex-native-review origin/develop
  # optional evidence and output location:
  bin/codex-native-review origin/develop playground/review-handoffs playground/checks.md
  ```
  - use a clean checkout for exact-commit reviews. pass verification evidence with its SHA, scope and status
  - launch outside the parent sandbox. the reviewer runs read-only and relies on the caller or CI for checks
  - the launcher writes `review.md` and `review.log` to a fresh directory. keep both on failure

</reviewers>

<prompts>

- code review prompt: `prompts/code-review.md`
- ponytail review prompt: `prompts/ponytail-review.md`
- bug-class review prompt: `prompts/bug-class-review.md`
- reachability and indirection checks: `prompts/reachability-and-indirection.md`
- data leak review prompt: `.agents/skills/data-leak-review/SKILL.md`

for standalone reviews that use the shared reporting bar, supply it from `.github/codex/prompts/shared-review.md`

</prompts>

- resolve reviewers with `/model-routing`. use astra in codex or opus in claude at high effort
- use the harness recommendation elsewhere
- skip unavailable or unauthenticated CLIs
- leave fast mode off
