---
type: question
title: "How will Janus hold quality and compliance constant across many countries, each"
slug: how-will-janus-hold-quality-and-compliance-constant-across-many-countrie
created: 2026-07-15
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-26T08:27:59.114770+00:00"
captured_by: bonaventure-wong
raised_by: fawad-mahmood
sources: [2026-07-15-iso-compliance-head-first-interview-fawad-mahmood-part-2]
related: []
---

# How will Janus hold quality and compliance constant across many countries, each with its own legal regime and loopholes, as it scales?

## Context

The candidate raised this directly against Wong's stated plan to reach 60 countries in three years with a deliberately flat back office and a standards agent that swaps between ISO, MAS and PDPL per market. Wong's answer was that complexity is exactly what AI is good for and that the more bespoke the client, the stronger the relationship - which asserts capability rather than describing a control. It determines whether the ISO agent can be a single global control layer with market-specific spokes, or whether each market needs its own conformance model with its own owner and audit trail. That choice drives the architecture the new Head of ISO & Compliance would build, the headcount assumption behind the flat back office, and Janus's exposure if one market's regime is mis-modelled.

## Why This Matters

It determines whether the ISO agent can be a single global control layer with market-specific spokes, or whether each market needs its own conformance model with its own owner and audit trail. That choice drives the architecture the new Head of ISO & Compliance would build, the headcount assumption behind the flat back office, and Janus's exposure if one market's regime is mis-modelled.

## Evidence

> Fawad Mahmood: How are you going to maintain the same quality across these different locations?

## Expected Answer

A written multi-market conformance model: which controls are global and immutable, which are market-specific, how a new regime is onboarded and validated, and who signs off per entity.

## Answer

Resolved 2026-11-26: Through one group management system owned by headquarters, with each market implementing only local-requirement deltas, so one certificate and one process set scale across entities. The ISO mandate embeds that compliance into AI agents, so conformance is continuous rather than a periodic audit snapshot.

Evidence: [[one-management-system-for-group-iso-certification]], [[iso-programme-is-agent-embedded-not-certification-driven]], [[iso-mandate-scoped-to-internal-process-and-agents-not-certification]]

## Sources

- [[2026-07-15-iso-compliance-head-first-interview-fawad-mahmood-part-2]]
