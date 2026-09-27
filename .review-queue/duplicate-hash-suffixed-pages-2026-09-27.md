---
type: review
slug: duplicate-hash-suffixed-pages-2026-09-27
title: Hash-suffixed duplicate pages — human approval needed before merge
created: 2026-09-27
audience: department
dept_scope: [office-of-ceo]
sensitivity: dept
raised_by: janus-brain sync (Phase 6, 2026-09-27 17:00 fire)
---

# Hash-suffixed duplicate pages — human approval needed before merge

A meeting-parser subagent refused to promote a finding to a lesson this run because
it spotted two lesson pages that already existed twice: once under a clean slug and
once under the same slug plus a 6-digit number. Scanning the whole vault found
**14 such pairs** — 13 in `lessons/`, 1 in `questions/`.

They are not near-duplicates. They are **byte-identical apart from the `slug:` line**,
and where they differ at all it is because the *clean* twin has the richer
`sources:` / `related:` lists. So in every case the suffixed copy is strictly worse
and nothing is lost by folding it away.

This run deliberately did **not** touch them. Phase 7.6 puts merge/supersede of pages
behind manual escalation, and 9 of the 14 are wikilinked from other pages — so
cleanup is a merge (rewrite inbound links to the clean slug, then archive the copy),
not a delete. That needs your approval.

## The 14 pairs

Keep the left-hand slug; fold away the right-hand one.

| Keep | Fold away | Inbound links to rewrite |
| --- | --- | --- |
| `ai-knowledge-base-needs-human-navigation-layer` | `…-963507` | 1 |
| `ai-retrieval-needs-a-relational-accelerator-at-scale` | `…-957333` | 1 |
| `ai-token-budgets-rebaselined-on-actuals` | `…-755934` | 0 |
| `curate-the-room-before-the-invite-list` | `…-802108` | 1 |
| `llm-document-workflows-avoid-pdf-source` | `…-597418` | 2 |
| `meter-managed-cloud-services-before-adopting` | `…-357519` | 1 |
| `outcome-based-pricing-removes-capex-objection` | `…-476983` | 0 |
| `own-the-knowledge-vocabulary` | `…-700236` | 1 |
| `pre-ipo-asset-owners-buy-valuation-narrative-not-operating-savings` | `…-482324` | 0 |
| `price-the-data-provenance-work` | `…-566105` | 3 |
| `product-marketing-over-brand-comms-at-go-to-market-stage` | `…-962412` | 1 |
| `tool-evaluation-is-the-human-bottleneck` | `…-870549` | 2 |
| `vendor-specified-building-plant-is-systematically-oversized` | `…-945712` | 0 |
| `what-single-format-lets-a-salesperson-recite-the-differentiation-almost` (questions/) | `…-823974` | 0 |

## What to do

- [ ] Confirm the keep/fold column above is right (spot-check two or three pairs —
      `diff` them; you should see only the `slug:` line and richer `sources:`/`related:`).
- [ ] Approve: rewrite the 9 referenced slugs' inbound wikilinks to the clean slug,
      then move all 14 suffixed files to `_archive/generated-low-value/duplicates/`.
      Archive, not delete — reversible.

## The real fix is upstream

Something in the page-create path appends a 6-digit suffix when a slug already
exists, instead of reusing the existing page. That is why these were minted at all,
and it will keep minting more until it is fixed. Logged in `run-issues.jsonl`
(`category: lint`, phase-6) so it reaches the admin escalation loop.

## Related

- [[vault-maintenance-review]]
- [[people-identity-fragmentation-2026-09-27]]
