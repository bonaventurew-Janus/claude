---
type: decision
title: "Non-technical staff reach the memory system through a guarded agent, not Claude Cowork"
slug: guard-non-technical-access-behind-containerized-agent
created: 2026-06-11
updated: 2026-06-11
departments: [ai-office, office-of-ceo]
status: resolved
owner: michael-bruck
decided_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-06-11-ai-native-stack-intro-jono-austin]
related: [claude-cowork, slack]
audience: department
captured_by: bonaventure-wong
confidence: medium
---

# Non-technical staff reach the memory system through a guarded agent, not Claude Cowork

## Decision

Non-technical users will access the institutional memory through a sandboxed containerized agent surfaced in Slack rather than being put directly in front of Claude Cowork.

## Why

A non-technical user has already broken the system once by working directly against it, and the current on-device design means every such incident costs an engineer a visit to someone's laptop. Michael assessed Open Claw as too dangerous for this role; Nanobot — a stripped-down containerized equivalent from ex-Wix engineers that runs in Docker with limited filesystem access — can be boxed so it cannot go rogue, and its per-group backend routing lets each department reach only its own system. Slack becomes the UI because staff already live there. This is a front-end/middleware layer only and does not replace systems of record. Confidence is medium because the choice is backed by a prototype on Michael's machine rather than a completed rollout.

## Evidence

> jdg-cr02 DXB Office [21:03]: We want people to be able to access most of this stuff through Slack messages.

## When

2026-06-11 · meeting [[2026-06-11-meeting-discussion-with-jon]] · decided by [[michael-bruck]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-06-11-meeting-discussion-with-jon|2026-06-11-meeting-discussion-with-jon]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin|2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`
