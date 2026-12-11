---
type: question
title: "What user layers should the Janus mobile, tablet and desktop interface serve, an"
slug: what-user-layers-should-the-janus-mobile-tablet-and-desktop-interface-se
created: 2026-06-25
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-27T08:18:00.390080+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-25-steve-gray-cpo-role-and-data-platform-strategy]
related: []
---

# What user layers should the Janus mobile, tablet and desktop interface serve, and how should each layer's data be delivered dynamically?

## Context

Bonaventure opened this explicitly as a topic he wanted to expand, noting that Janus delivers through a small screen - mobile, tablet, desktop - to very different audiences: capital allocators, engineering teams, tenants, operators, and suppliers into the building. He also wants a team built around understanding the data, separate from the existing team that guarantees stability, SLA, audit and provenance. No answer was reached in the call. This is the core scope of the Chief Platform Officer role being offered and drives the product architecture: which personas get which views, how much is dynamic versus fixed, and how a Four Seasons, an airport and a shopping mall each get a materially different experience from the same model. Getting it wrong means building one dashboard for audiences with incompatible needs.

## Why This Matters

This is the core scope of the Chief Platform Officer role being offered and drives the product architecture: which personas get which views, how much is dynamic versus fixed, and how a Four Seasons, an airport and a shopping mall each get a materially different experience from the same model. Getting it wrong means building one dashboard for audiences with incompatible needs.

## Evidence

> jdg-cr02 DXB Office [45:22]: What are the different layers and different users that we can actually look at?

## Expected Answer

A platform design brief or product decision enumerating user personas, their layers, and the delivery mechanism for each, owned by the incoming Chief Platform Officer.

## Answer

Partial (2026-11-26): Partly set. The platform is delivered as an application on desktop and mobile, with web as an optional channel (2026-08-31). Steve Gray owns UI/UX and data presentation as Chief Platform Officer (2026-07-10, 2026-08-10), and the front end follows the dynamically generated demo approach (2026-07-13). For Prime Radiant, access is scoped by persona, for example building manager, asset manager and investor (2026-09-28), and the client interface is to be settled by a CX and persona analysis (2026-11-09). A full persona and layer list with a per-layer delivery mechanism is not recorded.

Evidence: [[application-based-product-not-web-first]], [[steve-gray-owns-ui-ux-and-data-presentation-layer]], [[steve-gray-chief-platform-officer]], [[live-generated-demos-as-platform-front-end-approach]], [[prime-radiant-always-on-cloud-agent]], [[prime-radiant-interface-decided-by-cx-analysis]]

## Sources

- [[2026-06-25-steve-gray-cpo-role-and-data-platform-strategy]]
