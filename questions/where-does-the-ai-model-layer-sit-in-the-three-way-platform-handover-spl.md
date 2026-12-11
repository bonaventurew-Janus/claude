---
type: question
title: "Where does the AI model layer sit in the three-way platform handover split between the digital twin platform, the traditional software and the AI-native products?"
slug: where-does-the-ai-model-layer-sit-in-the-three-way-platform-handover-spl
created: 2026-01-06
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-06T08:25:51.630130+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-01-06-p-to-j-transition-technical-team-and-code-handover]
related: [digital-twin, ai-native, persagy]
---

# Where does the AI model layer sit in the three-way platform handover split between the digital twin platform, the traditional software and the AI-native products?

## Context

Rosa presented Dr. Jiang's split of the platform into the building digital twin platform, the traditional software and the AI-native products, each with its own freeze and transition date. Bonaventure argued the traditional software should eventually all be AI-enabled and that the AI-native layer is really internal infrastructure, and deferred the question rather than resolving it. The split determines the freeze dates, what the Janus CTO signs off on at handover, and which pieces of the Persagy codebase Janus actually owns and can extend. Getting it wrong means taking over a foundation that cannot be AI-enabled later.

## Why This Matters

The split determines the freeze dates, what the Janus CTO signs off on at handover, and which pieces of the Persagy codebase Janus actually owns and can extend. Getting it wrong means taking over a foundation that cannot be AI-enabled later.

## Evidence

> Bonaventure Wong: I don't know why he hasn't separated.

## Expected Answer

An architecture decision agreed between the incoming Janus CTO and Dr. Jiang, mapping each component to a handover phase and a freeze date.

## Answer

Not answered yet. When a later meeting or decision settles it, janus-brain writes the answer here with its source. You can also answer it yourself and set `status: answered`.

Triage 2026-11-26: no vault evidence found; needs an architecture decision between the Janus CTO and Dr. Jiang mapping each component, including the AI model layer, to a handover phase and freeze date.

## Sources

- [[2026-01-06-p-to-j-transition-technical-team-and-code-handover]]
