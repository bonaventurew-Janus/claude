---
type: question
title: "What legal and infrastructure boundary separates Janus's platform from the joint"
slug: what-legal-and-infrastructure-boundary-separates-janus-s-platform-from-t
created: 2026-09-15
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-15T08:30:13.959248+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-09-15-marketing-ceo-jv-poc-sales-enablement]
related: []
---

# What legal and infrastructure boundary separates Janus's platform from the joint-venture entity in a white-labelled deployment?

## Context

Janus is becoming part of a joint venture. Bonaventure's position is that the model is not the joint venture's; the JV gets the UI/UX and a white-labelled application while Janus retains the model and the context layer. He wants the legal and infrastructure architecture settled in parallel with the technical POC, before a contract is signed. The answer sets what Janus can contractually concede inside the JV, which IP stays on Janus's side of the line, and how infrastructure and tenancy must be partitioned. Getting it wrong after the POC is built would be expensive to unwind.

## Why This Matters

The answer sets what Janus can contractually concede inside the JV, which IP stays on Janus's side of the line, and how infrastructure and tenancy must be partitioned. Getting it wrong after the POC is built would be expensive to unwind.

## Evidence

> Bonaventure Wong: So we just needed to find legally what that looks like.

## Expected Answer

A legal opinion paired with an infrastructure architecture note defining the white-label boundary, IP ownership and tenancy model for JV deployments.

## Answer

Partial (2026-11-26): Keppel is a technology-partner model, not a legal JV; platform IP stays Janus IP under bespoke contract terms; platforms are sold as client-owned and powered by Janus, start on janusd subdomains, and are never deployed on-premise. A legal opinion and tenancy architecture note for JV deployments are not recorded.

Evidence: [[keppel-technology-partner-not-joint-venture]], [[keppel-ip-boundary-documented-in-contract]], [[client-owned-platform-powered-by-janus]], [[default-client-deployments-to-janusd-subdomains]], [[no-on-premise-deployment-red-line]]

## Sources

- [[2026-09-15-marketing-ceo-jv-poc-sales-enablement]]
