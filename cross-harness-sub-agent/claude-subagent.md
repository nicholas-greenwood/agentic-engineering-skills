## start

run outside the codex sandbox for macos keychain access

the runner loads the checkout's `CLAUDE.md` from a neutral directory without repo hooks, sandbox settings or permission rules

- `<mode>` is `read-only` or `write`
- use a lowercase `uuidgen` result for `<session-id>`
- defaults to opus high. override with `--model` and `--effort`
- omit `--output` for stdout only. otherwise the parent directory must exist

keep the command literal for approval matching

```bash
bash .agents/skills/cross-harness-sub-agent/scripts/run-claude --mode <mode> --workspace "<checkout>" --prompt-file "<prompt-file>" --session-id <session-id> --output "<output-path>"
```

## wait

silent output is normal until exit.
a failed run leaves any previous report intact, so check for exit 0 and a non-empty report

## follow up

the runner deletes the prompt on success. write the follow-up to the same path and repeat any overrides

```bash
bash .agents/skills/cross-harness-sub-agent/scripts/run-claude --mode <mode> --workspace "<checkout>" --prompt-file "<prompt-file>" --resume <session-id> --output "<output-path>"
```
