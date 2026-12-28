before reporting a finding, apply the output of `git cat-file blob refs/remotes/origin/develop:.agents/skills/ai-code-review-catalog/prompts/bug-class-review.md` if `<bug_class_review>` was not supplied

review every changed file for correctness and the standards below.
trace changed behaviour through callers and consumers.
report only issues meeting the shared reporting bar

## correctness

- check frontend behaviour and accessibility, backend behaviour, API status codes, error handling and side effects
- follow API changes in both directions through routes, controllers, JSON builders and clients.
  check missing vs null, enums, IDs, dates, numbers, arrays and request normalisation
- for a type mismatch, give a concrete runtime value that disagrees with the declared or inferred type.
  include sorbet, RBIs, structs, typed hashes, frontend types and casts.
  demonstrate where a weak type or assertion hides an invalid value

## review standards

- tenant isolation and authorisation. scope reads, writes and caches to the intended audience.
  check permissions before effects
- typed contracts. new routes need typed server and client boundaries.
  normalise untyped external data at the boundary and prefer named business results over untyped hashes
- tests that can fail. for each added or changed test, check that the body would fail if the behaviour in its title broke.
  look for a body that exercises another user, record or path than the title names, or a refusal that an earlier check already causes
- frontend state. preserve render purity and the correct state lifetime across turbo unmounts, persistent roots and reloads
- reachability and indirection.
  apply `.agents/skills/ai-code-review-catalog/prompts/reachability-and-indirection.md` to additions and newly orphaned code.
  allow meaningful boundaries and dynamic entry points

report a standards finding only when the diff directly violates a rule above.
cite the rule in `issue` as `standard: code-review.md - <rule>` and explain the concrete consequence.
leave mechanical checks to CI and simplification suggestions to the separate ponytail review

output `NO_ISSUES_FOUND` when no finding qualifies
