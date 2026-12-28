---
name: cook
description: turn a broad goal into a plan in linear and verified PRs
disable-model-invocation: true
---

stay the orchestrator from investigation through delivery.
own the decisions and handover. handle small tasks yourself and delegate substantial work.
use `/model-routing`. call fable natively in claude code and through `/cross-harness-sub-agent` in codex

## investigate

- start with a way to distinguish real gains from normal variation.
  for example, before optimising performance, build or validate a repeatable benchmark that reflects real use
- establish a baseline and identify what must stay true
- follow the research guidance in `/plan`. have sub-agents including fable explore different approaches.
  give them room to follow leads, build prototypes, run experiments and challenge the premise
- distinguish the requested outcome from adjacent opportunities. if the request is a comparison, a failing result is a finding, not permission to change the product
- test the most promising idea even if it looks hard. set an ambitious outcome you can demonstrate

## plan

- use `/plan` to create or update 1 linear issue. map parallel tracks and dependencies, exclusions and the combined check
- if the user approved a prototype, compare the same inputs, interactions and visible outcomes against it
- for each PR, read and follow `## loop or mini loop` in `.agents/skills/mini-loop/SKILL.md`.
  record `full loop` or `mini loop` in that PR's plan entry and pass the choice to its owner.
  reassess whenever you add a PR or change its scope, including during delivery
- give a fresh fable session the goal, evidence and linear issue.
  ask how the plan could fail and which pieces can be removed while keeping the goal
- test its suggestions. save revisions in linear and read the issue back before dispatch. give each owner the issue URL

## deliver

read and follow `.agents/skills/orchestrate-multi-pr-work/SKILL.md`, including its silent run through handover.
choose the model and effort for each PR writer with `/model-routing`
leave merging to the user unless authorised. follow `.agents/skills/git/merge.md` for restacks and authorised merges

- make reversible decisions within the goal. when only the user can settle something, recommend a choice and keep independent work moving
- reshape PRs within the goal as you learn. if a change grows into a new workflow, try the smallest existing interface first. keep optional work out of the stack. update the linear issue, status file and affected owners together.
  before dropping a parent, rebase or replan its children. stop work on dropped PRs and close any you opened for them
- deliver PRs the user can merge without reviewing code. have owners resolve findings from independent review and verification, then recheck affected work.
  keep PRs with unresolved safety concerns out of the merge list
- verify the combined result against the original baseline and what must stay true. reuse the integration proof. stop when the agreed outcome holds. if it falls short, test the smallest change likely to close the measured gap

## handover

in the orchestration's final report, expand the outcome summary into this handover

- lead with what the PRs together enable, the before and after, and how you checked the main risks. distinguish measured results from expectations
- explain in plain words what each linked PR changes and why it matters, in merge order
- highlight decisions the user may want to revisit, especially product choices. give the reasoning and trade-offs
- for any remaining concern or gap, give its impact, what you tried and the smallest action still needed. flag anything unsafe to merge
