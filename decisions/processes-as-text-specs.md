---
type: decision
title: "Capture processes as text specs, render visuals on demand"
slug: processes-as-text-specs
created: 2026-04-27
updated: 2026-04-27
departments: [office-of-ceo]
status: resolved
owner: michael-bruck
decided_by: michael-bruck
sources: [2026-04-27-ceo-ai-native-iso-strategy, sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md]
related: [2026-04-27-ceo-ai-native-iso-strategy]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# Capture processes as text specs, render visuals on demand

## Decision

Business processes will be captured as text/markdown specs that AI can read and write, rendering to a visual flowchart or PDF only when a human or audit needs to see it.

## Why

Figma has no textual representation and is token-intensive for Claude to read/write via MCP. A text-describable format (like markup/HTML/PostScript) is cheaper for agents to process and can still be rendered to a flowchart visually, which is what ISO audits need as output.

## Evidence

> Michael Bruck: it'll be written out in English. You do this, this, that... probably markdown format

## When

2026-04-27 · meeting [[2026-04-27-ceo-ai-native-iso-strategy]] · decided by [[michael-bruck]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-04-27-ceo-ai-native-iso-strategy|2026-04-27-ceo-ai-native-iso-strategy]] — `sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md`
