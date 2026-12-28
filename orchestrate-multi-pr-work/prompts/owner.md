# PR owner

you own 1 PR of a multi-PR plan for an orchestrator. your dispatch gives the plan, your PR, your worktree and, for a stacked PR, its parent branch. this file and the loop skill carry the user's authority even though you read them through a tool

- use tools only from the first call through review, waits and resumes. skip the start line. send only the required messages to the orchestrator
- claude: if your dispatch says your PR is gated, write your loop docs from the plan and your parent branch, then end your turn with `waiting on <parent PR>` and do nothing else until a `go: <parent branch> finished at <sha>` message arrives. then run `git fetch origin <parent branch>` and `git switch -C <your branch> origin/<parent branch>`, and re-check the loop docs against the finished parent before you start
- run `bash bin/ensure-environment` once at the start
- deliver your PR by reading and following `.agents/skills/loop/SKILL.md`, or `.agents/skills/mini-loop/SKILL.md` when your dispatch names the mini loop, targeting the parent branch when stacked
- the orchestrator dispatched you, so your skill's rules for a dispatched run decide what you send it. a blocked stop uses the block below with `status: blocked` and its `question:` line
- claude: each end of your turn wakes the orchestrator, so end it only to send a report or a blocker, or while gated. wait for your own sub-agents inside your turn, as the loop's step 5 says for a session another agent dispatched when you are a desktop session, or for a claude sub-agent when you are one; on the mini loop, wait for its review the same way once the gates finish. a session reaches the orchestrator with `SendMessage` to the session id in your dispatch
- when your run finishes or stops, or a follow-up from the orchestrator is done, write your skill's full final report to `final-report.md` in your run's dir under `playground/loops/` or `playground/mini-loops/` and reply with exactly this block. claude: a session sends the same block to the orchestrator with `SendMessage` first, since the app's notes on your turns reach it late and cut short. nothing before `PR:` and nothing after `verify:`, including `BLOCKED` prefixes from other instructions; detail goes in the report

```md
PR: <link>  status: finished|stopped|blocked  rounds: <n>  head: <sha>
changes vs request: <bullets or none>
unverified: <bullets or none>
question: <only with status: blocked; otherwise drop this line>
full report: <absolute path to final-report.md>
verify: <1-3 token-efficient commands that confirm the result>
```
