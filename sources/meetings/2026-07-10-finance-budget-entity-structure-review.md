---
type: source
source_type: meeting
title: Finance Budget and Entity Structure Review
slug: 2026-07-10-finance-budget-entity-structure-review
created: 2026-07-10
captured_by: bonaventure-wong
attendees: [bonaventurew, anng, bonaventure-wong, ann-greed]
duration_min: 168
fireflies_id: 01KX5FX3G8WA244MPV6W93VGEP
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-14T13:45:42Z"
parser_version: 5
summary: "Bonaventure Wong and financial controller Ann Greed ran their regular 2026-06-09-finance session in two halves: group entity and capital structure, then a line-by-line walkthrough of the 2026 H2 budget"
topics: [h2-budget, holdco-opco-structure, cayman-incorporation, airwallex-xero-integration, fundraising, esop, headcount-planning, entity-tax]
decisions: [cayman-holdco-board-separate-from-opco-board, esop-held-in-separate-pre-allocated-vehicle, book-wonder-project-revenue-in-uae-entity, raise-more-per-market-rather-than-dilute-further, one-xero-organisation-per-legal-entity, defer-cfo-and-hq-support-hires]
action_items_count: 15
confidence_overall: medium
original_title: Finance
---

# Finance Budget and Entity Structure Review

**Date:** 2026-07-10
**Attendees:** [[bonaventurew]], [[anng]], [[bonaventure-wong]], [[ann-greed]]
**Duration:** 168 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KX5FX3G8WA244MPV6W93VGEP)

---

## Summary

Bonaventure Wong and financial controller Ann Greed ran their regular 2026-06-09-finance session in two halves: group entity and capital structure, then a line-by-line walkthrough of the 2026 H2 budget. On structure, the Cayman holding company is still not incorporated, which is holding up the USD 5M SIG investment into the Singapore operating company and also holding up Joyce Woo's payment; Bonaventure wants the Cayman HoldCo board kept separate from the DWTC operating company board, needs a power of attorney per market because local CEOs hold operating autonomy, and plans a separate vehicle to hold a pre-allocated HoldCo ESOP with the jurisdiction (UAE versus BVI) still undecided. He also flagged a 400,000 personal injection that must be documented as cash or shares, a tax penalty on HNB Janus 1 he will contest, and a fundraising posture of roughly USD 5M per market where the raise size increases for large markets such as the UK rather than the 10 percent stake being lowered, targeting at least USD 20M signed by year end. On budget, actuals through June are about USD 1.7M, the budget is currently not enforced, and Ann will finish the July to December forecast after meeting Euclid Wong, Michael Bruck and Theresa Wong; the CFO, EA and head-of-office hires are deferred, the 350 per month legal AI subscription is being cancelled, and compliance is still unsourced after the Mauritius provider quoted too high. The main systems problem is that Airwallex cannot map multiple legal entities into separate Xero organisations, so each entity needs its own Airwallex organisation connected to its own Xero organisation; Ann created a standalone Xero account by mistake and will rebuild it as a sub-organisation, and will take a crash course with both vendors next week. Left unresolved: which entity legally controls the 5M once it lands, the ESOP jurisdiction, the shares-versus-cash treatment of the 400,000, and whether Peter Sawat joins as full-time General Counsel or part-time with equity.

## Decisions

- [[cayman-holdco-board-separate-from-opco-board]] — Keep the Cayman HoldCo board separate from the DWTC operating company board
- [[esop-held-in-separate-pre-allocated-vehicle]] — Hold the ESOP in a separate company with a pre-allocated pool
- [[book-wonder-project-revenue-in-uae-entity]] — Book the Wonder project in the UAE entity and keep UAE allocations in the books now
- [[raise-more-per-market-rather-than-dilute-further]] — Increase the per-market raise size instead of lowering the equity stake
- [[one-xero-organisation-per-legal-entity]] — Use one Xero organisation per legal entity under a single parent account
- [[defer-cfo-and-hq-support-hires]] — Defer the CFO and HQ support hires

## Action items

- [ ] @bonaventure-wong Send HNB bank statement for the 3.5M injection to Ann Greed (raised by @ann-greed)
  - Why: Ann cannot reconcile the 3.5 million capital injection without the HNB bank statement, which blocks closing the trial balance.
  - Definition of done: HNB statement shared with Ann Greed and the 3.5 million injection reconciled in Xero.
  - Depends / related: Depends on Bonaventure Wong providing HNB account access or an exported statement. Related to the 71 Capital and HNB account naming clean-up in the trial balance.
  - Owner reasoning: Ann asked directly for the statement and Bonaventure committed in the first person to provide it; he is the only one with access to the HNB account.
  - Parent task hint: Finance reconciliation - capital injections
  - Related existing tasks: 2026 H2 budget and reconciliation
  - Dedupe search terms: HNB, statement, 3.5 million, reconcile, injection
  - Evidence: Bonaventure Wong: Yeah, I'll give you that statement.
- [ ] @ann-greed Run a crash-course call with Airwallex on entity mapping and RFQs (due: 2026-07-17)
  - Why: Airwallex and Xero frontline support have not understood the intercompany entity requirement, and an external hire would contact the same teams.
  - Definition of done: Sessions completed with both vendors and the supported entity-to-organisation mapping documented for the 2026-06-09-finance team.
  - Depends / related: Depends on the H2 budget draft being completed first. Related to the one-Xero-organisation-per-entity decision and the Singapore Xero rebuild.
  - Owner reasoning: First-person commitment by Ann; she explicitly rejected hiring an external specialist on the grounds they would end up calling the same vendor support.
  - Parent task hint: Airwallex to Xero multi-entity sync
  - Related existing tasks: Airwallex to Xero multi-entity sync
  - Dedupe search terms: Airwallex, Xero, entity mapping, crash course, RFQ
  - Evidence: Ann Greed: let me just get like a two hour crash course on Air Wallace and then it'll be in my head.
- [ ] @ann-greed Rebuild the Singapore Xero entity as a sub-organisation and re-upload the CSV (raised by @bonaventure-wong)
  - Why: Singapore was set up as a standalone Xero account rather than an organisation under the parent login, which wastes usernames and cannot be administered centrally.
  - Definition of done: Singapore organisation exists under the parent Xero account with the CSV uploaded and the duplicate standalone account deleted.
  - Depends / related: Depends on Xero parent account access. Related to the decision to run one Xero organisation per legal entity and to the Airwallex connection work.
  - Owner reasoning: Bonaventure pointed out the sub-organisation path and Ann committed in the first person to redo it; she owns the Xero setup and already holds the CSV.
  - Parent task hint: Airwallex to Xero multi-entity sync
  - Related existing tasks: Airwallex to Xero multi-entity sync
  - Dedupe search terms: Xero, Singapore, sub-organisation, CSV, duplicate account
  - Evidence: Ann Greed: let me look at that and do it properly and then we can get rid of this one.
- [ ] @bonaventure-wong Cancel the 350 per month legal AI subscription (raised by @ann-greed)
  - Why: The legal AI subscription costs 350 per month and has never been used; subscription creep was called out as a growing budget problem.
  - Definition of done: Subscription cancelled and the line removed from the H2 budget forecast.
  - Depends / related: Depends on Bonaventure Wong's subscription account. Related to the broader IT and infrastructure subscription spend review.
  - Owner reasoning: Ann surfaced the line in the budget and Bonaventure committed in the first person to remove it himself; the subscription sits on his account.
  - Parent task hint: Software subscription review
  - Related existing tasks: Software subscription review
  - Dedupe search terms: legal AI, subscription, 350 per month, cancel
  - Evidence: Bonaventure Wong: Also, Let me take it off now. I'll cheque it off.
- [ ] @ann-greed Complete the July to December budget forecast and share the file with Bonaventure (due: 2026-07-17)
  - Why: Actuals stop at June and total spend is already about 1.7 million; the forecast is what makes budget enforcement and the year-end capital requirement real.
  - Definition of done: July to December forecast complete on every department tab and the file shared with Bonaventure Wong.
  - Depends / related: Depends on budget review meetings with Euclid Wong, Michael Bruck, Theresa Wong, Andrew Soane and Joyce Woo. Related to the Singapore travel and UAE entity allocation items.
  - Owner reasoning: First-person commitment by Ann, who built the budget model and owns consolidation; Bonaventure separately asked whether the file had been shared with him.
  - Related existing tasks: 2026 H2 budget
  - Dedupe search terms: H2 budget, forecast, July to December, department tabs
  - Evidence: Ann Greed: I would just want to go meet the teams and just have the draught one and I'll share it with you
- [ ] @ann-greed Review the technology and AI Office budget lines with Euclid Wong and Michael Bruck (due: 2026-07-10)
  - Why: Technology and AI Office lines are draft only and the forecast cannot be closed until their owners confirm headcount and spend.
  - Definition of done: Both budget owners have signed off their tabs and the numbers are locked into the July to December forecast.
  - Depends / related: Depends on Euclid Wong and Michael Bruck availability. Related to the open DevOps engineer headcount question under the PJ office.
  - Owner reasoning: First-person commitment by Ann; she has the drafts prepared and named both people as the reviewers she is meeting the same day.
  - Parent task hint: 2026 H2 budget
  - Related existing tasks: 2026 H2 budget
  - Dedupe search terms: technology budget, AI Office, Euclid Wong, Michael Bruck, PJ office
  - Evidence: Ann Greed: Euclid to go through this today because. Yeah, I'll meet them today to go through it.
- [ ] @ann-greed Confirm the HR budget lines with Theresa Wong
  - Why: HR budget actuals stop at June and the second-half forecast is missing from the consolidated model.
  - Definition of done: HR tab has a July to December forecast confirmed by Theresa Wong.
  - Depends / related: Depends on Theresa Wong. Related to the salary comparables check on the marketing budget and to the deferred HQ hires.
  - Owner reasoning: First-person commitment by Ann as the budget consolidator; Theresa owns the HR numbers but Ann owns getting them in.
  - Parent task hint: 2026 H2 budget
  - Related existing tasks: 2026 H2 budget
  - Dedupe search terms: HR budget, Theresa Wong, forecast, headcount
  - Evidence: Ann Greed: And then I need to connect with Teresa on the budget for hr.
- [ ] @ann-greed Check the proposed marketing salary budget against HR comparables (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Marketing raised its salary line to around 400,000 for a director and a manager, and Bonaventure wants it benchmarked before it enters the forecast.
  - Definition of done: Proposed marketing salaries benchmarked against HR comparables and the marketing tab updated accordingly.
  - Depends / related: Depends on Andrew Soane's submission and HR comparables from Theresa Wong. Related to the compensation weighting approach Bonaventure described.
  - Owner reasoning: Direct instruction from Bonaventure during Ann's walkthrough of the marketing tab; she holds Andrew's submission, but the instruction did not name her explicitly.
  - Parent task hint: 2026 H2 budget
  - Related existing tasks: 2026 H2 budget, Marketing budget review
  - Dedupe search terms: marketing budget, salary comparables, Andrew Soane, marketing director
  - Evidence: Bonaventure Wong: Cheque with HR for comparables and all that and just make sure.
- [ ] @ann-greed Add the August Singapore rotation travel cost to the Singapore travel budget (raised by @bonaventure-wong)
  - Why: Employees rotate to Singapore in August for up to a week each and the cost had no home in the budget model.
  - Definition of done: August rotation travel costed into the Singapore travel line of the H2 budget.
  - Depends / related: Depends on the Singapore POC and training schedule and on Joyce Woo for the Singapore entity view. Related to the roughly 250,000 already spent on Singapore this year.
  - Owner reasoning: Ann asked where the cost should sit and Bonaventure gave a direct instruction; Ann owns the budget model.
  - Parent task hint: 2026 H2 budget
  - Related existing tasks: 2026 H2 budget, Singapore entity budget
  - Dedupe search terms: Singapore travel, August rotation, travel bucket, POC
  - Evidence: Bonaventure Wong: Put it into the travel bucket in Singapore.
- [ ] @ann-greed Get a role definition for the DevOps engineer headcount under the PJ office (raised by @bonaventure-wong)
  - Why: An unexplained development operations engineer headcount appears under the PJ office and neither Bonaventure nor Ann could identify it.
  - Definition of done: Role scope and reporting line documented, and the headcount confirmed or removed from the PJ office budget.
  - Depends / related: Depends on Euclid Wong and the PJ office. Related to the extra PJ headcount added for the hotel engagement.
  - Owner reasoning: Ann said she would get more information and Bonaventure confirmed the instruction; neither of them could identify the role.
  - Parent task hint: 2026 H2 budget
  - Related existing tasks: 2026 H2 budget
  - Dedupe search terms: DevOps engineer, PJ office, headcount, role scope
  - Evidence: Bonaventure Wong: Yeah, get more information about that.
- [ ] @bonaventure-wong Meet Peter Sawat on Monday about the General Counsel role (due: 2026-07-13; raised by @ann-greed)
  - Why: The outstanding NDA and the legal workstream are waiting on a general counsel, and terms with Peter Sawat are unresolved between part-time with equity and full-time.
  - Definition of done: Terms agreed with Peter Sawat or the search reopened, and the NDA review assigned to a named owner.
  - Depends / related: Depends on Peter Sawat's availability and his exit from Mubadala. Related to the pending NDA and to entity documentation work across markets.
  - Owner reasoning: First-person commitment by Bonaventure in response to Ann asking about the outstanding NDA; the relationship with Peter is his.
  - Parent task hint: Legal counsel hire
  - Related existing tasks: Legal counsel hire
  - Dedupe search terms: Peter Sawat, general counsel, NDA, Mubadala, legal hire
  - Evidence: Bonaventure Wong: I want to wait until Peter comes. I need to talk to him on Monday.
- [ ] @bonaventure-wong Contest the HNB Janus 1 tax penalty (raised by @ann-greed)
  - Why: HNB Janus 1 received a tax penalty notice; the entity holds shares in the company so an open compliance issue matters ahead of new investment.
  - Definition of done: Waiver request filed and the outcome recorded against the entity.
  - Depends / related: Depends on the corporate service providers who handled the filings. Related to the HNB statement needed for the 3.5 million reconciliation.
  - Owner reasoning: First-person commitment by Bonaventure when Ann raised the penalty email; he holds the relationship with the service providers.
  - Parent task hint: Entity compliance and filings
  - Related existing tasks: Entity compliance and filings
  - Dedupe search terms: HNB Janus 1, tax penalty, waiver, service providers
  - Evidence: Bonaventure Wong: I'll ask for forgiveness and such because of the one and everything that went, you know.
- [ ] @bonaventure-wong Document the 400,000 shareholder injection into the business
  - Why: Bonaventure injected 400,000 personally and it is currently undocumented; it forms part of the 3.9 total and would be a diligence issue with outside investors on the register.
  - Definition of done: Signed document recording the 400,000 and whether it is repaid in cash or converted to shares.
  - Depends / related: Depends on a family decision on treatment and on legal counsel being engaged. Related to the HNB 3.5 million injection reconciliation and the pending general counsel hire.
  - Owner reasoning: First-person statement by Bonaventure, who put the money in and said the treatment depends on his family's decision.
  - Parent task hint: Entity and capital documentation
  - Related existing tasks: Entity and capital documentation
  - Dedupe search terms: 400000 injection, shareholder loan, shares or cash, capital documentation
  - Evidence: Bonaventure Wong: That needs to be documented.
- [ ] @bonaventure-wong Finalise Cayman HoldCo incorporation and link it to the Singapore entity
  - Why: The 5 million investment cannot be wired and Joyce Woo cannot be paid until the Cayman holding company is incorporated and linked to the Singapore entity.
  - Definition of done: Cayman HoldCo incorporated, Singapore entity held beneath it, and the 5 million received.
  - Depends / related: Depends on the Cayman corporate agents who had wiring problems and on SIG. Related to the open question of which entity may deploy the cash, and to Joyce Woo's withheld payment.
  - Owner reasoning: First-person commitment by Bonaventure, who is currently the sole shareholder and is dealing with the Cayman agents directly.
  - Parent task hint: Group entity structure
  - Related existing tasks: Group entity structure
  - Dedupe search terms: Cayman, HoldCo, Singapore entity, 5 million, SIG
  - Evidence: Bonaventure Wong: So I got to connect them from the Singapore up to that Cayman.
- [ ] @bonaventure-wong Obtain power of attorney for each operating market
  - Why: Local CEOs have operating autonomy because they are hired by the local company, and board oversight alone does not let Bonaventure act; power of attorney exists only for the DWTC entities today.
  - Definition of done: Signed power of attorney for Bonaventure in each operating market plus a drafted intercompany operator contract from DWTC.
  - Depends / related: Depends on legal counsel being engaged and on each local company being formed. Related to the HoldCo and OpCo board separation decision and to keeping tax control in the UAE.
  - Owner reasoning: First-person statement of need by Bonaventure; he currently holds power of attorney only for the DWTC entities and is the intended attorney.
  - Parent task hint: Group entity structure
  - Related existing tasks: Group entity structure
  - Dedupe search terms: power of attorney, local CEO, DWTC, operator contract, market governance
  - Evidence: Bonaventure Wong: I need power attorney at least for every market to make any decisions that the CEO can't.

## 🎯 This week

- @bonaventure-wong Meet the chairman and the head of Morgan Stanley investment banking for Asia Pacific, together with William and Andrew, to progress the REIT and private equity opportunity.
- @bonaventure-wong Push the Cayman incorporation to completion in the next couple of weeks so the 5 million can land and Joyce Woo can be paid.
- @Ann Greed and Bonaventure Wong Register the Global entity for tax locally so input tax refunds can be reclaimed. (raised by @ann-greed)
- @bonaventure-wong Host William on Wednesday and prepare for the end-of-July Paris trip intended to close the European investment.

## 🏔️ Long horizon

- Get at least 20 million signed and booked by year end even if the markets are not yet operational, because only one quarter of selling time remains after the summer. (owner: @bonaventure-wong; horizon: quarter)
- Build the UAE entity into the revenue-carrying vehicle for the Wonder project so a 5 to 10 percent stake can be sold at a materially higher implied valuation. (owner: @bonaventure-wong; horizon: year)
- Move 2026-06-09-finance operations onto autonomous agents, with meeting recordings feeding Monday.com task and budget updates and a daily dashboard replacing manual bookkeeping. (owner: @bonaventure-wong; horizon: quarter)
- Regionalise investor relations so Joyce Woo runs follow-up across Asia and William covers Europe, leaving Bonaventure to appear only at the start and the close of each raise. (owner: @bonaventure-wong; horizon: quarter)
- Use the sister company's private equity owner as an AI proof point inside a two to three year transformation, positioning the underlying asset data for a REIT that long-term pension money can buy into. (owner: @bonaventure-wong; horizon: year)
- Hire commercial officers on the ground market by market rather than a single global commercial leader, with R&D hiring under the AI Office deferred roughly a year. (owner: @bonaventure-wong; horizon: year)

## Findings

- Airwallex cannot map several legal entities to separate Xero organisations from one account; each entity needs its own Airwallex organisation connected to its own Xero organisation, and Airwallex support confirmed there is no alternative. (stated by @ann-greed)
- Board oversight does not give Bonaventure operating authority in local markets: local CEOs are hired by the local company and hold autonomy, and power of attorney currently exists only for the DWTC entities. (stated by @bonaventure-wong)
- Group spend is roughly 1.7 million of actuals through June 2026, with the HQ and corporate line alone at about 500,000 for January to June. (stated by @ann-greed)
- The budget is currently not enforced, so departmental overspend such as the luncheon passes unchecked; Bonaventure treats a 10 to 12 percent variance as acceptable but a 30 percent variance as evidence the owner does not know their budget. (stated by @bonaventure-wong)
- Xero's global price rose to 75 because the promotional rate ended, and Singapore is currently at 15 on an 80 percent discount that expires on 3 September. (stated by @ann-greed; confidence: medium)
- Airwallex now lets cardholders request a card limit increase in-app, but approval still requires an administrator to open the card and edit the limit manually; raising the limit directly auto-cancels the pending request. (stated by @bonaventure-wong; confidence: medium)
- Airwallex offers a Global Treasury product the team had not been aware of, which Bonaventure discovered live during the call. (stated by @bonaventure-wong; confidence: medium)
- Investors are currently subscribing into the local operating companies rather than the holding company, which Bonaventure sees as capping his own upside and complicating dilution. (stated by @bonaventure-wong; confidence: medium)
- Compliance support is still unsourced because the Mauritius provider quoted came in too expensive; Bonaventure is meeting alternative providers and wants quotes. (stated by @bonaventure-wong; confidence: medium)
- Ann believes Emma may be under-supported on the training programme and unsure what she needs from the team, while Theresa Wong has reported Emma is fully up to speed; Bonaventure's position is that the source material is already in Obsidian and Emma only needs to define the programme format and standard. (stated by @ann-greed; confidence: low)

## Open questions

- Once the 5 million lands in the Singapore operating company, which entity actually has the legal right to deploy that cash? (raised by @bonaventure-wong)
- In which jurisdiction should the company holding the employee share option pool be incorporated, UAE or BVI? (raised by @bonaventure-wong)
- Should Bonaventure's 400,000 injection be repaid in cash or converted into shares? (raised by @bonaventure-wong)
- Will Peter Sawat join as a full-time General Counsel or only part-time with equity? (raised by @bonaventure-wong)
- Does the company need a COO now that Bonaventure is spending more time outside the business than inside it? (raised by @bonaventure-wong)

## Blockers

- The 5 million SIG investment cannot be wired because the Cayman holding company incorporation is not finalised. (blocks: [[group-entity-structure]]; owner: @bonaventure-wong)
- Joyce Woo's payment is being withheld until the Cayman setup completes. (blocks: [[joyce-woo]]; owner: @bonaventure-wong)
- Ann Greed cannot investigate the Global FCD billing increase because she has no access to that Xero billing account. (owner: @bonaventure-wong)
- Ann Greed cannot reconcile the 3.5 million injection until Bonaventure supplies the HNB bank statement. (owner: @bonaventure-wong)
- The outstanding NDA review is parked until Peter Sawat is engaged as legal counsel. (owner: @bonaventure-wong)

## Tool mentions

- [[airwallex]] — group expense and card platform, and the constraint on multi-entity sync to the ledger
- [[xero]] — accounting ledger; per-entity organisations, promotional pricing ending, and intercompany invoicing limits
- [[monday-com]] — target project management system for autonomous task and budget updates driven by meeting recordings
- [[obsidian]] — company memory where paperwork and transfers are stored for the CTO and the training programme to query

## Topics

- h2-budget
- holdco-opco-structure
- cayman-incorporation
- airwallex-xero-integration
- fundraising
- esop
- headcount-planning
- entity-tax

## Related

- Person: [[joyce-woo]] — payment withheld pending Cayman setup; candidate to run investor relations for the region
- Person: [[theresa-wong]] — owns the HR budget lines and reported that Emma is up to speed on the training programme
- Person: [[andrew-soane]] — submitted an updated marketing budget adding a director and manager at around 400,000
- Person: [[euclid-wong]] — meeting Ann the same day to review the technology and PJ office budget
- Person: [[michael-bruck]] — meeting Ann the same day to review the AI Office budget
- Person: [[peter-sawat]] — Mubadala general counsel being recruited for the legal role; the NDA review waits on him
- Person: [[john-cto]] — newly started CTO based in Australia, surname not stated in the transcript
- Person: [[william]] — consultant closing the UK investment, paid in local company equity, intended Europe investor relations lead
- Person: [[steve-grey]] — platform office lead expected to start in August
- Person: [[emma]] — leads the training programme; trainer headcount in every market sits under her
- Person: [[matthew]] — recruiter starting on the Monday after the meeting
- Vendor: [[airwallex]] — expense platform, card limits, entity mapping and Global Treasury discussed at length
- Vendor: [[xero]] — accounting ledger, per-entity organisations and a pricing increase discussed
- Vendor: [[monday-com]] — target system for autonomous task and budget updates, test planned next month
- Vendor: [[mubadala]] — current employer of the general counsel candidate Peter Sawat
- Vendor: [[morgan-stanley]] — head of Asia Pacific investment banking meeting Bonaventure with the chairman
- Vendor: [[keppel]] — named as the kind of counterparty the general counsel must be able to front
- Vendor: [[sig]] — investor behind the 5 million going into the Singapore entity
- Vendor: [[reuben-brothers]] — named as helping generate further investment momentum
- Project: [[wonder-project]] — revenue opportunity intended to be booked in the UAE entity to support a stake sale

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KX5FX3G8WA244MPV6W93VGEP)
