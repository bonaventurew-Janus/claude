---
type: lesson
title: "Long-running agents need durable workflows, not job queues"
slug: durable-workflows-for-long-running-agents-543b67
created: 2026-10-28
updated: 2026-10-28
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-10-28-always-on-agent-infrastructure-challenges]
related: [prime-radiant, ai-native-infrastructure, pm-workflow-agent, temporal]
confidence: high
---

# Long-running agents need durable workflows, not job queues

## What happened

Long-running agent work should sit on a durable workflow rather than a job queue: after an infrastructure failure a queue forces a replay of steps one to three, whereas a durable workflow resumes at step three. The speaker's team uses the open-source tool Temporal rather than rebuilding this.

## Why it matters

Replaying completed steps after a crash is not merely slow — for an agent it means re-sending emails, re-running shell commands and re-spending tokens, so the retry semantics are a correctness and cost issue, not an ops detail.

## The pattern

When a process has side effects and runs long enough to be interrupted, the retry unit must be the step, not the job; this is a solved distributed-systems problem with off-the-shelf engines.

## Going forward

Choose a durable-workflow engine before building multi-step agent orchestration, and make each sub-agent or helper its own workflow so one failure does not lose the parent's progress.

## Watch for

The infrastructure cost of running a workflow engine, and the temptation to hand-roll checkpointing on top of a plain queue.

## Source

- [[2026-10-28-always-on-agent-infrastructure-challenges]]

## Evidence

> Speaker 1 [15:47]: "you want a durable workflow, which means that it's safe for you to actually retry that"
