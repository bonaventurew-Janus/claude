---
type: question
title: Should the task-extraction pipeline build two independent sets of derived tasks
slug: should-the-task-extraction-pipeline-build-two-independent-sets-of-derive
created: 2026-07-20
status: open
audience: department
captured_at: "2026-09-20T08:11:50.867621+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-07-20-p-to-j-transition-ceo-weekly]
related: [fireflies, slack]
---

# Should the task-extraction pipeline build two independent sets of derived tasks and match them against each other to raise confidence?

## Context

Raised while explaining that a task's confidence level is derived from corroboration across independent sources, with Fireflies ranked lowest because it has no voice print and Slack ranked higher. The same statement repeated across several meetings raises confidence further. It is an architecture choice in the task automation that determines cost, latency and how much human review is needed before a derived task can carry authority, including the boundary already drawn around payment execution.

## Why This Matters

It is an architecture choice in the task automation that determines cost, latency and how much human review is needed before a derived task can carry authority, including the boundary already drawn around payment execution.

## Evidence

> Rosa Wu: So when we're building it up, do we have two sets and match it up again? This is something to think about.

## Expected Answer

An architecture decision on the confidence model, specifying which sources are matched, the threshold at which an item becomes a task, and what authority each confidence tier carries.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

## Sources

- [[2026-07-20-p-to-j-transition-ceo-weekly]]
