---
type: source
source_type: meeting
title: "Steve Gray Role, Platform Strategy and Equity"
slug: 2026-07-10-steve-gray-role-platform-strategy-equity
created: 2026-07-10
captured_by: bonaventure-wong
attendees: [bonaventure-wong, theresa-wong, steve-gray]
duration_min: 82
fireflies_id: 01KWHP5ES050W2S386SPEF2E0C
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-17T10:44:12Z"
parser_version: 5
summary: "Despite the 'VC meeting' title, this was Bonaventure Wong walking prospective senior hire Steve Gray (ex-Tencent) through the whole Janus thesis, the org design around him, the role he would own, and the equity on offer"
topics: [senior hire role definition, outcome-based revenue model, keppel partnership, phg china poc, data sovereignty, physics research team, dashboard ux, pre-diluted equity]
decisions: [outcome-based-revenue-split-with-asset-owners, free-platform-access-for-whole-portfolio-onboarding, engage-asset-owners-above-the-operating-level, keppel-technology-partner-not-joint-venture, research-focus-on-physics-models-not-language, oversight-only-access-for-corporate-layer, michael-bruck-stays-outward-facing, steve-gray-owns-ui-ux-and-data-presentation-layer]
action_items_count: 2
confidence_overall: high
original_title: VC meeting with Steve Gray
related: [tencent]
---

# Steve Gray Role, Platform Strategy and Equity

**Date:** 2026-07-10
**Attendees:** [[bonaventure-wong]], [[theresa-wong]], [[steve-gray]]
**Duration:** 82 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KWHP5ES050W2S386SPEF2E0C)

---

## Summary

Despite the 'VC meeting' title, this was Bonaventure Wong walking prospective senior hire Steve Gray (ex-Tencent) through the whole Janus thesis, the org design around him, the role he would own, and the equity on offer. On the commercial side Bonaventure confirmed the outcome-based model: the asset owner keeps 70% and Janus takes 30%, with a cost-recovery fee of roughly $10,000 per month per ~40-floor building, plus a free-platform offer conditional on the client onboarding their entire portfolio (with a penalty otherwise) because breadth of IoT data is the real prize. He set a go-to-market rule that nobody approaches Keppel, Wonder or PHG at the operating level, where Janus gets priced as a vendor, and that the Keppel relationship is a technology partnership rather than a joint venture, with the live 40-floor Singapore building (10 floors occupied) as the test lab and a possible 'Keppel Urban Solution powered by' white label. Org-wise, new CTO John Austin (25 years AWS, 10 years Standard Chartered) owns internal infrastructure, data integrity and bank-level security and data sovereignty; Chief AI Officer Ahmed builds a best-in-class physics research team via the Lee Dung / IEEE network, explicitly not touching language models; Michael Bruck stays outward-facing rather than taking an internal technology officer role. Steve was asked to own the UI/UX and data-presentation layer — the persona-driven dynamic dashboard generation he had already prototyped — starting remote and moving on-site as soon as possible, and he committed to cross-dissolving off his current project to full time over the next few weeks; Bonaventure returns to Dubai next week to settle terms with Theresa Wong, with an August start in view. Steve contributed two technical constraints from Tencent: on-prem/own-server inference can cut cost and cloud exposure, and data residency requires partitioning plus in-territory processing, since processing data abroad de-localizes it. Left unresolved: whether development is pooled or split between internal use and product, how complexity-based pricing (data streams to GPU/CPU cost) should work, and the wording for the 'audit grade' data guarantee.

## Decisions

- [[outcome-based-revenue-split-with-asset-owners]] — Price asset-owner platform work as a 70/30 outcome share plus cost recovery
- [[free-platform-access-for-whole-portfolio-onboarding]] — Offer the platform free in exchange for whole-portfolio onboarding
- [[engage-asset-owners-above-the-operating-level]] — Stop approaching asset owners at the operating level
- [[keppel-technology-partner-not-joint-venture]] — Structure Keppel as a technology partnership, not a joint venture
- [[research-focus-on-physics-models-not-language]] — Keep research on physics models and consume language models from others
- [[oversight-only-access-for-corporate-layer]] — Corporate and investment viewers get oversight, not operating control
- [[michael-bruck-stays-outward-facing]] — Keep Michael Bruck outward-facing rather than internal technology officer
- [[steve-gray-owns-ui-ux-and-data-presentation-layer]] — Give Steve Gray the UI/UX and data-presentation layer

## Action items

- [ ] @bonaventure-wong Settle Steve Gray's role terms and start timing with Theresa Wong in Dubai (due: 2026-07-17)
  - Why: Steve Gray can transition to full time within a few weeks, but role scope, remuneration and equity are unconfirmed. The August start discussed in the call is gated on Bonaventure agreeing terms with Theresa.
  - Definition of done: Terms, equity treatment and start date agreed with Theresa Wong and confirmed back to Steve Gray.
  - Depends / related: Depends on Theresa Wong (HR), the Dubai trip the week of 13 July 2026, and the pre-diluted equity structure Bonaventure presented on the call.
  - Owner reasoning: First-person commitment by Bonaventure in the same sentence that names the counterparty (Theresa) and the trip; Theresa Wong was on the invite as the HR-side owner of the offer.
  - Parent task hint: Steve Gray senior hire
  - Dedupe search terms: Steve Gray, Theresa Wong, offer terms, equity, start date
  - Evidence: Bonaventure Wong: Steve, I'm back to Dubai next week and I'll talk to Theresa.
- [ ] @Steve Gray Transition Steve Gray off current project to full-time Janus work (raised by @bonaventure-wong)
  - Why: Steve Gray's current project is in a planning gap, which he described as the best available window to move across. Janus needs a front-end owner for the Singapore lab building and the Keppel work.
  - Definition of done: Steve Gray is released from his prior project and working full time on Janus, remote initially.
  - Depends / related: Depends on his current employer handover and on Bonaventure and Theresa Wong confirming terms. External owner, so no Monday assignee yet.
  - Owner reasoning: First-person commitment by Steve Gray; assignee_slug is null because he is an external prospective hire with no internal account yet.
  - Parent task hint: Steve Gray senior hire
  - Dedupe search terms: Steve Gray, full time transition, onboarding, remote start
  - Evidence: Steve Gray: I can be full time working with you guys.

## 🎯 This week

- @bonaventure-wong Reconnect with Steve Gray next week after the Dubai trip to confirm role timing.
- @Steve Gray Begin shifting time onto Janus work immediately while the current project is still in planning. (raised by @steve-gray)

## 🏔️ Long horizon

- Use the Singapore live building as the testing lab to harden features before they go to market with Keppel. (owner: @bonaventure-wong; horizon: quarter)
- Take Steve Gray on customer site visits to gather front-end requirements, then roll out in Singapore, the only live market today, with an August-ish start in view. (owner: @bonaventure-wong; horizon: weeks)
- Position Janus tech as the mechanism that lifts PHG's AUM from $50bn toward $200bn, and as part of what the next buyer of a portfolio company acquires. (owner: @bonaventure-wong; horizon: year)
- Build a best-in-class physics research team under Chief AI Officer Ahmed, recruiting through the Lee Dung / IEEE board network to attract younger researchers who want to work with recognised names. (owner: @ahmed; horizon: quarter)
- Build the 'Uber of engineers' marketplace, embedding a bespoke AI-generated learning path per person plus gamified certification tiers, eventually selling certification delivery to third parties such as airlines. (owner: @emma-mccall; horizon: year)
- Stand up a separate outward-facing business unit selling Janus's own infrastructure, latency, agent and build services, and consultancy to clients, growing revenue without growing headcount. (owner: @michael-bruck)
- Expand to 20-40 country markets at roughly $50m revenue each, targeting $2bn+ global ARR against AI multiples of 10-30x. (owner: @bonaventure-wong; horizon: year)
- Require every department head to run their own proof project rather than waiting for central direction. (owner: @bonaventure-wong; horizon: quarter)
- Extend the model beyond offices into critical infrastructure and high-footfall assets — hospitals, theme parks, data centres, airports — with Universal Studios Singapore already in discussion. (owner: @bonaventure-wong)

## Findings

- PHG (Pacific Alliance Group) is a roughly $50bn private-equity real estate and hedge-fund group that, under two years ago, acquired an asset-light management company running over 500 shopping malls, with two UAE sovereign funds as LPs; a Janus POC is live in Beijing. (stated by @bonaventure-wong)
- Keppel runs only about five people on AI against roughly $400bn of AUM, which is why the pitch lands as 'we are your extra hand as a platform, not extra headcount'. (stated by @bonaventure-wong)
- Trading platform fees for whole-portfolio data access is the real deal shape: Janus would rather take a minority outcome share and free usage in exchange for every building's IoT data, because breadth across offices, hospitals and airports is what the models learn from and what nobody can reproduce. (stated by @bonaventure-wong)
- The investment layer does not want engineering detail — it only asks whether something saved or cost money — so the same dataset must be served as different tiers and viewpoints from operator up to investor. (stated by @bonaventure-wong)
- Private equity in China is currently framing AI as a cost-and-headcount squeeze on portfolio companies rather than value creation, and Bonaventure expects them to pass through that stage before they want the higher-value use. (stated by @bonaventure-wong; confidence: medium)
- China now permits data to flow out of the country after it has been vetted, which makes a China-asset, Singapore-contract structure workable; data sovereignty sits with the CTO and legal. (stated by @bonaventure-wong; confidence: medium)
- From Tencent, Steve Gray reports that data residency is not just about storage: everything must be partitioned per territory and the processing must also be distributed there, because processing data on a server in another country de-localizes it. (stated by @steve-gray)
- Running models on own servers is a practical answer to both cost and cloud-exposure concerns — many of these AI systems do not need to be pushed to the cloud at all. (stated by @steve-gray; confidence: medium)
- Steve Gray had already built a prototype that generated a synthetic building dataset and produced dashboards tailored to a declared persona — apartment manager, investor, tenant — converging independently on the direction Janus demoed. (stated by @steve-gray)
- The off-the-shelf BIM product demoed is data-dense but not informative: it browses well if you already know what you are doing, does not drive new insight, cannot navigate back out, and showed an unacknowledged anomaly standing at 106 days. (stated by @steve-gray)
- The real competitive set is Tencent, Alibaba and similar AI platforms rather than Honeywell or BMS vendors, and Janus's differentiation is physics-based models plus a data history that would be next to impossible to reproduce. (stated by @bonaventure-wong)
- Bonaventure has pre-diluted the investor equity: he re-injects the tech stack and models into each new market as his own contribution, an investor takes 10% of that market entity for $5-10m, and that stake rolls up to an economically equivalent holdco position even as the group grows. (stated by @bonaventure-wong)
- Running many Claude sessions plus Cowork burned through Bonaventure's token budget in one go, which he flagged as a cash-flow problem for a startup; Steve's counter was that vendors should brag about not burning tokens rather than about how many they give away. (stated by @steve-gray; confidence: medium)
- Professional adult learning fails when delivered as night school; training has to be delivered in-context on the job, and Steve added that context-sensitive help only works if it avoids re-teaching what the user already knows. (stated by @bonaventure-wong)
- Janus currently has one live market, Singapore, and the lab building there is brand new with only about 10 of 40 floors occupied. (stated by @bonaventure-wong)

## Open questions

- Should development be pooled into one team, or split into a separate internal-usage team and a product team? (raised by @bonaventure-wong)
- How should platform pricing scale with dashboard complexity — should the number of data streams, and the GPU/CPU cost it implies, be the billing basis? (raised by @bonaventure-wong)
- What should Janus call its data-integrity guarantee — is 'audit grade' the right term for client-facing and contractual use? (raised by @bonaventure-wong)

## Tool mentions

- [[keppel]] — primary partnership target, pitched as technology partner over a $400bn portfolio
- [[wonder]] — second asset-owner account being pitched the extra-hand platform model
- [[pacific-alliance-group]] — $50bn PE real estate GP behind the Beijing POC and the 500-mall asset-light manager
- [[tencent]] — Steve Gray's data-residency experience, and named as a real competitor
- [[alibaba]] — named as a competitor clients are also talking to
- [[honeywell]] — explicitly ruled out as the real competitive set
- [[aws]] — cost basis for the per-building recovery fee, and the CTO's 25-year background
- [[claude]] — heavy parallel usage exhausted Bonaventure's token budget
- [[cowork]] — no-code agent tool tried and rejected for burning tokens without useful output
- [[chatgpt]] — contrasted as unsuitable for critical-infrastructure engineering advice because it is not physics-based
- [[bloomberg]] — UI benchmark for the ingested-API dashboard Bonaventure demoed
- [[bcg]] — incumbent consulting spend on modelling and reporting that Janus intends to displace
- [[universal-studios]] — Singapore theme park in discussion; interesting data, low revenue

## Topics

- senior hire role definition
- outcome-based revenue model
- keppel partnership
- phg china poc
- data sovereignty
- physics research team
- dashboard ux
- pre-diluted equity

## Related

- Vendor: [[keppel]] — main partnership target; technology-partner structure and Singapore lab building discussed at length
- Vendor: [[pacific-alliance-group]] — Shanghai/Beijing PE relationship and 500-mall asset-light manager discussed as the flagship account
- Vendor: [[wonder]] — second asset owner being pitched the same outcome-based platform model
- Vendor: [[tencent]] — Steve Gray's former employer, source of the data-residency lesson, and named competitor
- Vendor: [[universal-studios]] — Singapore theme park in active discussion as a non-office asset class
- Person: [[john-austin]] — new CTO, ex-AWS 25 years and Standard Chartered 10 years; owns infrastructure, security and data sovereignty
- Person: [[ahmed]] — Chief AI Officer named as owner of the physics research team; only the first name was given in the transcript
- Person: [[lee-dung]] — ex-Citadel and Microsoft, IEEE board connection used to recruit the research team
- Person: [[michael-bruck]] — considered for an expanded internal technology role but kept outward-facing to sell services
- Person: [[emma-mccall]] — referred to as head of certification and training, briefed on the bespoke education path; identified by roster role, not named in the transcript
- Concept candidate: Outcome Based Revenue Model — the 70/30 share plus cost-recovery fee that replaces vendor pricing for asset owners
- Concept candidate: Audit Grade Data — working term for the guarantee that data comes provably from the named sensor in the named asset
- Concept candidate: Uber Of Engineers — marketplace plus embedded certification product for field engineering professionals
- Concept candidate: Pre Diluted Equity Structure — per-market equity mechanism explained to Steve Gray as the basis of his offer
- Concept candidate: Digital Twin — every connected building needs a digital twin; older assets without BIM schematics are excluded from scope

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KWHP5ES050W2S386SPEF2E0C)
