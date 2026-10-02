---
type: concept
title: "Physics-First Model"
slug: physics-first-model
created: 2026-09-30
updated: 2026-09-30
status: active
audience: department
confidence: high
created_by: concept-quality-review
sources: [2026-05-22-jng-yeau-gid, introduction-of-building-simulator-and-hgtft-update, hgtft-neurips2025, janusdigital-global-competitorcomparison-charts-v1-10-09-26, janus-gp-ai-imperative-whitepaper-aug-2026]
related: []
captured_by: claude
---

# Physics-First Model

## Definition

Janus's core AI modeling philosophy, embodied in its proprietary HGTFT (Heterogeneous Graph Temporal Fusion Transformer): an AI system that understands and forecasts building behaviour from physical mechanisms -- thermodynamics, fluid flow, load behaviour, mass/energy balance -- rather than pattern-matching against a specific building's historical data, which is what enables 'cold-start' deployment (quantifiable savings from day one) on buildings with no prior digitisation.

## Why This Matters

It is Janus's central technical differentiator against pattern-matching ML competitors and legacy BMS-optimisation vendors, it is the stated reason Janus can deploy in as little as 14 days with no phased historical-data-gathering rollout, and it is flagged internally as a messaging-sensitive point that must be reconciled carefully with Janus's broader brand positioning (per the 2026-05-22 brand-strategy meeting) -- making it essential shared vocabulary for anyone doing technical sales, brand messaging, or competitive positioning.

## Janus Examples

- In the 2026-05-22 jng-yeau-gid brand-strategy meeting, Andrew Soane and Bonaventure Wong flag that 'the physics-first model is a very singular model and is the likely messaging pushback point to manage so it doesn't contradict the broader brand,' treating it as a defining but delicate part of Janus's identity as they rework the brand message house.
- The HGTFT NeurIPS 2025 paper and the companion 'Introduction of Building Simulator and HGTFT update' deck describe the underlying technology this term refers to: a model that tokenizes heterogeneous graph, static, and dynamic building attributes and is trained to capture 'underlying physical mechanisms in multiphysics fields' rather than only historical statistical patterns, contrasted explicitly against ChatGPT-style pattern-matching LLMs in the deck's comparison table.
- Janus's public competitor-comparison materials describe the shipped product itself as 'a physics-first Generative Cognitive Twin that runs the whole building, across every system, unattended,' quoting ~29% verified energy reduction and go-live in 14 days as the commercial payoff of this modeling choice, and the GP AI-imperative whitepaper repeats the same framing verbatim in investor-facing language.

## Evidence

- `sources/meetings/2026-05-22-jng-yeau-gid.md`
- `people/bonaventure-wong/sources/laptop/pdfs/introduction-of-building-simulator-and-hgtft-update.md`
- `people/bonaventure-wong/sources/laptop/pdfs/hgtft-neurips2025.md`
- `sources/misc/janusdigital-global-competitorcomparison-charts-v1-10-09-26.md`
- `sources/misc/janus-gp-ai-imperative-whitepaper-aug-2026.md`

## Related
