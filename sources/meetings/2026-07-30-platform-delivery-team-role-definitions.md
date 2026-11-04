---
type: source
source_type: meeting
title: Platform Delivery Team Role Definitions
slug: 2026-07-30-platform-delivery-team-role-definitions
created: 2026-07-30
captured_by: bonaventure-wong
attendees: [unidentified-emma, bonaventure-wong, rosa-wu, euclid-wong]
duration_min: 48
fireflies_id: 01KYRX2ASYSP7EQ8VV880ZACCV
audience: department
departments: [it-ops, office-of-ceo, pm, training]
dept_scope: [it-ops, office-of-ceo, pm, training]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:11Z"
parser_version: 6
summary: "Emma walked Bonaventure Wong, Rosa Wu and Euclid Wong through the platform delivery role ecosystem that Lysander Liu built the previous week, plus the three generic job descriptions (Project Manager, Digitalization Engineer, Solution Delivery Consultant) rewritten so they can be handed to partners a"
topics: [platform delivery roles, job descriptions, solution architect, keppel poc, certification design, bim onboarding, partner enablement, training paths]
decisions: [solution-architect-stays-in-house, solution-architect-sits-with-technical-sales, delivery-role-map-drops-sister-company-block, share-full-pm-job-description-with-keppel, keppel-poc-as-partner-staffing-test-bed, certification-depth-per-delivery-role, keep-financial-data-scope-out-of-solution-architect-jd, de-process-unchanged-until-bim-server-matures]
action_items_count: 6
confidence_overall: medium
original_title: Platform Delivery Team Roles Discussion
related: [2026-07-28-digitalization-engineer-role-review, 2026-07-27-company-town-hall, 2026-07-30-digitalization-engineer-finalisation]
child_meetings: [2026-07-30-digitalization-engineer-finalisation]
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-emma]
people_binding_sha: 5a9cf1092ca12335
digest_body_sha: 9d310281b45d796c
---

# Platform Delivery Team Role Definitions

**Date:** 2026-07-30
**Attendees:** Unidentified speaker (unconfirmed: Emma), [[bonaventure-wong]], [[rosa-wu]], [[euclid-wong]]
**Duration:** 48 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYRX2ASYSP7EQ8VV880ZACCV)

---

## Summary

Emma walked Bonaventure Wong, Rosa Wu and Euclid Wong through the platform delivery role ecosystem that Lysander Liu built the previous week, plus the three generic job descriptions (Project Manager, Digitalization Engineer, Solution Delivery Consultant) rewritten so they can be handed to partners and clients rather than used for internal hiring. The map was revised: the layer Lysander labelled 'customer' becomes the 'end user' team (building manager, facilities manager, duty team, with in-house IT and third-party system vendors such as Honeywell or Siemens as part-time supporting roles), and the separate sister-company block covering R&D, hardware procurement and BIM modelling is folded into the Janus delivery support team because the entities merge over the next twelve months. The main unresolved point was the Solution Architect: Bonaventure ruled it stays in-house at Janus Digital as a commercial, pre-sales role that designs the first solution for each client archetype during the POC, while the Solution Delivery Consultant replicates it across buildings and is the only role that remains after implementation. Keppel is the test bed for the partner-staffed model, where the client is expected to repurpose existing headcount rather than hire, and the full Project Manager job description will be shared with Keppel unsimplified so they can match people to it. Bonaventure also described incoming BIM ownership under Steve Grey, joining 1 September, who will build an in-house BIM server and client onboarding portal to displace the third-party modelling vendor, with onboarding latency framed as both the revenue bottleneck and the company's moat. Open items are how to certify against a role spec whose requirements are spread across several client teams, what partners actually mean when they ask Janus to train their people, and which prerequisite certifications such as Green Mark should be mandatory.

## Decisions

- [[solution-architect-stays-in-house]] — Solution Architect role stays inside Janus Digital for now
- [[solution-architect-sits-with-technical-sales]] — Solution Architect is positioned as a technical-sales role (confidence: medium)
- [[delivery-role-map-drops-sister-company-block]] — Sister-company block folded into the Janus delivery support team
- [[share-full-pm-job-description-with-keppel]] — Share the full Project Manager job description with Keppel unsimplified
- [[keppel-poc-as-partner-staffing-test-bed]] — Keppel POC used as the test bed for the partner-staffed delivery model
- [[certification-depth-per-delivery-role]] — Certification levels set per delivery role (confidence: medium)
- [[keep-financial-data-scope-out-of-solution-architect-jd]] — Financial-data scope stays out of the Solution Architect job description (confidence: medium)
- [[de-process-unchanged-until-bim-server-matures]] — Digitalization Engineer process stays unchanged until the in-house BIM engine matures (confidence: medium)

## Action items

- [ ] (speaker unconfirmed) Remove sister-company block from platform delivery role map (raised by @bonaventure-wong)
  - Why: The role map goes to partners and clients such as Keppel. The sister-entity split is an internal transitional arrangement that merges within twelve months, so it should not appear in an external artefact.
  - Definition of done: Role map shows R&D, hardware procurement and modelling under the Janus delivery support team with no sister-company label, reviewed by Bonaventure Wong.
  - Depends / related: Depends on Lysander Liu's original map and Bonaventure Wong's sign-off.
  - Owner reasoning: Emma owns the role map and job description artefacts and raised the question of whether the sister-company block should stay; Bonaventure directly instructed that it be taken out.
  - Parent task hint: Platform delivery role definitions and training map
  - Related existing tasks: Platform delivery role ecosystem map
  - Dedupe search terms: delivery role map, sister company, hardware procurement, ecosystem map, Lysander Liu
  - Evidence: So this part I would take out because it should be us, how we engage, that's between us.
- [ ] (speaker unconfirmed) Build Project Manager and Solution Delivery Consultant training paths (raised by @lysander-liu)
  - Why: The three job descriptions are done. The learning paths built on them are the groundwork needed before role data becomes learning modules and certification levels.
  - Definition of done: Step-by-step training path exists for the Project Manager and Solution Delivery Consultant roles, with source data reviewed and translations checked.
  - Depends / related: Depends on Lysander Liu (path owner, on vacation), the completed PM and SDC job descriptions, and the Chinese-source translation review.
  - Owner reasoning: First-person commitment: Emma states Lysander handed these two paths to her for the duration of his vacation and that she is working through them step by step.
  - Parent task hint: Platform delivery role definitions and training map
  - Related existing tasks: Delivery role training map, Solution Delivery Consultant certification design
  - Dedupe search terms: training path, project manager, solution delivery consultant, learning map, Lysander Liu
  - Evidence: And Lysander's left with me whilst he's on vacation. The PMs and the solution delivery consultants.
- [ ] (speaker unconfirmed) Finalise Digitalization Engineer role pack with Spike (due: 2026-07-30; raised by an unconfirmed speaker)
  - Why: The Digitalization Engineer is the last of the three core delivery roles still open. All three are needed before role data goes to Michael Bruck and Jehad Altoutou for Prime Radiant ingestion.
  - Definition of done: Digitalization Engineer job description and its two certification levels are complete and formatted consistently with the SDC and PM packs.
  - Depends / related: Depends on Spike, who currently performs the role, and on the existing SDC and PM job description format.
  - Owner reasoning: First-person commitment: Emma reports the Tuesday review went well, that the material is nearly there, and that she has a session with Spike the same afternoon to finalise it.
  - Parent task hint: Platform delivery role definitions and training map
  - Related existing tasks: Digitalization Engineer job description
  - Dedupe search terms: digitalization engineer, Spike, job description, certification levels, role pack
  - Evidence: And so we have another meeting this afternoon to finalise that.
- [ ] (speaker unconfirmed) Hand delivery role data to Michael and Jehad for Prime Radiant ingestion (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: Prime Radiant already holds the source code and technical specifications. Adding the role data is what lets it generate interactive learning content and certification levels instead of the bare-bones structure that exists today.
  - Definition of done: Role definitions and training data for all three roles are in Prime Radiant, with a first breakdown into candidate learning modules per role.
  - Depends / related: Depends on the completed PM, SDC and DE role packs, and on Michael Bruck and Jehad Altoutou.
  - Owner reasoning: Emma states the plan in the first person as the next step after the three role packs close; Michael Bruck and Jehad Altoutou are named as the counterparties who receive the data rather than as owners of the handover.
  - Parent task hint: Platform delivery role definitions and training map
  - Related existing tasks: Prime Radiant training content, Delivery role training map
  - Dedupe search terms: Prime Radiant, learning modules, role data ingestion, Michael Bruck, Jehad Altoutou
  - Evidence: we can work with Michael and Jihad to say this is what we have in terms of data and put it into prime radio
- [ ] @bonaventure-wong Share the three delivery job descriptions with Keppel for role matching (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: Keppel has been engaged for a while with many people taking many roles but no matching between people and roles. Now is the point to collect that data, before the delivery effort concentrates.
  - Definition of done: Keppel has received the three job descriptions and has begun nominating or matching internal candidates against them.
  - Depends / related: Depends on the finalised Digitalization Engineer job description and the revised role ecosystem map.
  - Owner reasoning: Emma addresses Bonaventure directly as the person who would share the documents with Keppel, and he owns the Keppel relationship and joint-venture discussion, but no explicit acceptance of the task appears in the transcript.
  - Parent task hint: Keppel proof of concept
  - Related existing tasks: Keppel proof of concept, Keppel partner enablement
  - Dedupe search terms: Keppel, job descriptions, role matching, partner staffing, proof of concept
  - Evidence: this is something you want to share with Keppel now because they want to try to match people to these qualifications and responsibilities
- [ ] @bonaventure-wong Run Matthew through the Solution Architect path as first pilot learner (owner confidence: medium)
  - Why: The training and certification design is untested. Running one internal person through it first shows how much is absorbed and how fast, before partners and clients are exposed to it.
  - Definition of done: Matthew has worked through the Solution Architect material and feedback on pace, depth and gaps has been captured for the training design.
  - Depends / related: Depends on the Solution Architect role definition and Matthew's availability between POCs.
  - Owner reasoning: First-person commitment by Bonaventure to train Matthew personally; attribution to Bonaventure is inferred from context because every speaker carries the same shared DXB room-account label.
  - Parent task hint: Platform delivery role definitions and training map
  - Related existing tasks: Solution Architect enablement, Training pilot
  - Dedupe search terms: Matthew, solution architect, training pilot, first learner, certification trial
  - Evidence: Because now we don't have some POC for him. So I'm trying to train him personally with.

## 🎯 This week

- Emma: Check through the three job descriptions to settle which external certifications, such as Green Mark, are prerequisites versus preferred specialisations. (raised by @bonaventure-wong) (speaker unconfirmed)
- Emma: Complete the second-round review of the translated role material, going back to the original Chinese wherever the meaning is unclear. (raised by @euclid-wong) (speaker unconfirmed)
- Team: Confirm that no delivery role is missing from the ecosystem map before effort concentrates on the Keppel engagement, since going back later is harder than collecting the information now. (speaker unconfirmed)

## 🏔️ Long horizon

- Janus Digital becomes a joint-venture department with the partner, where the JV drives the solution architect into each market and neither side grows headcount. (owner: @bonaventure-wong; horizon: year)
- The C-side and D-side of the delivery organisation merge over the next twelve months, so the current sister-entity split is treated as transitional. (owner: @bonaventure-wong; horizon: year)
- Every client eventually employs and operates its own trained Solution Architect counterpart, with Janus supporting only new capability rather than day-to-day delivery. (owner: @bonaventure-wong; horizon: year)
- Building onboarding becomes AI-driven end to end: an agent connects the sensors automatically and a phone or tablet is enough to capture a building. (owner: @bonaventure-wong)
- Prime Radiant becomes the interactive learning and certification environment for the three delivery roles, built on the source code and specifications it already holds. (horizon: quarter; speaker unconfirmed)
- Platform scope expands from mechanical systems into verified financial data for REIT and private-equity owners, requiring a dedicated commercial-financial role. (owner: @rosa-wu; horizon: quarter)

## Findings

- The Solution Delivery Consultant is the only delivery role that remains after the platform is implemented, advising on day-to-day running and building local team and ecosystem-partner capability. (speaker unconfirmed)
- The division of labour is that the Janus Solution Architect designs the first solution for a client group during the POC, and the client's Solution Delivery Consultants then replicate it across the remaining buildings. (stated by @rosa-wu)
- Solution Architects are specialised by asset archetype rather than by client, because a single client such as Keppel spans commercial buildings, data centres and other asset classes. (stated by @rosa-wu; confidence: medium)
- Every global client engagement has to pass through a proof of concept that clears the client's own internal technical, legal and due-diligence validation before any wider rollout. (stated by @bonaventure-wong)
- The Project Manager job description as drafted describes a person nobody expects to exist in one body, and in a large client the requirements will be met across several teams such as sustainability and cyber security. (stated by @bonaventure-wong)
- BIM build time has already fallen to days and weeks, so attention has shifted to quality assurance and removing humans from the loop; onboarding latency is framed as both the point where revenue starts and the source of the competitive moat. (stated by @bonaventure-wong)
- Steve Grey joins on 1 September with a mandate to own BIM, building an internal BIM server connected to the Janus library plus a client onboarding portal with authentication layers over operating and financial data. (stated by @bonaventure-wong)
- Janus cannot deliver inside the partner organisation itself for legal reasons and the partner's staff are legally employed by the partner, which forces a train-the-counterpart operating model. (stated by @bonaventure-wong)
- Financial outputs from the platform are only decision-grade if the underlying asset data is verified and audited end to end; without provenance the output is a data point rather than a basis for a decision. (stated by @bonaventure-wong)
- The client team engaged for the platform is not the team that currently performs retrofitting work, which runs through a different system, so staffing the delivery roles means sourcing people from elsewhere in the group. (stated by @bonaventure-wong; confidence: medium)
- The three job descriptions have been rewritten generically for partner and third-party use, opening with a disclaimer defining the intended audience and clarifying that 'stakeholder' means the property owner or operator whose asset is being served. (speaker unconfirmed)
- The end-user layer of the delivery ecosystem comprises the building manager, facilities manager and duty team, supported part-time by in-house IT and the incumbent third-party system vendors such as Honeywell or Siemens. (speaker unconfirmed)

## Open questions

- How should certification be structured when the requirements of a single delivery role are met by several specialists across different client teams rather than by one person? (raised by @bonaventure-wong)
- What capability do partners actually expect when they ask Janus to train their people, and to what depth? (raised by @bonaventure-wong)
- What inputs will the in-house BIM modelling engine require, and how will that change what the Digitalization Engineer has to collect? (speaker unconfirmed)
- Which external certifications, such as Green Mark, should be mandatory prerequisites for the three delivery roles versus preferred specialisations? (raised by @bonaventure-wong)

## Tool mentions

- [[prime-radiant]] — target system for the role and training data, already holding source code and technical specifications
- [[revit]] — BIM modelling tool used by the current third-party modelling team
- [[autocad]] — named alongside Revit as part of the current modelling toolchain
- [[johnson-controls]] — cited as an example of sensor vendors whose devices share a basic chip that a licensed IP partner can reconfigure on the fly

## Topics

- platform delivery roles
- job descriptions
- solution architect
- keppel poc
- certification design
- bim onboarding
- partner enablement
- training paths

## Related

- Vendor: [[keppel]] — client for the proof of concept and first recipient of the three job descriptions
- Person: [[lysander-liu]] — built the delivery role ecosystem map the previous week and handed the PM and SDC training paths to Emma while on vacation
- Person: [[michael-bruck]] — named as recipient of the role data for Prime Radiant ingestion
- Person: [[jehad-altoutou]] — named alongside Michael Bruck for Prime Radiant ingestion of the role data
- Person: [[matthew]] — identified as the Janus-side Solution Architect and first pilot learner for the training material
- Person: [[spike]] — currently performs the Digitalization Engineer role and recommended two certification levels for it
- Person: [[steve-grey]] — joins 1 September to own BIM and build the in-house BIM server and client onboarding portal
- Concept candidate: Solution Delivery Consultant — role defined as the post-implementation advisory and platform configuration role, with three certification levels
- Concept candidate: Digitalization Engineer — role defined for digital twin static and IoT dynamic data delivery, modelling and quality control
- Concept candidate: Solution Architect — role scoped as commercial pre-sales, designing the first solution per client archetype during the POC
- Concept candidate: Platform Delivery Role Map — the ecosystem map of end-user, delivery, partner and Janus support roles revised during the meeting
- Vendor: [[green-mark]] — green building certification discussed as a possible prerequisite for the delivery roles

## Related meetings

- related: [[2026-07-28-digitalization-engineer-role-review]] — Emma refers to a Tuesday meeting where Spike's Digitalization Engineer material was reviewed and found aligned with the SDC and PM format
- related: [[2026-07-27-company-town-hall]] — Emma references what Bonaventure said on Monday at the town hall as the trigger for her question about third-party modelling
- dedicated-follow-up: [[2026-07-30-digitalization-engineer-finalisation]] — a further session the same afternoon was scheduled to finalise the Digitalization Engineer material with Spike

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Emma: could be more than one person; candidates: `emma`, `emma-m`, `emma-mccall`. Inferred surname 'mccall' is never said in the transcript.
- Unattributed until confirmed: 7 in action items, 4 in decisions, 3 in findings, 1 in long horizon, 1 in open questions, 3 in this week

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYRX2ASYSP7EQ8VV880ZACCV)
