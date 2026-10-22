---
type: lesson
title: "Agent actions on SaaS tools are bounded by the platform's permission model, not the agent's capability"
slug: agent-actions-bounded-by-platform-permissions
created: 2026-06-08
updated: 2026-06-08
captured_by: bonaventure-wong
audience: department
departments: [ai-office, office-of-ceo]
status: observed
stated_by: jehad-altoutou
sources: [2026-06-08-ai-native-ceo, sources/meetings/2026-06-08-ai-native-ceo-m93gj0.md]
related: [prime-radiant, claude-cowork, 2026-06-08-ai-native-ceo-m93gj0, claude]
confidence: high
---

# Agent actions on SaaS tools are bounded by the platform's permission model, not the agent's capability

## What happened

Google Calendar's permission model, not the assistant, is what limited the Singapore-trip reschedule: Claude can only update events the user organises, but it can respond to an event the user was invited to and that response notifies the organiser. Because Andrew organises the town hall, it stayed put and the rescheduled blocks overlapped it - the assistant reported this and the message went unread.

## Why it matters

Users read a partial result as 'the AI is not good enough' and abandon the workflow, when the real constraint is an API permission boundary with a documented workaround. That misdiagnosis slows adoption of exactly the tools the company is rolling out.

## The pattern

When an agent completes part of a task and leaves the rest, check the underlying API's permission model first - agents inherit the user's rights, not admin rights - and design the prompt around the permitted verb (respond-to-event notifies the organiser) rather than the desired one (update-event, organiser only). Also read what the agent reported back before judging it.

## Going forward

Prompt for the permitted action and include constraints explicitly ('do not move events I do not organise; write a note to the organiser instead'), and connect the vendor MCP rather than driving the web UI through the browser extension.

## Watch for

Availability analysis only covers the connected calendar unless invitees' calendars are shared within the domain; browser-driven fallbacks work from screenshots and guessed clicks and are unreliable.

## Source

- [[2026-06-08-ai-native-ceo]]

## Evidence

> **Jehad Altoutou** [13:07]: Because the only way to notify the organiser is just to write a note on the meeting.
