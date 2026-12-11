---
type: question
title: Should Janus require named per-speaker Fireflies profiles on shared meeting-room
slug: should-janus-require-named-per-speaker-fireflies-profiles-on-shared-meet
created: 2026-04-01
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-26T08:27:32.036287+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-04-01-uk-second-market-plan-singapore-funding-close]
related: [fireflies, prime-radiant]
---

# Should Janus require named per-speaker Fireflies profiles on shared meeting-room accounts so that first-person commitments made from a room device remain attributable?

## Context

Every Janus-side utterance in this meeting - including the Singapore signing commitment, the no-exclusivity position and the country-level P&L rule - is recorded against the Dubai room account label 'jdg-cr02 DXB Office' rather than a named person. The same failure mode was flagged in the 2026-03-20 UK licence pitch, where two Janus-side voices shared a single room label. Decisions, action-item ownership and accountability in the Prime Radiant graph depend on speaker identity. When a room account absorbs the speaker, attribution has to be inferred from content, which is unverifiable later and is exactly the kind of inference that should not silently harden into company memory.

## Why This Matters

Decisions, action-item ownership and accountability in the Prime Radiant graph depend on speaker identity. When a room account absorbs the speaker, attribution has to be inferred from content, which is unverifiable later and is exactly the kind of inference that should not silently harden into company memory.

## Evidence

> jdg-cr02 DXB Office: So I'm leaving this Sunday, going to Singapore and then I'm meeting two.

## Expected Answer

A policy decision on Fireflies room-account configuration, plus a backfill rule for meetings already captured under room labels.

## Answer

Resolved 2026-11-26: Yes. On 2026-10-19 Janus decided meetings should be recorded from personal devices rather than the Dubai room account, with every speaker tagged in Fireflies afterwards. A room account stamps all participants with one identity that cannot be separated later. Fireflies remains mandated on all meetings.

Evidence: [[stop-recording-meetings-on-the-room-account]], [[room-account-recordings-collapse-speaker-identity]], [[mandate-fireflies-recording-on-all-meetings]]

## Sources

- [[2026-04-01-uk-second-market-plan-singapore-funding-close]]
