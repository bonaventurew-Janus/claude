---
type: question
title: Can a client require that their data stays physically on their own property and
slug: can-a-client-require-that-their-data-stays-physically-on-their-own-prope
created: 2026-06-09
status: open
audience: department
captured_at: "2026-10-02T03:07:11.787328+00:00"
captured_by: bonaventure-wong
raised_by: christophe-lai-wai
sources: [2026-06-09-call-with-christophe-wai-bonaventure-wong]
related: []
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

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

## Sources

- [[2026-06-09-call-with-christophe-wai-bonaventure-wong]]
