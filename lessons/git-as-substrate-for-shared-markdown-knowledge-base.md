---
type: lesson
title: "Git, not cloud drives, is the right substrate for a shared markdown knowledge base"
slug: git-as-substrate-for-shared-markdown-knowledge-base
created: 2026-05-18
updated: 2026-05-18
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: jehad-altoutou
sources: [2026-05-18-ai-native-ceo-weekly-platform-review]
related: [prime-radiant, obsidian, github, google-drive]
confidence: high
---

# Git, not cloud drives, is the right substrate for a shared markdown knowledge base

## What happened

A Google Drive Shared Drive cannot host a shared Obsidian vault: the Share drive is a streaming service that downloads files on demand, while Obsidian needs real local markdown files and links, so two people working off the same core database simply did not work and this is what delayed Andrew's onboarding.

## Why it matters

The knowledge base is the foundation of the AI-native operating model, so its storage layer determines whether multiple departments can be onboarded at all. Choosing a streaming cloud drive cost real rollout time and would have kept costing it with every new user, whereas the GitHub choice also delivers access control and a change audit trail the company needs for governance.

## The pattern

File-synced collaboration tools that stream or virtualise files on demand break any application that expects a real local filesystem tree. When the data is plain text with links, use a version-control system as the sync layer: it handles concurrency, revision history and access control natively, even though it is not the intuitive choice for 'documents'.

## Going forward

Default new Prime Radiant users onto the GitHub-synced vault; do not attempt to share vaults through Google Drive, OneDrive or similar streaming drives.

## Watch for

The approach is validated only at small database size ('these are actually very small databases, at least for now'); repository size, binary attachments, merge conflicts between simultaneous editors, and the Obsidian sync plugin's reliability all need re-checking as more departments and larger files are added.

## Source

- [[2026-05-18-ai-native-ceo-weekly-platform-review]]

## Evidence

> Jehad Altoutou: "Google Drive, especially the Share drive, is a streaming service, so it's only downloads things. It just wasn't working."
