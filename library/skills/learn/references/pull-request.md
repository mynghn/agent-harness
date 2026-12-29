# The pull request

Read this when you open the pull request.

## Steps

Replace `<name>` with two or three lowercase words for the lesson, joined by hyphens. Replace `<client>` with the prefix that the Conventional Branch specification gives your client: `claude` on Claude Code, `codex` on Codex, and `ai` on Antigravity, which has no prefix of its own there.

```sh
git -C ~/.local/share/agent-harness fetch origin
git -C ~/.local/share/agent-harness worktree add ~/.cache/agent-harness/<name> -b <client>/<name> origin/main
# make the one change in ~/.cache/agent-harness/<name>, then:
~/.local/share/agent-harness/bin/check ~/.cache/agent-harness/<name>
cd ~/.cache/agent-harness/<name>
git add -A && git commit -m "<the title below>"
git push -u origin <client>/<name>
gh pr create --title "<the title below>" --body-file <a file with the text below>
```

Change only what is under `library/`, and `evals/` for a stored case. The user sees every path you touched in the pull request. Do not open a pull request that fails the check. Never merge, and never edit `~/.local/share/agent-harness` itself.

## The text, for one lesson

The user reads this to judge the proposal quickly, so fill every part and keep each to the size shown.

```markdown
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

## The title

The title of the pull request is also the commit's message. It follows the Conventional Commits specification: a type, a scope in brackets, a colon, and the change in a few lowercase words.

| The change | Type |
| --- | --- |
| A lesson or guidance added | `feat` |
| A lesson reworded or moved | `fix` |
| A lesson retired | `chore` |

The scope is the skill's name, or `instructions` for the instruction file, or `hook-prompts`. For example: `feat(grpcurl): ask before guessing a request field`.

## Rules for the text

- Quote only the user's own words. The repository is public, so leave out what is plainly private, such as a secret, a person's name or another project's details.
- The session line holds the client's name and the id only, never a path. `native-tools.md` says where each client keeps the id. A client that gives none gets a line with its name alone.
- Leave the `## Remark` part out when you have nothing to remark.
- A pull request for longer guidance, written with the user in a live session, is free in form. It keeps the checks line and the session line.
