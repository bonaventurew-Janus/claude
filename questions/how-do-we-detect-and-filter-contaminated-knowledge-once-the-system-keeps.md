---
type: question
title: How do we detect and filter contaminated knowledge once the system keeps learnin
slug: how-do-we-detect-and-filter-contaminated-knowledge-once-the-system-keeps
created: 2026-07-27
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-16T14:21:34.716374+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-07-27-townhall-knowledge-base-bim-engine-market-expansion]
related: []
---

# How do we detect and filter contaminated knowledge once the system keeps learning and adding on its own?

## Context

The CEO observed that the system adds to itself continuously without engineers tuning it, which he framed as its main strength and its main risk: nobody is gating what enters the knowledge base. The company's stated moat is owning both the model and the knowledge; if the knowledge degrades, the model's advantage degrades with it, and the same contamination would propagate into client-facing deployments of the same approach.

## Why This Matters

The company's stated moat is owning both the model and the knowledge; if the knowledge degrades, the model's advantage degrades with it, and the same contamination would propagate into client-facing deployments of the same approach.

## Evidence

> jdg-cr03 DXB Office: That's why I think this is the key thing is when knowledge gets contaminated, how do we filter it?

## Expected Answer

A quality-gate design — provenance rules, validation or review steps for ingested content — and a decision on who owns knowledge-base quality.

## Answer

Partial (2026-11-26): Specific contamination has been caught and purged. One ingest run found the queue 98% self-referential junk and purged 1,071 poisoned entries. Shared room accounts were identified as corrupting the people graph. Reasoning is kept in one store to avoid multi-system drift (2026-07-27). A general, ongoing detection-and-filter mechanism is not documented.

Evidence: [[janus-brain-update-aio-report]], [[room-account-recordings-corrupt-people-identity]], [[prime-radiant-canonical-store-of-reasoning]]

## Sources

- [[2026-07-27-townhall-knowledge-base-bim-engine-market-expansion]]
