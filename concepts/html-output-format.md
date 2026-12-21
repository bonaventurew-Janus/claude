---
type: concept
title: "HTML Output Format"
slug: html-output-format
created: 2026-09-27
updated: 2026-09-27
status: active
audience: department
confidence: high
created_by: concept-quality-review
sources: [2026-05-12-ai-native-ceo, readme-1, 2026-06-03-training-certification-design-market-update, sources/meetings/2026-05-12-ai-native-ceo.md]
related: [2026-05-12-ai-native-ceo]
captured_by: claude
---

# HTML Output Format

## Definition

HTML output format is Janus's adopted standard for building decks, dashboards, and client deliverables as raw HTML (rendered to PDF for delivery) instead of PowerPoint, chosen because it is faster to produce and cheaper on LLM tokens, enforced through a hardened template, an automated brand lint, and a render pipeline.

## Why This Matters

It is a deliberate operating decision, not just a tool preference, that changed how every client-facing deck at Janus gets produced, and it depends on and enforces the corporate-identity rules (typography, palette, logo lockups) via an automated lint before anything ships to a client.

## Janus Examples

- In the 2026-05-12 meeting with Michael Bruck, Bonaventure and Michael agreed to 'adopt HTML as a standard output/rendering format (decks, dashboards) instead of PowerPoint because it is faster and cheaper on tokens.'
- The Janus HTML deck skill-bundle README operationalises the decision: the HTML file is the master that gets edited, `preflight-check.py` lints it for brand/copy mistakes, and `render-pdf.py` turns it into the 960x540 client-ready PDF that is actually sent, since 'that's the file you send to clients, never the HTML.'

## Evidence

- `sources/meetings/2026-05-12-ai-native-ceo.md`
- `people/bonaventure-wong/sources/laptop/notes/readme-1.md`

## Sources

- [[sources/meetings/2026-06-03-training-certification-design-market-update|2026-06-03-training-certification-design-market-update]] — `sources/meetings/2026-06-03-training-certification-design-market-update.md`
