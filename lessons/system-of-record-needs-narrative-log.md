---
type: lesson
title: A system of record needs a companion narrative log to stay honest
slug: system-of-record-needs-narrative-log
created: 2026-04-06
updated: 2026-04-06
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: michael-bruck
sources: [2026-04-06-ai-native-ceo]
related: [linear, notion, ai-registry]
confidence: high
---

# A system of record needs a companion narrative log to stay honest

## What happened

Notion is used as a second surface alongside Linear because Linear's UI does not show what changed. The narrative log is where the team catches items the automation marked in progress when they were actually done, or mis-categorised, and corrects them at the daily standup.

## Why it matters

When an AI agent writes into a structured tracker, the tracker's own UI shows state but not change, so silent errors accumulate invisibly. Without a human-readable diff surface there is no practical way to notice that the agent marked something in progress that was actually finished, and trust in the loop erodes at exactly the point where it is being extended to other departments.

## The pattern

Pair every machine-written system of record with a chronological narrative log, and make reviewing that log a fixed agenda item in a recurring human meeting. The structured tool holds the state; the log holds the story of how the state changed and is where corrections get made.

## Going forward

Any department adopting the AI-native loop should stand up both surfaces from the start, a tracker plus a running log, and review the log at their standup rather than trusting the tracker alone.

## Watch for

The log becoming write-only once the novelty fades, and the assumption that a better tracker UI removes the need for it when the real function is a human review ritual rather than a diff view.

## Source

- [[2026-04-06-ai-native-ceo]]

## Evidence

> jdg-cr02 DXB Office: the notion, the reason that's useful is that's where we catch mistakes.
