---
type: decision
title: Apps handed to IT must ship with install and usage docs and a policy check
slug: app-handover-requires-docs-and-policy-check
created: 2026-05-25
updated: 2026-10-02
departments: [ai-office, engineering, finance, hr, iso, it-ops, marketing, office-of-ceo, pm, training]
status: resolved
owner: andrey-timokhov
decided_by: bonaventure-wong
sources: [2026-05-25-it-meeting]
related: [remove-and-reonboard-unapproved-slack-app, internal-tool-handover-is-a-one-page-install-guide, it-signoff-gate-for-internal-software-builds, slack]
audience: department
captured_by: bonaventure-wong
confidence: medium
---
# Apps handed to IT must ship with install and usage docs and a policy check

## Decision

Any application the AI Office hands over to IT must arrive with installation and usage documentation, be checked against the relevant department's policy before release, and be announced to users in the appropriate Slack channel.

## Why

The unapproved holiday-request app arrived with no install instructions, no usage guidance and no policy review, which is precisely why nobody in IT knew what it was doing. Bonaventure set the handover contract: the building team supplies how to install and how to use it; IT checks compliance with the owning department's policy; then it is released and announced. This makes the release a controlled event rather than a silent OAuth grant.

## Evidence

> **Bonaventure Wong** [09:45]: Just make sure it's compliant the policy with that related.

## When

2026-05-25 · meeting [[2026-05-25-it-meeting]] · decided by [[bonaventure-wong]] · owned by [[andrey-timokhov]]

## Implications

- (to be populated by the owner)

## Sources

- [[sources/meetings/2026-05-25-it-meeting|2026-05-25-it-meeting]] — `sources/meetings/2026-05-25-it-meeting.md`
