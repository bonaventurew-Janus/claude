---
type: source
source_type: meeting
title: CEO Roundtable
slug: 2026-09-14-ceo-roundtable
created: 2026-09-14
captured_by: bonaventure-wong
attendees: [euclidw, theresaw, michaelb, bonaventurew, steveg, joycew, rosaw, jona, andrews, emmam, jdg-cr03, bonaventure-wong, euclid-wong, theresa-wong, michael-bruck, joyce-woo, rosa-wu, andrew-soane, steve-g, emma-m, jono-a, jdg-cr03-dxb-office]
duration_min: 82
fireflies_id: 01M1WK15GG0CN0E08X5Y1GE9Q4
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-14T13:45:51Z"
parser_version: 5
summary: "Bonaventure walked the leadership team through the Keppel NDA (now essentially closed, and framed by Keppel as collaborating on an operating system for their real estate department), the UK pipeline (Round Hill, Reuben Brothers via Roger on Thursday, Khalid Saeed's Capgem multi-family office,…"
topics: [keppel-nda, uk-investor-pipeline, design-construct-operate, bim-automation, knowledge-bank, platform-positioning, remote-hiring, token-economics]
decisions: [retire-meos-name-for-janus-digital-platform, decouple-offering-into-design-construct-operate-stages, context-over-model-as-core-investment, open-hiring-to-remote-candidates, three-building-discovery-before-poc-selection]
action_items_count: 8
confidence_overall: medium
original_title: CEO RoundTable
related: [2026-09-07-ceo-roundtable-poc-and-knowledge-bank, keppel, round-hill, reuben-brothers]
child_meetings: [2026-09-07-ceo-roundtable-poc-and-knowledge-bank]
people_review: pending
---

# CEO Roundtable

**Date:** 2026-09-14
**Attendees:** [[euclidw]], [[theresaw]], [[michaelb]], [[bonaventurew]], [[steveg]], [[joycew]], [[rosaw]], [[jona]], [[andrews]], [[emmam]], [[jdg-cr03]], [[bonaventure-wong]], [[euclid-wong]], [[theresa-wong]], [[michael-bruck]], [[joyce-woo]], [[rosa-wu]], [[andrew-soane]], [[steve-g]], [[emma-m]], [[jono-a]], [[jdg-cr03-dxb-office]]
**Duration:** 82 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M1WK15GG0CN0E08X5Y1GE9Q4)

---

## Summary

Bonaventure walked the leadership team through the Keppel NDA (now essentially closed, and framed by Keppel as collaborating on an operating system for their real estate department), the UK pipeline (Round Hill, Reuben Brothers via Roger on Thursday, Khalid Saeed's Capgem multi-family office, Equinox's 30bn-pound infrastructure fund, Pinnacle's 700,000+ property portfolio, and a Wednesday lunch with Blackstone's head of real estate ex-North America), and Singapore, where the POC is stalled on the client choosing a building. He then presented a first-draft strategic roadmap that decouples the offering into three commercial stages -- design, construct and operate -- so revenue is captured at each stage instead of as one lump sum, with Prime Radiant as the underlying knowledge/context layer, an orchestration or agent layer above it, and user-facing applications on top. The team debated what single noun the company should own -- OS, platform, system, or a coined word -- and did not settle it; Andrew was asked to research it and Jono is to be pulled into a brainstorm. Steve, the newest senior technical hire, was told to ignore the broader data question for now and focus solely on AI-driven BIM modelling, which Bonaventure named as the single biggest delivery bottleneck because it is currently outsourced to third parties; Rosa is to share the data questionnaires and walk him through a prior worked example with Euclid, and Michael is to supply tooling and model-selection testing. Bonaventure also reported he has asked HR to open hiring to remote candidates because the Dubai jurisdiction is constraining the talent pool, and flagged a possible interim tech centre outside Dubai. Longer-horizon threads included building the knowledge bank over the next 12 months and piloting it with Keppel, token arbitrage as a reseller economics play, moving the currently laptop-bound system to the cloud, and treating accumulated knowledge as a new asset class ahead of an IPO.

## Decisions

- [[retire-meos-name-for-janus-digital-platform]] — Retire the MEOS product name for new clients
- [[decouple-offering-into-design-construct-operate-stages]] — Decouple the offering into three separately monetised stages
- [[context-over-model-as-core-investment]] — Context and knowledge take priority over model work
- [[open-hiring-to-remote-candidates]] — Open the talent pool to remote hires outside Dubai
- [[three-building-discovery-before-poc-selection]] — Ask POC clients for three buildings before they pick one

## Action items

- [ ] @steve-g Build a BIM model from the PJ-supplied files using AI (raised by @bonaventure-wong)
  - Why: BIM modelling is currently outsourced to third parties and Janus has no in-house BIM modellers, making it the single biggest delivery bottleneck. Automating it is what lets the company scale without adding headcount.
  - Definition of done: A first AI-generated BIM model produced from the PJ-supplied files, plus a written assessment of input-data sufficiency and format gaps.
  - Depends / related: PJ file library already delivered to Steve; Revit and other Janus model libraries; Rosa Wu for the data-collection questionnaires; Michael Bruck for tooling and model-selection testing.
  - Owner reasoning: Direct, repeated delegation: Bonaventure told Steve by name to set the broader data question aside and focus only on BIM modelling, confirmed Steve had already received the zip file, and later said the spotlight is on him. Steve is not yet on the people roster, so the slug is provisional.
  - Parent task hint: AI-driven BIM modelling in-house
  - Dedupe search terms: BIM modelling, Revit library, AI model generation, PJ file library
  - Evidence: Bonaventure Wong: Right now just focus on building the BIM modelling because that is one of the biggest bottleneck that we have
- [ ] @rosa-wu Share the client data-collection questionnaires with Steve (raised by @bonaventure-wong)
  - Why: Steve has not yet seen the client data. The questionnaires show what data actually arrives and in what shape, which he needs before judging whether AI can build a BIM from it.
  - Definition of done: Steve holds the current questionnaire set and can describe what the intake process yields.
  - Depends / related: Steve onboarding; existing client intake questionnaire set; parallel to the BIM modelling task.
  - Owner reasoning: Direct delegation by name from Bonaventure to Rosa during Steve's onboarding discussion.
  - Parent task hint: Steve onboarding to delivery process
  - Dedupe search terms: data collection questionnaire, client intake, Steve onboarding, BIM discovery
  - Evidence: Bonaventure Wong: Rosa maybe share with him the questionnaires that will give him an early understanding what that process would get to
- [ ] @rosa-wu Walk Steve through the prior building data-collection worked example (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Steve joined recently and needs to see the end-to-end steps taken on a real building, not an abstract description, so he can judge where AI can compress the process.
  - Definition of done: Session held and Steve can walk through the reference project's data-collection and processing steps.
  - Depends / related: Euclid Wong co-owns the walkthrough. The reference project name is garbled in the transcript as 'wixos' and needs confirming before the session.
  - Owner reasoning: Bonaventure named Rosa and Euclid together for this walkthrough. Shared ownership is recorded with Rosa as primary since she was named first and also owns the questionnaire handover; Euclid is captured as a dependency. The project name is garbled in the transcript ('wixos'), so the reference project needs confirming.
  - Parent task hint: Steve onboarding to delivery process
  - Dedupe search terms: reference project walkthrough, data collection process, Euclid Wong, Steve onboarding
  - Evidence: Bonaventure Wong: Rosa could probably do this offline and Euclid, how they've done it with the wixos, let's use that as a good example
- [ ] @joyce-woo Chase the outstanding NDA and building shortlist from the family office property and oil terminal client (raised by @bonaventure-wong)
  - Why: The engagement is stalled waiting on the counterparty's NDA. The account has few properties, so the building shortlist should be quick once contact is re-established.
  - Definition of done: NDA received from the client side plus a response on which buildings are POC candidates.
  - Depends / related: Counterparty legal team; the updated POC roadmap document, which Bonaventure suggested may help them narrow options.
  - Owner reasoning: Direct delegation by name from Bonaventure, immediately after stating that Janus is waiting on the NDA from that client's side.
  - Parent task hint: Singapore POC pipeline
  - Dedupe search terms: oil terminal, NDA outstanding, POC building shortlist, family office property
  - Evidence: Bonaventure Wong: Oee Joyce, can you just follow up with them?
- [ ] @bonaventure-wong Circulate the updated Singapore POC roadmap to Emma, Steve and Michael
  - Why: The roadmap was updated after the Singapore call and is the artefact used to help clients narrow their building shortlist, but parts of the leadership team have not seen it.
  - Definition of done: Emma, Steve and Michael confirm receipt of the updated POC roadmap.
  - Depends / related: Depends on the updated POC roadmap document produced after the Singapore call.
  - Owner reasoning: First-person commitment by Bonaventure, who holds the document.
  - Parent task hint: Singapore POC pipeline
  - Dedupe search terms: POC roadmap, Singapore, roadmap circulation, Emma Steve Michael
  - Evidence: Bonaventure Wong: I should share those to all the rest of you as well. I think with Emma and Steve and Michael.
- [ ] @andrew-soane Research whether Janus should position as an OS, a platform, or a new coined term (raised by @bonaventure-wong)
  - Why: Keppel's NDA calls the work an operating system, MEOS is being retired, and the group could not agree whether platform, OS or system is right. The wrong noun either undersells the orchestration capability or lumps Janus in with self-serve SaaS.
  - Definition of done: A written recommendation with options and trade-offs for the category noun, ready for a leadership brainstorm.
  - Depends / related: Brainstorm session that should include Jono and Michael Bruck; prior competitor-positioning work discussed with Bonaventure.
  - Owner reasoning: Direct delegation by name from Bonaventure to Andrew, in the marketing context of how the company describes itself externally.
  - Parent task hint: Janus Digital Platform positioning and messaging
  - Dedupe search terms: category positioning, operating system versus platform, brand noun, Janus Digital Platform
  - Evidence: Bonaventure Wong: You know, Andrew, you need to think about that very. Do a bit more research about that part.
- [ ] @michael-bruck Supply Steve with tooling and model-selection testing for BIM generation (raised by @bonaventure-wong)
  - Why: Model performance varies by task and by vendor week to week, and the orchestration layer has to pick the right model per stage. Token efficiency is directly the margin because Janus resells tokens to customers.
  - Definition of done: Steve has the agreed toolchain, plus a comparison of model performance and token cost across the stages of BIM generation.
  - Depends / related: Steve's BIM modelling task; access to OpenAI, Claude and Google models; decisions on input file formats.
  - Owner reasoning: Direct delegation by name from Bonaventure, framed as Michael's standing support role for the technical work.
  - Parent task hint: AI-driven BIM modelling in-house
  - Dedupe search terms: model selection, token efficiency, orchestration layer, BIM tooling
  - Evidence: Bonaventure Wong: I mean, I think that's why I want Michael, kind of part of that support for you is to give you the right tools
- [ ] @rosa-wu Prepare the Keppel roadmap deliverable required by the NDA (raised by @bonaventure-wong)
  - Why: The roadmap is a named expectation inside the Keppel NDA and shows Keppel where the context and knowledge layer is heading. It is also the first client document that must drop the MEOS name.
  - Definition of done: A roadmap document that satisfies the NDA expectation and uses Janus Digital Platform naming.
  - Depends / related: PJ department; Keppel NDA terms; outcome of Andrew's OS versus platform naming research. Bonaventure flagged this as no rush.
  - Owner reasoning: Direct delegation by name from Bonaventure to Rosa, tied to the PJ team. Bonaventure explicitly said 'no rush', so no due date was set.
  - Parent task hint: Keppel engagement
  - Dedupe search terms: Keppel roadmap, NDA deliverable, PJ department, Janus Digital Platform naming
  - Evidence: Bonaventure Wong: So with pj, Rosa, before I forget, no rush, but I see it in the NDA. They want to see a roadmap.

## 🎯 This week

- @bonaventure-wong Run the UK investor and client meetings scheduled for this week: Pinnacle on Monday morning, lunch with the head of Blackstone Real Estate ex-North America on Wednesday, and the Reuben Brothers introduction via Roger on Thursday.
- @bonaventure-wong Meet Roger on Thursday as the entry point to Reuben Brothers, opening another investment channel for the UK market.
- @Bonaventure Wong and Jono Meet the day after this roundtable to work through how the current system moves from running on an individual laptop to a cloud configuration.
- @team The whole leadership team is to help Steve get up to speed on the delivery process and data, since he is the newest joiner and now on the critical path. (raised by @bonaventure-wong)
- @team Run a brainstorm on the category noun for the offering, pulling in Jono alongside marketing and the technical leads rather than settling it in a single roundtable.
- @bonaventure-wong Reduce one-to-one meetings this week and move coordination into the roundtable and Monday.com instead, because the one-to-ones take too much time and he lacks the context to add value in them.

## 🏔️ Long horizon

- William joins full time in October or November to run the entire European market for Janus, covering investor relations and business development; until then Bonaventure is the only person on the ground in the UK. (owner: @bonaventure-wong; horizon: quarter)
- Build out the context and knowledge layer -- the knowledge bank underneath the stack -- over the next twelve months or sooner, as the company's core differentiator. (owner: @bonaventure-wong; horizon: year)
- Introduce the context layer to Keppel as a second pilot once it is ready, using their complete building as a live lab, without telling them now that the work has already begun. (owner: @bonaventure-wong; horizon: quarter)
- Launch the design stage as a low-touch global SaaS subscription for architects, civil engineers and anyone who touches building design, initially given away to gather feedback, with no jurisdiction limitation. (owner: @bonaventure-wong; horizon: quarter)
- Move the system off individual laptops into the cloud as a prerequisite for remote and mobile access, which then forces the orchestration-layer design decisions. (horizon: weeks)
- Consider building a tailored in-house agent harness rather than depending on the Claude and OpenAI harnesses, so users are not forced into VS Code or a vendor app.
- Pursue token arbitrage: bulk-purchase tokens wholesale under long-term contracts, resell them to customers in tailored plans, and operate like a virtual token provider on the model of an MVNO. (owner: @bonaventure-wong)
- Stand up an interim technical centre outside Dubai during the transition period, alongside remote hiring, to relieve the jurisdiction constraint. (owner: @bonaventure-wong; horizon: quarter)
- Turn accumulated knowledge into an asset in its own right -- a new asset class alongside buildings and people -- as the basis for the company's valuation multiple at IPO, avoiding the low-multiple trap the sister company fell into. (owner: @bonaventure-wong; horizon: year)
- Make Monday.com the CEO office's operating tracker for high-level delivery across departments, to counter the current silo working pattern. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- Preparing the certification material for AI took two to three months of pure data cleanup before any actual work could begin -- cleanup, not building. (stated by @bonaventure-wong)
- Each market needs at least seven to ten proofs of concept to cover its own expenses and fund new development growth, on an anticipated headcount of around ten across commercial and certification. (stated by @bonaventure-wong)
- Keppel will take twelve to eighteen months to complete a POC because of how detailed they are, while less detailed clients move far faster; the constraint sits on the customer side, not with Janus delivery capacity. (stated by @bonaventure-wong)
- Janus has no in-house BIM modellers and depends on third parties, which Bonaventure named as the single biggest current bottleneck; hiring modellers would add headcount the company is trying to avoid. (stated by @bonaventure-wong)
- Token efficiency is directly the profit margin, because Janus resells token consumption on to customers as part of its offering. (stated by @bonaventure-wong)
- The Keppel NDA explicitly states that the parties are collaborating on building an operating system for Keppel's real estate department, which is a larger framing than Janus anticipated. (stated by @bonaventure-wong)
- Keppel's real estate department is effectively a fund manager that also operates its own assets in order to retain the operating margin, rather than a conventional real estate department. (stated by @bonaventure-wong; confidence: medium)
- Client building data is expected to be fragmented and of variable quality: properties of different ages expose different data points, some have no blueprints, and on one POC Janus had to install ultrasonic water flow meters into the pipework because the building had no sub-meters. (stated by @bonaventure-wong)
- Pinnacle is a government pension fund operator managing over 700,000 properties, and was in a meeting with Janus on the morning of this roundtable. (stated by @bonaventure-wong; confidence: medium)
- The Blackstone contact is the head of real estate globally excluding North America, giving Janus a route to close to 800 billion dollars of real estate across different products. (stated by @bonaventure-wong; confidence: medium)
- The current Prime Radiant deployment runs on an individual laptop: it goes offline when the machine is shut, cannot be reached from mobile, and only gives full access when the laptop is sitting in the office.
- Janus is deliberately limiting fundraising to avoid dilution and to avoid being pressured into markets it is not ready for; Bonaventure characterised sales as not a problem and fundraising as the nuanced question. (stated by @bonaventure-wong)

## Open questions

- What single noun should Janus own to describe its offering -- operating system, platform, system, or a newly coined word? (raised by @bonaventure-wong)
- Should the operate pillar be renamed to optimise, or to something else that reads as more dynamic and proactive?
- How difficult will it be to convert client-held property data into the form Janus needs, and can NDA-signed clients be required to hand that data over up front? (raised by @steve-g)
- Should Janus build its own agent harness rather than relying on the Claude and OpenAI harnesses and on VS Code as an interface?
- As the markets Janus is entering become more data-sovereignty aware, will AI models be domesticated locally, and should Janus position itself as the local model provider in those jurisdictions? (raised by @bonaventure-wong)

## Blockers

- The Singapore POC cannot proceed until the client decides which building to use; Janus has responded by asking for three buildings and running discovery on all of them. (blocks: [[singapore-market-entry]]; owner: @bonaventure-wong)
- The family office holding the legacy property and the oil terminal has not returned its NDA, so nothing can start on that account. (owner: @joyce-woo)
- BIM modelling is the biggest delivery bottleneck because it has to be done through third parties, and Janus has no in-house modellers. (blocks: [[bim-modelling-automation]]; owner: @steve-g)
- The UK market has no team on the ground apart from Bonaventure, with William only available part-time until he concludes his current assignment in October or November. (blocks: [[uk-market-entry]]; owner: @bonaventure-wong)
- Hiring is constrained by the limitations of the Dubai jurisdiction, which is holding back engineering, Michael's team and marketing recruitment. (owner: @theresa-wong)
- The Prime Radiant system only runs while a specific laptop is powered on, so it cannot be reached from mobile and goes offline whenever the machine is closed. (blocks: [[prime-radiant]])

## Tool mentions

- [[prime-radiant]] — positioned as the knowledge and context layer at the base of the stack, and the company's core investment priority
- [[monday-com]] — being adopted as the CEO office's high-level delivery tracker to break up silo working
- [[astra]] — end-to-end AI building design tool, described as impressive but costly, with Emma as the main driver
- [[chatgpt]] — additional licence seats opened up for the team, with Astra seats for Emma already approved
- [[claude]] — cited as the benchmark for harness quality, and its CLI mode is being used to access harness-equivalent capability
- [[anthropic]] — named as a counterparty for a hypothetical long-term bulk token purchase contract
- [[nvidia]] — discussed for opening up hosted AI models in an open-router style, following its acquisition of Hugging Face
- [[hugging-face]] — named as acquired by Nvidia, which is why Nvidia is providing hosting infrastructure for open models
- [[revit]] — model libraries already prepared and handed to Steve for the BIM work
- [[vs-code]] — described as itself a harness, convenient for engineers but unreasonable to expect non-technical staff to use

## Topics

- keppel-nda
- uk-investor-pipeline
- design-construct-operate
- bim-automation
- knowledge-bank
- platform-positioning
- remote-hiring
- token-economics

## Related

- Vendor: [[keppel]] — NDA essentially completed; framed as co-building an operating system for their real estate department
- Vendor: [[blackstone]] — lunch with head of real estate ex-North America, access to roughly 800 billion dollars of real estate
- Vendor: [[pinnacle]] — government pension fund operator managing over 700,000 properties, met the morning of this roundtable
- Vendor: [[round-hill]] — owner and chairman being introduced into a meeting with the Kirk family office
- Vendor: [[reuben-brothers]] — investment channel being opened via Simon and Roger, meeting Thursday
- Vendor: [[capgem-group]] — multi-family office founded by Khalid Saeed and two others, offering investment plus European market access
- Vendor: [[equinox]] — roughly 30 billion pound infrastructure fund whose CEO chairman is interested in running a POC
- Vendor: [[morgan-stanley]] — named in connection with the Endura vehicle as a future knowledge-bank opportunity
- Project: [[janus-digital-platform]] — the renamed offering replacing MEOS for new clients
- Project: [[prime-radiant]] — the knowledge and context layer named as the company's core
- Project: [[bim-modelling-automation]] — named as the biggest delivery bottleneck and Steve's sole current focus
- Project: [[singapore-market-entry]] — POC roadmap updated, blocked on client building selection
- Project: [[uk-market-entry]] — primary subject of the pipeline update; no team on the ground yet
- Concept candidate: Design Construct Operate — the three-stage commercial model introduced in this meeting
- Concept candidate: Knowledge Bank — preferred term for the context layer, endorsed over 'regulated knowledge bank' for now
- Concept candidate: Orchestration Layer — the middle layer where agentic capability is exposed; naming challenged as underselling it
- Concept candidate: Token Arbitrage — bulk-buy and resell token economics modelled on virtual mobile network operators
- Person: [[william]] — joins full time in October or November to run the European market for investor relations and business development
- Person: [[marcus]] — counterparty for the UK tower POC, away the week of this meeting
- Person: [[khalid-saeed]] — principal founder of the Capgem multi-family office, meeting scheduled for investment and European access
- Person: [[roger]] — Reuben Brothers contact introduced by Simon, meeting Thursday

## Related meetings

- follow-up: [[2026-09-07-ceo-roundtable-poc-and-knowledge-bank]] — Bonaventure opened by saying he wanted to go back to what was discussed last week and had thought it through further

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M1WK15GG0CN0E08X5Y1GE9Q4)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `andrew-soane` is on the page, but Fireflies does not list them as a speaker.
- `emma-m` is on the page, but Fireflies does not list them as a speaker.
- `euclid-wong` is on the page, but Fireflies does not list them as a speaker.
- `jdg-cr03` is on the page, but Fireflies does not list them as a speaker.
- `joyce-woo` is on the page, but Fireflies does not list them as a speaker.
- `michael-bruck` is on the page, but Fireflies does not list them as a speaker.
- `rosa-wu` is on the page, but Fireflies does not list them as a speaker.
- `steve-g` is on the page, but Fireflies does not list them as a speaker.
- `theresa-wong` is on the page, but Fireflies does not list them as a speaker.
- Fireflies gives 'jdg cr03 dxb office' to more than one voice.
