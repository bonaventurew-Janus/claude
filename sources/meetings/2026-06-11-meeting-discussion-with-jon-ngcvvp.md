---
type: source
source_type: meeting
title: AI-Native Architecture Intro with Jono Austin — 11 Jun 2026
slug: 2026-06-11-meeting-discussion-with-jon-ngcvvp
created: 2026-06-11
recorded_at: "2026-06-11T06:50:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jdg-cr02, jono-austin]
duration_min: 72
fireflies_id: 01KTTQ3BMPBDZD60A1AZNGCVVP
fireflies_url: "https://app.fireflies.ai/view/01KTTQ3BMPBDZD60A1AZNGCVVP"
audience: department
departments: [ai-office, marketing, office-of-ceo]
dept_scope: [ai-office, marketing, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:01Z"
parser_version: 6
page_layout: 2
summary: "Bonaventure Wong introduced jdg-cr02@janusd.com (AI Office, Dubai) to Jono Austin, an Australia-based technologist and ex-AWS principal architect, to open a standing advisory line on Janus's AI-native build-out; Bonaventure framed the commercial thesis as getting large institutions' data in order fr"
topics: [institutional-memory, llm-wiki, agent-harnesses, build-vs-buy, crm-selection, cloud-infrastructure, ai-security, global-expansion]
decisions: [markdown-llm-wiki-over-rag-for-institutional-memory, guard-non-technical-access-behind-containerized-agent, claude-generated-html-decks-replace-powerpoint, reject-salesforce-for-marketing-crm]
action_items_count: 6
confidence_overall: high
original_title: Meeting/Discussion with Jon
related: [2026-06-11-meeting-discussion-with-jon, ai-native]
people_review: clear
speaker_resolution: labelled
people_binding_sha: da191995ff515269
digest_body_sha: 6f8ecbe59fe16cf9
---

# AI-Native Architecture Intro with Jono Austin — 11 Jun 2026

**Source:** Fireflies recording, 72 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[jdg-cr02|jdg-cr02 DXB Office]] and [[jono-austin|Jono Austin]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong introduced jdg-cr02@janusd.com (AI Office, Dubai) to Jono Austin, an Australia-based technologist and ex-AWS principal architect, to open a standing advisory line on Janus's AI-native build-out; Bonaventure framed the commercial thesis as getting large institutions' data in order from operating level up to IC and board level, then selling AI agents as a service outward into marketing, HR, certification and training. Michael walked through the institutional-memory system he and one engineer have built: Fireflies transcripts and Linear project data ingested into a markdown LLM wiki with front matter, an index, a CLAUDE.md rulebook, link linting and grep-based progressive discovery, chosen deliberately over RAG because it distils continuously instead of re-searching a vector store, and shared between laptops by pushing and pulling a GitHub repo. He was explicit that it is a functional proof of concept and not production: it runs on each person's device, Git locks under concurrent use, a non-technical user has already broken it, and support means going into people's laptops, so the direction is cloud containers plus a guarded front end (Nanobot in Docker with Slack as the UI) rather than putting non-technical staff in front of Claude Cowork, for which Open Claw was judged too dangerous. Jono recommended Hermes as a provider-agnostic agent abstraction with built-in guardrails and Michael committed to evaluating it; Jono also supplied market evidence, that a top-four Australian bank is spending roughly USD 250-280M a year on Claude while gating non-technical staff through Microsoft Teams, and that the same bank surfaced about 9,000 vulnerabilities when it got temporary Mythos access. Both concluded the build-versus-buy needle has swung hard to build for internal tools since Opus 4.5 and again with Fable, which matches Janus's own CRM exercise where Salesforce and HubSpot were rejected and open-source Twenty (code reviewed and rated good by Jehad Altoutou) plus Attio are the shortlist with the Attio demo still pending. Left unresolved: the coordination layer between individual, department and company-level memory; how satellite offices across 10-20 countries stay attached to a deliberately thin knowledge base; multi-cloud architecture for data-sovereignty markets with no AWS presence; and Twenty versus Attio. Jono also offered to review the regional website plan, recommending agent-generated static HTML on Cloudflare Workers over traditional CMS platforms.

## Decisions and directions

- **Institutional memory is built as a markdown LLM wiki, not RAG.** Janus's institutional memory runs as a git-synced markdown wiki with front matter, an index, a CLAUDE.md rulebook and grep-based progressive discovery, rather than a RAG or vector-search stack. See [[markdown-llm-wiki-over-rag-for-institutional-memory]].
- **Non-technical staff reach the memory system through a guarded agent, not Claude Cowork.** Non-technical staff will not be put directly in front of Claude Cowork; access goes through a containerised agent front end with Slack as the UI, and Open Claw was ruled out as too dangerous for that role. Not fully settled. See [[guard-non-technical-access-behind-containerized-agent]].
- **Presentations are generated as HTML by Claude and printed to PDF.** Janus presentations are produced by a Claude skill that writes styled HTML which is printed to PDF, instead of generating PowerPoint files. Not fully settled. See [[claude-generated-html-decks-replace-powerpoint]].
- **Salesforce and HubSpot ruled out for the marketing CRM.** Salesforce and HubSpot are out of the marketing CRM selection, leaving open-source Twenty and Attio as the shortlist. See [[reject-salesforce-for-marketing-crm]].

## This week

- [ ] **Evaluate Hermes as the agent abstraction layer over the Claude Agent SDK.** Hermes abstracts above provider-specific APIs so one agent layer can sit over markdown, RAG and SQL sources, and it ships guardrails and handles user preferences and environmental constraints. Jono rates it a more enterprise-grade design than Open Claw, and it reduces harness lock-in at a point where Michael argues the models themselves are commoditising. Owner: [[jdg-cr02|jdg-cr02 DXB Office]] (not certain).
- [ ] **Stand up the Nanobot Slack front end for non-technical access to the memory system.** A non-technical user has already broken the system by working against it directly, and Open Claw was judged too dangerous as a front end. Nanobot runs in a container with limited access and can be pointed at different backend groups, so the memory system, finance systems and other backends stay separated. Owner: [[jdg-cr02|jdg-cr02 DXB Office]] (not certain).
- [ ] **Send Jono Austin the regional website requirements for architecture review.** Janus needs a global site plus genuine local presences (Singapore named) where the IP address resolves locally, not just localised content, and content has to be easy to change. Existing CMS options were dismissed as dinosaurs. Jono has had 100% success deploying Cloudflare Workers on free tier and got an agent-built multilingual site to number one in Google in six weeks. Owner: [[jdg-cr02|jdg-cr02 DXB Office]] (not certain).
- [ ] **Recruit a full-stack / platform engineer for the AI Office.** The AI Office is a team of two and the current engineer builds entirely by vibe-coding without infrastructure depth, which is exactly where Claude is weakest. Jono's view is that DevOps, SRE and platform engineering have collapsed into one role that stays human-dependent for the next decade, so productionising the memory system, Hermes and multi-cloud needs a hire rather than more model capacity. Owner: [[jdg-cr02|jdg-cr02 DXB Office]] (not certain).
- [ ] **Run the Attio demo and close out the Twenty vs Attio CRM choice.** Salesforce and HubSpot are out, so the choice is Twenty versus Attio. Both can run headless as well as with a GUI, which is what lets agents drive the CRM while humans keep an interface, and the CRM is a system of record the memory layer has to integrate with. Jehad has already reviewed Twenty's repository and rates the code good, and Janus has spoken to one of Twenty's co-founders. Owner: [[jdg-cr02|jdg-cr02 DXB Office]] (not certain).
- [ ] **Fix Git lock contention in the shared vault sync.** Every user holds a local copy synced by pushing and pulling GitHub, and the locking is the stated reason the system is not yet ready for global usage. Jono's suggested pattern is work trees plus automation that merges when appropriate, with a layer above that surfaces genuinely conflicting opinions for human arbitration. Owner: [[jdg-cr02|jdg-cr02 DXB Office]] (not certain).
- **Jono will do a deep dive into Fable and feed back what it changes for this class of tooling.** Owner: [[jono-austin|Jono Austin]].
- **Keep testing alternative models and harnesses against the markdown vault.** GPT-5 in place of Claude, and Gemini via Antigravity using an AGENTS.md copy of CLAUDE.md - to keep the system genuinely model-agnostic. Owner: [[jdg-cr02|jdg-cr02 DXB Office]].
- Keep the technical conversation running directly between Michael and Jono rather than routing through Bonaventure, since they will be working closely on deploying this. Owner: not confirmed.

## Longer horizon

- Scale Janus to 10 country offices by the end of 2026 and roughly 20 thereafter, with the open problem being how thin satellite offices stay connected to the central knowledge base. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- Sell AI agents as a service outward from the financial, IC and board data engagement into marketing, HR, certification, training and education, using Janus's own internal build-out as the proof story. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- Move the institutional memory system off individual laptops into cloud containers so it stops being an on-device support burden. Owner: [[jdg-cr02|jdg-cr02 DXB Office]]. Horizon: quarter.
- Industrialise the memory system far enough to commercialise it as a product once the functionality is robust. Owner: [[jdg-cr02|jdg-cr02 DXB Office]].
- **Build the memory system as a three-tier hierarchy.** Individual, department and company-wide - with on-device inference at the individual layer and department vaults rolling up into a coordination layer that does not yet exist. Owner: [[jdg-cr02|jdg-cr02 DXB Office]]. Horizon: quarter.
- Architect for multi-cloud from the start because target markets may impose data-sovereignty rules and have no AWS presence, a trade-off Jono says needs a human architect rather than an LLM. Owner: [[jdg-cr02|jdg-cr02 DXB Office]].
- Run a global website plus genuine local market presences with locally resolving IP addresses and market-specific content, updated by agents pushing static HTML rather than through a traditional CMS. Owner: [[jdg-cr02|jdg-cr02 DXB Office]]. Horizon: quarter.

## Context

- A top-four Australian bank has rolled Claude out across the whole organisation at roughly USD 250-280M of trailing twelve-month spend, gating non-technical staff through Microsoft Teams while anyone in tech gets unfettered access. (Jono Austin)
- The same bank was given temporary Mythos access, ran it across its internal and external estate and surfaced about 9,000 vulnerabilities, which sent the organisation into a panic with no triage of how many are real. (Jono Austin, not certain)
- **AI-chained exploit discovery depends on source-code access.** From a black-box external position the same tooling cannot reproduce it, which is what still protects enterprises with a maintained perimeter. (Jono Austin, not certain)
- Claude is strong at application and document work but fails at cloud infrastructure provisioning - Janus could not get it to stand up cloud instances, CloudFront and Vercel - while Cloudflare Workers deployments have worked every time for Jono and Terraform generation works but needed a human team to clean up. (jdg-cr02 DXB Office)
- Both sides concluded the build-versus-buy needle has swung hard to build for internal tools, with Opus 4.5 in December and Fable this week as the step changes, so the move is to extend an open-source product rather than buy an enterprise suite. (Jono Austin)
- **Progressive discovery over a markdown wiki.** Front matter, an index, a CLAUDE.md rulebook, link linting and plain grep - retrieves the right context across several thousand files where RAG's vector search does not. (jdg-cr02 DXB Office)
- **Because the vault is plain markdown, the same system runs against different models.** Claude, GPT-5, and Gemini via Antigravity using an AGENTS.md copy of CLAUDE.md - which puts the lock-in in the harness rather than the model. (jdg-cr02 DXB Office)
- An in-house Claude skill that writes styled HTML decks, prints them to PDF and embeds images as SVG has cut the CMO's deck production from a day or two to about an hour. (jdg-cr02 DXB Office, not certain)
- Twenty CRM is fully open source, built by French founders who previously sold a company to Airbnb, and Jehad Altoutou has reviewed the repository and rates the code good; Janus has also spoken to one of the co-founders. (jdg-cr02 DXB Office)
- Temporal, the durable workflow engine forked out of Uber's Cadence, has been valued at USD 5.5bn on the back of hosted customers - Jono's example of the commercial open-source model working. (Jono Austin, not certain)
- **Blocked.** The memory system cannot be rolled out beyond the current small group because it runs on each person's device and the shared Git sync locks under concurrent use, so support means going into people's laptops. Blocks [[institutional-memory-wiki]]. Owner: [[jdg-cr02|jdg-cr02 DXB Office]].

## Open questions

- What is the coordination layer that connects department-level memory vaults up to a company and CEO-level view? (jdg-cr02 DXB Office)
- How do satellite offices across 10-20 countries stay connected to a deliberately thin central knowledge base? (Bonaventure Wong)
- How does Janus meet data-sovereignty requirements in target markets where AWS has no presence? (jdg-cr02 DXB Office)
- Should Janus standardise on Twenty or Attio for the CRM? (jdg-cr02 DXB Office)
- Which agent front end should sit between non-technical staff and the institutional memory system? (jdg-cr02 DXB Office)

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01KTTQ3BMPBDZD60A1AZNGCVVP).

## Related

- Project: [[institutional-memory-wiki]] — the system Michael demonstrated for most of the call
- Project: [[prime-radiant]] — the markdown vault and continual-learning loop under discussion
- Project: [[marketing-crm-selection]] — Salesforce and HubSpot rejected, Twenty and Attio shortlisted
- Project: [[janus-website-rebuild]] — Jono offered to review the global-plus-local website architecture
- Project: [[ai-native-transformation]] — Michael's mandate and the framing for the whole conversation
- Project: [[global-expansion-2026]] — Bonaventure's 10-countries-by-year-end target and the satellite-office knowledge problem
- Person: [[jehad-altoutou]] — named as the engineer who reviewed Twenty's codebase and works alongside Michael
- Vendor: [[hermes]] — recommended abstraction layer, now queued for evaluation
- Vendor: [[twenty-crm]] — leading open-source CRM candidate
- Vendor: [[attio]] — second CRM candidate, demo pending
- Vendor: [[cloudflare]] — recommended hosting platform for agent-built sites
- Vendor: [[vacuum-labs]] — Michael's alumni network being mined for the AI Office engineering hire
- Concept: [[continual-learning-llm]] — the distillation loop Michael and Jono both described as the core of the system
- Concept: [[claude-agent-sdk]] — the intended harness under a Hermes or Nanobot front end

## Related meetings

- related: [[2026-06-11-meeting-discussion-with-jon]] — the same 2026-06-11 Bonaventure / Michael / Jono session is already ingested from a different Fireflies recording (id 01KTK75758K6MQQ42NZ6NE3F18, 181 min); this 72-minute recording covers the same conversation offset by about ten minutes, so the two notes should be merged or one retired rather than treated as separate meetings

## Tool mentions

- [[hermes]] — recommended by Jono as a provider-agnostic agent abstraction with guardrails
- [[nanobot]] — containerised agent prototype trialled as the Slack-facing front end
- [[openclaw]] — evaluated and rejected as too dangerous for non-technical access
- [[claude-cowork]] — judged unsafe to expose directly to non-technical staff
- [[claude]] — the model behind the memory system, the HTML deck skill and the failed infrastructure provisioning attempts
- [[fable]] — released 48 hours earlier and cited as another step change in the build-versus-buy argument
- [[mythos]] — AI vulnerability tooling a major bank ran across its estate, surfacing about 9,000 findings
- [[linear]] — project tracker feeding the memory system, chosen over Jira
- [[twenty-crm]] — open-source CRM shortlisted, repository reviewed by Jehad
- [[attio]] — second CRM shortlist candidate, demo pending
- [[salesforce]] — rejected for the marketing CRM
- [[hubspot]] — rejected alongside Salesforce
- [[cloudflare]] — recommended hosting for agent-built sites after 100% deployment success on free tier
- [[microsoft-teams]] — the surface a top-four Australian bank uses to gate Claude access for non-technical staff
- [[slack]] — intended UI into the memory system, with internal-app configuration called out as manual and painful
- [[gemini]] — the general-access AI tool given to all staff, and tested against the vault via Antigravity
- [[antigravity]] — used to run the markdown vault under Gemini with an AGENTS.md copy of the rulebook
- [[notion]] — initially used for standup task output before the team moved it into the wiki
- [[github]] — the push and pull sync mechanism for the shared vault, and the source of the locking problem
- [[temporal]] — cited as the commercial open-source success case at a USD 5.5bn valuation
