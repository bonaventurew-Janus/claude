---
type: decision
title: Limit Admin By Request self-approval to two delivery leads
slug: admin-by-request-self-approval-for-delivery-leads
created: 2026-07-20
updated: 2026-09-20
departments: [office-of-ceo]
status: resolved
owner: andrey-timokhov
decided_by: andrey-timokhov
sources: [2026-07-20-it-ops-security-device-fleet-monday-upgrade, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]
related: [microsoft-defender-for-endpoint-over-third-party-edr, monday-com-upgrade-to-pro-tier, monday-com-seat-for-every-employee]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# Limit Admin By Request self-approval to two delivery leads

## Decision

Under the Admin By Request pilot, self-approval of local admin elevation will be granted only to the two senior delivery-team leads, so they can authorise installs for themselves and their team when working at client sites outside IT's hours.

## Why

Delivery engineers travelling to client sites in other time zones can be blocked when they must install customer-supplied tooling and no IT approver is awake. Restricting self-approval to the two most responsible leads keeps the blast radius small while the automatic scan against 20-plus antivirus engines and the file-reputation database still runs, and every elevation is written to the audit log. It is an accepted, bounded security trade-off made for a real business need. The transcript garbles the two names as 'Lissandra and Froza', so the exact individuals should be confirmed before provisioning.

## Evidence

> Andrey Timokhov: So the plan is to only allow it for Lissandra and Froza as more responsible people

## When

2026-07-20 · meeting [[2026-07-20-it-ops-security-device-fleet-monday-upgrade]] · decided by [[andrey-timokhov]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade|2026-07-20-it-ops-security-device-fleet-monday-upgrade]] — `sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade.md`
- [[sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel|2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
