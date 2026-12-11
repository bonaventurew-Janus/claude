---
type: lesson
title: A physical SIM is a single point of failure for company banking and approvals
slug: esim-and-otp-redundancy-for-banking-access
created: 2026-08-10
updated: 2026-08-10
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-08-10-it-ops-onboarding-payments-device-security]
related: [euclid-wong, ann-greed, bonaventure-wong]
confidence: high
---

# A physical SIM is a single point of failure for company banking and approvals

## What happened

Losing a physical SIM cost Bonaventure his banking OTP channel and therefore his ability to reach the company bank account and release payments; his conclusion was that the company should standardise on eSIM.

## Why it matters

The approver for all company payments was locked out of the bank for days because one physical SIM in one lost handset carried every banking OTP. Vendor payments, back payments and an expiring M365 licence all stalled behind a single SIM card, and the salary reserve had to be ring-fenced as a precaution.

## The pattern

When a single physical credential-bearing device carries the second factor for a critical system, losing that device converts a personal inconvenience into a company-wide operational outage. Second factors for company-critical systems need to be portable and recoverable independently of one handset.

## Going forward

Standardise on eSIM for company-critical numbers so a number can be reprovisioned without the handset, and ensure any single-approver financial system has a second recovery path or a backup approver.

## Watch for

Personal numbers used for company banking, sole-approver bank accounts with no delegate, and staff who assume their OTP number is replaceable when it is a physical SIM in another jurisdiction.

## Source

- [[2026-08-10-it-ops-onboarding-payments-device-security]]

## Evidence

> Bonaventure Wong: Yeah, so the learning out of the situation is E SIM all the way.
