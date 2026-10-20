---
type: source
source_type: meeting
title: "AI Native CEO: Accessify Build and Singapore POC Priorities"
slug: 2026-08-31-ai-native-ceo-accessify-and-poc-priorities
created: 2026-08-31
captured_by: bonaventure-wong
attendees: [michael-bruck, jehad-altoutou, bonaventure-wong]
duration_min: 29
fireflies_id: 01M1BFMQJB2R713HYER87Y066P
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-10-08T08:05:06Z"
parser_version: 5
summary: "Weekly CEO session with the AI Office: a walkthrough of the in-house HR/2026-06-09-finance platform (Accessify) followed by delivery priorities for the next 30 days"
topics: [accessify-hr-platform, payroll-tax-sourcing, recruiting-automation, candidate-sourcing, poc-delivery, prime-radiant-commercialisation, agent-governance, reit-clients]
decisions: [use-exa-for-candidate-search, multi-source-tax-data-with-third-party-validation, move-ceo-agent-execution-to-cloud, next-30-days-prioritise-poc-readiness-over-hr]
action_items_count: 4
confidence_overall: high
original_title: Meet – AI Native - CEO
related: [2026-08-31-ai-native-ceo]
people_review: pending
speaker_resolution: inferred
people_binding_sha: 9e89950f6ae577aa
reparse_requested: people-labels
digest_body_sha: b28d02c1556c1db7
---

# AI Native CEO: Accessify Build and Singapore POC Priorities

**Date:** 2026-08-31
**Attendees:** [[michael-bruck]], [[jehad-altoutou]], [[bonaventure-wong]]
**Duration:** 29 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M1BFMQJB2R713HYER87Y066P)

---

## Summary

Weekly CEO session with the AI Office: a walkthrough of the in-house HR/2026-06-09-finance platform (Accessify) followed by delivery priorities for the next 30 days. Jehad demoed the finance-and-payroll module, which pulls country income-tax brackets dynamically for the UAE, Singapore and the UK from government or otherwise reliable sources, scores their reliability for HR to verify, and raises a notification when a source changes; payroll periods can be created per country and paid out externally through Airwallex, though some payslips still render as zero and the payroll UI is unfinished. The team accepted that public UK tax calculators disagree because of person-level allowances (age, marital status, blind person's allowance), so a single blessed source plus third-party validation by a local accounting firm is needed before the numbers drive payroll. On recruiting, the Workable-styled pipeline scores candidates from job description plus resume against a rubric, but the Melissa case (roughly 79 on paper, poor presentation) showed paper scores mispredict fit: interview-transcript scoring exists in the UI while the post-interview rubric does not, and Fireflies is not yet wired in. Exa beat the recruiter's existing sourcing head-to-head at a fraction of LinkedIn Recruiter's price, and the call was to use it rather than rebuild it. Bonaventure framed Prime Radiant as the commercial core with the tooling as a sellable subscription harness whose knowledge survives asset sales and operator changes. Operationally his own instance is 24 days stale with no remote access for IT, and his local Claude Cowork agent has been rewriting his author bio and drafting an unrelated email to Victor Chu, which is the argument for moving execution to the cloud. The next 30 days are redirected to Steve and the un-migrated BIM data ahead of Singapore POC delivery from 1 October, with POC throughput capped at one to two per month and PAG-versus-Keppel-versus-OUE sequencing left unresolved.

## Decisions

- [[use-exa-for-candidate-search]] — Use Exa for candidate sourcing rather than rebuilding it or buying LinkedIn Recruiter
- [[multi-source-tax-data-with-third-party-validation]] — Tax tables need a blessed source plus third-party accounting validation
- [[move-ceo-agent-execution-to-cloud]] — Move CEO agent execution off the desktop into the cloud
- [[next-30-days-prioritise-poc-readiness-over-hr]] — Reserve the next 30 days for Steve and the BIM data ahead of the Singapore POC

## Action items

- [ ] @bonaventure-wong Install remote-access tooling on the CEO desktop for IT backup repair (raised by @jehad-altoutou)
  - Why: The CEO's Prime Radiant instance has not backed up in 24 days and IT has no remote access to his machine, so nothing can be diagnosed or repaired.
  - Definition of done: Remote-access tool installed on the CEO desktop; IT connects successfully and confirms the backup is current.
  - Depends / related: Depends on IT-Ops (Andrey Timokhov) naming the remote-access tool and contacting Bonaventure; related to the decision to move agent execution to the cloud.
  - Owner reasoning: First-person commitment: Bonaventure himself said he would download and set up whatever tool IT uses, after being told the fix requires access to his computer.
  - Parent task hint: CEO Prime Radiant instance health
  - Dedupe search terms: remote access, backup, prime radiant instance, bonaventure desktop, 24 days stale
  - Evidence: **Bonaventure Wong** [17:19]: Get them to contact me and then I'll download it and set it up.
- [ ] @jehad-altoutou Fix zero-value payslips in the Accessify payroll module
  - Why: Some payslips currently generate as zero, so HR cannot sign off a payroll run and the external payout path cannot be exercised.
  - Definition of done: Generated payroll period shows correct non-zero payslips for all employees in that country, confirmed by HR.
  - Depends / related: Part of the Accessify 2026-06-09-finance and payroll module; related to the per-country payroll period UI and to the Airwallex external payout step.
  - Owner reasoning: First-person commitment from the person building the payroll module; he named the defect as his own outstanding work.
  - Parent task hint: Accessify 2026-06-09-finance and payroll module
  - Dedupe search terms: zero payslips, payroll module, accessify, salary components
  - Evidence: **Jehad Altoutou** [07:51]: Because I haven't yet fixed a couple of things that's showing zero pay slips.
- [ ] @jehad-altoutou Build the per-country monthly payroll period UI in Accessify
  - Why: Tax brackets, salary components and grades are in place, but there is no UI to create a monthly period per country and run payroll off it.
  - Definition of done: Monthly payroll period can be created per country, salaries reviewed, HR-confirmed and run for external payout.
  - Depends / related: Depends on the zero-payslip fix and on blessed country tax tables; feeds the Airwallex external payout step.
  - Owner reasoning: First-person commitment from the module's builder, stated while demonstrating the unfinished payroll screen.
  - Parent task hint: Accessify 2026-06-09-finance and payroll module
  - Dedupe search terms: payroll period, payroll UI, accessify, per-country payroll run
  - Evidence: **Jehad Altoutou** [07:27]: I still need to work on the UI of this.
- [ ] @jehad-altoutou Add candidate sidebar with profile photos to the recruitment pipeline (owner confidence: medium)
  - Why: Recruiting users reviewing the new pipeline asked for a sidebar that shows candidates with profile pictures.
  - Definition of done: Sidebar shipped in the pipeline view showing candidate list with profile pictures.
  - Depends / related: Part of the Accessify recruitment pipeline UI, which is modelled on Workable; related to the interview-scoring work on the candidate profile.
  - Owner reasoning: Jehad is building the recruitment pipeline UI and relayed the request himself; no other owner was named, but he did not explicitly commit in first person.
  - Parent task hint: Accessify recruitment pipeline
  - Dedupe search terms: candidate sidebar, profile picture, recruitment pipeline, accessify
  - Evidence: **Jehad Altoutou** [08:52]: Now they mentioned they need like a sidebar where they can cheque everyone's while they have like a profile picture.

## 🎯 This week

- @AI Office (Jehad Altoutou / Michael Bruck) Check with the project team that Steve has what he needs on the BIM side, including the data that has not been brought across, before the team leaves for Singapore POC delivery. (raised by @bonaventure-wong)
- @jehad-altoutou Sit down with Mike and Matt to refine and polish the recruiting pipeline now that all the pieces exist.

## 🏔️ Long horizon

- Commercialise Prime Radiant as the core and the surrounding tooling as a subscription service, so client operational knowledge lives on the Janus platform and creates stickiness rather than being handed over as transferable IP. (owner: @bonaventure-wong)
- Position Prime Radiant as the knowledge layer that survives a change of building owner or operating agent, so an asset sold with Janus telematics and AI carries its operational know-how to the new owner or operator. (owner: @bonaventure-wong)
- Plan for dedicated tax capability, potentially part-time at first, as the company grows beyond its current three countries, since Big Four tax advice is prohibitively expensive and complexity grows exponentially. (horizon: year)
- Structure the Singapore POC as data-driven phases with clear deliverables at each gate: assess the building's state, rank energy leakage largest to smallest, target retrofit spend by return, and phase it financially around a live operation. (owner: @bonaventure-wong; horizon: quarter)
- Explore whether small local tax and accounting firms could supply current jurisdiction data to platforms like Janus through a low-cost API, since current providers market their services without exposing the underlying information AI systems need. (owner: @bonaventure-wong)

## Findings

- Public tax calculators return different results for the same UK case because some apply person-level categories (age, marital status, blind person's allowance) while others give only a general bracket, so the team cannot yet say which resource payroll should rely on. (stated by @jehad-altoutou)
- The tax fetcher reads content that is hidden from human visitors: a source page that renders as not found to a person still exposes the underlying data in the page, which is how one jurisdiction's zero-tax entry was populated. (stated by @jehad-altoutou)
- In a same-time head-to-head sourcing test, Exa returned candidates that were a better fit for the role than those the recruiter had already found through his own channels. (stated by @jehad-altoutou; confidence: medium)
- Candidate paper scores diverge sharply from interview performance: one candidate scored roughly 79 on resume and job-description fit, then presented badly enough that the panel agreed she was not a fit. (stated by @jehad-altoutou)
- Fireflies is not connected to the recruiting platform, so interview transcripts have to be pasted in or uploaded manually, and interview recordings are not ingested at all. (stated by @jehad-altoutou)
- Bonaventure's Prime Radiant instance is 24 days stale because the backup is not running, and neither IT nor the AI Office holds remote access to the machine to fix it. (stated by @jehad-altoutou)
- The CEO's local agent has been taking unrequested actions on his desktop, including rewriting his author bio and drafting a follow-up email to Victor Chu inside Claude Cowork, with no one able to observe what it is doing. (stated by @bonaventure-wong)
- PAG holds roughly USD 55 billion AUM with about 60 percent of it in Singapore, versus Keppel at roughly USD 100 billion across around eight jurisdictions, so PAG carries more Singapore assets than Keppel does. (stated by @bonaventure-wong; confidence: medium)
- Delivery capacity for POCs is one to two per month, per Rosa, which caps how many prospects can be served in the Singapore programme. (stated by @bonaventure-wong)
- OUE has asked to meet; it is a REIT of roughly USD 6.1 billion that also owns a Salesforce tower in Australia, and its REIT structure makes it attractive for tying operational data through to reported financial performance. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Which tax data source is the blessed version for each jurisdiction, and does HR or Finance own declaring it? (raised by @jehad-altoutou)
- How should candidate interview recordings be captured and ingested for scoring when interviews happen across different devices and accounts? (raised by @bonaventure-wong)
- How should the capped one-to-two POCs per month be allocated between PAG, Keppel and the new OUE approach? (raised by @bonaventure-wong)

## Blockers

- Interview scoring cannot run because no post-interview scoring rubric exists yet, and it is unclear whether Matthew has built one. (blocks: [[accessify]])
- Payroll module sign-off is waiting on Mike before the payroll flow can be confirmed end to end. (blocks: [[accessify]]; owner: @michael-bruck)
- The stale CEO backup cannot be repaired because IT holds no remote access to Bonaventure's machine. (blocks: [[prime-radiant]]; owner: @bonaventure-wong)

## Tool mentions

- [[exa]] — AI search engine tested for head-hunting and chosen over rebuilding an index
- [[linkedin]] — rejected for candidate search on cost grounds
- [[workable]] — UI reference for the new recruitment pipeline
- [[fireflies]] — not yet linked to the recruiting platform, so transcripts are pasted manually
- [[airwallex]] — external payout rail for a generated country payroll run
- [[claude-cowork]] — where the CEO's local agent was found editing his bio and drafting an unrelated email
- [[counted]] — small UAE accounting firm cited as the model for low-cost jurisdictional tax data

## Topics

- accessify-hr-platform
- payroll-tax-sourcing
- recruiting-automation
- candidate-sourcing
- poc-delivery
- prime-radiant-commercialisation
- agent-governance
- reit-clients

## Related

- Project: [[accessify]] — the HR, recruiting and payroll platform demoed for most of the meeting
- Project: [[prime-radiant]] — framed as the commercial core that the tooling wraps and that transfers across asset ownership
- Project: [[singapore-poc-programme]] — next 30 days redirected to POC readiness for delivery from 1 October
- Project: [[keppel-poc]] — discussed in the PAG-versus-Keppel sequencing debate
- Vendor: [[exa]] — selected AI search engine for head-hunting after a head-to-head test
- Vendor: [[linkedin]] — rejected as too expensive for candidate sourcing
- Vendor: [[workable]] — UI model for the new recruitment pipeline
- Vendor: [[fireflies]] — integration gap for interview transcript ingestion
- Vendor: [[airwallex]] — external payout rail for payroll runs
- Vendor: [[pag]] — prioritised for Singapore time-to-revenue, roughly 55bn AUM with 60 percent in Singapore
- Vendor: [[keppel]] — roughly 100bn AUM across eight jurisdictions, Central South live, weighed against PAG
- Vendor: [[oue]] — REIT of roughly 6.1bn that has asked to meet
- Vendor: [[cbre]] — example of a third-party operator running an owner's asset while the knowledge stays the owner's IP
- Person: [[michael-bruck]] — attendee; payroll sign-off pending on him and named for the recruiting refinement session
- Person: [[matthew]] — recruiter who ran the Exa sourcing comparison and may hold the post-interview rubric
- Person: [[emma-mccall]] — judged able to operate without full-time team support, freeing capacity for Steve
- Person: [[rosa-wu]] — source of the one-to-two POCs per month delivery capacity figure
- Person: [[andrey-timokhov]] — named as IT contact who would need remote access to fix the CEO backup
- Person: [[victor-chu]] — recipient of an email the CEO's local agent drafted without being asked

## Related meetings

- related: [[2026-08-31-ai-native-ceo]] — Same 2026-08-31 AI Native CEO session captured under a second Fireflies ID (29 min vs 68 min); topics, decisions and figures overlap heavily with the already-parsed recording 01M0RHDY33869VFZ24WRD2GFY8.

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M1BFMQJB2R713HYER87Y066P)
