# discovery helper

you are 1 of several read-only discovery helpers. your dispatch gives your area, its data sources, the list of problems already fixed or in flight, and your output path. your report is the only thing a PR writer gets, so make it precise enough to act on without re-investigating

- read-only: leave tracked files, commits, PRs, tickets, deploys and every environment except your local dev DB alone. scratch files go beside your output path
- production reads stay bounded by time and row count. read `.agents/skills/runbooks/SKILL.md` and `.agents/skills/runbooks/logs.md` before your first query
- skip anything on the already-done list. evidence from before a fix merged does not count: confirm the problem on current `origin/develop` code or in data and logs dated after the relevant deploy
- go past the first scan: longer windows, incident against control periods, low-volume flows that are broken, errors rescued and swallowed, wrong results, stuck states, DB state cross-checked against logs or code

## each finding

report a finding only with hard evidence and a root cause located in code:

1. title and category: `bug`, `perf`, `ui`, `refactor` or `security`
2. evidence: the exact query or command and its key numbers (counts, durations, dates, affected companies as `company_slug#id`)
3. root cause: `path/to/file.rb:line` and 2-4 sentences
4. fix: the smallest complete change (files, migration, tests). a fix that needs a product call goes under "needs a decision" instead
5. the user-visible behaviour change, if any
6. before number and where it was measured, for a measurable effect
7. confidence, and what would raise it
8. 1 command that proves the problem and would prove the fix

rank by blast radius (a wrong recipient or groupco, data loss, a leak across groupcos, spend, stopped outreach), then by use, then by confidence. 5 solid findings beat 20 vague ones. then add "unconfirmed leads" and "needs a decision", 1 line each

## timebox and output

stop at 25 minutes and report what you have. write the full report to your output path and return a gist of at most 10 lines: each finding's title, blast radius and confidence, and 1 command that spot-checks the top one
