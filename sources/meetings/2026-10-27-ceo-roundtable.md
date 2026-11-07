---
type: source
source_type: meeting
title: "CEO Roundtable: POC Scale-Up and Certification — 27 Oct 2026"
slug: 2026-10-27-ceo-roundtable
created: 2026-10-27
recorded_at: "2026-10-27T06:00:00Z"
captured_by: bonaventure-wong
attendees: [jdg-cr02 DXB Office, Bonaventure Wong, bonaventure-wong, jdg-cr02, michael-bruck, emma-mccall, rosa-wu, joyce-woo, euclid-wong, theresa-wong, ann-greed]
duration_min: 114
fireflies_id: 01M58QF0Y3QRKXXJHXNVDSR0EZ
fireflies_url: "https://app.fireflies.ai/view/01M58QF0Y3QRKXXJHXNVDSR0EZ"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-06T13:22:41Z"
parser_version: 6
page_layout: 2
summary: "Bonaventure is setting a Q1 deadline: the POCs convert to contracts by end of January, and the certification programme has to be ready before they do"
topics: [certification-programme, bim-delivery, poc-to-contract, platform-instrumentation, prime-radiant, singapore-uk-rollout, model-agnostic-ai, revenue-unbundling]
decisions: [bim-near-term-scope-is-blueprint-conversion, build-platform-usage-instrumentation-in-house, in-person-module-support-before-singapore-move, free-certification-for-poc-partner-engineers, decouple-context-layer-in-the-architecture-now]
action_items_count: 6
confidence_overall: medium
original_title: CEO RoundTable
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-jona, unidentified-steveg, unidentified-legal]
merged_speaker_ids: [jdg-cr02@janusd.com]
people_binding_sha: 57a8651706bb6e26
meeting_qa_blocked_count: 4
meeting_qa_version: 1
meeting_qa_score: 0.78
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "ambiguous_source, person_merge"
fact_checked_at: 2026-11-06
fact_checked_claims: 12
related: [certification-programme]
reparse_requested: people-labels
digest_body_sha: 059e5832d7f58bb5
---

# CEO Roundtable: POC Scale-Up and Certification — 27 Oct 2026

**Source:** Fireflies recording, 114 minutes, with [[jdg-cr02 DXB Office|Jdg Cr02 Dxb Office]], [[Bonaventure Wong|Bonaventure Wong]], [[bonaventure-wong|Bonaventure Wong]], [[jdg-cr02|jdg-cr02 DXB Office]], [[michael-bruck|Michael Bruck]], [[emma-mccall|Emma McCall]], [[rosa-wu|Rosa Wu]], [[joyce-woo|Joyce Woo]], [[euclid-wong|Euclid Wong]], [[theresa-wong|Theresa Wong]] and [[ann-greed|Ann Greed]]. Some speakers are not yet confirmed. Written by janus-brain from the transcript.

## Summary

Bonaventure is setting a Q1 deadline: the POCs convert to contracts by end of January, and the certification programme has to be ready before they do. He closed the BIM question in the meeting — near-term BIM work is converting blueprints into what the team already produces manually, only faster, with conversational and discrepancy-finding BIM pushed onto the roadmap. The certification trial module (heard as DS004) goes to internal trial users next week, the pilot DE task set follows with a handover from the AI office to training, and the Dubai support team moves to Singapore around mid-November, with in-person support for module production taking priority over anything that can be done remotely before they go.

The unresolved thread is instrumentation and context. The platform captures building signals but nothing about how humans use it, so there is no usage data to feed back into Prime Radiant; the room argued Google Analytics versus purpose-built capture and Bonaventure ended it by ruling that the capture is built in-house, taking the tooling choice offline and asking Michael to come back with what it needs, with Rosa providing access and John covering infrastructure. The architecture for decoupling the context/knowledge layer, the portability of a certified engineer's record across markets, and the language question beyond English all stayed open. Speaker labels are broken for this recording: two voices share the 'jdg-cr02 DXB Office' room account, so most statements here are deliberately left unattributed.

## Decisions and directions

- **Near-term BIM work converts blueprints faster, it does not query or hunt discrepancies.** BIM delivery stays focused on reproducing the existing manual blueprint-to-model conversion much faster and feeding the MEOS platform and DTX, with conversational query and discrepancy detection deferred to the roadmap. See [[bim-near-term-scope-is-blueprint-conversion]].
- **Build the platform usage instrumentation in-house rather than outsource or buy it.** Usage capture for the platform will be built by Janus Digital itself rather than handed to the China development team or served by Google Analytics, with the specific tooling and any UI rebuild to come back as a proposal on the development roadmap. Not fully settled: the build-versus-buy call was made, but the tooling choice and whether a new UI is needed were explicitly taken offline for Michael to come back on, so scope, cost and owner of the build itself are still open. See [[build-platform-usage-instrumentation-in-house]].
- **In-person support for the certification modules comes before the Dubai team ships to Singapore.** The delivery team supporting module production in Dubai stays in person until that work is covered, and anything that can be done remotely yields to it, with the move to Singapore expected around mid-November and driven by client POC timing. See [[in-person-module-support-before-singapore-move]].
- **Certification is free for POC partner engineers during the POC phase.** Engineers from POC clients and partners go through the certification tracks at no charge for now, so the programme earns data points and feedback before it is ever priced. Not fully settled: said in passing and hedged with 'for now'; no end date, no pricing model and no agreement on what happens when the POC converts to a contract. See [[free-certification-for-poc-partner-engineers]].
- **Design the context layer as a separable product while the architecture is still a blank sheet.** The knowledge and context layer - every decision, strategy and outcome a connected building generates - is to be architecturally decoupled from the platform now, quietly and without being named to clients, rather than retrofitted after the POCs scale. Not fully settled: direction was set but nothing was costed or scheduled - Bonaventure asked Michael, Rosa and John to work out what it would take and come back, and said explicitly it does not have to be built now. See [[decouple-context-layer-in-the-architecture-now]].

## This week

- [ ] **Manage the JLL and Procter and Gamble engagement into two POCs.** JLL approached Janus Digital because the China Procter and Gamble POC sat outside their coverage; serving JLL's mandate opens access to Procter and Gamble's global operation and two further POCs. Owner: [[joyce-woo|Joyce Woo]] (not certain).
- **Infrastructure roadmap goes round.** The drafted country-by-country deployment plan, which front-loads investment so each new market deploys automatically rather than through manual build and deployment steps, is to be shared this week. Owner: John.
- **Instrumentation tooling moves offline.** Michael, Rosa and John settle the capture approach away from the roundtable and bring a single answer back. Owner: the team.
- **Pick three POC individuals for the certification track.** They follow it end to end and become the trainers inside their own organisation. Owner: the team.
- **Resorts World Sentosa CEO meeting on the 10th.** The next validation conversation after last Friday's JLL session. Owner: [[joyce-woo|Joyce Woo]].

## Longer horizon

- **POCs become contracts by end of January.** The certification programme, the delivery team and the BIM path all have to be ready before that gate. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **BIM production at a thousand models a month.** The real test of certification and delivery scalability, roughly three to six months out. Horizon: quarter.
- **Uber for engineers.** Certification that travels with the individual across markets, tracks and employers, creating stickiness rather than tying a record to one deployment. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Unbundle the three revenue streams.** Platform subscription, BIM as a service and operations are currently sold as one bundle, hiding value and losing revenue. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Context as a new asset class.** The knowledge a connected building generates becomes an intangible balance-sheet asset clients can use for financing, insurance and REIT purposes. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Singapore hires as the first module test bed.** The incoming SDC and project manager do user acceptance testing as onboarding, then train their UK equivalents. Horizon: weeks.
- **An architect-facing model ahead of construction.** Professionals use the model for pitches, tenders and a first BIM iteration, two to three years out, feeding a construction funnel. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.

## Context

- **BIM scope.** The near-term task is converting blueprints into the model the team already builds manually, only faster. Bonaventure closed this twice, at 16:53 and again at 102:06, which supersedes the queryable-BIM and discrepancy-finding direction argued earlier in the hour.
- **Certification timing.** No end date yet. The trial module goes to internal trial users next week, the pilot DE task set follows with a handover from the AI office, and a firm answer waits on a production split agreed the same afternoon.
- **Usage instrumentation.** Built in-house, not bought. The Google Analytics option was rejected on granularity; Bonaventure stopped the tooling argument, sent it offline and asked for a proposal that goes on the development roadmap with a budget.
- **Context decoupling.** Architect it now, quietly. Michael, Rosa and John are to work out what it would take in tools and capital before the first POCs land, and come back with it rather than build anything yet.
- **Dubai support team.** Moves to Singapore mid-November, driven by client POC timing, and in-person module support comes before anything that can be done remotely.
- **Near-term focus.** POCs, and only POCs. Bonaventure ended on converting the Singapore and UK POCs into contracts within two quarters, with everything long-horizon explicitly set aside as distraction.
- **Certification scope is 72 tasks.** The full platform implementation line across all three roles, with one learning module mapped to each task.
- **AI drafts the module, humans review it.** Review is where the effort now sits, and ChatGPT review and human review produce different but complementary feedback.
- **Which model you may use depends on the market.** Endura's validation was that geopolitics decides model access, and clients want the same knowledge without choosing a model. (Bonaventure Wong)
- **The platform has no usage instrumentation.** Building signals are captured, human behaviour is not, so there is nothing to ingest.
- **Usage data is too thin to analyse.** One POC, and the heaviest users are the internal testers rather than clients.
- **Clients' BIMs are built then abandoned.** A Genting development board member said many owners no longer know where their model is, while Dubai now signs off inspections against it. (Bonaventure Wong, not certain)
- **Prime Radiant drafted a forwardable follow-up.** The JLL contact passed the AI-written message straight on to the firm's global AI strategy lead. (Bonaventure Wong, not certain)
- **A new BIM architecture is emerging.** An LLM trained to be the building, rather than a database managed by LLM agents, is reportedly working better.
- **Knowledge is the vehicle, not the product.** Endura's question - what is your product - forced the distinction with the platform's look, feel and features. (Bonaventure Wong, not certain)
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
- **Blocked.** There is no instrumentation in the platform, so no usage data exists to collect or ingest, and nobody has been named to install it. Blocks [[prime-radiant]]. Owner: [[michael-bruck|Michael Bruck]].
- **Blocked.** No completion date can be given for the three certification tracks until module production is split so that review is not a single person's queue. Blocks [[learning-tracks-certification-programme]].

## Open questions

- How should the certification system be architected so an engineer's certification and learner record travels with them between markets - for example Singapore to Vietnam - given data-privacy constraints and single- versus multi-tenancy requirements? (Bonaventure Wong)
- How will the certification tracks be delivered in languages other than English as Janus Digital enters non-English markets? (Bonaventure Wong)
- Who carries responsibility for project outcomes when a certified client team delivers the implementation after the POC?
- Will client learners take the certification tracks as solo self-paced learning or in a classroom setting? (Bonaventure Wong)

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources and the vault on 6 Nov 2026. Legal and regulatory points are a starting brief for Legal, not legal advice.

| Claim | Finding |
|---|---|
| Google Analytics cannot deliver screen- and function-level granularity on how people use an application, because it is designed for marketing measurement rather than user-interface behaviour (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Wrong. Google Analytics does capture in-app screen and feature use. Google's Firebase documentation says Analytics automatically logs a screen_view event on screen transitions, tagged with the screen class and name, and the GA4 events guide lets developers define custom events for any in-app action. The first half is fair - GA grew out of web and marketing measurement, and custom actions must be instrumented - but the "does not provide" claim is wrong. ([Track screenviews](https://firebase.google.com/docs/analytics/screenviews), [Set up events](https://developers.google.com/analytics/devguides/collection/ga4/events)) |
| All large language models in use today hallucinate, so a model that reports a drawing is wrong may itself be wrong (Bonaventure) | Confirmed. The research says the same thing: language models "sometimes guess when uncertain, producing plausible yet incorrect statements", and these hallucinations "persist even in state-of-the-art systems". The paper shows three popular models all giving wrong answers to the same factual question. One caveat: the authors argue hallucination is not inherent to the technology but a product of training and evaluation that reward guessing over admitting uncertainty, so rates differ by model and are reducible. ([Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664), [Why Language Models Hallucinate (full text)](https://arxiv.org/pdf/2509.04664)) |
| Agents hallucinate on opinion-shaped tasks but are reliable at synthesising and analysing numeric data, because they generate deterministic quantitative tools rather than answering from language alone (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Partly right. The first half is supported: delegating computation to executed code measurably cuts errors - the Program-aided Language Models paper reports a 15% absolute gain over chain-of-thought prompting on the GSM8K maths benchmark across 13 reasoning tasks, because the model's own arithmetic and logic steps are where it goes wrong. The second half is too narrow: the hallucination research locates much of the problem in specific factual questions about rare or arbitrary facts (birthdays, dissertation titles), not only open-ended or opinion-shaped ones, though it notes open-ended prompts such as "write a biography" are also prone to it. ([PAL: Program-aided Language Models](https://arxiv.org/abs/2211.10435), [Why Language Models Hallucinate (full text)](https://arxiv.org/pdf/2509.04664)) |
| AI coding agents write Python code far faster than an expert human programmer can (jdg-cr02 DXB Office [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. No reliable source settles this as of 2026-11-06. The closest controlled evidence measures developers with and without AI, not agents against people: a randomised trial of 16 experienced developers on 246 real issues found they took 19% longer when allowed AI tools, while believing they had been 20% faster. A follow-up run from August 2025 points to speedups instead, but the researchers call that signal unreliable because of selection effects and are redesigning the study. ([Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), [We are Changing our Developer Productivity Experiment Design](https://metr.org/blog/2026-02-24-uplift-update/)) |
| Which AI model a team may use is set by the market it operates in: a Hong Kong team uses Gemini because that is what is legally available there, while other markets use Claude (Bonaventure) | Partly right. Availability does differ by territory as of 2026-11-06: Google lists Hong Kong among the 230+ territories where the Gemini web app works, while Anthropic's and OpenAI's supported-country lists both omit it. But the claim overstates Gemini's reach - Google's own AI Studio and Gemini API region list also omits Hong Kong, so the developer API a company would build on is not offered there either. These are vendor supported-region terms rather than local law, so the barrier is commercial and practical, not a legal prohibition. ([Where you can use the Gemini web app](https://support.google.com/gemini/answer/13575153?hl=en), [Available regions for Google AI Studio and the Gemini API](https://aistudio.google.com/docs/available-regions), [Supported countries and regions](https://www.anthropic.com/claude-ai-locations), [Supported countries and territories](https://developers.openai.com/api/docs/supported-countries)) |
| Dubai's municipal authority now uses the BIM model to sign off building inspections (Bonaventure) | Partly right. Dubai Municipality does accept and use BIM, but at the permit and design-approval stage rather than site inspection and sign-off. Since 1 January 2024 it only accepts applications in defined categories - buildings over 20 floors, complexes over 20,000 sq m, hospitals and universities, and all government projects - if accompanied by a BIM model, building on earlier circulars 196 (2013) and 207 (2015). The Municipality's own page describes BIM standards for supplying designs to licensing authorities with automatic plan verification; nothing opened ties BIM to construction inspection or completion sign-off. ([GIS Projects](https://www.dm.gov.ae/municipality-business/planning-and-construction/geographic-information-systems/gis-projects/), [BIM law and regulation in the UAE](https://cms.law/en/int/expert-guides/cms-expert-guide-to-building-information-modelling-bim/united-arab-emirates), [Dubai mandates BIM for new buildings](https://www.globalconstructionreview.com/dubai-mandates-bim-for-new-buildings/)) |
| BIM models are routinely built to coordinate suppliers during construction and then abandoned, with owners often not knowing where the model is (Bonaventure) | Partly right. The disuse is documented; the lost-model part is not. In a 2023 conference survey of facility owners and managers (284 invited, 59 responses), the most common answer on how the final deliverable is used after construction - 25% - was "we do not currently use the model or its attribute data post construction". Respondents described receiving models at handover but having no staff or proficiency to update or distribute them, and most spent a month or more making the data usable. The sample was US university and college campuses, not commercial real estate, and nothing in it says owners cannot locate the as-built model. ([BIM Data Handover from Construction to Operations](https://easychair.org/publications/paper/7V86/open)) |
| The new Genting resort extension in Singapore is an SGD 8 billion development (Bonaventure) | Contradicts the vault ([[resorts-world-sentosa]], [[2026-10-01-singapore-market-entry-advisory-meeting]]). The vault records this development at a different figure and currency. The Resorts World Sentosa vendor page says the Singapore market-entry advisor chairs the development committee for a US$6.8 billion development, captured from the 2026-10-01 advisory meeting; no vault page gives an SGD 8 billion figure. Nothing newer in the vault revises that number. |
| JLL is Procter and Gamble's global facilities service provider, managing manufacturing and corporate facilities worldwide, with JLL staff seconded into the client (Bonaventure) | Contradicts the vault ([[procter-and-gamble]], [[2026-11-02-jll-janus-digital]]). The vault says JLL's P&G mandate is the office and corporate portfolio only, not manufacturing. The 2026-11-02 JLL meeting records that JLL does not hold P&G's manufacturing contract and that the JLL side believes Sodexo does, with manufacturing run entirely separately from offices inside P&G. That page, newer than this meeting, puts the JLL-P&G account at 23 years old covering roughly 108 properties across 50 to 60 countries; it says nothing about JLL staff being seconded into the client. |
| JLL's global head of AI and digital transformation is based in London rather than in the United States (Bonaventure) | Consistent with [[2026-10-27-commercial-and-ceo-role-jd-update]]. A vault page says the same. The 2026-10-27 commercial and CEO role JD update records that JLL's head of global digital transformation sits in London and decides for everyone, and names James Fawcett as that London-based global digital transformation lead. The page marks the point as not certain, and nothing newer in the vault places the role elsewhere. |
| The large real-estate services firms, CBRE in particular, are shifting their client conversations to outcome-based commercial models (Bonaventure) | Unverified. Not in the vault. Nothing in the vault settles this. The CBRE vendor page is still an unfilled stub with no commercial-model content, and searches for CBRE or JLL moving to outcome-based contracting return only Janus Digital's own outcome-based model, not a shift by the large real-estate services firms. The one vault mention of CBRE moving to outcome-based contracting sits on this meeting's own page, which cannot confirm what was said in it. |

### Open questions researched

| Question | Finding |
|---|---|
| If an engineer's certification and training record is held for one market and that engineer moves to another country, what data-protection rules govern porting the record across? (Bonaventure) | Partly answered. Which rules apply turns on where the records are held, not where the person moves - a fact the question does not give. If they sit in the EEA, Chapter V of the GDPR (Articles 44-49) governs any transfer out of it, including one within the same corporate group: it needs a European Commission adequacy decision (Art 45), appropriate safeguards such as standard contractual clauses or binding corporate rules (Art 46), or one of the narrow Article 49 derogations, which the Irish Data Protection Commission says should be a last resort. If the records sit elsewhere, that country's own regime applies instead. General information, not legal advice. ([Transfers of Personal Data to Third Countries or International Organisations](https://www.dataprotection.ie/en/organisations/international-transfers/transfers-personal-data-third-countries-or-international-organisations)) |

## External / other-department follow-ups

- [ ] **Scope the tooling and rebuild needed to instrument platform usage and decouple the context layer.** Nothing about human use of the platform is captured today, so there is no usage data to ingest into Prime Radiant and no evidence base for the context layer Bonaventure wants to decouple and sell. Owner: [[michael-bruck|Michael Bruck]] (not certain).
- [ ] **Give Michael platform and systems access for the instrumentation work, with John.** The scoping work cannot start without access to the running platform and to what is already deployed, and the China-based development team is no longer the route being taken. Owner: [[rosa-wu|Rosa Wu]] (not certain).
- [ ] **Agree the certification module production split with Michael and Jihad.** Bonaventure asked for a finite date for all three certification tracks and could not get one; the answer is blocked on who does what in module production and on not having a single reviewer as the bottleneck. Owner: [[emma-mccall|Emma McCall]] (not certain). Due Tue 27 Oct.
- [ ] **Release the DS004 trial module to the internal trial-user group.** Internal trial users are the first real test of the module design principles, and getting the trial out frees the module owner to start the pilot task set while feedback comes back. Owner: [[emma-mccall|Emma McCall]] (not certain). Due Fri 6 Nov.
- [ ] **Take handover of module creation from the AI office for the pilot DE task set.** Bonaventure's main question in this meeting was when the AI office resource can be released; the handover is the step between the AI office building modules on training's behalf and training building them alone with support. Owner: [[emma-mccall|Emma McCall]] (not certain).

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M58QF0Y3QRKXXJHXNVDSR0EZ).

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
- A speaker: not identified. Email jona@janusd.com is on no person page.
- A speaker: not identified. Email steveg@janusd.com is on no person page.
- A speaker: not identified. Email legal@janusd.com is on no person page.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.78
- Rationale: The digest is strong on substance: it read all 2,539 transcript lines, correctly closed the BIM-scope and in-house-instrumentation positions with accurate timestamps, correctly withheld attribution on the genuinely broken 'jdg-cr02 DXB Office' room-account label (Fireflies itself flags this one), and the two promoted lessons (ai-drafting-moves-the-bottleneck-to-review, model-availability-is-market-specific) are already well-formed on disk, correctly sourced, and durable rather than meeting-local. Owner attributions on the six action items were checked against the raw transcript line by line and hold up: Michael and Rosa are named directly by Bonaventure at 72:34/72:38, Joyce is named directly at 89:38, and the three Emma-owned tasks rest on a sound inference (the merged-label speaker explicitly says 'I need to speak with Michael and Jihad' right after Bonaventure addresses 'Michael, Emma' by name at 18:23, which rules out Michael as that speaker and corroborates Emma). Three things need fixing. First, and most consequential: I verified the unflagged 'Bonaventure Wong' label merge against the raw transcript myself and it is real - see transcript_coverage. Second, all five decision pages this meeting created have empty related: [] fields despite the meeting note's own Related section correctly naming the projects they belong to. Third, free-certification-for-poc-partner-engineers duplicates an existing 2026-01-08 decision (free-partner-certification-for-now) on the same recurring 'free for now' certification pricing call; see duplicate_checks.
- Transcript coverage: full
- Applied:
  - linked decisions/bim-near-term-scope-is-blueprint-conversion.md to sources/meetings/2026-10-27-ceo-roundtable.md
  - linked decisions/build-platform-usage-instrumentation-in-house.md to sources/meetings/2026-10-27-ceo-roundtable.md
  - linked decisions/in-person-module-support-before-singapore-move.md to sources/meetings/2026-10-27-ceo-roundtable.md
  - linked decisions/decouple-context-layer-in-the-architecture-now.md to sources/meetings/2026-10-27-ceo-roundtable.md
  - linked projects/learning-tracks-certification-programme.md to sources/meetings/2026-10-27-ceo-roundtable.md
- Recommended knowledge updates:
  - enrich_existing: decisions/bim-near-term-scope-is-blueprint-conversion (0.9)
  - enrich_existing: decisions/build-platform-usage-instrumentation-in-house (0.9)
  - enrich_existing: decisions/in-person-module-support-before-singapore-move (0.85)
  - enrich_existing: decisions/decouple-context-layer-in-the-architecture-now (0.9)
  - enrich_existing: projects/learning-tracks-certification-programme (0.8)
  - enrich_existing: people/winston (0.55)
- Review required:
  - ambiguous_source: people/jon-austin.md, people/jono-austin.md, people/john-austin.md, people/john-cto.md, people/john.md - This meeting's 'John' (infrastructure, AWS partitioning, country-by-country deployment roadmap - 39:37-43:49, 77:11-77:17) is never given a surname, and the attendee email jona@janusd.com matches no supplied roster entry, so the parser correctly left him unbound. But the vault already holds five separate low-confidence, never-reconciled stub pages for a John/Jon/Jono Austin, one of which (jon-austin.md, title 'Jona', aliases [Jona, jona]) already carries sources from the sibling 2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing meeting and plausibly is this same jona@janusd.com. Binding 'John' here to any one of the five without a curator decision risks the exact issue #87 pattern (Andrew Hawkyard filed as Andrew Soane) - do not auto-link or auto-merge.
  - ambiguous_source: people/diego-shieldbase.md - This meeting names a JLL contact, first name only, 'Diego' (89:xx-91:23, forwarded Bonaventure's email to 'James' in London). The only existing 'Diego' page in the vault, diego-shieldbase.md, is a different person (the Shieldbase AI vendor's CEO). Flagging so a future pass does not merge the JLL contact into the Shieldbase stub on first-name match alone; no page for the JLL Diego should be created from a bare first name.
  - person_merge: people/jehad-altoutou.md - The name heard in the certification module-production-split discussion (18:39-19:54, and again at 29:xx/31:47) is 'Jihad', never spelled out or surnamed on tape. jehad-altoutou.md is topically plausible - active status, many certification-programme sources, including the sibling 2026-10-05 and 2026-08-27 certification-sync meetings - but the digest itself notes the spelling is unconfirmed. Do not auto-link this meeting's 'Jihad' mentions to jehad-altoutou.md until a curator confirms the name against another source.
  - ambiguous_source: sources/meetings/2026-10-27-ceo-roundtable.md (Bonaventure Wong label, 40:39-43:49 and 77:11-77:17) - Confirmed by my own line-by-line read of the raw transcript (see transcript_coverage): the 'Bonaventure Wong' label carries a second voice, almost certainly John, in these two spans. Fireflies did not flag this merge (duplicate_speaker_names only lists 'jdg-cr02 DXB Office'), so nothing currently prevents a future automated pass from treating 'I don't have a really solid design together yet' or 'Nothing in particular... road maps... to be shared this week' as Bonaventure's own words or position. No content from these spans has been promoted to a first-class page in this digest, so no repair is needed now, but the span should stay excluded from any future Bonaventure-attributed claim extraction until Fireflies speakers are corrected and the meeting is re-parsed.
