---
type: question
title: Should the Janus platform be delivered as an application rather than as a web-ba
slug: should-the-janus-platform-be-delivered-as-an-application-rather-than-as
created: 2026-08-31
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-16T10:03:40.041108+00:00"
captured_by: bonaventure-wong
raised_by: matthew-lai
sources: [2026-08-31-townhall-singapore-pipeline-global-hiring]
related: [prime-radiant]
---

# Should the Janus platform be delivered as an application rather than as a web-based product?

## Context

Matthew raised this while describing the delivery pipeline, portal and access model for clients. He leans toward application-based because of quality, speed and latency control, but explicitly deferred the call to a separate working session. It determines the product architecture, the security and infrastructure model for the cloud-hosted Prime Radiant master copy, how clients access the platform, and what the incoming backend and full-stack engineers are hired to build.

## Why This Matters

It determines the product architecture, the security and infrastructure model for the cloud-hosted Prime Radiant master copy, how clients access the platform, and what the incoming backend and full-stack engineers are hired to build.

## Evidence

> Matthew Lai: are we a web based or an application based?

## Expected Answer

An architecture decision record with the latency, security, access-control and client-deployment trade-offs assessed, owned by the platform and AI office leads.

## Answer

Resolved 2026-11-26: Yes. On 2026-08-31 Janus decided the platform is delivered as an application (desktop and mobile, still cloud-served), with web as one optional channel rather than the primary form factor.

Evidence: [[application-based-product-not-web-first]]

## Sources

- [[2026-08-31-townhall-singapore-pipeline-global-hiring]]
