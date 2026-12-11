---
type: question
title: Should Janus build its own agent harness rather than relying on the Claude and O
slug: should-janus-build-its-own-agent-harness-rather-than-relying-on-the-clau
created: 2026-09-14
status: open
updated: 2026-11-26
audience: department
captured_at: "2026-09-14T13:45:52.203051+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-09-14-ceo-roundtable]
related: [claude]
---

# Should Janus build its own agent harness rather than relying on the Claude and OpenAI harnesses and on VS Code as an interface?

## Context

The discussion distinguished the models, which are commodity and improving without Janus investment, from the harness around them, which is where the observed capability actually comes from. The point was made that Claude performs well largely because of its harness, that VS Code is itself a harness but unreasonable to expect non-engineers like Andrew to use, and that all providers ship SDKs that would let Janus replicate harness functionality behind its own interfaces. It decides whether the orchestration and agent layer -- the part of the stack Janus claims as its differentiator -- is something the company builds and controls or something it rents, which affects switching costs, the ability to swap models for token economics, and whether non-technical staff and clients can use the system at all.

## Why This Matters

It decides whether the orchestration and agent layer -- the part of the stack Janus claims as its differentiator -- is something the company builds and controls or something it rents, which affects switching costs, the ability to swap models for token economics, and whether non-technical staff and clients can use the system at all.

## Evidence

> jdg-cr03 DXB Office: We may want to consider building our own harness that's more tailored

## Expected Answer

A technical decision brief comparing building on provider SDKs against wrapping existing harnesses, with cost, model-portability and user-interface implications.

## Answer

Partial (2026-11-26): On 2026-10-07 Prime Radiant was positioned as a governed knowledge-bank add-on to Claude and Gemini rather than Janus building its own front-end app, model or agents, consistent with the earlier buy-and-bridge stance. No technical brief comparing provider SDKs against wrapping existing harnesses exists.

Evidence: [[prime-radiant-as-add-on-to-ai-platforms]], [[ai-native-buy-existing-models-not-build]]

## Sources

- [[2026-09-14-ceo-roundtable]]
