---
type: question
title: How should information captured in one meeting be routed to the correct departme
slug: how-should-information-captured-in-one-meeting-be-routed-to-the-correct
created: 2026-04-06
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-26T13:21:00.920083+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-04-06-ai-native-ceo]
related: []
---

# How should information captured in one meeting be routed to the correct departments and C-suite members as actionable tasks without leaking private or out-of-boundary content?

## Context

Bonaventure's central ask in this meeting was that a finance item mentioned in a CEO conversation should reach finance as a task, and a marketing spend discussed in a marketing meeting should reach finance's knowledge base, across offices in different time zones. He was explicit that he is on the fence about private-setting content reaching people who should not have it. This is the design centre of the whole coordination layer. Get the routing wrong and the system either fails to deliver value or breaches confidentiality between departments, and either failure kills adoption. It determines the data model, the permission model and whether the CEO dashboard is buildable at all.

## Why This Matters

This is the design centre of the whole coordination layer. Get the routing wrong and the system either fails to deliver value or breaches confidentiality between departments, and either failure kills adoption. It determines the data model, the permission model and whether the CEO dashboard is buildable at all.

## Evidence

> Bonaventure Wong: how do we make sure that everything comes not into one big pool but also distributed across different departments?

## Expected Answer

An architecture and policy brief defining department knowledge-base boundaries, a classification or flagging mechanism for routable content, the confidentiality rules that silo the rest, and a worked example on a real cross-department meeting.

## Answer

Partial (2026-11-26): The architecture is set: per-department instances share information across each other (2026-08-31) via Slack as the inter-vault bus (2026-07-27), with meetings held once at department level under sources (2026-07-20). Still missing: the classification/flagging mechanism for routable content and a worked cross-department example.

Evidence: [[federated-departmental-prime-radiant-instances]], [[slack-as-inter-department-agent-bus]], [[meetings-stored-at-department-level-under-sources]]

## Sources

- [[2026-04-06-ai-native-ceo]]
