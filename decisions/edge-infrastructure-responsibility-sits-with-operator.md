---
type: decision
title: Push edge hardware and connectivity responsibility onto the site operator by contract
slug: edge-infrastructure-responsibility-sits-with-operator
created: 2026-05-25
updated: 2026-05-25
departments: [office-of-ceo]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: [2026-05-25-townhall-singapore-launch-ai-tooling]
related: []
audience: department
captured_by: bonaventure-wong
confidence: medium
---

# Push edge hardware and connectivity responsibility onto the site operator by contract

## Decision

Janus will specify the edge server and connectivity requirements, and the contract will place purchase, hosting and SLA responsibility on the site operator, who connects to Janus rather than the reverse.

## Why

Janus does not want to own and manage edge hardware across every market it enters, and a failing board at a Singapore customer site made the exposure concrete. Specifying rather than operating keeps the deployment model replicable as more markets come on. Latency, connectivity and data quality are the quality bar, so the SLA has to be explicit in the contract; Janus can run without the edge layer but only at significantly higher cost.

## Evidence

> jdg-cr03 DXB Office: We just give them a spec, they purchase it and they store it up to our requirements.

## When

2026-05-25 · meeting [[2026-05-25-townhall-singapore-launch-ai-tooling]] · decided by [[bonaventure-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling|2026-05-25-townhall-singapore-launch-ai-tooling]] — `sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling.md`
