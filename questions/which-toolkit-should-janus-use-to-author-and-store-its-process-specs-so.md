---
type: question
title: Which toolkit should Janus use to author and store its process specs so that tok
slug: which-toolkit-should-janus-use-to-author-and-store-its-process-specs-so
created: 2026-04-27
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-28T08:19:26.944286+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-04-27-ceo-ai-native-iso-strategy, sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md]
related: [figma, notion, 2026-04-27-ceo-ai-native-iso-strategy]
---

# Which toolkit should Janus use to author and store its process specs so that token use stays low, agents can read and write them, and visuals can still be rendered inline?

## Context

Figma was the assumed default but has no text representation; Notion is the leading repository candidate but cannot render graphics; a text-flowchart format solves the token problem but has not been chosen. Simon may already have built tracking software that changes the answer. This choice determines the cost and feasibility of every downstream automation: the specs must be cheap for agents to read, modifiable when the agent changes the process, and renderable into the flowchart an ISO auditor expects. Choosing wrongly means re-authoring every department's documentation later.

## Why This Matters

This choice determines the cost and feasibility of every downstream automation: the specs must be cheap for agents to read, modifiable when the agent changes the process, and renderable into the flowchart an ISO auditor expects. Choosing wrongly means re-authoring every department's documentation later.

## Evidence

> Michael Bruck: Which is the best toolkit to use for this. Maybe it's something else.

## Expected Answer

A tooling decision naming the authoring format and the repository (and any renderer), validated by Michael and Simon on a real process before department-wide rollout.

## Answer

Partial (2026-11-26): On 2026-04-27 the team decided processes are captured as text/markdown specs that AI can read and write, rendered to a flowchart or PDF only when a human or audit needs it, and Notion was later deprecated in favour of Prime Radiant. The repository, renderer and a validation on a real process before rollout are not recorded.

Evidence: [[processes-as-text-specs]], [[deprecate-notion]], [[iso-process-documentation-pilot]]

## Sources

- [[2026-04-27-ceo-ai-native-iso-strategy]]
