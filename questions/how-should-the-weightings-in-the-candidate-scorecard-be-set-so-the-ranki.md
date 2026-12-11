---
type: question
title: How should the weightings in the candidate scorecard be set so the ranking relia
slug: how-should-the-weightings-in-the-candidate-scorecard-be-set-so-the-ranki
created: 2026-02-18
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-24T13:16:41.338234+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-02-18-hiring-for-ai-native-office]
related: [ai-native-office]
---

# How should the weightings in the candidate scorecard be set so the ranking reliably surfaces the strongest candidates?

## Context

Bonaventure is running an AI-assisted first-pass screen across finance and AI-Native Office candidates using prompt templates and a weighted scorecard that ranks applicants. The template works well enough that he no longer reads CVs in detail, but the weighting scheme behind the ranking is still being tuned by hand. The scorecard is becoming the front end of the company's hiring funnel and the model for the AI-Native Office evaluation workflow. If the weights are wrong, strong candidates are silently filtered out before any human reads them, and the error is invisible because only the top of the ranking is ever reviewed.

## Why This Matters

The scorecard is becoming the front end of the company's hiring funnel and the model for the AI-Native Office evaluation workflow. If the weights are wrong, strong candidates are silently filtered out before any human reads them, and the error is invisible because only the top of the ranking is ever reviewed.

## Evidence

> Bonaventure Wong: it has a scorecard that I'm trying to kind of work on the weighting, how to weight that

## Expected Answer

A documented weighting scheme per role family, ideally back-tested against candidates who were interviewed or hired, plus a rule for when a human overrides the ranking.

## Answer

Partial (2026-11-26): In August 2026 marketing candidates were screened in Workable against a rubric with must-have, nice-to-have and disqualifier tiers. The top five were also scored by the in-house engine to compare weightings before choosing the canonical system. No final weighting has been recorded.

Evidence: [[workable-rubric-as-interim-candidate-screening]], [[benchmark-in-house-rubric-engine-against-workable-top-five]], [[volume-hiring-needs-one-benchmarked-screen]]

## Sources

- [[2026-02-18-hiring-for-ai-native-office]]
