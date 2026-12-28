---
name: plan
description: write a plan in linear, markdown or chat
---

## destination

- "chat plan" stays in chat
- "md plan" goes in `plans/yyyy-mm-dd-title-plan.md` with today's UTC date
- default to 1 linear backlog issue for the whole plan

## linear

- use `/linear-projects-and-labels` for IDs. set only the workspace team, title, description (plan without title), `Backlog`, current user as assignee, project and applicable labels
- link only relevant user-supplied issues and their applicable sub-issues with `relatedTo`
- append the issue ID in parentheses to every proposed PR title, e.g. `(ARI-123)`
- linear rewrites markdown. replace whole sections by heading and re-read the saved issue

## research

- settle uncertainties with code, measurements or a reproduction. keep the conclusion and evidence
- delegate when it saves time or context. read and follow `.agents/skills/helper-sub-agents/SKILL.md` with up to 5 concurrent helpers and output under `playground/plans/<slug>/helpers/`
- prototype when trying it beats reading. give each prototype its own helper and worktree. only that helper commits and pushes to its throwaway branch
- prototype multiple UI variants only on request
- link supporting research, measurements and prototypes on separate branches. omit chat and worktree-local references

## plan

use `GLOSSARY-MAP.md` and `/git`. start with the title, created and edited dates and PR count

- "tl;dr" - up to 15 lines of standalone prose. quantify the user's problem where possible. spend most of the space on the solution. include surprising exclusions, overall risk and total estimated code diff
- "unresolved questions" - always include this section, even if "none". group decisions the user needs to make with options, recommendation, trade-offs and consequences

below the summary, state each fact once. include only what changes implementation or review

- user stories - for features, group acceptance criteria by user goal. number the stories, "as a <role>, i want <behaviour>, so that <benefit>"
- rollout - for multiple PRs or blocking actions, use 1 line per parallel track, e.g. `pr1 -> pr2` and `pr3`
  an arrow means the next PR builds on a finished one, merged or not. shape the tracks so that agents can finish as much as possible before the work needs a human, e.g. when pr3 needs both pr1 and pr2, build those 2 in parallel, then stack them as `pr1 -> pr2 -> pr3`
  add words only for required actions, e.g. `pr1 -> deploy to production -> pr2`
- shared decisions - capture surprises, trade-offs and how data stays correct between deploys. name interfaces and changed tables, columns and types. use code or a short call tree when clearer
- testing decisions - use `/tdd` and `/tests`. prefer the fewest existing high-level seams. cite prior art for unusual choices and raise new seams under unresolved questions

## PRs

split by risk into verifiable slices that each fit a fresh context window. put enabling refactors first
keep a behaviour with its callers and proof. separate independently shippable changes with unrelated risks
when PRs share a state transition, give it 1 owner and a shared example that both sides can test. e.g. opening a search result hands the destination an authorised id and checks arrival. keep the destination's save behaviour unless the goal requires changing it
when a wide change cannot land green at once, introduce the new form alongside the old, migrate callers in batches, then remove the old form

give each PR a number and a scoped title per `/git`

- contract - what a reviewer can observe to verify the change
- risk - low, medium or high. say what could go wrong in this PR, including easy-to-miss edge cases
- estimates - additions, deletions and net lines for code and for tests/docs/etc. separately
- steps - only ordering constraints or actions the contract doesn't imply
