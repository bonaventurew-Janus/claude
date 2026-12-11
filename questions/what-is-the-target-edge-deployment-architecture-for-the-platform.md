---
type: question
title: What is the target edge deployment architecture for the platform?
slug: what-is-the-target-edge-deployment-architecture-for-the-platform
created: 2026-07-28
status: open
audience: department
captured_at: "2026-09-14T13:45:44.513145+00:00"
captured_by: bonaventure-wong
raised_by: jono-austin
sources: [2026-07-28-cto-update-tech-in-housing-keppel-rollout]
related: [data-provenance]
---

# What is the target edge deployment architecture for the platform?

## Context

The tenancy question was resolved commercially in this meeting (multi-tenant only, no on-premise), but Jon flagged edge as a separate and still unclear architectural question. The platform ingests building and asset data and is being extended toward ports and vessels, where connectivity is constrained. Edge architecture affects data provenance and drift controls at the infrastructure layer, per-asset onboarding cost, and whether connectivity-constrained assets such as vessels and ports can be served at all.

## Why This Matters

Edge architecture affects data provenance and drift controls at the infrastructure layer, per-asset onboarding cost, and whether connectivity-constrained assets such as vessels and ports can be served at all.

## Evidence

> Jon Austin: And then the edge is like a whole nother question.

## Expected Answer

An architecture decision record covering edge data collection, buffering and provenance, produced alongside the data sovereignty paper.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

## Sources

- [[2026-07-28-cto-update-tech-in-housing-keppel-rollout]]
