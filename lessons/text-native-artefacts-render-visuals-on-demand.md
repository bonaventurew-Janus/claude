---
type: lesson
title: "Artefacts that AI must read and write should be text-native, with visuals rendered on demand"
slug: text-native-artefacts-render-visuals-on-demand
created: 2026-04-27
updated: 2026-04-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: michael-bruck
sources: [2026-04-27-ceo-ai-native-iso-strategy, sources/meetings/2026-05-08-iso-implentation.md, sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md]
related: [processes-as-text-specs, iso-implementation-is-top-priority, notion, figma, 2026-05-08-iso-implentation, 2026-04-27-ceo-ai-native-iso-strategy]
confidence: high
---

# Artefacts that AI must read and write should be text-native, with visuals rendered on demand

## What happened

Figma has no textual representation of its diagrams, so every read/write cycle through MCP is token-intensive and cannot be round-tripped by agents; a text-described flowchart format (the same technique used in HTML, PostScript and computer-aided design) can be rendered to a visual only when a human or auditor needs it.

## Why it matters

The choice of authoring format for process specs determines whether agents can cheaply read, modify and implement those processes at all. A visual-first format locks the company into expensive, lossy round-trips through MCP and makes agent-driven process change impractical; a text-first format keeps specs diffable, promptable and directly convertible into skills or code.

## The pattern

When an artefact has to be consumed and modified by both humans and AI, make the text representation canonical and treat the visual as a derived rendering. Humans still get the picture on demand (including a PDF for auditors), but the machine-readable form is the source of truth.

## Going forward

Author ISO process specs as precise markdown/text flow descriptions rather than in Figma, and select a repository on the basis of how well it stores and serves linked text that Claude can read and write; use Figma or an equivalent only as an embedded renderer.

## Watch for

The toolkit is not yet chosen — Notion cannot render graphics natively, so an embed step is still required; and the text format must stay precise enough to satisfy an ISO auditor's expectation of a simple flowchart.

## Source

- [[2026-04-27-ceo-ai-native-iso-strategy]]

## Evidence

> Michael Bruck: But the problem with figma is there's no textual representation of it, which means it's very token intensive.
