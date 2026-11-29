---
type: project
title: Institutional Memory Wiki
slug: institutional-memory-wiki
created: 2026-06-11
updated: 2026-09-26
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-07-06-ai-native-ceo-alexandria-knowledge-vault, 2026-06-11-meeting-discussion-with-jon, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-06-11-ai-native-stack-intro-jono-austin, sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault.md, sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md]
related: [2026-07-06-ai-native-ceo-alexandria-knowledge-vault, 2026-06-11-meeting-discussion-with-jon-ngcvvp]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-26
stub_fill_body_sha: e66659940d48c225
---

# Institutional Memory Wiki

## Goal

Build an institutional-memory system that captures the firm's own work product — meeting transcripts, documents, code — as a queryable, continually-learning knowledge base, so judgement and context survive beyond the people who produced them. As described on 2026-06-11, the approach is a markdown-based "LLM wiki" with a continual-learning loop (each meeting feeds back into the wiki, the model distills knowledge) syncing via GitHub, explicitly favoured over one-shot RAG retrieval. By 2026-07-06 the same effort had proven itself on a concrete slice — a tech-stack knowledge system that ingested the whole code base and supporting documents and correctly answered a real engineering question without exposing source code — and was the basis for a proposed follow-on: a centralised shared vault (working name "Alexandria") that departments subscribe to alongside their own local vaults.

## Key decisions

- llm-wiki-continual-learning — institutional memory via a markdown LLM wiki with continual learning, not RAG (2026-06-11)
- adopt-hermes-framework — evaluate Hermes as the agentic framework for safer, non-technical access to the system (2026-06-11)
- centralised-shared-knowledge-vault-for-tech-stack — put tech-stack knowledge in one centralised shared vault rather than copied per person (2026-07-06)
- github-canonical-with-cloud-and-local-vaults — GitHub becomes the canonical record, with cloud and on-device sync (2026-07-06)
- blooms-taxonomy-as-learning-framework — adopt Bloom's Taxonomy so the system's certification content reaches apply/create levels, not just memorisation (2026-07-06)

## Status

- As of 2026-06-11, early-stage and exploratory: Michael (DXB AI-native team) and Jono Austin (external advisor) were introduced to collaborate on scaling it. Open problems reported at that point were git lock contention when multiple people push/pull the wiki simultaneously, and brittleness when the system runs on-device (laptop), requiring engineer intervention rather than being safe for non-technical users. The stated goal was to prove the system in production before scaling knowledge-base connectivity to 10-20 countries by year end.
- As of 2026-07-06, the tech-stack slice of the system was reported proven: it ingested the full code base and documents and correctly answered a real test question (how sensor data is stored — Redis collection, Kafka transport, cloud processing) without the underlying source code being exposed, and is described as unusually token-efficient because it walks the knowledge tree with CPU search rather than a vector search per query. On the back of that, the team proposed folding this work into a new centralised vault ("Alexandria") that departments would subscribe to in addition to their own local vault, with role-based access control and GitHub as the canonical master record — but the exact access mechanism remained unresolved. Separately, the expert-system answers still need sign-off from Rosa Wu, Lysander Liu and Spike before being relied on, and Emma McCall's certification syllabus (meant to use Bloom's Taxonomy on top of this system) is blocked on more subject-matter-expert time.

## Open questions

- What mechanism will actually grant departments access to the shared centralised vault alongside their own local vault? (raised 2026-07-06, unresolved)
- How should the institutional-memory system be coordinated and synchronised across department-level and company-wide hierarchies? (raised 2026-06-11)
- How should non-technical users safely access and modify the system without breaking it, given today's on-device brittleness? (raised 2026-06-11)

## Related projects

- [[prime-radiant]] — Janus's knowledge-base vault pattern; a 2026-07-06 source lists Prime Radiant and this project side by side as related, and Prime Radiant's own page already lists this project as part of "the internal build". See notes on likely overlap.
- [[department-federation]] — the cross-vault publish/subscribe model floated for Alexandria overlaps directly with department federation's subscription concept.
- [[ai-native-infrastructure]] — the broader mandate this wiki work sits under, per the 2026-06-11 source.
- [[global-expansion-2026]] — the 10-20 country scaling goal this system was meant to support by year end.
- [[certification-programme]] — Emma McCall's Bloom's-Taxonomy syllabus, blocked on SME time, is meant to run on top of this knowledge system.

## Sources

- [[sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault|2026-07-06-ai-native-ceo-alexandria-knowledge-vault]] — `sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon|2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin|2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`
