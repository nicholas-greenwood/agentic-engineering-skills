---
name: pr
description: use before opening a PR or writing PR description
---

open a ready PR targeting `<base>`: the parent branch for a stacked PR, otherwise `develop`

for description-only requests, use the description rules below and leave packaging to an authorised PR flow

## workflow

- inspect branch status, commits, changed files and the uncommitted diff against the intended base
- follow `/git` and `/repo-writing-style`. use passing evidence only while the verified diff is unchanged
- when opening a PR, branch off the base if detached or on it. commit and push the intended changes
- opening a PR authorises that push and publication only for this flow
- create with `gh pr create --base <base> --title "<title>" --body-file -` and a quoted heredoc
- for stacks, use `gh stack link <bottom PR> ... <new PR>` immediately after creation
  skip linking when the parent already has a child outside this linear chain
- add your thread with `bin/pr-add-contributor`
- once the URL exists, add [file links](file-links.md) with `gh pr edit <pr-url> --body-file -`
- preserve others' text and contributor links. return the PR URL
- the only label to add is `skip-backend-stress` when backend changes leave concurrency, async work, retries, locks and test synchronisation unaffected.
  remove it otherwise

## description

- keep it short and skimmable, using UK english and ASD-STE100 simplified technical english; use the glossaries in `GLOSSARY-MAP.md` for domain terms when needed
- write 1-3 short summary bullets; combine related points to stay within 3
- use digits for quantities in PR titles and description prose by default, e.g. `emit 1 warning`.
  keep number words in established names and code identifiers
- use `->` for abbreviated before/after comparisons
- keep prose at most 150 words by default, excluding headings, diagrams, image links, and contributors; small changes need less
- add detail beyond this only for a material risk, recovery step, or rollout requirement a reviewer needs to decide whether to merge
- give each fact 1 home; keep implementation detail or unchanged behaviour only when it explains the change, a tradeoff, or rollback
- describe the final diff for a reviewer without the chat history
- when there is a linear ticket, put 1 standalone markdown link labelled with its ticket ID above the final `contributors:` line; omit it when there is no ticket
- link to the ticket only, omit per-ticket PR numbering or attribution such as `PR 4/4 of` and stacked PR links
- choose changed-file links using [file links](file-links.md); prefer whole-file diff links for an overview and line/range links for a specific review point
- keep review links inside the PR; show unchanged files as code paths, and refresh affected links after file renames or line changes
- a diff that touches a non-test, non-story `.tsx` file under `app/javascript` needs an uploaded visual or, when nothing a user sees changes, the text `no visual change` - checked by ci

use this body shape, omitting optional sections and replacing all placeholders:

```md
why and what changed:
- <problem or reason, then resulting behaviour>

merge danger:
- door: <1-way, 2-way, or unknown>, <rollback or recovery>
- db migrations: <outcome using a format below>
- blast radius: <affected users, tenants, workflows, or consumers>
- <high|medium|low>: <material remaining risk and why it was not verified>

verification:
- <manual check or smoke test and observed result>

visual verification:

| before | after |
| --- | --- |
| ![before](<uploaded URL>) | ![after](<uploaded URL>) |

[<linear ticket ID>](<linear ticket URL>)

contributors: <agent thread links>
```

### why and what changed

- start with why, then the concrete change in behaviour
- for a complex change, use the smallest useful view: a mermaid workflow, pseudocode, a shallow call/file/component tree, or a short diff sketch
- place the visual next to the point it explains; use prose alone when it is clearer

### merge danger

- always state the door and actual blast radius; a small diff can affect every tenant
- use `2-way` when reverting the code restores the previous behaviour without data repair or undoing external effects
- use `1-way` for destructive data changes
  or hard-to-reverse effects; state the recovery needed, even if code can be reverted
- use `unknown` when reversibility is unresolved, and name the missing evidence
- name the affected surface, users/tenants, or consumers rather than a vague size label
- include material remaining risks as `high`, `medium`, or `low`, highest first; state the failure and why it was not verified
- omit the risk bullet when none remains; add required rollout or recovery steps here when needed
- place `- db migrations: ...` directly below `- door: ...`, using the matching format below; follow `/rails-migration-conventions` when migrations exist

```md
- db migrations: none
- db migrations: passed on a production snapshot for <commit>; [log](<url>)
- db migrations: failed; <reason>; do not merge
- db migrations: not run; blocked by <reason>; do not merge
```

### verification

- show concrete before/after evidence when available: manual checks, smoke tests, API or console output, or measured behaviour
- for a change with a measurable effect, give before and after numbers, label estimates, and explain how the results may differ from real use
- for performance changes, capture the baseline before editing or measure the base revision separately.
  repeat the same operation under comparable conditions, e.g. `local inbox initial load, warm cache: 2.4s -> 0.8s`.
  CI requires a measured pair for same-repo, non-bot `perf:` PRs.
  if measurement is blocked, report the gap and leave the check unresolved
- report checks actually performed and their observed results; if the before state was not captured, say so when it matters
- keep unit tests, linting, formatting, type checks, builds, CI, and code review out of this section unless it was the goal of the PR
- skip this section when there is no manual or smoke-test evidence

### visual verification

- for all user-visible changes, or when visuals help review:
  - include browser evidence from our app or other sites, dashboards and prototypes when it helps explain or verify the change
  - use `/agent-browser` for screenshots of useful static states
  - use `/record-video` when full flow, motion, interaction or state persistence needs demonstrating
  - inspect screenshots, videos and visible URLs for private data before uploading; redact without hiding behaviour needed as proof
  - upload using `/github-image-upload` and include the result in the description
- for before/after comparisons, capture the base and changed versions in the same state, with matching viewport, data, and crop
- for before/after comparisons, use 1 2-column table per pair, as above; other visuals can use other formats
- when an element appears after an animation, wait for it to finish, ie add a 1s delay before capture
- if a before capture is unavailable, label the available visual accurately and explain the gap briefly
- skip this section when there are no visuals
- to save time, you can use a sub-agent for capture
