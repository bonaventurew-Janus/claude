---
type: process
title: Meeting Task Intelligence for Monday
slug: meeting-task-intelligence-for-monday
status: active
audience: department
created: 2026-07-21
updated: 2026-07-21
sources: []
related: [index]
captured_by: claude
---

# Meeting Task Intelligence for Monday

Meeting action items are candidate records for Monday.com, not generic notes.
Janus Brain should create or update a task only when the transcript gives a
specific action, a real owner, a useful outcome, and enough evidence to explain
why the work exists.

This process belongs to the department Prime Radiant operating model and should
stay linked from the vault [[index]].

## Rules

- Assign work by meaning, not by speaker. If Michael says "I need to check with
  IT", Michael owns it. If Jehad tells Michael to check access, Michael owns it
  and Jehad is the assigner.
- Never assign a task to the vault owner by default.
- External owners or owners without Monday accounts stay unassigned in Monday
  but are named in the task description.
- Vague items such as "follow up", "check this", "discuss", and "update task"
  stay out of Monday unless the transcript resolves the object, owner, and
  Definition of Done.
- Prefer enriching an existing Monday task or adding a sub-item over creating a
  duplicate parent task.
- Every created or touched Monday item needs transcript-derived context:
  source meeting, why, Definition of Done, dependencies or related work, and a
  short evidence quote.

## Action Item Shape

Each high-confidence action should preserve:

- owner and assigner
- owner reasoning
- task title using Verb + object + context
- why the task matters
- Definition of Done
- dependencies and related work
- parent task hint when it belongs under a larger effort
- duplicate-search terms for Monday matching
- evidence quote from the transcript

## Self-Healing Expectation

When later meetings, inbox items, briefs, decisions, or source material mention
the same work, Janus Brain should attach the new evidence to the existing task
or parent project instead of creating another page or task. If ownership,
timeline, status, or scope changes, the update must cite the transcript/source
that authorized the change.
