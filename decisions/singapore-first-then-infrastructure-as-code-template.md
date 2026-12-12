---
type: decision
title: "Harden Singapore first, then template it as infrastructure as code"
slug: singapore-first-then-infrastructure-as-code-template
created: 2026-07-21
updated: 2026-07-21
departments: [office-of-ceo]
status: resolved
owner: jon-austin
decided_by: jon-austin
sources: [2026-07-21-cto-update-aws-security-and-cost-review]
related: []
audience: ceo-only
sensitivity: dept
captured_by: bonaventure-wong
confidence: high
recovered_by: fire-2026-09-20 (applier value-gate suppressed this page while emitting the wikilink)
---
# Harden Singapore first, then template it as infrastructure as code

## Decision

The multi-region approach is to get the existing hand-built Singapore deployment into good shape, then snapshot it into infrastructure as code and reuse that template for the UK and subsequent markets.

## Why

Singapore was hand-crafted under time pressure, but Jon judged that acceptable because a working reference deployment can be reverse-engineered into code. The stack is containerised and portable with no hard AWS lock-in for the customer-facing solution, so the same template can target other clouds later. Bonaventure endorsed the sequencing explicitly, wanting Singapore locked down and provably implementable across the UK before expansion. Making developers responsible for defining infrastructure is acknowledged as the longer-term end state, not part of this step.

## Evidence

> Jon Austin: So it's taking what is there and then turning that into a template which can be used for other regions.

## When

2026-07-21 · meeting [[2026-07-21-cto-update-aws-security-and-cost-review]] · decided by [[jono-austin]] · owned by [[jono-austin]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-07-21-cto-update-aws-security-and-cost-review|2026-07-21-cto-update-aws-security-and-cost-review]] — `sources/meetings/2026-07-21-cto-update-aws-security-and-cost-review.md`
