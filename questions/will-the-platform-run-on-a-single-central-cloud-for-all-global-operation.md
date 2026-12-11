---
type: question
title: "Will the platform run on a single central cloud for all global operations, or be"
slug: will-the-platform-run-on-a-single-central-cloud-for-all-global-operation
created: 2026-01-01
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-15T13:35:17.441687+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-01-01-persagy-partnership-janus-global-structure]
related: []
---

# Will the platform run on a single central cloud for all global operations, or be deployed per jurisdiction with local domains and edge components?

## Context

The Janus side prefers a central cloud so revenue flows through Dubai and is dispersed to market entities, but the local-entity strategy promises each market a local data domain, and the partner asked directly which model applies. It determines the backend architecture, data-residency compliance in each market, and whether revenue can be centrally collected for tax efficiency, so it constrains both the technology roadmap and the corporate structure.

## Why This Matters

It determines the backend architecture, data-residency compliance in each market, and whether revenue can be centrally collected for tax efficiency, so it constrains both the technology roadmap and the corporate structure.

## Evidence

> Speaker 2: So this is a discussion we'd have to have if we're creating a domain locally

## Expected Answer

An architecture decision record covering central brain versus edge components, per-jurisdiction data residency requirements, and the revenue-routing implications.

## Answer

Resolved 2026-11-26: Per jurisdiction. Every market runs its own independent model instance (2026-06-26), customer data and the serving model stay inside their market (2026-07-21), and the Equitix work contracts through the UK entity on a UK-hosted model with a separate firewalled model for each European market (2026-11-10).

Evidence: [[independent-per-market-model-deployment]], [[in-country-data-and-model-localisation-posture]], [[contract-the-equitix-engagement-through-the-uk-entity]]

## Sources

- [[2026-01-01-persagy-partnership-janus-global-structure]]
