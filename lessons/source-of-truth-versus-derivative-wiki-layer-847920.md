---
type: lesson
title: Separate the source of truth from the wiki that explains it
slug: source-of-truth-versus-derivative-wiki-layer-847920
created: 2026-06-03
updated: 2026-06-03
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-06-03-training-certification-design-market-update]
related: [janus-brain-knowledge-architecture, obsidian]
confidence: high
---

# Separate the source of truth from the wiki that explains it

## What happened

The operational document store is the source of truth; the wiki holds the derivative how-and-why layer and its organisation, and must be notified when the underlying source changes or it drifts out of date.

## Why it matters

Conflating the two is how knowledge bases rot. If the wiki is treated as the record, the actual operational documents drift; if the wiki is treated as disposable, the explanation and navigation that make those documents usable are lost. Naming the boundary explicitly makes propagation a designed step rather than an accident, which matters most when both layers are consumed by AI as well as by people.

## The pattern

Two layers, one direction: a system of truth holding the actual artefacts, and a derivative layer holding explanation, linkage and navigation. Updates land in the source and propagate outward; the derivative layer must be able to detect that its source moved.

## Going forward

Define, for each knowledge domain, which store is the source of truth and which is derivative, and build an explicit propagation signal so the wiki learns when its source has changed rather than being manually re-synced.

## Watch for

Silent drift when the source is updated without the wiki being told. Also the reverse failure - edits made in the wiki that never get back into the source and become an unofficial second truth.

## Source

- [[2026-06-03-training-certification-design-market-update]]

## Evidence

> Speaker 3: What the wiki captures is the how and the why, which is kind of a derivative knowledge.
