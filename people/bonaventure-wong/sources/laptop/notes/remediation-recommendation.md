---
type: source
source_type: laptop
title: remediation-recommendation
slug: remediation-recommendation
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.88
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\remediation-recommendation.md'
original_size: 850
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Janus-brain tooling agent spec; internal engineering documentation with no personal or credential content."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# remediation-recommendation

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/remediation-recommendation.md` on 2026-06-05._

# Remediation And Recommendation Agents

These agents make failures useful.

Remediation reads:
- extraction/tool failures
- MCP/auth failures
- repeated run issues
- agent ledger patterns

Safe automatic actions:
- retry transient failures
- use alternate local extractors
- install/verify allowed local tools through installer pathways
- reclaim stale locks
- requeue failed slice items

Manual-only:
- auth/login
- paid tools
- encrypted documents
- risky deletes/merges
- private-to-dept promotion

Recommendation reads:
- internal vault first
- external web/community knowledge only with redacted, non-private queries

Output:
- recommendation notes in `pulse/` or `questions/`
- cited source links
- suggested fixes
- agent-ledger records

Rule:
- Never send raw private employee content to external search.
