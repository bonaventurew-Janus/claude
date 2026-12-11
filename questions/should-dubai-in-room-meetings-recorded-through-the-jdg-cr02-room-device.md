---
type: question
title: Should Dubai in-room meetings recorded through the jdg-cr02 room device be recon
slug: should-dubai-in-room-meetings-recorded-through-the-jdg-cr02-room-device
created: 2026-04-08
status: resolved
updated: 2026-11-26
audience: department
captured_at: "2026-09-26T08:27:36.846121+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-04-08-it-ops-approval-request-candidate-assessment, sources/meetings/2026-04-08-it-ops-approval-request-candidate-assessment.md]
related: [2026-04-08-it-ops-approval-request-candidate-assessment]
---

# Should Dubai in-room meetings recorded through the jdg-cr02 room device be reconfigured so Fireflies attributes utterances to named participants instead of the room account?

## Context

All ten transcribed utterances of this 20-minute session carry the single label 'jdg-cr02 DXB Office', and the room device itself is enrolled as an attendee. Speech recognition on the room microphone also degraded badly enough that most of the session produced no usable text. Every meeting held in this room is currently unattributable, which makes decisions, action items and accountability impossible to extract and turns the room device into a phantom person in the people graph; fixing the capture path changes what the brain can learn from all DXB in-room meetings, not just this one.

## Why This Matters

Every meeting held in this room is currently unattributable, which makes decisions, action items and accountability impossible to extract and turns the room device into a phantom person in the people graph; fixing the capture path changes what the brain can learn from all DXB in-room meetings, not just this one.

## Evidence

> jdg-cr02 DXB Office: Hey, CR2, is this room okay?

## Expected Answer

An IT-Ops decision with a named owner on room-device capture: either per-participant capture (individual Fireflies/Meet joins or a speaker-attribution setting) or an explicit policy that room-device recordings are not ingested, plus a rule that device accounts are excluded from attendee resolution.

## Answer

Resolved 2026-11-26: Yes. On 2026-10-19 the rule became that meetings are recorded from personal devices rather than the Dubai room account, with every speaker tagged in Fireflies afterwards, because a room account stamps all participants with one identity that cannot be separated later.

Evidence: [[stop-recording-meetings-on-the-room-account]], [[multi-source-corroboration-sets-task-confidence]]

## Sources

- [[2026-04-08-it-ops-approval-request-candidate-assessment]]
