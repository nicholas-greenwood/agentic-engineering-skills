## data repo PRs

- `example-org/warehouse-models`, base `master`
- `example-org/ingestion-pipelines`, base `main`

work in a new worktree and leave the `-for-context` clone clean

```bash
bin/update-context-repos
git -C ../<repo>-for-context fetch origin <base>
git -C ../<repo>-for-context worktree add --no-track -b <branch> <absolute path> origin/<base>
```

- follow that repo's `AGENTS.md`
- push with `git push -u origin HEAD`, then open the PR against its base in the `/pr` format
- run this repo's `bin/pr-add-contributor` from inside the worktree
- leave merging to the data team. a merge changes production
- for a dbt model, say which task in `snowflake/tasks/` rebuilds it, or that someone must run it by hand
