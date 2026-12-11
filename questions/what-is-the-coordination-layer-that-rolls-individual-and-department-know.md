---
type: question
title: What is the coordination layer that rolls individual and department knowledge ba
slug: what-is-the-coordination-layer-that-rolls-individual-and-department-know
created: 2026-06-11
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-30T04:13:43.297659+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-06-11-ai-native-stack-intro-jono-austin]
related: []
---

# What is the coordination layer that rolls individual and department knowledge bases up to the CEO level?

## Context

The knowledge system is being built as a hierarchy - individual on-device instances, department instances, then company-wide - and the department tier is the current focus because it is where most of the operating signal sits. Michael said explicitly that he has not yet figured out how that aggregates upward into Bonaventure's space. It determines the architecture of the whole system: whether the CEO tier is a separate vault, a federation of department vaults, or a distillation pipeline. It also determines what the commercial product looks like, since institutional clients would buy exactly this operating-to-board aggregation.

## Why This Matters

It determines the architecture of the whole system: whether the CEO tier is a separate vault, a federation of department vaults, or a distillation pipeline. It also determines what the commercial product looks like, since institutional clients would buy exactly this operating-to-board aggregation.

## Evidence

> **jdg-cr02 DXB Office** [14:07]: You know what is the coordination layer that will go.

## Expected Answer

An architecture decision describing how department instances federate or distil upward, who owns the aggregation, and what is promoted versus kept local.

## Answer

Partial (2026-11-26): On 2026-08-31 Prime Radiant was kept as separate per-department instances that share information with each other rather than merged into one company instance, and the vault schema uses entities/departments pages as the lightweight federation layer, with a CEO-tier read-only brain deferred. Ownership of the aggregation and promotion rules are not decided.

Evidence: [[federated-departmental-prime-radiant-instances]], [[internal-prime-radiant-cloud-before-product]]

## Sources

- [[2026-06-11-ai-native-stack-intro-jono-austin]]
