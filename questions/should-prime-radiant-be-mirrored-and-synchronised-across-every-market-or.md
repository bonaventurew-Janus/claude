---
type: question
title: "Should Prime Radiant be mirrored and synchronised across every market, or should each country hold only its own knowledge with selective sharing through a master index?"
slug: should-prime-radiant-be-mirrored-and-synchronised-across-every-market-or
created: 2026-10-27
status: open
audience: department
captured_at: "2026-11-06T05:33:32.985791+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-27-ceo-prime-radiant-hosting-ip-review]
related: [prime-radiant, who-ultimately-owns-the-knowledge-each-country-s-prime-radiant-produces]
updated: 2026-11-26
---
# Should Prime Radiant be mirrored and synchronised across every market, or should each country hold only its own knowledge with selective sharing through a master index?

## Context

The meeting ended mid-argument on this. The Dubai position is one instance per country, built by department, with a master index enabling selective sharing; the CEO's is a full mirror everywhere kept in sync, because segregated instances only know what their own market feeds them. The master index does not exist yet and nothing is in the cloud. It determines the hosting architecture, the synchronisation mechanism, the cost of running Prime Radiant in every market, and whether the product can credibly serve a global company with offices in many countries. It also determines whether data sovereignty can be honoured at all under a mirrored design.

## Why This Matters

It determines the hosting architecture, the synchronisation mechanism, the cost of running Prime Radiant in every market, and whether the product can credibly serve a global company with offices in many countries. It also determines whether data sovereignty can be honoured at all under a mirrored design.

## Evidence

> **Bonaventure Wong** [11:30]: So are we saying that we're going to have different models, a different Prime Radiant that is mirrored across different markets?

## Expected Answer

An architecture decision with legal input, specifying the residency model, the cross-instance sharing mechanism and how a user is routed to the right instance.

## Answer

Partial (2026-11-26): Related decisions keep separate departmental instances that share across each other, and keep customer data and models in-country. Prime Radiant is moving to the cloud internally first. No decision settles full per-market mirroring versus federation with a master index.

Evidence: [[federated-departmental-prime-radiant-instances]], [[in-country-data-and-model-localisation-posture]], [[internal-prime-radiant-cloud-before-product]]

## Sources

- [[2026-10-27-ceo-prime-radiant-hosting-ip-review]]
