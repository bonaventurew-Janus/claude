---
type: person
title: Steve Gray
slug: steve-gray
created: 2026-06-15
updated: 2026-11-06
departments: [office-of-ceo]
status: stub
confidence: low
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant, 2026-09-01-p-to-j-transition-ceo-weekly, 2026-07-20-townhall-data-as-capital-ai-native-definition, 2026-06-29-townhall-keppel-win-global-rollout, 2026-06-24-company-townhall-singapore-market-hiring, 2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout, 2026-09-21-singapore-pipeline-hiring-bridge-loan, 2026-06-26-peter-sawaqed-investor-legal-hire-call, 2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring, 2026-07-21-steve-gray-hiring-keppel-strategy-catchup, 2026-07-27-townhall-knowledge-base-bim-engine-market-expansion, 2026-07-10-steve-gray-role-platform-strategy-equity, 2026-07-31-singapore-funding-round-keppel-poc-transition, 2026-08-24-townhall-keppel-uk-pipeline-recruitment, 2026-08-10-it-ops-onboarding-payments-device-security, 2026-09-11-bonaventure-andrew-competitor-comparison, 2026-08-10-townhall-uk-pipeline-singapore-entry-hiring, 2026-09-08-cto-sync-keppel-poc-commercial-strategy, 2026-06-15-catchup-grey-b, 2026-08-03-p-to-j-transition-ceo-weekly-meeting, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-07-10-ceo-sg-weekly-roundtable-format-and-guang-terms-exxh4z, 2026-06-25-steve-gray-cpo-role-outcome-based-platform-pitch, 2026-06-25-steve-gray-cpo-role-and-data-platform-strategy, 2026-11-17-bonaventure-janus-digital-x-omar-criterion-capital-intro-call]
related: []
audience: department
captured_by: bonaventure-wong
person_status: external
stub_filled_at: 2026-11-06
stub_fill_body_sha: 45aaa81700fa6643
---

# Steve Gray

## Role

Chief Platform Officer at Janus — an internal hire, not an external party (the frontmatter's `person_status: external` reflects his status before he signed, not his current role). Bonaventure Wong began courting him from June 2026, a 10 July 2026 call walked him through the role, org design and equity on offer, the contract/offer package was committed to around 21 July 2026 targeting an early-August start, and by the August 2026 townhalls he is consistently described as Chief Platform Officer joining 1 September 2026. IT provisioned his accounts and access from 17 August 2026 — two weeks ahead of his contractual start — specifically so his output would move off his own AWS/platform accounts onto company-controlled, compliant infrastructure. He came to Janus from roughly ten years running Tencent's gaming division (large-scale, data-driven titles at up to 100 million daily players) and ten years before that at Electronic Arts; one source names his outgoing project as "Wheel of Time," which he chose to exit before its production phase began rather than leave mid-phase.

## What they do

Steve owns Janus's entire customer-facing platform across desktop, tablet and mobile: the dynamic, persona-driven dashboard/UI layer (separate views for operator, financial and engineering audiences), the client onboarding portal integrated with CRM, and certification/e-learning delivered inside the same platform experience — explicitly modelled on an "Apple Store" experience rather than a product sale. His other major mandate is BIM: building an in-house BIM model server and client-onboarding portal to bring building-information-model production in house, using an AI-native prototype chain (Claude-generated IFC files into Revit, out through GoPogo into Unreal). Janus credits this chain with cutting BIM model production from the market's normal weeks-to-months down to about a day (internal target roughly one week with no human in the loop on model creation), and with cutting per-model cost from an estimated market price of $20,000–$500,000 down to roughly $3,000 internally — framed as both a revenue channel and a way to turn architects into a Janus distribution channel. As of 2026-09-15, he is working through whether that BIM data (described as millions of interrelated records) needs its own relational data layer: he proposed PostgreSQL — with PostGIS for 3D/spatial relationships and TimescaleDB for time-varying state — as an accelerator or alternative to Prime Radiant, drawing on Tencent experience of designs calibrated for hundreds of thousands of connections breaking when real volumes turn out to be tens of millions. He converged with Bonaventure Wong on treating any such relational store as an accelerator sitting inside Prime Radiant rather than a siloed system, and committed to taking the scale question to Michael Bruck and John Austin before any database is designed, stating he has no attachment to his own proposal.

## How Janus interacts with them

Bonaventure Wong is Steve's hiring principal and main point of contact, using recurring one-to-one catch-ups both to shape his mandate and to brief him on commercial strategy (Keppel positioning, outcome-based pricing, Singapore go-to-market, Tencent-style data monetisation). His mandate sits alongside, not inside, John Austin's: Austin owns infrastructure, data integrity and security, while Steve owns the platform and front end built on top of it. As of September 2026, Bonaventure is pushing to get the onboarding/"P"-side work under Steve to roughly 80% self-sufficiency so the Dubai-based delivery team can shift fully to Singapore POC work, and groups him with Emma McCall as the "Dubai development side" Bonaventure wants consolidated under tighter central control. He was briefed directly by Bonaventure on an owned commercial roadmap, and Theresa Wong is assembling a platform-side plan with him. Keppel's live Singapore building is used repeatedly as the reference client and test lab for both the front-end rebuild and the BIM disruption pitch, and he was floated internally as a fireside-chat speaker on how Tencent monetised data. Separately, he has an investor of his own who may co-fund Janus's September 2026 bridge round.

## Related

- [[john-austin]] — CTO; owns infrastructure and security alongside Steve's platform/front-end mandate, and the person (with Michael Bruck) Steve must consult on BIM data-layer scale
- [[michael-bruck]] — AI Office lead Steve consults on Prime Radiant's capacity for BIM-scale data; supplies the AI tooling behind the BIM prototype chain
- [[emma-mccall]] — Dubai development-side colleague grouped with Steve under the consolidation Bonaventure wants
- [[theresa-wong]] — HR counterpart who settled his role terms, equity and start date, and is assembling a platform-side plan with him
- [[rosa-wu]] — supplied the BIM source-file package he reviewed and sits with him during onboarding
- [[keppel]] — reference client whose live Singapore building is the test lab for the front-end rebuild and BIM pitch
- [[bim-productisation]] — the BIM model server and client-onboarding-portal workstream he owns
- [[prime-radiant]] — knowledge platform being tested as the linkage/accelerator layer for his BIM data
- [[tencent]] — employer for roughly ten years before Janus; source of his data-at-scale and data-residency experience
- [[ea-games]] — employer for roughly ten years before Tencent

## Sources

- [[2026-09-15-bim-data-architecture-database-vs-prime-radiant]] — `sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant.md`
- [[2026-09-01-p-to-j-transition-ceo-weekly]] — `sources/meetings/2026-09-01-p-to-j-transition-ceo-weekly.md`
- [[2026-07-20-townhall-data-as-capital-ai-native-definition]] — `sources/meetings/2026-07-20-townhall-data-as-capital-ai-native-definition.md`
- [[2026-06-29-townhall-keppel-win-global-rollout]] — `sources/meetings/2026-06-29-townhall-keppel-win-global-rollout.md`
- [[2026-06-24-company-townhall-singapore-market-hiring]] — `sources/meetings/2026-06-24-company-townhall-singapore-market-hiring.md`
- [[2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]] — `sources/meetings/2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout.md`
- [[2026-09-21-singapore-pipeline-hiring-bridge-loan]] — `sources/meetings/2026-09-21-singapore-pipeline-hiring-bridge-loan.md`
- [[2026-06-26-peter-sawaqed-investor-legal-hire-call]] — `sources/meetings/2026-06-26-peter-sawaqed-investor-legal-hire-call.md`
- [[2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring]] — `sources/meetings/2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring.md`
- [[2026-07-21-steve-gray-hiring-keppel-strategy-catchup]] — `sources/meetings/2026-07-21-steve-gray-hiring-keppel-strategy-catchup.md`
- [[2026-07-27-townhall-knowledge-base-bim-engine-market-expansion]] — `sources/meetings/2026-07-27-townhall-knowledge-base-bim-engine-market-expansion.md`
- [[2026-07-10-steve-gray-role-platform-strategy-equity]] — `sources/meetings/2026-07-10-steve-gray-role-platform-strategy-equity.md`
- [[2026-07-31-singapore-funding-round-keppel-poc-transition]] — `sources/meetings/2026-07-31-singapore-funding-round-keppel-poc-transition.md`
- [[2026-08-24-townhall-keppel-uk-pipeline-recruitment]] — `sources/meetings/2026-08-24-townhall-keppel-uk-pipeline-recruitment.md`
- [[2026-08-10-it-ops-onboarding-payments-device-security]] — `sources/meetings/2026-08-10-it-ops-onboarding-payments-device-security.md`
- [[2026-09-11-bonaventure-andrew-competitor-comparison]] — `sources/meetings/2026-09-11-bonaventure-andrew-competitor-comparison.md`
- [[2026-08-10-townhall-uk-pipeline-singapore-entry-hiring]] — `sources/meetings/2026-08-10-townhall-uk-pipeline-singapore-entry-hiring.md`
- [[2026-09-08-cto-sync-keppel-poc-commercial-strategy]] — `sources/meetings/2026-09-08-cto-sync-keppel-poc-commercial-strategy.md`
- [[2026-06-15-catchup-grey-b]] — `sources/meetings/2026-06-15-catchup-grey-b.md`
- [[2026-08-03-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md`
- [[2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
  - Evidence: next building, return the NDA by end of month, and only then open the next proposal, with Steve Gray given no preparatory work until he formally resigns and joins. Left open: how t
- [[2026-07-10-ceo-sg-weekly-roundtable-format-and-guang-terms-exxh4z]] — `sources/meetings/2026-07-10-ceo-sg-weekly-roundtable-format-and-guang-terms-exxh4z.md`
- [[2026-06-25-steve-gray-cpo-role-outcome-based-platform-pitch]] — `sources/meetings/2026-06-25-steve-gray-cpo-role-outcome-based-platform-pitch.md`
- [[2026-06-25-steve-gray-cpo-role-and-data-platform-strategy]] — `sources/meetings/2026-06-25-steve-gray-cpo-role-and-data-platform-strategy.md`
- [[2026-11-17-bonaventure-janus-digital-x-omar-criterion-capital-intro-call]] — `sources/meetings/2026-11-17-bonaventure-janus-digital-x-omar-criterion-capital-intro-call.md`
  - Evidence: ired to gamify the tools (noted there as not certain). The 10 Jul 2026 meeting page shows Steve Gray (ex-Tencent) being brought in to own the UI/UX and data-presentation layer. Nei
