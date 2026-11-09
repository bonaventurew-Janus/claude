---
type: source
source_type: meeting
title: "CEO Platform Review: BIM Productisation Strategy — 8 Sep 2026"
slug: 2026-09-08-ceo-platform-bim-productisation-strategy
created: 2026-09-08
recorded_at: "2026-09-08T08:45:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, euclid-wong, michael-bruck, lysander-liu, andrew-soane, jono-austin, unidentified-steve]
duration_min: 77
fireflies_id: 01M2032S4ZK8VZXEHW0G45XFP9
fireflies_url: "https://app.fireflies.ai/view/01M2032S4ZK8VZXEHW0G45XFP9"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:24Z"
parser_version: 6
page_layout: 4
summary: "Bonaventure Wong convened the platform team around Steve's prototype BIM tooling to set direction on productising BIM as a revenue stream ahead of the October POC wave"
topics: [bim-productisation, live-bim, digital-twin, self-serve-pipeline, engineer-certification, data-dictionary, revenue-streams, poc-pipeline]
decisions: [bim-accuracy-before-operating-dashboards, position-bim-as-live-bim-through-operations, position-janus-as-data-company-not-proptech, own-component-library-not-3d-modelling, functional-names-for-ai-agents]
action_items_count: 2
confidence_overall: medium
original_title: Platform CEO - Conference Room 8G
related: [2026-09-07-ceo-roundtable-poc-and-knowledge-bank, bim-productisation]
parent_meeting: 2026-09-07-ceo-roundtable-poc-and-knowledge-bank
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-steve]
people_binding_sha: e16ad93b03d918cc
reparse_requested: people-labels
digest_body_sha: e8e7c2723d9953ba
---

# CEO Platform Review: BIM Productisation Strategy — 8 Sep 2026

**Source:** Fireflies recording, 77 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[euclid-wong|Euclid Wong]], [[michael-bruck|Michael Bruck]], [[lysander-liu|Lysander Liu]], [[andrew-soane|Andrew Soane]], [[jono-austin|Jono Austin]] and Unidentified speaker (unconfirmed: Steve). Not yet confirmed: Unidentified speaker. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong convened the platform team around Steve's prototype BIM tooling to set direction on productising BIM as a revenue stream ahead of the October POC wave. Steve demoed real-time analysis "skills" built on a synthetic IFC (open-standard Revit) 10-storey building: HVAC cost against Singapore outside temperature and thermostat set point, elevator placement, and cross-portfolio revenue comparison. The CEO's framing is that BIM creation, not analysis, is the cost and time bottleneck: the goal is human-out-of-the-loop ingestion where certified third-party architects and engineers upload source documents and the engine produces the BIM, with a staged portal and client sign-off gates for stickiness. Positioning was set as "live BIM" spanning design, construction and upgrade - the industry stops at design and construction, and operators such as JLL and hospitality players do not use BIM because nobody bridged it to operations - and Janus is to be sold as a data/knowledge company rather than proptech. Michael Bruck challenged whether a BIM is only a point-in-time snapshot, and Jono Austin pressed the two unresolved commercial questions: what makes an asset owner invest in the BIM at gate one when the payback sits years later, and whether a pipeline that depends on certified engineers is genuinely self-serve. The concrete next step is to hand Steve the exact remote document package used to build the Brixos (Abu Dhabi, ~500-key) BIM and compare what his engine produces against the human-in-the-loop build, with the platform data dictionary and the Emma component library to be introduced and ingested into Prime Radiant so the model can map equipment definitions and serial numbers onto BIM components.

## Decisions and directions

- **Build BIM accuracy first, dashboards second.** The first stage of the BIM programme is to build the BIM as accurately as possible and join the physical data to the digital twin; operating dashboards are built on top only after that. Not fully settled. See [[bim-accuracy-before-operating-dashboards]].
- **Position the offering as a live BIM covering design, construction and upgrade.** Janus will pitch a "live BIM" that extends beyond design and construction into operations and upgrade, and will sell the bridge to the operating side rather than a static model. Not fully settled. See [[position-bim-as-live-bim-through-operations]].
- **Position Janus as a data company, not proptech.** Janus is to be presented as a data and knowledge company that happens to do BIM, explicitly not as proptech. Not fully settled. See [[position-janus-as-data-company-not-proptech]].
- **Own the component library and data dictionary, not the 3D modelling.** Janus's sellable asset is ownership of the component library and data dictionary inside Prime Radiant - the knowledge of how equipment fits and behaves - not 3D modelling capability. Not fully settled. See [[own-component-library-not-3d-modelling]].
- **Give AI agents functional names, not human names.** Janus's AI agents will be named functionally rather than given human first names. Not fully settled. See [[functional-names-for-ai-agents]].

## Action items

### This week

- [ ] **Rebuild Brixos BIM from shared documents and report engine versus human effort.** Owner: Steve (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The self-serve BIM thesis depends on how much of a model the engine can derive from client documents alone. Benchmarking the engine against the human-built Brixos BIM converts the thesis into a measured number and defines the exterior gate before interiors are attempted.
  - Definition of done: A BIM derived from the Brixos documents exists with a written comparison of engine-generated versus human-in-the-loop content and elapsed time, and the team agrees whether gate one is passed.
  - Depends / related: Depends on Rosa Wu sharing the Brixos document package, the platform data dictionary and component library, and the Emma library being ingested into Prime Radiant. Owner is external advisor Steve, so no Monday account exists for assignment.
  - Owner reasoning: The CEO asked for the file to be handed to Steve to see what he does with it, and Steve responded in the first person that he should be able to derive the information from it. Steve is an external technical advisor with no roster slug, so assignee_slug is null.
  - Parent task: BIM productisation - from-documents BIM benchmark
  - Related existing tasks: BIM model engine, BIM productisation
  - Search terms: Brixos, IFC, BIM engine, human-in-the-loop, benchmark
  - Evidence: Just give him the file and see what he does.
- Introduce the platform data dictionary and component library to Steve at the session scheduled for the following day. Owner: Janus platform side (speaker unidentified).
- Ingest the existing Emma component library and data dictionary into Prime Radiant so the model can use it directly. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- **Capture the user stories and personas.** Building engineer, architect, security - that the persona-specific dashboards must serve. Owner: the team.

### Longer horizon

- Build a human-out-of-the-loop BIM creation pipeline in which certified third-party architects and engineers submit source documents and the engine produces the BIM, with a staged portal and client sign-off gates to make the experience sticky. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **Stack multiple revenue streams on technology Janus already has.** BIM creation, engineer certification, live project management, and subscription services - to hold cost of goods down and fund autonomous asset operation. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- Open a domain-specific professional AI model for architects and civil engineers, analogous to Anthropic opening its model, sold to enterprise rather than consumers. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Build a vendor and tenant service layer on top of buildings already on the platform.** Autonomous valet parking, event egress management, tenant incentives such as timed food and drink offers - as top-line revenue.
- **Work the October POC wave.** Several potential POCs are queued, one is already running and two more are being evaluated internally by counterparties. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: weeks.

## Blockers

- Human-built BIM creation caps how many buildings Janus can take on at once, which is the stated bottleneck on both cost and time for the whole digital twin programme. Blocks [[bim-productisation]]. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Findings

- **BIM creation is the cost and time bottleneck, not analysis.** Steve's HVAC-cost, elevator-placement and portfolio-comparison modules run in real time as composable skills over an IFC file and were straightforward to build, while producing an accurate BIM at all is what limits how many buildings Janus can onboard.
- Dubai now requires a BIM for building sign-off because regulators no longer want to inspect physically, which mandates BIM demand on the design and construction side but does nothing for the operating side. (not certain)
- The BIM industry charges heavily but its value stops at construction, so asset owners see no return afterwards and operators such as JLL and the large hospitality players do not use BIM at all - nobody has bridged it into operations. (not certain)
- The Janus platform already holds a data dictionary with a definition and serial number for each piece of equipment - chiller, lamp, switch - plus a component library carrying behavioural characteristics and Janus's own non-standard naming conventions, parameterised like a wiki; mapping BIM components onto that dictionary was named the hardest part of the work. (not certain)
- **File-format landscape.** Revit (AutoCAD) is the dominant 3D modelling format, IFC is the open-standard equivalent, and Steve found a San Francisco company that converts between the two; AutoCAD does not do the parametric layer. Inputs can therefore be heterogeneous as long as the output is one standard. (not certain)
- The Brixos BIM in Abu Dhabi (~500 keys) was built entirely remotely from client documents with nobody visiting the site; the rooftop photographs were only needed for texture mapping onto geometry that already existed, and drones are not permitted in the country so aerial capture has to be done by hand. (not certain)
- **Certification is being run as an audit of counterparty capability, not a rubber stamp.** Applicants are assessed through questionnaires for whether they actually have the skill and whether the team they field is right for the job. (not certain)
- **Self-serve dashboard building is already proven elsewhere.** At another company of the CEO's, traders now build their own dashboards without developer involvement, because static dashboards cannot keep up with changing signals and alerts. (Bonaventure Wong, not certain)

## Open questions

- What will make an asset owner or operator invest in the BIM at gate one, before any platform upsell? (Jono Austin)
- Can BIM creation be genuinely self-serve if it depends on certified architects and engineers, and what happens when the counterparty is non-technical? (Jono Austin)

## External / other-department follow-ups

- [ ] **Share Brixos Abu Dhabi BIM source documents with Steve.** Owner: [[rosa-wu|Rosa Wu]] (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Brixos is the only Janus BIM built entirely from remotely supplied documents, which makes it the cleanest baseline for testing whether the engine can reproduce a BIM from the same inputs. Nothing can be benchmarked until Steve holds the original package.
  - Definition of done: Steve has the same digital blueprints and supporting documents Janus received for Brixos, with nothing added from the later site visit, and confirms he can work from them.
  - Depends / related: Depends on the Brixos / Abu Dhabi client document set, Bonaventure Wong's clearance to share it, and Steve's availability. Sits under BIM productisation alongside the BIM model engine work.
  - Owner reasoning: The CEO named 'rosaw' (Rosa Wu) as the person who would share the Brixos case study, then closed the loop with 'let's share that with him'. This is direct delegation by content, but every utterance in this recording is labelled with the room account, so the assignment is inferred from what was said rather than from a speaker label.
  - Parent task: BIM productisation - from-documents BIM benchmark
  - Related existing tasks: BIM productisation, BIM model engine
  - Search terms: Brixos, Abu Dhabi, BIM source documents, case study, Steve
  - Evidence: Okay, let's share that with him.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M2032S4ZK8VZXEHW0G45XFP9).

## Topics

- bim-productisation
- live-bim
- digital-twin
- self-serve-pipeline
- engineer-certification
- data-dictionary
- revenue-streams
- poc-pipeline

## Related

- Project: [[bim-productisation]] — primary subject of the meeting - productising BIM as a revenue stream
- Project: [[bim-model-engine]] — the from-documents BIM generation engine Steve is prototyping
- Project: [[certification-programme]] — certifying third-party architects and engineers to prepare BIM inputs
- Project: [[keppel-bim-certification]] — Keppel named as the counterparty the certification audit runs through
- Decision: [[productise-bim-as-standalone-offering]] — extended in this meeting with the live-BIM and multi-revenue-stream framing
- Decision: [[certification-not-training]] — restated - 'no more training, they already know', certification instead
- Person: [[rosa-wu]] — named to share the Brixos document package with Steve
- Person: [[emma]] — the existing component library and certification programme work is attributed to her
- Vendor: [[jll]] — cited as a large operator that does not use BIM because nobody bridged it to operations
- Concept candidate: Live Bim — defined in the meeting as a BIM extended through operations and upgrade with physical asset data joined to the model
- Concept candidate: Data Dictionary — defined as per-equipment definitions and serial numbers in the Janus platform that BIM components must map onto

## Related meetings

- parent: [[2026-09-07-ceo-roundtable-poc-and-knowledge-bank]] — opened as 'just echoing yesterday's meeting' and referred back to the meeting where certification was first raised

## Tool mentions

- [[ifc]] — open-standard model format Steve built the prototype building in
- [[revit]] — dominant BIM format Janus must accept as input
- [[autocad]] — owns the 3D modelling layer but not the parametric layer
- [[monday-com]] — cited as the visible-progress surface the BIM portal should imitate
- [[claude]] — agent runtime referenced for skills and agent naming
- [[anthropic]] — model-opening precedent for a professional AI model for architects

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- Jono Austin: inferred from context; currently `jono-austin`. Email jona@janusd.com is on no person page; jono-austin is the parser's choice.
- Steve: could be more than one person; candidates: `steve`, `steve-g`, `steve-gray`, `steve-grey`, `steve-kramer`, `steve-monaghan`, `steve-monahan`. Inferred from context; 7 people are called Steve.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.
