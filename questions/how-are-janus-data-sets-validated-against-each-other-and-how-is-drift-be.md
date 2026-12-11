---
type: question
title: "How are Janus data sets validated against each other, and how is drift between t"
slug: how-are-janus-data-sets-validated-against-each-other-and-how-is-drift-be
created: 2026-05-18
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-10-05T09:00:11.544179+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-05-18-townhall-beijing-term-sheet-data-rating]
related: [data-rating]
---

# How are Janus data sets validated against each other, and how is drift between them detected and handled?

## Context

Bonaventure had already left this question with Rosa Wu and raised it again in the townhall, linking it to the AI office's internal practice of treating a fact as true when it is corroborated in three places. It went unanswered in the meeting. Cross-set validation and drift control are the technical substance behind the 'depth and width of data no other company can compete with' claim and behind any future data rating. If the method is not documented and defensible, the commercial and regulatory story has no foundation.

## Why This Matters

Cross-set validation and drift control are the technical substance behind the 'depth and width of data no other company can compete with' claim and behind any future data rating. If the method is not documented and defensible, the commercial and regulatory story has no foundation.

## Evidence

> Bonaventure Wong: How are these data validated from each other?

## Expected Answer

A documented validation and drift-detection method from the PM and AI office teams, with the corroboration threshold stated explicitly.

## Answer

Partial (2026-11-26): The verified-data concept describes the work as data verification and auditing, checking that data has not drifted. The October 2026 client one-pager specifies mass-and-energy balance audits: sub-meters must sum to the main meter, readings reconcile to the utility bill, drift is monitored continuously with the baseline re-verified, and third-party auditors verify. A general cross-dataset validation method beyond energy data is not documented.

Evidence: [[verified-data]], [[janus-south-korea-client-one-pager-oct-2026-v1]]

## Sources

- [[2026-05-18-townhall-beijing-term-sheet-data-rating]]
