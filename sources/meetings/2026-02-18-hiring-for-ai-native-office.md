---
type: source
source_type: meeting
title: Hiring for the AI-Native Office
slug: 2026-02-18-hiring-for-ai-native-office
created: 2026-02-18
captured_by: bonaventure-wong
attendees: [michael-bruck, bonaventure-wong]
duration_min: 25
fireflies_id: 01KHQNXA2ZRENDQQRWJAV2X3NZ
audience: department
departments: [ai-office, office-of-ceo]
dept_scope: [ai-office, office-of-ceo]
sensitivity: dept
task_tracker: none
parser_version: 6
summary: Bonaventure Wong and Michael Bruck scoped the first hire into the AI-Native Office and rewrote the shape of the role
topics: [hiring, role-definition, ai-native-office, candidate-screening, tool-evaluation, recruiter-sourcing, document-parsing]
decisions: [ai-office-first-hire-not-senior, ai-office-hire-requirements, developer-candidates-must-have-github-id, multiple-tech-recruiters-in-parallel, job-descriptions-owned-by-hiring-individuals]
action_items_count: 2
confidence_overall: high
original_title: hiring for AI Native office
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.88
meeting_qa_version: 1
meeting_qa_at: 2026-11-06T08:28:44Z
parsed_at: 2026-09-28T13:20:39Z
meeting_qa_blocked_count: 1
meeting_qa_blocked_on: topic_merge
related: [ai-native-office]
---

# Hiring for the AI-Native Office

**Date:** 2026-02-18
**Attendees:** [[michael-bruck]], [[bonaventure-wong]]
**Duration:** 25 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KHQNXA2ZRENDQQRWJAV2X3NZ)

---

## Summary

Bonaventure Wong and Michael Bruck scoped the first hire into the AI-Native Office and rewrote the shape of the role. They agreed the seat is deliberately not senior: harder engineering work will be borrowed from the existing engineering team, so the hire only needs roughly two years of experience plus a computer science or software engineering degree, working Python and JavaScript, and demonstrated personal initiative with AI coding tools such as Cursor. They explicitly ruled out an AI-researcher or LLM-training profile and tabled model fine-tuning as a later capability rather than a hiring requirement, so Michael will cut down the kitchen-sink job description he circulated earlier and iterate it with Bonaventure. The driving rationale for the hire is that evaluating AI tools cannot be automated - a human has to actually use each tool - and Michael's evaluation backlog keeps growing, so the pair agreed the work needs to be broken into an ordered, tiered filter workflow. On sourcing they decided to run several tech recruiters in parallel because each fishes in a different pool; Michael meets recruiter Shanley on Friday, and an HR joiner arriving the same week will cover hiring admin rather than searches, with job descriptions staying with the hiring individuals against a shared template. Bonaventure demonstrated his own AI screening setup - templates plus a weighted candidate scorecard he is still tuning - and reported that PDF CVs parse badly into LLMs while Word documents preserve the structure the templates depend on.

## Decisions

- [[ai-office-first-hire-not-senior]] — First AI-Native Office hire is a junior seat, not a senior one
- [[ai-office-hire-requirements]] — AI-Native Office hire profile: CS or software engineering degree, ~2 years, hands-on AI tooling
- [[developer-candidates-must-have-github-id]] — Require a GitHub ID as a first-pass screen for engineering candidates
- [[multiple-tech-recruiters-in-parallel]] — Run multiple tech recruiters in parallel rather than consolidating on one
- [[job-descriptions-owned-by-hiring-individuals]] — Job descriptions stay with the hiring individual; HR supplies a template

## Action items

- [ ] @michael-bruck Rewrite AI-Native Office engineer JD to the junior profile (due: 2026-02-19; raised by @bonaventure-wong)
  - Why: The original JD is a kitchen-sink document pitched at a senior profile. The role was rescoped to a junior seat (about two years, CS or software engineering degree, Python and JavaScript, hands-on with Cursor), so the JD must be rewritten before it goes to recruiters.
  - Definition of done: Trimmed JD shared with Bonaventure Wong and iterated at least once between the two of them.
  - Depends / related: Depends on the junior-seat decision and the agreed skill profile; input required from Bonaventure Wong. Feeds the external tech recruiters already sourcing.
  - Owner reasoning: Michael wrote the original JD and made an explicit first-person commitment to revise it, then added that he would work on it the next day; Bonaventure asked for the trim but did not take the work.
  - Parent task hint: AI-Native Office first engineering hire
  - Dedupe search terms: job description, AI-Native Office, engineer hire, Michael Bruck, JD rewrite
  - Evidence: Michael Bruck: I'll take the JD and just tone it down, trim it down a bit. Quite a bit.
- [ ] @michael-bruck Define a tiered evaluation workflow with ordered filters (raised by @bonaventure-wong; owner confidence: medium)
  - Why: Evaluation cannot be automated end to end - a human must use the tool - and the backlog is growing. Ordering cheap, binary filters ahead of hands-on work is the only lever available before the new hire lands.
  - Definition of done: A documented, ordered filter sequence stating the criteria applied at each stage and the drop-out rule before human hands-on evaluation.
  - Depends / related: Depends on Michael Bruck's existing evaluation backlog and the agreed GitHub ID screening rule. Related to the AI-Native Office first engineering hire, who is expected to absorb this work.
  - Owner reasoning: Direct delegation from Bonaventure to Michael in the second person; Michael agreed the breakdown was feasible but never explicitly committed to producing the workflow itself, so ownership is clear while the commitment is softer.
  - Parent task hint: AI-Native Office tool evaluation programme
  - Dedupe search terms: evaluation workflow, filter sequence, tool evaluation, AI-Native Office, evaluation backlog
  - Evidence: Bonaventure Wong: You kind of put together a workflow for the evaluation. First filter and what's the next filter and then next.

## 🎯 This week

- @michael-bruck Iterate the trimmed job description with Bonaventure over the coming days rather than treating the first draft as final.
- @michael-bruck Meet tech recruiter Shanley on Friday, rescheduled from earlier in the week, to open an additional sourcing channel.
- @bonaventure-wong Complete the first-pass screen of roughly five financial control candidates using the AI screening template and weighted scorecard.

## 🏔️ Long horizon

- Fine-tuning a model to Janus's own needs is retained as a technique the company may apply later, but is explicitly tabled and deliberately excluded from the first AI-Native Office hire's required profile. (owner: @michael-bruck)
- Grow the AI-Native Office by borrowing advanced engineering capability from the engineering team rather than building a senior bench inside the AI office first. (owner: @michael-bruck; horizon: quarter)
- Scale the investment one-pager research structure from the current six to ten countries up to twenty or thirty, relying on the templated structure rather than manual production. (owner: @bonaventure-wong)

## Findings

- Evaluating AI tools cannot be automated away - a human has to actually use each tool to judge it - which makes hands-on evaluation the throughput bottleneck of the AI-Native Office and the primary justification for the first hire. (stated by @michael-bruck)
- PDF is a poor source format for LLM document workflows: the heading and structure information Word carries is lost, so template-driven extraction duplicates content and produces unreliable output. Word or docx should be used as the source format instead. (stated by @bonaventure-wong)
- Bonaventure's AI screening setup - prompt templates plus a weighted candidate scorecard that ranks applicants - lets him clear a first filter without reading CVs in detail, so his attention goes only to the top-ranked candidates and to shaping the interview questions. (stated by @bonaventure-wong; confidence: medium)
- An HR joiner arriving around Friday will cover hiring admin only - not candidate searches and not job description authoring - so sourcing and role definition stay with the hiring managers and the external recruiters. (stated by @bonaventure-wong; confidence: medium)
- The original AI-Native Office job description was deliberately maximalist - both called it a kitchen sink - because it listed work the hire would grow into rather than experience required on day one, which is why it reads as far more senior than the seat actually is. (stated by @michael-bruck; confidence: medium)

## Open questions

- How should the weightings in the candidate scorecard be set so the ranking reliably surfaces the strongest candidates? (raised by @bonaventure-wong)
- When an AI assistant reaches for locally licensed applications to process documents, what are the licensing and compliance implications for Janus? (raised by @bonaventure-wong)

## Blockers

- Michael's evaluation backlog keeps growing because hands-on evaluation cannot be automated, which is holding up AI-Native Office throughput and driving the urgency of the hire. (blocks: [[michael-bruck]]; owner: @michael-bruck)

## Tool mentions

- [[cursor-ide]] — named as tooling the AI-Native Office hire must already be comfortable using
- [[github]] — candidate GitHub ID adopted as a first-pass screening filter for developers
- [[claude]] — the engine behind Bonaventure's CV-screening prompt templates and scorecard
- [[microsoft-word]] — preferred source format for LLM document workflows because it preserves heading structure

## Topics

- hiring
- role-definition
- ai-native-office
- candidate-screening
- tool-evaluation
- recruiter-sourcing
- document-parsing

## Related

- Person: [[shanley]] — external tech recruiter, meeting rescheduled to Friday as an additional sourcing channel
- Vendor: [[cursor-ide]] — named as required tooling in the hire's skill profile
- Vendor: [[github]] — used as the first-pass developer screening filter
- Vendor: [[claude]] — runs the CV screening templates and scorecard
- Project: [[investment-one-pager]] — templated research structure discussed as a scaling example at the end of the meeting
- Concept candidate: Weighted Candidate Scorecard — Bonaventure's ranking mechanism for first-pass candidate screening, described in operational detail

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KHQNXA2ZRENDQQRWJAV2X3NZ)

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.88
- Rationale: Read the full 222-line transcript against the new parser manifest line by line: all five decisions, both action items, all five findings, the blocker, both open questions, this-week and long-horizon items are supported by transcript evidence with no fabrication or misattribution, and both attendees are unambiguous fireflies-labelled internal speakers. The rerun genuinely fixed the two defects the prior QA named: it no longer re-promotes the two lesson-grade findings (they already exist as canonical lessons, so promote_to_lesson=false, correctly avoiding new duplicates), and the Word tool mention is now bound to the real vendors/microsoft-office page instead of the phantom microsoft-word slug. What remains is bounded, mechanical vault cleanup outside the parser's control: vendors/microsoft-office.md does not yet list this meeting as a source even though the digest now points at it; two hash-suffixed lesson pages (duplicates of the canonical PDF and evaluation-bottleneck lessons) are still live in the vault; and two separately worded open-question pages about AI tooling invoking locally licensed apps, both sourced to this same meeting, were never merged. None of these require touching the note's own content.
- Transcript coverage: full
- Applied:
  - linked vendors/microsoft-office.md to sources/meetings/2026-02-18-hiring-for-ai-native-office.md
- Recommended knowledge updates:
  - link_only: vendors/microsoft-office (0.85)
  - archive_noise: lessons/llm-document-workflows-avoid-pdf-source-597418 (0.95)
  - archive_noise: lessons/tool-evaluation-is-the-human-bottleneck-870549 (0.95)
- Review required:
  - topic_merge: questions/when-an-ai-assistant-reaches-for-locally-licensed-applications-such-as-w.md - Overlaps with questions/when-an-ai-assistant-reaches-for-locally-licensed-applications-to-proces.md — both are open questions about AI tooling invoking locally licensed desktop apps, sourced only to this meeting, created by different parse passes on 2026-09-24 and 2026-09-26 with different wording. Needs a curator to pick the canonical slug, merge the context/evidence from both, and archive or redirect the other rather than leaving two live open-question pages for one unanswered question.
