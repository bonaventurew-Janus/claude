---
type: question
title: "Can a client-facing Prime Radiant run on the on-premise edge computer at a client site, or must it sit in the cloud?"
slug: can-a-client-facing-prime-radiant-run-on-the-on-premise-edge-computer-at
created: 2026-10-28
status: open
audience: department
captured_at: "2026-11-04T13:22:48.185231+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-28-p-to-j-transition-ceo-weekly-meeting]
related: [prime-radiant]
---

# Can a client-facing Prime Radiant run on the on-premise edge computer at a client site, or must it sit in the cloud?

## Context

Raised in the Jono architecture discussion. The CEO's first answer was no because the edge computer is on the client's premises, but he then allowed it could be the case initially, provided the instance is closed so the client sees file names but cannot read the knowledge wiki. On-premise deployment would sidestep part of the data-residency problem but exposes the knowledge base to a client-controlled machine, which cuts against the decision that clients never see inside Prime Radiant. It also changes what the delivery team installs and maintains at each site.

## Why This Matters

On-premise deployment would sidestep part of the data-residency problem but exposes the knowledge base to a client-controlled machine, which cuts against the decision that clients never see inside Prime Radiant. It also changes what the delivery team installs and maintains at each site.

## Evidence

> Speaker 2 [25:01]: Can the prime radiance, so to speak sit on the edge computer?

## Expected Answer

An architecture decision covering edge versus cloud placement, what is encrypted or hidden on a client-controlled machine, and whether the posture differs for an initial POC versus production.

## Answer

Not answered yet. When a later meeting or decision settles it, janus-brain writes the answer here with its source. You can also answer it yourself and set `status: answered`.

## Sources

- [[2026-10-28-p-to-j-transition-ceo-weekly-meeting]]
