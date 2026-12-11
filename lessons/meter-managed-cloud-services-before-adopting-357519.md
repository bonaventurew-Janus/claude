---
type: lesson
title: Meter managed cloud services on a short trial before adopting them
slug: meter-managed-cloud-services-before-adopting-357519
created: 2026-08-03
updated: 2026-08-03
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-08-03-p-to-j-transition-ceo-weekly-meeting]
related: [aws, ai-native-infrastructure, audit-inherited-cloud-accounts-before-accepting-the-bill]
confidence: high
---

# Meter managed cloud services on a short trial before adopting them

## What happened

Enabling AWS CloudWatch cost US$300 in two days, projecting to roughly US$4,500 per month against a total cloud spend of about US$12,000 per month, so it was switched off after the trial.

## Why it matters

A single observability service was on track to consume more than a third of the entire cloud budget; catching that inside two days rather than at the end of a billing cycle is the difference between a US$300 experiment and a US$4,500 per month structural cost.

## The pattern

Usage-metered managed services can carry a run rate that dwarfs the workload they observe. Turn them on deliberately for a short bounded window, read the actual meter, project the monthly run rate, and only then choose between the managed service and a self-built equivalent.

## Going forward

Require a measured trial window and a projected monthly run rate before any per-metric or per-ingest billed cloud service is left enabled, and compare that against the cost of building the same capability in-house.

## Watch for

The self-built monitoring stack carries its own maintenance and reliability burden; an in-house alerting system that silently stops working is worse than a paid one that does not. The architecture is still under review and the Slack alerting is unfinished.

## Source

- [[2026-08-03-p-to-j-transition-ceo-weekly-meeting]]

## Evidence

> jdg-cr02 DXB Office: But just two days it cost US$300 and it will be 4,500 per month.
