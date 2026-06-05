---
type: source
source_type: laptop
title: extraction
slug: extraction
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\extraction.md'
original_size: 713
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Agent spec doc for janus-brain extraction agent; internal tooling documentation."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# extraction

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/extraction.md` on 2026-06-05._

# Extraction Agent

Converts source files to full-fidelity markdown.

Inputs:
- queue slice items of kind `laptop_file`, `obsidian_note`, `inbox_item`

Safe remediation:
- install or retry missing local extraction packages when the installer allows it
- retry PDF text extraction with OCR fallback
- skip encrypted/corrupt files with an issue record

Outputs:
- extracted markdown under `people/<slug>/sources/`
- extraction failure records in `.state/run-issues.jsonl`
- `.state/agent-ledger.jsonl`

Rules:
- Preserve full document bodies.
- Do not summarize documents.
- Do not send private file contents to external search.
- If extraction fails repeatedly, emit a remediation candidate.
