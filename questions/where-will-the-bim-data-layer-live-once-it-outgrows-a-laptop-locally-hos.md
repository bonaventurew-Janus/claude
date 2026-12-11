---
type: question
title: "Where will the BIM data layer live once it outgrows a laptop - locally, hosted,"
slug: where-will-the-bim-data-layer-live-once-it-outgrows-a-laptop-locally-hos
created: 2026-09-15
status: open
audience: department
captured_at: "2026-09-16T10:03:48.521791+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant]
related: [prime-radiant, federated-departmental-prime-radiant-instances, should-the-bim-data-layer-be-a-purpose-built-relational-store-postgresql]
updated: 2026-11-26
---
# Where will the BIM data layer live once it outgrows a laptop - locally, hosted, or federated - and what data-sovereignty and access-hierarchy constraints apply?

## Context

Bonaventure's sequencing is to prove the thing locally first, as was done with Prime Radiant on his own laptop, then work out cross-department connection, an access hierarchy, and whether it is one brain or multiple intertwined brains - at which point hosting and institutional security controls become unavoidable. The question was raised and deferred rather than answered. Hosting and sovereignty determine cost, which clients and jurisdictions can be served, what security certification is required, and whether client BIM data can be co-located at all. It constrains the architecture choice above rather than following from it.

## Why This Matters

Hosting and sovereignty determine cost, which clients and jurisdictions can be served, what security certification is required, and whether client BIM data can be co-located at all. It constrains the architecture choice above rather than following from it.

## Evidence

> [09:15] second speaker (mislabelled "Steve Gray"): working with John Austin for the infrastructure, how we're building it locally or is it somewhere. From a data sovereignty perspective?

## Expected Answer

An infrastructure decision from John Austin covering hosting model, jurisdiction, tenancy, and the access hierarchy across departments and clients.

## Answer

Partial (2026-11-26): On 2026-09-15 the team decided first to test whether Prime Radiant's existing linking can carry the BIM relationship graph, designing a dedicated relational store only if that test fails; Prime Radiant itself is moving to AWS (2026-10-19). Still missing: the hosting model, jurisdiction, tenancy and access-hierarchy decision for the BIM data layer.

Evidence: [[test-prime-radiant-before-building-a-bim-database]], [[move-prime-radiant-off-laptops-to-aws]]

## Sources

- [[2026-09-15-bim-data-architecture-database-vs-prime-radiant]]
