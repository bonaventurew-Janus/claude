---
type: project
title: Crm Selection
slug: crm-selection
created: 2026-04-27
updated: 2026-09-30
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-04-27-marketing-ceo-go-to-market-sync, 2026-06-11-ai-native-stack-intro-jono-austin, sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md]
related: [2026-04-27-ceo-ai-native-iso-strategy]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-30
stub_fill_body_sha: 353cd391485facd1
---

# Crm Selection

## Goal

Run a CRM vendor evaluation — HubSpot, Pipedrive, Salesforce and Monday.com among [[andrew-soane]]'s six candidates — under the new ISO procurement rule of three comparable quotes against one written brief, with a functional pass before a commercial pass, to decide whether and which CRM becomes Janus's system of record for accounts, decision-makers and engagement history.

## Key decisions

- hold-crm-vendor-process-pending-ceo-marketing-session — the vendor process was held for a week, to be resolved in a two-person Dubai sit-down between [[bonaventure-wong]] and [[andrew-soane]] the following Monday, deliberately excluding [[michael-bruck]].
- Earlier context: [[defer-crm-selection]] (2025-12-11) — Janus had previously decided not to onboard any CRM until the certification and ecosystem-partner funnels existed; this April evaluation is the reopening of that question.
- Likely continuation: reject-salesforce-for-marketing-crm (2026-06-11) — Salesforce was later ruled out and the shortlist narrowed to Twenty and Attio under the separate [[marketing-crm-selection]] project stub. No source directly confirms this is the same thread as the six-vendor list evaluated here, but the timing, ownership and subject match closely.

## Status

- As of 2026-04-27, paused. [[andrew-soane]] argued for a CRM as a single source of truth across accounts, decision-makers and engagement history, with six candidate vendors ready for a Claude-assisted shortlist. [[bonaventure-wong]] argued instead that Janus's own AI-native stack ([[slack]] as hub, [[fireflies]] as capture, internal agents auto-updating whatever system of record is chosen) should be the source of truth, and called [[hubspot]] and [[pipedrive]] functionally awkward. They agreed to hold the vendor process for a week and settle direction in a two-person Dubai session, explicitly excluding Michael Bruck to avoid scope expansion. This directly depends on the parallel [[iso-automation]] repository-of-truth project, which Bonaventure treated as the precondition for deciding whether a CRM is needed at all.
- By 2026-06-11, a CRM selection thread resumed under the separate [[marketing-crm-selection]] project stub: [[salesforce]] was rejected outright, and twenty-crm (open-source, headless-capable) was shortlisted against [[attio]]. Neither HubSpot, Pipedrive nor Monday.com reappear in that later decision — no source confirms whether they were formally eliminated or simply lost momentum during the week-long hold.

## Open questions

- No source confirms what was decided in the two-person Dubai session itself.
- Whether [[marketing-crm-selection]] is the direct continuation of this evaluation or a fresh, separate CRM decision process — flagged for curator confirmation.

## Related projects

- [[marketing-crm-selection]] — later (2026-06-11 onward) CRM vendor selection thread (Salesforce rejected, Twenty vs. Attio shortlisted); very likely the continuation of this same evaluation once the week's hold resolved, but not confirmed by a shared source — recommend curator review for a possible merge.
- [[iso-automation]] — the repository-of-truth project this decision explicitly depends on.

## Sources

(Auto-populated by `backlink-sources-to-entities.py`.)
- [[sources/meetings/2026-04-27-marketing-ceo-go-to-market-sync|2026-04-27-marketing-ceo-go-to-market-sync]] — `sources/meetings/2026-04-27-marketing-ceo-go-to-market-sync.md`
- [[sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin|2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`

---

_Stub created from meeting [[2026-04-27-marketing-ceo-go-to-market-sync]] on 2026-04-27._
_Mention context:_ six-vendor CRM evaluation debated and paused for a week
