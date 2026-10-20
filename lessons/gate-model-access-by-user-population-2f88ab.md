---
type: lesson
title: "Regulated enterprises gate model access by user population, not by blocking the model"
slug: gate-model-access-by-user-population-2f88ab
created: 2026-06-11
updated: 2026-06-11
captured_by: bonaventure-wong
audience: department
departments: [ai-office, engineering, 2026-06-09-finance, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: observed
stated_by: jono-austin
sources: [2026-06-11-meeting-discussion-with-jon-ngcvvp]
related: [guard-non-technical-access-behind-containerized-agent, group-ai-tooling-policy, ai-native-transformation, microsoft-teams]
confidence: high
---

# Regulated enterprises gate model access by user population, not by blocking the model

## What happened

A top-four Australian bank has rolled Claude out across the whole organisation at roughly USD 250-280M of trailing twelve-month spend, gating non-technical staff through Microsoft Teams while anyone in tech gets unfettered access.

## Why it matters

It resets the ceiling on what a regulated institution will spend on frontier models, and it shows that the control which made that spend acceptable to a bank's risk function was not restricting the model but routing each population through a different surface. That is directly transferable to Janus's own rollout and to the pitch Janus makes to financial institutions, where the objection is always compliance rather than capability.

## The pattern

When a regulated organisation opens up a frontier model, it segments by user population: technical staff get raw access, everyone else reaches the same model through a controlled interface they already use, so the audit trail and the blast radius live in the interface rather than in the model.

## Going forward

Janus should design its own access layer the same way - Slack or a containerised agent as the gated surface for non-technical staff, direct tooling for the AI Office - and should carry the persona-gating pattern into client conversations as the answer to 'how do we let people use this safely'.

## Watch for

The figure is second-hand from a conversation with one distinguished engineer and the bank is unnamed, so treat the number as an order of magnitude. Also watch the failure mode Jono described: blanket rollout with no agents and no context management means spend without compounding value.

## Source

- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]]

## Evidence

> Jono Austin [25:31]: They are spending around 250 to 280 million every 12 months
