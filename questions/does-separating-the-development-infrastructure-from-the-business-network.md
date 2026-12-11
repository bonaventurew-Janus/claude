---
type: question
title: Does separating the development infrastructure from the business network require
slug: does-separating-the-development-infrastructure-from-the-business-network
created: 2026-07-20
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-26T08:28:00.843113+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]
related: []
---

# Does separating the development infrastructure from the business network require Janus to leave its current Dubai premises, or can it be achieved with VLANs on a shared network?

## Context

Andrey answered that Janus does not currently own a network at all, so segregation is a later question, and noted the choice is between VLANs and physical separation. Bonaventure connected it to the lease, saying roughly a year and a half remains and that having a Janus LAN would mean either leaving or converting the current premises into a business-only site. It links a security architecture choice to a real-estate commitment with a defined expiry, so the decision has to be made before the lease decision rather than after, and it affects where development infrastructure can be hosted.

## Why This Matters

It links a security architecture choice to a real-estate commitment with a defined expiry, so the decision has to be made before the lease decision rather than after, and it affects where development infrastructure can be hosted.

## Evidence

> Speaker 2: "Do you think we need to segregate the networks from development infrastructure and then business side"

## Expected Answer

A network architecture decision paired with the lease position, specifying whether segregation is achieved by VLAN or by physical separation and what premises that implies.

## Answer

Partial (2026-11-26): On 2026-06-17 development infrastructure was ruled out of the Dubai WeWork office: Janus took only the dedicated floor-8 SSID and deferred the wired VLAN package. From 2026-09-01 new technical hires are based outside Dubai, and on 2026-09-15 the company chose to stay in Dubai and build an offshore tech hub instead. So separation is being done by locating development elsewhere rather than by VLANs, but no explicit VLAN-versus-relocation ruling is recorded.

Evidence: [[no-development-infrastructure-in-dubai-office]], [[wework-dedicated-wifi-floor-8]], [[new-technical-headcount-outside-dubai]], [[stay-in-dubai-pursue-tech-hub-compromise]]

## Sources

- [[2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]]
