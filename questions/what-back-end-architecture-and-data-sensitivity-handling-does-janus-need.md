---
type: question
title: What back-end architecture and data-sensitivity handling does Janus need before
slug: what-back-end-architecture-and-data-sensitivity-handling-does-janus-need
created: 2026-07-13
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-17T10:44:13.278203+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-13-townhall-china-pe-mandate-keppel-renewal-new-joiners]
related: []
---

# What back-end architecture and data-sensitivity handling does Janus need before running institutional client data at scale?

## Context

Bonaventure opened by saying the sensitive back-end work is unresolved and was being deliberately deferred, while the pitch to sovereign funds and pensions leans on trust, governance and compliance. This is the compliance and security posture institutional clients will audit; deferring it while signing NDAs and opening client portfolios creates a gap between what is being sold and what is built.

## Why This Matters

This is the compliance and security posture institutional clients will audit; deferring it while signing NDAs and opening client portfolios creates a gap between what is being sold and what is built.

## Evidence

> Bonaventure Wong: There's a lot of back end that we need to figure out because of sensitivity.

## Expected Answer

An architecture or data-governance decision covering tenancy, data residency and sensitivity classification for institutional client data.

## Answer

Partial (2026-11-26): The posture is now defined: design to a regulated financial institution's bar, a bank-grade vault standard with audited access and provable non-training on client data, and per-market forked deployments with no cross-border operating data. The built architecture against that posture is not documented.

Evidence: [[design-platform-to-regulated-financial-institution-bar]], [[bank-grade-vault-standard-for-client-context]], [[per-market-forked-deployment-no-cross-border-operating-data]]

## Sources

- [[2026-07-13-townhall-china-pe-mandate-keppel-renewal-new-joiners]]
