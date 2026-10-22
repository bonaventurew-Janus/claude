---
type: decision
title: Keep company knowledge in Prime Radiant rather than adopting NotebookLM
slug: prime-radiant-as-knowledge-system-over-notebooklm
created: 2026-06-17
updated: 2026-06-17
departments: [ai-office, engineering, finance, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: [2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]
related: [prime-radiant, notebooklm, google-drive]
audience: department
captured_by: bonaventure-wong
confidence: high
---
# Keep company knowledge in Prime Radiant rather than adopting NotebookLM

## Decision

Company knowledge stays inside Prime Radiant; NotebookLM is rejected as the knowledge store and will not be used to build presentations or to bridge Google Drive, calendar and email content into the company brain.

## Why

Prime Radiant was built specifically because NotebookLM was not adequate for this job, and moving back would be a step backwards in capability, including the inability to generate the markdown that the vault runs on. The counter-proposal to bridge NotebookLM via the Google AI Studio API was heard and rejected in the meeting, with the discussion routed offline. Keeping one knowledge store also avoids splitting provenance across two systems.

## Evidence

> jdg-cr03 DXB Office: if we do that we want to keep all this information within the prime radiant.

## When

2026-06-17 · meeting [[2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]] · decided by [[bonaventure-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout|2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]] — `sources/meetings/2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout.md`
