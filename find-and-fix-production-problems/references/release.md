# release

1 release and 1 watch per run. the owner merges and deploys; you prepare the rest and leave the timing to him, with no nudges to deploy

1. batch: the release carries every PR the owner has merged during the run. a PR merged after the release waits for the next run, unless it stops an active data or security exposure or customers being harmed now: only that earns a second production release
2. dry run, per `/railway`: `bin/railway deploy -e production --hash <FULL_SHA> --dry-run` from a checkout at the `origin/develop` tip that holds the batch. it gives `PREV` (the older of the live web and worker SHAs), `TARGET`, every CI workflow state and the migrations. hold until every workflow on `TARGET` has passed or skipped. with migrations, write their consequences into the release section per `/railway` `### migrations` and dry-run again with `--confirm-migrations`, so the printed command carries it
3. combined proof: have a helper review `PREV..TARGET` for interactions between PRs in the critical areas of the [focus order](../SKILL.md#focus-order); CI on `TARGET` already tests the combination
4. staging: release the candidate there only when it holds a change that can go irreversibly wrong in production and staging can show it, or a change to the release machinery. check `bin/railway releases -e staging` first and treat a competing deploy as `AGENTS.md` says
5. watch list: run `.agents/skills/watch-deploy/SKILL.md` step 1 on `PREV..TARGET`, adding each PR's own post-release signal and the before and after numbers from its description. when the payoff is still in question, record a comparable production cohort, the outcome that would justify keeping the change, and a counter-metric where the change trades 1 cost for another. the owner's go on the command is his agreement to the list
6. keep a `## release` section at the top of the status file, rewritten in place:
   - state: `READY TO RELEASE`, `HOLD: <why>` or `RELEASED <sha>`
   - the approval command the dry run printed, verbatim, run from a checkout at `TARGET` after `git log --oneline <TARGET>..origin/develop` prints nothing; if it prints commits, redo steps 2-5 on the new tip
   - what goes out: user-visible changes, most disturbing first, naming each 1-way door and migration
   - the staging proof, or why none was needed
   - owner actions after the release, or `none`
   - the watch list link
   - track merged, deployed and outcome verified separately. the outcome stays pending until comparable production evidence is available
   - if the command ends `FAILED` or `PARTIAL OR UNCERTAIN`: rerun nothing and tell the orchestrator
7. tell the owner in 1 line once the state is `READY TO RELEASE`. when `bin/railway releases -e production` shows `TARGET` uploading, hand the whole watch to a sub-agent per `watch-deploy`, telling it the watch list in its `OUT` is agreed and stays. relay its `PROBLEM FOUND` statuses and its report; its red findings join the queue through step 3 of the skill
