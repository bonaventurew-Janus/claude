---
type: question
title: "For non-technical users, should the AI Office hand-hold people through GitHub an"
slug: for-non-technical-users-should-the-ai-office-hand-hold-people-through-gi
created: 2026-04-06
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-26T13:21:00.922086+00:00"
captured_by: bonaventure-wong
raised_by: michael-bruck
sources: [2026-04-06-ai-native-ceo]
related: [github, slack]
---

# For non-technical users, should the AI Office hand-hold people through GitHub and skills, or hide that complexity entirely behind a simpler interface, and is the AI Office therefore a consultancy or a platform team?

## Context

Skills live in a GitHub repository that Michael conceded is not suitable for non-techies, and with roughly 1,300 skills available, policing unauthorised modification is impractical. This sits directly behind the Slack front-end direction agreed in the same conversation. It defines the AI Office's own operating model and headcount shape. A consulting posture scales with people, a platform posture scales with engineering, and the choice determines whether the office can serve 30 to 60 offices at all.

## Why This Matters

It defines the AI Office's own operating model and headcount shape. A consulting posture scales with people, a platform posture scales with engineering, and the choice determines whether the office can serve 30 to 60 offices at all.

## Evidence

> jdg-cr02 DXB Office: Simplify this for non software engineers or our job is to be the consultants

## Expected Answer

An explicit operating-model decision plus an access and permission design for the skills repository, stating what non-technical users can see and modify.

## Answer

Partial (2026-11-26): The 2026-06-11 decision hides the complexity. Non-technical staff reach the memory system through a sandboxed, containerized agent surfaced in Slack, not Claude Cowork or GitHub directly. Earlier, training beyond basic tool usage was placed outside the AI Office (2026-01-05), which points towards a platform/policy role rather than a consultancy, but that framing is not explicitly settled.

Evidence: [[guard-non-technical-access-behind-containerized-agent]], [[tool-training-sits-outside-the-ai-office]]

## Sources

- [[2026-04-06-ai-native-ceo]]
