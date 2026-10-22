---
type: lesson
title: Agents build applications well and provision cloud infrastructure badly
slug: agents-build-apps-well-provision-infrastructure-badly-478705
created: 2026-06-11
updated: 2026-06-11
captured_by: bonaventure-wong
audience: department
departments: [ai-office, office-of-ceo]
status: observed
stated_by: michael-bruck
sources: [2026-06-11-meeting-discussion-with-jon]
related: [cloudflare, janus-website-rebuild, ai-native-transformation, claude]
confidence: high
---

# Agents build applications well and provision cloud infrastructure badly

## What happened

Claude is strong at application and document work but repeatedly fails at cloud infrastructure provisioning — Janus could not get it to stand up cloud instances, CloudFront and Vercel for a website stack — whereas Cloudflare Workers deployments have worked 100% of the time for Jono, and Terraform generation works but needed a human team to fine-tune and clean up.

## Why it matters

It tells Janus where to spend agent time and where to spend human money. Assuming an agent can stand up the cloud estate leads to burned tokens and stalled projects; choosing a simpler target platform converts the same work into a reliable one-shot. It also justifies the platform-engineering hire rather than assuming more model capacity closes the gap.

## The pattern

Choose the deployment target that minimises provisioning surface — Cloudflare Workers, S3 plus a couple of Lambda functions, static HTML — instead of the architecturally impressive one. Over-engineering is the failure mode for both experienced cloud engineers and LLMs; simplicity is what makes agent-built infrastructure work. LLMs are also poor at genuine trade-offs and carry vendor bias, so cloud-agnostic design needs a human architect.

## Going forward

Default new Janus web and edge workloads to Cloudflare Workers and static HTML; keep a human platform engineer accountable for multi-cloud and sovereignty architecture rather than delegating it to a model.

## Watch for

Jono's counter-example is that Terraform generation does work, so the boundary is fuzzy and moving; re-test after major model releases. Also watch cost blow-out from the over-engineered pattern — a multi-AZ EC2/RDS design can cost USD 2,000 a month to run a single website.

## Source

- [[2026-06-11-meeting-discussion-with-jon]]

## Evidence

> jdg-cr02 DXB Office [33:04]: It's not very good.
