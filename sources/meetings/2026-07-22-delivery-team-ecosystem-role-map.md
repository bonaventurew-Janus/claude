---
type: source
source_type: meeting
title: Delivery Team Ecosystem Role Map — 22 Jul 2026
slug: 2026-07-22-delivery-team-ecosystem-role-map
created: 2026-07-22
recorded_at: "2026-07-22T10:05:00Z"
captured_by: bonaventure-wong
attendees: [lysander-liu, rosa-wu, spike-zhao]
duration_min: 14
fireflies_id: 01KY4MMAX2HPC7VD80X4Y6B0KR
fireflies_url: "https://app.fireflies.ai/view/01KY4MMAX2HPC7VD80X4Y6B0KR"
audience: department
departments: [office-of-ceo, pm]
dept_scope: [office-of-ceo, pm]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:08Z"
parser_version: 6
page_layout: 2
summary: "Lysander Liu walked Rosa Wu through the delivery role ecosystem map he is building, layer by layer, with Spike Zhao joining to answer modelling questions"
topics: [delivery role ecosystem map, platform delivery team, global delivery experts, ppre placement, sister company boundary, bim modelling outsourcing, revit family library standard, vendor terminology]
decisions: [platform-delivery-team-defined-by-function, ppre-on-its-own-row-keep-the-name, modelling-stays-inside-the-center-company-for-now, rename-third-party-block-to-vendor]
action_items_count: 3
confidence_overall: medium
original_title: "Delivery Team Collaboration Jul 22, 02:06 PM"
people_review: clear
speaker_resolution: labelled
people_binding_sha: 2e81d6819bfada7d
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_version: 1
meeting_qa_score: 0.9
meeting_qa_status: pass
digest_body_sha: 8e62e91873957493
---

# Delivery Team Ecosystem Role Map — 22 Jul 2026

**Source:** Fireflies recording, 14 minutes, with [[lysander-liu|Lysander Liu]], [[rosa-wu|Rosa Wu]] and [[spike-zhao|Spike Zhao]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Lysander Liu walked Rosa Wu through the delivery role ecosystem map he is building, layer by layer, with Spike Zhao joining to answer modelling questions. The customer side keeps its previously agreed categories: end users, the customer's own duty and staff team, specialist professionals such as HVAC and extra-low-voltage, and the customer IT department. The middle layer was fixed as a single Platform Delivery Team - PM, Digitalization Engineer, SDC and a training team - defined by function rather than by who employs the people, sitting above a Global Delivery expert pool that backs PM, DE, SDC and PPRE and carries project knowledge and issue response. Rosa ruled market out of the map, and PPRE was pulled onto its own row after she flagged it may report under the CTO in future; the group kept the label 'PPRE' rather than renaming it 'infrastructure' so everyone works from a shared understanding first. Modelling was deliberately parked inside the center/sister-company block as an optional, dotted item rather than released to third parties, because output from that team is guaranteed usable and can be forced to comply with a client's alternative standard - Lysander recounted a failed outsourced-modelling attempt two years ago at Xincheng and attributed it to Janus's own incomplete standard and part-time staffing rather than vendor skill, while Spike confirmed the current requirement on external modellers is mostly family-library conformance with no programming involved. The last decision was terminology: because Emma McCall found 'third party' confusing, since Janus uses it for equipment and system vendor interfaces while others hear outsourced subcontractor, that block becomes 'Vendor'. Lysander closed by committing to draw the agreed map and post it in the collaboration space, with Rosa to review it for anything he missed; the permanent home of modelling and the PPRE reporting line were both left open.

## Decisions and directions

- **Delivery layer is one Platform Delivery Team defined by function, not employer.** The middle layer of the ecosystem map is a single Platform Delivery Team made up of PM, Digitalization Engineer, SDC and a training team, regardless of whether those people are employed by the customer or a third party. See [[platform-delivery-team-defined-by-function]].
- **PPRE moves to its own row and keeps the PPRE label.** PPRE is separated out of the Global Delivery expert block onto its own row in the map, and keeps the name 'PPRE' rather than being renamed 'infrastructure'. See [[ppre-on-its-own-row-keep-the-name]].
- **Modelling stays inside the center/sister company for now, marked optional.** The modelling function is kept inside the center/sister-company block as a dotted, optional item for now instead of being moved to outsourcing or the third-party block. See [[modelling-stays-inside-the-center-company-for-now]].
- **The 'third party' block is renamed 'Vendor'.** The block covering equipment and system suppliers that interface with the platform is renamed from 'third party' to 'Vendor'. See [[rename-third-party-block-to-vendor]].

## This week

- [ ] **Draw the delivery role ecosystem map and post it in the collaboration space.** The whole session was verbal map-building; without a drawn artefact the agreed layer structure, the PPRE separation and the Vendor rename exist only in this conversation, and downstream work on role definitions and training paths needs a single reference picture. Owner: [[lysander-liu|Lysander Liu]].
- [ ] **Send the Revit plugin family-library requirements to Rosa Wu's team.** Rosa cannot judge whether external or branch modellers need Janus-provided training until she can see what the family-library requirement actually contains, and the library package is the artefact that would be handed to any third-party modeller. Owner: [[spike-zhao|Spike Zhao]] (not certain).
- [ ] **Decide whether third-party modellers need Janus-provided training.** Spike said the requirement is mostly family-library conformance with no programming involved, so an experienced Revit user may only need the written standard; if any plugin operations are unusual, training has to be built and scheduled before any third-party or branch modelling work starts. Owner: [[rosa-wu|Rosa Wu]].
- **Work from the agreed ecosystem structure.** Functional Platform Delivery Team, Global Delivery expert pool, separated PPRE row, modelling parked in the center/sister company, Vendor block - until the drawn map is circulated. Owner: the team.
- Review the map from her own angle and raise any layer, role or boundary Lysander has not accounted for. Owner: [[rosa-wu|Rosa Wu]].

## Longer horizon

- Modelling capability is eventually pushed outward to third parties, branch offices or other locations once the modelling standard and family library prove reliable enough to control quality remotely. Owner: [[lysander-liu|Lysander Liu]].
- **The sister/center-company block is treated as extensible.** The same structure can later be derived into other companies rather than being a single fixed entity. Owner: [[rosa-wu|Rosa Wu]].
- Reconciling the standard the Janus platform supports with the standards used in each region, and the platform's inability to bridge between them, is a long-term problem the team must solve before modelling can be fully externalised. Owner: [[lysander-liu|Lysander Liu]].

## Context

- The requirement Janus places on external modellers is mostly conformance to the Janus family library, with only a small skill component and nothing resembling programming; an experienced Revit user needs to internalise the library and standard, not learn a new discipline. (Spike Zhao, not certain)
- The outsourced modelling attempt two years ago at Xincheng failed not because the external people could not use Revit, but because Janus's own modelling standard was incomplete and the modellers were doing the work part-time alongside other duties. (Lysander Liu)
- A maintained modelling standard that is kept updated, plus a component/family library, now exists and is held by Zhang Xin, which makes third-party or branch-office modelling viable in principle for the first time. (Lysander Liu, not certain)
- **The term 'third party' carries two meanings inside Janus.** To the delivery team it means third-party equipment and system vendor interfaces, while to colleagues outside that context it means an outsourced subcontractor Janus hires - a collision that already confused Emma McCall. (Rosa Wu)
- The center/sister-company product layer is not meant to be visible to anyone outside Janus, but it has direct working channels into the delivery teams. (Rosa Wu, not certain)
- Lysander coached Spike mid-meeting that answering from instinct without first understanding what the questioner is trying to establish is the failure mode, and that saying 'I cannot answer that right now' is a good response. (Lysander Liu, not certain)

## Open questions

- Where should the modelling function permanently sit - inside the center/sister company, as an outsourcing line, or in the third-party (Vendor) block? (Lysander Liu)
- Will the PPRE role report under the CTO rather than inside the delivery organisation, and does that move it off the delivery role map? (Rosa Wu)

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01KY4MMAX2HPC7VD80X4Y6B0KR).

## Related

- Concept candidate: Platform Delivery Team — defined in this meeting as the PM, DE, SDC and training layer that delivers the platform regardless of whether the people are employed by the customer or a partner
- Concept candidate: Global Delivery Expert Pool — defined as the layer carrying project-role knowledge and issue response, backing PM, DE, SDC and PPRE
- Person: [[emma-mccall]] — cited as the colleague who found the term 'third party' confusing, which triggered the rename to Vendor
- Vendor: [[revit]] — the modelling tool external modellers must use, constrained to the Janus family library

## Tool mentions

- [[revit]] — BIM tool external modellers use; they must build with the Janus family library inside the Janus plugin rather than their own objects

## Meeting QA Enrichment
- Status: pass
- Quality score: 0.9
- Rationale: The meeting note, decisions, findings, action items, open questions and the promoted lesson all check out against the raw Mandarin/English transcript line-by-line; the four decision pages and both open-question pages already exist with correct sources, and the promoted lesson (outsourcing-fails-on-missing-internal-standards) is well-formed and not a duplicate. The only material gap is a pre-existing person-identity tangle around 'Spike Zhao' that the parser correctly declined to resolve on its own; it is routed to review_required rather than silently applied.
- Transcript coverage: full
- Applied:
  - linked lessons/outsourcing-fails-on-missing-internal-standards.md to sources/meetings/2026-07-22-delivery-team-ecosystem-role-map.md
- Recommended knowledge updates:
  - link_only: lessons/outsourcing-fails-on-missing-internal-standards (0.95)
  - defer_review: people/spike-zhao (0.4)
- Review required:
  - person_merge: people/spike-zhao.md, people/spike.md, people/spike-z.md - Three internal-person pages plausibly describe the same individual (Spike Zhao / spikez@janusd.com / Deployment Engineer on Platform Delivery), and this meeting's transcript adds circumstantial evidence that 'Zhang Xin' (张鑫), the named holder of the modelling standard and family library, is also this same person (Lysander asks Zhang Xin the modelling-standard question at 07:16-08:25; Spike Zhao answers it starting 09:00). No transcript line confirms the Zhang Xin / Spike Zhao identity directly, and the three person pages have never been reconciled. A human or a dedicated identity-resolution pass should confirm whether these are 1, 2, or 3 distinct people before further enrichment is applied to any of them.
