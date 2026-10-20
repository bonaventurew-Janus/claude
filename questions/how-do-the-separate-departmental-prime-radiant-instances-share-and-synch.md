---
type: question
title: How do the separate departmental Prime Radiant instances share and synchronise k
slug: how-do-the-separate-departmental-prime-radiant-instances-share-and-synch
created: 2026-06-17
status: open
audience: department
captured_at: "2026-09-20T13:21:05.670320+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]
related: []
---

# How do the separate departmental Prime Radiant instances share and synchronise knowledge with each other rather than relying on a manual markdown-over-Slack transfer?

## Context

Different departments now run their own accounts and instances. The only working cross-instance mechanism today is to ask one instance to produce a markdown file, send it over Slack, and have the recipient ingest it through their inbox. This was explicitly described as a hack, and the proposal to output into a shared folder was left unresolved. Without automatic synchronisation, marketing, 2026-06-09-finance and the CEO office each reinvent the same knowledge, the coordination burden stays on humans, and the cross-department coordination layer the company wants to sell to clients cannot be built internally first.

## Why This Matters

Without automatic synchronisation, marketing, 2026-06-09-finance and the CEO office each reinvent the same knowledge, the coordination burden stays on humans, and the cross-department coordination layer the company wants to sell to clients cannot be built internally first.

## Evidence

> jdg-cr03 DXB Office: The coordination sharing of key things between the systems is also something that need.

## Expected Answer

An architecture decision on cross-instance sharing, naming which departments connect, what classes of information propagate, and whether agents or a shared store perform the transfer.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

## Sources

- [[2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]]
