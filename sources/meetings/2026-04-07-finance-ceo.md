---
type: source
source_type: meeting
title: Finance  CEO
slug: 2026-04-07-finance-ceo
created: 2026-04-07
captured_by: bonaventure-wong
attendees: [bonaventure-wong, ann-greed]
duration_min: 20
fireflies_id: 01KNKJGSPEKR2VBGZNNQXDCV2S
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
sensitivity_confidence: 0.85
sensitivity_reason: Internal finance setup meeting covering Xero/Airwallex onboarding; contains financial controller name and system access config without personal compensation or confidential deal data.
task_tracker: none
parsed_at: "2026-06-04T13:46:05Z"
parser_version: 3
summary: Bonaventure Wong and Ann Greed worked through setting up Xero and connecting the Airwallex bank feed and expense integration
topics: [xero-setup, airwallex, bank-feed, finance-onboarding, permissions, singapore-entity]
decisions: [2026-04-07-ann-greed-finance-role-access, 2026-04-07-ann-owns-xero-connection]
action_items_count: 1
confidence_overall: medium
migrated_from: people/bonaventure-wong/meetings/2026-04-07-finance-ceo.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# Finance  CEO

**Date:** 2026-04-07
**Attendees:** [[bonaventure-wong]], [[ann-greed]]
**Duration:** 20 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KNKJGSPEKR2VBGZNNQXDCV2S)

---

## Summary

Bonaventure Wong and Ann Greed worked through setting up Xero and connecting the Airwallex bank feed and expense integration. The connection repeatedly failed with a 'something went wrong' error; Bonaventure concluded the problem was on the Xero side rather than Airwallex, possibly a plan or permission issue. Ann initially could not perform the setup because she lacked permission, so Bonaventure upgraded her account to a finance role, which then granted her access. With Bonaventure needing to leave for a Singapore meeting, Ann agreed to take over and finish figuring out the connection, including contacting Xero support if needed. A brief tangent touched on whether the Singapore entity should be the recording entity for transactions, pending a discussion with the tax/office advisors.

## Decisions

- [[2026-04-07-ann-greed-finance-role-access]] — Grant Ann Greed finance-role access in Xero
- [[2026-04-07-ann-owns-xero-connection]] — Ann to take over completing the Xero connection

## Action items

- [ ] @ann-greed Finish setting up the Xero/Airwallex bank-feed and expense connection, contacting Xero support if needed.

## 🎯 This week

- @ann-greed Get the Xero/Airwallex integration fully working so Ann can properly start the bookkeeping.

## Findings

- The Xero/Airwallex connection failure appears to be on the Xero side (possibly the plan or a permission setting), not on Airwallex's side. (stated by @bonaventure-wong; confidence: medium)
- Ann lacked permission to manage the Xero connection until her account was upgraded to a finance role. (stated by @ann-greed)

## Open questions

- Should the Singapore entity be the entity that transactions are recorded into, and what are the tax implications? (raised by @bonaventure-wong)

## Blockers

- The Xero/Airwallex connection cannot be completed due to a connection error on the Xero side. (owner: @ann-greed)

## Tool mentions

- [[xero]] — accounting platform being set up to receive bank feeds and expenses
- [[airwallex]] — source account being connected to Xero for bank feed

## Topics

- xero-setup
- airwallex
- bank-feed
- finance-onboarding
- permissions
- singapore-entity

## Related

- Vendor: [[xero]] — primary subject; finance system being configured
- Vendor: [[airwallex]] — bank-feed source being connected to Xero
- Concept: [[singapore-entity]] — discussed as possible recording entity pending tax advice

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KNKJGSPEKR2VBGZNNQXDCV2S)
