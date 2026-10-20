---
type: concept
title: "Consolidated Trial Balance"
slug: consolidated-trial-balance
created: 2026-09-27
captured_by: bonaventure-wong
updated: 2026-09-27
status: active
audience: department
confidence: high
created_by: concept-quality-review
sources: [2026-05-19-finance, 2026-07-10-finance-budget-entity-structure-review, 2026-07-28-ceo-finance-multi-entity-airwallex-xero-review]
related: [singapore-bank-account]
---

# Consolidated Trial Balance

## Definition

Janus's multi-entity accounting architecture in which every market (Global, Singapore, Japan, UK, etc.) is booked as its own legal entity in Xero, with intercompany expenses recorded as payables/receivables between entities, rolling up into a single consolidated trial balance and P&L at the group level rather than everything running through one Global set of books.

## Why This Matters

As Janus adds country entities, clean per-entity books are what let 2026-06-09-finance produce an accurate P&L and cash position per market and at group level; getting this wrong (as happened when Singapore expenses ran through Global) blocks fundraising due diligence, entity-level budgeting, and correct intercompany settlement, so it is a standing operational constraint on every new-market rollout.

## Janus Examples

- In the 2026-05-19 2026-06-09-finance meeting, Ann Greed and Bonaventure Wong decided each market should be its own entity with a single consolidated trial balance at the top, and agreed intercompany expenses (e.g. Singapore travel paid from Global) must be booked as payable/receivable to the correct entity.
- The 2026-07-10 2026-06-09-finance/entity-structure review and 2026-07-28 multi-entity Airwallex/Xero review both continue reconciling this same structure -- confirming Xero requires a separate organisation per legal entity, and that manual CSV re-booking of cross-entity expenses (versus proper intercompany invoicing) was leaving the Singapore trial balance unreliable.

## Evidence

- `sources/meetings/2026-05-19-finance.md`
- `sources/meetings/2026-07-10-finance-budget-entity-structure-review.md`
- `sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md`

## Related

- [[singapore-bank-account]]
