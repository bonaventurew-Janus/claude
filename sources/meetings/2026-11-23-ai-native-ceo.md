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
meeting_qa_score: 0.8
meeting_qa_blocked_count: 5
meeting_qa_blocked_on: "ambiguous_source, person_merge, topic_merge"
meeting_qa_at: 2026-11-24T13:22:25Z
fact_checked_at: 2026-11-24
fact_checked_claims: 7
reparse_requested: people-labels
digest_body_sha: 25f165a6870dc86d
related: [prime-radiant, claude, chatgpt]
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

Claims from the meeting, checked against primary sources on 24 Nov 2026.

| Claim | Finding |
|---|---|
| Running the LLM harness and the knowledge vault on the same device performs much better than splitting them across a network connection (Bonaventure) | Unverified. No reliable source settles this. The material found says per-call transport overhead (local vs remote) is small next to model inference time and the tool's own work, so a 'substantially better' result is not supported in general; it may matter for very chatty or latency-sensitive loops. |
| OpenAI now lets users connect their ChatGPT subscription to third-party applications, so those apps use less API token spend (Jehad) | Partly right. OpenAI's help page says users on Go, Plus, Pro or Business plans can use their ChatGPT plan for AI requests in participating apps, without an OpenAI API key. It only applies to apps that opted in, requests count against plan limits (with per-app caps), and Business needs admin permission. Still true as of 2026-11-24. ([Using your ChatGPT plan in other apps and sites](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites)) |
| OpenRouter lets an application route each request to a different model provider (Claude, OpenAI, DeepSeek) invisibly to the user (Bonaventure) | Confirmed. OpenRouter's quickstart says it gives access to hundreds of models through a single API endpoint, and its examples use Anthropic and OpenAI models. DeepSeek is not named on the pages read, so that example was not confirmed directly. ([OpenRouter Quickstart](https://openrouter.ai/docs/quickstart), [Models](https://openrouter.ai/models)) |
| Claude connects to a remote MCP server the same way it connects to an email account, but an MCP connection may not reproduce everything Claude can do with full local drive access (Bonaventure) | Confirmed. Claude supports custom connectors that point at remote MCP servers, on Free (one connector), Pro, Max, Team and Enterprise plans. The server must be publicly reachable over HTTPS, and the page does not compare these with built-in connectors such as email. ([Get started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)) |
| Large multinationals rarely allow staff to use web-based tools unless the provider is already on their pre-approved list, and they standardise on platforms such as Teams (Jehad) | Unverified. No source opened settles how general this is. Security guidance describes approved-vendor lists enforced by tools such as CASB or DNS filtering, but also notes lists often cover only part of real SaaS use and that many employees use unapproved apps anyway. |
| Current LLMs are solving the most advanced mathematics problems, which nobody expected six months earlier (Michael Bruck [voice 1 of 2, shared name, unverified], unconfirmed) | Unverified. Epoch AI runs a benchmark of research-level maths problems (FrontierMath Tier 4, 43 problems after its 2026-06-12 revision), but the page I opened showed no model scores. Press and aggregator claims of very high scores could not be confirmed against Epoch's own leaderboard. ([FrontierMath Tier 4 (v2)](https://epoch.ai/benchmarks/frontiermath-tier-4/)) |
| Companies typically pay around 10,000 US dollars to a headhunter for a hire (Michael Bruck [voice 2 of 2, shared name, unverified], unconfirmed) | Partly right. Headhunter fees are a percentage of the hire's first-year salary, not a flat sum. The most common direct-hire fee is 20% (midrange 20-25% for direct-hire firms), so about $10,000 applies only to a roughly $50,000 salary; higher salaries cost more. The survey is from 2021 data. ([Benchmarks: How much do staffing firms typically charge for direct hire?](https://www.staffingindustry.com/editorial/cws-30-contingent-workforce-strategies/benchmarks-how-much-do-staffing-firms-typically)) |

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
