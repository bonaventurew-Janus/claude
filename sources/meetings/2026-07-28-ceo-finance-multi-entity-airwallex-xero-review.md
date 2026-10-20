---
type: source
source_type: meeting
title: CEO Finance Multi-Entity Airwallex and Xero Review
slug: 2026-07-28-ceo-finance-multi-entity-airwallex-xero-review
created: 2026-07-28
captured_by: bonaventure-wong
attendees: [bonaventure-wong, speaker-2]
duration_min: 240
fireflies_id: 01KYM3H2WS87YBMK253114B2T5
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-07T01:23:46Z"
parser_version: 5
summary: "Bonaventure Wong and the 2026-06-09-finance lead spent roughly 100 substantive minutes working live inside Airwallex and Xero trying to make Janus Digital's multi-entity accounting (Janus Global/UAE, Janus Digital Singapore, Janus Great Britain) reconcile automatically, plus a wrap-around of group structure, c"
topics: [airwallex-multi-entity, xero-accounting, intercompany-invoicing, transfer-pricing, group-structure, cash-runway, keppel-partnership, esop]
decisions: [global-pays-all-with-monthly-intercompany-invoicing, trial-separate-airwallex-organisation-for-singapore, no-audited-accounts-this-year-or-next, keppel-powered-by-janus-engine-model]
action_items_count: 11
confidence_overall: medium
original_title: "Jul 28, 02:15 PM"
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [speaker-2]
people_binding_sha: 910c28af4d5e121e
meeting_qa_score: 0.83
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, person_merge, topic_merge"
meeting_qa_blocked_count: 4
meeting_qa_at: 2026-10-05T09:08:47Z
digest_body_sha: 1ef199385af6ccbc
---

# CEO Finance Multi-Entity Airwallex and Xero Review

**Date:** 2026-07-28
**Attendees:** [[bonaventure-wong]], Speaker 2 (unconfirmed: Ann)
**Duration:** 240 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYM3H2WS87YBMK253114B2T5)

---

## Summary

Bonaventure Wong and the 2026-06-09-finance lead spent roughly 100 substantive minutes working live inside Airwallex and Xero trying to make Janus Digital's multi-entity accounting (Janus Global/UAE, Janus Digital Singapore, Janus Great Britain) reconcile automatically, plus a wrap-around of group structure, cash runway and the Keppel partnership. They established the structural constraint: Airwallex's legal-entity field maps every entity to one Xero organisation, Xero requires one organisation per legal entity, Xero bank rules cannot cross organisations, and Airwallex will not onboard the UAE entity at all because it does not serve that market. The call was to keep all funding, cards and payroll inside the single Global Airwallex account, treat every employee worldwide as a Global employee, and settle local entities with monthly intercompany invoices on actuals (adding a transfer-pricing margin later) instead of the manual CSV journal re-bookings the 2026-06-09-finance lead has been doing every few weeks; they then agreed to trial a genuinely separate Airwallex organisation for Singapore, and later the UK, with UAE parked, on the basis that it is reversible in under a day. Group structure, ESOP and runway also moved: the Cayman holding company is incorporated and waiting on certified documents expected end of August, the BVI-versus-UAE choice for the entity below it is unresolved pending advice from Peter Swire, Bonaventure holds 13.3% for ESOP allocation on four-year vesting, and with around 1.1 million in the account against roughly 300k monthly running cost he stated funding must close by August. On the commercial side, Keppel's POC concluded at the end of June with an extension letter expected, the Singapore building stays as a permanent Janus lab, and Bonaventure set the go-to-market posture as selling through Keppel Urban Solutions under a 'Keppel powered by Janus' model taking roughly 30% of efficiency gains rather than selling building-by-building under the Janus brand. Unresolved: whether Airwallex will ever onboard a second Janus organisation or the UAE, what transfer-pricing margin to apply, whether to keep Xero at all, and whether clients should pay by card-on-account or invoice.

## Decisions

- [[global-pays-all-with-monthly-intercompany-invoicing]] — Fund everything from Janus Global and settle entities by monthly intercompany invoice
- [[trial-separate-airwallex-organisation-for-singapore]] — Trial a separate Airwallex organisation for Singapore, then the UK, with UAE parked
- [[no-audited-accounts-this-year-or-next]] — Run unaudited actuals for this year and next
- [[keppel-powered-by-janus-engine-model]] — Go to market through Keppel Urban Solutions as the engine, not the brand

## Action items

- [ ] @bonaventure-wong Pay the outstanding recruiter fee due 29 July (due: 2026-07-29; raised by an unconfirmed speaker)
  - Why: Fee is due 29 July 2026 and was flagged in the cash review alongside roughly 200k of salaries landing by the 15th.
  - Definition of done: Payment executed in Airwallex Global and reconciled.
  - Depends / related: Airwallex Global balance; recruiter invoice; July payment run.
  - Owner reasoning: First-person commitment: the 2026-06-09-finance lead raised the due date and Bonaventure immediately said he would send it out. He holds the Airwallex payment authority.
  - Parent task hint: Monthly payment run (Janus Global)
  - Dedupe search terms: recruiter fee, airwallex payment, july payment run
  - Evidence: Speaker 1 [72:45]: Yeah, I'll send that out.
- [ ] (speaker unconfirmed) Create a separate Airwallex organisation for Janus Digital Singapore and map it to the Singapore Xero organisation (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Airwallex maps all legal entities to one Xero organisation; a separate Airwallex account is the only route to an automatic Singapore-to-Singapore-Xero feed.
  - Definition of done: Singapore Airwallex organisation live, connected to Singapore Xero, one test expense syncing without manual journals.
  - Depends / related: Bonaventure Wong (Airwallex admin rights); Singapore Xero organisation; Airwallex account manager.
  - Owner reasoning: First-person commitment by the 2026-06-09-finance lead, who also holds the Airwallex account-manager relationship. Owner is medium rather than high only because Fireflies did not label speakers; the role is unambiguous but the name is inferred from the roster.
  - Parent task hint: Airwallex / Xero multi-entity accounting setup
  - Dedupe search terms: airwallex organisation, janus digital singapore, xero mapping, entity onboarding
  - Evidence: Speaker 2 [06:22]: Once this is set up, I can redo Singapore.
- [ ] (speaker unconfirmed) Start the monthly intercompany invoice run from Janus Global to each local entity (due: 2026-07-31; raised by @bonaventure-wong; owner confidence: medium)
  - Why: Replaces manual CSV journal re-bookings and gives investors monthly entity-level actuals; itemised invoicing is the tax-proper route.
  - Definition of done: July intercompany invoices issued Global to Singapore/UK/UAE, itemised, booked both sides.
  - Depends / related: Xero intercompany receivables; transfer-pricing margin still undecided; Airwallex entity filtering.
  - Owner reasoning: Direct delegation plus acceptance: Bonaventure set the once-a-month cadence and the 2026-06-09-finance lead confirmed she would start invoicing. Medium only because the speaker name is inferred from the roster.
  - Parent task hint: Intercompany settlement and transfer pricing
  - Dedupe search terms: intercompany invoice, janus global, monthly invoicing, transfer pricing
  - Evidence: Speaker 2 [71:14]: So just start invoicing, basically.
- [ ] (speaker unconfirmed) Unwind the manual CSV journal re-bookings of Singapore expenses and re-book them as intercompany invoices (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Two parallel methods (CSV journals plus invoices) leave the Singapore trial balance unreadable and error prone.
  - Definition of done: No residual CSV journals in Singapore; costs arrive only via intercompany invoice; trial balance reconciles.
  - Depends / related: Monthly intercompany invoice run; Xero Singapore and Global organisations.
  - Owner reasoning: First-person commitment by the 2026-06-09-finance lead immediately after Bonaventure ruled that costs should be booked as invoices, not journals. Medium because the speaker name is inferred.
  - Parent task hint: Intercompany settlement and transfer pricing
  - Dedupe search terms: csv journal, intercompany reversal, singapore trial balance, xero cleanup
  - Evidence: Speaker 2 [65:24]: So then I can undo what I did.
- [ ] (speaker unconfirmed) Get written confirmation from Airwallex on second-organisation onboarding and UAE coverage (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Determines whether entity-level accounting can ever be automated or whether Global-plus-invoice is the permanent model.
  - Definition of done: Written Airwallex answer on (a) second organisation onboarding and (b) UAE coverage, recorded against the entity setup.
  - Depends / related: Airwallex account manager; Singapore organisation trial.
  - Owner reasoning: First-person commitment, and the 2026-06-09-finance lead is the one who already raised the Xero organisation question with Airwallex. Medium because the speaker name is inferred.
  - Parent task hint: Airwallex / Xero multi-entity accounting setup
  - Dedupe search terms: airwallex onboarding, uae coverage, second organisation, account manager
  - Evidence: Speaker 2 [29:49]: I don't know, I'll ask her.
- [ ] @bonaventure-wong Move Joyce Woo and Matthew back to the Global entity in Airwallex (owner confidence: medium)
  - Why: No benefit to per-entity user placement while payments and Xero sync both run through Global; reimbursements appear in Global anyway.
  - Definition of done: Joyce Woo and Matthew reassigned to Global in Airwallex user management.
  - Depends / related: Singapore Airwallex organisation trial may supersede this; requires Airwallex admin rights.
  - Owner reasoning: First-person commitment and he is the Airwallex admin doing user management live in the call. Medium rather than high because the Singapore organisation trial agreed later in the meeting could supersede this.
  - Parent task hint: Airwallex / Xero multi-entity accounting setup
  - Dedupe search terms: airwallex user management, joyce woo, singapore entity, employee entity assignment
  - Evidence: Speaker 1 [87:42]: I move Joyce and then one back to global whenever I move them down there and then.
- [ ] @bonaventure-wong Remove Michael Bruck's Singapore entity access and clear the bypass-approval setting in Airwallex (owner confidence: medium)
  - Why: A reimbursement landed on the Singapore entity from a user without entitlement, and bypass approval lets spend clear without the intended check.
  - Definition of done: Singapore entity access removed for Michael Bruck; bypass approval off for all users; test expense routes to approvers.
  - Depends / related: Airwallex admin rights; standing approver list.
  - Owner reasoning: Bonaventure spotted both misconfigurations while acting as Airwallex admin and stated the intended state. He is the only person in the call with user-management rights. Medium because he did not explicitly say he would fix it in that moment.
  - Parent task hint: Airwallex / Xero multi-entity accounting setup
  - Dedupe search terms: bypass approval, airwallex permissions, michael bruck access, expense approval
  - Evidence: Speaker 1 [89:06]: He shouldn't have access to it.
- [ ] @bonaventure-wong Complete certified incorporation documents for the Cayman holding company (due: 2026-08-31)
  - Why: Cayman entity is incorporated but unusable until certified incorporation documents clear the regulator.
  - Definition of done: Certification accepted and Cayman holding company connected to the operating entities.
  - Depends / related: Regulator turnaround; Peter Swire; BVI-vs-UAE entity decision.
  - Owner reasoning: First-person: Bonaventure said the Cayman setup is done and he just needs to connect everything, and that the certification is what is taking time. He gave the end-of-August date himself.
  - Parent task hint: Janus Digital group structure (Cayman holding company)
  - Dedupe search terms: cayman holding company, certified incorporation, group structure, regulator
  - Evidence: Speaker 1 [04:19]: What's taking time is the certification stuff.
- [ ] @bonaventure-wong Take Peter Swire's advice on BVI versus UAE for the entity below the Cayman holding company
  - Why: BVI was surfaced only as an option by a third party; the jurisdiction below Cayman drives cost, tax and investor-facing structure.
  - Definition of done: Written recommendation from Peter Swire and a recorded jurisdiction decision.
  - Depends / related: Peter Swire; Mubadala sign-off gating his engagement; Cayman certification.
  - Owner reasoning: First-person commitment made immediately after posing the BVI-versus-UAE question himself.
  - Parent task hint: Janus Digital group structure (Cayman holding company)
  - Dedupe search terms: bvi, cayman holding, peter swire, entity jurisdiction
  - Evidence: Speaker 1 [03:23]: I'll talk to Peter.
- [ ] (speaker unconfirmed) Re-review the ESOP contract and vesting terms ahead of the next allocation round (raised by @bonaventure-wong; owner confidence: medium)
  - Why: 13.3% remains for Bonaventure to allocate on four-year vesting, with more planned at ten countries; terms were last reviewed roughly three weeks ago.
  - Definition of done: Refreshed ESOP terms, vesting schedule and remaining pool documented for the next allocation.
  - Depends / related: ESOP scheme contracts; Bonaventure Wong's allocation plan.
  - Owner reasoning: First-person commitment in response to Bonaventure raising the ESOP. Medium because the speaker name is inferred from the roster.
  - Parent task hint: ESOP scheme design and allocation
  - Dedupe search terms: esop, vesting, equity allocation, share scheme
  - Evidence: Speaker 2 [02:02]: So, yeah, so I will look into that.
- [ ] @CTO (not named in transcript) Cut AWS spend by moving standby capacity to time-based usage (raised by @bonaventure-wong; owner confidence: low)
  - Why: AWS bills by uptime on pay-as-you-go; idle 24-hour standby is waste worth roughly US$5,000 a month.
  - Definition of done: Monthly AWS bill reduced by about US$5,000 with no service degradation; standby windows documented.
  - Depends / related: CTO (name not captured in the transcript); AWS account access. Owner must be confirmed before assignment.
  - Owner reasoning: Bonaventure named the CTO as the owner but never used a name, and there is no CTO on the supplied roster, so no slug can be assigned. Confirm the individual before putting this in a task system.
  - Parent task hint: Infrastructure cost reduction
  - Dedupe search terms: aws cost, standby capacity, cloud spend, infrastructure savings
  - Evidence: Speaker 1 [00:45]: CTO is going to go through the AWS.

## 🎯 This week

- @Bonaventure Wong and the 2026-06-09-finance lead Run the budget review sessions with the department teams this week, before Bonaventure is away next week, using the draft budget the 2026-06-09-finance lead already holds. (speaker unconfirmed)
- @bonaventure-wong Bonaventure is out of the office next week, so anything needing his approval or Airwallex admin rights should land this week.
- @Speaker 2 (2026-06-09-finance lead, matched to Ann) After Singapore proves out, extend the same separate-organisation pattern to the UK entity while leaving UAE inside Global. (raised by @bonaventure-wong) (speaker unconfirmed)

## 🏔️ Long horizon

- Move from monthly manual reporting to real-time, entity-level financial reporting for investors, ultimately behind an investor portal. (owner: @bonaventure-wong; horizon: quarter)
- Build Janus Digital's own automation layer, a rule agent or API integration, to generate intercompany invoices and push entity-level accounting, rather than depending on manual Xero work. (owner: @bonaventure-wong; horizon: quarter)
- Stand up a transfer-pricing model where local entities are invoiced by Global for expenses plus a margin, with profits transferred accordingly, and prepare it now so it scales as new markets come online. (horizon: year; speaker unconfirmed)
- Roll the Global-pays-then-invoices accounting pattern out across every market as the country footprint expands. (owner: @bonaventure-wong; horizon: quarter)
- Take the Keppel Urban Solutions white-label model to other asset owners: Janus supplies the platform and shared technical headcount, partners sell it under their own brand, exclusivity is priced separately. (owner: @bonaventure-wong; horizon: year)
- Expand ESOP allocation as the company reaches ten countries; Bonaventure holds 13.3% to allocate on a four-year vesting schedule. (owner: @bonaventure-wong; horizon: year)
- Develop the Morgan Stanley Private Equity partnership into an AI strategy for how they evaluate and acquire companies, on the thesis that capital-rich firms own data but lack the capability to exploit it. (owner: @bonaventure-wong)
- Close the current funding round by August; the runway conversation was framed around roughly 1.1m in the account against roughly 300k of monthly running cost. (owner: @bonaventure-wong; horizon: weeks)

## Findings

- Airwallex will not onboard Janus Digital's UAE entity because it does not serve the UAE market, even though Janus Global is itself a UAE-registered company. Onboarding forces company registration in a served market, so UAE can never have its own Airwallex account under the current provider. (stated by @bonaventure-wong)
- Airwallex's legal-entity field maps every entity to a single Xero organisation. Xero requires a separate organisation per legal entity, and Airwallex support confirmed to the 2026-06-09-finance lead that a separate Airwallex account is the only way to get a separate Xero organisation. (speaker unconfirmed)
- Xero bank rules cannot operate between organisations, so any cross-entity allocation has to be journalled or invoiced manually. (speaker unconfirmed)
- The current workaround, manually importing CSV journals every few weeks to re-book Singapore and UK expenses into intercompany accounts, is error-prone and has already left the Singapore trial balance showing bank lines that should not be there. (speaker unconfirmed)
- Cash position reviewed live: roughly 1.1 million in the account, roughly 188k spent so far in the period, around 200k of salaries landing by the 15th, and a running cost Bonaventure put at around 300k; he stated funding must be closed by August. (stated by @bonaventure-wong; confidence: medium)
- AWS is on pay-as-you-go with no committed monthly contract, billed by uptime, and roughly US$5,000 a month is being wasted on 24-hour standby capacity that is only needed for short windows. (stated by @bonaventure-wong; confidence: medium)
- Keppel's proof of concept concluded at the end of June 2026, Keppel concluded their findings and want to continue, a letter to extend the POC is expected, and Keppel has given Janus Digital a Singapore building as a permanent lab. Transition to the Janus-contracted relationship is targeted for September. (stated by @bonaventure-wong; confidence: medium)
- Every Keppel asset is held in its own legal entity with different owners and LPs including government bodies, so selling to Keppel building-by-building multiplies contracting, admin and due diligence for each asset. (stated by @bonaventure-wong; confidence: medium)
- Keppel Urban Solutions is a new entity inside Keppel, around five people, set up to drive Keppel's AI strategy for urbanisation, pairing hardware and equipment efficiency replacement with software AI. (stated by @bonaventure-wong; confidence: medium)
- Placing users such as Joyce Woo and Matthew under the Singapore entity in Airwallex delivers no benefit while payments and the Xero sync both run through Global; their reimbursements surface under Global regardless of which entity they sit in. (stated by @bonaventure-wong; confidence: medium)
- An Airwallex user profile had bypass approval enabled and a reimbursement was submitted against the Singapore entity by a user who should not have had access to it; approvals were intended to route through a defined approver list with the 2026-06-09-finance lead verifying rather than approving. (stated by @bonaventure-wong; confidence: medium)
- Peter Swire is Janus Digital's legal counsel, based in Malaysia on a hybrid arrangement, and legal or privacy material should route to the Janus legal address with compliance sign-off required. His NDA has come back and Mubadala sign-off is being sought for him to work with Janus. (stated by @bonaventure-wong; confidence: medium)
- Bonaventure holds 13.3% of equity for ESOP allocation, vesting over four years, and framed a one-year survival threshold as the qualifying bar. He intends to allocate more as the company reaches ten countries. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Should the entity sitting under the Cayman holding company be incorporated in BVI or the UAE? (raised by @bonaventure-wong)
- Will Airwallex allow Janus Digital to onboard a second organisation for the same group, and is there any route, now or planned, to onboard the UAE entity? (raised by @bonaventure-wong)
- What margin should Janus Global charge local entities on the intercompany invoices for transfer-pricing purposes? (speaker unconfirmed)
- Should Janus Digital continue using Xero at all, or build its own 2026-06-09-finance and reporting layer? (speaker unconfirmed)
- Should clients pay Janus Digital by card on account, as a vendor would demand, or by invoice, as a partner relationship implies? (raised by @bonaventure-wong)

## Blockers

- Peter Swire cannot start working with Janus Digital until Mubadala signs off on the arrangement; his NDA is back and the engagement is structured as hybrid in the meantime. (blocks: [[peter-swire]]; owner: @bonaventure-wong)
- The Cayman holding company cannot be connected up and used until certified incorporation documents clear the regulator, which Bonaventure expects by end of August. (blocks: [[cayman-holding-company-setup]]; owner: @bonaventure-wong)
- Automated per-entity accounting is blocked by Airwallex forcing company registration in a served market before onboarding an entity, which the UAE is not. (blocks: [[airwallex-xero-multi-entity-accounting]]; speaker unconfirmed)
- Runway pressure is constraining the 2026-06-09-finance architecture: with roughly 1.1m in the account against roughly 300k monthly running cost, per-entity account funding was ruled out and the funding round must close by August. (owner: @bonaventure-wong)

## Tool mentions

- [[airwallex]] — primary subject: multi-entity account structure, user permissions, expense and reimbursement routing, Xero sync
- [[xero]] — accounting system of record; one-organisation-per-entity constraint and cross-organisation bank rule limitation
- [[aws]] — pay-as-you-go cloud spend under CTO review, roughly US$5,000 a month of standby waste identified
- [[apple-pay]] — raised as a possible client payment method during the vendor-versus-partner collection discussion

## Topics

- airwallex-multi-entity
- xero-accounting
- intercompany-invoicing
- transfer-pricing
- group-structure
- cash-runway
- keppel-partnership
- esop

## Related

- Vendor: [[airwallex]] — primary subject of the meeting; multi-entity account architecture worked through live
- Vendor: [[xero]] — accounting system of record whose one-organisation-per-entity model drove the decision
- Vendor: [[aws]] — roughly US$5,000 per month of standby waste identified for CTO-led reduction
- Vendor: [[keppel]] — client and partner; POC concluded end of June with an extension letter expected
- Vendor: [[keppel-urban-solutions]] — five-person Keppel entity mandated to drive Keppel's AI strategy; the chosen sales route
- Vendor: [[morgan-stanley]] — Private Equity arm discussed as a partner for their AI acquisition strategy
- Vendor: [[mubadala]] — sign-off required for Peter Swire to work with Janus Digital
- Person: [[peter-swire]] — external legal counsel, Malaysia-based hybrid; advising on BVI versus UAE entity
- Person: [[joyce-woo]] — Airwallex Singapore entity user being moved back to Global; candidate for a reporting dashboard instead
- Person: [[michael-bruck]] — Airwallex approver with Singapore entity access to be removed; said dashboards would be straightforward to build
- Person: [[euclid-wong]] — mentioned in passing as being in Hong Kong
- Project: [[cayman-holding-company-setup]] — incorporated, awaiting certified documents by end of August
- Project: [[airwallex-xero-multi-entity-accounting]] — the ninety-minute working subject of the meeting
- Concept candidate: Intercompany Transfer Pricing — cost-plus-margin invoicing from Global to local entities, to be formalised as policy
- Concept candidate: White Label Platform Partnership — the 'Keppel powered by Janus' engine-not-airframe go-to-market model with a 30/70 efficiency-gain split

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Speaker 2 (Ann): could be more than one person; candidates: `ann`, `ann-greed`. Inferred surname 'greed' is never said in the transcript.
- Unattributed until confirmed: 6 in action items, 1 in blockers, 3 in decisions, 3 in findings, 1 in long horizon, 2 in open questions, 2 in this week

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYM3H2WS87YBMK253114B2T5)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.83
- Rationale: Digest is accurate and well-evidenced (spot-checked ~35 evidence quotes across 0:00-143:04 against the raw transcript, all verbatim-correct) and correctly hedges the Speaker-2-to-Ann-Greed attribution and the unnamed CTO owner. No repair needed to decisions/actions/findings. The main gaps are vault-level: several near-duplicate decisions and open questions already exist from other meetings and should be linked/merged rather than left as parallel pages, and three stub vendor/project pages central to this meeting (Airwallex, Xero, the multi-entity-accounting project) are still empty templates this meeting could substantially fill.
- Transcript coverage: full
- Applied:
  - linked vendors/airwallex.md to sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md
  - linked vendors/xero.md to sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md
  - linked projects/airwallex-xero-multi-entity-accounting.md to sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md
  - linked people/peter-swire.md to sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md
  - linked decisions/keppel-powered-by-janus-engine-model.md to sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md
- Recommended knowledge updates:
  - enrich_existing: vendors/airwallex (0.9)
  - enrich_existing: vendors/xero (0.9)
  - enrich_existing: vendors/aws (0.75)
  - enrich_existing: projects/airwallex-xero-multi-entity-accounting (0.9)
  - enrich_existing: projects/cayman-holding-company-setup (0.75)
  - enrich_existing: people/peter-swire (0.85)
  - link_only: decisions/keppel-powered-by-janus-engine-model (0.8)
  - link_only: decisions/global-pays-all-with-monthly-intercompany-invoicing (0.6)
  - link_only: decisions/partner-with-ex-morgan-stanley-apac-pe-team (0.65)
  - close_question: questions/should-the-group-s-holding-company-sit-in-cayman-or-bvi (0.75)
- Review required:
  - person_merge: people/ann-greed.md - Fireflies did not resolve speaker names; Speaker 2 (the 2026-06-09-finance lead throughout this call) is matched to Ann Greed at medium confidence based on role alone. The existing ann-greed.md page independently corroborates the match (Financial Controller, owns Xero/Airwallex bank-feed and intercompany work, allocates Singapore AWS cost) so the match is very likely correct, but every action item assigned to her in this meeting should stay at medium/flagged confidence, not be asserted as fact, until Fireflies speaker labels are cleaned up or she confirms directly.
  - ambiguous_source: sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md (142:17-143:19) - Speakers 3 and 4 are entirely unidentified and carry the legal/compliance exchange ('I've got some legal stuff... privacy stuff', 'We need compliance to sign off'). The digest correctly avoided attributing this to a named person, but if Fireflies speaker labels are ever re-resolved this exchange should be re-attributed rather than left generic.
  - topic_merge: decisions/keppel-urban-solutions-single-contract-rollout.md and decisions/keppel-powered-by-janus-engine-model.md - Two 'resolved' decision pages, six weeks apart, describe the same Keppel Urban Solutions engine-not-brand / ~30-70 split commercial model. Needs a human call on which is canonical and whether the other should be redirected or archived.
  - topic_merge: questions/should-the-entity-sitting-under-the-cayman-holding-company-be-incorporat.md, questions/in-which-jurisdiction-should-the-company-holding-the-employee-share-opti.md, decisions/esop-held-in-separate-pre-allocated-vehicle.md - Three pages across three meetings (2026-07-10 decision, 2026-07-10 question, 2026-07-28 this meeting) carry what looks like the same unresolved BVI-vs-UAE jurisdiction question for the entity sitting under Cayman. Needs confirmation it is one entity before merging the open questions.
