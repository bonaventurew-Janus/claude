---
type: question
title: How does Janus meet data-sovereignty requirements in target markets that have no
slug: how-does-janus-meet-data-sovereignty-requirements-in-target-markets-that
created: 2026-06-11
status: open
audience: department
captured_at: "2026-09-27T13:17:29.216282+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon, 2026-06-11-meeting-discussion-with-jon-ngcvvp]
related: [data-sovereignty, azure]
---

# How does Janus meet data-sovereignty requirements in target markets that have no AWS presence?

## Context

Michael raised multi-cloud as a requirement driven by countries with data-sovereignty rules where AWS is unavailable and Azure or a local provider is the only option. Jono's position is that no model will solve this — it needs someone to sit down with an architectural mindset — because LLMs are poor at trade-offs and carry vendor bias, and that his own cloud-agnostic fintech build was right in some respects and a mistake in others. It gates entry into specific expansion markets and sets the cost of portability in the platform design; deciding late means rebuilding authentication, storage and deployment per region rather than designing for it once.

## Why This Matters

It gates entry into specific expansion markets and sets the cost of portability in the platform design; deciding late means rebuilding authentication, storage and deployment per region rather than designing for it once.

## Evidence

> jdg-cr02 DXB Office [41:09]: We want to be multi.

## Expected Answer

A target-market-by-market sovereignty assessment plus an architecture decision on how far to abstract from any single cloud, owned by a named human architect rather than generated.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

## Sources

- [[2026-06-11-meeting-discussion-with-jon]]
- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]] (2026-06-11): raised again
