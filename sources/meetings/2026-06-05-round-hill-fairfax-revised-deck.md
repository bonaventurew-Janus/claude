---
type: source
source_type: meeting
title: Round Hill / Fairfax Revised Deck Review
slug: 2026-06-05-round-hill-fairfax-revised-deck
created: 2026-06-05
captured_by: bonaventure-wong
attendees: [andrew-soane, rosa-wu, bonaventure-wong, euclid-wong, jdg-cr01]
duration_min: 51
fireflies_id: 01KTBC4402QK48Z8F8BC3GFEXD
audience: department
departments: [it-ops, marketing, office-of-ceo, pm]
dept_scope: [it-ops, marketing, office-of-ceo, pm]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-20T13:21:04Z"
parser_version: 5
summary: "Andrew Soane walked the team slide-by-slide through a completely rebuilt Round Hill Capital / Fairfax proposal deck ahead of the client session with Tom France on Wednesday 10 June, with Michael Bickford as the secondary audience"
topics: [round-hill-capital, fairfax-manchester, proposal-deck, real-time-noi, dynamic-pricing, tenant-retention, uk-market-entry, technical-due-diligence]
decisions: [drop-asset-light-framing-for-round-hill-fairfax-pitch, position-janus-on-real-time-noi, wednesday-session-is-discovery-not-phase-one-close, uk-delivery-sequenced-behind-singapore-until-q4]
action_items_count: 6
confidence_overall: medium
original_title: Round Hill Capital / Fairfax - revised deck
related: [2026-04-20-round-hill-capital-manchester-pitch-prep, round-hill, fairfax, round-hill-capital, fairfax-proposal]
child_meetings: [2026-04-20-round-hill-capital-manchester-pitch-prep]
people_review: pending
---

# Round Hill / Fairfax Revised Deck Review

**Date:** 2026-06-05
**Attendees:** [[andrew-soane]], [[rosa-wu]], [[bonaventure-wong]], [[euclid-wong]], [[jdg-cr01]]
**Duration:** 51 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTBC4402QK48Z8F8BC3GFEXD)

---

## Summary

Andrew Soane walked the team slide-by-slide through a completely rebuilt Round Hill Capital / Fairfax proposal deck ahead of the client session with Tom France on Wednesday 10 June, with Michael Bickford as the secondary audience. The group agreed to strip the 'asset light' framing because Fairfax is an asset-heavy owner, and to reframe the benefit as growing the portfolio without growing the engineering headcount. The central positioning shifted to real-time NOI: rather than a periodic modelled figure, Janus would stream a proprietary multi-source NOI (operating, financial, tenant-sentiment data) so cost, risk and revenue levers are visible continuously, with OPEX reduction and a predictive-maintenance-driven retention engine as the two levers feeding valuation uplift. Concrete asset facts shaped the pitch: Fairfax Manchester is at roughly 11% occupancy, around 480 units, tracks only NOI and IRR as KPIs, carries roughly 42% of OPEX as staff cost on a fixed ~10-person team, has unconnected in-unit thermostats, and sits alone in the UK with no northern-England portfolio to magnify across. Commercially, the team accepted that Janus is currently doing technical due diligence rather than selling a phase, that Round Hill's fund is not investing, and that no UK boots on the ground are possible before Q4 and only on the back end of Singapore. The final slide was therefore rewritten so that Wednesday's objective is to discover what the client wants and on what timescale, not to close Phase 1. Unresolved: thermostat connectivity, how often the client refreshes NOI/IRR, and whether Janus actually has an NOI model that goes beyond the standard equation.

## Decisions

- [[drop-asset-light-framing-for-round-hill-fairfax-pitch]] — Drop the asset-light framing from the Round Hill / Fairfax pitch
- [[position-janus-on-real-time-noi]] — Position Janus on real-time, multi-source NOI
- [[wednesday-session-is-discovery-not-phase-one-close]] — Wednesday client session is discovery, not a Phase 1 close
- [[uk-delivery-sequenced-behind-singapore-until-q4]] — UK delivery stays sequenced behind Singapore, Q4 at the earliest

## Action items

- [ ] @andrew-soane Produce revised Round Hill / Fairfax proposal deck for the 10 June session (due: 2026-06-10)
  - Why: The deck is the artefact Round Hill Capital and Fairfax see at the 10 June session. The 5 June review produced a substantial list of structural changes that must land before then.
  - Definition of done: Revised deck circulated to Andrew Soane, Rosa Wu, Bonaventure Wong and Euclid Wong before the 10 June client session, with every agreed change applied.
  - Depends / related: Depends on dynamic-pricing example set, the real-time NOI dashboard mockup, and whatever portfolio location data can be sourced. Related to the Round Hill proposal and Roundhill Fairfax projects.
  - Owner reasoning: Andrew rebuilt the deck himself, hosted and organised the session, ran the slide-by-slide walkthrough, and repeatedly committed in the first person to making the edits ('I'll take this bit out', 'I'm just going to redo it'). Authorship is confirmed by a Fireflies-labelled Andrew Soane line before the speaker-label collapse.
  - Related existing tasks: Round Hill proposal, Roundhill Fairfax
  - Dedupe search terms: Round Hill, Fairfax, proposal deck, Tom France, revised deck
  - Evidence: Andrew Soane: "So yeah, I've rebuilt it completely because obviously some of it I've kept in the sort the."
- [ ] @andrew-soane Rework the NOI levers slide to connect levers to valuation uplift (due: 2026-06-10; owner confidence: medium)
  - Why: The NOI slide asserts two levers and a cap-rate calculation but never demonstrates that Janus causes the improvement. The group called it the weakest argument in the deck.
  - Definition of done: Revised slide shows OPEX reduction and retention engineering side by side, both feeding NOI and valuation, each with three or four concrete Janus contribution examples.
  - Depends / related: Needs the cap-rate research sources cited on the slide. Sub-item of the revised Round Hill / Fairfax deck.
  - Owner reasoning: Andrew owns the deck and was collecting every edit from the review; the change was raised by another attendee whose label cannot be trusted, so assigned_by is left null.
  - Parent task hint: Produce revised Round Hill / Fairfax proposal deck for the 10 June session
  - Related existing tasks: Round Hill / Fairfax proposal deck
  - Dedupe search terms: NOI slide, levers, valuation uplift, OPEX reduction, Fairfax deck
  - Evidence: Unidentified speaker: "these lever things we need to be, for example, will drive that Noi bucket, which will drive the valuation"
- [ ] @andrew-soane Add premium-at-renewal to the retention chart on slide 6 (due: 2026-06-10; owner confidence: medium)
  - Why: The retention model only monetises renewal rate. It omits the rent premium satisfied tenants pay at renewal and the avoided cost of turnover and relocation.
  - Definition of done: Slide 6 retention chart shows renewal uplift, renewal-stage premium and avoided turnover cost as distinct contributors.
  - Depends / related: Depends on agreeing whether the uplift is framed as avoided renewal cost or as a premium. Sub-item of the revised Round Hill / Fairfax deck.
  - Owner reasoning: Dictated into the meeting as an explicit instruction for the deck owner; Andrew is the deck owner. The requester's identity is unreliable because Fireflies collapsed the speaker labels.
  - Parent task hint: Produce revised Round Hill / Fairfax proposal deck for the 10 June session
  - Related existing tasks: Round Hill / Fairfax proposal deck
  - Dedupe search terms: slide 6, retention, renewal premium, Fairfax deck, turnover cost
  - Evidence: Unidentified speaker: "on slide 6, we need to reflect that the improvement is not just through renewals but"
- [ ] @andrew-soane Rebuild the anonymised Wonder case-study slide by hand (due: 2026-06-10; owner confidence: medium)
  - Why: The Wonder case study is strong evidence but the AI-generated slide ignored the supplied visual reference and renders it unusably, undermining the proof section.
  - Definition of done: Wonder case-study slide matches the intended reference layout and reads as a credible proof point in the revised deck.
  - Depends / related: Needs the original Wonder case-study layout, ideally as HTML rather than an image. Sub-item of the revised Round Hill / Fairfax deck.
  - Owner reasoning: First-person commitment from the deck author to redo the slide; label collapse prevents certain attribution but the context is a deck edit the author was collecting.
  - Parent task hint: Produce revised Round Hill / Fairfax proposal deck for the 10 June session
  - Related existing tasks: Wonder shopping malls, Round Hill / Fairfax proposal deck
  - Dedupe search terms: Wonder case study, anonymised, slide rebuild, Fairfax deck
  - Evidence: Unidentified speaker: "I mean I'm just going to redo it just to check this jl."
- [ ] @andrew-soane Replace the building-level portfolio map with a country-level Europe map (due: 2026-06-10; owner confidence: medium)
  - Why: The generated map shows buildings that cannot be sourced or verified. Showing invented pins to the asset owner who knows their own portfolio is a credibility risk.
  - Definition of done: Deck contains a country-level Europe coverage map with no unverifiable building-level pins.
  - Depends / related: Depends on whatever country-level asset geography can be confirmed. Sub-item of the revised Round Hill / Fairfax deck.
  - Owner reasoning: The deck author generated the current map with Claude, discovered the building list was unobtainable, and proposed the simpler country-level version himself.
  - Parent task hint: Produce revised Round Hill / Fairfax proposal deck for the 10 June session
  - Related existing tasks: Round Hill / Fairfax proposal deck
  - Dedupe search terms: Europe map, portfolio map, Fairfax deck, asset geography
  - Evidence: Unidentified speaker: "I was going to just do a map of Europe."
- [ ] @andrew-soane Rewrite the dynamic pricing slide around concrete examples (due: 2026-06-10; owner confidence: medium)
  - Why: UK law limits dynamic pricing to new lettings, so the argument only lands with specific signals Janus can price against. The platform-connection point is currently buried at the bottom of the slide.
  - Definition of done: Dynamic pricing slide has no left-hand yellow box, carries concrete pricing-signal examples, and leads with the platform-connection argument.
  - Depends / related: Blocked on the dynamic-pricing example set still owed by the team. Sub-item of the revised Round Hill / Fairfax deck.
  - Owner reasoning: Proposed in the first person by the deck author during his own slide walkthrough; the examples themselves are owed by another attendee whose label is unreliable.
  - Parent task hint: Produce revised Round Hill / Fairfax proposal deck for the 10 June session
  - Related existing tasks: Round Hill / Fairfax proposal deck
  - Dedupe search terms: dynamic pricing, pricing slide, Fairfax deck, business platform
  - Evidence: Unidentified speaker: "I would personally get rid of the box on the left hand side, the yellow box."

## 🎯 This week

- @Unidentified attendee (Fireflies label collapse) Supply the dynamic-pricing use cases for the deck, narrowed in the meeting to two: understanding why tenants leave, and linking leasing data to the pricing model so seasonality and unit-level factors feed the price.
- @Unidentified attendee (Fireflies label collapse) Mock up a real-time NOI page and a supporting breakdown dashboard so the deck can show, rather than assert, what continuously streamed NOI looks like.
- @team Prepare for and run the Round Hill / Fairfax client session with Tom France on Wednesday 10 June, treating it as discovery of the client's requirements and timescales.

## 🏔️ Long horizon

- Price the Janus platform by data latency tier — live, 10-minute, 30-minute — so the speed of information becomes a revenue lever rather than a free feature.
- Scale the Fairfax Manchester engagement from a single building into Round Hill Capital's wider European portfolio, using the first asset as the data model that proves the pattern. (owner: @bonaventure-wong; horizon: quarter)
- Accelerate UK market entry by moving part of the Singapore delivery team to the UK once the Singapore launch is done, rather than serving the UK remotely from Singapore. (owner: @bonaventure-wong; horizon: quarter)
- Build role-adaptive generative dashboards where the interface and KPIs regenerate per persona — portfolio manager, on-site building manager, owner — on top of the same connected data layer.

## Findings

- Round Hill / Fairfax track only two KPIs for the asset: NOI and IRR. Both are modelled rather than measured, and the refresh cadence is unknown.
- The Fairfax Manchester asset is at roughly 11% occupancy with around 480 units, and its renewals cycle will not begin for at least another six months, so retention modelling is necessarily hypothetical at this stage. (confidence: medium)
- Roughly 42% of the asset's operating expenditure is staff cost, carried by a roughly ten-person team whose size is set by the building rather than by occupancy — so the same team must absorb the climb from 11% to full occupancy. (confidence: medium)
- The in-unit thermostats at the Fairfax asset are not connected to any network and are controlled only locally; tenants pay their own utility bills.
- UK law prevents changing rent pricing mid-tenancy, so dynamic pricing at Fairfax can only apply to new lettings; the realistic value is avoiding stale annual pricing rather than continuous repricing. (confidence: medium)
- Fairfax's Manchester asset stands alone in the UK — there is no portfolio of several hundred northern-England buildings to magnify a rollout across — although Round Hill holds large asset bases elsewhere in Europe.
- Tom France is Round Hill's portfolio manager covering Europe rather than an engineer, and Michael Bickford is the second audience for the deck; Round Hill's fund is not investing, so Janus's present role is effectively a technical due diligence that informs whether Bickford participates. (confidence: medium)
- AI-generated slides did not reproduce the supplied visual reference — the case-study slide came back laid out completely differently despite being given a picture of the target — and the team's view was that a structured HTML source works better than an image as input. (confidence: low)

## Open questions

- What connectivity do the existing in-unit thermostats at the Fairfax asset already have — Bluetooth, Wi-Fi, or none?
- How often does Round Hill / Fairfax actually update its NOI and IRR figures?
- Does Janus have an NOI model that goes beyond the standard NOI equation, incorporating additional data streams such as public review sentiment?

## Blockers

- Janus has no UK presence and cannot economically put people on the ground before Q4, and the UK must follow the Singapore launch — so no Round Hill / Fairfax delivery can start before then regardless of client appetite. (blocks: [[round-hill-uk-poc]]; owner: @bonaventure-wong)
- Moving delivery staff from Singapore to the UK is gated on UK visa processing time; the team's read is that a business invitation letter from the host company is materially faster than the tourist route, which runs over a month. (blocks: [[round-hill-uk-poc]])

## Tool mentions

- [[claude]] — used to generate deck content including the portfolio map, and discussed as the engine for persona-specific generative dashboards
- [[jll]] — the JLL version of the deck was the source for several slides reused in the Round Hill / Fairfax rebuild

## Topics

- round-hill-capital
- fairfax-manchester
- proposal-deck
- real-time-noi
- dynamic-pricing
- tenant-retention
- uk-market-entry
- technical-due-diligence

## Related

- Project: [[round-hill-proposal]] — this session is the review of the revised Round Hill proposal deck
- Project: [[roundhill-fairfax]] — the combined Round Hill Capital / Fairfax engagement discussed throughout
- Project: [[round-hill-uk-poc]] — UK delivery gated behind Singapore and Q4 boots on the ground
- Project: [[singapore-launch]] — named as the prerequisite the UK engagement must follow
- Vendor: [[round-hill-capital]] — the prospective client; existing canonical vendor page reused rather than minting a new variant
- Vendor: [[fairfax]] — the Manchester asset and entity the proposal is written for
- Vendor: [[jll]] — prior JLL deck reused as the source of several slides
- Vendor: [[claude]] — used to build deck assets and proposed for generative dashboards
- Person: [[tom-france]] — Round Hill / Fairfax portfolio manager covering Europe and the primary audience for the deck
- Person: [[michael-bickford]] — second audience for the deck; must decide whether he participates alongside Janus
- Concept candidate: Real Time Noi — defined in the meeting as continuously streamed, multi-source NOI replacing a periodically modelled figure, and adopted as the deck's central positioning
- Concept candidate: Retention Engine — defined as the chain from predictive maintenance to tenant satisfaction to higher renewal rates and renewal-stage rent premium

## Related meetings

- follow-up: [[2026-04-20-round-hill-capital-manchester-pitch-prep]] — this session reviews the rebuilt version of the earlier Round Hill proposal deck, which the group referred to as 'the initial deck that we had'

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTBC4402QK48Z8F8BC3GFEXD)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `bonaventure-wong` is on the page, but Fireflies does not list them as a speaker.
- `euclid-wong` is on the page, but Fireflies does not list them as a speaker.
- `jdg-cr01` is on the page, but Fireflies does not list them as a speaker.
