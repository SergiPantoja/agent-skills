---
name: writing-session-handoffs
description: Writes a handoff prompt that brings a fresh agent session up to speed on ongoing work. Re-reads the real project state, keeps only what the next session cannot load on its own or would get wrong (current state, next task and its branch, decisions the user still owes, requirements scattered across documents, gotchas, parked work), saves durable facts somewhere permanent, and delivers one paste-ready block. Use when the user asks for a handoff, a prompt for a new session, or to continue in a fresh context because the current one is getting long.
---

# Writing session handoffs

A new session starts cold. It knows nothing of this conversation, but it is not empty: it loads
the project's instruction files, any memory the tool keeps, and whatever those point to. A
handoff prompt carries the difference between what the next session will load on its own and
what it needs to continue well. Everything else is noise that costs the next session context
and attention.

Two failures a handoff exists to prevent:
- **Declaring victory early.** The next session sees progress, assumes the job is done, and
  stops or skips checks. The handoff says exactly what is done, what was verified and how,
  and what is not done.
- **Inheriting half-done work blind.** The next session finds uncommitted or partial changes
  with no record of their state and spends its time reconstructing them. The handoff says
  what state they are in and what the next step is.

## Rules

- Write from the real state, not from memory. Read the version control status and history
  (and the remote, if work is merged there) right before writing.
- Include a fact only if the next session cannot find it quickly or would get it wrong. Do not
  restate instruction files, documentation or code the next session will read anyway.
- Point instead of copying: name the file and section. Copy only when the facts are scattered
  across several places and the next task needs them together.
- Separate what was verified from what was assumed. Date any number that will change, and say
  it is for orientation, not a pass condition.
- Never include secrets, tokens, credentials or private data the user did not ask to carry.
- The prompt is read once. Anything that matters beyond the next session also goes somewhere
  permanent, such as the tool's memory or the project's instruction file (with the user's
  agreement if the project requires it).
- Decisions that belong to the user stay the user's. The handoff tells the next session to
  ask, not to decide.

## Workflow

Copy this checklist into your response and tick it off as you go:

```
Handoff:
- [ ] 1. Re-sync: read the real state of the repository
- [ ] 2. Inventory what the next session loads automatically
- [ ] 3. Harvest the session broadly (recall first)
- [ ] 4. Filter to what the next session cannot find or would get wrong (precision second)
- [ ] 5. Decide the next task, and its branch name and scope if it starts one
- [ ] 6. Draft from the template
- [ ] 7. Persist durable facts somewhere permanent
- [ ] 8. Reread as a cold reader and trim
- [ ] 9. Deliver: audience line, note to the user, one fenced block
```

### 1. Re-sync

Fetch and read the real state: current branch, uncommitted changes, latest commits, whether the
last piece of work was committed or merged, and whether any temporary files or processes are
still around. Record the exact commit identifier the next session starts from. The user may
have committed, amended, merged or discarded work since you last looked. Write the handoff
from what you see now.

### 2. Inventory what the next session loads

List what it will read without being told: instruction files (for example `AGENTS.md`,
`CLAUDE.md`, `README`, `CONTRIBUTING`), documents those files tell it to read, the tool's
memory, and the code itself. Skim the parts relevant to the next task so you know what they
already say. Anything written there correctly stays out of the prompt.

If a document it will read is now wrong because of something learned this session, ask the user
to let you fix the document, and fix it once they agree, rather than correcting it in the
prompt. A prompt that contradicts a file leaves the next session guessing which one wins.

### 3. Harvest (recall first)

Go through the session and write down everything that might matter, without filtering yet:
- current state: what is done, how each part was verified, what is not done
- uncommitted or partial work: files, their state, the exact next step
- decisions made and the reason for each, especially reversals of an earlier plan
- findings that contradict or refine the documents, with the evidence
- user preferences and corrections stated during the session
- requirements for the next task that live in several different documents
- open questions only the user can answer
- work deliberately parked for later, and why
- environment facts that cost time to discover: tool versions, missing tools, shell quirks,
  paths, commands that behave differently than expected
- reference numbers from real runs, with their date

### 4. Filter (precision second)

For each harvested item, ask:
- Will the next session read this anyway, correctly? Cut it.
- Would the next session make a mistake, repeat an investigation or ask the user again without
  it? Keep it.
- Is it history rather than state? Keep the conclusion, drop the story.
- Is it already saved permanently? Keep one line pointing there, or cut it.

A good handoff for a normal project is usually 50 to 120 lines. If it is much longer, you are
probably copying documents. If it is much shorter, check step 3 again.

### 5. Decide the next task

Name the next task and where it stops. If it starts a new branch, choose the branch name and
scope now, following the project's conventions, and state both in the prompt and to the user so
the branch is named correctly from its first command. If several small upcoming steps belong
together, say which ones share the branch and which come later.

If the next session must get a decision from the user before starting, put it in its own
section at the top so it is asked first.

### 6. Draft from the template

Leave out any section that would be empty.

```
You're continuing <project>. Read <instruction files and the one document to start from>.
This note only covers what those files and the code won't tell you.

## State
- <branch> at <commit>. <What is done>. <How it was verified: tests, real runs>.
- <Uncommitted or partial work, its state, the exact next step. Or: "the tree is clean".>

## Next
- <Task and where it stops.> <Branch name and which steps it covers.>

## Ask the user first
- <Decision owed, with the options and a recommendation if you have one.>

## Where things are
- <Pointers to the files and sections that describe what exists, one line each.>
- <Non-obvious facts about the code the next task depends on.>

## Requirements for the next task, collected
- <Requirements that are spread across several documents, gathered in one place.>

## Findings and decisions not yet in the documents
- <Finding, the evidence, and what it changed.>

## Reference numbers (<date>, for orientation, not pass conditions)
- <Numbers from real runs that help spot a wrong result.>

## Environment
- <Tooling, versions, shell quirks, files that are local-only or not in version control.>

## Later, don't lose
- <Parked item, the stage it belongs to, and why it matters.>
```

### 7. Persist durable facts

The prompt disappears once pasted. Before delivering, save anything that will matter beyond
the next session: user preferences, conventions agreed this session, environment facts,
the plan for upcoming branches. Put them where the next sessions load them automatically: the
tool's memory, or the project's instruction file if the project allows it. Mention in the
delivery what you saved and where.

### 8. Reread as a cold reader

Read the draft as an agent that has only the instruction files, the memory and this prompt:
- Could it start the next task without asking something already answered this session?
- Could it make a wrong assumption this prompt could have prevented?
- Does any line repeat what it will read anyway? Cut it.
- Does any line contradict a file it will read? Ask the user to let you fix the file, or fix
  the line.
- Is every "done" backed by how it was verified?
- Are numbers dated, and are verified facts distinguishable from guesses?

Optional, for a long or high-stakes handoff: give the draft to a fresh subagent together with
the instruction files and ask it for its first three actions, the questions it would ask the
user, and anything ambiguous. Every question it asks that the session already answered is a
missing line. Skip this for routine handoffs.

### 9. Deliver

In this order:
1. One line naming the audience: the new session.
2. A short note to the user: what the next session will do first, the branch name and scope,
   and any decision the user needs to make.
3. The prompt in one fenced block, ready to paste. Use a four-backtick fence if the prompt
   contains three-backtick blocks.
4. One line on what was saved permanently in step 7.

Do not repeat the prompt's contents in the note.

## Good and bad lines

| Bad | Good |
|---|---|
| "We worked on the parser for a while and fixed some things." | "main at a1b2c3d. Parser done; 42 tests pass; checked against the 3 real sample files." |
| "See the design doc." | "Error codes for the next task are split between docs/api.md section 4 and docs/cli.md 'Exit codes'. Collected: 0 ok, 1 unexpected, 2 bad usage." |
| "Performance is fine." | "Full run on the 25 MB sample took 0.13 s on 2026-09-23. Orientation only." |
| "Be careful with timeouts." | "On runtime version 22 a timeout during the body read throws AbortError, on 24 TimeoutError. The code maps both." |
| A copy of the style guide | Nothing. The next session reads the style guide itself. |

## Pitfalls

- Writing from memory. The user often commits or merges between messages.
- Copying the instruction files into the prompt. It doubles the tokens and the copies drift.
- Narrating the conversation instead of stating where things stand.
- Presenting assumptions as facts, or undated numbers as targets.
- Leaving the only copy of an important preference in a prompt that is used once.
- Deciding on the user's behalf something they should decide. Put it under "Ask the user first".
- A branch name chosen by the next session without the project's naming conventions in view.

## Background

- Anthropic, ["Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents): compaction keeps architectural
  decisions, unresolved bugs and implementation details and drops redundant tool output.
  Maximize recall first, then precision. Prefer lightweight identifiers such as file paths
  over loading content.
- Anthropic, ["Effective harnesses for long-running agents"](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents): each session reads the progress
  notes and version control history before working, and the observed failures without them
  were declaring the job done early and leaving half-implemented, undocumented work.
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices#let-claude-interview-you): a self-contained spec names the files and interfaces involved,
  states what is out of scope, and ends with a verification step.
