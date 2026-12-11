---
type: question
title: Should Dubai in-room meetings recorded through the jdg-cr02 room device be recon
slug: should-dubai-in-room-meetings-recorded-through-the-jdg-cr02-room-device-9e98c5
created: 2026-04-08
status: resolved
updated: 2026-11-26
audience: department
captured_at: "2026-09-26T13:24:12.567660+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-04-08-it-ops-approval-request-candidate-assessment]
related: []
---

# Should Dubai in-room meetings recorded through the jdg-cr02 room device be reconfigured so Fireflies attributes utterances to named participants instead of the shared room account?

## Context

All eleven transcribed utterances of this 20-minute session carry the single label 'jdg-cr02 DXB Office', and the room device itself was enrolled as a meeting attendee. Recognition on the room microphone degraded badly enough that roughly 90 percent of the session produced no usable text. The defect propagates downstream: in the 2026-04-09 sibling meeting, action items are assigned to '@jdg-cr02' as though the room device were an accountable person. Every meeting held in this room is currently unattributable, which makes decisions, action items and accountability impossible to extract and turns a device account into a phantom person in the people graph that then receives task assignments. Fixing the capture path changes what the brain can learn from all DXB in-room meetings, not just this one.

## Why This Matters

Every meeting held in this room is currently unattributable, which makes decisions, action items and accountability impossible to extract and turns a device account into a phantom person in the people graph that then receives task assignments. Fixing the capture path changes what the brain can learn from all DXB in-room meetings, not just this one.

## Evidence

> jdg-cr02 DXB Office: Hey, CR2, is this room okay?

## Expected Answer

An IT-Ops decision with a named owner on room-device capture - either per-participant capture (individual Fireflies/Meet joins or a speaker-attribution setting) or an explicit policy that room-device recordings are not ingested - plus a rule excluding device accounts from attendee resolution and from action-item assignment.

## Answer

Resolved 2026-11-26: Yes. On 2026-10-19 the rule became that meetings are recorded from personal devices rather than the Dubai room account, with every speaker tagged in Fireflies afterwards, because a room account stamps all participants with one identity that cannot be separated later. Fireflies alone also cannot authorise task confidence.

Evidence: [[stop-recording-meetings-on-the-room-account]], [[multi-source-corroboration-sets-task-confidence]]

## Sources

- [[2026-04-08-it-ops-approval-request-candidate-assessment]]
