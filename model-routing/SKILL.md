---
name: model-routing
description: use before delegating or writing code to choose the model and reasoning effort
---

do small tasks yourself if eligible and the workflow allows it. delegate for parallel work, independent judgement or to keep a large investigation out of context
choose for the helper's own task, even in a production repo. use the latest models

## writing code

- for `redacted` and other production or critical projects, use astra or opus with high reasoning for all code for merge, including tests and tooling
- for non-critical personal projects and prototypes, prefer sol medium when delegating implementation in codex. in claude, try haiku for edits you can check with a small test
- never use luna to write or edit code, including snippets, tests and tooling

before writing production code, confirm the live model and effort. saved sessions and defaults can be stale
if either is unknown or ineligible, reassign the writing role to astra or opus at high effort. a dispatched agent hands back to its caller for reassignment

when reassigning, keep the calling workflow's ownership rules
- for `/mini-loop` and other owner-only workflows, transfer the whole task and its progress to the new owner. never add a worker
- for `/loop`, follow its editing contract. dispatch a worker when required, including when an inline edit grows
- for a standalone edit, delegate just the edit and its check

## choosing a helper

| harness | cheaper to stronger |
| --- | --- |
| codex | luna, terra, sol, astra |
| claude | haiku, opus |

for investigations, start near the cheaper end when you can quickly verify the result with a command, a test or a source
move up when a mistake would be costly or checking the answer would mean repeating the investigation
use medium to high reasoning. start luna and haiku at high. reserve xhigh for exceptional cases

follow explicit user choices and specialist requirements
start a fresh conversation with explicit model and reasoning effort. use `/cross-harness-sub-agent` for the other harness
ask for a quick way to check the result
give the writer an input and expected output for each exception. for anything that must stay unchanged, pick an input the general rule would alter and have the writer check it stays identical
only ask for another pass when a realistic input or an explicit requirement fails. send that case to the same worker and check the fix
