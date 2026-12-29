# The instruction file

Read this before you change `library/AGENTS.md`.

`library/AGENTS.md` is the one text that every client loads in every session. Each client's own path is a link to it, so the same text holds on every machine and for every client.

- It has no size limit, and it is kept as short as it can be. A line enters only when an agent would get the matter wrong without it, in every session, whatever the work. State the file's size before and after your change in the pull request.
- It is made of tagged blocks with stable names, such as `<writing>` and `</writing>`, each tag alone on its line. A hook prompt names a block by its tag, so do not rename a block that a hook prompt names.
- A lesson goes into the block it belongs to. Make a new block only when no block fits, and give it a short lowercase name.
- Word it plainly, without capitals for emphasis and without bold.
- Add no line that urges persistence or a verification ritual, and none that can clash with another line. Read the whole file before you add one.
- The clients set the outer walls. Antigravity cuts a rule file off at 24,000 bytes, and Claude Code warns from 40,000 characters. Codex's limit of 32 KiB covers a project's instruction files and not this one.
- On Antigravity this file shares a budget of 20,000 tokens with a workspace's own rules and ranks below them. A workspace that fills the budget leaves only this file's path in context, and a block name in a hook prompt then points at nothing.
