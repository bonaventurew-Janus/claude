---
type: lesson
title: "AI API spend needs per-key attribution before keys are issued, not after the charges appear"
slug: ai-api-spend-needs-per-key-attribution
created: 2026-04-27
updated: 2026-04-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-04-27-ceo-ai-native-iso-strategy]
related: [anthropic-api, airwallex, lysander-liu, rfq-minimum-three-comparable-quotes]
confidence: high
---

# AI API spend needs per-key attribution before keys are issued, not after the charges appear

## What happened

Unexplained Anthropic API charges have hit Airwallex card 6076 since 23 April — roughly $50 on one day, about $88 on a Saturday, plus recurring $11 top-ups — and are not on Michael's card 4095, pointing at the infrastructure team and Lysander, even though Michael issued Lysander a key and a sandbox account he believed he controlled.

## Why it matters

AI API charges are small, frequent auto top-ups that never trigger a normal expense approval, so they accumulate invisibly on a company card. When the person who issued the key cannot tell from the billing which key or which person generated a charge, the company loses both cost control and the ability to hold anyone accountable — which directly undermines the unit economics of an AI-native operating model that is meant to be sold on margin.

## The pattern

Any shared AI API budget must map one key (or one sub-account) to one named owner with its own payment instrument and spend cap before access is granted. Discovering spend anomalies from a card statement means the control was designed backwards.

## Going forward

Issue Anthropic and other AI API access only via named, per-person keys or sub-accounts with spend limits, document the card-to-team mapping as part of the ISO expense process, and review AI spend on a regular cadence rather than when a top-up notification happens to be noticed during a call.

## Watch for

Sandbox or delegated accounts created for one person being reused by others; new providers such as OpenAI Codex introducing a second stream of untracked API spend; and expense documentation that records the payment step but not the key-issuance step.

## Source

- [[2026-04-27-ceo-ai-native-iso-strategy]]

## Evidence

> Bonaventure Wong: And it was starting from 23rd April onwards.
