---
type: question
title: "How should Janus build a single repository of all meeting audio, transcripts and"
slug: how-should-janus-build-a-single-repository-of-all-meeting-audio-transcri
created: 2025-11-17
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-15T13:35:11.833788+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2025-11-17-janus-digital-group-meeting]
related: []
---

# How should Janus build a single repository of all meeting audio, transcripts and AI outputs that is accessible across the company?

## Context

Bonaventure raised this while explaining that every meeting should be recorded and that captured material is both internal training input and, eventually, something to take external. Michael Bruck separately said integration with a shared knowledge base is one of his selection criteria for the note-taker standard, but no repository design was agreed. It determines the AI tool selection criteria, whether meeting capture becomes a durable company asset or is stranded per vendor, and what can eventually be productised externally. It also bears on the liability question, since the repository defines what is retained and who can reach it.

## Why This Matters

It determines the AI tool selection criteria, whether meeting capture becomes a durable company asset or is stranded per vendor, and what can eventually be productised externally. It also bears on the liability question, since the repository defines what is retained and who can reach it.

## Evidence

> Bonaventure Wong: how do we create a repository of all the audios and everything that we can have access across everything.

## Expected Answer

An architecture or platform decision naming where recordings, transcripts and derived outputs are stored, who can access them, and how the chosen note-taker feeds them.

## Answer

Partial (2026-11-26): Fireflies is the group standard recorder (2026-01-05), tools that block audio export are disqualified (2025-12-11), and meetings are stored once at department level under sources (2026-07-20). But a later decision makes standardisation conditional on Singapore data residency. Still missing: a final platform decision with access rules.

Evidence: [[fireflies-is-the-group-standard-recording-tool]], [[reject-closed-ai-tools-that-block-audio-export]], [[meetings-stored-at-department-level-under-sources]], [[meeting-recording-must-meet-singapore-data-residency]]

## Sources

- [[2025-11-17-janus-digital-group-meeting]]
