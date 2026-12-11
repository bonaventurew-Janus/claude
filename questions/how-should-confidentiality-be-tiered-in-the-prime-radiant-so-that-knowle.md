---
type: question
title: How should confidentiality be tiered in the Prime Radiant so that knowledge reac
slug: how-should-confidentiality-be-tiered-in-the-prime-radiant-so-that-knowle
created: 2026-07-27
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-25T08:21:09.363154+00:00"
captured_by: bonaventure-wong
raised_by:
sources: [2026-07-27-ceo-day-prime-radiant-keppel-hr-website]
related: [prime-radiant, github]
people_review: pending
---

# How should confidentiality be tiered in the Prime Radiant so that knowledge reaches the people and systems that need it without exposing genuinely sensitive material?

## Context

Every meeting is currently classified confidential, so nothing flows into Monday and the platform operators cannot debug the pipeline. Only three people can see the GitHub version, so the marginal exposure of loosening the default is low, but Bonaventure also wants filtering in place before any of his content reaches Joyce or Andrew. The answer determines whether the Prime Radiant can be rolled out beyond the CEO at all, and it sets the sharing model for every future department vault. Left unresolved, the system runs but produces nothing, and the team will conclude the architecture is broken when the configuration is.

## Why This Matters

The answer determines whether the Prime Radiant can be rolled out beyond the CEO at all, and it sets the sharing model for every future department vault. Left unresolved, the system runs but produces nothing, and the team will conclude the architecture is broken when the configuration is.

## Evidence

> Speaker 1 [24:08]: How to turn the confidentiality dial Right now it's turned quite high up.

## Expected Answer

A written sensitivity policy defining tiers, what each tier permits downstream, and an operator debugging exemption, signed off by Bonaventure and implemented in the vault frontmatter.

## Answer

Partial (2026-11-26): The failure mode is documented: a worst-case confidentiality default classified every meeting confidential, starving Monday and blocking operator debugging (2026-07-27). Still missing: a signed-off tier policy with downstream permissions and an operator debugging exemption.

Evidence: [[over-restrictive-confidentiality-breaks-knowledge-pipelines]]

## Sources

- [[2026-07-27-ceo-day-prime-radiant-keppel-hr-website]]
