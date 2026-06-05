---
type: source
source_type: laptop
title: enrollment-orchestrator
slug: enrollment-orchestrator
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\enrollment-orchestrator.md'
original_size: 905
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Agent spec doc for the janus-brain skill; internal tooling documentation."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# enrollment-orchestrator

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/enrollment-orchestrator.md` on 2026-06-05._

# Enrollment Orchestrator

Owns the full `/janus-brain` run.

Reads:
- `.state/last-sync.json`
- `.state/enrollment-queue.jsonl`
- `.state/agent-ledger.jsonl`
- `.state/run-issues.jsonl`
- `~/.config/janus-brain/autopilot.yaml`

Dispatches:
- source-discovery
- extraction
- sensitivity-classifier
- meeting-intelligence
- graph-linker
- evolution
- remediation
- health-qa

Rules:
- Start with `git pull --rebase`.
- Never let specialists edit concurrently.
- Specialists write JSON manifests only unless explicitly operating through a deterministic applier.
- Complete and push laptop queue work before best-effort Fireflies parsing.
- Never advance a last-sync timestamp for a failed scope.
- Stop before push on blocker issues.
- Append an `agent-ledger` record for every fire and every completed slice.

Output:
- bounded work orders
- run reports
- git commit/push
