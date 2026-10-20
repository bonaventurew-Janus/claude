---
type: lesson
title: Onboarding time is the first honest measure of infrastructure fragility
slug: onboarding-time-measures-infrastructure-fragility
created: 2026-06-01
updated: 2026-06-01
captured_by: bonaventure-wong
audience: department
departments: [ai-office, engineering, 2026-06-09-finance, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: observed
stated_by: bonaventure-wong
sources: [2026-06-01-townhall]
related: [ai-native-infrastructure, build-outside-legacy-infrastructure-layer-by-layer, agents-build-apps-well-provision-infrastructure-badly, infrastructure-migration]
confidence: high
---

# Onboarding time is the first honest measure of infrastructure fragility

## What happened

The company's technical infrastructure is fragile and laptop-bound and cannot scale - bringing one new joiner up took two hours, which was named as the evidence that the current setup does not hold.

## Why it matters

It is the constraint underneath several other commitments made in the same meeting - client SLAs, real-time governance, and selling agents externally all assume infrastructure that does not live on individual laptops. If onboarding a single person costs two hours of senior time, every market entry multiplies that cost, and the delivery contract the company wants to sign with clients cannot be honoured.

## The pattern

When capability lives on individual machines rather than in shared infrastructure, the cost surfaces first as onboarding time, long before it surfaces as an outage. Time-to-productive-new-joiner is therefore a usable leading indicator of whether a stack is ready to scale into new markets, and it is measurable without any monitoring investment.

## Going forward

Track time-to-onboard as a metric, move the AI-native stack off personal laptops onto shared infrastructure before the Singapore and UK teams are hired, and make cloud consolidation across AWS and Azure the incoming CTO's first mandate.

## Watch for

Hiring into new markets before the infrastructure move completes, which compounds the per-person onboarding cost; and SLA commitments written to clients against infrastructure that does not yet exist.

## Source

- [[2026-06-01-townhall]]

## Evidence

> jdg-cr03 DXB Office: running on people's laptops and you can't scale like we found that with Andrew to bring him up took two hours.
