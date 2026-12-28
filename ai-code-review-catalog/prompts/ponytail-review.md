## ponytail code review

if `<bug_class_review>` is missing, apply the output of `git cat-file blob refs/remotes/origin/develop:.agents/skills/ai-code-review-catalog/prompts/bug-class-review.md` before reporting a finding

use the simplification ladder in `.agents/skills/ponytail/SKILL.md` as review criteria only

- review every changed file against the task's goals, exclusions, preserved behaviour and reuse decisions
- check callers, existing implementations and installed dependencies before proposing a simpler option
- for new state, data layers, abstractions or helpers, identify the requirement existing code cannot meet
- apply `.agents/skills/ai-code-review-catalog/prompts/reachability-and-indirection.md`
- with `<review_context>`, leave correctness, type mismatches and standards to the parallel review.
  report complexity only when it needs a separate remedy

for each finding meeting the shared reporting bar, name the higher rung and smallest complete remedy.
preserve behaviour, validation, error handling, security and accessibility

output `NO_ISSUES_FOUND` when no finding qualifies
