---
type: lesson
title: "Cross-meeting corroboration, not single-transcript confidence, should promote knowledge into tasks"
slug: cross-meeting-corroboration-promotes-knowledge-to-tasks
created: 2026-07-20
updated: 2026-07-20
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-07-20-it-ops-security-device-fleet-monday-upgrade, sources/meetings/2026-04-08-it-ops-approval-request-candidate-assessment.md]
related: [fireflies, it-ops, monday-com, 2026-04-08-it-ops-approval-request-candidate-assessment]
confidence: high
---

# Cross-meeting corroboration, not single-transcript confidence, should promote knowledge into tasks

## What happened

Fireflies does not perform voice-print identification, so speakers must be labelled by hand after every recording and any single meeting's output stays low confidence. Confidence rises only when the same topic appears across several independent meetings, and that corroboration is what should promote an item into an actual task.

## Why it matters

The meeting-intelligence pipeline that feeds departmental knowledge bases and Monday tasks is built on a transcription layer with no speaker biometrics. Treating a single transcript as authoritative attributes decisions and commitments to the wrong people and creates tasks nobody owns, which destroys trust in the whole system at exactly the point it is being rolled out company-wide.

## The pattern

When the capture layer has known attribution weakness, confidence should be a function of independent repetition rather than of any single source. An item mentioned once in one meeting is a signal; the same item surfacing in separate discussions is evidence, and only evidence should become an assigned task.

## Going forward

Grade meeting-derived items by how many independent meetings support them, keep single-mention items as findings rather than tasks, and keep manual speaker labelling as a standing post-recording step until voice-print identification is available.

## Watch for

Manual speaker labelling is easy to skip, which silently lowers quality without any visible failure. Also watch for the reverse failure, where chit-chat repeated across meetings gets promoted because repetition alone was treated as significance.

## Source

- [[2026-07-20-it-ops-security-device-fleet-monday-upgrade]]

## Evidence

> Bonaventure Wong: Firefly does not do voice print. Voice print is a problem.
