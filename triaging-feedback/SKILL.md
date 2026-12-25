---
name: triaging-feedback
description: use when deciding which review feedback to address/skip
---

## what to address

- judge feedback against the request and behaviour to preserve. check the current code and take human feedback first
- address missed requirements, failing gates caused by the change and concrete regressions
- judge the impact from a repro or a reachable code path, even for rare failures. severity labels alone are insufficient
- skip unrelated defects, speculative hardening and preferences. file real unrelated defects with `/file-issue`. weigh other improvements against the cost and risk of another change and review
- in loops and mini loops, skip optional cleanup from round 1. revisit skips only when the code or evidence changes
- record address or skip with a reason for each distinct finding. ask only about consequential choices the request leaves open

## fix the cause

- group findings by the behaviour that must hold, even across reviewers and rounds
- on the first failure, vary the inputs or event order that triggered it and check related paths. fix confirmed variants together
- check both sides of a guard, e.g. prevent a lossy save and keep valid older records editable
- if another variant slips through, revisit the shared assumption before adding another exception
