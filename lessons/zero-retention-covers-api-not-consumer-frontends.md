---
type: lesson
title: "Zero-Retention Guarantees Cover the Contract Surface, Not the Model"
slug: zero-retention-covers-api-not-consumer-frontends
created: 2026-08-27
updated: 2026-08-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: diego-shieldbase
sources: [2026-08-27-softbank-shieldbase-ai-adoption-seminar]
related: [prime-radiant, openai, anthropic, ai-registry]
confidence: high
---

# Zero-Retention Guarantees Cover the Contract Surface, Not the Model

## What happened

Frontier-model vendors' zero-retention promises apply only to API and enterprise plans; data entered through the consumer front end is retained and used under those products' terms.

## Why it matters

Janus treats captured operating knowledge as the asset it sells. If that knowledge reaches a model through a consumer front end rather than a zero-retention enterprise API, the protection everyone assumed is in place simply does not exist, and the IP argument behind the knowledge layer weakens.

## The pattern

Data-protection guarantees attach to the contracting surface, not to the model. The same model can be zero-retention over an enterprise API and training-eligible through its consumer chat interface, so the control point is which surface staff actually use, not which vendor is approved.

## Going forward

Classify company data by whether it may reach a frontier-model endpoint at all, opt in explicitly to zero retention on enterprise API plans, and route IP-sensitive material to self-hosted or open-source models or through a redaction proxy. Decide this before production rather than after.

## Watch for

Shadow usage, where colleagues paste company IP into consumer chat front ends outside any enterprise agreement; and per-tier vendor term changes that silently move a plan out of zero-retention scope.

## Source

- [[2026-08-27-softbank-shieldbase-ai-adoption-seminar]]

## Evidence

> Speaker 4: I think nowadays they have a zero retention policy. They do, but that only applies to APIs.
