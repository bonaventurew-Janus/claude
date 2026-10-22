---
type: decision
title: "GitHub becomes the canonical vault record, with cloud plus on-device sync"
slug: github-canonical-with-cloud-and-local-vaults
created: 2026-07-06
updated: 2026-07-06
departments: [office-of-ceo]
status: resolved
owner: jehad-altoutou
decided_by: jehad-altoutou
sources: [2026-07-06-ai-native-ceo-alexandria-knowledge-vault]
related: [github, claude]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# GitHub becomes the canonical vault record, with cloud plus on-device sync

## Decision

Every vault will run in the cloud with GitHub as the canonical master record, synchronised down to local machines where Claude needs direct file access.

## Why

Cross-vault publish/subscribe only works if every vault is reachable from a common place, so the cloud copy becomes primary and GitHub arbitrates truth. Local copies remain necessary because the Claude agent interface works against files on device. The team accepted explicitly that this dual cloud-and-device shape is not the simplest architecture and will be harder to build.

## Evidence

> Jehad Altoutou: But to do that we need to have every vault running in the cloud. GitHub becomes canonical master record.

## When

2026-07-06 · meeting [[2026-07-06-ai-native-ceo-alexandria-knowledge-vault]] · decided by [[jehad-altoutou]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault|2026-07-06-ai-native-ceo-alexandria-knowledge-vault]] — `sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault.md`
