---
type: question
title: "Should Janus retain a copy of client data for future model and commercial use, o"
slug: should-janus-retain-a-copy-of-client-data-for-future-model-and-commercia
created: 2026-07-15
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-26T08:27:59.115772+00:00"
captured_by: bonaventure-wong
raised_by: fawad-mahmood
sources: [2026-07-15-iso-compliance-head-first-interview-fawad-mahmood-part-2]
related: [data-sovereignty]
---

# Should Janus retain a copy of client data for future model and commercial use, or is the 'client owns the raw data, Janus owns what the model learns' split sufficient?

## Context

The candidate pressed the point after Wong said Janus does not store client data and that the data belongs to the client, arguing that retained data could be reused as Janus grows its Singapore footprint. Wong countered that the model is already mature enough not to need it, but also admitted that on this exact point the discussion with at least one client is 'still not over that bridge'. The answer sets contract terms, the security and privacy scope of any ISMS, and the data-sovereignty posture in markets like Singapore where data must stay local. It also decides whether retention controls need to exist at all in the ISO agent design, and it is currently an unsettled commercial negotiation rather than a policy.

## Why This Matters

The answer sets contract terms, the security and privacy scope of any ISMS, and the data-sovereignty posture in markets like Singapore where data must stay local. It also decides whether retention controls need to exist at all in the ISO agent design, and it is currently an unsettled commercial negotiation rather than a policy.

## Evidence

> Fawad Mahmood: My question is, you should at least keep a copy or hold that data for future purposes.

## Expected Answer

A written data-ownership and retention policy position, reviewed against per-market sovereignty rules and reflected in the client contract template.

## Answer

Resolved 2026-11-26: No. Clients keep full ownership of their data, and Janus's stickiness comes from its tooling rather than from holding data. Janus's client-data standard commits to provable non-training on client data under bank-grade vault controls. Customer data also stays in-country.

Evidence: [[lock-in-through-tools-not-data-ownership]], [[bank-grade-vault-standard-for-client-context]], [[in-country-data-and-model-localisation-posture]]

## Sources

- [[2026-07-15-iso-compliance-head-first-interview-fawad-mahmood-part-2]]
