---
type: question
title: "Should Prime Radiant be mirrored in every market, or federated per market with a master index controlling what is shared?"
slug: should-prime-radiant-be-mirrored-in-every-market-or-federated-per-market
created: 2026-10-27
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-06T13:22:40.203493+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-27-ai-native-ceo]
related: [prime-radiant, endura]
---

# Should Prime Radiant be mirrored in every market, or federated per market with a master index controlling what is shared?

## Context

Bonaventure argued the IP only compounds if everything is available everywhere, so each market should hold a mirror; the room argued mirroring breaks residency and that a federated set of vaults with a master index and geographic tags is the correct shape. Neither side moved. It is the central architecture choice for Prime Radiant in the cloud, and it also becomes the product's sovereignty story for cross-border clients such as Endura.

## Why This Matters

It is the central architecture choice for Prime Radiant in the cloud, and it also becomes the product's sovereignty story for cross-border clients such as Endura.

## Evidence

> Bonaventure Wong: If it's a mirrored in every market, then that is one option or thought.

## Expected Answer

An architecture decision taken after the legal classification and Jono's infrastructure view, ideally tested on a two-market deployment.

## Answer

Partial (2026-11-26): Related decisions keep separate departmental instances that share across each other, and keep customer data and models in-country, which leans towards federation. Prime Radiant is moving to the cloud internally first. No decision settles full per-market mirroring versus federation with a master index.

Evidence: [[federated-departmental-prime-radiant-instances]], [[in-country-data-and-model-localisation-posture]], [[internal-prime-radiant-cloud-before-product]]

## Sources

- [[2026-10-27-ai-native-ceo]]
