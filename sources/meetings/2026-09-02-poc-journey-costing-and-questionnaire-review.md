---
type: source
source_type: meeting
title: "POC Journey, Costing and Questionnaire Review — 2 Sep 2026"
slug: 2026-09-02-poc-journey-costing-and-questionnaire-review
created: 2026-09-02
recorded_at: "2026-09-02T10:05:00Z"
captured_by: bonaventure-wong
attendees: [jdg-cr01, andrew-soane]
duration_min: 36
fireflies_id: 01M1GS7RXKH296EZQ57SA2BE43
fireflies_url: "https://app.fireflies.ai/view/01M1GS7RXKH296EZQ57SA2BE43"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:22Z"
parser_version: 6
page_layout: 5
summary: "Andrew Soane and jdg-cr01@janusd.com worked through the POC gating sequence, costing model and client questionnaire that Andrew had to turn into a one-page POC brochure and a 'POC Journey' document within hours, ahead of Bonaventure Wong's next-day meetings with OUE and Kuo International (the Foo fa"
topics: [poc-journey, south-point-poc, poc-costing, client-questionnaire, bim-modelling, deployment-timeline, singapore-mcst, free-poc]
decisions: [retrofit-delivery-outside-poc-scope, janus-input-on-poc-asset-selection, poc-success-criteria-quantified-in-proposal, poc-duration-capped-three-to-six-months, allocate-aws-cost-across-five-singapore-pocs, poc-deployment-timeline-language]
action_items_count: 6
confidence_overall: medium
original_title: Andrew / Rosa - POC questions
related: [2026-09-01-south-point-poc-collateral-review, 2026-09-03-kuo-international-second-meeting, 2026-09-03-oue-janus-platform-pitch-poc-terms, poc-journey]
parent_meeting: 2026-09-01-south-point-poc-collateral-review
people_review: clear
speaker_resolution: labelled
people_binding_sha: 6140f8dd1bd84f7f
meeting_qa_blocked_on: "ambiguous_source, person_merge"
meeting_qa_score: 0.8
meeting_qa_at: 2026-11-25T13:17:47Z
meeting_qa_version: 1
meeting_qa_blocked_count: 4
meeting_qa_status: awaiting-curator
digest_body_sha: fbcd8590893faa41
---

# POC Journey, Costing and Questionnaire Review — 2 Sep 2026

**Source:** Fireflies recording, 36 minutes, with [[jdg-cr01|jdg-cr01@janusd.com]] and [[andrew-soane|Andrew Soane]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Andrew Soane and jdg-cr01@janusd.com worked through the POC gating sequence, costing model and client questionnaire that Andrew had to turn into a one-page POC brochure and a 'POC Journey' document within hours, ahead of Bonaventure Wong's next-day meetings with OUE and Kuo International (the Foo family, majority owners of South Point). They agreed the journey runs NDA, then a two-way asset-selection gate where Janus has input into which building is offered the free POC, then discovery via questionnaire and stakeholder conversations, then an audit and benchmarking stage over the client's energy bills, opex and alarm/complaint records, then a commercial proposal carrying quantified success KPIs and any retrofit recommendations, then client sign-off, deployment and a final go/no-go to contract. Janus will not deliver retrofits itself: recommendations go in the proposal and delivery is outsourced or separately paid for, outside the POC. Rosa walked her costing sheet, where labour days dominate and are costed at three people, BIM modelling is charged at 1 CNY per square metre (about 100,000 CNY on this building) alongside a physical server, and AWS is a flat ~US$10,000 per month for everything including six training environments, which Euclid Wong agreed to allocate at roughly US$2,000 per POC on an assumption of five Singapore POCs. The sharpest tension was Bonaventure's public '14 days to get a POC up and running' claim: Rosa's roadmap is 30-32 working days even parallelised and she puts realistic delivery at two to three months, one month only for a small building, so Andrew proposed collateral language of 'as little as 14 days, typically a month for a modern building' plus an explicit caveat that legacy buildings such as 1985-built South Point, which likely has no BIM model and possibly no CAD, take longer. Left unresolved: whether the South Point POC covers only the Foo family's floors or the whole MCST-governed building, what a free POC actually costs once salary rates are applied, and how to reconcile the 14-day claim with delivery reality.

## Decisions and directions

- **Janus recommends retrofit but does not deliver it inside the POC.** The POC commercial proposal will include retrofit recommendations where needed, but Janus Digital will not perform retrofit work as part of the POC; delivery is outsourced to third parties or quoted separately at cost. See retrofit-delivery-outside-poc-scope.
- **Janus gets input into which asset is selected for a free POC.** Asset selection for a free POC becomes an explicit two-way gate early in the journey, so Janus has a say in which building or asset the client nominates rather than accepting whatever is offered. See janus-input-on-poc-asset-selection.
- **POC proposals must carry quantified success KPIs.** The post-audit commercial proposal must state clear, quantified KPIs or target metrics that Janus will deliver during the POC, agreed with the client up front as the success test. See poc-success-criteria-quantified-in-proposal.
- **POCs are time-boxed to between three and six months.** A POC should run no less than three months and no more than six, with the length fixed in the proposal rather than left open. See poc-duration-capped-three-to-six-months.
- **Allocate AWS cost across an assumed five Singapore POCs.** For POC costing, the flat ~US$10,000 per month AWS bill is divided across an assumed five concurrent Singapore POCs at roughly US$2,000 each rather than charged in full to any single POC. Not fully settled. See allocate-aws-cost-across-five-singapore-pocs.
- **Collateral says as little as 14 days, typically a month.** Client-facing collateral will describe deployment as 'as little as 14 days, but typically a month for a modern building', with an explicit caveat that a legacy building with no existing BIM model takes longer. Not fully settled. See poc-deployment-timeline-language.

## Action items

### By Thu 3 Sep

- [ ] **Share POC roadmap illustration file with Andrew Soane.** Owner: [[jdg-cr01|jdg-cr01@janusd.com]]. Due Wed 2 Sep. Raised by [[andrew-soane|Andrew Soane]].
  - Why: Andrew needs the roadmap file rather than a description so the POC one-pager and POC Journey document reflect the real stage sequence before the OUE and Kuo International meetings.
  - Definition of done: Andrew has the roadmap illustration file or screenshot covering all POC stages.
  - Depends / related: Depends on jdg-cr01@janusd.com's existing POC roadmap document; related to the POC Journey document and POC one-pager.
  - Owner reasoning: Rosa owns the roadmap artefact and offered to supply the screenshot directly; Bonaventure had already asked her to map it for handover to Andrew.
  - Parent task: POC Journey document
  - Related existing tasks: POC Journey document, POC one-pager
  - Search terms: POC roadmap, roadmap illustration, POC Journey, jdg-cr01@janusd.com
  - Evidence: jdg-cr01@janusd.com [07:02]: If you can share that illustration.
- [ ] **Send four-tab client POC questionnaire to Andrew Soane.** Owner: [[jdg-cr01|jdg-cr01@janusd.com]]. Due Wed 2 Sep. Raised by [[andrew-soane|Andrew Soane]].
  - Why: The questionnaire is the discovery-stage deliverable of the POC journey and Andrew must turn it into a short client-facing document with examples.
  - Definition of done: Andrew holds the questionnaire workbook with all four tabs.
  - Depends / related: Depends on jdg-cr01@janusd.com's questionnaire draft; related to the POC one-pager and the South Point POC.
  - Owner reasoning: Rosa authored the questionnaire and confirmed she would send it; Andrew explicitly asked for it twice.
  - Parent task: client POC questionnaire
  - Related existing tasks: client POC questionnaire, POC one-pager
  - Search terms: POC questionnaire, discovery questions, operating cost breakdown, jdg-cr01@janusd.com
  - Evidence: jdg-cr01@janusd.com [34:43]: Yeah, send me the questionnaire.
- [ ] **Add intended-POC-scope question to client questionnaire.** Owner: [[jdg-cr01|jdg-cr01@janusd.com]]. Due Wed 2 Sep.
  - Why: Janus does not know whether the South Point POC covers the Foo family's floors or the whole MCST building; asking the client directly avoids anchoring them and defines the scope of work.
  - Definition of done: Questionnaire contains an explicit intended-scope question (floors / whole building / systems) with no Janus default.
  - Depends / related: Depends on the questionnaire draft and the open South Point ownership/scope question.
  - Owner reasoning: Rosa proposed the approach for her own questionnaire and Andrew endorsed it as the right way to do it.
  - Parent task: client POC questionnaire
  - Related existing tasks: client POC questionnaire
  - Search terms: intended scope question, POC questionnaire, South Point floors, MCST
  - Evidence: jdg-cr01@janusd.com [32:17]: Just put a new question here and let them choose their scope and not from our.

### This week

- Andrew will run this meeting's recording through Claude to validate the already-drafted POC Journey document and rebuild it on the basis of what was agreed. Owner: [[andrew-soane|Andrew Soane]].
- Rosa will finish the roadmap map and the costing spreadsheet, which are still working drafts, before either is shared beyond Andrew. Owner: [[jdg-cr01|jdg-cr01@janusd.com]].

### Longer horizon

- POCs must be deliberately time-boxed so Janus can move from pilots into scaled, paid deployments and start generating revenue rather than sitting in open-ended trials. Owner: [[andrew-soane|Andrew Soane]]. Horizon: quarter.
- Free POCs should only be accepted on assets Janus can realistically optimise, so the demonstrated result can be scaled out across the owner's wider portfolio. Owner: [[andrew-soane|Andrew Soane]].

## Blockers

- The POC cost model cannot be completed because there is no salary or employment-cost basis for the PM and SDC labour days, which are the largest line in the sheet. Blocks [[south-point-poc]]. Owner: [[andrew-soane|Andrew Soane]].
- Solution design and scoping for the South Point POC cannot proceed until the intended scope (Foo-family floors versus the whole MCST-governed building) is known. Blocks [[south-point-poc]].

## Findings

- Realistic POC delivery is two to three months, and one month only for a small building of around 10,000 square metres; the roadmap is 30-32 working days even with parallelised work, and compressing BIM model creation to 10 days already requires paying the modelling team to drop other work. (jdg-cr01@janusd.com)
- South Point was built in 1985 and almost certainly has no existing BIM model and possibly no CAD, only paper drawings, so the model must be built from that material; it also has out-of-date or absent sensors that Janus would need to add. (jdg-cr01@janusd.com)
- South Point is a multi-owner building governed by a Singapore management corporation (MCST) in which the Foo family holds the majority (around six of sixteen floors) and votes in proportion to ownership; the council's remit covers only shared spaces, which are small in this building type. (Andrew Soane, not certain)
- **CBRE is the asset operator managing South Point on behalf of the Foo family and the other owners.** (Andrew Soane, not certain)
- AWS currently costs about US$10,000 per month for everything, and the estate absorbed an increase from one training environment to six at the same cost; additional POCs mainly increase data storage, which is comparatively cheap. (jdg-cr01@janusd.com, not certain)
- The POC cost model prices labour days as the largest line and assumes three people (PM plus SDC roles, merged for small projects), with non-labour items of BIM modelling at 1 CNY per square metre (about 100,000 CNY on this building) plus a physical, not cloud, server. (jdg-cr01@janusd.com, not certain)
- **Janus has never delivered a POC for free before.** Funding POCs is Bonaventure's new approach to accelerate the Singapore pipeline, and he indicated he would reconsider if the delivered cost turns out to be large. (Andrew Soane, not certain)
- Fireflies mis-transcribes participant names, which fragmented jdg-cr01@janusd.com into 14 candidate identities in the Prime Radiant; in this recording every utterance from both speakers was also labelled with a single name, so speaker attribution had to be reconstructed from content. (Andrew Soane)

## Open questions

- Does the South Point POC cover only the floors the Foo family owns, or the whole building under the management corporation? (Andrew Soane)
- What is the fully loaded cost to Janus of delivering one free POC, including internal staff time and any third-party work? (Andrew Soane)
- How should Janus reconcile the CEO's public 14-day POC deployment claim with a delivery reality of two to three months? (Andrew Soane)

## External / other-department follow-ups

- [ ] **Draft POC one-pager and POC Journey document.** Owner: [[andrew-soane|Andrew Soane]]. Due Wed 2 Sep. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Bonaventure meets OUE and Kuo International the next day and needs at-a-glance POC collateral showing gates, deliverables and client resources per stage.
  - Definition of done: One-pager and POC Journey document drafted against the agreed gate sequence and shared with Bonaventure and Rosa.
  - Depends / related: Depends on jdg-cr01@janusd.com's roadmap illustration and questionnaire; parent of the legacy-building caveat item.
  - Owner reasoning: First-person commitment by Andrew, who said he had to turn the document around within hours; the request originated from Bonaventure, who asked him for the one-pager and the POC Journey document.
  - Related existing tasks: POC one-pager, POC Journey document, South Point POC collateral
  - Search terms: POC one-pager, POC Journey document, gate sequence, South Point
  - Evidence: jdg-cr01@janusd.com [04:52]: I need to turn it around in the next couple of hours.
- [ ] **Add legacy-building timeline caveat to POC collateral.** Owner: [[andrew-soane|Andrew Soane]]. Due Wed 2 Sep. Raised by [[jdg-cr01|jdg-cr01@janusd.com]].
  - Why: South Point was built in 1985 and probably has no BIM model, so the headline deployment timeline does not apply; the written caveat prevents an expectation gap on old assets.
  - Definition of done: POC collateral carries an explicit legacy-building caveat covering absent BIM, absent CAD and legacy or missing sensors.
  - Depends / related: Sub-item of the POC one-pager and POC Journey drafting; depends on jdg-cr01@janusd.com's BIM modelling estimates.
  - Owner reasoning: Rosa raised the 1985 build date and the likely absence of a BIM model; Andrew called it a good call-out and committed to putting it in the collateral as bullet points.
  - Parent task: Draft POC one-pager and POC Journey document
  - Related existing tasks: POC one-pager, POC Journey document
  - Search terms: legacy building caveat, no BIM model, deployment timeline, South Point
  - Evidence: jdg-cr01@janusd.com [27:25]: If it's a legacy building where there's no existing BIM model at all, it's going to take longer.
- [ ] **Get salary basis applied to POC labour-day costing.** Owner: [[andrew-soane|Andrew Soane]].
  - Why: Labour days dominate the POC cost model but have no salary rate attached, so the fully loaded cost of a free POC cannot be quantified for the CEO, who said he would reconsider free POCs if the number is large.
  - Definition of done: Costing spreadsheet carries salary/employment rates against PM and SDC labour days, producing a total delivered cost per POC.
  - Depends / related: Depends on Michael for the salary basis and on jdg-cr01@janusd.com's costing spreadsheet. Note: which Michael on the roster was meant is not resolvable from the transcript.
  - Owner reasoning: First-person commitment by Andrew, who said he would ask Mike and later confirmed he was going to speak to Michael to apply costs to the spreadsheet; Rosa said she was not familiar with salary figures.
  - Parent task: POC cost model
  - Related existing tasks: POC cost model, free POC cost itemisation
  - Search terms: salary basis, labour days, POC cost model, employment cost
  - Evidence: jdg-cr01@janusd.com [20:14]: Yeah, no, no, I'll ask Mike to do that.

## Topics

- poc-journey
- south-point-poc
- poc-costing
- client-questionnaire
- bim-modelling
- deployment-timeline
- singapore-mcst
- free-poc

## Related

- Project: [[south-point-poc]] — the POC journey, costing and questionnaire were worked through against South Point as the live case
- Project: [[singapore-poc-programme]] — gate sequence, time-box and cost allocation set the shape of the Singapore POC programme
- Vendor: [[south-point]] — 1985 multi-owner Singapore building discussed for most of the meeting as the POC asset
- Vendor: [[kuo-family-international]] — Foo family firm, majority owner of South Point, meeting the CEO the next day
- Vendor: [[oue-properties]] — second CEO meeting the next day with an as-yet-unknown POC candidate asset
- Vendor: [[cbre]] — asset operator managing South Point on behalf of the owners
- Vendor: [[aws]] — cloud cost line in the POC cost model, allocated across five assumed POCs
- Vendor: [[claude]] — used to draft the question list and to rebuild the POC Journey document
- Vendor: [[fireflies]] — recorded the session and blamed for the fragmented jdg-cr01@janusd.com identities
- Person: [[bonaventure-wong]] — commissioned the POC one-pager and POC Journey document, owns the 14-day claim and the free-POC approach, not present
- Person: [[euclid-wong]] — agreed the assumption of five Singapore POCs for allocating AWS cost
- Decision: janus-funds-poc-not-billed-to-client — the free-POC posture this meeting was costing out
- Decision: outsource-bim-modelling-for-pocs — BIM modelling cost and lead time were priced as an outsourced line

## Related meetings

- parent: [[2026-09-01-south-point-poc-collateral-review]] — Bonaventure pushed Andrew's South Point questions back with 'speak to Rosa' in the previous day's collateral review, and this session is that handover
- related: [[2026-09-03-kuo-international-second-meeting]] — the one-pager and POC Journey document were being prepared for Bonaventure's next-day meeting with the Foo family firm
- related: [[2026-09-03-oue-janus-platform-pitch-poc-terms]] — named as the CEO's other next-day POC meeting, with the candidate asset still unknown at the time of this session

## Tool mentions

- [[claude]] — used to generate the POC question list and to validate and rebuild the POC Journey document from this recording
- [[fireflies]] — recording this session, and blamed for the mis-transcribed name variants in the Prime Radiant
- [[aws]] — flat monthly platform cost being allocated across the assumed Singapore POCs
- [[cbre]] — named as the asset operator managing South Point for the owners

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M1GS7RXKH296EZQ57SA2BE43).
