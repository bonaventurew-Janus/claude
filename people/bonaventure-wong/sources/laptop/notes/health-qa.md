---
type: source
source_type: laptop
title: health-qa
slug: health-qa
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.85
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\health-qa.md'
original_size: 507
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Agent spec doc for janus-brain health QA agent; internal tooling documentation."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# health-qa

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/health-qa.md` on 2026-06-05._

# Health QA Agent

Final gate before commit/push.

Runs:
- `lint-vault.py`
- `queue-status.py`
- `health-snapshot.py`
- `write-last-run-report.py`

Checks:
- blocker issues
- failed queue growth
- orphan/broken-link drift
- stale rescan scopes
- missing auto-sync evidence
- agent-ledger recent failures

Rules:
- Block push on privacy/security blockers.
- Warn but continue for bounded backlog.
- Write committed `.state/last-status.json`.
- Summarize what changed and what remains.
