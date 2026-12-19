## start

run outside the codex sandbox for macos keychain access

the runner loads the checkout's `CLAUDE.md` from a neutral directory without repo hooks, sandbox settings or permission rules

- `<mode>` is `read-only` or `write`
- use a lowercase `uuidgen` result for `<session-id>`
- pass the chosen `<model>` and `<effort>`. omitting them defaults to opus high
- omit `--output` for stdout only. otherwise the parent directory must exist

keep the command literal for approval matching

```bash
bash .agents/skills/cross-harness-sub-agent/scripts/run-claude --mode <mode> --workspace "<checkout>" --prompt-file "<prompt-file>" --session-id <session-id> --model <model> --effort <effort> --output "<output-path>"
```

## wait

silent output is normal until exit.
a failed run leaves any previous report intact, so check for exit 0 and a non-empty report

## follow up

the runner deletes the prompt on success. write the follow-up to the same path and repeat the model and effort unless you want to change them

```bash
bash .agents/skills/cross-harness-sub-agent/scripts/run-claude --mode <mode> --workspace "<checkout>" --prompt-file "<prompt-file>" --resume <session-id> --model <model> --effort <effort> --output "<output-path>"
```
