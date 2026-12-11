---
type: question
title: What is the fallback if Fireflies keeps failing - a second vendor or a Janus-bui
slug: what-is-the-fallback-if-fireflies-keeps-failing-a-second-vendor-or-a-jan
created: 2026-06-08
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-28T13:20:44.604846+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-08-townhall]
related: [fireflies]
---

# What is the fallback if Fireflies keeps failing - a second vendor or a Janus-built transcription service on an open-source model?

## Context

Raised after the app repeatedly hung before recording and following a couple of months of instability. The discussion noted that voice-to-text itself is available open source through Whisper and that the hard part is authorisation, logins and permissions, and that Janus intends to orchestrate these tools and deliver them to clients in the marketplace. The same tool chain is meant to be resold as a service, so a third-party outage becomes a Janus service failure rather than an internal inconvenience. It is a build-versus-buy call with a cost, a security surface and a product dependency attached.

## Why This Matters

The same tool chain is meant to be resold as a service, so a third-party outage becomes a Janus service failure rather than an internal inconvenience. It is a build-versus-buy call with a cost, a security surface and a product dependency attached.

## Evidence

> 9 Battery Road - 8C: You know, we need some kind of backup, I think guys.

## Expected Answer

A build-or-second-vendor decision with a contingency plan for swapping capture tools in and out, including who owns the authorisation and permissions layer if built in-house.

## Answer

Resolved 2026-11-26: The fallback is a Janus-owned recording layer: on 2026-07-20 Janus decided not to standardise on Fireflies or any comparable recorder unless it hosts data in Singapore, and to pursue its own recording setup or a provider that allows a Singapore-hosted build, since commercial recorders are assembled from underlying speech-recognition services. Fireflies remains the group standard until replaced centrally, with DingTalk approved only for Beijing Chinese-language recordings.

Evidence: [[meeting-recording-must-meet-singapore-data-residency]], [[fireflies-is-the-group-standard-recording-tool]], [[dingtalk-approved-only-for-beijing-chinese-recordings]]

## Sources

- [[2026-06-08-townhall]]
