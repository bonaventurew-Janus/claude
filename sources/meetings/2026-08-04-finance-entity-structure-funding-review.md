---
type: source
source_type: meeting
title: "Finance Weekly: Entity Structure and Funding"
slug: 2026-08-04-finance-entity-structure-funding-review
created: 2026-08-04
captured_by: bonaventure-wong
attendees: [bonaventure-wong, ann-greed]
duration_min: 40
fireflies_id: 01KZ63CYH4CNRWJQB3ZQ1DHE89
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-15T08:28:59Z"
parser_version: 5
summary: "Bonaventure Wong (dialling in from the UK) and Ann Greed ran the Finance weekly across funding status, group entity structure, near-term payments and the shape of the 2026-06-09-finance function"
topics: [entity-structure, uae-free-zone-tax, fundraising, cash-flow, cayman-holdco, airwallex, esop, ai-native-finance]
decisions: [separate-entity-for-ip-holding, tax-scope-limited-to-cayman-holdco-and-subsidiaries, complete-cayman-holdco-before-subsidiary-migration, do-not-pursue-tec-dubai-office-deposit, raise-target-increased-to-ten-million, no-finance-headcount-expansion-for-now]
action_items_count: 9
confidence_overall: high
original_title: Finance
related: [2026-07-14-finance, 2026-07-10-finance-budget-entity-structure-review]
child_meetings: [2026-07-14-finance]
---

# Finance Weekly: Entity Structure and Funding

**Date:** 2026-08-04
**Attendees:** [[bonaventure-wong]], [[ann-greed]]
**Duration:** 40 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KZ63CYH4CNRWJQB3ZQ1DHE89)

---

## Summary

Bonaventure Wong (dialling in from the UK) and Ann Greed ran the Finance weekly across funding status, group entity structure, near-term payments and the shape of the 2026-06-09-finance function. On funding, Bonaventure expects the 3.3M Singapore tranche to land after the 8 August holiday and before month-end - he travels to Singapore on the 17th/18th to close it in person while Joyce Woo preps the counterparties - with a further ~2M targeted before end of September and two more investor conversations (Livingston and Reuben) being locked down that Friday and the following Tuesday. With roughly 1M in the bank against a ~300k monthly burn, August and September are covered, so discretionary disbursement is held until the Singapore money arrives. Ann walked the group structure to test the UAE free-zone position and confirmed the only condition not currently met is the 0% qualifying-income test; Bonaventure scoped her tax work to the Cayman IPO holding company and its operating subsidiaries rather than the upstream HNB Office foundations and 71 Capital Management vehicles, and confirmed a separate company will be incorporated to hold IP rather than converting the existing operating entity. Sequencing was settled: finish the Cayman holdco setup first, then migrate the Singapore, UK and other subsidiaries under it. Operationally, Ascentum and WeWork payments go out, the Airwallex Singapore organisation application was rejected and is being reworked with Sally's manager at Airwallex, and Bonaventure instructed Ann not to reopen the TEC Dubai office deposit (~126,000 already paid) because raising it would invite a claim. Left unresolved: whether qualifying income can be generated before year-end to avoid a five-year lockout, and whether the ESOP needs its own entity.

## Decisions

- [[separate-entity-for-ip-holding]] — Hold IP in a new separate company, not the existing operating entity
- [[tax-scope-limited-to-cayman-holdco-and-subsidiaries]] — Scope tax work to the Cayman holdco and its subsidiaries, not the upstream family structure
- [[complete-cayman-holdco-before-subsidiary-migration]] — Finish the Cayman holdco setup before moving subsidiaries under it
- [[do-not-pursue-tec-dubai-office-deposit]] — Do not reopen the TEC Dubai office deposit with the provider
- [[raise-target-increased-to-ten-million]] — Raise the per-market ask from 5M to 10M
- [[no-finance-headcount-expansion-for-now]] — No expansion of the 2026-06-09-finance team at this stage

## Action items

- [ ] @ann-greed Produce exact office top-up figure (~100,000) for cash-flow cover (due: 2026-08-04)
  - Why: Bonaventure said cash flow is covered until the office top-up is due; the exact figure determines whether the current bank balance suffices before the Singapore tranche arrives.
  - Definition of done: Exact top-up figure with supporting line items sent to Bonaventure.
  - Depends / related: Depends on: current bank balance, outstanding office invoices. Related: budget and cash-outflow pack.
  - Owner reasoning: First-person commitment: Ann volunteered the estimate herself and offered same-day delivery, and Bonaventure accepted.
  - Parent task hint: Finance cash-flow and budget pack
  - Related existing tasks: Cash flow forecast
  - Dedupe search terms: top-up, cash flow, office commitment, Ann Greed
  - Evidence: Ann Greed: So around 100,000. I can get the proper figures for you today?
- [ ] @ann-greed Complete VAT registration review for the UAE entity (due: 2026-08-04)
  - Why: VAT registration is a live compliance obligation for the UAE operating entity and feeds the broader free-zone tax assessment.
  - Definition of done: Registration status confirmed, filed, or blocker documented.
  - Depends / related: Depends on: UAE operating entity documentation. Related: free-zone qualifying-income analysis.
  - Owner reasoning: First-person commitment by Ann with an explicit same-day timeframe.
  - Parent task hint: UAE tax and compliance workstream
  - Dedupe search terms: VAT registration, UAE, tax compliance, Ann Greed
  - Evidence: Ann Greed: I'll look at the VAT registration today, budgets, the cash outflow.
- [ ] @ann-greed Send Bonaventure the budget and cash-outflow pack
  - Why: Bonaventure makes the spend calls personally and asked Finance to prepare the view of what should and should not be spent while funding is in flight.
  - Definition of done: Budget and cash-outflow document delivered showing committed vs discretionary spend and runway against ~300k monthly burn.
  - Depends / related: Depends on: Bonaventure's review, vendor and payroll commitments, Xero data. Related: separate entity budgets decision.
  - Owner reasoning: Ann committed to it in the first person in the same breath as the VAT work; Bonaventure separately named it as the most valuable thing Finance can give him.
  - Parent task hint: Finance cash-flow and budget pack
  - Related existing tasks: Cash flow forecast, separate-entity-budgets
  - Dedupe search terms: budget, cash outflow, burn rate, runway
  - Evidence: Bonaventure Wong: the more you can help prepare that what we're looking at, what we should be spending, what we shouldn't be spending right now.
- [ ] @ann-greed Compile tax and financial-statement deadlines for all current entities
  - Why: The group is adding a Cayman holdco and migrating subsidiaries; a filing calendar prevents missed statutory deadlines during the restructure.
  - Definition of done: List of all current entities with tax and financial-statement deadlines shared with Bonaventure.
  - Depends / related: Depends on: entity register, local advisors. Related: Cayman holdco setup, free-zone qualifying-income timing.
  - Owner reasoning: First-person commitment by Ann.
  - Parent task hint: UAE tax and compliance workstream
  - Related existing tasks: xero-entity-setup
  - Dedupe search terms: filing deadlines, financial statements, tax calendar, entity register
  - Evidence: Ann Greed: And then I'll look at all the tax and the financial statement deadlines for our current.
- [ ] @bonaventure-wong Release the Ascentum and WeWork payments (due: 2026-08-04; raised by @ann-greed)
  - Why: These two payments are carved out of the general hold on disbursements pending the Singapore tranche and must be released now.
  - Definition of done: Both payments sent and reconciled in Xero.
  - Depends / related: Depends on: Ann Greed for payment details, available bank balance. Related: hold on discretionary disbursements.
  - Owner reasoning: Ann confirmed the payments as Bonaventure's to make and he acknowledged it, separately saying he would pay the WeWork item immediately.
  - Parent task hint: Weekly payment run
  - Dedupe search terms: Ascentum, WeWork, payment run
  - Evidence: Bonaventure Wong: So yeah, I'll pay the rework thing now
- [ ] @ann-greed Get the Airwallex Singapore organisation approved via Sally's manager
  - Why: The Airwallex Singapore organisation was rejected, leaving the Singapore entity without a payment rail while the 3.3M tranche is being closed.
  - Definition of done: Singapore organisation live on Airwallex, or refusal confirmed and an alternative provider proposed.
  - Depends / related: Depends on: Sally and her manager at Airwallex, Singapore entity documents. Related: Singapore treasury vehicle and consolidation decisions.
  - Owner reasoning: Ann is already the contact point with Airwallex and described the escalation in the first person; Bonaventure acknowledged and left it with her.
  - Parent task hint: Singapore entity banking and treasury setup
  - Related existing tasks: singapore-treasury-vehicle, singapore-treasury-consolidation
  - Dedupe search terms: Airwallex, Singapore organisation, Sally, payment rail
  - Evidence: Ann Greed: hopefully she can set it up or she can get it approved because I know it was rejected.
- [ ] @ann-greed Retrieve last week's recording to recover the ESOP instruction (raised by @bonaventure-wong)
  - Why: The ESOP work stalled because the original instruction was not captured; the recording resolves it without another round trip.
  - Definition of done: ESOP instruction written down and the separate-entity question answered.
  - Depends / related: Depends on: prior Finance weekly recording. Related: entity structure programme.
  - Owner reasoning: Direct delegation: Ann said she could not recall the instruction and Bonaventure told her to go back to the recording for it.
  - Parent task hint: ESOP structuring
  - Dedupe search terms: ESOP, employee share option, prior call recording
  - Evidence: Ann Greed: I remember last week you. You were saying that we need to look at Aesop, but I. I don't know what you said after that.
- [ ] @ann-greed Verify the extra ~13k WeWork charge on the Dubai office (raised by @bonaventure-wong)
  - Why: Bonaventure does not believe the extra charge was agreed; unlike the TEC deposit this is a live contract, so it is worth challenging.
  - Definition of done: Charge matched to an agreed contract term or formally disputed with WeWork.
  - Depends / related: Depends on: WeWork contract and correspondence, Bonaventure on what was verbally agreed. Related: Dubai office footprint.
  - Owner reasoning: Direct delegation from Bonaventure to Ann, given immediately after he told her to leave the TEC deposit alone and redirect her attention to this item instead.
  - Parent task hint: Dubai office cost review
  - Related existing tasks: onboard-local-entity-to-wework-first
  - Dedupe search terms: WeWork, Dubai office, extra charge, contract terms
  - Evidence: Bonaventure Wong: Is that really what was the discussion or. I don't think that was a discussion.
- [ ] @bonaventure-wong Send Ann the HNB foundation statements (raised by @ann-greed)
  - Why: The HNB foundations own Janus Digital Global Holding, so their statements determine whether the participation exemption and free-zone position are affected upstream.
  - Definition of done: Ann holds the HNB Office 1 and 2 foundation statements.
  - Depends / related: Depends on: Bonaventure, HNB foundation administrators. Related: Cayman holding company setup.
  - Owner reasoning: Bonaventure had previously offered to send them and confirmed again when Ann chased; the documents sit with him and the foundations, not with Finance.
  - Parent task hint: Group tax position review
  - Related existing tasks: cayman-island-holding-company-setup
  - Dedupe search terms: HNB statements, foundation, participation exemption, shareholder structure
  - Evidence: Ann Greed: why were you going to send me the H and B statements? Bonaventure Wong: Because they own the companies.

## 🎯 This week

- @bonaventure-wong Lock down the two remaining investor conversations, Livingston on Friday and Reuben the following Tuesday, as part of the additional ~5M being worked over the next couple of weeks.
- @joyce-woo Meet the Singapore counterparties this week to prepare the 3.3M tranche ahead of Bonaventure's own visit on the 17th/18th. (raised by @bonaventure-wong)
- @ann-greed Get payment connectivity set up for the Cayman entity so it can transact once the structure is in place. (raised by @bonaventure-wong)
- @bonaventure-wong Treat funding as the top priority for the next six days, focused on the UK, before returning for a day or two and travelling to Singapore.
- @bonaventure-wong Meet Peter, the chief legal officer, and close out the points he pushed back on.

## 🏔️ Long horizon

- Move the infrastructure across and decouple from the current tech stack by the end of the year, with the engineering shape determined by whether the Spain and Malaysia hires come on board. (owner: @bonaventure-wong; horizon: quarter)
- Be operationally prepared in ten countries by December, using Singapore as the template market complete with a local board, transparency and regulatory compliance, then replicating that template into the second and third markets. (owner: @bonaventure-wong; horizon: quarter)
- Build Finance as an AI-native department: automated payroll, structured data pushed to a board-ready portal, and a small team running a global operation across all satellite offices from one seat in Dubai. (owner: @ann-greed; horizon: year)
- Commercialise the group's own back-office and knowledge processes as a service to clients, on the basis that each department productises what it builds internally. (owner: @bonaventure-wong; horizon: year)
- Recruit a CFO to lead Finance; the Australia-based candidate is now willing to talk, which would relieve Bonaventure of the treasury and cash-flow load he currently carries. (owner: @bonaventure-wong; horizon: quarter)
- Stand up a proper treasury function; it is currently deferred while the company runs on cash-flow management and fundraising alone. (owner: @bonaventure-wong)
- Document how the already carved-out ESOP pool will be distributed, with actual distribution not expected for at least a year. (owner: @bonaventure-wong; horizon: year)
- Fill the missing revenue leadership role; Bonaventure named the absence of a revenue person as the key gap alongside the AI Office and marketing searches already running. (horizon: quarter)

## Findings

- The only UAE free-zone condition the group currently fails is the 0% qualifying-income test; every other condition is met. (stated by @ann-greed)
- Group ownership runs: HNB Office 1 Foundation (Cayman, family-held, historically under Howard's name) holds 76.3% and 71 Capital Management holds 15%; HNB Office 2 Foundation owns HNB2 Janus Digital Global (ADGM), of which 71 Capital Management holds 1%. The foundations hold no investments or income of their own and exist solely to hold shares in Janus Digital Global Holding (Cayman). (stated by @bonaventure-wong; confidence: medium)
- Bonaventure deliberately retains controlling voting shares in the structure, and any future replacement investor brought in when the family exits will receive economic rights without voting rights. (stated by @bonaventure-wong)
- Cash position: roughly 1M in the bank against a burn of about 300k per month, covering August and September; the 3.3M Singapore tranche is expected after the 8 August holiday and before month-end, with a further ~2M targeted before end of September. (stated by @bonaventure-wong)
- The Airwallex Singapore organisation application was rejected; Ann has escalated to Sally's manager at Airwallex. (stated by @ann-greed)
- A deposit of roughly 126,000 was already paid to the TEC Dubai office provider and is being written off in practice rather than pursued; a separate invoice Ann had been holding turned out to be unrelated to Janus. (stated by @ann-greed)
- Xero is becoming problematic for the group's needs, though the pressure is limited for now because the company is not yet running audits. (stated by @bonaventure-wong; confidence: medium)
- Proving a single country-entity template before replicating it is the chosen route to a ten-country footprint: the group intends to run Singapore, the UK and eight further markets from one seat in Dubai with no local back office, and to derive budget and headcount for every subsequent market from that first template. (stated by @bonaventure-wong)
- Payroll currently takes about half an hour a month and should be automated; Bonaventure's stated guardrail is that AI can run the process but human judgement stays on top of it because AI makes mistakes. (stated by @bonaventure-wong; confidence: medium)
- Hiring posture: the company will pay 10-20% above market for experienced people, explicitly on the basis that it is buying knowledge of where the risks and failure modes are rather than raw execution capacity. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Can the group generate qualifying income in the free-zone entity before the end of the year to avoid being locked out of the 0% regime for five years? (raised by @ann-greed)
- Does the ESOP require its own legal entity, or can the carved-out pool be documented and distributed from an existing entity? (raised by @bonaventure-wong)
- Which entity becomes the free-zone operating company once IP is separated, and what activity does it need to carry? (raised by @bonaventure-wong)

## Blockers

- All discretionary payments are held until the 3.3M Singapore tranche lands; nothing downstream moves before then. (owner: @bonaventure-wong)
- The Singapore tranche cannot close until Bonaventure is physically in Singapore on the 17th/18th, because the counterparties insist on meeting him despite Joyce Woo's prep meetings. (owner: @bonaventure-wong)
- The rejected Airwallex Singapore organisation leaves the Singapore entity without a working payment rail. (blocks: [[singapore-treasury-vehicle]]; owner: @ann-greed)
- Subsidiary migration cannot start until the Cayman holding entity is fully set up; the work is strictly sequential. (blocks: [[cayman-island-holding-company-setup]]; owner: @ann-greed)

## Tool mentions

- [[airwallex]] — Singapore organisation application rejected, being reworked with the account manager's superior
- [[xero]] — flagged as becoming problematic for the group's accounting needs
- [[wework]] — Dubai office provider; payment due and an unexplained extra charge of roughly 13,000 to verify
- [[tec-business-centres]] — Dubai office provider holding a ~126,000 deposit the company has decided not to pursue
- [[ascentum]] — vendor with a payment released the same day
- [[fireflies]] — used as the fallback record when the prior week's ESOP instruction could not be recalled

## Topics

- entity-structure
- uae-free-zone-tax
- fundraising
- cash-flow
- cayman-holdco
- airwallex
- esop
- ai-native-finance

## Related

- Decision: [[cayman-island-holding-company-setup]] — the Cayman holdco discussed here is the entity from that decision
- Decision: [[singapore-treasury-vehicle]] — Singapore payment rail and entity discussed
- Decision: [[singapore-treasury-consolidation]] — Singapore subsidiary migration under the holdco
- Decision: [[xero-entity-setup]] — Xero flagged as becoming problematic as entity count grows
- Decision: [[stay-on-xero]] — prior platform decision implicitly reopened
- Decision: [[entity-separation-clarity]] — operating entity vs IP entity separation revisited
- Decision: [[onboard-local-entity-to-wework-first]] — WeWork Dubai office charges reviewed
- Vendor: [[airwallex]] — Singapore organisation rejected; escalation in progress
- Vendor: [[xero]] — accounting platform called problematic
- Vendor: [[wework]] — Dubai office payment and disputed extra charge
- Vendor: [[tec-business-centres]] — deposit deliberately not pursued
- Vendor: [[ascentum]] — payment released same day
- Vendor: [[morgan-stanley]] — met to open further market access in Malaysia (transcribed as 'morbid Stanley')
- Person: [[joyce-woo]] — prepping the Singapore counterparties ahead of the 3.3M tranche
- Person: [[andrew-soane]] — named as CMO; redirected toward commercialisable work beyond the model
- Person: [[emma-mccall]] — cited as an example of a more customer-facing, more demanding department
- Person: [[john-austin]] — infrastructure lead; being brought to Singapore to discuss converting to full time
- Person: [[sally-airwallex]] — Airwallex contact handling the Singapore organisation application
- Concept candidate: Qualifying Free Zone Person — the UAE 0% regime whose qualifying-income test the group currently fails
- Concept candidate: Ai Native Department — the operating model Bonaventure wants Finance to adopt

## Related meetings

- follow-up: [[2026-07-14-finance]] — Ann referred back to the previous Finance weekly where Bonaventure raised ESOP; 2026-07-14 is the most recent prior Finance weekly in the vault
- related: [[2026-07-10-finance-budget-entity-structure-review]] — same entity-structure and budget workstream continued here

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KZ63CYH4CNRWJQB3ZQ1DHE89)
