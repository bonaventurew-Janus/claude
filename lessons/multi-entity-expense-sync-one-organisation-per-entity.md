---
type: lesson
title: Multi-entity expense sync needs one organisation per entity on both sides
slug: multi-entity-expense-sync-one-organisation-per-entity
created: 2026-07-10
updated: 2026-07-10
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo, ai-office, marketing, hr, it-ops, finance, iso, pm, engineering, training]
status: observed
stated_by: ann-greed
sources: [2026-07-10-finance-budget-entity-structure-review]
related: [airwallex, xero, ann-greed, bonaventure-wong]
confidence: high
---

# Multi-entity expense sync needs one organisation per entity on both sides

## What happened

Airwallex cannot map several legal entities to separate Xero organisations from one account; each entity needs its own Airwallex organisation connected to its own Xero organisation, and Airwallex support confirmed there is no alternative.

## Why it matters

The group intends to operate in ten or more markets, so the expense-to-ledger path is a structural choice rather than a configuration detail. Getting it wrong means either every entity's spend lands in one set of books or dozens of disconnected accounts have to be administered by hand.

## The pattern

Expense platforms that carry an entity dimension still typically sync one-to-one with a single accounting organisation. The entity field is for reporting inside the platform, not for routing to different ledgers, so multi-entity groups must replicate the entity split on both sides instead of expecting the integration to fan out.

## Going forward

Stand up one Airwallex organisation and one Xero organisation per legal entity, created as sub-organisations under a single parent login rather than standalone accounts, and validate the intercompany invoicing path before the entity count grows.

## Watch for

Username and seat exhaustion as organisations multiply, intercompany invoices that do not post into both organisations automatically, and vendor support staff who do not understand the intercompany requirement and give inconsistent answers.

## Source

- [[2026-07-10-finance-budget-entity-structure-review]]

## Evidence

> Ann Greed: You need to set up a separate organisation for each entity and you said you don't want like 60 of them.
