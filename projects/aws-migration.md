---
type: project
title: Aws Migration
slug: aws-migration
created: 2026-07-27
updated: 2026-09-26
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-07-20-p-to-j-transition-ceo-weekly, 2026-07-27-p-to-j-transition-ceo-weekly, 2026-09-25-dwek-partnership-uk-investment-pitch, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-10-27-ceo-prime-radiant-hosting-ip-review, 2026-01-08-ceo-market-expansion-briefing-bjorn-niclas, 2026-01-06-p-to-j-transition-technical-team-and-code-handover, 2026-10-27-ai-native-ceo, 2026-10-19-townhall-prime-radiant-showcase, sources/meetings/2026-10-19-townhall-prime-radiant-showcase.md, sources/meetings/2026-07-27-p-to-j-transition-ceo-weekly.md]
related: [2026-10-19-townhall-prime-radiant-showcase, 2026-07-27-p-to-j-transition-ceo-weekly]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-26
stub_fill_body_sha: ec064e2b29ce4182
---

# Aws Migration

## Goal

Move Janus's production infrastructure fully onto AWS and out of Chinese-hosted cloud (Tencent Cloud, and previously Alibaba Cloud), so Janus operates and controls its own environment independently of the outgoing Persagy/China-side stack, as part of the broader Persagy-to-Janus transition.

## Key decisions

- janus-takes-over-gen6-production-environment — Janus takes over the Gen 6 production environment and locks the China side out of AWS.
- aws-developer-backdoor-treated-as-housekeeping — A back door opened for China-based developer access to AWS is treated as housekeeping requiring verified end-of-day closure, not an architecture failure.
- tencent-cloud-assets-consolidate-into-aws — Remaining Tencent Cloud assets (BIM family library, test environment, source code repository, image storage) are to be rebuilt inside AWS within roughly three months.
- single-communication-channel-through-pj — All cross-party infrastructure communication is routed through PJ so Janus keeps the knowledge trail.

## Status

As of 2026-07-20, phase one of a four-phase infrastructure roadmap was underway: taking over the Gen 6 production environment from Henry and cutting China-side access to AWS (roughly five more days of work), to be followed by OS hardening and cloud optimization for Singapore, an AI monitoring layer, and automated multi-region deployment with backups. A newly started infrastructure engineer audited the inherited AWS account on day one and found idle Brick-source resources that could not be removed but were still being billed; after a two-day internal review, AWS agreed to set them aside and stop charging, producing a refund larger than the engineer's salary. There was no test environment at all — everything was deployed straight to production — and Rosa Wu needed to align with John (CTO side) on building one.

As of 2026-07-27, a security review from John had surfaced a back door opened so China-based developers could reach the AWS environment; the team agreed to treat it as housekeeping with daily verified closure rather than an architecture change. The AWS cutover was still incomplete: the BIM family library, test environment, source code repository, and image storage remained on Tencent Cloud and needed to be rebuilt inside AWS within about three months (target roughly 2026-10-27), which the CEO side accepted would raise AWS spend. PJ owns the migration plan and was to be supported by the Janus teams as needed.

As of 2026-09-25, in an external investor/partner pitch, Janus's decoupling from Chinese cloud infrastructure onto AWS (rather than Alibaba Cloud) was cited as the answer to a counterparty diligence question about China-hosting risk — indicating the migration off Chinese infrastructure was substantially complete for at least the core model/hosting layer by that point.

## Open questions

- Whether the remaining Tencent Cloud assets (BIM family library, test environment, source repository, image storage) have actually been fully migrated into AWS past the roughly 2026-10-27 target.
- How the dedicated test environment (agreed as needed, not yet built as of 2026-07-20) gets built and who owns it long-term.
- Whether the AWS developer back-door closure has been verified as a durable fix rather than ongoing manual housekeeping.
- How the AWS spend increase from full Tencent Cloud consolidation is being tracked and budgeted.

## Related projects

- [[certification-programme]] — parallel transition workstream (delivery-process documentation, curriculum) run alongside the infrastructure takeover.
- [[singapore-poc-programme]] — phase-two hardening and cloud-optimization list is scoped for Singapore delivery first.
- [[genesis-3]] — related production environment handed over to the Dubai team alongside the Gen 6/AWS takeover.
- [[uk-market-entry]] — later pitch cites the completed AWS decoupling as diligence evidence supporting UK expansion.

## Sources

- [[sources/meetings/2026-07-20-p-to-j-transition-ceo-weekly|2026-07-20-p-to-j-transition-ceo-weekly]] — `sources/meetings/2026-07-20-p-to-j-transition-ceo-weekly.md`
- [[sources/meetings/2026-07-27-p-to-j-transition-ceo-weekly|2026-07-27-p-to-j-transition-ceo-weekly]] — `sources/meetings/2026-07-27-p-to-j-transition-ceo-weekly.md`
- [[sources/meetings/2026-09-25-dwek-partnership-uk-investment-pitch|2026-09-25-dwek-partnership-uk-investment-pitch]] — `sources/meetings/2026-09-25-dwek-partnership-uk-investment-pitch.md`
- [[sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel|2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
- [[sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review|2026-10-27-ceo-prime-radiant-hosting-ip-review]] — `sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review.md`
- [[sources/meetings/2026-01-08-ceo-market-expansion-briefing-bjorn-niclas|2026-01-08-ceo-market-expansion-briefing-bjorn-niclas]] — `sources/meetings/2026-01-08-ceo-market-expansion-briefing-bjorn-niclas.md`
- [[sources/meetings/2026-01-06-p-to-j-transition-technical-team-and-code-handover|2026-01-06-p-to-j-transition-technical-team-and-code-handover]] — `sources/meetings/2026-01-06-p-to-j-transition-technical-team-and-code-handover.md`
- [[sources/meetings/2026-10-27-ai-native-ceo|2026-10-27-ai-native-ceo]] — `sources/meetings/2026-10-27-ai-native-ceo.md`
- [[sources/meetings/2026-10-19-townhall-prime-radiant-showcase|2026-10-19-townhall-prime-radiant-showcase]] — `sources/meetings/2026-10-19-townhall-prime-radiant-showcase.md`
