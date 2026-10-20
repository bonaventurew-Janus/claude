---
type: source
source_type: meeting
title: AI Office Budget and Token Cost Forecast
slug: 2026-07-30-ai-office-budget-token-cost-forecast
created: 2026-07-30
captured_by: bonaventure-wong
attendees: [bonaventure-wong, speaker-1, speaker-2]
duration_min: 38
fireflies_id: 01KYS82WN0YJPCYQ4GVZ8GM53A
audience: department
departments: [office-of-ceo, ai-office, 2026-06-09-finance]
dept_scope: [office-of-ceo, ai-office, 2026-06-09-finance]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-07T01:23:47Z"
parser_version: 5
summary: "A three-way working session between the CEO, the AI Office lead and Finance to rebuild the AI Office budget and 12-month forecast"
topics: [budget-forecast, token-costs, headcount-planning, ai-vendor-spend, cost-allocation, prime-radiant-scaling, build-vs-buy, ai-literacy]
decisions: [ai-vendor-budget-split-subscription-and-tokens, rolling-twelve-month-forecast-horizon, quarterly-budget-rebaseline, retain-discontinued-tools-as-budget-line-items, production-infrastructure-cost-belongs-to-technology, saas-admin-and-approver-split, ai-office-adds-one-headcount-only]
action_items_count: 8
confidence_overall: medium
original_title: "Jul 30, 02:10 PM"
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [speaker-1, speaker-2]
people_binding_sha: d15aef792df4a859
meeting_qa_score: 0.8
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, other"
meeting_qa_blocked_count: 2
meeting_qa_at: 2026-10-05T09:08:47Z
digest_body_sha: 4a3527860c37ec1d
---

# AI Office Budget and Token Cost Forecast

**Date:** 2026-07-30
**Attendees:** [[bonaventure-wong]], Speaker 1 (unconfirmed: Michael), Speaker 2 (unconfirmed: Ann)
**Duration:** 38 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KYS82WN0YJPCYQ4GVZ8GM53A)

---

## Summary

A three-way working session between the CEO, the AI Office lead and Finance to rebuild the AI Office budget and 12-month forecast. The CEO rejected the December-bounded template and required a rolling 12-month view because it feeds funding preparation, and set the core budgeting rule for AI spend: every AI vendor gets two paired line items, a per-seat subscription (fixed, headcount-driven) and a token line (variable, consumption-driven), applied to Anthropic, OpenAI and Google alike. Cost ownership was settled: production infrastructure is the technology function's cost, not the AI Office's; subscriptions are allocated to departments by headcount; Andrey Timokhov is the platform admin of record while the department head (e.g. Andrew Soane for marketing) is the user and the budget approver. The team found the USD 1,000/month token placeholder set three months earlier is far above actuals, so the CEO mandated a quarterly re-baseline of budget versus actuals and Finance admitted she has been entering Jan-Jul actuals without ever reconciling them against the AI Office forecast. Strategically, the AI Office is to shift from building departmental systems towards the Prime Radiant knowledge layer, hand production ownership to the incoming CTO's technology team, and eventually turn the memory system into a commercial product; headcount grows by exactly one person around September/October, with the target profile being someone who has built cloud-scale platforms (bank or e-commerce grade). Left unresolved: how to handle in-month token spikes, what average token consumption per person actually is, whether cheaper models such as Kimi displace Anthropic, and whether Janus commits to rebuilding Xero as an in-house ledger.

## Decisions

- [[ai-vendor-budget-split-subscription-and-tokens]] — Budget every AI vendor as paired subscription and token line items
- [[rolling-twelve-month-forecast-horizon]] — Extend the budget forecast horizon from December to a rolling 12 months
- [[quarterly-budget-rebaseline]] — Re-baseline budget against actuals every quarter
- [[retain-discontinued-tools-as-budget-line-items]] — Keep discontinued tools as budget line items, archive after six months of non-use
- [[production-infrastructure-cost-belongs-to-technology]] — Production infrastructure is a technology cost, not an AI Office cost
- [[saas-admin-and-approver-split]] — Andrey Timokhov is admin of record for SaaS; the department head approves the spend
- [[ai-office-adds-one-headcount-only]] — AI Office grows by exactly one headcount in this budget cycle

## Action items

- [ ] (speaker unconfirmed) Restructure AI budget into paired subscription and token lines per vendor (raised by @bonaventure-wong)
  - Why: AI vendor cost splits into a fixed per-seat licence and a variable token/consumption charge. Blending them hides token price inflation and project-driven usage spikes, and blocks future per-client re-charging.
  - Definition of done: Every AI vendor (Anthropic, OpenAI, Google Cloud, Google Workspace) has two budget lines - subscription and tokens - with actuals coded to match, including the Google Cloud AI spend that is currently missing.
  - Depends / related: CEO set the convention in the 30 Jul budget review. Needs the AI Office token estimate from Michael and matching Xero account coding.
  - Owner reasoning: Finance owns the budget model and committed in the first person both to the structure ('We'll have two lines for each one') and to executing the update ('Right, so I'm going to update this'); the CEO specified the shape rather than the work.
  - Parent task hint: AI Office 12-month budget and forecast rebuild
  - Dedupe search terms: subscription and token line items, anthropic token budget, AI vendor budget split, Xero chart of accounts
  - Evidence: Speaker 3 [29:13]: Line basically just by pairing just have subscription and token Just pair it like that.
- [ ] (speaker unconfirmed) Extend budget and headcount template from December to rolling 12 months (raised by @bonaventure-wong)
  - Why: The current template stops at December, which the CEO called too short term. The 12-month view is what determines how much funding has to be prepared.
  - Definition of done: Budget template extended to a rolling 12 months with headcount and cost lines populated, reissued to the AI Office.
  - Depends / related: Needs the AI Office 12-month roadmap and hiring intent from Michael. Raised by the CEO in the 30 Jul budget review.
  - Owner reasoning: Finance stated she issued the current template ('I gave them the template up until December') and the CEO directly instructed that it be increased, so the template owner does the work.
  - Parent task hint: AI Office 12-month budget and forecast rebuild
  - Dedupe search terms: 12 month forecast template, budget horizon December, AI Office headcount forecast, funding preparation
  - Evidence: Speaker 3 [01:56]: If we need 12 months, I need to know what we've got to prepare for funding towards that.
- [ ] (speaker unconfirmed) Reconcile Jan-Jul AI vendor actuals against the AI Office forecast (raised by @bonaventure-wong)
  - Why: Actuals have been entered Jan-Jul but never compared against the AI Office forecast, so a large token over-forecast went undetected for three months.
  - Definition of done: Actual versus forecast variance shown per AI vendor line for Jan-Jul, with material variances written up for the quarterly review.
  - Depends / related: Depends on Xero actuals and variance explanations from Michael. Surfaced when the CEO asked how spend was being checked.
  - Owner reasoning: First-person admission and commitment by Finance in direct response to the CEO asking how she was checking the spend; she stated 'I haven't been doing that'.
  - Parent task hint: AI Office 12-month budget and forecast rebuild
  - Dedupe search terms: actual versus forecast variance, January to July actuals, AI vendor reconciliation, token spend variance
  - Evidence: Speaker 2 [25:07]: For January to July and then left your figures.
- [ ] (speaker unconfirmed) Re-baseline the AI token budget down from the USD 1,000/month placeholder (raised by @bonaventure-wong)
  - Why: The USD 1,000/month token estimate was set three months ago on no data and actuals are far below it. The CEO treats a 10-20 percent variance as a forecasting failure.
  - Definition of done: Token forecast line rebuilt from Jan-Jul actuals with a documented allowance for project spikes, accepted by Finance.
  - Depends / related: Depends on the Finance actual-versus-forecast reconciliation and on expected Anthropic/OpenAI price rises from October. Follows the quarterly re-baseline rule set in this meeting.
  - Owner reasoning: The AI Office lead set the original placeholder ('I put a bogey in there for a thousand a month'), acknowledged it was too high, and the CEO directed him to readjust; the CEO also confirmed the token budget figure is his to supply.
  - Parent task hint: AI Office 12-month budget and forecast rebuild
  - Dedupe search terms: token budget thousand a month, token run rate, AI spend forecast adjustment, spike allowance
  - Evidence: Speaker 1 [35:18]: We're way below that.
- [ ] (speaker unconfirmed) Add token spend review to the daily AI Office standup with Jehad (raised by an unconfirmed speaker)
  - Why: The OpenAI cost spike was only explained after the fact. The CEO wants monthly variance explanations back to Finance, which needs continuous usage awareness in the AI Office.
  - Definition of done: Token spend is a standing item in the AI Office daily standup, with notable movements recorded and their cause noted.
  - Depends / related: Involves Jehad Altoutou and the Anthropic/OpenAI/Google Cloud usage dashboards. Feeds the monthly variance report to Finance.
  - Owner reasoning: Unprompted first-person commitment by the person who runs that standup.
  - Dedupe search terms: daily standup token spend, AI Office usage review, token consumption monitoring, Jehad Altoutou
  - Evidence: Speaker 1 [37:10]: Well right now I don't really discuss this with J in our daily stand up but I'll make it part of discussing
- [ ] (speaker unconfirmed) Drive headcount-linked cost lines off a headcount field in the budget model (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Subscription and infrastructure cost is now allocated by headcount, so per-seat lines must move automatically when headcount changes or the forecast drifts.
  - Definition of done: Budget model has a headcount driver, per-seat lines reference it including seat minimums, and fixed lines are grouped separately.
  - Depends / related: Depends on the headcount-based allocation rule set in this meeting and on Michael identifying which licences are per-seat.
  - Owner reasoning: The CEO framed it as a model-mechanics change on the 2026-06-09-finance sheet and referred to Finance in the third person as the one adding headcount; the AI Office lead only identified which lines are headcount-driven ('we need those formulas to'). Ownership is inferred from who owns the model rather than an explicit assignment.
  - Parent task hint: AI Office 12-month budget and forecast rebuild
  - Dedupe search terms: headcount driver budget model, per seat licence formula, fixed versus variable cost lines, seat minimum
  - Evidence: Speaker 1 [04:09]: But some of them, like the licences that we need for Google for Slack are linked to headcount.
- [ ] (speaker unconfirmed) Define and budget the one additional AI Office hire for September/October (raised by @bonaventure-wong)
  - Why: The memory system works but has not been proven at thousand-user scale, and nobody in the AI Office has built a cloud platform of that size. This is the only headcount increase the CEO approved.
  - Definition of done: Role defined with cloud-scale platform experience, salary and third Claude seat in the 12-month forecast, September/October start reflected in the headcount driver.
  - Depends / related: Depends on the 12-month forecast template from Finance and on a roughly 30-day candidate notice period.
  - Owner reasoning: The AI Office lead defined the profile he wants and the timing in the first person; the CEO approved exactly one additional head.
  - Parent task hint: AI Office 12-month budget and forecast rebuild
  - Dedupe search terms: cloud scale engineer hire, AI Office third headcount, Claude third seat, September October start
  - Evidence: Speaker 3 [20:17]: Yeah, one person.
- [ ] (speaker unconfirmed) Run a hands-on AI dashboard and skills session with Finance (raised by an unconfirmed speaker; owner confidence: medium)
  - Why: The direction is to teach every department to build its own tools rather than route requests to the AI Office. Marketing already self-serves; Finance does not yet.
  - Definition of done: Finance has been through a working session and built at least one dashboard or skill without AI Office implementation work.
  - Depends / related: Depends on Michael's availability, uses Andrew Soane's skills as the worked example, and connects to Emma McCall's internal AI-literacy training remit.
  - Owner reasoning: Finance asked for it directly and the AI Office lead accepted with 'I'll get around to you', which is a commitment but without a date or defined scope.
  - Parent task hint: Company-wide AI literacy and self-service tooling
  - Dedupe search terms: 2026-06-09-finance AI dashboard training, crash course skills, self-service tooling, Ann onboarding
  - Evidence: Speaker 1 [16:51]: I'll get around to you.

## 🎯 This week

- @Speaker 1 (AI Office lead) Decide whether to cancel the Figma subscription as part of trimming the AI Office tool stack. (speaker unconfirmed)
- @Speaker 2 (Finance) Annotate the forecast to show AI vendor prices rising from October onwards following Anthropic's announced pricing change, so the increase is visible rather than appearing as an unexplained variance. (raised by @bonaventure-wong) (speaker unconfirmed)

## 🏔️ Long horizon

- Turn the Prime Radiant memory system from an internal tool into a commercial, revenue-generating product, with ownership transferring out of the AI Office into the technology function. (owner: @bonaventure-wong; horizon: year)
- Re-engineer the system to run at organisational scale (thousand-user class) in the cloud rather than on individual laptops and a single development host, which is the reason for hiring cloud-platform experience. (horizon: quarter; speaker unconfirmed)
- Shift the AI Office away from building departmental systems towards the Prime Radiant knowledge layer, handing new feature work on delivered systems to the incoming CTO's technology team. (horizon: quarter; speaker unconfirmed)
- Continue replacing bought systems with in-house builds in sequence: HR is done, Xero and the ledger are the next candidate, and the marketing stack is deliberately left minimal. (horizon: quarter; speaker unconfirmed)
- Replace spreadsheet budgeting entirely with a conversational dashboard built on an immutable in-house ledger, where actuals are pulled from the ledger and scenarios are asked in natural language rather than modelled in cells. (horizon: year; speaker unconfirmed)
- Make the whole company AI-literate and self-serving, with each department building its own skills and tools rather than requesting them from the AI Office, and Emma McCall's training remit extended to cover internal employee training. (owner: @emma-mccall; horizon: quarter)
- Build per-project and per-client token attribution so AI consumption can be charged to clients once the platform is commercialised.
- Have the Prime Radiant knowledge system generate the monthly budget variance explanation back to Finance automatically, instead of Finance having to ask the AI Office lead. (horizon: quarter; speaker unconfirmed)

## Findings

- Company headcount at year end is realistically 30-35, not the 100 the AI Office lead had assumed, which materially lowers the infrastructure and per-seat licence forecast. (stated by @bonaventure-wong)
- The entire Prime Radiant platform runs on a single Hostinger host at roughly USD 148/month - a plain Unix box with around eight cores, plenty of memory and no GPUs - with AWS deliberately avoided because of configuration overhead. (speaker unconfirmed)
- The USD 1,000/month token budget set three months ago was a guess at the high end, and actuals have come in far below it - a variance the CEO considers well outside the acceptable 10-20 percent band. (speaker unconfirmed)
- The OpenAI spend spike was a deliberate, explainable one-off: the team judged ChatGPT better than Claude for coding and simultaneously needed a website built, so used the website as a live test, and underestimated its complexity. (speaker unconfirmed)
- AI vendor cost has two distinct shapes: a fixed per-seat subscription and a variable consumption charge, described as renting a car for a daily rate and still having to buy petrol; token prices are rising because demand exceeds capacity. (speaker unconfirmed)
- Airwallex cannot be replaced in-house because it requires financial licences and partnerships, whereas Xero can be, because it is fundamentally just a ledger with P&L, cash flow and balance sheet views derived from it. (speaker unconfirmed)
- Finance has been entering actuals from January to July but leaving the AI Office's original forecast figures untouched, so no variance check has been happening. (speaker unconfirmed)
- AI vendor invoices arrive consolidated at account level covering all users, so per-person and per-project token attribution is not currently available from the vendor billing. (stated by @bonaventure-wong)
- Andrew Soane builds sophisticated marketing systems - websites, images, videos, HTML, and a skill that drives a browser into LinkedIn - without writing software, using Claude skills; the CEO observed this would previously have needed a team of around 200. (speaker unconfirmed)
- Andrey Timokhov distributes skills through GitHub version control: he checks and tests each functional change on Windows, commits it, and publishes to everyone at once, so users never install anything. (speaker unconfirmed)
- Google Cloud and Google Workspace spend is not currently recognised as AI cost in the budget even though it includes purchased Google Cloud tokens and the Gemini entitlement; Gemini is not in use because it is behind competitors. (speaker unconfirmed)
- Prime Radiant is framed internally as a learning system rather than a wiki or transcript archive: it captures the reasoning behind decisions so people can find out why things are done a certain way without having to ask the CEO. (speaker unconfirmed)

## Open questions

- How should in-month token spend spikes be handled in the forecast when budgeting on an average conceals them? (speaker unconfirmed)
- What is the average token consumption per person, and how should it be derived given vendor invoices are consolidated? (raised by @bonaventure-wong)
- Should Janus move workloads to a cheaper model provider such as Kimi, given the CEO's view that model quality is now roughly at par and cost is the differentiator? (raised by @bonaventure-wong)
- Will Janus commit to replacing Xero with an in-house ledger, and if so when and at what resourcing cost? (speaker unconfirmed)
- What is the AI Office scaling model beyond the next hire - does it scale with the number of departments served, or stay flat as AI coding productivity increases? (raised by @bonaventure-wong)

## Blockers

- Prime Radiant instances still run on individual users' laptops rather than in the cloud, so they cannot be administered or logged into remotely, which is what makes rollout and support labour-intensive today. (blocks: [[prime-radiant]]; speaker unconfirmed)

## Tool mentions

- [[hostinger]] — the single host everything currently runs on, at roughly USD 148/month
- [[anthropic-claude]] — per-seat subscription going from two to three seats, plus a separate token line; expected price rise from October
- [[openai]] — spend spike from switching to ChatGPT for coding while building the website
- [[google-cloud]] — unrecognised AI cost - tokens were purchased but the spend is not categorised as AI
- [[google-workspace]] — per-seat licence linked to headcount, and includes an unused Gemini entitlement
- [[xero]] — named as the next system to replace in-house because it is only a ledger
- [[airwallex]] — cannot be replaced in-house because it requires financial licences and partnerships; daily use takes Finance 10-15 minutes
- [[figma]] — candidate for cancellation from the AI Office tool stack
- [[notion]] — raised in the tool-cleanup pass as a subscription under review
- [[canva]] — moved to production use by another team and no longer used by the AI Office, raising the question of how transferred tools are budgeted
- [[kimi]] — cheaper model provider floated as a cost alternative to Anthropic
- [[github]] — version control used to test and publish skills to everyone at once, so users never install anything
- [[slack]] — per-seat licence linked to headcount, with a minimum seat count on one of the plans
- [[mailchimp]] — deliberately not used - marketing runs a simple in-house mailing system with its own database
- [[fireflies]] — cited as the transcription input, with the point that Prime Radiant is more than Fireflies
- [[claude-code]] — named alongside Codex as what the incoming technology team will use for engineering
- [[deel]] — HR platform (transcribed as 'deal') removed and replaced with an in-house HR system

## Topics

- budget-forecast
- token-costs
- headcount-planning
- ai-vendor-spend
- cost-allocation
- prime-radiant-scaling
- build-vs-buy
- ai-literacy

## Related

- Project: [[prime-radiant]] — the memory/knowledge system whose scaling, staffing and commercialisation is the strategic spine of the meeting
- Vendor: [[anthropic]] — per-seat and token budgeting discussed in detail, plus an expected October price increase
- Vendor: [[openai]] — cause of the largest cost variance in the budget under review
- Vendor: [[google-cloud]] — unbudgeted AI token spend identified during the line-by-line review
- Vendor: [[hostinger]] — the sole infrastructure host at roughly USD 148/month
- Vendor: [[xero]] — named as the next system to replace in-house and the target of the ledger rebuild idea
- Vendor: [[airwallex]] — used as the counter-example of a system that cannot be rebuilt because of licensing
- Person: [[jehad-altoutou]] — the AI Office's second engineer; workload discussed and named as the standup counterpart for token review
- Person: [[andrew-soane]] — cited as the reference AI-native operator and as the marketing budget approver for SaaS spend
- Person: [[andrey-timokhov]] — named as SaaS admin of record, skill publisher via GitHub, and payment executor
- Person: [[euclid-wong]] — his team named as owning the tech stack that production costs are allocated against
- Person: [[emma-mccall]] — training remit extended to cover internal employee AI training

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Speaker 1 (Michael): could be more than one person; candidates: `michael-bickford`, `michael-bidford`, `michael-bigfoot`, `michael-bruck`, `michael-dxb-office`, `michael-long`, `michael-ray-gray`, `michael-redrey`, `michael-riadi`, `michael-riady`, `michael-riyadi`, `michael-yadi`. Inferred surname 'bruck' is never said in the transcript.
- Speaker 2 (Ann): could be more than one person; candidates: `ann`, `ann-greed`. Inferred surname 'greed' is never said in the transcript.
- Unattributed until confirmed: 10 in action items, 1 in blockers, 5 in decisions, 10 in findings, 5 in long horizon, 2 in open questions, 3 in this week

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KYS82WN0YJPCYQ4GVZ8GM53A)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.8
- Rationale: Content coverage is strong and all 7 decisions plus 4 open questions from this meeting already exist as correctly-sourced vault pages, so no content repair is needed. The revise is for two things: (1) confirming/qualifying the Speaker 1/2/3 identity mapping that 8 action items and several findings depend on, and (2) preventing an 11th near-duplicate 'who said what in this Fireflies meeting' question page from being created when the vault already has a large open cluster on the same root cause.
- Transcript coverage: full
- Applied:
  - held people/michael-bruck for review (identity unconfirmed)
  - held people/ann-greed for review (identity unconfirmed)
- Recommended knowledge updates:
  - defer_review: people/michael-bruck (0.6)
  - defer_review: people/ann-greed (0.6)
  - defer_review: people/bonaventure-wong (0.65)
- Rejected noise:
  - question: The vault already carries 10+ open, near-identical questions about Fireflies generic speaker labels across many meetings, with no resolution pattern applied yet. Adding an 11th per-meeting variant is noise; this meeting's specific attribution doubt is captured in review_required and the people-page defer_review actions instead, which is enough for a curator or the employee to act on.
- Review required:
  - ambiguous_source: sources/meetings/2026-07-30-ai-office-budget-token-cost-forecast.md (Speaker 1 = Michael Bruck, Speaker 2 = Ann Greed, Speaker 3 = Bonaventure Wong, all MEDIUM confidence) - Independently re-tested the mapping against the full transcript. The Fireflies attendee list holds only bonaventurew@janusd.com and no speaker ever self-identifies. The parser's own flagged contradiction - Speaker 1 referring to 'bond venture' (Bonaventure) in the third person at 11:27 while saying 'It will provide to you the background knowledge... without having to go to bond venture to cheque' - does not actually break the mapping on closer reading: in context Speaker 1 is explaining Prime Radiant's benefit to Speaker 2 (who has just shown she doesn't know what the system is, 'Oh, like the wiki thing'), and referring to a third colleague present by name during a group conversation is normal, not self-reference. Independently found multiple, mutually reinforcing threads that support the existing mapping instead: Speaker 1 runs the daily standup with 'J'/Jehad and owns the Hostinger host and the original $1,000 token placeholder (AI Office lead); Speaker 2 is unfamiliar with Prime Radiant, reads budget line items off her own sheet, and admits 'I haven't been doing that' about reconciliation (Finance); Speaker 3 sets funding/headcount policy ('I need to know what we've got to prepare for funding'), tells Speaker 1 'Production is technology, nothing to do with you', and is the Fireflies account holder (CEO). Net conclusion: the mapping holds and is better-supported than the flagged contradiction suggested, but it is still purely content-inferred with zero explicit self-identification, and 8 action items plus several findings/quotes are attributed on this basis. Recommend the employee (a) confirm ownership of the 8 action items against the mapping in the meeting note before treating them as final for Monday assignment, and (b) rename the Speaker 1/2/3 labels to real names in Fireflies for this recording, and set up per-participant audio or enrolled voice profiles going forward so future AI Office/Finance/CEO meetings diarise correctly without this manual re-derivation.
  - other: questions/ (Fireflies speaker-label / diarisation cluster - 10+ open pages, e.g. who-actually-said-what-in-this-meeting-and-can-the-fireflies-speaker-voc.md, how-should-fireflies-speaker-labels-be-corrected-for-meetings-where-seve.md, how-should-fireflies-speaker-labels-be-corrected-so-that-meeting-attribu.md, can-fireflies-speaker-labels-be-corrected-so-that-contributions-from-the.md, should-the-fireflies-speaker-label-jdg-cr02-dxb-office-be-mapped-to-andr.md, who-are-speaker-1-and-speaker-2-in-this-recording-and-can-the-speaker-la.md, who-are-the-four-speakers-on-this-recording-and-can-the-speaker-labels-b.md, who-are-the-speakers-on-this-recording-and-can-they-be-relabelled-in-fir.md, who-will-rename-the-shared-conference-room-speaker-labels-in-fireflies-s.md) - This meeting adds a 10th-plus data point to a systemic, unresolved Fireflies attribution defect spanning at least a year of meetings (earliest dated source 2025-11-17) with none marked answered. A curator or evolution pass should consolidate this into a single canonical policy/decision (e.g. mandatory per-participant audio or enrolled voice profiles for leadership/2026-06-09-finance meetings) rather than continuing to accumulate one open question per affected meeting.
