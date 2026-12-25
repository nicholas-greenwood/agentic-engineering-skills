## purpose

this is a public snapshot of a working engineering setup. share the skills and workflow so readers can adopt the parts that fit their own projects

## maintaining skills

- `.skill-source-repository` contains the path or url of the repository to copy skills from; use it unless the user asks for a different repository
- when updating skills, inspect both repositories' git histories to see what edits have been made to the skill from the source repository, if any
- keep complete skill folders at the repository root, including supporting scripts, prompts and configuration
- copy source skills unchanged unless edits are needed for confidentiality or explicitly requested
- project-specific commands, conventions and references to skills not included here are intentional. keep them rather than turning the collection into a self-contained framework
- check every added or updated file for confidential information and remove it before publication. replace private names with `redacted`

## readme

- keep it short and list every included skill in the table
- when adding a skill, write 5 distinct versions of its readme entry and apply the best one
- show all 5 versions as a numbered list in the final response and clearly identify which version was applied
- when updating a skill, suggest readme edits if needed
- link upstream skills without descriptions
- retain the caveat about references to commands and skills not included here

## commits

never push without explicit user permission

prefer 1 commit per skill when grouping related changes. choose the matching message below and replace `/skill` with the skill's name

- `feat: update /skill`
- `feat: add /skill`
- `feat: delete /skill`

for other changes, use similarly short, plain conventional commits with an appropriate type, e.g. `fix: correct broken link`, `docs: update readme` or `chore: update gitignore`

write commit messages in lowercase. describe the change directly and skip hype or filler

## reporting changes

prefer 1 concise update for related commits or prs. summarise what changed and what was verified, and link the combined diff when available
