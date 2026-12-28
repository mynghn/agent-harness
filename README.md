# agent-harness

My guidance for coding agents, and the small programs that deliver it to Claude Code, Codex and Antigravity. The guidance is called the library here: one instruction file that every client loads in every session, my skills, and the prompts shown at hooks.

A change to the library enters only as a pull request that I merge. An agent proposes one with the `learn` skill, after I repeat a correction or say that one holds from now on.

## Layout

| Path | What it is |
| --- | --- |
| `instructions.md` | The instruction file. Each client's own path is a link to it |
| `skills/` | One folder per skill. `skills/learn` is the skill that proposes changes |
| `hook-prompts/` | My text for each hook. `on-turn-start.md` is shown at the start of a turn, on all three clients |
| `evals/` | Stored cases, added when a lesson first needs one. Absent until then |
| `bin/install` | Links this checkout into the clients on a machine |
| `bin/sync` | Brings the checkout to the merged state, checks it and installs it |
| `bin/check` | Refuses a tree that would not load, and a proposal that touches a program |
| `reminder/` | The script that shows a hook prompt, with its registration for Claude Code |
| `tests/` | Tests of the programs, each in a throwaway home folder |

## Set up a machine

```sh
git clone https://github.com/mynghn/agent-harness ~/.local/share/agent-harness
~/.local/share/agent-harness/bin/install -n   # prints what it would do
~/.local/share/agent-harness/bin/install
```

`bin/install` makes these, for each client whose settings folder exists:

- `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` and `~/.gemini/config/AGENTS.md`, each a link to `instructions.md`.
- One link per skill in `~/.agents/skills` and in `~/.claude/skills`.
- `~/.claude/skills/instruction-reminder`, a link to `reminder/`, which Claude Code loads as a plugin.
- One `UserPromptSubmit` entry in `~/.codex/hooks.json`. Codex skips it until it is trusted once with `/hooks`.
- One entry named `instruction-reminder` in `~/.gemini/config/hooks.json`, for Antigravity.

It replaces nothing that it did not link. When a name is already taken it says which, and changes nothing. The one exception is a link to `~/.config/AGENTS.md`, the instruction file's former home, which it takes over.

## Move a machine over from the dotfiles

Until now my dotfiles wrote the instruction file and deployed my own skills. On a machine that still has those, the order matters, because the dotfiles would write their links and folders back.

1. Apply the dotfiles change that stops writing the instruction file, stops owning the three links to it, and removes the deployed folders of the skills that now live here.
2. Bring the checkout to the merged state. The first time there is no `bin/sync` in it yet, so run `git -C ~/.local/share/agent-harness pull --ff-only origin main`.
3. Run `bin/install -n`, read what it would do, then run `bin/install`.
4. Delete `~/.config/AGENTS.md`, which no client reads any more.

`bin/install` stops at step 3 and names what is in the way when an earlier step was skipped.

## After a merge

```sh
~/.local/share/agent-harness/bin/sync
```

It fetches, runs the fetched `bin/check` on the fetched commit, fast-forwards, and runs `bin/install`. It stops when the checkout has changes of its own, because the checkout only ever holds merged commits. It also removes the worktree and branch of each proposal that was merged. Start a new session afterwards to be sure a client has the change.

## Proposals

On Claude Code and Codex the skill starts by its name. Antigravity keeps `/learn` for a command of its own, so there I ask for the learn skill in a sentence.

The `learn` skill works in a worktree under `~/.cache/agent-harness`, on a branch whose name starts with `ai/`. `bin/check` refuses such a branch when it changes anything but `instructions.md`, `skills/`, `hook-prompts/` and `evals/`. The programs change in my own sessions, on a `feat/`, `fix/` or `chore/` branch.

Branch names follow the Conventional Branch specification. Commit messages and pull request titles follow Conventional Commits. I merge a pull request by squash or by rebase, never with a merge commit, so that `main` holds only such messages. The repository's settings refuse a merge commit.

## The reminder

At the start of each turn the reminder shows `hook-prompts/on-turn-start.md` to the agent, on all three clients. Claude Code and Codex run it when a prompt is sent. Antigravity runs it before every model call, and the script answers only the first call of a turn. A block name inside a sentence, such as `<writing/>`, is shown as written. A line that holds only a name is replaced by that block of `instructions.md`.

| To switch it off | How |
| --- | --- |
| For one run | Start the client with `INSTRUCTION_REMINDER=off`. An interactive `agy` passes it on only with `--no-server`, because its hooks run in a shared server |
| On Claude Code | `claude plugin disable instruction-reminder@skills-dir` |
| On Codex | `/hooks` |
| On Antigravity | `"enabled": false` in the entry named `instruction-reminder`, which `bin/install` then keeps |

## Tests

```sh
python3 tests/test_harness.py
```

## What this repository leaves alone

Agent settings, packages and third-party skills stay with my dotfiles. A skill that belongs to one machine only stays on that machine. Notes that a client writes for itself stay with that client.
