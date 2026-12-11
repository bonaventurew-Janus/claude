---
type: question
title: What legal and governance layer should sit over Prime Radiant once agents are making decisions across countries and about personnel?
slug: what-legal-and-governance-layer-should-sit-over-prime-radiant-once-agent
created: 2026-10-19
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-09T08:21:14.988268+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-10-19-townhall-prime-radiant-showcase]
related: [prime-radiant]
---

# What legal and governance layer should sit over Prime Radiant once agents are making decisions across countries and about personnel?

## Context

Prime Radiant is moving from generating documents to recommending and eventually making decisions, and it already holds people, vendor and project knowledge across Dubai, Singapore and the UK. The answer given in the meeting covered the technical control - a constitution file the model reads first, plus a curator - but not legal or jurisdictional protection. Agent decision-making that touches personnel or crosses jurisdictions carries employment, data-protection and liability exposure that the constitution file does not address, and the answer shapes what the AWS deployment is allowed to do once it is always on.

## Why This Matters

Agent decision-making that touches personnel or crosses jurisdictions carries employment, data-protection and liability exposure that the constitution file does not address, and the answer shapes what the AWS deployment is allowed to do once it is always on.

## Evidence

> Jon Austin: "What is the governance, the legal governance? That is the layer of sort of protection from a country, personnel, all of that."

## Expected Answer

A written governance position from the legal function covering jurisdiction, personnel data and decision liability, with named approval gates for agent actions.

## Answer

Partial (2026-11-26): Prime Radiant is positioned as a governed knowledge bank with KYC/AML-style access, authorisation and audit logs over which agents use it, and policy and legal are global functions with local entities adapting compliance. No legal-function position on jurisdiction, personnel data or agent approval gates exists.

Evidence: [[prime-radiant-as-add-on-to-ai-platforms]], [[global-policy-set-centrally-adapted-locally]]

## Sources

- [[2026-10-19-townhall-prime-radiant-showcase]]
