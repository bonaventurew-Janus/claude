---
type: question
title: "What data-sovereignty requirements must a Janus deployment meet for Keppel, give"
slug: what-data-sovereignty-requirements-must-a-janus-deployment-meet-for-kepp
created: 2026-06-25
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-20T08:15:18.052168+00:00"
captured_by: bonaventure-wong
raised_by: bryan-ong
sources: [2026-06-25-keppel-partnership-introduction-outcome-model]
related: [data-sovereignty, keppel]
---

# What data-sovereignty requirements must a Janus deployment meet for Keppel, given the Dubai parent, per-market models and Keppel's own stack?

## Context

Janus described a sovereign-by-design architecture with the Singapore model running on AWS Singapore and separate models, teams and infrastructure per market. Keppel accepted the contracting answer but explicitly parked the technical data-sovereignty question as out of scope for this call. Unresolved data residency and cross-border flow terms can block deployment for a client whose assets span Singapore, China and other jurisdictions, and it interacts directly with the China-routing question.

## Why This Matters

Unresolved data residency and cross-border flow terms can block deployment for a client whose assets span Singapore, China and other jurisdictions, and it interacts directly with the China-routing question.

## Evidence

> Bryan Ong: There are still some data sovereignty things that we need to sort out.

## Expected Answer

A technical and contractual data-residency position agreed between Bryan Ong's team and Janus engineering, documented after the NDA.

## Answer

Resolved 2026-11-26: Keppel's earlier on-premise ask was confirmed with Keppel Urban Solutions to be a data-sovereignty concern, satisfied by contracting through a Singapore entity and keeping data in country. Each market runs its own fork with no operating data crossing borders.

Evidence: [[no-on-prem-or-single-tenant-offering]], [[per-market-forked-deployment-no-cross-border-operating-data]], [[in-country-data-and-model-localisation-posture]]

## Sources

- [[2026-06-25-keppel-partnership-introduction-outcome-model]]
