---
type: question
title: How do the separate departmental Prime Radiant instances share and synchronise k
slug: how-do-the-separate-departmental-prime-radiant-instances-share-and-synch
created: 2026-06-17
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-20T13:21:05.670320+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]
related: [prime-radiant, slack]
---

# How do the separate departmental Prime Radiant instances share and synchronise knowledge with each other rather than relying on a manual markdown-over-Slack transfer?

## Context

Different departments now run their own accounts and instances. The only working cross-instance mechanism today is to ask one instance to produce a markdown file, send it over Slack, and have the recipient ingest it through their inbox. This was explicitly described as a hack, and the proposal to output into a shared folder was left unresolved. Without automatic synchronisation, marketing, finance and the CEO office each reinvent the same knowledge, the coordination burden stays on humans, and the cross-department coordination layer the company wants to sell to clients cannot be built internally first.

## Why This Matters

Without automatic synchronisation, marketing, finance and the CEO office each reinvent the same knowledge, the coordination burden stays on humans, and the cross-department coordination layer the company wants to sell to clients cannot be built internally first.

## Evidence

> jdg-cr03 DXB Office: The coordination sharing of key things between the systems is also something that need.

## Expected Answer

An architecture decision on cross-instance sharing, naming which departments connect, what classes of information propagate, and whether agents or a shared store perform the transfer.

## Answer

Partial (2026-11-26): On 2026-08-31 the instances were kept separate per department and allowed to share information with each other, rather than merged. The cloud move (2026-10-19, 2026-11-10) removes the laptop-bound constraint. The actual synchronisation mechanism replacing markdown-over-Slack transfer is not documented.

Evidence: [[federated-departmental-prime-radiant-instances]], [[move-prime-radiant-off-laptops-to-aws]], [[internal-prime-radiant-cloud-before-product]]

## Sources

- [[2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]]
