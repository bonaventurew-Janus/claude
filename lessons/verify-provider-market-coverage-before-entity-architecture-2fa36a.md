---
type: lesson
title: Verify your payments provider serves your home jurisdiction before building an entity architecture on it
slug: verify-provider-market-coverage-before-entity-architecture-2fa36a
created: 2026-07-28
updated: 2026-07-28
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-07-28-ceo-finance-multi-entity-airwallex-xero-review]
related: [airwallex, xero, airwallex-xero-multi-entity-accounting]
confidence: high
---

# Verify your payments provider serves your home jurisdiction before building an entity architecture on it

## What happened

Airwallex will not onboard Janus Digital's UAE entity because it does not serve the UAE market, even though Janus Global is itself a UAE-registered company. Onboarding forces company registration in a served market, so UAE can never have its own Airwallex account under the current provider.

## Why it matters

Janus Digital designed a multi-entity cash and accounting architecture around Airwallex and then discovered the head-office jurisdiction is unsupported, which permanently forces a Global-pays-then-invoices workaround and manual intercompany settlement for at least one entity. The same trap applies to every new market added to the ten-country plan.

## The pattern

A payments or banking platform's country list governs where you can hold an account, not merely where you can send money. If the platform cannot onboard the entity that holds the group's primary registration, no amount of configuration will produce clean per-entity ledgers, and the architecture silently degrades into manual reconciliation.

## Going forward

Before selecting or extending a payments provider for a new market, confirm in writing that it can onboard a registered entity in that jurisdiction, and design the accounting model so that unsupported markets fall back to a documented intercompany invoice rather than an ad hoc journal.

## Watch for

Providers that accept payments to or from a country but cannot onboard an entity there; account managers who confirm feature availability without confirming jurisdiction coverage; the temptation to open a duplicate entity in a served market purely to satisfy the tooling.

## Source

- [[2026-07-28-ceo-finance-multi-entity-airwallex-xero-review]]

## Evidence

> **Speaker 1** [24:05]: They don't serve us in uae.
