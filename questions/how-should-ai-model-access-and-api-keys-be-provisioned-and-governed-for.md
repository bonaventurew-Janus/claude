---
type: question
title: How should AI model access and API keys be provisioned and governed for staff ou
slug: how-should-ai-model-access-and-api-keys-be-provisioned-and-governed-for
created: 2026-04-06
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-26T13:21:00.920083+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-04-06-ai-native-ceo]
related: [claude-code, minimax, gemini, asana, ai-registry]
---

# How should AI model access and API keys be provisioned and governed for staff outside the AI Office who adopt tools on their own initiative?

## Context

Lysander Liu was found running Claude Code with Minimax and n8n, having chosen Minimax specifically to avoid requesting a Gemini API key from the AI Office. Bonaventure named this as exactly the class of problem needing a managed answer, while both he and Michael had rejected a blocking posture in the Asana discussion minutes earlier. It determines whether the AI registry is a real control or a paper one. Unmanaged keys and unvetted models put company data outside Janus's ISO 42001 posture, and the answer sets the cost and speed of onboarding every future self-starter across 30 to 60 offices.

## Why This Matters

It determines whether the AI registry is a real control or a paper one. Unmanaged keys and unvetted models put company data outside Janus's ISO 42001 posture, and the answer sets the cost and speed of onboarding every future self-starter across 30 to 60 offices.

## Evidence

> Bonaventure Wong: Yeah, we need to figure how that's going to be managed.

## Expected Answer

A written provisioning and governance policy naming approved models, a self-service or fast-path key request route, who approves, and how self-adopted tooling is detected and brought into the registry.

## Answer

Partial (2026-11-26): Ownership is clear: the AI Office owns tool selection, evaluation and budget, and new tools go through its evaluation process (2025-11-17, 2026-06-17); AI vendors are budgeted as separate subscription and token lines; a lesson calls for per-key spend attribution. Still missing: a written key-provisioning route, approver and self-adopted-tool detection.

Evidence: [[michael-bruck-owns-company-ai-tooling]], [[ai-tool-proposals-through-ai-office-evaluation]], [[ai-vendor-budget-split-subscription-and-tokens]], [[ai-api-spend-needs-per-key-attribution]]

## Sources

- [[2026-04-06-ai-native-ceo]]
