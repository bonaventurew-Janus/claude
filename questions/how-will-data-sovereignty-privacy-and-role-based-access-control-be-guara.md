---
type: question
title: "How will data sovereignty, privacy and role-based access control be guaranteed o"
slug: how-will-data-sovereignty-privacy-and-role-based-access-control-be-guara
created: 2026-06-16
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-05T08:59:40.462407+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-16-ai-native-ceo]
related: [data-sovereignty]
---

# How will data sovereignty, privacy and role-based access control be guaranteed once Prime Radiant moves off laptops into a hosted environment?

## Context

Bonaventure named this as the one major concern about the cloud migration, and the AI Office acknowledged role-based access control and a wider set of security considerations as unresolved design work. Janus Digital sells data-sensitive work to REITs and asset managers; the hosting jurisdiction and access model will be diligenced by clients, and retrofitting sovereignty constraints after choosing a host is expensive.

## Why This Matters

Janus Digital sells data-sensitive work to REITs and asset managers; the hosting jurisdiction and access model will be diligenced by clients, and retrofitting sovereignty constraints after choosing a host is expensive.

## Evidence

> Bonaventure Wong: There's one major concern is that we're doubling down on. On data sovereignty and privacy.

## Expected Answer

A documented security and data-residency design covering hosting jurisdiction, the RBAC model, private-tag handling and client-data separation.

## Answer

Partial (2026-11-26): Prime Radiant is moving to AWS as an always-on cloud agent with a persona-scoped interface, so different roles see different surfaces. The data-sovereignty posture is designed to a regulated-financial-institution standard, and any external offering maps to the customer's own data classification. The implementation design for RBAC and residency does not exist yet.

Evidence: [[move-prime-radiant-off-laptops-to-aws]], [[prime-radiant-always-on-cloud-agent]], [[design-platform-to-regulated-financial-institution-bar]], [[align-external-offering-with-customer-data-classification]]

## Sources

- [[2026-06-16-ai-native-ceo]]
