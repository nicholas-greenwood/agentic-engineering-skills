---
name: writing-skills
description: use when adding or editing agent instructions
---

start with 1 line for the decision an agent would otherwise get wrong
prefer revising an existing rule. keep another sentence only if it changes what the agent does

- keep local choices and costly surprises. leave the method open unless it matters
- leave cheap repairs to actionable error messages
- follow `/repo-writing-style`
- leave skills in `skills-lock.json` untouched

## progressive disclosure

- keep the common path inline. link occasional tasks where they arise
- use relative links within a skill and repo-root paths in backticks elsewhere

## discovery

- choose a recognisable name and a short trigger. codex may show only names and paths
- use `/skill-name` for discoverable skills
- pair `disable-model-invocation: true` with `allow_implicit_invocation: false` under `policy` in `agents/openai.yaml`
- for manual skills, tell callers to read and follow the file, e.g. `.agents/skills/loop/SKILL.md`
