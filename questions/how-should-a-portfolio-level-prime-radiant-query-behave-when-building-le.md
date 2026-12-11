---
type: question
title: How should a portfolio-level Prime Radiant query behave when building-level instances in different countries do not return within the same window?
slug: how-should-a-portfolio-level-prime-radiant-query-behave-when-building-le
created: 2026-10-28
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-04T13:22:48.194046+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-28-p-to-j-transition-ceo-weekly-meeting]
related: [prime-radiant]
---

# How should a portfolio-level Prime Radiant query behave when building-level instances in different countries do not return within the same window?

## Context

A portfolio manager querying many building Prime Radiants at once will get responses arriving at different times because of cross-region latency, and the externally hosted model cannot know collection has finished. The CEO proposes the company's own orchestration layer enforce completeness; this is what Michael is being asked to test. Combined knowledge is powerful while individual instances are weak, so answering on a partial set silently degrades the product's core claim. At thousand-building scale the failure would be invisible to the user.

## Why This Matters

Combined knowledge is powerful while individual instances are weak, so answering on a partial set silently degrades the product's core claim. At thousand-building scale the failure would be invisible to the user.

## Evidence

> Speaker 2 [28:27]: We can say there are 10 queries if only nine still wait for whatever it is

## Expected Answer

A tested policy - wait-for-all, quorum, or a progressive answer with a completeness indicator - backed by latency measurements across the target regions.

## Answer

Not answered yet. When a later meeting or decision settles it, janus-brain writes the answer here with its source. You can also answer it yourself and set `status: answered`.

Triage 2026-11-26: no vault evidence found; needs a tested wait-for-all / quorum / progressive-answer policy with latency measurements across regions.

## Sources

- [[2026-10-28-p-to-j-transition-ceo-weekly-meeting]]
