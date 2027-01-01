# The hook prompts

Read this when what you write goes into a file under `library/hook-prompts/`. That includes raising a lesson to the fourth or fifth exposure level, which is written here and not in the instruction file.

## The shape

A hook prompt is the user's text for one hook. The reminder shows `library/hook-prompts/on-turn-start.md` at the start of each turn, on all three clients, as extra context beside the user's prompt. A file is named for its hook, and `bin/check` refuses any other name. One prompt file serves every client that has the hook.

A prompt can refer to a block of the instruction file in two ways.

- A name inside a sentence, such as `<writing/>`, is shown as written and points at the block. The block is already in context, because the session loaded the instruction file. This is the fourth exposure level.
- A line that holds only a name is replaced by that block as it stands in the instruction file, tags included. This is the fifth exposure level. Hook text stays in the conversation, so a copy is paid for at every run of the hook.

`bin/check` refuses a prompt that names a block the instruction file does not have.

## Principles of writing

The sources are each vendor's page on hooks, as read on 1 January 2027. `clients.md` lists them.

| Principle | Reason |
| --- | --- |
| An instruction lives in the instruction file, and the hook prompt only names its block | Claude Code: "For instructions that never change, prefer" the instruction file. A client without that hook, and a run with the reminder switched off, never see a hook prompt's own text |
| A hook prompt's own text is only what makes sense at that hook, such as why the text is shown now | Claude Code keeps hook text for "the current state of your environment or the operation that just ran" |
| Keep it short | Codex: "Keep hook and plugin context concise. Context from multiple hooks and plugins adds up and can degrade model performance." |
| A block's name enters a prompt only as the lesson's exposure level, which `lessons.md` decides | Showing the same text at every turn goes against the vendors' advice. Antigravity says to inject a "message only when its content changes". The repository's `docs/features/learning-loop.design.md` says why the reminder does it anyway, and that is why it shows names and not copies |
