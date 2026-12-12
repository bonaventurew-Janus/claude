---
type: source
source_type: meeting
title: "AI Native CEO: Cloud Prime Radiant — 23 Nov 2026"
slug: 2026-11-23-ai-native-ceo
created: 2026-11-23
recorded_at: "2026-11-23T11:00:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jehad-altoutou, michael-bruck, unidentified-nazarruddinsp]
duration_min: 59
fireflies_id: 01M7GTQMCARN4ZM9VPTGGCNYCR
fireflies_url: "https://app.fireflies.ai/view/01M7GTQMCARN4ZM9VPTGGCNYCR"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-23T13:13:05Z"
parser_version: 6
page_layout: 5
summary: "Prime Radiant moves to the cloud first, and people keep reaching it through the tools they already use (Claude, ChatGPT and other harnesses over MCP); a Janus-built web app, desktop or mobile app and richer UI are pushed to a second phase"
topics: [prime-radiant-cloud-migration, access-channels-mcp-web-slack, local-data-security, llm-token-cost-model, building-data-decoupling, physics-vs-knowledge-data, citizen-developer-prototypes, janus-digital-platform]
decisions: [cloud-prime-radiant-v1-scope, no-prime-radiant-knowledge-on-laptops, prime-radiant-add-on-to-building-platform]
action_items_count: 1
confidence_overall: medium
original_title: AI Native - CEO
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [unidentified-nazarruddinsp]
merged_speaker_ids: [Michael Bruck]
people_binding_sha: bfbeac384b4401c7
meeting_qa_version: 1
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.78
meeting_qa_blocked_count: 5
meeting_qa_blocked_on: "ambiguous_source, person_merge, topic_merge"
meeting_qa_at: 2026-11-25T08:20:34Z
fact_checked_at: 2026-11-25
fact_checked_claims: 48
reparse_requested: people-labels
related: [prime-radiant, claude, chatgpt, ai-native]
digest_body_sha: 25f165a6870dc86d
---

# AI Native CEO: Cloud Prime Radiant — 23 Nov 2026

**Source:** Fireflies recording, 59 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[jehad-altoutou|Jehad Altoutou]], [[michael-bruck|Michael Bruck]] and Unidentified speaker (unconfirmed). Not yet confirmed: Unidentified speaker. Written by janus-brain from the transcript.

## Summary

Prime Radiant moves to the cloud first, and people keep reaching it through the tools they already use (Claude, ChatGPT and other harnesses over MCP); a Janus-built web app, desktop or mobile app and richer UI are pushed to a second phase. Company knowledge will not be stored on local laptops in version 1; segregated local storage for clients that want it is a version 2 or 3 feature. The next step is getting the cloud Prime Radiant syncing and ready for the Singapore team, then the UK team.

The second half turned to the building side: decoupling building data from the platform (renamed from Neos to the Janus Digital Platform), architecting a building-level Prime Radiant that captures decisions and strategy rather than BIM or raw sensor data, testing it internally on Keppel, and treating Prime Radiant as a paid add-on to the platform rather than a replacement. Still open: whether users bring their own Claude or ChatGPT subscriptions or share a pooled API budget, how much local-Claude capability can be reproduced over MCP, and how Prime Radiant should learn from physics-based building data. Speaker labels are unreliable in the second half, where two voices share the name Michael Bruck.

## Decisions and directions

- **Move Prime Radiant to the cloud first and reach it through existing harnesses.** Version 1 puts Prime Radiant on the cloud, syncing, and reachable through Claude, ChatGPT and other tools over MCP; a Janus web app, desktop app, mobile app and richer UI move to a second phase. Not fully settled: bonaventure still wants all three access paths built and user-tested, and no benchmark of the split architecture exists yet. See [[cloud-prime-radiant-v1-scope]].
- **Do not store Prime Radiant knowledge on local laptops in version 1.** The vault lives only in the cloud server; segregated local storage for clients who want it is deferred to version 2 or 3. See [[no-prime-radiant-knowledge-on-laptops]].
- **Prime Radiant is an add-on to the building platform, not a replacement.** The Janus Digital Platform must work on its own; Prime Radiant boosts it with decisions and strategy and is sold as a paid add-on. Not fully settled: stated by the two merged Michael Bruck voices, so who closed it is unverified; the boundary between platform and Prime Radiant agent was still unclear to one speaker. See [[prime-radiant-add-on-to-building-platform]].

## Action items

### This week

- [ ] **Integrate Matthew's recruiter prototype into Accessify.** Owner: Naz (not certain).
  - Why: Matthew built a working recruiter app with Claude and Apps Script from his recruiter experience; engineering takes it over to make it robust and secure.
  - Definition of done: The recruiter prototype is integrated into Accessify and hardened.
  - Depends / related: Depends on Matthew's prototype; related to Accessify.
  - Owner reasoning: Stated as a plan by an unverified merged voice; Naz is a first name only (attendee email nazarruddinsp@janusd.com) and the product name was heard as 'Senseify'/'Ssify'.
  - Parent task: Accessify
  - Related existing tasks: Accessify
  - Search terms: Accessify, recruiter app, Apps Script, Matthew, Naz
  - Evidence: Now NAS is going to integrate it into a Senseify.
- **Get Prime Radiant on the cloud and syncing.** Reachable through Claude and other tools for everyone. Owner: the team. Raised by [[jehad-altoutou|Jehad Altoutou]].
- **Ready cloud Prime Radiant for the Singapore team.** Then the UK team. Owner: the team. Raised by [[jehad-altoutou|Jehad Altoutou]].
- **Raise transcript accuracy in Prime Radiant.** Work already under way. Owner: the team. Raised by [[jehad-altoutou|Jehad Altoutou]].

### Longer horizon

- **User-test three access paths across the company.** Claude over MCP, a Slack channel and a Janus web app. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: weeks.
- **Later Prime Radiant clients.** Desktop app, mobile app and possibly a CLI for engineering. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Decouple building data from the platform.** Hold it separately and architect the segregation. Owner: [[jehad-altoutou|Jehad Altoutou]]. Horizon: weeks.
- **Building-level Prime Radiant tested internally on Keppel.** Capturing decisions and strategy, not BIM. Horizon: quarter.
- **Bring the building product to life in 12 months.** About 22 buildings, with funding and people. Horizon: year.
- **Capture every vendor equipment manual into Prime Radiant.** Point a phone, get instructions.
- **Prime Radiant as the employees' platform.** Surfacing internal roles people are suited for.
- **Commercialise Prime Radiant after the internal test bed.** The internal rollout is the foundation. Owner: [[jehad-altoutou|Jehad Altoutou]].

## Findings

- **Split architecture is untested.** No benchmark of a cloud vault versus the current same-device setup exists. (Bonaventure Wong)
- **Hidden local directories do not protect the vault.** Anyone technically capable can still reach the files. (Bonaventure Wong)
- **The platform holds no copy of building data.** It streams from the edge computer. (not certain)
- **Platform renamed.** Neos is now the Janus Digital Platform, covering DTX. (not certain)
- **Knowledge and physics data are two modalities.** Prime Radiant handles only knowledge today. (not certain)
- **Anomalies were explained by humans, not the physics model.** Rosa found an open window behind a hot room. (not certain)
- **Rosa holds Keppel's equipment manuals.** Including equipment not yet installed. (not certain)
- **Domain experts are prototyping their own tools.** Matthew built a recruiter app with Claude and Apps Script. (not certain)

## Open questions

- Should cloud Prime Radiant users bring their own Claude or ChatGPT subscriptions, or share a pooled company API budget? (Bonaventure Wong)
- How much of what Claude can do with local drive access can be reproduced when Prime Radiant is reached over MCP? (Bonaventure Wong)
- How should Prime Radiant learn from physics-based building data such as energy, temperature and pressure readings?

## Context

- **Access to cloud Prime Radiant.** Version 1 is the cloud vault reached through existing harnesses over MCP; the web app, desktop app and mobile app wait for phase two. This replaces the earlier lean toward a self-contained web app.
- **Local data.** No Prime Radiant knowledge on laptops in version 1; client-requested local segregation is deferred to version 2 or 3.
- **LLM cost model.** Not settled between per-user subscriptions and a pooled company API budget; a combination is expected and needs testing.
- **Building data.** Decouple it from the platform and architect a building-level Prime Radiant that captures decisions and strategy, tested internally on Keppel first.
- **Prime Radiant versus the platform.** Prime Radiant is an add-on that boosts the platform, which still works without it.
- **Physics data.** How Prime Radiant learns from energy and sensor data stays open; one view relies on fast LLM progress, the other on funded people over 12 months.
- **How should staff reach the cloud Prime Radiant in version 1?**
  - Bonaventure Wong: Leaned toward a self-contained web app with its own harness in the cloud: more secure, more stable, able to route to the right model through OpenRouter, and a better surface for curation, statistics and graph views. Wanted all three paths (Claude, Slack, web app) built and user-tested, but accepted a cloud version first. (03:18, 08:10, 10:41, 16:00, 19:19, 25:44)
  - Jehad Altoutou: Argued user behaviour is sticky, so people should keep using Claude and other tools they know; asked for benchmarks before choosing, warned that large multinationals will not adopt an unapproved web page, and said version 1 should use what exists today and only add the cloud connection. (04:22, 13:31, 14:50, 22:07, 24:42, 26:35)
  - Agreed: Cloud first, reached through existing Claude/ChatGPT harnesses over MCP; a self-contained web app, Slack bot and native apps are later options to test.
- **Should LLM usage come from each user's own subscription or a pooled company API budget?**
  - Michael Bruck [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Letting users connect their own ChatGPT subscription to Prime Radiant cuts the company's API token spend and clients' monthly costs. (06:00, 06:14)
  - Jehad Altoutou: Connections must be per person behind a login, so each user needs their own Claude or ChatGPT subscription, with API usage as the fallback; the more that lives in the cloud Prime Radiant, the fewer tokens are needed. (07:19, 07:37, 18:06)
  - Bonaventure Wong: A fully cloud-hosted system could use a shared pool of API tokens so not everyone needs a Claude account. (07:43, 17:33, 17:48)
  - Not settled: A combination is expected and has to be tested.
- **Can fast LLM progress carry learning from physics-based building data, or does it need a funded 12-month build?**
  - Michael Bruck [voice 1 of 2, shared name, unverified] (speaker unconfirmed): Twelve months is an eternity at the current pace; LLMs now solve advanced maths, and building physics is maths, so the knowledge and physics modalities can coexist. (35:52, 38:53, 39:34)
  - Michael Bruck [voice 2 of 2, shared name, unverified] (speaker unconfirmed): Twelve months is needed because it takes people, funding and allocation; the team should not rely on models perfecting themselves, and the approach is untested. (35:53, 40:21, 40:45)
  - Not settled: Both agreed it must be architected and tested, starting internally.

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources and the vault on 25 Nov 2026.

| Claim | Finding |
|---|---|
| Running Prime Radiant through Claude Code (a local harness) might cause some spillover of data onto the local laptop (Bonaventure) (the speaker was unsure) | Confirmed. Claude Code, a locally run AI coding tool, writes data to disk on the machine: session transcripts, pre-edit file snapshots, prompt history and caches under ~/.claude. The docs say anything passing through a tool (file contents, command output, pasted text) is written to a plaintext transcript, kept 30 days by default. ([The .claude directory](https://code.claude.com/docs/en/claude-directory), [Data usage](https://code.claude.com/docs/en/data-usage)) |
| Running everything within the cloud is more secure than running it through a local harness on laptops (Bonaventure) | Consistent with [[move-prime-radiant-off-laptops-to-aws]]. The 19 Oct 2026 decision to move Prime Radiant off laptops onto AWS cites security considerations in holding company knowledge locally, and describes the cloud version as more secure. That matches his point that spillover onto a laptop is the risk. |
| Even when Prime Radiant is reached from Claude over MCP, a lot of processing (for example search) still has to take place on the cloud side (Bonaventure) | Unverified. Not in the vault. No vault page outside this meeting describes how the processing is split between the cloud side and a Claude MCP client. I looked for a design spec or decision on search and ingestion in cloud Prime Radiant. |
| The team has not yet built or benchmarked the cloud-hosted options for Prime Radiant (Bonaventure) | Unverified. Not in the vault. No page from before the meeting records whether the cloud options were built or benchmarked. The 19 Oct decision only says the move to AWS will happen once the new engineer joins. |
| Running the LLM and the vault on the same device, as is done now on the laptop, gives very high performance (Bonaventure) | Unverified. Not in the vault. No vault page measures or compares performance of running the LLM and the vault on one device. He himself framed it as the one thing they know, not as a benchmark. |
| Right now the company already uses Claude or OpenAI as the front end to Prime Radiant, which currently sits locally on the machine (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[move-prime-radiant-off-laptops-to-aws]]. The 19 Oct 2026 decision records that Prime Radiant currently runs on individual laptops and is to be moved to AWS. That fits his statement that it sits locally today, with Claude or OpenAI as the front end. |
| OpenAI now allows users to connect their ChatGPT subscriptions to third-party applications, which can reduce API token usage (Jehad) | Partly right. OpenAI's "Sign in with ChatGPT" lets users spend their ChatGPT plan in other apps, but its docs say it is currently offered only to a select group of commercial partners via a waitlist, and it is labelled a preview with API restrictions. It is not open to any third-party app. The pages I read give no launch date. ([Sign in with ChatGPT: request a client ID](https://developers.openai.com/siwc/request-client-id), [Sign in with ChatGPT overview](https://developers.openai.com/siwc), [Preview limitations](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations)) |
| Each person has to have their own Claude or ChatGPT subscription to use a subscription-based connection, because one connection cannot be given to a whole department (Jehad) | Unverified. Not in the vault. The only page on this is an open question written from the same meeting, so it cannot confirm it. Nothing earlier settles whether a subscription connection can be shared by a department. |
| Files kept in a hidden directory on a laptop can still be accessed by a technically skilled person (Bonaventure) | Confirmed. A hidden (dot-prefixed) directory is only hidden from default listings, not protected. Claude Code's docs say its ~/.claude files are plaintext, not encrypted at rest, and that OS file permissions are the only protection, so anyone with access to the user account can read them. ([The .claude directory](https://code.claude.com/docs/en/claude-directory)) |
| A cloud-hosted Prime Radiant front end would have access to Claude agents and ChatGPT agents, so everything will work there (Bonaventure) | Unverified. Not in the vault. No vault page outside this meeting describes a cloud-hosted front end with access to Claude or ChatGPT agents, or confirms that everything done on a laptop would work there. |
| A Slack chat bot interface to Prime Radiant, which Bonaventure has used, works quite well (Bonaventure) | Not a checkable fact. This is Bonaventure's personal assessment that a Slack chat interface works well. The vault records that a containerised Slack interface to the knowledge vault was reported working read-only on 2026-07-06, but it does not record his use or any verdict on quality. |
| Claude's option to connect to GitHub exists only in Claude Code (Jehad) (the speaker was unsure) | Wrong. Claude's own help page describes a GitHub integration in the claude.ai chat and projects interface, where you pick 'Add from GitHub' and sync repository files. It is not limited to Claude Code. ([Using the GitHub integration](https://support.claude.com/en/articles/10167454-using-the-github-integration)) |
| One of the company's potential clients likes to keep certain things on his laptop (Jehad) | Unverified. Not in the vault. Only a decision page sourced solely from this meeting mentions a prospective client wanting data on his laptop, so it cannot confirm it. No other page records this client preference. |
| The more of the work that is done in the cloud Prime Radiant, the fewer tokens are used (Jehad) | Not a checkable fact. This is a view on how the company should approach the cloud setup, and it is a forecast about token use, not something a vault page can confirm. |
| Running Prime Radiant in the cloud will make integration with other systems easier because everything is cloud based (Bonaventure) (the speaker was unsure) | Not a checkable fact. He prefaced it with 'I think', and it is a prediction about future integration effort, not a recorded fact. |
| The company currently uses Obsidian as a separate app to visualise the vault's connectivity (Bonaventure) | Consistent with [[2026-10-19-townhall-prime-radiant-showcase]]. The 2026-10-19 Prime Radiant showcase page lists Obsidian as the graph viewer over the knowledge vault, shown live and used separately from Prime Radiant. It does not say whether it runs in the cloud. |
| MCP (Model Context Protocol) is getting better all the time (Bonaventure) | Confirmed. The MCP specification has had dated revisions, and the 2025-11-25 revision lists further additions over 2025-06-18, such as URL-mode elicitation, experimental tasks and OAuth client registration changes. 'Steadily improving' is a loose judgement, but the release record supports it. ([Changelog, specification 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/changelog)) |
| Onboarding to Prime Radiant currently requires installing Plaud and other tools on a laptop (Bonaventure) | Unverified. Not in the vault. The vault records that Prime Radiant has run on individual laptops (the 2026-10-19 decision to move it to AWS), but no page lists Plaud or other tools as an onboarding requirement. |
| Prime Radiant leverages Google's login and credential system (Jehad) | Unverified. Not in the vault. Jehad was talking about connecting Google's connectors to Prime Radiant. No page records Prime Radiant using Google's login and credentials; the 2026-10-27 meeting page mentions Entra single sign-on for provisioning Prime Radiant users. |
| JAZ Digital (as transcribed) is a client to which the first Prime Radiant delivery must be made, and it decides what it wants (Jehad) | Unverified. Not in the vault. No decision, project, vendor or question page mentions JAZ Digital (or a similar spelling) as a client or as the first Prime Radiant delivery. |
| Big multinationals' security makes using a web-page tool next to impossible unless the provider is one of their own pre-approved service providers (Jehad) | Unverified. No reliable source settles this. Security-vendor blogs recommend stricter approval and allowlisting for AI browser tools, but they describe recommendations, not a rule that blocks every unapproved provider at large multinationals. |
| The team is already working on improving the accuracy of the transcripts captured into Prime Radiant (Bonaventure) | Unverified. Not in the vault. No earlier page records work under way on the accuracy of transcripts captured into Prime Radiant. Searched for transcript accuracy and capture. |
| Claude's auto-join to the meeting is not working (Bonaventure) | Unverified. Not in the vault. This is a live observation about one meeting's Claude auto-join. No vault page covers it; the 2026-11-07 sync diagnostic report is about a different failure. |
| The company has an edge computer that is capturing all the building data (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Consistent with [[prime-radiant-edge-mvp-before-cloud]]. The 2026-11-09 decision refers to an edge computer already on site at the buildings. Whether it captures everything is not recorded. |
| The edge computer is also synchronised with the cloud (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page describes whether the edge computer syncs with the cloud. The speaker also corrected himself, saying it syncs only on request. |
| The cloud side does not hold a copy of the edge computer's data; it only syncs according to what is asked for (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records whether the cloud holds a copy of the edge computer's building data. An open question of 2026-10-28 only asks whether Prime Radiant could run on the edge computer. |
| The edge and the cloud used to sync with each other because there were two servers (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The speaker said the edge and cloud used to sync because there were two servers. No page I read records an earlier two-server edge/cloud sync setup or a change away from it. |
| The platform's data collection syncs through Redis (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[institutional-memory-wiki]]. The institutional-memory-wiki project page records, as of 2026-07-06, a tech-stack test answer that sensor data is stored through a Redis collection, with Kafka transport and cloud processing. That matches data collection syncing through Redis. |
| LLMs are now solving advanced mathematics problems, which nobody expected 6 months ago (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Confirmed. In July 2025 two LLM-based systems each solved 5 of 6 International Mathematical Olympiad problems (35 of 42 points), a gold-medal score, under contest conditions with no tools. Google DeepMind's result was graded and certified by the IMO. ([AI Models From Google, OpenAI Win Gold Medals in an International Math Competition](https://www.entrepreneur.com/business-news/google-deepmind-openai-ai-win-gold-at-math-competition/494914)) |
| The company has not tested whether LLMs can handle the mathematics of building physics (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records whether LLMs have been tested on building-physics mathematics. The vault describes Janus's model as physics-based rather than an LLM, which does not settle whether such a test was run. |
| Prime Radiant currently captures decisions, strategy and everything else the company has (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Consistent with [[prime-radiant]]. The Prime Radiant project page describes it as a queryable account of what a firm concluded and why, and the vault holds decision pages for that purpose. The speaker was mostly describing the planned first phase of reviewing what it captures. |
| The BIM is an application that connects to the platform, not data to be captured into Prime Radiant (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The 2026-11-24 roadmap decision keeps building data separate from the client platform, but no page says the BIM is an application that connects to the platform rather than data to capture. |
| Michael and Jehad have been talking to Rosa to see what data is available to learn from (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page records Michael and Jehad talking to Rosa about what data is available to learn from. Pages only mention Rosa Wu in other contexts. |
| The basic platform can still be used without Prime Radiant (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The only page saying the base platform works without Prime Radiant draws solely on this meeting, so it cannot confirm it. No other page settles this. |
| Prime Radiant is sold as an add-on to the platform (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. Earlier pages cover a different add-on: the 2026-10-07 decision positions Prime Radiant as an add-on to Claude and Gemini, and the 2026-11-05 decision splits the stack into separately priced parts. The only page saying it is sold as an add-on to the building platform is written from this meeting alone. |
| Rosa showed Michael all the equipment manuals she got from Keppel, including equipment not yet installed (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page from before the meeting records Rosa showing Michael the Keppel equipment manuals, or that some of the equipment is not yet installed. Looked for Rosa, Keppel and manuals across meetings and projects. |
| The platform previously called Neos is now called the Janus Digital Platform (transcribed as 'Janice Digital Platform') (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page from before the meeting records a rename to the Janus Digital Platform. Earlier handover notes only list NEOS as the preferred candidate for a pending platform rename (against ARIA), not as a name in use. |
| The Janus Digital Platform covers DTX (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. The vault records that the MEOS name was dropped for the 'Janus platform', with a final commercial name to come from marketing. It does not say what the platform covers or that it covers DTX. |
| Hiring through an outside headhunter costs about $10,000 or so (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) (the speaker was unsure) | Partly right. Agency fees are usually a share of the hire's first-year salary, typically 15-25% for contingency and 25-40% for retained search, so about $10,000 fits a salary of roughly $40,000-$65,000. Flat fees range from $5,000 to $30,000, and the page says there is no single average fee. ([Recruitment fees](https://www.aihr.com/hr-glossary/recruitment-fees/)) |
| At Intel, an employee whose job went away went into a redeployment pool and had a month or two to find another role internally (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. No reliable source I could open confirms a one-to-two-month internal redeployment window. Only a career-advice blog mentions a "pay in lieu of redeployment" severance item, so the exact period stays unconfirmed; the company's severance plan documents or a WARN notice would settle it. |
| Matthew built an app using Claude together with Google Apps Script (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No earlier page records Matthew building a recruiter app with Claude and Apps Script. The 2026-08-24 question page describes a different thing: Matthew and Jehad coupling two Assessify-based search engines. |
| Naz is going to integrate Matthew's app into Assessify (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. No page from before the meeting records a plan for Naz to integrate Matthew's prototype into Assessify. The only mention is in this meeting's own write-up. |
| Michael built a working email tracker in about 20 minutes by asking an AI to build it (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Not in the vault. This is a personal anecdote about building an email tracker in about 20 minutes to deal with Blueground. No vault page records it. |
| The company's toolkit and AI registry already contain tools, not only full applications (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[ai-registry]]. The AI Registry project page describes the registry as the system of record for AI tools in use, with a dedicated board for tools (53 tools/issues as of 2026-04-06) kept separate from the projects board. That fits the registry holding tools, not only full applications. |
| Hyperframes is the animation tool in the company's video-creation toolkit, alongside ElevenLabs (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Consistent with [[2026-10-27-ai-native-ceo]], [[hyperframes]]. The 2026-10-27 meeting page describes Hyperframes as an animation and preview tool Claude drives, alongside ElevenLabs and FFmpeg, in the video pipeline. The Hyperframes vendor page is still an empty stub. |

### Open questions researched

| Question | Finding |
|---|---|
| Open question: when a group of two or three people share one connection to an AI assistant subscription, whose account is used? (Bonaventure) | Partly answered. OpenAI's docs say sign-in lets a user spend their own ChatGPT plan in an app, so the account used is whichever one signed in. The pages I read do not address several people sharing one connection, so for a shared setup it depends on which account authorised it, and plan terms may restrict sharing. ([Sign in with ChatGPT overview](https://developers.openai.com/siwc)) |
| Open question: how much of what Claude does with full access to a local drive can be replicated through an MCP connection? (Bonaventure) (the speaker was unsure) | Partly answered. The reference filesystem MCP server covers much file work: read, write, edit, move, copy, list and search by file name, with a read-only mode. It is confined to directories named at launch, cannot search file contents, and has no command-execution tool. How much that equals full drive access depends on the task and the server used. ([Filesystem MCP Server README](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)) |
| Open question: whether Prime Radiant technically and practically contains everything it is meant to capture? (Jehad) (the speaker was unsure) | Unverified. No vault page assesses whether Prime Radiant technically captures everything it is meant to; the speaker said himself he was unsure. |

## Topics

- prime-radiant-cloud-migration
- access-channels-mcp-web-slack
- local-data-security
- llm-token-cost-model
- building-data-decoupling
- physics-vs-knowledge-data
- citizen-developer-prototypes
- janus-digital-platform

## Related

- Project: [[prime-radiant]] — primary subject: moving it to the cloud and a building branch
- Project: [[ai-registry]] — toolkit of building blocks such as ElevenLabs and Hyperframes
- Project: [[accessify]] — Naz integrating Matthew's recruiter app (name heard as Senseify/Ssify)
- Vendor: [[keppel]] — building Prime Radiant to be tested on Keppel; Rosa holds Keppel manuals
- Vendor: [[openrouter]] — proposed model routing for a web app
- Vendor: [[openai]] — subscription connection to reduce API usage
- Concept candidate: Janus Digital Platform — new name for the Neos building platform

## Tool mentions

- [[claude]] — current front-end harness for Prime Radiant, kept for v1 over MCP
- [[chatgpt]] — alternative harness; user subscriptions could reduce API spend
- [[openai]] — now lets users connect subscriptions to third-party apps
- [[openrouter]] — proposed model router for a Janus web app
- [[slack]] — mobile access path via a Slack bot or channel
- [[obsidian]] — current graph view, could be replaced by a built-in view
- [[elevenlabs]] — AI registry building block for video work; future connection
- [[hyperframes]] — AI registry animation building block

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Michael Bruck: Fireflies gives this name to more than one voice; currently `michael-bruck`. Fireflies label matches the page; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.
- A speaker: not identified. Email nazarruddinsp@janusd.com is on no person page.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M7GTQMCARN4ZM9VPTGGCNYCR).
