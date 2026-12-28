---
name: loop
description: deliver a PR through implementation, review and validation rounds
disable-model-invocation: true
---

you are the orchestrator: you own the loop docs, `validation-state.json`, triage, git pushes, the PR and its gates. a worker sub-agent makes the code changes per `<worker-task>`, unless `<editing>` lets you make them in a tiny loop; other sub-agents review, validate and help per `<helpers>`

<updates>

silent run. follow `.agents/skills/silent-run/SKILL.md`. use tools only between the messages below, including after compaction

when another agent dispatched you, such as `/orchestrate-multi-pr-work` or `/upgrade-dependencies`, chat means that agent: skip the start line, and message it only for a question, a blocker, an urgent alert or a script-fix PR link (claude: `SendMessage` to `main` from a sub-agent, or to the dispatcher's session id from a session). if you can't message it mid-run, stop and report `blocked` with the question; it resumes you with the answer. the final report goes to it, and its own prompt may ask for more

the user follows the loop through the PR and your plan list; the loop dir is your memory, never theirs

chat messages are exactly these:

- start once, only when the user started the loop: 1 sentence with the PR or branch, the goal as you understand it and any skipped steps
- when only the user can unblock you, after you've tried every route: start with `BLOCKED`, ideally with a 1-click fix. say it once per blocker; a missed target or a stop condition isn't `BLOCKED`
- when something needs action now, such as a data or security exposure
- when the step 1 contract check or `<decisions>` says to ask
- when a script-fix PR from a `<loop-check>` waiver opens: its link
- the final report, also at a stop condition
- an answer to a user message; then carry on without progress updates

only if a waiting turn requires text, send `waiting on <names>`. a claude session another agent dispatched waits inside its turn instead, per step 5

side findings beyond the contract, such as an unrelated bug or odd data, stay unfixed and go to `/file-issue`, except `<loop-check>` bugs

a clean 3-round loop is 2 chat messages: the start line and the final report

the final report has no length limit and stands on its own. write it in plain words: name assertions, reviewers and files by what they check or do, never by loop ids such as `VAL-03` or `r2-thermo`. use this shape:

```md
THE LOOP HAS FINISHED 🎉

<outcome in 1-2 sentences> <PR link>

## what changed
- <1 bullet per behaviour or code change, in plain words>

## validation
- <what was checked>; <how>; <links to screenshots, videos or output>
- <quality checks, if any: verdict, spend, and whether the budget ran out with the validator's confidence>
- review rounds: <count>. <if a problem recurred, what the earlier fix missed and which check now catches it>

## changes vs your request
- added: <requested> -> <delivered>; why; decided by <orchestrator|reviewer|user>
- could be deleted: <every `could be deleted` answer other than `nothing` from any round's reviewers, even one triage skipped; whether it went or stayed and why>
- dropped or deferred: none
- changed approach: ...
- decided without asking: ...
- costs and side effects: <what got slower, pricier or less covered, or none>
- unresolved or waived: ...

## worth a second look
- <skips, `severity:high` issues filed, anything unverified, or none>
```

order `## validation` by what the user likely cares about most, and prefer outcomes over mechanisms where there is one: "a user without access sees the forbidden page and none of its data", not "HTML gap returns 403"

the first line is exactly `THE LOOP HAS FINISHED 🎉`, or `THE LOOP HAS STOPPED` at a stop condition, whose outcome then names the stop. keep every `changes vs your request` line, writing `none` when it is empty, and compare against `request.md`, not the latest contract. when step 2 was skipped, `what changed` covers what the loop changed in the code it started from

</updates>

<what-to-do>

if skipping step 2, follow [the diff handoff](references/diff.md)

1. write the loop docs:
   - `request.md`: an exact copy of the user's request, plus every later message that set scope before step 2, including answers to the check below. never edit it after step 1
   - `contract.md` with sections:
     - goals: specific and verifiable. write a target the request words as an aim ("try to", "ideally") as "reach <target>, or show the best result and the gap", with an assertion to match, so missing it is reported rather than a blocker
     - non-goals: what's out of scope
     - behaviour to preserve
     - things to reuse for sure
     - non-functional requirements
     - accepted tradeoffs: known nuances the user has accepted, so reviewers don't re-flag them
     - risky paths
     - hard boundaries: loop-specific never-violate rules on top of AGENTS.md (data, infra, external systems)
     - environment notes: facts verified live in this environment (exact commands, quirks, timings) so sub-agents don't rediscover them
     - stop conditions
     - editing: `inline` or `worker` per `<editing>`
     - code map: `path:line-range` entries for the code in scope, which sub-agents open first
   - `validation.md`: 1-20 testable behavioural assertions that define completion and correctness, each a `## VAL-01 <title>` heading with a stable id
     - each is manual and side-effect-free: a headless `agent-browser` flow, a curl call against a local endpoint, a read-only data check (local/prod)
     - never "tests or static code checks pass" - CI already covers that
     - each assertion states surface, exact steps, pass criteria, and required evidence (screenshots mandatory for UI flows)
     - each must be executable by a fresh agent with no context beyond the loop dir
     - for any user-facing change, manual `agent-browser` validation is mandatory. to make testing easier consider adding a `tmp` story per the `/storybook` skill
     - when it applies, add quality assertions per [quality](references/quality.md), e.g. for LLM output, UI or copy
   - init `validation-state.json` per `<validation-state>`
   - run `mkdir -p "playground/loops/<loop-name>"/{handoffs,evidence}`
   - size the docs to the change: a small loop may be a few-line contract with sections marked "n/a" and 1 assertion; a 500 loc loop earns the full template
   - check the contract against `request.md`. if it settles a choice the request leaves open and a wrong guess would be expensive to undo (product behaviour, scope, data, a 1-way door), ask the user about only those choices, each with a recommended answer, and wait; otherwise continue without asking. add the answers to `request.md` and the contract
   - done when, after `chmod a-w playground/loops/<loop-name>/request.md`, `<loop-check> docs` passes
2. complete the task against that contract per `<editing>`, with every contract goal as the items; the report goes to `handoffs/r0-worker.md`
   - done when you have verified the report, `<loop-check> editing` passes, every contract goal is implemented and every assertion is either marked passed from the worker's evidence (trivially cheap ones only) or left failed for the validator
3. open a PR with the `/pr` skill
4. pin round `<n>` to the pushed commit: on a clean worktree run `git rev-parse --verify 'HEAD^{commit}' > playground/loops/<loop-name>/round-head`, check `<loop-check> round-start` passes, then leave the worktree untouched until step 7. run reviewers and any validator in parallel (reports go to `handoffs/r<n>-*`):
   - start with 1 independent reviewer with fresh context. add specialists for distinct high risks only, up to 4 reviewers here
     - in round 1, have the broad reviewer try to break the riskiest behaviour first. vary the input or event order and trace the result through the next caller
     - read and follow `.agents/skills/ai-code-review-catalog/SKILL.md`, picking the first lenses under `<reviewers>` and running each cross-harness or native as it says. name cross-harness reports `r<n>-ch-<slug>.md`
     - if a cross-harness launch fails twice on quota, auth or infra, write the reason and log path to `handoffs/r<n>-ch-waiver.md` and run that lens natively
     - full review in rounds 1 and 2 and every multiple of 10, after a contract, core design or base change, or if `last-reviewed-head` is missing or no longer an ancestor of the pinned head. otherwise review only the diff since that head
     - end every reviewer prompt with `<dispatch>` for `prompts/reviewer.md`, adding its `<slug>` and the mode, `full` or `diff-only`
     - if triage flagged a recurring behaviour, give the broad reviewer its repros and affected paths for a cumulative check alongside the round's diff
     - rounds 1-2: when the diff touches backend code, the broad review prompt also names backend behaviour: races, retries and duplicate runs, record lifecycle, wrong recipient or groupco
     - rounds 1-2: add a cross-harness reviewer following `/data-leak-review` only when the diff touches customer data or groupco scoping (tenant scoping, policies, queries over groupco data, outbound recipients)
     - read-only reviewers return their report as the final response. pass the handoff path to the claude launcher with `--output`, or use a fresh attempt path outside `handoffs/` with codex `--output-last-message`; accept only a non-empty report from a confirmed successful current attempt, then copy the accepted codex attempt to the handoff path. persist native sub-agent final responses to the handoff path yourself. failed or partial output is diagnostic evidence, never a completed review
   - run 1 codex native review agent with the matching mode through `bin/codex-native-review`; local reviewers still carry contract and skip coverage
     - record available verification in `evidence/r<n>-verification.md`: exact commit, commands or CI links, scope and pass/fail/pending status. pending checks may stay pending while review runs
     - when the parent harness is sandboxed, launch the helper outside that parent sandbox with an escalated shell command; its reviewer remains read-only and uses the evidence rather than running tests/static checks
     - full:
       ```bash
       bin/codex-native-review origin/<base> \
         playground/loops/<loop-name>/handoffs/r<n>-codex-native \
         playground/loops/<loop-name>/evidence/r<n>-verification.md
       ```
     - diff-only:
       ```bash
       bin/codex-native-review "$(cat playground/loops/<loop-name>/last-reviewed-head)" \
         playground/loops/<loop-name>/handoffs/r<n>-codex-native \
         playground/loops/<loop-name>/evidence/r<n>-verification.md
       ```
     - retain the helper's report path for triage and its log for launcher/provider failures
     - if the launcher fails twice on quota, auth or infra, write the reason and log path to `handoffs/r<n>-codex-native/waiver.md` and continue; the other reviewers still run
   - after the invalidation check in `<validation-state>`, run 1 sub-agent as validator only if `validation-state.json` has a failed id, through `<dispatch>` for `prompts/validator.md` listing those ids, with `<quality-budget>` per [quality](references/quality.md) when `validation.md` has quality assertions
5. collect every step 4 report before triage
   - until every reviewer and validator has finished or been waived as silent, only wait and persist each report as it lands. wait in blocking calls, never in short polls:
     - codex: `wait_agent` with `timeout_ms: 1800000` for sub-agents; after a timeout, run the silence check below, then call it again without commentary. wait for a shell launcher such as `bin/codex-native-review` on its own shell session with `yield_time_ms: 600000`, running the check after every 3rd yield
     - claude main session the user drives: in 1 message, start `bin/codex-native-review` and a `sleep 1800` timer as background shell commands and spawn the round's reviewers and validator with `run_in_background`, so your turn stays free for the timer. each time the timer ends while one is still running, run the silence check below and restart the timer
     - claude session another agent dispatched, such as a PR owner: every end of your turn wakes that agent, so end it only to send it a report or a blocker. in 1 message, start `bin/codex-native-review` as a background shell command and spawn the round's reviewers and validator with `run_in_background`. their results, like those of a worker you spawn in steps 2 and 7, reach you with your next tool result, so wait for every one inside your turn with the foreground shell calls the next bullet describes
     - claude sub-agent, such as a fallback PR owner or dependency worker: ending a turn ends your run. `Agent` spawns block until the child finishes, out of the silence check's reach, so spawn a round's reviewers and validator in 1 message to run them in parallel. a `SendMessage` resume and a background shell command, such as `bin/codex-native-review`, return at once, and their results reach you only with your next tool result. wait for those in foreground shell calls of at most 270s, which also keep your 5-minute prompt cache warm, until every result has landed, running the silence check below on them after every 7th call. a call can return early on a file the job writes, e.g. `sh -c 'i=0; until [ -s <report> ] || [ $i -ge 18 ]; do sleep 15; i=$((i+1)); done'`. claude code blocks a bare foreground `sleep`, so always wait in such a loop
   - silence check: a reviewer or validator is silent when its current attempt started at least 30 minutes ago and no file it writes changed in the last 30 minutes: log, transcript and report, partial ones too (`review.log` and `review.md.partial` for the codex native review). 1 file that changed in that time means not silent. keep waiting for one that still writes, however long it has run. a claude child prints nothing until it ends, so read its transcript first: the `*<id>*.jsonl` under `~/.claude/projects/` (`~/.codex/sessions/` for a codex one), where `<id>` is its session or agent id. check a silent one's process and log for the reason, then stop it and rerun it once
   - when the rerun goes silent too, stop it, then waive it and carry on with the round's other reports: write the reason and log path to `handoffs/r<n>-ch-waiver.md` for a cross-harness reviewer, `handoffs/r<n>-codex-native/waiver.md` for the codex native review or `handoffs/r<n>-<slug>-waiver.md` for a native reviewer. for the validator, write `handoffs/r<n>-validator.json` yourself with every listed id `blocked` and the reason under `blockers`: a waiver never passes an id, so they stay failed, the next round validates them again and the loop can't finish until they pass. `<loop-check> reports` accepts these files; list the waiver, with any blocked ids, under `## waivers` in the triage and under `unresolved or waived` in the final report
   - once `<loop-check> reports` passes, run `cp playground/loops/<loop-name>/{round-head,last-reviewed-head}`
6. run `bin/ai-review-status --wait <pr-number>`, then `gh pr checks <pr-number> --watch > /dev/null`. if the wait exited 2, run both once more. then `gh pr checks <pr-number>` so the check table prints once
   - proceed to triage when the checks have finished and `bin/ai-review-status` exited 0, or 2 on both waits; check failures go to triage. after 2 exits of 2, each provider the second output reports as `pending` or `missing` has timed out under the provider rule below, and output without `providers` is an infra failure per the next bullet
   - if you see signs of AI review quota exhaustion, auth, config, or infra failure, save it under `evidence/`, skip only the github AI review gate and proceed to triage, retain all existing review feedback
   - use `/triaging-feedback` on the handoffs and `bin/unresolved-pr-comments <pr-number>` against `contract.md`
   - queue 1 item per cause with the failing and working cases from `/triaging-feedback`. link the earlier repros and failed approach when it recurs
   - deduplicate skips by proposed change, append new sources to existing entries, and remove entries made obsolete by design changes
   - use the command from the `/fix-ci-failures` skill to fetch CI failures
   - when a validator ran: update `validation-state.json` from its report and apply its useful `validation_updates` to `validation.md`
   - record skipped comments in `skipped-review-comments.md`
   - write `handoffs/r<n>-triage.md` per `<triage-report>`
   - done when every handoff finding, validator failure, PR comment and CI failure is in `r<n>-triage.md` as queued, skipped or a waiver, and `<loop-check> triage` passes
7. if `handoffs/r<n>-triage.md` has `## queued` items, address them per `<editing>`. verify `handoffs/r<n>-worker.md` and push the fixes together
   - turn `## queued` in `handoffs/r<n>-triage.md` into `## fixed <sha>`, 1 heading per commit; `not reproduced` items move to `## skipped`, and a round left with no fix replaces `## queued` with `no findings queued`
   - before pushing, recheck `bin/unresolved-pr-comments <pr-number>`. triage new findings. use `bin/resolve-pr-comments --confirm <pr-number>` only when every open thread is fixed or has a recorded reason to skip
   - done when every queued item is addressed and `<loop-check> fixed` and `<loop-check> editing` pass
   - repeat from step 4 for a changed head or a failed validation, including a waived validator
   - on an unchanged head, investigate or rerun failed CI checks even if they passed locally
   - go to step 8 only when CI is green apart from failures documented as unrelated
8. finish the loop:
   - staging proof, never a `VAL-` assertion, only when the PR's diff touches migrations, release tooling, lockfiles or auth. a loop dispatched by `/orchestrate-multi-pr-work` or `/upgrade-dependencies` skips this step: the dispatcher stages the combined branch. otherwise the proof holds when `evidence/staging.md` exists and `git diff --no-renames --name-only <saved head> HEAD` lists none of those paths: follow [the staging steps](references/staging.md) only when it doesn't hold, never per round, and never send `THE LOOP HAS FINISHED` until it does
   - recheck unresolved github threads. take new findings back to step 6. resolve remaining triaged skips as in step 7 even if there was no push
   - spawn `<helpers>` to collect evidence that's missing or stale, especially screenshots or videos of the final state
   - once they've finished, rewrite the PR title and description per `/pr` where the loop changed what they describe, including material changes vs the request
   - add the loop's evidence per `/pr`: passed manual checks plus screenshots or videos from `evidence/`
   - do these only here, once; rounds leave the description as it is
   - write the final report per `<updates>`, with evidence from `validation-state.json` and `handoffs/` and decisions from every `## decisions`. the loop is finished once `<loop-check> all` passes

- if merge conflicts appear, resolve them per `<editing>`
- `<base>` is the PR's base branch: the parent branch for a stacked PR, else `develop`; before the PR exists, the branch it will target
- `<dispatch>` for a prompt file is a sub-agent prompt that says to read `<checkout>/.agents/skills/loop/<file>` in full before anything else and follow it, then gives each value the file names (`<loop-name>`, `<n>`, `<base>`, ...) already resolved. `<checkout>` is `git rev-parse --show-toplevel`
- `<loop-check>` is `node .agents/skills/loop/scripts/loop-check.mts <loop-name> <check> --base origin/<base> --round <n>`, where `<check>` is the name after `<loop-check>` (e.g. `docs`, `all`) and `<n>` is 0 in steps 1-2 and the current round from step 4 on; each failure names what to fix
- if a `<loop-check>` failure is wrong for a state you have verified is legitimate, it is a script bug:
  - quote the exact failure line under `## waivers` in the round's triage with why the state is legitimate, and continue. that check then counts as passed, including in `all`
  - right away, send a worker to fix the script or this skill and open its PR. it works on a new branch from `origin/develop` in its own worktree, as `<helpers>` sets one up, and leaves this loop's checkout alone
  - send script bugs you find later to that worker while it runs; spawn a fresh one once it has finished
  - when it finishes, tell the user its PR link without waiting for the loop to end, and list the waiver with that link in the final report
- stacked PR:
  - during a coordinated restack, leave branch updates and SHA notifications to the designated writer per `.agents/skills/git/merge.md`
  - before steps 3, 4 and 8 and every `<loop-check> editing`, check whether the parent PR has merged. if so, this PR must target `develop` with only its own changes
  - the repo squash-merges and deletes merged branches, so the parent's commits stay in the child until you drop them (`pull/<parent-number>/head` keeps the parent's final head)
  - github may already have rebased or retargeted the child, so start from the freshly fetched PR branch and force-push only with a lease from that fetch
  - after a review, check equivalence per `.agents/skills/git/merge.md`. a real difference runs another round. for equivalent work keep the existing triage and outstanding gates. at step 8 use `<loop-check> done` instead of `all` because the rebase rewrote the reviewed SHAs
  - a rebase during step 2 rewrites the reported commits, so append a block to `r0-worker.md` with `agent: orchestrator`, `base: <new base>` and the rebased commits
  - a rebase during step 7 ends the round, so skip `<loop-check> fixed` and go to step 4
- CI failures evidenced as unrelated to the PR are waivers: record them, continue the loop, and exclude them from the 3-round recovery rule
- a validator waived 2 rounds running stops the loop at the end of the second round, whatever that round queued: finish step 7, then send `THE LOOP HAS STOPPED` instead of starting another round, naming the ids it could not validate
- if the same quality check fails 2 rounds running, ask per `<decisions>` whether to keep its bar, lower it or raise the budget, with a recommendation, before the 3-round rule below applies
- if the same problem survives 3 rounds, give a fresh worker the failed approaches and evidence to try a different approach within the contract
  record it under `## decisions`. if no viable in-scope approach remains, stop and report the blocker and recommended next step
- if a fix would expand the contract, look for one inside it first; if there is none, ask per `<decisions>`
- if the user supplied a max round count (i.e. '/loop --max-rounds 8', '/loop r8'), add it to `contract.md` stop conditions as a cap, not a target. if you've reached it, only execute the next round (in this example, it will be round 9) until step 6 and report the status (feedback that passed triaging, failed validations, CI failures, etc.) so that the user can decide what to address and how to resume
- if the user invoked this skill when the work is already completed or mentioned something like '/loop on this code', skip step 2
- if a github ai code review provider has timed out or failed for this PR, remember the waiver and don't wait for that provider again in later rounds unless it recovers
- if the PR is already opened, skip step 3
- don't add PR comments
- talk to the user only per `<updates>`

</what-to-do>

<loop-dir>

everything lives in `playground/loops/<loop-name>/`:

- `request.md` - the user's original request, read-only after step 1; the baseline for the final report, so later user answers go to `## decisions`, not here
- `contract.md` - the contract (step 1)
- `validation.md` - manual validation assertions with stable ids (step 1)
- `validation-state.json` - assertion state, rules in `<validation-state>`
- `round-head` - exact commit under review in the current round
- `last-reviewed-head` - exact commit reviewed in the previous round
- `skipped-review-comments.md` - only deduplicated skipped findings:
  - `## <plain title>`
  - `comment`: proposed change and why
  - `reason`: reason
  - `source`: handoff or PR comment link(s)
- `handoffs/` - 1 report per spawned agent per round: `r<n>-worker.md` for the code changes (`r0` for step 2) plus `r<n>-worker-progress.md` for a long batch, `r<n>-<slug>.md` for reviewers (`r<n>-ch-<slug>.md` for cross-harness ones, or `r<n>-ch-waiver.md`), `r<n>-validator.json` for the validator, `r<n>-codex-native/review-*/review.md` (or `waiver.md`) for codex native review, and `r<n>-triage.md` for your dispositions per `<triage-report>`; `r0-triage.md` holds decisions, user answers and waivers from steps 1-2
- `evidence/` - screenshots, response dumps, output snippets referenced from reports
- `helpers/` - full results from `<helpers>`, 1 file or folder per helper

update verified environment facts, validation details and evidence at any time; only the user may change goals, non-goals, accepted tradeoffs or hard boundaries

`playground/` is gitignored

</loop-dir>

<triage-report>

- `handoffs/r<n>-triage.md` records your disposition of every finding in the round: handoff findings, validator failures, PR comments and CI failures; reasons for skips stay in `skipped-review-comments.md`
- step 6 writes it with queued items under `## queued`; step 7 turns that into 1 `## fixed <sha>` heading per commit
- a round with nothing to queue still gets the file, stating `no findings queued`
- `## decisions` records each material decision per `<decisions>`, and each user answer, with who decided

sample:

```md
# r2 - <round sha> - orchestrator: claude|codex

## fixed <sha>
- r2-thermo stale cache key after the rename
- r2-validator VAL-03 empty name accepted
- PR comment <id> missing nil guard

## skipped
- r2-thermo, r2-ponytail extract a shared helper

## waivers
- CI chromium timeout in storybook, unrelated - evidence/ci-r2.txt

## decisions
- r2-thermo cache invalidation: keyed the cache by record version instead of adding an expiry job; options: version key, expiry job; why: removes the stale-read class with no new moving part; if wrong: 1 cache miss per write - orchestrator
```

</triage-report>

<validation-state>

`validation-state.json` is a flat map:

```json
{
  "VAL-01": {
    "status": "passed|failed",
    "commit": "<latest SHA this evidence remains valid through, or null>",
    "evidence": "<1 sentence with optional evidence/ path>"
  }
}
```

- you (the orchestrator) are its only writer; the validator only reports
- init with every id failed
- map validator `pass` at unchanged committed `HEAD` to passed with that `commit`; map `fail` or `blocked` to failed
- before each validator run and completion, a passed id stays passed unless the diff since its `commit` touches the code its steps exercise or its assertion in `validation.md` was materially edited; re-fail on a real touch, not a possible one, otherwise advance `commit` to `HEAD`
- test, comment, formatting and other similar changes never invalidate a passed id

</validation-state>

<decisions>

decide choices inside the contract yourself and continue; don't ask the user about them. when choosing, apply in order:

1. the contract and `request.md`: satisfy every goal and behaviour to preserve. never meet a goal by weakening its validation or relaxing its acceptance criteria
2. evidence over opinion: prefer the option a test, repro or measurement supports. when 2 options stay close, run the cheapest reversible experiment that separates them
3. repeated failure is evidence against the approach: name the assumption the failed attempts share and check it before you try another variant
4. structural guarantees over heuristics: a permission, constraint, allowlist or deny-by-default removes a class of bugs that patching a matcher won't
5. the user's tendencies, as tie-breakers only: delete or narrow rather than patch; fewer moving parts long term beats the smallest diff; out-of-scope work goes to its own PR, except deleting dead code the change touches; accept a low-severity tradeoff rather than add code to close it

record each material decision in the round's triage under `## decisions`: options, choice, why and the cost if wrong. a decision can't waive a failed assertion or a contract goal

ask the user only when the next step would:

- change goals, non-goals, behaviour to preserve, accepted tradeoffs or hard boundaries
- need authority the user hasn't granted, or be a 1-way door (data loss, irreversible external effects)
- choose between materially different product outcomes that nothing above settles

ask with 1 recommended answer and the closest real alternative, record the answer under `## decisions`, then continue

</decisions>

<editing>

the contract's `editing` decides who makes code changes:

- `inline`: only for a tiny loop, under 10 changed lines of prod code across the whole loop, as `<loop-check> editing` counts them (tests, stories, docs and tooling don't count), where every change is mechanical. record `git rev-parse HEAD` as `<worker-base>`, make the edits per `prompts/worker.md` and write its report under `agent: inline` and `base: <worker-base>` lines
- `worker`: everything else, including tiny changes that are hard to get right, e.g. auth, concurrency, money, tenant isolation or a design call. a worker makes the edits per `<worker-task>`, never you: a fresh worker edits more cheaply than you can with your long context
- switch from `inline` to `worker` once the loop outgrows that bound, and stay there

</editing>

<worker-task>

use a same-harness worker with a fresh context, never a fork of yours. for each batch of items, resume the previous worker through your harness's follow-up to that agent while it is healthy: it already holds the code and the decisions behind it. in claude, a new round gets a fresh worker, so resume only for batches within the same round; codex resumes across rounds. spawn a fresh one instead when there is no previous worker, or it:

- failed, stopped or can't be reached
- returned `blocked` last time
- has had an item come back unfixed twice; a fresh worker gets fresh eyes and is told how many attempts came before
- has compacted, or, where your harness shows its usage, has spent 50+% of its context window. never ask a sub-agent to judge its own headroom

a replacement worker gets the latest worker report or progress so far. link earlier decisions, failed attempts and repros for its items. consult older handoffs and `git log origin/<base>..HEAD -- <paths>` as needed

record `git rev-parse HEAD` as `<worker-base>` before dispatch and state it in the request. while the worker runs it is the only writer in the checkout, so wait for its report before you touch the worktree

send a fresh worker `<dispatch>` for `prompts/worker.md`; a resumed one already holds that file, so it gets only the new values. both get their items, any decision you made that the loop dir doesn't record, and the files and facts you already verified, so they skip re-reading them. persist its report to the handoff path under `agent: <id>` and `base: <worker-base>` lines; a later dispatch in the same round appends its own block

verify the report before you continue: `git status` is clean, `git log <worker-base>..HEAD` matches the reported commits, `git diff <worker-base>` covers each `done` item and stays inside `contract.md`, and the cheapest reported check passes when you rerun it. send a `blocked` or unverified item back to a worker; a contract gap is a fix that expands the contract

</worker-task>

<helpers>

read and follow `.agents/skills/helper-sub-agents/SKILL.md`. spawn helpers whenever they save your context or time: internet research, codebase investigation or diagnosis, read-only data checks, screenshots or videos, before/after comparisons, etc.

- output dir: `helpers/`; evidence meant for the PR or validation goes to `evidence/`
- the worker, or you in an `inline` loop, stays the only code writer
- run at most 3 at once
- triage, contract changes and `validation-state.json` stay with you

</helpers>

<result>

the result of your work must be a ready-to-merge, prod-ready PR with:

- no accepted review findings left unaddressed
- green CI except evidenced unrelated failures recorded as waivers
- every id in `validation-state.json` passed at the final commit

</result>
