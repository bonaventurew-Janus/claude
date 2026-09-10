---
type: source
source_type: meeting
title: Kuo International x Janus — second meeting, implementation team walkthrough
slug: 2026-09-03-kuo-international-second-meeting
created: 2026-09-03
updated: 2026-09-06
captured_by: bonaventure-wong
attendees: []
duration_min: 68
fireflies_id: 01M1K1W92ZSEXHZY2BSQYBBRQ9
fireflies_url: https://app.fireflies.ai/view/01M1K1W92ZSEXHZY2BSQYBBRQ9
audience: department
sensitivity: dept
sensitivity_confidence: 0.7
departments: [office-of-ceo]
countries: [sg]
task_tracker: none
parser_version: hand
parsed_at: 2026-09-06
original_path: inbox/Kuo International 2nd meeting.md
related: [keppel, keppel-poc, meos, janus-digital-singapore, poc-journey, accor, janus-digital-poc-journey-one-pager-sept-2026, ingest-2026-09-06-1300-new-entities-kode-labs-quadreal-peter-fu-kuo]
---

# Kuo International x Janus — second meeting, implementation team walkthrough

> [!note] Attribution
> Fireflies transcript with **untagged speakers** (Speakers 1–5). No self-introductions occur, so per CLAUDE.md §5.1 **no claim below is attributed to a named individual**. Two speakers are clearly the **Janus side** (they present the platform, quote the commercial model and offer the NDA) and three are the **Kuo side** (group corporate/strategy, an operator-engineer voice and a third participant). Where the transcript is unambiguous about which side spoke, that is recorded; individual names are not.
>
> Named third parties mentioned in passing and left unresolved: "Yao" (Kuo side, absent, expected later), "Peter" (Kuo side, co-responsible for the terminal business — **not** assumed to be the Peter Low named on the Kuo NDA, nor the Peter Fu of `janus-email-peter-fu-investment-poc`), and "Juanita" (relationship context for the introduction). Transcript renders the counterparty variously as "coup oil and international"; read as **Kuo International**.
>
> Follows the first meeting (not in the vault) and the mutual NDA redline held privately as `kuo-international-nda-mutual-2026-09-janus-redline-v2`.

## Summary

Second Janus–Kuo meeting, in person at a Kuo commercial building in Singapore, held immediately after both sides walked through Keppel. Kuo brought its **implementation and operating people** in this time — the stated purpose was to let the people who actually run the buildings see the platform and press on two questions carried over from meeting one: what happens when a building is *not* IoT-enabled, and what the end state actually looks like.

The meeting is the clearest record in the vault of a **prospect pushing back on the outcome-based model**, and the objections are structural rather than technical: Kuo's commercial tenants pay their own electricity, so energy savings accrue to the tenant and not to the owner; the portfolio is small-scale and legacy (three chillers, one telecom riser); and there is no execution layer, so the platform would advise while humans still act. Janus's counter was to shift the frame from energy savings to the **POC as a diagnostic journey** — benchmark, leakage, phased ROI — and to redirect the use case toward the assets where Kuo owns the whole economics.

No commitment was made. The agreed next step is the NDA plus the discovery questionnaire, with hotels and Australian student accommodation as the leading POC candidates.

## Kuo International — what the transcript reveals about the counterparty

A Singapore family group across oil and gas and property:

- **Oil and gas terminals** — tank operations and jetties in Singapore, with an interest in extending to refineries. Concrete pain points raised: mooring and casting off take two hours waiting on a PSA pilot; jetty allocation against vessel draft is entirely manual; loading-operation planning is unoptimised; rising sea levels change the draft picture.
- **Commercial property** — the meeting building itself (described as small, legacy, car park closing at 18:30, lighting already motion-sensed), and "South Point" named as the obvious first candidate.
- **Hotels** — a Holiday Inn is named; other assets sit under third-party operating partners (IHG, Marriott mentioned). Some are owned and operated directly.
- **Thailand** — hotel assets; water supplied partly by truck and partly by mains, with no reconciliation between what is bought, brought in and used.
- **Australia** — student accommodation, all-services-included rental model, currently seeing usage abuse (a stated fear of tenants mining cryptocurrency).
- Kuo has also been approached in **Malaysia**.

## Kuo's objections (the substance worth carrying forward)

1. **The pass-through problem.** For commercial units the tenant pays the electricity, so the owner does not capture the saving. Janus's answers: sustainability as a leasing premium (a well-run building was put at ~15%, a genuinely sustainable one at ~20%), anchor tenants that increasingly require sustainable space, and reframing the owner as a supplier of hedged electricity.
2. **No execution layer.** Kuo can read data but the executionary step is still manual — an engineer walks to the 17th floor and flips a switch. Janus's answer: write-back to the controls is a sub-US$100 install per point in most cases and can be done by a third party; taking the human out of the loop is the recommendation, but the platform delivers value without it.
3. **Scale.** Three chillers, two running, rotated, shut at 18:00 — against the many-chiller Keppel plant they had just seen. Kuo's own framing: "you guys make sense for us?"
4. **Benchmark re-baselining.** If Kuo spends its own CapEx and the asset improves, does the saving count against the old benchmark or the new one? Janus: the new one — the benchmark resets at the point the engagement starts, and a client-asserted, data-backed benchmark will be accepted.
5. **Occupancy risk on the fee.** How does the 30% share behave if the building is half empty. Answered indirectly, via the benchmark-setting process rather than a formula.
6. **Operator consent.** Data for hotels under Marriott/IHG management contracts needs the operator's agreement; Kuo undertook to check. Guest data raises privacy issues; Janus's position is that it needs property data, not guest data, and is agnostic to the PMS (Opera in the cloud was named; PMS vendors are "channel partners").
7. **Cross-border revenue and data.** For a Thai hotel: operating revenue sits with the Thai entity, financial data flows back to the Singapore investor. Data stays in-country, on government cloud where required.

## Janus claims made in this meeting

- Not a subscription — **outcome-based, paid only on performance**. Using Keppel as the worked example: the benchmark starts when Green Mark is awarded, and Janus takes 30% of savings from that line onward, after the POC, once both sides sign off on the baseline.
- Janus bears **all POC cost**.
- Even on **newly replaced chillers**, a further **8–10%** is claimed. Air conditioning is put at ~70% of a building's electricity.
- **Equipment life extension of ~30%** — a 10-year asset pushed to 13.
- BIM built from scratch in **two days** against an industry norm of six months and ~US$500k; free as part of the platform package.
- The resort case: 500 keys on a district-cooling contract with **40% of contracted capacity unused**, plus a return-temperature penalty the owner did not know it was paying because the contract had not been revisited in three years. (Matches `janus-digital-case-study-03-hotels-hospitality-v3`.)
- A family-hotel engagement produced a **US$3M valuation increase**, after which the owner ceded control of the programme.
- Model is **not Chinese** — the Singapore model is decoupled financially and technologically and sits in Singapore.
- Ports ambition is explicit: the platform has been applied to ports, and PSA is a named target. Universal Studios Beijing, nuclear plants and grids cited as infrastructure proof.
- **Keppel phase two** is not about building savings — Keppel has "gone past that" and wants to build applications on the Janus platform, applying context to its own decision-making.
- Hotel-brand relationships: **Accor is live**; Radisson and Marriott have not been approached, with a Dubai disruption cited as having derailed an earlier attempt.
- Client engineers are trained and certified by Janus as if they were Janus staff.
- **A private equity fund with roughly US$20bn of Singapore property has awarded Janus a POC**, and another at ~US$6bn is in play. Neither is named in the transcript. This is a significant pipeline claim and is **uncorroborated elsewhere in the vault** — see the escalation below.

## Next steps agreed

- Janus to send the **mutual NDA** and a sample of the information required, plus the discovery **questionnaire** and the roadmap one-pager.
- Kuo to check with hotel operating partners (IHG, Marriott) whether platform data access is permissible.
- Candidate assets, in Kuo's own priority order: **hotels** and **Australian student accommodation** first as the clearest owner-captured savings, then possibly a **jetty/terminal POC** as a PSA-adjacent proof.
- Janus offered to run discovery on **two or three assets** and let Kuo pick which to start.
- Kuo asked to read the **ports/terminal white paper**, which Janus said is not finished. Tracked against [[singapore-white-paper]] only loosely — this appears to be a different, terminal-specific paper.
