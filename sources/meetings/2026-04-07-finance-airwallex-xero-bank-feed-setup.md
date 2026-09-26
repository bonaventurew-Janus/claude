---
type: source
source_type: meeting
title: "Finance: Airwallex to Xero Bank Feed Setup"
slug: 2026-04-07-finance-airwallex-xero-bank-feed-setup
created: 2026-04-07
captured_by: bonaventure-wong
attendees: [bonaventure-wong, ann-greed]
duration_min: 20
fireflies_id: 01KNKJGSPEKR2VBGZNNQXDCV2S
audience: department
departments: [office-of-ceo, finance]
dept_scope: [office-of-ceo, finance]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-26T13:21:02Z"
parser_version: 5
summary: Bonaventure Wong and Ann Greed spent a 20-minute working session trying to connect Airwallex to Xero so that the bank feed and expense sync would run and Ann could start bookkeeping
topics: [xero, airwallex, bank-feed, expense-sync, finance-onboarding, access-permissions, singapore-entity, integration-troubleshooting]
decisions: [ann-greed-airwallex-finance-role]
action_items_count: 3
confidence_overall: medium
original_title: Finance  CEO
---

# Finance: Airwallex to Xero Bank Feed Setup

**Date:** 2026-04-07
**Attendees:** [[bonaventure-wong]], [[ann-greed]]
**Duration:** 20 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KNKJGSPEKR2VBGZNNQXDCV2S)

---

## Summary

Bonaventure Wong and Ann Greed spent a 20-minute working session trying to connect Airwallex to Xero so that the bank feed and expense sync would run and Ann could start bookkeeping. Ann could not initiate the connection at all because her Airwallex user role lacked the rights ('You don't have permission to manage this connection'), so Bonaventure moved her onto the finance role mid-call, after which she confirmed she had the permission. Even with the correct role on both sides the connection kept failing with a generic 'something went wrong' error; Bonaventure ruled out Airwallex and his own connectivity and concluded the fault sits on the Xero side, possibly the subscription plan, despite the account showing as premium. They also corrected the setup sequence mid-call: after first saying the bank feed originates in Xero and Airwallex needed no connection, Bonaventure reversed and instructed Ann to start in Airwallex with the bank feed and only then add expenses. A side thread on whether the Singapore entity should be the entity transactions are recorded into was left open pending advice from the tax advisers. With Bonaventure leaving for a Singapore meeting, Ann took ownership of completing the connection and escalating to Xero support if needed.

## Decisions

- [[ann-greed-airwallex-finance-role]] — Move Ann Greed onto the Airwallex finance role

## Action items

- [ ] @ann-greed Complete the Airwallex to Xero bank feed and expense connection
  - Why: Ann cannot start proper bookkeeping until Xero is live and receiving Airwallex transactions. The integration is the gating step for finance onboarding.
  - Definition of done: Airwallex bank feed and expense connections both show as connected in Xero with the correct currency selected, and no error is returned on either side.
  - Depends / related: Depends on the Airwallex finance role granted by Bonaventure Wong, the Xero subscription plan allowing the connection, and Xero support if the error persists.
  - Owner reasoning: First-person commitment: Ann volunteered to take it over because Bonaventure had to leave for another meeting, and by that point she confirmed she had the permission to do it herself.
  - Dedupe search terms: airwallex, xero, bank feed, expense integration, ann greed
  - Evidence: Ann Greed: So I can try figure this out. Even contact zero.
- [ ] @ann-greed Raise a Xero support case for the Airwallex connection error
  - Why: Both an admin account and a finance-role account hit the same generic error, so the team has exhausted what it can diagnose without vendor-side logs.
  - Definition of done: A Xero support ticket is open with the error text and both account contexts attached, and Xero has confirmed the cause or a fix.
  - Depends / related: Depends on Xero support response and confirmation of the organisation's Xero plan. Sub-item of the Airwallex to Xero connection task.
  - Owner reasoning: Ann offered twice to contact Xero and Bonaventure agreed she should proceed and figure it out; the escalation path sits with her as the finance owner.
  - Parent task hint: Complete the Airwallex to Xero bank feed and expense connection
  - Dedupe search terms: xero support, airwallex, connection error, bank feed
  - Evidence: Ann Greed: So do you want me to reach out to zero?
- [ ] @bonaventure-wong Check whether the Xero plan is blocking the Airwallex connection
  - Why: The plan tier is the leading hypothesis for the connection failure, and it is the one variable Ann cannot check or change from her own account.
  - Definition of done: Xero plan tier and its bank feed / connected-app entitlements confirmed in writing, and either ruled out as the cause or upgraded.
  - Depends / related: Depends on Xero billing account access held by Bonaventure Wong. Sub-item of the Airwallex to Xero connection task.
  - Owner reasoning: First-person commitment by the account admin; Bonaventure holds the Xero billing/admin account and stated he would check the plan himself.
  - Parent task hint: Complete the Airwallex to Xero bank feed and expense connection
  - Dedupe search terms: xero plan, subscription tier, airwallex, bank feed entitlement
  - Evidence: Bonaventure Wong: I just need to see if the. The plan is actually the problem.

## 🎯 This week

- @ann-greed Get Xero fully set up so Ann can move off reading the onboarding brief and start real bookkeeping work.

## 🏔️ Long horizon

- Settle which legal entity Janus records transactions into, with the Singapore entity treated as the global/everything entity, before the finance system structure is locked in. (owner: @bonaventure-wong)

## Findings

- The Airwallex to Xero connection fails with a generic 'something went wrong' error from both the CEO's admin account and Ann's finance-role account; Bonaventure ruled out Airwallex and his own connectivity and attributes the fault to the Xero side, with the subscription plan as his leading hypothesis even though the account displays as premium. (stated by @bonaventure-wong; confidence: medium)
- Ann's default Airwallex user role does not include the right to manage the Xero connection; the platform returns 'You don't have permission to manage this connection' until the user is moved onto the finance role, which Bonaventure confirmed is the role she should hold permanently. (stated by @ann-greed)
- The correct setup order is to connect the bank feed from within Airwallex first and add the expense integration second; Bonaventure initially stated the opposite (that the bank feed originates in Xero and Airwallex needed no connection) and corrected himself mid-call. (stated by @bonaventure-wong; confidence: medium)
- The Airwallex account being connected has no transaction history at all, so the bank feed and expense modules will initially show nothing once the connection succeeds. (stated by @bonaventure-wong)

## Open questions

- Should Janus record transactions into the Singapore entity, and what are the tax consequences of doing so? (raised by @bonaventure-wong)

## Blockers

- The Airwallex to Xero connection cannot be established; both accounts receive a 'something went wrong' error when connecting the bank feed and expense modules. (owner: @ann-greed)
- Ann cannot start proper bookkeeping work and is limited to reading the onboarding brief until Xero is set up and fed from Airwallex. (blocks: [[ann-greed]]; owner: @ann-greed)

## Tool mentions

- [[xero]] — accounting ledger being configured to receive the Airwallex bank feed and expenses; suspected source of the connection failure and of the plan/permission constraint
- [[airwallex]] — payments account supplying the bank feed and expense data, and the platform whose finance role controls who can manage the Xero connection

## Topics

- xero
- airwallex
- bank-feed
- expense-sync
- finance-onboarding
- access-permissions
- singapore-entity
- integration-troubleshooting

## Related

- Vendor: [[xero]] — primary system being configured; suspected side of the connection failure
- Vendor: [[airwallex]] — bank feed and expense source being connected to Xero; holds the finance role that was granted
- Person: [[michael-bruck]] — raised by Ann as a possible prior setter-up of the finance systems; Bonaventure ruled him out
- Person: [[andrew-soane]] — suggested by Ann as a possible source of help on the connection; Bonaventure said he would not know

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KNKJGSPEKR2VBGZNNQXDCV2S)
