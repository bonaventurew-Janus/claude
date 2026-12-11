---
type: question
title: "What will LLM token consumption cost at full company and client scale, and how s"
slug: what-will-llm-token-consumption-cost-at-full-company-and-client-scale-an
created: 2026-01-01
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-15T13:35:18.769201+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-01-01-wanda-saas-deal-white-label-strategy]
related: [deepseek]
---

# What will LLM token consumption cost at full company and client scale, and how should that cost be allocated across users and markets?

## Context

Token cost was raised as a live concern after establishing that DeepSeek is cheaper than GPT and that self-hosting does not eliminate token charges. The financial model is expected to carry it, with 2026-06-09-finance-payroll-budget-control-cayman-treasury owning the allocation because it holds the full cost picture. Token cost is a direct per-client margin item in a platform priced per building, and mis-allocating shared infrastructure cost across very different usage profiles would distort both pricing and market-level profitability.

## Why This Matters

Token cost is a direct per-client margin item in a platform priced per building, and mis-allocating shared infrastructure cost across very different usage profiles would distort both pricing and market-level profitability.

## Evidence

> Speaker 2: This is one thing I'm more concerned is the tokens because if you have a whole company using

## Expected Answer

A cost model with measured token usage per workload and an allocation rule across users, clients and markets.

## Answer

Partial (2026-11-26): Budgeting rules exist but no scale cost model. Every AI vendor is budgeted as a subscription line plus a separate token line (2026-07-30). As of late July the AI Office forecast used a USD 1,000 per month token placeholder, to be re-based on actuals, and no per-person figure existed. Scheduled and low-complexity jobs are moved to the cheapest capable model (2026-09-21), and token spend is not treated as an adoption metric. Still missing: measured usage per workload and an allocation rule across users, clients and markets.

Evidence: [[ai-vendor-budget-split-subscription-and-tokens]], [[ai-token-budgets-rebaselined-on-actuals]], [[cheapest-capable-model-for-scheduled-runs]], [[token-spend-is-not-an-adoption-metric]]

## Sources

- [[2026-01-01-wanda-saas-deal-white-label-strategy]]
