---
type: decision
title: "Take Persagy's source code and build it in Janus's own pipeline"
slug: build-the-platform-from-source-in-janus-pipeline
created: 2026-11-04
updated: 2026-11-04
departments: [office-of-ceo]
status: resolved
owner: []
decided_by: []
sources: [2026-11-04-cto-update-01m6k9mwj0kw0awbdcs9cqkrrf]
related: [persagy, github]
audience: department
captured_by: bonaventure-wong
confidence: high
attribution: unconfirmed-speaker
---

# Take Persagy's source code and build it in Janus's own pipeline

## Decision

Janus will stop deploying the compiled Docker images Persagy supplies and will instead take the source code, compile it itself, hold it in GitHub and push from there into the environment.

## Why

Accepting binary images from a trusted third party is not auditable, because Janus never sees the source that produced the executable. Building from source makes the platform reproducible, lets a Janus-hired engineer contribute a fix or enhancement through the pipeline, and is the correct moment to change the delivery model while Persagy still has two or three releases left to hand over. Bonaventure accepted it on the condition that it is positioned externally as decoupling and compliance clean-up, not as a dispute over source code.

## Evidence

> Speaker 1 (Jon Austin): "Now it's about taking the source code, compiling ourselves, having it in GitHub and then pushing into the environment."

## When

2026-11-04 · meeting [[2026-11-04-cto-update-01m6k9mwj0kw0awbdcs9cqkrrf]] · decided by an unconfirmed speaker

## Implications

- (to be populated by the owner)
