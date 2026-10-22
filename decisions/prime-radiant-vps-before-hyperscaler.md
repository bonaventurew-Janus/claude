---
type: decision
title: "Host Prime Radiant on a VPS first, hyperscaler later"
slug: prime-radiant-vps-before-hyperscaler
created: 2026-06-16
updated: 2026-06-16
departments: [office-of-ceo]
status: resolved
owner: bonaventure-wong
decided_by: bonaventure-wong
sources: [2026-06-16-ai-native-ceo]
related: [prime-radiant, hostinger, obsidian, google-cloud]
audience: department
captured_by: bonaventure-wong
confidence: medium
---

# Host Prime Radiant on a VPS first, hyperscaler later

## Decision

Prime Radiant will be lifted off individual laptops onto a Hostinger virtual private server running headless Obsidian first, with a move to AWS or Google Cloud deferred until scale demands it, and no on-premise local server.

## Why

The vault already crosses roughly 150MB for one team and the WeWork network makes a local server unattractive, so a VPS is a cheap, testable step up without committing to hyperscaler cost or design work. Once it is a service, APIs can provide the integration layer between departmental instances. Bonaventure explicitly de-risked the timing, saying the architecture can be worked out as the company grows rather than rushed now.

## Evidence

> Jehad Altoutou: I would rather do a virtual private server and hosting yours to start

## When

2026-06-16 · meeting [[2026-06-16-ai-native-ceo]] · decided by [[bonaventure-wong]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-06-16-ai-native-ceo|2026-06-16-ai-native-ceo]] — `sources/meetings/2026-06-16-ai-native-ceo.md`
