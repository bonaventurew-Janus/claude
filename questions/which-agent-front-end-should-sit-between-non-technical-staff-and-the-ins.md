---
type: question
title: Which agent front end should sit between non-technical staff and the institution
slug: which-agent-front-end-should-sit-between-non-technical-staff-and-the-ins
created: 2026-06-11
status: open
audience: department
captured_at: "2026-09-28T13:23:36.758737+00:00"
captured_by: bonaventure-wong
raised_by: jdg-cr02
sources: [2026-06-11-meeting-discussion-with-jon-ngcvvp]
related: [claude-cowork, nanobot, slack, hermes]
---

# Which agent front end should sit between non-technical staff and the institutional memory system?

## Context

The posture is settled - non-technical staff do not get direct Claude Cowork access - but the mechanism is not. Open Claw was rejected as too dangerous, Nanobot is running as a Docker prototype on Michael's machine with Slack as the intended UI, and Hermes has just been recommended as a more enterprise-grade abstraction. This choice decides how the whole company touches its own knowledge base, what write paths exist into the vault, and how much of the guardrail work Janus has to build itself. It also feeds the productised version, where the same front end would be what a client sees.

## Why This Matters

This choice decides how the whole company touches its own knowledge base, what write paths exist into the vault, and how much of the guardrail work Janus has to build itself. It also feeds the productised version, where the same front end would be what a client sees.

## Evidence

> jdg-cr02 DXB Office [30:57]: So I'm playing around with different agents.

## Expected Answer

A comparison and platform decision between Nanobot, Hermes and a bespoke Claude Agent SDK harness, covering guardrails, containment and Slack integration.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

## Sources

- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]]
