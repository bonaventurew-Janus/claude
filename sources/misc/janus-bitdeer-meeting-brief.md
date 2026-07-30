---
type: source
source_type: document
slug: janus-bitdeer-meeting-brief
title: "Janus-Bitdeer-Meeting-Brief"
created: 2026-06-09
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: Janus-Bitdeer-Meeting-Brief.docx
original_size: 19190
derived: true
derived_from: Janus-Bitdeer-Meeting-Brief.docx
source_sha256: 91fbb1b5f77b26819b0e58e28a87f91dc49806e8bf0eb2c8d23be80bca87e9be
extracted_with: pandoc
extracted_by: guard-binaries
---

# Janus-Bitdeer-Meeting-Brief

**MEETING BRIEFING**

**Janus Digital × Bitdeer AI Cloud**

*First introductory call — Janus as the autonomous optimization layer
for Bitdeer’s datacenter portfolio*

**Prepared for:** Bonaventure Wong, Co-Founder & Global CEO, Janus
Digital

**Counterparty:** Bitdeer Technologies Group (NASDAQ: BTDR) – AI Cloud /
HPC infrastructure division

**Date:** 9 June 2026

1\. Meeting snapshot

**Why we’re meeting.** Bitdeer is converting a ~3.0 GW power portfolio —
originally built for Bitcoin mining — into enterprise AI datacenters and
a GPU cloud. Their single biggest constraint, and ours to solve, is
**power and thermal management at scale, under negative gross margins.**
Janus’s physics-based building intelligence is purpose-built for exactly
that environment.

**Our objective for this first call.** Not to close — to earn a
technical follow-up. Establish credibility, land the fit thesis (“your
margin lives in your facility, and that’s what we optimize”), and run
discovery to identify the highest-value pilot site.

**The one-line pitch.**

> *“You’ve solved the hardest problem — securing 3 GW of cheap,
> interconnected power. Janus makes every megawatt you energize convert
> to more compute, longer hardware life, and higher uptime — the exact
> metrics that turn your colocation pitch into signed anchor tenants.”*

2\. Bitdeer at a glance

- **Who.** NASDAQ: BTDR. Spun out of Bitmain; led by founder/CEO Jihan
  Wu. Now a vertically integrated compute platform: proprietary ASIC
  manufacturing (SEALMINER), global datacenters, and a scaling AI cloud.

- **The asset.** ~3.0 GW of interconnected/pipeline power across North
  America, Europe and Asia at an industry-leading ~\$0.04/kWh — capacity
  that hyperscalers wait 3–5 years to secure.

- **The pivot.** Repurposing low-margin mining capacity into
  high-margin, long-duration AI colocation and cloud. They act as both
  landlord and neocloud, unlike peers (Applied Digital, Galaxy, Core
  Scientific) who only lease shells.

- **Traction.** AI Cloud ARR ~\$69M by April 2026 (from ~\$21M in
  February); 4,184 GPUs deployed at ~92% utilization across
  H100/H200/B200/GB200.

- **Partners.** Preferred NVIDIA Partner Network member; VAST Data for
  storage; DCI finalizing the Norway AI buildout.

Datacenter portfolio (where Janus would operate)

| **Site** | **Capacity** | **Timeline** | **Status / fit for Janus** |
|----|----|----|----|
| Clarington, Ohio | 570 MW | Q2 2027 | Flagship AI/HPC colocation pipeline (litigation risk on schedule) |
| Massillon, Ohio | 221 MW | Q1 2026 | AI/HPC colocation pipeline |
| Niles, Ohio | 300 MW | Q1 2029 | AI/HPC colocation pipeline |
| Rockdale, Texas | 563 MW | Energized | Crypto; 100 MW hydro-cooled, evaluating AI conversion |
| Knoxville, TN | 86 MW | In progress | Retrofit crypto→AI — high optimization headroom |
| Wenatchee, WA | 13 MW | In progress | Modular retrofit crypto→AI |
| Tydal, Norway | 180 MW | Dec 2026 | Flagship AI site; ~1.1 PUE; anchor-tenant talks advanced |
| Jigmeling, Bhutan | 500 MW | Building | Carbon-free hydro; AI optionality |
| Cyberjaya, Malaysia | 9.5 MW | Live (Jan 2026) | GB200 NVL72 cloud testbed |

*Sweet spot for a pilot: the U.S. retrofit conversions (Knoxville,
Wenatchee, Rockdale) where legacy mining sheds become GPU halls and
PUE/cooling headroom is largest — not the cold-climate Norway site,
which is already efficient.*

3\. The numbers that matter

GPU fleet & AI cloud momentum

| **Metric**              | **Feb 2026** | **Mar 2026** | **Apr 2026** |
|-------------------------|--------------|--------------|--------------|
| GPUs deployed           | 2,096        | 2,128        | 4,184        |
| Utilization rate        | 64%          | 94%          | 92%          |
| GPUs under subscription | 1,240        | 1,948        | 3,323        |
| AI Cloud ARR            | ~\$21M       | ~\$43M       | ~\$69M       |

*Read: demand far outstrips supply, and utilization is their revenue.
Anything that protects uptime and lets them energize capacity faster
converts directly to ARR.*

Q1 2026 financials — the pressure point

| **US\$M**           | **Q1 2025** | **Q1 2026** | **YoY**  |
|---------------------|-------------|-------------|----------|
| Total revenue       | \$70.1      | \$188.9     | +170%    |
| Gross profit (loss) | (\$4.0)     | (\$39.0)    | Worse    |
| Net income (loss)   | \$105.3     | (\$159.5)   | Reversed |
| Adjusted EBITDA     | (\$45.6)    | \$14.4      | Positive |

**What this tells us going in:** Gross margin is **–20.7%**. Q1 carried
~\$70M of non-cash depreciation on an aggressive 3-year straight-line
basis, and operations burned \$346.9M in cash. Every operating-cost
lever and every month of hardware life is material to this management
team — **we are selling into a genuine, board-level pain.**

4\. Their pain points = our opening

1.  **Power & thermal management is the \#1 constraint.** The report
    names it explicitly: the bottleneck is no longer silicon, it’s power
    transmission, land, and thermal management. AI halls need N+1 power,
    liquid/closed-loop cooling, and tight thermal control — a different
    discipline from “Spartan” mining sheds.

2.  **Negative gross margins demand opex efficiency.** At –20.7% gross
    margin, cooling and power-overhead efficiency (PUE) is not a
    sustainability nicety — it’s survival. At ~\$0.04/kWh × GW scale,
    single-digit-percent overhead reductions are tens of millions per
    year.

3.  **Aggressive depreciation punishes short hardware life.**
    ~\$70M/quarter of depreciation on a 3-year schedule. Reducing
    thermal stress on GPUs and cooling plant to extend usable life and
    cut failures attacks that drag directly.

4.  **Orchestration & reliability gaps are public.** SemiAnalysis’s
    April 2026 ClusterMAX review rated Bitdeer “Unavailable” for
    production LLM training and flagged operational immaturity.
    Facility-level reliability (uptime, thermal stability) is the
    foundation that orchestration sits on.

5.  **Colocation leases are the whole thesis — and unsigned.** The stock
    is a “show-me story.” Anchor tenants at Tydal and Clarington are the
    catalyst. Tenants buy PUE, uptime SLAs, and ESG reporting — the
    exact outputs Janus produces.

5\. The Janus fit thesis

**Frame.** A datacenter is the most demanding “built environment” there
is — dense, power-hungry, thermally unforgiving, mission-critical. Janus
is purpose-built on real-world physics (light, space, temperature,
materials, flow) for exactly this. We don’t rip and replace NVIDIA
reference designs or DCIM — we sit on top as an **autonomous
optimization layer** across whatever BMS/cooling/power systems are
already in place.

Where Janus moves Bitdeer’s metrics

| **Janus lever** | **What it does** | **Bitdeer metric it moves** |
|----|----|----|
| Cooling & PUE optimization | Autonomous, real-time control of cooling/airflow/liquid loops against thermal physics | Lower power overhead → gross margin; better PUE for tenant pitch |
| Predictive maintenance | Forecasts failures in GPUs, CDUs, chillers, power plant before they happen | Uptime/utilization (=ARR); fewer unplanned outages |
| Equipment lifespan | Reduces thermal/electrical stress to extend usable hardware life | Offsets the 3-yr depreciation drag; defers capex |
| Utility & load optimization | Optimizes consumption and workload-aware power use across the site | Direct energy cost at \$0.04/kWh × GW scale |
| Compliance & ESG reporting | Automated, verifiable efficiency/ESG metrics | Strengthens EU/ESG colocation pitch (Tydal, enterprise tenants) |

**The strategic kicker.** Janus isn’t only a cost-saver — it makes
Bitdeer’s **colocation sales pitch stronger.** Better PUE, uptime SLAs,
and audited ESG numbers are precisely what anchor tenants at Tydal and
Clarington underwrite. We help them close the leases the entire equity
story depends on.

Illustrative value (use directionally, not as a quote)

One retrofitted **100 MW AI hall** at \$0.04/kWh runs ~\$35M/yr at the
meter. If cooling/overhead is ~28% of that (PUE ≈1.4), trimming to PUE
≈1.25 saves on the order of **\$3–4M per year on a single hall** —
before counting uptime and hardware-life gains. Across a
multi-hundred-MW footprint the figure compounds quickly. We’ll size this
properly once we see their actual PUE and site data.

6\. Likely objections & how to answer

**“We follow NVIDIA reference designs and have DCIM already.”**

> → Good — Janus is a control/optimization layer on top, not a
> replacement. Reference designs set a static baseline; Janus optimizes
> dynamically against real conditions and integrates across existing
> systems.

**“We’re a compute company, not a buildings company.”**

> → Exactly why this matters — your margin and your tenant SLAs live in
> the facility. Optimizing it is core to the AI P&L, not a side concern.
> We let your team stay focused on compute.

**“Norway/Bhutan are already efficient (cold climate, hydro).”**

> → Agreed — start where the headroom is: the U.S. retrofit conversions
> (Knoxville, Wenatchee, Rockdale) and equipment-life/uptime gains that
> apply everywhere, including cold sites.

**“Security / multi-tenant isolation is critical.”**

> → Janus integrates at the BMS/OT/facility layer, separate from tenant
> compute and storage; it strengthens, not complicates, your compliance
> posture.

**“We’re cash-constrained right now.”**

> → The model is outcome-based — we tie to measured savings and uptime.
> It improves the very gross-margin and capex metrics that are under
> pressure.

7\. Discovery questions to ask

Strategic / commercial

- Which sites are the priority for AI conversion in the next 6–12
  months, and which is furthest along operationally?

- Where do the Tydal and Clarington anchor-tenant conversations stand —
  and what facility metrics (PUE, uptime SLA, ESG) are tenants asking
  you to commit to?

- How do you measure datacenter operating success internally today —
  PUE, cost/MWh, uptime, utilization?

Technical / operational

- What are current PUE figures across the retrofit sites vs. the new
  builds?

- What BMS, DCIM, and cooling control systems are deployed today, and
  how unified are they across sites?

- How are cooling and power decisions made now — manual, rule-based, or
  automated? Who owns facilities operations?

- What’s your biggest source of unplanned downtime or thermal-related
  GPU throttling?

- What does the data environment look like — sensor density, telemetry
  access, historian?

Process

- Who would own a decision like this — facilities, infrastructure
  engineering, or the AI cloud P&L?

- If a pilot showed clear PUE and uptime gains, what would the path to a
  multi-site rollout look like?

8\. Recommended call flow

6.  **Open with credibility (60 sec).** Janus: physics-based autonomous
    building intelligence; 2,500+ deployments, 253 cities, 11 Fortune
    Global 500 operators, expanding to 10 countries in 2026.

7.  **Mirror their world.** “You’ve won the hardest battle — 3 GW of
    cheap interconnected power. The game now is converting megawatts to
    compute efficiently and reliably.”

8.  **Land the thesis.** Your margin and your tenant SLAs live in the
    facility. That’s the layer Janus autonomously optimizes — PUE,
    uptime, hardware life — on top of what you already run.

9.  **Go to discovery.** Spend the bulk of the call listening (Section
    7). Let them tell you where the pain is.

10. **Close to a next step.** Propose a scoped pilot on one retrofit
    site with clear before/after metrics. Aim to leave with a technical
    follow-up booked and a data-sharing conversation started.

Watch-outs

- **Litigation.** Clarington (Ohio) faces a covenant lawsuit that
  management expects to affect schedule; a securities class action
  (Sakar v. Bitdeer) is ongoing re: the SEAL04 chip. Don’t anchor a
  pilot to Clarington timing.

- **Don’t oversell crypto.** Their narrative is AI now — mining is the
  cash engine funding the pivot. Speak to the AI P&L.

- **Be precise on numbers.** Use the ROI math as directional and clearly
  labeled; commit to sizing from their real site data.

Appendix — fast-reference facts

| **Fact** | **Detail** |
|----|----|
| Ticker / origin | NASDAQ: BTDR; spun out of Bitmain; CEO Jihan Wu |
| Power portfolio | ~3.0 GW interconnected/pipeline; ~\$0.04/kWh |
| AI Cloud ARR (Apr 2026) | ~\$69M; 4,184 GPUs; ~92% utilization |
| Q1 2026 revenue | \$188.9M (+170% YoY) |
| Q1 2026 gross margin | –20.7%; net loss \$159.5M; Adj. EBITDA +\$14.4M |
| Flagship AI sites | Tydal, Norway (180 MW, ~1.1 PUE, Dec 2026); Clarington, Ohio (570 MW, Q2 2027) |
| Key partners | NVIDIA (Preferred Partner), VAST Data, DCI (Norway) |
| Independent review | SemiAnalysis ClusterMAX (Apr 2026): “Unavailable” tier for production LLM training |
| Analyst targets | Benchmark Buy \$27; Cantor \$15 — both contingent on signing anchor colocation leases |

Sources

Uploaded report “Strategic Transformation and Value Realization in
Digital Infrastructure: Bitdeer’s AI Business”; Bitdeer Feb/Mar/Apr 2026
Production & Operations Updates (ir.bitdeer.com, SEC 6-K filings);
SemiAnalysis ClusterMAX review (clustermax.ai); VAST Data; GlobeNewswire
(DCI / Tydal). Janus positioning per internal bio and Singapore
investment deck.
