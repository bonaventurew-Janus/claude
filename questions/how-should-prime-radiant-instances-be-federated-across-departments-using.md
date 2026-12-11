---
type: question
title: "How should Prime Radiant instances be federated across departments: using Monday"
slug: how-should-prime-radiant-instances-be-federated-across-departments-using
created: 2026-06-16
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-05T08:59:40.462407+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-16-ai-native-ceo]
related: [prime-radiant]
---

# How should Prime Radiant instances be federated across departments: using Monday as a shared storage substrate, or linking entries by meeting participation so the same data lives in each participant's vault?

## Context

Each department currently runs its own Prime Radiant vault on a laptop, and the structures have already diverged between Bonaventure, Andrew and the AI Office. Two candidate approaches were discussed in this meeting and neither was chosen. The federation model determines the cloud architecture, the access-control design and whether Monday becomes a dependency of the knowledge layer; choosing late means rebuilding the integration layer.

## Why This Matters

The federation model determines the cloud architecture, the access-control design and whether Monday becomes a dependency of the knowledge layer; choosing late means rebuilding the integration layer.

## Evidence

> Bonaventure Wong: How are we going to be sharing between ourselves department to department?

## Expected Answer

An architecture decision comparing a Monday-backed shared substrate against metadata and participation-based cross-linking, with an owner and a target release.

## Answer

Partial (2026-11-26): Monday.com was made the task system of record, connected to Prime Radiant, which holds the knowledge and reasoning. That rules out Monday as the knowledge store. On 2026-08-31 the team kept separate departmental instances that share information across each other rather than merging them, and Slack is the communication layer between vaults. Whether entries are linked by meeting participation is not settled.

Evidence: [[prime-radiant-and-monday-system-of-record-split]], [[prime-radiant-canonical-store-of-reasoning]], [[federated-departmental-prime-radiant-instances]], [[slack-as-inter-department-agent-bus]]

## Sources

- [[2026-06-16-ai-native-ceo]]
