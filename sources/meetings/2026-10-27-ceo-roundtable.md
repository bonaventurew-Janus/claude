---
type: source
source_type: meeting
title: "CEO Roundtable: POC Scale-Up and Certification — 27 Oct 2026"
slug: 2026-10-27-ceo-roundtable
created: 2026-10-27
recorded_at: "2026-10-27T06:00:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jdg-cr02, michael-bruck, emma-mccall, rosa-wu, joyce-woo, jono-austin, euclid-wong, theresa-wong, ann-greed, unidentified-steveg, unidentified-legal]
duration_min: 114
fireflies_id: 01M58QF0Y3QRKXXJHXNVDSR0EZ
fireflies_url: "https://app.fireflies.ai/view/01M58QF0Y3QRKXXJHXNVDSR0EZ"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-12-16T07:40:11Z"
parser_version: 6
page_layout: 5
summary: "Bonaventure is setting a Q1 deadline: the POCs convert to contracts by end of January, and the certification programme has to be ready before they do"
topics: [certification-programme, bim-delivery, poc-to-contract, platform-instrumentation, prime-radiant, singapore-uk-rollout, model-agnostic-ai, revenue-unbundling]
decisions: [bim-near-term-scope-is-blueprint-conversion, build-platform-usage-instrumentation-in-house, in-person-module-support-before-singapore-move, free-certification-for-poc-partner-engineers, decouple-context-layer-in-the-architecture-now]
action_items_count: 6
confidence_overall: medium
original_title: CEO RoundTable
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-steveg, unidentified-legal]
merged_speaker_ids: [jdg-cr02@janusd.com]
people_binding_sha: 4c5c74ddf3818399
meeting_qa_blocked_count: 4
meeting_qa_version: 1
meeting_qa_score: 0.78
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "ambiguous_source, person_merge"
fact_checked_at: 2026-11-26
fact_checked_claims: 47
reparse_requested: people-labels
related: [certification-programme]
digest_body_sha: b7427e3de27d289d
---

# CEO Roundtable: POC Scale-Up and Certification — 27 Oct 2026

**Source:** Fireflies recording, 114 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[jdg-cr02|jdg-cr02 DXB Office]], [[michael-bruck|Michael Bruck]], [[emma-mccall|Emma McCall]], [[rosa-wu|Rosa Wu]], [[joyce-woo|Joyce Woo]], [[jono-austin|Jono Austin]], [[euclid-wong|Euclid Wong]], [[theresa-wong|Theresa Wong]], [[ann-greed|Ann Greed]], Unidentified speaker (unconfirmed) and Unidentified speaker (unconfirmed). Not yet confirmed: Unidentified speaker, Unidentified speaker. Written by janus-brain from the transcript.

## Summary

Bonaventure is setting a Q1 deadline: the POCs convert to contracts by end of January, and the certification programme has to be ready before they do. He closed the BIM question in the meeting — near-term BIM work is converting blueprints into what the team already produces manually, only faster, with conversational and discrepancy-finding BIM pushed onto the roadmap. The certification trial module (heard as DS004) goes to internal trial users next week, the pilot DE task set follows with a handover from the AI office to training, and the Dubai support team moves to Singapore around mid-November, with in-person support for module production taking priority over anything that can be done remotely before they go.

The unresolved thread is instrumentation and context. The platform captures building signals but nothing about how humans use it, so there is no usage data to feed back into Prime Radiant; the room argued Google Analytics versus purpose-built capture and Bonaventure ended it by ruling that the capture is built in-house, taking the tooling choice offline and asking Michael to come back with what it needs, with Rosa providing access and John covering infrastructure. The architecture for decoupling the context/knowledge layer, the portability of a certified engineer's record across markets, and the language question beyond English all stayed open. Speaker labels are broken for this recording: two voices share the 'jdg-cr02 DXB Office' room account, so most statements here are deliberately left unattributed.

## Decisions and directions

- **Near-term BIM work converts blueprints faster, it does not query or hunt discrepancies.** BIM delivery stays focused on reproducing the existing manual blueprint-to-model conversion much faster and feeding the MEOS platform and DTX, with conversational query and discrepancy detection deferred to the roadmap. See bim-near-term-scope-is-blueprint-conversion.
- **Build the platform usage instrumentation in-house rather than outsource or buy it.** Usage capture for the platform will be built by Janus Digital itself rather than handed to the China development team or served by Google Analytics, with the specific tooling and any UI rebuild to come back as a proposal on the development roadmap. Not fully settled: the build-versus-buy call was made, but the tooling choice and whether a new UI is needed were explicitly taken offline for Michael to come back on, so scope, cost and owner of the build itself are still open. See build-platform-usage-instrumentation-in-house.
- **In-person support for the certification modules comes before the Dubai team ships to Singapore.** The delivery team supporting module production in Dubai stays in person until that work is covered, and anything that can be done remotely yields to it, with the move to Singapore expected around mid-November and driven by client POC timing. See in-person-module-support-before-singapore-move.
- **Certification is free for POC partner engineers during the POC phase.** Engineers from POC clients and partners go through the certification tracks at no charge for now, so the programme earns data points and feedback before it is ever priced. Not fully settled: said in passing and hedged with 'for now'; no end date, no pricing model and no agreement on what happens when the POC converts to a contract. See free-certification-for-poc-partner-engineers.
- **Design the context layer as a separable product while the architecture is still a blank sheet.** The knowledge and context layer - every decision, strategy and outcome a connected building generates - is to be architecturally decoupled from the platform now, quietly and without being named to clients, rather than retrofitted after the POCs scale. Not fully settled: direction was set but nothing was costed or scheduled - Bonaventure asked Michael, Rosa and John to work out what it would take and come back, and said explicitly it does not have to be built now. See decouple-context-layer-in-the-architecture-now.

## Action items

### This week

- [ ] **Manage the JLL and Procter and Gamble engagement into two POCs.** Owner: [[joyce-woo|Joyce Woo]] (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: JLL's mandate for Procter and Gamble is the route into a global facilities account and two new POCs, one of which sits in the UK market the company wants to prove.
  - Definition of done: Both POCs scoped with named counterparts and start dates.
  - Depends / related: Depends on the JLL AI strategy lead in London and on Singapore delivery capacity; connects to the Resorts World Sentosa CEO meeting on 10 November.
  - Owner reasoning: Direct assignment by Bonaventure, naming Joyce; joycew@janusd.com is on the invite. She did not speak, so there is no first-person confirmation, and the sentence sits next to the Resorts World Sentosa mention so the exact boundary of her remit is inferred.
  - Parent task: Singapore POC programme
  - Related existing tasks: Singapore Poc Programme, Janus Uk Market Entry
  - Search terms: JLL, Procter and Gamble, London POC, Singapore innovation building
  - Evidence: Bonaventure Wong [89:38]: So Joyce is going to manage that with the JL, you know, because we've done a POC in China with Proclin Gamble.
- **Infrastructure roadmap goes round.** The drafted country-by-country deployment plan, which front-loads investment so each new market deploys automatically rather than through manual build and deployment steps, is to be shared this week. Owner: John.
- **Instrumentation tooling moves offline.** Michael, Rosa and John settle the capture approach away from the roundtable and bring a single answer back. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- **Pick three POC individuals for the certification track.** They follow it end to end and become the trainers inside their own organisation. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- **Resorts World Sentosa CEO meeting on the 10th.** The next validation conversation after last Friday's JLL session. Owner: [[joyce-woo|Joyce Woo]]. Raised by [[bonaventure-wong|Bonaventure Wong]].

### Longer horizon

- **POCs become contracts by end of January.** The certification programme, the delivery team and the BIM path all have to be ready before that gate. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **BIM production at a thousand models a month.** The real test of certification and delivery scalability, roughly three to six months out. Horizon: quarter.
- **Uber for engineers.** Certification that travels with the individual across markets, tracks and employers, creating stickiness rather than tying a record to one deployment. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Unbundle the three revenue streams.** Platform subscription, BIM as a service and operations are currently sold as one bundle, hiding value and losing revenue. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Context as a new asset class.** The knowledge a connected building generates becomes an intangible balance-sheet asset clients can use for financing, insurance and REIT purposes. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Singapore hires as the first module test bed.** The incoming SDC and project manager do user acceptance testing as onboarding, then train their UK equivalents. Horizon: weeks.
- **An architect-facing model ahead of construction.** Professionals use the model for pitches, tenders and a first BIM iteration, two to three years out, feeding a construction funnel. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.

## Blockers

- There is no instrumentation in the platform, so no usage data exists to collect or ingest, and nobody has been named to install it. Blocks [[prime-radiant]]. Owner: [[michael-bruck|Michael Bruck]].
- No completion date can be given for the three certification tracks until module production is split so that review is not a single person's queue. Blocks [[learning-tracks-certification-programme]].

## Findings

- **Certification scope is 72 tasks.** The full platform implementation line across all three roles, with one learning module mapped to each task. (not certain)
- **AI drafts the module, humans review it.** Review is where the effort now sits, and ChatGPT review and human review produce different but complementary feedback.
- **Which model you may use depends on the market.** Endura's validation was that geopolitics decides model access, and clients want the same knowledge without choosing a model. (Bonaventure Wong)
- **The platform has no usage instrumentation.** Building signals are captured, human behaviour is not, so there is nothing to ingest.
- **Usage data is too thin to analyse.** One POC, and the heaviest users are the internal testers rather than clients. (not certain)
- **Clients' BIMs are built then abandoned.** A Genting development board member said many owners no longer know where their model is, while Dubai now signs off inspections against it. (Bonaventure Wong, not certain)
- **Prime Radiant drafted a forwardable follow-up.** The JLL contact passed the AI-written message straight on to the firm's global AI strategy lead. (Bonaventure Wong, not certain)
- **A new BIM architecture is emerging.** An LLM trained to be the building, rather than a database managed by LLM agents, is reportedly working better. (not certain)
- **Knowledge is the vehicle, not the product.** Endura's question - what is your product - forced the distinction with the platform's look, feel and features. (Bonaventure Wong, not certain)

## Open questions

- How should the certification system be architected so an engineer's certification and learner record travels with them between markets - for example Singapore to Vietnam - given data-privacy constraints and single- versus multi-tenancy requirements? (Bonaventure Wong)
- How will the certification tracks be delivered in languages other than English as Janus Digital enters non-English markets? (Bonaventure Wong)
- Who carries responsibility for project outcomes when a certified client team delivers the implementation after the POC?
- Will client learners take the certification tracks as solo self-paced learning or in a classroom setting? (Bonaventure Wong)

## Context

- **BIM scope.** The near-term task is converting blueprints into the model the team already builds manually, only faster. Bonaventure closed this twice, at 16:53 and again at 102:06, which supersedes the queryable-BIM and discrepancy-finding direction argued earlier in the hour.
- **Certification timing.** No end date yet. The trial module goes to internal trial users next week, the pilot DE task set follows with a handover from the AI office, and a firm answer waits on a production split agreed the same afternoon.
- **Usage instrumentation.** Built in-house, not bought. The Google Analytics option was rejected on granularity; Bonaventure stopped the tooling argument, sent it offline and asked for a proposal that goes on the development roadmap with a budget.
- **Context decoupling.** Architect it now, quietly. Michael, Rosa and John are to work out what it would take in tools and capital before the first POCs land, and come back with it rather than build anything yet.
- **Dubai support team.** Moves to Singapore mid-November, driven by client POC timing, and in-person module support comes before anything that can be done remotely.
- **Near-term focus.** POCs, and only POCs. Bonaventure ended on converting the Singapore and UK POCs into contracts within two quarters, with everything long-horizon explicitly set aside as distraction.
- **Should near-term BIM work pursue a queryable, conversational BIM or replicate the manual conversion faster?**
  - jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Argued the interesting frontier is algorithmically generating a 3D BIM you can query and talk to, and later that the right architecture is an LLM trained to be the building rather than a database managed by LLM agents. (16:25, 93:32, 94:21)
  - Bonaventure Wong: Said the deliverable is the digital twin as sold today, not a queryable model; querying is a roadmap feature. At the end he restated it: the task is not to find discrepancies but to reproduce the manual conversion much faster, and new capability should be pulled by client demand, not invented. (16:53, 17:04, 102:06, 103:54)
  - Agreed: Bonaventure ruled for conversion speed: the BIM must land in the MEOS platform and be ingested into DTX exactly as produced manually today, with query and conversation kept as a roadmap feature.
- **Are the existing DWG floor plans reliable enough to be the source of truth for BIM conversion?**
  - jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Said that comparing the DWG files against site photographs shows the floor plans are wrong, and worried that old or incorrect drawings are worse than none because they are counterproductive. (96:42, 98:01)
  - jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified] (speaker unconfirmed): Disagreed: the floor plans are correct and only the roof and wall decoration are missing from the pictures. Proposed combining the delivery engineer's site photographs with the drawings, and said in practice a client always has one of Revit, DWG or IFC. (96:26, 97:30, 98:09)
  - Bonaventure Wong: Cut the comparison short: the blueprint is the truth, conversion is the task, and discrepancy hunting is not what the POCs are paying for. (101:52, 102:06)
  - Agreed: Bonaventure settled it by instruction rather than by evidence: the blueprint is treated as the truth and the job is conversion. Whether the plans are in fact wrong was never checked.
- **Does LLM hallucination undermine an LLM-based BIM?**
  - Bonaventure Wong: Challenged the approach on hallucination: the model may say the plans are wrong when they are not, and asked whether anyone had actually checked, warning that an unverified answer changes the strategy built on it. (98:32, 98:51)
  - jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Agreed models hallucinate, but said this is not a pure language model: the front end is computer vision, the agent spins up or pulls in quantitative tools, and hallucination shows up on opinion-shaped tasks rather than on data manipulation. (99:07, 99:16, 100:05, 100:45)
  - Not settled: The technical answer was accepted in the room but no verification was agreed; it depends on someone actually checking the model's output against the drawings, which Bonaventure asked for and nobody committed to.
- **How should platform usage be captured — Google Analytics, the China development team, or purpose-built in-house instrumentation?**
  - jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Said there is no instrumentation at all today, so nothing can be ingested; Google Analytics will not give screen- and function-level granularity because it is built for marketing funnels, and a flexible purpose-built capture is better. (67:52, 70:50, 71:20, 71:37)
  - jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified] (speaker unconfirmed): Offered two routes — put a Google Analytics plugin into the platform, or give the requirements to the developers in China — and argued the SDC chatbot already collects intent, because users who cannot find a function type the question in natural language. (68:06, 70:03, 71:09)
  - Bonaventure Wong: Ruled that the capture is built in-house so the company keeps its own direction, then stopped the tooling argument, sent it offline, and put any rebuild onto the development roadmap with a budget and a short-term return. (70:16, 72:04, 72:46)
  - Not settled: Half decided. Build in-house rather than hand it to the China developers was agreed; the tooling choice was explicitly taken offline, with Michael to come back with what it needs and whether a UI rebuild is required.
- **Who is accountable for delivery outcomes once certified client teams run projects after the POC?**
  - jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified] (speaker unconfirmed): Warned that if the delivery team is entirely the client's, Janus Digital is not the responsible entity, yet a failed project will be blamed on the product rather than on the client's people. Also warned against certifying people months before they implement, because the knowledge decays and they have to retrain. (46:06, 50:37, 51:00)
  - Bonaventure Wong: Accepted the risk but refused the headcount answer: certification quality plus heavy early high-touch is the control, and the first certified client engineers become the trainers for their own organisation. Said building a delivery headcount would price the company out of its own market. (51:17, 52:03, 52:16, 47:07)
  - jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified] (speaker unconfirmed): Added a realistic-expectations condition: the first client-run projects must be watched closely for repeated gaps against the standard, and that feedback fed back structurally, heaviest in the first six months. (57:19, 57:51, 58:21)
  - Not settled: Bonaventure's answer was posture rather than mechanism — make the certification good enough, stay high-touch early, and do not build headcount — with no agreement on where responsibility sits when a client-delivered project underperforms.
- **Should the roundtable's planning horizon be the next two months or the next 18-24 months?**
  - jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Pushed back on the long frame — four months is an eternity in this field and the worry should be the next two months. (88:23, 88:28)
  - Bonaventure Wong: Held that the architecture has to be laid now while it is a blank sheet, because the investment increments are nominal, but agreed the deliverables are all short-term and ended the meeting on POC conversion within two quarters. (87:09, 102:26, 112:22)
  - Agreed: Both, in sequence: Bonaventure kept the 18-24 month architecture and reinvestment framing but closed the meeting on POCs only, explicitly naming shiny long-horizon work as a distraction that delays rollout.

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources and the vault on 26 Nov 2026. Legal and regulatory points are a starting brief for Legal, not legal advice.

| Claim | Finding |
|---|---|
| The BIM part of the work is, the speaker thinks, another three to six months away (Bonaventure) (the speaker was unsure) | Unverified. Not in the vault. He gave a rough estimate for the BIM work; no page records a three-to-six-month timeline for it. |
| The number of POCs is going to be 10 at most (Bonaventure) | Unverified. Not in the vault. No page before the meeting caps the number of POCs at 10; the figure appears only in this meeting. |
| The certification learning-module trial is currently in its second build, which involves refinement and prototyping (jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Consistent with [[2026-10-19-townhall]], [[baseline-module-production-time-before-committing-certification-timeline]]. The 19 Oct town hall page says the DS004 trial module is built and in refinement, and the 28 Oct decision page says the trial module is still being prototyped and reiterated. Neither page numbers the builds, so 'second build' is unconfirmed. |
| The full delivery line for implementing the platform is approximately 72 tasks across all three roles, which would equate to one learning module per task (jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Consistent with [[2026-10-19-townhall]]. The 19 Oct town hall page records three delivery roles (project manager, digitalization engineer, solution delivery consultant) on a 72-task delivery line, with a learning module eventually needed for each task. |
| In the internal video-creation tooling, rendering a video to an MP4 file can be done in the background after a quick preview (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The only related page is a stub for Hyperframes, described as a video animation and preview tool driven by Claude. No page describes the render-to-MP4-in-the-background workflow. |
| The training-content tooling has already ingested the source knowledge and built a wiki of it (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records that the training-content tooling has ingested the source knowledge into its own wiki. The vault's wiki pages describe the institutional-memory system, which is a different thing. |
| Just yesterday the team looked at definite guidelines for following certain methodologies consistently through any learning module (jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records a session the day before the meeting on guidelines for following methodologies across learning modules (PM or SDC tracks). |
| The company is currently partitioning part of its AWS environment (Bonaventure) | Unverified. Not in the vault. The 27 Aug sync page records AWS partitioning as a plan for the portal, but no page independent of this meeting confirms it is under way. |
| The AWS partition and autopilot set-up is currently still on an internal trial basis, to check usage, bandwidth and AWS cost increase (Bonaventure) | Unverified. Not in the vault. No page independent of this meeting says the AWS partition and autopilot set-up is on an internal trial to check usage, bandwidth and cost. |
| An API was established yesterday (in the autopilot/chatbot work) (Bonaventure) | Unverified. Not in the vault. No page records an API being established for the autopilot or chatbot on 26 October 2026. Searches for the autopilot chatbot API found nothing relevant. |
| There is not yet a really solid architecture design for the certification component and what backs it (Bonaventure) | Unverified. Not in the vault. No page holds an architecture design for the certification component. That is consistent with his remark that none exists, but the vault cannot confirm it. |
| Keppel asked the company how much technical support it would give them (Bonaventure) | Consistent with [[how-much-technical-support-will-janus-digital-commit-to-giving-keppel-as]]. The question page records Keppel asking how much technical support Janus Digital would give them, and Bonaventure deferring the answer to a sit-down discussion. It does not record the answer he described here. |
| The company has not yet introduced the certification programme to any client so far (Bonaventure) | Unverified. Not in the vault. No page records whether the certification programme has been shown to any client; the decision page of 2026-10-19 only covers moving from trial to pilot to production. Looked for a client introduction or pitch of certification. |
| The company currently has just one POC (jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The speaker means one POC producing usage data, and no page says how many POCs have live users. The vault lists several Singapore POCs as locked or planned on 2026-09-01 (Keppel, OUE, the Foo family and PAG), which does not settle how many are in use. |
| The speaker thinks the platform has no instrumentation tracking how people use it (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No vault page describes whether the existing platform has usage tracking or instrumentation. Looked for platform analytics or monitoring in project and decision pages. |
| Google Analytics will not give the level of granularity needed to track which screens and functions users choose in the platform (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Wrong. Google Analytics 4 can record in-app interactions. Its app streams collect a screen_view event automatically (with screen name and class), and you can define custom events for any interaction, such as a function being chosen. Custom events need to be implemented and don't appear in most standard reports without custom reports or explorations. ([About events](https://support.google.com/analytics/answer/9322688), [Automatically collected events](https://support.google.com/analytics/answer/9234069)) |
| Google Analytics is not designed for user-interface analysis; it is a marketing tool measuring things like time on page and purchases (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. Google's documentation describes GA4 as measuring any interaction on a website or app, not only marketing activity, though it does offer marketing features such as key events for evaluating channel performance. It can be used for UI interaction analysis through screen_view and custom events, but it is a general analytics tool and not a dedicated product-analytics one. No Google page opened says it is designed only for marketing. ([About events](https://support.google.com/analytics/answer/9322688), [Automatically collected events](https://support.google.com/analytics/answer/9234069)) |
| The new extension of the Genting resort is an 8 billion Singapore dollar development (Bonaventure) | Unverified. No explanation was given for the finding. ([Genting Singapore increases Resorts World Sentosa expansion investment](https://blooloop.com/theme-park/news/genting-singapore-resorts-world-sentosa-expansion-investment-increase)) |
| Winston, who is giving the company access, is on the board of Genting and the resort, and on the development board for the new extension (Bonaventure) | Consistent with [[winston]], [[resorts-world-sentosa-opportunity]]. Winston's person page records him as a board member at Genting's Resorts World Sentosa property and the route into it, with a Genting development-board affiliation. The vault does not record the new extension's S$8 billion size, which is not part of this claim. |
| In Dubai the municipalities are now using a live BIM to sign off inspections (Bonaventure) | Unverified. Dubai Municipality sources opened describe BIM-based automated auditing of design models at the permit stage (first permit issued under it, announced 2023-10-18), but none says inspections are signed off using live BIM models. |
| Last week the company had a conversation with JLL and with Endura (Bonaventure) | Unverified. Not in the vault. No page records a conversation with JLL or a second named party in the week before 27 Oct 2026. The first JLL introduction call is recorded on 2 Nov 2026, and the transcript's 'Endura' name is unclear. |
| The company is meeting the CEO of Resorts World Sentosa on the 10th (Bonaventure) | Consistent with [[resorts-world-sentosa-opportunity]]. The Resorts World Sentosa project page records that on 10 Nov 2026 Joyce Woo met the RWS CEO in a side meeting, which matches the planned meeting on the 10th. The speaker said Joyce would manage it. |
| The company has done a POC in China with Procter and Gamble (Bonaventure) | Unverified. Not in the vault. No page confirms a completed POC in China with Procter & Gamble. The P&G vendor page (2 Nov 2026) calls P&G a target end-client with no pilot agreed, and the nearest China delivery recorded is a Beijing mall, not P&G. |
| JLL is Procter and Gamble's global facility service provider, managing all their facilities globally (Bonaventure) | Consistent with [[jll-pg-london-corporate-office-poc]], [[procter-and-gamble]]. The P&G London POC page records JLL as P&G's outsourced facility manager, running integrated facilities management for its corporate portfolio since 2003 in more than 60 countries. The P&G vendor page adds that the manufacturing contract is believed to sit with another provider, so 'all their facilities' is wider than the record. |
| JLL has approached the company about delivering their mandate to Procter and Gamble because the company is outside China (Bonaventure) | Unverified. Not in the vault. The vault records the JLL introduction on 2 Nov 2026 but not why JLL approached the company, nor that being outside China was the reason. Looked for JLL's stated motive in the JLL and P&G pages. |
| The company had a meeting with JLL last Friday which was very fruitful (Bonaventure) | Unverified. Not in the vault. No page records a JLL meeting on Friday 23 October 2026. A 26 October page lists securing a London meeting with JLL's global digital strategy lead as still to do, and the P&G London project page dates the first introduction to JLL's global technology function to 2 November. The speaker may have meant a different JLL contact. |
| Diego, the company's contact, said he forwarded the AI-drafted email to James (Bonaventure) | Unverified. Not in the vault. No page records the contact Diego forwarding an AI-drafted email to James. This is an anecdote about a personal exchange that no page covers. |
| The company did the same AI-drafted forwardable message approach with CBRE (Bonaventure) | Unverified. Not in the vault. The CBRE pitch of 16 October records CBRE's sponsor committing to introduce Janus to a CBRE contact. It does not record an AI-drafted message prepared for the contact to forward on. |
| Building an LLM trained to be the BIM is working much better than the previous design of a database managed by LLM agents (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No design or decision page compares an LLM trained as the building with a database managed by LLM agents. Only write-ups of this meeting mention the idea. |
| The floor plans are wrong, judging from photographs downloaded from Brixo's site (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The speaker's view is that the floor plans are wrong, judging from photographs of the Brixo/Rixos building. No vault page other than the meeting's own records compares the DWG floor plans with site photographs. |
| The floor plans are actually correct; only the roof and wall decoration are missing from the picture (jdg-cr02 DXB Office [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The second speaker said the plans are correct and only the roof and wall decoration are missing from the picture. No vault page records a check of the floor plans against the photographs, so this cannot be confirmed or refuted. |
| LLMs hallucinate (Bonaventure) | Confirmed. Large language models do produce plausible but false statements. OpenAI's research post of 2025-09-05 says hallucinations remain a fundamental challenge for all large language models, though they are less frequent in newer models. ([Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)) |
| AI agents tend to do synthesis and analysis of numeric data very well, and hallucinate mainly when asked for opinion-like output (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. No source opened compares agent accuracy on numeric analysis with opinion-like output. OpenAI's hallucination research ties errors to arbitrary facts and to guessing incentives, and does not say numeric work is done very well. |
| AI agents are much, much better now than a year ago (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Confirmed. Measured capability of AI agents has risen quickly: METR reports the length of tasks agents can complete doubling roughly every 7 months, with faster doubling on some benchmarks (under 3 months), i.e. about 1-4 doublings a year. METR notes its own figures are dated (March 2025) and the exact rate is debated. ([Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)) |
| AI agents can write Python code much, much faster than people (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. No source I opened compares AI and human speed at writing Python. METR measures agents against human completion time and says the best agents cannot yet substitute for human labor on substantive projects, so the answer depends on the task and on whether the output needs review. |
| Endura's validation was that not every market is allowed to use the AI model it has been given (Bonaventure) | Unverified. Not in the vault. No vault page records Endura's validation finding that some markets may not use the model they are given. The Endura partnership one-pager of 21 Oct 2026 only says the platform works with Claude, GPT, Gemini or AWS agents and keeps separate vaults per market, which does not settle it. |
| As described in the Endura conversation, a Hong Kong team will use Gemini because that is what they are allowed to use (Bonaventure) | Unverified. Not in the vault. He said his Hong Kong team will use Gemini because it is what they are legally allowed to use. No page records a Hong Kong model restriction. The Jan 2026 tooling-policy meeting names Gemini as a standard tool and leaves the Hong Kong territory open, but says nothing on what Hong Kong may use. |
| A lot of the sensitive CEO material is kept on the speaker's laptop, not on the cloud (Bonaventure) | Unverified. Not in the vault. No page says where the CEO's sensitive material is kept. A July meeting page describes shared vaults in the cloud plus local vaults, but not what sits on the speaker's laptop. |
| GitHub is the company's backup (Bonaventure) | Unverified. Not in the vault. The vault's GitHub vendor page is an unfilled stub. A 6 July meeting page describes GitHub as the canonical master record for the tech-stack knowledge, which is a different role from the backup the speaker described. |
| JLL and CBRE, especially CBRE, have been talking about outcome-based pricing with their clients (Bonaventure) | Unverified. Not in the vault. Vault pages record Janus pitching outcome-based pricing to CBRE (the 16 Oct 2026 CBRE pitch has an open question on whether CBRE will engage with it). None records JLL or CBRE discussing outcome-based pricing with their own clients. |
| Some prospect conversations ended with the prospects saying they have no money to spend on CapEx, then continued once told the company is outcome-based (Bonaventure) | Consistent with [[2026-10-02-janus-digital-long-harbour-teams-meeting]]. He said some prospect conversations began with 'no money for CapEx' and carried on once they heard Janus is outcome-based. The 2 Oct 2026 Long Harbour meeting records exactly that: zero capex across most of their portfolio, and the conversation turned when Janus offered an outcome-based, pay-on-value engagement. |
| The company has done quite a lot of POCs in place so far (Bonaventure) | Unverified. Not in the vault. 'Quite a lot' is a loose count and no vault page tallies POCs done. The P&G Singapore POC page shows scoping and the London page shows the NDA stage, both after the meeting, so neither is a completed POC. The JD-update meeting of the same day mentions one completed China consumer-goods POC. |
| JLL's head of AI and digital transformation sits in London (Bonaventure) | Unverified. Not in the vault. The vault does not independently place JLL's head of AI or digital transformation in London. The only support is another meeting of the same day, where the same speaker said it. The JLL vendor page says JLL's global CEO is London-based, and the 2 Nov JLL call describes a global technology lead who does not hold final authority. |
| With JLL and Procter and Gamble, the ask is two POCs: one at P&G's innovation building in Singapore and one at its corporate office in London (Bonaventure) | Consistent with [[jll-pg-singapore-innovation-center-poc]], [[jll-pg-london-corporate-office-poc]]. The vault records two JLL/P&G POCs: P&G's Singapore Innovation Center (the innovation hub at Biopolis) and a P&G London corporate office. The pages, written 19 Nov 2026, mark the two-POC report as unverified, and the London address is not recorded. |
| JLL's mandate includes net zero in 2030, possibly a 50% reduction, though the speaker is unsure of the exact target (Bonaventure) (the speaker was unsure) | Contradicts the vault ([[sources/misc/janus-jll-pilot-offer-oct-2026-2]]). The JLL pilot offer dated 25 October 2026 says P&G aims for net zero across operations and supply chain by 2040, with a 50% cut in operational emissions by 2030, and that JLL as operator carries that target. The speaker hedged, but 'net zero in 2030' does not match; the 50% by 2030 figure does. |
| Endura has asked the company what its product is (Bonaventure) | Unverified. Not in the vault. No vault page records Endura asking what Janus's product is. The 21 Oct 2026 Endura one-pager is Janus's own proposal and records no such question from Endura. |

### Open questions researched

| Question | Finding |
|---|---|
| Open question: should the certification tracks for UK and Singapore be domiciled locally in each market or run on one global infrastructure? (Bonaventure) | Unverified. The 27 Aug certification sync page records Bonaventure ruling that learning and certification live in one Janus portal with AWS partitioning for country-level privacy, which leans towards one platform partitioned by country. Whether the UK and Singapore tracks sit in separate local domiciles or one global infrastructure is not settled there. ([[2026-08-27-certification-programme-ceo-sync]]) |

## External / other-department follow-ups

- [ ] **Scope the tooling and rebuild needed to instrument platform usage and decouple the context layer.** Owner: [[michael-bruck|Michael Bruck]] (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The platform captures building signals but nothing about human use, so there is no behavioural data to feed the context loop Bonaventure wants to turn into a separable product.
  - Definition of done: A written proposal with instrumentation approach, rebuild scope, cost and short-term return, delivered to Bonaventure for the development roadmap.
  - Depends / related: Depends on Rosa for platform and systems access and John for infrastructure; feeds the Prime Radiant context-decoupling direction set in this meeting.
  - Owner reasoning: Direct delegation: Bonaventure names Michael twice while stopping the tooling argument and asks him for the tools and a proposal. Ownership is taken from Bonaventure's own verified words, not from the transcript's speaker labels, which merge two voices under the Dubai room account.
  - Parent task: Prime Radiant context decoupling / platform development roadmap
  - Related existing tasks: Prime Radiant, AI Native Infrastructure
  - Search terms: instrumentation, usage telemetry, context decoupling, platform UI rebuild, Prime Radiant
  - Evidence: Bonaventure Wong [72:34]: Michael, what are the tools we need to make this happen?
- [ ] **Give Michael platform and systems access for the instrumentation work, with John.** Owner: [[rosa-wu|Rosa Wu]] (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Michael cannot scope instrumentation or the context decoupling without access to the running platform and knowledge of what is already deployed.
  - Definition of done: Michael has platform and systems access and an infrastructure picture from John.
  - Depends / related: Pairs with the instrumentation scoping task; John covers the infrastructure side.
  - Owner reasoning: Direct delegation: Bonaventure names Rosa's role in the same breath as Michael's task. Ownership comes from Bonaventure's verified words; Rosa's own voice is merged under the room label and nothing is attributed to it.
  - Parent task: Prime Radiant context decoupling / platform development roadmap
  - Related existing tasks: Prime Radiant, AI Native Infrastructure
  - Search terms: platform access, instrumentation, Rosa, infrastructure
  - Evidence: Bonaventure Wong [72:38]: Rosa's role is to help you support that access.
- [ ] **Agree the certification module production split with Michael and Jihad.** Owner: [[emma-mccall|Emma McCall]] (not certain). Due Tue 27 Oct. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The CEO asked for a completion date across all three learning tracks and it cannot be given until module production is divided and parallelised.
  - Definition of done: A named production, review and automation split agreed across training and the AI office, including where the PJ team is needed.
  - Depends / related: Blocks the three-track timeline; depends on Michael and Jihad and on PJ team platform expertise.
  - Owner reasoning: First-person commitment made on the merged room label, so the speaker is not confirmed by Fireflies. It is assigned to Emma because Bonaventure asks her by name for the three-track timeline immediately before (18:23) and addresses her by name immediately after (29:27), and because emmam@janusd.com is on the invite. Treat as provisional until speaker labels are fixed.
  - Parent task: Learning Tracks Certification Programme
  - Related existing tasks: Learning Tracks Certification Programme, Training Modules
  - Search terms: module production, certification tracks, review bottleneck, learning modules
  - Evidence: jdg-cr02 DXB Office [voice 2 of 2] [18:46]: I have a meeting planned this afternoon with them just to talk about the production side of the modules, who does what
- [ ] **Release the DS004 trial module to the internal trial-user group.** Owner: [[emma-mccall|Emma McCall]] (not certain). Due Fri 6 Nov. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The trial module is the first test of the repeatable module design principles and unblocks the move to the pilot task set.
  - Definition of done: Trial module delivered to the internal trial-user group with feedback being gathered.
  - Depends / related: Depends on the second build review and the AI office content pipeline; precedes the pilot DE task set.
  - Owner reasoning: Offered as a proposal on the merged room label and accepted by Bonaventure ('the proposal is definitely a good one to start with', 36:53). Assigned to Emma on the same naming evidence as the production-split task; the speaker is not confirmed by Fireflies. Due date is 'next week' from a 27 October meeting, taken as the end of that week.
  - Parent task: Learning Tracks Certification Programme
  - Related existing tasks: Learning Tracks Certification Programme, Training Modules, Training Environment
  - Search terms: DS004, trial module, internal trial users, certification
  - Evidence: jdg-cr02 DXB Office [voice 2 of 2] [31:32]: the DS004 should be ready for our group of internal trial users to have a go and a play with it next week
- [ ] **Take handover of module creation from the AI office for the pilot DE task set.** Owner: [[emma-mccall|Emma McCall]] (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: This is the step that releases AI office resource back to POC work and makes the training side self-serving on module production.
  - Definition of done: Pilot DE task modules created by training with the AI office in a support role only.
  - Depends / related: Depends on Michael and Jihad for the handover and on the trial module completing first.
  - Owner reasoning: First-person commitment on the merged room label, assigned to Emma on Bonaventure's naming evidence and the invite list. Bonaventure pressed repeatedly for the date at which the training side becomes self-serving, which is what this handover delivers.
  - Parent task: Learning Tracks Certification Programme
  - Related existing tasks: Learning Tracks Certification Programme, Training Modules
  - Search terms: pilot module, handover, delivery engineer track, self-service content pipeline
  - Evidence: jdg-cr02 DXB Office [voice 2 of 2] [31:47]: that might be then a good place for me to start working with Michael and Jihad, for them to do the handover

## Topics

- certification-programme
- bim-delivery
- poc-to-contract
- platform-instrumentation
- prime-radiant
- singapore-uk-rollout
- model-agnostic-ai
- revenue-unbundling

## Related

- Project: [[learning-tracks-certification-programme]] — primary subject: three tracks, 72 task-modules, trial and pilot sequencing
- Project: [[prime-radiant]] — the context and knowledge layer Bonaventure wants decoupled and productised
- Project: [[bim-productisation]] — near-term scope ruled as blueprint conversion at scale
- Project: [[rixos-core]] — the DWG set the AI office is converting as the first BIM test case
- Project: [[keppel-poc]] — named as a likely first POC and the reference for technical support commitments
- Project: [[singapore-hiring]] — SDC joining 9 November and a project manager in the first week of January, both used as module test bed
- Project: [[ai-native-infrastructure]] — AWS partitioning and the country-by-country automated deployment roadmap
- Vendor: [[jll]] — approached Janus Digital after the China Procter and Gamble POC; two POCs requested
- Vendor: [[procter-and-gamble]] — global facilities account behind the two requested POCs
- Vendor: [[cbre]] — same forwardable-email pattern used; cited as moving to outcome-based contracting
- Vendor: [[endura]] — design-partner validation on model-agnosticism and the 'what is your product' challenge
- Vendor: [[keppel]] — asked how much technical support would be given; answer was unlimited during POC
- Vendor: [[oue]] — named alongside Keppel as a possible first POC in Singapore
- Vendor: [[genting]] — board member's account of abandoned BIMs on an SGD 8bn resort extension
- Vendor: [[resorts-world-sentosa]] — CEO meeting scheduled for the 10th
- Vendor: [[google-analytics]] — evaluated and rejected for in-app usage capture
- Vendor: [[aws]] — hosting the partitioned certification trial; cost and bandwidth under watch
- Person: [[chen-hao]] — the SDC joining in November who will learn the modules before any exam
- Person: [[winston]] — Genting development board member who validated the live operating BIM

## Tool mentions

- [[google-analytics]] — proposed and rejected for capturing in-app usage
- [[chatgpt]] — used to draft and review certification storyboards
- [[claude]] — the prompt-driven front end for the self-service content pipeline, and the model some markets use
- [[gemini]] — the model the Hong Kong team is permitted to use
- [[aws]] — partitioned for the certification trial; cost and bandwidth being monitored
- [[github]] — named as the backup for CEO-sensitive material kept off the cloud
- [[revit]] — one of the source file formats accepted for BIM conversion, alongside DWG and IFC
- [[meos]] — the platform the delivered BIM must land in before ingestion into DTX

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- jdg-cr02@janusd.com: Fireflies gives this name to more than one voice; currently `jdg-cr02`. 'jdg cr02 dxb office' is jdg-cr02, not jdg-cr02-dxb-office; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- Emma McCall: inferred from context; currently `emma-mccall`. Email emmam@janusd.com is on no person page; emma-mccall is the parser's choice.
- A speaker: not identified. Email steveg@janusd.com is on no person page.
- A speaker: not identified. Email legal@janusd.com is on no person page.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M58QF0Y3QRKXXJHXNVDSR0EZ).
