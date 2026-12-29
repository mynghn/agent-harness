# agent-harness

Everything I add on top of the coding agents I use, in one repository. Claude Code, Codex and Antigravity each bring a harness of their own. This is my layer over all three, and it grows one feature at a time.

## What is in it today

| Feature | What it does | Where it lives |
| --- | --- | --- |
| The instruction file | The one text that every client loads in every session | `library/AGENTS.md` |
| The skill library | My own custom skills that belong on every machine. | `library/skills/` |
| The learning loop | Even current frontier models have repetitive failure modes: I correct the same mistake again in the next session, and again in another client. The loop turns a correction I repeat into one small change to the library. An agent proposes it as a pull request, and it holds for every client once I merge it. | The `learn` skill, one block of the instruction file and the reminder hook. Its design is in [docs/features/learning-loop.design.md](docs/features/learning-loop.design.md) |

Upcoming: agent settings, packages and third-party skills personal installations. A skill that belongs to one machine only stays peripheral on that machine. Notes that a client writes for itself stay with that client.

## Layout

The folders divide by kind of thing, not by feature, so that the whole setup can be read at once. A feature that spans folders gets a design document under `docs/features/`.

| Path | What it is |
| --- | --- |
| `bin/` | The three programs. `install` links this checkout into the clients on a machine. `sync` brings the checkout to the merged state, checks it and installs it. `check` refuses a library that a client would not load. Each has a design document beside it, such as `install.design.md` |
| `hooks/` | The programs that a client runs at a hook, described in [hooks/README.md](hooks/README.md). The folder is also the plugin that Claude Code loads |
| `library/` | Everything an agent reads: `AGENTS.md`, one folder per skill under `skills/`, and my text for each hook under `hook-prompts/` |
| `evals/` | Stored cases that test how an agent behaves with a feature. Absent until a feature first needs one |
| `docs/` | [INSTALLATION.md](docs/INSTALLATION.md), and one design document per feature under `features/` |
| `tests/` | Tests of the programs, each in a throwaway home folder |

## Set up a machine

```sh
git clone https://github.com/mynghn/agent-harness ~/.local/share/agent-harness
~/.local/share/agent-harness/bin/install -n   # prints what it would do
~/.local/share/agent-harness/bin/install
```

[docs/INSTALLATION.md](docs/INSTALLATION.md) says what this makes, how to update and how to remove it.

## Conventions

Branch names follow the Conventional Branch specification. Commit messages and pull request titles follow Conventional Commits.

## Tests

```sh
python3 tests/test_harness.py
```
