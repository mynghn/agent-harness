# `bin/check`

Refuses a library that a client would not load.

**Usage:** `bin/check [tree]`. The tree defaults to the checkout that holds the script.

## It reports a problem when

- `library/AGENTS.md`, `library/skills/` or `library/hook-prompts/` is missing.
- A skill folder has no `SKILL.md`, or its `SKILL.md` has no header between two `---` lines.
- A skill's `name` differs from its folder's name.
- A skill's name is not lowercase words joined by hyphens, or is longer than 64 characters.
- A skill's `description` is empty, does not stand on the description line itself, or is longer than 1,024 characters.
- A `SKILL.md` has more than 500 lines.
- A file in `library/hook-prompts/` is not named `<hook>.md` for a hook that `hooks/remind` has.
- A hook prompt names a block, as `<name/>`, that `library/AGENTS.md` does not have.

## Output

- One line per problem on standard error, each starting with `check:`.
- Exit status 1 when there is any problem, and 0 otherwise.

## It never

- Changes a file.
- Reads a branch's name, or anything outside the tree it was given. The one exception is `hooks/remind` beside the script itself, which it reads for the list of hooks.
