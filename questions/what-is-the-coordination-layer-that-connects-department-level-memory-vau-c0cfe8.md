---
type: question
title: What is the coordination layer that connects department-level memory vaults up t
slug: what-is-the-coordination-layer-that-connects-department-level-memory-vau-c0cfe8
created: 2026-06-11
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-28T13:23:36.754150+00:00"
captured_by: bonaventure-wong
raised_by: jdg-cr02
sources: [2026-06-11-meeting-discussion-with-jon-ngcvvp]
related: []
---

# What is the coordination layer that connects department-level memory vaults up to a company and CEO-level view?

## Context

The memory system is being built as a hierarchy of individual, department and company-wide layers, and the focus so far has been on department vaults because that is where it could be tested. Michael says outright that he has not figured out how the department layer rolls up into Bonaventure's space. Without a coordination layer the system produces good department memory and no company memory, which is precisely the executive view Janus is selling to institutions and the thing Bonaventure needs in order to hold 10-20 country offices together. It determines the architecture of the next build phase and whether the product is a department tool or a company brain.

## Why This Matters

Without a coordination layer the system produces good department memory and no company memory, which is precisely the executive view Janus is selling to institutions and the thing Bonaventure needs in order to hold 10-20 country offices together. It determines the architecture of the next build phase and whether the product is a department tool or a company brain.

## Evidence

> jdg-cr02 DXB Office [24:44]: you know what is the coordination layer that will go.

## Expected Answer

An architecture decision or design brief specifying how department vaults federate upward - what is aggregated, what stays local, who arbitrates conflicting entries, and where the roll-up runs.

## Answer

Partial (2026-11-26): On 2026-08-31 Prime Radiant was kept as separate per-department instances that share information with each other rather than merged into one company instance, and the vault schema uses entities/departments pages as the lightweight federation layer, with a CEO-tier read-only brain explicitly deferred. Aggregation rules, conflict arbitration and where the roll-up runs are not decided.

Evidence: [[federated-departmental-prime-radiant-instances]], [[internal-prime-radiant-cloud-before-product]]

## Sources

- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]]
