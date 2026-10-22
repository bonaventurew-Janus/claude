---
type: source
source_type: meeting
title: P to J Transition CEO Weekly Meeting
slug: 2026-02-17-p-to-j-transition-ceo-weekly-meeting
created: 2026-02-17
captured_by: bonaventure-wong
attendees: [bonaventure-wong, rosa-wu, euclid-wong, jdg-cr02, unidentified-dxb]
duration_min: 33
fireflies_id: 01KH7Y5W4A0JM85P9QPTK3BR44
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-28T13:35:50Z"
parser_version: 5
summary: "Bonaventure used the weekly transition slot, held over Chinese New Year with Rosa Wu dialling in from holiday, to set the operating structure for the China R&D handover rather than to review status"
topics: [transition-handover, china-rd-team, outsourcing, hiring-constraints, technical-writer, ai-native, bilingual-platform, project-delivery]
decisions: [two-track-split-of-china-transition-ownership, one-person-one-focused-task-staffing-rule, persegi-outsourcing-plus-seconded-janus-manager]
action_items_count: 6
confidence_overall: high
original_title: P to J Transition CEO weekly meeting
related: [2026-02-24-p-to-j-transition-ceo-weekly-meeting, p-to-j-transition]
child_meetings: [2026-02-24-p-to-j-transition-ceo-weekly-meeting]
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-dxb]
people_binding_sha: 1c56da3cdc4a7d37
meeting_qa_blocked_count: 3
meeting_qa_version: 1
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.85
meeting_qa_blocked_on: "privacy, topic_merge"
reparse_requested: people-labels
digest_body_sha: 5c364a148bb201b6
---

# P to J Transition CEO Weekly Meeting

**Date:** 2026-02-17
**Attendees:** [[bonaventure-wong]], [[rosa-wu]], [[euclid-wong]], [[jdg-cr02]], Unidentified speaker (unconfirmed: Dxb)
**Duration:** 33 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KH7Y5W4A0JM85P9QPTK3BR44)

---

## Summary

Bonaventure used the weekly transition slot, held over Chinese New Year with Rosa Wu dialling in from holiday, to set the operating structure for the China R&D handover rather than to review status. He asked Rosa and Euclid to split the transition into two owned tracks - product, platform and code on one side, training, documentation and project-delivery workflow on the other - with no silos and each able to cover for the other, and required a definitive written ownership list for the in-person session the following week. He described the China delivery model: Persegi engaged as a contracted outsourcing service in Shantou with headcount and salaries documented, a separately hired Janus employee seconded in to manage the team, and a Dubai-side liaison bridging that team to the future CTO or head of infrastructure, since neither side is expected to share a language; strong technical English is set as a prerequisite on the China side. Hiring is the binding constraint: onboarding any recruitment agency to Janus's single non-negotiable standard terms takes three to four weeks, the senior head-of-infrastructure hire takes the same, the first HR hire joins this week, and a temporary devops freelancer is possible but blocked on an unresolved question of how a China-based contractor reaches the Janus AWS estate, by shipped preloaded laptop or VPN. Bonaventure named a bilingual technical writer as the key near-term hire and set a staffing rule that one person owns one focused task, calling split-role staffing cheating; Rosa countered that the writer and code reviewer should ideally be an internal person who later takes over the product. He then laid out the long-horizon thesis of an AI-native, fully bilingual platform where Janus certifies licensed engineers and becomes the Uber of engineers, migrating key accounts to engineer-light operations across ten countries starting with UAE, with the Netherlands pitch resting on compliance and 96 electricity price changes per day. Rosa closed with delivery detail: the current project-delivery documentation is not fully fit for global delivery and her team needs about a month to rewrite the workflows, while the Rexel pilot needs acceleration and Singapore's workshop and IPC agent delivery can wait. Nothing on track assignment, hire profiles or the R&D operating model was closed - all of it was deliberately deferred to the in-person meeting.

## Decisions

- [[two-track-split-of-china-transition-ownership]] — Split the China transition into two owned tracks with mutual cover
- [[one-person-one-focused-task-staffing-rule]] — One hire owns one focused task, not two half-tracks
- [[persegi-outsourcing-plus-seconded-janus-manager]] — China R&D runs as a Persegi outsourcing contract with a seconded Janus manager

## Action items

- [ ] @rosa-wu Produce definitive ownership split for the two China transition tracks (due: 2026-02-24; raised by @bonaventure-wong)
  - Why: Bonaventure requires one accountable owner per transition track, with both parties cross-informed so either can cover the other.
  - Definition of done: Written two-track responsibility list agreed by Rosa and Euclid and reviewed in the Dubai in-person session.
  - Depends / related: Depends on Euclid Wong and on the in-person session in Dubai the week of 2026-02-23.
  - Owner reasoning: Direct delegation from Bonaventure to Rosa and Euclid jointly, followed by a first-person commitment from Rosa that she and Euclid would work out the separate targets and the details for each.
  - Parent task hint: China R&D transition handover
  - Related existing tasks: China R&D transition handover
  - Dedupe search terms: ownership split, transition track, Rosa Euclid, product delivery track
  - Evidence: Bonaventure Wong: I want to have a definitive list of what you're responsible, what the other responsible, but keeping both sides in the loop.
- [ ] @rosa-wu Specify hire profiles for the technical writer and code or infrastructure reviewer (due: 2026-02-24; raised by @bonaventure-wong)
  - Why: Budget is available but cannot be released against an undefined role; hiring takes three to four weeks minimum so specification is on the critical path.
  - Definition of done: Role profiles for both tracks, including language requirements, sent to Bonaventure so a recruitment brief can be issued.
  - Depends / related: Depends on Bonaventure Wong for budget, Euclid Wong for the second track, and recruitment agency onboarding lead time.
  - Owner reasoning: Direct delegation; Bonaventure said a bare list of headcount is not good enough for budget management and asked Rosa and Euclid to name the role types, and Rosa engaged with the question by raising her preference for an internal candidate.
  - Parent task hint: China R&D team buildout
  - Related existing tasks: Technical writer hire, China R&D team buildout
  - Dedupe search terms: technical writer, code reviewer, hire profile, Mandarin English documentation
  - Evidence: Bonaventure Wong: then you need to decide and let me know because it takes time to hire.
- [ ] @bonaventure-wong Resolve remote access route to AWS for the China-based devops contractor (due: 2026-02-24)
  - Why: The temporary devops freelancer is the stopgap for the head-of-infrastructure gap but cannot start without a sanctioned route into the AWS estate.
  - Definition of done: Access method chosen and documented so IT can provision a China-based contractor without an exception.
  - Depends / related: Depends on IT, the head of infrastructure hire, and shipping and battery constraints on preloaded laptops.
  - Owner reasoning: First-person commitment - Bonaventure said he is still working on it and that he has asked IT to think about it as an infrastructure question.
  - Parent task hint: China R&D team buildout
  - Related existing tasks: Contractor access to AWS, Head of infrastructure hire
  - Dedupe search terms: AWS access, VPN, devops freelancer, preloaded laptop China
  - Evidence: Bonaventure Wong: Or are we able to have him VPN into ours our infrastructure here.
- [ ] @bonaventure-wong Put the Persegi outsourcing contract in place with headcount and salaries documented
  - Why: China R&D capacity depends on Persegi; without a written contract the cost, headcount and escalation path stay undefined as the team scales.
  - Definition of done: Signed outsourcing agreement with Persegi specifying headcount, salaries and the service relationship.
  - Depends / related: Depends on Persegi, Janus standard contract terms, and the seconded Janus manager for Shantou.
  - Owner reasoning: First-person commitment - Bonaventure said he has to go into contract with them and that headcount and salary terms need to be determined and documented.
  - Parent task hint: China R&D team buildout
  - Related existing tasks: China R&D team buildout
  - Dedupe search terms: Persegi, outsourcing contract, Shantou, headcount salary
  - Evidence: Bonaventure Wong: So I have to go into contract with them and we need to determine how many people, what the salary
- [ ] @rosa-wu Rewrite project-delivery workflow and standard documents for global delivery (due: 2026-03-17)
  - Why: The current delivery documentation is not fully fit for global delivery and would propagate a market-specific process into every new country.
  - Definition of done: Rewritten delivery workflow and standard project-delivery document set complete and usable outside the original market.
  - Depends / related: Depends on Lysander Liu's input, the delivery team returning after Chinese New Year, and validated documentation tooling.
  - Owner reasoning: First-person commitment - Rosa raised the gap herself after discussion with Lysander, owns the project-delivery track, and gave the one-month estimate for her team.
  - Parent task hint: Global project delivery standardisation
  - Related existing tasks: Project delivery documentation rewrite
  - Dedupe search terms: delivery workflow rewrite, standard project delivery documents, global delivery, Rosa Wu documentation
  - Evidence: Rosa Wu: the current version I feel that is not suitable totally 100% suitable for the global delivery.
- [ ] @bonaventure-wong Complete Singapore entity opening to enable employment contracts (owner confidence: medium)
  - Why: Planned hires, including the manager to be seconded into Shantou, cannot be contracted until the Singapore entity can act as employer.
  - Definition of done: Singapore entity registered and able to issue employment contracts.
  - Depends / related: Depends on entity formation work and is a precondition for the Singapore-sourced hires.
  - Owner reasoning: First-person commitment, but stated in passing at the close of the meeting with no timeline; the entity formation work may sit with corporate services rather than Bonaventure directly.
  - Parent task hint: Singapore entity setup
  - Related existing tasks: Singapore entity setup
  - Dedupe search terms: Singapore entity, employment contract, company incorporation
  - Evidence: Bonaventure Wong: So anyways Singapore should be open the company so I can go into contract for employment for everything.

## 🎯 This week

- @bonaventure-wong Hold the in-person working session in Dubai once Rosa is in town, going step by step through the workload split, hiring, team support and the Rich Source and Keppel timelines; Bonaventure explicitly does not want deliverables before then.
- @bonaventure-wong Complete the first HR hire this week and give her access to the China talent-pool channels so she can start driving sourcing.
- @rosa-wu Help get the new HR hire set up with the China recruiting channels while in Dubai. (raised by @bonaventure-wong)
- @euclid-wong Walk through the company-in-a-box deliverables during the in-person session next week. (raised by @bonaventure-wong)
- @rosa-wu Accelerate the Rexel pilot: compile the list of results and produce the second-phase delivery scheme and cost estimation - Rosa flagged this as the more urgent of the two pilot tracks.
- @rosa-wu Progress the Singapore pilot workshop preparation and IPC agent delivery, explicitly at lower priority than Rexel.

## 🏔️ Long horizon

- Build Janus into the Uber of engineers: a certified gig platform where licensed engineering professionals are credentialed by Janus and take work orders through the platform, opened market by market over roughly 12 to 24 months. (owner: @bonaventure-wong; horizon: year)
- Migrate key accounts away from their own in-house engineers in phases so they become engineer-light, with Janus owning the engineering last mile while the accounts keep the contract and commercial relationship. (owner: @bonaventure-wong; horizon: year)
- Make every Janus tool bilingual by default so an engineer can take a work order in their own language anywhere in the world, treating technical translation for the physical trades as a capability general translators cannot provide. (owner: @bonaventure-wong; horizon: year)
- Expand to around ten countries with UAE first and the Netherlands as the live pitch, Canada named as a later market, and offices in each market except mainland China where Hong Kong serves instead. (owner: @bonaventure-wong; horizon: year)
- Use UAE as the 24-month test bed for the model: move from autonomous building management to outsourced engineering performed by Janus-licensed engineers operating independently on their own visas. (owner: @bonaventure-wong; horizon: year)
- Connect the platform to global e-commerce so the best-priced part or hardware is delivered to the site to coincide with the engineer's arrival. (owner: @bonaventure-wong; horizon: year)
- Recruit a senior head of infrastructure whose remit also covers running the AI-native infrastructure, positioned as the technical growth path inside the company. (owner: @bonaventure-wong; horizon: quarter)
- Stand up the China R&D organisation in phases rather than all at once, sequencing each phase against what hiring can realistically deliver. (owner: @bonaventure-wong; horizon: quarter)
- Build the young R&D bench through campus recruiting at Tsinghua and a second Beijing university, with HR travelling on site to interview and run internships. (owner: @bonaventure-wong; horizon: quarter)
- Reposition Rosa Wu after roughly 18 months, by which point a CTO is expected to have taken over the technical organisation and Janus depends less on its sister company; a separate career-path conversation was promised. (owner: @bonaventure-wong; horizon: year)
- Hire for domain expertise and efficiency ahead of English fluency, placing people into the markets where their language profile fits, on the expectation that AI-native tooling will remove language as a constraint. (owner: @bonaventure-wong)

## Findings

- Onboarding any recruitment agency to Janus's single, non-negotiable standard terms takes at least three to four weeks, because Janus operates exactly one agreement and will let an agency walk rather than vary it. (stated by @bonaventure-wong)
- Filling the senior head-of-infrastructure role will itself take at least three to four weeks to close, which is why a temporary devops freelancer is being considered as a stopgap. (stated by @bonaventure-wong)
- The AI Office has found tooling that turns a simple written set of steps into a process flow and flags missing steps, collapsing roughly an hour of process documentation into under a minute and making flow auditing feasible at scale. (stated by @bonaventure-wong; confidence: medium)
- There are roughly 2,000 to 3,000 plus documentation items that must be accurately reviewed, and the accuracy of the newly found tooling has not yet been assessed, so tool validation is a prerequisite to relying on it. (stated by @bonaventure-wong; confidence: medium)
- The current project-delivery documentation is not fully suitable for global delivery; Rosa's team estimates about one month to modify and rewrite the workflows and standard delivery documents. (stated by @rosa-wu; confidence: medium)
- There is currently no one to take over the R&D work, so Rosa's handover is limited to organising source code and documentation until an R&D management team exists. (stated by @rosa-wu)
- The Netherlands opportunity is driven by compliance plus the ability to optimise against roughly 96 electricity price changes per day, which the grid uses to curb consumption, alongside carbon-emission offsetting. (stated by @bonaventure-wong; confidence: medium)
- Rich Source and Keppel are the only two accounts currently applying timeline pressure; the CEO's position is to maintain the committed timeline and manage those relationships himself. (stated by @bonaventure-wong; confidence: medium)
- Bonaventure's operating view is that in this phase communication is 99 percent of success and the actual work is 1 percent, which is the stated reason the office was set up to manage cross-border coordination. (stated by @bonaventure-wong; confidence: medium)
- Bonaventure considers the foundational approach for going AI-native now solved after a period of trial and error, which unlocks building the rest of the stack on top of it. (stated by @bonaventure-wong; confidence: medium)
- Two additional headcount were approved into Michael Bruck's AI Office specifically to run product evaluation, and the CEO wants an explicit in-or-out evaluation process producing verdicts quickly, since the fundamental infrastructure choice depends on it. (stated by @bonaventure-wong; confidence: medium)
- The AI-native shift has changed which roles Janus hires and how, to the point that the current hiring profile is described as the opposite of what the company hired for previously. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Which of Rosa Wu and Euclid Wong owns the product, platform and code track, and which owns the training, documentation and project-delivery track? (raised by @bonaventure-wong)
- How should a China-based devops contractor be given access to the Janus AWS estate - by shipping a preloaded Janus laptop or by granting VPN access into the Dubai infrastructure? (raised by @bonaventure-wong)
- Should the technical writer and code reviewer be external hires, or an internal team member who later takes over the product manager or technical architecture role? (raised by @rosa-wu)
- Which documentation and translation tooling is accurate enough to be relied on across the 2,000 to 3,000 plus document corpus? (raised by @bonaventure-wong)
- What operating model will govern the China R&D team once the outsourcing contract and liaison structure are in place? (raised by @bonaventure-wong)

## Blockers

- No one exists yet to receive the R&D handover, so the technical track is limited to organising source code and documentation until an R&D management team is in place. (blocks: [[china-rd-team]]; owner: @bonaventure-wong)
- The unresolved AWS access route for a China-based contractor blocks bringing on the temporary devops freelancer that would otherwise cover the infrastructure gap. (blocks: [[china-rd-team]]; owner: @bonaventure-wong)
- Three-to-four week lead times on both recruitment-agency onboarding and the senior head-of-infrastructure hire are pacing the entire China R&D buildout. (blocks: [[china-rd-team]]; owner: @bonaventure-wong)
- Rich Source and Keppel are applying timeline pressure and are the two accounts whose delivery schedule must be held while the transition runs. (owner: @bonaventure-wong)

## Tool mentions

- [[aws]] — Janus infrastructure the China-based devops contractor would need to reach, by shipped laptop or VPN
- [[amazon]] — named as the kind of e-commerce integration that would deliver parts to site on demand
- [[google-translate]] — cited as insufficient for technical trade translation, framing Janus's bilingual capability as a differentiator

## Topics

- transition-handover
- china-rd-team
- outsourcing
- hiring-constraints
- technical-writer
- ai-native
- bilingual-platform
- project-delivery

## Related

- Project: [[china-rd-team]] — central subject: Persegi outsourcing, seconded manager, liaison role and phased buildout
- Project: [[company-in-a-box]] — Euclid deliverable to be reviewed at next week's in-person session
- Project: [[global-project-delivery-standardisation]] — Rosa's team to rewrite delivery workflow and standard documents for global use
- Vendor: [[persegi]] — outsourcing provider for the Shantou engineering team, contract to be put in place
- Vendor: [[keppel]] — one of two key accounts named as pressuring on delivery timeline
- Vendor: [[rich-source]] — one of two key accounts named as pressuring on delivery timeline
- Vendor: [[rexel]] — pilot project Rosa flagged for acceleration, needs second-phase scheme and cost estimate
- Vendor: [[tsinghua-university]] — top of the campus-recruiting list for the future R&D bench
- Person: [[michael-bruck]] — AI Office lead; two approved headcount added to speed product evaluation
- Person: [[lysander-liu]] — discussed delivery documentation with Rosa; to focus on the UAE market for now
- Concept candidate: Engineering Gig Economy — Janus-certified licensed engineers taking platform work orders independently, the Uber of engineers model
- Concept candidate: Bilingual By Default Tooling — every tool interchangeable across languages so an engineer can work any market in their own language

## Related meetings

- dedicated-follow-up: [[2026-02-24-p-to-j-transition-ceo-weekly-meeting]] — the ownership split, hire profiles, AWS access route and the Rich Source and Keppel timelines were all explicitly deferred to the in-person session the following week

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Euclid Wong: inferred from context; currently `euclid-wong`. Inferred name verified in transcript.
- Dxb: could be more than one person; candidates: `dxb-wework-cr01`, `dxb-wework-cr02-ideahub`, `jdg-cr03`. Inferred surname 'wework 8 cr01 room' is never said in the transcript.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KH7Y5W4A0JM85P9QPTK3BR44)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.85
- Rationale: The v5 audience relabel from ceo-only to department is validated against the transcript: there is no individual compensation data (salary talk stays at the generic Persegi-headcount level), no termination action, no live M&A counterparty terms, and no board/investor material. The one borderline moment - a candid aside naming Lysander Liu's English proficiency as a placement constraint - was appropriately generalized in the published note ('to focus on the UAE market for now') rather than reproduced verbatim, so department audience is defensible. Revise is warranted for two pre-existing vendor duplicates this meeting reinforces (Persegi vs Persagy; Tsinghua vs Tsinghua University) and one still-stub project page.
- Transcript coverage: full
- Recommended knowledge updates:
  - defer_review: vendors/persegi (0.75)
  - defer_review: vendors/tsinghua-university (0.7)
  - enrich_existing: projects/global-project-delivery-standardisation (0.7)
- Review required:
  - topic_merge: vendors/persegi.md vs vendors/persagy.md - Both stubs describe the same Beijing/Shantou engineering-outsourcing counterparty central to the China R&D transition; needs a single canonical slug before more meetings add sources to the wrong one.
  - topic_merge: vendors/tsinghua.md vs vendors/tsinghua-university.md - Same university named as the top campus-recruiting target in two different meetings under two different vendor slugs.
  - privacy: sources/meetings/2026-02-17-p-to-j-transition-ceo-weekly-meeting.md (Lysander Liu placement discussion) - Transcript includes a candid, named assessment of Lysander Liu's English proficiency as a market-placement constraint ('I know his English is not as where we like to see him... Middle East is okay... I want him to focus on UAE for now'). The published note already abstracts this away from the specific weakness commentary, which supports the department-audience call, but a human should confirm this abstraction is intentional policy for similar future cases rather than an incidental omission.
