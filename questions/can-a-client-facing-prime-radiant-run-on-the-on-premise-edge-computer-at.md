---
type: question
title: "Can a client-facing Prime Radiant run on the on-premise edge computer at a client site, or must it sit in the cloud?"
slug: can-a-client-facing-prime-radiant-run-on-the-on-premise-edge-computer-at
created: 2026-10-28
status: resolved
audience: department
captured_at: "2026-11-04T13:22:48.185231+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-28-p-to-j-transition-ceo-weekly-meeting]
related: [prime-radiant]
updated: 2026-11-26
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

Resolved 2026-11-26: Yes, for the initial stage. On 2026-11-09 the team decided to deliver Prime Radiant as an early MVP on the edge computer already on site, proved on one or two buildings and managed remotely, before any move to the cloud. Any external Prime Radiant offering will follow the customer's own data classification. The detailed design of what is hidden or encrypted on the client machine is not yet documented.

Evidence: [[prime-radiant-edge-mvp-before-cloud]], [[align-external-offering-with-customer-data-classification]], [[no-on-premise-deployment-red-line]]

## Sources

- [[2026-10-28-p-to-j-transition-ceo-weekly-meeting]]
