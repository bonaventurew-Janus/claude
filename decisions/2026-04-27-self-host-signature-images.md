---
type: decision
title: Self-host email-signature images and retire Signature Hound
slug: 2026-04-27-self-host-signature-images
created: 2026-04-27
updated: 2026-04-27
departments: [office-of-ceo]
status: resolved
owner: andrey-timokhov
decided_by: bonaventure-wong
sources: [2026-04-27-it-meeting]
related: [andrey-timokhov, 2026-04-27-it-meeting]
audience: department
captured_by: bonaventure-wong
confidence: high
---
# Self-host email-signature images and retire Signature Hound

## Decision

Janus will self-host signature images on genusd.com and close the Signature Hound account, which is no longer needed.

## Why

Previously signature images were hot-linked from the Signature Hound site and re-downloaded each time an email opened, leaving an external dependency. Moving the images in-house makes the signatures fully owned by Janus, and four days of testing showed no issues.

## Evidence

> Bonaventure Wong: So I can close that account. jdg-cr02 DXB Office: Oh, digital account. Yeah, we don't need it anymore.

## When

2026-04-27 · meeting [[2026-04-27-it-meeting]] · decided by [[bonaventure-wong]] · owned by [[andrey-timokhov]]

## Implications

- (to be populated by the owner)

## Sources

- [[2026-04-27-it-meeting]] — `people/bonaventure-wong/meetings/2026-04-27-it-meeting.md`
