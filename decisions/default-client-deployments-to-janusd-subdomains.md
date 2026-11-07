---
type: decision
title: Default new client deployments to janusd subdomains
slug: default-client-deployments-to-janusd-subdomains
created: 2026-09-09
updated: 2026-11-07
departments: [ai-office, engineering, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: [2026-09-09-pag-singapore-poc-next-steps]
related: [keppel]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# Default new client deployments to janusd subdomains

## Decision

New client platform deployments will start on a janusd subdomain, with a later switch to a client-owned domain or subdomain once the client's own organisation decides.

## Why

Client-side domain decisions cross IT, property management and legal, and can stall for a very long time - the Keppel case ran a year and ended without adoption. Defaulting to a Janus subdomain removes that dependency from the critical path while leaving the option open, since the client-side work is only a DNS record pointing at the Janus environment. It also stops each new client re-litigating the choice as the client base grows.

## Evidence

> jdg-cr01 DXB Office: We can start with creating subdomains of janusd for everyone and then when they make a decision

## When

2026-09-09 · meeting [[2026-09-09-pag-singapore-poc-next-steps]] · decided by [[bonaventure-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-09-09-pag-singapore-poc-next-steps|2026-09-09-pag-singapore-poc-next-steps]] — `sources/meetings/2026-09-09-pag-singapore-poc-next-steps.md`
