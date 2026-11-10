---
type: person
title: Jono Austin
slug: jono-austin
created: 2026-05-26
updated: 2026-11-06
departments: [office-of-ceo]
status: stub
confidence: low
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant, 2026-09-01-p-to-j-transition-ceo-weekly, 2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring, 2026-08-11-ceo-ai-office-operating-model-sync, 2026-08-24-ceo-knowledge-platform-commercialization, 2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic, 2026-09-08-ceo-platform-bim-productisation-strategy, 2026-09-08-cto-sync-keppel-poc-commercial-strategy, 2026-06-11-meeting-discussion-with-jon, 2026-05-26-90-day-plan-presentation-jon-austin, 2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time, 2026-05-11-meetingdiscussion-with-jon-austin-online, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-06-11-ai-native-stack-intro-jono-austin, 2026-10-28-p-to-j-transition-ceo-weekly-meeting, 2026-10-27-ceo-prime-radiant-hosting-ip-review, 2026-10-19-townhall]
related: []
audience: department
captured_by: bonaventure-wong
person_status: external
aliases: [jono@austin.tc]
stub_filled_at: 2026-11-06
stub_fill_body_sha: 18a4ba116eeaf744
---

# Jono Austin

## Role

Incoming / acting Chief Technology Officer, external to Janus Digital proper (person_status: external; alias jono@austin.tc). First appears on 2026-05-11 as an external CTO candidate introduced to [[bonaventure-wong]] via Rishipal Singh at Mission Plus, and is described across the recruiting conversations as an Australia-based (also described as Singapore-based and London-based in different sessions) technologist and ex-AWS principal architect with a financial-services background. By 2026-05-22/05-26 he presents a first-90-day CTO plan (listening/diagnosis, stabilisation, then multi-market execution with SOC 2 / PCI DSS readiness). From mid-2026 onward the sources treat him as the de facto incoming CTO: he runs a recurring "CTO sync" with Bonaventure, is named as owning infrastructure, hosting decisions, the POC roadmap, and the Prime Radiant platform-architecture design. As of 2026-10-28, his engagement is still being formalised — his contracted hours were reported as low pending a draft agreement and headcount plan, and a curator flag on the 2026-10-27 and 2026-10-28 meeting notes points out the vault holds at least four overlapping, unmerged stub pages for this same person (`jono-austin`, `jon-austin`, `jon-a`, `john-austin`, plus an empty `jono` stub) with conflicting internal/external status, and that his surname "Austin" is sometimes only inferred from context rather than spoken on the call.

## What they do

- Owns infrastructure and hosting decisions for the platform; the 2026-10-27 hosting/IP review states hosting choices "follow his advice and mandate," and multi-region Prime Radiant architecture questions (one-instance-per-market vs. central cloud mirror, cross-region latency, data residency, tax decision-signing) were handed to his team to design, with Michael Bruck testing the result.
- Owns the POC roadmap and platform-architecture direction, including prioritising the phase-one dynamic dashboard build needed for POC and investor demos, and agreeing chatbot account/permission/token-usage controls before any client-facing deployment.
- Advises on the BIM-scale data-layer question: he and [[michael-bruck]] were tasked (via [[steve-gray]]) with settling whether Prime Radiant can hold BIM-scale relational data or whether a separate database layer (e.g. PostgreSQL/PostGIS) is needed.
- Surfaces commercial and architecture questions on platform productisation: at the 2026-09-08 BIM productisation review he pressed the two open commercial questions — what makes an asset owner invest in a BIM at gate one when payback is years out, and whether a certified-engineer-dependent pipeline can be genuinely self-serve.
- Contributes to the Keppel POC commercial strategy and contract/NDA/IP-boundary posture during the recurring CTO sync, including offering a deterministic "last-mile" architecture pattern (via an Australian company, Bronte, he spent six months with on security assurance) as a possible answer to Michael Bruck's deterministic-outcome requirement for a system of record.
- Flagged, in the 2026-09-01 weekly, concern about who can actually deliver the POCs.
- A planned London POC ask to Blackstone was explicitly timed to land where he is already based.

## How Janus interacts with them

His main point of contact is [[bonaventure-wong]] (CEO), with whom he runs a recurring weekly/biweekly "CTO sync" covering Keppel, Singapore commercial hiring, and product/platform architecture. [[jehad-altoutou]] and [[michael-bruck]] were tasked with running a hands-on platform-architecture session with him so he could get familiar with the system before architecting the long-term platform; [[michael-bruck]] is also his counterpart for testing proposed infrastructure/data-layer designs in practice. As of 2026-10-28, open threads include: formalising his engagement (headcount requirement and draft agreement still pending as of 2026-09-08), resolving the final Prime Radiant multi-region architecture (per-building vs. per-market vs. central cloud instance), and agreeing chatbot token/permission controls before any client-facing AWS deployment. A 2026-10-27 curator note also flags unresolved identity fragmentation in the vault itself (multiple Jono/Jon/John Austin stub pages with conflicting internal/external status) that should be reconciled before further automated linking.

## Related

- [[bonaventure-wong]] — CEO; recurring CTO-sync counterpart and original interviewer for the CTO role
- [[michael-bruck]] — AI Office; collaborator on BIM/platform architecture and the provider-database-vs-knowledge-layer debate
- [[jehad-altoutou]] — co-owner of a platform-architecture onboarding session run with him
- [[steve-gray]] — tasked with bringing the BIM-scale database question to him and Michael Bruck
- [[rosa-wu]] — source of the BIM data files and POC examples reviewed in the database-architecture discussion
- [[keppel-poc]] — commercial engagement discussed in multiple CTO syncs
- [[prime-radiant]] — platform whose multi-region architecture and hosting he is shaping

## Sources

- [[2026-09-15-bim-data-architecture-database-vs-prime-radiant]] — `sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant.md`
- [[2026-09-01-p-to-j-transition-ceo-weekly]] — `sources/meetings/2026-09-01-p-to-j-transition-ceo-weekly.md`
- [[2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring]] — `sources/meetings/2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring.md`
- [[2026-08-11-ceo-ai-office-operating-model-sync]] — `sources/meetings/2026-08-11-ceo-ai-office-operating-model-sync.md`
- [[2026-08-24-ceo-knowledge-platform-commercialization]] — `sources/meetings/2026-08-24-ceo-knowledge-platform-commercialization.md`
- [[2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic]] — `sources/meetings/2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic.md`
- [[2026-09-08-ceo-platform-bim-productisation-strategy]] — `sources/meetings/2026-09-08-ceo-platform-bim-productisation-strategy.md`
- [[2026-09-08-cto-sync-keppel-poc-commercial-strategy]] — `sources/meetings/2026-09-08-cto-sync-keppel-poc-commercial-strategy.md`
- [[2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[2026-05-26-90-day-plan-presentation-jon-austin]] — `sources/meetings/2026-05-26-90-day-plan-presentation-jon-austin.md`
- [[2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time]] — `sources/meetings/2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time.md`
- [[2026-05-11-meetingdiscussion-with-jon-austin-online]] — `sources/meetings/2026-05-11-meetingdiscussion-with-jon-austin-online.md`
- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`
- [[2026-10-28-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-10-28-p-to-j-transition-ceo-weekly-meeting.md`
- [[2026-10-27-ceo-prime-radiant-hosting-ip-review]] — `sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review.md`
- [[2026-10-19-townhall]] — `sources/meetings/2026-10-19-townhall.md`
  - Evidence: abels 'Jon Austin'; the slug is left null because the vault holds both 'John Austin' and 'Jono Austin' and the binding is unconfirmed. - Parent task: Certification Programme - Rela
