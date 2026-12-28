# staging proof

the steps behind the staging proof in step 8 of [the loop skill](../SKILL.md)

1. branch `<loop-name>-staging-proof` off the final head, since git refuses `staging/<name>` beside the branch `staging`. rebase it on current `origin/develop` and push only it, leaving the PR branch and a stacked PR's parent untouched. resolve a conflict there first in the PR whose commit conflicts: yours per `<editing>`, a parent only through its owner
2. if `bin/railway releases -e staging` shows another deploy in flight, wait for it, never replace it, and name its branch, or its commit when no branch shows, with the github link in the final report
3. deploy the staging branch per `/railway` (`bin/railway deploy -e staging --branch <staging-branch> --hash <full sha>`) and smoke-check the change with the staging checks in `.agents/skills/watch-deploy/SKILL.md`
4. once it passes, save the final head, the deployed SHA and what you observed to `evidence/staging.md`, linked under the final report's `## validation`; a failure is a finding for another round
5. then delete the branch

done when the proof holds per step 8

## orchestrated run

for step 5 of `.agents/skills/orchestrate-multi-pr-work/SKILL.md`:

1. the branch is the throwaway branch of that skill's step 4, built by its helper even when step 4 was skipped: 1 branch that holds the whole run's changes rebased on current `origin/develop`. push it yourself
2. follow steps 2 and 3 of the list above for that branch
3. record its PR heads, the deployed SHA and what you observed in current restart state
