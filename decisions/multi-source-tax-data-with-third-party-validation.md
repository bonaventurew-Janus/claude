---
type: decision
title: "Tax tables need a blessed source plus third-party accounting validation"
slug: multi-source-tax-data-with-third-party-validation
created: 2026-08-31
updated: 2026-08-31
departments: [office-of-ceo]
status: resolved
decided_by: jehad-altoutou
sources: [2026-08-31-ai-native-ceo-accessify-and-poc-priorities, 2026-08-31-ai-native-ceo]
related: []
audience: department
sensitivity: dept
captured_by: bonaventure-wong
confidence: medium
recovered_by: fire-2026-09-20 (applier value-gate suppressed this page while emitting the wikilink)
owner: bonaventure-wong
---
# Tax tables need a blessed source plus third-party accounting validation

## Decision

Dynamically fetched country tax brackets will not be trusted on source-reliability scoring alone; a local accounting firm will review and bless the version that payroll runs against.

## Why

Public calculators returned materially different numbers for the same UK case because some apply person-level allowances (age, marital status, blind person's allowance) and others do not. Since these numbers drive real payslips and a potentially commercialised product, a machine-scored source check is not sufficient; an external accountant supplies liability-grade validation on top of the automated fetch.

## Evidence

> **Jehad Altoutou** [04:15]: Verify that we get a local accounting firm.

## When

2026-08-31 · meeting [[2026-08-31-ai-native-ceo-accessify-and-poc-priorities]] · decided by [[jehad-altoutou]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-08-31-ai-native-ceo-accessify-and-poc-priorities|2026-08-31-ai-native-ceo-accessify-and-poc-priorities]] — `sources/meetings/2026-08-31-ai-native-ceo-accessify-and-poc-priorities.md`
- [[sources/meetings/2026-08-31-ai-native-ceo|2026-08-31-ai-native-ceo]] — `sources/meetings/2026-08-31-ai-native-ceo.md`
