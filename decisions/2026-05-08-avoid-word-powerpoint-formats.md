---
type: decision
title: Move away from Word/PowerPoint generation toward text formats
slug: 2026-05-08-avoid-word-powerpoint-formats
created: 2026-05-08
updated: 2026-05-08
departments: [office-of-ceo]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: [2026-05-08-iso-implentation]
related: [iso-implementation, ai-native-methodology]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# Move away from Word/PowerPoint generation toward text formats

## Decision

The team will avoid having AI produce proprietary Word/PowerPoint files and instead standardize on text-based formats (markdown, Mermaid, etc.).

## Why

Generating PowerPoint/Word with Claude is inefficient and expensive: it spins up Python scripts, burns many tokens on a proprietary format, and self-corrects via screenshots. Text formats are cheaper, faster, and directly readable by the AI brain.

## Evidence

> Rosa Wu: We got to get away from that. It's just going to cost us a fortune processing and it's also very slow.

## When

2026-05-08 · meeting [[2026-05-08-iso-implentation]] · decided by [[bonaventure-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[2026-05-08-iso-implentation]] — `people/bonaventure-wong/meetings/2026-05-08-iso-implentation.md`
