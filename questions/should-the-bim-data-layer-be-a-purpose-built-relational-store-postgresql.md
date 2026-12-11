---
type: question
title: Should the BIM data layer be a purpose-built relational store (PostgreSQL with P
slug: should-the-bim-data-layer-be-a-purpose-built-relational-store-postgresql
created: 2026-09-15
status: open
audience: department
captured_at: "2026-09-16T10:03:48.521791+00:00"
captured_by: bonaventure-wong
raised_by: steve-gray
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant]
related: [postgresql, prime-radiant, test-prime-radiant-before-building-a-bim-database, ai-retrieval-needs-a-relational-accelerator-at-scale]
updated: 2026-11-26
---
# Should the BIM data layer be a purpose-built relational store (PostgreSQL with PostGIS and TimescaleDB), or can Prime Radiant's linked knowledge graph carry the relationships on its own?

## Context

Steve Gray reviewed the BIM source-file package and concluded that millions of interlinked records will overwhelm a pure AI approach, proposing a Postgres-based store. Bonaventure Wong countered that a standalone database is siloed and would not let each BIM improve the next, and asked that Prime Radiant be tried first. The two converged on the database possibly acting as an accelerator underneath Prime Radiant, but no answer was reached in the meeting. This choice determines the BIM platform's architecture, who builds it, whether BIM knowledge compounds across projects, and whether Janus can claim Prime Radiant as the next evolution of the database. Deciding it late means rebuilding the data layer after the first large asset is attempted.

## Why This Matters

This choice determines the BIM platform's architecture, who builds it, whether BIM knowledge compounds across projects, and whether Janus can claim Prime Radiant as the next evolution of the database. Deciding it late means rebuilding the data layer after the first large asset is attempted.

## Evidence

> [19:12] Steve Gray: understand from them how they think that a pure AI implementation of something like Prime Radiance has any chance of dealing with this much information

## Expected Answer

A technical recommendation from Michael Bruck and John Austin plus a measured trial of one POC dataset through Prime Radiant, resulting in a recorded architecture decision.

## Answer

Partial (2026-11-26): On 2026-09-15 Janus decided to test whether Prime Radiant's existing linking can carry the BIM relationship graph first, and to design a dedicated relational store only if that test fails. The test result has not been recorded. The BIM front end was given until end of November.

Evidence: [[test-prime-radiant-before-building-a-bim-database]], [[bim-build-end-of-november-gate]]

## Sources

- [[2026-09-15-bim-data-architecture-database-vs-prime-radiant]]
