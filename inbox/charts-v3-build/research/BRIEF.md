---
type: source
source_type: brief
title: "Scoring brief - Janus Digital competitor comparison v3"
slug: charts-v3-competitor-scoring-brief
created: 2026-09-20
captured_by: bonaventure-wong
audience: department
dept_scope: [office-of-ceo]
sensitivity: dept
sources: [competitor-charts-v3-scoring-evidence-internal, janus-competitor-charts-article]
updated: 2026-10-02
related: [fifth-dimension-competitive-analysis]
---
# Scoring brief — Janus Digital competitor comparison v3 (20 Sep 2026)

You are re-verifying competitor scores for a client-facing comparison chart. Everything you
write may end up in front of institutional real-estate investors and asset owners, so every
score must rest on the **vendor's own published material** (their website, product pages,
datasheets, terms, press releases) or reputable third-party reporting. Never score from
inference alone. If you cannot find published evidence, the score is `"NE"` (not established)
— **not** 0. NE and 0 mean different things and the chart draws them differently.

## Scale

`0` = does not meet · `1`–`2` = meets in part · `3` = fully meets · `"NE"` = not established
in published material.

## The seven themes

1. **physics** — Physics-based modelling. Does the platform model the building with
   first-principles physics (thermodynamics, fluid/heat transfer, equipment characteristics),
   as opposed to statistical/ML pattern-fitting on historical data? 3 = explicit physics
   simulation across heterogeneous building systems. 2 = physics-informed but narrow (e.g.
   HVAC thermal only) or hybrid. 1 = rules/curves derived from physics but no simulation.
   0 = purely statistical, or not a building model at all.

2. **bim** — Operational BIM. Is a geometric/asset building model (BIM, IFC, Revit, or an
   equivalent native spatial twin) maintained *live* and linked to operational data, not just
   used at design time? 3 = BIM imported/authored and kept linked to live asset telemetry
   during operation. 2 = a native live spatial twin, or BIM present but not clearly live.
   1 = static model or viewer only. 0 = no model layer.

3. **cross_system** — Cross-system intelligence. Does the platform read *across* systems and
   external signals together — HVAC, lighting, metering, lifts, refrigeration, plus weather
   forecasts, utility tariffs, grid signals, occupancy — rather than optimising one system in
   isolation? 3 = many systems plus external signals, explicitly combined. 2 = several
   systems or some external signals. 1 = one system plus limited context. 0 = single system.

4. **independence** — System and vendor independence. Two components, scored separately,
   and the theme score is the **lower** of the two:
   - `technical`: does it work across third-party BMS, controllers and protocols without
     requiring the vendor's own hardware?
   - `commercial`: is the vendor free of an equipment/controls manufacturer's interest — i.e.
     does it sell no HVAC/controls hardware and is it not owned by a company that does?

5. **outcome** — Outcome alignment. Two components, lower of the two:
   - `operational`: are the client's own strategy and constraints translated into explicit,
     measurable target outcomes the platform is steered by?
   - `commercial`: is the vendor **paid** on delivered, verified results (shared savings,
     performance guarantee, savings-linked fee) rather than a licence or subscription?

6. **autonomous** — Autonomous operation. Does the platform close the loop and write control
   decisions back to equipment continuously, without a human executing each change? 3 =
   continuous closed-loop control across systems. 2 = closed-loop on one system, or with
   human gating. 1 = recommendations a human executes. 0 = monitoring/analytics only.

7. **verification** — **NEW THEME. Verified savings.** Two components, lower of the two:
   - `method`: are claimed savings measured against a **modelled, adjusted baseline** — one
     normalised for weather, occupancy and operating hours — rather than a raw before/after
     bill comparison or an unqualified percentage? Full marks require a **named protocol**
     in published material: IPMVP (especially Option C, whole-facility), ASHRAE Guideline 14
     calibration thresholds (NMBE, CV(RMSE)), ISO 50015, or an equivalent national standard.
     2 = an adjusted/modelled baseline described but no named protocol. 1 = savings claimed
     against a stated but unadjusted baseline. 0 = savings claimed with no baseline method
     published, or no savings claims at all.
   - `independence`: is the verification carried out or certified by a party **other than the
     vendor** (third-party M&V, CMVP-certified engineer, client's own meter data audited,
     utility programme verification)? 3 = independent verification named in published
     material. 2 = client-verifiable data provided but verification is vendor-run. 1 =
     vendor-reported savings only, with method disclosed. 0 = vendor-reported headline
     percentages only.

   This theme is about **how the savings number is proven**, not how large it is. A vendor
   claiming "up to 25% energy reduction" with no published baseline method scores 0 on
   `method` however impressive the number.

## Output

Write a single JSON file — an array of vendor objects — to the path you are given. Schema,
exactly:

```json
[
  {
    "vendor": "Vendor Name",
    "product_line": "one sentence naming the actual products scored",
    "themes": {
      "physics":      {"score": 0, "evidence": "...", "url": "https://..."},
      "bim":          {"score": 0, "evidence": "...", "url": "https://..."},
      "cross_system": {"score": 0, "evidence": "...", "url": "https://..."},
      "independence": {"score": 0, "technical": 0, "commercial": 0, "evidence": "Technical: ... Commercial: ...", "url": "https://..."},
      "outcome":      {"score": 0, "operational": 0, "commercial": 0, "evidence": "Operational: ... Commercial: ...", "url": "https://..."},
      "autonomous":   {"score": 0, "evidence": "...", "url": "https://..."},
      "verification": {"score": 0, "method": 0, "independence": 0, "evidence": "Method: ... Independence: ...", "url": "https://..."}
    },
    "changes": ["theme_key: 2 -> 3 — what new evidence moved it"],
    "notes": "caveats, ownership changes, anything the curator should know"
  }
]
```

Rules for the JSON:

- `evidence` is one to three sentences of **specific** substance — quote short distinctive
  phrases from the vendor's material where the wording matters. No vague summaries.
- `url` is the single page that best supports the score. It must be a page you actually
  fetched and read.
- For `independence`, `outcome` and `verification`, `score` **must equal** the lower of the
  two component numbers — unless either component is `"NE"`, in which case the theme score is
  `"NE"`.
- `changes` lists only themes whose score you are moving from the prior score you were given,
  one string each, with the reason. Empty array if nothing moved. **Do not move a score
  without new published evidence** — "I would have judged it differently" is not a reason.
- Return valid JSON and nothing else in the file. Use `"NE"` (a string) for not-established.

Be sceptical and precise. An overstated competitor weakness that a prospect can disprove in
one click is far more damaging than a conservative score.
