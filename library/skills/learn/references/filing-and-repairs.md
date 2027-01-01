# Filing and repairs

Read this when you decide the change. One failure mode gets one change.

## Where a lesson goes

Ask these in order, and stop at the first yes.

| Question | If yes, the lesson goes to |
| --- | --- |
| Does it hold in one repository only? | That repository's own instruction file. Open no pull request here. Return the line to the user's session, and it goes in through that repository's own review |
| Should the agent hold it in every session, whatever the work? | The instruction file, `library/AGENTS.md`: a line in the tagged block it belongs to, or a new block |
| Is it needed while one kind of work is going on? | The skill for that work. A new skill only if none fits, after you have compared it with the skills that look alike. `skill-file.md` says what such a skill holds |
| Inside that skill: must the agent read it every time the skill is active? | The `## Lessons` section of `SKILL.md`, which `skill-file.md` places. If not, a resource, with one line under `## Resources` that says when to read it |

Each lesson has one home. Copy nothing to a second place.

Two more rules decide the skill.

- Written augmentation that names a technology goes to that technology's skill, so that a general skill does not load it where the technology is absent.
- A lesson about work that a third-party skill does goes into a skill of the user's own for that work. A third-party skill is one that has no folder under `library/skills/` here, and its installer overwrites its folder.

## The five exposure levels, in one order

The list runs from the level at which an agent sees a text least often to the level at which it sees it most often. "Up" means toward the end of the list, and "down" toward its start.

1. A resource of a skill. In context when the agent reads it. It costs nothing until then.
2. The lessons section of a skill. In context when the agent judges that the skill's work is going on. It can be missed.
3. The instruction file. In context in every session, and paid for in every session.
4. The instruction file, with the block's name inside a sentence of a hook prompt. The name is shown each time that hook runs.
5. The same, with the name alone on a line of the hook prompt. The reminder then copies the whole block each time that hook runs.

A lesson starts where the filing questions put it. It moves up one level only after it was missed where it sits, and each move is its own pull request. It moves down one level when it is applied where it does not fit, or when a newer model no longer needs it there.

## The repair for each finding

| Finding | Kind of lesson | Propose |
| --- | --- | --- |
| No written augmentation covers the mistake | Either | One lesson, placed by the filing questions |
| Some exists but was not in context | Either | See the next table |
| It was in context and not followed | Exact condition | The exact wording. If the correction returns, remark that an enforced rule is due |
| It was in context and not followed | Judgment | The reason, stated beside the principle. If the correction returns, one level up |
| It was followed where it does not apply | Exact condition | The corrected condition |
| It was followed where it does not apply | Judgment | The reason, so that an agent can see where the lesson stops. Then one level down |

An exact condition is one command, one path or one event. A judgment is a matter where the right action depends on the case, such as when to look for a reference first. Never narrow a judgment into a rule because it was followed in the wrong place. That turns "consider this" into "always do this", which is the mistake the correction named.

| Why it was not in context | Propose |
| --- | --- |
| Its skill did not load | Check that the client's catalog shows the skill. Codex shows a name and a location without the description by default, so there the name must carry the trigger. Then reword the name and the description, and test them only with the user's yes. If the correction returns, the instruction file |
| A different skill of the user's was active for this work | Move the lesson to that skill |
| A third-party skill was active for this work | Nothing moves into that skill. Treat the lesson's own skill as one that did not load |
| It sits in a resource that the agent did not read | Reword the line that says when to read it, or move the text into the lessons |
| The live checkout was behind the repository | Nothing in the library. Tell the user to run `bin/sync` |

## When a lesson cannot carry the matter

A lesson is one or two sentences. When any of these holds, free-form augmentation or an enforced rule looks due. A fork does not write that. It says what looks due and quotes what it saw, in the pull request's remark when it also has a lesson to propose. When it has none, it opens no pull request: it hands the matter over to the user, as `SKILL.md` says, or, when only an enforced rule is due, ends with no change and says which exact condition the rule would check.

- The correction carried a reason or a principle that one or two sentences cannot hold.
- The new lesson shares a cause with lessons already in that skill.
- A lesson returned after it was reworded.
- A lesson needs exceptions to be right.
- A lesson of judgment sits in the instruction file, is named in a hook prompt, and was still missed. Then a short lesson cannot carry the matter.

An enforced rule, as `SKILL.md` defines it, is a program that a client runs at one exact event. It backs a lesson, which keeps its home and its wording. This skill writes none, in a fork or with the user, because it is a program and not text: say that one is due, and name the exact condition it would check.

## Retiring a lesson

A lesson leaves when the user judges it unneeded, in a review. The pull request that removes it names the clients its corrections came from. A lesson that was corrected on another client stays until the user judges it unneeded there too.
