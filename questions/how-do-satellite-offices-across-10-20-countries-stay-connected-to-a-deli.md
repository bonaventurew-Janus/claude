---
type: question
title: How do satellite offices across 10-20 countries stay connected to a deliberately
slug: how-do-satellite-offices-across-10-20-countries-stay-connected-to-a-deli
created: 2026-06-11
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-27T13:17:29.216282+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-11-meeting-discussion-with-jon]
related: [data-sovereignty]
---

# How do satellite offices across 10-20 countries stay connected to a deliberately thin central knowledge base?

## Context

Bonaventure is targeting 10 countries by end of 2026 and 20 after that, staffed as thin distributed teams. He wants the knowledge base kept thin rather than exhaustive, and named this as the proving point for both revenue and organisational cohesion. Jono, who has run thin distributed teams, agreed it is not easy and offered no answer. It determines whether the memory system scales as a competitive advantage or becomes the bottleneck on international expansion, and it drives concrete choices on hosting, sync topology, data sovereignty and how much local autonomy each office's vault has.

## Why This Matters

It determines whether the memory system scales as a competitive advantage or becomes the bottleneck on international expansion, and it drives concrete choices on hosting, sync topology, data sovereignty and how much local autonomy each office's vault has.

## Evidence

> Bonaventure Wong [53:38]: how do we keep these satellite offices, as I call them, to kind of connect with us with this knowledge base.

## Expected Answer

A rollout and sync design for distributed offices — hosting topology, what stays local versus central, how thin the shared corpus stays, and a pilot in one satellite market before broad expansion.

## Answer

Partial (2026-11-26): Satellite offices hold only delivery and commercial staff, with the back office in Dubai. Prime Radiant is being moved off laptops onto AWS (2026-10-19) and stood up in the cloud for the whole internal team (2026-11-10). Departmental instances share across each other (2026-08-31). A specific connection model for country offices is not documented.

Evidence: [[move-prime-radiant-off-laptops-to-aws]], [[internal-prime-radiant-cloud-before-product]], [[federated-departmental-prime-radiant-instances]]

## Sources

- [[2026-06-11-meeting-discussion-with-jon]]
