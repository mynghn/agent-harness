# The hook prompts

Read this before you change a file under `library/hook-prompts/`, and before you move a lesson up from the instruction file.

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
