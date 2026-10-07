---
type: source
source_type: meeting
title: Delivery Team Ecosystem Role Map
slug: 2026-07-22-delivery-team-ecosystem-role-map
created: 2026-07-22
captured_by: bonaventure-wong
attendees: [lysander-liu, rosa-wu, spike-zhao]
duration_min: 14
fireflies_id: 01KY4MMAX2HPC7VD80X4Y6B0KR
audience: department
departments: [pm, office-of-ceo]
dept_scope: [pm, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-07T01:23:42Z"
parser_version: 5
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
digest_body_sha: e98818f2820ba102
---

# Delivery Team Ecosystem Role Map

**Date:** 2026-07-22
**Attendees:** [[lysander-liu]], [[rosa-wu]], [[spike-zhao]]
**Duration:** 14 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KY4MMAX2HPC7VD80X4Y6B0KR)

---

## Summary

Lysander Liu walked Rosa Wu through the delivery role ecosystem map he is building, layer by layer, with Spike Zhao joining to answer modelling questions. The customer side keeps its previously agreed categories: end users, the customer's own duty and staff team, specialist professionals such as HVAC and extra-low-voltage, and the customer IT department. The middle layer was fixed as a single Platform Delivery Team - PM, Digitalization Engineer, SDC and a training team - defined by function rather than by who employs the people, sitting above a Global Delivery expert pool that backs PM, DE, SDC and PPRE and carries project knowledge and issue response. Rosa ruled market out of the map, and PPRE was pulled onto its own row after she flagged it may report under the CTO in future; the group kept the label 'PPRE' rather than renaming it 'infrastructure' so everyone works from a shared understanding first. Modelling was deliberately parked inside the center/sister-company block as an optional, dotted item rather than released to third parties, because output from that team is guaranteed usable and can be forced to comply with a client's alternative standard - Lysander recounted a failed outsourced-modelling attempt two years ago at Xincheng and attributed it to Janus's own incomplete standard and part-time staffing rather than vendor skill, while Spike confirmed the current requirement on external modellers is mostly family-library conformance with no programming involved. The last decision was terminology: because Emma McCall found 'third party' confusing, since Janus uses it for equipment and system vendor interfaces while others hear outsourced subcontractor, that block becomes 'Vendor'. Lysander closed by committing to draw the agreed map and post it in the collaboration space, with Rosa to review it for anything he missed; the permanent home of modelling and the PPRE reporting line were both left open.

## Decisions

- [[platform-delivery-team-defined-by-function]] — Delivery layer is one Platform Delivery Team defined by function, not employer
- [[ppre-on-its-own-row-keep-the-name]] — PPRE moves to its own row and keeps the PPRE label
- [[modelling-stays-inside-the-center-company-for-now]] — Modelling stays inside the center/sister company for now, marked optional
- [[rename-third-party-block-to-vendor]] — The 'third party' block is renamed 'Vendor'

## Action items

- [ ] @lysander-liu Draw the delivery role ecosystem map and post it in the collaboration space
  - Why: The delivery role ecosystem was agreed verbally in the 22 July session with Rosa Wu. The drawn map is the artefact that carries the agreed layers, the separated PPRE row and the Vendor rename into the role-definition and training work.
  - Definition of done: Diagram of the delivery role ecosystem posted in the collaboration space, reflecting the customer layers, Platform Delivery Team, Global Delivery expert pool, PPRE as its own row, center/sister company and the Vendor block.
  - Depends / related: Depends on Rosa Wu's agreement to the layer structure and on the decision to rename the third-party block to Vendor.
  - Owner reasoning: First-person commitment: Lysander is the author of the map, proposed every layer in this session, and said he would draw it and place it in the collaboration space once Rosa agreed.
  - Parent task hint: Platform delivery role definitions
  - Related existing tasks: Platform delivery role ecosystem map
  - Dedupe search terms: delivery role ecosystem map, platform delivery team, PPRE, Lysander Liu, collaboration space
  - Evidence: Lysander Liu: I'll draw a diagram and put it in the collaboration space.
- [ ] @spike-zhao Send the Revit plugin family-library requirements to Rosa Wu's team (raised by @rosa-wu; owner confidence: medium)
  - Why: Rosa needs the family-library package to decide whether third-party modellers can work from written requirements alone or need training. It is also the artefact handed to any external modelling supplier.
  - Definition of done: Family-library catalogue for the Janus Revit plugin, plus the must-use requirement, delivered to Rosa Wu's team.
  - Depends / related: Depends on Spike Zhao's catalogued libraries and the Janus Revit plugin; feeds Rosa Wu's training assessment.
  - Owner reasoning: Spike is the person who catalogued the plugin's family libraries and who answers every question about them, so the send is his; the sentence is split across two transcript lines and Fireflies attributed the second half ('I will send them to you') to Rosa, so the attribution is inferred from content rather than from clean speaker labels.
  - Parent task hint: Third-party BIM modelling enablement
  - Dedupe search terms: family library, Revit plugin, modelling standard, Spike Zhao, Rosa Wu
  - Evidence: Spike Zhao: I have catalogued the family libraries in our plugin; I will send them to you.
- [ ] @rosa-wu Decide whether third-party modellers need Janus-provided training
  - Why: Spike confirmed the requirement on external modellers is mostly family-library conformance with no programming. If that holds, sending the requirement is enough; if plugin operations are special, training must be built before external modelling starts.
  - Definition of done: Recorded decision on whether external modellers get the requirement document only or a Janus training package, with training scheduled if needed.
  - Depends / related: Depends on Spike Zhao sending the family-library package and on the modelling standard held by Zhang Xin.
  - Owner reasoning: First-person commitment: Rosa stated she wants to assess this, set out the decision rule herself (library-level requirement means sending the document is enough; special plugin operations mean scheduling training), and owns the training question for delivery roles.
  - Parent task hint: Third-party BIM modelling enablement
  - Related existing tasks: Third-party BIM modelling enablement
  - Dedupe search terms: modeller training, family library, Revit, third-party modelling, Rosa Wu
  - Evidence: Rosa Wu: What I want to assess is whether we also need to provide this part of the training.

## 🎯 This week

- @team Work from the agreed ecosystem structure - functional Platform Delivery Team, Global Delivery expert pool, separated PPRE row, modelling parked in the center/sister company, Vendor block - until the drawn map is circulated. (raised by @lysander-liu)
- @rosa-wu Review the map from her own angle and raise any layer, role or boundary Lysander has not accounted for. (raised by @lysander-liu)

## 🏔️ Long horizon

- Modelling capability is eventually pushed outward to third parties, branch offices or other locations once the modelling standard and family library prove reliable enough to control quality remotely. (owner: @lysander-liu)
- The sister/center-company block is treated as extensible - the same structure can later be derived into other companies rather than being a single fixed entity. (owner: @rosa-wu)
- Reconciling the standard the Janus platform supports with the standards used in each region, and the platform's inability to bridge between them, is a long-term problem the team must solve before modelling can be fully externalised. (owner: @lysander-liu)

## Findings

- The requirement Janus places on external modellers is mostly conformance to the Janus family library, with only a small skill component and nothing resembling programming; an experienced Revit user needs to internalise the library and standard, not learn a new discipline. (stated by @spike-zhao; confidence: medium)
- The outsourced modelling attempt two years ago at Xincheng failed not because the external people could not use Revit, but because Janus's own modelling standard was incomplete and the modellers were doing the work part-time alongside other duties. (stated by @lysander-liu)
- A maintained modelling standard that is kept updated, plus a component/family library, now exists and is held by Zhang Xin, which makes third-party or branch-office modelling viable in principle for the first time. (stated by @lysander-liu; confidence: medium)
- The term 'third party' carries two meanings inside Janus: to the delivery team it means third-party equipment and system vendor interfaces, while to colleagues outside that context it means an outsourced subcontractor Janus hires - a collision that already confused Emma McCall. (stated by @rosa-wu)
- The center/sister-company product layer is not meant to be visible to anyone outside Janus, but it has direct working channels into the delivery teams. (stated by @rosa-wu; confidence: medium)
- Lysander coached Spike mid-meeting that answering from instinct without first understanding what the questioner is trying to establish is the failure mode, and that saying 'I cannot answer that right now' is a good response. (stated by @lysander-liu; confidence: medium)

## Open questions

- Where should the modelling function permanently sit - inside the center/sister company, as an outsourcing line, or in the third-party (Vendor) block? (raised by @lysander-liu)
- Will the PPRE role report under the CTO rather than inside the delivery organisation, and does that move it off the delivery role map? (raised by @rosa-wu)

## Tool mentions

- [[revit]] — BIM tool external modellers use; they must build with the Janus family library inside the Janus plugin rather than their own objects

## Topics

- delivery role ecosystem map
- platform delivery team
- global delivery experts
- ppre placement
- sister company boundary
- bim modelling outsourcing
- revit family library standard
- vendor terminology

## Related

- Concept candidate: Platform Delivery Team — defined in this meeting as the PM, DE, SDC and training layer that delivers the platform regardless of whether the people are employed by the customer or a partner
- Concept candidate: Global Delivery Expert Pool — defined as the layer carrying project-role knowledge and issue response, backing PM, DE, SDC and PPRE
- Person: [[emma-mccall]] — cited as the colleague who found the term 'third party' confusing, which triggered the rename to Vendor
- Vendor: [[revit]] — the modelling tool external modellers must use, constrained to the Janus family library

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KY4MMAX2HPC7VD80X4Y6B0KR)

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
