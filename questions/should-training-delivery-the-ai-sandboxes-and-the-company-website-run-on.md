---
type: question
title: "Should training delivery, the AI sandboxes and the company website run on owned"
slug: should-training-delivery-the-ai-sandboxes-and-the-company-website-run-on
created: 2026-06-09
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-02T03:07:12.429509+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-09-it-meeting]
related: [company-website]
---

# Should training delivery, the AI sandboxes and the company website run on owned servers or in the cloud, and which department owns each?

## Context

Bonaventure asked whether any cloud hosting would sit separately from the business side. IT named three distinct workloads: the training platform, Michael Bruck's sandboxes (discussed as cloud in Singapore) and the company website, which Bonaventure said he did not know the process for because it sits with Marketing. The engineering server question was deferred to the incoming CTO from August onwards. The answer sets the IT capital and cloud budget from August, determines whether the company buys servers at all, and decides which department owns hosting for marketing and training workloads instead of leaving them unassigned.

## Why This Matters

The answer sets the IT capital and cloud budget from August, determines whether the company buys servers at all, and decides which department owns hosting for marketing and training workloads instead of leaving them unassigned.

## Evidence

> jdg-cr01 DXB Office: We did discuss that whether we should have that on the server versus on the cloud.

## Expected Answer

A hosting decision per workload (server versus cloud, and region) with a named owning department, taken with the incoming CTO and reflected in the IT budget.

## Answer

Partial (2026-11-26): The knowledge system's first cloud deployment runs on Hostinger (Malaysia) with AWS as the long-term platform, n8n is self-hosted on Hostinger for development, and training and certification run inside the single Janus portal. Whether the three workloads share or separate hosting, and the website's hosting, is not recorded.

Evidence: [[hostinger-first-aws-long-term-platform]], [[n8n-hosted-on-hostinger-for-development]], [[learning-delivered-through-single-janus-portal]]

## Sources

- [[2026-06-09-it-meeting]]
