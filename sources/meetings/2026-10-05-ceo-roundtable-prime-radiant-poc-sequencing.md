---
type: source
source_type: meeting
title: "CEO Roundtable: Prime Radiant and POC Sequencing"
slug: 2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing
created: 2026-10-05
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-bruck, jon-austin, rosa-wu, euclid-wong, theresa-wong, joyce-woo, ann-greed, emma-mccall, steve-g, andrew-soane, 9-battery-road, jdg-cr01, unidentified-jdg-cr01]
duration_min: 74
fireflies_id: 01M3JRPWG89JDKRHCSQARJHRK9
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-05T09:01:47Z"
parser_version: 5
summary: "The CEO roundtable covered the commercial pipeline, the departure of the marketing lead, and how Prime Radiant should be sequenced against client POC delivery"
topics: [prime-radiant, poc-sequencing, certification-programme, keppel-nda, bim-bottleneck, cmo-departure-and-hiring, uk-pipeline, outcome-based-pricing]
decisions: [prime-radiant-internal-first, poc-delivery-takes-priority-over-prime-radiant-expansion, certification-programme-runs-on-prime-radiant-knowledge-base, prime-radiant-commercialisation-within-twelve-months, endora-development-on-a-side-track]
action_items_count: 6
confidence_overall: medium
original_title: CEO RoundTable
related: [2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline, prime-radiant]
child_meetings: [2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline]
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-jdg-cr01]
merged_speaker_ids: [9 Battery Road]
people_binding_sha: 5e48cdcfafc06fd8
meeting_qa_version: 1
meeting_qa_blocked_on: ambiguous_source
meeting_qa_blocked_count: 1
meeting_qa_status: awaiting-curator
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_score: 0.86
digest_body_sha: e1a1e2da037696c7
---

# CEO Roundtable: Prime Radiant and POC Sequencing

**Date:** 2026-10-05
**Attendees:** [[bonaventure-wong]], [[michael-bruck]], [[jon-austin]], [[rosa-wu]], [[euclid-wong]], [[theresa-wong]], [[joyce-woo]], [[ann-greed]], [[emma-mccall]], [[steve-g]], [[andrew-soane]], [[9-battery-road]], [[jdg-cr01]], Unidentified speaker (unconfirmed: Jdg Cr01 Dxb Office)
**Duration:** 74 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M3JRPWG89JDKRHCSQARJHRK9)

---

## Summary

The CEO roundtable covered the commercial pipeline, the departure of the marketing lead, and how Prime Radiant should be sequenced against client POC delivery. On pipeline: a follow-up email went to Jordan after a good OUE meeting with Michael Riadi helping drive one property; a CTO at a three-billion-pound UK build-to-rent fund rejected the pitch on budget grounds and then reversed when the outcome-based model was explained, offering to introduce Janus to his operations team and vouch for them; PAG has not responded, and Keppel is at NDA stage with a legal session on 8 October to define the boundary between Keppel's knowledge and Janus's Prime Radiant IP. On people: the CMO has left, the cost of recruiter fee plus salary against weak output was called out, HR must take on more up-front role briefing, the Singapore hires were judged much stronger than the previous round, and Naz joins Michael's team later this month on Jon Austin's referral. The core decisions were that Prime Radiant stays internal-only for now, that POC delivery for Singapore then the UK outranks Prime Radiant expansion and the Endora build, and that the engineer certification programme will ship on a Prime Radiant knowledge base so the client POC doubles as Prime Radiant validation and keeps the spend defensible at budget and board level. Michael's immediate track is getting Prime Radiant live in the cloud, migrating users off local notebooks and onboarding people such as Ann Greed, with a design-spec session with Jon this week. Unresolved: how the roadmap sequences the existing MEOS and certification POCs against an agentic interface and a customer front end, who owns the whole product platform, how much of the wiki structure clients should see, and how much unbudgeted resource Prime Radiant will pull away from client delivery. BIM remains the named bottleneck, since ingesting a single blueprint currently takes several people a couple of months.

## Decisions

- [[prime-radiant-internal-first]] — Prime Radiant stays internal-only for now
- [[poc-delivery-takes-priority-over-prime-radiant-expansion]] — Singapore then UK POC delivery is the top priority
- [[certification-programme-runs-on-prime-radiant-knowledge-base]] — Certification programme ships on a Prime Radiant knowledge base
- [[prime-radiant-commercialisation-within-twelve-months]] — Prime Radiant must commercialise within 12 months
- [[endora-development-on-a-side-track]] — Endora development stays on a side track

## Action items

- [ ] @michael-bruck Run Prime Radiant design-spec review session with Jon Austin (due: 2026-10-09; owner confidence: medium)
  - Why: The Prime Radiant design spec is still preliminary. Michael wants CTO input before the new engineer joins so cloud build work does not start against an unreviewed design.
  - Definition of done: Session held with Jon Austin and his input folded into an updated Prime Radiant design spec.
  - Depends / related: Depends on Jon Austin's availability and the existing preliminary design spec and UI sketches. Related to the Prime Radiant cloud deployment.
  - Owner reasoning: First-person commitment from the Dubai room voice that the CEO addresses as Michael throughout the call. The room account is shared, so the binding rests on contextual naming rather than a clean speaker label.
  - Parent task hint: Prime Radiant
  - Related existing tasks: Prime Radiant
  - Dedupe search terms: prime radiant, design spec, jon austin, ui sketch
  - Evidence: jdg-cr01 DXB Office: So I'll set up some time with you this week if that's all right.
- [ ] @michael-bruck Deploy Prime Radiant to the cloud and migrate users off local notebooks (owner confidence: medium)
  - Why: The current notebook-based Prime Radiant goes offline when a laptop is closed, which blocks internal dogfooding and prevents onboarding new users.
  - Definition of done: Prime Radiant runs as a hosted cloud service and internal users have been migrated off the local notebook setup.
  - Depends / related: Depends on Jehad Altoutou, Naz joining later this month, and cloud hosting setup. Parent effort is Prime Radiant.
  - Owner reasoning: Michael states the plan in the first person and names the team doing it, himself plus Jehad and Naz. Attribution rests on the Dubai room voice being addressed as Michael throughout.
  - Parent task hint: Prime Radiant
  - Related existing tasks: Prime Radiant
  - Dedupe search terms: prime radiant, cloud deployment, notebook migration, hosted
  - Evidence: jdg-cr01 DXB Office: But the first step is get it live up on the cloud, you know, so that's.
- [ ] @michael-bruck Onboard Ann Greed onto Prime Radiant after the cloud release (owner confidence: medium)
  - Why: A user with no prior exposure is needed to test the Prime Radiant new-user experience before anything is shown to clients.
  - Definition of done: Ann Greed is active on the cloud version of Prime Radiant and her onboarding friction is captured.
  - Depends / related: Blocked until the Prime Radiant cloud deployment is live. Sub-item of the Prime Radiant internal rollout.
  - Owner reasoning: Part of Michael's own stated internal rollout plan. He names the leadership team as the first test users and Ann as someone not yet onboarded.
  - Parent task hint: Prime Radiant cloud deployment
  - Related existing tasks: Prime Radiant
  - Dedupe search terms: prime radiant, onboarding, ann greed, new user experience
  - Evidence: jdg-cr01 DXB Office: also onboard some people that, like Ann, who are not on it yet.
- [ ] @bonaventure-wong Choose a new product name for the MEOS platform (due: 2026-10-09; owner confidence: medium)
  - Why: The platform is currently named after the Keppel deployment, which does not work as the same platform is rolled out to other clients.
  - Definition of done: New platform name chosen and communicated to the leadership team, replacing the interim Janus Digital Platform label.
  - Depends / related: Related to the Janus Digital rebrand. Complicated by the current absence of a CMO.
  - Owner reasoning: First-person commitment from the Singapore room voice that the transcript identifies as Bonaventure. The room account is shared, so the binding rests on context.
  - Related existing tasks: Janus Digital rebrand
  - Dedupe search terms: platform naming, meos, janus digital platform, rebrand
  - Evidence: 9 Battery Road - 8C: So I will do the axing. Give me this week. I'll have some inspiration.
- [ ] @michael-bruck Investigate blueprint-ingestion tooling to support the BIM team (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Ingesting one blueprint currently takes several people a couple of months. The CEO named BIM as the biggest bottleneck and a cost issue as the rollout scales to hundreds of buildings.
  - Definition of done: A reported conclusion on whether suitable blueprint-ingestion tools exist, or evidence-backed confirmation that the in-house AI script is the right build.
  - Depends / related: Depends on the BIM team's current workflow and the existing AI ingestion script. Parent effort is BIM productisation.
  - Owner reasoning: Direct delegation by name from the CEO voice, and the Dubai room voice answers in the first person: 'I'll do some more investigation'.
  - Parent task hint: BIM productisation
  - Related existing tasks: BIM modelling automation, BIM productisation
  - Dedupe search terms: blueprint ingestion, bim automation, tooling research, steve g
  - Evidence: 9 Battery Road - 8C: Michael, it's important that you do support Steven and find these tools, what he's doing
- [ ] @rosa-wu Share IoT sensor data-flow infrastructure for the Singapore POCs (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The Singapore POCs are being run remotely where possible, so the team needs a shared view of the IoT sensor data flow before deploying people on site.
  - Definition of done: IoT sensor data-flow and infrastructure picture shared with the POC delivery team.
  - Depends / related: Related to the Singapore POC programme and the MCP built for natural-language access to the platform manuals.
  - Owner reasoning: Direct delegation naming Rosa, who has her own speaker label on the call. The outcome is framed as an opportunity rather than a firm instruction, so confidence is medium.
  - Parent task hint: Singapore POC programme
  - Related existing tasks: Singapore POC programme
  - Dedupe search terms: iot sensors, data flow, singapore poc, infrastructure
  - Evidence: 9 Battery Road - 8C: And Rosa, I think the opportunity is going to share what that infrastructure looks like from the data flow

## 🎯 This week

- @legal team Hold the legal session on 8 October with Keppel to settle the NDA and define what knowledge belongs to Keppel and what belongs to Janus. (raised by @bonaventure-wong)
- @certification team Continue building the certification programme on a Prime Radiant knowledge base this week while Emma McCall is away. (raised by @michael-bruck)
- @bonaventure-wong Hold a conversation in the next couple of days about who manages development.
- @team Arrange for Endora's senior team to come to Dubai and meet Michael to scope what the joint engagement looks like. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Turn Janus's building knowledge into a tradable asset class carrying a measurable premium, using private equity as the validation channel because finding premiums is what PE buyers do. (owner: @bonaventure-wong; horizon: year)
- Land four to five POCs in Singapore and the same again in the UK, against a Singapore break-even of ten buildings. (owner: @bonaventure-wong; horizon: quarter)
- Scale BIM production from one building per POC to hundreds or thousands cost-effectively, repositioning BIM as the project-management conduit for upgrades, inspections, approvals and vendor sign-off across a building's life. (horizon: quarter)
- Sequence the platform from the existing MEOS and certification POC interfaces, through an agentic interface where the UI matters less, to a customer front end and then Prime Radiant as a knowledge agent. (owner: @michael-bruck; horizon: quarter)
- Build a decision-outcome feedback loop into Prime Radiant so the system learns which recommendations succeeded, earns autonomy on low-stakes decisions and keeps human approval for high-stakes ones. (owner: @michael-bruck)
- Use the Endora partnership to open the Singapore and wider Asian market, including Thailand and Taiwan, through their fund's LPs, in exchange for Janus supporting their AI strategy. (owner: @bonaventure-wong; horizon: year)

## Findings

- A CTO at a three-billion-pound UK build-to-rent fund rejected the pitch on budget grounds, then reversed entirely once the outcome-based model was explained, offering to put Janus directly in front of his operations team and vouch for them. (stated by @bonaventure-wong)
- The failed senior marketing hire cost a recruitment-company fee plus salary and produced weak output, which the CEO attributed to missing role briefs at the start rather than to the individual alone. (stated by @bonaventure-wong)
- The UK pipeline is moving materially faster than Singapore, even though the delivery sequence puts Singapore first. (stated by @bonaventure-wong; confidence: medium)
- Singapore break-even is ten buildings. (stated by @bonaventure-wong; confidence: medium)
- Certification and BIM are the two biggest bottlenecks in the business because both scale by adding headcount. (stated by @bonaventure-wong)
- Ingesting a single building blueprint currently takes several people a couple of months, and Michael is building an AI script to do it on the fly rather than buying a tool. (stated by @michael-bruck)
- Prime Radiant attaches a confidence rating to each piece of data, and structural changes are classed as high-stakes and routed to a human curator for approval, with the LLM organising content according to the goal it is given. (stated by @michael-bruck)
- Janus does not own a model; under a bring-your-own-key arrangement it would effectively be reselling Anthropic, ChatGPT or Gemini, which raises a differentiation problem. (stated by @bonaventure-wong; confidence: medium)
- Rosa's team has built an MCP so users can query the platform manuals in natural language instead of searching the content, but there is no interface design for it yet. (stated by @rosa-wu; confidence: medium)
- An external contact, Calvin, has a fully developed model-orchestration and control layer for banking cores that he is willing to white-label, aimed at controlling which LLM each agent uses rather than at context. (confidence: medium)

## Open questions

- If clients mandate their own LLM provider and bring their own API keys, what makes Janus the vendor of choice rather than a reseller of Anthropic, ChatGPT or Gemini? (raised by @bonaventure-wong)
- How should the roadmap sequence the existing MEOS and certification POCs, the agentic interface, the customer-facing front end, and Prime Radiant as a knowledge agent? (raised by @michael-bruck)
- Who owns the Janus product platform end to end? (raised by @bonaventure-wong)
- How much of Prime Radiant's internal structure should clients see: an open wiki they can inspect, or a black box? (raised by @michael-bruck)
- Where is the boundary between Keppel's knowledge and Janus's Prime Radiant IP in the Keppel NDA? (raised by @bonaventure-wong)
- How much engineering resource and cost will Prime Radiant pull away from client POC delivery, given it was not in the budget? (raised by @bonaventure-wong)
- Which individuals sit behind the shared Fireflies room-account speaker labels for the Dubai and Singapore offices?

## Blockers

- The Keppel engagement cannot move from NDA to contract until legal settles the terms and the boundary between Keppel's knowledge and Janus's Prime Radiant IP is defined. (blocks: [[keppel-poc]])
- BIM blueprint production is the biggest bottleneck for the rollout and is a cost problem, since a single blueprint currently takes several people a couple of months. (blocks: [[bim-productisation]]; owner: @michael-bruck)
- Cash-flow-constrained bandwidth limits how fast Janus can add headcount while the Singapore and UK POCs scale. (owner: @bonaventure-wong)

## Tool mentions

- [[claude]] — used to produce the rough Prime Radiant UI sketches, and praised for generating 3D environments
- [[chatgpt]] — Codex and ChatGPT cited as the interchangeable LLM behind one team member's Prime Radiant usage
- [[gemini]] — named as a provider a client might mandate under a bring-your-own-key arrangement
- [[monday-com]] — Prime Radiant already works with it; integration with other systems is the step after cloud
- [[linear]] — named alongside Monday as a system Prime Radiant already works with
- [[airwallex]] — target for a future Prime Radiant integration after the cloud release
- [[fireflies]] — questioned as to whether it is the right long-term tool or whether Janus should build its own
- [[slack]] — raised as the messaging surface where the separate departmental brains would interact, with possible consolidation into one

## Topics

- prime-radiant
- poc-sequencing
- certification-programme
- keppel-nda
- bim-bottleneck
- cmo-departure-and-hiring
- uk-pipeline
- outcome-based-pricing

## Related

- Project: [[prime-radiant]] — primary subject: internal-first scope, cloud deployment, 12-month commercialisation commitment
- Project: [[certification-programme]] — decided to ship on a Prime Radiant knowledge base so the POC doubles as validation
- Project: [[keppel-poc]] — at NDA stage with a legal session on 8 October to define the IP boundary
- Project: [[singapore-poc-programme]] — named top priority, target of four to five POCs, break-even at ten buildings
- Project: [[uk-market-entry]] — UK pipeline described as moving faster than Singapore; build-to-rent fund introduction secured
- Project: [[bim-productisation]] — named as the biggest bottleneck and a cost issue for rollout at scale
- Project: [[head-of-marketing-hire]] — CMO vacancy stated outright following the marketing lead's departure
- Vendor: [[keppel]] — at NDA stage; the current platform is effectively the Keppel platform
- Vendor: [[oue]] — good meeting reported, follow-up email sent, one property being driven forward
- Vendor: [[pag]] — approached on the Singapore POCs with no response yet
- Vendor: [[endora]] — partner startup willing to fund NRE and to open the Singapore and Asian market
- Person: [[michael-riadi]] — helping drive the OUE property engagement forward
- Person: [[andrew-soane]] — departed marketing lead whose exit drove the hiring and HR discussion
- Person: [[jehad-altoutou]] — named as one of the three resources on the Prime Radiant build

## Related meetings

- follow-up: [[2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline]] — the roundtable series is explicitly discussed as continuing: 'I think this, what you call it, Roundtable, we need to think about that. We are continuing that.'

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- Emma McCall: inferred from context; currently `emma-mccall`. Email emmam@janusd.com is on no person page; emma-mccall is the parser's choice.
- steveg: inferred from context; currently `steve-g`. Email steveg@janusd.com is on no person page; steve-g is the parser's choice.
- Jdg Cr01 Dxb Office: could be more than one person; candidates: `jdg-cr01`, `jdg-cr02`, `jdg-cr03-dxb-office`. 'jdg cr01 dxb office' is close to 3 people: jdg-cr01, jdg-cr02, jdg-cr03-dxb-office.
- 9 Battery Road: Fireflies gives this name to more than one voice; currently `9-battery-road`. New person, inferred full name verified in transcript; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M3JRPWG89JDKRHCSQARJHRK9)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.86
- Rationale: Read the full 74-minute raw transcript against the digest and the note. Extraction is faithful and well-calibrated: all five decisions are durable (none are disguised scheduling/action items), all seven open questions pass the durable-unknown bar except one, and every evidence quote checked verifies as a transcript substring. The parser handled the flagged garbles correctly - POC/PLC, Prime Radiant/Prime Reagan/Prime Radio, Endora/Andorra/Enduro and Airwallex/Airwallocks all resolve to the single correct existing vendor/project slugs (endora, airwallex, prime-radiant) with no stub minted under a garbled spelling. The two-Andrew trap (CMO Andrew Soane who departed vs. Endora founder Andrew, addressed only as 'Andrew' at [43:08]) was correctly avoided - the digest never binds the Endora-track 'Andrew' line to andrew-soane. Three things need fixing: (1) the audience label is too restrictive given precedent and content (see frontmatter_updates); (2) two existing pages should be enriched rather than left to drift - vendors/meos.md carries a platform-renaming blocker still owned by the now-departed andrew-soane, and this meeting both explains why that stalled and has the CEO self-assigning a replacement commitment; projects/head-of-marketing-hire.md should pick up the explicit departure confirmation and hiring-process lesson; (3) one supporting finding was left uncaptured - the CEO's own Accessify cautionary precedent for the platform-ownership question. None of these rise to reject-level; the digest and note are usable as published.
- Transcript coverage: full
- Applied:
  - linked projects/head-of-marketing-hire.md to sources/meetings/2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing.md
- Recommended knowledge updates:
  - enrich_existing: vendors/meos (0.75)
  - enrich_existing: projects/head-of-marketing-hire (0.8)
  - link_only: projects/ai-native-saas-product (0.6)
- Rejected noise:
  - question: This is a meeting-capture tooling problem, not a durable business/strategy/architecture unknown, so it should not become a standalone questions/ page. It is already surfaced where it belongs: the meeting note's own People review section, and as the identical ambiguous_source concern raised in the 2026-09-28 QA pass. Promoting it to a questions/ page would misclassify an infrastructure fix as company knowledge.
- Review required:
  - ambiguous_source: sources/meetings/2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing.md (speaker labels 'jdg-cr01 DXB Office' and '9 Battery Road - 8C') - Third consecutive CEO roundtable (2026-09-14, 2026-09-28, 2026-10-05) captured through shared conference-room Fireflies accounts each carrying multiple unlabelled voices, capping every decision/action/finding attribution in this meeting at medium confidence. Internal consistency checks hold up (e.g. the Dubai-room voice is confirmed as Michael Bruck by two direct 'Michael' address-and-response pairs at [66:12-66:21] and by first-person ownership of the Prime Radiant AI ingestion script), so no specific attribution in this digest needs to be withdrawn. Repeating this exact flag for a third time; recommend a Fireflies configuration fix (individual speaker identification in room-based meetings) rather than continuing to patch it per meeting.
