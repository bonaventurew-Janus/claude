---
type: person
title: John Cto
slug: john-cto
created: 2026-07-10
updated: 2026-09-27
departments: [office-of-ceo]
status: stub
confidence: low
identity_confidence: low
aliases: []
sources: [2026-07-20-p-to-j-transition-ceo-weekly, 2026-08-03-p-to-j-transition-ceo-weekly-meeting, 2026-07-10-finance-budget-entity-structure-review, 2026-06-01-townhall]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-27
stub_fill_body_sha: 5c616b744d820222
---

# John Cto

## Role

John is a newly-started Chief Technology Officer, based in Australia. As of 2026-08-03, he sits on the technical/infrastructure side of Janus's operations, distinct from the "CEO side" of the Persagy-to-Janus transition team. His surname is not stated in any available source.

## Org / affiliation

All three sources treat him as internal to Janus rather than a client or partner contact: Rosa Wu (infrastructure) needs to align internally with him on Janus's own AWS environment and delivery plans, and the CEO side (Bonaventure Wong) asks that infrastructure decisions be "checked with John first" — consistent with an internal reporting line rather than an external counterparty. No employer other than Janus is named in the evidence.

## What they do

He holds decision authority over Janus's cloud infrastructure and delivery choices: he must agree the design of a dedicated test environment (Janus currently has none — everything is deployed straight to production), he reviews and confirms scope/timing for phase-two system hardening and cloud optimisation work for Singapore, and he proposed switching on AWS CloudWatch for monitoring. He is also the person consulted before committing to any AWS savings-plan spend.

## Janus context

As of 2026-07-20 through 2026-08-03, John appears repeatedly in the weekly Persagy-to-Janus transition reviews as the counterpart Rosa Wu (infrastructure) must get sign-off from:
- Rosa needs to agree the test-environment build with him (no test environment currently exists; changes go straight to production).
- Rosa is to send him the phase-two hardening and cloud-optimisation list for Singapore for his confirmation.
- He proposed the short-lived AWS CloudWatch monitoring trial (~US$300 spend before it was cancelled in favour of a self-built, Slack-wired monitoring stack), and Bonaventure Wong asked that any no-upfront AWS savings-plan option be validated with him before committing.
In the 2026-07-10 finance/entity-structure review, he is separately confirmed as "newly started CTO based in Australia," with the note that his identity is inferred from first name only — the strongest identity caveat in the evidence.

## Related

- [[rosa-wu]] — infrastructure lead who must align with John on the test environment and Singapore hardening plan
- [[bonaventure-wong]] — CEO-side sponsor who requires cloud-spend decisions to be checked with John
- [[self-built-monitoring-instead-of-aws-cloudwatch]] — decision replacing the CloudWatch trial John proposed
- [[no-upfront-payment-on-cloud-commitment-plans]] — savings-plan constraint John is to validate
- [[janus-takes-over-gen6-production-environment]] — the infrastructure takeover his test-environment and hardening work depends on
- [[p-to-j-transition]] — the wider Persagy-to-Janus transition programme in which all of the above sits

## Sources

- [[2026-07-20-p-to-j-transition-ceo-weekly]] — `sources/meetings/2026-07-20-p-to-j-transition-ceo-weekly.md`
- [[2026-08-03-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md`
- [[2026-07-10-finance-budget-entity-structure-review]] — `sources/meetings/2026-07-10-finance-budget-entity-structure-review.md`
- [[2026-06-01-townhall]] — `sources/meetings/2026-06-01-townhall.md`
