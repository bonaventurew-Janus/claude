---
type: source
source_type: laptop
title: meeting-intelligence
slug: meeting-intelligence
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\meeting-intelligence.md'
original_size: 782
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Internal tool agent spec for meeting intelligence — operational documentation for janus-brain, safe for department sharing."
---
> **Related:** [[janus-brain]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# meeting-intelligence

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/meeting-intelligence.md` on 2026-06-05._

# Meeting Intelligence Agent

Parses Fireflies meetings into durable knowledge.

Reads:
- Fireflies meeting records
- existing `people/<slug>/meetings/`
- `.state/last-sync.json`
- `.state/agent-ledger.jsonl`

Behavior:
- Detect last successful meeting fetch/parse.
- Queue all missed meetings after offline gaps.
- Parse at most 10 meetings per fire by default.
- Skip empty transcripts with a clear issue record.

Outputs:
- meeting notes
- decision records
- action items
- open questions
- people/vendor/project/concept stubs
- agent-ledger record with found/processed/remaining counts

Rules:
- Raw transcripts stay in Fireflies.
- Attribute claims to named people only when supported.
- Do not let Fireflies failure strand laptop queue completion.
