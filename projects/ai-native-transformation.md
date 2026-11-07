---
type: project
title: Ai Native Transformation
slug: ai-native-transformation
created: 2026-06-11
updated: 2026-09-28
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-06-11-meeting-discussion-with-jon, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-10-19-townhall]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-28
stub_fill_body_sha: a9c2f5c5b23143f3
---

# Ai Native Transformation

## Goal

[[michael-bruck]]'s broad mandate from [[bonaventure-wong]] to change how Janus operates using AI: build institutional-memory and knowledge systems, evaluate and build/extend AI tooling (agent frameworks, CRM, website), and eventually commercialise the internal build-out outward as a product/service offering — selling AI agents as a service from finance into marketing, HR, certification, training and education.

## Key decisions

- [[markdown-llm-wiki-over-rag-for-institutional-memory]] — institutional memory built as a markdown LLM wiki, not RAG
- [[reject-salesforce-for-marketing-crm]] — Salesforce ruled out for the marketing CRM
- [[claude-generated-html-decks-replace-powerpoint]] — presentations generated as HTML by Claude, printed to PDF
- [[guard-non-technical-access-behind-containerized-agent]] — non-technical staff reach the memory system through a guarded agent, not Claude Cowork directly

## Status

- As of 2026-06-11, active. The institutional-memory system (markdown + Obsidian LLM wiki, ingesting Fireflies transcripts and Linear project data) is a working proof of concept, not production: it runs on individual devices, suffers Git-lock contention under concurrent use, and has already been broken once by a non-technical user. Agreed direction: move it to cloud containers, guard non-technical access behind [[nanobot]] (Slack front end), and evaluate hermes as a provider-agnostic agent-abstraction layer. The build-versus-buy needle has swung toward building/extending open source rather than buying enterprise suites. The AI Office remains a two-person team; recruiting a full-stack/DevOps engineer is in progress.

## Open questions

- What is the coordination layer connecting individual, department and company-wide memory?
- How do satellite offices across 10-20 countries stay connected to a deliberately thin central knowledge base?
- How does Janus meet data-sovereignty requirements in markets without AWS presence?

## Related projects

- [[institutional-memory-wiki]] — the markdown LLM wiki at the core of this transformation
- [[marketing-crm-selection]] — CRM selection running as part of the same build-vs-buy shift
- [[janus-website-rebuild]] — website rebuild under the same architecture review from Jono Austin
- [[lucena-onboarding]] — a client-onboarding workstream running on the same institutional-memory tooling
- [[prime-radiant]] — the vault implementation underlying the transformation

## Sources

(Auto-populated by `backlink-sources-to-entities.py`.)
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon|2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[sources/meetings/2026-10-19-townhall|2026-10-19-townhall]] — `sources/meetings/2026-10-19-townhall.md`

---

_Stub created from meeting [[2026-06-11-meeting-discussion-with-jon]] on 2026-06-11._
_Mention context:_ Michael's broad mandate from Bonaventure to change how the company operates using AI
