---
type: lesson
title: "Inherit most data residency from the cloud, own the operational last mile"
slug: cloud-inherits-most-data-residency-assurance
created: 2026-08-04
updated: 2026-08-04
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo, ai-office, marketing, hr, it-ops, finance, iso, pm, engineering, training]
status: observed
stated_by: jon-austin
sources: [2026-08-04-cto-update-data-sovereignty-engineering-insourcing]
related: [aws, azure, ai-native-infrastructure, hostinger-first-aws-long-term-platform]
confidence: high
---

# Inherit most data residency from the cloud, own the operational last mile

## What happened

Roughly 80 percent of data residency assurance can be inherited from the cloud provider under the shared responsibility model; the remaining 20 percent - retention, deletion, disposal and data handling on contract termination - is operational assurance Janus must document and provide itself.

## Why it matters

Regulated and quasi-regulated buyers will ask who guarantees where their data lives. Knowing that AWS, GCP and Azure now contractually hold the jurisdictional line means Janus does not have to rebuild that guarantee - but it also means the only gap a buyer can fail Janus on is the operational 20 percent, which is exactly the part no cloud contract covers and the part that is cheapest to write down early.

## The pattern

When you sit on top of a hyperscaler, split your compliance story in two: the parts you inherit from the provider's shared responsibility model and contractual terms, and the parts only you can assert. Publish assurances for the second set before a customer asks.

## Going forward

Write a Janus data-handling assurance statement covering retention, deletion, disposal and post-termination data handling, and cite the cloud provider's shared responsibility model for everything below it, rather than attempting a bespoke residency guarantee.

## Watch for

Provider behaviour has changed before - Azure once presented a Singapore availability zone that physically sat in Malaysia - so the inherited 80 percent must be re-verified per region and per provider rather than assumed, and any multi-cloud move re-opens it.

## Source

- [[2026-08-04-cto-update-data-sovereignty-engineering-insourcing]]

## Evidence

> Jon Austin: You're going to rely on the cloud provider itself, but then there's the operational 20% that Janus needs to provide assurance on.
