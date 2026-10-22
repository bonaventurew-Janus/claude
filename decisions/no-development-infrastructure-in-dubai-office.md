---
type: decision
title: No development infrastructure in the Dubai WeWork office
slug: no-development-infrastructure-in-dubai-office
created: 2026-06-17
updated: 2026-06-17
departments: [office-of-ceo]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: [2026-06-17-dubai-it-infrastructure-procurement-review, sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md, sources/meetings/2026-06-17-it-meeting.md, 2026-06-17-it-meeting]
related: [2026-06-17-dubai-it-infrastructure-procurement-review, 2026-06-17-it-meeting, wework]
audience: department
captured_by: bonaventure-wong
confidence: medium
---

# No development infrastructure in the Dubai WeWork office

## Decision

Janus will not build development infrastructure or a server room in the Dubai WeWork office; the on-prem stack plan is shelved and the location choice for development capacity must be settled in August.

## Why

WeWork cannot interconnect its offices into one network and the available bandwidth is slow, so anything development-grade would have to be genuinely on-prem behind Janus's own switch, which the DWTC footprint and the two-year lease make impractical. UAE connectivity is an expensive duopoly, whereas Thailand or Malaysia offer real competition on bandwidth pricing and could host a 12-month bridge site with a temporary secondment to bring features and forks up to speed before work returns. The deadline is August rather than later in the year because the incoming CTO needs a target architecture in order to rebuild the platform and UI by year end, which also carries roughly 10-15 additional headcount.

## Evidence

> Bonaventure Wong [15:21]: So there won't be any development done here. That was my thinking.

## When

2026-06-17 · meeting [[2026-06-17-dubai-it-infrastructure-procurement-review]] · decided by [[bonaventure-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review|2026-06-17-dubai-it-infrastructure-procurement-review]] — `sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md`
- [[sources/meetings/2026-06-17-it-meeting|2026-06-17-it-meeting]] — `sources/meetings/2026-06-17-it-meeting.md`
