# The learning loop

Agents keep falling into certain failure modes, and I see the same one again and again: I correct it, I correct it again, or I complain that it keeps happening. I want no agent to fall into it again, in any client, on any machine. The learning loop is how that happens here: one failure mode becomes one small change to my written augmentations, which are everything I have written for agents to read on top of what a client and a model bring. The change is proposed by an agent as a pull request, and it is live for every client once I merge it.

Two sources name the practice. One calls it harness engineering: when an agent makes a mistake, you "engineer a solution such that the agent never makes that mistake again" ([Hashimoto][hashimoto]). The Agent Skills standard gives the step itself: "When an agent makes a mistake you have to correct, add the correction to the gotchas section" ([best practices][skills-bp]). The loop does that step for me, and leaves the decision with me.

This document gives the design and its reasons. The rules an agent follows are in the `learn` skill's own files, and this document points at them instead of repeating them.

## The loop

```mermaid
flowchart TD
    correction["I correct the agent again or for good, or complain that it keeps failing the same way"] --> fork["The agent starts a fork of the conversation"]
    fork --> fix["The agent makes the fix in my session"]
    fork --> finding["The fork follows the learn skill and reaches one finding"]
    finding --> change["One change in a worktree, checked by bin/check"]
    change --> pr["A pull request"]
    pr --> merge["I settle the wording and merge"]
    merge --> sync["bin/sync brings the checkout to the merged commit"]
    sync --> live["Every client loads it from the next session"]
    live -.-> correction
```

| Step | Who | Defined in |
| --- | --- | --- |
| Notice that a correction is repeated, that I said it holds from now on, or that I complain about a mistake agents keep making | The agent in my session | The `<corrections>` block of `library/AGENTS.md` |
| Start a fork first, then make the fix | The agent in my session | The same block |
| Find why the agent fell into the failure mode, and decide one change | The fork | `library/skills/learn/SKILL.md` and `references/lessons.md` |
| Check that the library still loads, and open a pull request | The fork | `references/pull-request.md`, and `bin/check` |
| Settle the wording and merge | I | Nothing. No agent merges |
| Make it live | `bin/sync` | `bin/sync` and `bin/install` |
| Keep a missed block in view | The reminder | `hooks/remind` and `library/hook-prompts/` |

I can also start the skill by name, on an instruction, on a client's memory notes, on sessions I name, or on an idea of my own for a new skill. Then it works in my session as a discussion.

## Terms

| Term | Meaning |
| --- | --- |
| Client | The program an agent runs in: Claude Code, Codex or Antigravity |
| Written augmentations | Everything I have written for agents to read on top of what a client and a model bring: the instruction file, the hook prompts, the lessons, and the rest of each skill with its resources |
| Library | The folder `library`, which holds all of the written augmentation |
| Failure mode | A kind of mistake that agents make again and again |
| Instruction file | `library/AGENTS.md`, the one text that every client loads in every session |
| Lesson | One or two sentences of corrected instruction, with the reason |
| Free-form augmentation | Principles, procedure and taste: the rest of a skill's instructions, and its resources |
| Finding | The skill's answer to one question: why did the agent fall into this failure mode, given the written augmentation it had? |
| Fork | A copy of the conversation in an agent of its own, where the skill is followed outside my task |
| Hook prompt | My text for one hook. It names blocks of the instruction file |
| Reminder | The script that shows a hook prompt when a client runs that hook |
| Enforced rule | A program that a client runs at a hook and that checks an action in code and can refuse it, whatever the agent read. It is not a written augmentation, and the `learn` skill never writes one |
| Client's memory | Notes that a client writes for itself, such as Claude Code's auto memory |

## The decisions, and why

### A change enters only as a pull request that I merge

An agent proposes and never merges. OWASP's advice for agent memory is the reason: "Prevent automatic re-ingestion of an agent's own generated outputs into trusted memory" ([OWASP][owasp]). A reference model for language agents says why this store needs more care than notes do: writing to an agent's procedures "is significantly riskier than writing to episodic or semantic memory, as it can easily introduce bugs or allow an agent to subvert its designers' intentions" ([CoALA][coala]). Antigravity's own `/learn` command keeps the same order: "the agent never edits configuration files immediately" ([Antigravity][ag-learn]).

An agent's proposal changes the library only, and never a program. The skill says so, and the pull request shows me every path it touched. No program enforces it, because the merge is the gate.

### Three signals start it, and nothing else does

The signals are a repeated correction, a correction that I say holds from now on, and a complaint that agents keep making the same kind of mistake. The agent recognises them by meaning, and no program matches words or counts turns. The first two have a precedent. Two vendors name the repeated correction as the moment to write an instruction: Claude Code lists "Anything you've had to correct twice already" ([Claude Code][cc-bp]), and Codex says to "add new rules only after you notice repeated mistakes" ([Codex][codex-bp]). Antigravity's guide lists "You repeat the same correction" as the sign of a "Standing convention stuck in chat" ([Antigravity][ag-prompting]). The review prompt of Hermes Agent says to "never turn a one-off request into a standing preference" "unless the user marked it general ('always', 'from now on', 'remember')" ([Hermes][hermes-review]).

The complaint has no source behind it. It is my own habit: I often ask an agent why it keeps doing something before I have worked out the correction. A complaint names the failure mode and may not say what I want instead, so a fork that has only the complaint writes no lesson and hands over to me, as the section on unattended work below says.

Three kinds of correction or complaint make no lesson: one that holds for this task only, one about operating a single client, and one that says a tool is broken, which can change tomorrow.

### The work happens in a fork, started before the fix

A fork made at the correction holds the mistake and my words, and none of the repair work that follows. Nothing is summarised or read again, and my task is not held up. On Claude Code a fork "runs in the background while you keep working" ([Claude Code][cc-subagents]). Hermes Agent starts its own review the same way, "replaying the conversation" from a warm cache ([Hermes][hermes-memory]).

The price is that the fork never sees how the fix ended. If I correct again during the fix, a second fork may start, so the skill looks at the open pull requests before it proposes.

### Unattended, one lesson. Free-form augmentation only with me

One question separates the two kinds of writing: is the content already in the conversation? A correction pins a lesson down, so a fork can draft it and I can judge it quickly. Free-form augmentation is with me, not in the conversation, so it is written in a live session. The risk of letting an agent rewrite freely has a name: "context collapse, where iterative rewriting erodes details over time" ([ACE][ace]).

A fork may find that free-form augmentation or an enforced rule looks due. It does not write that. When it also has a lesson to propose, it quotes what it saw in the pull request's remark.

A fork's work ends in one of three ways: a pull request, no change with the reason in one line, or a handover. It ends with no change when nothing is to be written, for example when only an enforced rule is due. It hands over when it cannot go on without me: it needs my answer, or the matter needs free-form augmentation and no lesson helps. It returns at once with what it found and what it needs from me, and opens no pull request, because a pull request with nothing to merge would only be a message. My session shows me what it says. That first message is the fork's only duty. After it the fork waits, and when I reach it, it goes on with me as a live session. How I reach it is not fixed here, because each client has its own way, and `references/clients.md` lists them.

### Four findings, and a repair for each

The repair depends on why the agent fell into the failure mode. No written augmentation covered the mistake. Or some existed but was not in context. Or it was in context and not followed. Or it was followed where it does not apply. `references/lessons.md` holds the repair for each.

### Five exposure levels in one order

A lesson can sit at five exposure levels, from the one an agent sees least often to the one it sees most often: a resource of a skill, the lessons section of a skill, the instruction file, the instruction file with its block named in a hook prompt, and the same with the block copied in full by the hook.

A lesson starts where it applies, not where it would be loudest. Claude Code draws that line for its own file, which is for "facts Claude should hold in every session" ([Claude Code][cc-memory]). The standard draws it inside a skill: "Keep gotchas in `SKILL.md` where the agent reads them before encountering the situation. A separate reference file works if you tell the agent when to load it" ([best practices][skills-bp]).

A lesson moves up one level only after it was missed where it sits, so every move answers an observed miss. It moves down when it is applied where it does not fit, or when a newer model no longer needs it there. The higher levels are paid for in every session. Each lesson has one home, and nothing is copied to a second place.

### A lesson of judgment stays a principle

A lesson about one exact command, path or event is worded exactly. In a lesson of judgment the right action depends on the case, so it stays a clear but abstract principle with its reason and never becomes an always-rule. The standard says: "Match the specificity of your instructions to the fragility of the task", and that explaining why "can be more effective than rigid directives" ([best practices][skills-bp]). Anthropic's own authoring skill calls "writing ALWAYS or NEVER in all caps, or using super rigid structures" a "yellow flag" ([skill-creator][skill-creator]).

A rule that must hold every time is a different thing: "If a rule must hold every time, make it a hook rather than a prompt instruction" ([Claude Code][cc-features]). I call that an enforced rule: a program that a client runs at a hook, which checks an action in code and can refuse it, whether or not the agent followed any text. All three clients have such a hook before a tool call. Codex says a hook "can block an action by returning an explicit denial" ([Codex][codex-hooks]), and Antigravity's runs "Before a tool executes" and can "block a tool call" ([Antigravity][ag-hooks]). On each of them a program that crashes or times out can let the call through, so an enforced rule is strong and not absolute.

An enforced rule fits only an exact condition, such as one command or one path, because code cannot judge a case. It is a program and not text, so the `learn` skill never writes one: in a fork or with me, the agent only says that one is due and which condition it would check. Adding one is ordinary programming work on this repository, and `hooks/README.md` says where a hook program goes. None exists yet.

### One text for every client

A lesson is worded for any agent that does the work, not for an agent in one client or on one model. No client gets its own version of a skill, because a second version must be kept in step by hand and a lesson would have two homes. A correction that is only about operating one client stays in that client's memory.

### Each reference file comes from a step of the skill

`SKILL.md` holds the whole workflow, and a reference file holds only what one of its steps leaves out. The step names the file at the point where it is needed, so an agent reads a file when it reaches that step and not before. The standard asks for this: a separate file "works if you tell the agent when to load it" ([best practices][skills-bp]).

| The step | What it leaves out | The file |
| --- | --- | --- |
| Decide one change from a finding, and word the lesson | Where a new lesson goes, the repair in each case, the exposure levels, the principles of writing a lesson | `references/lessons.md` |
| Write into a skill | The shape of a skill file, the principles of writing a skill's own text, the first lesson in a skill, a new skill | `references/skills.md` |
| Write into the instruction file | Its blocks, and the principles of writing in it | `references/instruction-file.md` |
| Write into a hook prompt | The two ways to name a block, and the principles of writing one | `references/hook-prompts.md` |
| Open the pull request | The commands, the text, the title | `references/pull-request.md` |

The four files for a kind of text share one outline: the shape of that text, then the principles of writing it. Each principle carries its reason in the words of its source. For a skill the first source is the Agent Skills standard ([best practices][skills-bp]). The instruction file has no standard, so its principles come from a guide on the blog of the Agentic AI Foundation, which keeps the `AGENTS.md` format ([AAIF][aaif-guide]), from the vendors' guides where two agree, and from a study that found such files do "not generally improve task success rates, while increasing inference cost by over 20% on average" ([Gloaguen et al.][agentsmd-study]).

`references/clients.md` is the one file that comes from no step. It holds every fact about a single client, and its sections follow the order of the steps. That keeps the other files the same on every client, and puts everything that a client's next release can break in one place.

### The reminder names blocks at the start of a turn

A correction arrives as a prompt, which starts a turn. So the start-of-turn hook is where a block that was missed can be pointed at again. The hook prompt names a block, and the block itself is already in context because the session loaded the instruction file. A name is cheap where it counts: Claude Code "inserts it into the conversation at the point where the hook fired" ([Claude Code][cc-hooks]), so whatever a hook shows is paid for again at every prompt.

This part goes against the vendors' general advice, and it is kept small for that reason. Claude Code says: "For instructions that never change, prefer CLAUDE.md" ([Claude Code][cc-hooks]). Codex says: "Keep hook and plugin context concise" ([Codex][codex-hooks]). Antigravity says to "inject a message only when its content changes, instead of repeating the same text each turn" ([Antigravity][ag-hooks]). The evidence for repeating is one study that tied instruction drift to "attention decay over long exchanges" and found that repeating the system prompt reduced it. It repeated the whole prompt, on chat models of 2023, and it measured a price: "an inverse relationship between performance and instruction stability" ([Li et al.][drift]).

So a block's name enters a hook prompt only after its instruction was missed while it sat in the instruction file. The one exception is `<corrections/>`. A missed signal starts no fork, so nothing in the loop can see that miss.

### The client's memory is an input, not a rival

| Question | The client's memory | The library |
| --- | --- | --- |
| Who writes it | The agent, for itself, as it works | I, by merging a pull request |
| What it is | "a helpful recall layer, not as the only source for rules that must always apply" ([Codex][codex-memories]) | The rules that must always apply, and the skills |
| Who reads it | The client that wrote it | All three clients, on every machine |
| How it changes | Freely | One reviewed change at a time |

The two are not kept exclusive. The fork reads the client's memory for two things: whether I gave this correction in an earlier session, and how I worded it. A note there is evidence and not yet a lesson. No program writes or deletes a note.

### The clients' own tools are advisers

Each client brings tools for this work, such as an authoring skill or a report on skills that never load. The skill may load one or recommend one to me, and `references/clients.md` lists them. No program here calls one and no check waits for one's verdict, so a tool that changes or disappears breaks nothing.

## Where a proposal is written

The skill works in a worktree of this repository under `~/.cache/agent-harness`, made from `origin/main`, and never in the live checkout, which only ever holds merged commits. Its branch is named for the client that wrote it: `claude/<name>`, `codex/<name>`, or `gemini/<name>` on Antigravity. The first two are prefixes of the Conventional Branch specification, and `gemini` follows their pattern. `bin/sync` removes the worktree and the branch once the pull request is merged.

## How each client takes part

The loop builds on four things that each client documents: a path for the instruction file, a skills folder, hooks, and a way to fork. Hooks and forks are optional by design. Without a hook nothing is repeated, and without a fork the agent tells me that the skill is due.

| | Claude Code | Codex | Antigravity |
| --- | --- | --- | --- |
| Instruction file | `~/.claude/CLAUDE.md` | `~/.codex/AGENTS.md` | `~/.gemini/config/AGENTS.md` |
| Skills folder | `~/.claude/skills` | `~/.agents/skills` | `~/.agents/skills` |
| Start-of-turn hook | `UserPromptSubmit`, from the plugin | `UserPromptSubmit`, trusted once with `/hooks` | `PreInvocation`, which runs before every model call. The script answers the first call of a turn |
| Fork | The agent starts one | The agent spawns an agent with the conversation's history | The agent cannot. A subagent starts "with a clean slate" ([Antigravity][ag-subagents]), so I fork the conversation and ask for the skill there |
| The skill by name | Its name | Its name | A sentence, because a typed `/learn` starts a command of Antigravity's own |
| Session id for the pull request | `CLAUDE_CODE_SESSION_ID` | `CODEX_SESSION_ID` | `ANTIGRAVITY_CONVERSATION_ID` |

## How the library stays in good form

Corrections push written augmentation in and up. Three things measure a change: whether I make that correction again, the standard's trigger test for a skill's name and description ([Agent Skills][skills-desc]), and my reading of free-form augmentation. A new skill is added only when no skill fits, because selection suffers from "semantic confusability among similar skills, rather than library size alone" ([Li][li]).

Nothing here runs by itself. I call the skill by name to review the library, for example when a new model generation arrives, and each lesson that moves or leaves gets its own pull request. A stored case, my request with my correction as the pass mark, can later show that a model no longer needs a lesson. Stored cases go under `evals/` at the repository's root, which any feature can use. None exists yet.

## What can be taken out

Each part exists for a weakness of today's models, so each can be taken out without the others.

| To take out | Do this | What remains |
| --- | --- | --- |
| The reminder | Switch off the hook entries, as `hooks/README.md` says, or empty the prompt file | Everything else. The instruction file is still loaded in every session |
| One block's name at the hook | A pull request that removes the name from the prompt file | The block, in the instruction file |
| The unattended start | A pull request that removes the `<corrections>` block and its name in the prompt file | The skill, when I call it by name |
| One lesson | A pull request that moves it down one level, or removes it | The rest of its skill |

## Limits

- A correction that I give once per session and do not mark as standing is connected only by the client's memory. On a client without memory, such a correction reaches the library only when I call the skill by name.
- The start rests on the agent noticing a signal. When it does not, I call the skill by name.
- A lesson of judgment can sit in the instruction file, be named at a hook, and still be missed. Claude Code says of its own instruction file: "there's no guarantee of strict compliance, especially for vague or conflicting instructions" ([Claude Code][cc-memory]). The loop then ends in a remark that the matter needs free-form augmentation, written with me.

## What has never run

- No client has loaded the library or a hook from this repository.
- The fork step has not run on any client. On Codex, whether a spawned agent's request for approval reaches me depends on its settings.
- The Claude Code plugin passes `claude plugin validate`, which warns only that the manifest has no version and no author. That is all the testing it has had. The hook entries for Codex and Antigravity follow each client's documentation and one check by that client's own model.
- The programs have tests, each in a throwaway home folder. The tests do not start a client.
- No stored case exists, and no lesson has been proposed yet.

## The name

The feature is named after the skill, `learn`, and after its shape, a cycle that crosses the folders of this repository. Hermes Agent, which saves lessons by itself, describes the same idea as a "closed learning loop" ([Hermes][hermes]). This loop is closed by me: each turn of it ends in a merge that only I make.

[hashimoto]: https://mitchellh.com/writing/my-ai-adoption-journey
[skills-bp]: https://agentskills.io/skill-creation/best-practices
[skills-desc]: https://agentskills.io/skill-creation/optimizing-descriptions
[skill-creator]: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
[owasp]: https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/
[coala]: https://arxiv.org/abs/2309.02427
[ace]: https://arxiv.org/abs/2510.04618
[li]: https://arxiv.org/abs/2601.04748
[drift]: https://arxiv.org/abs/2402.10962
[cc-memory]: https://code.claude.com/docs/en/memory
[cc-features]: https://code.claude.com/docs/en/features-overview
[cc-hooks]: https://code.claude.com/docs/en/hooks
[cc-subagents]: https://code.claude.com/docs/en/sub-agents
[codex-hooks]: https://learn.chatgpt.com/docs/hooks
[codex-memories]: https://learn.chatgpt.com/docs/customization/memories
[ag-learn]: https://antigravity.google/docs/commands/learn
[ag-prompting]: https://antigravity.google/docs/learn/prompting
[ag-hooks]: https://antigravity.google/docs/hooks
[ag-subagents]: https://antigravity.google/docs/subagents
[hermes]: https://github.com/NousResearch/hermes-agent
[hermes-review]: https://github.com/NousResearch/hermes-agent/blob/main/agent/background_review.py
[hermes-memory]: https://hermesagent.com/docs/user-guide/features/memory
[aaif-guide]: https://aaif.io/blog/writing-an-effective-agents-md
[agentsmd-study]: https://arxiv.org/abs/2602.11988
[cc-bp]: https://code.claude.com/docs/en/best-practices
[codex-bp]: https://developers.openai.com/codex/learn/best-practices
