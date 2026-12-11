---
type: question
title: How does Prime Radiant determine which decision in a thread of changing decisions is the authoritative one?
slug: how-does-prime-radiant-determine-which-decision-in-a-thread-of-changing
created: 2026-10-19
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-09T08:21:14.995673+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-10-19-townhall-prime-radiant-showcase]
related: [prime-radiant]
---

# How does Prime Radiant determine which decision in a thread of changing decisions is the authoritative one?

## Context

Prime Radiant tracks decisions as precedent, described in the meeting as case law, but decisions change daily and the decisions-and-outcomes layer that would let it judge which superseded which was named as the next thing to build rather than something already working. Every brief, recommendation and eventual autonomous action the system takes is only as sound as its view of the current decision. If it cannot order a thread of revisions it will confidently act on a superseded choice.

## Why This Matters

Every brief, recommendation and eventual autonomous action the system takes is only as sound as its view of the current decision. If it cannot order a thread of revisions it will confidently act on a superseded choice.

## Evidence

> Jon Austin: "when it knows that that decision is the absolute decision. It's not picking up the thread of decisions."

## Expected Answer

A described mechanism for decision supersession and outcome tracking in Prime Radiant, with an owner and a place in the cloud build sequence.

## Answer

Partial (2026-11-26): The 2026-07-27 decision keeps all reasoning in Prime Radiant, not in the CRM or Monday. Duplicating it would break the confidence-weighted conflict resolution that settles which fact or decision stands. How that resolution picks the authoritative decision in a changing thread is not documented.

Evidence: [[prime-radiant-canonical-store-of-reasoning]]

## Sources

- [[2026-10-19-townhall-prime-radiant-showcase]]
