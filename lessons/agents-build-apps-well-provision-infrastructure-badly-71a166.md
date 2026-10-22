---
type: lesson
title: Agents build applications well and provision cloud infrastructure badly
slug: agents-build-apps-well-provision-infrastructure-badly-71a166
created: 2026-06-11
updated: 2026-06-11
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: michael-bruck
sources: [2026-06-11-ai-native-stack-intro-jono-austin]
related: [cloudflare, janus-website-rebuild, aws, ai-native-transformation, claude]
confidence: high
---

# Agents build applications well and provision cloud infrastructure badly

## What happened

Claude is strong at application and document work but repeatedly fails at cloud infrastructure provisioning - Janus could not get it to stand up cloud instances, CloudFront and Vercel - whereas Cloudflare Workers deployments have worked consistently for Jono and Terraform generation works but needed a human team to clean up.

## Why it matters

It tells Janus where to spend agent time and where to spend human money. Assuming an agent can stand up the cloud estate burns tokens and stalls projects; choosing a simpler target platform turns the same work into a reliable one-shot. It also justifies hiring a platform engineer rather than waiting for more model capacity.

## The pattern

Agent reliability tracks how deterministic and well-represented the target surface is. Application code, markup and documents are abundant and verifiable; multi-service cloud provisioning is stateful, account-specific and full of quota and console gotchas, so it stays a human-architected job with agent assistance.

## Going forward

Prefer simple deployment targets (Cloudflare Workers, static hosting, a small number of managed services) for agent-built projects, keep a human architect on multi-cloud and sovereignty decisions, and treat agent-generated Terraform as a first draft to be reviewed.

## Watch for

Over-engineered architectures that quietly run into thousands of dollars a month; agents confidently producing provisioning plans that fail late; the gap closing as tooling improves, which would change the recommendation.

## Source

- [[2026-06-11-ai-native-stack-intro-jono-austin]]

## Evidence

> **jdg-cr02 DXB Office** [32:44]: when it gets into the sort of infrastructure piece, it's not very good.
