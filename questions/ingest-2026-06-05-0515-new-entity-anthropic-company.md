---
type: question
title: Create company-level vendors/anthropic.md entity?
slug: ingest-2026-06-05-0515-new-entity-anthropic-company
created: 2026-06-05
updated: 2026-06-05
audience: department
departments: [office-of-ceo]
status: resolved
owner: bonaventure-wong
captured_by: claude
confidence: medium
sources: [anthropic-singapore-office]
related: [anthropic-api, gic]
---
# Create company-level `vendors/anthropic.md` entity?

## Proposed action

Create a new vendor entity page `vendors/anthropic.md` representing Anthropic the company (org-level), distinct from the existing product-level pages [[anthropic-api]], [[claude]], [[claude-code]], [[claude-cowork]], [[claude-projects]].

## Why this came up

The ingested source `anthropic-singapore-office` is substantively about Anthropic the *company* — Singapore office build-out, hiring, funding rounds, GIC backing, ~US$965B valuation — none of which fits cleanly under the existing `anthropic-api` page (which is scoped to metered API usage and a cost-tracking incident). The vault currently has no company-level Anthropic page to hold corporate/strategic facts.

## Reasoning / trade-offs

- **For:** Janus's stack is Anthropic-heavy and Anthropic is now a Singapore-market actor adjacent to Janus's singapore-first-strategy. Corporate facts (funding, offices, valuation, GIC linkage) will keep accruing and need a home; scattering them across product pages causes drift.
- **Against:** Risk of duplication/overlap with the five existing `anthropic-*` / `claude-*` product pages. Need a clear scoping rule: company-level page holds corporate/strategic facts; product pages hold product/usage facts.

## Alternatives

1. Create `vendors/anthropic.md` as the company entity (recommended); repoint the Singapore/funding facts there.
2. Append the corporate facts to `anthropic-api.md` and leave it as the de-facto company page (simpler, but conflates product and company).
3. Hold corporate facts only in pulse (`anthropic-singapore-office-signal`) until a second corporate signal arrives, then create the page.

Awaiting curator decision. The pulse entry and GIC update have been filed regardless; this escalation only concerns the new entity page.

## Answer

Created `vendors/anthropic.md` (2026-06-06). The page holds company-level facts (valuation, GIC backing, Singapore office build-out) scoped separately from product pages. Evidence: [[anthropic-singapore-office]] (Business Times, 2026-06-04) and [[2026-04-27-ceo-ai-native-iso-strategy]].
