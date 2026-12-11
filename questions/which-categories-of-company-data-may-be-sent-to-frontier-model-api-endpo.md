---
type: question
title: "Which categories of company data may be sent to frontier-model API endpoints, an"
slug: which-categories-of-company-data-may-be-sent-to-frontier-model-api-endpo
created: 2026-08-27
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-08T13:19:48.804549+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-08-27-softbank-shieldbase-ai-adoption-seminar]
related: []
---

# Which categories of company data may be sent to frontier-model API endpoints, and which must be restricted to self-hosted, open-source, or proxied models?

## Context

An audience member asked who owns data once endpoints to frontier models are opened and how it is safeguarded. Diego answered that zero-retention terms apply only to API and enterprise plans, that consumer front ends do use the data, and that each company must build its own policy and governance separating permitted from restricted data. No such classification was named as existing on the Janus side. Janus sells captured operating knowledge as an asset. Without a written rule on which classes of that knowledge may cross into a third-party model endpoint, the company risks exposing the very material it is trying to value and license, and cannot answer the same question when a client asks it during due diligence.

## Why This Matters

Janus sells captured operating knowledge as an asset. Without a written rule on which classes of that knowledge may cross into a third-party model endpoint, the company risks exposing the very material it is trying to value and license, and cannot answer the same question when a client asks it during due diligence.

## Evidence

> Speaker 1: So my question is, when we open endpoints to these models, who does the data belong to in the end

## Expected Answer

A written data-classification and model-routing policy naming which data classes may leave the company boundary, which model endpoints are approved per class, who approves exceptions, and how consumer front-end usage is prevented.

## Answer

Partial (2026-11-26): Related positions exist: Slack is the single AI front end (2026-04-06), non-technical access goes through a guarded containerised agent (2026-06-11), and any external Prime Radiant offering will map to the customer's own data classification (2026-11-10). Still missing: a written internal data-classification and model-routing policy naming permitted data classes, approved endpoints per class, the exception approver, and controls on consumer front-end use.

Evidence: [[slack-as-single-front-end-for-ai-tooling]], [[guard-non-technical-access-behind-containerized-agent]], [[align-external-offering-with-customer-data-classification]]

## Sources

- [[2026-08-27-softbank-shieldbase-ai-adoption-seminar]]
