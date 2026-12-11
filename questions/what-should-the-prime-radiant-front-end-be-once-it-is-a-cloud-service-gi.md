---
type: question
title: "What should the Prime Radiant front end be once it is a cloud service, given tha"
slug: what-should-the-prime-radiant-front-end-be-once-it-is-a-cloud-service-gi
created: 2026-06-16
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-05T08:59:40.462407+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-16-ai-native-ceo]
related: [prime-radiant, claude-cowork, slack]
---

# What should the Prime Radiant front end be once it is a cloud service, given that most staff should not depend on Claude Cowork?

## Context

Today the only interface is Claude Cowork, which is expensive and not something the AI Office wants every employee dependent on. Slack was floated as one component but a GUI over the knowledge-base back end is still undesigned, and a full-stack hire is being sought for it. The interface choice drives the full-stack hiring brief, the API surface, and how far Prime Radiant can be rolled out beyond power users.

## Why This Matters

The interface choice drives the full-stack hiring brief, the API surface, and how far Prime Radiant can be rolled out beyond power users.

## Evidence

> Jehad Altoutou: And what is our front end going to look like?

## Expected Answer

A UI/UX design decision naming the primary surface (Slack, custom GUI, or both) and the back-end API contract it requires.

## Answer

Partial (2026-11-26): Several directions are recorded without a final contract. Slack was made the single staff front end for AI tooling, with Claude reached through the SDK underneath (2026-04-06). Prime Radiant is to become an always-on cloud agent with a persona-scoped interface combining chat, dashboards, settings and widgets (2026-09-28). It is positioned as an add-on to existing assistants such as Claude and Gemini rather than a standalone front-end app (2026-10-07). The client interface is to be settled by a customer-experience and persona analysis (2026-11-09). The back-end API contract is not recorded.

Evidence: [[slack-as-single-front-end-for-ai-tooling]], [[prime-radiant-always-on-cloud-agent]], [[prime-radiant-as-add-on-not-standalone-app]], [[prime-radiant-interface-decided-by-cx-analysis]], [[move-prime-radiant-off-laptops-to-aws]]

## Sources

- [[2026-06-16-ai-native-ceo]]
