# Skills

Read this when what you write goes into a skill: a lesson into its `SKILL.md`, a change to the skill's own text, or a new skill.

## The shape of a skill file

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

## The first lesson in a skill

A skill has a lessons section only once it has a lesson. An empty one would be loaded every time and say nothing. With the first lesson, add `## Lessons` directly under the opening, above the skill's first heading of its own. If the skill has no opening, put the section first under the header and write no opening for it: an opening is free-form augmentation. Change nothing else in the file.

## A skill's own text

A skill's own text is free-form augmentation: its opening, its sections and its resources. The rules of writing it come from these sources, in this order.

1. The Agent Skills standard: https://agentskills.io/specification and https://agentskills.io/skill-creation/best-practices
2. A vendor's own guide, only where it agrees with the standard or with another vendor's guide. `clients.md` lists the guides.

## A new skill

A new skill comes about in two ways.

- **From a lesson that has no home.** The filing questions send a lesson to the skill for its kind of work, and sometimes no skill fits. Then the new skill is the smallest one that can hold the lesson: the header and a `## Lessons` section with that one lesson. Write no opening and no other section, because those are free-form augmentation. The name and the description are the part to take care over, since they decide when an agent loads the skill. Say in the pull request which skills you compared it with, and why none fits. The change is still one lesson.
- **From an idea of the user's.** That is free-form augmentation. It has a lessons section only once it has a lesson.
