## writing agent instructions and skills

start with 1 line for the decision an agent would otherwise get wrong.
keep local choices, judgement calls and costly surprises

- prefer revising an existing line
- cut advice the model follows anyway or a check already enforces
- let actionable errors explain cheap fixes. warn early if finding out late would cost a rewrite
- follow `/repo-writing-style` if available
- leave skills in `skills-lock.json` untouched

for example, if agents keep writing tests that miss regressions, improve the test helpers and the examples they copy.
make it easy to run the real code, prove the test fails when the behaviour breaks and run it in CI

## where to put it

- keep repo-wide context in `AGENTS.md` and task-specific decisions in the relevant skill
- keep the common path inline. link occasional details where the agent can tell it needs them
- use relative links within a skill and repo-root paths in backticks elsewhere

## making a skill discoverable

choose a recognisable name and a short description of when to use it. codex may show only names and paths.
refer to discoverable skills as `/skill-name`

for manual skills, pair `disable-model-invocation: true` with `allow_implicit_invocation: false` under `policy` in `agents/openai.yaml`.
tell callers to read and follow `.agents/skills/<name>/SKILL.md`

if in doubt, try a real request in a fresh session, then a similar request that should skip the skill

for model-specific advice, see [prompting guides in the list of experts](experts.md#prompting)
