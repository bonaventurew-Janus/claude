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
page_layout: 2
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
meeting_qa_blocked_count: 4
meeting_qa_version: 1
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.72
meeting_qa_blocked_on: "ambiguous_source, other, person_merge"
related: [p-to-j-transition, persagy]
digest_body_sha: f8126a1b67e4eb65
---

# P to J Transition CEO Weekly — 28 Oct 2026

**Source:** Fireflies recording, 49 minutes, with [[bonaventure-wong|Bonaventure Wong]], Speaker 3 (unconfirmed) and Speaker 1 (unconfirmed). Not yet confirmed: Speaker 3, Speaker 1. Written by janus-brain from the transcript.

## Summary

The weekly Persagy-to-Janus transition call between the CEO and two colleagues covering the China platform side and Singapore operations. The agenda ran from a post-mortem of the Beijing JLL POC and the platform chatbot roadmap, through Prime Radiant architecture, client data-capture legality and tax residency, to Singapore travel costs, the 10 November China onboarding, the BIM/DTX work with Steve, and a closing round on investors and the Keppel pipeline. Fireflies labelled all three participants as generic speakers, so every attribution in this digest rests on in-transcript evidence rather than a confirmed Fireflies label.

## Decisions and directions

- **Drop the MEOS name and call the product the Janus platform.** The MEOS platform name is retired and the product is referred to as the Janus platform from now on. See [[drop-meos-name-for-janus-platform]].
- **Build client AI reporting on Prime Radiant, not on the inherited platform product.** The AI reporting and knowledge capability offered to clients will be built on Prime Radiant, combining industry research with the client's own operational data, rather than on the inherited AI report product the Beijing client rejected. Not fully settled: both sides agreed in principle but the design depends on a discussion with Michael's AI group that had not happened yet, and no owner or date was set. See [[client-ai-reporting-on-prime-radiant]].
- **Phase the platform chatbot behind dynamic dashboard generation.** The chatbot programme is phased: phase one delivers dynamic dashboard and UI/UX generation that can be demonstrated live, and the product-knowledge and change-request logic is built behind it in later phases. See [[chatbot-dashboard-ui-first-phasing]].
- **Give Steve until end of November to wire BIM into DTX, keep recruiting a BIM modeller.** Steve has until the end of November to demonstrate the BIM pipeline fully wired and importing automatically into DTX, and recruitment of a BIM modeller continues in parallel. See [[steve-bim-dtx-end-november-checkpoint]].
- **Client-deployed Prime Radiant instances stay closed to the client.** A Prime Radiant instance deployed for a client exposes file names only; the underlying knowledge wiki is not readable by the client and remains internal. Not fully settled: stated as the intended posture while the surrounding architecture - edge versus cloud, one instance or many - was explicitly handed to Jono's team and left open. See [[client-prime-radiant-closed-to-clients]].

## By Thu 29 Oct

- [ ] **Unblock the Singapore POC pipeline with Joyce before approving team travel.** Travel and accommodation spend for the Singapore team is being held back specifically because no POCs are in place; Joyce is named as the person the company is waiting on. Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Thu 29 Oct.

## This week

- [ ] **Deploy platform chatbot to AWS and embed it in the platform front end.** The chatbot cannot be shown to clients or used in a POC until it runs under company control rather than in a development sandbox, and running it on company AWS is what makes the security posture defensible. Owner: not confirmed.
- [ ] **Agree chatbot account, permission and token-usage controls with Jono.** An unmetered client-facing chatbot can burn the model token budget, and client accounts need permission boundaries before any external user touches the platform. Owner: not confirmed.
- [ ] **Get Jono to prioritise the phase-one dynamic dashboard build for POC and investor demos.** Jono owns the POC roadmap and may resist reprioritisation; the CEO has the standing to override on the grounds that the demonstration is needed for investors and for POC hooks such as CBRE and JLL. Owner: [[bonaventure-wong|Bonaventure Wong]] (not certain).
- [ ] **Share candidate data sources for the client knowledge base with the AI group.** The client-facing Prime Radiant needs a broader knowledge base than the internal meeting-derived one - industry research combined with client data - and the platform side knows which sources matter for building operations. Owner: not confirmed.
- [ ] **Book Singapore accommodation for a full month at the hotel rate.** The contract was being negotiated week by week when the landlord wants a month, and a month at the hotel rate is cheaper than a serviced apartment demanding roughly US$9,000 up front. Owner: not confirmed.
- [ ] **Recruit a BIM modeller as a parallel route to the digital twin pipeline.** Keeping both routes open means the company loses nothing if the end-of-November BIM-to-DTX demonstration fails. Steve's own position is that a BIM modeller is nice to have rather than a must have, which is a view the company does not want to be dependent on. Owner: [[bonaventure-wong|Bonaventure Wong]].
- [ ] **Draft the HoldCo advisory-share proposal for the Singapore investor.** The investor's objection is that Singapore alone is too small a market to justify his cheque; HoldCo advisory shares give him global revenue exposure and leverage his Japan relationships for the roll-up. He has committed one million now, with the rest contingent on seeing a POC running. Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Sat 31 Oct.
- Test the certification environment ahead of the China team's onboarding, which starts on 10 November. Owner: the team.
- Support Steve by supplying whatever files he asks for and not asking him to explain his process, so the team is not drawn into his method narration. Owner: the team.
- Hold the dynamic dashboard and UI/UX work as the immediate priority ahead of the deeper chatbot logic, even though the backend is already built. Owner: not confirmed.
- Expect Keppel to come back next week via Brian with two proposals already aligned with the consultancy and awaiting a single sign-off. Owner: the team.
- Consider running on-site training with the CEO during the China visit the following week, around the 10 November onboarding. Owner: not confirmed.

## Longer horizon

- [ ] **Wire the BIM pipeline end to end and prove automatic import into DTX.** The company needs only the DTX result, not the method. A verifiable automatic import is the single checkpoint deciding whether Steve carries the BIM work forward as a product or the hired BIM modeller route takes over. Owner: Steve (not certain). Due Mon 30 Nov.
- [ ] **Meet Richard Livingston in the UK on 11 November about European investment.** Richard Livingston has come back saying he is interested to invest and wants to put more money into the European market; the CEO intends to accept on condition the money is spread across the different entities so each raise carries more value. Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Wed 11 Nov.
- **Trade compounding domain knowledge for client data access.** Rather than competing on energy savings inside small replacement POCs, give the client something back so the company earns access to their data, and let the accumulated domain knowledge move the conversation from building-level savings to C-suite decision making. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Prime Radiant eventually absorbs the AI agent layer.** Agents are a transitional scaffold, and the end state is a live, self-updating Prime Radiant that already knows what research to run and what each client wants without being told.
- Target architecture of one Prime Radiant per building talking to a central cloud knowledge instance, with per-client data siloed in AWS and common research knowledge shared, and with latency, jurisdictional data residency and decision-signing tax exposure all designed by Jono's team and tested with Michael. Horizon: quarter.
- Make delivered applications self-serving so the training and certification team can build and run them without the AI team, with the infrastructure team taking maintenance and the AI team touching them only for bugs, the aim being to stop the AI team growing too large once R&D hands a product over. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- Spain as a possible next market after the UK, via an introduction to a former mayor of Madrid currently in Abu Dhabi whose husband is close to the royal family. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- Structure capital raising per market entity rather than as a single round, so investors can be placed across several entities and each raise carries more value, with HoldCo advisory shares used to compensate investors whose single market is too small on its own. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.

## Context

- **Beijing POC.** Written off as a failure - roughly 200 units in scope, no energy-saving control, no faults during the trial window, and an AI report product the client dropped after it produced wrong suggestions. The team will instead rebuild the client reporting capability on Prime Radiant using data it already holds.
- **Platform chatbot.** Phase one is dynamic dashboard and UI/UX generation for POC and investor demos; the deeper platform-knowledge and change-request logic is built behind it in later phases. This supersedes the presenter's opening proposal to ship the full chatbot structure as one piece.
- **Platform naming.** The MEOS name is dropped and everything is called the Janus platform from now on - a responsibility label rather than a product brand, since the deployed platform will in practice be the client's. Marketing supplies a final name later.
- **Prime Radiant architecture.** Not resolved. Per-building instances talking to a central cloud knowledge instance is the working picture, but one-versus-many for Singapore and London, cross-region latency, the legal basis for capturing client data, and where decisions are signed for tax purposes all go to Jono's team to design and to Michael to test.
- **BIM/DTX.** The CEO revised his earlier position on Steve after a long one-to-one. Steve gets until the end of November to show the pipeline wired and importing automatically into DTX; the team supplies files without asking for explanations; recruitment of a BIM modeller continues in parallel.
- **Singapore travel.** Book the full month at the roughly US$60 per night hotel rate rather than a serviced apartment, but the trip stays gated on POCs being in place, which is waiting on Joyce.
- **The Beijing POC could not demonstrate value because of how it was scoped.** Roughly 200 units were handed over for testing, there was no control loop for energy saving at that scale, and no equipment faults occurred during the trial window, so neither the energy-saving nor the fault-detection claim could be evidenced.
- The Beijing client dropped the AI report product entirely because the AI produced wrong suggestions and output the client judged meaningless when tested against real data.
- The Beijing client's motivation was replacing a control-system vendor that had exited China - Siemens still runs the other half of their Beijing industrial site - so they evaluated the offering against what it replaced rather than against where it could take them, and concluded a CMMS or BMS already did the same thing. (Bonaventure Wong)
- **The training and certification environment now supports a one-click reset.** The exam platform can be stood up, used for an assessment, and have all its data cleaned in a single operation, so practice, exam and exercise projects no longer need manual teardown.
- A hosted model outside the company's control cannot tell when a distributed collection has finished, so a portfolio-level query spanning building Prime Radiants in the UK, Singapore and other countries risks answering on partial data. The orchestration layer the company does control has to hold the response until all shards return. (Bonaventure Wong, not certain)
- **Where decisions are made and signed carries tax consequences for the group.** The CEO cannot make decisions in the same country without triggering tax exposure, and signing has to happen in Singapore, so Prime Radiant's architecture has to account for where knowledge and decisions sit. (Bonaventure Wong, not certain)
- **Prime Radiant's value compounds only when knowledge is collected in one place.** Splitting instances per jurisdiction makes it materially weaker, putting the compounding argument in direct tension with data residency and tax constraints. (Bonaventure Wong, not certain)
- Singapore accommodation at roughly US$60 a night is cheaper than a serviced apartment, which required about US$9,000 up front for a month; the CEO's instruction was to book the full month since the company pays either way.
- **The recurring friction with Steve on the BIM work is communication rather than capability.** He reports what he is doing step by step instead of what the output will be, which has repeatedly left the company unable to interpret progress or judge the result. (Bonaventure Wong, not certain)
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
- **Blocked.** The Singapore team's relocation is held back because the added cost cannot be justified without POCs in place, and the POC pipeline is waiting on Joyce. Blocks [[singapore-market-entry]].
- **Blocked.** The two Keppel proposals Brian is carrying are aligned with the consultancy but cannot move until the approver signs off. Blocks [[keppel-poc]].

## Open questions

- Should Prime Radiant be deployed as a single central instance or as multiple per-market instances for Singapore and London? (Bonaventure Wong)
- What legal basis and client sign-off does Janus need in order to capture, retain and reorganise a client's raw operational building data? (Bonaventure Wong)
- Can a client-facing Prime Radiant run on the on-premise edge computer at a client site, or must it sit in the cloud? (Bonaventure Wong)
- How should a portfolio-level Prime Radiant query behave when building-level instances in different countries do not return within the same window? (Bonaventure Wong)

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M60QBQV12BW0AEENHFQ6S7J2).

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

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.72
- Rationale: Full-transcript parse with correctly cautious Speaker 1/2/3 attribution; the decisions, positions, lessons and questions already written to the vault are well-evidenced. Two concrete defects remain: a brand-new decision page duplicates an already-resolved MEOS-naming decision from 2026-09-14, and the explicitly-named investor Guang was never linked to his existing, richly-documented profile. A CEO statement about Prime Radiant sitting on a client's edge computer also appears to contradict a previously-resolved hard no-on-premise policy and needs curator reconciliation.
- Transcript coverage: full
- Applied:
  - linked people/guang.md to sources/meetings/2026-10-28-p-to-j-transition-ceo-weekly-meeting.md
  - linked decisions/retire-meos-name-for-janus-digital-platform.md to sources/meetings/2026-10-28-p-to-j-transition-ceo-weekly-meeting.md
- Recommended knowledge updates:
  - enrich_existing: people/guang (0.85)
  - enrich_existing: people/dr-jiang (0.55)
  - archive_noise: decisions/drop-meos-name-for-janus-platform (0.85)
  - enrich_existing: decisions/retire-meos-name-for-janus-digital-platform (0.8)
- Review required:
  - person_merge: people/steve-gray.md - This meeting's unbound 'Steve' (BIM/DTX pipeline owner, subject of a CEO one-to-one and an end-of-November checkpoint) is plausibly Steve Gray (Chief Platform Officer; owns the in-house BIM server and Claude-to-IFC-to-Revit-to-GoPogo-to-Unreal pipeline per people/steve-gray.md), but no surname is ever spoken in this transcript, so the digest correctly left him unbound. Separately, the vault carries at least three more overlapping, unmerged stubs for what reads as the same person - people/steve.md (itself sourced from several earlier P-to-J weekly meetings in this same series), people/steve-g.md, and people/steve-grey.md - several sharing sources with people/steve-gray.md. A curator should confirm identity and consolidate the cluster before any future meeting in this series binds 'Steve' to a specific page.
  - person_merge: people/jono-austin.md - The vault carries at least four overlapping stub pages for what appears to be one person - people/jono-austin.md (person_status: external, alias jono@austin.tc, the slug this meeting's 'Jono'/'John' references land on), people/jon-austin.md and people/jon-a.md (both person_status: internal, alias jona@janusd.com), and people/jono.md - with directly conflicting internal/external status across them. This meeting does not introduce the conflict but inherits it: the owner of the POC roadmap and Prime Radiant architecture design is being split across duplicate identities. A curator should consolidate before relying on any one of these pages for ownership tracking.
  - ambiguous_source: vendors/procter-and-gamble.md - The digest's own missing_or_uncertain list flags the Beijing client as heard as 'PNG/PMG/PLC', which may be Procter & Gamble. vendors/procter-and-gamble.md already documents a JLL-routed P&G pilot (as of 2026-11-02) but for a UK/global office portfolio - a different scope than this meeting's Beijing industrial-site POC. A curator should confirm whether the Beijing site is part of the same global P&G account before any merge; do not auto-link on a phonetic guess alone.
  - other: questions/can-a-client-facing-prime-radiant-run-on-the-on-premise-edge-computer-at.md - The CEO's statement that a client-facing Prime Radiant 'could' sit on a client's on-premise edge computer 'initially' appears to soften or contradict the already-resolved policy in questions/can-a-client-require-that-their-data-stays-physically-on-their-own-prope.md, which states on-premise/single-tenant deployment was dropped entirely on 2026-07-28 as a hard red line (attributed to Jon Austin). A curator should determine whether this is a deliberate, narrow exception for Prime Radiant specifically or an inconsistency that needs correcting in one of the two pages.
