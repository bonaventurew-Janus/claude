---
type: lesson
title: "Take the source, not the binary, when you inherit a platform"
slug: take-the-source-not-the-binary
created: 2026-11-04
updated: 2026-11-04
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-11-04-cto-update-01m6k9mwj0kw0awbdcs9cqkrrf]
related: [persagy-janus-transition, p-to-j-transition, infrastructure-migration, prime-radiant, persagy]
confidence: high
---

# Take the source, not the binary, when you inherit a platform

## What happened

Persagy only ever shipped compiled images: Janus has deployed binary Docker images it could never audit back to source.

## Why it matters

A platform a company cannot rebuild from source is a platform it does not own. It cannot be audited, it cannot be fixed by the company's own engineers, and every release remains a dependency on the original supplier. Janus is selling into asset owners and REITs who will ask exactly this question during due diligence, and the answer has to be that Janus builds what it runs.

## The pattern

When a company takes over a platform built by a partner, binary handover looks like delivery but leaves the real dependency untouched. Reproducibility — source in, deployable artefact out, through your own pipeline — is the only test of transfer that holds. Set the pipeline up while the original supplier is still releasing, so there are live releases to validate it against.

## Going forward

Treat source plus a working build pipeline, not binaries, as the acceptance criterion for any platform handover, and prove it by rebuilding and deploying a release the supplier also shipped.

## Watch for

The rebuild not matching the supplied binary; undocumented build-time dependencies; the externally stated reason for the change being misread as a dispute with the supplier; knowledge of the supplier's DevOps sitting with one person.

## Source

- [[2026-11-04-cto-update-01m6k9mwj0kw0awbdcs9cqkrrf]]

## Evidence

> Speaker 1 (Jon Austin): "In the past, we've always taken a compiled version from Perseg and then we've deployed that."
