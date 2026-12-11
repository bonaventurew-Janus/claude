---
type: question
title: Can the Fireflies speaker labels for the Dubai conference-room device be split i
slug: can-the-fireflies-speaker-labels-for-the-dubai-conference-room-device-be
created: 2026-04-08
status: resolved
audience: department
captured_at: "2026-09-27T13:17:05.926219+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-04-08-it-ops-approval-request-candidate-assessment]
related: [fireflies]
updated: 2026-11-26
---

# Can the Fireflies speaker labels for the Dubai conference-room device be split into named participants so in-room meetings are attributable?

## Context

All ten captured sentences in this 19.8-minute meeting carry the single label 'jdg-cr02 DXB Office', the Google Meet room device account, rather than the three named attendees who were physically present. The same room device also appears in the attendee list as two separate pseudo-people. Any meeting held in this room produces a transcript with zero attribution, which means decisions, commitments and ownership cannot be assigned to a person. That silently degrades every downstream digest, task and accountability trail from the Dubai office, and it also injects room-device accounts into the people graph.

## Why This Matters

Any meeting held in this room produces a transcript with zero attribution, which means decisions, commitments and ownership cannot be assigned to a person. That silently degrades every downstream digest, task and accountability trail from the Dubai office, and it also injects room-device accounts into the people graph.

## Evidence

> jdg-cr02 DXB Office: Hey, CR2, is this room okay?

## Expected Answer

An owner confirmation from IT Ops on whether Fireflies speaker separation or voice enrolment can be enabled for room-device captures, or a documented policy that in-room Dubai meetings need a named-device or per-person join.

## Answer

Resolved 2026-11-26: Not for room-device captures. Fireflies binds everyone in the room to the room account and cannot separate them afterwards; voice prints are not a fallback. The documented policy (2026-10-19) is to stop recording on the Dubai room account, record from personal devices and tag every speaker in Fireflies after the meeting.

Evidence: [[stop-recording-meetings-on-the-room-account]], [[room-account-recordings-collapse-speaker-identity]], [[room-account-recordings-corrupt-people-identity]]

## Sources

- [[2026-04-08-it-ops-approval-request-candidate-assessment]]
