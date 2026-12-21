---
type: decision
title: n8n runs self-hosted on Hostinger at fixed cost for development
slug: n8n-hosted-on-hostinger-for-development
created: 2026-04-27
updated: 2026-04-27
departments: [office-of-ceo]
status: resolved
owner: michael-bruck
decided_by: michael-bruck
sources: [2026-04-27-ceo-ai-native-iso-strategy, sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md]
related: [hostinger, 2026-04-27-ceo-ai-native-iso-strategy]
audience: department
captured_by: bonaventure-wong
confidence: medium
---

# n8n runs self-hosted on Hostinger at fixed cost for development

## Decision

The n8n automation stack is self-hosted on a Hostinger server (Malaysia data centre) at a fixed hosting cost for the development phase, rather than on a managed alternative.

## Why

Michael evaluated several alternatives and rejected them because the DevOps overhead was too high and too expensive for a team with no infrastructure or DevOps function yet. Self-hosting turns a variable per-run cost into a fixed hosting cost, and n8n runs on any Linux VPS so the setup ports easily once production needs to move to client-owned clouds. Hostinger was chosen on good reviews plus prior in-house experience; provisioning complexity is deliberately deferred until an infrastructure team exists.

## Evidence

> Michael Bruck: It's a vendor called hostinger.

## When

2026-04-27 · meeting [[2026-04-27-ceo-ai-native-iso-strategy]] · decided by [[michael-bruck]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-04-27-ceo-ai-native-iso-strategy|2026-04-27-ceo-ai-native-iso-strategy]] — `sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md`
