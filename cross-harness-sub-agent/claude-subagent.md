## start

run outside the codex sandbox for macos keychain access

the runner loads the checkout's `CLAUDE.md` from a neutral directory without sandbox settings, permission rules or repo hooks, except `bin/zsh-modifier-hook`

- `<mode>` is `read-only` or `write`
- use a lowercase `uuidgen` result for `<session-id>`
- pass the chosen `<model>` and `<effort>` on every call
- omit `--output` for stdout only. otherwise the parent directory must exist

use the `scripts/run-claude` beside this guide for `<runner>`. from the repo that contains the skill, use `.agents/skills/cross-harness-sub-agent/scripts/run-claude` for approval matching. elsewhere use its absolute path

```bash
bash "<runner>" --mode <mode> --workspace "<checkout>" --prompt-file "<prompt-file>" --session-id <session-id> --model <model> --effort <effort> --output "<output-path>"
```

## wait

silent output is normal until exit.
a failed run leaves any previous report intact, so check for exit 0 and a non-empty report

## follow up

the runner deletes the prompt on success. write the follow-up to the same path and repeat the model and effort unless you want to change them

```bash
bash "<runner>" --mode <mode> --workspace "<checkout>" --prompt-file "<prompt-file>" --resume <session-id> --model <model> --effort <effort> --output "<output-path>"
```
