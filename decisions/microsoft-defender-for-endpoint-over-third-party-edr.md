---
type: decision
title: Use Microsoft Defender for Endpoint under the existing M365 licence instead of a paid third-party EDR
slug: microsoft-defender-for-endpoint-over-third-party-edr
created: 2026-07-20
updated: 2026-07-20
departments: [office-of-ceo]
status: resolved
owner: andrey-timokhov
decided_by: andrey-timokhov
sources: [2026-07-20-it-ops-security-device-fleet-monday-upgrade, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]
related: [microsoft]
audience: department
captured_by: bonaventure-wong
confidence: high
---
# Use Microsoft Defender for Endpoint under the existing M365 licence instead of a paid third-party EDR

## Decision

Janus will run endpoint detection on Microsoft Defender for Endpoint, already included in the current M365 licence, rather than buying a stronger third-party security product.

## Why

The entitlement was already paid for and adds behavioural detection on top of file-signature scanning, consolidates every machine into one console with alerting and weekly automatic reviews, and needed no new budget. Stronger third-party alternatives exist but carry licence cost, implementation time and a skills requirement the small IT team does not currently have. The tier has been live for several days with no user complaints and no critical alerts, so the cheaper option is holding.

## Evidence

> Andrey Timokhov: So far it's been live for a few days. I think I enabled it last Wednesday.

## When

2026-07-20 · meeting [[2026-07-20-it-ops-security-device-fleet-monday-upgrade]] · decided by [[andrey-timokhov]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade|2026-07-20-it-ops-security-device-fleet-monday-upgrade]] — `sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade.md`
- [[sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel|2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
