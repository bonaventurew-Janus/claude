---
type: question
title: How should the certification cover troubleshooting when the range of ways a step
slug: how-should-the-certification-cover-troubleshooting-when-the-range-of-way
created: 2026-06-03
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-30T04:13:42.604419+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-03-training-certification-design-market-update]
related: []
---

# How should the certification cover troubleshooting when the range of ways a step can fail cannot be enumerated in a manual?

## Context

The China team has step-by-step manuals for the happy path of each delivery task, plus product and developer documentation. The gap is the failure path: when a step does not work there is no bounded Q&A that can be written in advance. A DingTalk agent searching developer docs is the current partial answer. Troubleshooting is where field engineers will actually get stuck, so it determines whether the certification produces engineers who can work unsupervised or ones who escalate constantly - and it decides whether the answer is more authored documentation or a retrieval tool over the documentation that exists.

## Why This Matters

Troubleshooting is where field engineers will actually get stuck, so it determines whether the certification produces engineers who can work unsupervised or ones who escalate constantly - and it decides whether the answer is more authored documentation or a retrieval tool over the documentation that exists.

## Evidence

> Speaker 7: But I cannot list all the possibilities of how it doesn't work.

## Expected Answer

A design decision on the troubleshooting layer: retrieval agent over product and developer docs versus authored failure-mode content, with a named owner for building it.

## Answer

Partial (2026-11-26): The CTO update reframed the end-state as continuous, telemetry-driven learning: watching how engineers complete tasks on site and feeding top-up learning back, rather than a one-off qualification. Modules are generated from guidelines, so a failed build can simply be restarted. No method for certifying troubleshooting competence has been defined.

Evidence: [[engineer-certification-programme]], [[certification-modules-built-without-storyboards]]

## Sources

- [[2026-06-03-training-certification-design-market-update]]
