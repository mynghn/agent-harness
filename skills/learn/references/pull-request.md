# The pull request

Read this when you open the pull request.

## Steps

Replace `<name>` with two or three words for the lesson, joined by hyphens.

```sh
git -C ~/.local/share/agent-harness fetch origin
git -C ~/.local/share/agent-harness worktree add ~/.cache/agent-harness/<name> -b learn/<name> origin/main
# make the one change in ~/.cache/agent-harness/<name>, then:
~/.local/share/agent-harness/bin/check ~/.cache/agent-harness/<name>
cd ~/.cache/agent-harness/<name>
git add -A && git commit -m "<the title below>"
git push -u origin learn/<name>
gh pr create --title "<the title below>" --body-file <a file with the text below>
```

The check refuses a `learn/` branch that changes anything but `instructions.md` and the folders `skills`, `hook-prompts` and `evals`. Do not open a pull request that fails the check. Never merge, and never edit `~/.local/share/agent-harness` itself.

## The text, for one lesson

The user reads this to judge the proposal quickly, so fill every part and keep each to the size shown.

```markdown
Lesson: <skill or instruction file>: <the lesson in a few words>

## Your words
> <your original instruction>
> <your correction, each time you gave it>

## Finding
<one of the four findings, and the evidence for it in one sentence>
<the client and the model the mistake was seen on>

## Change
<the file, and the one line added, reworded or moved>

## Applies when
<the scope in one sentence, and one case where it should not apply>

## Checks
<instruction file: n characters, and m before this change. Skill file: n lines. Look-alike skills: none, or their names>

## Remark
<only when there is one. Longer guidance or an enforced rule that looks due: what the fork saw, quoted. Or a command of the client's own that would show you more: what it shows, and whether it is billed>

Session: <the client, and its id for this session when the client gives one>
```

The first line is also the pull request's title and the commit's message.

## Rules for the text

- Quote only the user's own words. The repository is public, so leave out what is plainly private, such as a secret, a person's name or another project's details.
- The session line holds the client's name and the id only, never a path. `native-tools.md` says where each client keeps the id. A client that gives none gets a line with its name alone.
- Leave the `## Remark` part out when you have nothing to remark.
- A pull request for longer guidance, written with the user in a live session, is free in form. It keeps the checks line and the session line.
