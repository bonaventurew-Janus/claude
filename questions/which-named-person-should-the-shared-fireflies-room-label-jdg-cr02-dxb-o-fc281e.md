---
type: question
title: Which named person should the shared Fireflies room label jdg-cr02 DXB Office be
slug: which-named-person-should-the-shared-fireflies-room-label-jdg-cr02-dxb-o-fc281e
created: 2026-04-16
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-27T13:17:10.630608+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-04-16-greece-market-entry-introducer-terms-christos-vlachos]
related: [fireflies]
---

# Which named person should the shared Fireflies room label jdg-cr02 DXB Office be mapped to, and can per-speaker voice profiles be configured for that Dubai conference room?

## Context

The entire Janus side of this call is attributed to the shared Dubai conference-room account jdg-cr02 DXB Office rather than to a person. Attribution was resolvable only from context: Bonaventure is the meeting host, only two parties are on the call, and Christos closes with 'Bye, Bonaventure'. Diarization also leaked, attributing Christos's line 'Bonaventure' at 16:20 to the room account. Every commitment on the Janus side of this meeting, including the introducer term sheet and the London schedule, is recorded against a room rather than an accountable person. Until the room label is mapped or voice profiles are configured, every meeting recorded in that room produces action items with no defensible owner.

## Why This Matters

Every commitment on the Janus side of this meeting, including the introducer term sheet and the London schedule, is recorded against a room rather than an accountable person. Until the room label is mapped or voice profiles are configured, every meeting recorded in that room produces action items with no defensible owner.

## Evidence

> jdg-cr02 DXB Office: I'll let you know in these few days what my schedule looks like.

## Expected Answer

A Fireflies configuration decision mapping the room account to named speakers, or a standing parser rule that resolves jdg-cr02 DXB Office to a person per meeting from the host and participant list.

## Answer

Partial (2026-11-26): The identity behind the shared room-account label is not confirmed anywhere in the vault, so who spoke (and who owns the resulting commitments) remains unattributed. On the process side, the 2026-10-19 townhall concluded that meetings should be recorded from personal devices rather than the Dubai room account, with every speaker tagged in Fireflies afterwards, because a room recording cannot be split back into individuals; room accounts are also now excluded from person-page stub-fill. Still missing: owner confirmation of the speakers for this meeting.

Evidence: [[stop-recording-meetings-on-the-room-account]], [[vault-maintenance-review]]

## Sources

- [[2026-04-16-greece-market-entry-introducer-terms-christos-vlachos]]
