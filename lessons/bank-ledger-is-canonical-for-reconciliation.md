---
type: lesson
title: "Reconcile against the bank ledger, not the accounting system"
slug: bank-ledger-is-canonical-for-reconciliation
created: 2026-06-09
updated: 2026-06-09
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-06-09-finance-payroll-budget-control-cayman-treasury]
related: [stay-on-xero, ann-owns-xero-connection, disable-airwallex-bill-import, xero-entity-setup, xero, airwallex]
confidence: high
---

# Reconcile against the bank ledger, not the accounting system

## What happened

Several of the reconciliation queries were artefacts of a broken Xero/Airwallex feed rather than real discrepancies: Xero carried entries with no counterpart in Airwallex, and other Airwallex transactions had failed to sync into Xero at all.

## Why it matters

The pair spent a large share of a 58-minute CEO/2026-06-09-finance-payroll-budget-control-cayman-treasury call chasing entries that did not exist in the bank, and a failed sync can equally hide real transactions from the books, which is an audit risk rather than just wasted time.

## The pattern

When an accounting system is fed by an integration, its records are derived, not authoritative. Any discrepancy should be tested against the source bank ledger first, and an unexplained entry should be treated as a possible sync failure before it is treated as a missing document or a counterparty error.

## Going forward

Check Airwallex before raising a Xero query, and periodically verify that the Airwallex-to-Xero feed has synced completely for the period being closed rather than assuming the ledger is whole.

## Watch for

Silent one-directional sync failures that omit transactions entirely, which produce a ledger that looks clean because the missing item never appears as a query.

## Source

- [[2026-06-09-finance-payroll-budget-control-cayman-treasury]]

## Evidence

> Bonaventure Wong: Okay, so the problem here seems to be zero because it doesn't exist anywhere wallets.
