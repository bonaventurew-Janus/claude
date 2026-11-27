---
type: source
source_type: meeting
title: "CEO AI-Native Review: Prime Radiant Cloud and Sovereignty — 27 Oct 2026"
slug: 2026-10-27-ai-native-ceo
created: 2026-10-27
recorded_at: "2026-10-27T08:00:00Z"
captured_by: bonaventure-wong
attendees: [Bonaventure Wong, jdg-cr02 DXB Office, bonaventure-wong, jdg-cr02, michael-bruck, jehad-altoutou]
duration_min: 102
fireflies_id: 01M5AGA2TQZBAS3RQ04AJ1NMDV
fireflies_url: "https://app.fireflies.ai/view/01M5AGA2TQZBAS3RQ04AJ1NMDV"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-06T13:22:38Z"
parser_version: 6
page_layout: 5
summary: "Bonaventure Wong pushed the Dubai AI office to settle how Prime Radiant will handle data sovereignty before it moves off laptops into the cloud, and the meeting ended with no architecture chosen: mirroring the vault in every market, and tagging a federated vault with geographic and role-based rules,"
topics: [prime-radiant, data-sovereignty, aws-cloud-migration, training-handover, ai-video-pipeline, research-vs-product, latency, access-control]
decisions: [ai-office-stays-in-research-and-development, build-and-transfer-operating-model, prime-radiant-moves-to-the-cloud, hide-prime-radiant-internals-from-users, staged-handover-of-video-production-to-training, render-training-videos-on-google-cloud]
action_items_count: 6
confidence_overall: medium
original_title: AI Native - CEO
people_review: pending
speaker_resolution: inferred
merged_speaker_ids: [jdg-cr02@janusd.com]
people_binding_sha: 138b0b23abbd4b26
meeting_qa_blocked_count: 5
meeting_qa_version: 1
meeting_qa_score: 0.74
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "ambiguous_source, other, topic_merge"
fact_checked_at: 2026-11-27
fact_checked_claims: 60
related: [ai-native, prime-radiant, data-sovereignty]
reparse_requested: people-labels
digest_body_sha: 88762b53cadfff1d
---

# CEO AI-Native Review: Prime Radiant Cloud and Sovereignty — 27 Oct 2026

**Source:** Fireflies recording, 102 minutes, with Bonaventure Wong, Jdg Cr02 Dxb Office, [[bonaventure-wong|Bonaventure Wong]], [[jdg-cr02|jdg-cr02 DXB Office]], [[michael-bruck|Michael Bruck]] and [[jehad-altoutou|Jehad Altoutou]]. Some speakers were identified from the transcript, not from Fireflies labels. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong pushed the Dubai AI office to settle how Prime Radiant will handle data sovereignty before it moves off laptops into the cloud, and the meeting ended with no architecture chosen: mirroring the vault in every market, and tagging a federated vault with geographic and role-based rules, both stay on the table until legal counsel Peter says what the rules are and Jono confirms the network side. Bonaventure also drew a line around the group's job - they sit in research and development, enriching the Prime Radiant core, and hand product, deployment and administration to a team nobody has named yet.

The near-term work is the training handover. Emma gets the video pipeline in stages, starting with her writing the scripts while Claude drives Hyperframes, ElevenLabs and FFmpeg, and rendering moves to Google Cloud because her laptop is too weak - which needs a janusd.com ElevenLabs subscription, a Google Cloud billing project and Bonaventure's card approval. The latency argument ended on the room's side: the cloud agent's retrieval, not the network, is what will be slow. Still open are whether UAE staff data may sit in AWS Singapore, what knowledge must stay in its market, whether certification content is global, and who takes product off the AI office's plate.

## Decisions and directions

- **The AI office stays in research and development, not product.** Bonaventure placed the Dubai AI office in research and development - improving the Prime Radiant core - and moved product definition, deployment, provisioning and administration to a separate team. Not fully settled: nobody has been named to take product and administration, and the room said plainly it is not clear who that is. See ai-office-stays-in-research-and-development.
- **Build it, hand it over, and do not become its support team.** Anything the AI office builds for another department is transferred to that department to run, with the AI office showing them once rather than maintaining the application. See [[build-and-transfer-operating-model]].
- **Move Prime Radiant off laptops and into the cloud.** Prime Radiant stops living on individual laptops and runs in the cloud, keeping the same per-person and per-department structure but always on, reachable from mobile and more secure. Not fully settled: the hosting geography and the sovereignty model were left unresolved, and the decision was stated by the unresolved Dubai room account. See prime-radiant-moves-to-the-cloud.
- **Users see the outcome, never the wiki or the departmental breakdown.** The file structure, document links and the fact that knowledge is compartmentalised by department are hidden from users, internally and in the product story. See hide-prime-radiant-internals-from-users.
- **Hand training-video production to Emma in three stages, script first.** Emma takes over video production in stages: first she supplies only the script and the AI renders the video, then she reviews pre-renders in the editing view, and last she receives the tools, skills and accounts to run it herself. Not fully settled: it had not yet been put to Emma - the call with her was scheduled for the same afternoon - and it was stated by the unresolved Dubai room account. See staged-handover-of-video-production-to-training.
- **Render training videos on Google Cloud, not on Emma's laptop.** Video rendering for training moves to Google Cloud because Emma has a standard-issue Windows machine that is not powerful enough. Not fully settled: it depends on a Google Cloud project, a billing account and card approval that are not in place, and it was stated by the unresolved Dubai room account. See render-training-videos-on-google-cloud.

## Action items

### By Wed 28 Oct

- [ ] **Send Bonaventure the highlights of the Emma handover call.** Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain). Due Tue 27 Oct. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The CEO's test of the handover is whether training becomes self-serving; the Emma call is where that is scoped.
  - Definition of done: Written summary of the Emma call sent to the CEO, covering handover steps and where her time goes.
  - Depends / related: Follows the 3pm call with Emma on the day of the meeting.
  - Owner reasoning: A first-person commitment made by a voice on the shared Dubai room account, so it cannot be bound to a roster person.
  - Parent task: Training video production handover to Emma
  - Related existing tasks: training video production handover
  - Search terms: Emma, handover call highlights, training video
  - Evidence: jdg-cr02 DXB Office: We're meeting with her at 3 o' clock this afternoon so we'll get more detailed.

### This week

- [ ] **Approve the pending card payment request for the AI office tool trial.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: The Dubai team asked to trial a tool and is blocked on the card approval; the same route is about to carry the ElevenLabs and Google Cloud subscriptions for the training handover.
  - Definition of done: Payment request approved on the company card and the requester confirms access.
  - Depends / related: Requester must confirm which tool is meant; the transcript records it only as 'the drop one'.
  - Owner reasoning: Bonaventure holds the card approvals and committed in the first person - 'Let me see. I'll check it.' The tool name is garbled in the transcript as 'the drop one', so the object needs confirming with the requester.
  - Search terms: card approval, payment request, subscription, AI office tooling
  - Evidence: jdg-cr02 DXB Office: Speaking of which, you haven't approved the drop one yet.
- [ ] **Ask legal whether UAE staff data may sit in AWS Singapore.** Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The cloud architecture cannot be settled until legal says which data may leave its market; the room stated the blocker is regulatory, not technical.
  - Definition of done: Written legal answer on hosting UAE-created data in AWS Singapore, plus the list of what must stay in-market.
  - Depends / related: Peter (legal counsel); DWTC free-zone terms; UK and Singapore entity structure; feeds the mirrored-versus-federated architecture choice.
  - Owner reasoning: The commitment came from a voice on the shared Dubai room account, which merges at least two people, so no roster slug can be bound. Bonaventure pressed the question and the room answered that it would go to legal.
  - Parent task: Prime Radiant cloud migration
  - Related existing tasks: Prime Radiant cloud migration
  - Search terms: data sovereignty, legal opinion, AWS Singapore, UAE data residency, Peter
  - Evidence: jdg-cr02 DXB Office: Are we allowed to run an AWS service in Singapore for our UAE employees?
- [ ] **Check cross-region latency with Jono before fixing the hosting region.** Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Latency across markets was the CEO's main technical objection to a single hosting region and has never been tested.
  - Definition of done: Jono's latency answer for UAE and UK users against AWS Singapore, recorded against the hosting decision.
  - Depends / related: Jono owns infrastructure; feeds the mirrored-versus-federated architecture choice.
  - Owner reasoning: A first-person commitment, but made by a voice on the shared Dubai room account, so it cannot be bound to a roster person.
  - Parent task: Prime Radiant cloud migration
  - Related existing tasks: Prime Radiant cloud migration
  - Search terms: latency, AWS region, Jono, Singapore hosting
  - Evidence: jdg-cr02 DXB Office: Anyway, let me ask John about that.
- [ ] **Build a high-level explainer of how Prime Radiant indexes and searches.** Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The CEO said he is lost on how retrieval works, and that gap sat under the sovereignty, tagging and latency arguments.
  - Definition of done: Presentation delivered covering indexing, tree search, tag effects and where latency comes from.
  - Depends / related: Builds on the tree-search index restructure; pairs with the latency check with Jono.
  - Owner reasoning: Offered in the first person by a voice on the shared Dubai room account after Bonaventure asked to see how the search works, so it cannot be bound to a roster person.
  - Search terms: Prime Radiant explainer, search, indexing, presentation for CEO
  - Evidence: Bonaventure Wong: So I wanna, I, I want to see how the search are done.
- [ ] **Set up janusd.com ElevenLabs subscription and Google Cloud billing for training renders.** Owner: jdg-cr02 DXB Office (unresolved Dubai room voice), with Andre (not certain).
  - Why: Emma cannot take the video pipeline until ElevenLabs and a cloud render target exist on the company tenancy rather than the sandbox.
  - Definition of done: ElevenLabs subscription live on janusd.com and a Google Cloud project with billing attached renders a test video.
  - Depends / related: Needs the CEO's card approval; 'Andre' named for the subscription side, likely IT ops, unconfirmed.
  - Owner reasoning: Raised in the first person plural by a voice on the shared Dubai room account, naming 'Andre' for the card and subscription side; the name is close to Andrey Timokhov in IT ops but was not confirmed, so no slug is bound.
  - Parent task: Training video production handover to Emma
  - Related existing tasks: training video production handover
  - Search terms: ElevenLabs subscription, Google Cloud billing, janusd.io sandbox, render
  - Evidence: jdg-cr02 DXB Office: Right now the 11 labs that Jad and I are using is registered on IO sandbox account.
- **Scope the video handover with Emma.** A 3pm call to agree the staged plan and find out where her time is actually going. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice).
- **Confirm Nas's start and finish his laptop.** He is due next week and the machine setup has thrown up issues. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice).
- **Research the sovereignty rules before committing infrastructure.** What is required, and how flexible Prime Radiant has to be across the UK, Singapore and the UAE. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice). Raised by [[bonaventure-wong|Bonaventure Wong]].
- Test the geographic tagging rather than assume it, given how much tagging the proposed design implies. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice). Raised by [[bonaventure-wong|Bonaventure Wong]].
- **Clear the way for Nas.** Bonaventure wants a few things settled this week before bringing him over. Owner: [[bonaventure-wong|Bonaventure Wong]].

### Longer horizon

- **Sovereignty as a product feature.** Mirrored or federated Prime Radiant per market, with a master index deciding what crosses borders. Horizon: quarter.
- **Build the connectivity fabric between vaults.** The cross-indexing layer that knows where knowledge lives and what may be shared. Horizon: quarter.
- **Knowledge as an IP asset class.** Decouple what is learned from the buildings and monetise it as a knowledge bank. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Integrate wherever the client already works.** Teams, Slack or legacy systems, so legacy infrastructure never becomes the bottleneck. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Stand up the product side.** A management console, Entra single sign-on and an owner for provisioning and administration. Horizon: quarter.
- **From content to decisions.** Agents that approve business trips, leave requests and invoices once the content layer is deployed.
- **Buildings as the first external market.** An adjacent product reusing the knowledge core on different data types and raw signals. Horizon: year.

## Blockers

- AWS cannot be used for hosting in the UAE, so the Dubai team's Prime Radiant cannot sit in its own market. Blocks [[prime-radiant]].
- The cloud sharing design cannot be settled until legal supplies the residency and privacy rules it has to implement. Blocks [[prime-radiant]].
- Emma cannot be handed video rendering until the ElevenLabs subscription and Google Cloud billing account exist, which needs Bonaventure's card approval. Blocks [[emma-mccall]]. Owner: [[bonaventure-wong|Bonaventure Wong]].
- No team has been identified to take product, provisioning and administration, so the handover the CEO decided on has nowhere to go. Blocks [[prime-radiant]]. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Findings

- **Index file outgrew the search.** Jehad rebuilt it as a tree search, and it is faster, more accurate and takes much bigger indexes.
- **Users edit the wiki directly.** Files get changed and directories moved.
- **Latency lives in retrieval, not the pipe.** The cloud agent's search dominates, not the network. (not certain)
- **Laptops cannot carry the connectivity layer.** Slack was tried and only half worked.
- **Prime Radiant is per person, not per department.** Departments are the roll-up.
- **Claude orchestrates the video stack.** Hyperframes, ElevenLabs and FFmpeg driven as components.
- **Outcomes folders already produce the HQ report.** Monthly and weekly, with decisions and meeting hours.
- **AWS is unusable in the UAE.** Singapore has to serve the Dubai team. (not certain)
- **Training splits into video and text.** Two learner types, documentation kept for depth. (not certain)

## Open questions

- May the company host UAE employees' Prime Radiant data on AWS in Singapore?
- Which Prime Radiant knowledge must stay in the market where it was created, and which may be replicated?
- Should Prime Radiant be mirrored in every market, or federated per market with a master index controlling what is shared? (Bonaventure Wong)
- Should certification training content be global across all markets, or held per market?
- Who takes over product definition, deployment and administration of Prime Radiant from the AI office?
- Is there a revenue stream in running the Prime Radiant setup and configuration service for clients? (Bonaventure Wong)

## Context

- **Data sovereignty.** No architecture chosen, legal sets the rules. Mirroring Prime Radiant in every market and tagging a federated vault with geographic plus role-based rules both remain open; the room will ask Peter in legal and take the hosting question to Jono. This supersedes the mid-meeting push to mirror everything everywhere.
- **Latency.** The agent's retrieval is the bottleneck, not the pipe. The meeting ended agreeing AWS carries inter-region traffic on its own backbone and that search and token processing dominate, which replaces the earlier back-and-forth about the public internet and leased lines; Jono still has to confirm it.
- **Scope of the AI office.** Research and development, not product. Bonaventure placed the group in R&D, enriching the Prime Radiant core, with product definition, deployment, provisioning and administration handed to another team that has not been identified.
- **Product story.** Sell the outcome, hide the wiki. Both sides agreed end users should never see the file structure or the departmental breakdown, because people have already been editing the wiki and moving directories.
- **Prime Radiant structure.** Per person, rolled up into departments. The explanation that each person has their own Prime Radiant, with provenance per document and a master index deciding what is shareable, resolved the CEO's confusion about departmental silos.
- **Training handover.** Staged, starting with Emma writing scripts. A call with her was set for 3pm the same day; rendering moves to Google Cloud, and the ElevenLabs and Google Cloud accounts plus card approval are still outstanding.
- **Should Prime Radiant be mirrored in every market, or federated with geographic tagging and a master index?**
  - Bonaventure Wong: Data sovereignty is about where a user creates and accesses data, not only where it is stored, so a decision made in the UK cannot simply be written back to a Singapore vault. Because the IP is only valuable as a compounding whole, he leans to mirroring everything in every market, like duplicating a ledger, and treating that as a product feature rather than a cost. (41:23, 46:28, 48:37, 56:03)
  - jdg-cr02 DXB Office (speaker unconfirmed): Replicating every market into every other market would itself break sovereignty. The right order is to identify what must stay local, then tag each document with role-based access control plus a geographic attribute such as 'UK only, do not replicate', with a master index deciding what is shared. This is a legal and regulatory question, not a technical one; the technology can implement whatever rule it is given. (41:47, 48:53, 62:08, 59:04)
  - jdg-cr02 DXB Office (speaker unconfirmed): A second voice on the room account argued the problem is already solved commercially: contracts normally allow failover to another country when in-country servers fail, Germany is the only country he knows of that forbids data leaving, and headquarters can be served by the per-country 'outcomes' reports rather than by full access to each market's vault. (31:29, 31:54, 51:00)
  - Not settled: Both options stay open; the answer depends on legal guidance on residency and privacy rules (Peter) and on Jono's infrastructure view. Bonaventure asked for research and a test of Prime Radiant under those conditions before the infrastructure is committed.
- **Is network latency a real risk if one AWS region serves users in other markets?**
  - Bonaventure Wong: Good latency in his experience came from paid leased-line arrangements, not the public internet, and nobody has tested a CEO pulling from many market vaults at once - for example to assemble an annual report. Not every market has good connectivity. (59:23, 60:15, 61:22)
  - jdg-cr02 DXB Office (speaker unconfirmed): Latency is milliseconds, not minutes. AWS connects its data centres over its own backbone rather than the public internet, the payload is text, and the context window is about a megabyte, so retrieval and model thinking dominate. Speed-ups will come from the search path and from System 1 style models for simple answers. (59:49, 60:04, 61:30, 98:16)
  - Agreed: Ended on the room's position: the dominant latency is the cloud agent's retrieval and the model's token processing, not the network, because AWS links its data centres over its own backbone and only text moves. Bonaventure accepted it but noted it has never been tested, and the room owes a confirmation from Jono.
- **Is the Prime Radiant work research, or is the AI office building a product?**
  - Bonaventure Wong: Until it is commercialised it is research. The group should keep iterating better versions of the knowledge core and stop absorbing product, deployment and client-specific work, which belongs to infrastructure and a product team. (70:00, 80:03, 85:35)
  - jdg-cr02 DXB Office (speaker unconfirmed): It is not fundamental research but engineering work to make what runs on laptops run in the cloud, and it is already a product that people use daily. The genuinely new research starts where the knowledge base is adapted to buildings for clients, which is a different problem. (82:56, 80:15, 83:43)
  - Agreed: Bonaventure's framing stood: everything before commercialisation is research, the group stays in R&D and keeps improving the core, and product, deployment and administration transfer to another team. Who that team is was left unanswered.
- **Should the Endura engagement be pursued now or pushed out in time?**
  - jdg-cr02 DXB Office (speaker unconfirmed): Endura was supposed to be pushed further out until Michael opens Korea; they will not fund it for a while and only need a story. Brain power should go to getting the internal system into the cloud, not to product definition for Endura and Keppel, which will differ from each other. (24:45, 69:41, 70:52)
  - Bonaventure Wong: Delivery can wait but the architecture cannot: a cross-border client with different models and regulations per market is exactly the validation case, so the flexibility has to be designed now rather than assumed. (25:02, 23:25, 24:29)
  - Agreed: Ended with architecture work starting now and client delivery deferred: the room's point that Endura needs a story rather than a system was accepted, while Bonaventure's requirement that the flexible architecture be designed today was not dropped.

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources and the vault on 27 Nov 2026. Legal and regulatory points are a starting brief for Legal, not legal advice.

| Claim | Finding |
|---|---|
| The tool the team uses to generate videos is Hyperframes (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[2026-11-23-ai-native-ceo]], [[hyperframes]]. The 2026-11-23 AI Native CEO meeting page records Hyperframes as the animation tool in the company's video-creation toolkit, alongside ElevenLabs. The Hyperframes vendor page is still an empty stub, so the vault says little more than that. The speaker described it as the preview and animation tool Claude drives, not the only tool in the pipeline. |
| A two-minute video takes about 20 minutes for its first render on the team's laptop (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No vault page records how long a first render takes for a two-minute video. The only page on rendering says an MP4 render can run in the background after a preview, with no timing. |
| When an edit is made, Hyperframes only changes the affected frames and does not rerun the whole render (jdg-cr02 DXB Office, unconfirmed) | Unverified. The project's README and site describe deterministic rendering but say nothing about re-rendering only changed frames after an edit. No source confirms or denies incremental rendering. |
| Claude creates HTML and feeds it to Hyperframes, which animates it and lets the user preview it (jdg-cr02 DXB Office, unconfirmed) | Confirmed. The README says agents such as Claude Code write the HTML compositions, and the framework turns them into animated video. It offers a live browser preview (`npx hyperframes preview`). ([HyperFrames README](https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md), [HyperFrames](https://hyperframes.heygen.com/)) |
| The narration in the team's videos is done by ElevenLabs (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[2026-11-23-ai-native-ceo]], [[2026-11-09-ai-native-ceo-decision-layer-value-metrics]]. The 2026-11-23 meeting page lists ElevenLabs in the video-creation toolkit, and the 2026-11-09 meeting page discusses ElevenLabs voiceover costs. Neither page says the narration is done by ElevenLabs in so many words. The ElevenLabs vendor page is also an empty stub. |
| When a render is requested, Hyperframes uses FFmpeg to produce the final video file (jdg-cr02 DXB Office, unconfirmed) | Confirmed. The README says the renderer captures each frame in headless Chrome and encodes it with FFmpeg. FFmpeg is also a listed requirement. ([HyperFrames README](https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md)) |
| FFmpeg can do basic editing such as rendering only a chosen time range, swapping in frames and adding subtitles (jdg-cr02 DXB Office, unconfirmed) | Confirmed. FFmpeg documents options to process only a chosen time range (-ss, -t, -to), and its filter reference lists overlay (composite images or video over frames) and subtitles (burn captions into video) filters. Burning in subtitles needs a build with libass. ([ffmpeg Documentation](https://ffmpeg.org/ffmpeg.html), [FFmpeg Filters Documentation](https://www.ffmpeg.org/ffmpeg-filters.html)) |
| The team currently uses ElevenLabs to generate the music and sound effects for its videos (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page other than this meeting's own records that ElevenLabs generates the music and sound effects. The ElevenLabs vendor page is an empty stub. |
| The team has selected two ElevenLabs voices as the default for all of its videos (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page outside this meeting records two ElevenLabs voices selected as the default for videos. |
| ElevenLabs automatically produces other languages, with different pronunciations, without extra work (jdg-cr02 DXB Office, unconfirmed) | Partly right. ElevenLabs speech models cover many languages (Eleven v3 70+, v4 90+), but its documentation does not say pronunciation in other languages is automatically matched. It offers controls (language code, IPA, alias tags, pronunciation dictionaries) for that, and results can vary by voice and phrase. ([What languages do you support?](https://elevenlabs.io/docs/help-center/other/what-languages-do-you-support), [Best practices: controls](https://elevenlabs.io/docs/best-practices/prompting/controls)) |
| The team is meeting Emma at 3 o'clock this afternoon (27 Oct 2026) (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. A later meeting page refers to a call on 2026-10-27 that brought the parties together with Emma, but no page gives its time, so the 3 o'clock slot is not confirmed. |
| Emma does not have a very powerful computer, only a standard Windows machine (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No vault page describes Emma's computer or its specification. |
| Rendering video on Google Cloud is quite fast and cheap (jdg-cr02 DXB Office, unconfirmed) | Not a checkable fact. "Fast and cheap" is a subjective judgement with no stated benchmark or price, so no source can confirm or refute it as written. |
| The ElevenLabs account that Jehad and the speaker use is registered on an IO sandbox account (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. Only this meeting's own page says which account the ElevenLabs subscription is registered on. No vendor or decision page records the account setup. |
| Andre said the company's .com Google Cloud account is not provisioned (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No vault page records what Andre said about the .com Google Cloud account. The speaker himself corrected this within the same exchange. |
| The company does have a Google Cloud account on the .com domain (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No vault page records whether a Google Cloud account exists on the .com domain, and the speaker said it was still to be figured out. |
| A Google Cloud project must be connected to a billing account before Google can do the rendering (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Google Cloud requires a project to be linked to a valid, active billing account for billing to be enabled; if the account is not active, the project's resources cannot be used. As of 2026-11-27 this is still the documented position. ([Verify the billing status of your projects](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled)) |
| Enduro operates in multiple markets and has access to different models in each because of regulation (Bonaventure) | Unverified. Not in the vault. Other pages say Enduro (Endura) is opening Korea, Taiwan and Thailand (check-in of 2026-10-28), which fits 'multiple markets'. No page says Enduro has different models available per market because of regulation. |
| The speaker thought the team had agreed to push the Enduro work further out in time (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No page records an agreement to push the Enduro work further out. Related pages from 2026-10-29 only say Endura's commercial participation is deferred until the Korea introductions convert, which is a different matter. |
| The speaker thinks Enduro will not fund the work for a while (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Not a checkable fact. The speaker is giving a personal expectation about whether Enduro would fund the work, which is a prediction a vault page cannot confirm. |
| With AWS the team can spin up a zone anywhere it needs to (jdg-cr02 DXB Office, unconfirmed) | Partly right. AWS customers can create resources in any AWS Region or Availability Zone they have access to, and Local Zones place some resources closer to users. But only in AWS's existing locations, not literally anywhere, and resources are tied to the Region where they are created. ([AWS Regions and Availability Zones](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions-availability-zones.html)) |
| Prime Radiant cannot be hosted in the UAE because AWS is broken there (jdg-cr02 DXB Office, unconfirmed) | Unverified. AWS's UAE Region (ME-CENTRAL-1) had a major disruption from 1-2 March 2026 (power problem affecting two of three Availability Zones, with EC2, S3 and DynamoDB errors). The sources I opened do not show its status on 2026-10-27 or as of 2026-11-27, so "broken" and "cannot be hosted" are unconfirmed for that date. ([AWS says recovery many hours away after power disruption hits ME-CENTRAL-1](https://www.tahawultech.com/business/aws-says-recovery-many-hours-away-after-power-disruption-hits-me-central-1/)) |
| Prime Radiant currently runs on everybody's laptops (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[move-prime-radiant-off-laptops-to-aws]], [[sequence-prime-radiant-rollout-behind-the-cloud-version]]. The decision of 2026-10-19 records that Prime Radiant runs on individual laptops today and will move to AWS once the new engineer joins. The speaker described the current state, and the cloud move was still planned on 2026-10-27. |
| Latency from the UAE to a Singapore AWS host is not very high (jdg-cr02 DXB Office, unconfirmed) | Partly right. One third-party benchmark lists about 88 ms for AWS Singapore to UAE, which is modest for a long intercontinental route. It does not say whether this is round trip or one-way, or when it was measured, and "not very high" is relative to the use case. AWS publishes no official figure for this pair. ([AWS Latency: ap-southeast-1 vs me-central-1](https://www.economize.cloud/resources/aws/latency/ap-southeast-1-vs-me-central-1/)) |
| Cloud contracts say that if a country's service is damaged, a backup server, possibly in another country, takes over (jdg-cr02 DXB Office, unconfirmed) | Unverified. No reliable public source was found on what cloud provider contracts typically say about failover to a backup server in another country. It depends on each contract's data-location and disaster-recovery terms, and on data-protection law for the data involved. |
| Germany is the only country that does not allow its data to leave the country (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Wrong. Germany is not the only country with such rules. A 2021 ITIF report counts 62 countries with 144 data localization measures, led by China (29), India (12), Russia (9) and Turkey (7). The page names Germany only for political calls on data sovereignty, not a specific localization measure. ([How Barriers to Cross-Border Data Flows Are Spreading Globally, What They Cost, and How to Address Them](https://itif.org/publications/2021/07/19/how-barriers-cross-border-data-flows-are-spreading-globally-what-they-cost/)) |
| John is going to be responsible for the infrastructure, and the team follows his advice on hosting (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[jono-austin]]. The Jono Austin page names him, as of Oct 2026, as responsible for infrastructure and hosting decisions, and as the person Prime Radiant hosting choices follow. The speaker's 'John' appears in the vault under that name and variants such as Jonah. |
| Certain countries have privacy regulations on things like capturing people's meetings (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Many countries restrict recording conversations without consent. For example, Germany's Criminal Code s.201 punishes unauthorised recording of private speech, and the Philippines requires all parties' authorisation. Rules vary by country, and the source is a non-official guide that may miss recent amendments. ([World Recording Laws](https://www.recordinglaw.com/world-laws/world-recording-laws/)) |
| A UK user accessing Claude is not necessarily served by a model running on a UK server (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Correct. By default, Claude's API inference geography is "global", meaning inference may run in any available geography. The docs list only "us" and "global" options and do not mention the UK, so no UK-only processing option is documented there. ([Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency)) |
| The team earlier said it would have a master index recording what knowledge sits where (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page outside this meeting records an earlier agreement to build a master index of what knowledge sits where. The federation project only describes a planned shared vault and cross-department sharing mechanism. |
| Knowledge is currently shared manually between Prime Radiants (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[department-federation]]. The Department Federation project page records that departmental Prime Radiant instances share knowledge only through a manual markdown-over-Slack transfer, and that how they sync is still an open question. |
| Data sovereignty concerns where the data is being accessed, not only data moving across borders (Bonaventure) | Unverified. I did not open a primary source that settles whether sovereignty rules turn on where data is accessed from. Which rules apply depends on the jurisdiction and the data. |
| Putting a decision made in the UK back into Singapore violates data sovereignty (Bonaventure) | Unverified. I could not open the ICO's transfer guidance (the page returned an access error), so I cannot confirm this. Whether such a move breaches UK rules depends on the data involved and the safeguards in place. |
| Board meetings are restricted in where they can be held (Bonaventure) | Partly right. There is no general rule; it depends on the country of incorporation, the company's articles and any licence. For example, Thai Ministry of Commerce practice (as described in a 2011 law-firm note) requires board meetings in Thailand unless the articles allow otherwise, while many jurisdictions have no such limit. Where meetings are held can also affect tax residence. ([Legal developments: board meetings](https://www.tilleke.com/insights/legal-developments-board-meetings/98/), [Canada Business Corporations Act, s. 132](https://laws-lois.justice.gc.ca/eng/acts/C-44/section-132.html)) |
| A single system that talks to all markets' data would violate data sovereignty and privacy law (Bonaventure) | Unverified. Search results suggest it is broadly true: GDPR conditions transfers out of its area and some countries require data to stay in-country. But I could not open a primary legal source (the regulator page was blocked), so I cannot confirm it. Whether a given system breaches any law depends on which countries and which data. |
| Google Workspace violates GDPR and has been sued (Bonaventure) (the speaker was unsure) | Partly right. Some EU regulators have found public bodies' use of Google Workspace for Education breached GDPR (Denmark 2022, Iceland decision 28/11/2023 with a fine of about EUR 19,907), but the findings and fine were against the schools/municipalities, not Google. The sources I opened do not show a lawsuit against Google, and Google disputes the claims. Whether a given company's use complies depends on its own set-up. ([Icelandic SA: the municipality of Kópavogur fined EUR 19.907 for the use of Google Workspace for Education](https://www.edpb.europa.eu/news/icelandic-sa-the-municipality-of-kopavogur-fined-eur-19907-for-the-use-of-google-workspace-for_ga), [Denmark bans Chromebooks and Google Workspace in schools over GDPR](https://techcrunch.com/2022/07/18/denmark.-bans-chromebooks-and-google-workspace-in-schools-over-gdpr)) |
| Every Prime Radiant has a folder called outcomes (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page other than this meeting's own write-up describes an outcomes folder, broken down by month and week, in every Prime Radiant. |
| UK employees cannot sign up to the company's Slack and must use a separate workspace (Bonaventure) | Unverified. I found no source saying UK law forces a separate workspace. Slack offers UK data residency, but the page I tried to open was unavailable, so I could not confirm how that works across a global organisation. |
| AWS regions are physically located in their own markets: Singapore, the UAE and London (Bonaventure) | Confirmed. AWS's own region table lists Singapore (ap-southeast-1), UAE (me-central-1) and London (eu-west-2) with geography Singapore, United Arab Emirates and United Kingdom, and says a Region's geography is the physical location of its infrastructure. The UAE region needs opt-in. ([AWS Regions - AWS Regions and Availability Zones](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html)) |
| Moving information between AWS regions in different markets requires a leased VPN that is the company's own private network (Bonaventure) | Wrong. AWS documentation says traffic between Regions runs over the AWS global network and is automatically encrypted, including for VPC and Transit Gateway cross-Region peering, so no leased line or VPN is needed. The page does not say in so many words that the traffic avoids the public internet. Separate data-transfer laws may still apply. ([Data protection in Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html)) |
| Prime Radiant is kind of federated today, by department (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Consistent with [[department-federation]]. The Department Federation project page describes per-department Prime Radiant vaults connected in a federated/mesh model, with a centralised cross-department vault still only proposed. That matches 'kind of federated today, by department'. |
| Emma has two Prime Radiants, one of them training material shared with the PJ team (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[separate-prime-radiant-instance-for-training-certification]]. The 2026-10-19 decision gives training and certification its own Prime Radiant instance, owned by Emma, built on PJ-team source material and separate from the main instance. The page does not give a count of two for Emma. |
| LLM token-processing latency is far larger than the latency of pulling a few text documents into the context window (jdg-cr02 DXB Office, unconfirmed) | Unverified. No source I opened compares LLM token-processing time with network retrieval time. It is plausible in many setups but depends on model, document size and network path. |
| The context window is a megabyte, so not a lot of text data (jdg-cr02 DXB Office, unconfirmed) | Partly right. Context windows are measured in tokens, not megabytes. Vendor documentation lists 1M tokens for many current models and 200k for others; at the common rule of about 4 characters per token (my arithmetic, not from the page) that is roughly 0.8 to 4 MB of English text, so 'about a megabyte' is only a loose order of magnitude and varies by model and language. ([Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)) |
| Not every market has really good latency (Bonaventure) | Unverified. I did not open a source on regional network latency to cloud regions. It is widely held that latency varies by market and distance to the nearest region, but I have no cited evidence. |
| Mocks originally ran on Singapore AWS while the speaker was in Hong Kong (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page records that Mocks originally ran on Singapore AWS while the speaker was in Hong Kong. |
| AWS connects its data centres over its own backbone, not the public internet (jdg-cr02 DXB Office, unconfirmed) | Confirmed. AWS says inter-Region traffic stays on its own global backbone and never crosses the public internet. Caveat: traffic from end users or outside networks into AWS can still cross the public internet before it reaches the backbone. ([What is VPC peering?](https://docs.aws.amazon.com/vpc/latest/peering/what-is-vpc-peering.html), [AWS Global Network](https://aws.amazon.com/about-aws/global-infrastructure/global-network/)) |
| Adding more properties to documents gives more context and makes search much more accurate and easier (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. The speaker said that adding more properties gives documents more context and makes search more accurate. No vault page tests or records how the number of document properties affects search accuracy. Searches on properties, frontmatter and search quality returned only meeting notes and diagnostics. |
| Emma's certification material contains only what is required for certification, not the full BIM or platform documents (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. The speaker said Emma put only what certification requires into the material, not the full BIM or platform documents. No page from before the meeting records what her certification material includes or leaves out. The nearest pages (the 2026-07-15 Emma sync and the engineer certification project page) say the programme is persona-led and rebuilt as modules and syllabi, but not that it excludes the full BIM or platform documents. |
| The building data and models held at the buildings are owned by the clients, not by Janus (Bonaventure) | Consistent with [[what-legal-basis-and-client-sign-off-does-janus-need-in-order-to-capture]]. A question page of 2026-10-28 refers to client building data as 'data that still belongs to the client', and says Janus needs a legal basis and client sign-off to capture it. That matches the speaker saying the clients own it. The legal basis itself is still open. |
| China allows data to be exported as long as a certification is obtained (Bonaventure) | Partly right. Certification is one of three lawful routes for exporting personal information from China, in force from 2026-01-01 under CAC/SAMR measures. It only suits mid-volume exports of non-sensitive data (about 100,000 to under 1 million people a year) and cannot cover important data. Larger exports need a CAC security assessment, and some exports are exempt. Not legal advice. ([China issues Measures for the Certification of the Cross-Border Transfer of Personal Information](https://cms.law/en/chn/legal-updates/china-issues-measures-for-the-certification-of-the-cross-border-transfer-of-personal-information), [China Releases Certification Measures for Cross-Border Data Transfers](https://www.china-briefing.com/news/china-cross-border-data-transfer-certification)) |
| From previous conversations, Endura does not seem to need anything right away (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Not a checkable fact. The speaker is giving an impression ('it doesn't sound to me') of what Endura needs, not a recorded fact. The vault has only a vendor stub for Endura and no page on its needs. |
| Prime Radiant is being rolled out to the whole company (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[internal-prime-radiant-cloud-before-product]], [[sequence-prime-radiant-rollout-behind-the-cloud-version]]. The decision of 2026-11-10 says Prime Radiant goes to the cloud for the whole internal team first, for internal use before any product work. The 2026-10-19 decision holds Finance, platform engineering, Singapore and the UK back until the cloud version exists, so the rollout is staged rather than complete. |
| The current work is engineering to make what runs on the laptops run in the cloud, not fundamental research (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[move-prime-radiant-off-laptops-to-aws]], [[internal-prime-radiant-cloud-before-product]]. The decision of 2026-10-19 records the move from laptops to AWS as an engineering deployment task. The decision of 2026-11-10 puts getting everyone onto the cloud ahead of any product definition. Neither describes fundamental research. |
| Prime Radiant has not been deployed across the entire company yet (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[sequence-prime-radiant-rollout-behind-the-cloud-version]], [[move-prime-radiant-off-laptops-to-aws]]. The 2026-10-19 decision records that only some departments run Prime Radiant on laptops, and that Finance, platform engineering, Singapore and the UK are held back until the cloud version exists. So it was not company-wide on 2026-10-27. |
| The structure is that every person has a Prime Radiant, and a department is a group of people appending to the same one (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page outside this meeting states that every person has a Prime Radiant and that a department is a group of people appending to the same one. |
| Prime Radiant does not yet have the connectivity fabric linking the compartments; it has not been built (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No vault page records whether a connectivity fabric between the compartments exists or has been built. The decisions only say the cloud version is planned and not yet built. |
| The connectivity between Prime Radiant compartments cannot be made to work on laptops; the team tried (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page records an attempt to link compartments on laptops or a finding that it cannot work. The 2026-10-19 decision to move Prime Radiant off laptops onto AWS cites offline, reliability and security limits, which is related but not the same claim. |
| Some people are going into the wiki directly, changing files and moving directories (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page outside this meeting records people editing wiki files or moving directories directly. |

### Open questions researched

| Question | Finding |
|---|---|
| Open question: is the company allowed to run an AWS service in Singapore for its UAE employees? (jdg-cr02 DXB Office, unconfirmed) | Partly answered. Generally yes: the UAE federal data protection law (Decree-Law 45 of 2021) allows personal data to be transferred abroad under conditions (adequacy, safeguards such as standard contractual clauses, or limited exceptions), as of the March 2025 source. It depends on the data: banking, payments and health data have UAE storage rules, and free zones like DIFC and ADGM have their own regimes. Not legal advice. ([Doing business in the Middle East: data transfers in the UAE and KSA](https://www.cliffordchance.com/insights/resources/blogs/talking-tech/en/articles/2025/03/doing-business-in-the-middle-east--data-transfers-in-the-uae-and-ksa.html)) |

## Topics

- prime-radiant
- data-sovereignty
- aws-cloud-migration
- training-handover
- ai-video-pipeline
- research-vs-product
- latency
- access-control

## Related

- Project: [[prime-radiant]] — primary subject of the meeting: cloud migration, sovereignty, structure and product positioning
- Project: [[aws-migration]] — the move of Prime Radiant off laptops onto AWS, Singapore first
- Project: [[department-federation]] — the federated per-department and per-market vault model argued throughout
- Project: [[certification-programme]] — training videos being handed to Emma, and whether certification content is global
- Vendor: [[aws]] — proposed hosting platform and subject of the UAE availability and backbone claims
- Vendor: [[endura]] — cross-border private-equity client used as the sovereignty validation case, timing argued
- Vendor: [[keppel]] — named alongside Endura as a client whose product needs will differ
- Vendor: [[elevenlabs]] — narration and audio in the training video pipeline, subscription move required
- Vendor: [[hyperframes]] — video animation and preview tool driven by Claude
- Vendor: [[dwtc]] — free-zone legal rights raised as a constraint on where data may sit
- Person: [[emma-mccall]] — named as Emma, the training owner receiving the video pipeline; first name only in transcript
- Person: [[jono]] — named as responsible for infrastructure and the hosting and latency call; also heard as John
- Person: [[peter]] — legal counsel to be asked whether UAE data may sit in AWS Singapore
- Concept: [[data-sovereignty]] — the central question of the meeting and a claimed product differentiator
- Concept candidate: Build And Transfer — the operating model Bonaventure set for everything the AI office builds

## Tool mentions

- [[aws]] — proposed host for Prime Radiant, Singapore first then the UK
- [[google-cloud]] — render target for training videos, needs a project and billing account
- [[hyperframes]] — animation and preview tool Claude drives to assemble videos
- [[elevenlabs]] — narration, music and sound effects, currently on the janusd.io sandbox account
- ffmpeg — final render to MPEG, partial re-renders and subtitling
- [[claude]] — orchestrates the video toolchain and is the interface to Prime Radiant
- [[obsidian]] — how the two Dubai vaults sync today, cited as proof that syncing is easy
- [[monday-com]] — source the meeting-briefing agent reads tasks and standups from
- [[slack]] — tried as the connectivity layer between vaults, and wanted as the delivery channel for agent output
- [[microsoft-entra]] — single sign-on already discussed for provisioning Prime Radiant users
- [[google-workspace]] — used as the counter-example for cross-border storage and as a privacy cautionary tale

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- jdg-cr02@janusd.com: Fireflies gives this name to more than one voice; currently `jdg-cr02`. 'jdg cr02 dxb office' is jdg-cr02, not jdg-cr02-dxb-office; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M5AGA2TQZBAS3RQ04AJ1NMDV).
