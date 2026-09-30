---
type: lesson
title: "Raw transcripts, not vendor summaries, are the canonical record of a meeting"
slug: raw-transcripts-over-vendor-meeting-summaries-74eb11
created: 2026-06-03
updated: 2026-06-03
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-06-03-training-certification-design-market-update]
related: [fireflies, claude, janus-brain-knowledge-architecture]
confidence: high
---

# Raw transcripts, not vendor summaries, are the canonical record of a meeting

## What happened

The team treats Fireflies' own meeting summaries as unusable and works exclusively from raw transcripts, pasting them into Claude to extract agreed actions, personal ownership and timelines, then re-running them per project.

## Why it matters

Meeting intelligence is only as good as its source. A vendor summary compresses away exactly the material that ownership and accountability depend on - who committed, to what, by when - and it anonymises speakers. Every downstream artefact built on a summary inherits that loss, while the raw transcript preserves attribution and nuance and can be re-queried for a different purpose without re-recording anything.

## The pattern

When a SaaS vendor ships both raw data and a derived summary, treat the raw data as the system of record and generate your own derivation. The vendor optimises its summary for a generic reader; you need it optimised for your own operating model, and you need to be able to re-derive it when the question changes.

## Going forward

Make the raw transcript the canonical input for all meeting intelligence and never route decisions, actions or ownership through a vendor-generated summary. Where the extraction is being done by hand, automate it rather than reverting to the summary.

## Watch for

Manual transcript-to-model workflows are invisible and unauditable - the same meeting can be extracted differently by two people. Raw transcripts also carry unresolved speaker labels, which silently breaks the ownership benefit the raw source was chosen for in the first place.

## Source

- [[2026-06-03-training-certification-design-market-update]]

## Evidence

> Speaker 2: I'm taking the transcript, not summary transcript, into Claude.
