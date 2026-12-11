---
type: question
title: "Which payment provider should Janus use to take recurring client card payments, given that Airwallex is a payment or e-money issuer rather than a licensed bank?"
slug: which-payment-provider-should-janus-use-to-take-recurring-client-card-pa
created: 2026-11-04
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-05T08:20:53.067213+00:00"
captured_by: bonaventure-wong
raised_by: jdg-cr02
sources: [2026-11-04-cto-update-persagy-source-handover-engineering-budget, 2026-11-04-cto-update-01m6k9mwj0kw0awbdcs9cqkrrf]
related: [airwallex, stripe]
---

# Which payment provider should Janus use to take recurring client card payments, given that Airwallex is a payment or e-money issuer rather than a licensed bank?

## Context

The monthly POC and platform fee is to be charged to a client credit card rather than invoiced. Airwallex is already in use and is preferred short term, but Bonaventure noted it holds no bank licence and no insurance if it fails. Stripe is the only named alternative and brings heavy onboarding. It determines where client receipts land and how much balance sits outside a licensed bank, which matters as Janus opens accounts across jurisdictions ahead of next year's fundraising, and it sets the onboarding work before the first paid POC can be billed.

## Why This Matters

It determines where client receipts land and how much balance sits outside a licensed bank, which matters as Janus opens accounts across jurisdictions ahead of next year's fundraising, and it sets the onboarding work before the first paid POC can be billed.

## Evidence

> jdg-cr02 DXB Office: So what do you suggest?

## Expected Answer

A gateway decision with a treasury rule for how balances are swept and spread across providers, owned by finance.

## Answer

Partial (2026-11-26): As of the week of 2026-11-02, recurring platform and POC fees are to be charged monthly to a client credit card rather than invoiced, but the gateway was still open between a preferred short-term provider without a bank licence and a fallback with heavy onboarding. No gateway decision or treasury sweep rule is recorded.

Evidence: [[2026-11-02 - Week 45]], [[airwallex]], [[stripe]]

## Sources

- [[2026-11-04-cto-update-persagy-source-handover-engineering-budget]]
- [[2026-11-04-cto-update-01m6k9mwj0kw0awbdcs9cqkrrf]] (2026-11-04): raised again
