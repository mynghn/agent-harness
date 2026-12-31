---
name: learn
description: Turns a failure mode that the user keeps seeing in LLM agents, or the user's own idea for a new skill or a new standing instruction, into one proposed change to their written augmentations. Written augmentations are the texts the user has written for agents to read on top of their built-in behaviour, namely the global instruction file (AGENTS.md) and the skills with their reference files. Use when the user repeats a correction, says that one holds from now on, complains that agents keep making the same kind of mistake ("why do you keep doing this?"), corrects what one of those texts or a memory note already covers, or wants a new skill or other augmentation of their own written.
---

LLM agents keep falling into certain failure modes, and the user sees the
same one again and again. This work turns one failure mode, or one idea of
the user's, into one proposed change to their written augmentations, which
they read and merge. The change may be one sentence or a whole new skill. A
good result is text the user would have written themselves: true beyond
today's task, no longer than it needs to be, and filed where an agent has it
in context when the situation returns.

## Terms

- **Written augmentations**: everything the user has written for agents to
  read on top of their built-in behaviour. They are the instruction file,
  the hook prompts, the lessons, and the rest of each skill with its
  resources. The library, defined below, holds all of them.
- **Lesson**: one or two sentences of corrected instruction, with the reason.
  It says what to do in a situation, and why. A lesson is not a skill. A
  skill is a whole text for one kind of work, which the user designs, and
  its name and description decide when an agent loads it. A lesson is one
  instruction that a failure mode showed to be missing. It has no name of
  its own, so it sits inside a skill or the instruction file, and an agent
  reads it whenever it reads that text.
  Lessons are kept beside skills for two reasons. Most failure modes need
  one sentence, and a new skill for each would fill the catalog with skills
  too alike for an agent to choose between. And a lesson is small enough to
  be drafted from the conversation alone and judged by the user at a
  glance, while a skill needs the user's design.
- **Free-form augmentation**: principles, procedure and taste. It is the rest of a
  skill's instructions and its resources, and it is written only with the
  user.
- **Library**: the library of all the user's written augmentations. It is
  the folder `library` of the user's repository, and holds the instruction
  file, `AGENTS.md`, the skills and the hook prompts.
- **Failure mode**: a kind of mistake that agents make again and again. The
  user shows you one in three ways: they repeat a correction, they say that
  a correction holds from now on, or they complain that agents keep doing
  it. A complaint is the earliest of the three, and may not yet say what
  the user wants instead.
- **Client**: the program an agent runs in: Claude Code, Codex or
  Antigravity.
- **Instruction file**: `library/AGENTS.md`, the one text that every client
  loads in every session.
- **Hook prompt**: a short text of the user's that is shown to the agent
  again during a session. A hook is a moment at which a client runs a
  program for the user, such as the start of each turn. The program here
  shows the hook prompt, which names the blocks of the instruction file to
  keep to.
- **Finding**: your answer to one question, why did the agent fall into
  this failure mode, given the written augmentation it had? There are four:
  none covers the mistake; some exists but was not in context; it was in
  context and not followed; it was followed where it does not apply.
- **Exposure level**: how often an agent sees a lesson, by where it sits.
  There are five levels, from the one an agent sees least often to the one
  it sees most often: a resource of a skill, a
  skill's lessons section, the instruction file, the instruction file with
  its block named in a hook prompt, and the same with the block copied in
  full.
- **Fork**: a copy of the conversation in an agent of its own.
- **Client's memory**: notes that a client writes for itself. A note there
  is evidence and not yet a lesson.

## How to do the work

The live checkout of the user's repository is wherever they cloned it. This
skill is installed as a link into it, so this command prints the checkout's
path: `git -C ~/.agents/skills/learn rev-parse --show-toplevel`. You propose
a change to the library, and the user merges it.

Where you run decides how you work. Called by name, work in the user's
session and discuss. Otherwise this work belongs in a fork of the
conversation, so that it stays out of the user's task: in the main session,
start a fork for it and go back to the task. If you are that fork, do this
work only. Leave the user's task to the main session, the fix included,
change nothing outside your worktree, and start no other fork. If you have
no way to fork, tell the user in one line that this skill is due, and stop.

1. Collect the evidence. In a fork it is the conversation above: quote the
   user's original instruction and each correction or complaint in their
   words. Called by
   name, read what the user named: an instruction, a repository's memory, all
   memory, or sessions. Use only what you can point to, a message of the
   user's or a result, and guess nothing about the user.
2. Search before you conclude: the instruction file, every `SKILL.md`, and
   the conversation, for which skills loaded and which resources were read. Read
   the client's memory for this repository for two things: whether the user
   saw this failure mode in an earlier session, and how they worded it. A note
   there is evidence and not yet a lesson. Look at the open pull requests
   too, so that you do not propose a lesson twice.
3. First rule out three kinds of correction or complaint that make no
   lesson. One holds for this task only. One is about operating the client you run in, its own
   tools, flags, hooks or files, and not about the user's work. One says that
   a tool is broken or a problem unsolved, which can change tomorrow. For
   these, say which in one line and stop.
   Then reach one of the four findings.
4. Decide one change with `references/filing-and-repairs.md`.
5. Word the lesson: what to do in a situation, and why, in one or two
   sentences. Word it for any agent that does this work. Do not address it to
   an agent in one client or on one model, and rely on no equipment that only
   one client has. A client or a model may be what the work is about. Word an
   exact condition exactly. Keep a judgment as a principle with its reason,
   because the user draws that line case by case, and a rule would be applied
   where it does not fit. Leave the incident out: no dates, ticket numbers or
   quoted messages, so that the lesson stands without them.
6. Make the change in a new worktree of the repository under
   `~/.cache/agent-harness`, made from `origin/main`, on a branch named for your
   client as `references/pull-request.md` says. Read each file there again before you change it,
   because a copy quoted in the conversation can be stale. Leave the live
   checkout alone, because only a merged commit goes live. Run
   the live checkout's `bin/check` on the worktree.
7. Open a pull request with `references/pull-request.md`. End it with the
   session line: the client you run in and its id for this session, read
   as `references/clients.md` says. Write the id only, never a path.
   Return the lesson and the link in at most three lines. If the push or
   the pull request is refused, return the lesson, the worktree's path and
   what was refused, and stop.

In a fork you work unattended, so keep to one lesson: one line added, reworded
or moved. A small change is quick for the user to judge. If the matter needs
more than a lesson, such as free-form augmentation or an enforced rule, say so in
the pull request's remark and in your result, and stop there. If a
complaint is all you have, and nothing in the conversation or the client's
memory shows what the user wants instead, write no lesson and open no pull
request: return the complaint in the user's words, and say that the wanted
behaviour is theirs to settle. If the user
then takes the matter up with you, you are in a live session from that
point.

Called by name you are in a live session. Discuss before you draft: ask what
the user means, propose wording, and let them settle it. When the user brings
an idea of their own with no failure mode behind it, there is no finding to
reach: search as step 2 says for written augmentation that already covers
it, then
discuss and write as for free-form augmentation. Free-form augmentation is
written only this way, because its content is with the user and not in the
conversation. Before you draft free-form augmentation or a new skill, read
`references/clients.md`. If your catalog has the client's own authoring
skill, load it and work with it from the start. Keep from it only what the
Agent Skills standard or another vendor also says, and run nothing billed,
such as an eval, without the user's yes. Such a pull request is free in
form, apart from the checks line and the session line.

The client may have a tool of its own that shows the user more than you
can see, such as a report on skills that never load or on instructions
that contradict each other. `references/clients.md` lists them. When
one would help with your finding, recommend it in one line: the command,
what it shows, and whether it is billed. The user runs it, not you. In a
fork the recommendation goes in the remark and in your result.

Change only what is under `library/`, and `evals/` for a stored case. Leave
the programs and the client's memory as they are. Quote only
the user's own words from a session. The library is public, so leave out
what is plainly private, such as a secret, a person's name or another
project's details.

## Resources

- Read `references/filing-and-repairs.md` when you decide the change.
- Read `references/pull-request.md` when you open the pull request.
- Read `references/instruction-file.md` before you change the instruction
  file.
- Read `references/hook-prompts.md` before you change a hook prompt, and
  before you move a lesson up from the instruction file.
- Read `references/skill-file.md` before you add the first lesson to a
  skill, and before you write a new skill.
- Read `references/clients.md` once you have a finding. It lists the
  client's own tools that you may recommend, and says where the session id
  is. Read it too before you write free-form augmentation or a new skill, and
  when you review the library.
