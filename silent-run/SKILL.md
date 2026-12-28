---
name: silent-run
description: chat rules during /loop, /mini-loop and /orchestrate-multi-pr-work
disable-model-invocation: true
---

between the calling skill's allowed messages, use tools only. this includes the first tool after a resume, compaction, user reply or background result

- before sending text, identify the allowed message. if none fits, call the next tool directly
- keep progress in the loop dir, status file or tool description. no codex commentary, claude narration between tools or `wrap_up` recap
- a completed review, CI result or owner report is input for the next step. record it and continue
- ask once per blocker. continue independent work
- if a turn must end with text while waiting, use only the calling skill's wait line
