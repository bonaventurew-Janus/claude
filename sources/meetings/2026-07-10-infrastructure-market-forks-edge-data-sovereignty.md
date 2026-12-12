---
type: source
source_type: meeting
title: "Infrastructure Brief: Market Forks, Edge, Data Sovereignty — 10 Jul 2026"
slug: 2026-07-10-infrastructure-market-forks-edge-data-sovereignty
created: 2026-07-10
recorded_at: "2026-07-10T06:00:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jon-austin, rosa-wu, euclid-wong, jdg-cr01]
duration_min: 80
fireflies_id: 01KWX221V31XD9QXA0NGEX83PE
fireflies_url: "https://app.fireflies.ai/view/01KWX221V31XD9QXA0NGEX83PE"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:04Z"
parser_version: 6
page_layout: 5
summary: "Bonaventure Wong briefed Jon Austin, the newly onboarded infrastructure lead, in the first working session after Monday's kickoff, translating Janus commercial strategy into an infrastructure mandate"
topics: [infrastructure architecture, data sovereignty, persagy decoupling, edge computing, aws multi-market, keppel singapore poc, clean room governance, connectivity pricing]
decisions: [persagy-technology-decoupling-within-12-months, persagy-clean-room-question-routing, per-market-forked-deployment-no-cross-border-operating-data, china-portfolio-prime-contract-and-financial-data-ownership, dubai-only-source-control-for-tax-substance, singapore-poc-priority-over-ai-office-infrastructure]
action_items_count: 7
confidence_overall: high
original_title: Infrastructure meeting
people_review: pending
speaker_resolution: inferred
people_binding_sha: 857195bfc04904b2
related: [data-sovereignty]
reparse_requested: people-labels
meeting_qa_blocked_on: "ambiguous_source, other, person_merge"
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.86
meeting_qa_at: 2026-11-29T08:15:50Z
meeting_qa_blocked_count: 4
meeting_qa_version: 1
digest_body_sha: d0e26269bd696a2a
---

# Infrastructure Brief: Market Forks, Edge, Data Sovereignty — 10 Jul 2026

**Source:** Fireflies recording, 80 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[jono-austin|Jona]], [[rosa-wu|Rosa Wu]], [[euclid-wong|Euclid Wong]] and [[jdg-cr01|jdg-cr01@janusd.com]]. Some speakers were identified from the transcript, not from Fireflies labels. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong briefed Jon Austin, the newly onboarded infrastructure lead, in the first working session after Monday's kickoff, translating Janus commercial strategy into an infrastructure mandate. Singapore is the near-term focus: a live Keppel Urban Solutions POC priced at roughly $15,000 per building per month as a cost-recovery fee, with outcome-based pricing only after about six months and an agreed benchmark, and Keppel South Central acting as the lab for connectivity and unit economics. Bonaventure set the architectural constraints: every market is a fork with local isolation, operating data never crosses borders (only financial data, with approval), an edge server sits in each building for continuity and to keep low-value model compute off AWS, and Janus must stay cloud-agnostic because not every market has a full AWS region. He confirmed Janus will sever itself from sister company Persagy's technology within the next 12 months, with the Dubai PJ department acting as the clean-room filter and single routing point for all architecture questions, and PJ deliberately excluded from the new infrastructure Slack channel. Jon committed to three written deliverables - an edge-to-cloud connectivity position (internet/API versus AWS Direct Connect), a future-state multi-market architecture paper using AWS account demarcation at organisation/country/client level with shared-core, market and client cost tiers, and a prioritised initiative list for investment decisions - plus a Dubai-only GitHub and release-management setup driven by tax substance. Left unresolved: where China portfolio financial data lands and at what latency, who pays the edge-to-cloud connectivity fee (client, partner or operator), and whether the financial layer should sit on separate infrastructure from the operating layer.

## Decisions and directions

- **Sever Janus technology from Persagy within 12 months.** Janus will fully decouple its technology stack from sister company Persagy within the next 12 months, continuing to take patches, features and bug fixes from Persagy until the cut-over. See persagy-technology-decoupling-within-12-months.
- **Route all Persagy questions through the PJ department clean room.** All architecture and application questions to Persagy go through the Dubai PJ department, which acts as the compliance filter, and PJ is kept out of the new infrastructure Slack channel. See persagy-clean-room-question-routing.
- **Every market is a locally isolated fork with no cross-border operating data.** Each market gets its own fork of the platform with local nuances and features, no operating data leaves the country, and only financial data may move and only with approval. See per-market-forked-deployment-no-cross-border-operating-data.
- **Janus holds the prime contract in China and owns the financial data layer.** In the China shopping-mall portfolio Janus holds the head contract and subcontracts operations to Persagy, keeping ownership of the financial data that flows up, and delivers as a product rather than on an outcome basis. Not fully settled. See china-portfolio-prime-contract-and-financial-data-ownership.
- **Stand up source control for Dubai only, not a global solution.** The new GitHub-based source-code and release-management setup is scoped to the Dubai engineering entity rather than built as a global platform. See dubai-only-source-control-for-tax-substance.
- **Singapore POC work takes priority over AI Office internal infrastructure.** Hosting and release-gating the AI Office's internally built tools on Janus infrastructure is deferred; Jon Austin's capacity goes to the Singapore POC infrastructure first. Not fully settled. See singapore-poc-priority-over-ai-office-infrastructure.

## Action items

### This week

- [ ] **Write edge-to-cloud connectivity options position for building sites.** Owner: [[jono-austin|Jona]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Janus needs documented edge-to-cloud transport options and volumes before it can price the connectivity component of a building deployment or decide whether the client, partner or operator pays.
  - Definition of done: Written position covering point-to-point, internet/API and AWS Direct Connect, with edge-to-cloud volumes and the requirements needed to price each option, reviewed by Bonaventure Wong.
  - Depends / related: Depends on Bonaventure Wong for commercial framing, the PJ department for current Singapore deployment detail, and the edge server hardware specification. Relates to the Keppel Singapore POC and the multi-market architecture paper.
  - Owner reasoning: First-person commitment by Jon Austin after Bonaventure raised the point-to-point versus internet question and said a requirements view is what gives Janus clarity on pricing.
  - Parent task: Multi-market infrastructure architecture blueprint
  - Related existing tasks: Infrastructure Migration, AI Native Infrastructure
  - Search terms: direct connect, edge to aws connectivity, point to point, connectivity pricing
  - Evidence: Bonaventure Wong: it would be good to get a point to point what are the requirements and that gives us clear how to price it.
- [ ] **Draft future-state multi-market AWS architecture paper.** Owner: [[jono-austin|Jona]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Janus intends to enter new markets within six to twelve months and needs a repeatable, cost-attributable, sovereignty-compliant deployment pattern rather than ad hoc per-client builds.
  - Definition of done: Written future-state architecture paper with organisation/country/client AWS account model, shared-core / market / client cost tiers, shared-core resiliency position, and a documented new-market and new-client onboarding path.
  - Depends / related: Depends on Bonaventure Wong for data sovereignty constraints, the PJ department for application architecture answers, and Steve Grey for platform and dashboard requirements. Relates to the connectivity position and the Singapore POC.
  - Owner reasoning: First-person commitment by Jon Austin; infrastructure architecture is explicitly his mandate, which Bonaventure described as 'the highway'.
  - Parent task: Multi-market infrastructure architecture blueprint
  - Related existing tasks: Infrastructure Migration, AI Native Infrastructure, Global Expansion 2026
  - Search terms: aws account demarcation, shared core infrastructure, market specific cost, future state architecture
  - Evidence: Jon Austin: there needs to be an assumption about some shared core infrastructure costs
- [ ] **Present prioritised infrastructure initiative list for investment decision.** Owner: [[jono-austin|Jona]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Jon needs agreed investment priorities to convert the strategy briefing into funded infrastructure work, and Bonaventure wants to choose explicitly what gets deferred.
  - Definition of done: Prioritised initiative list presented to Bonaventure Wong with an invest-now or defer decision recorded per item.
  - Depends / related: Depends on architecture answers from the PJ department, Obsidian knowledge base access, and Bonaventure Wong for prioritisation. Relates to the multi-market architecture paper.
  - Owner reasoning: First-person commitment by Jon Austin, who named it as his own next step after Bonaventure asked him to convert the strategy briefing into concrete deliverables.
  - Parent task: Multi-market infrastructure architecture blueprint
  - Related existing tasks: Infrastructure Migration
  - Search terms: infrastructure initiative list, investment priorities, hygiene backlog, jon austin
  - Evidence: Jon Austin: present a whole bunch of different initiatives and then we can decide which ones to invest in
- [ ] **Send architecture question list to the PJ department via Slack.** Owner: [[jono-austin|Jona]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Jon's architecture recommendations and initiative prioritisation are blocked on application-architecture answers that only the PJ department or Persagy can give, and PJ is the mandated clean-room route.
  - Definition of done: Question list delivered to the PJ department in Slack, with answers received or escalated and open items tracked.
  - Depends / related: Depends on the PJ department in Dubai, Persagy for escalated answers, and Slack access. Relates to the Persagy clean-room routing decision.
  - Owner reasoning: Direct delegation: Jon asked where to direct his questions and Bonaventure instructed him to give the question list to the PJ department, confirming they are reachable on Slack.
  - Parent task: Multi-market infrastructure architecture blueprint
  - Search terms: pj department, architecture question list, persagy escalation
  - Evidence: Jon Austin: I might need to put some questions forward to PJ about some of the architecture and how it works
- [ ] **Review AI Office proposals and architectural designs with Michael Bruck.** Owner: [[jono-austin|Jona]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Michael Bruck owns the tooling layer that plugs into Janus infrastructure and the AI Office needs a release-gating path onto it; Jon already opened the thread on Slack.
  - Definition of done: Review held with Michael Bruck and a short written view on AI Office proposals, designs and release-gating requirements.
  - Depends / related: Depends on Michael Bruck and the Monday Slack connect; competes with Singapore POC workload, which Bonaventure Wong ranked first.
  - Owner reasoning: First-person commitment by Jon Austin, who had already reached out to Michael Bruck on Slack; Bonaventure reinforced that Michael holds the tools and connections for whatever Jon needs.
  - Related existing tasks: Group AI Tooling Policy
  - Search terms: michael bruck, ai office proposals, architectural design review, internal infrastructure release
  - Evidence: Jon Austin: I've got a little, a small piece of work to follow up with Michael as well.
- [ ] **Set up GitHub source control and release rules for Dubai developers.** Owner: [[jono-austin|Jona]] (not certain).
  - Why: Developers joining the Dubai entity have no source-control or release process because the China team used a non-GitHub tool, and the rules must exist before they start.
  - Definition of done: GitHub organisation created for the Dubai entity with documented source-code and release-management rules published to developers before onboarding.
  - Depends / related: Depends on the Dubai office (Euclid Wong) and the developer hiring timeline; scoped to Dubai only for tax substance, per Bonaventure Wong.
  - Owner reasoning: Raised from the shared Dubai office room account and explicitly accepted by Jon Austin ('I can add that to the list, no problem'); the requesting individual cannot be separated because the room account carries both Rosa Wu and Euclid Wong.
  - Parent task: Dubai engineering entity stand-up
  - Search terms: github, source code management, release management, dubai developers
  - Evidence: Jon Austin: Okay, cool. I can add that to the list, no problem.
- [ ] **Create infrastructure Slack channel excluding the PJ department.** Owner: [[bonaventure-wong|Bonaventure Wong]] (not certain).
  - Why: Jon Austin needs a channel to reach the infrastructure team, and the PJ department must stay outside it to preserve the clean room with Persagy.
  - Definition of done: Infrastructure Slack channel created with Jon Austin and the infrastructure team as members and no PJ department members.
  - Depends / related: Depends on Slack workspace administration and a decision on who belongs to the infrastructure team. Relates to the Persagy clean-room decision.
  - Owner reasoning: Bonaventure stated the intent himself in response to Jon asking to be added to whatever channels are appropriate; Rosa Wu or the Dubai office may execute it, so the owner is the stated speaker rather than a confirmed doer.
  - Search terms: slack channel, infrastructure channel, pj department exclusion, chinese wall
  - Evidence: Bonaventure Wong: Keep him, keep that department outside of pj. Keep that separate. Don't put them in.
- Give Jon Austin access to the Obsidian knowledge base so he can onboard by asking it questions, with Jon acting as the first test of how well it answers. Owner: Rosa Wu / Michael Bruck. Raised by [[bonaventure-wong|Bonaventure Wong]].
- Jon Austin will spend the coming week processing the briefing, expanding his question backlog and shaping his proposed next steps. Owner: [[jono-austin|Jona]].
- Jon Austin has an introductory call with Andrew Soane on Monday, alongside connecting with Michael Bruck. Owner: [[jono-austin|Jona]].
- The Dubai engineering team needs to identify a cost-effective replacement for the Chinese AI APIs it can no longer use. Owner: Dubai engineering (DXB office).

### Longer horizon

- Harden the current AWS architecture so it is ready to deploy into the markets Janus expects to enter in the next six to twelve months, changing it now rather than after rollout. Owner: [[jono-austin|Jona]]. Horizon: year.
- Stay cloud-agnostic rather than AWS-only, because not every market has a full AWS region and single-vendor dependence is a pricing and continuity risk. Owner: [[jono-austin|Jona]]. Horizon: quarter.
- Specify the class of edge computer required at each building to hold the contracted SLA while keeping lower-value model compute off the cloud. Owner: [[jono-austin|Jona]]. Horizon: weeks.
- Build a federation of purpose-specific models that can work together or separately on the same shared infrastructure, on the premise that a model without quality data has no value. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Enter the UK after Singapore, driven by 2030 building-certification regulation, ahead of India despite client pull toward India. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- Push Singapore's Green Mark assurance cadence from every five years to monthly, and position Janus data provenance for Singapore's carbon-credit exchange ambition. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- Hand-pick Persagy domain engineers and hire them directly into Janus as the technology decoupling proceeds, using the Obsidian knowledge base to shorten their ramp-up. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- Turn the internal infrastructure that hosts AI Office products into a revenue-generating service rather than a cost centre. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Convert the China shopping-mall portfolio into a recurring revenue line potentially worth 30 to 40 million dollars a year, starting small and shortening the proof cycle. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.

## Blockers

- Jon Austin cannot finalise his infrastructure next steps and initiative priorities until his backlog of application-architecture questions is answered; he can see the infrastructure layer but not how the application is built, and answers must come through the PJ department, which will escalate to Persagy if needed. No individual owner was named. Blocks [[jono-austin]].
- The Dubai engineering team can no longer use the Chinese AI APIs it previously relied on and has no GitHub-based source-control or release process, which blocks onboarding the incoming developers. Owner: [[jono-austin|Jona]].

## Findings

- **The UK retrofit market is forced by regulation rather than incentive.** From 2030 a building below a B certificate cannot be sold or rented and takes a brown discount, which is far harsher than Singapore's tenfold electricity penalty. Bonaventure used this to steer a client toward the UK instead of India. (Bonaventure Wong)
- **Cross-market backup design has an investor-optics constraint, not only a technical one.** A daisy-chain backup means one market's investors fund resilience for other markets. The Dubai example - a regional outage would have put Janus out of business had that market been live - is why backup cannot be skipped, but the structure has to be reciprocal give-and-take between market entities. (Bonaventure Wong, not certain)
- Keppel Urban Solutions is a five-person team with significant retrofit capital and no intention of building an AI or technology stack, so Janus fits by supplying technical depth that keeps their headcount flat; the relationship behaves like a joint venture without being one, is explicitly non-exclusive, and Janus earns from selling into Keppel Inc across all markets. (Bonaventure Wong)
- The China portfolio opportunity spans about 500 shopping malls with roughly 90,000 to 100,000 streaming data points; the model itself never comes to Janus, and China has recently agreed that data can leave the country subject to approval and sign-off, with Janus aiming to land it in Singapore. (Bonaventure Wong, not certain)
- Persagy has roughly 100 to 200 domain-expert developers in this product area, which is why Janus still asks them to build features today and why they are simultaneously the hiring pool once decoupling completes. (Bonaventure Wong, not certain)
- Current commercial shape for a Keppel building is about $15,000 per month as a cost-recovery fee covering AWS, the team and support through the POC phase, with outcome-based pricing starting roughly six months later once a benchmark is agreed; in Singapore the same core serves multiple clients at that same price, so infrastructure efficiency converts directly into margin. (Bonaventure Wong)
- **The edge server at each building plays two roles.** It keeps collecting data if something goes wrong, and it holds the less important models and calculations locally so AWS cost does not escalate for Janus or the client. (Bonaventure Wong)
- **Jon Austin's position is that multi-market demarcation on AWS is done at account level.** Janus at the top of the organisation, then country, then client - which makes infrastructure spend granularly attributable and implies three cost tiers: shared core, market-specific and client-specific. (Jona, not certain)
- Janus positions its platform as the monitor and independent verifier rather than a replacement for incumbent operators: at the Starhill malls an existing chiller-as-a-service contract stays in place and Janus becomes the eyes and ears of the building, verifying that what is delivered is real and that data provenance holds. The same real-time-auditor posture won Janus the lead role with the China portfolio's new private-equity owners, who demanded double due diligence on incumbent vendors. (Bonaventure Wong)
- **Data sovereignty is the hard architectural constraint.** No personal identifiers, faces or names transit, financial data is the most that moves, no client has yet crossed a border with operating data, and Bonaventure expects markets such as Singapore may eventually tax data leaving. He accepted 70 to 80 percent conformance as good enough rather than demanding 100 percent. (Bonaventure Wong)
- Steve Grey has been appointed Chief Platform Officer and will work closely with Jon Austin on a deliberately split mandate: Jon owns infrastructure - the highway, data packet quality, security and equivalent SLA across markets - while Steve owns the platform and front end, including dashboards generated dynamically, hover-level usage telemetry and views tailored to operator, financial and engineering audiences. Steve spent roughly a decade at Tencent and another at EA, and Bonaventure frames the client dashboard as the trust boundary with the customer. (Bonaventure Wong)
- **The Dubai engineering entity is starting from a clean slate on developer tooling.** The Chinese AI APIs previously used are no longer available, and GitHub was blocked in China so another tool was used, so both an AI API replacement and a GitHub-based source-control and release process are needed before developers join. (not certain)

## Open questions

- Where should the China portfolio's financial data land - directly into the Janus platform or into an intermediate landing zone - and at what latency for each consumer type? (Bonaventure Wong)
- Who pays the edge-to-cloud connectivity fee - the client, the partner, or the operator - and how much data actually has to traverse from edge to AWS? (Bonaventure Wong)
- Should the financial data layer run on separate infrastructure from the building operating layer? (Bonaventure Wong)

## Topics

- infrastructure architecture
- data sovereignty
- persagy decoupling
- edge computing
- aws multi-market
- keppel singapore poc
- clean room governance
- connectivity pricing

## Related

- Project: [[keppel-south-central-poc]] — named as the Singapore lab for testing connection economics and building types
- Project: [[janus-digital-singapore]] — Singapore is the live POC market and the current focus of all infrastructure work
- Project: [[ai-native-infrastructure]] — the AI-native tooling posture Bonaventure described as the differentiator against incumbents
- Project: [[infrastructure-migration]] — subject of the meeting - hardening the current AWS build for multi-market deployment
- Project: [[wanda-project]] — the China portfolio of about 500 malls discussed as the real-time auditor deal with 30-40 million dollar ARR potential
- Project: [[janus-uk-market-entry]] — UK named as the next strategic market after Singapore, driven by 2030 certification penalties
- Vendor: [[keppel]] — Urban Solutions POC client and engineer-certification partner, discussed at length
- Vendor: [[persagy]] — sister company supplying the current stack; subject of the 12-month decoupling and clean-room decisions
- Vendor: [[starhill-global-reit]] — two large malls under YTL Corporation where Janus would monitor an incumbent chiller-as-a-service contract
- Vendor: [[ytl-corporation]] — parent group of the Starhill REIT properties named as POC targets
- Vendor: [[aws]] — current cloud platform and basis of the proposed organisation/country/client account model
- Person: [[steve-grey]] — introduced as Chief Platform Officer who will work closely with Jon Austin on the front-end and dashboard layer
- Person: [[michael-bruck]] — holds the tooling that connects to Janus infrastructure; Jon to review proposals and designs with him
- Person: [[andrew-soane]] — reached out to Jon Austin; introductory call set for Monday
- Person: [[emma-mccall]] — her certification programme knowledge already runs on the Obsidian memory and was cited as proof it works

## Tool mentions

- [[aws]] — the platform's current cloud, reviewed as the base for multi-market rollout, with account-level demarcation and Direct Connect discussed
- [[obsidian]] — the company knowledge memory being used to onboard Jon Austin, already in production for the certification programme
- [[claude]] — the interface layer over the knowledge base, and a data-residency and vendor-risk example because requests round-trip to the US
- [[github]] — to be stood up for the Dubai entity's source-code and release management, having been unusable in China
- [[slack]] — the routing channel to the PJ department and home of a new infrastructure channel that excludes PJ
- [[monday-com]] — meeting output is expected to update project records automatically, which is what makes the team record meetings

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Jona: inferred from context; currently `jon-austin`. Email jona@janusd.com is on no person page; jon-austin is the parser's choice.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01KWX221V31XD9QXA0NGEX83PE).
