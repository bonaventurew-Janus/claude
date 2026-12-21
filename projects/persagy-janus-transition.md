---
type: project
title: Persagy Janus Transition
slug: persagy-janus-transition
created: 2026-01-01
updated: 2026-09-27
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-01-01-persagy-partnership-janus-global-structure, 2026-08-03-p-to-j-transition-ceo-weekly-meeting, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-06-09-p-to-j-transition-ceo-weekly-meeting-ayf150dp, 2026-06-04-catch-up-am, 2026-05-25-p-to-j-transition-ceo-weekly-meeting, 2026-02-06-wanda-pilot-acceptance-adia-positioning, 2026-10-28-p-to-j-transition-ceo-weekly-meeting, 2026-11-04-cto-update-persagy-source-handover-engineering-budget, 2026-01-08-ceo-market-expansion-briefing-bjorn-niclas, 2026-01-05-group-ai-tooling-policy-keppel-transition, 2026-10-20-cto-update, 2026-10-19-townhall, 2026-02-17-p-to-j-transition-ceo-weekly-meeting, 2026-03-05-patrimium-family-office-partner-pitch, 2026-01-05-singapore-country-head-onboarding-launch-plan, sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md, sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md, sources/meetings/2026-05-25-p-to-j-transition-ceo-weekly-meeting.md, 2026-12-10-pag-persagy-meeting]
related: [2026-08-03-p-to-j-transition-ceo-weekly-meeting, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-05-25-p-to-j-transition-ceo-weekly-meeting]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-27
stub_fill_body_sha: 90eb15e62396f8fa
---

# Persagy Janus Transition

## Goal

Transition Janus's technology, organisation and client contracts fully out from under Persagy (the China-based sister/legacy building-AI and digital-twin company) within an 18-month ceiling: re-register the IP under Janus entities in the UAE, Singapore and the US, take full ownership of the production environment and codebase, novate legacy client contracts (notably Keppel) from Persagy to Janus, and stand up Janus's own corporate, pricing and hiring architecture (Dubai as global operations base, not headquarters).

## Key decisions

- persagy-sell-ai-digital-employees-not-software — Persagy's go-to-market pivots from software licences to AI digital employees (2026-01-01).
- dubai-global-operations-base-not-headquarters — position Dubai as the global operations base rather than a headquarters (2026-01-01).
- singapore-raise-target-five-million — set the Singapore raise at USD 5 million (2026-01-01).
- cfo-first-hire-cto-delayed — CFO is the first executive hire; the CTO search is deliberately delayed (2026-01-01).
- [[route-keppel-contract-transfer-through-joyce-and-brian]] — route the Keppel contract transfer through Joyce Woo and Brian at Keppel, not lawyers (2026-08-03).
- [[self-built-monitoring-instead-of-aws-cloudwatch]] — build monitoring in-house instead of enabling AWS CloudWatch, after a two-day trial proved too costly (2026-08-03).
- [[steve-owns-customer-facing-platform-and-bim-funnel]] — Steve Gray owns the entire customer-facing platform and the BIM onboarding funnel once he joins (2026-08-03).
- [[close-keppel-poc-separately-before-next-proposal]] — close the current Keppel POC as a self-contained engagement before opening the next proposal (2026-07-20).
- no-work-with-steve-until-he-formally-joins — give Steve Gray no preparatory work until he has formally resigned and joined (2026-07-20).
- janus-takes-over-gen-production-environment-from-persagy — Janus takes over the Gen digital production environment from Persagy entirely, locking Persagy engineers out (2026-07-20).
- keppel-as-white-label-technology-partner — Keppel fronts its own platform, powered by Janus underneath (2026-07-20).

## Status

As of 2026-08-03, active and mid-transition. The relationship began as a January 2026 working session in which Persagy (Chinese building-AI/digital-twin company, largest shareholder Sequoia) and Janus (Dubai-based global holding) agreed a technology and organisation transition capped at 18 months, gated on re-registering Persagy's IP under Janus entities and on hiring a market-facing CTO (the Persagy presenter could not relocate to Dubai). Through July–August 2026 the weekly "P to J" CEO calls tracked steady progress: a four-phase operations-and-reliability plan (take over the Gen production environment, add backup/monitoring/disaster recovery, automate with AI agents, then own the code) was presented and is being executed by Rosa Wu's team; an ISO-aligned security lockdown and AWS cost-reduction programme (~US$12k/month run rate, ~US$4k/month of identified savings) are underway; and as of 3 August 2026 Keppel's signed agreement still sits with the legacy Persagy entity and needs a formal transfer procedure from Keppel's own legal group before it can move to Janus. Steve Gray (incoming Chief Platform Officer, ex-Tencent) is set to own the customer-facing platform and BIM funnel but was kept off all work until he formally resigned and joined. Unresolved as of early August: central vs. per-jurisdiction cloud deployment, whether the traditional/deterministic software team is built in China or Dubai, the CFO's compensation package, and how to decouple the knowledge/"brain" layer from China contractually now that Persagy wants Janus to be the brain and itself only the hands.

## Open questions

- Will the platform run on a single central cloud, or be deployed per jurisdiction with local domains and edge components?
- Should the small deterministic/traditional software team be built in lower-tier Chinese cities or in Dubai alongside the AI-native team?
- How can the already-filed US IP registrations be transferred into the new holding entity, and at what cost?
- What procedure will Keppel's legal group require to transfer its existing Persagy agreement to Janus, and will Janus accept it?
- How does Janus decouple the knowledge/brain layer from China contractually, legally and commercially?

## Related projects

- [[keppel-key-account]] — the flagship client relationship whose contract still sits on the legacy Persagy entity pending novation.
- [[keppel-poc]] — the proof-of-concept being closed out separately before the next Keppel proposal opens.
- [[ai-native-infrastructure]] — the ISO security lockdown, monitoring build and AWS cost-reduction programme reported as part of this transition.
- [[certification-programme]] — the training/certification specification being finalised in parallel and used as a Keppel partner differentiator.

## Sources

- [[sources/meetings/2026-01-01-persagy-partnership-janus-global-structure|2026-01-01-persagy-partnership-janus-global-structure]] — `sources/meetings/2026-01-01-persagy-partnership-janus-global-structure.md`
- [[sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting|2026-08-03-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel|2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
- [[sources/meetings/2026-06-09-p-to-j-transition-ceo-weekly-meeting-ayf150dp|2026-06-09-p-to-j-transition-ceo-weekly-meeting-ayf150dp]] — `sources/meetings/2026-06-09-p-to-j-transition-ceo-weekly-meeting-ayf150dp.md`
- [[sources/meetings/2026-06-04-catch-up-am|2026-06-04-catch-up-am]] — `sources/meetings/2026-06-04-catch-up-am.md`
- [[sources/meetings/2026-05-25-p-to-j-transition-ceo-weekly-meeting|2026-05-25-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-05-25-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-02-06-wanda-pilot-acceptance-adia-positioning|2026-02-06-wanda-pilot-acceptance-adia-positioning]] — `sources/meetings/2026-02-06-wanda-pilot-acceptance-adia-positioning.md`
- [[sources/meetings/2026-10-28-p-to-j-transition-ceo-weekly-meeting|2026-10-28-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-10-28-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-11-04-cto-update-persagy-source-handover-engineering-budget|2026-11-04-cto-update-persagy-source-handover-engineering-budget]] — `sources/meetings/2026-11-04-cto-update-persagy-source-handover-engineering-budget.md`
- [[sources/meetings/2026-01-08-ceo-market-expansion-briefing-bjorn-niclas|2026-01-08-ceo-market-expansion-briefing-bjorn-niclas]] — `sources/meetings/2026-01-08-ceo-market-expansion-briefing-bjorn-niclas.md`
- [[sources/meetings/2026-01-05-group-ai-tooling-policy-keppel-transition|2026-01-05-group-ai-tooling-policy-keppel-transition]] — `sources/meetings/2026-01-05-group-ai-tooling-policy-keppel-transition.md`
- [[sources/meetings/2026-10-20-cto-update|2026-10-20-cto-update]] — `sources/meetings/2026-10-20-cto-update.md`
- [[sources/meetings/2026-10-19-townhall|2026-10-19-townhall]] — `sources/meetings/2026-10-19-townhall.md`
- [[sources/meetings/2026-02-17-p-to-j-transition-ceo-weekly-meeting|2026-02-17-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-02-17-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-03-05-patrimium-family-office-partner-pitch|2026-03-05-patrimium-family-office-partner-pitch]] — `sources/meetings/2026-03-05-patrimium-family-office-partner-pitch.md`
- [[sources/meetings/2026-01-05-singapore-country-head-onboarding-launch-plan|2026-01-05-singapore-country-head-onboarding-launch-plan]] — `sources/meetings/2026-01-05-singapore-country-head-onboarding-launch-plan.md`
- [[sources/meetings/2026-12-10-pag-persagy-meeting|2026-12-10-pag-persagy-meeting]] — `sources/meetings/2026-12-10-pag-persagy-meeting.md`
