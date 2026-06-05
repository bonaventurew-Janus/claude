---
type: source
source_type: laptop
title: AGENTS
slug: agents
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.95
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\AGENTS.md'
original_size: 1525
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Canonical AGENTS.md project documentation file for the janus-brain-bootstrap repo; public-repo-style instruction doc with no credentials or personal data."
---
> **Related:** [[janus-brain-bootstrap]], [[janus-brain]], [[prime-radiant]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# AGENTS

_Extracted from `Documents/janus-brain-bootstrap/AGENTS.md` on 2026-06-05._

# Janus Brain Bootstrap - Agent Instructions

This repo packages `/janus-brain`, the Janus Prime Radiant enrollment and
ongoing knowledge-maintenance skill.

## Operating Model

Use the multi-agent architecture documented in `skills/janus-brain/agents/`.
The orchestrator owns the run. Specialist agents produce bounded JSON
manifests. Deterministic scripts apply changes. Lint/health gates verify before
commit/push.

Durable state lives in each vault under `.state/`; do not rely on chat memory.
Read `last-sync.json`, `enrollment-queue.jsonl`, `agent-ledger.jsonl`,
`run-issues.jsonl`, and `last-status.json` when reasoning about catch-up work.

## Safety Rules

- Never delete or rewrite user data unless explicitly requested.
- Never promote `people/<slug>/private/` content to dept-visible content
  without explicit human approval.
- Never send raw private employee content to external search.
- Prefer evidence-linked pages, `related:`, `sources:`, and wikilinks over broad
  rewrites.
- Stop before push if blocker issues exist.

## Validation

Before committing changes to scripts/docs:

```bash
find . -name '*.sh' -print0 | xargs -0 -n1 bash -n
env PYTHONPYCACHEPREFIX=/tmp/janus-brain-pycache python3 -m compileall skills/janus-brain/scripts
python3 skills/janus-brain/scripts/walk-and-filter.py --self-test
python3 skills/janus-brain/scripts/_content_fingerprint.py --self-test
git diff --check
```

PowerShell validation requires `pwsh`; if unavailable on macOS, say so.
