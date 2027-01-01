# The pull request

Read this at the step that opens the pull request. It holds what that step leaves out: the commands, the text and the title.

## The commands

Replace `<name>` with two or three lowercase words for the change, joined by hyphens. Replace `<client>` with your client's branch prefix, which `clients.md` gives.

```sh
live="$(git -C ~/.agents/skills/learn rev-parse --show-toplevel)"  # the live checkout, wherever the user cloned it
git -C "$live" fetch origin
git -C "$live" worktree add ~/.cache/agent-harness/<name> -b <client>/<name> origin/main
# make the one change in ~/.cache/agent-harness/<name>, then:
"$live"/bin/check ~/.cache/agent-harness/<name>
cd ~/.cache/agent-harness/<name>
git add -A && git commit -m "<the title below>"
git push -u origin <client>/<name>
gh pr create --title "<the title below>" --body-file <a file with the text below>
```

Do not open a pull request that fails the check, and never merge one. If your shell does not keep `live` between commands, set it again.

## The text, for one lesson

The user reads this to judge the proposal quickly, so fill every part and keep each to the size shown.

```markdown
## Your words
> <your original instruction>
> <your correction or complaint, each time you gave it>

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
<only when there is one. Free-form augmentation or an enforced rule that looks due: what you saw, quoted. Or a command of the client's own that would show the user more: what it shows, and whether it is billed>

Session: <the client, and its id for this session, which `clients.md` says where to read>
```

Leave the `## Remark` part out when you have nothing to remark.

## The text, for free-form augmentation

It is free in form. It keeps the checks line and the session line.

## The title

The title of the pull request is also the commit's message. It follows the Conventional Commits specification: a type, a scope in brackets, a colon, and the change in a few lowercase words.

| The change | Type |
| --- | --- |
| A lesson or other written augmentation added | `feat` |
| A lesson reworded or moved | `fix` |
| A lesson retired | `chore` |

The scope is the skill's name, or `instructions` for the instruction file, or `hook-prompts`. For example: `feat(grpcurl): ask before guessing a request field`.
