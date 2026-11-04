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
meeting_qa_blocked_count: 5
meeting_qa_version: 1
meeting_qa_at: 2026-11-04T13:31:01Z
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.76
meeting_qa_blocked_on: "ambiguous_source, missing_transcript, person_merge"
fact_checked_at: 2026-11-04
fact_checked_claims: 12
digest_body_sha: 6beca1d1a1601b98
related: [cursor]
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

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources on 4 Nov 2026.

| Claim (speaker) | Check | Result |
|---|---|---|
| Temporal is an open-source tool for durable workflows, used here so the team does not have to rebuild distributed-systems retry logic from scratch (Speaker 1, unconfirmed, 15:47) | GitHub repository | **Confirmed.** Correct. The project's own GitHub repository describes Temporal as "a durable execution platform" whose server "executes units of application logic called Workflows in a resilient manner that automatically handles intermittent failures, and retries failed operations", and it is published under the MIT licence. Its documentation covers exactly the multi-step distributed case. [temporalio/temporal](https://github.com/temporalio/temporal); [Understanding Temporal](https://docs.temporal.io/evaluate/understanding-temporal) |
| With an ordinary job queue a crash forces a replay of the already-completed steps, whereas a durable workflow resumes at the step that failed (Speaker 1, unconfirmed, 15:47) | Vendor documentation | **Partly.** Right about the durable-workflow half, loose about the queue half. The vendor documentation says that after a crash "a new Worker fetches the Event History, replays the Workflow code against it to rebuild local state, and continues from the point of failure", so completed steps are not re-executed, though the code itself is replayed rather than literally resumed. Whether a job queue redoes finished work depends on how the job is written: the same vendor ships standalone activities as a job queue, and jobs split per step or made idempotent do not replay completed work. [Understanding Temporal](https://docs.temporal.io/evaluate/understanding-temporal); [temporalio/temporal](https://github.com/temporalio/temporal) |
| The agent's cloud Linux box runs as a Firecracker virtual machine, which makes it cheap to snapshot the machine state, shut it down and start it back up (Speaker 1, unconfirmed, 12:40) | Project docs and specification | **Confirmed.** Correct. The project's snapshotting documentation states that a snapshot "can be used for loading it later in a different Firecracker process, and the original guest workload is being simply resumed", and that loading maps the memory file MAP_PRIVATE so pages fault in on demand rather than being read up front. Its specification caps cold boot at 125 ms and virtual machine manager memory overhead at 5 MiB per microVM. One caveat the documentation flags: guest network connectivity is not guaranteed to survive a resume. [Snapshotting support](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md); [Firecracker specification](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md) |
| Reading a page's accessibility tree is a cheaper way for an agent to find buttons and links than screenshots or raw HTML (Speaker 1, unconfirmed, 35:58) | GitHub (Microsoft), Anthropic | **Unverified.** No source was cited for the finding. [playwright-mcp](https://github.com/microsoft/playwright-mcp); [Vision: resolution and token cost](https://platform.claude.com/docs/en/docs/build-with-claude/vision); [Browser Rendering accessibility tree endpoint](https://developers.cloudflare.com/changelog/post/2026-07-07-browser-run-accessibility-tree-endpoint/) |
| Model providers price cached input tokens at a large discount to uncached tokens, so keeping the prompt prefix stable is a direct cost lever (Speaker 1, unconfirmed, 35:58) | Vendor pricing docs | **Confirmed.** Correct, and by roughly an order of magnitude. As of 2026-11-04 Anthropic's documentation prices cache reads at 0.1x the base input token price (2.5% on Claude Fable 5.1 and Mythos 5.1, 5% on Opus 5.5 and Sonnet 5.5), and OpenAI's prompt-caching guide states a "Cache read charge: 0.1x uncached input (0.05x for GPT-6.1 Sol and GPT-6.1 Terra)". Cache writes, by contrast, cost more than base input. [Prompt caching](https://platform.claude.com/docs/en/docs/build-with-claude/prompt-caching); [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) |
| A provider's prompt cache stays warm for a limited window, roughly ten to sixty minutes, after which the conversation must be re-sent uncached (Speaker 1, unconfirmed, 44:52) | Vendor documentation | **Partly.** The band is in the right area but clips both ends. As of 2026-11-04 Anthropic's default cache lifetime is 5 minutes, below the stated range, with an optional 1 hour at extra cost. OpenAI quotes a 30-minute minimum lifetime for GPT-5.6 and later with an optional 12 hours, and for earlier models entries "typically remain active for around 5 to 10 minutes of inactivity, up to one hour", with extended retention up to 24 hours. So ten to sixty minutes describes the middle of the market, not the defaults or the long options. [Prompt caching](https://platform.claude.com/docs/en/docs/build-with-claude/prompt-caching); [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) |
| A current frontier model's context window is on the order of 200,000 tokens, which is what forces compaction on long-running agents (Speaker 1, unconfirmed, 44:52) | Vendor model documentation | **Wrong.** Out of date as of 2026-11-04: the common frontier figure is now about 1 million tokens, not 200,000. Anthropic's models overview lists a 1M token context window for every current model (Fable 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5), and Google's model documentation lists Gemini 4 Argon at 1M tokens. 200,000 was the typical figure in the 2024-2025 generations and now appears mainly as a comparison point. [Models overview](https://platform.claude.com/docs/en/docs/about-claude/models/overview); [Gemini models](https://aistudio.google.com/docs/models) |
| A separate model reviewing every shell command — "auto-review" — catches more problems than a human approving each command, because humans suffer approval fatigue (Speaker 1, unconfirmed, 04:27) | Lab research report | **Partly.** The automated side is measured; the comparison is not. A published report on auto-review of agent shell commands gives detection rates of 90.3% for unintended agent overreach, 99.3% for prompt injection and 96.1% for covert malicious tasks, while stopping for human approval roughly 200x less often than manual mode. No source opened here measures what share of unsafe commands a human approving each one actually catches, and the same report warns auto-review "should not be treated as a guarantee of security" because red-teaming found ways to mislead it. [Auto-review of agent actions without synchronous human oversight](https://alignment.openai.com/auto-review/); [Oversight Has a Capacity: Calibrating Agent Guards to a Subjective, Fatiguing Human](https://arxiv.org/abs/2606.08919) |
| Tool-call hallucination, which made early models unreliable at calling tools, is now largely a solved problem (Speaker 1, unconfirmed, 06:34) | arXiv benchmark papers | **Wrong.** The published benchmarks say otherwise. A 2026 evaluation of tool use on realistic multi-turn tasks found that across 57 models "no model achieves an accuracy of more than 15%, indicating a substantial gap in the robustness of LLMs' agentic ability". A re-run of package-hallucination testing on the 2026 frontier cohort measured rates of 4.62% to 6.10% and called this "not a retirement of the threat". Rates have fallen sharply since 2024, but the problem is not solved. [Benchmarking LLM Tool-Use in the Wild](https://arxiv.org/abs/2604.06185); [The Range Shrinks, the Threat Remains: Re-evaluating LLM Package Hallucinations](https://arxiv.org/abs/2605.17062) |
| Popular harnesses now use dynamic tool discovery — sometimes called the tool search tool — putting only tool names in context and loading full schemas on demand (Speaker 1, unconfirmed, 20:20) | Vendor API documentation | **Unverified.** No source was cited for the finding. [Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) |
| When OpenClaw became popular in January, its usage pattern was new to model providers and produced widespread prompt-cache misses that had to be fixed with harness changes (Speaker 1, unconfirmed, 42:56) | GitHub issue and pull request | **Partly.** The popularity-to-cache-miss link is documented, but the subscription-plan part comes from different reports. An issue opened on 2026-02-22 argues that "now that OpenClaw has many users, the total API volume from all users is too large for a single machine", so the shared prefix is cached separately per server and costs run "~5x higher than necessary"; that is framed as API billing, and it was closed the next day as a duplicate. Separate reports do tie cache misses to subscription limits, attributing them to specific harness behaviours (isolated cron runs, heartbeat and non-owner turns) rather than to popularity; one such fix was merged on 2026-10-17. [Issue 23715: 5x API costs due to ineffective prompt caching](https://github.com/openclaw/openclaw/issues/23715); [PR 175309: fix prompt cache misses on completion, heartbeat and non-owner turns](https://github.com/openclaw/openclaw/pull/175309); [Prompt caching reference](https://docs.openclaw.ai/reference/prompt-caching) |

### Open questions researched

| Question (speaker) | Check | Result |
|---|---|---|
| How can an agent that runs for a month be evaluated when new model versions ship every month? (Speaker 2, unconfirmed, 53:13) | Research org methodology post | **Partly answered.** The working answer is that nobody runs the month-long trial: evaluations use human task-completion time as a proxy and extrapolate. METR measures the task length a model completes with 50% reliability and fits a trend, reporting that "the time taken by human experts is strongly predictive of model success" and that this horizon has doubled roughly every 7 months, which is how month-long autonomy gets projected rather than tested. What the sources do not settle is how to validate a specific month-long agent against a model that will be superseded before the run finishes; that depends on facts the question does not give, such as whether the agent is pinned to one model version. [Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/); [Benchmarking LLM Tool-Use in the Wild](https://arxiv.org/abs/2604.06185) |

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

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.76
- Rationale: The digest is rich and well-calibrated: it correctly refused to invent Janus decisions/actions from what is an external lecture, both lessons it promoted (durable-workflows-for-long-running-agents, prompt-cache-stability-in-agent-harnesses) are already well-formed on disk and correctly sourced, and its own digest_quality notes transparently document a genuine source-transcript gap and unresolved speaker identity rather than papering over them. Two real gaps remain. First, and most important: a direct vault search (not surfaced by the candidate-context retrieval at all) found that Janus already has a live decision, decisions/prime-radiant-always-on-cloud-agent.md (2026-09-28, owner bonaventure-wong), committing Prime Radiant to exactly the 'always-on agent / openclaw pattern' architecture this lecture dissects in technical depth - neither that decision nor projects/prime-radiant.md lists this meeting as a source, even though two of the meeting's own promoted lessons already list prime-radiant as related. Second, two of the five tool mentions (firecracker, grokbot) remain dangling wikilinks with no vendor page, unlike temporal/cursor/openclaw which were correctly auto-stubbed from the digest's related[] list. Neither gap is fatal - decision is revise, not reject.
- Transcript coverage: partial
- Parser rerun recommended: true
- Recommended knowledge updates:
  - enrich_existing: decisions/prime-radiant-always-on-cloud-agent (0.75)
  - enrich_existing: projects/prime-radiant (0.65)
  - create_candidate: concepts/context-engineering (0.55)
- Rejected noise:
  - finding: No Janus adoption, evaluation, or relationship of any kind - purely incidental technical colour describing a third party's own infrastructure. Unlike temporal.md/cursor.md/openclaw.md (each tied to an actual Janus discussion, cost, or benchmark), there is no Janus angle here; the existing in-meeting wikilink is sufficient and a dedicated vendor page would not meet the bar.
- Review required:
  - person_merge: people/lee-dung.md - Speaker 1 introduces himself only as 'I'm Lee' with no surname, organisation detail beyond the disputed 'SpaceX,' or other identifying fact. The vault carries three people slugged lee-* (lee-dung, lee-dunn, lee-howe) plus two more surnamed Lee (gwendolin-lee, kara-lee) - a bare first name cannot select among them. The meeting note already correctly leaves this attendee unbound (people_review: pending, speaker_resolution: unresolved); this entry confirms none of attendees_resolved's speaker-1-lee should be auto-merged to any lee-*.md page without a curator decision or a Fireflies speaker-name fix.
  - person_merge: people/lee-dunn.md - Same ambiguity as Speaker 1 applies to the attendees_resolved speaker-2-lee entry. Transcript evidence (content continuity, the label flip at 46:11 and back at 58:31, and the final line at 58:47 repeating Speaker 1's opening sentence verbatim) strongly suggests Speaker 1 and Speaker 2 are the same physical lecturer mislabelled by Fireflies diarization, not two different people - which makes binding either label to a distinct lee-*.md page actively wrong, not merely uncertain. Do not merge to lee-dung, lee-dunn, or lee-howe.
  - ambiguous_source: sources/meetings/2026-10-28-always-on-agent-infrastructure-challenges.md - Fireflies speaker diarization for this talk is unreliable: the label flips from Speaker 1 to Speaker 2 at 46:11 mid-argument, flips back at 58:31, and the final Speaker 2 line at 58:47 repeats Speaker 1's opening sentence verbatim. Any future enrichment pass that cites 'Speaker 2 said X' as distinct from Speaker 1 should be treated with suspicion - this reads as one continuous lecturer.
  - ambiguous_source: vendors/grokbot.md (not yet created) - The product heard as 'GrokBot' (08:30, 18:40, 56:43) and the employer heard as 'SpaceX' (00:33, 11:33, 51:05) are both flagged by the digest itself as transcription-confidence risks. Given the speaker says he came from Cursor, 'SpaceX' is plausibly a mishearing of 'xAI' and 'GrokBot' may be xAI's actual 'Grok' assistant - a coherent and checkable hypothesis, but speculative. Do not create a vendor page under the heard name 'GrokBot,' and do not cite 'SpaceX' as this speaker's employer in any other vault page, without verifying against the original Fireflies audio/video.
  - missing_transcript: sources/meetings/2026-10-28-always-on-agent-infrastructure-challenges.md - The cached raw transcript genuinely skips [20:20]-[33:32] (~13 minutes), renders everything from [33:32] onward as an interleaved English/Czech bilingual export, and ends at [58:47] with the promised Q&A never captured. Confirmed against .state/fireflies-raw/2026-10-28-always-on-agent-infrastructure-challenges-01m60xn79m91e8m2pacwsb8v3x.md that this is a source-capture defect rather than a parser error. Recommend a Fireflies re-fetch before treating the current transcript as final.
