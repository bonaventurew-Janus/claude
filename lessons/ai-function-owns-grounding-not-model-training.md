---
type: lesson
title: "The AI function owns grounding and swappability, not model training"
slug: ai-function-owns-grounding-not-model-training
created: 2026-04-07
updated: 2026-04-07
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: ahmed-tewfik
sources: [2026-04-07-advisor-market-contingency-tech-org-design]
related: [dedicated-senior-head-of-infrastructure, claude, amazon-bedrock]
confidence: high
---

# The AI function owns grounding and swappability, not model training

## What happened

Ahmed's view is that the AI 'secret sauce' is fitting the model to the physical reality it interacts with, not training new foundation models; the AI function should therefore be model-agnostic and focused on grounding, inference cost and hallucination engineering.

## Why it matters

It defines what the AI research function is actually for, what to hire against, and why it must sit separately from the software organisation; it also converts a geopolitical constraint on permitted models into a non-issue.

## The pattern

In a physical-world AI company the durable advantage is the engineering between the model and reality: grounding in thermodynamics and building physics, hallucination control, inference cost, and the connective tissue that general model vendors do not build for a specific field. Models themselves are interchangeable and improving on someone else's capital, so the function should be able to swap between Claude, Qwen or whatever a catalogue service exposes without customers noticing. Local rules that restrict which models a market may use then become a routing problem rather than a product problem.

## Going forward

Charter the AI function around model selection, grounding, inference economics and hallucination engineering with explicit swappability, keep it separate from software, and prefer third-party models funded by other investors over training in house.

## Watch for

Drifting into foundation-model training, and accuracy thresholds such as 90% that still require human verification on every recommendation and therefore break the product experience.

## Source

- [[2026-04-07-advisor-market-contingency-tech-org-design]]

## Evidence

> Ahmed Tewfik: how do you fit this AI model with the physical reality that it's interacting with? That's the secret sauce.
