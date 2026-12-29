# Hooks

The programs that a client runs at a hook. `bin/install` registers them, as [docs/INSTALLATION.md](../docs/INSTALLATION.md) describes.

## `remind`

At the start of each turn `remind` shows `library/hook-prompts/on-turn-start.md` to the agent, on all three clients.

| Client | Hook | When it runs |
| --- | --- | --- |
| Claude Code | `UserPromptSubmit`, from the plugin in this folder | When a prompt is sent |
| Codex | `UserPromptSubmit`, in `~/.codex/hooks.json` | When a prompt is sent |
| Antigravity | `PreInvocation`, in `~/.gemini/config/hooks.json` | Before every model call. The script answers only the first call of a turn |

A hook prompt can refer to a block of `library/AGENTS.md` in two ways. A block name inside a sentence, such as `<writing/>`, is shown as written. A line that holds only a name is replaced by that block.

The script shows nothing when the prompt file is missing or empty. Why the reminder exists, and why it names blocks instead of copying them, is in [the learning loop's design](../docs/features/learning-loop.design.md).

## Switching off

| To switch off | How |
| --- | --- |
| The reminder, for one run | Start the client with `INSTRUCTION_REMINDER=off`. An interactive `agy` passes it on only with `--no-server`, because its hooks run in a shared server |
| Every hook of this repository, on Claude Code | `claude plugin disable agent-harness@skills-dir` |
| One hook entry, on Codex | `/hooks` |
| Every hook of this repository, on Antigravity | `"enabled": false` in the entry named `agent-harness`, which `bin/install` then keeps |

## Adding a hook program

Put the program in this folder. Register it for Claude Code in `.claude-plugin/plugin.json`, and for Codex and Antigravity in `bin/install`, which writes their hook files.
