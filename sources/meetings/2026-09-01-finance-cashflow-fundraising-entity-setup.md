---
type: source
source_type: meeting
title: "Finance: Cash Flow, Fundraising and Entity Setup"
slug: 2026-09-01-finance-cashflow-fundraising-entity-setup
created: 2026-09-01
captured_by: bonaventure-wong
attendees: [bonaventure-wong, ann-greed]
duration_min: 54
fireflies_id: 01M0VPEJZEP0CGK31PQAVFSDXN
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-08T13:19:51Z"
parser_version: 5
summary: "Bonaventure Wong and Ann Greed ran the weekly 2026-06-09-finance review from Singapore, covering payments infrastructure, the live funding round, entity structure and headcount geography"
topics: [cash flow, fundraising, airwallex onboarding, entity structure, singapore expansion, poc pipeline, hiring geography, approval handover]
decisions: [hold-non-payroll-spend-until-founder-returns, new-technical-headcount-outside-dubai, joyce-woo-moves-to-investor-relations, singapore-ceo-kpi-ten-buildings-year-one, relocate-delivery-team-to-singapore, cayman-holding-structure-malaysia-thailand-on-hold, small-investor-exit-terms-eighteen-months-twenty-percent, pause-website-rebuild-prioritise-sales-material, require-hr-paperwork-before-approver-transfer]
action_items_count: 11
confidence_overall: high
original_title: Finance
---

# Finance: Cash Flow, Fundraising and Entity Setup

**Date:** 2026-09-01
**Attendees:** [[bonaventure-wong]], [[ann-greed]]
**Duration:** 54 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M0VPEJZEP0CGK31PQAVFSDXN)

---

## Summary

Bonaventure Wong and Ann Greed ran the weekly 2026-06-09-finance review from Singapore, covering payments infrastructure, the live funding round, entity structure and headcount geography. On operations, the failed Airwallex applications for the Singapore and UK entities must be retried by Bonaventure because Ann is not authorised, and until that lands every transaction is still booked to the 'global' organisation in Xero so Ann cannot bring actuals up to date per entity. On fundraising, one investor declined as 'too early', but roughly USD 1.5m is committed against about USD 800k in the bank, giving three to four months of runway, with a target of topping up to roughly USD 4.4-4.8m before the end of October; small tickets start at USD 500k and carry an 18-month exit call at a 20% premium. Bonaventure decided to concentrate on Singapore, move the delivery team over by end of September with Joyce Woo sourcing serviced co-living near the office, and set a Singapore CEO KPI of ten buildings under contract in year one, while moving Joyce to investor relations rather than the CEO seat. On structure, the Cayman entity is complete and DWTC will be linked underneath it, Malaysia and Thailand incorporations are on hold, and new technical headcount will no longer be hired into Dubai because candidate quality is poor and each regional security incident resets the pipeline. Cash is being held tight - salaries first, rent second, everything else paused until Bonaventure returns at the end of the week - and unresolved items include who becomes Singapore CEO, whether Dubai moves from DWTC to DIFC, the territorial client split between the Dubai and Singapore entities, and how to reconcile outcome-based pricing with the PAG sister company.

## Decisions

- [[hold-non-payroll-spend-until-founder-returns]] — Hold non-payroll spend until cash position is confirmed
- [[new-technical-headcount-outside-dubai]] — Stop hiring new technical headcount into Dubai
- [[joyce-woo-moves-to-investor-relations]] — Move Joyce Woo to investor relations, hire a separate Singapore CEO
- [[singapore-ceo-kpi-ten-buildings-year-one]] — Set the Singapore CEO KPI at ten contracted buildings in year one
- [[relocate-delivery-team-to-singapore]] — Relocate the delivery team to Singapore by end of September
- [[cayman-holding-structure-malaysia-thailand-on-hold]] — Consolidate under Cayman and hold Malaysia and Thailand incorporations
- [[small-investor-exit-terms-eighteen-months-twenty-percent]] — Standardise small-investor terms at 18-month exit, 20% premium
- [[pause-website-rebuild-prioritise-sales-material]] — Pause the website rebuild in favour of sales material
- [[require-hr-paperwork-before-approver-transfer]] — Require HR paperwork before transferring approval rights

## Action items

- [ ] @bonaventure-wong Retry Airwallex account applications for Singapore and UK entities (due: 2026-09-02; raised by @ann-greed)
  - Why: Singapore and UK Airwallex accounts are the prerequisite for per-entity bookkeeping. The first submission failed and Airwallex asked for a retry; only Bonaventure is authorised to submit.
  - Definition of done: Both applications re-submitted and Airwallex confirms the outcome to Ann Greed.
  - Depends / related: Depends on Airwallex support follow-up. Blocks the Xero entity mapping fix and the management accounts actuals refresh.
  - Owner reasoning: Ann stated she is not authorised to submit the applications and Bonaventure made a first-person commitment to do it that night or the following morning.
  - Parent task hint: Airwallex multi-entity payments rollout
  - Related existing tasks: Airwallex entity onboarding
  - Dedupe search terms: airwallex, singapore entity, uk entity, account application, retry
  - Evidence: Ann Greed: So, Air Wallix, we really need to get this up and running for Singapore and the uk.
- [ ] @bonaventure-wong Fix Airwallex-to-Xero organisation mapping so entries book to the right entity (due: 2026-09-02; raised by @ann-greed)
  - Why: All transactions are currently booked to the global organisation, which forces 2026-06-09-finance to redo the actuals once entity-level feeds exist.
  - Definition of done: Organisation mapping corrected so Airwallex feeds the right Xero entity; Ann confirms new entries no longer post to global.
  - Depends / related: Depends on the Singapore and UK Airwallex accounts going live. Blocks the actuals refresh.
  - Owner reasoning: First-person commitment - Bonaventure said he would do it after the investor dinner and finish it the following morning, and asked Ann to Slack him a reminder.
  - Parent task hint: Airwallex multi-entity payments rollout
  - Related existing tasks: Airwallex entity onboarding, Management accounts actuals
  - Dedupe search terms: xero, airwallex, organisation mapping, global entity, bookkeeping
  - Evidence: Bonaventure Wong: I'll do that when I get to tonight after the. The dinner with the investor.
- [ ] @ann-greed Email Airwallex confirming the Singapore and UK retry outcome (due: 2026-09-03)
  - Why: Airwallex asked to be told the result of the retry; the onboarding case does not progress without it.
  - Definition of done: Email sent to Airwallex covering both the Singapore and UK application outcomes.
  - Depends / related: Blocked by Bonaventure's re-submission of the two applications.
  - Owner reasoning: First-person commitment - Ann said she would email Airwallex back once the retry has happened.
  - Parent task hint: Airwallex multi-entity payments rollout
  - Related existing tasks: Airwallex entity onboarding
  - Dedupe search terms: airwallex, onboarding email, singapore, uk, application retry
  - Evidence: Ann Greed: I can email them back after you retry it for the two of them.
- [ ] @ann-greed File corporation tax and e-invoicing submissions before the September deadlines (due: 2026-09-15; raised by @bonaventure-wong)
  - Why: Statutory deadlines fall on 15 and 30 September; missing them creates penalty exposure.
  - Definition of done: Both the corporation tax and the e-invoicing submissions are filed and confirmed before their deadlines.
  - Depends / related: Depends on the corporation tax and e-invoicing material Bonaventure sent through.
  - Owner reasoning: First-person commitment by Ann, prompted by material Bonaventure sent her on corporation tax and e-invoicing.
  - Parent task hint: FY2026 statutory compliance
  - Related existing tasks: Statutory filing calendar
  - Dedupe search terms: corporation tax, e-invoicing, filing deadline, september, compliance
  - Evidence: Ann Greed: So I'll do them this week just so I won't worry about them.
- [ ] @ann-greed Bring management accounts actuals up to date per entity
  - Why: Runway decisions and investor diligence need current, entity-correct actuals; doing them before the entity feeds exist means redoing the work.
  - Definition of done: Actuals current with each transaction booked to its proper entity.
  - Depends / related: Blocked by the Singapore and UK Airwallex accounts and the Xero organisation mapping fix.
  - Owner reasoning: First-person commitment by the 2026-06-09-finance owner, who also named the dependency currently holding it.
  - Parent task hint: Monthly management reporting
  - Related existing tasks: Management accounts actuals
  - Dedupe search terms: actuals, management accounts, xero, entity booking, singapore uk
  - Evidence: Ann Greed: I need to book them all to the proper entity.
- [ ] @ann-greed Approve Michael Bruck's reimbursement claim (due: 2026-09-02; raised by @bonaventure-wong)
  - Why: The claim was flagged because it was self-submitted; the CEO confirmed he authorised the spend while he was away.
  - Definition of done: Reimbursement approved and released for payment.
  - Depends / related: Depends on the CEO authorisation given verbally in the 2026-09-01 2026-06-09-finance meeting.
  - Owner reasoning: Ann holds 2026-06-09-finance approval and committed in first person; Bonaventure explicitly authorised the claim in the same exchange.
  - Parent task hint: Expense approvals
  - Related existing tasks: Expense reimbursements
  - Dedupe search terms: reimbursement, michael bruck, expense approval
  - Evidence: Bonaventure Wong: I told him to go and look after him because I wasn't back home.
- [ ] @joyce-woo Source serviced co-living accommodation near the Singapore office (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The delivery team moves to Singapore for October; housing is a new cost line to keep controlled while cash is tight.
  - Definition of done: Shortlist of serviced co-living options near the office, with monthly costs, presented for approval.
  - Depends / related: Depends on confirmed relocation headcount and arrival dates.
  - Owner reasoning: Reported by Bonaventure as already in flight with Joyce rather than delegated live in the meeting, so ownership is clear but scope and deadline were not confirmed by Joyce herself.
  - Parent task hint: Singapore delivery team relocation
  - Related existing tasks: Singapore team relocation
  - Dedupe search terms: singapore housing, co-living, serviced apartment, team relocation, joyce woo
  - Evidence: Bonaventure Wong: five rooms sharing the kitchen, common area facility.
- [ ] @Steve Complete delivery readiness for the Singapore team move by end of September (due: 2026-09-30; raised by @bonaventure-wong; owner confidence: medium)
  - Why: POC delivery cannot be stop-start; the team must be in place before delivery begins or the market slips.
  - Definition of done: Team and deliverables confirmed ready to start Singapore POC delivery from 1 October.
  - Depends / related: Depends on housing and relocation logistics. Owner Steve is not on the people roster - confirm the account before assigning.
  - Owner reasoning: Bonaventure named Steve directly as the owner, but Steve is not on the people roster so no slug could be assigned and Steve was not present to confirm.
  - Parent task hint: Singapore delivery team relocation
  - Related existing tasks: Singapore team relocation
  - Dedupe search terms: steve, delivery readiness, singapore poc, end of september, team move
  - Evidence: Bonaventure Wong: I've got to move the team over here to do the poc
- [ ] @andrew-soane Deliver POC sales material for CEO investor and client meetings (raised by @bonaventure-wong)
  - Why: The CEO is pitching live POCs and investors with no collateral, which is slowing deal progress.
  - Definition of done: A content-complete sales pack covering product, proposition and the POC journey, in the CEO's hands and usable in client meetings.
  - Depends / related: Website and branding work is explicitly paused until this lands. Technical support resources already allocated to marketing.
  - Owner reasoning: Direct delegation from the CEO to the marketing owner, restated several times in the meeting, including an explicit instruction to stop the website work first.
  - Parent task hint: Commercial collateral for POC pipeline
  - Related existing tasks: Sales collateral, Website refresh (deprioritised)
  - Dedupe search terms: sales material, collateral, poc pitch, andrew soane, marketing deliverable
  - Evidence: Bonaventure Wong: I said stop doing the website. Forget it.
- [ ] @michael-bruck Draft the approval handover and access policy (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Approval rights on Airwallex still sit with the previous owner because no handover document exists; a written policy stops the gap recurring.
  - Definition of done: Written policy specifying documentation required before approval rights, cards or accounts are issued or transferred.
  - Depends / related: Uses the current Euclid Wong to Michael Bruck approver transfer as the pilot case; depends on HR producing the transfer paperwork.
  - Owner reasoning: Bonaventure reported that Mike had said he was already writing the policy, so it is a second-hand commitment rather than one made in this meeting, and the transcript uses only the short name Mike, which most likely maps to Michael Bruck.
  - Parent task hint: Approvals and access control policy
  - Related existing tasks: Access and approvals policy
  - Dedupe search terms: approval policy, access handover, airwallex approver, documentation, michael bruck
  - Evidence: Bonaventure Wong: Let's document it correctly and then make it happen.
- [ ] @HR Produce transfer paperwork for the Euclid to Michael approver handover (raised by @bonaventure-wong; owner confidence: low)
  - Why: Euclid Wong still approves Airwallex payments for entities that have moved to Michael; the authority is undocumented.
  - Definition of done: Signed HR transfer and handover documentation issued, and Airwallex approver rights updated to match.
  - Depends / related: HR owner not named in the transcript - confirm with Theresa Wong or Mariam Mahmood. Related to the approvals policy Michael is drafting.
  - Owner reasoning: Bonaventure assigned this to HR as a function without naming a person; Theresa Wong and Mariam Mahmood are the HR roster members but neither was named in this exchange, so no slug is assigned.
  - Parent task hint: Approvals and access control policy
  - Related existing tasks: Access and approvals policy
  - Dedupe search terms: approver handover, euclid wong, airwallex approvals, hr paperwork, transfer documentation
  - Evidence: Ann Greed: right now Euclid is approving everything for wisdom and sunshine on airwall.

## 🎯 This week

- @bonaventure-wong Run the investor meetings scheduled for tonight, Thursday and Friday, including the POC journey walk-through with the REIT investor, to convert the outstanding commitments.
- @Bonaventure Wong and Ann Greed Sit down after this week's investor meetings to decide which paused payments can be released. (raised by @bonaventure-wong)
- @bonaventure-wong Travel to the UK on 10 September to progress the five UK POCs and the Reuben brothers and Livingston investor conversations following due diligence.
- @team Wait for the PAG Singapore head of real estate to come back on the stalled China shopping-centre engagement before deciding next steps. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Top the funding round up to roughly USD 4.4-4.8 million before the end of October, using the POCs in flight to move undecided investors off the fence. (owner: @bonaventure-wong; horizon: weeks)
- Treat five to ten contracted buildings per market as the break-even threshold that covers that market's overhead, making each country self-funding. (owner: @bonaventure-wong; horizon: year)
- Roll out on the order of a thousand Singapore buildings over the next eighteen months on the back of the large real-estate fund relationships. (owner: @bonaventure-wong; horizon: year)
- Sequence market entry as Singapore and the UK first, then Malaysia, with Thailand, Japan, Korea, Taiwan and Australia opened through investor and Morgan Stanley introductions over roughly six months. (owner: @bonaventure-wong; horizon: quarter)
- Build William and Joyce into operators who can run the founder's client and investor motion independently in each new market before he arrives. (owner: @bonaventure-wong; horizon: quarter)
- Shift the company's technical hiring base out of Dubai to Thailand or Malaysia over the coming year, keeping the Dubai office and letting existing staff choose. (owner: @bonaventure-wong; horizon: year)
- Exit the small investor block in about eighteen months at a twenty percent premium, ideally to a single family buyer once the PLC structure and customers are in place. (owner: @bonaventure-wong; horizon: year)

## Findings

- Roughly USD 1.5 million is committed and about USD 800,000 is in the bank, giving over USD 2 million and three to four months of runway without a director's loan. (stated by @bonaventure-wong)
- One investor declined on the basis that the company is too early and had assumed there would be multiple rounds, whereas this is the only round. (stated by @bonaventure-wong)
- The Keppel POC is delayed on Keppel's side because the building has not reached the roughly 65% occupancy required for its Green Mark rating, and Green Mark is the benchmark above which savings are shared. (stated by @bonaventure-wong)
- PAG went quiet on the China shopping-centre project, but the Singapore head of real estate - senior to the original China contact - re-engaged and offered a POC on a Singapore property. (stated by @bonaventure-wong)
- PAG bought the asset-light management entity rather than the assets and took management in-house to capture the operator margin, which shapes how the company must position against it. (stated by @bonaventure-wong; confidence: medium)
- Enterprise leads come from the founders' twenty-five to thirty year personal networks rather than LinkedIn outbound, which sets what marketing should actually be producing. (stated by @bonaventure-wong)
- Dubai recruiting is producing poor candidates and each regional security incident resets the pipeline, while top-tier candidates with options choose other financial centres. (stated by @bonaventure-wong)
- Thailand and Malaysia require no salary uplift to meet cost of living and offer far better flight cost and frequency than Dubai, where one multi-leg trip cost around AED 10,000 even routed for a stopover discount. (stated by @bonaventure-wong; confidence: medium)
- KPMG advised routing through Cayman because the qualifying tax submission was not filed in DWTC, which is why a new Dubai entity was being considered. (stated by @bonaventure-wong; confidence: medium)
- Company formation requirements differ by market - Singapore requires a local shareholder while Thailand's requirement is for two shareholders with no local requirement. (stated by @ann-greed; confidence: medium)
- Euclid Wong is still approving Airwallex payments for entities that have transferred to Michael because no handover documentation was ever produced. (stated by @ann-greed)
- Non-hiring-manager interview panels wasted hours on weak candidates, with the 2026-06-09-finance lead sitting in hour-long interviews because the hiring managers were on leave or in another location. (stated by @ann-greed; confidence: medium)
- The Airwallex applications for Singapore and the UK failed on the first attempt and only Bonaventure is authorised to retry them, so 2026-06-09-finance cannot progress entity-level bookkeeping alone. (stated by @ann-greed)
- John Austin continues on the Mission Plus arrangement with no employment contract until he joins full time on 1 October, timed deliberately around cash stability. (stated by @bonaventure-wong)

## Open questions

- Who will be appointed CEO of the Singapore entity? (raised by @ann-greed)
- Should the Dubai presence transition from DWTC to DIFC now that the Cayman holding structure is in place? (raised by @bonaventure-wong)
- Should new technical headcount be based in Thailand or in Malaysia? (raised by @bonaventure-wong)
- How should client territory be divided between the Dubai and Singapore entities now that both exist? (raised by @bonaventure-wong)
- How should outcome-based pricing be reconciled with a sister company that does not work on an outcome basis? (raised by @bonaventure-wong)

## Blockers

- Finance cannot book transactions to the correct entity or refresh the actuals until the Singapore and UK Airwallex accounts exist, and only Bonaventure is authorised to submit them. (blocks: [[ann-greed]]; owner: @bonaventure-wong)
- The Keppel POC is held up by building occupancy sitting below the roughly 65% needed for the Green Mark rating that sets the savings benchmark. (blocks: [[keppel]])
- Missing sales material is holding up the CEO's ability to pitch and close the current POCs. (blocks: [[bonaventure-wong]]; owner: @andrew-soane)
- Approval rights cannot be moved from Euclid Wong to Michael until HR produces the departmental transfer and handover paperwork. (blocks: [[michael-bruck]])
- All non-salary and non-rent payments are on hold until Bonaventure returns at the end of the week and the cash position is reviewed. (owner: @bonaventure-wong)

## Tool mentions

- [[airwallex]] — primary payments platform being onboarded for the Singapore and UK entities and used for payment approvals
- [[xero]] — accounting system where entries are currently mis-booked to the global organisation
- [[revolut]] — used for transfers to the Cayman account where the alternative bank's fees are high
- [[emirates-nbd]] — payroll bank whose late-morning settlement causes staff to chase salary payments
- [[linkedin]] — discussed and rejected as the lead source for this business, whose deals come from personal networks
- [[kpmg]] — advised the Cayman structuring route after the qualifying tax submission was missed in DWTC
- [[pwc]] — being introduced through Peter for tax advice on the new hiring-base structure
- [[slack]] — used to send the reminder for the Airwallex and Xero organisation fix

## Topics

- cash flow
- fundraising
- airwallex onboarding
- entity structure
- singapore expansion
- poc pipeline
- hiring geography
- approval handover

## Related

- Vendor: [[airwallex]] — payments onboarding for Singapore and the UK was the opening agenda item
- Vendor: [[xero]] — entity mis-booking in the accounting system blocks the actuals
- Vendor: [[kpmg]] — advised the Cayman holding structure
- Vendor: [[pwc]] — being introduced for tax advice on the new hiring base
- Vendor: [[keppel]] — POC client whose delay is driven by building occupancy and Green Mark
- Vendor: [[pag]] — stalled China engagement re-opened through the Singapore head of real estate
- Vendor: [[oue]] — REIT being taken through the POC journey on Thursday
- Vendor: [[morgan-stanley]] — expected to open the Korea and Taiwan markets
- Vendor: [[kuo-family-international]] — investor who declined as too early but owns hotels and malls that could host POCs
- Vendor: [[pinnacle]] — UK opportunity described as a three-year rollout that would fund the build
- Vendor: [[reuben-brothers]] — UK investor group that has largely completed due diligence
- Vendor: [[emirates-nbd]] — payroll bank whose settlement timing prompts salary queries
- Vendor: [[revolut]] — used for Cayman transfers instead of the higher-fee bank route
- Person: [[joyce-woo]] — moving to investor relations and sourcing Singapore team housing
- Person: [[andrew-soane]] — marketing deliverables discussed at length as not yet delivered
- Person: [[michael-bruck]] — taking over Airwallex approvals and drafting the handover policy
- Person: [[euclid-wong]] — still approving Airwallex payments for entities that have transferred
- Person: [[theresa-wong]] — named as the person who told Ann she should not be sitting in on interviews
- Person: [[william]] — runs the UK POC relationships with the CEO; surname not stated in the transcript
- Person: [[john-austin]] — on Mission Plus until joining full time on 1 October to deliver the Singapore POCs
- Person: [[steve]] — must have the delivery team ready by end of September; surname not stated in the transcript
- Person: [[victor-chu]] — the PAG China contact who went quiet on the shopping-centre project
- Concept candidate: Green Mark — Singapore green building rating used as the benchmark above which savings are shared
- Concept candidate: Outcome Based Pricing — the company's commercial model, which does not match the PAG sister company's terms

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M0VPEJZEP0CGK31PQAVFSDXN)
