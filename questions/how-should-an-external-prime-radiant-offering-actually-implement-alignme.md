---
type: question
title: "How should an external Prime Radiant offering actually implement alignment with each enterprise customer's data classification framework?"
slug: how-should-an-external-prime-radiant-offering-actually-implement-alignme
created: 2026-11-10
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-11-10T08:21:14.257963+00:00"
captured_by: bonaventure-wong
raised_by: jono-austin
sources: [2026-11-10-cto-update-funding-and-platform-moves]
related: [prime-radiant]
---

# How should an external Prime Radiant offering actually implement alignment with each enterprise customer's data classification framework?

## Context

Jon's design direction for any external Prime Radiant offering is to map to the customer's own data labelling and classification framework, field by field, and leave responsibility for classification with the customer. The broad thinking is agreed; the implementation is not. It determines the architecture of the multi-tenant product, what Janus is liable for, and whether enterprise security review can be passed without building a classification scheme of its own.

## Why This Matters

It determines the architecture of the multi-tenant product, what Janus is liable for, and whether enterprise security review can be passed without building a classification scheme of its own.

## Evidence

> **Jon Austin** [26:32]: We haven't figured that out yet.

## Expected Answer

A written design covering ingestion-time labelling, field-level classification mapping, and where responsibility sits in the contract.

## Answer

Partial (2026-11-26): The principle is decided: an external offering maps to each customer's existing classification framework and leaves classification responsibility with the customer (2026-11-10). The decision itself records that the implementation design does not yet exist.

Evidence: [[align-external-offering-with-customer-data-classification]]

## Sources

- [[2026-11-10-cto-update-funding-and-platform-moves]]
