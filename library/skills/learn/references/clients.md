# What each client brings

Read this once you have a finding, before you write free-form augmentation or a new skill, and when you review the library.

Each client brings tools, guides and a session id of its own for this work. Use the tools as advisers. No program of this repository calls one, and a tool that has changed or gone is skipped.

## When a line here is stale

Everything in this file is a fact about a client at one moment: a command, a plugin, a variable, a page's address. Clients change with each release. When you find a line that no longer holds, or a tool that is missing here, do not work around it silently.

- Check the fact against that client's own documentation or its own help output, not against memory.
- In a live session, propose the corrected line as a pull request of its own, apart from the lesson you came for.
- In a fork, keep to your one lesson, and name the stale line and what you saw in the pull request's remark and in your result.

## What each client has

| What the tool gives | Claude Code | Codex | Antigravity |
| --- | --- | --- | --- |
| A second reader for free-form augmentation | The `skill-creator` skill, when its plugin is installed | The bundled `skill-creator` skill | `/agy-customizations`, which loads Antigravity's own guide to rules, skills and hooks |
| A second reader for the instruction file | The `claude-md-improver` skill and the `/revise-claude-md` command, when the `claude-md-management` plugin is installed. Their criteria are written for one repository's file, with its commands and architecture, so take from them only what fits a file about how the user works. Both offer to edit the file themselves | None found. `/init` only writes a first file for one repository | None found beyond `/agy-customizations` |
| A check of the instruction text | `/doctor prompt-audit`: instructions written for older models, references to files or commands that do not exist, and files that contradict each other | None found | None found |
| What the loaded text and unused skills cost | `/doctor`, `/skill-doctor`, which also shows how often each skill is used, and `/context` | `/status`, for context use as a whole | `/context`, and the Customizations panel |
| Where the user's sessions went wrong | `/insights`, a report on recent sessions. It is billed | None found | None found |
| A capture of the correction itself | Auto memory | Memories, off by default | `/learn`, Antigravity's own command. A typed `/learn` always starts that command and never this skill |
| A measured test of one lesson | `claude plugin eval`. It is billed | None found | None found |

## Recommending a tool

Most of these are commands that only the user can type. When one would show the user more about your finding than you can see, recommend it in one line: the command, what it shows, and whether it is billed. The user runs it and brings back the result. In a fork, the recommendation goes in the pull request's remark and in your result.

When to recommend one is your judgment. Two examples: after a finding that a skill's text was not in context, `/skill-doctor` shows how often that skill is used. After a finding that written augmentation in context was not followed, `/doctor prompt-audit` looks for files that contradict each other.

- A tool reports and never writes into the library. If one offers to apply a fix, the user declines it, and what it reported becomes a pull request.
- Run nothing billed without the user's yes.
- A reported fact, such as a dead reference or a contradiction, holds for every client. A report about one vendor's models is weighed by the source order below.

## An authoring skill

In a live session, before you draft free-form augmentation, a new skill or a larger change to the instruction file, load the client's authoring skill for that kind of text if your catalog has one, and work with it from the start. Keep from it only what the Agent Skills standard or another vendor's guide also says. Leave out advice that one vendor gives for its own model.

The source order for the rules of writing a skill:

1. The Agent Skills standard: https://agentskills.io/specification and https://agentskills.io/skill-creation/best-practices
2. A vendor's own guide, only where it agrees with the standard or with another vendor's guide:
   - Anthropic: https://code.claude.com/docs/en/skills and https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
   - OpenAI: https://learn.chatgpt.com/docs/build-skills
   - Google: https://antigravity.google/docs/skills

The instruction file has no standard that says how to write one. https://agents.md describes the file's format only. So its rules of writing come from the vendors' own guides, and only where two of them agree:

- Anthropic: https://code.claude.com/docs/en/memory
- OpenAI: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Google: https://antigravity.google/docs/rules and https://antigravity.google/docs/learn/prompting

These pages change. Read the page itself before you rely on it, and do not quote one from memory.

In a review of the library, read these again, and propose a change to this skill's own rules where their common ground has moved.

## The session id

Every pull request ends with a session line, so that the user can return to the session that wrote it. Read the id from your shell, and write the id only, never a path.

| Client | Where the id is | How the user returns |
| --- | --- | --- |
| Claude Code | `$CLAUDE_CODE_SESSION_ID` | `claude --resume <id>`, from any directory. A fork is a subagent of that session, so the user then asks the agent to resume the fork that opened the pull request. While a fork runs, and for 30 seconds after it finishes, the user can also open it from the panel under the prompt or with `/tasks` and type to it directly |
| Codex | `$CODEX_SESSION_ID`, the session that started you. `$CODEX_THREAD_ID` is your own id as a spawned agent, which cannot be resumed by itself | `codex resume <id>`. The user then asks the agent to continue the agent that opened the pull request |
| Antigravity | `$ANTIGRAVITY_CONVERSATION_ID` | `agy --conversation <id>`, for a conversation that the `agy` program started. One from the desktop app is reopened there |

If the variable is empty, write the client's name alone.

On Claude Code, when the user asks you to resume a fork that you no longer know by name, look for the pull request's link in the transcripts under that session's `subagents` folder, in `~/.claude/projects`.
