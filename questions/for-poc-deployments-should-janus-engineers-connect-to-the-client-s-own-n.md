---
type: question
title: "For PoC deployments, should Janus engineers connect to the client's own network"
slug: for-poc-deployments-should-janus-engineers-connect-to-the-client-s-own-n
created: 2026-07-20
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-20T08:13:08.995037+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-20-it-ops-security-device-fleet-monday-upgrade]
related: []
---

# For PoC deployments, should Janus engineers connect to the client's own network at all, or work from dedicated PoC laptops on mobile data with the client's engineers connecting inward to Janus instead?

## Context

The PLC onboarding is expected to be one of the few engagements where Janus's own team acts as the delivery team. Bonaventure wants to move away from Janus getting entangled in the client's side of the business, preferring that clients connect to Janus. A separate, higher-specification PoC laptop that rotates between engagements was floated, partly because the workload is CPU-heavy and partly to keep client environments off employee machines. It determines the security posture at client sites, what the customer onboarding checklist has to ask for, and whether IT must budget for a rotating pool of specialist PoC devices rather than standard employee laptops.

## Why This Matters

It determines the security posture at client sites, what the customer onboarding checklist has to ask for, and whether IT must budget for a rotating pool of specialist PoC devices rather than standard employee laptops.

## Evidence

> Bonaventure Wong: Maybe we shouldn't be on that network. Maybe we just use mobile data

## Expected Answer

A decision with the CTO on the PoC connectivity and device model, expressed as a standard onboarding requirement set that delivery can hand to every client, with the Keppel rollout as the first test.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

Triage 2026-11-26: no vault evidence found; needs an IT-Ops/security decision on PoC network access (client network vs. dedicated PoC laptops on mobile data).

## Sources

- [[2026-07-20-it-ops-security-device-fleet-monday-upgrade]]
