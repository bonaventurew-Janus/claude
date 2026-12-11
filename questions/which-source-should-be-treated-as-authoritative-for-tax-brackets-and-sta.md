---
type: question
title: Which source should be treated as authoritative for tax brackets and statutory d
slug: which-source-should-be-treated-as-authoritative-for-tax-brackets-and-sta
created: 2026-08-31
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-08T13:19:49.146797+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-08-31-ai-native-ceo]
related: [accessify]
---

# Which source should be treated as authoritative for tax brackets and statutory deductions in each operating country, and who signs it off as the blessed version?

## Context

Accessify fetches tax data dynamically per country, but different government pages and calculators return different brackets depending on demographic segmentation, and the UAE source page no longer renders. The product is intended for commercialisation beyond internal payroll. The answer determines whether the payroll module can be sold at all, what liability Janus carries for incorrect withholding, and whether a paid accounting-firm validation step must be built into the cost model.

## Why This Matters

The answer determines whether the payroll module can be sold at all, what liability Janus carries for incorrect withholding, and whether a paid accounting-firm validation step must be built into the cost model.

## Evidence

> Jehad Altoutou: So we still need to define which, which resource we need to rely on.

## Expected Answer

A written source policy per country plus a named HR/finance owner who blesses each version, ideally counter-signed by a local accounting firm.

## Answer

Partial (2026-11-26): On 2026-08-31 the team decided that dynamically fetched country tax brackets will not be trusted on source-reliability scoring alone; a local accounting firm reviews and blesses the version payroll runs against. A written per-country source policy and a named HR/finance owner are still missing.

Evidence: [[multi-source-tax-data-with-third-party-validation]]

## Sources

- [[2026-08-31-ai-native-ceo]]
