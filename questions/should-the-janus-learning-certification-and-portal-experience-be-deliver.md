---
type: question
title: "Should the Janus learning, certification and portal experience be delivered as a"
slug: should-the-janus-learning-certification-and-portal-experience-be-deliver
created: 2026-08-27
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-11T09:06:22.842764+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-08-27-certification-programme-ceo-sync]
related: [digital-twin]
---

# Should the Janus learning, certification and portal experience be delivered as a native application across desktop, mobile and tablet, or as a browser-based web application?

## Context

The delivery mechanism for the single Janus portal is unsettled. Bonaventure leans to application-based for control over latency, UI behaviour and security authentication, since the browser cannot be controlled, and expects practical modules to be desktop-heavy. Steve owns the UI/UX and the device story across desktop, mobile and tablet alongside the digital twin, BIM model and dashboard. The answer determines the platform architecture, Steve's design scope, the authentication and security model, and whether latency-sensitive practical modules can run outside desktop at all. It also affects how external Keppel, partner and client users reach the certification content.

## Why This Matters

The answer determines the platform architecture, Steve's design scope, the authentication and security model, and whether latency-sensitive practical modules can run outside desktop at all. It also affects how external Keppel, partner and client users reach the certification content.

## Evidence

> Bonaventure Wong: Just keeping that in mind if this is going to be a web based or a platform based

## Expected Answer

An architecture decision agreed with Steve and the AI Office, naming target devices, the latency budget, and the authentication approach.

## Answer

Resolved 2026-11-26: Application-based. On 2026-08-31 Janus decided the platform is delivered as an application (desktop and mobile, still cloud-served), with web as one optional channel rather than the primary form factor.

Evidence: [[application-based-product-not-web-first]]

## Sources

- [[2026-08-27-certification-programme-ceo-sync]]
