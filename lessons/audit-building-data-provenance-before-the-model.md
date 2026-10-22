---
type: lesson
title: "Audit the building's data provenance before the model, then sell the audit"
slug: audit-building-data-provenance-before-the-model
created: 2026-06-15
updated: 2026-06-15
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-06-15-catchup-grey-b]
related: [janus-platform-reit, jll, data-provenance, digital-twin]
confidence: high
---

# Audit the building's data provenance before the model, then sell the audit

## What happened

Janus builds a digital twin of every building it onboards, and the twin's first job is auditing data provenance: even brand-new buildings run roughly 20% off, so the data must be verified for drift and accuracy before the AI can perform. The completed audit then becomes an asset in its own right, both for managing the property and for the financial products built on top of it.

## Why it matters

It sets the real onboarding sequence for every Janus engagement and the real cost driver behind it. If the provenance step is skipped, every downstream model output, optimisation claim and valuation signal inherits a roughly 20% error, which would destroy credibility with exactly the capital-side buyers Janus is targeting. It also reframes an internal engineering chore as a billable, defensible deliverable.

## The pattern

In a data-driven asset business the verified data set is the product boundary. Audit provenance first, treat the audit as a priced deliverable rather than overhead, and gate model deployment on it.

## Going forward

Make the provenance audit an explicit, named stage of every building onboarding, quote it as a deliverable rather than absorbing it, and do not expose AI-derived recommendations for a building until its audit has passed.

## Watch for

Drift after the initial audit; buildings with no blueprints where the twin has to be reconstructed by AI and the audit baseline is weaker; the temptation to shorten the audit to win a proof-of-concept faster.

## Source

- [[2026-06-15-catchup-grey-b]]

## Evidence

> Bonaventure Wong: They're about even brand new. They're 20% off. So we need to make sure it's accurate and the data flowing.
