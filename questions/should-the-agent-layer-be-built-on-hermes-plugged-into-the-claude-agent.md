---
type: question
title: Should the agent layer be built on Hermes plugged into the Claude Agent SDK rath
slug: should-the-agent-layer-be-built-on-hermes-plugged-into-the-claude-agent
created: 2026-06-11
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-30T04:13:43.297659+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-06-11-ai-native-stack-intro-jono-austin]
related: [hermes, claude, nano-claw, slack, anthropic]
---

# Should the agent layer be built on Hermes plugged into the Claude Agent SDK rather than running users through Claude Cowork?

## Context

Jono recommended Hermes as an open-source abstraction above provider-specific integrations that also brings persistence, user preferences, environmental constraints and guardrails. Michael had it on the tracker but untouched, and is separately prototyping Nano Claw in Docker with Slack as the front end; he asked Jono directly whether he should go into it. It is the platform choice for how every non-technical employee will reach the knowledge system, and it determines how much of Anthropic's harness Janus depends on versus an abstraction it controls - the same lock-in argument Michael made about models being commodities.

## Why This Matters

It is the platform choice for how every non-technical employee will reach the knowledge system, and it determines how much of Anthropic's harness Janus depends on versus an abstraction it controls - the same lock-in argument Michael made about models being commodities.

## Evidence

> **jdg-cr02 DXB Office** [26:50]: what I'm thinking about taking something like that plugging into the Claude agent SDK so you're not running it through Cowork

## Expected Answer

An architecture decision after the Hermes evaluation, naming the chosen abstraction layer, its relationship to the Claude Agent SDK and Nano Claw, and the migration path.

## Answer

Partial (2026-11-26): On 2026-06-11 the meeting assigned an evaluation and implementation of Hermes as the abstraction layer for agentic AI. No later record confirms Hermes was adopted, or whether it was plugged into the Claude Agent SDK rather than the alternatives.

Evidence: [[adopt-hermes-framework]]

## Sources

- [[2026-06-11-ai-native-stack-intro-jono-austin]]
