---
type: lesson
title: Over-restrictive default confidentiality silently breaks knowledge pipelines
slug: over-restrictive-confidentiality-breaks-knowledge-pipelines-4d18b5
created: 2026-07-27
updated: 2026-07-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-07-27-ceo-day-prime-radiant-keppel-hr-website]
related: [prime-radiant, monday-com]
confidence: high
people_review: pending
---

# Over-restrictive default confidentiality silently breaks knowledge pipelines

## What happened

The Prime Radiant's confidentiality setting is turned so high that every meeting is classified confidential, so nothing passes through to Monday for Michael and neither he nor Jehad can debug the pipeline.

## Why it matters

A visibility default set for worst-case sensitivity does not fail loudly; it produces an empty but apparently healthy pipeline. Here it simultaneously starved the task system and removed the operators' ability to diagnose why, turning a configuration choice into an unobservable outage on the company's primary knowledge system.

## The pattern

Security defaults chosen without a corresponding observability path create silent failure: the system appears to run, the output is empty, and the people who could fix it are the same people the default excludes.

## Going forward

Define graded sensitivity tiers rather than a single dial, and guarantee that the platform operators retain a debugging view even for restricted content; the same GitHub repository is already visible only to three people, so the marginal risk of loosening the meeting default is small.

## Watch for

Loosening the dial without agreeing what genuinely must stay restricted - board, investor, legal, compensation and personnel material - would over-correct; and the boundary must be settled before content is shared into other people's vaults.

## Source

- [[2026-07-27-ceo-day-prime-radiant-keppel-hr-website]]

## Evidence

> Speaker 1 [22:59]: But the problem is the meetings it's not passing anything for me everything is under the is considered confidential.
