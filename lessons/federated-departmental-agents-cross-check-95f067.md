---
type: lesson
title: Federated departmental agents that cross-check each other beat one company-wide agent
slug: federated-departmental-agents-cross-check-95f067
created: 2026-08-31
updated: 2026-08-31
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: michael-bruck
sources: [2026-08-31-townhall-singapore-pipeline-global-hiring]
related: [prime-radiant, michael-bruck, bonaventure-wong]
confidence: high
---

# Federated departmental agents that cross-check each other beat one company-wide agent

## What happened

Running separate Prime Radiant instances per department, each grounded in a different source mix, produced materially different outputs on the same white paper, and having the instances critique each other surfaced real defects such as overstuffed copy and unverified numbers stated as fact.

## Why it matters

It changes the Prime Radiant architecture direction: instead of consolidating into a single company-wide agent, the value comes from keeping department-specific instances with different grounding and letting them review each other's output, which also gives the company a cheap internal accuracy check before material reaches clients.

## The pattern

Agents grounded in different source mixes become different experts; cross-review between them is a reliability mechanism, and merging them into one index destroys the difference that makes the review useful.

## Going forward

Keep per-department Prime Radiant instances, build the ability to share information across them, and route drafts through a second department's instance for critique before they go out.

## Watch for

The experiment was accidental and run over Slack; without a defined review path it will not repeat, and cross-sharing must not become an excuse to merge everything into one agent or to leak department-scoped content.

## Source

- [[2026-08-31-townhall-singapore-pipeline-global-hiring]]

## Evidence

> jdg-cr03 DXB Office: it's a little bit overstuffed and numbers that are not verified or stated as fact
