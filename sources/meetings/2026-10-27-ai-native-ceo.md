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
page_layout: 2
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
fact_checked_at: 2026-11-06
fact_checked_claims: 12
related: [ai-native, prime-radiant, data-sovereignty]
reparse_requested: people-labels
digest_body_sha: 0ab60eeaf4518f1f
---

# CEO AI-Native Review: Prime Radiant Cloud and Sovereignty — 27 Oct 2026

**Source:** Fireflies recording, 102 minutes, with [[Bonaventure Wong|Bonaventure Wong]], [[jdg-cr02 DXB Office|Jdg Cr02 Dxb Office]], [[bonaventure-wong|Bonaventure Wong]], [[jdg-cr02|jdg-cr02 DXB Office]], [[michael-bruck|Michael Bruck]] and [[jehad-altoutou|Jehad Altoutou]]. Some speakers were identified from the transcript, not from Fireflies labels. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong pushed the Dubai AI office to settle how Prime Radiant will handle data sovereignty before it moves off laptops into the cloud, and the meeting ended with no architecture chosen: mirroring the vault in every market, and tagging a federated vault with geographic and role-based rules, both stay on the table until legal counsel Peter says what the rules are and Jono confirms the network side. Bonaventure also drew a line around the group's job - they sit in research and development, enriching the Prime Radiant core, and hand product, deployment and administration to a team nobody has named yet.

The near-term work is the training handover. Emma gets the video pipeline in stages, starting with her writing the scripts while Claude drives Hyperframes, ElevenLabs and FFmpeg, and rendering moves to Google Cloud because her laptop is too weak - which needs a janusd.com ElevenLabs subscription, a Google Cloud billing project and Bonaventure's card approval. The latency argument ended on the room's side: the cloud agent's retrieval, not the network, is what will be slow. Still open are whether UAE staff data may sit in AWS Singapore, what knowledge must stay in its market, whether certification content is global, and who takes product off the AI office's plate.

## Decisions and directions

- **The AI office stays in research and development, not product.** Bonaventure placed the Dubai AI office in research and development - improving the Prime Radiant core - and moved product definition, deployment, provisioning and administration to a separate team. Not fully settled: nobody has been named to take product and administration, and the room said plainly it is not clear who that is. See [[ai-office-stays-in-research-and-development]].
- **Build it, hand it over, and do not become its support team.** Anything the AI office builds for another department is transferred to that department to run, with the AI office showing them once rather than maintaining the application. See [[build-and-transfer-operating-model]].
- **Move Prime Radiant off laptops and into the cloud.** Prime Radiant stops living on individual laptops and runs in the cloud, keeping the same per-person and per-department structure but always on, reachable from mobile and more secure. Not fully settled: the hosting geography and the sovereignty model were left unresolved, and the decision was stated by the unresolved Dubai room account. See [[prime-radiant-moves-to-the-cloud]].
- **Users see the outcome, never the wiki or the departmental breakdown.** The file structure, document links and the fact that knowledge is compartmentalised by department are hidden from users, internally and in the product story. See [[hide-prime-radiant-internals-from-users]].
- **Hand training-video production to Emma in three stages, script first.** Emma takes over video production in stages: first she supplies only the script and the AI renders the video, then she reviews pre-renders in the editing view, and last she receives the tools, skills and accounts to run it herself. Not fully settled: it had not yet been put to Emma - the call with her was scheduled for the same afternoon - and it was stated by the unresolved Dubai room account. See [[staged-handover-of-video-production-to-training]].
- **Render training videos on Google Cloud, not on Emma's laptop.** Video rendering for training moves to Google Cloud because Emma has a standard-issue Windows machine that is not powerful enough. Not fully settled: it depends on a Google Cloud project, a billing account and card approval that are not in place, and it was stated by the unresolved Dubai room account. See [[render-training-videos-on-google-cloud]].

## By Wed 28 Oct

- [ ] **Send Bonaventure the highlights of the Emma handover call.** Bonaventure's test of the handover is whether training becomes self-serving without drawing on the AI office, and the call with Emma is where that gets scoped. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain). Due Tue 27 Oct.

## This week

- [ ] **Approve the pending card payment request for the AI office tool trial.** The team cannot trial the tool until the payment is approved, and the same approval route is about to carry the ElevenLabs and Google Cloud subscriptions the training handover depends on. Owner: [[bonaventure-wong|Bonaventure Wong]].
- [ ] **Ask legal whether UAE staff data may sit in AWS Singapore.** The whole cloud build is waiting on this: the room said repeatedly that it is a legal rather than a technical question and that it needs the rules before it can design the sharing model. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain).
- [ ] **Check cross-region latency with Jono before fixing the hosting region.** Bonaventure's main technical objection to a single region was latency across markets, and nobody has tested it; Jono owns the infrastructure call. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain).
- [ ] **Build a high-level explainer of how Prime Radiant indexes and searches.** Bonaventure said he is lost on how Prime Radiant retrieves information, and that gap sat underneath most of the meeting's disagreements about sovereignty, tagging and latency. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice) (not certain).
- [ ] **Set up janusd.com ElevenLabs subscription and Google Cloud billing for training renders.** Emma cannot be handed the video pipeline until she has her own ElevenLabs access and a cloud render target, and the current accounts sit on the janusd.io sandbox. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice), with Andre (not certain).
- **Scope the video handover with Emma.** A 3pm call to agree the staged plan and find out where her time is actually going. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice).
- **Confirm Nas's start and finish his laptop.** He is due next week and the machine setup has thrown up issues. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice).
- **Research the sovereignty rules before committing infrastructure.** What is required, and how flexible Prime Radiant has to be across the UK, Singapore and the UAE. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice).
- Test the geographic tagging rather than assume it, given how much tagging the proposed design implies. Owner: jdg-cr02 DXB Office (unresolved Dubai room voice).
- **Clear the way for Nas.** Bonaventure wants a few things settled this week before bringing him over. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Longer horizon

- **Sovereignty as a product feature.** Mirrored or federated Prime Radiant per market, with a master index deciding what crosses borders. Horizon: quarter.
- **Build the connectivity fabric between vaults.** The cross-indexing layer that knows where knowledge lives and what may be shared. Horizon: quarter.
- **Knowledge as an IP asset class.** Decouple what is learned from the buildings and monetise it as a knowledge bank. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Integrate wherever the client already works.** Teams, Slack or legacy systems, so legacy infrastructure never becomes the bottleneck. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Stand up the product side.** A management console, Entra single sign-on and an owner for provisioning and administration. Horizon: quarter.
- **From content to decisions.** Agents that approve business trips, leave requests and invoices once the content layer is deployed.
- **Buildings as the first external market.** An adjacent product reusing the knowledge core on different data types and raw signals. Horizon: year.

## Context

- **Data sovereignty.** No architecture chosen, legal sets the rules. Mirroring Prime Radiant in every market and tagging a federated vault with geographic plus role-based rules both remain open; the room will ask Peter in legal and take the hosting question to Jono. This supersedes the mid-meeting push to mirror everything everywhere.
- **Latency.** The agent's retrieval is the bottleneck, not the pipe. The meeting ended agreeing AWS carries inter-region traffic on its own backbone and that search and token processing dominate, which replaces the earlier back-and-forth about the public internet and leased lines; Jono still has to confirm it.
- **Scope of the AI office.** Research and development, not product. Bonaventure placed the group in R&D, enriching the Prime Radiant core, with product definition, deployment, provisioning and administration handed to another team that has not been identified.
- **Product story.** Sell the outcome, hide the wiki. Both sides agreed end users should never see the file structure or the departmental breakdown, because people have already been editing the wiki and moving directories.
- **Prime Radiant structure.** Per person, rolled up into departments. The explanation that each person has their own Prime Radiant, with provenance per document and a master index deciding what is shareable, resolved the CEO's confusion about departmental silos.
- **Training handover.** Staged, starting with Emma writing scripts. A call with her was set for 3pm the same day; rendering moves to Google Cloud, and the ElevenLabs and Google Cloud accounts plus card approval are still outstanding.
- **Index file outgrew the search.** Jehad rebuilt it as a tree search, and it is faster, more accurate and takes much bigger indexes.
- **Users edit the wiki directly.** Files get changed and directories moved.
- **Latency lives in retrieval, not the pipe.** The cloud agent's search dominates, not the network.
- **Laptops cannot carry the connectivity layer.** Slack was tried and only half worked.
- **Prime Radiant is per person, not per department.** Departments are the roll-up.
- **Claude orchestrates the video stack.** Hyperframes, ElevenLabs and FFmpeg driven as components.
- **Outcomes folders already produce the HQ report.** Monthly and weekly, with decisions and meeting hours.
- **AWS is unusable in the UAE.** Singapore has to serve the Dubai team.
- **Training splits into video and text.** Two learner types, documentation kept for depth.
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
- **Blocked.** AWS cannot be used for hosting in the UAE, so the Dubai team's Prime Radiant cannot sit in its own market. Blocks [[prime-radiant]].
- **Blocked.** The cloud sharing design cannot be settled until legal supplies the residency and privacy rules it has to implement. Blocks [[prime-radiant]].
- **Blocked.** Emma cannot be handed video rendering until the ElevenLabs subscription and Google Cloud billing account exist, which needs Bonaventure's card approval. Blocks [[emma-mccall]]. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Blocked.** No team has been identified to take product, provisioning and administration, so the handover the CEO decided on has nowhere to go. Blocks [[prime-radiant]]. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Open questions

- May the company host UAE employees' Prime Radiant data on AWS in Singapore?
- Which Prime Radiant knowledge must stay in the market where it was created, and which may be replicated?
- Should Prime Radiant be mirrored in every market, or federated per market with a master index controlling what is shared? (Bonaventure Wong)
- Should certification training content be global across all markets, or held per market?
- Who takes over product definition, deployment and administration of Prime Radiant from the AI office?
- Is there a revenue stream in running the Prime Radiant setup and configuration service for clients? (Bonaventure Wong)

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources and the vault on 6 Nov 2026. Legal and regulatory points are a starting brief for Legal, not legal advice.

| Claim | Finding |
|---|---|
| AWS links its data centres and regions over its own private backbone rather than the public internet (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. Nothing in the vault describes how AWS connects its regions. The AWS vendor page covers what Janus runs on AWS and the open root-account handover, not network architecture, and no decision, project or design page mentions a private backbone or inter-region routing. The only occurrence of that point is the write-up of this meeting itself, which cannot confirm it. |
| AWS cannot be used for hosting in the UAE because the service there is broken and blocked, so a Singapore region has to serve UAE users (jdg-cr02 DXB Office, unconfirmed) | Contradicts the vault ([[uae-only-ios-release-and-data-separation]], [[janus-mobile-ios-app]], [[aws]]). The decision of 2025-11-25, 'iOS release and backend must be UAE-resident with no China connectivity', records as resolved that the Janus Mobile backend must run on AWS in the UAE, and the project page repeats that as an 'AWS UAE-region backend' — so the vault treats AWS hosting inside the UAE as available. That decision is almost a year older than the claim, and the vault holds no independent page recording that AWS in the UAE became unusable or blocked; every page that says so traces back to this 27 Oct 2026 session. |
| Germany is the only country that does not allow its data to leave the country (jdg-cr02 DXB Office, unconfirmed) | Wrong. Germany is not the only country, and its own rules are narrow. The UAE, for example, bars health data from UAE health services being stored, processed or transferred abroad without a health authority decision (Federal Law No. 2 of 2019, Article 13), and China, Russia, India and others impose localisation duties of varying scope. Germany sits inside the EU/EEA, where personal data moves freely, and its localisation rules cover narrow categories such as telecommunications metadata. ([New UAE Law Regulates Healthcare Data](https://www.lw.com/en/insights/2019/06/new-uae-law-regulates-healthcare-data), [China Releases Cross-Border Data Transfer Certification Measures](https://www.china-briefing.com/news/china-cross-border-data-transfer-certification/), [Data localization](https://en.wikipedia.org/wiki/Data_localization)) |
| The time a language model spends processing tokens is far greater than the time spent pulling a few text documents across regions into its context (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Holds in the normal case. Microsoft's guidance states that for most models generating the response is the slowest step, and that total response time scales with the number of output tokens, so an answer of a few hundred tokens takes seconds. A document fetch between cloud regions in different countries costs far less: Azure's published median round-trip table shows roughly 130-230 ms intercontinentally. The gap narrows for very short answers or unusually large retrieval sets. ([Performance and latency](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/latency), [Azure network round-trip latency statistics](https://learn.microsoft.com/en-us/azure/networking/azure-network-latency), [Accelerating Retrieval-Augmented Generation](https://arxiv.org/pdf/2412.15246)) |
| A model's context window holds about a megabyte, so only a small amount of text ever moves (jdg-cr02 DXB Office, unconfirmed) | Partly right. Partly holds, and it depends which model. As of 2026-11-06 the vendor documents a 1M-token context window on its current flagship models; at roughly 2.7 English characters per token on the current tokenizer that is about 2.5-3 MB of text, not 1 MB. Roughly one megabyte is about right for an older 200k-token window (about 0.7 MB), so the figure understates today's models by around three times. ([Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows), [Glossary (tokens)](https://platform.claude.com/docs/en/about-claude/glossary)) |
| Technical service contracts normally include a clause letting a server in another country take over as backup when the in-country service is damaged (jdg-cr02 DXB Office, unconfirmed) | Unverified. No source was cited for the finding. ([Data Privacy FAQ](https://aws.amazon.com/compliance/data-privacy-faq/), [Data residency in Azure](https://azure.microsoft.com/en-us/explore/global-infrastructure/data-residency/)) |
| Cloud regions in different countries can be joined by a leased-line or VPN private network so traffic avoids the public internet, and the public internet is where the latency problem comes from (Bonaventure) | Unverified. No source was cited for the finding. ([What is VPC peering?](https://docs.aws.amazon.com/vpc/latest/peering/what-is-vpc-peering.html), [Direct Connect and VPN compared](https://aws.amazon.com/compare/direct-connect-and-vpn/)) |
| Google Workspace has breached privacy rules and Google has been sued over privacy and monopoly conduct (Bonaventure) | Partly right. Partly holds: two of the three elements check out. On privacy, the French regulator fined Google EUR 325 million on 1 September 2025 over Gmail ads and cookie consent, though under French ePrivacy rules rather than the GDPR itself. On search, a US court held on 5 August 2024 that Google is a monopolist in general search. No monopoly case over its workplace products was found: the Workspace suits were contract and false-advertising claims over withdrawn free accounts. ([United States v. Google LLC, 747 F. Supp. 3d 1](https://caselaw.findlaw.com/court/us-dis-crt-dis-col/117668348.html), [Google fined 325 million euros over cookies and inbox ads](https://www.cnil.fr/en/cookies-and-advertisements-inserted-between-emails-google-fined-325-million-euros-cnil), [U.S. and Plaintiff States v. Google LLC (2023)](https://www.justice.gov/atr/case/us-and-plaintiff-states-v-google-llc-2023), [Class action over revoked free-for-life Workspace access](https://www.classaction.org/news/class-action-alleges-google-revoked-free-for-life-workspace-access)) |
| China allows data to be exported out of the country provided the exporter obtains a certification for it (Bonaventure) | Confirmed. Holds. Article 38 of China's Personal Information Protection Law gives three routes for sending personal information abroad: a security assessment organised by the Cyberspace Administration of China, CAC standard contractual clauses, or certification by an accredited third-party institution. The certification measures were released on 14 October 2025 and took effect on 1 January 2026, with certificates valid three years. Certification does not cover important data, which still requires a security assessment. ([China Releases Cross-Border Data Transfer Certification Measures](https://www.china-briefing.com/news/china-cross-border-data-transfer-certification/)) |
| Board meetings are restricted as to where they may be held, so decisions must be taken in a particular jurisdiction (Bonaventure) | Partly right. Partly holds, and the two halves behave differently. Tax residence rules do not invalidate a board meeting held abroad; they decide where the company is taxed. UK tax guidance treats where central management and control actually abides as a question of fact and says the mere fact of holding board meetings in a particular place is not decisive. England's model articles say expressly that it is irrelevant where any director is, so any restriction turns on the jurisdiction and the company's own articles. ([INTM120210 - Company residence](https://www.gov.uk/hmrc-internal-manuals/international-manual/intm120210), [Model articles for private companies, Schedule 3](https://www.legislation.gov.uk/uksi/2008/3229/schedule/3/made)) |
| ElevenLabs renders the same script in other languages automatically, with the right pronunciation, so nothing has to be re-recorded per market (jdg-cr02 DXB Office, unconfirmed) | Partly right. Partly holds. The vendor's documentation describes multilingual models that speak many languages from a single voice with no per-language recording: Multilingual v2 covers 29 languages, Flash v2.5 covers 32, and Eleven v4 90-plus. But the text must already be translated, since the model renders what it is given, and the same docs advise picking a voice whose accent matches the target language for the most natural result. ([Text to speech capabilities](https://elevenlabs.io/docs/capabilities/text-to-speech)) |

### Open questions researched

| Question | Finding |
|---|---|
| It is unknown whether a UAE-based company may lawfully run a cloud service in Singapore that holds its UAE employees' data? (jdg-cr02 DXB Office, unconfirmed) | Partly answered. Yes in principle, on conditions that turn on the data type. The UAE Personal Data Protection Law (Decree-Law 45/2021) allows personal data outside the State where the UAE Data Office accepts the destination's regime (Article 22), or else under a contract binding the recipient to equivalent safeguards or express consent (Article 23). But health data for UAE health services may not be held abroad without a health authority decision, and banking data and free-zone entities sit outside the PDPL. ([Federal Decree-Law No. 45 of 2021, Articles 2, 22 and 23](http://protection-data.ae/wp-content/uploads/2023/10/federal-decret-law-45-uae.pdf), [New UAE Law Regulates Healthcare Data](https://www.lw.com/en/insights/2019/06/new-uae-law-regulates-healthcare-data)) |

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M5AGA2TQZBAS3RQ04AJ1NMDV).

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
- [[ffmpeg]] — final render to MPEG, partial re-renders and subtitling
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

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.74
- Rationale: The digest is thorough (full transcript read, confirmed by spot-checking every garbled-name quote against the raw transcript) and the people binding is correctly conservative: no owner, decider, or position was ever bound to the shared jdg-cr02 DXB Office room account despite it carrying at least two voices (one speaks of Michael in the third person, Bonaventure addresses one voice directly as Michael and separately as Mike, one voice says 'Jad and I'); 5 of 6 action items and 3 of 6 decisions are correctly left owner-unbound or decided_by-empty. The meeting date (2026-10-27, a Tuesday) is correct and consistent in frontmatter, and I found no case where 'Nas', 'Andre', the 'Jono/John/Jonas' infrastructure owner, 'the drop one', 'SSify'/'SSFI', or 'Mocks' were quietly promoted to a person/vendor slug. Revise is needed for three reasons: (1) this meeting was captured by two simultaneous Fireflies recordings of the same 102-minute conversation (the room system, and a parallel phone recording filed separately as 2026-10-27-ceo-prime-radiant-hosting-ip-review, recorded_at 15 minutes later and fully nested inside this meeting's window), and the two independent parser/applier passes already created duplicate decision and question pages for the same statements; (2) a residual date-bucket defect survives from the orchestrator's original wrong meeting date (2026-10-26): the lone item under '## By Wed 28 Oct' is inline-dated 'Due Tue 27 Oct', i.e. the meeting day itself, not the section's bucket day; (3) this meeting's 'Jono' and 'Peter' references correctly link only to the generic stub pages, but both names remain fragmented across many unmerged candidate pages vault-wide, a known issue already flagged (and still unresolved) by the prior QA pass on the sibling meeting.
- Transcript coverage: full
- Recommended knowledge updates:
  - enrich_existing: lessons/source-of-truth-versus-derivative-wiki-layer (0.5)
- Review required:
  - ambiguous_source: people/jono.md - This meeting's infrastructure owner is heard only as 'Jono' (25:43, 27:21, 67:52), 'John' (32:57, 33:46, 55:00, 60:48, 61:41, 65:55), and 'Jonas' (22:37, 33:39) — never a surname. The meeting correctly links only the generic people/jono.md stub, not a named candidate, which is the right call. But the vault already holds at least four unmerged candidate pages for what looks like one person — people/jono.md (empty stub), people/jono-austin.md (filled, person_status external, CTO, updated today with sources including the sibling 2026-10-27 meeting), people/jon-austin.md (title 'Jona', person_status internal), and people/jon-a.md (title 'jona@janusd.com', person_status internal) — plus people/john-austin.md referenced by the prior QA pass. This is the same unresolved fragmentation the 2026-10-27-ceo-prime-radiant-hosting-ip-review QA pass already flagged as person_merge/ambiguous_source; it is still unmerged and this meeting's action items (latency check, cross-region hosting) depend on the same unresolved identity. Do not bind this meeting's Jono/John/Jonas references to any one of them.
  - ambiguous_source: people/peter.md - This meeting's action item 'Ask legal whether UAE staff data may sit in AWS Singapore' depends on 'Peter' by first name only (evidence_quote: 'jdg-cr02 DXB Office: I guess I'll have to ask legal' / 'Peter and.' at 29:46). The meeting correctly links only the generic people/peter.md stub. The vault already holds at least five other candidate pages describing an external, Malaysia-based legal counsel named Peter under different guessed surnames (peter-legal-counsel.md, peter-lawyer.md, peter-sawat.md, peter-swire.md) plus a distinct Mubadala-affiliated peter-sawaqed.md — the same fragmentation already flagged, unresolved, by the sibling meeting's QA pass. Do not bind this meeting's 'Peter' to any single one of them.
  - topic_merge: decisions/build-and-transfer-not-maintain.md and decisions/build-and-transfer-operating-model.md - Duplicate decision pages from the two overlapping Fireflies recordings of this same 2026-10-27 meeting (see duplicate_checks). A curator should pick one canonical page, merge sources, and redirect or archive the other.
  - topic_merge: questions/should-prime-radiant-be-mirrored-and-synchronised-across-every-market-or.md and questions/should-prime-radiant-be-mirrored-in-every-market-or-federated-per-market.md - Duplicate open-question pages from the two overlapping Fireflies recordings of this same 2026-10-27 meeting (see duplicate_checks). Both are raised_by bonaventure-wong and unresolved; merging avoids the answer being recorded on only one of the two pages later.
  - other: sources/meetings/2026-10-27-ai-native-ceo.md#By Wed 28 Oct - The only item filed under the '## By Wed 28 Oct' heading ('Send Bonaventure the highlights of the Emma handover call') is inline-dated 'Due Tue 27 Oct' — the meeting day itself, which also matches the digest JSON's own due field (2026-10-27) and the substance (highlights sent same day after the 3pm Emma call). This looks like a leftover artifact from the orchestrator's originally wrong meeting date (2026-10-26): the 'next day' bucket math was recalculated to Wed 28 Oct after the date fix, but the item's own inline due date was not recalculated to match. A curator should either move this item under a 'By Tue 27 Oct' / same-day heading or confirm the due date should actually be the 28th.
