---
type: decision
title: iOS release and backend must be UAE-resident with no China connectivity
slug: uae-only-ios-release-and-data-separation
created: 2025-11-25
updated: 2025-11-25
departments: [office-of-ceo]
status: resolved
owner: euclid-wong
decided_by: euclid-wong
sources: [2025-11-25-janus-digital-group-meeting, 2026-10-27-ai-native-ceo]
related: []
audience: department
captured_by: bonaventure-wong
confidence: high
---
# iOS release and backend must be UAE-resident with no China connectivity

## Decision

The Janus Mobile iOS binary must be uploaded physically from the UAE with no VPN, its backend must run on AWS in the UAE, and no part of the app may connect back to China.

## Why

App Store provenance and data residency are both at stake, and VPN-based uploads were rejected as unreliable regardless of vendor claims. Chinese outsourcing may continue for development work but must not touch anything operational. The stated posture is to stay demonstrably clean between the two jurisdictions, which also aligns with the data-sovereignty story the company wants to tell clients.

## Evidence

> [in-room speaker, label unresolved]: number one is the upload will have to be done from here in the uae.

## When

2025-11-25 · meeting [[2025-11-25-janus-digital-group-meeting]] · decided by [[euclid-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2025-11-25-janus-digital-group-meeting|2025-11-25-janus-digital-group-meeting]] — `sources/meetings/2025-11-25-janus-digital-group-meeting.md`
- [[sources/meetings/2026-10-27-ai-native-ceo|2026-10-27-ai-native-ceo]] — `sources/meetings/2026-10-27-ai-native-ceo.md`
