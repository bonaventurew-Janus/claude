---
type: source
source_type: laptop
title: janus-brain-bootstrap — README
slug: readme-2
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.95
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\README.md'
original_size: 956
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Canonical README for janus-brain-bootstrap agents directory — public repo doc by convention."
---
> **Related:** [[janus-brain]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# janus-brain-bootstrap — README

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/README.md` on 2026-06-05._

# Janus Brain Multi-Agent Layer

The orchestrator owns every run. Specialist agents are bounded workers that
read durable vault state, produce JSON manifests, and never commit directly.

Durable memory lives in:

- `.state/last-sync.json` - last successful source-scope timestamps.
- `.state/enrollment-queue.jsonl` - pending/in-progress/done work.
- `.state/agent-ledger.jsonl` - what each specialist saw and did.
- `.state/run-issues.jsonl` - failures, blockers, and remediation notes.
- `.state/last-status.json` - committed admin health snapshot.

Standard fire:

1. Orchestrator reads state and catch-up context.
2. Source discovery updates the queue.
3. Orchestrator claims a bounded slice.
4. Specialists produce manifests.
5. Deterministic appliers write the vault.
6. Health gate verifies privacy/link/schema safety.
7. Orchestrator commits and pushes.

Agents do not rely on chat history. They read ledgers and manifests.
