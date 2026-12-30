# The skill file

Read this before you add the first lesson to a skill, and before you write a new skill.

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

## A skill that has no lessons section

A skill has a lessons section only once it has a lesson. An empty one would be loaded every time and say nothing. With the first lesson, add `## Lessons` directly under the opening, above the skill's first heading of its own. If the skill has no opening, put the section first under the header and write no opening for it: an opening is free-form augmentation, which is written with the user. Change nothing else in the file.

## A new skill

A new skill comes about in two ways.

- **From a lesson that has no home.** The filing questions send a lesson to the skill for its kind of work, and sometimes no skill fits. Then the new skill is the smallest one that can hold the lesson: the header and a `## Lessons` section with that one lesson. Write no opening and no other section, because those are free-form augmentation. The name and the description are the part to take care over, since they decide when an agent loads the skill. Say in the pull request which skills you compared it with, and why none fits. A fork may do this unattended, because the change is still one lesson.
- **From an idea of the user's.** That is free-form augmentation, so it is written with the user in a live session. It has a lessons section only once it has a lesson.
