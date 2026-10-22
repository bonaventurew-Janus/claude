---
type: decision
title: "Take WeWork's dedicated Janus Wi-Fi on floor 8 only, defer the wired VLAN"
slug: wework-dedicated-wifi-floor-8
created: 2026-06-17
updated: 2026-06-17
departments: [office-of-ceo]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: [2026-06-17-dubai-it-infrastructure-procurement-review, sources/meetings/2026-06-17-it-meeting.md, 2026-06-17-it-meeting]
related: [2026-06-17-it-meeting, wework]
audience: department
captured_by: bonaventure-wong
confidence: high
---

# Take WeWork's dedicated Janus Wi-Fi on floor 8 only, defer the wired VLAN

## Decision

Janus will subscribe to WeWork's dedicated (hidden) Janus SSID on floor 8 of the Dubai office and defer the additional wired LAN/VLAN package and full one-time build.

## Why

WeWork banned Janus's own router and shut the port, leaving staff connecting through personal WeWork accounts with no way to pre-configure machines before user sign-in. The SSID alone fixes authentication and lets IT manage devices, and it roams across all floor-8 meeting rooms and common areas. The extra 500/month wired VLAN plus 2,000 one-time setup only matters if Janus hosts its own stack in the office, which Bonaventure ruled out for now, so buying it would pay for capability the office will not use. Floor-level granularity means WeWork cannot restrict the SSID to the Janus area anyway, so starting with one floor keeps the commitment small and reversible.

## Evidence

> Bonaventure Wong [12:01]: Question is I don't think we need all this.

## When

2026-06-17 · meeting [[2026-06-17-dubai-it-infrastructure-procurement-review]] · decided by [[bonaventure-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review|2026-06-17-dubai-it-infrastructure-procurement-review]] — `sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md`
- [[sources/meetings/2026-06-17-it-meeting|2026-06-17-it-meeting]] — `sources/meetings/2026-06-17-it-meeting.md`
