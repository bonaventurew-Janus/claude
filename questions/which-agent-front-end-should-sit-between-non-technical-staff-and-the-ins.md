---
type: question
title: Which agent front end should sit between non-technical staff and the institution
slug: which-agent-front-end-should-sit-between-non-technical-staff-and-the-ins
created: 2026-06-11
updated: 2026-11-26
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

Partial (2026-11-26): Direction was set on 2026-06-11: non-technical staff reach the memory system through a sandboxed containerised agent (Nanobot) surfaced in Slack rather than Claude Cowork directly, with Hermes to be evaluated as a provider-agnostic abstraction layer; this builds on the April 2026 decision to make Slack the single AI front end. Still missing: the documented comparison of Nanobot, Hermes and a bespoke Claude Agent SDK harness, and a final platform decision.

Evidence: [[guard-non-technical-access-behind-containerized-agent]], [[adopt-hermes-framework]], [[slack-as-single-front-end-for-ai-tooling]], [[ai-native-transformation]]

## Sources

- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]]
