---
type: decision
title: Fix the AWS security gaps now rather than waiting for a client audit
slug: remediate-aws-security-gaps-before-client-audit
created: 2026-07-21
updated: 2026-07-21
departments: [office-of-ceo]
status: resolved
owner: jono-austin
decided_by: bonaventure-wong
sources: [2026-07-21-cto-update-aws-security-and-cost-review]
related: []
audience: department
captured_by: bonaventure-wong
confidence: high
---
# Fix the AWS security gaps now rather than waiting for a client audit

## Decision

Janus will run a prioritised AWS security remediation programme immediately, in two tiers (urgent now, the rest over the following months), rather than deferring it until a customer-driven security review forces it.

## Why

Bonaventure's first instinct was that the estate would be reviewed anyway once the commercial side matured, so parity with client expectations was the goal. Jon argued the exposure is live today - an internet-facing S3 bucket with proprietary code, an all-ports-open VM, no backups - so the IP and ransomware risk exists now regardless of the sales cycle. The remediation is small (roughly 100-120 hours, most items five to ten minutes each) against the downside of losing source code or failing a Keppel audit, and Bonaventure closed it as top priority.

## Evidence

> jdg-cr02 DXB Office: The first couple of points need to be structured and, and done.

## When

2026-07-21 · meeting [[2026-07-21-cto-update-aws-security-and-cost-review]] · decided by [[bonaventure-wong]] · owned by [[jono-austin|Jon Austin]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-07-21-cto-update-aws-security-and-cost-review|2026-07-21-cto-update-aws-security-and-cost-review]] — `sources/meetings/2026-07-21-cto-update-aws-security-and-cost-review.md`
