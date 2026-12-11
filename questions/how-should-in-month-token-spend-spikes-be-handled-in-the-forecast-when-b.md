---
type: question
title: How should in-month token spend spikes be handled in the forecast when budgeting
slug: how-should-in-month-token-spend-spikes-be-handled-in-the-forecast-when-b
created: 2026-07-30
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-25T08:21:15.279478+00:00"
captured_by: bonaventure-wong
raised_by:
sources: [2026-07-30-ai-office-budget-token-cost-forecast]
related: [openai]
people_review: pending
---

# How should in-month token spend spikes be handled in the forecast when budgeting on an average conceals them?

## Context

The token budget is being re-baselined downwards from USD 1,000/month to match actuals, but usage is known to be spiky - the OpenAI website build produced a large one-month burst before falling back. The CEO answered with a quarterly re-baseline, which addresses drift but not within-quarter spikes. A budget set to the average will be breached every time a real build happens, which either triggers false alarms or trains everyone to ignore the variance; cash management and the funding case both depend on knowing whether a spike is an anomaly or a new run rate.

## Why This Matters

A budget set to the average will be breached every time a real build happens, which either triggers false alarms or trains everyone to ignore the variance; cash management and the funding case both depend on knowing whether a spike is an anomaly or a new run rate.

## Evidence

> Speaker 1 [35:28]: How do we deal with spikes?

## Expected Answer

A finance policy: either a contingency/spike allowance inside the token line, a project-based supplementary budget for build bursts, or a defined variance threshold that triggers explanation rather than re-forecast.

## Answer

Partial (2026-11-26): Token spend is now a separate per-vendor consumption line (2026-07-30), and the lesson from the same review sets a 10-20% acceptable variance band and calls for re-baselining on actuals. Still missing: an explicit spike-handling policy (contingency, supplementary budget or variance trigger).

Evidence: [[ai-vendor-budget-split-subscription-and-tokens]], [[ai-token-budgets-rebaselined-on-actuals]], [[quarterly-budget-rebaseline]]

## Sources

- [[2026-07-30-ai-office-budget-token-cost-forecast]]
