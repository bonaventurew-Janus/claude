---
type: question
title: "Where should the Prime Radiant cloud instance be domiciled, and what are the tax implications when C-level decisions are made against a server in another jurisdiction?"
slug: where-should-the-prime-radiant-cloud-instance-be-domiciled-and-what-are
created: 2026-10-28
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-06T05:33:37.318470+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-10-28-cto-update-prime-radiant-cloud-it-spend]
related: [prime-radiant]
---

# Where should the Prime Radiant cloud instance be domiciled, and what are the tax implications when C-level decisions are made against a server in another jurisdiction?

## Context

The working assumption is hosting Prime Radiant in Singapore while directors and staff sit in Hong Kong, Dubai and London. Bonaventure points out that where board and C-level decisions are made carries tax consequences, and that the hosting contract may itself have to sit with a particular entity. The answer determines which entity contracts for the hosting, where the cloud instance physically sits, and whether the architecture needs per-jurisdiction routing at all. It is the gate on every phase beyond the first cloud deployment.

## Why This Matters

The answer determines which entity contracts for the hosting, where the cloud instance physically sits, and whether the architecture needs per-jurisdiction routing at all. It is the gate on every phase beyond the first cloud deployment.

## Evidence

> Bonaventure Wong: So the assumption is Singapore which will get legal involved and tax and finance.

## Expected Answer

Written legal and tax advice on the Singapore hosting assumption, naming the contracting entity and the decision-making exposure, feeding into an architecture decision record.

## Answer

Partial (2026-11-26): Hosting is moving forward: Prime Radiant was first deployed on Hostinger servers in Malaysia with AWS as the long-term platform (2026-08-24), is moving off laptops onto AWS (2026-10-19), and goes to the cloud for the internal team before any product (2026-11-10). No written legal or tax advice on domicile, the contracting entity, or the exposure from C-level decisions made against a server in another jurisdiction is in the vault.

Evidence: [[hostinger-first-aws-long-term-platform]], [[move-prime-radiant-off-laptops-to-aws]], [[internal-prime-radiant-cloud-before-product]]

## Sources

- [[2026-10-28-cto-update-prime-radiant-cloud-it-spend]]
