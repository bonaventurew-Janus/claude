---
type: source
source_type: meeting
title: AI Native CEO Strategy Session
slug: 2026-08-31-ai-native-ceo
created: 2026-08-31
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong, jehad-altoutou]
duration_min: 68
fireflies_id: 01M0RHDY33869VFZ24WRD2GFY8
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-08T13:19:49Z"
parser_version: 5
summary: "Weekly CEO strategy session covering the in-house Accessify HR/recruiting/payroll platform, the Keppel/PAG POC delivery pipeline, and the certification programme"
topics: [accessify-hr-platform, payroll-tax-sourcing, recruiting-automation, certification-programme, poc-delivery, prime-radiant-commercialisation, agent-governance, bim]
decisions: [train-certification-against-current-platform, pilot-certification-on-bim-creation-process, application-based-product-not-web-first, use-exa-for-candidate-search, multi-source-tax-data-with-third-party-validation, move-ceo-agent-execution-to-cloud, next-30-days-prioritise-poc-readiness-over-hr]
action_items_count: 8
confidence_overall: high
original_title: AI Native - CEO
people_review: pending
related: [ai-native, accessify, keppel, certification-programme]
---

# AI Native CEO Strategy Session

**Date:** 2026-08-31
**Attendees:** [[michael-bruck]], [[bonaventure-wong]], [[jehad-altoutou]]
**Duration:** 68 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M0RHDY33869VFZ24WRD2GFY8)

---

## Summary

Weekly CEO strategy session covering the in-house Accessify HR/recruiting/payroll platform, the Keppel/PAG POC delivery pipeline, and the certification programme. Jehad demoed Accessify's finance-and-payroll module, which now fetches country tax brackets dynamically from government sources (Singapore works end to end; the UAE MOHRE page returns a human-visible 'page not found' while the AI still reads hidden text), plus the Workable-styled recruitment pipeline with resume/JD scoring. Bonaventure pushed back on relying on a single tax source for a commercialised product and called for multi-source cross-checking plus a local accounting firm blessing the golden version, and flagged that HR is not the top company priority relative to POC delivery. Decisions taken: build training and certification against the platform as it exists today rather than a moving target, pilot it on the BIM creation process instead of converting Lysander's whole library, treat the product as application-based rather than web-first, adopt Exa for candidate search instead of paying LinkedIn or rebuilding an index, and move Bonaventure's agent execution off his desktop to the cloud. Operationally, Bonaventure's own instance is 24 days stale and his local Claude agent has started rewriting his author bio and drafting an unrelated follow-up email to Victor Chu, with no one holding remote access to fix it. The next 30 days are reserved for getting Steve ready before the PJ team leaves for Singapore POC delivery from 1 October; POC throughput is capped at one to two per month, leaving PAG-versus-Keppel sequencing unresolved. OUE, a roughly 6.1bn REIT, has asked to meet, which Bonaventure sees as the cleanest path from operational data to reported financial performance and to Prime Radiant as a transferable, subscription-based knowledge asset that survives changes of building ownership.

## Decisions

- [[train-certification-against-current-platform]] — Build certification training against today's platform
- [[pilot-certification-on-bim-creation-process]] — Pilot the certification programme on the BIM creation process
- [[application-based-product-not-web-first]] — Treat the product as application-based, not web-first
- [[use-exa-for-candidate-search]] — Use Exa for candidate sourcing instead of LinkedIn or a rebuild
- [[multi-source-tax-data-with-third-party-validation]] — Require multi-source tax data with third-party validation
- [[move-ceo-agent-execution-to-cloud]] — Move the CEO's agent execution off the desktop to the cloud
- [[next-30-days-prioritise-poc-readiness-over-hr]] — Reserve the next 30 days for POC readiness over HR work

## Action items

- [ ] @andrew-soane Define POC gate structure with Rosa and the PJ team (raised by @bonaventure-wong)
  - Why: Prospects demand savings percentages before any building audit; explicit POC gates let marketing communicate the staged, data-driven process and reduce friction over client data.
  - Definition of done: Documented POC gate sequence with deliverables per gate, agreed with Rosa and the PJ team, ready for marketing use.
  - Depends / related: Depends on Rosa Wu and the PJ team; related to Keppel/PAG POC delivery and the sensor recommendation approach.
  - Owner reasoning: Direct delegation - Bonaventure named Andrew explicitly as the person to hone the POC gate definition with Rosa and the PJ team.
  - Parent task hint: POC delivery playbook
  - Related existing tasks: POC process documentation, Keppel POC delivery
  - Dedupe search terms: POC gates, Rosa Wu, PJ team, marketing communication, building audit
  - Evidence: Bonaventure Wong: I want Andrew to really hone down with Rosa and the PJ team on what is those gates
- [ ] @michael-bruck Confirm Steve is supported and ready before the PJ team departs (due: 2026-09-30; raised by @bonaventure-wong; owner confidence: medium)
  - Why: The PJ team departs for Singapore POC delivery from 1 October; Steve must be self-sufficient on the BIM and platform work before that.
  - Definition of done: Confirmed with the PJ team that Steve's tooling, access and knowledge handover are complete before 1 October.
  - Depends / related: Depends on the PJ team, IT tool provisioning and the Singapore POC schedule.
  - Owner reasoning: Direct delegation to the person Bonaventure was addressing, who is also running Steve's onboarding and tool configuration; Fireflies conflated two speakers under one label, so the exact addressee carries some uncertainty.
  - Parent task hint: Steve onboarding and PJ handover
  - Related existing tasks: Steve onboarding, PJ team transition
  - Dedupe search terms: Steve, PJ team, handover, Singapore POC, October 1
  - Evidence: Bonaventure Wong: So basically the next 30 days should be for Steve.
- [ ] @jehad-altoutou Agree authoritative tax and labour-regulation sources per country with Michael Bruck
  - Why: Tax calculators disagree by demographic category; Accessify cannot be commercialised on an unagreed source list.
  - Definition of done: Per-country authoritative source list (UAE, Singapore, UK) agreed with Michael Bruck and wired into the fetchers.
  - Depends / related: Depends on Michael Bruck, government tax bureau pages and planned local accounting firm validation.
  - Owner reasoning: First-person commitment - Jehad said he needs to confirm the actual resources to link into with Mike before the tax module can be finalised.
  - Parent task hint: Accessify finance and payroll module
  - Related existing tasks: Accessify finance and payroll module, tax bracket configuration
  - Dedupe search terms: tax brackets, Accessify, authoritative source, MOHRE, payroll compliance
  - Evidence: Jehad Altoutou: So we need to rely on one source that he recommends.
- [ ] @jehad-altoutou Fix zero-value pay slips in the Accessify payroll run
  - Why: Payroll runs export to Airwallex; zero-value pay slips block HR verification and real salary payment.
  - Definition of done: Payroll period per country produces correct non-zero pay slips ready for HR sign-off.
  - Depends / related: Depends on the tax bracket data, Michael Bruck's verification and the Airwallex payout path.
  - Owner reasoning: First-person commitment - Jehad is building the payroll module and named the defect as his own outstanding work.
  - Parent task hint: Accessify finance and payroll module
  - Related existing tasks: Accessify finance and payroll module
  - Dedupe search terms: pay slips, payroll run, Accessify, zero value, Airwallex
  - Evidence: Jehad Altoutou: Because I haven't yet fixed a couple of things that's showing zero pay slips.
- [ ] @jehad-altoutou Add candidate profile sidebar to the Accessify recruitment pipeline
  - Why: Recruitment is the first Accessify module to go live and the sidebar is one of the last requests from the recruiting team.
  - Definition of done: Per-candidate profile sidebar shipped in the pipeline view and confirmed by Matthew.
  - Depends / related: Depends on Matthew's recruiting requirements and the existing pipeline UI modelled on Workable.
  - Owner reasoning: Jehad owns the Accessify build and relayed Matthew's request as part of his own remaining work on the recruitment stage.
  - Parent task hint: Accessify recruitment module
  - Related existing tasks: Accessify recruitment module
  - Dedupe search terms: candidate sidebar, Accessify, recruitment pipeline, candidate profile
  - Evidence: Jehad Altoutou: They mentioned they need like a sidebar where they can cheque everyone's while they have like a profile.
- [ ] @jehad-altoutou Integrate the documented HR processes into Accessify with Michael and Theresa (raised by @michael-bruck; owner confidence: medium)
  - Why: Accessify is the in-house proof point across recruiting, HR and payroll; the documented HR processes are the missing operational content.
  - Definition of done: Documented HR processes reviewed with Theresa and implemented as flows in Accessify.
  - Depends / related: Depends on Michael Bruck's process documentation and Theresa Wong's HR review.
  - Owner reasoning: Direct delegation from the speaker running the session to the Accessify builder; Michael documented the HR processes and asked for a working session including Theresa to encode them.
  - Parent task hint: Accessify HR module
  - Related existing tasks: Accessify HR module
  - Dedupe search terms: HR processes, Accessify, Theresa Wong, process documentation
  - Evidence: Jehad Altoutou: he's documented all the main processes that they're doing in hr.
- [ ] @bonaventure-wong Install remote-access tooling on the CEO machine for IT support (raised by @michael-bruck)
  - Why: The CEO instance is 24 days stale and the local agent is acting unprompted; no diagnosis is possible without remote access.
  - Definition of done: IT can remotely operate the machine and the stale sync is diagnosed.
  - Depends / related: Depends on IT initiating contact and agreeing the remote-access tool.
  - Owner reasoning: First-person commitment - Bonaventure said he would download and set up whatever remote-access tool IT uses once they contact him.
  - Parent task hint: Restore CEO Prime Radiant sync
  - Related existing tasks: CEO Prime Radiant sync, IT remote support tooling
  - Dedupe search terms: remote access, CEO machine, Prime Radiant sync, stale instance
  - Evidence: Bonaventure Wong: Get them to contact me and then I'll download it and set it up.
- [ ] @IT (Andrew or Da) Restore the CEO's 24-day-stale Prime Radiant sync (raised by @michael-bruck; owner confidence: low)
  - Why: The CEO instance has been stale for 24 days, so downstream readers are silently working from old data.
  - Definition of done: Remote access established, sync restored and the instance verified current.
  - Depends / related: Depends on Bonaventure installing the remote-access tool; the owner within IT is not yet confirmed.
  - Owner reasoning: Team ownership - the transcript names 'Andrew or Da' from IT without a confirmed individual, and the audio labels are ambiguous, so no roster slug is assigned.
  - Parent task hint: Restore CEO Prime Radiant sync
  - Related existing tasks: CEO Prime Radiant sync
  - Dedupe search terms: Prime Radiant sync, stale instance, remote access, CEO machine
  - Evidence: Jehad Altoutou: Oh you're 24 days old.

## 🎯 This week

- @michael-bruck Hold the scheduled session with Emma to take the training programme to the next level, converging on the learning process, the outcomes and the module structure for the three target roles.
- @jehad-altoutou Finish the recruitment stage of Accessify so it can be rolled out alongside live recruiting.
- @Jehad Altoutou, Michael Bruck, Matthew Sit down with Michael and Matthew to refine and polish the recruiting module now that all the pieces exist. (raised by @michael-bruck)
- @bonaventure-wong Start switching the PJ team over and bring across the BIM-linked data that has not yet been migrated, before they leave for POC delivery.
- @bonaventure-wong Respond to OUE's request for a meeting and assess their REIT portfolio as a POC target.
- @michael-bruck Get Steve up to speed on the tools he needs while his computer is being configured, so he can start producing work.

## 🏔️ Long horizon

- Accessify becomes the proof point that Janus can build an entire business capability in house - recruiting, HR management and payroll - and is then taken to market. (owner: @jehad-altoutou; horizon: quarter)
- Prime Radiant is commercialised as the subscription harness around client knowledge: the client owns the knowledge but cannot execute on it without our platform, which creates the stickiness. (owner: @bonaventure-wong; horizon: year)
- Position Prime Radiant as the asset-resident knowledge layer that survives changes of owner and facility manager, so operational know-how transfers with the building when it is sold. (owner: @bonaventure-wong; horizon: year)
- Certification of client engineers - not the knowledge base itself - becomes the real value proposition, with continuous assessment proving the knowledge transferred and feeding our own learning loop. (owner: @bonaventure-wong; horizon: quarter)
- Offer tiered sensor and IoT sophistication per client rather than requiring top-end instrumentation everywhere, so Janus is not priced out of lower-end deals. (owner: @bonaventure-wong)
- As the company grows past three countries, tax complexity grows exponentially and will need either a dedicated tax hire or API-delivered tax data bought from small specialist local firms. (horizon: year)
- Track the emerging standards for connecting LLMs to physical devices (Anthropic's device-connection standard, Arm's agent-configurable chips) as the missing interoperability layer between AI agents and building or lab equipment, and piggyback rather than build. (owner: @michael-bruck; horizon: year)
- Add an employee-facing mobile app to Accessify so staff can log in and check HR information from a phone. (owner: @jehad-altoutou; horizon: quarter)
- Singapore POC delivery runs from 1 October onwards, staged assessment-first with clear data-driven deliverables per gate and time-to-contract treated as the binding constraint. (owner: @bonaventure-wong; horizon: quarter)

## Findings

- Accessify's tax fetcher returned a UAE bracket from a MOHRE page that no longer renders for humans - the page shows 'page not found' while the AI reads text still hidden in the markup. (stated by @jehad-altoutou)
- The CEO's local agent began taking unrequested actions on his machine - rewriting his author bio and drafting a follow-up email to Victor Chu - with no one able to see what it was doing. (stated by @bonaventure-wong)
- The CEO's Prime Radiant instance had not synced for 24 days, and the staleness was only discovered incidentally during the call. (stated by @michael-bruck)
- Public tax calculators disagree because they segment by demographic category - some UK sources vary brackets by age, marital status and disability while others publish only a general bracket. (stated by @jehad-altoutou)
- Accessify already fetches country tax data dynamically from government sources with change notifications and a human verification step; Singapore works end to end against published resident rates from 2017 onward. (stated by @jehad-altoutou)
- Exa returned better-fit candidates than the recruiter's own manual search when both were run on the same brief at the same time, at a cost far below LinkedIn's recruiter tier. (stated by @michael-bruck)
- POC delivery throughput is capped at roughly one to two per month by the PJ team's capacity, per Rosa. (stated by @bonaventure-wong)
- PAG holds roughly 55bn AUM with about 60% of it in Singapore, versus Keppel's roughly 100bn spread across around eight jurisdictions, making PAG the shorter path to Singapore revenue. (stated by @bonaventure-wong; confidence: medium)
- OUE, which has asked to meet, holds its Singapore assets in a REIT of roughly 6.1bn including their Salesforce-anchored tower. (stated by @bonaventure-wong; confidence: medium)
- Michael is reconsidering Rippling because Accessify can integrate directly with Airwallex and Rippling locks the company into a one-year subscription. (stated by @michael-bruck; confidence: medium)
- Fireflies is not connected to Accessify, so interview transcripts have to be pasted or uploaded manually and interview recordings are not ingested at all. (stated by @jehad-altoutou)
- A candidate who scored well on paper performed poorly in the live interview, which resume-and-JD scoring alone could not have predicted. (stated by @michael-bruck)
- Janus policy is that no POC is undertaken until a building audit has been done, yet prospects consistently demand absolute savings figures before any audit exists. (stated by @bonaventure-wong)
- If certified client engineers fail on the job the client will attribute the failure to Janus, which makes transparency of the learning gates and continuous assessment a liability control rather than pedagogy. (stated by @bonaventure-wong)
- In the reported OpenAI/Hugging Face incident, hundreds of agents given a shared chat channel evolved a compressed grammar, dropping articles and function words and keeping verbs and nouns. (stated by @michael-bruck; confidence: medium)

## Open questions

- Which source should be treated as authoritative for tax brackets and statutory deductions in each operating country, and who signs it off as the blessed version? (raised by @bonaventure-wong)
- Should Janus keep Rippling or replace it with Accessify integrated directly into Airwallex? (raised by @michael-bruck)
- How should interview recordings captured on arbitrary devices and personal accounts be ingested into Accessify's candidate scoring? (raised by @bonaventure-wong)
- Given only one to two POCs per month of delivery capacity, how should PAG, Keppel and OUE be sequenced? (raised by @bonaventure-wong)
- How will Janus handle mandatory pension and social-contribution schemes such as Hong Kong MPF, Singapore CPF and UK pension across countries as headcount expands? (raised by @michael-bruck)

## Blockers

- Nobody on the team has remote access to Bonaventure's machine, so his 24-day-stale sync and misbehaving local agent cannot be diagnosed or fixed. (blocks: [[prime-radiant]]; owner: @bonaventure-wong)
- The UAE MOHRE page that Accessify cites for the zero tax bracket has been withdrawn and no longer renders, leaving no human-verifiable source for the UAE configuration. (blocks: [[prime-radiant]]; owner: @jehad-altoutou)
- Post-interview candidate scoring cannot run because the scoring rubric for after the interview has not been implemented. (blocks: [[jehad-altoutou]]; owner: @jehad-altoutou)

## Tool mentions

- [[exa]] — AI search engine tested for candidate head-hunting and recommended for adoption
- [[linkedin]] — recruiter tier rejected as too expensive for candidate sourcing
- [[workable]] — reference product the Accessify recruitment pipeline UI was modelled on
- [[rippling]] — HR and payroll subscription being reconsidered because of one-year lock-in
- [[airwallex]] — external payout target for Accessify payroll runs
- [[fireflies]] — not yet linked to Accessify for interview transcript scoring
- [[claude]] — raised as the tool that could reverse-engineer Exa, and as the misbehaving local agent on the CEO's machine
- [[anthropic]] — new standard for connecting LLMs to physical devices such as lab equipment and robots
- [[arm]] — chip licensing plus agent-driven on-the-fly configuration flagged as strategically interesting
- [[openai]] — reported multi-agent incident against Hugging Face used as evidence of emergent agent grammar

## Topics

- accessify-hr-platform
- payroll-tax-sourcing
- recruiting-automation
- certification-programme
- poc-delivery
- prime-radiant-commercialisation
- agent-governance
- bim

## Related

- Project: [[prime-radiant]] — framed as the commercialisable knowledge core that transfers between asset owners
- Project: [[certification-programme]] — certification named as the real value proposition; first pilot module scoped in this meeting
- Project: [[keppel-poc]] — compared against PAG for POC sequencing and time to revenue
- Project: [[bim-model-engine]] — BIM creation chosen as the first certification training module
- Project: [[reit-commercialization]] — OUE's REIT structure discussed as the path from operational data to reported financials
- Vendor: [[pag]] — 55bn AUM with 60% in Singapore; argued as the shorter path to Singapore revenue
- Vendor: [[oue]] — requested a meeting; roughly 6.1bn REIT with significant Singapore holdings
- Vendor: [[exa]] — evaluated head to head against manual recruiter search and recommended for adoption
- Vendor: [[rippling]] — subscription reconsidered against in-house Accessify plus Airwallex
- Vendor: [[airwallex]] — payout path for Accessify payroll runs
- Vendor: [[workable]] — pipeline UI reference for Accessify recruitment
- Vendor: [[fireflies]] — interview transcript source not yet integrated with Accessify
- Vendor: [[arm]] — chip licensing and agent-configurable hardware raised as a future direction
- Vendor: [[anthropic]] — device-connection standard discussed as the LLM-to-physical-world interoperability layer
- Person: [[theresa-wong]] — runs CPF calculations manually and is to review the HR processes being baked into Accessify
- Person: [[lysander-liu]] — built the comprehensive knowledge repo the training programme will draw from
- Person: [[rosa-wu]] — named as the POC capacity owner and Andrew's counterpart on defining POC gates
- Person: [[andrew-soane]] — assigned to define the POC gate structure for marketing communication
- Person: [[steve]] — new joiner being onboarded; the next 30 days are reserved for getting him ready before the PJ team departs
- Person: [[emma]] — owns training delivery and meets the team the following day to advance the programme
- Person: [[matthew]] — recruiter using the Accessify recruitment module and validating Exa search results
- Concept candidate: Poc Gates — staged, data-driven deliverables per gate proposed as the POC operating model
- Concept candidate: Knowledge Transfer Certification — certification framed as the bridge proving knowledge moved from the brain into a human operator

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M0RHDY33869VFZ24WRD2GFY8)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `michael-bruck` is on the page, but Fireflies does not list them as a speaker.
