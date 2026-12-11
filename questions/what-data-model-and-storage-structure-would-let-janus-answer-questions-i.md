---
type: question
title: What data model and storage structure would let Janus answer questions it has no
slug: what-data-model-and-storage-structure-would-let-janus-answer-questions-i
created: 2026-06-15
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-05T01:46:11.074070+00:00"
captured_by: bonaventure-wong
raised_by: steve-gray
sources: [2026-06-15-catchup-grey-b]
related: []
---

# What data model and storage structure would let Janus answer questions it has not yet thought of, without re-architecting, while still meeting REIT-grade security and governance requirements?

## Context

Janus currently moves data point to point between systems in a graph knowledge format, and Bonaventure said he is still working out how AI-driven coding and delivery changes that. Steve's warning is that a schema built for today's questions becomes a trap within six to twelve months. It is the architectural prerequisite for the correlation-driven products, the what-if simulation dashboards and the valuation signal that the whole strategy depends on. Getting it wrong makes those results expensive or impossible to retrieve later.

## Why This Matters

It is the architectural prerequisite for the correlation-driven products, the what-if simulation dashboards and the valuation signal that the whole strategy depends on. Getting it wrong makes those results expensive or impossible to retrieve later.

## Evidence

> Steve Gray: you don't know what you need from it and to try and build a system that is flexible

## Expected Answer

A data architecture brief comparing storage and aggregation options against both future-query flexibility and the security and governance requirements, with a recommendation owned by the incoming CTO and the platform team.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

Triage 2026-11-26: no vault evidence found; needs an architecture decision on the data model and storage structure.

## Sources

- [[2026-06-15-catchup-grey-b]]
