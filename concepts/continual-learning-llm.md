---
type: concept
title: "Continual-Learning LLM Wiki"
slug: continual-learning-llm
created: 2026-09-27
captured_by: bonaventure-wong
updated: 2026-09-27
status: active
audience: department
confidence: high
created_by: concept-quality-review
sources: [2026-06-11-meeting-discussion-with-jon, 2026-06-16-ai-native-ceo, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-06-11-ai-native-stack-intro-jono-austin]
related: [janus-brain-knowledge-architecture]
---

# Continual-Learning LLM Wiki

## Definition

Janus's approach to building institutional/AI memory (the Prime Radiant knowledge base itself): rather than retrieval-augmented generation (RAG) over static documents, meeting transcripts and domain knowledge are continuously ingested and distilled into a markdown-based wiki that models read and update, so the knowledge base itself improves with each new meeting or piece of research.

## Why This Matters

This is literally the operating principle of the vault this review is running inside of -- it is how Janus intends institutional memory to scale coherently across 10-20 countries without every new market having to relearn context from scratch, and it directly shaped concrete build decisions (markdown+GitHub over RAG, Prime Radiant as the feedback target) rather than being a passing buzzword.

## Janus Examples

- In the 2026-06-11 meeting with Jono Austin, Michael (DXB AI-native team) described the institutional memory system as a markdown-based LLM wiki with continual learning that ingests meeting transcripts and syncs via GitHub, explicitly arguing this continual-learning loop outperforms one-shot RAG queries for knowledge retention.
- In the 2026-06-16 AI-native CEO meeting, the team decided to 'implement continual learning loop: feed deep research, domain knowledge, and client data back into Prime Radiant to strengthen the knowledge base over time' -- the same mechanism applied directly to this vault.

## Evidence

- `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- `sources/meetings/2026-06-16-ai-native-ceo.md`

## Related

- [[janus-brain-knowledge-architecture]]

## Sources

- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin|2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`
