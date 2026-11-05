---
type: decision
title: Janus takes over the Gen 6 production environment and locks the China side out of AWS
slug: janus-takes-over-gen6-production-environment
created: 2026-07-20
updated: 2026-07-20
departments: [office-of-ceo]
status: resolved
owner: rosa-wu
decided_by: rosa-wu
sources: [2026-07-20-p-to-j-transition-ceo-weekly, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]
related: []
audience: department
captured_by: bonaventure-wong
confidence: high
---
# Janus takes over the Gen 6 production environment and locks the China side out of AWS

## Decision

Phase one of the transition is Janus taking over the Gen 6 digital production environment from Henry, after which the China-based team no longer touches the AWS environment and Janus operates it alone.

## Why

The transition only becomes real when operational control of the production environment sits with Janus rather than the sister company. Leaving the outgoing team with AWS access keeps the security and change-control risk open and blocks the later hardening, monitoring and automated-deployment phases. Taking the whole operational bundle at once (OPM operations, knowledge-base deployment, bug-fix testing, problem solving and the test environment) avoids a half-owned estate where neither side is accountable.

## Evidence

> Rosa Wu: we need to take over the Gen 6 digital production environment from by Henry from and after this moment we don't let them touch the AWS environment.

## When

2026-07-20 · meeting [[2026-07-20-p-to-j-transition-ceo-weekly]] · decided by [[rosa-wu]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-07-20-p-to-j-transition-ceo-weekly|2026-07-20-p-to-j-transition-ceo-weekly]] — `sources/meetings/2026-07-20-p-to-j-transition-ceo-weekly.md`
- [[sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel|2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
