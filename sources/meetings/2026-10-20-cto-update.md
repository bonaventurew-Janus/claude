---
type: source
source_type: meeting
title: "CTO Update: Security Backlog, POC Hubs and BIM Hire — 20 Oct 2026"
slug: 2026-10-20-cto-update
created: 2026-10-20
recorded_at: "2026-10-20T06:00:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jon-austin]
duration_min: 51
fireflies_id: 01M4TA7F4XF4CE0M2PR0AXRBDP
fireflies_url: "https://app.fireflies.ai/view/01M4TA7F4XF4CE0M2PR0AXRBDP"
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-07T08:19:00Z"
parser_version: 6
page_layout: 5
summary: Jon Austin is putting application security at the top of the next sister-company delivery
topics: [application-security, cloud-cost, sister-company-decoupling, poc-strategy, bim-productisation, hiring, uk-market-entry, singapore-market]
decisions: [decoupling-work-is-the-only-sister-company-backlog-priority, application-security-fixes-top-the-delivery-backlog, hold-uk-environment-until-january-poc-migration, singapore-poc-ownership-moves-to-the-ceo, bim-product-led-by-domain-expert-with-project-engineer, redirect-bim-hire-away-from-development-background-candidate, singapore-and-london-as-regional-poc-hubs, thailand-as-engineering-hiring-hub]
action_items_count: 8
confidence_overall: high
original_title: CTO update
related: [2026-10-28-cto-update-prime-radiant-cloud-it-spend, 2026-09-29-cto-update-remote-policy-pe-partnership]
child_meetings: [2026-10-28-cto-update-prime-radiant-cloud-it-spend]
people_review: clear
speaker_resolution: labelled
people_binding_sha: 9a99eb6bca7b714c
meeting_qa_version: 1
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_blocked_on: "ambiguous_source, person_merge, privacy"
meeting_qa_blocked_count: 3
meeting_qa_score: 0.8
meeting_qa_status: awaiting-curator
digest_body_sha: e57031aff5c8b174
---

# CTO Update: Security Backlog, POC Hubs and BIM Hire — 20 Oct 2026

**Source:** Fireflies recording, 51 minutes, with [[bonaventure-wong|Bonaventure Wong]] and [[jono-austin|Jon Austin]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Jon Austin is putting application security at the top of the next sister-company delivery. The infrastructure clean-up Henry worked through is largely done, but a security assessment Euclid Wong shared from April or May still lists open application-layer vulnerabilities, and Jon will turn them into individual backlog work items ahead of any functional request. Bonaventure Wong set the same bar from the other direction: the only thing the sister company should build now is whatever completes the technical decoupling, no new features. He is also holding UK cloud spend until January, when the PJ team migrates from Singapore to run the UK POC, and he has taken Joyce Woo off the Singapore POCs and put himself on them, moving her towards regional corporate development and investor relations.

The second half reset how the BIM product gets built and staffed. Steve looks like the wrong fit — he can code but has no BIM modelling experience — so the search switches to a senior BIM modeller who already uses AI, hired remotely on a consultant basis, with a project-based engineer behind them; Jon takes the existing JD from Michael Long and works his own network, and Bonaventure will refine it. Commercially, Bonaventure wants Singapore and London to be the only POC markets for their regions rather than one POC per country, and Thailand to be the engineering hiring hub at local rates, with Jon and Michael Long building the cost forecast before the next call. Still open: what each additional market environment actually costs on AWS, whether to take AWS's one-year commitment, whether UK investors will accept Singapore-hosted technical validation, and what in the BIM tooling is proprietary enough to sell.

## Decisions and directions

- **Build nothing but the decoupling work until the handover is complete.** The only work the sister company should take on now is whatever is needed to complete the technical decoupling, with no additional features in the backlog. See [[decoupling-work-is-the-only-sister-company-backlog-priority]].
- **Application-security fixes take priority over functional work in the next delivery.** The open application-layer vulnerabilities become individual work items for the sister company's next delivery, ahead of any short-term functional requirement. Not fully settled: bonaventure did not explicitly endorse the security ordering; he re-stated the first priority as whatever completes the decoupling, which is compatible but not the same framing. See [[application-security-fixes-top-the-delivery-backlog]].
- **Hold UK cloud spend until the January POC migration.** No UK environment will be spun up until there is a deal to justify it; the target is January, when the PJ team migrates from Singapore to stand up a local UK model for the POC. Not fully settled: january is an aim rather than a committed date, and it still depends on UK traction and on whether an investor insists on seeing a local model sooner. See [[hold-uk-environment-until-january-poc-migration]].
- **Bonaventure takes the Singapore POCs and Joyce moves to regional corporate development.** Joyce Woo is taken off the Singapore POC pipeline, Bonaventure runs it himself, and Joyce moves to regional corporate development and investor relations focused on capital raising. See [[singapore-poc-ownership-moves-to-the-ceo]].
- **Lead the BIM product with a senior BIM modeller, not a developer.** The BIM product will be owned by a senior BIM modeller with hands-on domain expertise who already uses AI, hired remotely on a consultant basis, with a project-based engineer supporting rather than a full-time developer hire. See [[bim-product-led-by-domain-expert-with-project-engineer]].
- **Stop the current BIM hire and restart the search on domain expertise.** The current candidate is judged not to be the right fit because he lacks BIM modelling expertise despite a development background, and the search is redirected to a senior BIM modeller. Not fully settled: the formal decision was still pending at the Friday review when the meeting took place. See [[redirect-bim-hire-away-from-development-background-candidate]].
- **Run POCs only in Singapore and London, not in every market.** Singapore serves as the POC market for the whole Asian region and London for its region; group customers headquartered elsewhere do a POC on their Singapore or London asset and then roll out across jurisdictions without a local POC. Not fully settled: bonaventure framed it as what he is hoping for, adding that if it does not hold they have to think again; it has not yet been tested with a cross-border customer. See [[singapore-and-london-as-regional-poc-hubs]].
- **Batch new engineering hires into Thailand.** New engineering hires will be batched into Thailand, hiring at local rather than expatriate or international rates, while legal and financial separation from the sister company stays strict and outsourcing remains acceptable. Not fully settled: the cost model behind it has not been built yet; Jon and Michael Long are producing a directional forecast before the next call. See [[thailand-as-engineering-hiring-hub]].

## Action items

### This week

- [ ] **Convert application-security findings into PJ backlog work items.** Owner: [[jono-austin|Jon Austin]].
  - Why: Open application-layer vulnerabilities are a commercial roadblock, not an active exploit risk. If Keppel or similar prospects accelerate, unresolved findings could delay a POC.
  - Definition of done: Every finding from the April/May application-security assessment exists as a discrete, prioritised work item in the delivery backlog handed to the sister company.
  - Depends / related: Depends on the April/May assessment shared by Euclid Wong, Jon's written priorities note, and the sister company's delivery capacity. Infrastructure findings are already closed out by Henry.
  - Owner reasoning: Jon raised the assessment, wrote the priorities note himself, and described the conversion into work items as his own next step.
  - Parent task: Persagy Janus transition
  - Related existing tasks: Application security remediation, Persagy Janus transition delivery backlog
  - Search terms: application security, vulnerability remediation, delivery backlog, Euclid assessment
  - Evidence: **Jon Austin**: it's about kind of just turning those into individual work items and then they use whatever mechanism that they have to go and resolve it.
- [ ] **Source a senior BIM modeller from Jon's network using the existing JD.** Owner: [[jono-austin|Jon Austin]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: No in-house BIM domain expertise is the stated bottleneck on certification and on productising the BIM work. The previous candidate had the development background but not the modelling experience.
  - Definition of done: A shortlist of senior BIM modellers with AI-assisted modelling experience sourced against the refined JD, with at least one candidate in conversation.
  - Depends / related: Depends on Michael Long for the existing JD and on Bonaventure Wong to refine it. The role is intended to be remote and consultant-based, supported by a project engineer rather than a full-time developer.
  - Owner reasoning: Direct delegation: Bonaventure asked Jon to touch base with Mike for the JD and work his network, and Jon had already offered to find someone.
  - Parent task: BIM productisation
  - Related existing tasks: BIM productisation, BIM modelling automation, Janus Digital hiring plan
  - Search terms: BIM modeller, domain expert hire, job description, Michael Long, BIM productisation
  - Evidence: **Bonaventure Wong**: So if you can touch base with Mike, they've got a jd.
- [ ] **Refine the BIM modeller job description.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: The previous search produced a candidate with a development background and no BIM modelling expertise. The JD has to change before the search restarts.
  - Definition of done: A refined JD naming manual BIM modelling experience and AI-assisted working as the primary requirement, shared with Jon Austin and Michael Long.
  - Depends / related: Depends on the existing JD held by Michael Long and on the Friday decision about the current candidate.
  - Owner reasoning: First-person commitment: Bonaventure said he would refine the JD himself.
  - Parent task: BIM productisation
  - Related existing tasks: BIM productisation, Janus Digital hiring plan
  - Search terms: BIM modeller JD, job description refine, BIM productisation, domain expertise
  - Evidence: **Bonaventure Wong**: Work with that jd I will refine it and if you're within your network, we'll find somewhere.
- [ ] **Give feedback on the investor update draft.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Thu 22 Oct. Raised by [[jono-austin|Jon Austin]].
  - Why: The investor update is the narrative investor-facing document, closer to an annual report than a metrics pack, and is waiting on the CEO's review before it goes out.
  - Definition of done: Written feedback sent to Jon Austin, or confirmation that the update is good to go.
  - Depends / related: Depends on the draft Jon circulated on 19 October and on Bonaventure clearing his office meeting preparation first. He expected to get to it on Thursday.
  - Owner reasoning: First-person commitment in response to Jon's direct request for feedback on the update he sent the day before.
  - Related existing tasks: Investor white paper, Capital raising
  - Search terms: investor update, narrative feedback, Jon Austin draft
  - Evidence: **Jon Austin**: Any feedback or the investor update that I sent through yesterday
- [ ] **Connect the Cayman entity to the holding company to unlock the source handover.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: Until the entities are connected and signed off, the sister company will not release the code, which gates the whole technical decoupling and the handover of everything the engineering team needs.
  - Definition of done: The Cayman entity is formally connected to the holding company and the sister company has granted full access, including source code.
  - Depends / related: Depends on family shareholder sign-off, the new investors' requirements, and legal counsel. Originated from the change from the ADGM entity to the Cayman entity after a partner exit. Bonaventure expected it within one to two weeks.
  - Owner reasoning: First-person commitment: Bonaventure is running the entity restructuring himself and described the remaining step as his to close.
  - Parent task: Cayman holding company setup
  - Related existing tasks: Cayman holding company setup, Persagy Janus transition, Group entity restructuring
  - Search terms: Cayman entity, holding company, source code release, entity restructuring
  - Evidence: **Bonaventure Wong**: until they're signed off, they won't sign off the code across.
- [ ] **Visit the sister company in early December to sync the 2027 roadmap.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: Supporting Janus is a cost to the sister company. A shared roadmap and a decoupling deadline turn an open-ended dependency into a finite obligation for both sides.
  - Definition of done: The trip has taken place and both sides hold an agreed roadmap for next year and a target decoupling date.
  - Depends / related: Depends on the entity connection and shareholder sign-off landing first. Bonaventure suggested Jon could travel with him.
  - Owner reasoning: First-person commitment; Bonaventure also floated doing the trip together with Jon.
  - Parent task: Persagy Janus transition
  - Related existing tasks: Persagy Janus transition, P to J transition
  - Search terms: sister company visit, roadmap sync, decoupling timeline, December trip
  - Evidence: **Bonaventure Wong**: I'll go and see Persuke and maybe we do a trip together.
- [ ] **Reference-check the Singapore CEO candidate via Mission Plus contacts.** Owner: [[bonaventure-wong|Bonaventure Wong]] (not certain). Raised by [[jono-austin|Jon Austin]].
  - Why: The candidate is being brought in below his current bank package and the offer is being finalised. An independent reference from people who have worked with him de-risks the hire.
  - Definition of done: A reference conversation with the Mission Plus contacts has happened and the feedback is captured before the offer is confirmed.
  - Depends / related: Depends on Jon Austin's Mission Plus contacts. The candidate has a three-month notice period and Janus cannot match his current bank package.
  - Owner reasoning: Jon suggested it directly to Bonaventure, who owns the hire and is finalising the package; Bonaventure did not verbally accept the task, so the ownership is inferred from who holds the relationship.
  - Parent task: Singapore hiring
  - Related existing tasks: Singapore hiring, Janus Digital hiring plan
  - Search terms: Singapore country CEO, reference check, Mission Plus, candidate package
  - Evidence: **Jon Austin**: definitely have a chat to the Mission plus guys because they'll, they would have met him
- **Sift the sister company's shared documents.** They sent a document pack instead of holding a meeting, and Jon is working through it to establish what he already has. Owner: [[jono-austin|Jon Austin]].
- **Close out the current BIM candidate on Friday.** The decision lands at the end of the week and has been signalled so it will not be a surprise. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Meet the Endura team in Abu Dhabi.** Introductions that would open Thailand, Taiwan, Malaysia, Japan and Korea, treated this quarter as meet-and-greet to find a hook. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Travel to Hong Kong on Monday.** The next CTO call runs from Hong Kong, so the slot may move to a closer time zone before Beijing and then London. Owner: [[bonaventure-wong|Bonaventure Wong]].

### Longer horizon

- [ ] **Build the Thailand hiring cost forecast with Michael Long.** Owner: [[jono-austin|Jon Austin]]. Due Wed 28 Oct.
  - Why: The Thailand hub decision rests on a local-rate cost argument that has not been quantified. Without a model the investment cannot be argued either way.
  - Definition of done: A directional cost model for Thailand-based engineering hiring exists and has been walked through with Bonaventure on the following CTO call.
  - Depends / related: Depends on Michael Long for headcount and HR data, and on Jon's research into local salary rates over the last five years. Feeds the next CTO update.
  - Owner reasoning: First-person commitment: Jon said he would build the model with Michael straight after this call and bring it to the next one.
  - Parent task: Thailand tech hub
  - Related existing tasks: Thailand tech hub, Company budget forecast, Janus Digital hiring plan
  - Search terms: Thailand hub, hiring cost model, headcount forecast, local rates, Michael Long
  - Evidence: **Jon Austin**: this call next is we'll build out the model
- **UK environment and POC.** From January the PJ team migrates from Singapore to the UK to stand up a local model and run the POC, taking Janus to two live markets. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **Singapore as the local lighthouse market.** November and December go into building Singapore out as a templatable local team, with the UK following the year after. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **UK institutional pipeline.** Bonaventure is in the UK from 9 November to meet four PLCs, including an infrastructure group, Long Harbour, CBRE and Blackstone. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: weeks.
- **Singapore country CEO.** A candidate is identified and the package is being finalised, with a three-month notice period and a potentially larger role later. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **Regional market introductions.** Endura would open Thailand, Taiwan, Malaysia, Japan and Korea, with Joyce pushing early next year and William taking the other markets. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Platform officer role.** A dedicated owner for the customer-facing layer so each deployment's presentation can be built bespoke on top of the platform using AI.
- **Self-serve training and certification.** If certification is taught well enough, customers roll out their own buildings and Janus only stays involved for high-touch work.
- **Self-funding markets.** Roughly ten buildings in a market makes that market fund itself, which is the threshold the POC push is aimed at. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.

## Blockers

- The sister company will not release the source code and full access until the Cayman entity is connected to the holding company and the shareholders sign off. Blocks [[persagy-janus-transition]]. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Having no in-house BIM domain expertise is the bottleneck on certification and on turning the BIM work into a scalable product. Blocks [[bim-productisation]]. Owner: [[jono-austin|Jon Austin]].
- The sister company refuses to convert the BIM library and is not AI-driven, which is holding up the PJ team's work. Blocks [[bim-modelling-automation]].
- Engineering investment cannot be allocated until a crisp backlog is compiled from the product knowledge currently spread across Bonaventure, Rose and Euclid. Blocks [[prime-radiant]]. Owner: [[jono-austin|Jon Austin]].

## Findings

- **Security risk sits in the application, not the infrastructure.** The infrastructure items are cleaned up, but the digital platform still carries open application-layer vulnerabilities. (Jon Austin)
- **Security assessment from April or May is unresolved.** Euclid shared an assessment identifying a set of vulnerabilities that generally still need resolving. (Jon Austin)
- **Idle cloud resources drive the cost problem.** An environment that does not process data daily still costs about ten thousand a month, and scaling that per market could reach a hundred thousand. (Jon Austin)
- **No Janus or Janus-adjacent deployment in China.** The live Chinese deployments are personal family business, generate no Janus revenue, and Janus does not own that market. (Bonaventure Wong)
- **Only the technology link remains.** Janus is legally and financially separate from the sister company but still relies on them for updates, so decoupling is now a technical problem. (Bonaventure Wong)
- **Hire the domain expert before the engineer on domain-heavy products.** The candidate with a development background but no BIM modelling experience could not judge what the build required. (Bonaventure Wong)
- **The sister company will not convert the BIM library.** They do not do the conversion themselves and are not AI-driven, which is frustrating the PJ team. (Bonaventure Wong, not certain)
- **Keppel wants in-situ alerts, not a dashboard.** They want errors, movements and actions shown as a pop-up on the building view at the moment the page loads. (Bonaventure Wong)
- **The building view is visually static.** Live data flows through but nothing moves or predicts, so the model looks still even though it is live. (Bonaventure Wong)
- **PJ team has UK visas.** The development team can travel to the UK to support and train the local team and work alongside them on the POC. (Bonaventure Wong)
- **Singapore POC handover failed on relationship ownership.** All the live POC relationships are Bonaventure's and he does not sit in Singapore, so one opportunity fell away. (Bonaventure Wong, not certain)
- **The backlog is undefined and spread across people.** Product knowledge sits with Bonaventure, Rose and Euclid rather than in a written list, so investment cannot be allocated against it. (Jon Austin)

## Open questions

- What is the minimum viable cloud footprint and the additional cost for each new market environment Janus spins up? (Bonaventure Wong)
- Should Janus take the one-year AWS commercial commitment to reduce the cost of idle resources? (Jon Austin)
- Will UK prospects and investors accept technical validation run out of Singapore, or does each market need its own local model before a deal closes? (Jon Austin)
- Which parts of the manual BIM modelling process can AI take over, and do the existing Revit files need converting into another format first? (Bonaventure Wong)
- Which parts of the BIM tooling and library are proprietary to Janus and which are not? (Bonaventure Wong)

## Context

- **Application security.** Jon will turn the vulnerabilities from Euclid's April/May assessment into individual work items for the PJ team, ahead of any functional backlog. Infrastructure is considered largely clean already.
- **Cloud footprint.** Singapore stays the demo and POC environment and the UK environment waits until January, when the PJ team migrates to run the UK POC. Jon's earlier suggestion that Singapore could also carry UK commercial validation was left unsettled after Bonaventure said investors want to see a local model in their own city.
- **BIM product hiring.** The plan ends on a senior BIM modeller with domain expertise, hired remotely on a consultant basis and supported by a project-based engineer, replacing the earlier approach built around a developer background.
- **POC market strategy.** Singapore and London become the regional POC hubs, with no separate POC per country; group customers get rolled out from a single proven first building.
- **Hiring hub.** New engineering hires batch into Thailand at local rather than expatriate rates, and Jon and Michael Long will build the cost forecast before the next call.
- **Decoupling.** The source-code release still waits on connecting the Cayman entity to the holding company, and Bonaventure plans a trip to the sister company in early December to sync the 2027 roadmap and agree a decoupling timeline.
- **Should UK prospects be served from the existing Singapore environment, or does the UK need its own deployment now?**
  - Jon Austin: For early UK deals and pipeline, run technical validation out of Singapore. The data will be a subset or anonymised anyway, and telling prospects that validation happens in Singapore while production will run in the UK is not a big barrier for them. (15:10, 15:34, 15:46)
  - Bonaventure Wong: Partly agrees, but where a prospect is also an investor they want to see the local model running in their own city. The cost of a local environment is small relative to that, and the investors are funding it themselves — the real concern is burning money on idle environments before the POCs land. (15:57, 16:01, 16:22)
  - Not settled: No UK environment will be spun up yet, with January pencilled in for the PJ team's migration; whether Singapore can carry UK commercial validation depends on whether a specific investor or prospect insists on seeing a local model in their own market.
- **Does the BIM product need a hired software engineer, or only a domain expert?**
  - Jon Austin: Asks for one mid-level engineering headcount. The product is standalone and not tied to the sister company, so a relatively cheap AI-accelerated engineer could get it launched, provided a domain expert feeds them well-defined features. Frames the domain side as product management, possibly only a day a week. (26:28, 27:56, 28:24, 32:08)
  - Bonaventure Wong: Questions whether a software developer is needed at all. The scarce ingredient is someone who has done BIM modelling manually and can now drive it with AI; engineering support can come part-time from the existing team. The previous candidate had the development background but not the BIM expertise, and lost the thread. (27:26, 28:28, 29:21, 30:19)
  - Agreed: Resolved: a senior BIM modeller with domain expertise leads and defines the feature set; an engineer supports on a project basis rather than full time, drawn from the existing internal team or hired cheaply for about three months.

## Fact-check

Not checked: this meeting is private.

## Topics

- application-security
- cloud-cost
- sister-company-decoupling
- poc-strategy
- bim-productisation
- hiring
- uk-market-entry
- singapore-market

## Related

- Project: [[persagy-janus-transition]] — the decoupling from the sister company framed the first and last third of the call
- Project: [[cayman-holding-company-setup]] — connecting the Cayman entity to the holding company gates the source-code release
- Project: [[bim-productisation]] — the hiring model for the standalone BIM product was agreed here
- Project: [[bim-modelling-automation]] — what AI can take over from the manual Revit process was left open
- Project: [[uk-market-entry]] — January UK environment spin-up and the four PLC meetings from 9 November
- Project: [[singapore-poc-programme]] — Singapore designated the regional POC hub and Bonaventure took back the pipeline
- Project: [[thailand-tech-hub]] — new engineering hires to be batched into Thailand at local rates
- Project: [[keppel-poc]] — Keppel's pop-up alert requirement and the commercial risk from unresolved security findings
- Project: [[prime-radiant]] — deferred product ideas are parked there and Jon wants the backlog compiled
- Concept: [[sister-company-decoupling]] — the technology link is the only remaining connection to be severed
- Concept: [[reit-poc-lighthouse]] — Singapore and London to be built as templatable lighthouse markets
- Vendor: [[aws]] — per-environment cost and the one-year commitment option discussed at length
- Vendor: [[persagy]] — the sister company that built the platform and still owns the source code
- Vendor: [[keppel]] — lead prospect whose requirements and timing drive the security priority
- Vendor: [[genting]] — named as a multi-jurisdiction group that could be rolled out from a Singapore POC
- Vendor: [[oue]] — named as an Indonesian group whose Singapore asset could host the POC
- Vendor: [[cbre]] — one of the four UK meetings sought for the November trip
- Vendor: [[blackstone]] — one of the four UK meetings sought for the November trip
- Vendor: [[long-harbour]] — one of the four UK PLCs on the November trip
- Vendor: [[endura]] — Abu Dhabi meeting that would open Thailand, Taiwan, Malaysia, Japan and Korea
- Vendor: [[passive-logic]] — the incoming marketing hire's current employer, used as a competitive reference point
- Vendor: [[mission-plus]] — proposed reference source on the Singapore country-CEO candidate
- Vendor: [[revit]] — the format the existing manual BIM models are held in
- Vendor: [[standard-chartered-bank]] — the Singapore country-CEO candidate's current employer, via its SC Ventures spin-out
- Person: [[joyce-woo]] — taken off the Singapore POCs and moved to regional corporate development and IR
- Person: [[michael-long]] — holds the BIM job description and will build the hiring cost forecast with Jon
- Person: [[euclid-wong]] — shared the April/May application-security assessment and holds product backlog context
- Person: [[henry]] — credited with working through the infrastructure security items and recommending AWS cost options

## Related meetings

- follow-up: [[2026-10-28-cto-update-prime-radiant-cloud-it-spend]] — Jon said the cost model would be built for the next call, and Bonaventure said he would take that call from Hong Kong
- related: [[2026-09-29-cto-update-remote-policy-pe-partnership]] — previous instance of the same recurring CTO update between Bonaventure Wong and Jon Austin

## Tool mentions

- [[aws]] — cost of idle per-market environments and a possible one-year commercial commitment to lower it
- [[revit]] — the existing manual BIM models are held in Revit alongside a Janus-owned library
- [[claude]] — the profile of the supporting engineer — AI-accelerated development against well-defined specs
- [[prime-radiant]] — where deferred product ideas are parked until the POCs are won
- [[mission-plus]] — suggested as a reference source on the Singapore country-CEO candidate
- [[passive-logic]] — the company the incoming marketing hire is joining from, described as two generations behind on data and context

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M4TA7F4XF4CE0M2PR0AXRBDP).
