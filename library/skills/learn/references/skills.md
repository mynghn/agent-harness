# Skills

Read this when what you write goes into a skill: a lesson into its `SKILL.md`, a change to the skill's own text, or a new skill.

## The shape

````markdown
---
name: <the folder's name>
description: <what the skill does, and when to use it, on this one line>
---

<A short opening: what the work is for, and what a good result is.>

## Lessons

- <One lesson: what to do in a situation, and why.>

## <The free-form augmentation, under headings of its own>

## Resources

- Read `references/<file>.md` when <the condition>.
````

| Rule | Reason |
| --- | --- |
| A short opening comes first. It does not repeat when to use the skill | A model reads forward, so the opening frames the lessons after it. When to use the skill is the description's job |
| `## Lessons` comes next, before the free-form augmentation | Two clients keep the top of a skill when they cut it. Claude Code re-attaches a loaded skill after compaction, "keeping the first 5,000 tokens of each". Antigravity truncates an inlined skill, "keeping the top of the file" |
| `## Resources` comes last, with one line per resource that says when to read it | The standard: a separate file "works if you tell the agent when to load it" |
| At most 500 lines in `SKILL.md` | The standard: "Keep your main `SKILL.md` under 500 lines." `bin/check` refuses more |
| A name that describes the task, and that no client uses for a command of its own | Codex "omits skill descriptions from the model's initial skill list by default", so there the name must carry the trigger. A name a client has taken cannot be typed to start the skill |
| Header fields that the standard defines. A client's own field only where a skill needs one | The file is shared by every client |
| No skill inside a skill. A resource becomes a skill only when other work needs it | The standard has three levels: the catalog entry, the instructions and the resources |

## Principles of writing

A skill's own text is free-form augmentation: its description, its opening, its sections and its resources. These principles are the common ground of the sources below, as read on 1 January 2027. They are also the measure for what you keep from a client's authoring skill.

The sources, in this order:

1. The Agent Skills standard: https://agentskills.io/specification, https://agentskills.io/skill-creation/best-practices and https://agentskills.io/skill-creation/optimizing-descriptions
2. A vendor's own guide, only where it agrees with the standard or with another vendor's guide. `clients.md` lists the guides.

| Principle | Reason |
| --- | --- |
| Write it from the user's own knowledge of the work, not from general knowledge | The standard: "Effective skills are grounded in real expertise." Written from training knowledge alone, the result is "vague, generic procedures". This is why a skill's own text is written only with the user |
| Add what the agent lacks, and leave out what it knows | The standard's test for each piece: "Would the agent get this wrong without this instruction?" Antigravity: "Omit general coding advice the agent already knows" |
| One skill covers one coherent unit of work | The standard: "Skills scoped too narrowly force multiple skills to load for a single task", and those scoped too broadly "become hard to activate precisely". Codex: "Keep each skill focused on one job." |
| Give steps and one working example, not every edge case | The standard: "Concise, stepwise guidance with a working example tends to outperform exhaustive documentation." |
| Match how exact an instruction is to how fragile the step is, and give the reason where several ways are valid | The standard: "Match the specificity of your instructions to the fragility of the task." Anthropic's authoring skill asks to explain "why things are important in lieu of heavy-handed musty MUSTs". Claude Code's page on skills says the opposite to save tokens, "State what to do rather than narrating how or why", and the standard ranks first |
| Name one default, not a list of options | The standard: "pick a default and mention alternatives briefly" |
| Teach how to approach a kind of problem, not the answer to one case | The standard: "the *approach* should generalize even when individual details are specific". Anthropic's authoring skill: "make the skill general and not super-narrow to specific examples" |
| The description says what the skill does and when to use it, in the words of what the user is trying to do | The standard: "the description carries the entire burden of triggering", so "Describe what the user is trying to achieve, not the skill's internal mechanics." When a skill loads where it should not, the standard's repair is to "Add specificity about what the skill does *not* do", and Antigravity's is to "add explicit negative triggers" |
| Try it on real work, and read what the agent did, not only what it produced | The standard: "Run the skill against real tasks", and "Read agent execution traces, not just final outputs." Codex: "Test prompts that should select the skill and similar prompts that should skip it." A billed test needs the user's yes |

## The first lesson in a skill

A skill has a lessons section only once it has a lesson. An empty one would be loaded every time and say nothing. With the first lesson, add `## Lessons` directly under the opening, above the skill's first heading of its own. If the skill has no opening, put the section first under the header and write no opening for it: an opening is free-form augmentation. Change nothing else in the file.

## A new skill

A new skill comes about in two ways.

- **From a lesson that has no home.** The filing questions send a lesson to the skill for its kind of work, and sometimes no skill fits. Then the new skill is the smallest one that can hold the lesson: the header and a `## Lessons` section with that one lesson. Write no opening and no other section, because those are free-form augmentation. The name and the description are the part to take care over, since they decide when an agent loads the skill. Say in the pull request which skills you compared it with, and why none fits. The change is still one lesson.
- **From an idea of the user's.** That is free-form augmentation. It has a lessons section only once it has a lesson.
