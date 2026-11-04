---
type: question
title: Should Prime Radiant be deployed as a single central instance or as multiple per-market instances for Singapore and London?
slug: should-prime-radiant-be-deployed-as-a-single-central-instance-or-as-mult
created: 2026-10-28
status: open
audience: department
captured_at: "2026-11-04T13:22:48.169236+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-28-p-to-j-transition-ceo-weekly-meeting]
related: [prime-radiant]
---

# Should Prime Radiant be deployed as a single central instance or as multiple per-market instances for Singapore and London?

## Context

The working architecture is one Prime Radiant per building talking to a central cloud knowledge instance, but the CEO argues knowledge compounds only when collected in one place, while the China platform side argues for separate per-market instances plus one that absorbs knowledge from both. Jono's team was asked to design it and Michael to test it. It determines the deployment topology, the latency behaviour of portfolio-level queries, where client data legally sits, and which jurisdiction the company's knowledge is taxed in. Every downstream client deployment inherits this choice.

## Why This Matters

It determines the deployment topology, the latency behaviour of portfolio-level queries, where client data legally sits, and which jurisdiction the company's knowledge is taxed in. Every downstream client deployment inherits this choice.

## Evidence

> Speaker 2 [29:55]: ...if it's going to be one prime radiant or is multiple prime radiant.

## Expected Answer

An architecture decision record covering instance topology, data residency per jurisdiction, latency test results from Michael, and tax advice on where knowledge and decisions sit.

## Answer

Not answered yet. When a later meeting or decision settles it, janus-brain writes the answer here with its source. You can also answer it yourself and set `status: answered`.

## Sources

- [[2026-10-28-p-to-j-transition-ceo-weekly-meeting]]
