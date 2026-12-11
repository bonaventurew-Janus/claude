---
type: question
title: "How should the knowledge base separate sensitive from non-sensitive information,"
slug: how-should-the-knowledge-base-separate-sensitive-from-non-sensitive-info
created: 2026-07-27
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-16T14:21:34.715378+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-07-27-townhall-knowledge-base-bim-engine-market-expansion]
related: []
---

# How should the knowledge base separate sensitive from non-sensitive information, and where should the satellite companies' knowledge sit relative to the core company?

## Context

The CEO is pushing the knowledge base company-wide and wants to connect the satellite companies to it, while also treating the accumulated knowledge as a commercial asset. He described this as a whole layer-upon-layer problem that is not yet solved. Answering it determines the architecture and permission model of the knowledge base, which departments and entities can read what, and whether the same vault can be exposed to satellite companies or clients without leaking commercially or legally sensitive material.

## Why This Matters

Answering it determines the architecture and permission model of the knowledge base, which departments and entities can read what, and whether the same vault can be exposed to satellite companies or clients without leaking commercially or legally sensitive material.

## Evidence

> jdg-cr03 DXB Office: How do we shareholding sensitive information and non sensitive information?

## Expected Answer

A written sensitivity/visibility policy plus an architecture decision on vault segmentation and cross-entity access, comparable to the board-privacy decision already taken on Monday.

## Answer

Partial (2026-11-26): Departmental vaults stay isolated, with Slack as the communication layer between them. A lesson from the same day warns that overly restrictive default confidentiality silently breaks knowledge pipelines. The sensitive versus non-sensitive rule, and where satellite companies' knowledge sits, are not decided.

Evidence: [[slack-as-inter-department-agent-bus]], [[over-restrictive-confidentiality-breaks-knowledge-pipelines]], [[federated-departmental-prime-radiant-instances]]

## Sources

- [[2026-07-27-townhall-knowledge-base-bim-engine-market-expansion]]
