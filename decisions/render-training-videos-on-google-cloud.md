---
type: decision
title: "Render training videos on Google Cloud, not on Emma's laptop"
slug: render-training-videos-on-google-cloud
created: 2026-10-27
updated: 2026-10-27
departments: [office-of-ceo]
status: resolved
owner: []
decided_by: []
sources: [2026-10-27-ai-native-ceo]
related: []
audience: department
captured_by: bonaventure-wong
confidence: medium
attribution: not-recorded
---

# Render training videos on Google Cloud, not on Emma's laptop

## Decision

Video rendering for training moves to Google Cloud because Emma has a standard-issue Windows machine that is not powerful enough.

## Why

A two-minute video takes around twenty minutes for a first render on a developer laptop, so a standard machine would make the pipeline unusable. Google Cloud rendering was described as fast and cheap, and the Claude skills can drive it so the change is invisible to her. It needs a Google Cloud project connected to a billing account, which does not yet exist on the janusd.com tenancy.

## Evidence

> jdg-cr02 DXB Office: She's just got the standard Windows issue is we'll render it on Google Cloud.

## When

2026-10-27 · meeting [[2026-10-27-ai-native-ceo]] · decider not recorded

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-10-27-ai-native-ceo|2026-10-27-ai-native-ceo]] — `sources/meetings/2026-10-27-ai-native-ceo.md`
