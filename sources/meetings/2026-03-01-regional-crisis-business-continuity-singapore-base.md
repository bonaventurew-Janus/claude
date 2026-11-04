---
type: source
source_type: meeting
title: Regional Crisis Business Continuity Call
slug: 2026-03-01-regional-crisis-business-continuity-singapore-base
created: 2026-03-01
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-bruck, theresa-wong, euclid-wong, rosa-wu]
duration_min: 15
fireflies_id: 01KJM2HE8M9TM2NYMD8R2TR4VE
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:17:40Z"
parser_version: 6
summary: "Bonaventure Wong convened an emergency 15-minute call after missile and drone strikes and interceptions hit Dubai (a missile at Jebel Ali port, plus incidents near the Fairmont, the Palm, City Walk and Burj Al Arab), following an Israeli strike that killed Iran's supreme leader and his entire senior"
topics: [business-continuity, regional-crisis, singapore-fallback, overseas-hiring, remote-work-security, client-prioritisation, onshore-offshore-compliance, cash-runway]
decisions: [singapore-as-crisis-continuity-base, prioritise-wonder-and-keppel-over-single-hotel-deal, keep-uae-client-engagement-offshore-until-local-ceo-hired]
action_items_count: 3
confidence_overall: medium
original_title: Emergency Meeting
people_review: pending
speaker_resolution: inferred
merged_speaker_ids: [Theresa Wong]
people_binding_sha: 96b1c755d61edf0f
meeting_qa_score: 0.9
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, other, person_merge"
meeting_qa_blocked_count: 3
meeting_qa_at: 2026-10-05T09:08:47Z
digest_body_sha: cd767bfafb55779a
---

# Regional Crisis Business Continuity Call

**Date:** 2026-03-01
**Attendees:** [[bonaventure-wong]], [[michael-bruck]], [[theresa-wong]], [[euclid-wong]], [[rosa-wu]]
**Duration:** 15 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KJM2HE8M9TM2NYMD8R2TR4VE)

---

## Summary

Bonaventure Wong convened an emergency 15-minute call after missile and drone strikes and interceptions hit Dubai (a missile at Jebel Ali port, plus incidents near the Fairmont, the Palm, City Walk and Burj Al Arab), following an Israeli strike that killed Iran's supreme leader and his entire senior leadership and left a leadership council in charge with the IRGC threatening retaliation. Michael Bruck gave the situational read from open sources (Wall Street Journal, Bloomberg) and Theresa Wong reported she has been running staff crisis check-ins since early morning; Bonaventure assessed the current munitions as low-altitude and aimed at the US base near Liwa / northern Saudi Arabia, mostly intercepted, with Dubai flight status to be confirmed at 3pm. His central point was that the real business risk is not physical presence but hiring: overseas C-suite recruitment is already slipping (one candidate delayed about two weeks) and relocations are unlikely in the near term. He set out a contingency that is explicitly not being executed yet — if the UAE situation deteriorates or recruitment stalls further, Singapore becomes the base for the C-suite and delivery, using the office, the bank account being opened and the investor putting in $5M, while the UK pursuit, the UAE legal entities and the UAE HR team all continue, with the C-suite returning to the UAE in roughly 60-90 days. He also reset commercial priorities to Wonder first and Keppel second on ARR grounds, deprioritised the single-hotel deal worth at most $150-200K, asked HR to rethink overseas and technical hiring for a remote-first fallback, and asked Euclid Wong and IT to secure code and business-system access for remote working. UAE onshore/offshore rules remain the binding constraint on the UAE client: the contract must sit with the UAE company and Janus cannot step in until a local CEO is hired, with roughly 30 days of room left. Michael endorsed Singapore as the continuity choice; no trigger threshold for actually pulling the switch was defined.

## Decisions

- [[singapore-as-crisis-continuity-base]] — Singapore is the single continuity base if the UAE deteriorates
- [[prioritise-wonder-and-keppel-over-single-hotel-deal]] — Wonder first, Keppel second; drop time spent on the single-hotel deal
- [[keep-uae-client-engagement-offshore-until-local-ceo-hired]] — Hold the UAE client at consultancy-only until a local CEO is in place (confidence: medium)

## Action items

- [ ] @euclid-wong Secure code and business-system access for remote working during the crisis (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The crisis contingency assumes technical staff work remotely or from Singapore instead of relocating to Dubai. The CEO flagged that Janus must not lose security or access to its code and business systems as a result.
  - Definition of done: Documented, confirmed secure remote access to code repositories and core business systems for staff working outside the Dubai office, with no loss of access and no weakening of controls.
  - Depends / related: Depends on Euclid Wong / IT-Ops; tied to the Singapore continuity decision and to the HR remote-hiring model for technical staff.
  - Owner reasoning: Direct delegation by name from the CEO, but spoken in the third person ('from Euclid and the IT') rather than addressed to him, and Euclid never speaks in the call, so acceptance was not confirmed on the record.
  - Parent task hint: Regional crisis business continuity plan (Singapore fallback)
  - Dedupe search terms: code access, remote access security, Euclid, business systems, business continuity
  - Evidence: jdg-cr02 DXB Office (Bonaventure Wong): Which means from Euclid and the IT to make sure we're secure
- [ ] @bonaventure-wong Brief overseas candidates on the Singapore Plan B in this week's interviews (due: 2026-03-02)
  - Why: One C-suite candidate has already slipped about two weeks and overseas hires are not expected to relocate to Dubai now. Candidates will ask about the situation, so a prepared Singapore answer keeps the pipeline alive.
  - Definition of done: All overseas interviews from 2026-03-02 are held or explicitly rescheduled, each candidate has received the Singapore temporary-base Plan B answer, and reactions or further delays are recorded.
  - Depends / related: Depends on the Singapore continuity decision and Singapore office/bank readiness; at risk if interviews are cancelled because of the security situation.
  - Owner reasoning: First-person commitment — Bonaventure runs the overseas interviews himself and said this is the top topic candidates will raise and that the answer must show a Plan B.
  - Parent task hint: C-suite overseas hiring pipeline
  - Related existing tasks: C-suite / overseas hiring pipeline
  - Dedupe search terms: overseas candidates, Singapore plan B, C-suite interviews, candidate messaging, relocation
  - Evidence: jdg-cr02 DXB Office (Bonaventure Wong): Just to re show we have a plan B and temporarily it might be Singapore at this time
- [ ] (speaker unconfirmed) Rework the overseas and technical hiring model for a remote-first contingency (raised by @bonaventure-wong; owner confidence: low)
  - Why: Overseas recruitment is stalling because candidates will not relocate during the crisis and one C-suite candidate has already delayed about two weeks. Relocation-dependent hiring puts the six-month plan at risk.
  - Definition of done: An agreed revised hiring approach for overseas and technical roles: which roles can be remote or Singapore-based, the candidate messaging on the UAE situation, and the resulting changes to offers and onboarding.
  - Depends / related: Owner to confirm — the CEO said 'the top of HR' without naming a person; Theresa Wong is the likely owner. Depends on CEO sign-off, the IT remote-security work, and the Singapore continuity decision.
  - Owner reasoning: The CEO addressed 'the top of HR' rather than naming a person. Theresa Wong is the HR lead on the roster and was on the call, so she is the most likely owner, but ownership was never explicitly accepted or assigned by name — confirm before treating this as assigned.
  - Parent task hint: janus-digital-hiring-plan
  - Related existing tasks: janus-digital-hiring-plan
  - Dedupe search terms: overseas hiring, remote hiring, technical hiring, candidate messaging, relocation
  - Evidence: jdg-cr02 DXB Office (Bonaventure Wong): We need to rethink about that at the top of HR and how we're hiring overseas.

## 🎯 This week

- @bonaventure-wong Confirm at 3pm whether Dubai flights and airspace stay on schedule before making any movement decisions; changes are expected from 3pm onwards.
- @bonaventure-wong Watch whether tomorrow's overseas interviews are cancelled and treat this week as the test of whether the hiring pipeline holds.
- Theresa Wong: Continue crisis check-ins with staff across Dubai, including people living near affected areas such as the airport and the marina. (speaker unconfirmed)

## 🏔️ Long horizon

- Stand up Singapore as the operating base if the contingency is triggered: get the C-suite on the ground, hire locally, run delivery from there, and close the Singapore client. (owner: @bonaventure-wong; horizon: quarter)
- Bring the C-suite back to the UAE once the situation stabilises, expected in roughly 60 to 90 days, with the UAE entities and HR team kept operating throughout. (owner: @bonaventure-wong; horizon: quarter)
- Continue the UK expansion and the Singapore investor process ($5M) regardless of how the UAE situation develops. (owner: @bonaventure-wong; horizon: quarter)
- Hold the six-month plan despite the crisis, managing monthly burn and cash flow while investors come in — the crisis is explicitly not allowed to move the target. (owner: @bonaventure-wong; horizon: quarter)
- Fall back to a distributed remote operating model — the Covid playbook — if people disperse and the UAE drops out of the footprint entirely. (owner: @bonaventure-wong)

## Findings

- A missile struck Jebel Ali port, with further strikes or interceptions near the Fairmont, the Palm, City Walk (where one landed) and behind Burj Al Arab; corroborated by Wall Street Journal and Bloomberg coverage and by staff living in Marina, the Springs and near the airport. (stated by @michael-bruck)
- Iran's supreme leader and his entire senior leadership were killed in an Israeli strike on a compound the previous day; Iran confirmed it, installed a leadership council rather than a single successor, and the IRGC is threatening retaliation. (stated by @michael-bruck)
- The munitions reaching the UAE are low-altitude missiles and drones aimed at the US base to the south near the Liwa area and northern Saudi Arabia, and most are being intercepted; Dubai flights remain on schedule with any change expected from 3pm. (stated by @bonaventure-wong; confidence: medium)
- Overseas recruitment is already slipping: one C-suite candidate running a costing project as part of her evaluation has delayed by about two weeks, and overseas hires generally are not expected to relocate to the UAE right now. (stated by @bonaventure-wong)
- The single-hotel opportunity is worth at most $150-200K and has not reached the next stage, making it the lowest-value item in the pipeline relative to the senior resource it consumes; Wonder by contrast needs only a meeting and a proposal, and Keppel delivers good ARR. (stated by @bonaventure-wong; confidence: medium)
- Singapore is already operationally ready as a fallback rather than a plan on paper: an office is available, a bank account is being opened, an investor is putting in $5M, and there is a client to serve there — which is precisely why it is the only destination considered. (stated by @bonaventure-wong)
- UAE onshore/offshore rules mean the UAE client contract must sit with the UAE company and be staffed by UAE-company people; if Janus steps in directly it would be deemed to have served onshore illegally, so the engagement stays consultancy-only until a local CEO is hired, with roughly 30 days of room left. (stated by @bonaventure-wong)

## Open questions

- Will Iran retaliate against the United States, and does the conflict escalate or de-escalate from here? (speaker unconfirmed)
- Can a UAE-based CEO be hired within the remaining ~30 days so that Janus can serve the UAE client without breaching onshore/offshore rules? (raised by @bonaventure-wong)

## Blockers

- Overseas recruitment is stalling because candidates will not relocate to the UAE during the crisis, delaying the C-suite build-out — one candidate has already slipped about two weeks. (blocks: [[janus-digital-hiring-plan]]; owner: @bonaventure-wong)
- UAE onshore/offshore regulations block Janus from serving the UAE client directly until a UAE-based CEO is hired; the contract and staffing must remain with the UAE company. (owner: @bonaventure-wong)

## Topics

- business-continuity
- regional-crisis
- singapore-fallback
- overseas-hiring
- remote-work-security
- client-prioritisation
- onshore-offshore-compliance
- cash-runway

## Related

- Project: [[janus-digital-singapore]] — Singapore named as the single continuity base for the C-suite and delivery
- Project: [[singapore-entity-setup]] — office available and bank account opening cited as proof Singapore is already ready
- Project: [[uk-market-entry]] — UK pursuit explicitly continues regardless of the UAE situation
- Project: [[wonder-shopping-malls]] — named top-priority client because it needs the least resource to close
- Project: [[keppel-key-account]] — named second priority on ARR grounds
- Project: [[janus-digital-hiring-plan]] — overseas and technical hiring model to be reworked for remote/non-relocation
- Vendor: [[wonder]] — top-priority client for the constrained period
- Vendor: [[keppel]] — second-priority client, good ARR
- Person: [[euclid-wong]] — named as owner of IT security and code access for remote work; did not speak
- Concept candidate: Uae Onshore Offshore Restriction — defined in the transcript as the rule preventing Janus from serving the UAE client directly without a UAE-based CEO
- Decision: [[retain-uae-entity-and-revisit-in-a-year]] — UAE legal entities explicitly kept operating under the continuity plan

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Theresa Wong: Fireflies gives this name to more than one voice; currently `theresa-wong`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Unattributed until confirmed: 1 in action items, 1 in open questions, 2 in this week

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KJM2HE8M9TM2NYMD8R2TR4VE)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.9
- Rationale: The parser_version 5 reparse is thorough and well-evidenced: all three decisions, both open questions, the promoted lesson, and the linked projects/vendors already exist correctly in the vault, sourced from this meeting. The three verification targets (ASR garble resolution, CEO speech attribution, lesson promotion) all check out against the transcript. Revise only for small housekeeping: a stale duplicate attendee slug, a mismatched decision backlink, an overlapping lesson pair, and two open questions that are ~7 months stale and likely overtaken by a later decision.
- Transcript coverage: full
- Review required:
  - person_merge: sources/meetings/2026-03-01-regional-crisis-business-continuity-singapore-base.md (frontmatter attendees) - Frontmatter attendees list includes both 'rosa-wong' and 'rosa-wu' as separate people. 'rosa-wong' was already merged into rosa-wu (see _archive/merged-people/rosa-wong.md, and 'rosa-wong' is listed as an alias on people/rosa-wu.md). The attendee list should read just rosa-wu; this is stale duplication left over from before the merge, not a new identity to resolve.
  - ambiguous_source: decisions/retain-uae-entity-and-revisit-in-a-year.md - The meeting note's Related section links this decision as 'UAE legal entities explicitly kept operating under the continuity plan', but the decision page itself is sourced only from a much later meeting (2026-09-01-cto-update-singapore-poc-bim-strategy, audience ceo-only) about a distinct strategic choice ('revisit UAE entity in a year' made 6 months later). The decision page's own sources field does not include this 2026-03-01 meeting, so the backlink is one-directional and the topical match may be a parser mismatch rather than a real relation. A human should confirm whether this wikilink belongs or should be removed.
  - other: questions/will-iran-retaliate-against-the-united-states-and-does-the-conflict-esca.md and questions/can-a-uae-based-ceo-be-hired-within-the-remaining-30-days-so-that-janus.md - Both questions are still marked status: open but are now ~7 months stale (raised 2026-03-01; today is 2026-09-25). A later decision, decisions/pause-uae-market.md (created 2026-04-08, 'Pause the UAE market and shift capital allocation to Singapore'), likely overtakes both — the Iran-escalation trigger and the 30-day UAE-CEO hiring window this crisis meeting hinged on. No source in the vault explicitly answers either question, so they should not be auto-closed, but they are good candidates for a status check or closure in a later high-confidence pass.
