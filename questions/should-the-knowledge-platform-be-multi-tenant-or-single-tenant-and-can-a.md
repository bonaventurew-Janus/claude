---
type: question
title: "Should the knowledge platform be multi-tenant or single-tenant, and can a client"
slug: should-the-knowledge-platform-be-multi-tenant-or-single-tenant-and-can-a
created: 2026-09-21
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-25T13:22:36.052577+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-09-21-russia-market-pitch-ceo-ai-office-sync]
related: []
---

# Should the knowledge platform be multi-tenant or single-tenant, and can a client insist on hosting it on their own infrastructure?

## Context

Bonaventure raised that a client might argue their IP is safest on their own laptop or their own server, which would remove the international access benefit. Michael's counter was that you do not make your bank host its ledger on your infrastructure, you trust the bank because it is regulated - but he added that if a client threw enough money at it, Janus would do it. No position was settled. Tenancy model determines the architecture, the unit economics, the security and compliance surface, and whether per-market data-residency commitments like the one made to the Russian delegation can be honoured. It is expensive to reverse once the cloud version ships.

## Why This Matters

Tenancy model determines the architecture, the unit economics, the security and compliance surface, and whether per-market data-residency commitments like the one made to the Russian delegation can be honoured. It is expensive to reverse once the cloud version ships.

## Evidence

> Speaker 2 (Bonaventure Wong) [222:59]: "Multi tenancy or single tenancy?"

## Expected Answer

An architecture decision record covering tenancy, data residency per market, and a stated policy on client-hosted deployments including the commercial threshold at which an exception is granted.

## Answer

Partial (2026-11-26): The platform default is multi-tenant with the model held centrally, and on-premise deployment is a red line in every market. Single tenancy is treated as negotiable at a higher price or tier rather than refused outright, so a client that pays enough can get it; no client-specific tenancy decision for the knowledge platform has been recorded.

Evidence: [[no-on-prem-or-single-tenant-offering]], [[no-on-premise-deployment-red-line]], [[bank-grade-vault-standard-for-client-context]]

## Sources

- [[2026-09-21-russia-market-pitch-ceo-ai-office-sync]]
