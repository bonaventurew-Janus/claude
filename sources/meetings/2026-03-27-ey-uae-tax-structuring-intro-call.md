---
type: source
source_type: meeting
title: EY UAE Tax Structuring Intro Call
slug: 2026-03-27-ey-uae-tax-structuring-intro-call
created: 2026-03-27
captured_by: bonaventure-wong
attendees: [bonaventure-wong, mohamed-araji, gianmaria-favaloro, prashant-bedekar]
duration_min: 27
fireflies_id: 01KMHW9N3D7BZ85NFHECWKGP1P
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-28T13:36:12Z"
parser_version: 5
summary: "Bonaventure Wong ran a short introductory call with three EY UAE advisers (Mohamed Araji on corporate tax, Gianmaria Favaloro on free-zone status, Prashant Bedekar on transfer pricing) to scope corporate tax and entity structuring for Janus Digital before the company templates its structure across r"
topics: [uae-corporate-tax, free-zone-qfzp, transfer-pricing, ip-licensing, ifrs-revenue-recognition, adgm-holding-structure, ey-advisory-scoping, multi-country-entity-rollout]
decisions: [start-uae-tax-work-with-free-zone-health-check, ifrs-revenue-recognition-before-tax-position]
action_items_count: 3
confidence_overall: high
original_title: TAX advice - Janus Digital
people_review: pending
speaker_resolution: inferred
people_binding_sha: 28a4026ffe9654a1
reparse_requested: people-labels
digest_body_sha: 9af6bcbd556c48ac
---

# EY UAE Tax Structuring Intro Call

**Date:** 2026-03-27
**Attendees:** [[bonaventure-wong]], [[mohamed-araji]], [[gianmaria-favaloro]], [[prashant-bedekar]]
**Duration:** 27 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KMHW9N3D7BZ85NFHECWKGP1P)

---

## Summary

Bonaventure Wong ran a short introductory call with three EY UAE advisers (Mohamed Araji on corporate tax, Gianmaria Favaloro on free-zone status, Prashant Bedekar on transfer pricing) to scope corporate tax and entity structuring for Janus Digital before the company templates its structure across roughly ten country entities this year. He laid out the current shape: an ADGM holding company, a DWTC operating entity with about 30 staff, market subsidiaries doing delivery, support and account onboarding only, R&D and IP built by engineers in the UAE, capital raised market by market rather than globally to limit dilution, about 10,000 properties under management running on AWS, and a two-part revenue model of a recurring recovery fee of roughly USD 15,000 per building plus an outcome-based delta of 30% of client savings; global revenue is currently zero because client proof-of-concepts are deliberately delayed until hiring catches up. His core asks were how to book revenue so the free-zone 0% position is preserved when the substance sits in a different entity from the holding company, whether payments collected through a UAE payment gateway count as UAE revenue and how contracts should then attribute the local serving entity, what licensing structure should carry centrally held IP (the holding company owns 100% globally except Hong Kong, China and Macau) down to market subsidiaries with separate investor bases, and what happens to the UAE entity if the company executes its contingency plan and leaves the country. EY's advice was that the 0% rate is not automatic: it requires free-zone registration, qualifying income, arm's-length intercompany pricing, audited financial statements and demonstrable substance, and Gianmaria stressed that qualifying free zone person status must be met from the first year of incorporation and the first tax return, which makes a practical health check plus a possible carve-out of R&D and IP from the holding company the sensible first step. Mohamed warned that moving an IP registration to the UAE without the engineers behind it will very likely push revenue back to the country where the IP was originally developed, and that an auditor plus an assurance-side IFRS revenue-recognition opinion (gross versus net on the outcome share) must precede any tax position, work that belongs to EY's FAS team. Prashant added that Janus can still choose its first taxable period, that incorporation-period costs create a year-one loss whose carry-forward and recharge treatment each carry a tax trigger, and that the hub-and-spoke model needs a straw-man operating model with tax input. Nothing was commissioned: no scope, fee or engagement was agreed, and the revenue-booking, IP licensing, contingency-exit and first-taxable-period questions were all left open. The agreed next step is a follow-up next week with Janus 2026-06-09-finance lead Ann Greed and an EY FAS representative, with Mohamed reverting the same day or Monday morning to schedule it.

## Decisions

- [[start-uae-tax-work-with-free-zone-health-check]] — Start the UAE tax work with a practical free-zone health check
- [[ifrs-revenue-recognition-before-tax-position]] — Settle IFRS revenue recognition before taking a tax position

## Action items

- [ ] @bonaventure-wong Introduce Ann Greed to EY as Janus tax structuring lead
  - Why: Bonaventure ran the EY call as a scoping overview and said his 2026-06-09-finance lead would handle the detail. EY cannot progress the free-zone health check or revenue recognition without a Janus 2026-06-09-finance counterpart.
  - Definition of done: Introduction email sent to Mohamed Araji, Gianmaria Favaloro and Prashant Bedekar at EY with Ann Greed copied and named as lead on the tax structuring workstream.
  - Depends / related: Depends on Ann Greed picking up the workstream. Related to the EY follow-up session in the week of 30 March 2026.
  - Owner reasoning: First-person commitment by Bonaventure in the closing exchange of the call; he was also the only Janus participant, so no one else could make the introduction.
  - Parent task hint: Janus Digital UAE tax and entity structuring workstream
  - Dedupe search terms: Ann Greed, EY, tax structuring, introduction email
  - Evidence: bonaventure: I'll circulate an intro with Anne. She's taking the lead on this.
- [ ] @Mohamed Araji (EY) Schedule EY follow-up session with Janus 2026-06-09-finance for week of 30 March (due: 2026-03-30; raised by @mohamed-araji)
  - Why: The 27 March intro call covered background only. All substantive tax, transfer pricing and revenue recognition questions were deferred to a follow-up with Janus 2026-06-09-finance and EY FAS present.
  - Definition of done: EY proposes a date and attendee list for the follow-up session in the week of 30 March 2026 and Janus confirms it.
  - Depends / related: Owner is external (Mohamed Araji, EY). Depends on the Ann Greed introduction and EY FAS availability.
  - Owner reasoning: Explicit first-person commitment by Mohamed on behalf of EY at the close of the call, including the timing. assignee_slug is null because EY advisers are external and not on the Janus roster; the Janus-side dependency is Bonaventure's availability.
  - Parent task hint: Janus Digital UAE tax and entity structuring workstream
  - Dedupe search terms: EY follow-up, Mohamed Araji, tax structuring session, FAS
  - Evidence: Mohamed W Araji: We'll come back to you later today or on Monday morning for a meeting next week.
- [ ] @Prashant Bedekar and Gianmaria Favaloro (EY), directed by Mohamed Araji Bring an EY FAS representative into the Janus follow-up meeting (raised by @mohamed-araji; owner confidence: medium)
  - Why: EY stated that tax follows IFRS revenue recognition. The unresolved gross-versus-net question on the 30% savings delta needs the FAS team present for the follow-up to be productive.
  - Definition of done: A named EY FAS representative appears on the follow-up meeting invitation.
  - Depends / related: Owners are external EY staff (Prashant Bedekar, Gianmaria Favaloro). Sub-item of the EY follow-up scheduling task.
  - Owner reasoning: Direct delegation by Mohamed to Prashant and Gianmaria by name (Fireflies renders Gianmaria as Janma and FAS as FAST). Owners are external EY staff with no roster slug, so assignee_slug is null; on the Janus side this is tracked as a dependency of the follow-up meeting.
  - Parent task hint: Schedule EY follow-up session with Janus 2026-06-09-finance for week of 30 March
  - Dedupe search terms: EY FAS, IFRS revenue recognition, financial accounting advisory, follow-up attendee
  - Evidence: Mohamed W Araji: let's get somebody from the FAST team to to join that meeting because it will be very, very fruitful.

## 🎯 This week

- @bonaventure-wong Bring the Janus 2026-06-09-finance team into the EY conversation next week, either by EY visiting Janus or Janus visiting EY, so the detail can be worked rather than the overview. (raised by @mohamed-araji)
- @EY (Mohamed Araji) Read the Janus Digital company overview link Bonaventure sent shortly before the call so EY arrives at the follow-up with informed questions about the business model. (raised by @mohamed-araji)

## 🏔️ Long horizon

- Roll Janus Digital out into ten countries by the end of the year, mainly Asia and Europe, on a single templated entity and tax structure so each new market can be replicated rather than designed from scratch. (owner: @bonaventure-wong; horizon: year)
- Keep the UAE holding company as 100% owner of global IP outside Hong Kong, China and Macau and licence it down to market subsidiaries, rather than registering IP separately in each jurisdiction. (owner: @bonaventure-wong; horizon: quarter)
- Prepare the group for an IPO within five years, venue undecided; the per-market investor capital is being raised with that exit in view. (owner: @bonaventure-wong; horizon: year)
- Acquire the China business, currently a legally and financially separate sister company, at a later stage; the projections shown to investors and advisers need to position that acquisition. (owner: @bonaventure-wong; horizon: year)
- Transfer the single US-registered IP into the UAE structure before Janus enters the US market, which is not planned until much later; the transfer has both legal and tax consequences that need resolving first. (owner: @bonaventure-wong)

## Findings

- Janus Digital's global revenue is currently zero: client deployments are all at proof-of-concept stage and Bonaventure is deliberately delaying them until the delivery team is hired. (stated by @bonaventure-wong)
- UAE free-zone 0% corporate tax is not automatic. The conditions Mohamed Araji listed are: registration in a free zone, deriving qualifying income, transacting at arm's length, having audited financial statements, and demonstrable substance including adequate staffing, with double-hatting of officers possibly not counting towards substance. (stated by @mohamed-araji)
- Qualifying free zone person status must be satisfied from the first year of incorporation and the first tax return, in Gianmaria Favaloro's assessment; it cannot be retro-fitted later. (stated by @gianmaria-favaloro)
- Moving an IP registration to the UAE does not move the tax nexus: Mohamed Araji's view is that if the engineers who develop and maintain the IP sit elsewhere, the revenue will highly likely, if not certainly, be attributed back to the country where the IP was originally developed. Janus's R&D engineers are in the UAE, which supports the intended position. (stated by @mohamed-araji)
- Gianmaria Favaloro's opinion, explicitly offered as a view rather than a rule, is that holding several qualifying activities inside one free-zone entity is hard to sustain long term because costs are not cleanly allocated per activity and exempt income such as dividends mixes in, complicating the accounting and potentially undermining the qualifying status of the income; hence the suggestion to consider carving R&D and IP out of the holding company. (stated by @gianmaria-favaloro; confidence: medium)
- Janus's revenue model has two distinct components that EY flagged as needing separate IFRS and transfer-pricing treatment: a recurring SaaS recovery fee of roughly USD 15,000 per building per year, varying with the cost of electricity, and an outcome-based delta of 30% of client savings with no fee if there are no savings. (stated by @bonaventure-wong)
- Current group shape as described to EY: an ADGM holding company, an operating entity in DWTC with about 30 staff, market subsidiaries that handle delivery, support and account onboarding only, R&D, infrastructure, the AI model and the team behind it held globally in the UAE and shared by all markets, and each market running its own model, infrastructure and URL. Capital is raised market by market rather than globally, to limit dilution and to create levers for market entry. (stated by @bonaventure-wong)
- Janus has no auditor appointed. EY stated that a free-zone entity must submit audited financial statements, and separately that an assurance-side opinion on revenue recognition under IFRS is needed which the tax team cannot give. (stated by @mohamed-araji)
- Prashant Bedekar's view is that Janus can still choose its first taxable period because accounting has not started, and that the choice matters: incorporation-period costs and funds raised for operations create a year-one loss whose carry-forward treatment, and whether those costs are recharged to entities outside the UAE, each carry a tax trigger. (stated by @prashant-bedekar; confidence: medium)
- Janus has decoupled from China financially and legally and now operates as a separate entity, but retains two China clients as its own key accounts; delivery for those accounts will be subcontracted back to the sister company while the revenue is booked to Janus. (stated by @bonaventure-wong; confidence: medium)
- Centralising revenue into the UAE is on pause because the ADIA engagement involves a portfolio sitting in a country where Janus does not hold territorial rights. (stated by @bonaventure-wong; confidence: medium)
- Janus manages roughly 10,000 properties today, sitting on building management systems and IoT sensors behind a unified dashboard, optimising electricity and utilities in some cases and labour and predictive maintenance in others, running on AWS in each market. Bonaventure described the AI as physics-based rather than language- or number-based, and prop-tech as one business line of an agentic-AI-native company with 15 years of technology behind it. (stated by @bonaventure-wong)

## Open questions

- If client payments are collected through a UAE payment gateway, does that revenue count as UAE revenue, and how must contracts be structured so the local subsidiary actually serving the client is correctly attributed? (raised by @bonaventure-wong)
- How should revenue be booked between the ADGM holding company and the DWTC operating entity where the substance sits, so that the free-zone 0% position is maximised? (raised by @bonaventure-wong)
- If Janus executes its contingency plan and leaves the UAE while keeping the entity in place, what is the tax treatment and is any exemption available? (raised by @bonaventure-wong)
- Which first taxable period should Janus elect, and can it be moved so that incorporation-period costs and first-year losses are carried forward usefully? (raised by @prashant-bedekar)
- What licensing structure should carry the centrally held UAE IP down to roughly ten market subsidiaries that each have their own investors, and how should the licence fees be priced? (raised by @gianmaria-favaloro)
- How does raising capital market by market with different investors in each entity affect the transfer-pricing and recharge model, and how should revenue from the two retained China clients be booked when delivery is subcontracted to the separated sister company? (raised by @bonaventure-wong)
- Will Janus engage EY for this work, and if so on what scope and commercial terms? (raised by @bonaventure-wong)

## Blockers

- Client proof-of-concept deployments, and therefore all revenue, are being held back because the delivery team is not yet hired. (owner: @bonaventure-wong)
- Janus has no auditor, and audited financial statements are a stated condition of the free-zone 0% position as well as of the IPO preparation track. (owner: @bonaventure-wong)
- The corporate tax and transfer-pricing positions cannot be settled until EY's FAS team determines how Janus revenue is recognised under IFRS, in particular gross versus net on the 30% outcome delta.
- Centralising revenue into the UAE is paused because the ADIA portfolio sits in a country where Janus does not hold territorial rights. (blocks: [[adia]]; owner: @bonaventure-wong)

## Tool mentions

- [[ey]] — tax, transfer pricing and accounting advisory firm being scoped for the UAE structuring engagement
- [[aws]] — cloud platform the Janus SaaS product runs on in each market

## Topics

- uae-corporate-tax
- free-zone-qfzp
- transfer-pricing
- ip-licensing
- ifrs-revenue-recognition
- adgm-holding-structure
- ey-advisory-scoping
- multi-country-entity-rollout

## Related

- Vendor: [[ey]] — three EY UAE advisers led the tax, transfer pricing and accounting discussion
- Vendor: [[adgm]] — free zone hosting the holding company whose 0% position is being tested
- Vendor: [[dwtc]] — free zone hosting the operating entity with about 30 staff where the substance sits
- Vendor: [[aws]] — cloud platform per market for the SaaS product
- Vendor: [[adia]] — client engagement whose portfolio sits in a territory without Janus rights, pausing UAE revenue centralisation
- Vendor: [[keppel]] — named as the key account in Singapore, the group's largest market presence
- Person: [[ann-greed]] — Janus 2026-06-09-finance lead to be introduced to EY as owner of the tax structuring workstream
- Project: [[group-entity-restructuring]] — the holding/subsidiary and IP carve-out questions discussed belong to this workstream
- Project: [[capital-raising]] — per-market capital raising with separate investors was raised as a constraint on transfer pricing

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Mohamed W Araji: inferred from context; currently `mohamed-araji`. Inferred name verified in transcript.
- Gianmaria A Favaloro: inferred from context; currently `gianmaria-favaloro`. Inferred name verified in transcript.
- Prashant D Bedekar: inferred from context; currently `prashant-bedekar`. Inferred name verified in transcript.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KMHW9N3D7BZ85NFHECWKGP1P)
