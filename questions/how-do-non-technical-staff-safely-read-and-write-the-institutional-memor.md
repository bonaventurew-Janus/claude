---
type: question
title: How do non-technical staff safely read and write the institutional memory withou
slug: how-do-non-technical-staff-safely-read-and-write-the-institutional-memor
created: 2026-06-11
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-27T13:17:29.216282+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon]
related: [nanobot, slack, hermes]
---

# How do non-technical staff safely read and write the institutional memory without breaking it?

## Context

An incident has already occurred where a non-technical user broke the system. Open Claw was assessed as too dangerous to put in front of staff, and Nanobot in Docker with Slack as the UI is the leading candidate but is only a prototype on Michael's machine; Hermes is an untested alternative that also ships guardrails. Every department rollout and the entire external product proposition depend on people who cannot repair the system being able to use it. Until this is answered, adoption stays limited to engineers and the support cost per user stays unbounded.

## Why This Matters

Every department rollout and the entire external product proposition depend on people who cannot repair the system being able to use it. Until this is answered, adoption stays limited to engineers and the support cost per user stays unbounded.

## Evidence

> jdg-cr02 DXB Office [20:15]: You already have an incident of that happening.

## Expected Answer

A validated access-layer choice — Nanobot versus Hermes versus something else — with the permission model, the write path and the blast radius of a bad instruction documented, proven by a non-technical user outside the AI Office.

## Answer

Resolved 2026-11-26: Through a guarded agent. Non-technical staff reach the institutional memory through a sandboxed, containerized agent (Nanobot-style, Docker with limited filesystem access) surfaced in Slack. They are not put directly in front of Claude Cowork, and per-group routing limits each department to its own system (2026-06-11).

Evidence: [[guard-non-technical-access-behind-containerized-agent]], [[adopt-hermes-framework]]

## Sources

- [[2026-06-11-meeting-discussion-with-jon]]
