---
type: question
title: "As the markets Janus is entering become more data-sovereignty aware, will AI mod"
slug: as-the-markets-janus-is-entering-become-more-data-sovereignty-aware-will
created: 2026-09-14
status: resolved
audience: department
captured_at: "2026-09-14T13:45:52.203051+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-09-14-ceo-roundtable]
related: [data-sovereignty, nvidia]
updated: 2026-10-02
resolved_at: 2026-10-02
resolved_by: evolution-pass
---

# As the markets Janus is entering become more data-sovereignty aware, will AI models be domesticated locally, and should Janus position itself as the local model provider in those jurisdictions?

## Context

Raised after a discussion of Nvidia opening up hosted models and of running models on Janus-owned hardware. It connects to the token arbitrage idea and to the observation that capable models can increasingly be run on local machines given sufficient GPU investment, which would let Janus offer an in-jurisdiction alternative to sending client data to third-party servers. If sovereignty requirements harden in the target markets, the ability to host models locally becomes both a compliance requirement and a new revenue line; if they do not, the GPU investment is stranded capital. It also determines whether the token arbitrage play is pure reselling or includes owned infrastructure.

## Why This Matters

If sovereignty requirements harden in the target markets, the ability to host models locally becomes both a compliance requirement and a new revenue line; if they do not, the GPU investment is stranded capital. It also determines whether the token arbitrage play is pure reselling or includes owned infrastructure.

## Evidence

> Bonaventure Wong: are these models going to be domesticated really?

## Expected Answer

A market and regulatory assessment per target jurisdiction, paired with a build-versus-rent cost comparison for self-hosted inference.

## Answer

On the half Janus controls, yes, and it already has. Each market gets its own in-country model instance with local data residency and a local operating company rather than a single global cloud deployment (2026-09-21, taken against a Russian delegation's objection that their data would end up in China), and the standing platform posture is that customer data and the serving model stay inside the market they belong to. Localisation is positioned as the moat rather than a compliance chore: competitors would have to decouple their infrastructure to follow, and the physics model is market-specific anyway because materials, weather and building standards differ. On the owned-inference half the recorded posture points the other way - the 2026-07-20 'own the data, rent the model' decision treats frontier models as interchangeable commodities and locates defensibility in Janus's own data lifted into knowledge, with the architecture constraint that the knowledge layer stays portable across models. No page records a per-jurisdiction regulatory assessment or a build-versus-rent cost comparison for self-hosted inference, so that specific deliverable is still outstanding.

### Evidence

- [[per-market-local-model-and-entity]] - `decisions/per-market-local-model-and-entity.md`
- [[in-country-data-and-model-localisation-posture]] - `decisions/in-country-data-and-model-localisation-posture.md`
- [[keep-customer-data-local-as-differentiator]] - `decisions/keep-customer-data-local-as-differentiator.md`
- [[own-the-data-rent-the-model]] - `decisions/own-the-data-rent-the-model.md`

## Sources

- [[2026-09-14-ceo-roundtable]]
