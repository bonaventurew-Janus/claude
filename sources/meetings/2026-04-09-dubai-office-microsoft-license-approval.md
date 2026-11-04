---
type: source
source_type: meeting
title: Dubai Office Microsoft License Purchase Approval
slug: 2026-04-09-dubai-office-microsoft-license-approval
created: 2026-04-09
captured_by: bonaventure-wong
attendees: [bonaventure-wong, euclid-wong, andrey-timokhov, jdg-cr02]
duration_min: 20
fireflies_id: 01KNRPH10THK24MG9G5TYP00F4
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:17:46Z"
parser_version: 6
summary: "A short IT-Ops procurement approval call between Bonaventure Wong (joining remotely) and the Dubai office, held in the JDG-CR02 meeting room"
topics: [microsoft-licensing, procurement-approval, three-rfq-rule, cross-border-tax, oem-laptops, budget-control, dubai-office-setup, it-provisioning]
decisions: [approve-dubai-microsoft-license-payment, hold-further-it-procurement-pending-three-rfq-review]
action_items_count: 5
confidence_overall: medium
original_title: You approval is required for payment
people_review: pending
speaker_resolution: inferred
merged_speaker_ids: [jdg-cr02@janusd.com]
people_binding_sha: d4bbb3945732eb4c
meeting_qa_blocked_count: 1
meeting_qa_score: 0.8
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: person_merge
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_version: 1
digest_body_sha: 0e6ce208b10a5b6c
related: [microsoft]
---

# Dubai Office Microsoft License Purchase Approval

**Date:** 2026-04-09
**Attendees:** [[bonaventure-wong]], [[euclid-wong]], [[andrey-timokhov]], [[jdg-cr02]]
**Duration:** 20 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KNRPH10THK24MG9G5TYP00F4)

---

## Summary

A short IT-Ops procurement approval call between Bonaventure Wong (joining remotely) and the Dubai office, held in the JDG-CR02 meeting room. The first ten minutes are office fit-out and hardware chatter (a newly installed room camera that mirrors the image, frosted glass, printed signage, and a demonstration of the Fireflies in-room assistant being asked whether Bonaventure had joined). The substantive segment is a request to approve payment for Microsoft licenses for the Dubai office's new machines. The Dubai side quoted roughly AED 600 per license for 15 licenses, adding up to about AED 10,000 (referred to loosely as around USD 3,000), to be placed as a single bulk order through an official Microsoft reseller and assigned to the company's existing Microsoft account. Bonaventure pushed back on the channel and the routing: he asked why the licenses cannot be bought directly from Microsoft online, and was told that buying per-machine through the Microsoft Store would cost about SGD 200 each, i.e. roughly the same price, so the reseller bulk order is a convenience rather than a saving. He also challenged the claim that Singapore routing is cheaper, and was told the gap is only about 5-10 percent. Bonaventure approved the payment for this instance to unblock the office, but immediately froze anything further: he wants a sit-down when he is back the next day, benchmark data points instead of verbal assertions, an assessment of GST and audit/accounting treatment given staff are not all based in the purchasing jurisdiction, and clarity on why 15 seats are being bought against roughly 10 expected people. He invoked the standing three-RFQ procurement rule and asked for two more quotes by the following day for both the licenses and the business laptops. Unresolved: the Singapore-versus-local routing question, the seat count, the per-person cost against budget, and whether the laptop vendor can supply OEM Windows Pro preloaded so separate Windows licenses become unnecessary.

## Decisions

- [[approve-dubai-microsoft-license-payment]] — Approve the Dubai office Microsoft license payment as a one-off
- [[hold-further-it-procurement-pending-three-rfq-review]] — Freeze further license and laptop procurement until a three-RFQ review

## Action items

- [ ] @IT-Ops, Dubai office (speaker labelled 'jdg-cr02 DXB Office'; most likely Euclid Wong or Andrey Timokhov) Obtain two additional RFQs for the Microsoft license purchase (due: 2026-04-10; raised by @bonaventure-wong; owner confidence: low)
  - Why: Only one quote exists for the Microsoft license order. Company standard is three RFQs for every purchase, and the single reseller quote showed no price advantage over buying direct from Microsoft, so the comparison is commercially as well as procedurally necessary.
  - Definition of done: Two additional written license quotations obtained and presented next to the existing reseller quote, comparable on price, currency, purchasing jurisdiction and seat count.
  - Depends / related: Depends on alternative Microsoft resellers responding, on the final seat count being settled (15 ordered vs about 10 expected people), and on the review session with Bonaventure Wong on 10 April 2026. Owner needs confirming: the transcript attributes the in-room side to the Dubai room account, not to a named person.
  - Owner reasoning: Direct delegation from Bonaventure to whoever presented the quote, but Fireflies attributed all in-room speech to the Dubai conference-room account 'jdg-cr02 DXB Office', so the individual cannot be identified from the transcript. Euclid Wong and Andrey Timokhov are both on the participant list and both sit in IT-Ops; either could be the owner. Needs human confirmation before it is assigned in a tracker.
  - Parent task hint: Dubai office IT procurement (Microsoft licenses and laptops)
  - Related existing tasks: Dubai office IT provisioning / new machine setup
  - Dedupe search terms: RFQ, Microsoft license, Dubai office, procurement quote, reseller
  - Evidence: Bonaventure Wong: Can you get two more RFQ by tomorrow?
- [ ] @IT-Ops, Dubai office (speaker labelled 'jdg-cr02 DXB Office'; most likely Euclid Wong or Andrey Timokhov) Obtain two additional RFQs for the business laptop purchase (due: 2026-04-10; raised by @bonaventure-wong; owner confidence: low)
  - Why: The laptop order is the larger spend and currently rests on a single vendor conversation. It also overlaps the license order: OEM Windows Pro preloaded on business machines removes part of the separate license cost, so the quotes must show bundled and unbundled pricing.
  - Definition of done: Three comparable laptop quotations in total, each stating whether Windows Pro OEM is included and the cost with and without it.
  - Depends / related: Depends on the current vendor's answer on OEM availability, on two alternative hardware vendors quoting, and on the final machine count. Owner needs confirming: the in-room speaker is recorded only as the Dubai room account.
  - Owner reasoning: Bonaventure extended the two-more-RFQ instruction to laptops in the same breath, addressed to the same in-room IT participant. That participant is hidden behind the Dubai conference-room speaker label, so the named owner cannot be resolved from the transcript.
  - Parent task hint: Dubai office IT procurement (Microsoft licenses and laptops)
  - Related existing tasks: Dubai office IT provisioning / new machine setup
  - Dedupe search terms: RFQ, laptop, OEM, Windows Pro, Dubai office, hardware vendor
  - Evidence: Bonaventure Wong: Laptops are same.
- [ ] @IT-Ops, Dubai office (speaker labelled 'jdg-cr02 DXB Office'; most likely Euclid Wong or Andrey Timokhov) Produce benchmark price references for the Singapore licensing route (due: 2026-04-10; raised by @bonaventure-wong; owner confidence: low)
  - Why: The Singapore purchasing route was justified verbally, and when challenged the stated advantage shrank to 5-10 percent. That margin may be wiped out by GST, FX and the accounting overhead of booking a cross-border purchase for staff based elsewhere.
  - Definition of done: A sourced written comparison of the same license SKU and seat count across candidate jurisdictions, tax included, delivered at the review.
  - Depends / related: Depends on published Microsoft regional pricing, reseller quotes per jurisdiction, and Finance input on GST and booking treatment. Relates to the Dubai office IT procurement review on 10 April 2026.
  - Owner reasoning: Bonaventure directed this at the in-room IT side that made the Singapore-is-cheaper claim ('It's just you guys talking to me about it'). The speaker is masked by the room account label, so the individual owner is unresolved.
  - Parent task hint: Dubai office IT procurement (Microsoft licenses and laptops)
  - Related existing tasks: Dubai office IT procurement (Microsoft licenses and laptops)
  - Dedupe search terms: Singapore pricing, Microsoft license, GST, price benchmark, jurisdiction
  - Evidence: Bonaventure Wong: It's just you guys talking to me about it.
- [ ] @IT-Ops, Dubai office (speaker labelled 'jdg-cr02 DXB Office'; most likely Euclid Wong or Andrey Timokhov) Confirm with the laptop vendor whether OEM Windows Pro preload is available (raised by @bonaventure-wong; owner confidence: low)
  - Why: OEM licensing was described as considerably cheaper and business-grade laptops ship with Windows Pro by default. Confirming OEM preload could remove part of the separate license spend on the next order.
  - Definition of done: Written vendor answer on OEM Windows Pro availability, unit price, and the comparison against bare machines plus separate licenses.
  - Depends / related: Depends on the laptop vendor's response and the final machine count. Feeds the laptop RFQ task and the 10 April procurement review.
  - Owner reasoning: Stated as work already in progress by the in-room IT participant in answer to Bonaventure's question about preloaded laptops. It is a first-person commitment ('we're working with the vendor'), but the speaker is recorded only as the Dubai room account, so the named owner is unresolved.
  - Parent task hint: Dubai office IT procurement (Microsoft licenses and laptops)
  - Related existing tasks: Obtain two additional RFQs for the business laptop purchase
  - Dedupe search terms: OEM, Windows Pro, laptop vendor, preloaded, license bundling
  - Evidence: jdg-cr02 DXB Office: Because OEM is a lot more cheaper.
- [ ] @bonaventure-wong Work out per-person IT cost against the current budget
  - Why: The quoted license and hardware cost is above the current budget line and the forward picture is unclear as headcount grows. A per-seat number is needed before the next, larger tranche can be approved or refused.
  - Definition of done: A per-person licenses-plus-hardware cost figure compared against the current budget line, used to set the approval threshold for the next tranche.
  - Depends / related: Depends on final seat and machine counts, the Singapore price benchmark, and the OEM laptop pricing answer. Relates to the 10 April procurement review.
  - Owner reasoning: Explicit first-person commitment by Bonaventure Wong; he is also the budget holder and the approver on this spend, so the calculation sits with him.
  - Parent task hint: Dubai office IT procurement (Microsoft licenses and laptops)
  - Related existing tasks: Dubai office IT procurement (Microsoft licenses and laptops)
  - Dedupe search terms: per-person cost, IT budget, Dubai office, license cost, seat cost
  - Evidence: Bonaventure Wong: Our budget right now.

## 🎯 This week

- @bonaventure-wong Hold a face-to-face procurement review with the Dubai IT side the day after this call to go through the license channel, jurisdiction, seat count, tax exposure and budget before any further spend is committed.
- IT-Ops, Dubai office: Keep the wider license and laptop purchase paused until that review, treating the approved payment as covering only the immediate order. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Establish a defensible per-seat cost model for IT licensing and hardware that scales with headcount, rather than approving office equipment purchases case by case. (owner: @bonaventure-wong; horizon: quarter)
- Move toward OEM-preloaded business laptops as the default provisioning route so standalone Windows licensing spend falls away for new machines. (horizon: weeks)
- Settle a standing policy on which legal entity and jurisdiction software licenses are bought through, taking GST, audit treatment and staff location into account. (owner: @bonaventure-wong)

## Findings

- The reseller bulk route offers no price advantage: buying the same licenses per-machine directly from the Microsoft Store was quoted at about SGD 200 each, roughly the same as the reseller bulk price. The reseller's value is consolidation under the company Microsoft account, not cost.
- The claimed cost advantage of routing licenses through Singapore is only about 5-10 percent, conceded once the claim was challenged, and was not supported by any documented benchmark.
- Fifteen licenses were being ordered against roughly ten expected people, implying either surplus seats or an unstated plan for about twenty. (stated by @bonaventure-wong; confidence: medium)
- Business-grade laptops ship with Windows Pro OEM by default, and OEM licensing was described as considerably cheaper, so buying separate Windows licenses for new machines may be duplicative spend. (confidence: medium)
- The company operates a standing rule of three RFQs for every purchase, and Bonaventure applied it to software licensing as well as hardware in this call. (stated by @bonaventure-wong)
- The quoted figures were internally inconsistent in the call: about AED 600 per license and about 10,000 in total were cited alongside a loose reference to USD 3,000, without the seat count or currency being pinned down at the time. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Should Janus software licenses be purchased through the Singapore entity, and what GST, audit and accounting consequences does that create when the users are not based in Singapore? (raised by @bonaventure-wong)
- How many Microsoft license seats does the Dubai office actually need, given fifteen were ordered against roughly ten expected people? (raised by @bonaventure-wong)
- Which named IT-Ops person requested and owns this license purchase, given Fireflies recorded the entire requesting side as the Dubai conference-room account?

## Blockers

- Further Microsoft license and laptop procurement is frozen until the three-RFQ requirement is met and Bonaventure has run the face-to-face review. (owner: @bonaventure-wong)
- The quoted per-person cost of licenses and hardware exceeds the current budget line, so the next tranche cannot be approved as quoted. (owner: @bonaventure-wong)
- Speaker attribution for the Dubai conference room is unresolved, so the requesting and owning party on this approval cannot be named from the record.

## Tool mentions

- [[microsoft]] — license vendor; bulk order placed via an official reseller and assigned to the company Microsoft account
- [[microsoft-store]] — direct per-machine purchase channel compared against the reseller bulk price
- [[windows-pro]] — OS bundled by default on business-grade laptops; OEM preload explored to avoid separate license spend
- [[fireflies-ai]] — in-room assistant queried live during the call about attendance, and its summaries and action items described as feeding downstream work

## Topics

- microsoft-licensing
- procurement-approval
- three-rfq-rule
- cross-border-tax
- oem-laptops
- budget-control
- dubai-office-setup
- it-provisioning

## Related

- Person: [[bonaventure-wong]] — approver of the license payment and budget holder for the Dubai office fit-out
- Vendor: [[microsoft]] — license vendor; bulk order routed through an official reseller
- Person: [[euclid-wong]] — IT-Ops participant on the call; a likely but unconfirmed in-room requester
- Person: [[andrey-timokhov]] — IT-Ops participant on the call; a likely but unconfirmed in-room requester

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- jdg-cr02@janusd.com: Fireflies gives this name to more than one voice; currently `jdg-cr02`. 'jdg cr02 dxb office' is jdg-cr02, not jdg-cr02-dxb-office; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KNRPH10THK24MG9G5TYP00F4)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.8
- Rationale: Fetched and read the full 20-minute transcript directly (it is short enough to return inline). Both NOTE items are confirmed correct: (1) v5's withholding of individual attribution for 'jdg-cr02 DXB Office' is the honest reading - every in-room utterance including the quote presentation, the Singapore-pricing claim and the RFQ acceptance is attributed to the room device, and Euclid Wong/Andrey Timokhov cannot be distinguished from the transcript; leaving the requesting/owning party unnamed on a payment approval is accurate, not a parser failure. (2) The digest's own claim that two lines at 11:59-12:12 labelled 'Bonaventure Wong' are actually the Fireflies assistant is verified: those lines ('Based on the current participants only JDG CR02DXB office is in the meeting. Bonaventure is not listed as a current participant...') are a direct, mechanical answer to the room's 'Hey fireflies, is Bonaventure joining' query at 11:42-11:50, not something the real Bonaventure (who is heard starting substantive speech only from 14:01) would say about himself in the third person. v5 already disclosed this in digest_quality and excluded it from attribution - correct call, no repair needed. Main remaining issue is a duplicate decision page pair from an earlier parse.
- Transcript coverage: full
- Applied:
  - linked decisions/approve-dubai-microsoft-license-payment.md to sources/meetings/2026-04-09-dubai-office-microsoft-license-approval.md
  - linked decisions/hold-further-it-procurement-pending-three-rfq-review.md to sources/meetings/2026-04-09-dubai-office-microsoft-license-approval.md
  - linked vendors/microsoft.md to sources/meetings/2026-04-09-dubai-office-microsoft-license-approval.md
- Recommended knowledge updates:
  - link_only: decisions/approve-dubai-microsoft-license-payment (0.9)
  - archive_noise: decisions/approve-microsoft-license-payment-this-time (0.85)
  - link_only: decisions/hold-further-it-procurement-pending-three-rfq-review (0.9)
  - link_only: vendors/microsoft (0.85)
- Rejected noise:
  - finding: Already correctly excluded by the digest as office fit-out small talk with no durable operational consequence; confirming this call was right rather than a miss.
- Review required:
  - person_merge: Speaker identity behind 'jdg-cr02 DXB Office' - Cannot be resolved from the transcript; both Euclid Wong and Andrey Timokhov are on the participant list and either could be the requester. This leaves a real payment approval with an unnamed counterparty on the requesting side - needs a human to relabel the Fireflies recording or confirm directly which of the two was in the room before the four delegated RFQ/benchmark action items can be assigned to a named owner in a tracker.
