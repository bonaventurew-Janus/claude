---
type: concept
title: "Data Sovereignty"
slug: data-sovereignty
created: 2026-09-24
updated: 2026-09-24
status: active
audience: department
confidence: high
created_by: concept-quality-review
sources: [2026-05-26-90-day-plan-presentation-jon-austin, 2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time, 2026-06-09-call-with-christophe-wai-bonaventure-wong, 2026-11-02-jll-janus-digital, 2026-10-27-ceo-prime-radiant-hosting-ip-review, 2026-10-28-cto-update-prime-radiant-cloud-it-spend, 2026-10-27-ai-native-ceo, sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend.md, sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty.md, sources/meetings/2026-06-09-call-with-christophe-wai-bonaventure-wong.md, sources/meetings/2026-05-26-90-day-plan-presentation-jon-austin.md, sources/meetings/2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time.md, sources/meetings/2026-12-15-janus-digital-presentation-almaly-janus-digital.md]
related: [2026-10-28-cto-update-prime-radiant-cloud-it-spend, 2026-07-10-infrastructure-market-forks-edge-data-sovereignty, 2026-06-09-call-with-christophe-wai-bonaventure-wong, 2026-05-26-90-day-plan-presentation-jon-austin, 2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time, 2026-12-15-janus-digital-presentation-almaly-janus-digital]
captured_by: claude
---

# Data Sovereignty

## Definition

Data sovereignty is Janus's principle of keeping building/operational data resident and controlled within the jurisdiction where it is collected, treated as a "residency by design" architectural requirement and competitive moat as Janus expands market by market (Singapore, then UK, then further countries).

## Why This Matters

It directly shapes technical architecture decisions (per-market data infrastructure, cross-border data-movement rules) and security posture (targeting a higher bar than legally required, e.g. PCI DSS), and it underpins regulatory relationships such as Singapore MAS's interest in Janus's data for its PathFin initiative.

## Janus Examples

- In the CTO-candidate 90-day-plan presentation, Jono Austin and Bonaventure agreed to "establish data sovereignty and privacy as a 'residency by design' competitive moat, holding Janus to a higher security bar (PCI DSS) than legally required."
- In the earlier Jono Austin discussion, Bonaventure raised how the multi-market data architecture must work cross-border once a second market (UK) goes live, including "what data is allowed to move in and out under data-sovereignty rules."

## Evidence

- `sources/meetings/2026-05-26-90-day-plan-presentation-jon-austin.md`
- `sources/meetings/2026-05-22-discussionmeeting-with-jon-austin-11am-sg-time.md`

## Sources

- [[sources/meetings/2026-06-09-call-with-christophe-wai-bonaventure-wong|2026-06-09-call-with-christophe-wai-bonaventure-wong]] — `sources/meetings/2026-06-09-call-with-christophe-wai-bonaventure-wong.md`
- [[sources/meetings/2026-11-02-jll-janus-digital|2026-11-02-jll-janus-digital]] — `sources/meetings/2026-11-02-jll-janus-digital.md`
- [[sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review|2026-10-27-ceo-prime-radiant-hosting-ip-review]] — `sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review.md`
- [[sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend|2026-10-28-cto-update-prime-radiant-cloud-it-spend]] — `sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend.md`
- [[sources/meetings/2026-10-27-ai-native-ceo|2026-10-27-ai-native-ceo]] — `sources/meetings/2026-10-27-ai-native-ceo.md`
