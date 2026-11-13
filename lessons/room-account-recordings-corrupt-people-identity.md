---
type: lesson
title: "Shared room accounts poison a knowledge base's people graph"
slug: room-account-recordings-corrupt-people-identity
created: 2026-10-19
updated: 2026-10-19
captured_by: bonaventure-wong
audience: department
departments: [ai-office, engineering, finance, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: observed
stated_by:
sources: [2026-10-19-townhall-prime-radiant-showcase, sources/meetings/2026-10-19-townhall-prime-radiant-showcase.md]
related: [prime-radiant, fireflies-is-the-standard-recording-tool, jdg-cr03-dxb-office, 2026-10-19-townhall-prime-radiant-showcase]
confidence: high
---

# Shared room accounts poison a knowledge base's people graph

## What happened

Room-account recordings corrupt people identity: Prime Radiant created person pages for JDG-CR01, 02 and 03, treating the Dubai meeting rooms as colleagues.

## Why it matters

Everything the knowledge base concludes is weighted by who said it. When a shared room account supplies the speaker identity, every voice in the room collapses into one fictitious person, the graph gains people who do not exist, and the attribution cannot be recovered afterwards because there is nothing left to split.

## The pattern

Any capture pipeline that takes speaker identity from the recording device inherits the device's identity, not the speaker's. Shared devices - meeting rooms, conference phones, shared logins - must either be kept out of the capture path or paired with a mandatory human tagging step before the source is ingested.

## Going forward

Record from personal devices so the transcriber emits distinct speaker slots, tag every speaker in Fireflies before the source is ingested, and treat any source whose speaker is a room account as unattributed rather than attributing it to the room.

## Watch for

Person pages created for room accounts, shared logins or bot participants; decisions and tasks attributed to a merged or shared label; and the temptation to fix attribution by asking people to announce themselves, which does not work because the room account overwrites it anyway.

## Source

- [[2026-10-19-townhall-prime-radiant-showcase]]

## Evidence

> jdg-cr03 DXB Office: "it actually created a people entry in the primary for JDG CR01, 2 and 3 thinking was a person. It's like no, no, no"
