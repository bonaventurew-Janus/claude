---
type: lesson
title: Multi-hop reseller chains leave Janus with no escalation path
slug: multi-hop-reseller-chains-break-escalation
created: 2026-04-27
updated: 2026-04-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: andrey-timokhov
sources: [2026-04-27-it-ops-status-review]
related: [ingram-micro, microsoft-365, it-ops, microsoft]
confidence: high
---

# Multi-hop reseller chains leave Janus with no escalation path

## What happened

The Windows 11 Pro licence delay is caused by a broken automated workflow at Ingram, the Microsoft-certified distributor sitting behind reseller lw.com — Janus has no direct channel to Microsoft, and the stalled order blocks the Microsoft 365 licence request.

## Why it matters

When the supplier Janus pays is itself buying through another distributor, a failure two links away is invisible and unescalatable: Janus can only ask its reseller to ask someone else. Here that cost weeks on a routine licence order and cascaded into a second blocked request, and Bonaventure noted it was not the first time.

## The pattern

Procurement through a reseller-of-a-reseller converts a routine order into an opaque dependency with no escalation path and no service commitment Janus can enforce; dependent orders queued behind it turn a single stall into a chain of blocked work.

## Going forward

Map the actual supply chain behind each licensing and infrastructure vendor before committing, insist on a named escalation contact at the tier that actually fulfils, and avoid queueing dependent licence requests behind an order that is already stalled.

## Watch for

Vendors who describe the first transaction as an exception and promise it will be smooth afterwards; recurring automated-workflow failures; single orders that silently gate other requests.

## Source

- [[2026-04-27-it-ops-status-review]]

## Evidence

> Andrey Timokhov: the vendor that we pay, they don't really communicate directly with Microsoft. There's another vendor called Ingram
