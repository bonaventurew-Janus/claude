---
type: lesson
title: "Model availability is market-specific, so the product has to be model-agnostic"
slug: model-availability-is-market-specific-92824f
created: 2026-10-27
updated: 2026-10-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-10-27-ceo-roundtable]
related: [prime-radiant, endura, group-ai-tooling-policy]
confidence: high
---

# Model availability is market-specific, so the product has to be model-agnostic

## What happened

Which model you may use depends on the market: Endura's validation was that geopolitics decides model access, and clients want the same knowledge without choosing a model.

## Why it matters

It settles a product-positioning question that keeps recurring: Janus Digital is neither a model nor a front end but an add-on that carries the client's own knowledge. If the offering were tied to one model it would be unsellable in markets where that model is unavailable, and design partners have said directly that they will not put everything in one cloud.

## The pattern

In multi-market enterprise AI, model choice is a local regulatory and commercial variable, not an architectural constant. The durable layer is the client's own knowledge and context; the model underneath is swappable, and clients want to choose what leaves their premises.

## Going forward

Keep the orchestration layer model-agnostic by design and support selective rather than all-in cloud placement, including an on-premise or edge option for sensitive material.

## Watch for

Deployment and certification architectures that assume one model or one cloud region; and the related question of which market's rules apply to learner and certification data when a person moves.

## Source

- [[2026-10-27-ceo-roundtable]]

## Evidence

> Bonaventure Wong [104:18]: It's geopolitics in play and they want to have access to the same knowledge without the burden of picking which model to use.
