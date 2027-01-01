# Lessons

Read this at the step that decides one change from a finding, and again when you word the lesson. `SKILL.md` says which kind of repair each finding calls for. This file holds what that step leaves out: where a new lesson goes, the exact repair in each case, the order of the exposure levels, and the signs that a lesson cannot carry the matter.

Two words run through the repairs. An exact condition is one command, one path or one event. A judgment is a matter where the right action depends on the case, such as when to look for a reference first.

## The shape

A lesson is one or two sentences: what to do in a situation, and why. It has no name of its own. It sits as one item of a skill's `## Lessons` list, as one line of a block of the instruction file, or in a resource of a skill.

## Principles of writing

Step 5 of `SKILL.md` says how a lesson is worded. This table gives the reason behind each part of that step, and the two principles that the step leaves out. The sources were read on 1 January 2027. "The standard" is the Agent Skills standard, which `skills.md` links, and `clients.md` lists the vendors' pages.

| Principle | Reason |
| --- | --- |
| A lesson is a correction that a failure showed to be missing, never advice given in advance | The standard calls such lines "concrete corrections to mistakes the agent will make without being told otherwise". Two vendors say the same of their instruction files: Claude Code lists "Anything you've had to correct twice already", and Codex says to "add new rules only after you notice repeated mistakes" |
| Say what to do, and why | The standard: "an agent that understands the purpose behind an instruction makes better context-dependent decisions" |
| Word an exact condition exactly | The standard asks for exact wording "when operations are fragile, consistency matters, or a specific sequence must be followed" |
| Keep a judgment as a principle with its reason, and never turn it into a fixed rule | The standard leaves the agent free "when multiple approaches are valid and the task tolerates variation", and says that there explaining why "can be more effective than rigid directives" |
| Leave the incident out | The standard: "the *approach* should generalize even when individual details are specific" |
| Use no capitals for emphasis, and no bold | Anthropic's authoring skill calls "writing ALWAYS or NEVER in all caps, or using super rigid structures" a "yellow flag". Claude Code says that emphasis "mostly makes Claude over-apply the rule", and OpenAI, in its guide to prompting GPT-4.1, that it is "generally not necessary to use all-caps" |
| Word it for any agent that does the work | This repository's own rule: one text serves every client, so a lesson names no client and no model |

## Nothing covers the mistake: where the new lesson goes

Ask these in order, and stop at the first yes.

| Question | If yes, the lesson goes to |
| --- | --- |
| Does it hold in one repository only? | That repository's own instruction file, which is outside the library. The ending is no change: return the line, and it goes in through that repository's own review |
| Should the agent hold it in every session, whatever the work? | The instruction file, `library/AGENTS.md`: a line in the tagged block it belongs to, or a new block |
| Is it needed while one kind of work is going on? | The skill for that work. A new skill only if none fits, after you have compared it with the skills that look alike. `skills.md` says what such a skill holds |
| Inside that skill: must the agent read it every time the skill is active? | The `## Lessons` section of `SKILL.md`, which `skills.md` places. If not, a resource, with one line under `## Resources` that says when to read it |

Each lesson has one home. Copy nothing to a second place.

Two more rules decide the skill.

- Written augmentation that names a technology goes to that technology's skill, so that a general skill does not load it where the technology is absent.
- A lesson about work that a third-party skill does goes into a skill of the user's own for that work. A third-party skill is one that has no folder under `library/skills/` here, and its installer overwrites its folder.

## Something covers it but was not in context: why, and what to propose

| Why it was not in context | Propose |
| --- | --- |
| Its skill did not load | Check that the client's catalog shows the skill, as `clients.md` says for your client. Then reword the name and the description, and run no test of them without the user's yes. If the failure returns, the instruction file |
| A different skill of the user's was active for this work | Move the lesson to that skill |
| A third-party skill was active for this work | Nothing moves into that skill. Treat the lesson's own skill as one that did not load |
| It sits in a resource that the agent did not read | Reword the line that says when to read it, or move the text into the lessons |
| The live checkout was behind the repository | Nothing in the library. The ending is no change: say that the user should run `bin/sync` |

## It was in context and not followed

| Kind of lesson | Propose |
| --- | --- |
| Exact condition | The exact wording. If the failure returns, an enforced rule is due |
| Judgment | The reason, stated beside the principle. If the failure returns, one exposure level up |

## It was followed where it does not apply

| Kind of lesson | Propose |
| --- | --- |
| Exact condition | The corrected condition |
| Judgment | The reason, so that an agent can see where the lesson stops. Then one exposure level down |

Never narrow a judgment into a rule because it was followed in the wrong place. That turns "consider this" into "always do this", which is the mistake the correction named.

## The five exposure levels, in one order

The list runs from the level at which an agent sees a text least often to the level at which it sees it most often. "Up" means toward the end of the list, and "down" toward its start.

1. A resource of a skill. In context when the agent reads it. It costs nothing until then.
2. The lessons section of a skill. In context when the agent judges that the skill's work is going on. It can be missed.
3. The instruction file. In context in every session, and paid for in every session.
4. The instruction file, with the block's name inside a sentence of a hook prompt. The name is shown each time that hook runs.
5. The same, with the name alone on a line of the hook prompt. The reminder then copies the whole block each time that hook runs.

A lesson starts where the filing questions put it. It moves up one level only after it was missed where it sits, and each move is its own pull request. It moves down one level when it is applied where it does not fit, or when a newer model no longer needs it there. `hook-prompts.md` gives the two forms that levels 4 and 5 are written in.

## The signs that a lesson cannot carry the matter

A lesson is one or two sentences. When any of these holds, more than a lesson is due, and `SKILL.md` says what follows.

- The correction carried a reason or a principle that one or two sentences cannot hold.
- The new lesson shares a cause with lessons already in that skill.
- A lesson returned after it was reworded.
- A lesson needs exceptions to be right.
- A lesson of judgment sits in the instruction file, is named in a hook prompt, and was still missed.

## Retiring a lesson

A lesson leaves when the user judges it unneeded, in a review. The pull request that removes it names the clients its corrections came from. A lesson that was corrected on another client stays until the user judges it unneeded there too.
