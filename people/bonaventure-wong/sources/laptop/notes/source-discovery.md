---
type: source
source_type: laptop
title: source-discovery
slug: source-discovery
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.88
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\source-discovery.md'
original_size: 772
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Janus-brain source-discovery agent spec; internal tooling documentation with no personal or credential content."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# source-discovery

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/source-discovery.md` on 2026-06-05._

# Source Discovery Agent

Finds new work since the last successful scan.

Reads:
- `.state/last-sync.json`
- `config/exclude-paths.txt`
- `config/exclude-patterns.txt`
- Obsidian local state
- Fireflies fetch state
- laptop filesystem scope from `autopilot.yaml`

Writes:
- `.state/enrollment-queue.jsonl`
- `.state/last-sync.json` only for scopes that completed successfully
- `.state/agent-ledger.jsonl`

Catch-up behavior:
- If a scope is older than 4 days, mark the fire as `catch-up`.
- If a scope is older than 14 days, mark it as `recovery`.
- Enqueue all missed deltas, but do not force processing in one fire.

Forbidden:
- Reading private cloud placeholders that are offline/reparse points.
- Advancing timestamps after partial failure.
