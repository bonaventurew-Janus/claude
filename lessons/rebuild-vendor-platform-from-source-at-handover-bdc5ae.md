---
type: lesson
title: Rebuild a vendor platform from source before the handover closes
slug: rebuild-vendor-platform-from-source-at-handover-bdc5ae
created: 2026-11-04
updated: 2026-11-04
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: jon-austin
sources: [2026-11-04-cto-update-persagy-source-handover-engineering-budget]
related: [persagy-janus-transition, p-to-j-transition, persagy, github, document-handover-before-transferring-approval-rights]
confidence: high
---

# Rebuild a vendor platform from source before the handover closes

## What happened

Persagy only ever shipped compiled images: the vendor supplied Docker binaries, never a reproducible build, so nothing Janus runs today can be traced back to source.

## Why it matters

A platform inherited as compiled binaries cannot be audited, cannot be fixed by your own engineers, and leaves the acquiring company dependent on the vendor long after the commercial relationship has been unwound. Reproducing the build from source is what converts a vendor dependency into an owned asset, and it has to happen while the vendor is still shipping releases and its engineers are still reachable.

## The pattern

When taking over a platform from a vendor or a predecessor entity, the test of ownership is not possession of the repository but the ability to compile the source, deploy the result, and have a new engineer ship a change through the same pipeline. Do this while the vendor is still delivering, because the people who built the pipeline are the ones who can debug it.

## Going forward

Make reproducible build-and-deploy a phase-one requirement of any platform handover, ahead of feature work, and verify it against a live release rather than assuming the repository is complete. Identify and retain the people on the vendor side who built the DevOps, not just the application code.

## Watch for

Parts of the delivery that are too large or opaque to reproduce and have to be accepted as given; the window closing when the vendor's final releases ship; and loose source-control defaults at the point the code lands in your own organisation.

## Source

- [[2026-11-04-cto-update-persagy-source-handover-engineering-budget]]

## Evidence

> Jon Austin: it's not very auditable because you never get to see what the source code is
