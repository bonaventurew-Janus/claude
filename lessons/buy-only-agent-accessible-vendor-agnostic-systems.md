---
type: lesson
title: "Buy only agent-accessible, vendor-agnostic systems"
slug: buy-only-agent-accessible-vendor-agnostic-systems
created: 2026-09-28
updated: 2026-09-28
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline]
related: [meos, model-context-protocol, prime-radiant]
confidence: high
---

# Buy only agent-accessible, vendor-agnostic systems

## What happened

Any third-party system Janus buys or builds on must be accessible to AI agents and must not lock Janus into one vendor's ecosystem; a system with no agentic upgrade path is a serious problem.

## Why it matters

Janus deliberately made sure every third-party service it touches can be reached by an AI agent, and that choice is now a competitive asset it can sell as advice to partners like Endora who are building a firm from scratch. The counter-example inside Janus is the MEOS HR system, which has no API or MCP server and therefore has to be driven through browser automation — slower, more fragile, and unchangeable until a future MEOS release.

## The pattern

Treat agent accessibility (API or MCP server) and model agnosticism as procurement gates, not as nice-to-haves. Any system that cannot be reached programmatically becomes a permanent tax on automation, because the vendor's roadmap, not yours, controls when it can be fixed.

## Going forward

Apply an explicit procurement check to new tooling: does it expose an API or MCP server, and does it avoid locking us into a single model or vendor ecosystem? Record exceptions like MEOS with the workaround and the release that would remove it.

## Watch for

Vendors are starting to answer this by replacing their UI entirely with a chatbot over MCP. That is not sufficient — users also need a dashboard and settings surface they can inspect, or they feel they have lost control.

## Source

- [[2026-09-28-ceo-roundtable-platform-unbundling-singapore-pipeline]]

## Evidence

> jdg-cr03 DXB Office: It has to be agnostic by itself. It can't be on the vendors ecosystem and so on.
