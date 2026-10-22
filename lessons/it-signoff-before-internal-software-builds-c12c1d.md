---
type: lesson
title: Internal builds without IT sign-off become unsupportable patchwork
slug: it-signoff-before-internal-software-builds-c12c1d
created: 2026-06-17
updated: 2026-06-17
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-06-17-dubai-it-infrastructure-procurement-review]
related: [it-signoff-gate-for-internal-software-builds, retire-inhouse-leave-app-for-slack-marketplace, github, claude, hostinger, resend]
confidence: high
---

# Internal builds without IT sign-off become unsupportable patchwork

## What happened

The AI office's in-house leave application was reviewed via its GitHub repository using Claude and found to be a home-crafted prototype: not enterprise ready, no security integration, and stitched across Hostinger for hosting, Resend for email and a separate database platform, chosen for the builder's convenience rather than supportability. IT concluded it cannot take it on for application-level support, backups or hardening, and the team was never consulted on whether or how to build it.

## Why it matters

An adjacent team shipped a production-facing HR tool with no security layer and no supportable hosting story, then asked IT to inherit it. The cost lands twice: the build effort is wasted when the tool is dropped, and HR stays blocked for months on a capability that a marketplace app could have delivered in a day. As Janus adds AI-native teams that can build quickly, the ratio of unreviewed builds to reviewed ones only grows.

## The pattern

When a team that is measured on building is handed a problem, it builds. Unless an intake gate forces the build-versus-buy question and a security/supportability review before work starts, speed of construction converts directly into unsupported production surface owned by whoever is left holding it - usually IT.

## Going forward

Route every software request through IT-Ops before any build begins; require the business owner to state the problem and the cost of not solving it; check for an existing SaaS or marketplace option first; and treat build teams outside the core domain as external parties requiring IT sign-off on platform coverage, security and payment model.

## Watch for

Over-gating can stall genuine innovation and push teams to build in the shadows instead. Marketplace apps are not automatically safe either - they still need admin, payment and data-handling review, and Slack admin rights were themselves a blocker in this meeting.

## Source

- [[2026-06-17-dubai-it-infrastructure-procurement-review]]

## Evidence

> jdg-cr01 DXB Office [51:48]: So it's pretty much what he has built is a demonstration, a prototype. It's not really ready for production.
