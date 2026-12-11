---
type: question
title: "Should Janus build a dedicated provider database as its system of record, or sel"
slug: should-janus-build-a-dedicated-provider-database-as-its-system-of-record
created: 2026-09-08
status: open
updated: 2026-11-26
audience: department
captured_at: "2026-09-08T13:19:54.981088+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-09-08-cto-sync-keppel-poc-commercial-strategy]
related: []
---

# Should Janus build a dedicated provider database as its system of record, or sell the AI knowledge layer itself as the source of truth?

## Context

Michael Bruck is pressing for a provider database as a single source of truth. Bonaventure argues the opposite - that regulators inspect outputs rather than internal stores, that what Janus is genuinely good at is operating databases and surfacing linked knowledge, and that old-style databases are obsolete because the AI layer knows where to pull from. Jono's position is narrower: focus on hard features and get them deployed. Michael was still thinking about it when the meeting ended. It determines the core data architecture of the platform, what Janus claims to sell (a database product versus a knowledge product), how compliance is argued to regulated buyers, and how much engineering goes into a system of record versus the knowledge layer.

## Why This Matters

It determines the core data architecture of the platform, what Janus claims to sell (a database product versus a knowledge product), how compliance is argued to regulated buyers, and how much engineering goes into a system of record versus the knowledge layer.

## Evidence

> Bonaventure Wong: He's like, we need a database for providers.

## Expected Answer

An architecture decision agreed between Bonaventure Wong and Michael Bruck, informed by Jono's deterministic last-mile pattern, stating what is stored canonically versus derived and how outputs are made defensible.

## Answer

Partial (2026-11-26): On 2026-09-15 Janus chose to first test whether Prime Radiant's linking can carry the BIM relationship graph and only design a dedicated relational store if that fails; client data separately has the CRM as single source of truth. The canonical-versus-derived architecture is not yet settled.

Evidence: [[test-prime-radiant-before-building-a-bim-database]], [[crm-as-single-source-of-truth-for-client-data]]

## Sources

- [[2026-09-08-cto-sync-keppel-poc-commercial-strategy]]
