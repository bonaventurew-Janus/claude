---
type: lesson
title: Silent sync failures make a system look worthless before anyone checks whether it is broken
slug: silent-sync-failure-erodes-tool-adoption
created: 2026-08-24
updated: 2026-08-24
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: andrew-soane
sources: [2026-08-24-crm-rollout-marketing-priority-reset]
related: [crm, twenty, prime-radiant, fireflies]
confidence: high
---

# Silent sync failures make a system look worthless before anyone checks whether it is broken

## What happened

The CRM's meeting ingest had silently stopped on 11 August and nothing surfaced the failure; it was only discovered and fixed during Andrew's manual weekend audit, roughly two weeks later.

## Why it matters

Two independent capture failures - a meeting ingest dead since 11 August, and the CEO's own Gmail and calendar never producing his UK meetings - converged into the CEO concluding the CRM delivers no productivity and freezing licence expansion. The tool was not rejected on its merits; it was rejected because background jobs failed quietly and nobody was told.

## The pattern

Automation whose entire value proposition is invisible background capture also fails invisibly. Users cannot distinguish 'the pipeline is broken' from 'this product is useless', so they conclude the latter, and adoption dies while the owner is still asking for more seats.

## Going forward

Instrument every ingest path with a freshness signal - last successful sync per source, per user - that is visible to the sponsor, and prove capture works for the highest-value user before requesting further licences or rollout. Treat a stalled ingest as an incident rather than something a manual audit finds later.

## Watch for

The same failure mode applies to any Prime Radiant or Fireflies ingest: dashboards can read green while nothing is flowing. Watch for adoption requests - more seats, more users - being raised while capture for existing users is still unverified.

## Source

- [[2026-08-24-crm-rollout-marketing-priority-reset]]

## Evidence

> Andrew Soane: The meeting ingest stopped on the 11th.
