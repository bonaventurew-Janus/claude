---
type: source
source_type: meeting
title: Always-On Agent Architecture Lecture
slug: 2026-10-28-always-on-agent-infrastructure-challenges
created: 2026-10-28
captured_by: bonaventure-wong
attendees: [michael-bruck, speaker-1, speaker-2]
duration_min: 59
fireflies_id: 01M60XN79M91E8M2PACWSB8V3X
audience: department
departments: [ai-office]
dept_scope: [ai-office]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:33Z"
parser_version: 6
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
digest_body_sha: 6beca1d1a1601b98
---

# Always-On Agent Architecture Lecture

**Date:** 2026-10-28
**Attendees:** [[michael-bruck]], Speaker 1 (unconfirmed: Lee), Speaker 2 (unconfirmed: Lee)
**Duration:** 59 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01M60XN79M91E8M2PACWSB8V3X)

---

## Summary

An external technical lecture, recorded by Michael Bruck, on how "always-on" proactive agents are built — delivered by a speaker who introduces himself only as Lee and who says he previously worked at Cursor and now works on this architecture at what the transcript renders as SpaceX. The talk is the second in a series: the audience had built a simple model-calls-tools-in-a-loop harness the week before, and this session extends that into an agent that runs on a server, owns a cloud Linux machine, survives crashes, and can be woken by Slack messages, emails, meetings or scheduled routines rather than only by typing. It walks through the server/VM split, durable workflows, sub-agents, computer use, dynamic tool discovery, prompt caching, compaction, memory layering, auto-review and prompt-injection risk, then closes on where the speaker expects the field to go in six to twelve months. No Janus decisions, commitments or owners appear anywhere in the recording — the value is the architecture and operating patterns themselves.

## Where it ended

- Architecture, as it landed by the end: the agent loop runs on the server and the agent's Linux box is a disposable Firecracker VM; helpers are separate durable workflows; a single "send to user" tool is the only channel between client and server.
- Context, as it landed: keep the main agent's conversation as sparse as possible, push expensive work to sub-agents, store long outputs in files, and treat a prompt-cache miss as a bug rather than a cost nuisance.
- Closing takeaway one: system design and architecture matter more, not less, now that agents write much of the code — the speaker still reads the code he ships, explicitly against the view that you no longer need to.
- Closing takeaway two: the audience was told to rebuild a version of this harness themselves, since forks of the bot's code exist publicly and a GUI, sandbox and VM can be assembled around them.
- Closing takeaway three: engineers should learn roughly how LLMs are trained, the way a web developer learns how databases work, because product and harness decisions are shaped by model behaviour.
- Left unresolved by the speaker: how to evaluate agents that run for a month when models ship monthly, which memory representation wins, how to secure a harness against prompt injection, and the heuristic for when a proactive agent should speak versus stay quiet.

## 🏔️ Long horizon

- The speaker expects agents to move from running for hours or a day to running for weeks or months within the next six to twelve months, which changes how they must be trained and evaluated. (horizon: year)
- The speaker expects people and companies to get much better at writing down bespoke internal processes in a form agents can read, so that raw model capability becomes usable on real work. (horizon: year)
- The speaker's view is that every new product will need an agentic surface, or else exist as headless data that another agent consumes — the agentic layer becoming the new default the way a server, database and CRUD interface were in 2005. (horizon: year)

## Findings

- The defining break between a terminal harness and an always-on agent is where the loop runs: on a server, the agent survives a closed laptop, a restart and a crash, owns its own cloud Linux machine, and can be woken by Slack messages, emails, meetings or scheduled routines instead of only by typing.
- The agent loop belongs on the server, not inside the agent's own virtual machine, so the VM can be rebuilt or patched — for example for a zero-day Linux update — without taking down the agent or losing its state.
- Long-running agent work should sit on a durable workflow rather than a job queue: after an infrastructure failure a queue forces a replay of steps one to three, whereas a durable workflow resumes at step three. The speaker's team uses the open-source tool Temporal rather than rebuilding this.
- Sub-agents are what make a product feel like it has infinite context: expensive shell commands, screenshots and tool calls run inside a helper with its own fresh working memory, and only the result returns to the main agent's conversation.
- Loading every connector's tool schemas into the context window crowds out the actual conversation; popular harnesses now put only tool names in each message and let the model read the full schema from a file when it decides to use a tool.
- Prompt-cache stability is an engineering constraint, not a billing detail: tool definitions and system prompts are kept as static and in as fixed an order as possible, sections can be hashed so an A/B test does not reorder everyone else's prompt, and the server warms the cache while the user is still typing. A cache miss is treated as a bug.
- Compaction should be run while the provider's cache is still warm — roughly a ten to sixty minute window after the last turn — rather than when the user comes back, so the summary is produced cheaply and the user resumes from it.
- Agent memory is layered rather than monolithic: core facts about the user included in every prompt, dated logs of past conversations, ephemeral scratchpad notes that expire within the hour, and everything else left on disk for the model to grep and search. (confidence: medium)
- The retrieval ladder runs cheapest-and-most-reliable first: what the agent already knows, then a plugin, MCP server or API, then web search, then a browser on its own machine, then the full Linux desktop — and only when all of that fails does it interrupt the user.
- Automated review of every shell command by a separate model is now considered more secure than human approval, because approving hundreds of commands produces fatigue; in blind comparisons the model reportedly catches more than the human. (confidence: medium)
- Prompt injection from untrusted inputs is explicitly unsolved: an email in the inbox or an inbound webhook must not be handed to the model as though it were a user instruction, irreversible actions such as sending email should require user approval of a draft, and passwords should be kept outside model conversations entirely.
- Two smaller engineering observations from building the harness: if the model spends 90% of its time running shell commands for one particular job, build a dedicated tool for it — faster, and more legible to the humans reviewing how the product behaves; and descriptive error messages help agents recover just as they help humans, so error design is developer experience for agents too. (confidence: medium)
- The speaker's "delete the product" principle, carried from Cursor: assume today's models are the worst they will ever be, build as little as possible, and expect to rebuild the interface within six months — his own talk is substantially different from the one he would have given six months earlier. (confidence: medium)

## Tool mentions

- [[temporal]] — open-source durable-workflow engine used instead of rebuilding retry logic
- [[firecracker]] — microVM used for the agent's own Linux machine so it can be snapshotted and resumed
- [[grokbot]] — the always-on bot product whose harness the whole talk dissects
- [[openclaw]] — cited as the January usage pattern that exposed widespread prompt-cache misses
- [[cursor]] — named as where the speaker previously worked and where the delete-the-product principle came from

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

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed below.

- Michael Bruck: inferred from context; currently `michael-bruck`. Email michaelb@janusd.com is on no person page; michael-bruck is the parser's choice.
- Speaker 1 (Lee): could be more than one person; candidates: `lee-dung`, `lee-dunn`, `lee-howe`. Inferred from context; 3 people are called Lee.
- Speaker 2 (Lee): could be more than one person; candidates: `lee-dung`, `lee-dunn`, `lee-howe`. Inferred from context; 3 people are called Lee.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01M60XN79M91E8M2PACWSB8V3X)
