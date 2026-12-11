---
type: question
title: "Does Janus need a traditional CRM at all, or should its AI-native stack - Slack"
slug: does-janus-need-a-traditional-crm-at-all-or-should-its-ai-native-stack-s
created: 2026-04-27
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-09-28T08:19:30.592187+00:00"
captured_by: bonaventure-wong
raised_by: andrew-soane
sources: [2026-04-27-marketing-ceo-go-to-market-sync]
related: [ai-native, slack, claude, hubspot, pipedrive, fireflies]
---

# Does Janus need a traditional CRM at all, or should its AI-native stack - Slack as hub, Fireflies as capture, internal agents writing to whatever system of record is chosen - be the single source of truth?

## Context

Andrew has written a requirements document, Michael Bruck has added technical requirements, and six candidate vendors are agreed with a plan to shortlist three via Claude research and run an RFQ over the following weeks. Bonaventure countered that HubSpot and Pipedrive are functionally awkward, that Janus's data is richer than a CRM data model, and that most CRMs cannot ingest from or extract to Slack and Fireflies because they are not AI-native. The question was explicitly parked for a week. It decides whether Janus buys a system of record or builds one on its own agent stack, which sets the integration surface for the AI team, the shape of the ISO repository-of-truth project, marketing's ability to attribute spend, and whether sales forecasting comes from a vendor tool or from finance.

## Why This Matters

It decides whether Janus buys a system of record or builds one on its own agent stack, which sets the integration surface for the AI team, the shape of the ISO repository-of-truth project, marketing's ability to attribute spend, and whether sales forecasting comes from a vendor tool or from finance.

## Evidence

> Andrew Soane: It sounds like you're saying you don't think we need a CRM.

## Expected Answer

A decision from the Monday Bonaventure-Andrew session stating a direction - build on the internal stack, or shortlist and RFQ named vendors - plus the requirement set it was judged against, ideally backed by the Claude vendor assessment against the agreed requirements list.

## Answer

Resolved 2026-11-26: Janus did adopt a CRM rather than relying on the agent stack alone. The 2026-06-11 discussion selected Twenty, an open-source, headless-capable CRM, over Salesforce/HubSpot; the 2026-06-24 town hall made the chosen CRM the single source of truth for client data, linked into the Slack/Claude layer; and by 2026-08-24 a CRM was live but licence expansion was frozen until automatic capture proves value. The 2026-07-27 decision keeps reasoning in Prime Radiant, with the CRM holding facts only. What the Bonaventure-Andrew Monday session itself concluded is not recorded.

Evidence: [[twenty-crm-over-salesforce]], [[crm-as-single-source-of-truth-for-client-data]], [[no-new-crm-licences-until-capture-proves-value]], [[prime-radiant-canonical-store-of-reasoning]], [[crm-selection]]

## Sources

- [[2026-04-27-marketing-ceo-go-to-market-sync]]
