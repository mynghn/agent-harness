# The instruction file and the hook prompts

Read this before you change `library/AGENTS.md` or a file under `library/hook-prompts/`.

## The instruction file

`library/AGENTS.md` is the one text that every client loads in every session. Each client's own path is a link to it, so the same text holds on every machine and for every client.

- It has no size limit, and it is kept as short as it can be. A line enters only when an agent would get the matter wrong without it, in every session, whatever the work. State the file's size before and after your change in the pull request.
- It is made of tagged blocks with stable names, such as `<writing>` and `</writing>`, each tag alone on its line. A hook prompt names a block by its tag, so do not rename a block that a hook prompt names.
- A lesson goes into the block it belongs to. Make a new block only when no block fits, and give it a short lowercase name.
- Word it plainly, without capitals for emphasis and without bold.
- Add no line that urges persistence or a verification ritual, and none that can clash with another line. Read the whole file before you add one.
- The clients set the outer walls. Antigravity cuts a rule file off at 24,000 bytes, and Claude Code warns from 40,000 characters. Codex's limit of 32 KiB covers a project's instruction files and not this one.
- On Antigravity this file shares a budget of 20,000 tokens with a workspace's own rules and ranks below them. A workspace that fills the budget leaves only this file's path in context, and a block name in a hook prompt then points at nothing.

## The hook prompts

A hook prompt is the user's text for one hook. The reminder shows `library/hook-prompts/on-turn-start.md` at the start of each turn, on all three clients, as extra context beside the user's prompt. A file is named for its hook, and `bin/check` refuses any other name.

A prompt can refer to a block of the instruction file in two ways.

- A name inside a sentence, such as `<writing/>`, is shown as written and points at the block. The block is already in context, because the session loaded the instruction file.
- A line that holds only a name is replaced by that block as it stands in the instruction file, tags included.

Rules for a hook prompt:

- An instruction that must hold on every client lives in the instruction file, and the hook prompt names its block. A client without that hook, and a run with the reminder switched off, never see a hook prompt's own text.
- A hook prompt's own text is only what makes sense at that hook, such as why the text is shown now.
- A block's name enters a hook prompt only after its instruction was missed while it sat in the instruction file.
- A name inside a sentence comes first. A name alone on a line, which copies the whole block, comes only after the name alone was missed. Hook text stays in the conversation, so a copy is paid for at every run of the hook.
- One prompt file serves every client that has the hook.
- `bin/check` refuses a prompt that names a block the instruction file does not have.
