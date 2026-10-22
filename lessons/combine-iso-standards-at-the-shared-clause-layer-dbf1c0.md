---
type: lesson
title: Combine ISO 9001 and ISO 27001 at the shared clause layer before splitting into standard-specific documents
slug: combine-iso-standards-at-the-shared-clause-layer-dbf1c0
created: 2026-07-15
updated: 2026-07-15
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: fawad-mahmood
sources: [2026-07-15-iso-compliance-head-first-interview-fawad-mahmood-part-2]
related: [iso-programme, iso-compliance, iso-9001]
confidence: high
---

# Combine ISO 9001 and ISO 27001 at the shared clause layer before splitting into standard-specific documents

## What happened

ISO 9001 and ISO 27001 share a high-level clause structure - context, leadership, risk-based planning, resources, internal audit - that can be documented once as a hub before splitting into each standard's own mandatory documentation, which is how Mahmood compressed a dual-standard implementation.

## Why it matters

Janus is building an ISO agent layer that has to hold more than one standard at once and eventually swap in other regimes such as MAS or PDPL. If each standard is modelled as a separate document set, the shared clauses get duplicated and drift apart; modelling the shared hub once and hanging standard-specific documents off it is what makes a multi-standard agent tractable and is what let the candidate deliver two standards on one timeline.

## The pattern

Management-system standards share a harmonised high-level structure; document that structure once as a hub (context, leadership, risk planning, resources, internal audit, objectives), then attach only the genuinely standard-specific artefacts - risk register, cloud service model description, competency matrix - as spokes.

## Going forward

Design the Janus ISO agent's document model as hub-and-spoke from the start, so adding ISO 27001, MAS or PDPL later means adding spokes rather than rebuilding the corpus.

## Watch for

Each standard still has non-negotiable mandatory documents that cannot be merged, and applicability differs per company - Janus has no data centre, so data-centre controls drop out of scope. Over-merging risks an auditor rejecting the evidence set.

## Source

- [[2026-07-15-iso-compliance-head-first-interview-fawad-mahmood-part-2]]

## Evidence

> Fawad Mahmood: Which is the good thing is like with QMS and ISO, you can combine the two to move quicker, right?
