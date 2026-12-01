# burn mode

spend at least 98% of the weekly usage limit of the harness you run in before it resets. a run that only reads the meter falls short: 1 earlier run left 24% unspent at the reset

## read usage

read it at the start and about every 30 minutes, and record the reading in the status file's orchestrator memory:

- claude code desktop: `mcp__ccd_session_mgmt__get_usage` (load it with tool search first). use the `plan.windows` entry labelled `Weekly · all models`: `percentUsed` and `resetsAt`
- claude code in a terminal, with no such tool: ask the owner once for the weekly percent and reset time that `/usage` shows, then pace from that reading
- codex: `mcp__codex_app__get_usage_limits` from the codex app tools, called in an `exec` cell as `await tools.mcp__codex_app__get_usage_limits({})`. use `rateLimitsByLimitId.codex.primary`: `usedPercent` and `resetsAt`, the window with `windowDurationMins: 10080`. without that tool, read `rate_limits.primary` (`used_percent`, `resets_at`) from the latest `token_count` event in your thread's rollout under `~/.codex/sessions/`
- never spend a reset credit

## pace

- needed rate = (98 - used percent) / hours to the reset. compare it with the rate since your last reading
- when behind, spend spare capacity on representative comparisons, attempts to disprove the gain and smaller alternatives. then deepen verification and review of the PRs still worth shipping. a mini loop keeps its 1 reviewer
- queue only findings worth a PR on a normal run. after the reset, reassess in-flight work and finish the changes still worth shipping. use step 4 of [the main skill](../SKILL.md) for work you drop or redirect
