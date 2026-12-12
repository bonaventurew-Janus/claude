---
type: source
source_type: laptop
title: SGREIT Starhill Global REIT — real-time financial data flow Demo
slug: sgreit-starhill-global-reit-real-time-financial-data-flow-de
created: 2026-07-02
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.80
original_path: 'C:\Users\bonav\Downloads\SGREIT Starhill Global REIT — real-time financial data flow Demo.docx'
original_size: 18641
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: '2026-07-03T14:19:39Z'
language: en
sensitivity_reason: "Janus Digital-authored demo companion document for a Starhill Global REIT pitch; no non-public SGREIT financial data, describes platform mechanics and data-flow architecture."
---
> **Related:** real-time-noi-reporting, reit-financial-intelligence, [[reit-commercialization]]

# SGREIT Starhill Global REIT — real-time financial data flow Demo

_Extracted from `Downloads/SGREIT Starhill Global REIT — real-time financial data flow Demo.docx` on 2026-07-03._

**STARHILL GLOBAL REIT**



Real-time financial data flow — demo companion



**What this demonstrates.** A live, offline view of how financial and

operational data moves from Starhill’s buildings, through the Janus

Digital platform, and into the bespoke CFO dashboard — captured at

source, verified for drift, and streamed in real time rather than

delivered a quarter late.



## What you are looking at



- **Status bar.** Live indicator with streams connected, latency and

  uptime — a continuously running feed, not a periodic report.



- **Header metrics.** Verified data points today, live NOI,

  gross-revenue run-rate, energy intensity and a “last verified”

  timestamp, all updating.



- **Flow map (centre).** Animated particles carry each reading left to

  right through three stages: data sources → Janus platform → bespoke

  dashboard.



- **Verified event stream.** A live feed of individual events (chiller

  kWh verified, turnover rent posted, occupancy recomputed), each with

  source, latency and a verified tick.



- **Live outputs.** CFO KPI tiles — NOI, occupancy, energy intensity,

  gearing — refresh with sparklines as new data lands.



## The three stages of the flow



- **Data sources.** Building automation (BMS), chiller / HVAC telemetry

  (the vendor feed, audited for drift), utility & IoT meters, and

  leasing & 2026-06-09-finance-payroll-budget-control-cayman-treasury systems.



- **Janus platform.** Ingest & normalise → map into the digital twin /

  ontology → verify & audit (drift and tally checks) → intelligence

  agents (NOI, reconciliation, valuation).



- **Bespoke Starhill dashboard.** The destination, showing verified CFO

  outputs the moment they are produced.



## The point it makes



Every reading is captured at source, checked for drift, and streamed to

the CFO as verified, tamper-resistant numbers. Janus Digital is

Starhill’s independent data layer and auditor, sitting on top of every

system — including the HVAC vendor — as a partner, not a competing

supplier.



> **How to run it:** open the accompanying HTML file in any browser. It

> is fully self-contained and runs offline — no login, no network

> connection, no installation.
