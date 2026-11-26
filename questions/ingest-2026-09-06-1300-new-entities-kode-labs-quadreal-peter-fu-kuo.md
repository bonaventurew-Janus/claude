---
type: question
title: "Create entity pages for KODE Labs, QuadReal, Peter Fu, and Kuo International?"
slug: ingest-2026-09-06-1300-new-entities-kode-labs-quadreal-peter-fu-kuo
created: 2026-09-06
updated: 2026-11-25
status: active
owner: bonaventure-wong
audience: department
departments: [office-of-ceo]
countries: [sg]
confidence: medium
sources: [quadreal-kode-os-strategy-analysis, janus-email-peter-fu-investment-poc, kuo-international-nda-mutual-2026-09-janus-redline-v2]
related: [meos, keppel, capital-raising, janus-digital-singapore, dr-fu, ingest-2026-09-06-1700-oue-kuo-people-and-pipeline-claims]
captured_by: claude
---
# Proposed action: four new entity pages from the 2026-09-06 inbox sweep

## 1. `vendors/kode-labs.md` — recommended, create

KODE Labs (Detroit / Kosovo, founded 2017) sells KODE OS, a cloud-native independent data layer and building operating system: 150+ protocols, Brick/Haystack ontology, Cloud BMS, fault detection, ASHRAE Guideline 36 validation, utility-bill AI. US$8M Series A (2022), US$30M Series B (2024). FedRAMP High via Palantir FedStart as of Aug 2026 (150 GSA buildings). Runs ~60 QuadReal buildings plus Empire State Realty Trust and Cadillac Fairview. Direct competitor to Janus's software-over-legacy-BMS layer; the differentiators are Janus's outcome-based no-CapEx model, audit-grade financial data, and autonomous control rather than dashboards. Suggested `related: [quadreal, meos, palantir]`, `confidence: medium`. Source: `quadreal-kode-os-strategy-analysis`. Also a strong candidate for a brief.

## 2. `vendors/quadreal.md` — recommended, create

QuadReal Property Group, Canadian institutional owner-operator (US$61B+ AUM, GRESB #1 North America), standardised ~60 properties on KODE OS. Executives named in the analysis: Thano Lambrinos (SVP Digital Buildings), Bill Masse (VP Digital Building Projects). Useful as the reference model of a portfolio-wide building-OS buyer. `related: [kode-labs, brookfield, blackstone]`, `confidence: medium`.

## 3. `people/peter-fu.md` — resolved 2026-11-25: created as a separate person

> **Resolved 2026-11-25:** the curator confirmed Dr Fu and Peter Fu are two different people. `people/peter-fu.md` created as a stub; `dr-fu` is unchanged. The original proposal is kept below.

Singapore-based asset owner and prospective investor; Bonaventure and team visited his office late Aug 2026; the 31 Aug email draft asks him to nominate a building for a free asset-level analysis and to critique the investment thesis. **Collision risk:** [[dr-fu]] is an existing stub describing a "Dr Fu", Singapore investor, alongside Christina Ong (meetings 2026-05-11 and 2026-06-23). Same person is plausible but unconfirmed. Curator to decide: rename `dr-fu` to `peter-fu` and merge, or create separately.

## 4. `vendors/kuo-international.md` — recommended, create with private source

> **Update 2026-09-06 (evening ingest):** the Kuo case is now much stronger. `2026-09-03-kuo-international-second-meeting` — a dept-shareable source, unlike the NDA — records a full second meeting with Kuo's implementation team, and shows Kuo as a **platform prospect** spanning oil-and-gas terminals, commercial property, hotels (Singapore and Thailand) and Australian student accommodation, with the NDA and a discovery questionnaire as the agreed next step. See `ingest-2026-09-06-1700-oue-kuo-people-and-pipeline-claims` §4, which also raises whether prospect clients belong in `vendors/` or `entities/clients/`. The paragraph below is the original 13:00 recommendation, kept for the record.


Kuo International Pte Ltd, Singapore (HQ Southpoint, 200 Cantonment Road). Mutual NDA counterparty as of Sep 2026 with Janus Digital Singapore Pte Ltd for evaluating a potential transaction or project; signatory and notice contact Peter Low (title not filled in). The NDA protects Janus fundraising information, so Kuo may be an investor prospect as well as a property counterparty. The source document is confidential and lives in `people/bonaventure-wong/private/`; cite it by slug only. `related: [janus-digital-singapore, capital-raising]`, `confidence: medium`. Optional `people/peter-low.md`.

## Why escalating

Four new entity pages, one with a likely duplicate (Peter Fu / Dr Fu), one whose only source is confidential. High-stakes per CLAUDE.md §5.1.

## Also for the curator's attention

- The Kuo NDA docx and the MEOS Green Mark PDF were **already committed to the dept GitHub repo** by the automated hourly backup while they sat in `inbox/` (commits on 2026-08-26 and 2026-09-04). They are now moved out of the tracked tree, but remain in git history. Removing them from history is a rewrite, which the rulebook forbids without a curator decision.
- The Peter Fu email draft was filed `sensitivity: dept` but contains fundraising pipeline detail. Consider moving it to private.
