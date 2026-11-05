---
type: source
source_type: meeting
title: Janus Digital Transition and Singapore Trip Sync
slug: 2025-12-08-janus-digital-transition-singapore-sync
created: 2025-12-08
captured_by: bonaventure-wong
attendees: [Euclid Wong, Michael Bruck, Rosa Wu, SLK, michael-bruck, euclid-wong, rosa-wu, sue-lynn]
duration_min: 49
fireflies_id: 01KBY8NGV3A193NY8V4HYXT6RC
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-15T13:35:13Z"
parser_version: 5
summary: "Michael Bruck, Euclid Wong, Rosa Wu and a fourth participant labelled only 'SLK' (addressed in the room as 'Sue') used this call to line up the Singapore week and to move the P-to-J transition forward"
topics: [aws-root-transfer, p-to-j-transition, document-translation, keppel-partnership, singapore-office, executive-hiring, governance-structure, singapore-trip]
decisions: [aws-ownership-transfer-via-role-based-root, separate-operating-and-holding-company-governance, stanley-wang-owns-holding-company-and-dr-jiang-track, singapore-office-lease-16-desks-upgrading-to-18]
action_items_count: 8
confidence_overall: medium
original_title: Janus Digital Group Meeting
people_review: pending
related: [p-to-j-transition]
---

# Janus Digital Transition and Singapore Trip Sync

**Date:** 2025-12-08
**Attendees:** [[SLK]], [[michael-bruck]], [[euclid-wong]], [[rosa-wu]], [[sue-lynn]]
**Duration:** 49 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KBY8NGV3A193NY8V4HYXT6RC)

---

> [!warning] Speaker attribution caveat — added 2026-09-15
> The Fireflies label **`SLK` covers two different people in this recording.**
> A second, independent parse of the duplicate recording of this same session
> (`01KBEYSMZZ9MBBYD1YKDVBTJSA`, Euclid's notetaker) found that `SLK` is
> **Sue K (`suek@janusd.com`) from ~06:19 to ~23:47** — she refers to Bonaventure
> in the third person — and **Bonaventure Wong from ~24:03 onward**: he addresses
> Sue by name, states he is not yet officially on board as CEO, and is the one
> flying to Beijing on 25 Dec. Cause: he joined on a visitor account rather than
> his Janus identity ("you're a visitor now... you're not using the gen id").
>
> This page's digest resolved `SLK` to [[sue-lynn]] for the whole meeting, so any
> accountability attributed to her in the second half — including the lease
> signature with Basim and the Tuesday legal/payments session — **may actually be
> Bonaventure's.** Confirm before acting on those items, and fix the speaker
> labels in Fireflies so a reparse can resolve this cleanly.

## Summary

Michael Bruck, Euclid Wong, Rosa Wu and a fourth participant labelled only 'SLK' (addressed in the room as 'Sue') used this call to line up the Singapore week and to move the P-to-J transition forward. Michael explained that handing over AWS is not a credential handover but a create-new-root / revoke-old-root procedure that AWS recommends doing with both parties physically together; because Euclid has no laptop the transfer was pushed out, possibly to a Dubai visit after the Beijing trip. Rosa raised translating the Chinese R&D transition documents, and the group concluded AI can summarise but cannot be trusted for full long-document translation: a few pages at a time plus human proofreading, with Euclid arguing Chinese-built models such as DeepSeek beat Western LLMs on Chinese-to-Chinese work. On structure, Michael stated he is not yet formally on board as CEO so he cannot issue offers or inject capital yet, allocated Stanley Wang to own the Dr. Jiang and holding-company track so Rosa can stay operational, and insisted the operating company and the holding company be kept separate for governance. Operationally he confirmed approval to lease a 16-desk Singapore office upgrading to 18 desks in March, with 32 visa allocations that must be used or headcount is lost, and reported the CFO search in final discussions with two candidates and the CTO search with three, while CMO has not started. The Wednesday 09:30 transition and AI session was pulled forward from Thursday afternoon, and the Wednesday 15:00 Keppel meeting was confirmed as investment-department level rather than chairman level, with Rosa outlining Keppel's buy-improve-operate-sell model as the opening for a long-term technology partnership. Left unresolved: which documents Dr. Jiang is actually being asked to sign, and which AI models Janus should standardise on for Chinese-language material.

## Decisions

- [[aws-ownership-transfer-via-role-based-root]] — Transfer AWS ownership by creating a new role-based root, not by handing over credentials
- [[separate-operating-and-holding-company-governance]] — Keep the operating company and the holding company separate
- [[stanley-wang-owns-holding-company-and-dr-jiang-track]] — Stanley Wang owns the Dr. Jiang and holding-company track
- [[singapore-office-lease-16-desks-upgrading-to-18]] — Lease the 16-desk Singapore office and upgrade to 18 desks in March

## Action items

- [ ] @michael-bruck Send the latest Singapore business plan to Sue Lynn (due: 2025-12-08; raised by @sue-lynn)
  - Why: SLK asked for the latest Singapore business plan and said she never received the earlier send.
  - Definition of done: Current Singapore business plan PDF delivered to SLK and receipt confirmed.
  - Depends / related: Depends on the latest approved Singapore business plan; relates to the Janus Digital Singapore workstream.
  - Owner reasoning: Direct request to Michael, who immediately committed first-person: 'I thought I did let me do it again.'
  - Parent task hint: janus-digital-singapore
  - Related existing tasks: Janus Digital Singapore
  - Dedupe search terms: Singapore business plan, business plan PDF, Sue Lynn
  - Evidence: SLK: Can you send me the latest version of the business plan?
- [ ] @sue-lynn Get Basim to sign the 16-desk Singapore office lease (raised by @michael-bruck; owner confidence: medium)
  - Why: Approval for the 16-to-18 desk Singapore office is granted; the lease now needs signature so payment can follow.
  - Definition of done: Lease signed by Basim and countersigned, covering 16 desks now and 18 from March.
  - Depends / related: Depends on Basim and on Michael's payment; related to the Singapore visa allocation and hiring plan.
  - Owner reasoning: Direct delegation by Michael to the speaker labelled SLK, who acknowledged and confirmed Basim knows which unit. Confidence is medium only because the Fireflies speaker label is initials rather than a full name.
  - Parent task hint: janus-digital-singapore
  - Related existing tasks: Janus Digital Singapore office setup
  - Dedupe search terms: Basim, Singapore office lease, 16 desks, 18 desks
  - Evidence: Michael Bruck: Can you make sure that you talk to Basim to sign the Get the lease and just sign it?
- [ ] @michael-bruck Release payment for the Singapore office lease (due: 2025-12-09)
  - Why: Payment is the second half of securing the approved 16-desk Singapore office.
  - Definition of done: Deposit/lease payment issued and confirmed received.
  - Depends / related: Depends on the signed lease and on a working payment account; Michael reported issues with the normal accounts.
  - Owner reasoning: First-person commitment by Michael in the same exchange where he instructed SLK to get the lease signed.
  - Parent task hint: janus-digital-singapore
  - Related existing tasks: Janus Digital Singapore office setup
  - Dedupe search terms: lease payment, Singapore office deposit, Basim
  - Evidence: Michael Bruck: Yeah, I'll make payment out tomorrow, it works.
- [ ] @michael-bruck Clarify with Stanley which documents Dr. Jiang must sign (raised by @rosa-wu)
  - Why: Dr. Jiang was asked to sign documents he has never received; the package is still being negotiated.
  - Definition of done: Signature package scope and timing communicated to Dr. Jiang through Stanley.
  - Depends / related: Depends on Stanley Wang and on the holding-company negotiation; relates to the P-to-J transition.
  - Owner reasoning: Rosa surfaced Dr. Jiang's question; Michael claimed it first-person ('just leave that to me') and named Stanley as the channel.
  - Parent task hint: p-to-j-transition
  - Related existing tasks: P to J Transition
  - Dedupe search terms: Dr. Jiang, Stanley Wang, signature package, holding company documents
  - Evidence: Rosa Wu: Dr. John said, and he ever received anything so he wants to know what kind of document he came to sign.
- [ ] @michael-bruck Write up the China transition trip plan after the transition-team call (due: 2025-12-09)
  - Why: Site sequencing for the China trip was discussed but not settled; Michael arrives in Beijing on 25 December.
  - Definition of done: Written trip and transition plan shared with Rosa and Euclid.
  - Depends / related: Depends on the transition-team call and on Dr. Jiang's visa plan; relates to the China R&D team.
  - Owner reasoning: First-person commitment by Michael, made in response to Rosa's proposal to focus on Beijing first and expand to other sites later.
  - Parent task hint: p-to-j-transition
  - Related existing tasks: P to J Transition, China RD Team
  - Dedupe search terms: Beijing trip plan, China transition, Dr. Jiang, R&D offices
  - Evidence: Rosa Wu: Oh well, let's just focus in Beijing and after Dr. Jill has a great visa plan.
- [ ] @rosa-wu Produce English versions of the Chinese R&D transition documents (owner confidence: medium)
  - Why: Chinese R&D transition documents must be delivered in English; AI alone cannot be trusted for full-length accurate translation.
  - Definition of done: English document set produced in page-level chunks with human proofreading, charts and graphs included.
  - Depends / related: Depends on selecting a translation tool and on Michael's walkthrough; relates to the China R&D team handover.
  - Owner reasoning: Rosa raised the need first-person and offered to present the R&D documents; Michael offered to show her how, so she owns the work but the method is not settled.
  - Parent task hint: p-to-j-transition
  - Related existing tasks: P to J Transition, China RD Team
  - Dedupe search terms: R&D documents, Chinese to English translation, transition documentation, charts and graphs
  - Evidence: Rosa Wu: So maybe we just want to try and translate the Contents. But I need the tool.
- [ ] @michael-bruck Execute the AWS root account handover in person with Euclid (raised by @euclid-wong)
  - Why: AWS root access sits with Michael personally; losing or mishandling it would mean losing the service.
  - Definition of done: New role-based root authorised, old root removed, no service interruption.
  - Depends / related: Blocked on Euclid having a laptop; AWS recommends performing it with both parties physically co-located. Candidate window: the Dubai visit after the Beijing trip.
  - Owner reasoning: Euclid asked whether AWS is transferable; Michael described the procedure, holds the root account today, and committed to doing it together when they meet.
  - Parent task hint: p-to-j-transition
  - Related existing tasks: P to J Transition
  - Dedupe search terms: AWS root account, role-based root, account handover, password management
  - Evidence: Michael Bruck: if you lose that roots account access you've lost the service, It's, it's a master key to everything.
- [ ] @theresa-wong Register Janus for the Emirates corporate business account (raised by @michael-bruck; owner confidence: low)
  - Why: Emirates gives businesses corporate points on top of the traveller's own miles; HR surfaced it as a way to upgrade staff travel at no extra cost.
  - Definition of done: Emirates business account registered and used for staff bookings.
  - Depends / related: Owner inferred from a garbled passage naming Theresa; confirm before assigning. Relates to the year-end company policy work.
  - Owner reasoning: Michael named Theresa as the person who will be in charge of registration and bookings, but the transcript is garbled at that point and Theresa was not on the call to accept it. Confirm with her before treating this as assigned.
  - Parent task hint: company travel and expense policy
  - Related existing tasks: Company travel policy
  - Dedupe search terms: Emirates business account, corporate points, travel booking, Theresa
  - Evidence: Michael Bruck: Emirates, has their own business account. So as a business, we can get points equal to the personal.

## 🎯 This week

- @michael-bruck Move the Michael / Euclid / Rosa transition and AI working session from Thursday afternoon to Wednesday 09:30 Singapore time so there is room for follow-ups.
- @michael-bruck Use the Wednesday session to show Euclid and Rosa how to capture and record all the Beijing transition meetings so the recordings can generate the handover documentation.
- @michael-bruck Clear all outstanding legal and payment items in one pass during Tuesday's session with SLK once he reaches the hotel.
- @michael-bruck Brief the transition team on the China trip and transition strategy before speaking to Dr. Jiang, and test whether the transition team is adequately resourced.
- @michael-bruck Complete formal CEO onboarding this week, which is what unlocks the capital injection and the ability to issue offers and shares.
- @rosa-wu Hold the confirmed Wednesday 15:00 Keppel meeting with the investment department; Euclid and others may join, and the commercial model is to be discussed collectively afterwards over dinner. (raised by @michael-bruck)

## 🏔️ Long horizon

- Position Janus as the technology partner to real-asset owners such as Keppel, going to market with partners rather than alone, to build long-term recurring revenue while limiting Janus's own risk exposure. (owner: @michael-bruck; horizon: quarter)
- Stand up the Singapore office as a real base: 16 desks now, 18 from March, 32 visa allocations to consume, with Rosa and Euclid encouraged to relocate and HR preparing the support. (owner: @michael-bruck; horizon: quarter)
- Run the China transition Beijing-first: Michael arrives 25 December to get Dr. Jiang on board, with other R&D sites visited only after Dr. Jiang's visa plan, so Michael's ongoing travel into China stays limited. (owner: @michael-bruck; horizon: weeks)
- Put company policies, including the travel policy, formally in place by the end of the year. (owner: @michael-bruck; horizon: weeks)
- Hold back the Hong Kong meeting with the chairman until the supporting report is finished and the conversation is properly prepared. (owner: @michael-bruck)

## Findings

- AWS ownership cannot be handed over as a login: the documented path is to create and authorise a new root account, then remove the previous root. The root account is the master key, losing access means losing the service, and AWS recommends performing the switch with both parties physically co-located. (stated by @michael-bruck)
- AI cannot be trusted with full-length accurate translation of the Chinese transition documents: context-length limits mean working a few pages at a time, and a human still has to proofread. AI is adequate only where a summary or explanation is wanted. (stated by @michael-bruck)
- Model choice should follow the language and document type: Euclid reports Chinese-built models outperform Western LLMs on Chinese-to-Chinese work, with DeepSeek widely used in China, while Michael rates Gemini and Claude highly for text. Different documents have different 'DNA', technical versus business, and suit different models. (stated by @euclid-wong; confidence: medium)
- The new Singapore office comes with 16 desks (18 from March) and 32 visa allocations, and unallocated visa quota is lost: if the allocation is not used, Janus will not be able to bring people in. (stated by @michael-bruck; confidence: medium)
- Executive search status: the CFO search is in final discussions with two candidates, the CTO search with three, a head of training has just been appointed, and the CMO search has not started. (stated by @michael-bruck; confidence: medium)
- Current travel policy is economy unless the flight is 8+ hours, and Singapore to Dubai at about 7 hours 20 minutes falls just under the threshold; Michael said Janus will pay for the upgrade rather than leave it uncovered. (stated by @michael-bruck; confidence: medium)
- Emirates operates a business account that accrues corporate points in parallel with the traveller's personal miles, which HR surfaced as a way to fund business-class upgrades for staff. (stated by @michael-bruck; confidence: medium)
- Keppel's investment counterpart controls real estate plus power plants and other infrastructure, and their model is to buy assets from other owners, refurbish and operate them for around ten years, then sell, so they are actively looking for a business model that embeds new technology to raise building value. (stated by @rosa-wu)
- Internal 2026-06-09-finance-payroll-budget-control-cayman-treasury tooling is unreliable: Michael reported problems with the normal payment accounts and said the expense reporting system does not work, offering to reimburse team spending personally. (stated by @michael-bruck; confidence: low)

## Open questions

- Which documents is Dr. Jiang actually being asked to sign, and when will the package reach him? (raised by @rosa-wu)
- Which AI models should Janus standardise on for Chinese-language transition material? (raised by @michael-bruck)
- Who is the participant that Fireflies labelled only 'SLK', and can that identity be confirmed before tasks are assigned from this meeting? (raised by @euclid-wong)

## Blockers

- The AWS root handover cannot proceed because Euclid has no computer set up, and it is not something to attempt on a mobile device, so the transfer is pushed to a later in-person window such as the Dubai visit after the Beijing trip. (blocks: [[p-to-j-transition]]; owner: @euclid-wong)
- Michael cannot issue employment offers or inject capital until he is formally on board as CEO, which he hopes will complete this week. (blocks: [[janus-digital-singapore]]; owner: @michael-bruck)
- Rosa cannot start translating the Chinese R&D documents because she has no tool that handles documents containing charts and graphs. (blocks: [[china-rd-team]]; owner: @rosa-wu)

## Tool mentions

- [[aws]] — root account ownership being transferred from Michael to Janus
- [[gemini]] — rated strong for text work by Michael
- [[claude]] — rated strong for text work by Michael
- [[deepseek]] — named as widely used in China for Chinese-language work
- [[alibaba]] — the Chinese model Euclid was asked about for Chinese-language documents
- [[emirates]] — business account for corporate travel points

## Topics

- aws-root-transfer
- p-to-j-transition
- document-translation
- keppel-partnership
- singapore-office
- executive-hiring
- governance-structure
- singapore-trip

## Related

- Project: [[p-to-j-transition]] — the transition between the two companies is the main subject of the meeting
- Project: [[janus-digital-singapore]] — office lease, visa allocation, hiring and the Singapore week discussed at length
- Project: [[china-rd-team]] — R&D transition documents and Beijing site visits discussed
- Project: [[keppel-key-account]] — Wednesday Keppel meeting and partnership model discussed
- Vendor: [[keppel]] — investment-department meeting confirmed and their asset business model explained
- Vendor: [[aws]] — root account transfer procedure discussed in detail
- Vendor: [[deepseek]] — named as a widely used Chinese model for translation work
- Vendor: [[emirates]] — corporate business account for travel points
- Person: [[bonaventure-wong]] — expected to arrive and to set the Thursday all-hands; booked the Tuesday dinner
- Person: [[stanley-wang]] — allocated to own the Dr. Jiang and holding-company track
- Person: [[dr-jiang]] — Chinese counterpart whose document signature and onboarding gate the transition
- Person: [[theresa-wong]] — named to own Emirates business-account registration and bookings; absent from this meeting
- Person: [[joyce-woo]] — hosting dinners and joining the Friday meetings in Singapore
- Person: [[hamad]] — travelling to Singapore and relayed the chairman's request to meet in Hong Kong
- Person: [[basim]] — counterparty who must sign the Singapore office lease

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KBY8NGV3A193NY8V4HYXT6RC)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `sue-lynn` is on the page, but Fireflies does not list them as a speaker.
