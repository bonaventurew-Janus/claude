---
type: lesson
title: "Scope meeting recordings to the meeting, not to the calendar day"
slug: scope-meeting-recordings-to-the-meeting-not-the-day
created: 2026-07-20
updated: 2026-07-20
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]
related: [fireflies, prime-radiant, janus-brain]
confidence: high
---

# Scope meeting recordings to the meeting, not to the calendar day

## What happened

The 240-minute recording ran unbroken from the Prime Radiant working session through roughly seventy minutes of private restaurant conversation covering family, health, personal finances and immigration, and then back into two internal business reviews.

## Why it matters

A recorder that is never stopped pulls personal conversation, third-party voices who never consented, and material that belongs nowhere near a company knowledge base straight into the ingestion pipeline. Once it is in the raw source store it is retained permanently by design, because immutable raw sources are the foundation of the whole confidence model. That turns an operator convenience into a privacy and retention exposure, and it dilutes the digest with content that has no business value.

## The pattern

Continuous capture optimised for never missing a meeting will, by construction, also capture everything between meetings. A knowledge system that deliberately never deletes its raw sources therefore needs the boundary enforced at capture time, not at parse time, because the parser can exclude personal content from the digest but cannot remove it from the vault.

## Going forward

Bind recordings to calendar events rather than to a session or a device, stop the recorder when the meeting ends, and give people an explicit way to have a raw capture purged. Parsers should exclude clearly personal segments from durable pages and say in the coverage notes that they did so.

## Watch for

The same recording contained third parties such as restaurant staff who never consented, and individual immigration and health details. Watch for these leaking into person pages through automated enrichment, and for the knowledge base growing on audio with no business content.

## Source

- [[2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]]

## Evidence

> Speaker 2: "Can I get the dessert please?"
