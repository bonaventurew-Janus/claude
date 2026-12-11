---
type: question
title: Should the financial data layer run on separate infrastructure from the building
slug: should-the-financial-data-layer-run-on-separate-infrastructure-from-the
created: 2026-07-10
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-17T10:44:12.580462+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-10-infrastructure-market-forks-edge-data-sovereignty]
related: [data-rating]
---

# Should the financial data layer run on separate infrastructure from the building operating layer?

## Context

Bonaventure explicitly left this open to Jon, noting the financial data may end up serving trading-like use cases for REITs and portfolio managers where timing of information drives decisions, and that data is cleaned per user rather than streamed wholesale. Separating the financial layer changes cost allocation, compliance and governance scope, data-rating obligations and the blast radius of a failure; it also determines whether the financial product can be sold and audited independently of building operations.

## Why This Matters

Separating the financial layer changes cost allocation, compliance and governance scope, data-rating obligations and the blast radius of a failure; it also determines whether the financial product can be sold and audited independently of building operations.

## Evidence

> Bonaventure Wong: I'm not sure if the operating layer sits on a different infrastructure and the financial data

## Expected Answer

An architecture decision in the future-state paper, with the compliance and cost implications of shared versus separate infrastructure for the financial layer.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

Triage 2026-11-26: no vault evidence found; needs an architecture decision from the CTO on separating financial-data infrastructure from the building-data layer.

## Sources

- [[2026-07-10-infrastructure-market-forks-edge-data-sovereignty]]
