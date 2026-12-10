---
type: lesson
title: "Agent-fetched sources must render for humans, not just for the crawler"
slug: verify-agent-sources-render-for-humans
created: 2026-08-31
updated: 2026-08-31
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: jehad-altoutou
sources: [2026-08-31-ai-native-ceo]
related: [prime-radiant, airwallex, accessify]
confidence: high
---

# Agent-fetched sources must render for humans, not just for the crawler

## What happened

Accessify's tax fetcher returned a UAE bracket from a MOHRE page that no longer renders for humans - the page shows 'page not found' while the AI reads text still hidden in the markup.

## Why it matters

A regulatory number sourced from a page a human auditor cannot open is unverifiable and indefensible, and the failure is silent: the agent reports a clean fetch with a citation link that 404s. In a payroll product that becomes a compliance and commercialisation risk rather than a bug.

## The pattern

Web-scraping agents read the DOM, including content the publisher has hidden or de-linked; the absence of a rendered page is not the absence of data, so 'the agent found a source' is not the same as 'a human can verify the source'.

## Going forward

Every agent-fetched authoritative source should be validated by opening the cited URL as a human would, cross-checked against at least one independent source, and flagged for manual entry when the page no longer renders.

## Watch for

Silently stale regulatory data, agents confidently citing de-published pages, and jurisdictions where the only machine-readable source has been withdrawn.

## Source

- [[2026-08-31-ai-native-ceo]]

## Evidence

> Jehad Altoutou: So the AI is reading a hidden page, if you got my point.
