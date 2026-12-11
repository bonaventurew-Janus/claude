---
type: question
title: When an AI assistant reaches for locally licensed applications to process docume
slug: when-an-ai-assistant-reaches-for-locally-licensed-applications-to-proces
created: 2026-02-18
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-24T13:16:41.339235+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-02-18-hiring-for-ai-native-office]
related: []
---

# When an AI assistant reaches for locally licensed applications to process documents, what are the licensing and compliance implications for Janus?

## Context

While explaining why Word beats PDF as a source format, Bonaventure noticed the assistant announcing it would use an application already licensed on his machine to handle a document, and said he did not understand how that was working. If AI workflows routinely invoke locally licensed desktop software to process company documents, the licence terms of that software - and whether automated or server-side use is permitted - become a compliance exposure as these workflows scale from one person to whole departments.

## Why This Matters

If AI workflows routinely invoke locally licensed desktop software to process company documents, the licence terms of that software - and whether automated or server-side use is permitted - become a compliance exposure as these workflows scale from one person to whole departments.

## Evidence

> Bonaventure Wong: It's using our old apps that we've been licenced because they can't like. Because remember, licencing is a big issue.

## Expected Answer

A written check of which applications the AI workflows actually invoke, against the relevant licence terms, plus a policy statement on permitted automated use.

## Answer

Partial (2026-11-26): The practical direction reduces the exposure but does not settle the licensing question. From 2026-05-08 the team stopped having AI produce Word and PowerPoint files and standardised on text formats such as Markdown and Mermaid. From 2026-05-25 decks are made with a branded HTML skill printed to PDF instead of driving PowerPoint. No audit of which applications AI workflows invoke against licence terms, and no policy on permitted automated use, is recorded.

Evidence: [[avoid-word-powerpoint-formats]], [[branded-html-deck-skill-replaces-claude-powerpoint]]

## Sources

- [[2026-02-18-hiring-for-ai-native-office]]
