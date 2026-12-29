# Programs

The three programs of this repository, and exactly what each one does. Each is one Python file that uses the standard library only.

They build on each other: `sync` runs `check` and then `install`, and `install` runs `check` before it changes anything. How to use them on a machine is in [docs/INSTALLATION.md](../docs/INSTALLATION.md).

## `check`

Refuses a library that a client would not load.

**Usage:** `bin/check [tree]`. The tree defaults to the checkout that holds the script.

### It reports a problem when

- `library/AGENTS.md`, `library/skills/` or `library/hook-prompts/` is missing.
- A skill folder has no `SKILL.md`, or its `SKILL.md` has no header between two `---` lines.
- A skill's `name` differs from its folder's name.
- A skill's name is not lowercase words joined by hyphens, or is longer than 64 characters.
- A skill's `description` is empty, does not stand on the description line itself, or is longer than 1,024 characters.
- A `SKILL.md` has more than 500 lines.
- A file in `library/hook-prompts/` is not named `<hook>.md` for a hook that `hooks/remind` has.
- A hook prompt names a block, as `<name/>`, that `library/AGENTS.md` does not have.

### Output

- One line per problem on standard error, each starting with `check:`.
- Exit status 1 when there is any problem, and 0 otherwise.

### It never

- Changes a file.
- Reads a branch's name, or anything outside the tree it was given. The one exception is `hooks/remind` beside the script itself, which it reads for the list of hooks.

## `install`

Links the checkout into the clients on this machine.

**Usage:** `bin/install [-n]`. With `-n` it prints what it would do and changes nothing.

### Before anything

- It stops unless it runs from the main checkout, not a worktree or a copy.
- It runs `bin/check`, and stops when the check fails.
- It plans every change first. When one name is taken, it lists every taken name and changes nothing.

### What it makes

A client is present when its settings folder exists: `~/.claude`, `~/.codex` or `~/.gemini/config`. An absent client gets nothing, and one line says so.

| For | It makes |
| --- | --- |
| Each present client | A link to `library/AGENTS.md` at `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` or `~/.gemini/config/AGENTS.md` |
| Every machine | One link per skill in `~/.agents/skills` |
| Claude Code | One link per skill in `~/.claude/skills`, and the link `~/.claude/skills/agent-harness` to `hooks/` |
| Codex | One `UserPromptSubmit` entry in `~/.codex/hooks.json`, appended last, that runs `hooks/remind codex on-turn-start` |
| Antigravity | The `PreInvocation` handler of the entry named `agent-harness` in `~/.gemini/config/hooks.json`, which runs `hooks/remind antigravity on-turn-start` |

Hook commands are written with `~` for the home folder.

### Rules

- A name is taken when it holds a file, a folder, or a link that does not point into this checkout.
- A link that already points to its target is left alone, so a second run changes nothing.
- A link of its own whose skill is gone from the library is removed.
- In a hook file, every other entry and key keeps its value, and the file keeps its final newline or the lack of one. A file that is changed is written back with two-space indentation. A file that is not the JSON the client documents counts as taken.
- An entry that runs the reminder from a checkout at another path is replaced, not doubled.
- `"enabled": false` on the Antigravity entry is kept.
- It prints a warning when `~/.codex/AGENTS.override.md` is not empty.
- One exception to "taken": a link that resolves to `~/.config/AGENTS.md`, the instruction file's former home, is taken over. This serves a one-time move and can be deleted after it.

### Output

- One line per change on standard output, each starting with `install:`.
- Taken names on standard error, with exit status 1.

## `sync`

Brings the checkout to the merged state on GitHub, and installs it.

**Usage:** `bin/sync`

### Steps, in order

1. Fetch from `origin`.
2. Stop, with nothing changed, when the checkout is not on `main`, has changes of its own, or cannot fast-forward to `origin/main`.
3. When `origin/main` is ahead: check the fetched commit in a temporary worktree, with that commit's own `bin/check`. Stop when it fails, so that what was live stays live. Otherwise fast-forward.
4. Start itself again from the updated checkout, so that the new version does the rest.
5. Run `bin/install`. Stop with exit status 1 when it fails.
6. Clean up merged pull requests.

### Cleaning up

- It looks only at worktrees under `~/.cache/agent-harness`.
- A worktree and its branch are removed when GitHub reports the branch's pull request as merged at the commit the branch holds now.
- A worktree with later commits, or with changes of its own, stays.
- Without `gh`, nothing is cleaned up, and one line says so.

### It never

- Merges, pushes, or changes a branch other than fast-forwarding `main`.
- Leaves the checkout at a commit that failed its check.
