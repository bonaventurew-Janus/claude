---
type: question
title: How should Prime Radiant federate across jurisdictions so that knowledge compounds globally without creating silos or breaching data-sovereignty rules?
slug: how-should-prime-radiant-federate-across-jurisdictions-so-that-knowledge
created: 2026-10-28
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-06T05:33:37.318470+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-28-cto-update-prime-radiant-cloud-it-spend, sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend.md]
related: [prime-radiant, data-sovereignty, 2026-10-28-cto-update-prime-radiant-cloud-it-spend]
---

# How should Prime Radiant federate across jurisdictions so that knowledge compounds globally without creating silos or breaching data-sovereignty rules?

## Context

Bonaventure wants country-level mirrors whose decisions are routed and synced, so a user in one market benefits from work done in another. Jon calls it a difficult design, says part of it is role-based access control, and that there is more solutioning to do. Nothing was settled. Federation is both the architecture of the cloud product and the thing Bonaventure believes makes it sellable. Getting it wrong either silos each market's knowledge or exposes client data across borders.

## Why This Matters

Federation is both the architecture of the cloud product and the thing Bonaventure believes makes it sellable. Getting it wrong either silos each market's knowledge or exposes client data across borders.

## Evidence

> Jon Austin: I don't, I don't really have a good answer on this.

## Expected Answer

An architecture brief covering per-jurisdiction instances, sync, role-based access control and the data-residency boundary, reviewed by the CTO, Naz and the AI Office.

## Answer

Partial (2026-11-26): Prime Radiant keeps separate departmental instances that share information across each other, with Slack as the bus between them, and it is moving to AWS. The federation-of-models architecture keeps raw data and models per market and aggregates only the financial layer. Any external offering will map to the customer's own data classification. How knowledge compounds across jurisdictions without breaching sovereignty has not been designed.

Evidence: [[federated-departmental-prime-radiant-instances]], [[slack-as-inter-department-agent-bus]], [[federation-of-models]], [[move-prime-radiant-off-laptops-to-aws]], [[align-external-offering-with-customer-data-classification]]

## Sources

- [[2026-10-28-cto-update-prime-radiant-cloud-it-spend]]
