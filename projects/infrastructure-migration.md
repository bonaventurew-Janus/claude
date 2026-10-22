---
type: project
title: Infrastructure Migration
slug: infrastructure-migration
created: 2026-07-31
updated: 2026-09-26
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-07-10-infrastructure-market-forks-edge-data-sovereignty, 2026-07-31-singapore-funding-round-keppel-poc-transition]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-26
stub_fill_body_sha: d967cba6b34f3db0
---

# Infrastructure Migration

## Goal

Migrate and harden Janus's own production cloud infrastructure — moving off the sister company Persagy's inherited stack onto a security- and cost-hardened, multi-market AWS build — so Janus can deploy a repeatable, sovereignty-compliant architecture into every new market rather than building bespoke per-client infrastructure.

## Status

As of 2026-07-10, planning. In his first working session as newly onboarded infrastructure lead, Jon Austin was briefed on the architectural mandate: every market runs as a locally isolated "fork" with no cross-border movement of operating data, an edge server sits in each building to keep low-value compute off AWS, and the stack must stay cloud-agnostic since not every market has a full AWS region. Janus committed to severing its technology from sister company Persagy within 12 months, with the Dubai PJ department acting as the sole clean-room routing point for architecture questions. Singapore (the Keppel Urban Solutions proof of concept) was set as the near-term priority ahead of the AI Office's own internal infrastructure needs. As of 2026-07-31, the timeline sharpened: a three-month infrastructure migration was set to begin once Steve Gray (joining as Chief Platform Officer on 1 September 2026) and Jon Austin (moving to full-time from the same date) could deploy the tech team, putting a rough completion target around December 2026. No later source in this project's record confirms whether that migration completed on schedule.

## Key decisions

- [[persagy-technology-decoupling-within-12-months]] — sever Janus technology from Persagy within 12 months.
- [[persagy-clean-room-question-routing]] — route all Persagy-related architecture questions through the PJ department clean room.
- [[per-market-forked-deployment-no-cross-border-operating-data]] — every market is a locally isolated fork; operating data never crosses borders.
- [[china-portfolio-prime-contract-and-financial-data-ownership]] — Janus holds the prime contract in China and owns the financial data layer.
- [[dubai-only-source-control-for-tax-substance]] — stand up source control for Dubai only, not a global solution.
- [[singapore-poc-priority-over-ai-office-infrastructure]] — Singapore POC work takes priority over AI Office internal infrastructure.

## Open questions

- Where the China portfolio's financial data should land, and at what latency for each downstream consumer.
- Who pays the edge-to-cloud connectivity fee — the client, the partner, or the operator.
- Whether the financial data layer should run on infrastructure separate from the building operating layer.

## Related projects

- [[ai-native-infrastructure]] — overlapping scope: the same Persagy-decoupling, per-market-fork, edge/cloud-agnostic architecture work, tracked as its own already-filled project page from largely the same 2026-07-10 meeting.
- [[aws-migration]] — overlapping scope: the concrete AWS cutover (Gen 6 takeover, Tencent Cloud asset consolidation) that this same "infrastructure migration" appears to refer to in the 2026-07-31 source.
- [[persagy-janus-transition]] — the wider Persagy-to-Janus organisational and technical transition this infrastructure work is part of.
- [[keppel-south-central-poc]] — the Singapore proof of concept named as the near-term proving ground and current infrastructure priority.

## Sources

- [[sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty|2026-07-10-infrastructure-market-forks-edge-data-sovereignty]] — `sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty.md`
- [[sources/meetings/2026-07-31-singapore-funding-round-keppel-poc-transition|2026-07-31-singapore-funding-round-keppel-poc-transition]] — `sources/meetings/2026-07-31-singapore-funding-round-keppel-poc-transition.md`
