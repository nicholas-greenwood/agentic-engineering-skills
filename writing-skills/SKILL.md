---
name: writing-skills
description: use when editing skills
---

- capture local decisions and surprising failure modes. leave the method open where it doesn't matter
- follow `/repo-writing-style` for markdown
- leave skills in `skills-lock.json` untouched. keep local conventions in repo-owned skills

## progressive disclosure

- keep the common path inline. link less frequent tasks where the reader needs them
- warn early about expensive mistakes. let actionable checks explain cheap repairs

## discovery

- choose a recognisable name and a short trigger. codex may show only names and paths
- use `/skill-name` for discoverable skills. avoid unnecessary dependencies between skills
- for manual invocation, pair `disable-model-invocation: true` with `allow_implicit_invocation: false` under `policy` in `agents/openai.yaml`
- to reach a manual skill from another guide, give the exact instruction, e.g.
  read and follow `.agents/skills/loop/SKILL.md` to deliver the PR
- use relative links within a skill. for other files use repo-root paths in backticks, e.g. `bin/railway`
