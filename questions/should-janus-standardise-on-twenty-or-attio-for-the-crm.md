---
type: question
title: Should Janus standardise on Twenty or Attio for the CRM?
slug: should-janus-standardise-on-twenty-or-attio-for-the-crm
created: 2026-06-11
updated: 2026-11-26
status: resolved
answered_at: 2026-12-11
resolved_at: 2026-12-11
resolved_by: bonaventure-wong
answer_confidence: high
audience: department
captured_at: "2026-09-27T13:17:29.216282+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon, sources/meetings/2026-06-11-meeting-discussion-with-jon.md, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-08-24-crm-rollout-marketing-priority-reset]
related: [2026-06-11-meeting-discussion-with-jon, twenty, attio, salesforce, twenty-crm-over-salesforce, no-new-crm-licences-until-capture-proves-value, crm-selection, marketing-crm-selection, defer-crm-selection]
updated: 2026-12-11
---

# Should Janus standardise on Twenty or Attio for the CRM?

## Context

Salesforce has been rejected. Twenty is fully open source with a repository Jehad has reviewed and rates good, and Janus has spoken to a co-founder; Attio is the other shortlisted product and its demo has not yet happened. Both support running headless for agent access as well as with a full GUI. The CRM is a system of record that the memory layer and agent stack must integrate with for years, and the open-source-versus-hosted choice determines how much Janus can extend it and how much build-versus-buy leverage it actually gets.

## Why This Matters

The CRM is a system of record that the memory layer and agent stack must integrate with for years, and the open-source-versus-hosted choice determines how much Janus can extend it and how much build-versus-buy leverage it actually gets.

## Evidence

> jdg-cr02 DXB Office [55:18]: And the other one is ato, which we're getting a demo of it as well.

## Expected Answer

A written vendor comparison and selection decision covering headless/agent interface depth, code and repository quality, extensibility, hosting cost and integration with the knowledge base.

## Answer

**Resolved 2026-12-11: Twenty. The curator confirmed that the CRM in production is Twenty and that Attio was dropped.** No meeting source records the close-out itself, so the confirmation is the provenance. The supporting evidence below was gathered before that confirmation.

- **What the vault shows.** On 2026-06-11 the choice was Twenty vs Attio, with Salesforce already rejected and the Attio demo still to run. Attio does not appear in any later meeting source (last mention 2026-06-11), and no source records its demo or a written comparison. The decision page [[twenty-crm-over-salesforce]] records Twenty as selected from that same single meeting.
- **A CRM is live by August (confirmed as Twenty).** In `2026-08-24-crm-rollout-marketing-priority-reset` the CRM holds about 121 accounts and nine opportunities, and has per-seat licences. The transcript calls it only "the CRM". The vault links it to [[twenty]] by inference, and the mention of open-source platform development on some seats is consistent with that but does not prove it.
- **The question has moved on.** The group froze new licences until automatic capture works ([[no-new-crm-licences-until-capture-proves-value]]) and expects the CRM to be replaced eventually by a bespoke Janus platform. So "standardise" is no longer the live issue. The live issue is whether the current CRM earns its seats.
- **Attribution caveat.** [[twenty-crm-over-salesforce]] names `michael-dxb-office` as decider. That label comes from a shared Dubai office Fireflies account, so it is not a reliable who-said-what under the vault's attribution rule. Treat the selection as a group conclusion of the 2026-06-11 meeting.

## Sources

- [[2026-06-11-meeting-discussion-with-jon]]
- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]] (2026-06-11): raised again
- [[2026-08-24-crm-rollout-marketing-priority-reset]] (2026-08-24): a CRM is live; licence expansion frozen
