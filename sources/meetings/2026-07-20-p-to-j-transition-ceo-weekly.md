---
type: source
source_type: meeting
title: P to J Transition CEO Weekly
slug: 2026-07-20-p-to-j-transition-ceo-weekly
created: 2026-07-20
captured_by: bonaventure-wong
attendees: [rosa-wu, euclid-wong, bonaventure-wong, jdg-cr02-dxb-office]
duration_min: 34
fireflies_id: 01KXZMHFW7FPQ6D0JW2REZ9PNR
audience: department
departments: [hr, it-ops, office-of-ceo, training]
dept_scope: [hr, it-ops, office-of-ceo, training]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-20T08:11:50Z"
parser_version: 5
summary: Weekly Persagy-to-Janus transition review between the Dubai office and the CEO side
topics: [gen6-environment-takeover, aws-cost-audit, test-environment-gap, certification-curriculum, knowledge-base-quality, keppel-partnership-model, market-expansion, recruitment-pipeline]
decisions: [janus-takes-over-gen6-production-environment, keppel-as-white-label-technology-partner, prioritise-overseas-markets-over-uae, multi-source-corroboration-sets-task-confidence, joyce-leads-singapore-proposal]
action_items_count: 9
confidence_overall: medium
original_title: P to J Transition CEO weekly meeting
related: [2026-07-13-p-to-j-ceo-weekly-keppel-poc-closure, 2026-07-27-p-to-j-transition-ceo-weekly, p-to-j-transition, persagy]
child_meetings: [2026-07-13-p-to-j-ceo-weekly-keppel-poc-closure, 2026-07-27-p-to-j-transition-ceo-weekly]
people_review: pending
---

# P to J Transition CEO Weekly

**Date:** 2026-07-20
**Attendees:** [[rosa-wu]], [[euclid-wong]], [[bonaventure-wong]], [[jdg-cr02-dxb-office]]
**Duration:** 34 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KXZMHFW7FPQ6D0JW2REZ9PNR)

---

## Summary

Weekly Persagy-to-Janus transition review between the Dubai office and the CEO side. On infrastructure, Rosa laid out a four-phase plan: phase one is taking over the Gen 6 digital production environment from Henry and cutting the China side out of the AWS environment entirely (about five more days of work), followed by system hardening and cloud optimisation for Singapore, an AI monitoring layer, and automated multi-region deployment with backups. A material gap was named: there is no test environment at all, so everything is deployed straight into production, and Rosa needs to align with John on building one. The newly started infrastructure engineer audited AWS on day one and found idle Brick-source resources that could not be removed but were still being billed; after a two-day internal review AWS agreed to set them aside and stop charging, effectively refunding more than his salary. Delivery-process documentation with Emma is being finalised this week, with role-based curriculum and internal certification levels (IT expertise, familiarity, awareness) to be built over the following two weeks and potentially sold as a service and plugged into the Keppel POC; the document set had to be cleaned manually because the original Chinese source produced untranslatable garbage, and the CEO side asked that the cleaning method itself be documented. On strategy, Keppel is to become a white-label technology partner fronting its own platform with an outcome-based shared offering, rolled out one building and one market at a time so the contract becomes a reusable template, with CapitaLand and other REITs next; the priority is to open overseas markets and let them drive the business rather than the recovering but uncertain UAE market, reached via globally investing asset owners such as Mubadala and PIF. Recruitment remains thin in Dubai with almost no candidates, now Matthew's and HR's problem to diagnose, and the open strategic question is how to decouple the brain, which still sits in China, contractually, legally and by equity so Janus is the brain and the partner is only the hands.

## Decisions

- [[janus-takes-over-gen6-production-environment]] — Janus takes over the Gen 6 production environment and locks the China side out of AWS
- [[keppel-as-white-label-technology-partner]] — Position Keppel as a white-label technology partner with an outcome-based shared offering
- [[prioritise-overseas-markets-over-uae]] — Let overseas markets drive the business rather than the UAE
- [[multi-source-corroboration-sets-task-confidence]] — Task confidence must come from multiple independent sources, and Fireflies alone cannot authorise...
- [[joyce-leads-singapore-proposal]] — Joyce keeps the lead on the Singapore proposal

## Action items

- [ ] @rosa-wu Complete phase-one takeover of the Gen 6 production environment (due: 2026-07-25)
  - Why: Operational control of the Gen 6 production environment must move to Janus before hardening, AI monitoring and automated deployment phases can begin; it is also the cut-off point for China-side AWS access.
  - Definition of done: Janus runs the Gen 6 production environment end to end, the outgoing team's AWS access is removed, and OPM operations, knowledge-base deployment, bug-fix testing and problem solving are handled by the Janus side.
  - Depends / related: Depends on Henry as the outgoing environment owner, on AWS account access, and on Persagy-side cooperation during handover. Parent effort: Persagy to Janus infrastructure transition.
  - Owner reasoning: First-person commitment: Rosa describes the takeover as the work her side is doing now and gives the five-day timebox herself.
  - Parent task hint: Persagy to Janus infrastructure transition
  - Related existing tasks: AWS migration, Persagy to Janus infrastructure transition
  - Dedupe search terms: Gen 6, production environment, takeover, AWS, Henry, OPM
  - Evidence: Rosa Wu: Now we are taking part the first step take over. This is the five more days.
- [ ] @rosa-wu Agree the test-environment build with John
  - Why: Janus has no test environment, so everything is pushed directly into the production environment. The gap sits between the developers and production, which is why it needs John's agreement rather than a unilateral build.
  - Definition of done: John and Rosa have agreed scope, ownership and a target date for a dedicated test environment and it appears on the transition plan with an owner.
  - Depends / related: Depends on John on the CTO side, on the Gen 6 takeover completing, and on AWS capacity and spend. Parent effort: Persagy to Janus infrastructure transition.
  - Owner reasoning: First-person commitment: Rosa says she needs to align with John on this specific item.
  - Parent task hint: Persagy to Janus infrastructure transition
  - Related existing tasks: AWS migration
  - Dedupe search terms: test environment, production environment, John, developers, deployment
  - Evidence: Rosa Wu: We need a test environment now we don't have so we just put everything to the production environment directly.
- [ ] @rosa-wu Send John the phase-two hardening and cloud-optimisation list for Singapore (owner confidence: medium)
  - Why: Phase two of the transition plan is operating-system hardening and cloud optimisation, with security called out as the big item, and Singapore is the first market that must run on it before the approach scales.
  - Definition of done: John has the written phase-two list, has read it, and has confirmed the scope and timing of what he will deliver for Singapore.
  - Depends / related: Depends on John on the CTO side, on phase one completing, and on the Singapore delivery requirements. Parent effort: Persagy to Janus infrastructure transition.
  - Owner reasoning: First-person framing: Rosa owns the list and says she wants John to read it, so she is responsible for getting it to him even though delivery sits with John.
  - Parent task hint: Persagy to Janus infrastructure transition
  - Related existing tasks: Singapore POC programme, AWS migration
  - Dedupe search terms: system hardening, cloud optimisation, security, John, Singapore delivery
  - Evidence: Rosa Wu: This is what I think John need to read this because we have a list of a lot of things I want him to yes Deliver for Singapore.
- [ ] @rosa-wu Finalise the delivery-process documentation with Emma (due: 2026-07-24)
  - Why: The international delivery process was revamped and never presented; walking it through shortened work that used to take weeks. The finalised documents feed directly into the curriculum and certification build.
  - Definition of done: The corrected and manually cleaned process document set is closed, version-stamped and ready as the basis for the curriculum.
  - Depends / related: Depends on Emma and on the manual cleanup of versions garbled by the original Chinese source. Parent effort: Certification programme.
  - Owner reasoning: First-person commitment: Rosa reports she works with Emma nearly every day on this and states the finalisation window herself.
  - Parent task hint: Certification programme
  - Related existing tasks: Certification programme, Learning tracks certification programme
  - Dedupe search terms: delivery process documentation, Emma, process revamp, document finalisation
  - Evidence: Rosa Wu: we already go through all the processes now they are closing the document and finalization in this week.
- [ ] @rosa-wu Build the role-based curriculum and certification levels with Emma (due: 2026-08-07)
  - Why: The three competence levels (IT expertise, familiarity, awareness) are identified but not yet mapped to courses. Janus needs to certify that hires understand the technology, and the programme is a candidate commercial offering and a Keppel POC feature.
  - Definition of done: Every role has a defined course list mapped to a competence level and a written certificate mechanism.
  - Depends / related: Depends on Emma, on the finalised delivery-process documentation, and on delivery-team role definitions. Parent effort: Certification programme.
  - Owner reasoning: First-person commitment: Rosa states she will work with Emma on the certification next week and will finalise this part before her holiday.
  - Parent task hint: Certification programme
  - Related existing tasks: Certification programme, Learning tracks certification programme, Engineer certification programme
  - Dedupe search terms: curriculum, certification, Emma, role levels, IT expertise, awareness
  - Evidence: Rosa Wu: next week we are working on the curriculum to see for each role what kind of courses we need to have and how we do a certificate.
- [ ] @rosa-wu Document the manual cleanup method for the document versions (owner confidence: medium)
  - Why: Versions inherited from the original Chinese documents contained garbage and untranslated fragments; the team cleaned them manually. The cleaned set becomes the curriculum baseline, so the method must be reproducible and auditable.
  - Definition of done: A written note attached to the cleaned version describes what was treated as garbage, why, and how it was removed.
  - Depends / related: Depends on the finalised delivery-process documentation and on Emma. Parent effort: Certification programme.
  - Owner reasoning: Direct request to the person who did the cleaning; Rosa's side owns the cleaned version, but the requester could not be separately identified because the transcript carries a single speaker label.
  - Parent task hint: Certification programme
  - Related existing tasks: Certification programme
  - Dedupe search terms: document cleaning, version hygiene, Chinese source translation, garbage content
  - Evidence: Rosa Wu: I think it's important that you document how you're cleaning version.
- [ ] @Matthew and HR Diagnose why the Dubai recruitment pipeline is producing no candidates (owner confidence: medium)
  - Why: The team has almost no candidates. A pipeline producing zero organic applicants has a cause: wrong job descriptions, wrong channels, or the wrong market. Matthew now has his own KPIs and HR owns the sourcing mechanics.
  - Definition of done: A written answer naming the cause and the corrected sourcing approach, with candidates entering the pipeline again.
  - Depends / related: Depends on Matthew, on HR, on agreed role definitions, and on the decision about which markets to source from. Parent effort: Recruitment and hiring pipeline.
  - Owner reasoning: Direct delegation naming Matthew and HR jointly; no single individual is accountable in the transcript and the delegating speaker could not be separately identified.
  - Parent task hint: Recruitment and hiring pipeline
  - Related existing tasks: Recruitment pipeline, Singapore hiring
  - Dedupe search terms: talent pool, job description, sourcing channels, Matthew, recruitment pipeline
  - Evidence: Rosa Wu: It's Matthew and HR to figure out how we're getting the talent pool.
- [ ] @CEO-side speaker (Fireflies labelled the whole transcript Rosa Wu) Assess a Michael Riady introduction to the OUE REIT (owner confidence: low)
  - Why: OUE is a larger REIT than Star Hill and has many buildings. Star Hill has just appointed a new CEO and a new engineering head, so that conversation needs to run its course while a warm introduction opens the bigger target.
  - Definition of done: A recorded decision on whether to request the Michael Riady introduction, and the request made if the answer is yes.
  - Depends / related: Depends on Michael Riady, on the Keppel engagement finishing so it can be shown as a template, and on the Star Hill conversation concluding. Parent effort: REIT commercialisation pipeline.
  - Owner reasoning: First-person commitment from the CEO-side voice discussing the asset-owner pipeline, but the transcript carries a single speaker label so the individual cannot be confirmed; the name is rendered as Michael Brad and is most likely Michael Riady, who is linked to OUE REIT elsewhere in the vault.
  - Parent task hint: REIT commercialisation pipeline
  - Related existing tasks: REIT commercialisation, Singapore REIT pipeline
  - Dedupe search terms: OUE, REIT introduction, Michael Riady, Star Hill, asset owner pipeline
  - Evidence: Rosa Wu: I'm now assessing getting Michael Brad to go and give it to his cousin who runs the reit.
- [ ] @rosa-wu Accelerate Matthew's training ahead of a Malaysia posting (owner confidence: medium)
  - Why: Matthew works hard and his editing is good, but his Keppel presentation had to be fully rewritten. A Malaysia posting would place him in front of clients, so the training has to move faster than the default pace.
  - Definition of done: Matthew produces a client-ready presentation without a full rewrite and a readiness call is made on the Malaysia move.
  - Depends / related: Depends on the curriculum and certification work, on Matthew's own progress, and on the decision about the Malaysia posting. Parent effort: Delivery team onboarding and training.
  - Owner reasoning: First-person commitment from the training owner in response to the CEO-side suggestion to move Matthew to Malaysia soon; Rosa owns the curriculum and certification work, so training acceleration falls to her.
  - Parent task hint: Delivery team onboarding and training
  - Related existing tasks: Certification programme, Delivery team onboarding
  - Dedupe search terms: Matthew, training acceleration, Malaysia posting, presentation quality
  - Evidence: Rosa Wu: So we just need to think of moving him to Malaysia soon.

## 🎯 This week

- @rosa-wu Finish the certification and curriculum work before Rosa goes on holiday.
- @team Watch what comes out of the China side's board meeting this week before concluding how their AI strategy and outsourcing arrangements affect Janus.
- @team Finish the Keppel engagement first so it becomes the template before opening the next proposals.

## 🏔️ Long horizon

- A four-phase infrastructure roadmap after the takeover: operating-system hardening and cloud optimisation with security as the largest item, then an AI monitoring system, then automated operations and deployment with packaged AI tooling for multiple regions plus backups, scoped per client and per asset. (owner: @rosa-wu; horizon: quarter)
- Turn the internal role-based certification and training programme into a commercial service, since few companies can recertify their people against what they actually do.
- Use the Keppel arrangement as a market-by-market contractual template and repeat it with CapitaLand and the other REITs, since each market has to be papered separately. (owner: @bonaventure-wong; horizon: quarter)
- Target the post-acquisition transformation gap in private equity: PE firms already use data to source and assess deals, but nobody covers what happens after they acquire, and none of them have internal delivery teams. (owner: @bonaventure-wong; horizon: quarter)
- Position Janus as a layer that sits on top of existing systems, ingesting client data and auditing it so the AI finds margin and verifies service accuracy, rather than replacing the incumbent service providers. (owner: @bonaventure-wong)
- Run the Singapore team on two hats, live delivery plus certification, so their knowledge stays current rather than going stale through teaching alone, and replicate that model in the UK and every other market. (horizon: quarter)
- Move the knowledge base from retrieval over PDFs in cloud folders to knowledge held in memory that the AI can actually reach, treated as the bridge between what the company is today and what it becomes. (owner: @michael-bruck; horizon: quarter)

## Findings

- On his first day the new infrastructure engineer audited the inherited AWS account and found Brick-source resources still running that Janus could not remove but was being billed for. The issue was raised with AWS, which took two days of internal review before agreeing to set the resources aside and stop charging, producing a refund larger than his salary. (stated by @rosa-wu)
- Janus has no test environment at all for the inherited platform, so every change is deployed straight into the production environment. Building one sits on the boundary between the developer side and production and needs John's agreement. (stated by @rosa-wu)
- The current knowledge-base approach is retrieval over PDFs dropped into cloud-storage folders, which indexes content wrongly and leaves knowledge sitting inaccessible; the intent is to bring knowledge into memory that the AI can reach, and the structured wiki approach is held up as the right direction. (stated by @rosa-wu; confidence: medium)
- Fireflies has no voice-print capability, so speaker identity in a transcript cannot be verified. This transcript demonstrates the defect directly: every utterance across the full 34 minutes is labelled with a single speaker despite at least two people clearly talking. (stated by @rosa-wu)
- The document discrepancies and garbage content trace back to the original Chinese source documents: individual characters translate correctly but the assembled text is meaningless, which is why the team abandoned a tool-assisted approach and cleaned the versions manually. (stated by @rosa-wu; confidence: medium)
- The Dubai talent pool for these roles is very limited and the pipeline is producing almost no candidates; the candidate CVs that do arrive show one to two year tenures driven mainly by salary, and a Singapore visa takes roughly two to three weeks. (stated by @rosa-wu; confidence: medium)
- The UAE market is showing signs of recovery but prices have fallen about thirty percent and the people returning are existing residents rather than those who already left, with only one quarter left to judge whether demand genuinely returns. (confidence: medium)
- Private equity firms and the large asset owners almost never have an internal delivery team and always rely on outsourcing partners to execute, which is the gap Janus can occupy. (confidence: medium)
- Clients are anchored on NOI and say they do not need it daily, so they never ask for other measures; with full data the AI could surface a real-time KPI that matters more than NOI, but only if the client hands over data they often cannot describe themselves. (confidence: medium)

## Open questions

- How does Janus decouple the platform brain, which currently sits in China, from the partner contractually, legally and by equity, so that Janus is the brain and the partner is only the hands?
- How will the partner actually deploy the edge servers, given that Janus currently only supplies the hardware?
- Should the task-extraction pipeline build two independent sets of derived tasks and match them against each other to raise confidence?
- How should the outcome and the value split with Keppel actually be defined?

## Blockers

- Recruitment is stalled because there are almost no candidates in the pipeline, and the existing team has to bridge one to two months of capacity in the meantime. (blocks: [[janus-digital-singapore]])
- Speaker attribution for this meeting cannot be verified: Fireflies applied a single speaker label to the entire 34-minute transcript although at least two people are clearly speaking, so ownership of several strategic statements and actions is inferred rather than confirmed.

## Tool mentions

- [[aws]] — Environment being taken over, plus orphaned billed resources disputed and written off
- [[fireflies]] — Ranked the lowest-confidence source for task extraction because it has no voice print
- [[slack]] — Cited as a higher-confidence corroborating source than transcripts

## Topics

- gen6-environment-takeover
- aws-cost-audit
- test-environment-gap
- certification-curriculum
- knowledge-base-quality
- keppel-partnership-model
- market-expansion
- recruitment-pipeline

## Related

- Project: [[aws-migration]] — phase-one takeover of the Gen 6 production environment and the AWS billing audit
- Project: [[certification-programme]] — process documentation finalised this week, role-based curriculum and certification next
- Project: [[keppel-poc]] — POC discussed as the template for the partner model and a place to plug in certification
- Project: [[singapore-poc-programme]] — phase-two hardening list is scoped for Singapore delivery first
- Vendor: [[aws]] — production environment host; agreed to stop charging for unremovable Brick-source resources
- Vendor: [[keppel]] — to become the white-label technology partner with an outcome-based shared offering
- Vendor: [[capitaland]] — named as the next account after the Keppel template is complete
- Vendor: [[star-hill]] — new CEO and new engineering head joined days before the conversation; let them finish
- Vendor: [[oue]] — larger REIT target with many buildings, reachable via a family introduction
- Vendor: [[mubadala]] — globally investing asset owner named as the route into other markets
- Person: [[john-cto]] — must review the phase-two hardening list and agree the test-environment build
- Person: [[henry]] — outgoing owner of the Gen 6 digital production environment being handed over
- Person: [[emma-mccall]] — co-owner of the delivery-process documentation and the coming certification curriculum
- Person: [[michael-bruck]] — his team was moved faster on the knowledge base
- Person: [[matthew]] — named with HR as owner of the talent-pool problem, and separately as a trainee whose Keppel presentation was rewritten
- Person: [[joyce-woo]] — confirmed to keep the lead on the Singapore proposal
- Person: [[michael-riady]] — possible introduction to his cousin who runs the OUE REIT; rendered in the transcript as Michael Brad
- Person: [[peter]] — offered to open his Mubadala network
- Person: [[victor-chu]] — quoted on the client IT team being project managers rather than infrastructure people

## Related meetings

- follow-up: [[2026-07-13-p-to-j-ceo-weekly-keppel-poc-closure]] — the immediately preceding instance of the same weekly Persagy-to-Janus CEO review
- follow-up: [[2026-07-27-p-to-j-transition-ceo-weekly]] — the next instance of the same weekly series, which picks up the AWS takeover, the Keppel commercial shape and the stalled candidate interviews

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KXZMHFW7FPQ6D0JW2REZ9PNR)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `bonaventure-wong` is on the page, but Fireflies does not list them as a speaker.
- `euclid-wong` is on the page, but Fireflies does not list them as a speaker.
