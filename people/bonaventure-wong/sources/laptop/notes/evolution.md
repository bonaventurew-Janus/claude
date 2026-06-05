---
type: source
source_type: laptop
title: evolution
slug: evolution
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\evolution.md'
original_size: 644
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Agent spec doc for janus-brain evolution agent; internal tooling documentation."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# evolution

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/evolution.md` on 2026-06-05._

# Evolution Agent

Keeps the brain improving after enrollment.

Reads:
- `.state/evolution-candidates.json`
- `pulse/*-evolution-candidates.md`
- relevant vault pages
- `.state/agent-ledger.jsonl`

Actions:
- answer open questions when the answer already exists in the vault
- strengthen decision chains
- reduce orphaning
- identify stale claims
- create follow-up questions for missing evidence

Rules:
- Evidence first.
- No invented answers.
- No private content promotion.
- Prefer small link/evidence edits over broad rewrites.

Limits per fire:
- 10 open questions
- 20 link repairs
- 20 weak-source retargets
