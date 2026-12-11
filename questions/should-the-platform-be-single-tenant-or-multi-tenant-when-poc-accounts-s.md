---
type: question
title: Should the platform be single-tenant or multi-tenant when POC accounts scale fro
slug: should-the-platform-be-single-tenant-or-multi-tenant-when-poc-accounts-s
created: 2026-09-01
status: open
audience: department
captured_at: "2026-09-08T13:19:50.572666+00:00"
captured_by: bonaventure-wong
raised_by: jono-austin
sources: [2026-09-01-cto-update-singapore-poc-bim-strategy]
related: []
---

# Should the platform be single-tenant or multi-tenant when POC accounts scale from one building to a hundred?

## Context

Jon raised this as one of the remaining technology risks even in Singapore, having discussed it once before without resolution. At single-building POC scale it does not matter; at portfolio scale the cost structure and the client's own domain and VPN requirements bite. Both agreed on-prem is a red line, but tenancy remains open, and Jon noted multi-tenancy itself has about five degrees of implementation. Tenancy sets the cost structure, the price that can be quoted at portfolio scale, and how much customer-specific isolation can be sold as a premium tier rather than absorbed as cost.

## Why This Matters

Tenancy sets the cost structure, the price that can be quoted at portfolio scale, and how much customer-specific isolation can be sold as a premium tier rather than absorbed as cost.

## Evidence

> Jon Austin: just the whole question around single tenant, multi tenant, you know, if we even entertain multi tenant at this point

## Expected Answer

An architecture decision naming the tenancy model and which degrees of isolation are sold as priced options.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

## Sources

- [[2026-09-01-cto-update-singapore-poc-bim-strategy]]
