---
type: question
title: What is the coordination layer that connects department-level memory vaults up t
slug: what-is-the-coordination-layer-that-connects-department-level-memory-vau
created: 2026-06-11
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-27T13:17:29.216282+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon]
related: [linear]
---

# What is the coordination layer that connects department-level memory vaults up to a company-wide and CEO-level view?

## Context

Michael has designed the memory system as three tiers — individual, department, company-wide — and effort so far has concentrated on the department tier, which is where the daily standup transcripts, Linear updates and vault ingestion loop already run. The tier above it, aggregating department vaults into Bonaventure's view, is explicitly unbuilt. Without a coordination layer the system produces good department memory and no company memory, which is precisely the executive-level value Bonaventure is counting on and the shape of the product Janus intends to sell. It also determines whether department vaults stay independent repositories or federate, which is an architecture and access-control decision.

## Why This Matters

Without a coordination layer the system produces good department memory and no company memory, which is precisely the executive-level value Bonaventure is counting on and the shape of the product Janus intends to sell. It also determines whether department vaults stay independent repositories or federate, which is an architecture and access-control decision.

## Evidence

> jdg-cr02 DXB Office [14:18]: You know what is the coordination layer that that will go.

## Expected Answer

An architecture decision record covering how department vaults federate upward, what gets promoted versus summarised, who can read across departments, and where the aggregation runs.

## Answer

Partial (2026-11-26): On 2026-08-31 Prime Radiant was kept as separate per-department instances that share information with each other rather than merged into one company instance, and the vault schema uses entities/departments pages as the lightweight federation layer, with a CEO-tier read-only brain deferred. What is promoted versus summarised, cross-department read rights and where aggregation runs are not decided.

Evidence: [[federated-departmental-prime-radiant-instances]], [[internal-prime-radiant-cloud-before-product]]

## Sources

- [[2026-06-11-meeting-discussion-with-jon]]
