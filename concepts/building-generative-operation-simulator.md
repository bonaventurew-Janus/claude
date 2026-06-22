---
type: concept
title: Building Generative Operation Simulator
slug: building-generative-operation-simulator
created: 2026-06-20
updated: 2026-06-14
confidence: high
sources: [janus-competitor-landscape-hgtft, competitor-analysis-non-traditional-ai]
related: [htft-paper, physics-first-model, ai-for-the-physical-world, multiphysics-time-series-forecasting, predictive-maintenance, esg-sustainability-reporting, ipmvp, singapore-first-strategy]
audience: department
captured_by: bonaventure-wong
departments: [office-of-ceo]
---
# Building Generative Operation Simulator

A generative large model system purpose-built for building operations, based on the Heterogeneous Graph Temporal Fusion Transformer (HGTFT) architecture. It takes as input architectural data (static attributes, dynamic time-series, and graph topological relationships among building system components) and outputs simulated time-series predictions of operational variables such as energy consumption, indoor temperature, and HVAC system states.

## Key characteristics

- **Cold-started**: can produce predictions using only static architectural data, without historical operational data, by drawing on the base HGTFT pre-training.
- **Rapid real-world adaptation**: project-level model training completes in 5–30 days of short-term operational data; prediction accuracy improves continuously as historical data accumulates.
- **Complex-system compatible**: supports diverse building types (commercial, office, public spaces) and common equipment forms (chillers, boilers, pumps, AHUs).
- **Full-operation scope**: models the comprehensive impact of all time-series variable factors, including external temperature, equipment setpoint control, and logical rules.

## Architecture

Built on HGTFT, which integrates heterogeneous graphs, network information, static attributes, dynamic timing, data polymorphism, and network structures. Combines Transformer, LSTM, and Gated Residual Network (GRN) modules.

## Comparison with LLMs

Analogous to ChatGPT in being a pre-trained large model with multi-task capability and an encoder-decoder framework, but differs in input domain (architectural/operational data vs. text), output (time-series predictions vs. text), and cognitive focus (quantitative physical mechanisms vs. qualitative language reasoning).

## Related concepts

- [[htft-paper]] — the underlying HGTFT model
- [[physics-first-model]] — broader principle of physics-informed modeling
- [[ai-for-the-physical-world]] — strategic framing
- [[multiphysics-time-series-forecasting]] — the forecasting problem class this addresses

## Sources

- [[janus-competitor-landscape-hgtft]] — `people/bonaventure-wong/sources/laptop/html/janus-competitor-landscape-hgtft.md`
- [[competitor-analysis-non-traditional-ai]] — `people/bonaventure-wong/sources/laptop/docs/competitor-analysis-non-traditional-ai.md`
