---
type: question
title: "Does Prime Radiant need its own component for reading and comprehension, or will model improvements cover it?"
slug: does-prime-radiant-need-its-own-component-for-reading-and-comprehension
created: 2026-11-09
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-10T05:46:25.569912+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-11-09-ai-native-ceo-decision-layer-value-metrics]
related: [prime-radiant]
---

# Does Prime Radiant need its own component for reading and comprehension, or will model improvements cover it?

## Context

Bonaventure connects the assistant to everything he uses, but finds it skips connected sources unless he names them, and ends up telling it to check Prime Radiant and then double-check elsewhere. Building a retrieval and comprehension layer is engineering the AI Office would have to fund and maintain; waiting for the model to improve costs nothing but leaves the gap open for an unknown period.

## Why This Matters

Building a retrieval and comprehension layer is engineering the AI Office would have to fund and maintain; waiting for the model to improve costs nothing but leaves the gap open for an unknown period.

## Evidence

> Bonaventure Wong: Do we need something just to be better in reading stuff, understanding or that model will take care of that

## Expected Answer

A technical assessment from the AI Office comparing forced retrieval against model-level improvement, ending in a build-or-wait decision.

## Answer

Partial (2026-11-26): The standing posture is model-agnostic. Janus treats frontier LLMs as interchangeable, puts its defensibility in its own data and knowledge (2026-07-20), and benchmarks models continuously. That leans towards relying on model improvements, but no source decides on a dedicated reading and comprehension component for Prime Radiant.

Evidence: [[own-the-data-rent-the-model]], [[stay-model-agnostic-and-benchmark-continuously]]

## Sources

- [[2026-11-09-ai-native-ceo-decision-layer-value-metrics]]
