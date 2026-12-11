---
type: question
title: "Should Janus record transactions into the Singapore entity, and what are the tax"
slug: should-janus-record-transactions-into-the-singapore-entity-and-what-are
created: 2026-04-07
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-26T13:21:03.826503+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-04-07-finance-airwallex-xero-bank-feed-setup]
related: [airwallex, xero]
---

# Should Janus record transactions into the Singapore entity, and what are the tax consequences of doing so?

## Context

While deciding whether to connect the Singapore Airwallex account to the bank feed, Ann described the Singapore entity as the global one covering everything. Bonaventure pushed back, saying the answer depends on a conversation with the tax advisers, because using the entity means booking transactions into it. It determines which entity the Xero ledger, bank feeds and expense accounts are structured around, and therefore the company's tax exposure and reporting boundaries. Wiring the integration to the wrong entity now would have to be unwound later.

## Why This Matters

It determines which entity the Xero ledger, bank feeds and expense accounts are structured around, and therefore the company's tax exposure and reporting boundaries. Wiring the integration to the wrong entity now would have to be unwound later.

## Evidence

> Bonaventure Wong: Because if we're using the entity, we're recording into that entity. Right.

## Expected Answer

Written confirmation from the tax advisers on which entity transactions should be recorded into, plus a decision record naming the recording entity for the Xero chart of accounts.

## Answer

Partial (2026-11-26): On 2026-07-28 Janus decided that all Airwallex funding, cards, reimbursements and payroll stay in Janus Global, with each local entity settled by a monthly intercompany invoice (transfer-pricing margin to follow). In November new investor money was routed into the Singapore account and the regional raise into Singapore. The tax-adviser view on booking transactions into the Singapore entity has not been recorded.

Evidence: [[global-pays-all-with-monthly-intercompany-invoicing]], [[new-investor-money-into-singapore-account]], [[run-regional-raise-through-singapore]]

## Sources

- [[2026-04-07-finance-airwallex-xero-bank-feed-setup]]
