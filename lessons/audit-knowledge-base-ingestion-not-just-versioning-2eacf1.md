---
type: lesson
title: Version overwrite is not a substitute for auditing what enters the knowledge base
slug: audit-knowledge-base-ingestion-not-just-versioning-2eacf1
created: 2026-07-15
updated: 2026-07-15
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-07-15-emma-sync-persona-certification-keppel-white-label-model]
related: [prime-radiant, certification-programme, institutional-memory-wiki]
confidence: high
people_review: pending
---

# Version overwrite is not a substitute for auditing what enters the knowledge base

## What happened

Outdated sister-company material has been loaded into Prime Radiant, and the working assumption that a newer version automatically overwrites the old one does not hold for content that will never be superseded. Emma flagged that the certification content risks referencing the old way of doing things; Bonaventure confirmed no audit of what goes in has ever been done.

## Why it matters

Prime Radiant is the intended source for building certifications and, further out, for shared company memory. If superseded material sits in it unmarked, every downstream artefact generated from it inherits the error silently, and the error is invisible precisely because nobody expects it to still be there.

## The pattern

Teams assume a knowledge base self-corrects because new documents displace old ones. That only holds where a successor document will actually be written. Content describing a discontinued way of working has no successor, so it persists indefinitely and looks current. Ingestion needs a provenance and validity check at the door, not just a versioning rule.

## Going forward

Introduce an ingestion audit for Prime Radiant that records provenance and validity for each source, and explicitly marks or removes material describing superseded ways of working rather than relying on newer versions to displace it.

## Watch for

Certification and training content generated from Prime Radiant quietly reproducing sister-company-era process; and the same gap on translated material, where quality effort has gone into translation rather than into whether the underlying source is still correct.

## Source

- [[2026-07-15-emma-sync-persona-certification-keppel-white-label-model]]

## Evidence

> Emma McCall: "I know what Michael says is that when a new version comes along, it'll automatically overwrite it"
