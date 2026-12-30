# Installation

## What a machine needs

- `git` and `python3`. The programs use the standard library only.
- `gh`, signed in, for `bin/sync` to clean up after merged pull requests and for the `learn` skill to open one. Without it `bin/sync` still updates and installs.
- At least one of the clients: Claude Code, Codex or Antigravity. A client whose settings folder is absent gets nothing, and `bin/install` says so.

## Install

```sh
git clone https://github.com/mynghn/agent-harness ~/.local/share/agent-harness
~/.local/share/agent-harness/bin/install -n   # prints what it would do
~/.local/share/agent-harness/bin/install
```

The checkout can be anywhere; `~/.local/share/agent-harness` is the path this document uses. It must be the main checkout: `bin/install` refuses to run from a worktree or a copy, because the links it makes point into the checkout it runs from. It runs `bin/check` first and changes nothing when the check fails.

## What `bin/install` makes

For each client whose settings folder exists:

| Client | Settings folder | What is made |
| --- | --- | --- |
| Claude Code | `~/.claude` | `~/.claude/CLAUDE.md`, a link to `library/AGENTS.md`. One link per skill in `~/.claude/skills`. `~/.claude/skills/agent-harness`, a link to `hooks/`, which Claude Code loads as a plugin |
| Codex | `~/.codex` | `~/.codex/AGENTS.md`, a link to `library/AGENTS.md`. One `UserPromptSubmit` entry in `~/.codex/hooks.json`, appended after the entries already there |
| Antigravity | `~/.gemini/config` | `~/.gemini/config/AGENTS.md`, a link to `library/AGENTS.md`. One entry named `agent-harness` in `~/.gemini/config/hooks.json` |

It also makes one link per skill in `~/.agents/skills`, which Codex and Antigravity read.

Everything is a link into the checkout or one entry in a hook file. Nothing is copied, so a merged change is live as soon as the checkout holds it.

## What it never does

- It replaces nothing that it did not link. When a name is already taken, by a file, a folder or someone else's link, it lists every such name and changes nothing at all.
- It leaves the other entries of a hook file as they are, and keeps the file's formatting of a final newline.
- It keeps `"enabled": false` on its Antigravity entry when you have set it.
- It removes one kind of thing: a link of its own whose skill no longer exists in the library.

## After installing

- **Codex** skips a new hook entry until you trust it once with `/hooks`.
- **Codex** reads `~/.codex/AGENTS.override.md` in place of `AGENTS.md` when that file is not empty. `bin/install` warns when it finds one.
- **Claude Code** shows the plugin as `agent-harness@skills-dir`.
- Start a new session in each client. A running session keeps what it loaded.

## Update

```sh
~/.local/share/agent-harness/bin/sync
```

Run it after you merge a pull request, and on another machine before work. It fetches, runs the fetched `bin/check` on the fetched commit, fast-forwards, and runs `bin/install`.

It stops, with nothing changed, when the checkout is not on `main`, has changes of its own, or cannot fast-forward. It also stops when the fetched commit fails its check, and what was live stays live.

It then removes the worktree and branch under `~/.cache/agent-harness` of each pull request that was merged at the commit the branch holds.

## Remove

There is no program for this. Remove by hand what `bin/install` made:

1. The links listed above. Each one points into `~/.local/share/agent-harness`, so `ls -l` shows which they are.
2. The entry in `~/.codex/hooks.json` whose command ends in `hooks/remind codex on-turn-start`.
3. The entry named `agent-harness` in `~/.gemini/config/hooks.json`.
4. The checkout, and `~/.cache/agent-harness`.

To switch off the hooks only, see [hooks/README.md](../hooks/README.md).
