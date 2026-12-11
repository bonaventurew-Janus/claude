---
type: question
title: How much research is enough - what tells the system it has gathered sufficient c
slug: how-much-research-is-enough-what-tells-the-system-it-has-gathered-suffic
created: 2026-06-10
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-05T01:46:09.069940+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-10-from-tacit-expertise-to-scalable-knowledge]
related: []
---

# How much research is enough - what tells the system it has gathered sufficient context to stop and answer?

## Context

Raised while the other speaker was explaining the context-engineering design: managing which tokens the model receives, retrieval plus search, and continuous learning. The partial answer offered was recency weighting - put the most recent first and filter old material down - but no sufficiency threshold or stopping rule was defined, and the exchange moved on. Without a stopping rule, both research depth and knowledge-capture scope are open-ended, which makes every AI deliverable unschedulable and the token cost unbounded. The threshold is also what decides whether a client-facing answer is defensible or merely plausible.

## Why This Matters

Without a stopping rule, both research depth and knowledge-capture scope are open-ended, which makes every AI deliverable unschedulable and the token cost unbounded. The threshold is also what decides whether a client-facing answer is defensible or merely plausible.

## Evidence

> Speaker 2: When it's enough, when do we have enough information?

## Expected Answer

A per-artifact-type sufficiency gauge or stopping rule - a documented policy stating what counts as enough context for each class of output, plus how recency weighting interacts with it.

## Answer

Partial (2026-11-26): A lesson identifies the need for an explicit stopping threshold in knowledge preparation, since the model can infer the rest once enough is present (2026-08-11). Still missing: a per-artifact-type sufficiency rule and its interaction with recency weighting.

Evidence: [[stop-knowledge-capture-at-good-enough]]

## Sources

- [[2026-06-10-from-tacit-expertise-to-scalable-knowledge]]
