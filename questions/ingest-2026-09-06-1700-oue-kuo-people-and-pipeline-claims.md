---
type: question
title: "New people from the OUE meeting, the unnamed US$20bn PE fund, and sensitivity of the IC terminal demo"
slug: ingest-2026-09-06-1700-oue-kuo-people-and-pipeline-claims
created: 2026-09-06
updated: 2026-09-06
status: active
owner: bonaventure-wong
audience: department
departments: [office-of-ceo]
countries: [sg]
confidence: medium
captured_by: claude
sources: [2026-09-03-oue-janus-platform-pitch-poc-terms, 2026-09-03-kuo-international-second-meeting, janus-portfolio-ic-terminal-demo-sept-2026, janus-digital-csuite-introduction-sept-2026]
related: [oue, keppel, pag, janus-digital-singapore, poc-journey, joyce-woo, ingest-2026-09-06-1300-new-entities-kode-labs-quadreal-peter-fu-kuo]
---

# Escalations from the 2026-09-06 evening ingest (two 3 Sep meetings + Sept collateral)

## 1. Three new OUE-side people — hold, need surnames

The OUE meeting closed with a round of introductions, giving three first names with roles but no surnames:

| Name | Role as stated | Notes |
| :--- | :--- | :--- |
| **Sharon** | Takes care of operations for OUE's commercial buildings | The senior operational voice in the room |
| **Su Tang** | Business and process transformation team | Recently joined; running an AI "maturity assessment" across departments |
| **Jordan** | Business development | Also the person the mutual contact "Michael" reached |

Per CLAUDE.md §5.1, creating person pages is high-stakes, and these are external contacts identified only by first name from an untagged Fireflies transcript. **Recommendation: do not create pages yet.** If the OUE conversation advances to a POC candidate, ask [[joyce-woo]] for full names and titles and create three `people/` stubs then. Names are already recorded in `2026-09-03-oue-janus-platform-pitch-poc-terms` and on [[oue]], so nothing is lost by waiting.

Also unresolved: **"Michael"**, the mutual contact who made the OUE introduction and whom Janus's global CEO met in Dubai. Not assumed to be Michael Bruck (Head of AI Office, the Prime Radiant programme owner) — the context is real-estate rather than internal. Curator to identify.

## 2. The unnamed US$20bn Singapore-property private equity fund — verify

In the Kuo meeting the Janus side said, unprompted: *"the private equity — they've got 20 billion properties sitting here in Singapore. No one heard of them. It's a private equity fund and they've given us a POC"*, and referenced a second at roughly US$6bn.

If accurate this is the largest engagement in the Singapore book and nothing in the vault records it. Candidate readings:

- It is **[[pag]]** — but PAG's live Janus workstream in the vault is Tongzhou/Wanda in China and the Newland mall-manager ask, not a Singapore-property POC, and PAG is hardly "no one heard of them".
- It is one of the unnamed "four already on the way" from the same week's OUE meeting.
- It is loose sales framing for an early-stage conversation rather than an awarded POC.

**Ask:** curator to confirm or deny, and if real, create the vendor/client page. Until then the claim stays flagged as unverified on [[janus-digital-singapore]] and in `2026-09-03-kuo-international-second-meeting`.

## 3. `janus-portfolio-ic-terminal-demo-sept-2026` — dept or private?

Filed to `sources/misc/` at `sensitivity: dept`, `sensitivity_confidence: 0.6`, on the precedent of `janus-pag-client-brief-aug-2026`. Two reasons to reconsider:

- The page footer marks it **Confidential**.
- Screen F5 ("SPONSOR LENS — what PAG sees at diligence") is a KPI teardown of a named counterparty's platform business, with target ranges and "levers", i.e. Janus's read on how a client should restructure a portfolio company.

**Ask:** confirm `dept`, or move both the `.md` and the `.html` to `people/bonaventure-wong/private/`. Same question arguably applies retroactively to `janus-pag-client-brief-aug-2026` and `janus-pe-dashboard-mockups`.

## 4. Kuo International entity page — the earlier escalation is now better supported

`ingest-2026-09-06-1300-new-entities-kode-labs-quadreal-peter-fu-kuo` §4 proposed `vendors/kuo-international.md` on the strength of the NDA alone. The 3 September transcript substantially strengthens the case and changes the shape of the page — Kuo is a **prospect for the platform**, not only an NDA counterparty:

- Singapore family group spanning **oil and gas terminals** (tank operations, jetties, refinery ambition), **commercial property** (Southpoint named), **hotels** (Holiday Inn; others under IHG/Marriott management), **Thailand hotel assets**, and **student accommodation in Australia**. Also approached in Malaysia.
- Second meeting held; NDA and discovery questionnaire are the agreed next step; hotels and Australian student accommodation are the leading POC candidates, with a jetty/terminal POC as a PSA-adjacent stretch.
- The terminal side is the strategically interesting part — it is the first concrete route into ports for the platform.

**Recommendation: create `vendors/kuo-international.md`** (or `entities/clients/kuo-international.md` if the curator wants prospect clients separated from vendors — `entities/clients/` currently holds only a README, so this is the moment to decide the convention). Cite `2026-09-03-kuo-international-second-meeting` (dept) rather than the private NDA.

Still unresolved from that earlier escalation and unchanged by this one: whether "Peter" on the Kuo side is Peter Low (the NDA signatory), and whether Peter Fu and [[dr-fu]] are the same person. The Kuo transcript's "Peter" runs the terminal business with the speaker and is **not** assumed to be either.

## 5. Minor — for the curator's eye

- **Crowne Plaza contradiction.** OUE named "Crowne Plaza" as part of the portfolio on 2026-09-03, but `welcome-to-oue-reit` records OUE REIT announcing the divestment of Crowne Plaza Changi Airport in June 2026. Flagged on [[oue]]; may simply be a different asset or a not-yet-completed divestment.
- **"jl" = JLL?** OUE's outsourced building manager is rendered "jl" in the transcript. If it is [[jll]], that matters — JLL is also a Janus partner track ([[jll-technology-partnership]]).
- **The terminal white paper.** Kuo asked to read a ports/terminal white paper that Janus said is unfinished. This appears to be distinct from [[singapore-white-paper]]. If it exists in draft it should be filed.
- **10 countries: by when?** January collateral said 10 markets by end-2026; the 3 September telling was 10 by mid-2027, possibly 15. The vault should quote the later figure.
