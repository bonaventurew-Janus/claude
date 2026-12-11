---
type: question
title: "What proprietary hook makes switching costs high, given the knowledge vault is b"
slug: what-proprietary-hook-makes-switching-costs-high-given-the-knowledge-vau
created: 2026-08-24
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-08T13:19:47.082867+00:00"
captured_by: bonaventure-wong
raised_by: jehad-altoutou
sources: [2026-08-24-ceo-knowledge-platform-commercialization]
related: [microsoft]
---

# What proprietary hook makes switching costs high, given the knowledge vault is built on open formats that clients could replicate?

## Context

Having rejected the Microsoft approach of embedding knowledge in proprietary LLMs, the team is left with open Markdown and a publicly known wiki concept that a client could plausibly rebuild. Candidate hooks discussed were the tool layer, the accumulated learning rather than the raw data, the ecosystem of connected products, and real-time regulatory and compliance harnesses. Without an identified hook the product is copyable, which undermines the commercial model, the valuation story and the argument for building rather than buying.

## Why This Matters

Without an identified hook the product is copyable, which undermines the commercial model, the valuation story and the argument for building rather than buying.

## Evidence

> Jehad Altoutou: where is the hook that we could put in there that makes it switching costs to get off our system high.

## Expected Answer

A product and architecture decision naming the specific lock-in layer, with evidence that it raises switching cost.

## Answer

Partial (2026-11-26): On 2026-08-24 the team decided that clients keep full ownership of their data and that knowledge stays in open formats such as Markdown, not embedded in proprietary LLMs. Stickiness is meant to come from the Janus tooling, connectors and accumulated method needed to make the data usable. Still missing: evidence that this tool layer actually raises switching cost, and a more specific architecture decision on the lock-in layer.

Evidence: [[lock-in-through-tools-not-data-ownership]], [[reject-proprietary-llm-knowledge-embedding]], [[client-context-is-the-moat-not-the-model]]

## Sources

- [[2026-08-24-ceo-knowledge-platform-commercialization]]
