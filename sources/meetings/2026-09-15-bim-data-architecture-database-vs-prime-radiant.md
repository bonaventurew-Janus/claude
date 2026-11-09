---
type: source
source_type: meeting
title: "BIM Data Architecture: Database vs Prime Radiant — 15 Sep 2026"
slug: 2026-09-15-bim-data-architecture-database-vs-prime-radiant
created: 2026-09-15
recorded_at: "2026-09-15T08:30:00Z"
captured_by: bonaventure-wong
attendees: [steve-gray, bonaventure-wong]
duration_min: 24
fireflies_id: 01M2J2VJY1NHQPFEVY7ZSVAN5N
fireflies_url: "https://app.fireflies.ai/view/01M2J2VJY1NHQPFEVY7ZSVAN5N"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:26Z"
parser_version: 6
page_layout: 4
summary: "Steve Gray reported back after working through the BIM source-file package he was given (the files he attributes to Rosa and the PJ group) and his headline conclusion is that BIM is as much a database-management problem as an AI problem: the datasets contain millions of interrelated records, and AI "
topics: [bim-data-architecture, database-vs-knowledge-graph, postgresql, prime-radiant, scale, static-bim, poc-programme, data-sovereignty]
decisions: [test-prime-radiant-before-building-a-bim-database, build-static-bim-before-modelling-time-and-operations]
action_items_count: 2
confidence_overall: medium
original_title: BIM
related: [2026-09-08-ceo-platform-bim-productisation-strategy, prime-radiant, pj-group]
people_review: pending
speaker_resolution: labelled
merged_speaker_ids: [Steve Gray, Steve Gray]
people_binding_sha: 106368c7254a521a
digest_body_sha: c5ca06a48433c246
---

# BIM Data Architecture: Database vs Prime Radiant — 15 Sep 2026

**Source:** Fireflies recording, 24 minutes, with [[steve-gray|Steve Gray]] and [[bonaventure-wong|Bonaventure Wong]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Steve Gray reported back after working through the BIM source-file package he was given (the files he attributes to Rosa and the PJ group) and his headline conclusion is that BIM is as much a database-management problem as an AI problem: the datasets contain millions of interrelated records, and AI systems are strong at analytics but were never built to hold and re-traverse data at that volume. He proposed PostgreSQL as the substrate rather than the reflexive Oracle answer, with PostGIS for 3D and spatial relationships and TimescaleDB for state that changes over time, noting that Postgres keeps SQL compatibility so a later move to Oracle would not be a disaster. Bonaventure Wong pushed back that a standalone database would be siloed and would not compound knowledge across BIMs, and argued for testing Prime Radiant first because its linking behaves as selective memory the AI can pull from. The two converged on a synthesis: the relational store, if needed, becomes an accelerator sitting inside Prime Radiant so Prime Radiant does not have to re-discover connections it has already established. Phasing was reaffirmed as static BIM first - a 3D itemised inventory of hardware, wiring, labelling, provenance and data flows, QA'd with as little human in the loop as possible - with operations as phase two, and it was clarified that device write-back runs on a separate read/write channel rather than through the BIM, which is only a reflection of state. Steve committed to taking the scale question to Michael Bruck and John Austin before any database is designed, stating he has no attachment to his own proposal. Unresolved: whether Prime Radiant can actually carry BIM-scale relationships, and where the data layer would be hosted once it leaves a laptop.

## Decisions and directions

- **Test Prime Radiant as the BIM linkage layer before building a database.** Janus will first test whether Prime Radiant's existing linking can carry the BIM relationship graph, and will only design a dedicated relational store if that test fails. Not fully settled. See [[test-prime-radiant-before-building-a-bim-database]].
- **Build the static BIM before modelling time and operations.** Phase one is a static BIM - a 3D, itemised inventory of hardware, wiring, labelling, provenance and data flows - with time-varying state and operational behaviour deferred to phase two. Not fully settled. See [[build-static-bim-before-modelling-time-and-operations]].

## Action items

### This week

- [ ] **Consult Michael Bruck and John Austin on Prime Radiant's capacity at BIM scale.** Owner: not confirmed. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Steve Gray's review of the BIM source files concluded the datasets contain millions of interrelated records and that AI systems are not built to represent data at that volume efficiently. He allowed that he may be missing something about Prime Radiant, so Michael Bruck (AI tooling) and John Austin (infrastructure) need to settle whether a separate data layer is required before anything is designed.
  - Definition of done: Steve has met both Michael Bruck and John Austin and can state whether Prime Radiant alone can carry BIM-scale relationships, with a recommendation on whether a relational accelerator is required.
  - Depends / related: Depends on Michael Bruck, John Austin, the Prime Radiant platform, and the BIM source-file package supplied via Rosa. Sub-item of the BIM model engine effort.
  - Owner reasoning: First-person commitment, repeated three times in the closing minutes, immediately after Bonaventure said to sit down with Michael. Confidence is held at medium only because Fireflies collapsed both voices onto the single label "Steve Gray", so the attribution is reconstructed from content rather than read off the labels.
  - Parent task: bim-model-engine
  - Related existing tasks: BIM model engine build, Prime Radiant platform work
  - Search terms: prime radiant, bim data layer, michael bruck, john austin, relationship scale
  - Evidence: I will talk to both of them and see, understand from them how they think that a pure AI implementation
- [ ] **Test Prime Radiant as the linkage layer against one POC BIM dataset.** Owner: not confirmed. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: If Prime Radiant's linking can carry BIM relationships, Janus solves the BIM data problem and gains a new value proposition for Prime Radiant as the next evolution of the database. A single real trial locates the bottleneck instead of settling it by argument.
  - Definition of done: One POC dataset has been run through Prime Radiant and there is a written answer on whether the relationships are represented usably and where performance breaks down.
  - Depends / related: Depends on Prime Radiant, the POC source-file package supplied via Rosa, and Michael Bruck. Sub-item of the BIM model engine effort.
  - Owner reasoning: Direct delegation from Bonaventure to the person already holding the source files; Steve accepted by saying he has no religious affiliation to using his proposed database. Held at medium because the delegation was phrased as a suggestion and because the speaker labels are collapsed.
  - Parent task: bim-model-engine
  - Related existing tasks: BIM model engine build
  - Search terms: prime radiant, poc dataset, bim linkage, bottleneck, mesh
  - Evidence: And yeah, try to see if that solves the problem.
- Establish what conversion or preparation the current BIM source files need before Revit and Claude can generate the static BIM end to end, and define how QA is handled with as little human in the loop as possible. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- Steve Gray is visiting in person next week, which is the natural point to close out the database-versus-Prime-Radiant question with Michael Bruck and John Austin. Owner: not confirmed. Raised by an unconfirmed speaker.

### Longer horizon

- **Design the BIM data layer for the scale of a mall, large office tower or mixed-use asset.** Millions of interlinked records - rather than for the volume of a single small building, because an approach validated at hundreds of thousands of connections will not survive tens of millions. Owner: not confirmed. Horizon: quarter.
- Run a deliberately capped POC programme of ten sites, five in Singapore and five in the UK, because each retrofit costs money, and use that window to work out the commercial scale-out model. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- Sequence Prime Radiant from a laptop-local instance to a connected multi-department system with an access hierarchy and hosting, deciding along the way whether it is one brain or multiple intertwined brains, at which point institutional security controls become necessary. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- Replace third-party operational SaaS such as CRM and accounting with Prime Radiant plus purpose-built agents, on the thesis that Janus's own domain knowledge can reconstruct those systems and that other companies will have the same problem. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Position Prime Radiant's mesh and linking as the next evolution of the database, turning the BIM data problem into a product claim rather than an internal engineering choice. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Findings

- The BIM source-file package contains an enormous quantity of files and millions of records pointing at each other. AI systems are strong at analytics and at finding downstream effects, but were never built to represent large quantities of data efficiently, so making the AI re-search the corpus on every question would make even simple queries take hours. (speaker not confirmed)
- Steve Gray's proposed stack is PostgreSQL rather than the reflexive Oracle answer, extended with PostGIS for 3D and spatial relationships and TimescaleDB for state that changes over time. Because Postgres supports SQL, a later forced move to Oracle would not be a disaster. (speaker not confirmed)
- Device control is architecturally outside the BIM. The AI writes back to devices over a separate read/write channel; the BIM is a reflection of what is happening that the AI reads from, not the path through which commands travel. (Bonaventure Wong, not certain)
- Steve Gray brings direct experience of systems at extreme scale from Tencent, where games carried 100 million players a day, and his warning is that a design understood in the context of 500,000 connections stops working when the real number turns out to be 50 million. (speaker not confirmed)
- The POC programme is now framed as ten sites, five in Singapore and five in the UK, deliberately capped because each one requires a retrofit that costs money, which also buys time to work out commercial scale-out. (Bonaventure Wong, not certain)
- **Prime Radiant has already changed how Janus approaches certification and education work.** It ingests volumes of manual content that nobody could realistically read and converts it into programme syllabi and modules. (Bonaventure Wong)
- The differentiator identified for the BIM data layer is not recording that two things are connected, but recording why they are connected - relationships that carry their rationale, so that decisions about connectivity persist as knowledge instead of having to be re-derived. (Bonaventure Wong, not certain)

## Open questions

- Should the BIM data layer be a purpose-built relational store (PostgreSQL with PostGIS and TimescaleDB), or can Prime Radiant's linked knowledge graph carry the relationships on its own? (speaker not confirmed)
- Where will the BIM data layer live once it outgrows a laptop - locally, hosted, or federated - and what data-sovereignty and access-hierarchy constraints apply? (Bonaventure Wong)
- Can Fireflies speaker diarization be trusted for calls where participants join from accounts registered under similar or identical names, and what check should run before a transcript is used as evidence? (Bonaventure Wong)

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M2J2VJY1NHQPFEVY7ZSVAN5N).

## Topics

- bim-data-architecture
- database-vs-knowledge-graph
- postgresql
- prime-radiant
- scale
- static-bim
- poc-programme
- data-sovereignty

## Related

- Project: [[bim-model-engine]] — the BIM build engine whose data layer is the subject of the entire meeting
- Project: [[prime-radiant]] — proposed as the linkage substrate for the BIM instead of a standalone database
- Project: [[singapore-poc-programme]] — POC count cited as ten sites, five Singapore and five UK, constrained by retrofit cost
- Person: [[michael-bruck]] — named as the person Steve must consult on whether a pure AI implementation can hold BIM-scale data
- Person: [[jono-austin]] — named as the infrastructure counterpart for hosting and scale of the BIM data layer
- Person: [[rosa-wu]] — named as the source of the BIM data files and POC examples Steve reviewed
- Vendor: [[postgresql]] — proposed relational substrate for the BIM data layer
- Vendor: [[postgis]] — proposed spatial and 3D extension
- Vendor: [[timescaledb]] — proposed time-series extension for phase two
- Vendor: [[oracle]] — rejected as the default enterprise database answer
- Vendor: [[revit]] — named in the toolchain that consumes the prepared source files
- Vendor: [[claude]] — cited as unable to absorb a single POC dataset unaided

## Related meetings

- related: [[2026-09-08-ceo-platform-bim-productisation-strategy]] — Steve reports back on the BIM source-file package he was handed to test his engine against, which is the document package agreed in that platform review

## Tool mentions

- [[postgresql]] — proposed as the BIM data substrate instead of the default Oracle answer
- [[postgis]] — Postgres plugin proposed to model 3D and spatial relationships between building elements
- [[timescaledb]] — Postgres plugin proposed to model state that changes over time, deferred to phase two
- [[oracle]] — named as the reflexive default database answer and explicitly rejected, though SQL compatibility keeps it as an exit
- [[revit]] — named alongside Claude as part of the toolchain the prepared source files must feed to produce the finished BIM
- [[claude]] — cited as the AI system that a single POC dataset would choke on its own

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Steve Gray: Fireflies gives this name to more than one voice; currently `steve-gray`. Email steveg@janusd.com is on no person page; steve-gray is the parser's choice; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Steve Gray: Fireflies gives this name to more than one voice; currently `steve-gray`. Email wwgsteve@gmail.com is on no person page; steve-gray is the parser's choice; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Unattributed until confirmed: 2 in action items, 2 in decisions, 3 in findings, 1 in long horizon, 1 in open questions, 2 in this week

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.
