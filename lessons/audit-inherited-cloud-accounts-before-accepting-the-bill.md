---
type: lesson
title: "Audit an inherited cloud account on day one, and dispute the bill"
slug: audit-inherited-cloud-accounts-before-accepting-the-bill
created: 2026-07-20
updated: 2026-07-20
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: rosa-wu
sources: [2026-07-20-p-to-j-transition-ceo-weekly]
related: [aws-migration, aws]
confidence: high
---

# Audit an inherited cloud account on day one, and dispute the bill

## What happened

On his first day the new infrastructure engineer audited the inherited AWS account and found Brick-source resources still running that Janus could not remove but was being billed for. The issue was raised with AWS, which took two days of internal review before agreeing to set the resources aside and stop charging, producing a refund larger than his salary.

## Why it matters

Taking over someone else's cloud estate means inheriting their spend, including resources that the new owner has no ability to delete but is still charged for. A single day of audit recovered more than a full salary, which changes how the cost case for a transition hire should be argued and how future environment takeovers should be sequenced.

## The pattern

Inherited infrastructure carries orphaned billed resources that the receiving team cannot always remove itself. Audit the billing line by line before accepting the estate, and escalate unremovable charges to the cloud vendor as a commercial dispute rather than absorbing them as run cost.

## Going forward

Make a billing and resource audit the first task of every environment takeover, and raise anything unremovable with the vendor immediately instead of treating it as inherited run cost.

## Watch for

The vendor concession here took two days of internal review and was not guaranteed; other orphaned resources may still be hiding in the estate, and the same pattern will recur when the remaining assets are migrated into AWS.

## Source

- [[2026-07-20-p-to-j-transition-ceo-weekly]]

## Evidence

> Rosa Wu: he already went to the AWS and found some data with Brick source Running which is enrolled. We cannot get it out and they are charging us.
