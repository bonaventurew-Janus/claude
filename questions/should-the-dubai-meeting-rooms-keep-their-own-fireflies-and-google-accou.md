---
type: question
title: "Should the Dubai meeting rooms keep their own Fireflies and Google accounts, or"
slug: should-the-dubai-meeting-rooms-keep-their-own-fireflies-and-google-accou
created: 2026-07-20
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-26T08:28:00.839321+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, sources/meetings/2026-09-11-pj-platform-design-call-abandoned.md]
related: [2026-09-11-pj-platform-design-call-abandoned, fireflies]
---

# Should the Dubai meeting rooms keep their own Fireflies and Google accounts, or should every recording run under the account of the person who scheduled the meeting?

## Context

People walking into the Dubai room click the calendar entry on the room system, so the recording joins as the room identity JDGCR01 and every in-room speaker collapses into that one account. The room account also picked up meetings the room was merely invited to. Michael said it needs cleaning up but the change was left as something to work on, and this transcript itself carries only unlabelled Speaker 1 to Speaker 9 identifiers. It determines whether speaker attribution can ever rise above the lowest confidence tier, which in turn determines whether meeting-derived action items can carry real owners and whether knowledge can be attached to the right person pages. It also determines which account's retention and access policy governs the recording.

## Why This Matters

It determines whether speaker attribution can ever rise above the lowest confidence tier, which in turn determines whether meeting-derived action items can carry real owners and whether knowledge can be attached to the right person pages. It also determines which account's retention and access policy governs the recording.

## Evidence

> Speaker 1: "Does the room need to have its own Fireflies account?"

## Expected Answer

An IT decision recorded as policy, specifying which account records room meetings, whether the room's own recorder account is removed, and what manual speaker-tagging step is required before a transcript is parsed.

## Answer

Resolved 2026-11-26: No, at least for recording. On 2026-10-19 Janus decided meetings should be recorded from personal devices rather than the Dubai room account, with every speaker tagged in Fireflies afterwards. A room account collapses all speakers into one identity.

Evidence: [[stop-recording-meetings-on-the-room-account]], [[room-account-recordings-collapse-speaker-identity]]

## Sources

- [[2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]]
