# The clients

Every fact that you look up about one client is in this file. The other references name a client only to give the reason for a rule that holds on all of them. A step of `SKILL.md` or another reference sends you here for one section, and the sections are in the order of the steps.

Use a client's tools as advisers. No program of this repository calls one, and a tool that has changed or gone is skipped.

## The client's memory

For the step that searches what already exists.

| Claude Code | Codex | Antigravity |
| --- | --- | --- |
| Auto memory | Memories, off by default | `/learn`, Antigravity's own command. A typed `/learn` always starts that command and never this skill |

## The catalog of skills

For `lessons.md`, when a skill did not load. Codex shows a name and a location without the description by default, so there the name must carry the trigger.

## The instruction file's outer walls

For `instruction-file.md`.

- Antigravity cuts a rule file off at 24,000 bytes, and Claude Code warns from 40,000 characters. Codex's limit of 32 KiB covers a project's instruction files and not this one.
- On Antigravity this file shares a budget of 20,000 tokens with a workspace's own rules and ranks below them. A workspace that fills the budget leaves only this file's path in context, and a block name in a hook prompt then points at nothing.

## The authoring skill

For the step that drafts free-form augmentation, which says what to keep from one.

| A second reader for | Claude Code | Codex | Antigravity |
| --- | --- | --- | --- |
| A skill | The `skill-creator` skill, when its plugin is installed | The bundled `skill-creator` skill | `/agy-customizations`, which loads Antigravity's own guide to rules, skills and hooks |
| The instruction file | The `claude-md-improver` skill and the `/revise-claude-md` command, when the `claude-md-management` plugin is installed. Their criteria are written for one repository's file, with its commands and architecture, so take from them only what fits a file about how the user works. Both offer to edit the file themselves | None found. `/init` only writes a first file for one repository | None found beyond `/agy-customizations` |

## The vendors' guides

For `lessons.md`, `skills.md`, `instruction-file.md` and `hook-prompts.md`, whose principles of writing say how far each guide counts.

| The rules of writing | Anthropic | OpenAI | Google |
| --- | --- | --- | --- |
| A skill | https://code.claude.com/docs/en/skills and https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md | https://learn.chatgpt.com/docs/build-skills | https://antigravity.google/docs/skills |
| The instruction file | https://code.claude.com/docs/en/memory and https://code.claude.com/docs/en/best-practices | https://learn.chatgpt.com/docs/agent-configuration/agents-md and https://developers.openai.com/codex/learn/best-practices | https://antigravity.google/docs/rules and https://antigravity.google/docs/learn/prompting |
| Text that a hook shows | https://code.claude.com/docs/en/hooks | https://learn.chatgpt.com/docs/hooks | https://antigravity.google/docs/hooks |
| Prompts for its models | https://code.claude.com/docs/en/best-practices, in its table of advice written for older models | https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide and https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide | https://ai.google.dev/gemini-api/docs/prompting-strategies |

These pages change. Read the page itself before you rely on it, and do not quote one from memory.

In a review of the library, read these again, and propose a change to this skill's own rules where their common ground has moved.

## Tools to recommend

For the paragraph of `SKILL.md` on a client's own tools, which says how to recommend one.

| What the tool gives | Claude Code | Codex | Antigravity |
| --- | --- | --- | --- |
| A check of the instruction text | `/doctor prompt-audit`: instructions written for older models, references to files or commands that do not exist, and files that contradict each other | None found | None found |
| What the loaded text and unused skills cost | `/doctor`, `/skill-doctor`, which also shows how often each skill is used, and `/context` | `/status`, for context use as a whole | `/context`, and the Customizations panel |
| Where the user's sessions went wrong | `/insights`, a report on recent sessions. It is billed | None found | None found |
| A measured test of one lesson | `claude plugin eval`. It is billed | None found | None found |

Most of these are commands that only the user can type, and the user brings back the result. When to recommend one is your judgment. Two examples: after a finding that a skill's text was not in context, `/skill-doctor` shows how often that skill is used. After a finding that written augmentation in context was not followed, `/doctor prompt-audit` looks for files that contradict each other.

- A tool reports and never writes into the library. If one offers to apply a fix, the user declines it, and what it reported becomes a pull request.
- Run nothing billed without the user's yes.
- A reported fact, such as a dead reference or a contradiction, holds for every client. A report about one vendor's models counts only as that vendor's guide does.

## The pull request

For `pull-request.md`: the prefix of the branch, and the id for the session line.

| Client | Branch prefix | Where the id is | How the user returns |
| --- | --- | --- | --- |
| Claude Code | `claude` | `$CLAUDE_CODE_SESSION_ID` | `claude --resume <id>`, from any directory. A fork is a subagent of that session, so the user then asks the agent to resume the fork that opened the pull request. While a fork runs, and for 30 seconds after it finishes, the user can also open it from the panel under the prompt or with `/tasks` and type to it directly |
| Codex | `codex` | `$CODEX_SESSION_ID`, the session that started you. `$CODEX_THREAD_ID` is your own id as a spawned agent, which cannot be resumed by itself | `codex resume <id>`. The user then asks the agent to continue the agent that opened the pull request |
| Antigravity | `gemini` | `$ANTIGRAVITY_CONVERSATION_ID` | `agy --conversation <id>`, for a conversation that the `agy` program started. One from the desktop app is reopened there |

Read the id from your shell. If the variable is empty, write the client's name alone.

On Claude Code, when the user asks you to resume a fork that you no longer know by name, look for the pull request's link in the transcripts under that session's `subagents` folder, in `~/.claude/projects`.

## When a line here is stale

Everything in this file is a fact about a client at one moment: a command, a plugin, a variable, a page's address. Clients change with each release. When you find a line that no longer holds, or a tool that is missing here, do not work around it silently.

- Check the fact against that client's own documentation or its own help output, not against memory.
- In a live session, propose the corrected line as a pull request of its own, apart from the lesson you came for.
- In a fork, keep to your one lesson, and name the stale line and what you saw in the pull request's remark and in your result.
