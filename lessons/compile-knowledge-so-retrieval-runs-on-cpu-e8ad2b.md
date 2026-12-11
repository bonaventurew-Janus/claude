---
type: lesson
title: "Compile knowledge once so retrieval runs on CPU, not on tokens"
slug: compile-knowledge-so-retrieval-runs-on-cpu-e8ad2b
created: 2026-07-06
updated: 2026-07-06
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: jehad-altoutou
sources: [2026-07-06-ai-native-ceo-alexandria-knowledge-vault]
related: [prime-radiant, institutional-memory-wiki, ai-retrieval-needs-a-relational-accelerator-at-scale, context-layer-not-model-is-the-enterprise-ai-gap]
confidence: high
---

# Compile knowledge once so retrieval runs on CPU, not on tokens

## What happened

The system is unusually token-efficient because it walks the knowledge tree with ordinary CPU search rather than launching a vector search per query; the LLM is only invoked once, at the end, to compose the answer from what was found.

## Why it matters

It turns AI cost from a metered, unpredictable token bill into a fixed cost per seat, which is what makes rolling the system out to every department and to Slack financially safe. Heavy programming use has not required a single top-up, which is direct evidence rather than projection.

## The pattern

Pay the cost of digesting raw material into structured, navigable knowledge once, up front. Then retrieval is deterministic filesystem traversal on cheap compute, and the expensive model is only called to synthesise the final answer over an already-narrowed context.

## Going forward

Prefer compiled, navigable knowledge structures over RAG vector stores for internal company knowledge, and budget AI tooling per seat rather than per query.

## Watch for

Tree search degrades as the corpus grows without curation, and the efficiency claim was observed on single-user testing -- it needs re-measuring under multi-department and Slack load before the fixed-per-seat assumption is relied on commercially.

## Source

- [[2026-07-06-ai-native-ceo-alexandria-knowledge-vault]]

## Evidence

> Jehad Altoutou: because it's digested and compiled into knowledge from the raw data, it's surprisingly efficient
