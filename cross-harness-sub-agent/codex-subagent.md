## start

use the chosen model ID and reasoning effort from `/model-routing`. if only the family is listed, check the available models for the exact ID
run in claude's background mode (`run_in_background: true`) to avoid the foreground timeout

- `<sandbox>` is `read-only` or `workspace-write`
- outside a git repository, add `--skip-git-repo-check` after `--ignore-user-config` on launch and resume
- choose a fresh `<output-path>` in an existing directory
- keep the command on 1 line with no redirects. approval overrides must follow `exec --ignore-user-config`

```bash
codex -C "<checkout>" --sandbox <sandbox> --model <model-id> exec --ignore-user-config -c approval_policy='on-request' -c approvals_reviewer='auto_review' -c model_reasoning_effort='<effort>' --output-last-message "<output-path>" "follow the task in <prompt-file>"
```

save the printed `session id:` for follow-ups
accept a non-empty report only after exit 0. keep the sandbox enabled

## computer use

`--ignore-user-config` also drops the `computer-use` MCP server, which only the codex desktop app turns on.
when the task needs to click in apps or chrome, start with its 2 overrides and add them to every follow-up too:

```bash
codex -C "<checkout>" --sandbox <sandbox> --model <model-id> exec --ignore-user-config -c approval_policy='on-request' -c approvals_reviewer='auto_review' -c model_reasoning_effort='<effort>' -c "mcp_servers.computer-use.command=\"$HOME/.codex/computer-use/Codex Computer Use.app/Contents/SharedSupport/SkyComputerUseClient.app/Contents/MacOS/SkyComputerUseClient\"" -c 'mcp_servers.computer-use.args=["mcp"]' --output-last-message "<output-path>" "follow the task in <prompt-file>"
```

## follow up

rewrite `<prompt-file>` with the follow-up and resume with a fresh output path and the same sandbox

```bash
codex -C "<checkout>" --sandbox <sandbox> --model <model-id> exec resume <codex-session-id> --ignore-user-config -c approval_policy='on-request' -c approvals_reviewer='auto_review' -c model_reasoning_effort='<effort>' --output-last-message "<output-path>" "follow the task in <prompt-file>"
```
