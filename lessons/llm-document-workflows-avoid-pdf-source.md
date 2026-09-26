---
type: lesson
title: "Feed LLM document workflows structured formats, not PDF"
slug: llm-document-workflows-avoid-pdf-source
created: 2026-02-18
updated: 2026-02-18
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-02-18-hiring-for-ai-native-office, sources/meetings/2026-02-18-hiring-for-ai-native-office.md]
related: [ai-office-hire-requirements, 2026-02-18-hiring-for-ai-native-office]
confidence: high
---

# Feed LLM document workflows structured formats, not PDF

## What happened

PDF is a poor source format for LLM document workflows: the heading and structure information Word carries is lost, so template-driven extraction duplicates content and produces unreliable output. Word or docx should be used as the source format instead.

## Why it matters

Every template-driven AI workflow at Janus - CV screening, one-pagers, research structures - depends on the source document carrying its own structure. Bonaventure hit visible duplication against his screening template before diagnosing the cause, and Michael confirmed the mechanism: a PDF has no notion of heading level, so parsers fall back to image recognition and guesswork. Choosing the input format is therefore a quality decision, not a convenience one.

## The pattern

LLM extraction quality is bounded by how much structure survives the input format. Formats that preserve semantic markup (docx, markdown, HTML) let a template bind to real headings; flattened presentation formats (PDF, scans, screenshots) force reconstruction and produce silent errors such as duplicated or mis-sectioned content.

## Going forward

Request or convert to Word or docx before running any template-driven AI extraction; treat a PDF-only input as a known quality risk and either convert it deliberately or accept manual verification.

## Watch for

The failure is silent - output looks plausible but has duplicated or mis-assigned sections rather than erroring. Also watch the licensing angle: the assistant appears to reach for locally licensed applications to handle conversion, which has compliance implications if that becomes routine.

## Source

- [[2026-02-18-hiring-for-ai-native-office]]

## Evidence

> Bonaventure Wong: So I now know that PDF is terrible. Do not put PDF as your content or source or anything.
