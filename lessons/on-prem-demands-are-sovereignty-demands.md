---
type: lesson
title: Enterprise on-prem demands are usually data-sovereignty demands
slug: on-prem-demands-are-sovereignty-demands
created: 2026-07-28
updated: 2026-07-28
captured_by: bonaventure-wong
audience: department
departments: [ai-office, engineering, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: observed
stated_by: bonaventure-wong
sources: [2026-07-28-cto-update-tech-in-housing-keppel-rollout]
related: [no-on-prem-or-single-tenant-offering, keppel, data-sovereignty]
confidence: high
---

# Enterprise on-prem demands are usually data-sovereignty demands

## What happened

Keppel's stated wish to host the platform in its own data centre was really a data-sovereignty requirement: contracting with a Singapore entity and keeping data in country satisfies it, so no on-premise or single-tenant build is needed.

## Why it matters

Taking an on-prem or single-tenant ask literally would have forced Janus to build and maintain isolated deployments, break the shared-model training loop that is the actual product, and carry per-customer infrastructure cost - when a local contracting entity and in-country data residency answered the real concern at no engineering cost.

## The pattern

When a large enterprise asks for its own infrastructure, test the underlying concern before designing for it. The concern is usually jurisdictional (which entity holds the contract, where the data physically sits) rather than architectural, and can be answered commercially and legally rather than with a separate deployment topology.

## Going forward

Do not offer on-premise or single-tenant deployment. Answer sovereignty questions with a local contracting entity and in-country data residency, and qualify the real requirement at CEO level before engineering commits to a topology.

## Watch for

Genuinely regulated buyers, particularly old-school banks, will still insist on single tenancy and will pay a premium for it; that is a pricing and segment decision, not a default. Also watch for commingling concerns, which are distinct from geographic sovereignty.

## Source

- [[2026-07-28-cto-update-tech-in-housing-keppel-rollout]]

## Evidence

> Bonaventure Wong: He was more concerned that it was a data sovereignty than anything else.
