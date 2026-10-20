---
type: source
source_type: meeting
title: Dubai IT M365 Licensing and Budget Review
slug: 2026-06-09-it-meeting
created: 2026-06-09
captured_by: bonaventure-wong
attendees: [bonaventure-wong, unidentified-jdg-cr01, unidentified-andrey, euclid-wong, dhyey-m]
duration_min: 23
fireflies_id: 01KT0VV5TZCGHQ53Q37FGK8MQA
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-02T03:07:11Z"
parser_version: 5
summary: "Monthly IT operations review between Bonaventure Wong and the Dubai IT team covering the Microsoft 365 renewal, the IT budget model, hardware procurement and subscription costs"
topics: [m365-licensing, it-budget-model, hardware-procurement, device-management, subscription-review, security-perimeter, fireflies-reliability, onboarding]
decisions: [m365-renewal-approved-by-finance-not-ceo, it-budget-built-from-per-seat-cost-and-headcount, retail-laptops-with-spare-over-enterprise-warranty]
action_items_count: 5
confidence_overall: medium
original_title: IT Meeting
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-jdg-cr01, unidentified-andrey]
people_binding_sha: db6866da349014b7
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_blocked_count: 1
meeting_qa_score: 0.84
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: ambiguous_source
meeting_qa_version: 1
reparse_requested: people-labels
digest_body_sha: 289d14ba94899761
---

# Dubai IT M365 Licensing and Budget Review

**Date:** 2026-06-09
**Attendees:** [[bonaventure-wong]], Unidentified speaker (unconfirmed: Jdg Cr01 Dxb Office), Unidentified speaker (unconfirmed: Andrey), [[euclid-wong]], [[dhyey-m]]
**Duration:** 23 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KT0VV5TZCGHQ53Q37FGK8MQA)

---

## Summary

Monthly IT operations review between Bonaventure Wong and the Dubai IT team covering the Microsoft 365 renewal, the IT budget model, hardware procurement and subscription costs. The M365 invoice (2,385 per month for 30 licences, currency not stated in the transcript) is stuck unpaid in Finance while the licences expire on Monday 2026-06-15; Bonaventure routed approval to Ann Greed in Finance rather than to himself and told IT to reconcile the invoice against the budget before paying. He rejected the IT team's silo budget and specified the structure he wants: a per-seat unit-cost sheet, a headcount sheet sourced from HR and each department that drives the monthly total, and shared office infrastructure kept separate. On hardware, the standard laptop model is now about 50% more expensive (quoted at 6000, currency not stated) on CPU and memory inflation, the ASUS Singapore quote is two months old, and the team settled on retail-grade units plus a spare rather than paying for enterprise next-business-day warranty, while still sourcing a contingency vendor. Operational items covered Matthew's onboarding (smooth apart from separate computer and Google passwords), an Apple device-management profile that still needs a spare MacBook to test on, a VAT reclaim to raise with Finance, and a subscription review of 1Password and Fireflies, which has been looping on sign-in for months and briefly lost a colleague's files. Server and cloud hosting for engineering, training, AI sandboxes and the website were left unresolved and deferred to the incoming CTO and a separate budget session.

## Decisions

- [[m365-renewal-approved-by-finance-not-ceo]] — Finance approves the recurring M365 invoice, not the CEO
- [[it-budget-built-from-per-seat-cost-and-headcount]] — IT budget rebuilt as per-seat cost driven by headcount
- [[retail-laptops-with-spare-over-enterprise-warranty]] — Buy retail laptops with a spare instead of enterprise warranty cover

## Action items

- [ ] @IT team (Dubai office) Get Finance approval and pay the monthly M365 invoice before expiry (due: 2026-06-12; raised by @bonaventure-wong; owner confidence: medium)
  - Why: The recurring M365 invoice stalled in Finance with no named approver while the 30 licences expire on Monday 2026-06-15. Bonaventure moved approval to Ann Greed in Finance rather than the CEO.
  - Definition of done: Ann Greed has approved the invoice against the budget line and the renewal is paid, with licences confirmed active past 2026-06-15.
  - Depends / related: Depends on Ann Greed (Finance approval), the Finance invoice process, and the IT budget being reconciled with actual spend. Related to the IT budget rebuild task.
  - Owner reasoning: Direct delegation from Bonaventure to the IT side of the call, but the IT voice is carried by the shared meeting-room account 'jdg-cr01 DXB Office', which Fireflies lists twice, so the individual owner cannot be named from the transcript.
  - Parent task hint: IT subscriptions and licence management
  - Related existing tasks: M365 monthly licence renewal
  - Dedupe search terms: m365, microsoft 365, licence renewal, invoice approval, ann greed
  - Evidence: jdg-cr01 DXB Office: To pay this week because our licences expire on next Monday.
- [ ] @IT team (Dubai office) Confirm the VAT reclaim process for IT spend with Finance (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Bonaventure flagged that VAT on IT spend should be recoverable, which changes the net cost assumptions in the IT budget and hardware procurement plan.
  - Definition of done: Finance has confirmed whether and how VAT on IT purchases is reclaimed, and IT has updated the budget to net-of-VAT figures.
  - Depends / related: Depends on Ann Greed and Finance tax treatment. Related to the IT budget rebuild and laptop procurement tasks.
  - Owner reasoning: Bonaventure delegated it to 'you guys', meaning the IT side of the call; the individual cannot be named because the IT voice sits behind a shared room account.
  - Parent task hint: IT budget 2026
  - Dedupe search terms: vat, vat reclaim, ann greed, it budget, hardware spend
  - Evidence: Bonaventure Wong: one of the thing you guys need to talk to is an about the VAT we should get that money back
- [ ] @IT team (Dubai office) Source alternative laptop vendors and models as a procurement contingency (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The standard laptop model is around 50% more expensive than forecast on CPU and memory inflation, the ASUS Singapore quote is two months old, and two new hires need machines. A single supplier is a delivery risk.
  - Definition of done: At least one alternative supplier and model is quoted for Dubai and UK supply, with stock availability confirmed.
  - Depends / related: Depends on ASUS Singapore, Dell and UK warranty coverage. Related to the IT budget rebuild and the retail-versus-enterprise laptop decision.
  - Owner reasoning: Bonaventure asked the IT side to build the contingency and the IT voice confirmed they were still checking around; the individual owner is hidden behind the shared room account.
  - Parent task hint: Hardware procurement 2026
  - Related existing tasks: Laptop procurement for new hires
  - Dedupe search terms: laptop, asus, dell, vendor quote, hardware procurement
  - Evidence: Bonaventure Wong: just let's have contingency plan with regards to laptops just in case they're out of stock price goes up.
- [ ] @IT team (Dubai office) Rebuild the IT budget as per-seat cost driven by headcount (raised by @bonaventure-wong; owner confidence: medium)
  - Why: IT could only calculate a cost per seat because growth plans were not shared, so the budget was built as a silo and does not track actual hiring. Bonaventure specified the three-layer structure he wants.
  - Definition of done: Budget workbook with a per-seat cost sheet, a headcount-driven monthly sheet agreed with HR and the departments, and shared infrastructure costed separately.
  - Depends / related: Depends on HR headcount data, departmental growth plans and Ann Greed in Finance. Related to the M365 approval and VAT tasks and to the follow-up budget session.
  - Owner reasoning: Bonaventure gave the structure directly to the IT presenters, who confirmed they had started the budget the previous week; the named individual is not recoverable from the shared room label.
  - Parent task hint: IT budget 2026
  - Related existing tasks: IT budget 2026
  - Dedupe search terms: it budget, cost per seat, headcount, budget model, onboarding cost
  - Evidence: Bonaventure Wong: These are your per person so when your budget comes with link syncs up with HR and every department's headcount it's easy to calculate.
- [ ] @IT team (profile built by 'Dave') Test the Apple MDM profile and certificate on a spare MacBook (owner confidence: low)
  - Why: An Apple device management profile and certificate have been built but never tested, so company MacBooks remain unmanaged while the team is trying to tighten the security perimeter.
  - Definition of done: Profile and certificate installed and verified on a spare MacBook, with enrolment confirmed and the result reported back.
  - Depends / related: Depends on finding a spare MacBook in the Dubai office and on 'Dave' who built the profile. Bonaventure noted the spare machine in the office may already have been taken by Michael Bruck.
  - Owner reasoning: The profile was built by someone referred to only as 'Dave' and the testing was raised by the shared room account; there was no first-person commitment or named delegation, so the owner is the IT team rather than a verified individual.
  - Parent task hint: Apple device management (MDM) rollout
  - Related existing tasks: Apple device management rollout
  - Dedupe search terms: apple, mdm, macbook, device management, certificate profile
  - Evidence: jdg-cr01 DXB Office: Dave is working on creating a device management for Apple devices for Apple MacBooks

## 🎯 This week

- @bonaventure-wong Hold a separate session with the IT team on the overall budget, covering timing and alignment with the other departments rather than the single M365 line.
- @IT team (Dubai office) Review whether 1Password is justified across the company given single sign-on already covers most services, and price cheaper password-manager options for the seats that still need one. (raised by @bonaventure-wong)
- @IT team with Michael Bruck Work out whether the Fireflies problems can be debugged or whether an alternative transcription tool should be evaluated. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Server infrastructure for the engineering team is anticipated from August onwards, with scope and specification driven by the incoming CTO once he joins. (owner: @bonaventure-wong; horizon: quarter)
- Decide the hosting split between owned servers and cloud for training delivery, the AI sandboxes (discussed as cloud in Singapore) and the company website, which currently has no agreed owner between IT and Marketing. (horizon: quarter)
- Tighten the security perimeter so Google services are reachable only from managed company machines and onboarding no longer issues separate Google credentials. (horizon: quarter)
- Streamline recurring IT procurement and renewals so routine monthly payments no longer require everyone's involvement. (horizon: quarter)

## Findings

- Microsoft 365 costs 2,385 per month for 30 licences, described by IT as the regular monthly payment. The currency was not stated in the transcript. (confidence: medium)
- The standard laptop model the company buys is now about 50% more expensive than the previous forecast, quoted at 6000 (currency not stated), driven by CPU and memory prices on the 22GB memory configuration. (confidence: medium)
- The IT team reported that rising laptop prices are a global trend rather than ASUS-specific, so switching vendors is unlikely to recover the increase. (confidence: medium)
- The ASUS Singapore vendor quote is two months old and the vendor's recommendation was to buy now because further increases are expected. (confidence: medium)
- The business-grade enterprise laptop with a three-year next-business-day warranty costs materially more than the retail equivalent, which IT noted is cheap enough to hold as a spare. The exact figures discussed were garbled in the transcript. (confidence: low)
- Matthew's onboarding went smoothly with no follow-up queries after the induction; the only friction was having separate passwords for the computer and for Google. (confidence: medium)
- All company systems currently use the same password for a given user, and single sign-on already covers Slack, Monday.com and Fireflies, so the need for a paid password manager is limited to admin accounts. (confidence: medium)
- Fireflies has been unreliable for the past couple of months: sign-in loops in the app, and on one occasion files disappeared and were only restored several hours after a complaint was raised by a colleague referred to as 'Jihad'. (confidence: medium)
- IT built its budget in isolation and could only calculate a cost per seat because it had no visibility of the company's growth plans, which is why budget and actual spend are out of sync. (stated by @bonaventure-wong)
- Two hires are coming, a CLO and a training person, which triggered the hardware availability and pricing check. (confidence: medium)
- Warranty coverage on the laptops under consideration is better in the UK than in the other markets discussed, which matters for the UK entity's hardware sourcing. (confidence: low)

## Open questions

- Who is the second person speaking under the shared 'jdg-cr01 DXB Office' Fireflies label in Dubai IT meetings?
- Should training delivery, the AI sandboxes and the company website run on owned servers or in the cloud, and which department owns each? (raised by @bonaventure-wong)
- Is 1Password justified across the company given single sign-on already covers most services, or should it be restricted to admin accounts or replaced with a cheaper manager? (raised by @bonaventure-wong)
- Do we keep Fireflies given the sign-in failures and file loss, or move to an alternative such as Whisper? (raised by @bonaventure-wong)

## Blockers

- The Microsoft 365 invoice is stuck unpaid in the 2026-06-09-finance system with no confirmed approver, while the 30 licences expire on Monday 2026-06-15. Approval was assigned to Ann Greed in Finance during this meeting. (owner: @ann-greed)
- Testing the Apple device management profile is waiting on a spare MacBook; the machine that was sitting in the office may already have been taken by Michael Bruck.

## Tool mentions

- [[microsoft-365]] — monthly licence renewal for 30 seats, invoice stuck in Finance
- [[asus]] — incumbent laptop supplier via Singapore, quote two months old
- [[dell]] — named as an alternative laptop vendor for the contingency plan
- [[apple]] — device management profile and certificate built for company MacBooks, awaiting testing
- [[google-workspace]] — separate Google credentials in onboarding and the plan to restrict Google services to managed devices
- [[fireflies]] — reliability and cost concerns, including temporary file loss
- [[monday-com]] — raised in the subscription review and cited as already covered by single sign-on
- [[slack]] — covered by single sign-on and named as the channel for the renewal approval request

## Topics

- m365-licensing
- it-budget-model
- hardware-procurement
- device-management
- subscription-review
- security-perimeter
- fireflies-reliability
- onboarding

## Related

- Person: [[ann-greed]] — named as the Finance approver for the M365 invoice and the contact for VAT recovery
- Person: [[michael-bruck]] — offered to debug Fireflies, needs cloud sandboxes, and may hold the spare MacBook needed for device management testing
- Person: [[jehad-altoutou]] — referred to only by first name as 'Jihad'; his Fireflies files disappeared and were restored hours later
- Vendor: [[microsoft-365]] — primary subject of the first half of the meeting; 30 licences renewing
- Vendor: [[asus]] — incumbent laptop supplier with a stale quote and rising prices
- Vendor: [[dell]] — proposed alternative laptop vendor
- Vendor: [[fireflies]] — reliability and cost reviewed, possible replacement
- Vendor: [[google-workspace]] — credential model and security perimeter discussed
- Vendor: [[monday-com]] — named as an SSO-covered service in the subscription review
- Vendor: [[slack]] — named as an SSO-covered service and the approval channel

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Jdg Cr01 Dxb Office: could be more than one person; candidates: `jdg-cr01`, `jdg-cr02`, `jdg-cr03-dxb-office`. 'jdg cr01 dxb office' is close to 3 people: jdg-cr01, jdg-cr02, jdg-cr03-dxb-office.
- Andrey: could be more than one person; candidates: `andrey-timokhov`. Inferred surname 'timokhov' is never said in the transcript.
- Euclid Wong: inferred from context; currently `euclid-wong`. Inferred name verified in transcript.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KT0VV5TZCGHQ53Q37FGK8MQA)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.84
- Rationale: The v5 digest and live meeting note already faithfully reflect the raw transcript end to end (00:16-21:47): all three decisions, all five action items, the four open questions, the two blockers and the ten tool mentions check out against the transcript, and the parser's own instinct to leave 'jdg-cr01 DXB Office' unbound to any individual is correct, since Fireflies lists that label twice (merged_speaker_ids) and at least two distinct voices share it. Prior applier passes already linked this meeting into decisions/m365-renewal-approved-by-finance-not-ceo, decisions/it-budget-built-from-per-seat-cost-and-headcount, decisions/retail-laptops-with-spare-over-enterprise-warranty, lessons/department-budgets-are-per-seat-cost-times-headcount, people/ann-greed, people/michael-bruck and all four questions pages, so nothing further is needed there. Two things still need fixing: (1) people/andrey-timokhov.md lists this meeting as a source, binding the ambiguous room-account voice to a named individual even though the inferred surname 'timokhov' is never said on the call and this meeting's own People-review section flags the same doubt -- this is the exact issue #87 failure mode and is pushed to review_required rather than enriched further; (2) lessons/room-account-recordings-collapse-speaker-identity.md is a near-perfect match for this meeting's jdg-cr01 problem and was not yet linked to it. Also found two likely-duplicate person stubs (euclid vs euclid-wong, dhyeym-internal vs dhyey-m) surfaced by this meeting's attendee list, and confirmed that the old v3 digest's claimed relationship to a '2026-06-09-finance' meeting is unsupported and already absent from the live note and current digest, so there is no edge left in the vault to remove.
- Transcript coverage: full
- Applied:
  - linked lessons/room-account-recordings-collapse-speaker-identity.md to sources/meetings/2026-06-09-it-meeting.md
  - held people/jdg-cr01 for review (identity unconfirmed)
- Recommended knowledge updates:
  - enrich_existing: lessons/room-account-recordings-collapse-speaker-identity (0.9)
  - link_only: people/jdg-cr01 (0.85)
  - link_only: people/euclid-wong (0.6)
  - link_only: people/dhyey-m (0.6)
- Rejected noise:
  - finding: Confirmed unsupported and already corrected. sources/meetings/2026-06-09-finance.md is a real meeting, but it is an unrelated 58-minute Ann Greed / Bonaventure Wong session on Xero/Airwallex reconciliation and treasury structure that happens to share this meeting's calendar date; the IT meeting transcript never references it, and the current v5 digest's meeting_relationships is already empty with a coverage note stating this explicitly. No such edge exists in the live meeting file or current digest, so there is nothing left in the vault to remove.
- Review required:
  - ambiguous_source: people/andrey-timokhov.md - This page's frontmatter and Sources section list 2026-06-09-it-meeting as a source, which binds this meeting's content to Andrey Timokhov specifically. That binding is not supported: Fireflies lists 'jdg-cr01 DXB Office' twice on the Speakers line (merged_speaker_ids), meaning at least two distinct voices share the one IT-side label that carries the M365 approval routing, the budget-rebuild direction and the laptop pricing; the current digest's attendees_resolved correctly leaves that speaker's slug null with confidence low; and the live meeting note's own People-review section already states 'Andrey: could be more than one person ... Inferred surname timokhov is never said in the transcript.' The one use of the name 'Andre' in the transcript is the other IT voice introducing a presenter ('we have Mr. Andre to go ahead present'), not self-identification. This is the same failure pattern as the Andrew Hawkyard / Andrew Soane mis-file referenced in the people-binding check (issue #87): an inferred name was linked as if confirmed. Recommend a curator remove or caveat the 2026-06-09-it-meeting source entry on this page until Fireflies speaker labels for this room are corrected, and not treat any statement in this meeting as Andrey Timokhov's record.
