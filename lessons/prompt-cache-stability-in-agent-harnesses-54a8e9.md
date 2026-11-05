---
type: lesson
title: Treat prompt-cache stability as a first-class harness constraint
slug: prompt-cache-stability-in-agent-harnesses-54a8e9
created: 2026-10-28
updated: 2026-10-28
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-10-28-always-on-agent-infrastructure-challenges]
related: [prime-radiant, ai-native-infrastructure]
confidence: high
---

# Treat prompt-cache stability as a first-class harness constraint

## What happened

Prompt-cache stability is an engineering constraint, not a billing detail: tool definitions and system prompts are kept as static and in as fixed an order as possible, sections can be hashed so an A/B test does not reorder everyone else's prompt, and the server warms the cache while the user is still typing. A cache miss is treated as a bug.

## Why it matters

In an always-on system most tokens should be cached tokens; an innocuous prompt experiment or a reordered tool list can silently multiply the bill and slow every turn, and the failure is invisible without instrumentation.

## The pattern

Anything that varies the prefix of a prompt is a production change with a cost blast radius; fix the order, append rather than insert, and measure cache hit rate as a reliability metric.

## Going forward

Instrument cache hit rate wherever we run repeated agent turns, and review prompt or tool changes for prefix stability before shipping them.

## Watch for

A/B tests and feature flags that inject prompt fragments mid-prefix; adding or removing tools during a turn; cache windows expiring between user messages.

## Source

- [[2026-10-28-always-on-agent-infrastructure-challenges]]

## Evidence

> Speaker 1 [43:56]: "you can almost hash each section and always keep a fixed order"
