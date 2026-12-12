---
type: source
source_type: meeting
title: P to J Transition CEO Weekly
slug: 2026-08-11-p-to-j-transition-ceo-weekly
created: 2026-08-11
captured_by: bonaventure-wong
attendees: [bonaventure-wong, rosa-wu, euclid-wong, jdg-cr02]
duration_min: 45
fireflies_id: 01KZQXA0HS856HZY2RA6SVPK2D
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-15T08:31:03Z"
parser_version: 5
summary: "Bonaventure Wong ran the weekly with Rosa Wu and Euclid Wong from the Dubai room while travelling, opening by restating that the weekly call is a decision-making forum rather than a progress report and that routine status should be produced automatically every day behind the scenes"
topics: [prime-radiant-training, knowledge-quality-gate, steve-onboarding, aws-operations, poc-markets, brand-architecture, headcount-revenue-decoupling, cto-hiring]
decisions: [replace-weekly-ceo-updates-with-continuous-visibility, withhold-obsidian-vault-until-private-channel, london-singapore-as-poc-markets, local-national-brands-not-global-brand, onboard-steve-with-deliberately-limited-context]
action_items_count: 7
confidence_overall: high
original_title: P to J Transition CEO weekly meeting
related: [2026-08-11-ceo-ai-office-operating-model-sync, p-to-j-transition]
people_review: pending
---

# P to J Transition CEO Weekly

**Date:** 2026-08-11
**Attendees:** [[bonaventure-wong]], [[rosa-wu]], [[euclid-wong]], [[jdg-cr02]]
**Duration:** 45 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KZQXA0HS856HZY2RA6SVPK2D)

---

## Summary

Bonaventure Wong ran the weekly with Rosa Wu and Euclid Wong from the Dubai room while travelling, opening by restating that the weekly call is a decision-making forum rather than a progress report and that routine status should be produced automatically every day behind the scenes. Rosa reported that the training documentation has reached a finished knowledge map and process set with the menus slipping to next week; the material is AI-generated, contains junk that must be removed by hand before it becomes Prime Radiant input, and will be piloted by Matt in Singapore, who will be sent the files directly because Rosa is withholding her Obsidian vault until the private, permissioned channel exists. A product-introduction package for the incoming platform hire Steve - product intro, value proposition, cases, technology, white paper, roadmap, ontology definition and demo showcase - sits in a Google Drive folder that Steve cannot open because he has no Janus ID yet; Bonaventure agreed to review the package before it is sent and to settle tooling and access with Michael Bruck on Monday, while deliberately keeping Steve's context thin so he builds the BIM engine and the missing client portal with fresh eyes. On AWS operations, a session with the AWS consulting team surfaced over-provisioned disk and CPU and savings from not expanding as fast as planned; backup and a monitoring system are being built because the platform currently runs unmonitored, and the workstream had been waiting two weeks on John Austin, who was hospitalised with flu. Bonaventure closed on strategy: London and Singapore are the proof-of-concept markets because both run on English law and their regions follow them, Janus should present as local national entities rather than a global brand with Dubai as the tech hub only, headcount should be decoupled from revenue by leveraging integrators, and the knowledge-conversion process Rosa ran for the sister company should be documented and commercialised as consultancy. Left open: whether John Austin can run a team and be made permanent, what form the training knowledge should take for its users, and how the UK proposals get rewritten.

## Decisions

- [[replace-weekly-ceo-updates-with-continuous-visibility]] — Weekly CEO call is a decision forum, not a status report
- [[withhold-obsidian-vault-until-private-channel]] — Share training files directly, not the Obsidian vault, until the private channel exists
- [[london-singapore-as-poc-markets]] — London and Singapore are the proof-of-concept markets
- [[local-national-brands-not-global-brand]] — Present as local national entities rather than one global brand
- [[onboard-steve-with-deliberately-limited-context]] — Onboard Steve with deliberately limited context so he builds with fresh eyes

## Action items

- [ ] @bonaventure-wong Review the Steve product-introduction package before Rosa sends it (raised by @rosa-wu)
  - Why: Bonaventure wants Steve to build the BIM engine and the missing client portal with fresh eyes and does not want his thinking anchored to the existing build, so he reserved the call on what Steve sees first.
  - Definition of done: Bonaventure has reviewed the Drive folder and told Rosa which materials to send and which to hold, and Rosa has sent the approved set.
  - Depends / related: Depends on Rosa Wu's Google Drive package and on Steve's Janus ID being provisioned; related to the decision to onboard Steve with deliberately limited context.
  - Owner reasoning: Rosa asked Bonaventure directly to check the package before sending and he accepted; it is also his own call, since he is the one who wants Steve's context kept thin.
  - Parent task hint: Steve onboarding (incoming platform / BIM lead)
  - Related existing tasks: Steve onboarding, BIM model engine
  - Dedupe search terms: steve, product introduction package, google drive, onboarding materials, bim
  - Evidence: Rosa Wu: I'm thinking maybe you need to check this between. Before I send send to Steve
- [ ] @bonaventure-wong Settle Steve's Janus ID and tool access with Michael Bruck on Monday (due: 2026-08-17)
  - Why: Steve cannot open any of the onboarding material Rosa prepared until he has a Janus identity; the account was requested for the weekend but not confirmed.
  - Definition of done: Steve has a working Janus ID and access to the Google Drive product folder, confirmed with Michael Bruck.
  - Depends / related: Depends on Michael Bruck and account provisioning in Google Workspace; blocks Rosa Wu sending the product package to Steve.
  - Owner reasoning: First-person commitment: Bonaventure said he would have the discussion with Michael on Monday, after stating he had already asked for the account to be set up by the weekend.
  - Parent task hint: Steve onboarding (incoming platform / BIM lead)
  - Related existing tasks: Steve onboarding, tooling and infrastructure setup for incoming hires
  - Dedupe search terms: janus id, steve, michael bruck, google drive access, account provisioning
  - Evidence: Bonaventure Wong: So that on Monday we can. I can have a discussion with Michael and can follow up with the tools.
- [ ] @rosa-wu Send the training documentation to Matt in Singapore for a follow-along pilot
  - Why: The training documentation is AI-generated and has never been used by a human; a real follow-along attempt is the cheapest usability test before it becomes Prime Radiant input.
  - Definition of done: Matt has the documents locally, has attempted a set of menus in the training environment, and has fed back where the manual was not enough to follow.
  - Depends / related: Depends on Matt in Singapore and on training environment access; related to the decision to share files directly rather than the Obsidian vault.
  - Owner reasoning: First-person commitment by Rosa, who owns the training documentation workstream and named both the recipient and the test she wants run.
  - Parent task hint: Prime Radiant training documentation
  - Related existing tasks: Prime Radiant training documentation, training environment
  - Dedupe search terms: training documentation, matt singapore, training environment, knowledge map, menus
  - Evidence: Rosa Wu: So I'm going to share this one with Matthew in Singapore.
- [ ] @rosa-wu Manually clean the AI-generated training documents before they enter Prime Radiant (owner confidence: medium)
  - Why: The AI can version documents but cannot tell which content is junk, and the phrasing is too formal for a layman audience; loading it unchecked would poison the Prime Radiant knowledge base.
  - Definition of done: Every training document has been read by a human, junk removed, formal phrasing rewritten in plain language, and the cleaned set approved for Prime Radiant.
  - Depends / related: Depends on the finalised menus and Euclid Wong's readability feedback; blocks creation of the Prime Radiant training section.
  - Owner reasoning: Rosa spoke in the plural but owns the training documentation workstream and is the one who identified that the generator can version files without being able to tell what is junk; no other owner was named.
  - Parent task hint: Prime Radiant training documentation
  - Related existing tasks: Prime Radiant training documentation, training modules
  - Dedupe search terms: training documentation, manual review, prime radiant ingestion, ai generated content, layman language
  - Evidence: Rosa Wu: So we need to do it manually to make sure that everything put into is not garbage.
- [ ] @rosa-wu Document the sister-company knowledge-conversion process as a repeatable method (raised by @bonaventure-wong)
  - Why: Bonaventure sees preparing an organisation's knowledge for AI as a consultancy business nobody else offers; the only thing that makes it repeatable for Keppel or others is a written account of how it was done the first time.
  - Definition of done: A written process document covering how sister-company material was assessed, structured, cleaned and loaded into Prime Radiant, usable by another team on an external client.
  - Depends / related: Depends on the current training documentation pass and on Michael Bruck's work on how the knowledge product is capitalised; related to the Keppel account.
  - Owner reasoning: Direct delegation: Bonaventure addressed Rosa after noting she now has the experience and knows how everything is done, and told her to make sure the process is documented.
  - Parent task hint: Knowledge-platform commercialisation
  - Related existing tasks: Prime Radiant, knowledge platform commercialization
  - Dedupe search terms: knowledge conversion process, consultancy offering, prime radiant methodology, sister company, commercialization
  - Evidence: Bonaventure Wong: Make sure you document that process because that is going to be something that we're going to be doing and commercializing it
- [ ] @rosa-wu Right-size the over-provisioned AWS disk and CPU settings (owner confidence: medium)
  - Why: The AWS review found overuse of disk and CPU, and the expansion the sizing assumed is no longer moving as fast, so unused capacity is being paid for.
  - Definition of done: AWS disk and CPU settings adjusted to the reduced footprint, with the monthly saving quantified against the previous bill.
  - Depends / related: Depends on Henry and the AWS consulting team's input, and interacts with the backup plan, which will consume part of the disk.
  - Owner reasoning: Rosa reported the finding and committed in the plural; she and Henry ran the AWS session. No individual owner was named, so this sits with Rosa as the workstream lead.
  - Parent task hint: AWS O&M and cost optimisation
  - Related existing tasks: AWS cost optimisation, AWS O&M
  - Dedupe search terms: aws, disk cpu right-sizing, cost optimisation, over-provisioning, environment settings
  - Evidence: Rosa Wu: So we will change some settings on it so we can.
- [ ] @rosa-wu Stand up monitoring for the AWS-hosted platform (owner confidence: medium)
  - Why: The AWS environment and the platform on it currently run with no monitoring, so an outage is only found when someone notices - and POC clients are about to depend on that platform.
  - Definition of done: Monitoring and alerting cover the AWS environment and platform services, with a named route by which an alert reaches someone who can repair it.
  - Depends / related: Depends on AWS environment access, Henry, and the operations technical document still in draft.
  - Owner reasoning: Rosa reported the work in the plural as part of her AWS operations package; no individual engineer was named, so the workstream lead carries it.
  - Parent task hint: AWS O&M and cost optimisation
  - Related existing tasks: AWS O&M, platform reliability
  - Dedupe search terms: monitoring system, aws, platform uptime, alerting, operations
  - Evidence: Rosa Wu: We're building the monitor system.

## 🎯 This week

- @rosa-wu Finalise the training menus, which slipped from this week to next.
- @lysander-liu Lysander brings his documentation up to the level of the digitalization engineer's, which is now more detailed than his. (raised by @rosa-wu)
- @rosa-wu Work through John Austin's long-awaited AWS operations email reply and act on his detailed comments.
- @rosa-wu Implement the AWS backup, accepting that part of the disk goes to backup in exchange for a safer environment.
- @rosa-wu Produce the AWS environment update plan next week and launch the latest PERS version into the AWS environment.
- @team Ask Emma McCall to put Steve through the e-learning certification as part of his onboarding, making him one of the first people certified on the Janus material. (raised by @bonaventure-wong)
- @IT / AI Office Set up Steve's Janus ID over the weekend as already requested, so he can open the Google Drive product folder. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Commercialise the knowledge-conversion work as an external consultancy: take a client's existing material, turn it into AI-ready knowledge, and sell that as a service to organisations such as Keppel. (owner: @bonaventure-wong; horizon: quarter)
- Drive BIM coverage until every building has a BIM model on the Janus engine, so buildings come Janus-ready and the commercial team inherits a pipeline of buildings already on the platform. (owner: @bonaventure-wong; horizon: year)
- Give architects access to Janus model capability so their proposals become data-driven rather than gut feel, making architects and integrators a channel that competes with each other on Janus's behalf. (owner: @bonaventure-wong; horizon: quarter)
- Decouple headcount from revenue by using integrators' and partners' resources for the low-margin work rather than scaling Janus delivery headcount, with a call on decoupling by the end of the year once the budget supports it. (owner: @bonaventure-wong; horizon: year)
- Grow London and Singapore into the two markets carrying the larger consultancy and deployment teams, with the rest of each region following what happens there. (owner: @bonaventure-wong; horizon: year)
- Build an advisory and consultancy capability that closes cross-pollination deals - for example a thousand-property nuclear-plant housing scheme delivered with Keppel as a service - so Janus becomes the platform operator rather than a supplier. (owner: @bonaventure-wong; horizon: quarter)
- Open a marketplace on the Janus platform - IoT, hardware and third-party products - once client trust and the client window already exist. (owner: @bonaventure-wong)

## Findings

- The AI-generated training documentation is more detailed than expected, but the generator can version files without being able to tell which content is worthless, so a human pass is required before anything enters Prime Radiant. (stated by @rosa-wu)
- The generated training material is written in overly formal language and needs to be rewritten in plain, layman terms for the people who will actually use it. (stated by @euclid-wong)
- The AWS environment and the platform running on it are currently not under any monitoring, so an outage is only discovered when someone notices it. (stated by @rosa-wu)
- A review with the AWS consulting team found over-provisioned disk and CPU, and savings are available because Janus no longer needs to expand capacity as fast as the original sizing assumed. (stated by @rosa-wu)
- Janus has no client-facing portal to bring clients onto the platform; that layer simply does not exist today and is the gap the incoming platform hire is expected to fill alongside the BIM work. (stated by @bonaventure-wong)
- Bonaventure's private Obsidian content - financials, board material and anything else he has not released - stays on his laptop, is never uploaded to the cloud, and is invisible even to Jehad, while released material is visible to the team. (stated by @bonaventure-wong)
- Private-equity firms Bonaventure met in Ireland are afraid they will not be able to raise money without an AI story, and are only beginning to understand that investors now expect one. (stated by @bonaventure-wong; confidence: medium)
- The value argument Bonaventure uses is time compression rather than financial engineering: cutting a five-to-six-year transform-and-sell cycle to roughly three years doubles the return because the capital is redeployed, and continuous due-diligence readiness saves about eighteen months and lets an owner sell on timing rather than on readiness. (stated by @bonaventure-wong)
- UK and Singapore correlate more closely than any other pair of Janus markets because investors will only invest under English law, European deployment capital is still raised and decided in London, and the two central banks already cooperate on fintech. (stated by @bonaventure-wong; confidence: medium)
- Several recent and incoming hires, including Lysander and Henry, do not have English as a first language, and HR is working on how to place and support them while the company scales quickly. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Can John Austin run and manage a team, and on that basis should he be brought on board permanently? (raised by @bonaventure-wong)
- What form should the training knowledge take for the people using it - a written manual, a chat interface, or something else entirely? (raised by @bonaventure-wong)
- How should the UK pipeline proposals be rewritten to match the new positioning? (raised by @rosa-wu)

## Blockers

- Steve cannot open the product-introduction package Rosa prepared because he has no Janus ID yet; the account was requested for the weekend but not confirmed. (blocks: [[bim-model-engine]]; owner: @michael-bruck)
- The AWS operations workstream stalled for two weeks waiting on John Austin, who was hospitalised with flu; several items cannot proceed until his review comes back. (owner: @jono-austin)

## Tool mentions

- [[obsidian]] — vault permissioning: private content stays local and vault sharing is withheld until a private channel exists
- [[aws]] — hosting and operations review covering cost, backup, monitoring and a consulting session
- [[google-drive]] — folder holding the product-introduction package Steve cannot yet access
- [[keppel]] — named as a candidate buyer for the knowledge-conversion consultancy and as a delivery partner on a nuclear-plant housing scheme
- [[temasek]] — named alongside Keppel as the access that would make scaling accelerate sharply
- [[blackstone]] — target conversation: persuading their head of real estate to set up his own AI-native shop on Janus

## Topics

- prime-radiant-training
- knowledge-quality-gate
- steve-onboarding
- aws-operations
- poc-markets
- brand-architecture
- headcount-revenue-decoupling
- cto-hiring

## Related

- Project: [[prime-radiant]] — the training documentation is being prepared as Prime Radiant input and Rosa is waiting on the training section
- Project: [[training-modules]] — knowledge map and processes complete, menus finalising next week
- Project: [[training-environment]] — Matt in Singapore will attempt the menus there as the usability test
- Project: [[bim-model-engine]] — Steve's mandate and the missing client portal were the main product discussion
- Project: [[uk-market-entry]] — London designated a POC market; the UK proposals need rewriting
- Project: [[singapore-market-entry]] — Singapore designated the Asian POC market and the site of the training pilot
- Vendor: [[aws]] — cost, backup, monitoring and a consulting session discussed at length
- Vendor: [[keppel]] — named as a consultancy customer and delivery partner on a housing scheme
- Vendor: [[temasek]] — named as access that would accelerate scaling
- Vendor: [[blackstone]] — head of real estate named as a target to build an AI-native shop on Janus
- Vendor: [[obsidian]] — vault sharing and private-content handling discussed
- Vendor: [[google-drive]] — holds the product package prepared for Steve
- Person: [[steve]] — incoming platform hire receiving the product package; surname never stated in the transcript, role matches the incoming BIM and platform lead
- Person: [[jono-austin]] — prospective permanent hire whose AWS operations review was awaited for two weeks; Bonaventure asked Rosa and Euclid for a read on him
- Person: [[matt]] — Singapore-based colleague who will pilot the training manuals; surname not stated
- Person: [[henry-m]] — ran the AWS session with Rosa; named among recent hires whose first language is not English
- Person: [[lysander-liu]] — catching up this week with the digitalization engineer's more detailed documentation
- Person: [[michael-bruck]] — Bonaventure will settle Steve's tooling and access with him on Monday
- Person: [[jehad-altoutou]] — named as unable to see Bonaventure's private vault content; the private channel Rosa is waiting on is being built on his side
- Person: [[emma-mccall]] — to be asked to put Steve through the e-learning certification
- Person: [[andrew-soane]] — named as Bonaventure's counterpart on the brand conversation
- Concept candidate: Headcount Revenue Decoupling — defined in the meeting as moving away from headcount by using integrators' and partners' resources for the low-margin work while Janus keeps the capability layer

## Related meetings

- related: [[2026-08-11-ceo-ai-office-operating-model-sync]] — same-day CEO session where the move from weekly status updates to continuous visibility was decided; Bonaventure opens this meeting by restating that change to the delivery side

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KZQXA0HS856HZY2RA6SVPK2D)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `jdg-cr02` is on the page, but Fireflies does not list them as a speaker.
