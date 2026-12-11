---
type: question
title: How will learning and information be shared back across ten independently runnin
slug: how-will-learning-and-information-be-shared-back-across-ten-independentl
created: 2026-06-04
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-30T04:15:36.889119+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-04-catch-up-am]
related: []
---

# How will learning and information be shared back across ten independently running, jurisdiction-isolated country models?

## Context

The models must be built and run in-country because they touch sensitive infrastructure, and Janus is roughly twelve months from forking them apart. Bonaventure named the sharing dimension as an added problem on top of the LLM siloing problem but did not resolve it. If the ten models cannot pool what they learn, the franchise structure produces ten mediocre local models instead of one compounding global asset, which undermines the core thesis that the technology nucleus is the thing worth protecting. It is an architecture decision that has to be made before the fork, not after.

## Why This Matters

If the ten models cannot pool what they learn, the franchise structure produces ten mediocre local models instead of one compounding global asset, which undermines the core thesis that the technology nucleus is the thing worth protecting. It is an architecture decision that has to be made before the fork, not after.

## Evidence

> Bonaventure Wong: going across 10 countries, that adds another dimension of sharing and that information back.

## Expected Answer

An architecture decision on cross-jurisdiction federation - what can lawfully move between models (weights, benchmarks, anonymised patterns, nothing) and what mechanism carries it.

## Answer

Partial (2026-11-26): Under the federation-of-models architecture, each market runs its own model with no cross-market raw-data training, while a shared financial and reporting layer aggregates outputs. Internally, departmental Prime Radiant instances share information across each other. How model learning flows back across markets is not specified.

Evidence: [[federation-of-models]], [[federated-departmental-prime-radiant-instances]]

## Sources

- [[2026-06-04-catch-up-am]]
