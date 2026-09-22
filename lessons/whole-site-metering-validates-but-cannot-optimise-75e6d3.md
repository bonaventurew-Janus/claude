---
type: lesson
title: Whole-site metering validates savings but cannot drive optimisation
slug: whole-site-metering-validates-but-cannot-optimise-75e6d3
created: 2026-09-16
updated: 2026-09-16
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: joe-ibbotson
sources: [2026-09-16-hummingbird-big-box-energy-savings-benchmark]
related: [ipmvp, ai-programmes-gated-by-data-readiness, reconcile-proof-points-against-live-asset-data]
confidence: high
---

# Whole-site metering validates savings but cannot drive optimisation

## What happened

Hummingbird's hardware conditions electrons at the main incomer and is metered only there: whole-site consumption before and after, normalised for temperature and occupancy, using annualised half-hourly kWh data supplied by the energy provider under IPMVP Option C. No ongoing equipment-level telemetry is collected, so there is validation-grade data but no control-grade granularity.

## Why it matters

Janus's pitch is continuous AI optimisation, but a partner whose entire measurement stack is a single main-incomer meter plus provider half-hourly data can only ever support before/after verification. Committing an optimisation layer to that feed would either under-deliver or silently require new sub-metering and sensors nobody has costed.

## The pattern

Measurement granularity, not model quality, sets the ceiling on what an optimisation layer can do. IPMVP Option C whole-facility M&V proves a saving after the fact; per-asset control needs per-asset data. Establish which of the two a partner's telemetry actually supports before scoping.

## Going forward

Add a data-granularity question to partner and POC discovery: what is metered, at what interval, at how many points, and who owns the feed. Price any sub-metering or sensor addition as explicit pilot scope rather than assuming it away.

## Watch for

A partner conflating '95% accurate savings numbers' with 'data you can optimise on'; sites with multiple incomers (one Wingstop site has eight) where metering cost scales with supply points; and accuracy claims that only hold where opening hours are consistent.

## Source

- [[2026-09-16-hummingbird-big-box-energy-savings-benchmark]]

## Evidence

> Joe ibbotson: In terms of our equipment, we only metre at the main income. So we do a whole site consumption before and after.
