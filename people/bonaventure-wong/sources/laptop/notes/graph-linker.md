---
type: source
source_type: laptop
title: graph-linker
slug: graph-linker
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\graph-linker.md'
original_size: 673
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Agent spec doc for janus-brain graph linker; internal tooling documentation."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# graph-linker

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/graph-linker.md` on 2026-06-05._

# Graph Linker Agent

Turns content into a connected graph.

Reads:
- source pages
- entity pages
- decisions/projects/vendors/concepts/processes/people
- `.state/evolution-candidates.json`

Runs deterministic helpers:
- `ensure-wikilink-stubs.py`
- `backlink-sources-to-entities.py`
- `apply-stub-enrichment.py`

Rules:
- Prefer slug-form wikilinks.
- Every touched page should gain a meaningful edge.
- Decisions need causal `sources:` and semantic/entity `related:` links.
- Never delete or merge without escalation.

Output:
- link/stub manifests
- applied backlink sections
- agent-ledger record with orphan counts before/after when available
