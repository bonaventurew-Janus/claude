---
type: vendor
slug: n8n
title: N8N
created: 2026-06-04
audience: department
sensitivity: dept
stub: false
sources: [2026-04-06-n8n-and-nemo-claw-for-automation-and-agents, 2026-04-27-ai-native-ceo, 2026-04-06-ai-native-ceo]
captured_by: bonaventure-wong
status: active
confidence: 0.5
---
# N8N

n8n is the workflow automation platform Janus's AI Office has adopted as its core engine for workflow and workload automation. It was selected alongside [[nemo-claw]] (for running enterprise agents) as part of the AI Office's foundational operating stack, which sits on top of a Google + Anthropic core. Per Jehad's testing, n8n is reportedly already ISO 42001 aligned according to its own documentation, which fits Janus's broader ISO and AI-native-process agenda.

The n8n automation stack runs on Janus's own [[hostinger]] server (a Malaysia data center) as a fixed-cost hosting arrangement, chosen over alternatives whose DevOps overhead was deemed too high and expensive. The plan is to migrate n8n and related automation infrastructure off the development Hostinger server onto client-owned clouds (e.g. AWS) for production once an infrastructure/DevOps team exists, since clients will not let Janus touch their data on shared infrastructure.

The team intends to build reusable applets/workflows in n8n and is evaluating coding tools to author them — including testing [[openai-codex]] (GPT-5.5) against [[claude]] for how effectively each can build n8n workflows. n8n usage also surfaced an API-key governance gap: [[lysander]] was independently using [[claude]] (Claude Code) and n8n outside the AI Office's management.

## Sources

- [[2026-04-06-n8n-and-nemo-claw-for-automation-and-agents]] — `people/bonaventure-wong/sources/laptop/notes/2026-04-06-n8n-and-nemo-claw-for-automation-and-agents.md`
- [[2026-04-27-ai-native-ceo]] — `people/bonaventure-wong/meetings/2026-04-27-ai-native-ceo.md`
- [[2026-04-06-ai-native-ceo]] — `people/bonaventure-wong/meetings/2026-04-06-ai-native-ceo.md`
