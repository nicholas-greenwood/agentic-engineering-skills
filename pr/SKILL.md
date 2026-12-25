---
name: pr
description: open a PR or write its description
---

follow `/git`. for description-only requests, leave commits, pushes and PR creation alone
for `warehouse-models` or `ingestion-pipelines`, follow [data repo PRs](data-repos.md)

## opening a PR

- check the branch, commits and uncommitted changes against the base (`develop` or the stack parent). reuse verification only for the same diff
- branch if detached or on the base. a request to open a PR authorises committing and pushing the intended changes for that PR
- open ready for review with `gh pr create --base <base> --title "<title>" --body-file -` and a quoted heredoc
- immediately link a stack with `gh stack link <bottom PR> ... <new PR>` unless the parent has another child outside this chain
- once you have the URL, add [file links](file-links.md) with `gh pr edit <pr-url> --body-file -`. preserve others' text and contributor links
- the only label to add is `skip-backend-stress`, for backend changes that leave concurrency, async work, retries, locks and test synchronisation unaffected. remove it otherwise
- return the PR URL

## description

write a summary for a reviewer without the chat, not a record of the work. use simplified technical english (ASD-STE100) and terms from `GLOSSARY-MAP.md`

- keep what changed and improved, the cause in 1 clause, what it costs and which problems remain. leave history, implementation detail and routine checks to the diff and commits. mention unchanged behaviour only where it marks the limit of the change
- pick the length before drafting, from what the reviewer must know to judge the merge: about 500 characters of visible text for a small PR, 700 for a routine one, 1200 for one that changes many behaviours or places, and as many as it takes when a PR genuinely needs more
- give each bullet 1 point in short sentences
- the draft is done once you have run `wc -m` on its visible text and it is near the length you picked. until then, drop whole facts, starting with low risks, then method and supporting numbers
- when refreshing after more work, rewrite for the final state instead of adding to the old text

```md
why and what changed:
- <what improved and at what cost, with measured before -> after figures and units>

merge danger:
- door: <1-way, 2-way or unknown>, <recovery>
- db migrations: <use the matching line below verbatim, filling placeholders>
- blast radius: <affected users, tenants, workflows or consumers>
- <high|medium|low>: <remaining risk and why it was not verified>

verification:
- <manual check or smoke test and result>

visual verification:

| before | after |
| --- | --- |
| ![before](<uploaded URL>) | ![after](<uploaded URL>) |

[<linear ticket ID>](<ticket URL>)

contributors: <agent thread links>
```

use only these sections. omit absent risks, empty verification sections and missing tickets. link the ticket alone, without PR numbering or stack links
keep links to changed files inside the PR. show unchanged files as code paths

### why and what changed

- lead with the benefit in 1-3 short bullets. when numbers don't help, show what a user can do now
- for measured changes, usually give the workload size, exact before -> after values in the same unit and the percentage change
  `local all mail search across 60k messages: 562ms -> 337ms (40%)`
- say where the measurement ran and how the data relates to production. label estimates
- give each fact once. use a diagram, call tree or diff sketch when clearer than prose

### merge danger

- always state the door, db migrations and blast radius. even a small diff can affect every tenant
- use `2-way` if reverting code restores behaviour. use `1-way` for destructive changes or hard-to-reverse effects, including external ones. for `unknown`, name the missing evidence
- check your notes for what could change whether, when or how to merge: a case the change still gets wrong, a missed target or an unproven main claim. list these highest first and leave out risks nobody would act on. include any required rollout or recovery steps
- follow `/rails-migration-conventions` for migrations

```md
- db migrations: none
- db migrations: passed on a production snapshot for <commit>; [log](<url>)
- db migrations: failed; <reason>; do not merge
- db migrations: not run; blocked by <reason>; do not merge
```

### verification

- keep results in the opening. use verification for the checks that best prove them and any material gap. mention automated checks and reviews only when they are the goal
- for performance, follow the [benchmark guidance](../tests/performance.md)

### visual verification

- show every user-visible change. for non-test, non-story `.tsx` files under `app/javascript`, include a github attachment or `no visual change`
- use `/agent-browser` for static states and `/record-video` for flows, motion or persistence. allow 1s for animations before capture
- delegate capture when it saves time
- inspect captures and visible URLs for private data. redact before uploading with `/github-image-upload`
- match state, viewport, data and crop across revisions. if the before capture is unavailable, label what you have and explain the gap
- use 1 before/after table per pair. show each distinct change once with a tight crop. lead with desktop pairs, name pages that repeat the change and collapse full-page context. include phone screenshots only for the [mobile version](../ui-ux/SKILL.md#mobile), in their own group
