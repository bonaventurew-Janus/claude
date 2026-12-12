---
type: source
source_type: meeting
title: "CTO Update: Data Sovereignty and Engineering Insourcing"
slug: 2026-08-04-cto-update-data-sovereignty-engineering-insourcing
created: 2026-08-04
captured_by: bonaventure-wong
attendees: [bonaventurew, jona, bonaventure-wong, jon-austin]
duration_min: 181
fireflies_id: 01KYM3GT0Q8KXJJBC5YBNMCX4J
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-14T13:45:44Z"
parser_version: 5
summary: "Bonaventure Wong and Jon Austin ran their weekly CTO update, covering four threads"
topics: [data sovereignty, cloud residency, keppel commercial structure, engineering insourcing, market sequencing, hiring and talent, bim engine, capital per market]
decisions: [design-platform-to-regulated-financial-institution-bar, enter-keppel-as-non-material-outsourcer, malaysia-next-market-from-september, raise-per-market-capital-target-above-uk-baseline]
action_items_count: 4
confidence_overall: high
original_title: CTO update
related: [2026-07-28-cto-update, 2026-08-18-cto-update, data-sovereignty]
parent_meeting: 2026-07-28-cto-update
child_meetings: [2026-08-18-cto-update]
---

# CTO Update: Data Sovereignty and Engineering Insourcing

**Date:** 2026-08-04
**Attendees:** [[bonaventurew]], [[jona]], [[bonaventure-wong]], [[jono-austin]]
**Duration:** 181 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYM3GT0Q8KXJJBC5YBNMCX4J)

---

## Summary

Bonaventure Wong and Jon Austin ran their weekly CTO update, covering four threads. First, Jon's early assessment of Henry, the recent joiner from the sister company: deep platform and AWS domain knowledge, low English proficiency, but working well in tandem with Rosa; Bonaventure asked Jon for a fuller read over the next couple of weeks and said the company would repurpose rather than exit someone over language. Second, Jon walked through a draft data-sovereignty paper that deliberately holds Janus to the standard of a regulated financial institution because model-generated insights amount to MNPI, covering sovereignty location, single vs multi-tenant, cross-border resilience and a G10 onshore/centralised matrix; Bonaventure endorsed designing for the regulated bar, framing data sovereignty and eventual data taxation as a commercial moat, while the single/multi-tenant question and legal validation of the matrix were left open. Third, Keppel: Keppel Urban Solutions cannot make a definitive call on the POC building because a different Keppel entity owns it, so the internal clarification is the current bottleneck; the agreed posture is to enter as a non-material outsourcer, downplay how core the platform is, and build toward a white-label "powered by Janus" product that Keppel drives itself. Fourth, Jon presented an incremental plan to insource engineering and QA over roughly 90 days — key hires first, then source-code management, in reasonably sized phases — which both agreed to work through at an in-person session in the week of 18 August. Bonaventure also reported Malaysia as the next market from September, the UK launch and funding closing within two weeks, a lift in per-market capital from USD 5M toward 10–20M, Steve Grey joining on 1 September to drive the BIM engine (BIM models in a day rather than 2–4 weeks), and upcoming meetings with Pinnacle (UK, 700,000 facilities) and the OUE family on the 25th.

## Decisions

- [[design-platform-to-regulated-financial-institution-bar]] — Design data sovereignty to a regulated-financial-institution standard
- [[enter-keppel-as-non-material-outsourcer]] — Enter Keppel as a non-material outsourcer on the first contract
- [[malaysia-next-market-from-september]] — Malaysia is the next market entry from September
- [[raise-per-market-capital-target-above-uk-baseline]] — Raise per-market capital target above the UK baseline

## Action items

- [ ] @jono-austin Finish edit of data sovereignty paper and share with Bonaventure
  - Why: The sovereignty paper is the guardrail document for market entry and client deployment; Bonaventure called it a key point to have before entering a market and getting that market funded.
  - Definition of done: Edited paper shared with Bonaventure, covering sovereignty location, single vs multi-tenant, cross-border resilience and the per-country onshore / cross-region / centralised matrix.
  - Depends / related: Depends on Jon's synthesis of prior CTO updates; downstream legal validation of the country matrix is still unscheduled.
  - Owner reasoning: First-person commitment: Jon wrote the paper and said he is editing it right now to share with Bonaventure.
  - Parent task hint: Data sovereignty and deployment topology workstream
  - Related existing tasks: Data sovereignty guiding principles paper
  - Dedupe search terms: data sovereignty, single tenant, multi tenant, onshore matrix, MNPI
  - Evidence: Jon Austin: I've got a, an edit of this document that I'm working on right now to share with you
- [ ] @jono-austin Give Bonaventure a technical assessment of Henry (due: 2026-08-18; raised by @bonaventure-wong)
  - Why: Henry holds scarce sister-company platform and AWS domain knowledge, but low English proficiency is a delivery risk; the CEO wants a fit judgement before the insourcing hiring plan starts.
  - Definition of done: Assessment of Henry's technical level and working effectiveness delivered to Bonaventure with a recommendation on role fit.
  - Depends / related: Depends on further sessions with Henry and Rosa. Sensitive: individual performance assessment, keep restricted.
  - Owner reasoning: Direct delegation from Bonaventure to Jon, accepted by Jon who said he can definitely give feedback over the next couple of weeks.
  - Parent task hint: Engineering team assessment and insourcing plan
  - Dedupe search terms: Henry, technical assessment, English proficiency, platform engineer, Rosa
  - Evidence: Bonaventure Wong: So through this kind of stage, I like you to kind of assess him where you would want to see someone.
- [ ] @jono-austin Return next-iteration feedback to Rosa and Henry on round-one findings
  - Why: Rosa and Henry closed short-term platform issues and sent detailed notes back; the review loop stays open until Jon responds, and they are already implementing against his input.
  - Definition of done: Next-iteration feedback delivered to Rosa and Henry on the round-one findings and closed issues.
  - Depends / related: Depends on Henry's investigation notes and the first-round review output.
  - Owner reasoning: First-person commitment, stated twice: Jon said it is on him to do the next iteration and repeated at the close that there is an action on his side to provide feedback.
  - Parent task hint: Platform review and remediation cycle
  - Related existing tasks: Platform review round one findings
  - Dedupe search terms: platform review, round one feedback, Henry, Rosa, next iteration
  - Evidence: Jon Austin: there's some action on my side to just provide some feedback on, on what they've discovered
- [ ] @bonaventure-wong Confirm mid-August in-person dates with Jon once Joyce locks the schedule (raised by @jono-austin)
  - Why: Jon is holding all bookings until dates are confirmed; the in-person session is where the sovereignty paper and engineering insourcing plan get worked through.
  - Definition of done: Dates for the week of 18 August confirmed to Jon so he can book travel.
  - Depends / related: Depends on Joyce Woo returning the locked August meeting schedule and on the UK launch and funding meetings.
  - Owner reasoning: First-person commitment by Bonaventure in response to Jon asking about mid-to-late August availability; Jon is explicitly holding his own booking until Bonaventure comes back.
  - Dedupe search terms: August in-person session, Joyce, 18 August, Jon Austin travel
  - Evidence: Bonaventure Wong: I'm waiting for Joyce to come back and lock down the meetings, then I'll work around them

## 🎯 This week

- @bonaventure-wong Meet the CEO of Pinnacle on Thursday to explore delivering Janus across their UK facilities portfolio.
- @bonaventure-wong Wrap up the UK market launch with funding in place over the next two weeks.
- @jono-austin Hold off booking anything for the mid-August trip until Bonaventure confirms the dates.
- @Bonaventure Wong and Jon Austin Run a full working session at the mid-August in-person meeting to go through the sovereignty paper and the engineering insourcing plan, and to separate short-term from long-term plans. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Target deployment topology is a global hub plus a European hub for GDPR, with case-by-case onshore exceptions for roughly five or six countries, Indonesia being the clearest carve-out. (owner: @jono-austin; horizon: year)
- Insource engineering and quality assurance from the outsourced development partner in phases - key hires first, then source-code management, then reasonably sized chunks - on an ambitious 90-day arc, building a smaller, more senior, AI-native team. (owner: @jono-austin; horizon: quarter)
- Turn the Keppel Urban Solutions arrangement into a repeatable white-label playbook where the partner runs a platform powered by Janus as its own product, then replicate it with Accor, Radisson, Four Seasons and other operators and asset managers. (owner: @bonaventure-wong; horizon: year)
- Commercialise the tooling Janus is currently building for itself within the next 12 months, on the basis that off-the-shelf products are expensive and do not do what is needed. (owner: @bonaventure-wong; horizon: year)
- Use the BIM engine as a channel play: work with architects so that every BIM model built by Janus from next year onwards is Janus-ready, with onboarding running through the Janus portal. (owner: @bonaventure-wong; horizon: year)
- Extend the certification and persona work into a buddy system that transfers Janus knowledge to Keppel employees and keeps non-Janus personnel compliant, using the internal team as the guinea pig first. (owner: @bonaventure-wong; horizon: quarter)
- Meet the OUE family CEO and board members on the 25th, part of the strategy of taking local partners and investors into each market so they carry compliance skin in the game. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- Roughly 80 percent of data residency assurance can be inherited from the cloud provider under the shared responsibility model; the remaining 20 percent - retention, deletion, disposal and data handling on contract termination - is operational assurance Janus must document and provide itself. (stated by @jono-austin)
- A Janus incident demonstrated that an AWS region assumed to be fully autonomous and redundant was not, which is a core input to the cross-border resilience section of the sovereignty paper. (stated by @jono-austin; confidence: medium)
- AWS, GCP and Azure are now effectively identical on jurisdictional data movement: none will move data to another jurisdiction without an explicit customer action, and the boundary is written into their terms of use. This was not true of Azure six or seven years ago, when a Singapore availability zone sat in Malaysia. (stated by @jono-austin)
- The platform is largely containerised, so moving between AWS, GCP and Azure is straightforward and does not require re-engineering what has already been built; on-premise remains a different and rejected proposition. (stated by @jono-austin)
- Indonesia is the clearest onshore carve-out: OJK guidance is ambiguous so the default industry position is onshore deployment, though all three major cloud providers now have a presence there. Bonaventure ruled out entering Indonesia in the next 12 months on political and investment grounds. (stated by @jono-austin; confidence: medium)
- Henry brings deep domain knowledge of the platform and AWS from years at the sister company and his written investigation notes are well thought out; the language barrier is real but he and Rosa work well together and act on discussion immediately. (stated by @jono-austin; confidence: medium)
- Steve Grey joins on 1 September, bringing ten years at Tencent and ten years at EA, and has built a BIM engine; he will also drive the front-end and multi-platform data delivery layer across desktop, tablet and mobile. (stated by @bonaventure-wong)
- The new BIM engine compresses model production from the normal two to four weeks down to about a day, which is the basis for disrupting BIM modelling on cost and speed and for using architects as a distribution channel. (stated by @bonaventure-wong; confidence: medium)
- Singapore's investment budgeting cycle locks the following year's priorities around the end of Q3 and start of Q4, so proposals that miss that window get pushed to the next cycle. (stated by @jono-austin; confidence: medium)
- Singapore is the lighthouse market because buyers and regulators there move first and the rest of the region follows; MAS-linked initiatives also have a relationship with the UK regulator, which Bonaventure wants to leverage across both markets. (stated by @bonaventure-wong; confidence: medium)
- Pinnacle operates around 700,000 UK facilities, mainly armed forces housing, and its CEO is interested in how Janus could serve that portfolio; the pitch used is capacity expansion rather than cost saving, because governments fear technology displacing jobs. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Should Janus deploy single-tenant or multi-tenant, and on what basis does that vary by market and by customer? (raised by @jono-austin)
- Does the proposed onshore / onshore-plus-cross-region / centralised country matrix hold up legally, and who validates it? (raised by @jono-austin)

## Blockers

- Keppel Urban Solutions cannot make a definitive decision on the existing POC building because a different Keppel entity legally owns it, and the internal clarification of who signs is the current bottleneck on the commercial agreement. (blocks: [[keppel-poc]])

## Tool mentions

- [[aws]] — primary cloud; region autonomy assumption and shared responsibility model discussed at length
- [[azure]] — compared on jurisdictional data handling, including a historic Singapore availability zone that sat in Malaysia
- [[gcp]] — named as an equivalent portability target for the containerised platform

## Topics

- data sovereignty
- cloud residency
- keppel commercial structure
- engineering insourcing
- market sequencing
- hiring and talent
- bim engine
- capital per market

## Related

- Vendor: [[keppel]] — commercial structure, entity ownership and outsourcer classification discussed for roughly 20 minutes
- Project: [[keppel-poc]] — POC building ownership sits with a different Keppel entity, blocking the commercial decision
- Project: [[keppel-key-account]] — target of the single-contract, white-label rollout strategy
- Vendor: [[aws]] — cloud residency, region autonomy failure and shared responsibility model
- Vendor: [[azure]] — compared on historic and current jurisdictional data handling
- Vendor: [[pinnacle]] — UK operator of ~700,000 facilities; CEO meeting scheduled for Thursday
- Vendor: [[oue]] — family CEO and board meeting scheduled for the 25th
- Person: [[henry-m]] — recent joiner from the sister company being assessed by Jon; transcript names him only as Henry
- Person: [[rosa-wu]] — working directly with Henry on platform issues and rated as an effective pairing
- Person: [[steve-grey]] — signed to join 1 September to drive the BIM engine and front-end delivery
- Person: [[joyce-woo]] — locking down the August meeting schedule that gates the in-person session
- Project: [[bim-model-engine]] — day-scale BIM production positioned as a channel play with architects
- Project: [[ai-native-infrastructure]] — containerised portability and core hub topology discussed as the deployment foundation
- Project: [[janus-uk-market-entry]] — launch and funding targeted to close within two weeks
- Project: [[certification-programme]] — persona matching and buddy system intended to transfer knowledge into Keppel
- Decision: [[no-on-premise-deployment-red-line]] — reaffirmed - on-premise ruled out again on cost grounds
- Decision: [[adopt-data-rating-as-competitive-moat]] — data rating and eventual data taxation restated as the driver for the sovereignty posture
- Decision: [[keppel-urban-solutions-single-contract-rollout]] — the single commercial agreement approach discussed further against the entity ownership problem
- Concept candidate: Data Sovereignty — central subject of the meeting; defined as location, tenancy and cross-border resilience held to a regulated-institution bar
- Concept candidate: Shared Responsibility Model — defined by Jon as the split between provider-inherited and Janus-owned data assurance

## Related meetings

- parent: [[2026-07-28-cto-update]] — Jon referred back to the prior week's discussion on assurances and to the earlier on-premise conversation as the basis for this update
- follow-up: [[2026-08-18-cto-update]] — both agreed to continue the sovereignty and insourcing discussion at an in-person session in the week of 18 August

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYM3GT0Q8KXJJBC5YBNMCX4J)
