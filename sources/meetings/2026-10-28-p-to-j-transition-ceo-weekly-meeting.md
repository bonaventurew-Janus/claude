---
type: source
source_type: meeting
title: P to J Transition CEO Weekly — 28 Oct 2026
slug: 2026-10-28-p-to-j-transition-ceo-weekly-meeting
created: 2026-10-28
recorded_at: "2026-10-28T07:40:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, speaker-3, speaker-1]
duration_min: 49
fireflies_id: 01M60QBQV12BW0AEENHFQ6S7J2
fireflies_url: "https://app.fireflies.ai/view/01M60QBQV12BW0AEENHFQ6S7J2"
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:22:44Z"
parser_version: 6
page_layout: 5
summary: The weekly Persagy-to-Janus transition call between the CEO and two colleagues covering the China platform side and Singapore operations
topics: [beijing-poc, prime-radiant-architecture, platform-chatbot, platform-naming, bim-dtx, data-residency-and-tax, singapore-expansion, fundraising]
decisions: [drop-meos-name-for-janus-platform, client-ai-reporting-on-prime-radiant, chatbot-dashboard-ui-first-phasing, steve-bim-dtx-end-november-checkpoint, client-prime-radiant-closed-to-clients]
action_items_count: 10
confidence_overall: medium
original_title: P to J Transition CEO weekly meeting
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [speaker-3, speaker-1]
people_binding_sha: 28143d37c1d9c078
meeting_qa_blocked_count: 7
meeting_qa_version: 1
meeting_qa_at: 2026-11-12T08:40:19Z
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.84
meeting_qa_blocked_on: "ambiguous_source, person_merge, privacy"
related: [p-to-j-transition, persagy]
digest_body_sha: c5f55dc4ce297e2e
---

# P to J Transition CEO Weekly — 28 Oct 2026

**Source:** Fireflies recording, 49 minutes, with [[bonaventure-wong|Bonaventure Wong]], Speaker 3 (unconfirmed) and Speaker 1 (unconfirmed). Not yet confirmed: Speaker 3, Speaker 1. Written by janus-brain from the transcript.

## Summary

The weekly Persagy-to-Janus transition call between the CEO and two colleagues covering the China platform side and Singapore operations. The agenda ran from a post-mortem of the Beijing JLL POC and the platform chatbot roadmap, through Prime Radiant architecture, client data-capture legality and tax residency, to Singapore travel costs, the 10 November China onboarding, the BIM/DTX work with Steve, and a closing round on investors and the Keppel pipeline. Fireflies labelled all three participants as generic speakers, so every attribution in this digest rests on in-transcript evidence rather than a confirmed Fireflies label.

## Decisions and directions

- **Drop the MEOS name and call the product the Janus platform.** The MEOS platform name is retired and the product is referred to as the Janus platform from now on. See drop-meos-name-for-janus-platform.
- **Build client AI reporting on Prime Radiant, not on the inherited platform product.** The AI reporting and knowledge capability offered to clients will be built on Prime Radiant, combining industry research with the client's own operational data, rather than on the inherited AI report product the Beijing client rejected. Not fully settled: both sides agreed in principle but the design depends on a discussion with Michael's AI group that had not happened yet, and no owner or date was set. See client-ai-reporting-on-prime-radiant.
- **Phase the platform chatbot behind dynamic dashboard generation.** The chatbot programme is phased: phase one delivers dynamic dashboard and UI/UX generation that can be demonstrated live, and the product-knowledge and change-request logic is built behind it in later phases. See chatbot-dashboard-ui-first-phasing.
- **Give Steve until end of November to wire BIM into DTX, keep recruiting a BIM modeller.** Steve has until the end of November to demonstrate the BIM pipeline fully wired and importing automatically into DTX, and recruitment of a BIM modeller continues in parallel. See steve-bim-dtx-end-november-checkpoint.
- **Client-deployed Prime Radiant instances stay closed to the client.** A Prime Radiant instance deployed for a client exposes file names only; the underlying knowledge wiki is not readable by the client and remains internal. Not fully settled: stated as the intended posture while the surrounding architecture - edge versus cloud, one instance or many - was explicitly handed to Jono's team and left open. See client-prime-radiant-closed-to-clients.

## Action items

### By Thu 29 Oct

- [ ] **Unblock the Singapore POC pipeline with Joyce before approving team travel.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Thu 29 Oct.
  - Why: Team relocation spend to Singapore cannot be justified until POCs are in place; Joyce is named as the person the company is waiting on.
  - Definition of done: Joyce has a clear next step on the Singapore POC pipeline and travel approval is resolved.
  - Depends / related: Depends on Joyce and the Singapore POC pipeline; blocks the Singapore accommodation booking.
  - Owner reasoning: Explicit first-person commitment by the CEO with a next-day timeframe.
  - Parent task: Singapore Market Entry
  - Related existing tasks: Singapore Market Entry, Singapore Poc Programme
  - Search terms: Singapore POC, Joyce, travel approval, pipeline
  - Evidence: Speaker 2 [31:28]: I mean I can't have you guys going there because it adds more cost without the POCs in place.

### This week

- [ ] **Deploy platform chatbot to AWS and embed it in the platform front end.** Owner: not confirmed.
  - Why: The chatbot cannot be demonstrated to clients or used in a POC until it runs under company control on AWS rather than in a development sandbox.
  - Definition of done: Chatbot live on company AWS and reachable from the platform front page.
  - Depends / related: Depends on Jono for account and permission management, AWS environment access, and the platform front-end release cycle. Note that self-added front-end code must be re-applied on every platform update unless it is merged upstream.
  - Owner reasoning: First-person commitment by the speaker presenting the chatbot design, but Fireflies labelled him only as Speaker 3, so the task cannot be bound to a roster account without curator confirmation.
  - Parent task: Platform chatbot delivery
  - Related existing tasks: Platform chatbot build, Aws Migration
  - Search terms: chatbot, AWS, platform front end, integration
  - Evidence: Speaker 3 [15:37]: Just need to link this to the AWS environment.
- [ ] **Agree chatbot account, permission and token-usage controls with Jono.** Owner: not confirmed.
  - Why: An unmetered client-facing chatbot can exhaust the model token budget, and client accounts need permission boundaries before external users touch the platform.
  - Definition of done: Account model, permission tiers and a token-usage cap agreed with Jono and documented.
  - Depends / related: Depends on Jono and on the chatbot being deployed to AWS first.
  - Owner reasoning: First-person commitment, but the speaker is only labelled Speaker 3 by Fireflies and the counterpart is heard as John, almost certainly Jono.
  - Parent task: Platform chatbot delivery
  - Related existing tasks: Platform chatbot build
  - Search terms: chatbot, permission management, token usage, Jono
  - Evidence: Speaker 3 [20:22]: So next I need to talk to John because there are some account and permission management...
- [ ] **Get Jono to prioritise the phase-one dynamic dashboard build for POC and investor demos.** Owner: [[bonaventure-wong|Bonaventure Wong]] (not certain).
  - Why: Jono owns the POC roadmap and may resist reprioritisation; the CEO can override on the grounds that a live dashboard demonstration is needed for investors and POC hooks like CBRE and JLL.
  - Definition of done: Jono has accepted dynamic dashboard and UI/UX generation as phase one, with deeper chatbot logic scheduled behind it.
  - Depends / related: Depends on Jono, China platform team capacity and the existing POC roadmap.
  - Owner reasoning: The CEO says he works with Jono and will drive the priority himself if Jono objects that it disturbs the roadmap; the presenter makes the case, but ownership of the escalation sits with the CEO.
  - Parent task: Platform chatbot delivery
  - Related existing tasks: Keppel Poc, Jll Technology Partnership
  - Search terms: dynamic dashboard, UI UX, phase one, Jono, POC roadmap
  - Evidence: Speaker 2 [15:42]: So the first thing I want to see is that we can change the dashboard very dynamically.
- [ ] **Share candidate data sources for the client knowledge base with the AI group.** Owner: not confirmed.
  - Why: A client-facing Prime Radiant needs industry research alongside client data; the platform side knows which building-operations sources matter.
  - Definition of done: Written list of candidate data sources plus ingestion approach delivered to the AI group.
  - Depends / related: Sequenced after the CEO's discussion with Michael; depends on the AI group picking it up.
  - Owner reasoning: First-person offer from the unidentified China platform lead, explicitly sequenced after the CEO's conversation with Michael.
  - Parent task: Client-facing Prime Radiant knowledge base
  - Related existing tasks: Prime Radiant
  - Search terms: data sources, knowledge base, Prime Radiant, AI group
  - Evidence: Speaker 3 [09:54]: I think I can share some data source that I think about and how we can interact with this.
- [ ] **Book Singapore accommodation for a full month at the hotel rate.** Owner: not confirmed. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: A month at the roughly US$60 per night hotel rate is cheaper than a serviced apartment requiring about US$9,000 up front, and the landlord wants a month rather than a week.
  - Definition of done: One-month hotel booking confirmed at the agreed nightly rate, billed to the company.
  - Depends / related: Options were worked with Rosa. Gated on the CEO approving the trip, which is itself gated on Singapore POCs.
  - Owner reasoning: Direct instruction from the CEO to the speaker who had been negotiating the contract and had worked the options with Rosa; that speaker is unidentified by Fireflies.
  - Parent task: Singapore Market Entry
  - Related existing tasks: Singapore Market Entry
  - Search terms: Singapore accommodation, hotel booking, serviced apartment, relocation
  - Evidence: Speaker 1 [32:14]: We found some of those around 60, 60 US dollars a day.
- [ ] **Recruit a BIM modeller as a parallel route to the digital twin pipeline.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: A parallel hire means the company loses nothing if the end-of-November BIM-to-DTX demonstration fails.
  - Definition of done: BIM modeller identified and in an offer or onboarding process.
  - Depends / related: Runs in parallel with the Steve end-of-November checkpoint. Steve's view is that a BIM modeller is nice to have, not a must have.
  - Owner reasoning: Explicit first-person commitment by the CEO, stated as the hedge against the Steve deadline.
  - Parent task: Janus Digital Hiring Plan
  - Related existing tasks: Janus Digital Hiring Plan, Bim Digital Twin
  - Search terms: BIM modeller, hire, digital twin, recruitment
  - Evidence: Speaker 2 [36:55]: But in meantime, I will still find a BIM modeller.
- [ ] **Draft the HoldCo advisory-share proposal for the Singapore investor.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Sat 31 Oct.
  - Why: The investor's objection is that Singapore alone is too small; HoldCo advisory shares give global revenue exposure and leverage his Japan relationships for the roll-up.
  - Definition of done: Written advisory-share proposal at HoldCo level delivered to the investor.
  - Depends / related: Depends on the roughly 3% allocation leeway at HoldCo and the Singapore entity structure. First tranche committed before end of month; the remainder is contingent on seeing a POC running.
  - Owner reasoning: Explicit first-person commitment by the CEO, who controls the allocation.
  - Parent task: Janus Fundraising
  - Related existing tasks: Janus Fundraising, Capital Raising, Singapore Investment Memo
  - Search terms: advisory shares, HoldCo, Singapore investor, allocation
  - Evidence: Speaker 2 [46:45]: So he will invest million right now before the end of the month.
- Test the certification environment ahead of the China team's onboarding, which starts on 10 November. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- Support Steve by supplying whatever files he asks for and not asking him to explain his process, so the team is not drawn into his method narration. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- Hold the dynamic dashboard and UI/UX work as the immediate priority ahead of the deeper chatbot logic, even though the backend is already built. Owner: not confirmed. Raised by [[bonaventure-wong|Bonaventure Wong]].
- Expect Keppel to come back next week via Brian with two proposals already aligned with the consultancy and awaiting a single sign-off. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- Consider running on-site training with the CEO during the China visit the following week, around the 10 November onboarding. Owner: not confirmed.

### Longer horizon

- [ ] **Wire the BIM pipeline end to end and prove automatic import into DTX.** Owner: Steve (not certain). Due Mon 30 Nov. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The company needs only the DTX result, not the method. A verifiable automatic import is the checkpoint deciding whether Steve carries the BIM work forward or the hired BIM modeller route takes over.
  - Definition of done: BIM output imports automatically into DTX, matching current functionality, demonstrated end to end to the CEO.
  - Depends / related: The platform team supplies files on request without requiring explanations. Runs in parallel with BIM modeller recruitment. Deadline set at end of November.
  - Owner reasoning: Direct delegation by the CEO after a one-to-one, with Steve's own commitment that he would have everything wired within a week or two. Steve has no roster slug and only a first name was spoken.
  - Parent task: Bim Digital Twin
  - Related existing tasks: Bim Digital Twin, Bim Model Engine, Bim Modelling Automation
  - Search terms: BIM, DTX import, Steve, wiring, digital twin
  - Evidence: Speaker 2 [42:04]: But not manual.
- [ ] **Meet Richard Livingston in the UK on 11 November about European investment.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Wed 11 Nov.
  - Why: Richard Livingston has returned saying he is interested to invest and wants to put more money into the European market.
  - Definition of done: Meeting held on 11 November and the structure of his European investment across entities agreed in principle.
  - Depends / related: Depends on the European entity structure and the UK trip. The CEO's position going in is yes, provided the investment is spread across the different entities.
  - Owner reasoning: Explicit first-person commitment by the CEO with a stated date.
  - Parent task: Janus Fundraising
  - Related existing tasks: Janus Fundraising, UK Market Entry, Global Entity Expansion
  - Search terms: Richard Livingston, European investment, entity raise, UK
  - Evidence: Speaker 2 [46:00]: So that might be another market will open up next after uk, we're having a meeting with Richard Livingston.
- **Trade compounding domain knowledge for client data access.** Rather than competing on energy savings inside small replacement POCs, give the client something back so the company earns access to their data, and let the accumulated domain knowledge move the conversation from building-level savings to C-suite decision making. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Prime Radiant eventually absorbs the AI agent layer.** Agents are a transitional scaffold, and the end state is a live, self-updating Prime Radiant that already knows what research to run and what each client wants without being told.
- Target architecture of one Prime Radiant per building talking to a central cloud knowledge instance, with per-client data siloed in AWS and common research knowledge shared, and with latency, jurisdictional data residency and decision-signing tax exposure all designed by Jono's team and tested with Michael. Horizon: quarter.
- Make delivered applications self-serving so the training and certification team can build and run them without the AI team, with the infrastructure team taking maintenance and the AI team touching them only for bugs, the aim being to stop the AI team growing too large once R&D hands a product over. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- Spain as a possible next market after the UK, via an introduction to a former mayor of Madrid currently in Abu Dhabi whose husband is close to the royal family. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- Structure capital raising per market entity rather than as a single round, so investors can be placed across several entities and each raise carries more value, with HoldCo advisory shares used to compensate investors whose single market is too small on its own. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.

## Blockers

- The Singapore team's relocation is held back because the added cost cannot be justified without POCs in place, and the POC pipeline is waiting on Joyce. Blocks [[singapore-market-entry]].
- The two Keppel proposals Brian is carrying are aligned with the consultancy but cannot move until the approver signs off. Blocks [[keppel-poc]].

## Findings

- **The Beijing POC could not demonstrate value because of how it was scoped.** Roughly 200 units were handed over for testing, there was no control loop for energy saving at that scale, and no equipment faults occurred during the trial window, so neither the energy-saving nor the fault-detection claim could be evidenced.
- The Beijing client dropped the AI report product entirely because the AI produced wrong suggestions and output the client judged meaningless when tested against real data.
- The Beijing client's motivation was replacing a control-system vendor that had exited China - Siemens still runs the other half of their Beijing industrial site - so they evaluated the offering against what it replaced rather than against where it could take them, and concluded a CMMS or BMS already did the same thing. (Bonaventure Wong)
- **The training and certification environment now supports a one-click reset.** The exam platform can be stood up, used for an assessment, and have all its data cleaned in a single operation, so practice, exam and exercise projects no longer need manual teardown. (not certain)
- A hosted model outside the company's control cannot tell when a distributed collection has finished, so a portfolio-level query spanning building Prime Radiants in the UK, Singapore and other countries risks answering on partial data. The orchestration layer the company does control has to hold the response until all shards return. (Bonaventure Wong, not certain)
- **Where decisions are made and signed carries tax consequences for the group.** The CEO cannot make decisions in the same country without triggering tax exposure, and signing has to happen in Singapore, so Prime Radiant's architecture has to account for where knowledge and decisions sit. (Bonaventure Wong, not certain)
- **Prime Radiant's value compounds only when knowledge is collected in one place.** Splitting instances per jurisdiction makes it materially weaker, putting the compounding argument in direct tension with data residency and tax constraints. (Bonaventure Wong, not certain)
- Singapore accommodation at roughly US$60 a night is cheaper than a serviced apartment, which required about US$9,000 up front for a month; the CEO's instruction was to book the full month since the company pays either way. (not certain)
- **The recurring friction with Steve on the BIM work is communication rather than capability.** He reports what he is doing step by step instead of what the output will be, which has repeatedly left the company unable to interpret progress or judge the result. (Bonaventure Wong, not certain)

## Open questions

- Should Prime Radiant be deployed as a single central instance or as multiple per-market instances for Singapore and London? (Bonaventure Wong)
- What legal basis and client sign-off does Janus need in order to capture, retain and reorganise a client's raw operational building data? (Bonaventure Wong)
- Can a client-facing Prime Radiant run on the on-premise edge computer at a client site, or must it sit in the cloud? (Bonaventure Wong)
- How should a portfolio-level Prime Radiant query behave when building-level instances in different countries do not return within the same window? (Bonaventure Wong)

## Context

- **Beijing POC.** Written off as a failure - roughly 200 units in scope, no energy-saving control, no faults during the trial window, and an AI report product the client dropped after it produced wrong suggestions. The team will instead rebuild the client reporting capability on Prime Radiant using data it already holds.
- **Platform chatbot.** Phase one is dynamic dashboard and UI/UX generation for POC and investor demos; the deeper platform-knowledge and change-request logic is built behind it in later phases. This supersedes the presenter's opening proposal to ship the full chatbot structure as one piece.
- **Platform naming.** The MEOS name is dropped and everything is called the Janus platform from now on - a responsibility label rather than a product brand, since the deployed platform will in practice be the client's. Marketing supplies a final name later.
- **Prime Radiant architecture.** Not resolved. Per-building instances talking to a central cloud knowledge instance is the working picture, but one-versus-many for Singapore and London, cross-region latency, the legal basis for capturing client data, and where decisions are signed for tax purposes all go to Jono's team to design and to Michael to test.
- **BIM/DTX.** The CEO revised his earlier position on Steve after a long one-to-one. Steve gets until the end of November to show the pipeline wired and importing automatically into DTX; the team supplies files without asking for explanations; recruitment of a BIM modeller continues in parallel.
- **Singapore travel.** Book the full month at the roughly US$60 per night hotel rate rather than a serviced apartment, but the trip stays gated on POCs being in place, which is waiting on Joyce.
- **Should the client-facing chatbot ship as a complete platform-knowledge system, or should dynamic dashboard and UI/UX generation be delivered first?**
  - Speaker 3 (speaker unconfirmed): The chatbot is far more than a user interface: it carries the product knowledge and the logic a client needs once they look at a dashboard and want something changed. The backend is already built, so the full capability and the UI work can proceed in parallel rather than in sequence. (14:40, 14:49, 15:02, 17:49)
  - Bonaventure Wong: Prioritise the dynamic dashboard and UI/UX change first, because showing a customer a dashboard being rebuilt in real time is what converts POC prospects and what he needs for investor and marketing demonstrations. Outcome-based data value takes too long to show because every building differs. Build the rest behind it in phases. (12:57, 14:24, 15:42, 16:58, 17:58, 18:06, 18:47)
  - Agreed: Phase one is dynamic dashboard and UI/UX generation, used as a live demonstration for POC prospects and investors; the chatbot's product-knowledge and change-request logic is built behind it in later phases.
- **Should Prime Radiant be one central instance or multiple per-market instances?**
  - Bonaventure Wong: Knowledge compounds only when it is all collected in one place, so separation weakens the system. But a hosted model sitting outside cannot know when distributed collection has finished, and tax and decision-signing rules push the architecture apart. Cities may roll up to countries; the question for now is Singapore and London. (27:01, 27:41, 29:14, 29:55, 30:37, 30:43)
  - Speaker 3 (speaker unconfirmed): Start with separate Prime Radiant instances per market, plus one instance that absorbs knowledge from both, and decide the final structure once that is running. Client data should be siloed per project in AWS while the common research knowledge sits in a shared layer. (26:18, 26:52, 30:09)
  - Not settled: It depends on measured cross-region latency, the legal basis for holding client data in a given jurisdiction, and where decisions must be signed for tax purposes. Jono's team designs the architecture; Michael tests how it behaves in practice.
- **Should the company keep going with Steve on the BIM work, or move to a hired BIM modeller?**
  - Bonaventure Wong: He changed his mind after a long one-to-one. The failure is communication, not capability: Steve narrates process rather than output. Give him the time, judge only whether the result imports into DTX automatically, shield the team from the explanations, and keep recruiting a BIM modeller so there is nothing to lose. (34:41, 35:23, 36:20, 36:55, 41:05, 42:04)
  - Speaker 3 (speaker unconfirmed): The team can help Steve with programming and the repetitive work, and several joint meetings have already been held so the intent is understood - but whether he gets there still depends on him. (38:01, 40:01, 41:29)
  - Agreed: Keep going with Steve to an end-of-November checkpoint - everything wired and importing automatically into DTX - while continuing to recruit a BIM modeller in parallel, so neither path is foreclosed.

## Fact-check

Not checked: this meeting is private.

## Topics

- beijing-poc
- prime-radiant-architecture
- platform-chatbot
- platform-naming
- bim-dtx
- data-residency-and-tax
- singapore-expansion
- fundraising

## Related

- Project: [[persagy-janus-transition]] — the standing subject of this weekly call
- Project: [[prime-radiant]] — architecture, client-facing variant and data capture discussed for roughly fifteen minutes
- Project: [[bim-digital-twin]] — the BIM-to-DTX wiring checkpoint set for end of November
- Project: [[keppel-poc]] — two proposals awaiting sign-off, expected back next week
- Project: [[singapore-market-entry]] — travel, accommodation cost and the POC gate on the team's relocation
- Project: [[certification-programme]] — one-click exam environment reset and certification testing before the 10 November China onboarding
- Project: [[janus-fundraising]] — investor commitments, per-entity raises and HoldCo advisory share allocation
- Project: [[uk-market-entry]] — named as the market before a possible Spain entry, and the location of the 11 November investor meeting
- Vendor: [[jll]] — the Beijing POC partner; the deployed platform will in practice be theirs
- Vendor: [[cbre]] — named alongside JLL as a POC hook for the dynamic dashboard demonstration
- Vendor: [[siemens]] — incumbent controls vendor still present on the client's Beijing site
- Vendor: [[aws]] — chatbot deployment and per-client data silo target
- Person: [[joyce-woo]] — named as the person the Singapore POC pipeline is waiting on; first name only in transcript
- Person: [[rosa-wu]] — worked the Singapore accommodation options, and named as the source of real client change-request experience from Keppel; first name only in transcript
- Person: [[emma-mccall]] — named as building a team that should run training applications without the AI team; first name only in transcript
- Person: [[michael-bruck]] — AI group lead to be consulted on the client knowledge base and to test the Prime Radiant architecture; first name only in transcript
- Person: [[jehad-altoutou]] — named with Michael as the resource the training team should stop depending on; heard as Jihad
- Person: [[theresa-wong]] — named as having attended earlier joint meetings with Steve; heard as Teresa
- Person: [[richard-livingston]] — investor meeting on 11 November about the European market; full name spoken
- Person: [[jono-austin]] — owns the POC roadmap and the Prime Radiant architecture design; heard as Jono and as John

## Tool mentions

- [[aws]] — deployment target for the client chatbot and for per-client data silos
- [[claude]] — cited as the externally hosted model the Prime Radiant architecture depends on and cannot control
- [[siemens]] — incumbent control-system vendor still operating on half the client's Beijing site
- [[meos]] — platform name being retired in favour of the Janus platform label

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Speaker 3: not identified. No name in the speaker label.
- Speaker 1: not identified. No name in the speaker label.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M60QBQV12BW0AEENHFQ6S7J2).
