---
type: question
title: "Should Janus deploy single-tenant or multi-tenant, and on what basis does that v"
slug: should-janus-deploy-single-tenant-or-multi-tenant-and-on-what-basis-does
created: 2026-08-04
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-14T13:45:45.746349+00:00"
captured_by: bonaventure-wong
raised_by: jono-austin
sources: [2026-08-04-cto-update-data-sovereignty-engineering-insourcing]
related: [keppel]
---

# Should Janus deploy single-tenant or multi-tenant, and on what basis does that vary by market and by customer?

## Context

Jon's draft sovereignty paper treats tenancy as one of the two unsettled questions alongside data location, and the answer determines how many core hubs Janus needs and what each market's deployment actually costs to stand up. Tenancy drives infrastructure cost per market, the size of the per-market capital raise, the assurance story given to a regulated buyer, and whether a partner like Keppel can credibly run the platform as its own.

## Why This Matters

Tenancy drives infrastructure cost per market, the size of the per-market capital raise, the assurance story given to a regulated buyer, and whether a partner like Keppel can credibly run the platform as its own.

## Evidence

> Jon Austin: It's about settling on the multi. Single tenant question.

## Expected Answer

A documented position in the sovereignty paper setting the default tenancy model plus the criteria that force single-tenant, validated against at least one live customer scenario.

## Answer

Resolved 2026-11-26: Multi-tenant. Janus decided not to offer single-tenant or on-premise deployment. The platform stays multi-tenant, with the model held centrally and customers connecting to it. Market-level data residency is handled by the separate in-country data posture, not by tenancy.

Evidence: [[no-on-prem-or-single-tenant-offering]], [[no-on-premise-deployment-red-line]], [[in-country-data-and-model-localisation-posture]]

## Sources

- [[2026-08-04-cto-update-data-sovereignty-engineering-insourcing]]
