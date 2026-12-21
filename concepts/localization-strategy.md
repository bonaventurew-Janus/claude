---
type: concept
title: "Localization Strategy"
slug: localization-strategy
created: 2026-09-26
updated: 2026-09-26
status: active
audience: department
confidence: high
created_by: concept-quality-review
sources: [2026-04-13-marketing-onboarding-go-to-market-strategy, recording-102-transcript, 2026-06-01-townhall, sources/meetings/2026-06-01-townhall.md, sources/meetings/2026-04-30-interview-for-the-role-of-cco-alastair.md]
related: [2026-06-01-townhall, 2026-04-30-interview-for-the-role-of-cco-alastair]
captured_by: claude
---

# Localization Strategy

## Definition

Janus's go-to-market and technical architecture of deploying a decoupled local entity, model instance, and domain per country (e.g. janusd.uk, meos.janusd.uk) rather than a single global platform, driven primarily by AI data-sovereignty sensitivity, while keeping brand messaging and identity global.

## Why This Matters

It is the operating model behind Janus's country-by-country expansion (Singapore first, then UK, then a roadmap of 10+ countries), and it directly shapes technical decisions (per-market forked models, no cross-market raw-data training) and geopolitical resilience (no single country can restrict Janus's use of the model in another), making it essential context for go-to-market, architecture, and partnership decisions.

## Janus Examples

- In the 2026-04-13 marketing onboarding meeting, Bonaventure explained the localization strategy to incoming marketing lead Andrew Soane: each market gets a decoupled local entity, model, and URL (e.g. janusd.uk / janusd.co.uk, with the platform at meos.janusd.uk) to address AI data-sovereignty sensitivity, while branding stays global — a decision formally captured as 'localized-market-domains'.
- A separate internal recording captures the same rationale in company-wide framing: 'the reason why Janus's model is localized in every market is so that no one country can tell another country they can't use that model... being a decentralized company with localized independent models and a local entity amplifies why Janus will succeed,' citing recent Middle East geopolitical tension as a concrete driver for the decentralized approach.

## Evidence

- `sources/meetings/2026-04-13-marketing-onboarding-go-to-market-strategy.md`
- `people/bonaventure-wong/sources/laptop/notes/recording-102-transcript.md`

## Related

## Sources

- [[sources/meetings/2026-06-01-townhall|2026-06-01-townhall]] — `sources/meetings/2026-06-01-townhall.md`
