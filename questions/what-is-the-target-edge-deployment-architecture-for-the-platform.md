---
type: question
title: What is the target edge deployment architecture for the platform?
slug: what-is-the-target-edge-deployment-architecture-for-the-platform
created: 2026-07-28
updated: 2026-11-26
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

Partial (2026-11-26): Constraints are set: per-market forks with no cross-border operating data, no on-premise platform deployment, the client deploys and pays for the in-building edge server from production (Janus may cycle its own units during POCs), and Prime Radiant runs as an MVP on the on-site edge computer before cloud. An edge architecture decision record covering collection, buffering and provenance is not recorded.

Evidence: [[per-market-forked-deployment-no-cross-border-operating-data]], [[customer-owns-production-edge-cost-and-responsibility]], [[prime-radiant-edge-mvp-before-cloud]], [[no-on-premise-deployment-red-line]]

## Sources

- [[2026-07-28-cto-update-tech-in-housing-keppel-rollout]]
