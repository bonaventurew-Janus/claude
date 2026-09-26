---
type: source
source_type: meeting
title: Client Certification Programme Design Kickoff
slug: 2026-06-29-client-certification-programme-design-kickoff
created: 2026-06-29
captured_by: bonaventure-wong
attendees: [euclidw@janusd.com, bonaventure-wong, euclid-wong, emma-mccall, rosa-wu, lysander-liu]
duration_min: 49
fireflies_id: 01KW9DWNH7YYCAV42FGJF3P89V
audience: department
departments: [office-of-ceo, pm, training]
dept_scope: [office-of-ceo, pm, training]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-26T13:17:00Z"
parser_version: 5
summary: "Bonaventure Wong walked Emma McCall, Head of Training and Certifications, through the Janus client-certification product alongside Euclid Wong, Rosa Wu and Lysander Liu, who own the two source knowledge bases: Lysander's end-to-end delivery process and Rosa's product knowledge"
topics: [client certification, delivery knowledge transfer, keppel poc, singapore market, bim handover, project lifecycle, knowledge base ownership, certification platform]
decisions: [certification-not-training-terminology, client-enablement-delivery-model, start-certification-build-with-pre-sales-stage, sequential-certification-types-by-delivery-stage, singapore-first-certification-market, advisory-only-scope-for-on-site-construction]
action_items_count: 4
confidence_overall: high
original_title: "Jun 29, 02:13 PM"
meeting_qa_score: 0.74
meeting_qa_at: 2026-09-26T13:24:43Z
meeting_qa_blocked_count: 2
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_blocked_on: "person_merge, topic_merge"
---

# Client Certification Programme Design Kickoff

**Date:** 2026-06-29
**Attendees:** euclidw@janusd.com, [[bonaventure-wong]], [[euclid-wong]], [[emma-mccall]], [[rosa-wu]], [[lysander-liu]]
**Duration:** 49 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KW9DWNH7YYCAV42FGJF3P89V)

---

## Summary

Bonaventure Wong walked Emma McCall, Head of Training and Certifications, through the Janus client-certification product alongside Euclid Wong, Rosa Wu and Lysander Liu, who own the two source knowledge bases: Lysander's end-to-end delivery process and Rosa's product knowledge. The strategic frame was set explicitly - instead of Janus delivering every building the way the sister company has done, Janus will certify the client's own engineers to run the pre-sales survey, data handover, construction and configuration work and connect back to the Janus platform correctly, because clients will not fund Janus delivery labour beyond the POC. Bonaventure fixed the vocabulary as certification rather than training, framed the certifications as sequential types mapped to delivery stages rather than proficiency levels, and directed Emma to build the pre-sales and data-handover module first, using Matthew as an internal proxy learner and Singapore as the English-language first market. Lysander presented the seven-phase delivery lifecycle - pre-sales, initiation, planning, execution across five parallel workstreams, system testing, and a one-to-three-month trial run - and Rosa demonstrated an existing Janus-built certification sandbox running a Beijing shopping mall digital twin with a full year of historical data. Concrete constraints surfaced: BIM builds take three to four weeks and depend entirely on client-supplied content, the Singapore team can absorb only one building per month at current headcount, and Janus has never had a formal framework for rejecting poor client data. Left unresolved: how content is chunked into certification types, how competence is actually assessed, whether an interim three-month check-in sits between initial certification and annual recertification, and who owns the canonical knowledge base now that the source material sits on Lysander's laptop.

## Decisions

- [[certification-not-training-terminology]] — Brand the programme as certification, never as training
- [[client-enablement-delivery-model]] — Transfer delivery work to certified client teams rather than scaling Janus delivery
- [[start-certification-build-with-pre-sales-stage]] — Build the pre-sales and data-handover certification module first
- [[sequential-certification-types-by-delivery-stage]] — Structure certifications as sequential types per delivery stage, not proficiency levels
- [[singapore-first-certification-market]] — Design the first certification cohort for the English-language Singapore market
- [[advisory-only-scope-for-on-site-construction]] — Janus advises on on-site construction but does not perform it

## Action items

- [ ] @emma-mccall Define certification delivery tooling requirements with Jehad and Michael (raised by @bonaventure-wong)
  - Why: The AI Office can build missing middleware or slot in an interim third-party tool, but only if the certification tooling requirement is stated before content design starts.
  - Definition of done: Written tooling requirement covering portal, video and assessment needs shared with Jehad and Michael, each item marked build, buy-interim or already available.
  - Depends / related: Depends on Jehad Altoutou and Michael Bruck in the AI Office, and on what the existing Janus certification platform already covers.
  - Owner reasoning: Direct delegation: Bonaventure closed the meeting by telling Emma to have the tooling conversation with Jehad and Michael, and Emma is the only person who can state what a certification delivery stack needs.
  - Parent task hint: engineer-certification-programme
  - Related existing tasks: engineer-certification-programme
  - Dedupe search terms: certification tooling, learner portal, Emma McCall, Jehad Altoutou
  - Evidence: Bonaventure Wong: The key thing is what tools do you need to start? Do you need a video?
- [ ] @emma-mccall Review the overhauled delivery workflow and flag gaps for certification (raised by @euclid-wong)
  - Why: The overhauled and translated workflow is the raw material for every certification module; gaps found now avoid rework across the whole programme.
  - Definition of done: Marked-up list of gaps and required modifications returned on the delivery workflow documentation, project management section first.
  - Depends / related: Depends on Lysander Liu's delivery process knowledge base and Rosa Wu's product knowledge base. Requested by Euclid Wong.
  - Owner reasoning: Direct delegation: Euclid addressed the request to Emma and nominated the project management section as the starting point; she owns the certification build that consumes this material.
  - Parent task hint: engineer-certification-programme
  - Related existing tasks: engineer-certification-programme, learning-tracks-certification-programme
  - Dedupe search terms: delivery workflow review, knowledge base, Lysander Liu, project management documentation
  - Evidence: Euclid Wong: Please go over there if you see what is what need to be further modified
- [ ] @emma-mccall Design the pre-sales certification module and its client input checklist (raised by @bonaventure-wong)
  - Why: Incomplete client handover forces rework and stalls the BIM build, and Janus has no formal framework for rejecting inadequate submissions, so the pre-sales module is where certification pays for itself first.
  - Definition of done: Pre-sales certification module outline listing required client deliverables, the quality bar for each, and how a candidate demonstrates competence, reviewed by Lysander Liu and Rosa Wu.
  - Depends / related: Depends on Lysander Liu's process templates, Rosa Wu's product knowledge, and the decision to structure certifications as sequential stage-aligned types.
  - Owner reasoning: Direct delegation: Bonaventure designated the pre-sales stage as the first module and told Emma the programme design is hers to guide. Rosa and Lysander both said they can describe the requirement but depend on Emma for the certification mechanics.
  - Parent task hint: engineer-certification-programme
  - Related existing tasks: engineer-certification-programme, keppel-singapore-poc
  - Dedupe search terms: pre-sales certification module, BIM handover checklist, scope statement, client survey
  - Evidence: Bonaventure Wong: So I think that's the first project. More the module, more on the project side.
- [ ] @emma-mccall Validate certification content level with Matthew as proxy Singapore learner (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The programme is being designed internally with no external read; Matthew's profile matches the client-side solution architect it targets, so he provides a reverse gauge before Keppel sees it.
  - Definition of done: Matthew has worked through a draft module and given a documented read on level, pace and gaps, reflected in the next revision.
  - Depends / related: Depends on Matthew's availability and on a first draft certification module existing.
  - Owner reasoning: Bonaventure proposed Matthew twice as the internal gauge and told Emma he would help her judge what works; Emma confirmed the framing by calling him the audience target. No schedule or mechanism was agreed, so ownership is directional rather than scheduled.
  - Parent task hint: engineer-certification-programme
  - Related existing tasks: engineer-certification-programme
  - Dedupe search terms: Matthew proxy learner, certification content validation, Singapore solution architect
  - Evidence: Bonaventure Wong: Matthew is the one who's been in that market for a lot of years

## 🎯 This week

- @bonaventure-wong Bonaventure meets two of the largest shopping mall operators in Singapore the day after this meeting, extending the POC asset mix beyond the commercial building already in hand.
- @emma-mccall Emma spends her first stretch working through the existing delivery and product knowledge bases and the existing certification platform to pick the single process to start building from. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- The delivery, product and certification team is committed to supporting Emma's programme build over a four to eight week window. (owner: @bonaventure-wong; horizon: weeks)
- Certified client champions eventually become the trainers for their own organisations, so Janus trains the trainer rather than every engineer - explicitly framed as the longer plan behind short-term handholding of selected accounts. (horizon: quarter)
- The certification platform is intended to become gamified, with credentials engineers want to display on LinkedIn, turning certification into self-driven career progression rather than an employer obligation. (owner: @bonaventure-wong)
- Once client teams are certified, Janus expects to run tens of buildings in parallel without adding its own delivery headcount, using the first POC as the client's internal training vehicle for a forty-building rollout. (owner: @bonaventure-wong; horizon: year)
- Singapore is being built as a diversified POC portfolio spanning shopping malls, a commercial building and target assets in hospital and hospitality, so the certification programme is proven across asset classes rather than one building type. (owner: @bonaventure-wong; horizon: quarter)
- Recertification is envisaged as an annual cycle rather than continuous assessment, though the interim cadence remains open. (owner: @bonaventure-wong; horizon: year)
- Certification is intended to be portable across geographies within a client group, so a Keppel project manager certified in Singapore can run a Janus deployment in the UK.

## Findings

- A BIM build takes roughly three to four weeks and the duration is driven by the quality of the content the client supplies, so Janus deliberately does not start the delivery clock until the client has completed its handover. (stated by @bonaventure-wong)
- Clients accept Janus delivering the proof of concept but will not use the Janus team for rollout because it reads as cost, which is what makes the certification programme a commercial requirement rather than a nice-to-have. (stated by @bonaventure-wong)
- The Singapore team can deliver one building per month at current headcount without hiring, which is the hard capacity ceiling the certification programme is designed to remove. (stated by @bonaventure-wong)
- Janus already operates its own certification sandbox: a Beijing shopping mall rendered as a digital twin with a full year of historical data, unconnected to any live client, covering equipment counts, running data, workflow, fault detection, risk management and energy consumption. (stated by @rosa-wu)
- The certification source material sits in two distinct knowledge bases: Lysander Liu owns the delivery process from contract through survey, deployment, commissioning, configuration, fine-tuning and test run, while Rosa Wu owns the product knowledge covering features, underlying technology and usage. (stated by @rosa-wu)
- Over the preceding months the team did more than translate the material into English - the entire process and workflow was overhauled for an international market rather than the single market it previously assumed. (stated by @euclid-wong; confidence: medium)
- Janus has historically had to send inadequate client data back but has never had a certification or framework to formalise that rejection, which is the gap the certification programme is expected to close. (stated by @emma-mccall)
- Delivery runs as seven phases: pre-sales, initiation with project charter, stakeholder analysis and WBS, planning with schedule baseline and risk analysis over two to four weeks, execution across five parallel workstreams, system testing with the client, and a one to three month trial run used to tune configuration against live data. (stated by @lysander-liu)
- Execution runs five workstreams in parallel: on-site construction and sensor installation, software deployment across the Janus cloud and an on-site edge server, static digital twin modelling, dynamic data integration from third-party BMS systems such as Honeywell and Johnson Controls, and a business survey feeding consulting delivery and configuration. (stated by @lysander-liu)
- Model output quality tracks input data quality directly, which is why Janus selects projects by data readiness and prioritises newer Singapore stock such as Keppel where sub-meters and IoT sensors are already built in under construction code, while older London buildings need retrofit investment first. (stated by @bonaventure-wong)
- Client-side roles are already mirrored in Janus's own role definitions - project manager, solution architect, digitalisation engineer and consultant engineer each have a definition and separate documentation - and Bonaventure intends to certify a named client counterpart for each role. (stated by @rosa-wu; confidence: medium)
- Janus already runs weekly sessions with Keppel that double as informal enablement, helping the client understand and use the system while surfacing defects such as an edge server not working. (stated by @euclid-wong; confidence: medium)

## Open questions

- How should the delivery content be chunked into sequential certifications, and how many certification types should the programme have? (raised by @emma-mccall)
- How will engineer competence actually be assessed and certified in practice? (raised by @rosa-wu)
- Should there be an interim check-in, for example at three months, between initial certification and annual recertification? (raised by @emma-mccall)
- Who owns the canonical knowledge base, and on which platform should it live so that meeting recordings and project management data feed into it? (raised by @bonaventure-wong)

## Tool mentions

- [[monday-com]] — named as the project management system that AI-processed meeting recordings will update automatically
- [[obsidian]] — raised as the possible store for the canonical knowledge base currently on Lysander's laptop
- [[honeywell]] — third-party BMS whose device data is integrated during the dynamic digital twin phase
- [[johnson-controls]] — third-party BMS integrated alongside Honeywell when connecting dynamic building data

## Topics

- client certification
- delivery knowledge transfer
- keppel poc
- singapore market
- bim handover
- project lifecycle
- knowledge base ownership
- certification platform

## Related

- Project: [[engineer-certification-programme]] — primary subject of the meeting - the client certification product being designed
- Project: [[learning-tracks-certification-programme]] — the module and syllabus structure Emma is being asked to define
- Project: [[keppel-singapore-poc]] — named as the first POC where the certification programme will be handheld and fine-tuned
- Project: [[bim-digital-twin]] — BIM build timeline and the static and dynamic digital twin phases discussed as certification scope
- Vendor: [[keppel]] — first POC client and the client group whose engineers form the first certification cohort
- Vendor: [[honeywell]] — BMS vendor whose device data is integrated during execution
- Vendor: [[johnson-controls]] — BMS vendor whose device data is integrated during execution
- Vendor: [[monday-com]] — project management system for the certification workstream
- Vendor: [[obsidian]] — candidate store for the canonical knowledge base
- Person: [[matthew]] — named as the internal proxy learner and Singapore market reference for certification level
- Person: [[michael-bruck]] — named as Emma's counterpart for the certification tooling conversation
- Person: [[jehad-altoutou]] — named as owning workflow standardisation and AI ingestion of certification content
- Person: [[spike-zhao]] — named as the owner of the BIM build

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KW9DWNH7YYCAV42FGJF3P89V)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.74
- Rationale: Transcript extraction itself is strong: full 00:00-48:37 coverage, correct speaker attribution, correct acknowledgement of the mid-sentence recording cutoff, and a well-supported canonical title/slug given Emma McCall's first working day. The problem is not missed content but vault hygiene: the digest apply minted several new decisions/projects-adjacent pages that restate decisions already recorded from other meetings, which is exactly the kind of duplication the Prime Radiant is supposed to avoid. Revise to add cross-links and flag the duplicate decision pages for consolidation; no reject-level defects.
- Transcript coverage: full
- Applied:
  - linked decisions/certification-branding-shift.md to sources/meetings/2026-06-29-client-certification-programme-design-kickoff.md
  - linked decisions/singapore-test-market.md to sources/meetings/2026-06-29-client-certification-programme-design-kickoff.md
- Recommended knowledge updates:
  - link_only: decisions/certification-branding-shift (0.85)
  - link_only: decisions/singapore-test-market (0.8)
  - link_only: decisions/certify-partner-engineers-to-connect-to-janus (0.7)
  - enrich_existing: concepts/ai-certification-program (0.75)
  - enrich_existing: people/emma-mccall (0.7)
- Review required:
  - topic_merge: decisions/ (certification-branding-shift.md, certification-not-training.md, role-based-certification-over-generic-training.md, certification-not-training-terminology.md, and related 20+ certification-* decision pages) - The decisions/ folder has accumulated well over a dozen separate pages that restate a small number of underlying certification-programme decisions (certify-not-train branding, Singapore-first, role/persona structure, advisory-only scope, sequencing) across many meetings from 2025-12 through 2026-09. This meeting's digest apply added at least 2-3 more near-duplicates on top of that pile. This is bigger than a single-meeting fix and needs a dedicated consolidation/evolution pass over the whole certification decision cluster, not just this meeting's four new pages.
  - person_merge: people/matthew.md - This meeting's action item and long-horizon notes both depend on 'Matthew' as the Singapore proxy learner, but the vault holds eight distinct Matthew stubs (matthew.md, matthew-castro.md, matthew-dsouza.md, matthew-l.md, matthew-lai.md, matthew-pierce.md, matthew-s.md, matthews.md) and this meeting's digest already flagged that it fell back to the generic low-confidence matthew.md stub. A human or a high-confidence identity-resolution pass should confirm which Matthew is the Singapore solution architect before any people-page enrichment is auto-applied.
