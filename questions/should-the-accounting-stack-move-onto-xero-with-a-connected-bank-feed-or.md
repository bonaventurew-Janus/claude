---
type: question
title: "Should the accounting stack move onto Xero with a connected bank feed, or stay o"
slug: should-the-accounting-stack-move-onto-xero-with-a-connected-bank-feed-or
created: 2025-11-25
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-15T13:35:46.005861+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2025-11-25-janus-digital-group-meeting]
related: [xero, airwallex]
---

# Should the accounting stack move onto Xero with a connected bank feed, or stay on Airwallex for cash management given Hong Kong's bank-feed limitations?

## Context

Xero would require connecting the Hong Kong entity's accounting and was described as effectively supporting a single bank feed depending on where the entity is registered, which was judged poor compared with HSBC standard banking. Airwallex settles instantly and is the current rail, but its attachment sync into Xero is unreliable and leaves the accountant manually downloading and re-uploading documents. The conversation ended on a tentative preference for staying with Airwallex without a commitment. It fixes the 2026-06-09-finance-payroll-budget-control-cayman-treasury system of record for every entity spun up from the Singapore template, determines how much manual reconciliation the company carries as volume grows, and affects how quickly reimbursements and payroll can run.

## Why This Matters

It fixes the 2026-06-09-finance-payroll-budget-control-cayman-treasury system of record for every entity spun up from the Singapore template, determines how much manual reconciliation the company carries as volume grows, and affects how quickly reimbursements and payroll can run.

## Evidence

> [in-room speaker, label unresolved]: So you couldn't use a local bank as treasury for cash management?

## Expected Answer

A 2026-06-09-finance-payroll-budget-control-cayman-treasury stack decision recording which system is the ledger of record, which is the payment rail, per-jurisdiction bank-feed coverage, and the accepted manual workaround.

## Answer

Resolved 2026-11-26: Xero, with Airwallex feeding it. Janus kept Xero as its accounting system of record because Airwallex expense and reimbursement data syncs into it automatically. Each legal entity has its own Xero organisation under one parent login, and the August 2026 finance review reaffirmed staying on Xero.

Evidence: [[stay-on-xero]], [[stay-on-xero-for-airwallex-compatibility]], [[one-xero-organisation-per-legal-entity]], [[airwallex-xero-multi-entity-accounting]]

## Sources

- [[2025-11-25-janus-digital-group-meeting]]
