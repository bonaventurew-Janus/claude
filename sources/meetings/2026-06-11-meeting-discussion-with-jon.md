---
type: source
source_type: meeting
title: AI-Native Strategy Discussion with Jono Austin
slug: 2026-06-11-meeting-discussion-with-jon
created: 2026-06-11
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-dxb-office, jono-austin, michael-bruck, rishipal-singh, mariam-mahmood, sunshine-v]
duration_min: 181
fireflies_id: 01KTK75758K6MQQ42NZ6NE3F18
audience: department
departments: [ai-office, marketing, office-of-ceo]
dept_scope: [ai-office, marketing, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-27T13:17:28Z"
parser_version: 5
summary: "Bonaventure Wong convened an introduction between Michael Bruck (AI Office, Dubai) and Jono Austin, an Australian technologist and ex-AWS principal architect, to open an ongoing advisory relationship around Janus's AI-native build-out"
topics: [institutional-memory, llm-wiki, agent-frameworks, build-vs-buy, crm-selection, edge-inference, multi-cloud-sovereignty, global-expansion]
decisions: [markdown-llm-wiki-over-rag-for-institutional-memory, reject-salesforce-for-marketing-crm, claude-generated-html-decks-replace-powerpoint, guard-non-technical-access-behind-containerized-agent]
action_items_count: 6
confidence_overall: high
original_title: Meeting/Discussion with Jon
meeting_qa_blocked_count: 2
meeting_qa_score: 0.75
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "other, person_merge"
meeting_qa_at: 2026-10-05T09:08:47Z
meeting_qa_version: 1
people_review: pending
---

# AI-Native Strategy Discussion with Jono Austin

**Date:** 2026-06-11
**Attendees:** [[bonaventure-wong]], [[michael-dxb-office]], [[jono-austin]], [[michael-bruck]], [[rishipal-singh]], [[mariam-mahmood]], [[sunshine-v]]
**Duration:** 181 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KTK75758K6MQQ42NZ6NE3F18)

---

## Summary

Bonaventure Wong convened an introduction between Michael Bruck (AI Office, Dubai) and Jono Austin, an Australian technologist and ex-AWS principal architect, to open an ongoing advisory relationship around Janus's AI-native build-out. Bonaventure framed the commercial thesis: Janus helps large institutions get their data in order from operating level up to financial/IC/board level, then sells AI agents as a service outward from 2026-06-09-finance into marketing, HR, certification, training and education, with a target of 10 countries by end of 2026 and 20 thereafter. Michael walked through the institutional-memory system he and one engineer have built: Fireflies transcripts and Linear project data ingested into a markdown-and-Obsidian LLM wiki on GitHub, with front matter, an index, a CLAUDE.md rulebook, linting for broken links and orphaned nodes, and progressive discovery via grep — explicitly chosen over RAG because it produces continual distillation rather than one-shot vector search. He was candid that it is a proof of concept, not production: it runs on each person's device, Git locks under concurrent use, a non-technical user has already broken it once, and support means going into people's laptops. The group converged on the fix direction — move it to cloud containers, put a guarded front end (Nanobot in Docker, Slack as the UI) between non-technical staff and Claude Cowork, and evaluate Hermes as a provider-agnostic agent abstraction, which Jono is already experimenting with. Jono's strongest contribution was market evidence: a top-four Australian bank is spending USD 250-280M a year on Claude, gating non-technical staff through Microsoft Teams while giving technical staff unfettered access; the same bank got temporary Mythos access and surfaced ~9,000 vulnerabilities. His conclusion, which Michael endorsed, is that the build-versus-buy needle has swung hard to build for internal tools since Opus 4.5 and again with Fable, and that Janus should not buy enterprise suites — which lines up with Janus's own CRM exercise, where Salesforce got a flat thumbs-down and open-source Twenty (code reviewed and rated good by Jehad) plus Attio are the shortlist, with the Attio demo still pending. Unresolved: the coordination layer between individual, department and company-level memory; how thin satellite offices in 10-20 countries stay connected to the knowledge base; multi-cloud/data-sovereignty architecture for markets without AWS; and Twenty versus Attio. Jono also offered concrete help on the regional website work, recommending Cloudflare Workers plus agent-generated static HTML over dinosaur CMS platforms.

## Decisions

- [[markdown-llm-wiki-over-rag-for-institutional-memory]] — Institutional memory built as a markdown LLM wiki, not RAG
- [[reject-salesforce-for-marketing-crm]] — Salesforce ruled out for the marketing CRM
- [[claude-generated-html-decks-replace-powerpoint]] — Presentations are generated as HTML by Claude, printed to PDF
- [[guard-non-technical-access-behind-containerized-agent]] — Non-technical staff reach the memory system through a guarded agent, not Claude Cowork

## Action items

- [ ] @michael-bruck Evaluate Hermes as the agent abstraction layer over Claude Agent SDK (raised by @jono-austin)
  - Why: Hermes abstracts above provider-specific APIs so the agent layer is uniform across markdown, RAG and SQL sources, and it ships guardrails. Jono Austin rates it a more enterprise-grade design than Open Claw, and it reduces lock-in to Anthropic's own harness now that models are commoditising.
  - Definition of done: Written go/no-go on the tracker: can Hermes front the Prime Radiant vault via the Claude Agent SDK, what guardrails does it give us, and how does it compare with the Nanobot prototype.
  - Depends / related: Jono Austin (running his own Hermes experiments and offered to share findings); Claude Agent SDK; Prime Radiant markdown vault; Nanobot containerised prototype.
  - Owner reasoning: Jono raised Hermes and recommended it; Michael committed in the first person twice ('It's on my list', 'I'll definitely give it a shot') and already has it logged on the team tracker.
  - Parent task hint: Agent access layer for the institutional memory system
  - Related existing tasks: Hermes evaluation (already on the AI Office tracker)
  - Dedupe search terms: hermes, agent abstraction, claude agent sdk, guardrails, institutional memory
  - Evidence: jdg-cr02 DXB Office [26:16]: I'll definitely give it a shot.
- [ ] @michael-bruck Harden the Nanobot Slack front end for non-technical access to the memory system
  - Why: A non-technical user has already broken the memory system by working directly against it; Open Claw was judged too dangerous as a front end. Nanobot runs containerised with limited access and routes per group, so each function only reaches its own backend.
  - Definition of done: Nanobot reachable from Slack by at least one non-technical user outside the AI Office, routed to the memory-system group, with no write path that can corrupt the vault.
  - Depends / related: Docker; Slack internal-app configuration (manual and multi-screen); vault sync stability (Git lock issue); outcome of the Hermes evaluation.
  - Owner reasoning: First-person commitment throughout — Michael is running the Docker prototype himself and describes the group/backend routing design he intends to use.
  - Parent task hint: Agent access layer for the institutional memory system
  - Related existing tasks: Nanobot prototype, Slack bot configuration for internal apps
  - Dedupe search terms: nanobot, slack gateway, containerized agent, non-technical access, docker
  - Evidence: jdg-cr02 DXB Office [21:03]: We want people to be able to access most of this stuff through Slack messages.
- [ ] @michael-bruck Send Jono Austin the regional website requirements for architecture review (raised by @jono-austin; owner confidence: medium)
  - Why: Janus needs a global site plus local presences (Singapore named) with market-specific content and locally resolving IPs, plus easy content updates. Existing CMS options were judged dinosaurs. Jono has had 100% success with Cloudflare Workers on free tier and ranked an agent-built multilingual site first in Google in six weeks.
  - Definition of done: Jono has the requirements in writing and has returned a recommendation on hosting, per-market localisation and the content-update workflow.
  - Depends / related: Jono Austin (external advisor, offered the review); the new marketing hire driving the website refresh; existing Singapore and global sites.
  - Owner reasoning: Jono made the offer ('more than happy to have a look and give a hand if I can') and Michael accepted and took the email, so the next move sits with Michael; no explicit deadline or deliverable was named, hence medium.
  - Parent task hint: Janus website rebuild and regional presence
  - Related existing tasks: New Janus website / content management refresh
  - Dedupe search terms: website architecture, cloudflare workers, static html, jono austin, singapore site
  - Evidence: Jono Austin [34:52]: So yeah, look more than happy to have a look and you know, give a hand if I can.
- [ ] @michael-bruck Recruit a full-stack / platform engineer for the AI Office build-out
  - Why: The AI Office is a team of two and the current engineer is not versed in cloud infrastructure, which is exactly where Claude is weakest. Jono's view is that DevOps/SRE/platform has collapsed into one role and stays human-dependent for the next decade, so productionising the memory system, Hermes and multi-cloud needs a hire.
  - Definition of done: Candidate with full-stack plus DevOps/platform depth identified, interviewed and offered for the AI Office engineering seat.
  - Depends / related: Vacuum Labs alumni contacts including the MOX DevOps engineers; the Prime Radiant productionisation roadmap.
  - Owner reasoning: First-person: Michael states he is looking to hire another engineer and is already working his Vacuum Labs contact list for DevOps candidates.
  - Dedupe search terms: full stack engineer, devops hire, platform engineering, vacuum labs, ai office headcount
  - Evidence: jdg-cr02 DXB Office [39:46]: Although I'm looking through the Vacuum Labs contacts to see if there's anyone there who I can bring over
- [ ] @michael-bruck Run the Attio demo and close out the Twenty vs Attio CRM selection (owner confidence: medium)
  - Why: Salesforce is out, so the choice is Twenty vs Attio. Both run headless as well as with a GUI, which is what lets agents drive the CRM while humans keep an interface. Jehad has reviewed Twenty's repo and rates the code good; the CRM is a system of record the memory layer must integrate with.
  - Definition of done: Attio demo completed and a written recommendation issued naming the selected CRM with the headless/agent-integration rationale.
  - Depends / related: Jehad Altoutou (Twenty code review); Attio vendor demo; marketing requirements; the Twenty co-founder Janus already spoke to.
  - Owner reasoning: Michael is running the CRM exercise with marketing and reports the demo as already arranged; the transcript does not name who executes the demo or signs off, so ownership is inferred from him driving the evaluation.
  - Parent task hint: Marketing CRM selection
  - Related existing tasks: Marketing CRM selection, Twenty CRM evaluation
  - Dedupe search terms: attio, twenty crm, crm selection, headless crm, marketing crm
  - Evidence: jdg-cr02 DXB Office [59:12]: And he's looked at their code, so the code's really good.
- [ ] @michael-bruck Fix Git lock contention in the shared vault sync
  - Why: Each user holds a local copy pushed and pulled via GitHub, and the locking is the stated reason the system is not yet ready for global usage. Jono's pattern: work trees plus automation that merges when appropriate, with a layer above that surfaces genuinely conflicting opinions for human arbitration.
  - Definition of done: Two or more users push and pull the shared vault concurrently for a full week with no manual unlock and no lost edits.
  - Depends / related: GitHub sync scripts (Python and cron jobs); Jono Austin's work-tree and merge-arbitration suggestion; the multi-user rollout plan.
  - Owner reasoning: Michael owns the memory system, reported the lock problem himself and named it as the reason the system is not yet ready for wider use.
  - Parent task hint: Productionise the institutional memory system
  - Related existing tasks: Prime Radiant multi-user sync
  - Dedupe search terms: git lock, vault sync, work trees, merge conflict, github push pull
  - Evidence: jdg-cr02 DXB Office [19:06]: That's why I say it's not yet ready for global usage.

## 🎯 This week

- @michael-bruck Keep proving the memory system's functionality and robustness in live use on Bonaventure's and the team's machines before any wider rollout, accepting that it is a functional proof of concept rather than production grade. (raised by @bonaventure-wong)
- @jono-austin Jono will do a deep dive into Fable and report back on how it changes the picture for this class of tooling.
- @michael-bruck Continue testing alternative models and harnesses against the markdown vault — GPT-5 in place of Claude, and Gemini via Antigravity using an AGENTS.md copy of CLAUDE.md — to keep the system genuinely model-agnostic.
- @Michael Bruck and Jono Austin Keep the advisory channel open directly between Michael and Jono rather than routing through Bonaventure, since they will be working closely on deploying this. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Scale Janus operations to 10 countries by end of 2026 and 20 thereafter, with the open problem being how satellite offices stay connected to a deliberately thin central knowledge base — Bonaventure frames this as the proving point for both revenue and cohesion. (owner: @bonaventure-wong; horizon: year)
- Sell AI agents as a service outward from the financial/IC/board data engagement into marketing, HR, certification, training and education — using Janus's own internal build-out as the proof and reference story. (owner: @bonaventure-wong; horizon: year)
- Move the institutional memory system off individual devices into cloud containers so it stops being an on-laptop support burden, and commercialise it as a product once it is robust and industrialised. (owner: @michael-bruck; horizon: quarter)
- Build the memory system as a three-tier hierarchy — individual, department, company-wide — with on-device inference at the individual level and department vaults rolling up to a CEO-level coordination layer that is not yet designed. (owner: @michael-bruck; horizon: quarter)
- Architect for multi-cloud from the start because target markets may have data-sovereignty rules and no AWS presence — Azure or a local provider instead — which needs a human architect rather than an LLM to resolve the trade-offs. (owner: @michael-bruck; horizon: quarter)
- Replace enterprise monoliths with extended open-source products across the internal stack — Twenty or Attio for CRM, Xero retained as the 2026-06-09-finance ledger, Slack kept for compliance reasons, and everything else built rather than bought. (owner: @michael-bruck; horizon: quarter)
- Run a global website plus genuine local market presences with locally resolving IP addresses and market-specific content, updated by agents pushing static HTML rather than through a traditional CMS. (owner: @michael-bruck; horizon: quarter)
- Push inference toward the edge — local capture and distillation on Macs with unified memory and new ARM-plus-Nvidia hardware, rolling up into an enterprise-wide view instead of sending everything to a frontier model.

## Findings

- A markdown wiki with front matter, an index, a CLAUDE.md rulebook, link linting and grep-based progressive discovery outperforms RAG for institutional memory: the model walks the index and loads exactly the right context, and the corpus distils further with every ingestion instead of re-running a one-shot vector search. Janus already holds several thousand files organised this way. (stated by @michael-bruck)
- The build-versus-buy needle has swung hard to build for internal tooling: Opus 4.5 in December was a step change and Fable is another, so the right move is to take an open-source product and extend it rather than buy an enterprise suite of which you use a few percent. Internal tools need to be functional and usable, not five-nines. (stated by @jono-austin)
- Claude is strong at application and document work but repeatedly fails at cloud infrastructure provisioning — Janus could not get it to stand up cloud instances, CloudFront and Vercel for a website stack — whereas Cloudflare Workers deployments have worked 100% of the time for Jono, and Terraform generation works but needed a human team to fine-tune and clean up. (stated by @michael-bruck)
- A top-four Australian bank is spending roughly USD 250-280 million per trailing twelve months on Claude, gating non-technical staff through interfaces like Microsoft Teams for compliance and risk control while giving anyone in technology unfettered access — with no agent layer, simply sprayed across the organisation. (stated by @jono-austin; confidence: medium)
- The same top-four bank received temporary access to Mythos and ran it across its internal and external estate, identifying around 9,000 vulnerabilities and sending the organisation into a panic; Bonaventure noted they cannot yet tell how many findings are accurate. The bank builds everything and buys only SAP, so the exposure reads as accumulated technical debt. (stated by @jono-austin; confidence: medium)
- Twenty CRM was built in stealth by French founders who previously sold a company to Airbnb; it is fully open source, Janus has downloaded it and Jehad has reviewed the repository and rates the code quality genuinely good, the UI is strong and flexible, and Janus has already spoken to one of the co-founders. The founders concede the open-source positioning is partly marketing. (stated by @michael-bruck)
- Temporal, the durable workflow engine forked from Uber's Cadence by its original author, has been valued at USD 5.5 billion while remaining free to use — its valuation rests on hosted customers, the same model Hermes uses. Jono cites it as proof that commercial open source is a viable business model rather than a compromise. (stated by @jono-austin)
- Fireflies labels Michael Bruck's speech with the Dubai room account 'jdg-cr02 DXB Office' rather than his name, which caused the earlier parse of this meeting to invent a separate person, 'michael-dxb-office'. His identity is unambiguous in-transcript from Jono's greeting and the Intel/Vacuum Labs biography. (stated by @michael-bruck)
- The memory system currently runs on each person's device using Claude plus local disk plus Obsidian for link graph, synced by pushing and pulling everyone's copy through GitHub with Python scripts and cron jobs. It was deployed to Bonaventure's laptop two days before a trip and has held up, but supporting it means going into people's computers. (stated by @michael-bruck)
- Claude spontaneously converted Janus's presentation images into embedded SVG inside the generated HTML without being asked, because the output document may not be able to fetch remote image URLs — Jono's explanation for the behaviour. (stated by @michael-bruck)
- The marketing lead is now producing with the memory system in an hour what previously took a day or two; Jono's comparable is board-level pre-sales material that used to take three or four days and now takes about two hours including editing. (stated by @michael-bruck; confidence: medium)
- Michael's assessment is that the models are commoditising and the harness is the lock-in vector — Anthropic's Cowork and similar surfaces are wrappers on wrappers designed to keep your data inside their harness, and Cowork burns heavy tokens doing non-native work such as pulling fifty packages to build a PowerPoint. (stated by @michael-bruck)
- DevOps, SRE and platform engineering have collapsed into a single role that Jono considers one of the most secure technology careers for the next decade, because the complexity and rate of change exceed what an LLM can hold and reason over end to end. Michael agreed this is where human skill remains decisive. (stated by @jono-austin; confidence: medium)
- Edge inference is becoming practical: Nvidia's new RTX Spark combines ARM and an Nvidia GPU with a wave of laptops behind it, and Macs with unified memory and onboard GPUs already run small models well — enough to do local capture and distillation before rolling up to an enterprise view. (stated by @jono-austin; confidence: medium)
- Configuring internal Slack apps and bots is a manual, multi-screen copy-and-paste process with no automation path, which is friction for the plan to make Slack the UI for agent access; Michael doubts Slack will fix it. (stated by @michael-bruck)

## Open questions

- What is the coordination layer that connects department-level memory vaults up to a company-wide and CEO-level view? (raised by @michael-bruck)
- How do satellite offices across 10-20 countries stay connected to a deliberately thin central knowledge base? (raised by @bonaventure-wong)
- How do non-technical staff safely read and write the institutional memory without breaking it? (raised by @michael-bruck)
- Should Janus standardise on Twenty or Attio for the CRM? (raised by @michael-bruck)
- How does Janus meet data-sovereignty requirements in target markets that have no AWS presence? (raised by @michael-bruck)

## Blockers

- Git locking when multiple people push and pull the shared markdown vault is the stated reason the memory system is not yet ready for wider or global usage. (blocks: [[institutional-memory-wiki]]; owner: @michael-bruck)
- The system runs on each user's device and is brittle enough that supporting it means an engineer going into people's computers, which caps how many people can be enrolled. (blocks: [[institutional-memory-wiki]]; owner: @michael-bruck)
- Claude cannot reliably provision the cloud infrastructure for the website stack (cloud instances, CloudFront, Vercel), leaving the regional website work dependent on human architecture help. (blocks: [[janus-website-rebuild]]; owner: @michael-bruck)
- The AI Office is a team of two and the current engineer is not versed in cloud infrastructure, limiting how fast the memory system, Hermes integration and multi-cloud footprint can be productionised. (blocks: [[ai-office]]; owner: @michael-bruck)

## Tool mentions

- [[anthropic-claude]] — core model behind the institutional memory system, the deck-generation skill and the enterprise spend benchmark
- [[fable]] — Anthropic model released about 48 hours before the call; both sides expect it to shift enterprise access posture and build-versus-buy again
- [[mythos]] — vulnerability-analysis capability given temporarily to a top-four Australian bank, which surfaced around 9,000 findings
- [[claude-cowork]] — rejected as the direct interface for non-technical staff and criticised as token-inefficient for deck generation
- [[claude-agent-sdk]] — intended integration target for Hermes so agents run outside Anthropic's own harness
- [[nanobot]] — containerized agent from ex-Wix engineers, prototyped in Docker as the sandboxed Slack front end to the memory system
- [[openclaw]] — assessed and rejected as too dangerous to place in front of non-technical staff, though Jono runs an instance personally
- [[obsidian]] — provides the link graph over the markdown vault on each user's disk
- [[github]] — sync mechanism for the shared vault via push and commit on change, currently suffering lock contention
- [[linear]] — project tracker chosen over Jira because it talks to AI better; standup transcripts auto-update tasks and projects
- [[notion]] — initially used to hold standup outputs before they were redirected into the wiki for the continual-learning loop
- [[slack]] — planned UI layer for agent access; retained for compliance reasons but criticised for manual internal-app configuration
- [[gemini]] — the general AI tool given to all staff at the baseline level, and tested against the vault via Antigravity
- [[antigravity]] — used to connect Gemini to the vault, requiring an AGENTS.md copy of the CLAUDE.md rulebook
- [[deepseek]] — Jono's free daily driver for lower-stakes personal work; he expects V4 to be strong
- [[attio]] — second shortlisted CRM with a headless-to-GUI range; demo still pending
- [[salesforce]] — evaluated and rejected for the marketing CRM; perceived as arrogant and unclear on what it sells
- [[odoo]] — Jono's own CRM of choice, raised as a comparison when Twenty came up
- [[xero]] — named as Janus 2026-06-09-finance's system of record ledger that the memory layer must integrate with
- [[cloudflare]] — recommended as the deployment target for Janus websites — workers on free tier, 100% success rate in Jono's recent projects
- [[aws]] — Jono's former employer and the reference point for over-engineered, expensive architectures; also unavailable in some sovereignty markets
- [[azure]] — named as the likely alternative in markets with data-sovereignty rules and no AWS presence
- [[terraform]] — Claude generates it successfully in Jono's experience but the output needed a human team in Colombo to fine-tune and clean up
- [[docker]] — runtime for the sandboxed Nanobot prototype
- [[microsoft-teams]] — the gated interface a top-four Australian bank uses to give non-technical staff controlled Claude access
- [[wordpress]] — raised and dismissed as a CMS option for the regional websites
- [[nvidia-rtx-spark]] — new ARM-plus-Nvidia GPU platform cited as evidence that edge inference is becoming practical

## Topics

- institutional-memory
- llm-wiki
- agent-frameworks
- build-vs-buy
- crm-selection
- edge-inference
- multi-cloud-sovereignty
- global-expansion

## Related

- Project: [[institutional-memory-wiki]] — primary subject: the markdown LLM wiki with continual learning that Michael demonstrated
- Project: [[prime-radiant]] — the vault implementation holding several thousand organised markdown files
- Project: [[ai-native-transformation]] — Michael's broad mandate from Bonaventure to change how the company operates using AI
- Project: [[global-expansion-2026]] — 10 countries by end of 2026 then 20, with satellite offices connecting to the knowledge base
- Project: [[marketing-crm-selection]] — Salesforce rejected; Twenty and Attio shortlisted with the Attio demo pending
- Project: [[janus-website-rebuild]] — global plus per-market sites with local IP presence; Jono offered architecture review
- Vendor: [[anthropic]] — Claude underpins the memory system, the deck skill and the enterprise benchmark discussed
- Vendor: [[attio]] — second shortlisted CRM with a demo still to run
- Vendor: [[nanobot]] — containerized agent being prototyped as the guarded Slack front end
- Vendor: [[cloudflare]] — recommended hosting for the regional websites
- Vendor: [[linear]] — project tracker feeding the continual-learning loop
- Vendor: [[xero]] — 2026-06-09-finance system of record the memory layer must integrate with
- Person: [[jehad-altoutou]] — referred to as 'J', the engineer working with Michael who found Twenty CRM and reviewed its code
- Person: [[chris-ash]] — MOX contact who introduced Michael into the network that led to Janus
- Person: [[andrew-soane]] — most likely the marketing lead referred to as 'our CMO', now producing presentations with the memory system in an hour; not named explicitly in the transcript
- Concept candidate: Progressive Discovery — front-matter-plus-index retrieval method credited to Karpathy and implemented in the vault
- Concept candidate: Continual Learning Loop — meeting transcripts and tracker updates distilled back into the wiki so it improves with use
- Concept candidate: Verbal Versus Written Companies — framing from an Andreessen Horowitz partner that knowledge evaporates in verbal companies and persists in written ones
- Concept candidate: Ai Agents As A Service — Bonaventure's go-to-market: 2026-06-09-finance first, then marketing, HR, certification, training and education
- Vendor: [[vacuum-labs]] — Michael's former employer and his current sourcing pool for the DevOps/full-stack hire

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KTK75758K6MQQ42NZ6NE3F18)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.75
- Rationale: The canonical meeting note already reflects the corrected v5 digest well (summary, decisions, action items and findings all match), and both claimed corrections -- Michael Bruck's identity and the Salesforce/Twenty-Attio split -- check out cleanly against the transcript. What remains is vault hygiene: a phantom person page and three stale v3 decision pages tied to the old, wrong reading of this same meeting are still live alongside the corrected content, and the note's own attendee list still lists the phantom person separately from the real one.
- Transcript coverage: full
- Applied:
  - linked questions/should-janus-standardise-on-twenty-or-attio-for-the-crm.md to sources/meetings/2026-06-11-meeting-discussion-with-jon.md
- Recommended knowledge updates:
  - archive_noise: people/michael-dxb-office (0.9)
  - enrich_existing: people/jono-austin (0.75)
  - defer_review: decisions/adopt-hermes-framework (0.85)
  - defer_review: decisions/twenty-crm-over-salesforce (0.85)
  - defer_review: decisions/llm-wiki-continual-learning (0.75)
  - link_only: questions/should-janus-standardise-on-twenty-or-attio-for-the-crm (0.9)
- Review required:
  - person_merge: sources/meetings/2026-06-11-meeting-discussion-with-jon.md (frontmatter attendees + body attendee line) - The canonical meeting note lists both 'michael-dxb-office' and 'michael-bruck' as separate attendees, contradicting the digest's own high-confidence identity resolution. Once people/michael-dxb-office.md is archived/merged, the note's attendee list should be corrected to a single michael-bruck entry.
  - other: duration_min: 181 in this meeting's frontmatter - Confirmed metadata artefact, not additional content: the digest cross-checked both Fireflies diarisations of this session and found spoken content ends at ~60:57 in both; the 181-minute figure includes an idle recording tail. No transcript content is missing, but any downstream reporting that treats duration_min as meeting length will overstate it roughly 3x.

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- jdg-cr02 DXB Office: the page's parse named `michael-bruck`; it is `jdg-cr02`.
- Rishipal Singh: not confirmed by the transcript (inferred surname 'singh' is never said in the transcript); candidates: `rishipal-singh`.
- Mariam Mahmood: not confirmed by the transcript (inferred surname 'mahmood' is never said in the transcript); candidates: `mariam-mahmood`.
