---
type: decision
title: "Build the static BIM before modelling time and operations"
slug: build-static-bim-before-modelling-time-and-operations
created: 2026-09-15
updated: 2026-09-27
departments: [office-of-ceo]
status: resolved
owner: steve-gray
decided_by: bonaventure-wong
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant]
related: [bonaventure-wong, steve-gray]
audience: department
sensitivity: dept
captured_by: bonaventure-wong
confidence: medium
recovered_by: fire-2026-09-20 (applier value-gate suppressed this page while emitting the wikilink)
---
# Build the static BIM before modelling time and operations

## Decision

Phase one is a static BIM - a 3D, itemised inventory of hardware, wiring, labelling, provenance and data flows - with time-varying state and operational behaviour deferred to phase two.

## Why

Steve Gray's proposed stack included TimescaleDB to model change over time from the outset. Bonaventure Wong closed that option for now: what is being built today is the pre-operational BIM, essentially a validated 3D blueprint with everything itemised and located, and the operations layer is a distinct later phase. This reaffirms the accuracy-before-dashboards direction set on 2026-09-08 and keeps the first deliverable small enough to produce a real data point on scale.

## Evidence

> [13:23] second speaker (mislabelled "Steve Gray"): No, no, I think that is the second phase. The first phase is static first.

## When

2026-09-15 · meeting [[2026-09-15-bim-data-architecture-database-vs-prime-radiant]] · decided by [[bonaventure-wong]] · owned by [[steve-gray]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant|2026-09-15-bim-data-architecture-database-vs-prime-radiant]] — `sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant.md`
