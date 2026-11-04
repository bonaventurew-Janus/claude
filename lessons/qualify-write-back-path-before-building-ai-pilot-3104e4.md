---
type: lesson
title: Qualify the write-back path before scoping a building-AI pilot
slug: qualify-write-back-path-before-building-ai-pilot-3104e4
created: 2026-11-02
updated: 2026-11-02
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-11-02-jll-janus-digital]
related: [jll, procter-and-gamble, data-sovereignty]
confidence: high
---

# Qualify the write-back path before scoping a building-AI pilot

## What happened

Cloud-originated write-back through the corporate firewall is the specific control that has historically stopped this class of project at P&G. Write-back from a local on-site device was tolerated; write-back punching in from outside the firewall was not. The JLL side reported the red lines may be softening because of a generational change among P&G engineers, and that Janus Digital may already be doing cloud write-back in China.

## Why it matters

Janus Digital's entire value proposition depends on writing back into client building systems to micro-adjust them. If the client's infosec policy forbids cloud-originated write-back, the model degrades to read-only analytics and the outcome-based shared-savings commercial model collapses with it. Discovering this at pilot-scoping time wastes months of enterprise sales cycle in an account where the buyer already warned the process is slow.

## The pattern

In enterprise building-AI deals the blocker is almost never the model and almost never the commercial terms - it is the control-plane path into the client's operational technology. The decisive qualifying question is not "do you like the model" but "what is your policy on cloud-originated write-back into building systems, and what would have to be true to permit it". Ask it in the first conversation, not after a site has been nominated.

## Going forward

Add an explicit write-back and cloud-egress qualification to step one of the nine-step discovery process, alongside the data health check, and capture the answer per client before a PoC site is nominated. Prepare the certification programme as the standing answer to that question rather than introducing it reactively.

## Watch for

The report that P&G's red lines are weakening is one person's read, not a policy position, and the same person said he still had to check. Treat a softening signal as a hypothesis until infosec confirms it in writing. Also watch for the inverse failure: offering an on-premise or local-device deployment to get past the control and then inheriting the on-premise operating costs the commercial model does not price.

## Source

- [[2026-11-02-jll-janus-digital]]

## Evidence

> Fitchett, James [voice 2 of 2, shared name, unverified]: they kind of really had an issue with it kind of punching from outside the firewall
