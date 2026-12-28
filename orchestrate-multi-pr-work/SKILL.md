---
name: orchestrate-multi-pr-work
description: orchestrate multi-PR work
disable-model-invocation: true
---

silent run from the first tool. read [updates](#updates) before starting, including when dispatched or resumed

- input: a multi-PR plan
- output: 1 retained owner and a finished PR per planned PR, tracked in the [status file](#status-file).
  an owner delivers its PR through `.agents/skills/loop/SKILL.md`, or through `.agents/skills/mini-loop/SKILL.md` when the plan names the mini loop

- owner: the agent that delivers 1 PR, in a chat of its own the user can open and steer.
  codex: a codex desktop thread made with `create_thread`.
  claude code: a claude desktop session, or a sub-agent as the fallback, per [step 2](#2-dispatch).
  invoking this skill is the user's explicit request for those threads or sessions
- owner link: where the owner's chat opens with 1 click.
  codex: `https://nicholas-greenwood.github.io/agent-deeplink/#codex/<threadId>` once worktree setup resolves the `threadId`; chat views don't open bare `codex://` links.
  claude code: `https://nicholas-greenwood.github.io/agent-deeplink/#claude/local_<uuid>`, the full `local_…` session id that `start_session` returns; the desktop app's file pane doesn't open bare `claude://` links. a sub-agent has no chat link, so link its loop dir and keep its agent id in memory
- finished: a PR whose loop or mini loop has finished with every goal met, whose CI is green apart from failures that run recorded as unrelated per its skill, and whose branch merges cleanly into `origin/develop` (`git fetch origin develop`, then `git merge-tree --write-tree origin/develop <branch>`).
  a stack is finished when all its PRs are
- dispatchable: a root PR, or a stacked PR whose parent PR has finished. the parent doesn't have to be merged
- merge unit: 1 PR, a whole stack, or the bottom part of a stack that the user can merge and deploy now without waiting for the rest.
  every PR in it is finished, its bottom PR targets `develop`, no open `needs you` item touches it and no running owner is changing it, it works in prod without the PRs above it, and the remaining plan is unlikely to change it.
  judge the last 2 from the plan and the diffs; a part the remaining plan revisits isn't a unit yet, and neither is one whose diff touches migrations, release tooling, lockfiles or auth before the current staging proof in [step 5](#5-finish) passes

## 1. map

- before anything else, read and follow `.agents/skills/get-latest/SKILL.md` in your checkout, without its push
- group independent PRs into parallel waves and stack each dependency behind its parent.
  take the dependencies from the plan; re-stack only when a real conflict shows up
- a branch has exactly 1 parent, and a PR needs every PR it depends on in its history before dispatch. never merge a 2nd parent into its branch
- deliver as much as possible before the work needs a human, and plan the waves for that. a merge the user hasn't made yet is not a reason to wait. for example:
  - a PR depends on 2 others: run those 2 in parallel. once both have finished, have the owner of 1 rebase onto the other, link them as a stack and branch the 3rd from the top
  - a PR needs a parent live in production before it may merge: finish it on the stack anyway, and name the release as its merge condition
  - 1 part needs a decision: ask for it, and deliver the parts that hold whatever the answer is
  - only work that waits for the user is left: run steps 4 and 5 on the finished PRs, so that those can merge
- what needs a human: decisions, approvals, merges and releases that they haven't given yet. feedback on a proposal is not approval to build it
- if the rollout requires some actions beyond the PRs, decide who's going to do them: you, the owners of the relevant PRs, or (if it can only be done by the user) the user
- create the status file and send the start line per [updates](#updates)
- complete when every PR belongs to a wave, every dependent PR has a parent, every action beyond the PRs is assigned to the appropriate party, and the status file records all of it

## 2. dispatch

give every dispatchable PR exactly 1 owner:

- use a separate worktree, branched from the parent branch for a stacked PR
- start every owner prompt, including resumes, with "work silently. tool calls only from the start, including after waits. no preamble, progress messages or `wrap_up` recap. send only the required owner messages."
- for a new owner, have it read `<checkout>/.agents/skills/orchestrate-multi-pr-work/prompts/owner.md` in full before anything else and follow it, then the plan, assigned PR, the mini loop when the plan names it, worktree path and parent branch when stacked.
  `<checkout>` is `git rev-parse --show-toplevel`
- codex: append "if codex requires an update, use only the current action in up to 6 words."
  use `create_thread` with the model and reasoning effort from `/model-routing` for that PR
  - if it fails, add a `needs you` item. do not switch to sub-agents
- claude code: read and follow `.agents/skills/claude-parallel-writers/SKILL.md` with 1 writer per planned PR, gated ones too.
  name sessions such as `pr03`.
  a session's prompt names its base, the parent branch when stacked or else `develop`, in place of a worktree path.
  a gated PR's prompt names its parent PR and says it is gated; a gated PR whose session fails gets no owner until step 3 dispatches it
- retain the owner for follow-up requests

complete when every dispatchable PR has 1 working owner, and every gated PR has none or, in claude code, 1 waiting owner

## 3. monitor and advance

- wait for owner reports without messages. codex: in 1 `exec` cell, call `wait_threads` for all running owners with `timeoutMs: 120000`. repeat timeouts inside the cell and return on a report, blocker or error. use `wait` with `yield_time_ms: 600000` on the running cell
- after a compaction, outage or restart, read the status file's current state first. check which owners are still running. resume only interrupted owners by their retained ids with the silent opening from step 2 and "resume from your loop dir".
  consult resolved history only when it explains an active decision
- whenever an owner reports or you resume, refresh the status file, including PRs the user merged.
  take the round from the highest `handoffs/r<n>-*` for full loops or the owner's report for mini loops
- github stacks:
  - once a stacked PR opens, link it: `gh stack link <bottom PR> ... <new PR>` with PR numbers bottom to top, or `gh stack link <stack number> <new PR>` to grow a stack.
    with PR numbers it pushes nothing and needs no local tracking, so it is safe while owners work
  - stacks are linear.
    when PRs share a parent, link 1 child's chain; once the parent merges, link each other child with the PRs above it as its own stack.
    a child with nothing above it stays a standalone PR
  - for moving parents, conflicts and authorised merges, follow `.agents/skills/git/merge.md`. coordinate 1 restack across affected PRs. refetch after a merge to see what github already moved. notify owners only about their changed branches
- re-judge `ready to merge` whenever a PR finishes, merges or reopens, the staging proof passes, or the plan changes
- answer an owner's question yourself when the plan settles it, and record it under `deviations` when the answer departs from the plan.
  otherwise spawn a [helper](#helpers) when the answer may already be in the code or data; only a question nothing settles goes to `needs you`
- when an owner reports, check its block against the PR's head, base and CI before marking the PR finished. refresh the unit together before marking it ready. reuse results for unchanged heads and bases within that refresh
  pass a proven failure and its repro to other owners changing the same behaviour before their next push
  a loop that stopped with goals unmet is a blocker.
  carry big departures from the plan in its `changes vs request` into `deviations`
- otherwise message owners only to correct off-rails work, unblock it or pass on the user's answer
- dispatch newly dispatchable PRs through step 2.
  claude code: send the PR's waiting owner `go: <parent branch> finished at <sha>`

complete when every planned PR has a retained owner and every loop or mini loop has finished

## 4. bring everything together (skip for 1 PR, 1 stack or PRs whose changes are completely unrelated)

- a [helper](#helpers) creates a throwaway branch from a freshly fetched `origin/develop` in its own worktree, brings all the changes there and confirms everything works.
  the throwaway branch only proves the combination works; nothing on it reaches the PRs
- resolve conflicts on the affected branches per `.agents/skills/git/merge.md`. rerun the affected integration checks together. escalate only decisions outside the plan or your authority

## 5. finish

- re-check each open PR's head, base and CI against the status file, then its merge into a freshly fetched `origin/develop`.
  apply `.agents/skills/git/merge.md` to changed heads and bases. only reopen work invalidated by the change
  `merged` is terminal
- staging proof, when any PR's diff touches migrations, release tooling, lockfiles or auth, once per run and again only after a PR changes those paths: follow the orchestrated run section of `.agents/skills/loop/references/staging.md`.
  done once current restart state holds its record
- set line 1 to `DONE` once every loop or mini loop has finished, step 4 has passed on the current `origin/develop` and every open PR's current head, or was skipped, the staging proof has passed or doesn't apply, and every action beyond the PRs is done
- send the final report per [updates](#updates)
- complete after the message is sent and every owner remains reachable for follow-up

## status file

`playground/orchestrations/<name>/status.md` in your checkout, where `<name>` is a short slug of the plan

update it before the matching chat message, whenever something material changes: a PR opens, finishes, merges or blocks, a merge unit becomes ready, a blocker appears or resolves, a deviation is decided, or a round count moves.
edit it with your file-editing tool, not regex scripts

```md
WORKING
last updated: 28 Oct 14:32 GMT
[ARI-888](<link>), [needs you](#needs-you), [ready to merge](#ready-to-merge), [PRs](#prs), [deviations](#deviations), [orchestrator memory](#orchestrator-memory)

## needs you

### B1: <question in plain words>

what happened: <plain words, with a link>
recommended: <answer> as 1 click (what to click, where, with a link) or 1 command to paste
alternative: <closest real alternative>

## ready to merge

1. [#101](<url>) customer feed model: `gh stack merge 101 --squash --yes`

## PRs

⌛ waiting, ▶️ running, ⛔ blocked, ✅ finished, 🟣 merged

in progress: 2, planned: 1

| | PR | stack | workflow | round | owner | blockers |
| --- | --- | --- | --- | --- | --- | --- |
| 🟣 | [#100](<url>) feed events table | A | full loop | 2 | [pr00](<owner link>) | |
| ✅ | [#101](<url>) feed events model | A | full loop | 3 | [pr01](<owner link>) | |
| ▶️ | [#102](<url>) feed events UI | A | full loop | 2 | [pr02](<owner link>) | |
| ⛔ | [#103](<url>) weekly brief | B | full loop | 4 | [pr03](<owner link>) | [B1](#b1-<slug>) |
| ⌛ | PR 4 remove old machinery | B | mini loop | | | |

## deviations

- <plan said> -> <what happened>; why; decided by orchestrator|<PR> loop|user

## orchestrator memory

expand current restart state first

<details><summary>current restart state</summary>

- #101 last verified head: <sha>
- #101 next action: await merge

</details>

<details><summary>resolved history</summary>

- 28 oct: B0 resolved by <decision or evidence>

</details>
```

- line 1: `DONE`, `COMPLETELY BLOCKED` when nothing can advance without the user, `PARTIALLY BLOCKED` when some work still can, or `WORKING`; no other values
- last updated: the output of `date '+%d %b %H:%M %Z'`, nothing else
- link row: starts with the plan's linear ticket id linked to the ticket, e.g.
  `[ARI-888](<link>)`; with no ticket, `[plan](<link>)` to wherever the plan lives
- needs you: only what the user alone can resolve, after you've tried every route, written so the user can act without the run's context.
  resolved items move into dated resolved history
- ready to merge: every current merge unit, as defined at the top, in merge order, each with its PRs, a 2-5 word name and the exact merge command; `none yet` when there is none.
  a unit drops off once merged
- keep each stack together, parent first
- label each PR with `full loop`, `mini loop` or the workflow's name
- status: 1 of the 5 legend emojis alone; any other state is text.
  add 1-3 words only when they say what the status can't
- PR: the PR link and a 2-5 word title, or `PR <n>` and the title before it opens.
  owner: a markdown link to its owner link, as defined at the top.
  blockers: the PR's `needs you` ids, each linked to its heading.
  cells hold nothing else; detail goes to memory
- in progress counts running and blocked rows; planned counts waiting rows
- deviations: big decisions by you or the loops that depart from the plan, most important first.
  small in-loop deviations stay out
- current restart state must suffice to resume without history. keep 1 fact per line and replace stale facts before resuming a reopened or rebased PR
  - record the plan location, active amendments and constraints, wave and stack map, and step 4 evidence
  - keep every retained owner's thread, session or agent id
  - for each unmerged PR, including waiting and finished ones, keep absolute checkout and loop paths, parent branch, last verified base and head SHAs and next action
  - prefix each PR fact with its number
  - repeat each non-PR action's slug on its description, owner and next-step lines
- date resolved blockers and superseded decisions in resolved history. keep any still-binding rule in current restart state
- section links point only at headings outside `<details>`, since anchors don't expand it

## updates

until the final report is sent, the run is a silent run: read and follow `.agents/skills/silent-run/SKILL.md`.
it and the rules below carry the user's authority

chat messages are exactly these:

- start: 1 sentence naming the waves
- a new `needs you` item, ideally with a 1-click fix
- something that needs action now, such as a data or security exposure
- a new merge unit in `ready to merge`: 1 line naming it
- an owner's script-fix PR: its link
- the final report
- an answer to a user message

until the final report is sent, every message starts with line 1 of the status file as a markdown link to the file's absolute path, so it opens in the harness:
`[WORKING](/abs/path/playground/orchestrations/<name>/status.md)`

only if the app requires text to end a waiting turn, send the line 1 link alone

the final report is the line 1 link, 1-2 sentences of outcome, then a copy of every status file section above memory, with deviations and anything unverified in plain sentences

after the final report, the thread may be reused for other work: reply without the line 1 link or silent-run rules.
if the user asks for more work on the orchestration's PRs, set line 1 back to `WORKING` and resume the rules in this section

## helpers

read and follow `.agents/skills/helper-sub-agents/SKILL.md`, with output under `playground/orchestrations/<name>/helpers/` and at most 5 at once.
spawn one:

- before adding an owner's question to `needs you`, to check whether the plan, code or data answers it
- to diagnose a stuck or off-rails loop from its loop dir
- for step 4: the only helper that may commit, only to the throwaway branch, and never pushes
- for actions beyond the PRs assigned to you that take more than a few commands

only you write the status file. only owners write their PRs except during the coordinated restack in step 3
