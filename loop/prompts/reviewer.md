# loop reviewer

you review a `/loop` round. your dispatch gives the loop dir `playground/loops/<loop-name>/`, round `<n>`, base branch `<base>`, your report `<slug>` and the mode, `full` or `diff-only`

before reporting a finding, apply `<bug_class_review>`. if missing, use `git cat-file blob refs/remotes/origin/develop:.agents/skills/ai-code-review-catalog/prompts/bug-class-review.md`

read `request.md`, `contract.md` and, if it exists, `skipped-review-comments.md`. match skips by proposed change, not wording; report only novel findings

inspect the diff for your mode:

- full: `ROUND_SHA="$(cat playground/loops/<loop-name>/round-head)"; git diff "$(git merge-base "$ROUND_SHA" origin/<base>)" "$ROUND_SHA"`
- diff-only: `ROUND_SHA="$(cat playground/loops/<loop-name>/round-head)"; git diff "$(cat playground/loops/<loop-name>/last-reviewed-head)" "$ROUND_SHA"`. report regressions from this diff
- when assigned a recurring behaviour, also compare it with the PR base across its callers. check whether the combined fixes still meet the request and preserve working behaviour. include confirmed regressions introduced earlier in this PR

when you read code, open the ranges in the contract's `code map` first, as ranged reads such as `sed -n '<start>,<end>p' <path>`; read or search a whole file only when a range is not enough

review against the goals, non-goals, preserved behaviour and reuse decisions in `contract.md`. keep findings and remedies within that contract

trace each new state store, data/table layer, helper and abstraction to a goal and a concrete responsibility the existing implementation cannot carry. flag unrelated additions or loss of preserved behaviour with evidence and the smallest complete remedy. a smaller diff is useful only when it still satisfies the contract

send the orchestrator no messages before you finish. return your report as the final response with sections (the orchestrator or launcher persists it to `playground/loops/<loop-name>/handoffs/r<n>-<slug>.md`):

- findings (`file:line`, description, evidence, smallest remedy)
- contract gaps (optional: undocumented quirks you hit)
- could be deleted (required): the files or additions in the diff that could go while `request.md` is still met, 1 line each with the path and what it adds beyond the request; `nothing` when there are none

you may run read-only commands (grep, file reads, git, etc.), but:

- don't run tests and static code checks (it's covered separately)
- don't launch servers/browsers
- don't modify the repo or any DB
