---
type: lesson
title: Rushed cloud migrations leave a security debt tail that nobody comes back for
slug: rushed-migrations-leave-a-security-debt-tail
created: 2026-07-21
updated: 2026-07-21
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: jon-austin
sources: [2026-07-21-cto-update-aws-security-and-cost-review]
related: [aws, keppel]
confidence: high
---

# Rushed cloud migrations leave a security debt tail that nobody comes back for

## What happened

The internet-facing S3 bucket serving the Singapore web application also contains a zip of what Jon believes is Janus proprietary code and a database knowledge dump, apparently staged during the Dubai-to-Singapore migration and never removed; some objects are even annotated with 'migration'.

## Why it matters

The Dubai-to-Singapore migration was done under pressure and the shortcuts taken to move data are still live months later: a public bucket holding proprietary code and a database dump, an all-ports-open VM, unencrypted volumes and no backups at all. Each of these is individually a five-to-ten-minute fix, yet together they represent the most common route to IP and PII loss and would fail a customer security audit at the moment Janus most needs to pass one.

## The pattern

Under migration pressure, teams use convenient intermediaries - a public bucket, a temporarily open port, a personal MFA token - intending to clean up afterwards. Cutover is declared done when the service works, so nobody owns the cleanup, and the temporary shortcuts silently become the permanent security posture.

## Going forward

Treat a migration as unfinished until a hardening pass has run: classify and empty any bucket used as a staging area, close administrative ports, verify backups and encryption defaults, and move the root account onto a hardware token held in a safe. Book that pass as part of the migration plan rather than discovering it in a later audit.

## Watch for

Staging artefacts that outlive their purpose and are hard to delete because nobody remembers what they contain; backups that were never configured because the environment 'worked'; and the temptation to defer the whole cleanup until a customer audit forces it, by which point the exposure has been live for months.

## Source

- [[2026-07-21-cto-update-aws-security-and-cost-review]]

## Evidence

> Jon Austin: And my guess is that this is probably some stuff that was left over from the Dubai to Singapore migration.
