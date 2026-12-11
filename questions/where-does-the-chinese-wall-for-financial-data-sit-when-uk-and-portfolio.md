---
type: question
title: Where does the Chinese wall for financial data sit when UK and portfolio-scale w
slug: where-does-the-chinese-wall-for-financial-data-sit-when-uk-and-portfolio
created: 2026-07-14
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-22T08:15:48.081731+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-14-cto-checkin-keppel-poc-market-priorities, sources/meetings/2026-07-14-cto-checkin-keppel-poc-market-priorities.md]
related: [2026-07-14-cto-checkin-keppel-poc-market-priorities]
---

# Where does the Chinese wall for financial data sit when UK and portfolio-scale work is contracted and executed through the sister company?

## Context

Contract execution for the larger portfolio opportunities, including the deferred 500-mall conversation, happens at the sister-company level while Janus delivers the technology. Financial data crossing that boundary — and out of jurisdictions that are very sensitive about it — needs an explicit separation, though Bonaventure noted a licence or certification can permit it if certain information is withheld. It determines the data architecture and access-control design between Janus and the sister company, the compliance licences needed per market, and whether the arrangement survives client and regulator scrutiny.

## Why This Matters

It determines the data architecture and access-control design between Janus and the sister company, the compliance licences needed per market, and whether the arrangement survives client and regulator scrutiny.

## Evidence

> Bonaventure Wong: Now the question is, where the financial data? Where is that Chinese wall?

## Expected Answer

An architecture and compliance position naming which data crosses to the sister company, which licence or certification covers it, and who enforces the separation.

## Answer

Partial (2026-11-26): The principle that Janus keeps the financial layer is set. Persagy is fixed as the operating data layer and Janus as the financial layer above it (2026-05-20). In China portfolio work Janus holds the prime contract and owns the financial data flowing up, while the sister company subcontracts operations (2026-07-10). All Persagy questions route through a PJ clean room. Still missing: for UK and portfolio-scale work, which data crosses to the sister company, which licence or certification covers it, and who enforces the separation.

Evidence: [[persagy-operating-layer-janus-financial-layer]], [[china-portfolio-prime-contract-and-financial-data-ownership]], [[persagy-clean-room-question-routing]], [[phased-separation-from-offshore-dev-partner]]

## Sources

- [[2026-07-14-cto-checkin-keppel-poc-market-priorities]]
