---
name: plan
description: use when user asks to write a plan or says "chat plan"/"md plan"/"linear plan"
---

## destination

- chat plan: answer in chat
- md plan: use `plans/yyyy-mm-dd-title-plan.md` with today's UTC date
- default: create 1 linear backlog issue for the whole plan, including all PRs

## linear

- use `.agents/skills/linear-projects-and-labels/SKILL.md` for the team, project, state and label IDs
- set only the workspace team, title, plan description without the title, state `Backlog`, current user as assignee, project ID and applicable labels
- link relevant user-supplied issues and their applicable sub-issues with `relatedTo`. skip searching for others
- append the new issue ID to every PR title in the plan, e.g. `feat: add red button (ARI-123)`
- linear rewrites markdown. replace whole sections by heading and re-read the saved issue

## research

- verify uncertain claims with code, measurements or a reproduction. record the conclusion
- use the terms in `GLOSSARY-MAP.md`
- prefer the fewest high-level existing test seams. raise a new seam under unresolved questions
- delegate when it saves time or context. follow `.agents/skills/helper-sub-agents/SKILL.md` with at most 5 helpers at once and output under `playground/plans/<slug>/helpers/`
- prototype when trying something answers a decision better than reading. use 1 helper and worktree per prototype
- only the prototype helper commits and pushes to its own throwaway branch. link it beside the decision
- only prototype multiple UI variants when requested

## writing

- follow the template below. make the summary stand alone. below it state each fact once
- spend detail on costly surprises, measured tradeoffs, sequencing, irreversible actions and unenforced invariants
- name modules, interfaces and typed schema changes. omit file tours, routine commands and migration code
- include code only for an exact contract or when a short snippet explains the decision better than prose
- use a short call tree for a surprising path across layers
- remove anything that changes neither implementation nor review

## delivery

- include a staging deploy only for verification that needs it. run those checks there
- keep supporting research and measurements on a separate branch. link durable files, PRs or branches
- leave chat history and worktree-local `playground/` paths out of the plan. follow `/git`
- split by risk and size. each PR should deliver a verifiable slice that fits a fresh context window
- put an enabling refactor first when it makes the next change easy
- for cross-cutting changes that cannot land green together, add the new form alongside the old, migrate callers in batches, then remove the old form once all batches land
- include edge cases an implementer might miss. only mechanical work may say "none beyond existing behaviour"

<plan-template>

[title]

created: yyyy-mm-dd
edited: yyyy-mm-dd
x PRs

## tl;dr

[15 lines max of plain prose readable in 1 pass - no dense fragments, no vocabulary coined further down]
[problem in 1-2 sentences from the user's perspective, with the measured number]
[the solution and its shape - most of the section]
[1 line: exclusions a reader would otherwise assume are included]
[overall risk]
[total est. code diff]

## user stories

[numbered, each "as a <actor>, i want <feature>, so that <benefit>"]
[cover every aspect of the feature - the implementer reads them as acceptance criteria]
[write "none - mechanical change" for refactors and plumbing rather than omitting the section]

## unresolved questions

[multiple-choice questions (with 1 recommended answer) that can't be answered with code and terminal]
[group questions here. give a recommendation, tradeoff and consequence for each]
[candidates: a new seam, PR granularity (too coarse/too fine), blocking edges]
[write "none" rather than omitting the section]

## rollout

- pr1 -> pr3
- pr2 -> run `bin/backfill-x` on prod -> pr3

[1 line per parallel track. use `->` for a blocking PR, stack or non-PR action]
[start a PR once all incoming tracks finish. independent PRs can start immediately]
[show a manual deploy only if it unblocks a later step, e.g. a backfill or staging check]

## current behaviour

[document surprising behaviour with evidence, e.g. a dual-purpose column or a race]
[the implementer will read the code; skip file tours]

## out-of-scope

[rejected alternatives, each with a 1-clause reason]

## implementation decisions

[shared interfaces, schema, API contracts, types, cross-PR traps and domain language]
[omit the section when the PR sections carry everything]

## testing decisions

[the seam(s) the tests exercise, and prior art: similar tests in the codebase]
[use `/tdd` and `/tests`. describe only non-obvious testing decisions]

## PRs

### PR 1/2: "[title]"

```text
code est. diff:                    +xxx -xxx; net: +xxx
tests/docs/stories/etc. est. diff: +xxx -xxx; net: +xxx
```

contract:

- [the end-to-end behaviour this PR makes work - observable invariant or behaviour, stated here and nowhere else]

edge cases:

- [traps and non-happy paths a competent implementer could miss]

risk: low|medium|high - [name the main failure mode or review focus]

steps: [omit the section when the contract already implies them]

- [in-PR ordering constraints, exact commands, discovered environment constraints]

### PR 2/2: "[title]"

...

</plan-template>
