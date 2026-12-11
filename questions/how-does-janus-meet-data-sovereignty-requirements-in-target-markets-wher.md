---
type: question
title: How does Janus meet data-sovereignty requirements in target markets where AWS ha
slug: how-does-janus-meet-data-sovereignty-requirements-in-target-markets-wher
created: 2026-06-11
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-28T13:23:36.757010+00:00"
captured_by: bonaventure-wong
raised_by: jdg-cr02
sources: [2026-06-11-meeting-discussion-with-jon-ngcvvp]
related: [data-sovereignty]
---

# How does Janus meet data-sovereignty requirements in target markets where AWS has no presence?

## Context

Michael raised multi-cloud as a requirement rather than a preference, driven by expansion into markets with local data rules and no hyperscaler presence. Jono's response was that this needs someone sitting down with an architectural mindset, because LLMs are poor at this class of trade-off and each model is biased toward one provider. It sets the platform architecture for the whole expansion programme and decides whether the memory system and client deployments can even be offered in some markets. Getting it wrong late means rebuilding the deployment model after entering a market.

## Why This Matters

It sets the platform architecture for the whole expansion programme and decides whether the memory system and client deployments can even be offered in some markets. Getting it wrong late means rebuilding the deployment model after entering a market.

## Evidence

> jdg-cr02 DXB Office [51:35]: there may be countries that we want to operate in that have data sovereignty rules and they don't have aws

## Expected Answer

A platform architecture decision naming the cloud-agnostic deployment approach and the per-market hosting options, produced by a human architect rather than a model.

## Answer

Partial (2026-11-26): The posture keeps data and the model in-country with per-market forks (2026-07-10, 2026-07-21). Azure is an alternative cloud for some markets. Where onshore infrastructure is required or AWS/Azure could be excluded, the per-market raise is sized up (2026-08-04) so local capital funds the build. A concrete hosting answer for a specific no-AWS market is not recorded.

Evidence: [[in-country-data-and-model-localisation-posture]], [[per-market-forked-deployment-no-cross-border-operating-data]], [[raise-per-market-capital-target-above-uk-baseline]], [[azure]]

## Sources

- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]]
