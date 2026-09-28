---
type: lesson
title: Calendar agents cannot move meetings you do not organise
slug: calendar-agents-cannot-move-meetings-you-do-not-own-488813
created: 2026-06-08
updated: 2026-06-08
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-06-08-ai-native-ceo-m93gj0]
related: [google-calendar, claude-cowork, gmail]
confidence: high
---

# Calendar agents cannot move meetings you do not organise

## What happened

An AI assistant with the Google Calendar connector can only move events the user organises. Bonaventure's request to reshuffle his 8-14 June calendar into Singapore hours partly failed: the Town Hall, organised by Andre, could not be moved, so the shifted meetings overlapped it. The assistant did report the refusal and drafted an email to the organiser, and the supported mechanism is to respond to the event - which notifies the organiser - rather than to update it.

## Why it matters

Rescheduling a travel week is one of the first real jobs an executive hands to an AI assistant, and a partial success that silently leaves overlaps looks like a failed tool. The limitation is a permission boundary in Google Calendar, not a model weakness, so no amount of prompting fixes it - but the notify-the-organiser path does.

## The pattern

Agent capability over shared systems is bounded by the user's own permissions on each object. Where the agent cannot act, the correct design is to have it act on the channel it does control - here, posting a note on the event, which notifies the organiser - and to say so explicitly in the prompt rather than assuming a clean result.

## Going forward

When asking an assistant to reshuffle a calendar, name the meetings that must not move, tell it to respond on any event it cannot move so the organiser is notified, and read its report before assuming the calendar is clean. Driving the calendar through the MCP connector rather than the browser is the supported path.

## Watch for

Availability analysis only sees calendars the assistant is connected to, so cross-person conflict detection is limited to the same workspace domain; and mass rescheduling of existing invites floods attendees with change notifications.

## Source

- [[2026-06-08-ai-native-ceo-m93gj0]]

## Evidence

> Bonaventure Wong: It said couldn't move. You're not the organiser. Ask the owner to reschedule those.
