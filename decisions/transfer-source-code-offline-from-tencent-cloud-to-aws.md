---
type: decision
title: Move the source code offline from Tencent Cloud to AWS on a physical drive
slug: transfer-source-code-offline-from-tencent-cloud-to-aws
created: 2026-01-06
updated: 2026-01-06
departments: [office-of-ceo]
status: resolved
owner: rosa-wu
decided_by: rosa-wu
sources: [2026-01-06-p-to-j-transition-technical-team-and-code-handover]
related: [tencent-cloud, persagy]
audience: department
captured_by: bonaventure-wong
confidence: medium
---

# Move the source code offline from Tencent Cloud to AWS on a physical drive

## Decision

The Persagy repositories will be downloaded from Tencent Cloud onto a drive that Rosa carries to the UAE, where the maintenance engineer uploads them into AWS and the Janus Git platform.

## Why

Euclid and Rosa worked out that a physical transfer avoids a direct network path between the Chinese environment and Janus infrastructure, which fits the no-access boundary Bonaventure set for Persagy. The repositories are already identified on Tencent Cloud, so the transfer is mechanically simple; the risk sits in integrity verification after upload rather than in the move itself.

## Evidence

> Rosa Wu: We can just download it from the Tencent cloud and store on drive and I will take it to UAE

## When

2026-01-06 · meeting [[2026-01-06-p-to-j-transition-technical-team-and-code-handover]] · decided by [[rosa-wu]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-01-06-p-to-j-transition-technical-team-and-code-handover|2026-01-06-p-to-j-transition-technical-team-and-code-handover]] — `sources/meetings/2026-01-06-p-to-j-transition-technical-team-and-code-handover.md`
