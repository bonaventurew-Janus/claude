---
type: source
source_type: meeting
title: CRM Rollout and Marketing Priority Reset
slug: 2026-08-24-crm-rollout-marketing-priority-reset
created: 2026-08-24
captured_by: bonaventure-wong
attendees: [jdg-cr02, bonaventure-wong, andrew-soane, jdg-cr02-dxb-office]
duration_min: 80
fireflies_id: 01M06GGER5QJBAPSQ44CPZMPGW
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-08T13:19:47Z"
parser_version: 5
summary: "Bonaventure Wong and Andrew Soane held an 80-minute CEO/marketing 1:1 covering the state of the CRM and a hard reset of marketing priorities"
topics: [crm-adoption, marketing-priorities, client-leave-behind-pack, tier-1-targeting, relationship-manager-policy, positioning, digital-twin-video, singapore-enablement]
decisions: [tier-one-criteria-set-centrally-accounts-named-locally, no-new-crm-licences-until-capture-proves-value, relationship-manager-required-on-every-client-engagement, marketing-prioritises-client-leave-behind-pack]
action_items_count: 11
confidence_overall: high
original_title: Marketing -CEO
people_review: pending
---

# CRM Rollout and Marketing Priority Reset

**Date:** 2026-08-24
**Attendees:** [[jdg-cr02]], [[bonaventure-wong]], [[andrew-soane]], [[jdg-cr02-dxb-office]]
**Duration:** 80 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M06GGER5QJBAPSQ44CPZMPGW)

---

## Summary

Bonaventure Wong and Andrew Soane held an 80-minute CEO/marketing 1:1 covering the state of the CRM and a hard reset of marketing priorities. Andrew reported a weekend CRM audit: he repaired validation gates and Google sync, back-filled data crawled from Slack channels, and fixed a meeting-ingest job that had been dead since 11 August; the CRM now holds nine opportunities, around 121 accounts (110 of 119 now with an owner, versus two before), roughly 260 contacts and notes from about 22 client meetings. His request for extra CRM licences for Rosa Wu and a second IT-Ops user was refused: Bonaventure will not expand seats until his own Gmail and calendar sync actually captures his UK meetings and the CRM demonstrably produces output, and he wants a relationship-manager policy first, in which every client meeting is set up by or includes the account's commercial owner (Joyce Woo on Keppel) while non-commercial staff such as Rosa attend only in support. On targeting, Bonaventure ruled that the centre defines what a Tier 1 account is (POC scale of 20 to 100-plus buildings, AUM thresholds, multi-jurisdiction footprint) while country CEOs identify the actual names. The largest outcome was a priority reset: for roughly two weeks Andrew drops the website, other video work and the CRM to produce a client leave-behind pack - one-pager, anonymised digital-twin walkthrough video, dashboard capture and FAQ - that repositions Janus away from being pigeonholed as a BMS vendor toward the operator platform story of leakage audit, BIM system consolidation and an AI layer. Left unresolved: whether marketing may generate leads at target accounts where Janus has no relationship, and whether post-sale delivery activity belongs in the CRM. The call also surfaced real friction over direction-setting and Andrew's clarity on priorities, which Bonaventure addressed directly while explaining his fundraising load.

## Decisions

- [[tier-one-criteria-set-centrally-accounts-named-locally]] — Centre defines Tier 1 criteria, country CEOs name the accounts
- [[no-new-crm-licences-until-capture-proves-value]] — Freeze CRM licence expansion until automatic capture proves value
- [[relationship-manager-required-on-every-client-engagement]] — Every client engagement runs through a named relationship manager
- [[marketing-prioritises-client-leave-behind-pack]] — Marketing pauses website and CRM work for the client leave-behind pack

## Action items

- [ ] @andrew-soane Diagnose why the CEO's CRM is not auto-syncing Gmail, calendar and Slack (due: 2026-08-28)
  - Why: The CEO is connected to the CRM yet his UK client meetings were never ingested, so he reports zero productivity from the tool and has frozen new licences until capture works.
  - Definition of done: Bonaventure's Gmail, calendar and Slack activity flows into the CRM automatically and a previously missing UK meeting is visible without manual entry.
  - Depends / related: Depends on Bonaventure's account connections, Google Workspace and Slack integrations, and IT-Ops (Euclid Wong).
  - Owner reasoning: First-person commitment: Andrew named this as the first of two actions he would take immediately this week, in direct response to Bonaventure's complaint that his UK meetings were not captured.
  - Parent task hint: CRM rollout and adoption
  - Related existing tasks: CRM audit and clean-up
  - Dedupe search terms: crm sync, gmail, calendar capture, bonaventure account, slack integration
  - Evidence: Andrew Soane: Number one is look into why is your, your account, your CRM, whatever, why is it not automatically syncing
- [ ] @andrew-soane Draft the client onboarding and engagement workflow showing where the CRM fits (due: 2026-08-28; raised by @bonaventure-wong)
  - Why: The CRM cannot be adopted until the company agrees what the client engagement process is, where the CRM captures each stage and who owns the account at each gate.
  - Definition of done: A flowchart or short document covering first contact to contract, with CRM capture points and account ownership per stage, reviewed by Bonaventure.
  - Depends / related: Depends on Bonaventure's review and input from Steve (incoming) and Michael Bruck; related to the relationship-manager policy decision.
  - Owner reasoning: Direct delegation followed by first-person commitment: Bonaventure asked for a flowchart of the client onboarding journey and Andrew named drafting that workflow as his second immediate action for the week.
  - Parent task hint: CRM rollout and adoption
  - Related existing tasks: CRM one-pager, UK state of play note
  - Dedupe search terms: onboarding workflow, client engagement, nda gate, poc conversion, crm process
  - Evidence: Andrew Soane: starting to draught that onboarding workflow.
- [ ] @andrew-soane Produce the client leave-behind pack for POC conversations (due: 2026-09-07; raised by @bonaventure-wong)
  - Why: The CEO is in POC conversations with no leave-behind material, and prospects cannot circulate the story internally to the decision makers he never meets.
  - Definition of done: One-pager, digital-twin walkthrough video, dashboard capture and FAQ delivered as a usable client pack.
  - Depends / related: Depends on Bonaventure's feedback on the video notes, Steve (incoming) for demo content, Rosa Wu for delivery detail and the new visual identity template.
  - Owner reasoning: Direct delegation accepted in first person: Bonaventure named the pack as the top priority and Andrew confirmed he would work on it almost exclusively for the next couple of weeks.
  - Related existing tasks: Send-ahead / leave-behind pack, visual identity slide format
  - Dedupe search terms: leave-behind pack, client pack, one-pager, video walkthrough, marketing materials
  - Evidence: Andrew Soane: I will focus on that almost in exclusivity to try and get that delivered over the next
- [ ] @andrew-soane Produce an anonymised digital-twin walkthrough video (raised by @bonaventure-wong)
  - Why: The CEO demos a live Keppel building in client meetings, which he says should not be shown; an anonymised video gives the same effect without the exposure.
  - Definition of done: Edited walkthrough video with client names removed, showing a floor-level HVAC view, approved by Bonaventure.
  - Depends / related: Depends on the Keppel building capture, Steve (incoming) for demo definition and Bonaventure's approval.
  - Owner reasoning: Direct delegation: Bonaventure described the video he wants and said this and the dashboard capture are the top priorities right now, inside the pack Andrew accepted as his exclusive focus.
  - Parent task hint: Produce the client leave-behind pack for POC conversations
  - Related existing tasks: Send-ahead / leave-behind pack video work
  - Dedupe search terms: digital twin video, walkthrough, keppel building capture, hvac view, anonymise
  - Evidence: Bonaventure Wong: Do a video capture is the simplest thing and making sure that we are able to deliver.
- [ ] @andrew-soane Capture an anonymised dashboard video from the Wanda dashboard (raised by @bonaventure-wong)
  - Why: Clients are told the dashboard is bespoke but never shown it; a looping capture lets the CEO present it without narrating and multitasking.
  - Definition of done: Looping dashboard capture with names removed, marked as an example, included in the leave-behind pack.
  - Depends / related: Depends on access to the Wanda dashboard and Bonaventure's approval.
  - Owner reasoning: Direct delegation within the pack Andrew accepted as his exclusive focus; Bonaventure specified the source material and the edit required.
  - Parent task hint: Produce the client leave-behind pack for POC conversations
  - Related existing tasks: Send-ahead / leave-behind pack video work
  - Dedupe search terms: dashboard video, wanda dashboard, portfolio terminal, screen capture, anonymise
  - Evidence: Bonaventure Wong: Just right now, the one I have for Wanda. Just edit the names out.
- [ ] @andrew-soane Write the one-page explainer of the building AI-readiness journey (raised by @bonaventure-wong)
  - Why: Existing white papers are supplementary and never explain what Janus actually does in a building, which is why the company is read as a BMS vendor.
  - Definition of done: A one to three page PDF covering audit, leakage, BIM consolidation and the AI layer, reviewed by Bonaventure.
  - Depends / related: Depends on Rosa Wu for on-site delivery detail and Bonaventure's review; sits inside the leave-behind pack.
  - Owner reasoning: Direct delegation: Bonaventure specified the format and the sequence of content, inside the pack Andrew committed to deliver.
  - Parent task hint: Produce the client leave-behind pack for POC conversations
  - Related existing tasks: Send-ahead / leave-behind pack
  - Dedupe search terms: one-pager, ai-ready building, leakage audit, bim, client explainer
  - Evidence: Bonaventure Wong: A one page is nice and condensed.
- [ ] @andrew-soane Build the client FAQ for the leave-behind pack (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Prospects circulate the pack internally to people who never met the CEO, so it must answer the recurring questions on its own.
  - Definition of done: FAQ document covering recurring client questions, included in the pack and approved by Bonaventure.
  - Depends / related: Depends on questions captured from POC conversations and Bonaventure's input.
  - Owner reasoning: Delegated by implication rather than by name: Bonaventure stated the need inside the marketing pack he had just assigned to Andrew, but did not name him for the FAQ specifically.
  - Parent task hint: Produce the client leave-behind pack for POC conversations
  - Related existing tasks: Send-ahead / leave-behind pack
  - Dedupe search terms: faq, client questions, leave-behind documentation, objection handling
  - Evidence: Bonaventure Wong: We need a FAQ, basically. We need a big FAQ.
- [ ] @bonaventure-wong Review Andrew's CRM one-pager and UK state-of-play note (raised by @andrew-soane)
  - Why: Andrew's proposed CRM operating model and account-ownership changes are blocked on CEO agreement; the note was sent the night before the call and not yet read.
  - Definition of done: Both notes read and written feedback returned to Andrew, including points of disagreement.
  - Depends / related: Depends on the CRM one-pager and UK state-of-play note already sent.
  - Owner reasoning: Direct request to Bonaventure by name in the call; Bonaventure had already said he had not read it because he was catching up after the weekend.
  - Parent task hint: CRM rollout and adoption
  - Related existing tasks: CRM audit and clean-up
  - Dedupe search terms: crm one-pager, uk state of play, ceo review, account ownership
  - Evidence: Andrew Soane: So just, just have a look through those CRM notes, if you don't mind.
- [ ] @bonaventure-wong Review Andrew's video notes so completed video work feeds the pack (raised by @andrew-soane)
  - Why: Video is now part of the priority pack, but Andrew's existing video work is stalled waiting for the CEO's reaction to the notes he sent.
  - Definition of done: Bonaventure has responded to the video notes with direction on which videos belong in the pack.
  - Depends / related: Depends on Andrew's already-submitted video notes.
  - Owner reasoning: Direct request to Bonaventure by name, made immediately after Andrew accepted the pack as his exclusive priority.
  - Parent task hint: Produce the client leave-behind pack for POC conversations
  - Related existing tasks: Send-ahead / leave-behind pack video work
  - Dedupe search terms: video notes, ceo review, leave-behind video, marketing feedback
  - Evidence: Andrew Soane: It would be helpful if you could review the video notes that I've sent you
- [ ] @andrew-soane Check with Michael Bruck whether Slack call recordings can be extracted like Fireflies (raised by @bonaventure-wong; owner confidence: medium)
  - Why: The CEO records meetings manually and misses some; a second automatic capture path via Slack would stop content being lost.
  - Definition of done: A clear answer on Slack recording extraction and workspace auto-recording, reported back to Bonaventure.
  - Depends / related: Depends on Michael Bruck, Slack workspace settings and the existing Fireflies pipeline.
  - Owner reasoning: Delegated verbally to the person on the call, but the request is loosely worded and the underlying work sits with Michael Bruck in AI-office; Andrew owns chasing it, not delivering it.
  - Related existing tasks: meeting capture automation
  - Dedupe search terms: slack recording, transcript extraction, michael bruck, auto-record, fireflies
  - Evidence: Bonaventure Wong: can you cheque with Michael to cheque. If Slack has now recorded our call is it easy for us to extract
- [ ] @bonaventure-wong Brief Joyce Woo to take over the fundraising workstream
  - Why: Fundraising is absorbing the CEO's time while POCs stall and no commercial hire is in market, so the workstream needs another owner.
  - Definition of done: Joyce Woo has accepted the fundraising workstream and the CEO's time has shifted to POC and client work.
  - Depends / related: Depends on Joyce Woo's capacity and the investor pipeline.
  - Owner reasoning: First-person commitment by Bonaventure about a conversation only he can have.
  - Related existing tasks: capital raising
  - Dedupe search terms: joyce woo, fundraising handover, capital raising, ceo time
  - Evidence: Bonaventure Wong: I'm gonna speak to Joyce as well and. And have her to focus on the fundraising.

## 🎯 This week

- @andrew-soane Pause the website build, the remaining video work and CRM development to clear the decks for the leave-behind pack.
- @Bonaventure Wong and Andrew Soane Hold a follow-up working call to hone the client engagement workflow steps so they can be replicated in every market. (raised by @bonaventure-wong)
- @commercial team Identify the named relationship manager for each existing client account before any further CRM access changes. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Reposition Janus away from being read as a BMS vendor toward an operator platform story: leakage audit first, then BIM consolidation of every building system, then the AI layer on top. (owner: @andrew-soane; horizon: quarter)
- Make the CRM invisible infrastructure that sits behind Gmail, Slack and calendar and captures everything without manual entry, with the expectation it is eventually replaced by a bespoke Janus platform.
- Build the commercial organisation around hires with consultancy and digital-transformation backgrounds who bring their own client relationships, treating marketing-generated demand as secondary to relationship-led pipeline. (owner: @bonaventure-wong; horizon: quarter)
- Bonaventure plans to base himself in market for a month across September and October to push POC conversion personally while fundraising moves to Joyce Woo. (owner: @bonaventure-wong; horizon: weeks)
- Open a distinct go-to-market motion for the BIM business aimed at architects, where the CRM is expected to be genuinely valuable because the firm has no existing network in that field. (owner: @andrew-soane; horizon: quarter)

## Findings

- After a weekend audit the CRM holds nine opportunities, around 121 accounts with 110 of 119 now assigned an owner where previously only two had one, roughly 260 contacts and notes from about 22 client meetings; Andrew also repaired validation gates, fixed Google sync and back-filled data crawled from Slack channels. (stated by @andrew-soane)
- The CRM's meeting ingest had silently stopped on 11 August and nothing surfaced the failure; it was only discovered and fixed during Andrew's manual weekend audit, roughly two weeks later. (stated by @andrew-soane)
- Bonaventure is connected to the CRM but his UK client meetings were never captured through his Gmail calendar, which is the direct evidence behind his refusal to expand licences. (stated by @bonaventure-wong)
- Only Bonaventure and Andrew use the CRM with any regularity; Joyce Woo holds a licence but never opened the tool and her invitation expired weeks ago, while other seats are held by Michael Bruck and Euclid Wong for open-source platform development rather than client work. (stated by @andrew-soane)
- Janus is currently pigeonholed as a BMS vendor: the leakage-audit framing, the operator-platform positioning and the certification story appear nowhere in current marketing material, and Andrew heard the leakage angle for the first time only days earlier. (stated by @andrew-soane)
- Bonaventure runs an AI agent over his email and meetings that produces drafted follow-ups he can finish in about ten minutes a morning; the Singapore team has no equivalent because they are not on Obsidian, which he says will show up as poorer responsiveness to clients. (stated by @bonaventure-wong)
- Defining Tier 1 by hard thresholds rather than by named lists makes the target list largely self-generating, because few organisations satisfy the AUM, portfolio-scale and multi-jurisdiction criteria at once. (stated by @andrew-soane; confidence: medium)

## Open questions

- Should marketing generate leads at target accounts where Janus has no existing relationship, or must all pipeline start from the team's own relationships? (raised by @andrew-soane)
- Should post-sale and delivery activity be captured in the CRM, or should the CRM stop at the point of sale? (raised by @andrew-soane)
- How should the Singapore team be given the knowledge layer currently running on Obsidian - self-hosted, or moved to a cloud deployment? (raised by @bonaventure-wong)

## Blockers

- The CEO's CRM account is connected but produces no captured meetings or visible output, which is blocking licence expansion and wider CRM rollout. (blocks: [[crm]]; owner: @andrew-soane)
- The Singapore team has no access to the Obsidian knowledge layer, which Bonaventure says will degrade the quality of their client engagement. (blocks: [[singapore-market-entry]]; owner: @michael-bruck)
- There is no commercial hire in market, so the CEO is personally hustling POCs while using Andrew Soane, Rosa Wu and Euclid Wong as stand-in commercial cover. (blocks: [[uk-market-entry]]; owner: @bonaventure-wong)

## Tool mentions

- [[twenty]] — the CRM under audit; called only 'the CRM' in the transcript, with Michael Bruck and Euclid Wong on the open-source side of it
- [[slack]] — source of back-filled CRM data and a proposed second automatic call-recording path
- [[fireflies]] — current meeting-capture baseline; recording of this call to be shared with Andrew
- [[obsidian]] — knowledge layer behind the CEO's AI drafting, not yet available to the Singapore team
- [[google-workspace]] — Gmail and calendar are the expected automatic capture source for the CRM but are not delivering the CEO's meetings
- [[linkedin]] — cited by the CEO as a tool paid for without demonstrated productivity; Andrew countered that it sources candidates

## Topics

- crm-adoption
- marketing-priorities
- client-leave-behind-pack
- tier-1-targeting
- relationship-manager-policy
- positioning
- digital-twin-video
- singapore-enablement

## Related

- Concept: [[crm]] — primary subject of the first half of the meeting
- Vendor: [[keppel]] — named as the most important client, used as the worked example for the relationship-manager policy and the digital-twin video
- Vendor: [[wanda]] — existing portfolio dashboard to be screen-captured and anonymised for the client pack
- Project: [[bim-model-engine]] — BIM consolidation of every building system is the core of the repositioned story
- Project: [[janus-digital-website]] — website build explicitly paused to free capacity for the leave-behind pack
- Project: [[capital-raising]] — fundraising load is why the CEO has limited time and why Joyce Woo is being asked to take it over
- Project: [[singapore-market-entry]] — Singapore team tooling gap and relationship-led lead strategy discussed at length
- Project: [[uk-market-entry]] — UK state-of-play note, uncaptured UK meetings and the missing UK commercial hire
- Person: [[joyce-woo]] — named relationship manager for Keppel, holds an unused CRM licence, and is to take over fundraising
- Person: [[rosa-wu]] — licence request declined; her client-facing role questioned as non-commercial
- Person: [[euclid-wong]] — raised the CRM licence request and is being used as stand-in commercial cover
- Person: [[michael-bruck]] — owner of the Slack recording question and the Singapore Obsidian deployment

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M06GGER5QJBAPSQ44CPZMPGW)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `andrew-soane` is on the page, but Fireflies does not list them as a speaker.
- Fireflies lists `jdg-cr02` as a speaker, but the page does not.
