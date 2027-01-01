# The instruction file

Read this when what you write goes into `library/AGENTS.md`.

## The shape

Each client's own path is a link to this one file, so the same text holds on every machine and for every client.

- It is made of tagged blocks with stable names, such as `<writing>` and `</writing>`, each tag alone on its line. A hook prompt names a block by its tag, so do not rename a block that a hook prompt names.
- A lesson goes into the block it belongs to. Make a new block only when no block fits, and give it a short lowercase name.
- This repository sets no size limit on it. Each client sets an outer wall of its own, a size at which it warns or cuts the file off, and `clients.md` lists them. State the file's size before and after your change in the pull request.

## Principles of writing

No standard says how to write this file. https://agents.md gives its format only. The principles below are the common ground of three kinds of source, as read on 1 January 2027:

1. A guide on the blog of the Agentic AI Foundation, which keeps the format: https://aaif.io/blog/writing-an-effective-agents-md
2. The vendors' own guides, only where two of them agree. `clients.md` lists them.
3. One study of such files: https://arxiv.org/abs/2602.11988

Most of these sources write about a file for one repository. What is kept here is what also holds for a file about how the user works.

| Principle | Reason |
| --- | --- |
| A line enters only when an agent would get the matter wrong without it, in every session, whatever the work | Claude Code: "every line in it takes a little of Claude's attention on *every* task, whether it's relevant or not". The foundation's guide: "For each instruction, ask whether knowing it would change what the agent does." |
| A line enters after a repeated mistake, and not in advance | Codex: "add new rules only after you notice repeated mistakes". Claude Code lists "Anything you've had to correct twice already" |
| Keep the file as short as it can be | Codex: "A short, accurate `AGENTS.md` is more useful than a long file full of vague rules." The study found that such a file "does not generally improve task success rates, while increasing inference cost by over 20% on average" |
| Say enough to remove the decision that went wrong, and no more | The foundation's guide: "Specificity is useful when it removes a decision the agent would otherwise have to make." |
| Word it plainly, without capitals for emphasis and without bold | Claude Code: current models "follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule". OpenAI: "generally not necessary to use all-caps". Google asks for no "unnecessary or overly persuasive language". The last two are from guides to prompting a model, GPT-4.1 and Gemini 3, and not from a page on this file |
| Add no line that can clash with another, and read the whole file before you add one | Claude Code: "if two instructions contradict each other, Claude may pick one arbitrarily". OpenAI, in its guide to prompting GPT-5: "contradictory or vague instructions can be more damaging" |
| Add no line that only urges persistence, such as to keep going | One vendor only. Claude Code lists "keep going, loop until done, don't be lazy" among advice written for older models: "Current models usually continue through an agreed task without being told." |
| Add no line that sets a verification ritual | This repository's own rule, with no source behind it. A check that the agent can run is a different thing: Claude Code calls "a check to pass" "still worth doing", and Codex lists "What done means and how to verify work" among what the file covers |
| A procedure, or what matters in one kind of work only, belongs in a skill | Claude Code: "If an entry is a multi-step procedure or only matters for one part of the codebase, move it" out of the file. Codex: "keep the main file concise and reference task-specific markdown files" |
| A rule that can have no exception is not made stronger here | Claude Code: "adding IMPORTANT probably won't fix it". The foundation's guide: the file "should not be the only thing preventing an invalid change". Such a rule is an enforced rule |
| Remove a line that no longer changes what an agent does | The foundation's guide: "Instructions that no longer affect decisions should be removed." Claude Code asks to review the file "periodically to remove outdated or conflicting instructions" |
