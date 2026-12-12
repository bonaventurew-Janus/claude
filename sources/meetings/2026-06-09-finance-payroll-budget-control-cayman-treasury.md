---
type: source
source_type: meeting
title: "Finance: Payroll Timing, Budget Control, Cayman and Treasury"
slug: 2026-06-09-finance-payroll-budget-control-cayman-treasury
created: 2026-06-09
captured_by: bonaventure-wong
attendees: [bonaventure-wong, ann-greed]
duration_min: 23
fireflies_id: 01KTNHF0AQ9HD4XAAFHB8WJ78K
alternate_fireflies_ids: [01KT2TFDHMC360RTXV2ZWF2849]
merged_recordings_section: [01KT2TFDHMC360RTXV2ZWF2849]
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-30T04:13:42Z"
parser_version: 5
summary: "Bonaventure Wong and Ann Greed ran a CEO-to-finance session covering payroll timing, budget governance, entity structure and treasury"
topics: [payroll-timing, budget-governance, entity-structure, cayman-holdco, treasury-consolidation, invoice-approval, singapore-first-hiring, capital-raising]
decisions: [salary-payment-timing-thursday, budget-review-process, separate-entity-budgets, singapore-treasury-vehicle, singapore-treasury-consolidation, cayman-island-holding-company-setup, let-adgm-holding-lapse, hiring-strategy-per-market, statement-only-reconciliation-for-low-volume-accounts]
action_items_count: 9
confidence_overall: high
original_title: Finance
related: [2026-06-09-finance-payroll-budget-control-cayman-treasury]
people_review: clear
speaker_resolution: labelled
people_binding_sha: 813c823f35c8ba02
meeting_qa_status: pass
meeting_qa_score: 0.93
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_version: 1
digest_body_sha: 778ec842d333d6e7
---

# Finance: Payroll Timing, Budget Control, Cayman and Treasury

**Date:** 2026-06-09
**Attendees:** [[bonaventure-wong]], [[ann-greed]]
**Duration:** 23 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTNHF0AQ9HD4XAAFHB8WJ78K)

---

## Summary

Bonaventure Wong and Ann Greed ran a CEO-to-finance session covering payroll timing, budget governance, entity structure and treasury. They set the rule that payment runs must leave at least two days before the due date because Airwallex settles through third-party banks on unpredictable timing, so the June salary run goes out Thursday 11 June ahead of the Monday bank holiday. On budgets, Ann reviews the submitted department budgets for input accuracy the same day and Bonaventure then holds a 1:1 walkthrough with each department head, with Ann in the call; his point is that the budget is about spend phasing, not totals, because departments are planning on independent tracks that do not correlate with the Singapore-first sequencing (he cited telling Andrew not to hire two people and to source the Singapore role from the Singapore and London talent pools). Bonaventure confirmed he is meeting a bank to onboard the DWTC company as the group's main global treasury account, with per-market bank accounts used only for investment deposits and funds swept into Singapore, while each market keeps a separate budget and ledger against its 5 million injection despite centralised payment. He also confirmed he has decided to incorporate the Cayman holding company now as the IPO and exit vehicle and to let the ADGM holding lapse, driven by investor questions about the ADGM linkage, with Harney's judged expensive at roughly 4,000 and Trafalgar competitive, and Ann asked to benchmark other Cayman corporate-services providers. Left unresolved: which invoices require CEO versus finance approval and on what weekly cadence, which Cayman provider to appoint, and how Singapore statutory statements will be delivered; the plan is to have the Airwallex AI features and an agent flag spend against the budget ledger rather than hire a reconciliation headcount.

## Decisions

- [[salary-payment-timing-thursday]] — Release payment runs at least two days before the due date
- [[budget-review-process]] — Finance reviews department budgets before CEO 1:1 walkthroughs
- [[separate-entity-budgets]] — Keep a separate budget and ledger per market entity despite centralised payment
- [[singapore-treasury-vehicle]] — Use the DWTC company with a local bank as the global treasury vehicle
- [[singapore-treasury-consolidation]] — Per-market bank accounts take deposits only; funds consolidate into Singapore
- [[cayman-island-holding-company-setup]] — Incorporate the Cayman holding company now as the IPO and exit vehicle
- [[let-adgm-holding-lapse]] — Let the ADGM holding company lapse rather than renew it
- [[hiring-strategy-per-market]] — Hire Singapore-first, source talent from Singapore and London, defer the CTO
- [[statement-only-reconciliation-for-low-volume-accounts]] — Reconcile low-volume bank accounts from statements, not bank feeds

## Action items

- [ ] @ann-greed Run the June salary payment on Thursday 11 June (due: 2026-06-11; raised by @bonaventure-wong)
  - Why: Airwallex payouts clear through third-party banks on unpredictable timing and the due Monday is a bank holiday, so the run must be released at least two days early.
  - Definition of done: June salaries submitted Thursday 11 June and confirmed received before the weekend.
  - Depends / related: Depends on Airwallex settlement timing and the confirmed cash position. Related decision: salary-payment-timing-thursday.
  - Owner reasoning: Ann runs the payment batches and asked directly whether to execute Wednesday or Thursday; Bonaventure set the Thursday timing, so this is a direct delegation onto the person who already owns the payment run.
  - Parent task hint: Monthly payroll run
  - Related existing tasks: Monthly salary batch transfer
  - Dedupe search terms: salary run, june payroll, airwallex payout, bank holiday
  - Evidence: Bonaventure Wong: So make sure it gets there on Friday, which is Thursday.
- [ ] @ann-greed Review submitted department budgets for input accuracy (due: 2026-06-09; raised by @bonaventure-wong)
  - Why: Budget 1:1s are meant to interrogate spend phasing against the Singapore-first sequencing, so submissions must be free of input errors first.
  - Definition of done: All received department budgets checked for correct inputs and ready for the CEO walkthrough.
  - Depends / related: Depends on department heads' submissions. Related decisions: budget-review-process, separate-entity-budgets.
  - Owner reasoning: First-person commitment by Ann with a same-day timebox, confirmed by Bonaventure who set the sequencing that her check precedes his 1:1 reviews.
  - Parent task hint: Company budget cycle
  - Related existing tasks: Company budget and forecast workbook, budget-tab-per-department
  - Dedupe search terms: department budget, budget review, budget submissions
  - Evidence: Ann Greed: I'll go through them today.
- [ ] @bonaventure-wong Hold budget 1:1 walkthroughs with each department head
  - Why: Departments are budgeting on their own tracks and out of sync with the Singapore-first sequencing; the 1:1 is where spend timing gets correlated.
  - Definition of done: Each department head has completed a budget walkthrough with the CEO and Ann, with spend phasing agreed.
  - Depends / related: Depends on Ann's prior input check. Related decision: budget-review-process.
  - Owner reasoning: First-person commitment by the CEO, who is the one enforcing cross-department budget alignment and explicitly said Ann should join the call.
  - Parent task hint: Company budget cycle
  - Related existing tasks: Company budget and forecast workbook
  - Dedupe search terms: budget 1:1, department head budget, spend phasing, budget walkthrough
  - Evidence: Bonaventure Wong: it's not about the budget as a number, it's about when are we spending the money.
- [ ] @ann-greed Benchmark Cayman corporate services providers against Harney's and Trafalgar (raised by @bonaventure-wong)
  - Why: Harney's is expensive and providers are largely interchangeable, so the choice should be driven by fee and turnaround.
  - Definition of done: At least three providers compared on fees and turnaround, and a provider selected for the Cayman holdco.
  - Depends / related: Depends on the Cayman incorporation timeline. Related decision: cayman-island-holding-company-setup. Vendors: harneys, trafalgar, nelsons-legal.
  - Owner reasoning: Direct delegation from Bonaventure, immediately accepted by Ann who volunteered that she has friends she can ask and can do the research at no cost.
  - Parent task hint: Cayman holding company setup
  - Related existing tasks: Cayman holding company setup
  - Dedupe search terms: cayman corporate services, harneys, trafalgar, ogier, company secretary
  - Evidence: Bonaventure Wong: You know the question is there's tons of them.
- [ ] @bonaventure-wong Onboard the DWTC company with a bank as the global treasury account
  - Why: Per-market accounts will only take investment deposits; the group needs one operational treasury hub and Singapore has the treasury infrastructure.
  - Definition of done: Bank account open in the DWTC company's name and designated as the group's main treasury account.
  - Depends / related: Depends on bank KYC and DWTC entity documents. Related decisions: singapore-treasury-vehicle, singapore-treasury-consolidation.
  - Owner reasoning: First-person commitment by Bonaventure, who is meeting the bank himself and is the signatory driving the entity and treasury structure.
  - Parent task hint: Group treasury structure
  - Related existing tasks: Singapore banking setup
  - Dedupe search terms: dwtc bank account, global treasury account, singapore bank onboarding
  - Evidence: Bonaventure Wong: So we use this as our main account for our global treasury
- [ ] @bonaventure-wong Add Ann as a user on the OCBC Singapore bank account (raised by @ann-greed)
  - Why: CPF submissions and statement retrieval currently depend on the CEO, who is the sole account holder; that is a single point of failure on a monthly statutory obligation.
  - Definition of done: Ann signs in to OCBC with her own SingPass and pulls statements without going through Bonaventure.
  - Depends / related: Depends on Ann's SingPass and the OCBC user-addition process; HR also needs to be added for CPF. Related decision: statement-only-reconciliation-for-low-volume-accounts.
  - Owner reasoning: Ann asked whether she should get access; Bonaventure committed in first person to provide the credentials and add her, and he is currently the only account holder, so only he can grant it.
  - Parent task hint: Singapore finance system access
  - Related existing tasks: ann-greed-finance-role-access
  - Dedupe search terms: ocbc access, singpass, cpf payment, bank user access
  - Evidence: Ann Greed: Should I get access to ocbc?
- [ ] @ann-greed Build a separate budget per market entity in the budget workbook (raised by @bonaventure-wong)
  - Why: Each market is treated as a startup drawing down a 5 million injection; commingled books would hide per-market runway consumption.
  - Definition of done: Budget workbook shows a distinct budget per market entity with injection and drawdown tracked separately from group consolidation.
  - Depends / related: Depends on department submissions, Xero entity configuration and per-entity salary allocation. Related decision: separate-entity-budgets.
  - Owner reasoning: First-person commitment by Ann, who authors the budget workbook, immediately endorsed by Bonaventure; she had already planned to structure it this way.
  - Parent task hint: Company budget cycle
  - Related existing tasks: Company budget and forecast workbook, budget-tab-per-department
  - Dedupe search terms: entity budget, per market budget, 5 million injection, budget workbook
  - Evidence: Bonaventure Wong: Even though we make payment centrally but they're book.
- [ ] @ann-greed Set a fixed weekly cadence for invoice and expense payment runs (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Invoices, card reimbursements and expenses arrive ad hoc, interrupting finance and leaving no protected block to run payments.
  - Definition of done: A named processing day and submission cut-off agreed with Bonaventure and communicated to all departments.
  - Depends / related: Depends on Bonaventure's sign-off and department adoption. Related open question: which invoices need CEO versus finance approval.
  - Owner reasoning: Bonaventure delegated the choice explicitly to Ann as the person doing the processing, but the resulting company-wide submission cut-off is a policy he has to back, so ownership of the enforcement side is only partly settled.
  - Parent task hint: Finance payment and approval process
  - Dedupe search terms: payment cadence, expense submission cut-off, invoice processing day, reimbursement policy
  - Evidence: Bonaventure Wong: Don't send it to us whenever you feel like it.
- [ ] @bonaventure-wong Draft a banking continuity plan for moving funds between booking centres (owner confidence: medium)
  - Why: Consolidating funds into one Singapore treasury account concentrates counterparty risk, and the exposure grows sharply as transaction volumes scale.
  - Definition of done: Written continuity plan naming backup booking centres, trigger conditions and the steps to move funds out.
  - Depends / related: Depends on the DWTC treasury account being opened; Ann supplies the finance detail. Related decisions: singapore-treasury-vehicle, singapore-treasury-consolidation.
  - Owner reasoning: First-person commitment by Bonaventure that this is the next thing he will do with Ann, though the transcript is garbled at that point and the delivery timeframe is unstated.
  - Parent task hint: Group treasury structure
  - Related existing tasks: Group treasury structure
  - Dedupe search terms: banking continuity, booking centre, counterparty risk, treasury contingency
  - Evidence: Bonaventure Wong: For security reasons.

## 🎯 This week

- @ann-greed Work through the Singapore finance setup items herself over the coming week, including the entity structure and bank access questions raised in this session.
- @ann-greed Start on the Singapore finance workstream from today alongside the budget review.

## 🏔️ Long horizon

- Spin up at least four more country markets this year with a minimum 5 million raise each, aiming for ten markets and roughly 50 million raised by year end, with around 20 million in by end of September. (owner: @bonaventure-wong; horizon: year)
- Hold the expensive CTO and tech-infrastructure hires until Singapore delivers and roughly 20 million is raised by end of September, then bring them on and move the CTO to the UK. (owner: @bonaventure-wong; horizon: quarter)
- Build the group structure toward an IPO, with every operating company linking into the Cayman holding company as the exit vehicle. (owner: @bonaventure-wong; horizon: year)
- Treat Singapore as the proof market for Asia and expand into Europe once it lands, accepting that UK transferability is unproven. (owner: @bonaventure-wong; horizon: quarter)
- Automate budget-versus-actual checking by connecting Airwallex and its AI features to the chosen truth ledger so spend is flagged in real time instead of hiring a dedicated reconciliation person. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- Airwallex payouts settle through third-party banks with unpredictable arrival timing, so payment runs cannot be released on the due date. (stated by @bonaventure-wong)
- Department budgets are being submitted on independent tracks with no correlation to each other or to the Singapore-first sequencing, so the CEO treats the budget review as a spend-timing exercise rather than a totals exercise. (stated by @bonaventure-wong)
- Each market entity is treated as a startup that begins with a 5 million injection drawn down until profitability, and the local entity books exist for bookkeeping only and do not show where group cash sits. (stated by @bonaventure-wong)
- Investor questions about the group's connection to ADGM are the trigger for moving the holding structure to Cayman. (stated by @bonaventure-wong)
- Cayman formation costs roughly 4,000; Harney's is considered expensive, Nelsons uses Trafalgar which is judged competitive, and the providers are largely interchangeable. (stated by @bonaventure-wong; confidence: medium)
- Airwallex has an office in the same building as the team and ships AI features that can be connected to the chosen truth ledger to flag spend against budget, which is the stated reason not to hire a dedicated reconciliation person. (stated by @bonaventure-wong; confidence: medium)
- Ann has direct experience from a Portugal PwC engagement where wealthy clients lost everything when the banks holding their money were liquidated and nothing could be recovered. (stated by @ann-greed; confidence: medium)

## Open questions

- Which invoices require CEO approval rather than finance approval, and on what cadence should they be processed? (raised by @ann-greed)
- Which corporate-services provider should administer the Cayman holding company? (raised by @bonaventure-wong)
- How should Singapore statutory bank and corporate statements be delivered to finance? (raised by @bonaventure-wong)
- Does a successful Singapore delivery actually transfer to the UK market, or only to other Asian markets? (raised by @bonaventure-wong)

## Blockers

- Ann cannot approve incoming invoices because there is no approval rule or budget baseline to check them against, so invoices land with either her or Bonaventure with no decision path. (blocks: [[ann-greed]]; owner: @bonaventure-wong)

## Tool mentions

- [[airwallex]] — payment rail whose third-party settlement timing drives the payroll schedule, and the platform whose AI features are to flag spend against the truth ledger
- [[xero]] — the accounting close Ann finishes before turning to invoice processing
- [[ocbc]] — Singapore bank account handling the monthly CPF payment, to be reconciled from statements with Ann added as a user
- [[cpf]] — the monthly Singapore statutory contribution that needs portal access via SingPass, with HR also on it
- [[harneys]] — incumbent Cayman corporate-services provider judged expensive at around 4,000
- [[trafalgar]] — Cayman corporate-services provider used by Nelsons and judged competitive
- [[nelsons-legal]] — cited as the firm that uses Trafalgar for Cayman formation work
- [[kpmg]] — the advisers the Cayman structure needs to be clear for
- [[dwtc]] — the entity to be onboarded with a bank as the group's global treasury account
- [[adgm]] — the existing holding layer being allowed to lapse because investors question the linkage

## Topics

- payroll-timing
- budget-governance
- entity-structure
- cayman-holdco
- treasury-consolidation
- invoice-approval
- singapore-first-hiring
- capital-raising

## Also in the second recording

_Added by janus-brain from the other page "Finance: Xero entity setup, Airwallex reconciliation and treasury consolidation" of this meeting, merged into this page on 12 Dec 2026._

- **Decisions:** [[xero-entity-setup|Xero Entity Configuration]]
- [ ] **Trace the 17,000 inter-account transfer and matching outbound payment.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Raised by [[ann-greed|Ann Greed]].
- [ ] **Ask Andrey and Euclid to identify the Resolve domain-setup payment.** Owner: [[ann-greed|Ann Greed]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
- **Longer horizon:** Treat Singapore as the proving market for Asia: success there is expected to open the rest of Asia before Europe, whereas UK demand remains unproven and London's tax direction argues against basing treasury there. (owner: @bonaventure-wong; horizon: year)
- **Finding:** Several of the reconciliation queries were artefacts of a broken Xero/Airwallex feed rather than real discrepancies: Xero carried entries with no counterpart in Airwallex, and other Airwallex transactions had failed to sync into Xero at all. (stated by @bonaventure-wong)
- **Finding:** Salary advances the CEO funded personally during September-November are being recovered through payroll deduction: the pay slip shows gross in full while the net is split into one payment to the employee and one to the CEO, evidenced by signed deduction authorisations held outside the payroll system. Roughly SGD 180k of advances is covered across a four-month period. (stated by @bonaventure-wong)

## Related

- Vendor: [[airwallex]] — payment rail and the intended budget-versus-actual flagging layer
- Vendor: [[xero]] — the accounting close that gates invoice processing
- Vendor: [[ocbc]] — Singapore bank account for CPF, reconciled from statements
- Vendor: [[cpf]] — monthly Singapore statutory contribution requiring portal access
- Vendor: [[harneys]] — Cayman provider judged expensive
- Vendor: [[trafalgar]] — competitive Cayman provider used by Nelsons
- Vendor: [[nelsons-legal]] — named as the firm using Trafalgar for Cayman work
- Vendor: [[kpmg]] — the advisers the entity structure must be clear for
- Vendor: [[dwtc]] — entity designated as the global treasury vehicle
- Vendor: [[adgm]] — holding layer being allowed to lapse
- Decision: [[set-up-cayman-holdco-now]] — prior decision that this meeting confirms Bonaventure has now acted on
- Decision: [[budget-tab-per-department]] — the budget structure being reviewed in this session

## Related meetings

- related: [[2026-06-09-finance-payroll-budget-control-cayman-treasury]] — a separate 58-minute Fireflies recording of the same 9 June 2026-06-09-finance-payroll-budget-control-cayman-treasury session covering the same payroll, budget, Cayman and treasury content plus the Xero reconciliation line items; this 23-minute recording is the overlapping segment

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTNHF0AQ9HD4XAAFHB8WJ78K)

## Meeting QA Enrichment
- Status: pass
- Quality score: 0.93
- Rationale: Spot-checked four evidence quotes (payment timing, Harney's cost, OCBC access request, the 5-million-per-market injection line) directly against the transcript at their cited timestamps and all match exactly. All nine decisions, the nine action items, findings and open questions are well supported by the 23-minute transcript, and both speakers carry real Fireflies labels (Bonaventure Wong, Ann Greed) so attribution is unambiguous — no person-binding concern. Extra check requested: verified that all nine decision pages (salary-payment-timing-thursday, budget-review-process, separate-entity-budgets, singapore-treasury-vehicle, singapore-treasury-consolidation, cayman-island-holding-company-setup, let-adgm-holding-lapse, hiring-strategy-per-market, statement-only-reconciliation-for-low-volume-accounts) already correctly cite sources from both this 23-minute recording and the separately-captured 58-minute 2026-06-09-finance-payroll-budget-control-cayman-treasury recording (or, for singapore-treasury-vehicle/singapore-treasury-consolidation/cayman-island-holding-company-setup, additional later meetings that revisited the same topic) rather than being duplicated under separate slugs. The parser's claim to have deliberately reused existing decision slugs to enrich rather than duplicate is confirmed true. No decision was double-minted; nothing further to change.
- Transcript coverage: full
