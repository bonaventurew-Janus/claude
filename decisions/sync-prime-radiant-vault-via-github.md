---
type: decision
title: Sync the Prime Radiant vault via GitHub instead of Google Drive
slug: sync-prime-radiant-vault-via-github
created: 2026-05-18
updated: 2026-05-18
departments: [office-of-ceo]
status: resolved
owner: jehad-altoutou
decided_by: jehad-altoutou
sources: [2026-05-18-ai-native-ceo-weekly-platform-review]
related: [prime-radiant, github, google-drive, obsidian]
audience: department
captured_by: bonaventure-wong
confidence: high
---

# Sync the Prime Radiant vault via GitHub instead of Google Drive

## Decision

The shared Prime Radiant Obsidian vault is synced through GitHub rather than a Google Drive Shared Drive.

## Why

Obsidian stores the knowledge base as markdown files and links in folders on disk, and the Google Shared Drive streams files on demand rather than keeping them local, so multi-user access to the same core database failed and delayed Andrew's onboarding. GitHub is purpose-built for file-level revision management, the databases are small, and it additionally improves the security posture and preserves an audit trail of every change. The trade-off accepted is a non-obvious tool choice (a source-control system used as a document store) in exchange for reliability and history.

## Evidence

> Jehad Altoutou: "So our workaround, which works out to be much better, also from a security standpoint, and also maintaining a audit trail of changes, is we're syncing the database with GitHub."

## When

2026-05-18 · meeting [[2026-05-18-ai-native-ceo-weekly-platform-review]] · decided by [[jehad-altoutou]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-05-18-ai-native-ceo-weekly-platform-review|2026-05-18-ai-native-ceo-weekly-platform-review]] — `sources/meetings/2026-05-18-ai-native-ceo-weekly-platform-review.md`
