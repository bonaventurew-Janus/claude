---
type: question
title: When an AI assistant reaches for locally licensed applications such as Word to p
slug: when-an-ai-assistant-reaches-for-locally-licensed-applications-such-as-w
created: 2026-02-18
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-26T13:24:10.699172+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-02-18-hiring-for-ai-native-office]
related: [ai-native-office]
---

# When an AI assistant reaches for locally licensed applications such as Word to process documents, what are the licensing and compliance implications for Janus?

## Context

While explaining why Word is a better source format than PDF, Bonaventure noticed the assistant reporting that it would use an installed application to read a document, and said he does not know how that is working - whether it is invoking Janus's existing licensed applications. If AI workflows silently invoke seat-licensed desktop software, Janus could be using those licences outside their terms, and the exposure grows with every document workflow the AI-Native Office builds. It also bears on which document toolchain the office standardises on.

## Why This Matters

If AI workflows silently invoke seat-licensed desktop software, Janus could be using those licences outside their terms, and the exposure grows with every document workflow the AI-Native Office builds. It also bears on which document toolchain the office standardises on.

## Evidence

> Bonaventure Wong: Because remember, licencing is a big issue.

## Expected Answer

A written position from IT-Ops or the licence owner stating whether AI-driven invocation of installed applications is permitted under the current licence terms, plus an approved document-processing toolchain.

## Answer

Partial (2026-11-26): The practical direction reduces the exposure but does not settle the licensing question. From 2026-05-08 the team stopped having AI produce Word and PowerPoint files and standardised on text formats such as Markdown and Mermaid. From 2026-05-25 decks are made with a branded HTML skill printed to PDF instead of driving PowerPoint. No IT-Ops or licence-owner position on AI invocation of installed applications is recorded.

Evidence: [[avoid-word-powerpoint-formats]], [[branded-html-deck-skill-replaces-claude-powerpoint]]

## Sources

- [[2026-02-18-hiring-for-ai-native-office]]
