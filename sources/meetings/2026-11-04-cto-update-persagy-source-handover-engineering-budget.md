---
type: source
source_type: meeting
title: "CTO Update: Persagy Source Handover and Engineering Budget — 4 Nov 2026"
slug: 2026-11-04-cto-update-persagy-source-handover-engineering-budget
created: 2026-11-04
recorded_at: "2026-11-04T12:30:00Z"
captured_by: bonaventure-wong
attendees: [jon-austin, jdg-cr02]
duration_min: 71
fireflies_id: 01M6FSD5BSHZHBMZZXDR9SN8TV
alternate_fireflies_ids: [01M6K9MWJ0KW0AWBDCS9CQKRRF]
fireflies_url: "https://app.fireflies.ai/view/01M6FSD5BSHZHBMZZXDR9SN8TV"
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-05T08:20:51Z"
parser_version: 6
page_layout: 5
summary: "Jon Austin has a pathway agreed with Rosa Wu, Euclid Wong, Henry and Andrey Timokhov to move code ownership into the janusd.com entity and, more importantly, to rebuild the Persagy platform from source rather than deploy the compiled Docker images Persagy has always supplied"
topics: [persagy transition, build pipeline, engineering insourcing, budget and headcount, oue ihg, poc payments, uk rollout, europe fundraising]
decisions: [rebuild-persagy-platform-from-source-under-janusd, joyce-woo-owns-the-oue-client-relationship, charge-recurring-poc-fees-to-a-client-credit-card, fold-engineering-headcount-into-the-finance-budget, raise-for-europe-in-stages-not-london-alone]
action_items_count: 6
confidence_overall: high
original_title: CTO update
related: [2026-11-03-oue-discussion, 2026-11-02-jll-janus-digital, 2026-11-02-cto-update, persagy]
parent_meeting: 2026-11-03-oue-discussion
child_meetings: [2026-11-02-cto-update]
people_review: clear
speaker_resolution: labelled
people_binding_sha: eb189a0598b1613a
digest_body_sha: 17aa147b97a33885
---

# CTO Update: Persagy Source Handover and Engineering Budget — 4 Nov 2026

**Source:** Fireflies recording, 71 minutes, with [[jono-austin|Jon Austin]] and [[jdg-cr02|jdg-cr02 DXB Office]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Jon Austin has a pathway agreed with Rosa Wu, Euclid Wong, Henry and Andrey Timokhov to move code ownership into the janusd.com entity and, more importantly, to rebuild the Persagy platform from source rather than deploy the compiled Docker images Persagy has always supplied. He expects it working in a week or two. The first step is moving GitHub organisation management under the company and tightening its permissive defaults, which Jon will brief Andrey on; Henry turns out to have built much of the Persagy-side DevOps and can debug it. The same pipeline can then push to the UK as well as Singapore, which Jon says removes the dependency on Persagy for the UK rollout, with roughly two more vendor releases expected in November, December and possibly January. jdg-cr02@janusd.com accepted the approach and will position it externally as decoupling, compliance and auditability rather than a gap in vendor source.

What stays open is where the insourced engineering team sits and what it costs. Thailand leads but was not decided; Jon and Michael Bruck have done banding and salary work for local and foreign hires, and Jon will run the headcount through Ann Greed's next-year budget rather than arrive with a separate million-dollar ask, while Bonaventure holds a tax-substance constraint and a line-by-line milestone review. Commercially, the 12 November OUE and IHG session will be introductions led by ESG and a Singapore green-refinancing angle, with Joyce Woo as client owner and technical-to-technical channels underneath to avoid bottlenecking through Isaac; recurring POC fees will be charged to a client credit card monthly, with the gateway still open between Airwallex and Stripe; and Richard Livingston's £50 million proposal has turned the London raise into a staged Europe round.

## Decisions and directions

- **Take the Persagy source code and rebuild it in-house instead of deploying supplied binaries.** Code ownership moves into the janusd.com entity and the platform is compiled from source in GitHub and pushed to the environment, replacing the compiled Docker images Persagy has supplied until now. See rebuild-persagy-platform-from-source-under-janusd.
- **Joyce Woo is the point person and owner for the OUE client, with technical-to-technical channels….** Joyce Woo remains responsible for the OUE relationship and all client matters, while technical teams on both sides talk to each other directly so that Janus is not bottlenecked through the client's single contact. See joyce-woo-owns-the-oue-client-relationship.
- **Charge the recurring POC fee to a client credit card every month rather than invoice it.** The monthly platform and POC fee is deducted from a client credit card each month, and that is stated as a requirement of the engagement. Not fully settled: the payment gateway behind the card charge is unresolved: Airwallex is preferred short term but holds no bank licence, and Stripe was raised as the fallback with heavy onboarding. See charge-recurring-poc-fees-to-a-client-credit-card.
- **Put the engineering insourcing headcount inside the finance budget rather than raise it separately.** Jon Austin will walk the engineering headcount through with Ann Greed so it is incorporated into the budget she is firming up for next year, instead of landing on Bonaventure as a separate ask afterwards. Not fully settled: the underlying headcount and location are themselves undecided, so what goes into the budget depends on the Thailand question being settled first. See fold-engineering-headcount-into-the-finance-budget.
- **Reframe the London raise as a staged Europe-wide round.** After Richard Livingston proposed investing fifty million pounds for the whole of Europe, the raise has been changed from a London round to a regional one, to be taken in stages rather than in one tranche. Not fully settled: bonaventure has not yet reviewed the numbers and the staging is still his own intention rather than an agreed structure. See raise-for-europe-in-stages-not-london-alone.

## Action items

### This week

- [ ] **Brief Andrey Timokhov on moving GitHub organisation management under janusd.com.** Owner: [[jono-austin|Jon Austin]].
  - Why: The GitHub organisation has to sit under janusd.com before the team can compile Persagy source in-house and deploy it. Jon identified this as one of the first steps in the handover.
  - Definition of done: Andrey Timokhov has received the brief and confirmed the scope of the GitHub organisation move and access tightening.
  - Depends / related: Depends on Andrey Timokhov (IT Ops) and on the Persagy code-ownership transfer; part of the source-to-deploy pipeline work agreed with Rosa Wu, Euclid Wong and Henry.
  - Owner reasoning: First-person commitment by Jon in the same breath as describing the first step of the pipeline work.
  - Parent task: Persagy source-to-deploy pipeline under janusd.com
  - Related existing tasks: Persagy to Janus platform transition, GitHub access management
  - Search terms: github organisation, andrey, code ownership, janusd.com entity
  - Evidence: Jon Austin: Yeah, I'll brief Andre on what needs to be done.
- [ ] **Walk the engineering insourcing headcount through with Ann Greed for next year's budget.** Owner: [[jono-austin|Jon Austin]].
  - Why: Ann Greed is firming up money and planning for next year. Jon does not want to follow her budget with a separate million-dollar engineering ask, so the headcount has to be inside her submission.
  - Definition of done: Engineering headcount and cost lines incorporated into the next-year finance budget before it reaches the CEO.
  - Depends / related: Depends on Ann Greed (Finance) and Michael Bruck, and on where the engineering base will sit. Bonaventure reviews the budget line by line on a milestone basis.
  - Owner reasoning: First-person commitment by Jon; he states he is waiting to go through it with Ann before anything reaches Bonaventure.
  - Parent task: Move platform development in-house
  - Related existing tasks: Company budget forecast, Janus Digital hiring plan
  - Search terms: engineering headcount, ann greed, next year budget, insourcing
  - Evidence: Jon Austin: And then I come in with like an additional, you know, million dollar ask or whatever it is.
- [ ] **Email Bonaventure the IT personal mobile billing case for a decision.** Owner: [[jono-austin|Jon Austin]]. Raised by [[jdg-cr02|jdg-cr02 DXB Office]].
  - Why: Finance pushed back on Janus covering a monthly personal mobile bill because the account is not in the company's name. The item has been unresolved across two CTO updates.
  - Definition of done: Email sent to Bonaventure and a yes or no returned.
  - Depends / related: Depends on Ann Greed's cost position and jdg-cr02@janusd.com's decision.
  - Owner reasoning: Jon proposes dropping Bonaventure an email and accepts the task in the same exchange; Bonaventure confirms he had already agreed to it previously.
  - Related existing tasks: IT Ops expense policy
  - Search terms: mobile billing, personal phone account, expense approval, IT ops
  - Evidence: Jon Austin: Janice was going to cover the IT Personal mobile billing
- [ ] **Follow up the AMD and Google Cloud leads from the Sydney AWS alumni lunch.** Owner: [[jono-austin|Jon Austin]].
  - Why: Two leads from the Sydney AWS alumni lunch: the APAC head of cloud sales at AMD, who flagged applicable programmes, and a senior Google Cloud account manager who is well connected in Australia.
  - Definition of done: Both contacted and the applicable partner programmes or introductions identified.
  - Depends / related: Relates to cloud cost and partner benefits for the platform; no internal dependency.
  - Owner reasoning: First-person commitment by Jon; both contacts are his own relationships from the alumni lunch.
  - Search terms: amd cloud sales, google cloud account manager, partner programme, sydney alumni lunch
  - Evidence: Jon Austin: But he said look, there's a whole bunch of programmes that might be applicable for you.
- [ ] **Review the numbers for a staged Europe raise after the fifty million pound proposal.** Owner: [[jdg-cr02|jdg-cr02 DXB Office]] (not certain).
  - Why: Richard Livingston proposed investing fifty million pounds for the whole of Europe, which turns a London raise into a regional one. Timing into each market, not the pipeline, is the constraint.
  - Definition of done: Staged round structure and sizing agreed and matched to the regional entry plan.
  - Depends / related: Depends on Richard Livingston's proposal, European pipeline timing, and parallel conversations in Korea, Japan and with a Bangkok Bank family contact.
  - Owner reasoning: First-person commitment from the CEO, but the speaker binding rests on the room account rather than a named Fireflies label.
  - Parent task: Janus fundraising
  - Related existing tasks: Janus fundraising, Capital raising, UK market entry
  - Search terms: europe raise, richard livingston, staged rounds, fifty million
  - Evidence: jdg-cr02 DXB Office: So now the reason why is that Richard actually proposed to invest £50 million for the whole of Europe.
- **Finish the code-ownership and build-pipeline move.** Jon expects the source-to-deploy route under janusd.com working within a week or two, with Rosa Wu, Euclid Wong, Henry and Andrey Timokhov on the pathway agreed today. Owner: [[jono-austin|Jon Austin]].
- **Close the three Singapore POCs on the table.** Bonaventure will take stock next week of the three POCs in play and push to convert them. Owner: [[jdg-cr02|jdg-cr02 DXB Office]].
- **Open technical-to-technical channels on the OUE side.** Set up direct counterpart contacts so delivery is not bottlenecked through the client's single contact, with Joyce Woo still owning the relationship. Owner: not confirmed. Raised by [[jdg-cr02|jdg-cr02 DXB Office]].
- **Qualify the prospective advisory board member.** Bonaventure has invited a US-based contact onto his advisory board and wants Michael Bruck and Jon to assess the fit. Owner: Michael Bruck and Jon Austin. Raised by [[jdg-cr02|jdg-cr02 DXB Office]].

### Longer horizon

- **Move platform development in-house.** Build an internal engineering capability to replace Persagy delivery, starting from roughly two more vendor releases in November, December and possibly January. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Stand up an offshore engineering base, Thailand first.** A small group of top-percentile engineers rather than volume hiring, with tax substance checked before scaling. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Enter the UK cleanly on the same pipeline.** Builds push to the UK as well as Singapore, which removes the dependency on Persagy for the UK rollout and tests Janus's data solidity. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Reach breakeven on paid POCs.** Around ten paying POCs would cover the cost base, provided the certification programme performs and headcount does not have to grow to compensate. Owner: [[jdg-cr02|jdg-cr02 DXB Office]]. Horizon: year.
- **IHG as the platform-level prize.** Winning IHG would give Janus a global brand's platform to roll out, which is why the OUE engagement is being handled without taking sides. Owner: [[joyce-woo|Joyce Woo]]. Horizon: year.
- **Prime Radiant becomes the product.** Bonaventure frames it as the vision that Janus has now built a product around, with the next stage still to be defined. Owner: [[jdg-cr02|jdg-cr02 DXB Office]].

## Blockers

- The move of development in-house cannot progress past the pipeline work until Ann Greed, Jon Austin and Michael Bruck bring Bonaventure a costed budget for it. Blocks [[persagy-janus-transition]]. Owner: [[jono-austin|Jon Austin]].
- Singapore POC ownership still sits with Bonaventure rather than with Joyce Woo, which he names as the reason the work needs chasing. Blocks [[singapore-poc-programme]]. Owner: [[joyce-woo|Joyce Woo]].

## Findings

- **Persagy only ever shipped compiled images.** The vendor supplied Docker binaries, never a reproducible build, so nothing Janus runs today can be traced back to source. (Jon Austin)
- **Henry built the Persagy-side DevOps.** The pipeline knowledge Janus needs to debug the handover is already inside the team, which Jon only discovered today. (Jon Austin)
- **The hotel asset is co-owned and ESG-driven.** It is not only OUE, and the investment driver was ESG rather than operational savings. (jdg-cr02 DXB Office, not certain)
- **The brand holds the mandate, the owner holds the budget.** IHG runs the sustainability initiative but has to go to the asset owner for money. (jdg-cr02 DXB Office)
- **Green refinancing is the owner-facing hook.** A green refinancing in Singapore would change the asset owner's numbers, which is a stronger lever than savings alone. (jdg-cr02 DXB Office, not certain)
- **JLL sees Janus as a partner, not a threat.** Its head of AI said he had not seen anything like this, and JLL is twenty years into a multi-decade occupier contract. (jdg-cr02 DXB Office, not certain)
- **Large corporates pay far beyond terms.** 90-day terms routinely stretch to six months, and Jon's previous firm carried over 650k USD owed by one bank client. (Jon Austin)
- **Airwallex is not a licensed bank.** It is a payment or e-money issuer with no insurance protecting balances, so funds should not be concentrated there. (jdg-cr02 DXB Office, not certain)
- **Ten paid POCs cover the cost base.** Bonaventure's arithmetic is that ten of them break the company even, unless certification underperforms and headcount has to grow. (jdg-cr02 DXB Office, not certain)
- **The Singapore commercial candidate is an operator, not a salesperson.** He ran the P&L across 62 properties at Mapletree and diagnosed the FM pain himself. (jdg-cr02 DXB Office, not certain)

## Open questions

- Which payment provider should Janus use to take recurring client card payments, given that Airwallex is a payment or e-money issuer rather than a licensed bank? (jdg-cr02 DXB Office)
- Where should Janus base its insourced engineering team, and what headcount and budget does it need? (jdg-cr02 DXB Office)
- Does moving development to an offshore engineering base conflict with the group's tax substance requirements? (jdg-cr02 DXB Office)

## Context

- **Persagy code handover.** The agreed shape is a source-to-deploy pipeline owned by janusd.com rather than vendor binaries, with Jon expecting it working in a week or two and the same pipeline later pushing to the UK.
- **Engineering insourcing budget.** Not decided. Thailand leads as the first location, and the headcount goes into Ann Greed's next-year budget before it reaches Bonaventure as a milestone-based line-by-line review.
- **OUE and IHG roundtable.** The 12 November session is introductions, not a working discussion, led by ESG and the green-refinancing angle, with Joyce Woo as client owner and technical-to-technical channels underneath.
- **POC payments.** Recurring fees go on a client credit card charged monthly; the gateway is still open, with Airwallex preferred short term despite not holding a bank licence.
- **Europe raise.** Richard Livingston's £50 million proposal moved the London raise into a staged regional round; Bonaventure will check the numbers, with Korea, Japan and a Bangkok Bank family contact in parallel.
- **Singapore team trip.** Shelved to next year because December is dead in Singapore; three POCs are on the table next week and Jon now has his passport back.
- **Should Janus keep deploying Persagy's compiled binaries, or take the source and rebuild it itself?**
  - Jon Austin: Taking compiled images from a trusted third party is workable but not auditable, because nobody ever sees the source that became the executable. The right move, and the right moment for it, is to take the source, compile it in-house, hold it in GitHub and push it to the environment, so a janusd.com engineer can eventually ship a fix through the same pipeline. (28:15, 29:36, 30:16, 31:27)
  - jdg-cr02 DXB Office: First questioned why Janus did not simply take the source code, then accepted that some of what Persagy supplied has to be taken as given because of its size. His concern settled on positioning: the story is that Janus did the work to clean everything out, decoupled, made it compliant and market-ready, and that anyone walking in can assess it. (29:13, 30:33, 30:59, 31:10)
  - Agreed: Rebuild from source under janusd.com. Jon's auditability argument carried; Bonaventure accepted it and shifted to how the change is described externally, framing it as a clean decoupling that any outsider can assess rather than as a gap in what Persagy handed over.
- **Where should the insourced engineering team be based and how should it be staffed?**
  - Jon Austin: Start somewhere and start small: Thailand directionally, with banding and salary work already done with Michael Bruck for local and foreign hires. He wants a small group of highly talented people around the 80th percentile who outperform, judged on outcome rather than headcount, and estimates roughly two to three times leverage against the current cost base. He prefers to go from one to two incrementally and have the tax conversation when scaling from two to ten. (42:55, 43:10, 44:29, 45:33, 46:33)
  - jdg-cr02 DXB Office: Comfortable outsourcing a lot provided it does not violate the group's tax substance, but wants the money spent on top talent, PhD-level now rather than the old hundred-programmer model, because that capability is what Janus sells. He is uneasy about managing people thousands of miles away, notes the company is burning cash because it cannot get people locally, and wants a team settled before costs commit. (34:13, 34:20, 35:14, 43:56, 44:48, 45:06)
  - Not settled: Thailand is the directional leader but Bonaventure deliberately left time for everyone to think about it, and it depends on the budget review with Ann Greed and on the group's tax-substance position for outsourced work.
- **How should recurring POC and platform fees be collected from large corporate clients?**
  - jdg-cr02 DXB Office: Large owners will not pay in real time, quarterly at best, so the monthly fee must sit on a credit card and be deducted automatically; that is the one commercial requirement. He likes Airwallex but notes it is an e-money issuer without a bank licence and carries no insurance if it fails, so funds should not all sit in one place. (49:25, 49:35, 50:27, 50:39)
  - Jon Austin: Agrees card is the way: with SaaS and cloud now normal, enterprises have an internal solution for it and will accept it as long as they are given a spend ceiling. Stripe is the default alternative but brings a lot of onboarding, so short term Airwallex is probably the route. He has seen invoice terms of 90 days stretch to six months and a previous firm left carrying over 650k USD of receivables. (49:15, 49:40, 49:52, 50:50, 51:15, 52:00)
  - Not settled: Monthly credit-card billing is agreed as the requirement; the gateway is not decided. Airwallex is preferred short term but is not a licensed bank, Stripe is the fallback with heavy onboarding, and Bonaventure wants exposure spread rather than concentrated.

## Fact-check

Not checked: this meeting is private.

## External / other-department follow-ups

- [ ] **Set company-level GitHub defaults and tighten access management.** Owner: [[andrey-timokhov|Andrey Timokhov]] (not certain). Raised by [[jono-austin|Jon Austin]].
  - Why: GitHub is open and permissive by default. With source code and the build pipeline moving in-house, organisation defaults and access have to be tightened before the pipeline carries production artefacts.
  - Definition of done: Company-level GitHub defaults applied and access management restricted to named roles, reviewed by Jon Austin.
  - Depends / related: Depends on Jon Austin's brief and on the GitHub organisation sitting under janusd.com.
  - Owner reasoning: Jon says he will brief Andrey on what needs to be done and that the work is moving GitHub management and tightening access; the execution sits with IT Ops rather than with Jon, but Andrey was not in the room to accept it.
  - Parent task: Persagy source-to-deploy pipeline under janusd.com
  - Related existing tasks: GitHub access management, Persagy to Janus platform transition
  - Search terms: github defaults, access management, organisation permissions, andrey
  - Evidence: Jon Austin: GitHub is actually quite open and permissive by default.

## Topics

- persagy transition
- build pipeline
- engineering insourcing
- budget and headcount
- oue ihg
- poc payments
- uk rollout
- europe fundraising

## Related

- Project: [[persagy-janus-transition]] — the code ownership and build pipeline move is the core subject of the meeting
- Project: [[p-to-j-transition]] — the wider Persagy-to-Janus transition this handover sits inside
- Project: [[uk-market-entry]] — the pipeline is intended to push builds to the UK as well as Singapore
- Project: [[singapore-poc-programme]] — three POCs on the table next week and the move to client-paid POCs
- Project: [[janus-fundraising]] — the London raise reframed as a staged Europe round
- Project: [[singapore-engineering-hire]] — the Singapore commercial candidate out of Mapletree and the Singapore team rotation plan
- Project: [[prime-radiant]] — Bonaventure named it as the vision Janus has now built a product around
- Vendor: [[persagy]] — outgoing platform vendor with roughly two releases left
- Vendor: [[github]] — the source control and pipeline platform being brought under janusd.com
- Vendor: [[oue]] — the client behind the 12 November roundtable
- Vendor: [[ihg]] — the brand-level prize sitting behind the OUE engagement
- Vendor: [[jll]] — its head of AI validated the platform and framed the relationship as collaborative
- Vendor: [[airwallex]] — preferred short-term payment route, discussed at length for its licence status
- Vendor: [[stripe]] — named as the fallback payment gateway
- Vendor: [[mapletree]] — the Singapore commercial candidate's previous employer
- Vendor: [[procter-and-gamble]] — cited as the occupier on the long-running JLL contract
- Vendor: [[aws]] — the Sydney alumni lunch that produced two partner leads
- Vendor: [[google-cloud]] — account manager met at the alumni lunch
- Person: [[ann-greed]] — owns next year's budget and pushed back on the personal mobile billing
- Person: [[michael-bruck]] — worked with Jon on banding and salaries and is named for the budget and the advisory board contact
- Person: [[rosa-wu]] — on the code ownership pathway agreed that day and named as better used on innovation work
- Person: [[euclid-wong]] — on the code ownership pathway agreed that day
- Person: [[andrey-timokhov]] — to be briefed on the GitHub organisation move and access tightening
- Person: [[joyce-woo]] — named as the point person and owner for the OUE client
- Person: [[henry-m]] — built much of the Persagy-side DevOps and pipeline work and will help debug the handover
- Person: [[richard-livingston]] — proposed investing fifty million pounds across Europe

## Related meetings

- parent: [[2026-11-03-oue-discussion]] — Bonaventure opens by reporting back on the OUE conversation and the roundtable it set up for the 12th
- related: [[2026-11-02-jll-janus-digital]] — Bonaventure reports on the JLL session Jon missed, including the head of AI's reaction and the Procter & Gamble contract
- follow-up: [[2026-11-02-cto-update]] — Jon refers back to the IT personal mobile billing item that pinged back and forth since the last time they spoke

## Tool mentions

- [[github]] — the source-to-deploy pipeline and organisation management move under janusd.com
- [[persagy]] — the outgoing platform vendor whose compiled images are being replaced by in-house source builds
- [[airwallex]] — preferred short-term route for monthly client card billing despite holding no bank licence
- [[stripe]] — named as the default alternative payment gateway, with heavy onboarding
- [[aws]] — alumni lunch in Sydney that produced two partner leads
- amd — APAC head of cloud sales flagged partner programmes Janus might qualify for
- [[google-cloud]] — senior account manager met at the alumni lunch, a possible source of introductions in Australia
- [[jll]] — its head of AI validated the platform and framed the relationship as collaborative
- [[ihg]] — holds the group sustainability mandate but not the capital budget; the platform-level prize behind the OUE engagement

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M6FSD5BSHZHBMZZXDR9SN8TV).
