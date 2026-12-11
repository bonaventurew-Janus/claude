---
type: question
title: "If Keppel insists on running the platform in its own data centre or cloud, how d"
slug: if-keppel-insists-on-running-the-platform-in-its-own-data-centre-or-clou
created: 2026-07-21
status: resolved
updated: 2026-11-26
audience: department
captured_at: "2026-09-20T08:11:51.342748+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-21-cto-update-aws-security-and-cost-review]
related: [keppel]
---

# If Keppel insists on running the platform in its own data centre or cloud, how does Janus engage commercially and technically?

## Context

Keppel is the template account Janus wants to nail, owns a data centre and is a landlord to AWS. Bonaventure wants to keep ownership of the platform and source code and is steering away from giving either up, while Jon warned that on-prem deployment across multiple customers changes management cost and unit economics exponentially. The answer determines the tenancy architecture, the deployment and update model, the pricing floor per customer, and whether Janus can hold its data-localisation moat without surrendering source code.

## Why This Matters

The answer determines the tenancy architecture, the deployment and update model, the pricing floor per customer, and whether Janus can hold its data-localisation moat without surrendering source code.

## Evidence

> jdg-cr02 DXB Office: But the question here is now, how do we engage in that situation?

## Expected Answer

A decision on tenancy and hosting models, backed by Jon's note comparing SaaS, single-tenant and on-prem economics, and confirmation of what Keppel actually requires.

## Answer

Resolved 2026-11-26: Janus will not offer on-premise or single-tenant deployment; the platform stays multi-tenant with the model held centrally (2026-07-28), and on-prem was made a hard red line in every market on 2026-09-01. Keppel's earlier on-prem ask was established to be a data-sovereignty concern, satisfied by contracting through a Singapore entity and keeping data in country.

Evidence: [[no-on-prem-or-single-tenant-offering]], [[no-on-premise-deployment-red-line]]

## Sources

- [[2026-07-21-cto-update-aws-security-and-cost-review]]
