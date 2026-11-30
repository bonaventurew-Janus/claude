---
type: question
title: Can a client require that their data stays physically on their own property and
slug: can-a-client-require-that-their-data-stays-physically-on-their-own-prope
created: 2026-06-09
status: resolved
audience: department
captured_at: "2026-10-02T03:07:11.787328+00:00"
captured_by: bonaventure-wong
raised_by: christophe-lai-wai
sources: [2026-06-09-call-with-christophe-wai-bonaventure-wong, sources/meetings/2026-06-09-call-with-christophe-wai-bonaventure-wong.md]
related: [2026-06-09-call-with-christophe-wai-bonaventure-wong]
updated: 2026-10-02
resolved_at: 2026-10-02
resolved_by: evolution-pass
---

# Can a client require that their data stays physically on their own property and never leaves it, and if so how does the per-market local-model architecture satisfy that?

## Context

Christophe pressed this while role-playing a hotel owner buying the service. Bonaventure answered the adjacent questions - models sit on local domains per market, the operator decides what is sent, personal and payment data are not ingested - but did not say whether an on-premise deployment is possible, and Christophe explicitly parked it as something to discover later. ISO-aligned compliance requires giving the client a say in how and where their data is held. If on-premise is impossible, that constrains which clients Janus can win and must be stated up front in the compliance packaging rather than surfacing during a client's due diligence.

## Why This Matters

ISO-aligned compliance requires giving the client a say in how and where their data is held. If on-premise is impossible, that constrains which clients Janus can win and must be stated up front in the compliance packaging rather than surfacing during a client's due diligence.

## Evidence

> Christophe Lai Wai: I understand you talk cloud, but I want my data to be kind of sitting in my property and not leaving, right?

## Expected Answer

An architecture and policy statement on data-residency options - per-market cloud, hybrid edge, or on-premise - with the commercial and technical limits of each.

## Answer

No. On-premise deployment is a stated hard red line (Jon Austin, 2026-09-01), and single-tenant and on-premise were dropped as an offering entirely on 2026-07-28 - the platform stays multi-tenant with the model held centrally, because Janus sells a continuously trained model rather than a boxed product and single tenancy would break the shared training loop. The residency requirement a client is actually expressing is answered a different way: a per-market local model instance and a local legal entity, with customer data resident in the market it belongs to and sensitive data such as payment information never leaving the country. Bonaventure confirmed with the Keppel Urban Solutions CEO that an earlier on-prem ask was really a data-sovereignty concern, satisfied by contracting with the Singapore entity and keeping data in country. Tenancy has roughly five tradeable degrees of variation and can be negotiated commercially; physical location on the client's own property cannot.

### Evidence

- [[no-on-premise-deployment-red-line]] - `decisions/no-on-premise-deployment-red-line.md`
- [[no-on-prem-or-single-tenant-offering]] - `decisions/no-on-prem-or-single-tenant-offering.md`
- [[in-country-data-and-model-localisation-posture]] - `decisions/in-country-data-and-model-localisation-posture.md`
- [[keep-customer-data-local-as-differentiator]] - `decisions/keep-customer-data-local-as-differentiator.md`
- [[per-market-local-model-and-entity]] - `decisions/per-market-local-model-and-entity.md`

## Sources

- [[2026-06-09-call-with-christophe-wai-bonaventure-wong]]
