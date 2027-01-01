---
name: learn
description: Turns a failure mode that the user keeps seeing in LLM agents, or the user's own idea for a new skill or a new standing instruction, into one proposed change to their written augmentations. Written augmentations are the texts the user has written for agents to read on top of their built-in behaviour, namely the global instruction file (AGENTS.md) and the skills with their reference files. Use when the user repeats a correction, says that one holds from now on, complains that agents keep making the same kind of mistake ("why do you keep doing this?"), corrects what one of those texts or a memory note already covers, or wants a new skill or other augmentation of their own written.
---
LLM agents keep falling into certain failure modes, and the user sees the same one again and again. This work turns one failure mode, or one idea of the user's, into one proposed change to their written augmentations, which they read and merge. The change may be one sentence or a whole new skill. A good result is text the user would have written themselves: true beyond today's task, no longer than it needs to be, and filed where an agent has it in context when the situation returns.

## Terms

- **Written augmentations**: everything the user has written for agents to read on top of their built-in behaviour. They are the instruction file, the hook prompts, the lessons, and the rest of each skill with its resources. The library, defined below, holds all of them.
- **Lesson**: one or two sentences of corrected instruction, with the reason. It says what to do in a situation, and why. A lesson is not a skill. A skill is a whole text for one kind of work, which the user designs, and its name and description decide when an agent loads it. A lesson is one instruction that a failure mode showed to be missing. It has no name of its own, so it sits inside a skill or the instruction file, and an agent reads it whenever it reads that text. Lessons are kept beside skills for two reasons. Most failure modes need one sentence, and a new skill for each would fill the catalog with skills too alike for an agent to choose between. And a lesson is small enough to be drafted from the conversation alone and judged by the user at a glance, while a skill needs the user's design.
- **Free-form augmentation**: principles, procedure and taste. It is the rest of a skill's instructions and its resources, and it is written only with the user.
- **Library**: the library of all the user's written augmentations. It is the folder `library` of the user's repository, and holds the instruction file, `AGENTS.md`, the skills and the hook prompts.
- **Failure mode**: a kind of mistake that agents make again and again. The user shows you one in three ways: they repeat a correction, they say that a correction holds from now on, or they complain that agents keep doing it. A complaint is the earliest of the three, and may not yet say what the user wants instead.
- **Client**: the program an agent runs in: Claude Code, Codex or Antigravity.
- **Instruction file**: `library/AGENTS.md`, the one text that every client loads in every session.
- **Hook prompt**: a short text of the user's that is shown to the agent again during a session. A hook is a moment at which a client runs a program for the user, such as the start of each turn. The program here shows the hook prompt, which names the blocks of the instruction file to keep to.
- **Enforced rule**: a program of the user's that a client runs at a hook, such as before a command runs, and that checks the action in code and can refuse it. It acts whether or not the agent read or followed any text, so it is not a written augmentation, and it sits with the repository's programs, outside the library. It fits only an exact condition, such as one command or one path, because code cannot judge a case. Because it is not text, this work never writes one.
- **Finding**: your answer to one question, why did the agent fall into this failure mode, given the written augmentation it had? There are four: none covers the mistake; some exists but was not in context; it was in context and not followed; it was followed where it does not apply.
- **Exposure level**: how often an agent sees a lesson, by where it sits. There are five levels, from the one an agent sees least often to the one it sees most often: a resource of a skill, a skill's lessons section, the instruction file, the instruction file with its block named in a hook prompt, and the same with the block copied in full.
- **Fork**: a copy of the conversation in an agent of its own.
- **Client's memory**: notes that a client writes for itself. A note there is evidence and not yet a lesson.

## How to do the work

You propose one change to the library, and the user merges it. Two things are fixed before the steps: which route you follow, and how the work can end.

### Which route you follow

Where you run decides how you work, and you know it from the start.

- **In the user's main session, when the user has not asked for this skill:** this work belongs in a fork of the conversation, so that it stays out of the user's task. Start a fork for it and go back to the task. If you have no way to fork, tell the user in one line that this skill is due, and go back to the task.
- **In that fork:** follow the unattended route.
- **When the user asks for this skill, in any session, or reaches you in a fork that handed over:** follow the live route. On a client where you cannot fork, this is the only route.

### How the work ends

The work ends in one of three ways, and each step below names the one it leads to.

- **A proposal:** one change, in a pull request. You return what you changed and the link, as "Propose the change" says.
- **No change:** there is nothing for this work to write. Return the reason in one line and open no pull request. The work is over, and you do not wait.
- **A handover**, in a fork only: you cannot go on without the user. Stop at that step, return at once with what you found and what you need from the user, and open no pull request. The main session shows that to the user. Your only duty is that first message. After it you wait. When the user reaches you, however they do it, you are in a live session from that point: follow the live route, and keep the evidence and the search you already have.

### Unattended, in a fork

Do this work only. Leave the user's task to the main session, the fix included, change nothing outside your worktree, and start no other fork. Unattended you can finish only a lesson.

1. **Collect the evidence.** It is the conversation above: quote the user's original instruction and each correction or complaint in their words. Use only what you can point to, a message of the user's or a result, and guess nothing about the user.
2. **Search what already exists before you conclude.** Search the instruction file, every `SKILL.md`, and the conversation, for which skills loaded and which resources were read. Read the client's memory for this repository, which `references/clients.md` names for your client, for two things: whether the user saw this failure mode in an earlier session, and how they worded it. Look at the open pull requests too. If one already proposes this lesson, the ending is no change: return its link.
3. **Rule out what makes no lesson, then reach a finding.** First rule out three kinds of correction or complaint that make no lesson. One holds for this task only. One is about operating the client you run in, its own tools, flags, hooks or files, and not about the user's work. One says that a tool is broken or a problem unsolved, which can change tomorrow. For these the ending is no change: say which of the three it is. If a complaint is all you have and nothing in the conversation or the client's memory shows what the user wants instead, hand over, with the complaint in the user's words and the one thing you need to know. Otherwise reach one of the four findings.
4. **Decide one change from the finding.** The finding says which kind of repair is due. One failure mode gets one change: one line added, reworded or moved.
   - **Nothing covers the mistake:** add one lesson, and choose where it goes. That place sets its exposure level.
   - **Something covers it but was not in context:** change nothing in what it says. Make it reach the agent: reword what loads it, move it to the skill that was active, or raise it one exposure level.
   - **It was in context and not followed:** make it harder to miss, with exact wording for an exact condition or the reason for a judgment. If the failure returns after that repair was merged, raise a judgment one exposure level, and for an exact condition say that an enforced rule is due.
   - **It was followed where it does not apply:** correct an exact condition. For a judgment, state the reason so that an agent can see where the lesson stops, and lower it one exposure level.

   `references/lessons.md` holds what this step leaves out: the questions that place a new lesson, the exact repair for each case, and the signs that a lesson cannot carry the matter. Read it before you decide. The part of the library that the lesson goes into has rules of its own. Read them before you word the lesson: `references/skills.md` for a skill, `references/instruction-file.md` for the instruction file, and `references/hook-prompts.md` for a hook prompt.

   When a lesson cannot carry the matter, one of three things follows. If free-form augmentation looks due and a lesson still helps by itself, go on to step 5 with the lesson, and name what else looks due in the pull request's remark. If free-form augmentation looks due and no lesson helps, hand over, with what looks due and the user's words quoted. If only an enforced rule is due, the ending is no change: say that one is due and which exact condition it would check.
5. **Word the lesson.** Say what to do in a situation, and why, in one or two sentences. Word it for any agent that does this work. Do not address it to an agent in one client or on one model, and rely on no equipment that only one client has. Word an exact condition exactly. Keep a judgment as a clear but abstract principle with its reason, because the right action depends on the case, and a fixed rule would be applied where it does not fit. Leave the incident out: no dates, ticket numbers or quoted messages, so that the lesson stands without them. `references/lessons.md` gives the reason behind each of these.
6. **Propose the change**, as the section below says.

### With the user, in a live session

1. **Hear the user out.** They usually bring a raw idea or a failure mode in their own words. If the failure is in the conversation above, quote their words from it. Ask what they mean, which work it is for, and what an agent does wrong without it. If they point you at something to read, such as a memory note, an earlier session or a part of the library to review, read it. Guess nothing about the user.
2. **Search what already exists.** Search as step 2 of the unattended route says, and tell the user what you found.
3. **Settle with the user which kind of writing it needs.** A lesson is enough when one or two sentences can carry the matter. Free-form augmentation is needed for principles, procedure or taste, and for a new skill of the user's design. Settle too whether it extends a skill that exists or needs a new one.
4. **For a lesson,** follow steps 3 to 5 of the unattended route, with two differences. Where that route ends with no change, tell the user the reason, and where it hands over, ask the user. And propose the wording and let the user settle it before you go on.
5. **For free-form augmentation,** bring the client's own help first. If your catalog has the client's own authoring skill, which `references/clients.md` names, load it and work with it from the start. Keep from it only what the Agent Skills standard or another vendor also says, which the principles of writing in `references/skills.md` set out, and run nothing billed, such as an eval, without the user's yes. Then draft with the user: propose a shape first, then wording, and let them settle both. For a skill, new or not, follow `references/skills.md`. Word it for any agent that does this work, not for an agent in one client or on one model.
6. **Propose the change**, as the section below says.

### Propose the change

The live checkout of the user's repository is wherever they cloned it. This skill is installed as a link into it, so this command prints the checkout's path: `git -C ~/.agents/skills/learn rev-parse --show-toplevel`.

1. **Make the change in a new worktree.** Make it in a worktree of the repository under `~/.cache/agent-harness`, made from `origin/main`, on a branch named for your client as `references/pull-request.md` says. Read each file there again before you change it, because a copy quoted in the conversation can be stale. Leave the live checkout alone, because only a merged commit goes live. Run the live checkout's `bin/check` on the worktree.
2. **Open a pull request.** `references/pull-request.md` holds the commands, the text and the title. End the text with the session line: the client you run in and its id for this session, read as `references/clients.md` says. Write the id only, never a path. Return what you changed and the link in at most three lines, with the lesson itself if you wrote one. If the push or the pull request is refused, return the change, the worktree's path and what was refused in place of the link.

### On either route

The client may have a tool of its own that shows the user more than you can see, such as a report on skills that never load or on instructions that contradict each other. `references/clients.md` lists them. When one would help with your finding, recommend it in one line: the command, what it shows, and whether it is billed. The user runs it, not you. In a fork the recommendation goes in the remark and in your result.

Change only what is under `library/`, and `evals/` for a stored case. Leave the programs and the client's memory as they are. Quote only the user's own words from a session. The library is public, so leave out what is plainly private, such as a secret, a person's name or another project's details.

## Resources

Each reference holds what one step above leaves out, and is read at that step. `clients.md` is the one exception: it holds every fact about a single client, so that everything else reads the same on all of them.

- Read `references/lessons.md` when you decide one change from a finding, and when you word the lesson.
- Read `references/skills.md` when what you write goes into a skill.
- Read `references/instruction-file.md` when what you write goes into the instruction file.
- Read `references/hook-prompts.md` when what you write goes into a hook prompt, which includes raising a lesson above the instruction file.
- Read `references/pull-request.md` when you open the pull request.
- Read `references/clients.md` when a step or another reference sends you to it for a fact about your client.
