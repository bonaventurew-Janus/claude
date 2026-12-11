---
type: question
title: Where is the boundary between the CRM as an interaction log and the Prime Radian
slug: where-is-the-boundary-between-the-crm-as-an-interaction-log-and-the-prim
created: 2026-07-27
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-25T08:21:09.363154+00:00"
captured_by: bonaventure-wong
raised_by:
sources: [2026-07-27-ceo-day-prime-radiant-keppel-hr-website]
related: [keppel, claude]
people_review: pending
---

# Where is the boundary between the CRM as an interaction log and the Prime Radiant as the store of understanding, once a prospect converts into a delivery project?

## Context

Keppel is moving from pre-sales into delivery with Joyce as the point of contact and her emails flowing into the CRM. Bonaventure's position is that the CRM is only a log and Claude does a better job, while Michael's is that the CRM's facts must still be ingested and turned into understanding. Neither position resolved where the handover sits. It determines what Joyce actually has to operate, whether the CRM is retained at all, and where the onboarding portal Steve is being asked to build hands off to the delivery record. Getting it wrong duplicates client history across three systems with no single source of truth.

## Why This Matters

It determines what Joyce actually has to operate, whether the CRM is retained at all, and where the onboarding portal Steve is being asked to build hands off to the delivery record. Getting it wrong duplicates client history across three systems with no single source of truth.

## Evidence

> Speaker 1 [33:58]: where's the boundary between the CRM which tracks all the customer interactions and when it goes into project mode

## Expected Answer

A short architecture decision naming which system owns pre-sales interactions, which owns delivery, and what crosses the boundary.

## Answer

Partial (2026-11-26): The split by content type is set: context, rationale, findings and open questions stay in Prime Radiant and are not copied into the CRM or Monday.com, which hold facts and task state only (2026-07-27). The CRM is the single source of truth for client data (2026-06-24), and CRM licence expansion is frozen until automatic capture proves value (2026-08-24). Still missing: which system owns pre-sales and which owns delivery, and what crosses when a prospect converts.

Evidence: [[prime-radiant-canonical-store-of-reasoning]], [[crm-as-single-source-of-truth-for-client-data]], [[prime-radiant-and-monday-system-of-record-split]], [[no-new-crm-licences-until-capture-proves-value]]

## Sources

- [[2026-07-27-ceo-day-prime-radiant-keppel-hr-website]]
