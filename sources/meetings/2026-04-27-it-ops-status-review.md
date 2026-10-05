---
type: source
source_type: meeting
title: IT Ops Status Review
slug: 2026-04-27-it-ops-status-review
created: 2026-04-27
captured_by: bonaventure-wong
attendees: [bonaventure-wong, euclid-wong, andrey-timokhov, dxb-wework-cr01, jdg-cr01]
duration_min: 57
fireflies_id: 01KPMP9WBYBQGD407DVNHYGCJJ
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-28T08:19:27Z"
parser_version: 5
summary: "Weekly IT review between Bonaventure Wong (CEO) and the Dubai IT team (Euclid Wong, Andrey Timokhov)"
topics: [aws-migration, windows-licensing, email-signatures, offboarding, av-vendor, vendor-payment-cards, domain-registrar, it-scaling]
decisions: [self-host-email-signature-images, per-vendor-payment-cards, microsoft-licences-funded-through-lw-com]
action_items_count: 9
confidence_overall: high
original_title: IT  Meeting
meeting_qa_status: awaiting-curator
meeting_qa_at: 2026-10-05T01:55:05Z
meeting_qa_blocked_count: 2
meeting_qa_score: 0.83
meeting_qa_version: 1
meeting_qa_blocked_on: "other, topic_merge"
people_review: pending
---

# IT Ops Status Review

**Date:** 2026-04-27
**Attendees:** [[bonaventure-wong]], [[euclid-wong]], [[andrey-timokhov]], [[dxb-wework-cr01]], [[jdg-cr01]]
**Duration:** 57 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KPMP9WBYBQGD407DVNHYGCJJ)

---

## Summary

Weekly IT review between Bonaventure Wong (CEO) and the Dubai IT team (Euclid Wong, Andrey Timokhov). Euclid reported that AWS has opened extra technical support on the UAE data-retrieval case to move data back to the Singapore hub, with the local AWS partner working at no cost to Janus because it bills AWS directly; month-to-date AWS spend was over 7,600 USD as of the previous Friday against 11,000 USD last month, with roughly 3,000 USD of overrun traced to data synchronisation and further fluctuation expected until data integrity is settled. The Windows 11 Pro licence order is still stuck because Janus buys through reseller lw.com, which in turn goes through Microsoft-certified distributor Ingram whose automated workflow broke; that one order is blocking the Microsoft 365 licence request, and Bonaventure asked to close it out and then evaluate whether to keep the vendor. Andrey demonstrated a self-built email signature manager (Google Apps Script reading Google Workspace into a Google Sheet, with preview, current-signature inspection and manual overrides) and moved the signature images off Signature Hound onto the company website, so Bonaventure decided the Signature Hound account can be closed. Andrey also ran the first full offboarding under the new process for Jonathan, deleting the Google account after extracting the data and revoking every OAuth application authorisation including Slack. AVI-SPL visited the Dubai office as a candidate AV vendor (Cisco, Logitech, a Mango collaboration platform, room-booking door panels and worldwide laptop supply) and will send a proposal; Euclid pushed for per-room demo units and flagged that the table console needs wiring. Bonaventure closed by directing a move to one payment card per vendor via Finance, with IT to document each vendor's normal daily and monthly charge limits first, prompted by rising Claude charges he attributes to Michael Bruck's not-yet-approved OpenClaw usage.

## Decisions

- [[self-host-email-signature-images]] — Self-host email signature images and retire Signature Hound
- [[per-vendor-payment-cards]] — Issue one payment card per vendor to control subscription spend
- [[microsoft-licences-funded-through-lw-com]] — Fund Microsoft licences through lw.com rather than the Microsoft Store card

## Action items

- [ ] @andrey-timokhov Close out the stalled Windows 11 Pro licence order with lw.com and Ingram (due: 2026-05-01; raised by @bonaventure-wong)
  - Why: The Windows 11 Pro order is blocking the Microsoft 365 licence request; nothing else in the Microsoft licensing track can move until it clears. Bonaventure also wants it closed before the vendor is evaluated.
  - Definition of done: Windows 11 Pro licences issued and active, and the Microsoft 365 licence request submitted to lw.com.
  - Depends / related: Depends on lw.com (the reseller Janus pays) and Ingram Micro, the Microsoft-certified distributor whose automated workflow broke. Blocks the Microsoft 365 licence request.
  - Owner reasoning: Andrey reported the issue in the first person, owns the ticket and the vendor conversation ('I rejected them. Then I accepted them. So I just spoke with them'), and Bonaventure reinforced it with 'Let's get this solved'.
  - Parent task hint: Microsoft licensing for Dubai office
  - Related existing tasks: Windows 11 Pro licence procurement, Microsoft 365 licence request
  - Dedupe search terms: Windows 11 Pro licence, Ingram, lw.com, Microsoft 365 licences
  - Evidence: Andrey Timokhov: Once the Windows 11 licence is sorted they will request for Microsoft 365 life licences. Again this is one thing blocks the other.
- [ ] @andrey-timokhov Send Bonaventure the invoice for the ~3,400 USD Microsoft licence payment
  - Why: The licence payment sits on Bonaventure's personal card and needs an invoice for reconciliation and reimbursement.
  - Definition of done: Invoice for the ~3,400 USD Microsoft licence payment delivered to Bonaventure.
  - Depends / related: Depends on the supplier issuing the invoice. Related to the decision to fund Microsoft licences through lw.com and to the per-vendor payment card rollout.
  - Owner reasoning: First-person commitment by Andrey in the same breath as reporting the charge.
  - Parent task hint: Microsoft licensing for Dubai office
  - Related existing tasks: Microsoft licensing for Dubai office
  - Dedupe search terms: Microsoft licence invoice, 3400 USD, licence payment reimbursement
  - Evidence: Andrey Timokhov: Another payment this weekend for 3, $400. I will send you invoice when it's ready.
- [ ] @bonaventure-wong Bring a spare LG handset to the office for Andrey's mobile-device testing (due: 2026-04-28; raised by @andrey-timokhov)
  - Why: Google is restricting the Android emulator Andrey was using, so mobile testing needs a physical device.
  - Definition of done: Wiped LG Android handset handed to Andrey in the Dubai office.
  - Depends / related: Depends on Bonaventure wiping the device first. Related to mobile testing of email signatures and Workspace app access.
  - Owner reasoning: Andrey stated the need ('I still need a phone') and Bonaventure committed in the first person to supply the handset the next day.
  - Parent task hint: Mobile device testing setup
  - Related existing tasks: Mobile device testing setup
  - Dedupe search terms: LG phone, mobile device testing, Android handset
  - Evidence: Andrey Timokhov: Oh, I still need a phone, but meanwhile I found application Android.
- [ ] @andrey-timokhov Reconfirm Bonaventure's mobile number with EuroDNS for the five registered domains (due: 2026-04-28)
  - Why: The registrar requires re-verification of the mobile number used to confirm Janus identity and register five domains; without it the registrations are exposed.
  - Definition of done: Mobile number re-verified on EuroDNS and the five domain registrations confirmed valid.
  - Depends / related: Depends on Bonaventure attending with his phone. Related to the domain portfolio and to the key-person dependency on personal numbers for vendor verification.
  - Owner reasoning: Andrey holds the registrar account and drives the verification flow; Bonaventure only has to be present with the handset ('Okay, we'll do it tomorrow'). Joint session, executed by Andrey.
  - Parent task hint: Domain portfolio administration
  - Related existing tasks: Domain registration and registrar administration
  - Dedupe search terms: EuroDNS, domain verification, mobile number reconfirmation, five domains
  - Evidence: Andrey Timokhov: We confirmed our identity on Eurodns website using your number.
- [ ] @IT team (Euclid Wong / Andrey Timokhov) Document normal daily and monthly charge limits for every managed vendor (raised by @bonaventure-wong; owner confidence: low)
  - Why: Finance cannot issue per-vendor cards with meaningful caps until IT documents what each vendor normally charges and how often.
  - Definition of done: Vendor-by-vendor table of normal daily limit, monthly limit and billing frequency delivered to Finance.
  - Depends / related: Owner not named in the meeting — Bonaventure delegated to the IT team; Euclid Wong is the likely accountable lead. Feeds the per-vendor payment card decision and Ann Greed's card setup.
  - Owner reasoning: Bonaventure delegated to 'you guys' — the IT team collectively — without naming an individual. Euclid Wong is the IT/Operations lead and the likely accountable owner, with Andrey holding most of the vendor accounts; a human should confirm before this is assigned in Monday.
  - Parent task hint: Per-vendor payment card rollout
  - Related existing tasks: Vendor and subscription inventory, Per-vendor payment card rollout
  - Dedupe search terms: vendor charge limits, subscription inventory, daily and monthly limit, payment card limits
  - Evidence: Bonaventure Wong: So, so go through the, Go through the list again and trying to document that.
- [ ] @bonaventure-wong Have Ann Greed issue the per-vendor payment cards
  - Why: Implements the decision to replace the single shared card with one card per vendor so subscription spend stays inside budget.
  - Definition of done: Per-vendor cards issued by Finance with documented limits and subscriptions migrated onto them.
  - Depends / related: Blocked until IT documents each vendor's daily and monthly charge limits. Executed by Ann Greed in Finance.
  - Owner reasoning: First-person commitment by Bonaventure, who is also the decision owner for the per-vendor card model.
  - Parent task hint: Per-vendor payment card rollout
  - Related existing tasks: Per-vendor payment card rollout
  - Dedupe search terms: Ann Greed, per-vendor payment cards, Finance card issuance, subscription spend control
  - Evidence: Bonaventure Wong: I think what we're going to do with from Finance is create one card for every vendor.
- [ ] @bonaventure-wong Agree OpenClaw testing scope and end date with Michael Bruck
  - Why: OpenClaw is not an approved tool and is driving rising Claude charges with no agreed testing window or spend cap.
  - Definition of done: Billing account confirmed and an agreed OpenClaw testing end date or spend cap recorded.
  - Depends / related: Depends on Michael Bruck; related to the per-vendor payment card decision and to AI tool approval policy.
  - Owner reasoning: First-person commitment by Bonaventure; he is also the approver for unapproved tooling.
  - Related existing tasks: AI tool approval and spend control
  - Dedupe search terms: OpenClaw, Claude charges, Michael Bruck, tool approval
  - Evidence: Bonaventure Wong: And the main thing is how long is this testing? We can't go forever because charging us.
- [ ] @IT team (Euclid Wong) Check with Rosa Wu whether the Persechi-paid POC charges are recoverable by Janus (raised by @bonaventure-wong; owner confidence: low)
  - Why: Persechi paid for a POC that Bonaventure believes should be recharged to Janus; recovering it offsets current AWS spend.
  - Definition of done: Rosa confirms the POC amount Persechi paid and whether Janus can recover it.
  - Depends / related: Owner not named in the meeting — likely Euclid Wong. Depends on Rosa Wu and on Bonaventure locating the POC contract.
  - Owner reasoning: Bonaventure gave the instruction into the room while discussing AWS proof-of-concept costs with Euclid, without naming who should carry it; Euclid is the most likely addressee as the AWS cost owner, but attribution is not certain from the transcript.
  - Parent task hint: AWS migration cost tracking
  - Related existing tasks: AWS migration cost tracking
  - Dedupe search terms: Persechi, POC charges, Rosa Wu, cost recovery
  - Evidence: Bonaventure Wong: Yeah just cheque with Rosa and see.
- [ ] @bonaventure-wong Locate the Persechi POC contract
  - Why: The contract determines whether the POC charges Persechi paid are recoverable by Janus.
  - Definition of done: Persechi POC contract located and shared.
  - Depends / related: Paired with the check with Rosa Wu on the POC charges; feeds AWS cost tracking.
  - Owner reasoning: First-person commitment by Bonaventure, who is the one who remembers the arrangement.
  - Parent task hint: AWS migration cost tracking
  - Related existing tasks: AWS migration cost tracking
  - Dedupe search terms: Persechi contract, POC contract, cost recovery
  - Evidence: Bonaventure Wong: Yeah the contract should be somewhere I'll cheque on it.

## 🎯 This week

- @euclid-wong Land the AWS data-retrieval work with the newly assigned AWS technical staff and the local partner, then produce the full cost picture for the Singapore hub migration.
- @euclid-wong Chase the AVI-SPL proposal for conference-room AV and worldwide laptop supply, and press for demo units that Janus can test in each conference room.
- @IT team Watch the new self-hosted email signatures in live mail for bounced, blocked or missing images now that the rollout has reached part of the office. (raised by @bonaventure-wong)
- @bonaventure-wong Pick a few of Andrey's already-documented IT projects and turn them into trial workflows to see how the documented-project-to-workflow conversion looks in practice.

## 🏔️ Long horizon

- Roll out centralised IT management country by country, starting with markets in closer time zones before taking on the UK, to learn the operating model before absorbing the time-zone spread. (owner: @bonaventure-wong; horizon: quarter)
- Hire a head of IT to run the team and place infrastructure under a CTO, splitting the function into two divisions. (owner: @bonaventure-wong)
- Build a coverage map of which countries and cities Janus IT actually supports, so global expansion does not surface surprises. (owner: @euclid-wong; horizon: weeks)
- Complete the AWS migration of data back to the Singapore hub, with the compensation claim against AWS already carried in the budget. (owner: @euclid-wong; horizon: quarter)

## Findings

- AWS spend was over 7,600 USD as of the previous Friday against 11,000 USD the prior month, with roughly 3,000 USD of the overrun attributable to data synchronisation; further fluctuation is expected while data integrity is unresolved and the migration itself will add cost. (stated by @euclid-wong)
- AWS assigned additional technical staff to the UAE data-retrieval case, and the local AWS partner is working on the retrieval at no cost to Janus because it bills AWS directly. (stated by @euclid-wong)
- The Windows 11 Pro licence delay is caused by a broken automated workflow at Ingram, the Microsoft-certified distributor sitting behind reseller lw.com — Janus has no direct channel to Microsoft, and the stalled order blocks the Microsoft 365 licence request. (stated by @andrey-timokhov)
- Janus email-signature images were hot-linked from Signature Hound rather than embedded, so every recipient opening a Janus email pulled assets from a third-party host; they have now been re-uploaded to the company website. (stated by @andrey-timokhov)
- The new email signature manager is a Google Apps Script running on Janus's Google Workspace that pulls staff data into a Google Sheet, generates and previews signatures, shows each user's current signature, and allows manual field overrides — it was built in-house and rolled out to part of the office four days ago. (stated by @andrey-timokhov)
- Jonathan's offboarding was the first full run of the new process: the Google account was deleted rather than just suspended after the data was extracted, and every OAuth application authorisation granted through that Google account — including Slack — was revoked centrally from Google Workspace. (stated by @andrey-timokhov)
- AVI-SPL (US-headquartered, with Singapore and London offices) visited the Dubai office with a salesperson and an engineer, recorded requirements, carries Cisco, Logitech and other audio devices plus a Mango collaboration platform, proposed room-booking door panels, and offered worldwide laptop supply with model options already sent. (stated by @euclid-wong; confidence: medium)
- Andrey builds his IT projects with Claude Code and generates a Notion workspace for each one containing structure, decisions, issue tracker, backlog and configuration, so the work is already documented for handover. (stated by @andrey-timokhov)
- Subscription spend currently runs through a single payment card controlled only by a vendor merchant-name rule, which Bonaventure judged insufficient and a direct cause of payments creeping up. (stated by @bonaventure-wong)
- Vendor account verification depends on personal mobile numbers: Bonaventure's number was used to confirm Janus identity on EuroDNS and register five domains, while Euclid has lent his number for confirmation on other subscriptions. (stated by @euclid-wong; confidence: medium)

## Open questions

- Should Janus continue buying Microsoft licences through lw.com and Ingram after the current order is resolved? (raised by @bonaventure-wong)
- How long should the OpenClaw testing period run, and what spend cap applies while it is unapproved? (raised by @bonaventure-wong)

## Blockers

- The stalled Windows 11 Pro licence order at Ingram/lw.com blocks the Microsoft 365 licence request. (blocks: [[microsoft-365]]; owner: @andrey-timokhov)
- Andrey cannot run mobile-device testing because Google restricts the Android emulator he found and he has no physical handset yet. (owner: @bonaventure-wong)

## Tool mentions

- [[aws]] — data-retrieval case and migration cost to the Singapore hub
- [[ingram-micro]] — Microsoft-certified distributor whose broken workflow stalled the licence order
- [[lw-com]] — reseller Janus pays for Microsoft licences and will prepay for monthly supply
- [[microsoft-365]] — licences to be requested once the Windows 11 Pro order clears
- [[google-workspace]] — source of the signature manager's data and the control point for offboarding OAuth revocation
- [[signature-hound]] — external signature-image host being retired after images moved in-house
- [[avi-spl]] — AV vendor that visited the Dubai office; proposal and worldwide laptop supply pending
- [[eurodns]] — registrar where Janus identity was confirmed and five domains registered
- [[claude]] — rising charges under review, attributed to unapproved OpenClaw usage
- [[openclaw]] — unapproved tool driving the Claude charges, used by Michael Bruck
- [[slack]] — access cut off during Jonathan's offboarding via Google OAuth revocation
- [[notion]] — per-project workspace holding structure, decisions, issue tracker and backlog for IT projects
- [[claude-code]] — tool Andrey builds his IT projects with, generating the Notion documentation as a by-product

## Topics

- aws-migration
- windows-licensing
- email-signatures
- offboarding
- av-vendor
- vendor-payment-cards
- domain-registrar
- it-scaling

## Related

- Vendor: [[aws]] — data-retrieval case, cost overrun and compensation claim discussed at length
- Vendor: [[avi-spl]] — AV and laptop-supply vendor that visited the Dubai office; proposal pending
- Vendor: [[ingram-micro]] — distributor whose broken workflow is blocking the Windows licence
- Vendor: [[lw-com]] — Microsoft licence reseller Janus pays and plans to prepay monthly
- Vendor: [[eurodns]] — registrar requiring re-verification of the CEO's mobile number for five domains
- Vendor: [[signature-hound]] — signature-image host being retired
- Person: [[michael-bruck]] — runs the unapproved OpenClaw usage driving the Claude charges; Bonaventure will speak with him
- Person: [[ann-greed]] — Finance owner who will issue the per-vendor payment cards
- Person: [[rosa-wu]] — to be asked about the POC charges Persechi paid
- Person: [[jonathan]] — departing employee; first person run through the new offboarding process
- Vendor: [[persechi]] — paid for a proof of concept whose cost Bonaventure believes should come back to Janus

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KPMP9WBYBQGD407DVNHYGCJJ)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.83
- Rationale: The v5 digest and meeting note are high fidelity and the durable content (three decisions, the reseller-chain lesson, vendor/tool enrichments) is already correctly reflected in the vault, so no digest repair is needed. The rename to 'IT Ops Status Review' is well supported by the transcript's recurring weekly-review framing. Two concrete defects remain: the meeting frontmatter still lists two conference-room resource accounts as attendees (a known systemic issue already tracked elsewhere in the vault), and this meeting's Fireflies transcription of 'Persechi' likely duplicates the existing 'Persagy' vendor page under yet another misspelling variant.
- Transcript coverage: full
- Applied:
  - linked questions/should-fireflies-room-accounts-be-people-pages.md to sources/meetings/2026-04-27-it-ops-status-review.md
- Recommended knowledge updates:
  - enrich_existing: questions/should-fireflies-room-accounts-be-people-pages (0.85)
  - defer_review: vendors/persechi (0.55)
- Review required:
  - other: sources/meetings/2026-04-27-it-ops-status-review.md (frontmatter attendees) - Drop dxb-wework-cr01 and jdg-cr01 from the attendees list — both are Dubai conference-room resource-calendar accounts, not people. Confirmed by the digest's own attendees_resolved block ('not a person — do not create a person page') and consistent with the vault's existing open question questions/should-fireflies-room-accounts-be-people-pages.md. Do not create person pages for either slug; both already exist as low-confidence stubs from prior meetings and should stay that way pending the broader room-account cleanup tracked by that question.
  - topic_merge: vendors/persechi.md vs vendors/persagy.md - Confirm whether 'Persechi' (this meeting's spelling, POC cost-recovery claim) and 'Persagy' (the established acquired-China-platform vendor page, already linked from projects/persegi-transition.md with documented Persegi/Persige/Persiggy transcription variants) are the same entity. If confirmed, merge the POC/cost-recovery finding into vendors/persagy.md and archive or redirect vendors/persechi.md.

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- DXB Wework-8-CR01 (5) [Ideahub]: not confirmed by the transcript (inferred surname 'wework 8' is never said in the transcript); candidates: `dxb-wework-cr01`, `dxb-wework-cr02-ideahub`, `jdg-cr03`.
