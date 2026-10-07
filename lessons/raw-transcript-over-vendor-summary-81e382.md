---
type: lesson
title: "Meeting intelligence must be built from raw transcripts, not vendor summaries"
slug: raw-transcript-over-vendor-summary-81e382
created: 2026-07-27
updated: 2026-07-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-07-27-ceo-day-prime-radiant-keppel-hr-website]
related: [prime-radiant, fireflies, monday-com]
confidence: high
people_review: pending
---

# Meeting intelligence must be built from raw transcripts, not vendor summaries

## What happened

The automation that populates Monday.com is building tasks from the Fireflies-generated meeting summary rather than reprocessing the raw transcript, which is why the breakdown is materially worse than when the same work was prompted by hand.

## Why it matters

Every downstream artefact - tasks, decisions, briefs, Monday updates - inherits the resolution of its input. A vendor summary discards speaker attribution, nuance and the reasoning that makes a decision defensible later, so an automation built on it produces confidently wrong task lists that nobody trusts and that quietly corrupt the knowledge graph.

## The pattern

When a pipeline consumes a lossy derived artefact instead of the source, the loss compounds at every subsequent stage and is invisible to the operator because the output still looks well-formed.

## Going forward

Point the standup and Monday skills at the raw transcript held in the Prime Radiant meeting note, and treat vendor-generated summaries and action items as unusable for anything that persists.

## Watch for

Raw transcripts are long and expensive in context, so there is constant pressure to fall back to the summary; also watch for diarisation quality, since a raw transcript with generic speaker labels loses the attribution advantage it was chosen for.

## Source

- [[2026-07-27-ceo-day-prime-radiant-keppel-hr-website]]

## Evidence

> Speaker 1 [22:26]: It's creating the tasks from the summary.
