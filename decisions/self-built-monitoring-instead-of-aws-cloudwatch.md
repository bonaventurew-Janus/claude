---
type: decision
title: Build monitoring in-house instead of enabling AWS CloudWatch
slug: self-built-monitoring-instead-of-aws-cloudwatch
created: 2026-08-03
updated: 2026-08-03
departments: [office-of-ceo]
status: resolved
owner: rosa-wu
decided_by: rosa-wu
sources: [2026-08-03-p-to-j-transition-ceo-weekly-meeting, 2026-08-03-p-to-j-transition-ceo-weekly-meeting]
related: [slack]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# Build monitoring in-house instead of enabling AWS CloudWatch

## Decision

AWS CloudWatch monitoring, originally proposed by John, was switched off after a two-day trial and Janus will instead run a self-built monitoring stack with automated Slack alerting.

## Why

The two-day CloudWatch trial cost US$300, projecting to roughly US$4,500/month against a total cloud spend of about US$12,000/month, which is not defensible for observability alone. The self-built stack gives the same alerting outcome, runs automatically and can be extended by the team. The architecture has already been shared internally for review before it is completed.

## Evidence

> jdg-cr02 DXB Office: So that is why we just open this for two days and then we close them and we switch to this structure.

## When

2026-08-03 · meeting [[2026-08-03-p-to-j-transition-ceo-weekly-meeting]] · decided by [[rosa-wu]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting|2026-08-03-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting|2026-08-03-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-08-03-p-to-j-transition-ceo-weekly-meeting.md`
