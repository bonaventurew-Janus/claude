---
type: lesson
title: "A developer's request for your ID is a production authorisation"
slug: individual-oauth-grants-become-shadow-apps
created: 2026-05-25
updated: 2026-05-25
captured_by: bonaventure-wong
audience: department
departments: [ai-office, engineering, 2026-06-09-finance, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: observed
stated_by: andrey-timokhov
sources: [2026-05-25-it-meeting]
related: [it-ops, ai-office, hr]
confidence: high
---

# A developer's request for your ID is a production authorisation

## What happened

An HR holiday/vacation-request Slack app was running in production without IT's knowledge, authorised under Andrey's own credentials after a developer asked him for his ID for development purposes; Bonaventure had already rejected a real holiday request through it believing it was a test.

## Why it matters

Janus's AI Office builds internal apps and hands them to IT, so the handover boundary is a recurring event, not a one-off. Here the boundary was crossed invisibly: no install, no approval, no documentation, just one person's credentials quietly becoming the authorisation for a live HR workflow. The consequence was not theoretical - the CEO rejected a genuine holiday request because he assumed the app was a test, and IT could not see what the app was doing in its own workspace.

## The pattern

When a developer asks an administrator for their ID or a personal grant 'for development', that grant usually becomes the production authorisation and the app then bypasses every review gate. Personal OAuth grants are indistinguishable from approved integrations after the fact, which is exactly why the estate becomes unauditable.

## Going forward

Apps must not be authorised through individual credentials. Every app handed over by a building team arrives with install instructions, usage documentation and a policy check against the owning department, is authorised through a controlled service identity, and is announced in the relevant Slack channel at release. Existing connections should be audited and unapproved ones revoked before rebuilding.

## Watch for

Other apps already authorised under individual accounts in Slack and Google Workspace; departments treating a working app as approved because it has been in use for months; and app owners leaving the company with the authorisation still attached to their identity.

## Source

- [[2026-05-25-it-meeting]]

## Evidence

> **Andrey Timokhov** [08:56]: At some point he asked me for my idea because he said he will need it for development.
