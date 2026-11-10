# Meeting brief: Tuesday 10 November 2026
Prepared for Bonaventure Wong. All times HKT. You are in London (arrived 9 November; GMT is HKT minus 8 hours), so the internal 1-1s fall at 06:00-09:15 London time. No hotel or travel items on the calendar.

The day at a glance

| Time | Meeting | Who | Priority |
|---|---|---|---|
| 12:30-13:50 | Janus internal Preparation Work (action block) | You | High |
| 14:00-15:15 | CTO update | Jon Austin | 1-1 |
| 15:30-16:30 | Finance | Ann Greed | Overdue reply |
| 16:30-17:15 | Singapore update | Joyce Woo (tentative) | Overlaps |
| 18:00-19:00 | Janus and Equitix, 200 Aldersgate Street | Hugh Crossley, Equitix team, William Aitken | Key external |
| 23:00-00:30 | Praxis, Praxis offices (15:00 London) | James Hewitt, Antony Ranger, William Aitken | Key external |

Back-to-back: Finance runs straight into Singapore update. Joyce has told you she cannot make 16:30 because of the Resorts World Sentosa (RWS) meeting at 15:00 SG and will call you afterwards (Slack, 10 Nov 00:50 GMT). No other clashes. Scott Steedman's 14:15 London slot at BSI was declined on 9 Nov, so it does not collide with Praxis.

Three things that matter most today

- Cash, today. Ann's cash plan needs about USD 500K by 10 November for health insurance and October payroll, plus USD 552K for November-December payroll and vendors. AWS (SGD 13,166.01), ACRS, Randstad and Ignite are all unpaid. Ann is waiting on three items from you. Decide the payment order at 15:30.
- Equitix at 18:00 (10:00 London). Hugh Crossley (CEO) is bringing his asset management team. Lead with lifecycle cost, handback and availability deductions, and leave with one named asset for a Janus-funded POC.
- Legal exposure is building. Druul Holdings' letter before action (4 Nov, invoice INV-0026) is unanswered, Ignite has threatened legal action over USD 17,300, and a Dubai Rental Dispute Centre case was reported on 9 Nov (claimant not named). Put an owner and a date on each today.

---

## 12:30-13:50 - Janus internal Preparation Work

Type: Action block. Recurring, with no other attendees. It runs 04:30-05:50 London time. Suggested use, in this order:

- Answer Ann's three cash-plan items (Slack #finance-ceo) before the 15:30 Finance meeting.
- Send the Druul letter before action to Legal with an instruction. The response deadline is in the attached PDF, which this run could not open.
- Enable two-factor authentication on GitHub. Andrey's deadline is Wednesday 11 November.
- Read the Equitix and Praxis sections below. Confirm with William whether Rosa and Euclid are joining Equitix in person; neither has replied to the invite.

---

## 14:00-15:15 - CTO update (1-1)

Person: Jon Austin, Chief Technology Officer. Owns infrastructure, deployment, security, the Prime Radiant cloud deployment, the decoupling from Persagy (code and IP to Janus), and IT.

Since last 1-1

- 4 Nov, CTO update (Fireflies): Crowne Plaza Changi session format agreed (20 minutes of material, 40 of questions, then technical breakouts; Joyce accountable for the client). Code to move into Janus-owned GitHub with internal build and deploy, and Henry to support DevOps. Small, senior team, with capacity built first in Thailand. Monthly card billing preferred. Owners per transcript.
- 4 Nov: Jon shared the "P2J DevOps Kickoff" deck. Euclid noted the sister company's name is Persagy.
- 5 Nov: Andrey confirmed IT is taking over the Janus GitHub organisations "as agreed with Jon". Two-factor authentication is required by 11 Nov.
- 6 Nov, AWS past-due invoice: Jon lacks AWS billing permissions, so Euclid opened the extension case. Jon says the baseline is too high even for a POC, sees 10-20% more savings available from a commitment, and will update "next week".

Their commitments

| # | Commitment | Target | Status |
|---|---|---|---|
| 2 | Prime Radiant AWS migration | About 31 Oct | Off track |
| 4 | Country-level deployment automation | Week of 2 Nov | Off track |
| 5 | Source code and IP to Janus; GitHub takeover | Week of 2 Nov | At risk |
| 8 | AWS cost baseline review and update | Week of 9 Nov | On track |
| 15 | OUE REIT / Crowne Plaza Changi session | 12 Nov | On track |
| 6 | Technical and security pack | Not set | No date |
| 25-27 | Dev and headcount budget; AMD and Google Cloud follow-ups; janusd.com billing email | Not set | No date |

Plus eight older rows with no date: #1, 3, 7, 9, 10, 11, 13 and 14.

What I owe

| # | Commitment | Target | Status |
|---|---|---|---|
| 31 | Fund the Singapore AWS invoice (SGD 13,166.01) | 2 Nov | Off track |
| 30 | Enable GitHub two-factor authentication | 11 Nov | At risk |
| 28 | Review the reported GBP 50M Europe opportunity | Not set | No date |
| 29 | Assess Airwallex and Stripe for billing | Not set | No date |
| 16-20 | Slack sign-off item; Logitech kit; iOS device; domain spend; Cayman-to-Hoko link | Not set | No date |

Date drift

- Rows 4 and 5: "week of 2 Nov" (set 28 Oct). Missed, and no new date.
- Row 2: about 31 Oct (set 19 Oct). Still at architecture validation.
- CTO update: 2 Nov, then 3 Nov, then 4 Nov, then today.

Wins to acknowledge

- The GitHub takeover and DevOps kickoff are moving (#24, briefing Andrey, is Done as of 5 Nov).
- He was candid that the AWS footprint is oversized, and he has a plan to cut it.

Concerns and blockers

- No AWS billing permissions. Euclid had to open the case.
- Cost visibility depends on getting the source code into Janus GitHub first.

Talking points

- AWS: agree a pause-or-cut list and the date it takes effect, and ask him to fix his billing permissions this week. Decision: what we switch off.
- Persagy transfer and deployment automation: both missed the week of 2 Nov. Ask for a realistic completion date for each.
- Crowne Plaza Changi on 12 Nov: will the technical and security pack (#6) be ready? Decision: ship it for 12 Nov, or go without it.

---

## 15:30-16:30 - Finance (1-1)

Person: Ann Greed, Financial Controller, Janus Digital Global FZE, Dubai. Owns tax, filings, banking and Airwallex, supplier payments, budgets and advisers.

Since last 1-1

- 4 Nov, Finance: 12 minutes, no Fireflies notes.
- 5 Nov: cash plan posted in #finance-ceo. About USD 1.05M is needed to 31 Dec, excluding TEC: USD 500K by 10 Nov (health insurance and October payroll) and USD 552K for November-December. Three items are needed from you.
- 5 Nov: Airwallex UK Global Account live.
- 6 Nov: PwC tax and transfer-pricing call fixed for Wed 11 Nov, 11:00 Dubai (15:00 HKT). Ann asked PwC to add you.
- 6 Nov: KPMG asked whether we will send the signed NDA so they can countersign.
- 6 Nov: Ann flagged that Ignite (USD 17,300) needs a reply that day or "could go legal".
- 6 Nov: WeWork One Central. Balance AED 233,161.01 against a retainer of AED 230,300. On 9 Nov you asked Ann to seek a payment delay instead of applying the deposit.
- 9 Nov: Airwallex (Faustina) asked you to start the Hong Kong application in the WebApp and offered a Zoom on Wed 11 Nov, 14:00-15:30 HKT. Ann asked you to do it.
- 9 Nov: Ann asked for an update on the loan. You said you "will know this week".

Their commitments

| # | Commitment | Target | Status |
|---|---|---|---|
| 9 | Ignite overdue invoices (USD 17,300) | 6 Nov | Off track |
| 8 | KPMG transfer-pricing NDA | Not set | At risk |
| 7 | PwC tax and transfer-pricing call | 11 Nov | On track |
| 28 | Certificate of Incumbency, H&B Two (FTA CT) | 1 Dec | On track |
| 27 | WeWork One Central: ask for a payment delay | Not set | No date |
| 1-6, 10 | SG GST, DWTC audit, filing calendar, UK registration, budgets, EmaraTax, card clean-up | Not set | No date |

What I owe

| # | Commitment | Target | Status |
|---|---|---|---|
| 14 | Fund the Singapore AWS card (SGD 13,166.01) | 2 Nov | Off track |
| 15 | ACRS Capital October fee (USD 10,000) | 1 Nov | Off track |
| 16 | Randstad fee (SGD 27,468) | 7 Nov | Off track |
| 17 | Release October salaries (bank review) | "Within days" of 2 Nov | Off track |
| 30 | Tell Ann what to say to Ignite | 6 Nov | Off track |
| 12 | Malaysia incorporation forms to GAP Advisory | Not set | Off track |
| 23 | Cash plan: USD 500K and Ann's three items | 10 Nov | At risk |
| 24 | Bridge loan outcome | Week of 9 Nov | At risk |
| 26 | Reply to Druul letter before action | In PDF (unread) | At risk |
| 18 | DWTC court appeal | About 21 Oct | At risk |
| 25 | Start the Airwallex Hong Kong application | Not set | No date |
| 13, 19, 20, 22, 29 | Vercel; headcount for budgets; ChatGPT policy; IT spend; Mike Long's HC forecast questions | Not set | No date |

Date drift

- PwC: 5 Nov, then "next week", then 11 Nov 11:00 Dubai.
- Salaries: "within days" (2 Nov), then a bridge loan decision "this week" (9 Nov).
- Randstad: due 7 Nov, passed unpaid.
- Tomorrow, 11 Nov: the PwC call (15:00 HKT) overlaps Faustina's proposed Zoom (14:00-15:30 HKT).

Wins to acknowledge

- Airwallex UK is live, PwC is booked, and the WeWork deposit offset was negotiated. She also produced a full cash and vendor plan inside a day.

Concerns and blockers

- Almost every open finance item is waiting on you, either for funding or for a decision.
- She cannot answer creditors (Ignite, WeWork, Druul) without a line from you.

Talking points

- Cash: approve a payment order for the USD 500K and say what is deferred, and give her the three items now. Decision: who gets paid this week.
- Creditors and legal: agree who replies to Druul, Ignite and WeWork, and by when, including whether Legal takes Druul and the Rental Dispute Centre case. Decision: owner and date for each.
- Admin: Malaysia forms, the Hong Kong Airwallex application and KPMG versus PwC on transfer pricing. Ask: which two can you clear this week?

---

## 16:30-17:15 - Singapore update (1-1)

Person: Joyce Woo, CEO, Janus Digital Singapore. Moving towards investor relations and corporate development (Asia) through year-end, while you own Singapore business development.

Since last 1-1

- 2 Nov, Singapore update: 12 minutes, no notes. Same day, CEO RoundTable actions per transcript: Keppel follow-up with Brian, Andy and Elton, Sunway structure, Isaac, RWS meeting.
- 3 Nov, OUE Discussion: 575-room Crowne Plaza Changi Airport use case. The OUE REIT Teams call is now set for Thu 12 Nov (Joyce forwarded it on 4 Nov).
- 6 Nov, "BMS AI for 60 Anson" with Jonathan Yau (PAG): PAG to issue an RFP; we owe a focused POC roadmap and a supported-systems list. On 9 Nov Joyce drafted the follow-up and will send on 10 Nov. Rosa pushed back on the Q&A and redrafted it at 13:06 GMT.
- 9 Nov, Slack: Joyce reviewed the regional one-pager. Too dense; cut the case studies, tighten Buyer Validation, build a deck, and say what investors get. You set the terms for current investors: SAFE at a 20% discount to the regional offering versus country.
- 10 Nov: RWS meeting at 15:00 SG. Winston also wants time on NUS and SIT.

Their commitments

| # | Commitment | Target | Status |
|---|---|---|---|
| 1 | RWS / Winston meeting | 10 Nov | On track |
| 21 | OUE REIT (Crowne Plaza Changi) call | 12 Nov | On track |
| 22 | Send 60 Anson follow-up pack to PAG | 10 Nov | On track |
| 4 | Business update to Elton (fourth time listed) | Not set | No date |
| 2, 3, 5, 7, 8, 24, 25 | Leonard; prospect materials; Keppel/Brian; Malaysian oil group; CapitaLand; Sunway; Isaac | Not set | No date |

What I owe

| # | Commitment | Target | Status |
|---|---|---|---|
| 12 | Guan's response (terms lapsed 31 Oct) | 31 Oct | Off track |
| 18 | Several funded Singapore POCs | 31 Dec | Off track |
| 15 | JLL and CBRE (2 Nov JLL call; outcome not found) | 2 Nov | At risk |
| 17 | Lead Singapore execution | 31 Dec | At risk |
| 20 | Keppel commercial terms (NDA unsigned) | 31 Mar 2027 | At risk |
| 27, 28 | Rework one-pager into teaser plus deck; paper the regional SAFE terms | Not set | No date |
| 11, 13, 14, 23 | Vendor list; OUE escalation; Blackstone SG intro; 60 Anson roadmap and RFP | Not set | No date |

Date drift

- Singapore update: 9 Nov 13:00 (Joyce declined), then today 16:30 (tentative). She will call after RWS instead.
- Singapore POCs: October, then November-December, then "several by year-end". None funded yet.

Wins to acknowledge

- She landed the RWS CEO meeting and the OUE REIT session, and re-engaged PAG through 60 Anson. On 5 Oct the board had PAG down as dormant.
- Fast, candid feedback on the investor one-pager.

Concerns and blockers

- Bandwidth: she is carrying RWS, OUE, PAG and IR at once with no Singapore team on the ground.

Talking points

- RWS: what did Winston ask for (including NUS and SIT), and who owns the next step? Decision: whether RWS is the first funded POC.
- 60 Anson: merge Rosa's Q&A and send today. Who leads the RFP response once it lands? Decision: name the RFP owner.
- Investors: take the 20% regional SAFE terms to Guan or close him out. Ask Joyce to own that conversation this week.

---

## 18:00-19:00 - Janus and Equitix (10:00 London)

Attendees

- Hugh Crossley: Chief Executive Officer, Equitix (from his email signature). You met him over dinner in August; he offered this meeting on 19 Oct and said he would bring "a good team for asset mgmt".
- Peter Harding: Equitix website lists him under asset management. Exact title not confirmed.
- Lisa Holden: Executive Assistant, Finance, Equitix. Organiser.
- William Aitken: ACRS Capital, Janus's Europe IR introducer.
- Rosa Wu and Euclid Wong (Janus): invited, no response. Whether they attend in person is unconfirmed.
- Equitix: UK infrastructure investor and fund manager, regulated by the FCA. Recent news found: a substantial minority stake in Viridor, December 2025 (BusinessGreen). Nothing newer found.

Since last contact

- 14 Aug: dinner. Your follow-ups on 30 Aug and 19 Oct reframed the case around lifecycle cost, handback condition and avoiding availability deductions, with student housing or home decarbonisation as a proof asset.
- 19 Oct: Hugh proposed 10:00 on 10 Nov. Confirmed, and the room is booked.

Open items

- Your ask from August: one asset on Janus's balance sheet as a POC.
- The UK lighthouse POC target (1 Nov, Office of CEO board) has passed. Equitix could be that asset.

Watch out for

- Claims: the August email cited "99% of equipment risk detected before failure". Make sure you can back that number in the room.
- UK delivery capacity: UK entry is targeted for Q2 2027 (5 Nov town hall) and the local team is not funded. Offer a remote, single-asset start.
- Structure: the board notes the holdco-to-local-entity plumbing is not finished. Do not describe it as complete.
- William attends both meetings today while ACRS's October fee (USD 10,000) is unpaid.

Talking points

- Ask Hugh and Peter where availability deductions and handback risk bite hardest in the portfolio. Ask: which asset class?
- Propose one asset, Janus-funded, read-only data, KPI-gated. Ask: an asset name and a data owner.
- Agree the next step before 18 Nov, when Long Harbour runs 11:00-12:30. Decision: technical session date.

---

## 23:00-00:30 - Praxis (15:00 London)

Attendees

- James Hewitt: Chief Operating Officer, Praxis Real Estate Management Ltd (from his signature). Offices in London, Manchester, Birmingham and Glasgow.
- Antony Ranger: Praxis colleague. No reliable public information found on his role.
- William Aitken (ACRS Capital): set up the meeting.
- Daniel Leean (Praxis) is copied on the thread but not on the invite.

Since last contact

- 14 Sep: Praxis pitch. Agreed first step: a remote technical due-diligence session on HVAC for one data-rich building, not a portfolio rollout (vault decision note). No evidence that session happened.
- 5-6 Nov: William asked to "discuss how we might run a POC on some of your assets". The 11:00 slot clashed, so it was moved to 15:00 at Praxis offices.

Open items

- The single-building HVAC audit agreed on 14 Sep is still to be scoped and scheduled.

Watch out for

- William's March outreach to London and Regional promised "guaranteed savings of c.30%". Do not repeat "guaranteed". Use the outcome-share model.
- On 14 Sep Praxis said its asset registers are uneven and its retail schemes are mostly directly metered. Pick a building where the data already exists.

Talking points

- Restart from the 14 Sep agreement. Ask: which building, and who holds its asset register and metering data?
- Offer a remote HVAC audit at Janus's cost, with written outputs. Decision: date for the technical session.
- Agree commercial framing (outcome share) and a decision path. Ask: who signs off a POC at Praxis?

---

Source notes

- Calendar: 6 timed events today. Classification: Preparation Work is an action block (no attendees). CTO update, Finance and Singapore update are 1-1s (one other human each). Equitix and Praxis are external. No recurring team meetings today, so no team trackers were updated.
- Vault: read and written through Desktop Commander, because only the vault's inbox folder is connected to this task. The brief kit was copied into the cloud workspace the same way. Its logo was rebuilt without its embedded metadata block, which does not change how it looks. One layout fix was added to the cloud copy of janus.css only: h2 headings no longer split across pages. The vault kit is unchanged.
- Gmail: searched by attendee and topic over 14 days; latest messages read for Equitix, Praxis, AWS, Hong Kong entity, Druul and 60 Anson.
- Slack: DMs and #finance-ceo read. The Rental Dispute Centre case comes from an earlier Claude Slack digest (9 Nov) and was not opened directly. The Druul response deadline is in a PDF that was not read.
- Fireflies: CTO update on 4 Nov (two copies), RoundTable 2 Nov, OUE 3 Nov, 60 Anson 6 Nov, Town Hall 5 Nov and Europe 5 Nov used. The Finance (4 Nov) and Singapore update (2 Nov) sessions have no notes. Owners are "per transcript". Transcripts disagree on whether the bank review is HMRC (UK) or Hong Kong Inland Revenue, so treat it as unconfirmed.
- monday.com: Office of CEO objectives board read. CRM (Twenty): failed to connect this run.
- Web: Equitix (Peter Harding team page; Viridor stake) and Praxis. Nothing reliable found on Antony Ranger.
- Readings assumed: Joyce's tentative acceptance means the 16:30 slot becomes a call after RWS. The 1-1 ledger counts include rows owned by you.
