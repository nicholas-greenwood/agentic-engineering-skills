---
name: model-routing
description: choose a model and reasoning effort for any task or sub-agent
---

small tasks are often quicker to do yourself once you count the handoff and checking the result
parallel work, a fresh perspective or keeping a large investigation out of your context can make delegation worthwhile

choose the model and effort for each agent's part of the work
weigh quality, speed and total cost, including retries and verification

a cheaper model can be a good fit when you can readily check its findings, even on a critical project
a stronger model can save time when checking its judgement would mean repeating the investigation

- for important work, use only medium, high or extra high (`xhigh`) reasoning effort

## code for merge

- for production or critical projects, only the latest astra, opus or fable may write code for merge, including tests and tooling
  - if you're using another model, delegate the implementation or rewrite to an eligible model
- for non-critical work outside production, including personal projects and prototypes, any model can write code. weigh any extra spend against the time it could save or the quality it could add

## current models

use the latest release of each family available on the target subscription

- codex: astra (`gpt-6.3-astra`), sol, terra, luna
- claude: fable (`claude-fable-5-2`), opus (`claude-opus-5-5`), sonnet, haiku

terra is a good fit for computer use that requires little reasoning

## delegation

- in codex, a full fork inherits your model and effort. to change either, use `fork_turns: "none"` and pass along the context and inputs the agent needs
- use `/cross-harness-sub-agent` when the model you want is in the other harness
