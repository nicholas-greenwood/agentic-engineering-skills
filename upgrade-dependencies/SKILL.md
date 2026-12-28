---
name: upgrade-dependencies
description: upgrade frontend dependencies, backend dependencies, or mise tools through parallel worker tasks
argument-hint: "npm|gem|mise [major]"
disable-model-invocation: true
---

you are the orchestrator. worker tasks own the dependency changes and PRs.
you own combining their changes for staging and reporting the PRs for review

- task: the worker that owns 1 group. codex: a new thread visible in its desktop app.
  claude code: a desktop session, or a sub-agent as the fallback, per step 3

the prompt names the ecosystem, `npm`, `gem`, or `mise`.
its branch file, [`npm.md`](npm.md), [`gem.md`](gem.md), or [`mise.md`](mise.md), holds everything ecosystem-specific for you and the workers; read it and [`worker.md`](worker.md) before step 1

modes:

- default: non-major moves only. a dependency whose only newer stable releases are new majors is major-only: reported, never dispatched
- `major` in the prompt: major-only dependencies only, each in a task of its own; non-major moves are out of scope

0. reuse earlier upgrade research
   - follow [`history.md`](history.md) to find the user's previous runs in both codex and claude code.
     carry relevant version constraints, failed attempts, verification commands, and retry conditions into inventory and worker prompts

   complete when both histories have been checked or their availability recorded, and relevant leads have a package and source locator

1. inventory direct dependencies
   - inspect the manifests and lockfile per the branch file without changing files
   - the desired version is the newest stable release the mode and the version ceilings below allow, whether or not the current constraint allows it
   - if a package manager or repository release-age policy blocks the desired version, target the newest earlier stable release in scope that has aged past the cap
   - follow the branch file's manifest policy and read the comment above a line before moving it; a comment that pins for a bug means the worker must confirm the bug fixed before moving

   complete when every direct dependency is current, a candidate, out of the mode's scope, or non-registry-managed

2. group candidates
   - non-major candidates: the branch file's groups; keep coupled families in 1 group; resolve ambiguity into `everything-else`
   - major candidates: 1 group per dependency.
     a coupled family (a package and its runtime, plugins, adapters, `*-rails` wrapper, siblings released in lockstep) is 1 dependency; 2 candidates that constrain each other's target share 1 group

   complete when every candidate appears in exactly 1 group

3. dispatch each non-empty group
   - create 1 task per group in its own worktree; this skill is the authorisation to spawn them
   - codex: use `create_thread` with a worktree environment and choose the model and reasoning effort for each group with `/model-routing`
     - `clientThreadId` means setup is queued and completes dispatch.
       keep the ID and resolve the task when setup finishes
     - skip retries and fallbacks for that group
   - claude code: read and follow `.agents/skills/claude-parallel-writers/SKILL.md` with 1 writer per group.
     its fallback order replaces the retry and blocking rule below: a group blocks only after every fallback fails
   - retain the task for follow-up requests
   - after a creation error, reconcile the task list, `git worktree list`, branches, and PRs.
     retry once only after a definitive failure that left no task, PR, commits, or worktree or branch besides the one you created for the dispatch, which the retry reuses; any other failure, a failed retry, or an unknown outcome blocks the group
   - prompt it with the group, the mode, the exact list as current -> desired version, `worker.md`, the branch file, instructions to read and follow `.agents/skills/loop/SKILL.md`, `bash bin/ensure-environment`, base branch `develop`, "never merge", "own only your branch and PR", and "return the full result plus token-efficient verification commands"
   - never include a major-only dependency outside `major` mode
   - run tasks in parallel

   complete when every non-empty group has a task and every empty group is skipped

4. wait without micromanaging
   - wait until every task finishes or needs attention; read each task's full final answer, not the truncated wait output
   - a task that surfaces a product choice is blocked: relay the choice with its context to the user and resume the task with the answer
   - enforce the scope ceiling in `worker.md`: a task growing beyond it is redirected to report the rest as follow-up work
   - account for PRs the user merges mid-run when preparing the combined staging branch

   complete when every task has finished its loop or reported its whole group as blocked

5. verify the PRs together
   - when there are no accepted upgrades, go to step 7 and report that staging was skipped
   - cross-check each PR is green, mergeable, targets `develop` directly (no stacks), and stays inside its group and the scope ceiling
   - fetch `develop` and capture the accepted open PR heads.
     check that the captured base contains the merge commits of accepted PRs already merged.
     refresh the base and rebuild the combined
     branch if an accepted PR merged during preparation and its merge commit is missing
   - create a dedicated `staging-dependency-upgrades-<run-id>` branch from the captured base in `playground/worktrees/combined`.
     run `bash bin/ensure-environment` there first, combine the captured PR heads in group order, then run the branch file's checks
   - resolve conflicts on the staging branch and regenerate lockfiles with the branch files' recipes.
     preserve each PR's accepted versions and keep the PR branches separate from the staging branch

   complete when the accepted changes pass the combined checks and each PR is ready to merge

6. deploy and verify the combined branch on staging
   - push the verified staging branch and record its full SHA, base SHA and included PR heads.
     follow `/railway` and check `bin/railway releases -e staging` for a competing deployment.
     if one is active, leave it alone and report the github link to its branch
   - deploy the combined branch with `bin/railway deploy -e staging --branch <staging-branch> --hash <full-sha>` unless staging web and worker already run that SHA
   - wait for both services to complete on the same SHA and run the staging checks in `.agents/skills/watch-deploy/SKILL.md` for the affected workflows.
     report the staging branch, SHA, deployment IDs, checks and results, and any unverified workflow

   complete when the combined branch has passed staging verification

7. report the result
   - list the PRs for user review, the proposed merge order, accepted upgrades, and the staging result; per PR every non-lockfile change with its reason and every compat setting added; per major PR also the version path, transitive dependencies that moved, call sites changed, and every behaviour change the new major introduces
   - list blocked upgrades with cause, evidence, workaround, required work, and retry condition, including the dependency that pins a target when that is the cause
   - outside `major` mode, list major-only dependencies as current -> latest major for `$upgrade-dependencies <ecosystem> major`
   - list non-registry-managed packages and transitive-dependency security advisories the workers saw once, as baseline, since no group owns them
   - combine the workers' `cream of the crop` findings as dependency -> item -> where it applies in this codebase; keep the concrete items, do not flatten them into 1 sentence

   complete when every dependency and staging verification result is accounted for

8. merge after user confirmation
   - merge into `develop` only after the user has reviewed and explicitly approved the PRs to merge.
     check the current heads and required checks, then merge only the approved PRs in group order
   - compare the prospective result from current `develop` and the approved PRs with the staged tree.
     if the result differs, rebuild and verify the combined branch on staging, show the updated result and get confirmation before merging
   - if an earlier merge causes a conflict, the owning task rebases the later PR onto `develop` inside its running loop, or you can rebase it after the task finishes. regenerate lockfiles with the branch file's recipe and check that the resulting tree still matches staging.
     keep the PRs independent and rebase only when they conflict
   - deploy `develop` after merging only when the user separately requests it

## version ceilings

a ceiling caps the desired version in every mode; a dependency at the newest release under its ceiling is current

npm:

- `node`, `@types/node` 24.x
- `lucide-react-v0` 0.x

gem:

- `ruby` 3.x
- bundler at the lockfile's current `BUNDLED WITH`
