---
type: question
title: "Should Janus run its own open-weight models on its own infrastructure, or rely o"
slug: should-janus-run-its-own-open-weight-models-on-its-own-infrastructure-or
created: 2026-09-28
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-28T08:19:33.699924+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline]
related: []
---

# Should Janus run its own open-weight models on its own infrastructure, or rely on federated third-party and purpose-built models?

## Context

Raised directly after the concern about providers training on client data. The counter-argument offered was that more and more federated models will be built for specific narrow purposes, comparable to purpose-built semiconductors in the car industry, making self-hosting unnecessary. No conclusion was reached. This is the central architecture and cost decision for the platform layer. Self-hosting changes the capital profile, the security story and the token-economics pitch that the mixed-token commercial offering depends on.

## Why This Matters

This is the central architecture and cost decision for the platform layer. Self-hosting changes the capital profile, the security story and the token-economics pitch that the mixed-token commercial offering depends on.

## Evidence

> jdg-cr03 DXB Office: I mean that's the way I mean the option is to run your own model

## Expected Answer

An architecture decision record comparing self-hosted open-weight models against brokered third-party and federated models on cost, control, data sovereignty and capability, with a recommendation per client sensitivity tier.

## Answer

Partial (2026-11-26): The standing posture is to rent frontier models rather than build or own them ("own the data, rent the model"), and Janus decided not to build its own LLM for internal operations. Separately, on 2026-11-09 Prime Radiant was put on an on-site edge MVP before any cloud move. No decision on self-hosting open-weight models has been recorded.

Evidence: [[own-the-data-rent-the-model]], [[ai-native-buy-existing-models-not-build]], [[prime-radiant-edge-mvp-before-cloud]]

## Sources

- [[2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline]]
