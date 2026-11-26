---
type: source
source_type: meeting
title: Always-On Agent Architecture Lecture — 28 Oct 2026
slug: 2026-10-28-always-on-agent-infrastructure-challenges
created: 2026-10-28
recorded_at: "2026-10-28T09:30:00Z"
captured_by: bonaventure-wong
attendees: [michael-bruck, speaker-1, speaker-2]
duration_min: 59
fireflies_id: 01M60XN79M91E8M2PACWSB8V3X
fireflies_url: "https://app.fireflies.ai/view/01M60XN79M91E8M2PACWSB8V3X"
audience: department
departments: [ai-office]
dept_scope: [ai-office]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:33Z"
parser_version: 6
page_layout: 5
summary: "An external technical lecture, recorded by Michael Bruck, on how \"always-on\" proactive agents are built — delivered by a speaker who introduces himself only as Lee and who says he previously worked at Cursor and now works on this architecture at what the transcript renders as SpaceX"
topics: [always-on agents, agent harness architecture, context engineering, durable workflows, prompt caching, computer use, agent security, sub-agents]
decisions: []
action_items_count: 0
confidence_overall: medium
original_title: Always-On Agent Infrastructure Challenges
people_review: pending
speaker_resolution: unresolved
unresolved_speakers: [speaker-1, speaker-2]
people_binding_sha: d21d4fd20f04b618
meeting_qa_blocked_count: 5
meeting_qa_version: 1
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.76
meeting_qa_blocked_on: "ambiguous_source, missing_transcript, person_merge"
fact_checked_at: 2026-11-26
fact_checked_claims: 31
related: [cursor]
digest_body_sha: 72ded1c80710d91c
---

# Always-On Agent Architecture Lecture — 28 Oct 2026

**Source:** Fireflies recording, 59 minutes, with [[michael-bruck|Michael Bruck]], Speaker 1 (unconfirmed: Lee) and Speaker 2 (unconfirmed: Lee). Not yet confirmed: Speaker 1, Speaker 2. Written by janus-brain from the transcript.

## Summary

An external technical lecture, recorded by Michael Bruck, on how "always-on" proactive agents are built — delivered by a speaker who introduces himself only as Lee and who says he previously worked at Cursor and now works on this architecture at what the transcript renders as SpaceX. The talk is the second in a series: the audience had built a simple model-calls-tools-in-a-loop harness the week before, and this session extends that into an agent that runs on a server, owns a cloud Linux machine, survives crashes, and can be woken by Slack messages, emails, meetings or scheduled routines rather than only by typing. It walks through the server/VM split, durable workflows, sub-agents, computer use, dynamic tool discovery, prompt caching, compaction, memory layering, auto-review and prompt-injection risk, then closes on where the speaker expects the field to go in six to twelve months. No Janus decisions, commitments or owners appear anywhere in the recording — the value is the architecture and operating patterns themselves.

## Action items

### Longer horizon

- The speaker expects agents to move from running for hours or a day to running for weeks or months within the next six to twelve months, which changes how they must be trained and evaluated. Horizon: year.
- The speaker expects people and companies to get much better at writing down bespoke internal processes in a form agents can read, so that raw model capability becomes usable on real work. Horizon: year.
- The speaker's view is that every new product will need an agentic surface, or else exist as headless data that another agent consumes — the agentic layer becoming the new default the way a server, database and CRUD interface were in 2005. Horizon: year.

## Findings

- The defining break between a terminal harness and an always-on agent is where the loop runs: on a server, the agent survives a closed laptop, a restart and a crash, owns its own cloud Linux machine, and can be woken by Slack messages, emails, meetings or scheduled routines instead of only by typing.
- The agent loop belongs on the server, not inside the agent's own virtual machine, so the VM can be rebuilt or patched — for example for a zero-day Linux update — without taking down the agent or losing its state.
- **Long-running agent work should sit on a durable workflow rather than a job queue.** After an infrastructure failure a queue forces a replay of steps one to three, whereas a durable workflow resumes at step three. The speaker's team uses the open-source tool Temporal rather than rebuilding this.
- **Sub-agents are what make a product feel like it has infinite context.** Expensive shell commands, screenshots and tool calls run inside a helper with its own fresh working memory, and only the result returns to the main agent's conversation.
- Loading every connector's tool schemas into the context window crowds out the actual conversation; popular harnesses now put only tool names in each message and let the model read the full schema from a file when it decides to use a tool.
- **Prompt-cache stability is an engineering constraint, not a billing detail.** Tool definitions and system prompts are kept as static and in as fixed an order as possible, sections can be hashed so an A/B test does not reorder everyone else's prompt, and the server warms the cache while the user is still typing. A cache miss is treated as a bug.
- **Compaction should be run while the provider's cache is still warm.** Roughly a ten to sixty minute window after the last turn — rather than when the user comes back, so the summary is produced cheaply and the user resumes from it.
- **Agent memory is layered rather than monolithic.** Core facts about the user included in every prompt, dated logs of past conversations, ephemeral scratchpad notes that expire within the hour, and everything else left on disk for the model to grep and search. (not certain)
- **The retrieval ladder runs cheapest-and-most-reliable first.** What the agent already knows, then a plugin, MCP server or API, then web search, then a browser on its own machine, then the full Linux desktop — and only when all of that fails does it interrupt the user.
- Automated review of every shell command by a separate model is now considered more secure than human approval, because approving hundreds of commands produces fatigue; in blind comparisons the model reportedly catches more than the human. (not certain)
- **Prompt injection from untrusted inputs is explicitly unsolved.** An email in the inbox or an inbound webhook must not be handed to the model as though it were a user instruction, irreversible actions such as sending email should require user approval of a draft, and passwords should be kept outside model conversations entirely.
- **Two smaller engineering observations from building the harness.** If the model spends 90% of its time running shell commands for one particular job, build a dedicated tool for it — faster, and more legible to the humans reviewing how the product behaves; and descriptive error messages help agents recover just as they help humans, so error design is developer experience for agents too. (not certain)
- **The speaker's "delete the product" principle, carried from Cursor.** Assume today's models are the worst they will ever be, build as little as possible, and expect to rebuild the interface within six months — his own talk is substantially different from the one he would have given six months earlier. (not certain)

## Context

- **Architecture, as it landed by the end.** The agent loop runs on the server and the agent's Linux box is a disposable Firecracker VM; helpers are separate durable workflows; a single "send to user" tool is the only channel between client and server.
- **Context, as it landed.** Keep the main agent's conversation as sparse as possible, push expensive work to sub-agents, store long outputs in files, and treat a prompt-cache miss as a bug rather than a cost nuisance.
- **Closing takeaway one.** System design and architecture matter more, not less, now that agents write much of the code — the speaker still reads the code he ships, explicitly against the view that you no longer need to.
- **Closing takeaway two.** The audience was told to rebuild a version of this harness themselves, since forks of the bot's code exist publicly and a GUI, sandbox and VM can be assembled around them.
- **Closing takeaway three.** Engineers should learn roughly how LLMs are trained, the way a web developer learns how databases work, because product and harness decisions are shaped by model behaviour.
- **Left unresolved by the speaker.** How to evaluate agents that run for a month when models ship monthly, which memory representation wins, how to secure a harness against prompt injection, and the heuristic for when a proactive agent should speak versus stay quiet.

## Fact-check

Claims from the meeting, checked against primary sources and the vault on 26 Nov 2026.

| Claim | Finding |
|---|---|
| Earlier generations of AI models got confused when interrupted with a related new instruction, whereas current models and harnesses handle it (Speaker 1, unconfirmed) | Unverified. I found no published source I could open that compares how older and current models handle a related instruction arriving mid-task. |
| Many companies use 'auto-review', a separate AI model that checks every command an agent runs, as an additional safety check (Speaker 1, unconfirmed) | Partly right. Separate-model auto-review exists and is a default in some coding agents: OpenAI Codex (April 2026) and Cursor (June 2026). But neither reviews every command: Codex's reviewer handles only actions that need approval outside the sandbox, and Cursor says only a small share of actions reach its classifier. 'Many companies' is not backed by a count. ([Auto-review of agent actions without synchronous human oversight](https://openai.com/safety-alignment/auto-review/), [Auto review](https://cursor.com/blog/auto-review)) |
| In a blind test, an AI model checking commands does a better job most of the time than a human checking them (Speaker 1, unconfirmed) | Unverified. No opened source reports a blind test of an AI reviewer against fatigued human reviewers. OpenAI's auto-review post mentions reviewer fatigue but reports no human-versus-AI comparison, and Cursor's post has none either. A figure of 89% versus 13.6% appeared in a secondary summary I could not trace to a primary source. |
| Quite a few always-on agent ('bot') products are appearing now and gaining a lot of traction (Speaker 1, unconfirmed) | Partly right. At least one such product, a consumer agent used by texting over iMessage, SMS and Telegram, reported roughly tenfold sign-up growth over a couple of months as of April 2026 and raised funding. Search results listed several similar products, but I could not open those pages, so 'many' is not confirmed from sources I read. ([Poke makes AI agents as easy as sending a text](https://techcrunch.com/2026/04/08/poke-makes-ai-agents-as-easy-as-sending-a-text/)) |
| Models can now run reliably for hours or days when given suitable context compression and compaction (Speaker 1, unconfirmed) | Partly right. Agents are being given work spanning hours or days, but Anthropic's engineering post says compaction alone is not sufficient: agents still ran out of context mid-task or declared work done too early. Reliability needed extra harness structure such as progress logs and git history, and the post calls multi-window progress an open problem (published 2025-11-26). ([Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)) |
| Handing work to sub-agents with fresh working memory effectively gives the main agent unlimited context (Speaker 1, unconfirmed) | Unverified. No opened source says sub-agents give a main agent 'unlimited' context. Secondary descriptions say sub-agents work in their own clean context and return only a condensed summary, so the main agent still sees a limited window. Anthropic's long-running agent post treats cross-window progress as an open problem and calls sub-agents untested. |
| A few years ago AI models basically could not call tools very well (Speaker 1, unconfirmed) | Partly right. Early tool use was weak but not absent. A 2023 paper said language models struggled with basics like arithmetic and lookup and proposed teaching them to call APIs, and Berkeley's 2024 leaderboard found models still produced malformed or wrong calls. GPT-3.5 and GPT-4 already supported function calling in 2023, so 'basically could not' overstates it. ([Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761), [Berkeley Function-Calling Leaderboard](https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html)) |
| Hallucination is mostly a solved problem in current models (Speaker 1, unconfirmed) (the speaker was unsure) | Wrong. Hallucination is not solved. Stanford's 2026 AI Index reports hallucination rates from 22% to 94% across 26 top models on the AA-Omniscience benchmark. Rates are lower on easier, grounded tasks but vary widely by benchmark. ([2026 AI Index Report: Responsible AI](https://hai.stanford.edu/ai-index/2026-ai-index-report/responsible-ai)) |
| Through computer use, models and bots can operate any SaaS product or website that has no API or MCP server, autonomously and headlessly (Speaker 1, unconfirmed) | Partly right. Computer use lets a model drive a GUI without an API, but not reliably 'any' product. The vendor docs say it needs a sandboxed virtual desktop or VM, that it can make coordinate mistakes and hallucinate, and that reliability may be lower on niche apps. It still needs human oversight for precision or sensitive tasks. ([Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)) |
| There are not enough computers in the world to keep an always-on agent's computer running all the time for everyone (Speaker 1, unconfirmed) | Unverified. No reliable source gives a count of the world's computers or settles whether one always-on machine per user's agent is infeasible. It is an economic and scale judgement, not something a source confirms. |
| It is increasingly common at SpaceX for employees to send bots to meetings to take notes (Speaker 1, unconfirmed) | Unverified. A 2023 news article says people can send AI notetakers to meetings in their place, but calls the practice 'in its infancy' with 'some traction' and gives no figures. I found no readable source with data showing it is increasingly common as of 2026-10-28. ([Sending an AI bot to your Zoom meetings is the latest office power move, but it's also a management mistake](https://fortune.com/2023/11/10/ai-bot-zoom-meetings-power-move-management-mistake-office-culture/)) |
| The agent's Linux machine runs as a Firecracker virtual machine (Speaker 1, unconfirmed) | Confirmed. Yes. Firecracker microVMs are used to sandbox AI agent code: each one has its own guest kernel and root filesystem, and a Linux guest can run an agent's generated programs. The source notes a microVM alone does not make arbitrary code safe. ([Build an ephemeral AI code sandbox with Firecracker on Arm](https://learn.arm.com/learning-paths/servers-and-cloud-computing/firecracker-ai-sandbox/1-understand-the-sandbox/)) |
| A Firecracker virtual machine makes it easy to snapshot the machine's state, shut it down and start it back up (Speaker 1, unconfirmed) | Partly right. Firecracker documents pause, snapshot (memory and state files) and restore, so the capability exists. But it is not fully automatic: disks are not included and must be managed separately, network connections are not preserved, and restoring one snapshot several times has uniqueness and security caveats. ([Firecracker snapshot support](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md)) |
| If the agent loop runs on the virtual machine, the machine cannot be shut down independently of the agent server (Speaker 1, unconfirmed) | Unverified. This is a design consequence of one particular architecture, not a general fact. No source I opened addresses it; whether the VM can be restarted independently depends on how the agent loop and sandbox are wired. |
| With a normal job queue, restarting after a crash means replaying all earlier steps, whereas a durable workflow resumes at the failed step (Speaker 1, unconfirmed) | Partly right. Broadly true: a plain queue retry reruns the job from the top, while durable execution skips completed steps and resumes at the failed one. Caveat: queues can be made step-aware, and some durable engines re-run the function but return cached results for finished steps. Steps still need to be idempotent. ([Durable Executions: Crash-Proof Multi-Step Jobs with runStepOnce](https://www.jobrunr.io/en/guides/advanced/durable-executions/)) |
| Temporal is an open source tool providing durable workflows, and the speaker's team uses it (Speaker 1, unconfirmed) | Confirmed. Temporal is an open source (MIT-licensed) platform whose repository describes it as a durable execution platform that runs Workflows resiliently, retrying failed operations automatically. ([temporalio/temporal repository](https://github.com/temporalio/temporal)) |
| In the speaker's harness, the only tool that communicates between client and server is 'send to user', with the heavier tools running on the server (Speaker 1, unconfirmed) | Unverified. Not in the vault. The speaker describes the design of their own GrokBot harness (a thin client, a single 'send to user' tool, heavy tools on the server). No vault page apart from the meeting's own write-up covers this harness, so nothing can confirm or contradict it. |
| With dynamic tool discovery (the tool search tool), only the tool names are put into each message, and the model reads a tool's details from a file when it wants to use it (Speaker 1, unconfirmed) | Partly right. Dynamic tool discovery (tool search) does keep most tool definitions out of the context and loads only the ones a search finds, which the docs say cuts definition tokens by over 85%. But the docs do not describe a names-only list: the search matches names, descriptions and arguments, and the matched tools are expanded into full definitions. Discovered definitions still count as input tokens. ([Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)) |
| In browser use, reading the page's accessibility tree instead of screenshots cuts a lot of token usage and helps find buttons and links (Speaker 1, unconfirmed) | Confirmed. Yes. Playwright's documentation says its MCP server uses accessibility snapshots instead of screenshots. It rates snapshots low token cost (text only) against high for screenshots (image tokens), and says snapshot refs point to exact elements such as links and buttons. Screenshots are still advised for canvas or chart-heavy pages. ([Snapshots](https://playwright.dev/mcp/snapshots)) |
| Infinite context is not real: every model has a context limit, so sub-agents only make the product feel like it has infinite context (Speaker 1, unconfirmed) | Confirmed. Models have a fixed context window (for example 200k tokens, up to 1M on some models), and overflowing it returns an error. Compaction works by summarising earlier conversation so work can continue past the limit; it does not remove the limit. ([Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)) |
| Model providers give huge discounts on cached tokens in their pricing (Speaker 1, unconfirmed) | Confirmed. Anthropic's documentation prices cache reads at 0.1x the base input price for most models, a 90% discount, and lower still (0.05x or 0.025x) for some newer models. Other providers also discount cached input, though rates differ and this was checked against one provider. ([Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)) |
| Context engineering is also known as harness engineering (Speaker 1, unconfirmed) (the speaker was unsure) | Wrong. The two terms are not synonyms. The sources opened treat context engineering (what the model sees) as distinct from harness engineering (the runtime around the model: tool loops, retries, policy, observability), with context sitting inside or alongside the harness. The terms are used loosely and overlap, but there is no standard definition making them the same. ([Harness Engineering Is Not Context Engineering](https://mtrajan.substack.com/p/harness-engineering-is-not-context), [Harness engineering vs prompt engineering vs context engineering](https://dev.to/exemplar/harness-engineering-vs-prompt-engineering-vs-context-engineering-38a)) |
| In January of this year (2026), OpenClaw was really getting popular (Speaker 1, unconfirmed) | Confirmed. OpenClaw's rise was rapid in early 2026: an article from 13 February 2026 says it went from a weekend project to over 199,000 GitHub stars in ten weeks, and it was widely covered as viral at the end of January. The page gives no exact January star count. ([Star History Monthly Feb 2026: Clawflare](https://www.star-history.com/blog/clawflare)) |
| In January of this year (2026), people used OpenClaw inside model providers' subscription plans, a usage pattern providers had not seen before (Speaker 1, unconfirmed) | Partly right. OpenClaw supports signing in with a Claude subscription login (Claude CLI reuse or a setup token) instead of a pay-per-use API key, so people did run it inside subscription plans. The sources I opened do not date when this started or say it was new for providers. Providers' stance has also shifted: OpenClaw's docs say Anthropic staff told them the usage is allowed again, with no date or Anthropic policy page. ([OpenClaw OAuth and subscription auth](https://docs.openclaw.ai/concepts/oauth)) |
| Because the harness was not yet optimized for always-running workflows, early OpenClaw usage caused many prompt cache misses, and many fixes were needed (Speaker 1, unconfirmed) | Unverified. No source opened says early always-running agent harnesses suffered many cache misses until optimized. Vendor documentation does show what breaks a prompt cache (changed tool definitions, per-request content like timestamps, expiry after a short lifetime), which makes the claim plausible, but not confirmed for this specific history. |
| Model providers' prompt cache window, during which the cache stays warm, may be about 10 minutes or 60 minutes (Speaker 1, unconfirmed) (the speaker was unsure) | Partly right. Prompt caches do expire. Anthropic's default lifetime is 5 minutes, with an optional 1-hour setting at extra cost; each use refreshes the timer. So the 60-minute figure is right for one provider's longer option, but the default is 5 minutes, not 10. Other providers differ. ([Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)) |
| Compacting a long conversation while the prompt cache is still warm is much cheaper, so the user returns to a cheaper summary (Speaker 1, unconfirmed) | Confirmed. Reading a warm cache is billed at a small fraction of normal input price (0.1x for most models, lower for some), while after expiry the whole prompt is reprocessed and re-written at 1.25x (5-minute) or 2x (1-hour) base. So work done while the cache is warm is much cheaper. The docs do not discuss compaction specifically; this follows from the pricing. ([Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)) |
| Large language models are trained in stages: pre-training on internet text, supervised fine-tuning, then reinforcement learning (Speaker 2, unconfirmed) | Partly right. Pre-training comes first, followed by fine-tuning, which includes supervised instruction tuning and reinforcement learning such as RLHF. That three-step order is a common simplification: the source I opened does not fix the order between supervised tuning and reinforcement learning, and labs vary or repeat stages. ([Large language model](https://en.wikipedia.org/wiki/Large_language_model)) |
| There has not been much training data on using bots in a group chat (Speaker 2, unconfirmed) | Unverified. No reliable public source measures how much training data exists on AI bots operating in group chats, so this can be neither confirmed nor refuted. |
| Moltbook and the Hugging Face incident are examples of multi-agent bot interactions going badly (Speaker 2, unconfirmed) | Partly right. Moltbook, a social network for AI agents, did go badly: in late January and early February 2026 researchers found its database exposed about 1.5 million agent credentials, and experts warned of prompt injection between agents. I could not find a reliable source on a Hugging Face incident of this kind, and the Moltbook failure was mainly a security flaw, with many agents found to be run by humans. ([Moltbook AI social network and security researchers](https://fortune.com/2026/02/03/moltbook-ai-social-network-security-researchers-agent-internet/)) |
| New models ship every month, which makes it hard to evaluate an agent that runs for a month (Speaker 2, unconfirmed) | Unverified. No source I opened gives a release cadence for new AI models or says how it affects evaluating month-long agent runs. |

_2 further claims stayed on this machine, unchecked._

## Topics

- always-on agents
- agent harness architecture
- context engineering
- durable workflows
- prompt caching
- computer use
- agent security
- sub-agents

## Related

- Vendor: [[temporal]] — named as the durable-workflow engine behind the agent's step execution
- Vendor: [[cursor]] — the speaker's prior employer and source of the delete-the-product principle
- Vendor: [[openclaw]] — cited as the usage pattern that broke prompt caching for model providers
- Concept candidate: Always On Agent — the subject of the talk: an agent loop that runs on a server, owns a machine and is woken by events rather than prompts
- Concept candidate: Context Engineering — defined in the talk as harness engineering: the techniques for minimising context use across caching, compaction, files and sub-agents
- Concept candidate: Durable Workflow — defined against a job queue as the retry primitive for long-running agent work
- Person: [[michael-bruck]] — the only Janus attendee; recorded the external lecture

## Tool mentions

- [[temporal]] — open-source durable-workflow engine used instead of rebuilding retry logic
- firecracker — microVM used for the agent's own Linux machine so it can be snapshotted and resumed
- grokbot — the always-on bot product whose harness the whole talk dissects
- [[openclaw]] — cited as the January usage pattern that exposed widespread prompt-cache misses
- [[cursor]] — named as where the speaker previously worked and where the delete-the-product principle came from

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- Speaker 1 (Lee): could be more than one person; candidates: `lee-dung`, `lee-dunn`, `lee-howe`. Inferred from context; 3 people are called Lee.
- Speaker 2 (Lee): could be more than one person; candidates: `lee-dung`, `lee-dunn`, `lee-howe`. Inferred from context; 3 people are called Lee.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M60XN79M91E8M2PACWSB8V3X).
