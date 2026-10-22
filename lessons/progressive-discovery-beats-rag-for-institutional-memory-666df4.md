---
type: lesson
title: Progressive discovery over plain markdown beats RAG for institutional memory
slug: progressive-discovery-beats-rag-for-institutional-memory-666df4
created: 2026-06-11
updated: 2026-06-11
captured_by: bonaventure-wong
audience: department
departments: [ai-office, office-of-ceo]
status: observed
stated_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon]
related: [institutional-memory-wiki, prime-radiant, markdown-llm-wiki-over-rag-for-institutional-memory, claude]
confidence: high
---

# Progressive discovery over plain markdown beats RAG for institutional memory

## What happened

A markdown wiki with front matter, an index, a CLAUDE.md rulebook, link linting and grep-based progressive discovery outperforms RAG for institutional memory: the model walks the index and loads exactly the right context, and the corpus distils further with every ingestion instead of re-running a one-shot vector search. Janus already holds several thousand files organised this way.

## Why it matters

It settles the core architecture question for company memory. RAG is the default reflex for 'search our documents', but it degrades to dull semantic matching over a vector store and forgets between queries; a linted, indexed markdown corpus accumulates value and stays inspectable, model-agnostic and cheap. This directly determines what Janus can sell as AI agents as a service.

## The pattern

Store knowledge as plain text with structured front matter, put a rulebook and an index above it, and let the agent discover progressively via grep and links instead of embedding everything. Intelligence lives in the organisation of the corpus and the lint discipline, not in the retrieval engine.

## Going forward

Keep the vault in markdown with enforced front matter and lint for broken links and orphaned nodes; do not introduce a vector store for company memory. Treat index quality and front-matter discipline as the maintained asset.

## Watch for

Context windows are finite, so index hygiene is load-bearing — orphaned nodes and broken links silently degrade retrieval. Multi-user Git contention and manual lint upkeep are the real scaling risks, not model capability.

## Source

- [[2026-06-11-meeting-discussion-with-jon]]

## Evidence

> jdg-cr02 DXB Office [17:28]: But the fact that with a simple grep in Unix, it can find the right files that are related in an index
