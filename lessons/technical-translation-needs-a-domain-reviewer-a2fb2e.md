---
type: lesson
title: "Technical translation needs a domain reviewer, not just a language pass"
slug: technical-translation-needs-a-domain-reviewer-a2fb2e
created: 2026-01-06
updated: 2026-01-06
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: euclid-wong
sources: [2026-01-06-p-to-j-transition-technical-team-and-code-handover]
related: [p-to-j-transition, iso-compliance, training-modules]
confidence: high
---

# Technical translation needs a domain reviewer, not just a language pass

## What happened

Mainland Chinese terminology defeats plain translation: Euclid found platform text that even a Chinese reader from outside the mainland could not understand.

## Why it matters

The entire Persagy delivery workflow, platform strings and ISO policy set have to come across in English, and a bad translation propagates into customer-facing documentation and certification evidence.

## The pattern

AI handles the language layer competently but cannot resolve terminology that is regionally specific or ambiguous in the source. The scarce skill is a reviewer who understands both the domain and the regional usage, so the pipeline must be AI draft, domain review, then external-grade rewrite.

## Going forward

Treat every translated technical document as having three stages: AI first draft, domain review by someone who knows the workflow, and a technical writer rewrite for external publication. Do not ship the AI output directly.

## Watch for

Teams treating an AI translation as finished; terminology drift between documents; the reviewer role being left unassigned once the seconded staff rotate out.

## Source

- [[2026-01-06-p-to-j-transition-technical-team-and-code-handover]]

## Evidence

> Euclid Wong: even a Chinese person cannot understand until this really wanted have to see that.
