---
type: source
source_type: meeting
title: "CTO Sync: Keppel POC and Commercial Strategy"
slug: 2026-09-08-cto-sync-keppel-poc-commercial-strategy
created: 2026-09-08
captured_by: bonaventure-wong
attendees: [Jona, bonaventure-wong, jono-austin]
duration_min: 46
fireflies_id: 01M1GGVD04AHPRM3T6AGFP34X1
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-08T13:19:53Z"
parser_version: 5
summary: "Bonaventure Wong and Jono Austin ran their recurring CTO sync across the Keppel engagement, the Singapore commercial hire, and product architecture"
topics: [keppel-poc, nda-and-ip-boundary, singapore-commercial-hire, source-of-truth-architecture, deterministic-ai, blackstone-pipeline, knowledge-bank, contractor-engagement]
decisions: [keppel-ip-boundary-documented-in-contract, keppel-poc-documented-against-benchmarks, no-regional-management-layer, helen-scoped-to-singapore-commercial-role]
action_items_count: 5
confidence_overall: medium
original_title: CTO update
related: [2026-09-01-cto-update, 2026-09-07-ceo-roundtable-poc-and-knowledge-bank, keppel-poc, keppel]
parent_meeting: 2026-09-07-ceo-roundtable-poc-and-knowledge-bank
child_meetings: [2026-09-01-cto-update]
people_review: pending
---

# CTO Sync: Keppel POC and Commercial Strategy

**Date:** 2026-09-08
**Attendees:** [[Jona]], [[bonaventure-wong]], [[jono-austin]]
**Duration:** 46 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M1GGVD04AHPRM3T6AGFP34X1)

---

## Summary

Bonaventure Wong and Jono Austin ran their recurring CTO sync across the Keppel engagement, the Singapore commercial hire, and product architecture. On Keppel, Bonaventure read the account as an internal bake-off (Jono's term) against roughly ten competitors, with Keppel holding Janus to a March timeline and the NDA still unsigned, so the shape of the PLC arrangement remains unknown; he judged that Keppel will not deliver the scale Janus wants in the next 12-18 months because Keppel manages rather than owns the buildings and the real-estate CEO above the account owner must decide. The agreed posture is to hold the IP boundary explicitly in contract, document the POC against its ten benchmarks so completion is demonstrable regardless of Keppel's choice, and treat the Sas Central site as a demo lab for other clients. On people, Bonaventure concluded that Helen should start in the Singapore commercial role and prove delivery on a couple of clients before any regional (Australia or UAE) conversation, that no regional management layer will be created except for time-zone coverage, and that no offer decision is taken until he is back in Singapore after London; she meets Joyce Woo in the interim. Product-wise, Bonaventure pushed back on Michael Bruck's call for a provider database as system of record, arguing regulators inspect outputs (invoices, contracts, GAAP compliance) rather than an internal source of truth, while Jono offered Bronte's deterministic last-mile pattern as a way to satisfy Michael's deterministic-outcome requirement; that debate was left open. Pipeline items included a Thursday lunch with Blackstone's Asia, Europe and Middle East real-estate head to ask for a single London POC, a Thursday pitch to Simon Rubin for a personal knowledge bank, and a PAG conversation, while Jono flagged that his remaining contracted hours are low pending a draft agreement and headcount plan.

## Decisions

- [[keppel-ip-boundary-documented-in-contract]] — Document the Janus/Keppel IP boundary explicitly rather than take a contract off the shelf
- [[keppel-poc-documented-against-benchmarks]] — Document the Keppel POC against its benchmarks so completion is demonstrable
- [[no-regional-management-layer]] — No regional management layer; a CEO per market, regional only for time zones
- [[helen-scoped-to-singapore-commercial-role]] — Scope Helen to the Singapore commercial role before any regional discussion

## Action items

- [ ] @bonaventure-wong Brief Steve Gray on the commercial-side roadmap (due: 2026-09-08)
  - Why: Commercial strategy is being reshaped; Steve Gray needs an owned roadmap so the supporting team can execute without waiting on the CEO.
  - Definition of done: Steve Gray holds a written commercial roadmap with supporting-team roles named.
  - Depends / related: Depends on Steve Gray's availability and the in-progress commercial strategy; related to Keppel POC sequencing and the Singapore commercial launch.
  - Owner reasoning: First-person commitment by Bonaventure Wong in the same sentence that names the person and the day.
  - Parent task hint: Commercial strategy and roadmap
  - Related existing tasks: Commercial strategy roadmap, Singapore commercial launch
  - Dedupe search terms: Steve Gray, commercial roadmap, roadmap briefing
  - Evidence: Bonaventure Wong: I'm going to speak to Steve today with the team and just get him on a roadmap
- [ ] @bonaventure-wong Ask Blackstone's real-estate head for a single London POC at Thursday lunch (due: 2026-09-10)
  - Why: Blackstone's roughly 800bn hard-asset real estate AUM dwarfs the current pipeline; a London POC lands where Jono Austin is already based.
  - Definition of done: London POC ask made to Blackstone and their answer or next step captured.
  - Depends / related: Depends on a personal introduction and Jono Austin's London presence; related to UK market entry and the 24-36 month Blackstone conversion horizon.
  - Owner reasoning: First-person commitment; Bonaventure holds the introduction through a contact spending a favour on it, and he is the one attending the lunch.
  - Parent task hint: Blackstone account development
  - Related existing tasks: Blackstone account development, UK market entry
  - Dedupe search terms: Blackstone, London POC, hard-asset AUM
  - Evidence: Bonaventure Wong: And then let's see the ask one pocket in London because that's where you are
- [ ] @bonaventure-wong Pitch Simon Rubin a personal and company knowledge bank on Thursday (due: 2026-09-10)
  - Why: Tests whether the buildings knowledge-brain transfers to businesses and family offices; a Ruben Brothers AI brain is strong PR.
  - Definition of done: Knowledge-bank proposition put to Simon Rubin with his reaction and follow-up recorded.
  - Depends / related: Depends on the Thursday meeting with Simon Rubin; related to the knowledge bank direction set at the 2026-09-07 CEO roundtable.
  - Owner reasoning: First-person commitment naming the counterparty, the day and the content of the pitch.
  - Parent task hint: Knowledge bank commercialisation
  - Related existing tasks: Knowledge bank positioning, Ruben Brothers relationship
  - Dedupe search terms: Simon Rubin, Ruben Brothers, knowledge bank
  - Evidence: Bonaventure Wong: now I'm seeing Simon Rubin on, on Thursday and I'm literally pitching.
- [ ] @Jono Austin Share Bronte's deterministic last-mile pattern with Michael Bruck (owner confidence: medium)
  - Why: Michael Bruck requires deterministic outcomes; Bronte proved an AI-first architecture with a fully deterministic last mile at a top-five Australian bank.
  - Definition of done: Michael Bruck walked through the pattern and states whether Janus adopts it.
  - Depends / related: Depends on Michael Bruck's availability and Jono Austin's remaining contracted hours; related to the open source-of-truth question.
  - Owner reasoning: First-person offer by Jono Austin, but framed as 'maybe I can share' rather than a firm commitment, and he is an external contractor with no roster slug or task-system account, so assignee_slug is null.
  - Parent task hint: Janus platform architecture decisions
  - Related existing tasks: Provider database vs knowledge-layer source of truth, Janus platform architecture
  - Dedupe search terms: Bronte, deterministic last mile, Michael Bruck, architecture pattern
  - Evidence: Jon Austin: they are 100 deterministic and they don't use AI to calculate the result basically.
- [ ] @bonaventure-wong Give Jono Austin the headcount requirement so his engagement can be sized (owner confidence: medium)
  - Why: Jono Austin's remaining contracted hours are low and he will not start new work until a draft agreement lands; this stalls pilot-to-production.
  - Definition of done: Headcount requirement documented and shared with Jono Austin, and the draft agreement issued.
  - Depends / related: Depends on the Singapore headcount plan; related to the unresolved question of when Jono comes on to move the product from pilot into production.
  - Owner reasoning: Bonaventure states the need in the first person ('the headcount that I need... give you') immediately after Jono flags his hours are low and that he would start once a draft agreement arrives; the commitment is real but the sentence trails off, so the exact deliverable and deadline are inferred.
  - Parent task hint: Jono Austin engagement and headcount plan
  - Related existing tasks: Singapore headcount and office plan, Jono Austin engagement
  - Dedupe search terms: Jono Austin, headcount, draft agreement, engagement terms
  - Evidence: Jon Austin: The saw remaining hours is running a little bit low, so I'm just again, being conservative.

## 🎯 This week

- @bonaventure-wong Get the Keppel NDA signed off this week so the shape of the PLC arrangement can finally be discussed.
- @joyce-woo Helen meets Joyce Woo, with no offer decision taken until Bonaventure is back in Singapore after London. (raised by @bonaventure-wong)
- @theresa-wong Theresa is assembling a platform-side plan with Steve Gray on board, which Bonaventure will add his own thinking to. (raised by @bonaventure-wong)
- @Jono Austin Jono meets the Bronte founder when he is back in Sydney at the weekend and will report on how they are tracking.

## 🏔️ Long horizon

- Template the enterprise POC gate process so Janus can learn which gates each client moves through, run some faster than others, and make an explicit call to stop and move on. (owner: @bonaventure-wong; horizon: quarter)
- Break the capabilities currently held with the sister company out into separate revenue streams rather than leaving everything bundled in the middle, where people and cost leak away. (owner: @bonaventure-wong; horizon: quarter)
- Build toward a federation of application-specific models with larger LLMs sitting around them orchestrating, rather than a single monolithic model. (owner: @bonaventure-wong)
- Treat Blackstone as a 24-36 month conversion: land a first POC now and expect a long path before they become a complete client. (owner: @bonaventure-wong; horizon: year)
- Use the Keppel Sas Central site as a live lab that other clients can be brought to see and where new capabilities are tested. (owner: @bonaventure-wong; horizon: year)
- Acquire smaller specialist teams whose work is a feature rather than a product, scale them quickly inside Janus, and take them to an IPO together. (owner: @bonaventure-wong; horizon: year)
- Consolidate the Dubai development side, which sits with Steve Gray and Emma, into one place for more control over delivery and look and feel; Singapore and Dubai travel is planned for October. (owner: @bonaventure-wong; horizon: weeks)
- Extend the knowledge-brain from buildings to businesses and family offices, using Ruben Brothers as the first proof and the PR that follows it. (owner: @bonaventure-wong; horizon: quarter)

## Findings

- Keppel is running an internal tender - a bake-off - against roughly ten competing vendors, has asked Janus to hold to March, and has no internal buy-in yet, so slow movement is the expected condition rather than a warning sign. (stated by @bonaventure-wong)
- Keppel will not deliver the scale Janus wants in the next 12-18 months because Keppel manages rather than owns the buildings; each building or cluster has different stakeholders at different layers, and the real-estate CEO above the account owner must make the decision. (stated by @bonaventure-wong)
- Roughly 80 percent of the underlying data sources and systems are common across asset managers, so the institutional knowledge gained on one POC transfers directly to the next. (stated by @jono-austin)
- Bronte, an Australian company Jono spent six months with on security assurance, stays AI and custom-model focused but is 100 percent deterministic at the last mile and does not use AI to calculate the result; they are cash-flow positive and have taken on a top-five Australian bank. (stated by @jono-austin)
- Regulators do not inspect your internal source of truth - they inspect what the system produces. Xero itself is not regulated, its outputs are, and an inspection looks for invoices, contracts and GAAP compliance. (stated by @bonaventure-wong; confidence: medium)
- Keppel has decided not to build this capability internally and will instead pick the best external option. (stated by @bonaventure-wong; confidence: medium)
- Blackstone holds roughly 800 billion dollars of AUM in pure hard-asset real estate, and the contact Bonaventure is meeting runs it for Asia, Europe and the Middle East with a global remit ahead. (stated by @bonaventure-wong; confidence: medium)
- The rare contractual red lines enterprise buyers raise are source-code audit rights and source-code escrow in case the supplier evaporates, and both are normally post-contract, post-production concerns rather than NDA-stage ones. (stated by @jono-austin; confidence: medium)

## Open questions

- Should Janus build a dedicated provider database as its system of record, or sell the AI knowledge layer itself as the source of truth? (raised by @bonaventure-wong)
- At what point should Jono Austin be engaged to take the product from pilot into production? (raised by @bonaventure-wong)

## Blockers

- The Keppel NDA is still unsigned, so Janus cannot see what the PLC arrangement will look like; Bonaventure read the roughly three-week delay as Keppel working out what it is willing to share. (blocks: [[keppel-poc]]; owner: @bonaventure-wong)
- Jono Austin's remaining contracted hours are running low, so he is deliberately pacing his work and will not start new work until a draft agreement comes through. (blocks: [[jono-austin]]; owner: @bonaventure-wong)
- No decision on Helen can be taken until Bonaventure is back in Singapore, after London. (blocks: [[singapore-hiring]]; owner: @bonaventure-wong)

## Tool mentions

- [[monday-com]] — Jono thanked Bonaventure for setting it up; Bonaventure explained he uses it to see direction and find bottlenecks, not to project-manage
- [[xero]] — used as the worked example that the tool is not regulated but its outputs are
- [[bronte]] — Australian AI risk-management company cited as the deterministic last-mile reference architecture
- [[prime-radiant]] — named as the Janus AI to be positioned to clients as having already reasoned about their assets

## Topics

- keppel-poc
- nda-and-ip-boundary
- singapore-commercial-hire
- source-of-truth-architecture
- deterministic-ai
- blackstone-pipeline
- knowledge-bank
- contractor-engagement

## Related

- Project: [[keppel-poc]] — primary subject: NDA status, tender dynamics, benchmark documentation and scale expectations
- Project: [[keppel-key-account]] — account-level posture, Sas Central as a demo lab, and the real-estate CEO decision layer
- Project: [[singapore-hiring]] — Helen scoped to the Singapore commercial role; headcount still to be defined
- Project: [[prime-radiant]] — the knowledge layer under debate as source of truth and pitched as a client-facing AI brain
- Project: [[uk-market-entry]] — London named as the location for the proposed Blackstone POC
- Vendor: [[keppel]] — discussed for roughly half the meeting: NDA, IP boundary, tender process, timeline
- Vendor: [[blackstone]] — 800bn hard-asset AUM prospect; Thursday lunch to ask for a London POC
- Vendor: [[ruben-brothers]] — Simon Rubin knowledge-bank pitch on Thursday
- Vendor: [[pag]] — call scheduled; a Singapore route floated as a way in to a POC
- Vendor: [[monday-com]] — the CEO's bottleneck-visibility system, discussed materially
- Vendor: [[xero]] — worked example in the regulation-of-outputs argument
- Person: [[steve-gray]] — to be put on the commercial roadmap today; also holds the Dubai development side with Emma
- Person: [[michael-bruck]] — pressing for a provider database as source of truth and for deterministic outcomes
- Person: [[theresa-wong]] — assembling a platform-side plan with Steve Gray on board
- Person: [[joyce-woo]] — meeting Helen as the next step in the commercial hire
- Person: [[emma-mccall]] — needs a delivery system for her programme; sits on the Dubai development side
- Person: [[simon-rubin]] — 86-year-old principal being pitched a personal and company knowledge bank on Thursday
- Person: [[helen]] — commercial candidate introduced by Jono; scoped to Singapore, meeting Joyce Woo next
- Person: [[brian]] — named as not having flagged that the real-estate CEO must make the Keppel decision
- Decision: [[singapore-client-facing-roles-hired-locally]] — the Singaporean prerequisite for the Singapore market team was restated and justified on IP-retention grounds
- Concept candidate: Deterministic Last Mile — AI and custom models drive the work but the final result is produced by deterministic computation, never by the model
- Concept candidate: Knowledge As Source Of Truth — selling the linked knowledge layer as the system of record instead of a conventional provider database

## Related meetings

- follow-up: [[2026-09-01-cto-update]] — same recurring weekly CTO update between Bonaventure Wong and Jono Austin, one week earlier
- parent: [[2026-09-07-ceo-roundtable-poc-and-knowledge-bank]] — continues the previous day's roundtable threads - Keppel NDA and POC posture, the knowledge bank direction, and Singapore headcount - with two of the same participants

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M1GGVD04AHPRM3T6AGFP34X1)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `jono-austin` is on the page, but Fireflies does not list them as a speaker.
- Fireflies lists `jon-austin` as a speaker, but the page does not.
