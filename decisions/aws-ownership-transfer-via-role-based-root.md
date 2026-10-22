---
type: decision
title: "Transfer AWS ownership by creating a new role-based root, not by handing over credentials"
slug: aws-ownership-transfer-via-role-based-root
created: 2025-12-08
updated: 2026-09-20
departments: [office-of-ceo]
status: resolved
owner: michael-bruck
decided_by: michael-bruck
sources: [2025-12-08-janus-digital-transition-singapore-sync]
related: [stanley-wang-owns-holding-company-and-dr-jiang-track]
audience: department
captured_by: bonaventure-wong
confidence: high
---
# Transfer AWS ownership by creating a new role-based root, not by handing over credentials

## Decision

Janus will take over the AWS estate by creating a new role-based (not individual) root login, authorising it, and then removing Michael Bruck as the old root, executed in person rather than remotely.

## Why

Michael explained that AWS ownership cannot simply be handed over as a login; the documented path is to create a new root, authorise it, then revoke the old one. Because the root account is the master key and losing access means losing the service, AWS itself recommends doing the switch with both parties physically co-located so the steps can be coordinated. Making the new root role-based rather than tied to one person avoids repeating the single-person dependency that forced this transfer.

## Evidence

> Michael Bruck: I create a new login, which you're suggesting to do it as a role-based, not an individual person.

## When

2025-12-08 · meeting [[2025-12-08-janus-digital-transition-singapore-sync]] · decided by [[michael-bruck]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2025-12-08-janus-digital-transition-singapore-sync|2025-12-08-janus-digital-transition-singapore-sync]] — `sources/meetings/2025-12-08-janus-digital-transition-singapore-sync.md`
