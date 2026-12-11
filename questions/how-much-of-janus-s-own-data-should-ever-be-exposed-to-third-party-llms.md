---
type: question
title: "How much of Janus's own data should ever be exposed to third-party LLMs, and wha"
slug: how-much-of-janus-s-own-data-should-ever-be-exposed-to-third-party-llms
created: 2026-07-20
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-20T08:11:23.682598+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-20-townhall-data-as-capital-ai-native-definition]
related: [keppel]
---

# How much of Janus's own data should ever be exposed to third-party LLMs, and what governs that boundary?

## Context

The company is positioning its data-to-knowledge layer as its defensible asset while simultaneously renting commodity models from external providers, which means routine operation sends company and client data through vendors Janus does not control. The answer sets the data-governance architecture, what can be promised to clients such as Keppel and to PE counterparties under NDA, and whether parts of the knowledge layer must run on self-hosted or contractually ring-fenced models.

## Why This Matters

The answer sets the data-governance architecture, what can be promised to clients such as Keppel and to PE counterparties under NDA, and whether parts of the knowledge layer must run on self-hosted or contractually ring-fenced models.

## Evidence

> jdg-cr03 DXB Office: Now the question is, is that all that data we have, should we be sharing to the LLM?

## Expected Answer

A written data-classification and model-routing policy stating which classes of data may be sent to which external models, with an owner.

## Answer

Partial (2026-11-26): Principles exist: models are treated as interchangeable and defensibility sits in Janus's own data turned into knowledge (2026-07-20), and customer data and serving models stay in-market, with sensitive data not leaving the country (2026-07-21). Still missing: a written data-classification and model-routing policy with an owner.

Evidence: [[own-the-data-rent-the-model]], [[in-country-data-and-model-localisation-posture]], [[model-agnostic-ai-stack]]

## Sources

- [[2026-07-20-townhall-data-as-capital-ai-native-definition]]
