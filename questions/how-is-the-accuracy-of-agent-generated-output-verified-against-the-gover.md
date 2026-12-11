---
type: question
title: "How is the accuracy of agent-generated output verified against the governance, p"
slug: how-is-the-accuracy-of-agent-generated-output-verified-against-the-gover
created: 2026-06-10
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-05T01:46:09.208302+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-10-janus-obsidian-ai-architecture]
related: [data-rating]
---

# How is the accuracy of agent-generated output verified against the governance, policy and ISO parameters it is supposed to respect?

## Context

The question was raised about someone generating continuously refreshed articles from recordings, and the host's answer was that Janus bakes governance, compliance and ISO parameters into the agents — which states the control but not how accuracy is measured or evidenced. The data-rating pitch and the institutional offering both rest on output being trustworthy; without a verification method the governance claim is unevidenced and the AAA rating ambition has no measurable basis.

## Why This Matters

The data-rating pitch and the institutional offering both rest on output being trustworthy; without a verification method the governance claim is unevidenced and the AAA rating ambition has no measurable basis.

## Evidence

> Speaker 1: Now the question is, how accurate is that data?

## Expected Answer

A defined accuracy or assurance method: sampling, human review gates, provenance tracking, or an auditable mapping from ISO and policy parameters to checks performed on agent output.

## Answer

Partial (2026-11-26): Pieces of an assurance method exist: Prime Radiant reasoning/knowledge changes are treated as evals, back-tested and scored before launch (2026-11-09); task confidence comes from multi-source corroboration, with Fireflies-only claims ranked lowest (2026-07-20); and the PM workflow agent was gated on AI Office and ISO conformance review (2026-04-27). Still missing: an auditable mapping from ISO and policy parameters to checks on agent output.

Evidence: [[prime-radiant-upgrades-validated-as-evals]], [[multi-source-corroboration-sets-task-confidence]], [[gate-pm-workflow-agent-on-ai-office-and-iso-review]]

## Sources

- [[2026-06-10-janus-obsidian-ai-architecture]]
