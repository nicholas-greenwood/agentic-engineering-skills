---
name: agent-browser-diff
description: use when you need to verify code changes preserve UI appearance
---

for a page with a `.captures.ts`, compare both commits with `script/ui_capture.mjs` and its made-up data, per `.agents/skills/design-update/captures.md`. for anything else, run `agent-browser diff --help`
`agent-browser diff` compares screenshots, page snapshots or URLs and highlights differences
use a separate baseline worktree if it's easier
