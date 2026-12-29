# `bin/install`

Links the checkout into the clients on this machine.

**Usage:** `bin/install [-n]`. With `-n` it prints what it would do and changes nothing.

## Before anything

- It stops unless it runs from the main checkout, not a worktree or a copy.
- It runs `bin/check`, and stops when the check fails.
- It plans every change first. When one name is taken, it lists every taken name and changes nothing.

## What it makes

A client is present when its settings folder exists: `~/.claude`, `~/.codex` or `~/.gemini/config`. An absent client gets nothing, and one line says so.

| For | It makes |
| --- | --- |
| Each present client | A link to `library/AGENTS.md` at `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` or `~/.gemini/config/AGENTS.md` |
| Every machine | One link per skill in `~/.agents/skills` |
| Claude Code | One link per skill in `~/.claude/skills`, and the link `~/.claude/skills/agent-harness` to `hooks/` |
| Codex | One `UserPromptSubmit` entry in `~/.codex/hooks.json`, appended last, that runs `hooks/remind codex on-turn-start` |
| Antigravity | The `PreInvocation` handler of the entry named `agent-harness` in `~/.gemini/config/hooks.json`, which runs `hooks/remind antigravity on-turn-start` |

Hook commands are written with `~` for the home folder.

## Rules

- A name is taken when it holds a file, a folder, or a link that does not point into this checkout.
- A link that already points to its target is left alone, so a second run changes nothing.
- A link of its own whose skill is gone from the library is removed.
- In a hook file, every other entry and key keeps its value, and the file keeps its final newline or the lack of one. A file that is changed is written back with two-space indentation. A file that is not the JSON the client documents counts as taken.
- An entry that runs the reminder from a checkout at another path is replaced, not doubled.
- `"enabled": false` on the Antigravity entry is kept.
- It prints a warning when `~/.codex/AGENTS.override.md` is not empty.
- One exception to "taken": a link that resolves to `~/.config/AGENTS.md`, the instruction file's former home, is taken over. This serves a one-time move and can be deleted after it.

## Output

- One line per change on standard output, each starting with `install:`.
- Taken names on standard error, with exit status 1.
