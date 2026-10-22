---
type: decision
title: "Institutional memory built as a markdown LLM wiki, not RAG"
slug: markdown-llm-wiki-over-rag-for-institutional-memory
created: 2026-06-11
updated: 2026-06-11
departments: [ai-office, office-of-ceo]
status: resolved
owner: michael-bruck
decided_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon, 2026-06-11-meeting-discussion-with-jon-ngcvvp]
related: [obsidian, claude]
audience: department
captured_by: bonaventure-wong
confidence: high
---

# Institutional memory built as a markdown LLM wiki, not RAG

## Decision

Janus's institutional memory is built as a linted markdown/Obsidian wiki with front matter, an index and a CLAUDE.md rulebook, retrieved by progressive discovery and grep, rather than as a RAG/vector-search system.

## Why

Michael Bruck had previously played with RAG and found it 'very dull' — semantic search over a vector database returns whatever the index happens to match, one query at a time. The wiki instead accumulates: each meeting transcript and Linear update is ingested and distilled back into linked notes, so the system gets better the more it is used rather than re-searching from scratch. Markdown keeps the corpus model-agnostic (Claude, Gemini via Antigravity, GPT-5 can all be swapped in) and plain text scales, which matters because context windows are still finite and the vault already holds several thousand files. The cost is that retrieval quality depends on disciplined front matter, indexing and lint hygiene.

## Evidence

> jdg-cr02 DXB Office [16:55]: So RAG doesn't work well for that.

## When

2026-06-11 · meeting [[2026-06-11-meeting-discussion-with-jon]] · decided by [[michael-bruck]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-06-11-meeting-discussion-with-jon|2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
