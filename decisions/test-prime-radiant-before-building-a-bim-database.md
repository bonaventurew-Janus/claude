---
type: decision
title: Test Prime Radiant as the BIM linkage layer before building a database
slug: test-prime-radiant-before-building-a-bim-database
created: 2026-09-15
updated: 2026-09-15
departments: [office-of-ceo]
status: resolved
owner: steve-gray
decided_by: bonaventure-wong
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant]
related: [prime-radiant]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# Test Prime Radiant as the BIM linkage layer before building a database

## Decision

Janus will first test whether Prime Radiant's existing linking can carry the BIM relationship graph, and will only design a dedicated relational store if that test fails.

## Why

Steve Gray's analysis of the source files argued for a purpose-built Postgres/PostGIS/TimescaleDB store, but Bonaventure Wong's objection was that a standalone database is siloed and does not let each new BIM improve the next, whereas Prime Radiant already holds links to the files in a form the AI can pull selectively. Steve conceded he has no attachment to his own proposal and reframed any database as an accelerator underneath Prime Radiant rather than a replacement for it. Testing first is cheap and yields a data point on where the bottleneck actually is; committing to a database first would foreclose a product claim that Prime Radiant is the next evolution of the database.

## Evidence

> [19:04] second speaker (mislabelled "Steve Gray"): So, yeah, okay, yeah, let's, let's solve that problem for first because.

## When

2026-09-15 · meeting [[2026-09-15-bim-data-architecture-database-vs-prime-radiant]] · decided by [[bonaventure-wong]] · owned by [[steve-gray]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant|2026-09-15-bim-data-architecture-database-vs-prime-radiant]] — `sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant.md`
