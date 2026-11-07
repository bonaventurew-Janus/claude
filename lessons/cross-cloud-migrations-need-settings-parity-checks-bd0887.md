---
type: lesson
title: Cross-cloud migrations lose data silently when settings parity is assumed
slug: cross-cloud-migrations-need-settings-parity-checks-bd0887
created: 2026-01-06
updated: 2026-01-06
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: rosa-wu
sources: [2026-01-06-p-to-j-transition-technical-team-and-code-handover]
related: [aws-migration, keppel-poc, infrastructure-migration, p-to-j-transition, keppel, tencent-cloud]
confidence: high
---

# Cross-cloud migrations lose data silently when settings parity is assumed

## What happened

Keppel data lost in the AWS upload: because AWS and Tencent Cloud settings differ, the engineer configured the AWS side wrongly and a period of Keppel data was lost.

## Why it matters

Janus is moving its entire platform and client telemetry from Tencent Cloud to AWS as part of the Persagy transition, so the same failure mode is in front of the team at a much larger scale and with live client data.

## The pattern

When a workload moves between clouds, the configuration that governs ingestion, dynamic range and retention does not carry across. Unless parity is verified against the source before cutover, data is lost quietly and is only discovered later as a gap.

## Going forward

Before any further Tencent Cloud to AWS move, validate ingestion and retention settings against the source configuration and run a reconciliation on record counts for a defined window after cutover.

## Watch for

Silent gaps that only surface when a client queries historic data; engineers assuming default settings are equivalent across providers; no owner assigned to post-cutover reconciliation.

## Source

- [[2026-01-06-p-to-j-transition-technical-team-and-code-handover]]

## Evidence

> Rosa Wu: So they caused some period of time we lost some of the data.
