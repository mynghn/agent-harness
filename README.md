# agent-harness

Everything I add on top of the coding agents I use, in one repository. Claude Code, Codex and Antigravity each bring a harness of their own. This is my layer over all three, and it grows one feature at a time.

## What is in it today

| Feature | What it does | Where it lives |
| --- | --- | --- |
| The instruction file | The one text that every client loads in every session | `library/AGENTS.md` |
| The skill library | My own skills that belong on every machine. It starts with three: `grpcurl`, `model-routing` and `storage-cleanup` | `library/skills/` |
| The learning loop | A correction I repeat becomes one small change to the library, proposed by an agent as a pull request that I merge | The `learn` skill, one block of the instruction file, the reminder and one rule of `bin/check`. Its design is in [docs/learning-loop.md](docs/learning-loop.md) |

Still in my dotfiles for now: agent settings, packages and third-party skills. A skill that belongs to one machine only stays on that machine. Notes that a client writes for itself stay with that client.

## Layout

The folders divide by kind of thing, not by feature, so that the whole setup can be read at once. A feature that spans folders gets a design document under `docs/`.

| Path | What it is |
| --- | --- |
| `bin/` | The three programs. `install` links this checkout into the clients on a machine. `sync` brings the checkout to the merged state, checks it and installs it. `check` refuses a tree that would not load, and a proposal that touches anything outside the library |
| `hooks/` | The programs that a client runs at a hook. `remind` shows a hook prompt. The folder is also the plugin that Claude Code loads |
| `library/` | Everything an agent reads: `AGENTS.md`, one folder per skill under `skills/`, and my text for each hook under `hook-prompts/`. Stored cases go under `evals/` when a lesson first needs one |
| `docs/` | One design document per feature |
| `tests/` | Tests of the programs, each in a throwaway home folder |

## Set up a machine

```sh
git clone https://github.com/mynghn/agent-harness ~/.local/share/agent-harness
~/.local/share/agent-harness/bin/install -n   # prints what it would do
~/.local/share/agent-harness/bin/install
```

`bin/install` makes these, for each client whose settings folder exists:

- `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` and `~/.gemini/config/AGENTS.md`, each a link to `library/AGENTS.md`.
- One link per skill in `~/.agents/skills` and in `~/.claude/skills`.
- `~/.claude/skills/agent-harness`, a link to `hooks/`, which Claude Code loads as a plugin.
- One `UserPromptSubmit` entry in `~/.codex/hooks.json`. Codex skips it until it is trusted once with `/hooks`.
- One entry named `agent-harness` in `~/.gemini/config/hooks.json`, for Antigravity.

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

## Proposals and naming

On Claude Code and Codex the `learn` skill starts by its name. Antigravity keeps `/learn` for a command of its own, so there I ask for the learn skill in a sentence.

The skill works in a worktree under `~/.cache/agent-harness`, on a branch whose name starts with `ai/`. `bin/check` refuses such a branch when it changes anything outside `library/`. Everything else changes in my own sessions, on a `feat/`, `fix/` or `chore/` branch.

Branch names follow the Conventional Branch specification. Commit messages and pull request titles follow Conventional Commits. I merge a pull request by squash or by rebase, never with a merge commit, so that `main` holds only such messages. The repository's settings refuse a merge commit.

## The hooks

One hook program exists today, the reminder. At the start of each turn it shows `library/hook-prompts/on-turn-start.md` to the agent, on all three clients. Claude Code and Codex run it when a prompt is sent. Antigravity runs it before every model call, and the script answers only the first call of a turn. A block name inside a sentence, such as `<writing/>`, is shown as written. A line that holds only a name is replaced by that block of `library/AGENTS.md`.

| To switch off | How |
| --- | --- |
| The reminder, for one run | Start the client with `INSTRUCTION_REMINDER=off`. An interactive `agy` passes it on only with `--no-server`, because its hooks run in a shared server |
| Every hook of this repository, on Claude Code | `claude plugin disable agent-harness@skills-dir` |
| One hook entry, on Codex | `/hooks` |
| Every hook of this repository, on Antigravity | `"enabled": false` in the entry named `agent-harness`, which `bin/install` then keeps |

## Tests

```sh
python3 tests/test_harness.py
```
