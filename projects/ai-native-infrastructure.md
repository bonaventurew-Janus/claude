---
type: project
title: Ai Native Infrastructure
slug: ai-native-infrastructure
created: 2026-06-11
updated: 2026-09-24
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-07-10-infrastructure-market-forks-edge-data-sovereignty, 2026-08-03-p-to-j-transition-ceo-weekly-meeting, 2026-08-04-cto-update-data-sovereignty-engineering-insourcing, 2026-06-11-meeting-discussion-with-jon, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-04-01-uk-second-market-plan-singapore-funding-close, 2026-06-01-townhall, 2026-10-27-ceo-roundtable]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-24
stub_fill_body_sha: 93303c3baca1e5c2
---

# Ai Native Infrastructure

## Goal

Build Janus's AI-native, cloud-agnostic infrastructure — a per-market "forked" deployment model with local edge servers, no cross-border movement of operating data, and a security/reliability/cost-optimised AWS build — as a technical differentiator, while executing a clean 12-month decoupling from sister company Persagy's legacy stack.

## Key decisions

- [[persagy-technology-decoupling-within-12-months]] — sever Janus technology from Persagy within 12 months (2026-07-10).
- [[per-market-forked-deployment-no-cross-border-operating-data]] — every market is a locally isolated fork; operating data never crosses borders (2026-07-10).
- [[design-platform-to-regulated-financial-institution-bar]] — design data sovereignty to a regulated-financial-institution standard, since model-generated insights amount to MNPI (2026-08-04).
- [[no-on-premise-deployment-red-line]] — on-premise deployment reaffirmed as ruled out on cost grounds (2026-08-04).
- [[self-built-monitoring-instead-of-aws-cloudwatch]] — build monitoring in-house instead of enabling AWS CloudWatch (2026-08-03).

## Status

As of 2026-08-04, active. On 2026-06-11 Bonaventure introduced infrastructure advisor Jon(o) Austin and the DXB AI-native team, framing the challenge as scaling knowledge-base connectivity across 10–20 countries by year-end and exploring a move from RAG to edge-based inference. On 2026-07-10, in Jon Austin's first working session as infrastructure lead, Bonaventure set the architectural constraints: every market is a locally isolated fork, only financial data (not operating data) may cross borders and only with approval, an edge server sits in each building, and the stack must stay cloud-agnostic since not every market has a full AWS region; Janus committed to severing from Persagy's technology within 12 months, routed through the Dubai PJ department as clean room. Singapore (the Keppel Urban Solutions POC) is the near-term proving ground. By 2026-08-03 the Dubai infrastructure workstream covered ISO-aligned security lockdown, a reliability build (previously no backup or monitoring), and cost reduction against a roughly US$12,000/month cloud run rate, including cancelling a trialled AWS CloudWatch rollout in favour of a self-built, Slack-wired monitoring stack. On 2026-08-04 Jon presented a draft data-sovereignty paper holding Janus to a regulated-financial-institution bar, and a roughly 90-day plan to insource engineering and QA; the Keppel POC remained blocked on which Keppel entity owns the building, with the agreed posture to enter as a non-material outsourcer building toward a white-label "powered by Janus" product.

## Open questions

- Where does China portfolio financial data land, and at what latency?
- Who pays the edge-to-cloud connectivity fee — client, partner, or operator?
- Should the financial data layer sit on separate infrastructure from the operating layer?
- Is data sovereignty single-tenant or multi-tenant, and has the G10 onshore/centralised matrix been legally validated?

## Related projects

- [[singapore-launch]] — Singapore is the near-term infrastructure proving ground (Keppel POC).
- [[global-expansion-2026]] — the broader multi-country scaling mandate this infrastructure work supports.

## Sources

- [[sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty|2026-07-10-infrastructure-market-forks-edge-data-sovereignty]] — `sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty.md`
- [[sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting|2026-08-03-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-08-04-cto-update-data-sovereignty-engineering-insourcing|2026-08-04-cto-update-data-sovereignty-engineering-insourcing]] — `sources/meetings/2026-08-04-cto-update-data-sovereignty-engineering-insourcing.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon|2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting|2026-08-03-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel|2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
- [[sources/meetings/2026-04-01-uk-second-market-plan-singapore-funding-close|2026-04-01-uk-second-market-plan-singapore-funding-close]] — `sources/meetings/2026-04-01-uk-second-market-plan-singapore-funding-close.md`
- [[sources/meetings/2026-06-01-townhall|2026-06-01-townhall]] — `sources/meetings/2026-06-01-townhall.md`
- [[sources/meetings/2026-10-27-ceo-roundtable|2026-10-27-ceo-roundtable]] — `sources/meetings/2026-10-27-ceo-roundtable.md`
