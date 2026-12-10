---
type: decision
title: Self-host email signature images and retire Signature Hound
slug: self-host-email-signature-images
created: 2026-04-27
updated: 2026-04-27
departments: [office-of-ceo]
status: resolved
owner: andrey-timokhov
decided_by: bonaventure-wong
sources: [2026-04-27-it-ops-status-review]
related: [signature-hound]
audience: department
captured_by: bonaventure-wong
confidence: high
---

# Self-host email signature images and retire Signature Hound

## Decision

Janus will host its email-signature images on its own website instead of Signature Hound, and the Signature Hound account will be closed.

## Why

Signature images are hot-linked, not embedded, so every recipient opening a Janus email was pulling assets from a third-party host — an availability and tracking dependency Janus did not control. Andrey had already re-uploaded the images to the company site, so the external account added cost and risk without benefit. Bonaventure accepted the trade-off that broken images now become an internal problem, and asked to watch for bounced or blocked messages during the first weeks.

## Evidence

> Bonaventure Wong: So I can close that account. / Andrey Timokhov: Yeah, we don't need it anymore.

## When

2026-04-27 · meeting [[2026-04-27-it-ops-status-review]] · decided by [[bonaventure-wong]] · owned by [[andrey-timokhov]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-04-27-it-ops-status-review|2026-04-27-it-ops-status-review]] — `sources/meetings/2026-04-27-it-ops-status-review.md`
