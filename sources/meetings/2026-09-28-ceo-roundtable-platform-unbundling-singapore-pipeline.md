---
type: source
source_type: meeting
title: "CEO Roundtable: Platform Unbundling and Singapore Pipeline"
slug: 2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline
created: 2026-09-28
captured_by: bonaventure-wong
attendees: [bonaventure-wong, joyce-woo, emma-mccall, michael-bruck, euclid-wong, theresa-wong, rosa-wu, andrew-soane, steve-g, jono]
duration_min: 110
fireflies_id: 01M30MKGWDRCD0SD7XAK164KG3
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-28T08:19:33Z"
parser_version: 5
summary: "Weekly CEO roundtable spanning product architecture, the Singapore pipeline, the certification programme and a new capital-markets partnership"
topics: [platform unbundling, prime radiant commercialisation, keppel poc, certification programme, endora partnership, bim automation, family office go-to-market, model agnosticism]
decisions: [unbundle-janus-digital-into-three-priced-layers, bim-as-standalone-exportable-offering, prime-radiant-always-on-cloud-agent, endora-partnership-fees-not-gp-carry, certification-pilot-gated-on-october-platform-release, keppel-poc-delivered-by-janus-team-not-client-trainers, defer-tokenisation-of-retrofit-financing]
action_items_count: 7
confidence_overall: medium
original_title: CEO RoundTable
meeting_qa_status: awaiting-curator
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_blocked_count: 3
meeting_qa_score: 0.92
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, person_merge"
people_review: pending
related: [certification-programme]
---

# CEO Roundtable: Platform Unbundling and Singapore Pipeline

**Date:** 2026-09-28
**Attendees:** [[bonaventure-wong]], [[joyce-woo]], [[emma-mccall]], [[michael-bruck]], [[euclid-wong]], [[theresa-wong]], [[rosa-wu]], [[andrew-soane]], [[steve-g]], [[jono]]
**Duration:** 110 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M30MKGWDRCD0SD7XAK164KG3)

---

## Summary

Weekly CEO roundtable spanning product architecture, the Singapore pipeline, the certification programme and a new capital-markets partnership. The largest thread was a decision to stop selling Janus Digital as one bundled service and instead split it into three independently priced, independently valuable layers: a client knowledge/IP custody layer (data sovereignty, per-agent permissions, full in/out audit logging, described as an asset class 'like money in the bank'), a platform layer carrying physics models plus a mixed multi-provider LLM token pool, and an applications layer (BIM/digital twin, building manager, certification) — with BIM deliberately carved out as a standalone, exportable offering rather than an integrated module. Bonaventure Wong also set the direction to move Prime Radiant from a prompt-driven agent to an always-on cloud agent with a persona-scoped UI combining chat, dashboards, settings and widgets, and asked Michael Bruck to design the knowledge layer as an independent product 'outside of Janus' with Jono owning bank-grade security and audit logging. On Singapore, the Keppel NDA is still open — Brian returned Keppel legal's comments the same day and the call was to put both legal teams on one call rather than trade redlines, which otherwise costs two weeks; Keppel South is treated as the lab, Keppel holds roughly 30 Singapore buildings, and Mapletree and CapitaLand are the next targets. The certification trial for the Digital Engineer path is running on the current platform with practice scenarios complete, but the wider pilot must wait for the October platform release that carries English capability, and POC pricing for standing up the three client-side roles has explicitly not been discussed yet. A partnership with Andrew Hockyard's Endora was framed as market access into Asian family offices and PE portfolio companies in exchange for Janus writing the AI strategy into their mandate — structured as cash fees plus deal-by-deal upside rather than GP carry, with Endora asked to fund one or two engineers because Prime Radiant commercialisation has no budget. Tokenisation of retrofit financing was set aside as premature. Nearly the entire transcript is attributed to the 'jdg-cr03 DXB Office' room account, so speaker attribution throughout is inferred from context rather than from Fireflies labels.

## Decisions

- [[unbundle-janus-digital-into-three-priced-layers]] — Unbundle Janus Digital into three independently priced service layers
- [[bim-as-standalone-exportable-offering]] — Deliver BIM as a standalone, exportable offering rather than an integrated module
- [[prime-radiant-always-on-cloud-agent]] — Move Prime Radiant to an always-on cloud agent with a persona-scoped UI
- [[endora-partnership-fees-not-gp-carry]] — Structure the Endora partnership as cash fees plus deal-by-deal upside, not GP carry
- [[certification-pilot-gated-on-october-platform-release]] — Run the certification pilot only on the October platform release
- [[keppel-poc-delivered-by-janus-team-not-client-trainers]] — Janus delivery team sets up the Keppel POC; client trainer enablement deferred
- [[defer-tokenisation-of-retrofit-financing]] — Defer tokenisation of retrofit financing and pursue fixed-income partners instead

## Action items

- [ ] @joyce-woo Convene joint Janus-Keppel legal call to close the NDA (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Keppel legal returned comments on the NDA on 28 September. The commercial agreement and the contract are both gated behind NDA signature, and exchanging redlines was estimated to cost two weeks. Bonaventure travels to Singapore on 29 September, so the window to close this face to face is immediate.
  - Definition of done: Both legal teams have met on a single call and the NDA is signed, or reduced to a named final redline with an agreed signature date.
  - Depends / related: Brian at Keppel; Keppel legal; Janus legal; Bonaventure Wong's Singapore trip; downstream Keppel commercial agreement and contract.
  - Owner reasoning: Joyce is the person holding the Keppel relationship thread in this meeting — she WhatsApped Brian for the update, read his reply aloud, and the CEO thanked her by name immediately after. The instruction to put both legal teams on one call was given in direct response to her update, so it lands with her.
  - Parent task hint: Keppel POC / commercial agreement
  - Related existing tasks: Keppel NDA, Keppel POC
  - Dedupe search terms: Keppel, NDA, legal, Brian, Singapore
  - Evidence: Yeah, yeah, let's suggest just get the two legal together on the call and then get this done with.
- [ ] @michael-bruck Design the client knowledge and IP custody layer as a standalone product (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The knowledge layer is the foundational layer of the new unbundled architecture and the intended source of defensibility. Client IP will be queried by very large numbers of agents, so permissioning and full audit of every read is the product itself. The CEO asked Michael specifically to design it as if it were not a Janus internal feature.
  - Definition of done: A written product definition exists covering buyer, standalone value proposition, permission and audit model, and explicit scope exclusions, reviewed by Bonaventure Wong.
  - Depends / related: Bonaventure Wong for architecture direction; Jono for cyber-security and logging requirements; the three-layer platform architecture diagram promised in this meeting.
  - Owner reasoning: Direct delegation reported in the meeting by the CEO naming Michael. Michael Bruck is the AI Office curator and the roster owner for agent architecture, so this is consistent with his remit. Confidence is medium only because the room account absorbed the speech and Michael's own voice is not separately labelled.
  - Parent task hint: Prime Radiant commercialisation / three-layer platform architecture
  - Related existing tasks: Prime Radiant commercialisation, Janus platform architecture
  - Dedupe search terms: knowledge layer, IP custody, data sovereignty, audit log, Prime Radiant
  - Evidence: So I was talking to Michael and saying that it's important that he thinks outside of Janice.
- [ ] @Jono Define bank-grade security and audit-logging requirements for the knowledge layer (raised by @bonaventure-wong; owner confidence: low)
  - Why: Data sovereignty and provable custody are the commercial argument for the knowledge layer; the CEO compared it to holding cash in a bank. Enterprises and family offices will not hand over IP without an authorisation and audit model.
  - Definition of done: A written requirements note covering agent authorisation, in/out logging, retention and audit reporting, accepted by Michael Bruck and Bonaventure Wong.
  - Depends / related: Jono joins 1 October and is not yet on the Janus roster, so this cannot be assigned in Monday until his account exists. Depends on Michael Bruck's knowledge-layer product definition.
  - Owner reasoning: The CEO named Jono in the same sentence and then addressed 'your side on the cyber security and the logs'. Jono corresponds to jona@janusd.com, who is joining on 1 October and is not yet on the departments.yaml roster, so there is no Monday-assignable slug. Confidence is low because the room account obscures whether Jono was actually being addressed at that moment.
  - Parent task hint: Knowledge and IP custody layer product definition
  - Related existing tasks: Prime Radiant commercialisation
  - Dedupe search terms: cyber security, audit log, knowledge layer, data sovereignty, Jono
  - Evidence: it's going to come back from you know, your side on the cyber security and the logs like a bank.
- [ ] @emma-mccall Complete the Digital Engineer certification trial on the current platform (raised by @bonaventure-wong; owner confidence: medium)
  - Why: First real test of Prime Radiant's learning-delivery capability. The trial result determines the scope of the October pilot and feeds the certification story the CEO wants to bring to Keppel.
  - Definition of done: Interactive learning modules for the chosen DE test built and run end to end on the current platform, plus a written capability-gap note for the October pilot.
  - Depends / related: Practice scenarios completed by Spike; current Prime Radiant platform; October platform release gates the follow-on pilot.
  - Owner reasoning: The CEO asked 'Emma, where are we with regards to the certification' and this answer followed immediately; the content is Training-domain (DE test paths, learning modules, practice scenarios) and Emma McCall is Head of Training and Certifications. Fireflies attributes the reply to the Joyce Woo label, which appears to be a label conflation — see the speaker-attribution blocker.
  - Parent task hint: Certification programme — Digital Engineer path
  - Related existing tasks: Certification programme, DE certification path
  - Dedupe search terms: certification, digital engineer, learning modules, practice scenarios, Spike
  - Evidence: So we're working on a trial at the moment of one of the tasks for the DE in all of these learning modules
- [ ] @emma-mccall Write job descriptions for the three client-side certification personas (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Clients keep presenting the wrong counterpart and recruiting the right persona takes time. A defined profile per role turns persona selection into an early engagement step and reveals whether the client can staff the programme at all.
  - Definition of done: A client-shareable document defining all three certification personas with responsibilities and prerequisite skills, approved for external use.
  - Depends / related: Bonaventure Wong for client-facing approval; certification programme role model; Keppel POC is the first intended use case.
  - Owner reasoning: Raised by the Training voice in the meeting and endorsed by the CEO as a good way to engage clients. Attributed to Emma McCall as Head of Training and Certifications; the Fireflies label shows Joyce Woo, which appears to be a room-account conflation rather than genuine ownership.
  - Parent task hint: Certification programme — client persona definition
  - Related existing tasks: Certification programme, Keppel POC
  - Dedupe search terms: job description, persona, certification roles, project manager, digital engineer
  - Evidence: And when the time comes for that we have those job descriptions or roles and responsibilities, you know that we defined
- [ ] @bonaventure-wong Share the revised storytelling strategy with Andrew Soane
  - Why: The CEO wants a strategy-level change to the Janus story. Andrew has roughly 30 percent of his time allocated to building on Prime Radiant, and existing clients will be transitioned onto the commercialised offering, so the narrative must be settled before that transition begins.
  - Definition of done: Andrew Soane has received the revised storytelling strategy and confirmed the narrative direction with Bonaventure Wong.
  - Depends / related: Andrew Soane; Prime Radiant commercialisation roadmap; certification positioning.
  - Owner reasoning: First-person commitment by the CEO in the meeting: he states he wants to change the whole storytelling strategy and that he will share it with Andrew.
  - Parent task hint: Prime Radiant commercialisation — marketing workstream
  - Related existing tasks: Marketing narrative refresh, Prime Radiant commercialisation
  - Dedupe search terms: storytelling, Andrew Soane, marketing strategy, Prime Radiant, narrative
  - Evidence: So I'm going to share that with Andrew.
- [ ] @bonaventure-wong Circulate the three-layer platform architecture diagram (due: 2026-09-28)
  - Why: The unbundling decision, the BIM carve-out and the knowledge-layer product definition all depend on a shared picture of which layer owns what. The architecture was only explained verbally on a call with a poor connection.
  - Definition of done: Architecture diagram shared with roundtable attendees and stored in the vault or a shared channel.
  - Depends / related: Depends on the three-layer unbundling decision taken in this meeting; feeds Michael Bruck's knowledge-layer product definition.
  - Owner reasoning: First-person commitment by the CEO immediately after sketching the layered architecture verbally for the group.
  - Parent task hint: Three-layer platform architecture
  - Related existing tasks: Janus platform architecture, Prime Radiant commercialisation
  - Dedupe search terms: architecture diagram, three layers, knowledge layer, platform, BIM
  - Evidence: I'll give you a diagram afterwards.

## 🎯 This week

- @bonaventure-wong Travel to Singapore from 29 September to push the Keppel NDA over the line and meet Michael Yadi, chairman of the OUE family group.
- @bonaventure-wong Meet Andrew Hockyard on Wednesday to progress the Endora partnership and the AI strategy section of their mandate.
- @engineer automating DWG-to-Revit conversion (speaker not separately labelled; most likely Michael Bruck) Sync with Rosa Wu this week on the DWG-to-Revit conversion automation to confirm the output is on track against the modelling work. (raised by @bonaventure-wong)
- @bonaventure-wong Chase Starhead, who has not come back, while in Singapore.
- @rosa-wu Continue the outcome-based value model, separating outcomes that are directly measured from those that require an AI model to derive, so the AI-attributable value can be priced. (raised by @bonaventure-wong)
- @team Onboard the company's first fully remote hire, Jono, starting 1 October from Australia. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Commercialise Prime Radiant as a standalone product over a six to twelve month roadmap, starting from re-engineering the model itself and then transitioning existing clients, who already have it, onto the commercial offering. (owner: @bonaventure-wong; horizon: year)
- Reposition Janus Digital as a data company rather than a property-technology company, on the argument that everything it does reduces to data, capital and time. (owner: @bonaventure-wong)
- Build the client knowledge and IP layer into a custody business treated as an asset class, with data sovereignty, per-agent authorisation and complete audit of everything entering and leaving. (owner: @michael-bruck; horizon: quarter)
- Operate the model layer like a cloud service provider, offering enterprises a mixed pool of tokens across Anthropic, ChatGPT and others with Janus orchestrating model selection and token economics on their behalf. (owner: @bonaventure-wong; horizon: quarter)
- Use the Endora partnership as a market-access channel into Asian family offices and private-equity portfolio companies, with Janus as the chosen technology partner on their acquisitions in exchange for writing the AI strategy into their mandate. (owner: @bonaventure-wong; horizon: year)
- Diversify the target asset mix beyond commercial buildings into malls and hotels, working Crowne Plaza Shanghai Airport, the Mandarin on Orchard Road, the Fu family's Marriott and the OUE group. (owner: @joyce-woo; horizon: quarter)
- Extend certification into client organisations from the beginning of the second quarter next year, selecting and training client-side trainers from Keppel's own workforce. (owner: @emma-mccall; horizon: quarter)
- Build mobile applications so on-site engineers can point a phone at equipment, identify it, reach the knowledge base and complete work faster, feeding the certification loop.
- Target Mapletree and CapitaLand as the next two large Singapore asset owners after Keppel, on the basis that Keppel gives the foundational reference conversation. (owner: @joyce-woo; horizon: quarter)

## Findings

- The first phase of a retrofit engagement — discovery, finding where the energy leaks are, and presenting the owner a retrofit with a clear ROI — requires no AI at all; it is data analysis. Janus's AI does not begin until after that. (stated by @bonaventure-wong)
- Multi-generation family offices that own assets outright, with no bank debt and tenant-paid electricity, are not moved by the return arguments that work on LP/GP funds, because they have no LPs to satisfy and money is not the only driver. (stated by @bonaventure-wong)
- In client-facing material, evidence and assumptions must be presented in clearly separated layers — evidence at the top, assumptions underneath — because when they are combined the assumptions become embedded as fact and are never cleared up. (stated by @bonaventure-wong)
- Any third-party system Janus buys or builds on must be accessible to AI agents and must not lock Janus into one vendor's ecosystem; a system with no agentic upgrade path is a serious problem. (stated by @bonaventure-wong)
- Chat alone is not an acceptable interface for enterprise users: they need a dashboard, settings and widgets alongside the conversation, because if they ask an agent to change a setting and cannot then see that setting themselves, they feel unsafe.
- Manual DWG-to-Revit conversion by freelance modellers in China currently takes many weeks per building; an in-house framework in which the AI writes the conversion code has now successfully ingested Autodesk data and targets hours instead of weeks. (confidence: medium)
- Clients routinely put the wrong counterpart in front of Janus — typically a CTO or a head of AI strategy who is a decision maker but does not do the work — and when the wrong person is assigned and the engagement goes badly, Janus carries the blame rather than the client. (stated by @bonaventure-wong)
- Keppel is behaving as a highly receptive client — described as a sponge wanting more and more — which was flagged as needing active scope management. Keppel has around thirty buildings in Singapore and Keppel South is being used as the lab. (stated by @bonaventure-wong; confidence: medium)
- The commercial anchor discussed for the certification and building offering is roughly ten buildings paying twelve to fifteen thousand, on the basis that the certification engine does the heavy lifting. (stated by @bonaventure-wong; confidence: medium)
- Enterprises pin legacy LLM versions because upgrading a model changes the output of an existing workflow given the same prompt; providers keep deprecated models available to give customers migration time and reprice the older models downward when a premium model launches. (confidence: medium)
- The MEOS HR system has no API or MCP server, so Janus drives it through browser automation; a future MEOS release is expected to move to MCP with a chatbot interface, but it would be a separate product from the current one. (confidence: low)
- A UK counterparty proposing to resell Janus-backed retrofit technology asked for seventy percent of Janus's value-add, which was judged impossible to justify given that the arrangement already delivers them the contract. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- What commercial angle actually persuades a multi-generation family office that owns its assets outright, given that return-premium arguments do not apply to them? (raised by @bonaventure-wong)
- What should the user interface for an always-on, persona-scoped Prime Radiant agent actually look like, across chat, dashboard, settings and widgets? (raised by @bonaventure-wong)
- How can Janus verify that LLM providers are not training on client knowledge, beyond relying on their contractual commitment not to?
- Should Janus run its own open-weight models on its own infrastructure, or rely on federated third-party and purpose-built models?
- What should Janus charge a client for standing up and staffing the three certification personas as part of a POC? (raised by @emma-mccall)

## Blockers

- The Keppel NDA is unsigned; Keppel legal returned comments on 28 September and both the commercial agreement and the contract are gated behind it. (blocks: [[keppel-poc]]; owner: @joyce-woo)
- Prime Radiant commercialisation has no budget allocated, which is why the plan is to have Endora fund one or two engineers to start the work. (blocks: [[prime-radiant]]; owner: @bonaventure-wong)
- Almost the entire 110-minute transcript is attributed to the conference-room account 'jdg-cr03 DXB Office', which absorbed every in-room speaker, so decisions and commitments cannot be reliably attributed from Fireflies labels alone. The 'Joyce Woo' label also appears to have absorbed at least one other remote speaker, since a question the CEO addressed to Emma was answered under Joyce's label.

## Tool mentions

- [[model-context-protocol]] — discussed as the alternative to browser automation for reaching platform functions
- [[meos]] — HR system with no API or MCP server, currently driven by browser automation
- [[autodesk]] — source of the DWG files being converted to Revit for BIM models
- [[aws]] — current hosting for the BIM conversion engine
- [[anthropic-claude]] — named as one of the model providers in the planned mixed token pool
- [[openai-chatgpt]] — cited both as a model provider in the token pool and as the shallow answer clients give when asked for an AI strategy
- [[xero]] — used as the benchmark for what clients mistakenly call AI - a normal accounting dashboard

## Topics

- platform unbundling
- prime radiant commercialisation
- keppel poc
- certification programme
- endora partnership
- bim automation
- family office go-to-market
- model agnosticism

## Related

- Project: [[prime-radiant]] — central subject: always-on agent direction, UI redesign, commercialisation roadmap and unbudgeted status
- Project: [[keppel-poc]] — NDA, lab arrangement at Keppel South, delivery-team scope and next Singapore targets discussed at length
- Project: [[certification-programme]] — Digital Engineer trial, October pilot gating and the three client personas
- Project: [[bim-digital-twin]] — carved out as a standalone exportable offering and subject of the DWG-to-Revit automation
- Vendor: [[keppel]] — primary Singapore counterparty, NDA in progress, around thirty buildings
- Vendor: [[endora]] — new partnership with Andrew Hockyard for market access in exchange for AI strategy and technology partnership
- Vendor: [[mapletree]] — named as the next large Singapore asset owner to approach after Keppel
- Vendor: [[capitaland]] — named as the next large Singapore asset owner to approach after Keppel
- Vendor: [[oue]] — family group whose chairman the CEO meets in Singapore; hotel and mall diversification targets
- Vendor: [[genting]] — Singapore counterparty still awaited; Joyce has a board-member relationship there
- Vendor: [[long-harbour]] — client cited as having spent a hundred thousand on something labelled AI that is ordinary reporting
- Person: [[brian-keppel]] — Keppel-side contact managing the NDA; returned legal comments on the meeting day
- Person: [[andrew-hockyard]] — ex-Morgan Stanley private equity principal who founded Endora; partnership counterpart
- Person: [[michael-yadi]] — board chairman of the OUE family group; meeting scheduled in Singapore
- Person: [[spike]] — completed the practice scenarios for the Digital Engineer certification trial
- Concept candidate: Unbundled Platform Layers — the three-layer knowledge, platform and applications architecture decided in this meeting
- Concept candidate: Outcome Based Value Model — Rosa Wu's work separating measured outcomes from AI-derived value for pricing
- Concept candidate: Always On Agent — the continuously running cloud agent pattern Prime Radiant is moving toward

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M30MKGWDRCD0SD7XAK164KG3)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.92
- Rationale: Digest and note are unusually thorough (2,390-line transcript read in three passes per its own digest_quality note) and the applier has already created all seven decision pages, four lessons, and the relevant vendor/project pages from this meeting. Spot-checking the raw transcript against the two attribution concerns the parser flagged confirms both: (1) the Joyce Woo / Brian NDA exchange at [107:09]-[107:54] is genuinely Joyce (she reads Brian's WhatsApp reply aloud, interleaved with the room-account label), so that action item's confidence could be raised from medium to high in a later pass; (2) the certification-trial answer at [69:10], labelled 'Joyce Woo', follows immediately after the CEO says 'Emma, where are we with regards to the certification' at [68:56] with no intervening speaker change, which is strong evidence of a genuine label conflation, exactly as the digest describes. The medium confidence_overall rating is therefore correct and well-calibrated, not a coverage problem. Remaining gaps are narrow: the person stub for Jono has not yet had this meeting added as a source, and this meeting touches two pre-existing, already-flagged multi-page identity clusters (Spike, Steve G) that a future identity-resolution pass should resolve rather than this one re-litigating.
- Transcript coverage: full
- Recommended knowledge updates:
  - link_only: people/jono (0.5)
- Review required:
  - ambiguous_source: sources/meetings/2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline.md - Transcript spot-check corroborates the parser's medium confidence_overall: the room account 'jdg-cr03 DXB Office' absorbs ~95% of utterances, and the 'Joyce Woo' Fireflies label demonstrably absorbed at least one other speaker (the certification-trial answer at [69:10] follows the CEO's direct 'Emma, where are we with regards to the certification' at [68:56] with no visible speaker change). Recommend keeping the medium rating as-is; a future high-confidence identity/voice-matching pass could likely upgrade the Joyce-Woo/Brian-NDA action item to high confidence (verified genuinely Joyce) while leaving the two Emma McCall-attributed action items at medium until independently confirmed.
  - person_merge: people/spike.md, people/spike-z.md, people/spike-zhao.md - This meeting's action item credits 'Spike' with completing the DE certification practice scenarios. The vault already carries an unresolved three-way identity cluster for Spike (spike.md, spike-z.md/spikez@janusd.com, spike-zhao.md), explicitly flagged inside people/spike-zhao.md as needing a dedicated identity-resolution pass. This meeting adds no new evidence disambiguating them; recommend routing any enrichment here to the existing spike.md (already the target used) and leaving the merge decision to that pending pass rather than creating a fourth variant.
  - person_merge: people/steve-g.md, people/steve-gray.md, people/steve-grey.md - Attendee steveg@janusd.com is recorded here but 'never surfaces distinctly' in the transcript per the digest's own missing_or_uncertain list. people/steve-g.md already documents the likely overlap with steve-gray.md and steve-grey.md (same Chief Platform Officer hire, three spelling variants). No new disambiguating evidence from this meeting; flag for the same pending identity-resolution pass rather than acting here.

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `andrew-soane` is on the page, but Fireflies does not list them as a speaker.
- `bonaventure-wong` is on the page, but Fireflies does not list them as a speaker.
- `emma-mccall` is on the page, but Fireflies does not list them as a speaker.
- `euclid-wong` is on the page, but Fireflies does not list them as a speaker.
- `jono` is on the page, but Fireflies does not list them as a speaker.
- `michael-bruck` is on the page, but Fireflies does not list them as a speaker.
- `rosa-wu` is on the page, but Fireflies does not list them as a speaker.
- `steve-g` is on the page, but Fireflies does not list them as a speaker.
- `theresa-wong` is on the page, but Fireflies does not list them as a speaker.
- Fireflies lists `jdg-cr03-dxb-office` as a speaker, but the page does not.
- Fireflies gives 'jdg cr03 dxb office' to more than one voice.
