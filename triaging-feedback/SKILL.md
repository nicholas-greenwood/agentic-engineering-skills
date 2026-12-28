---
name: triaging-feedback
description: use when deciding which review feedback to address/skip
---

## what to address

- judge feedback against the request and behaviour to preserve. check the current code and take human feedback first
- address missed requirements, failing gates caused by the change and concrete regressions
- when attribution is unclear, compare the same case before and after the PR's changes. an existing failure belongs here only if the request covers it or the diff makes it worse
- judge the impact from a repro or a reachable code path, even for rare failures. severity labels alone are insufficient
- skip unrelated defects, speculative hardening and preferences. file real unrelated defects with `/file-issue`. weigh other improvements against the cost and risk of another change and review
- in loops and mini loops, skip optional cleanup from round 1. revisit skips only when the code or evidence changes
- record address or skip with a reason for each distinct finding. ask only about consequential choices the request leaves open

## fix the cause

- group reports across reviewers, CI and rounds by root cause and fix. keep every repro and source. separate independent causes even when the symptom matches
- give the implementer the failure, a working case to preserve and the repro. apply [regression checks](regression.md) to the group
- when the same behaviour breaks again, trace it from the original PR base. try deleting the new branch or using the existing source of truth before adding another exception. replay earlier repros and flag the recurring behaviour for the next review
