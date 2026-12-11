---
type: question
title: "How should Lucena's large file directory be ingested selectively so the knowledg"
slug: how-should-lucena-s-large-file-directory-be-ingested-selectively-so-the
created: 2026-06-08
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-27T13:17:27.009324+00:00"
captured_by: bonaventure-wong
raised_by: jehad-altoutou
sources: [2026-06-08-ai-native-ceo]
related: [lucena]
---

# How should Lucena's large file directory be ingested selectively so the knowledge base captures the pertinent information without replicating every file?

## Context

Lucena's material is a very large directory indexed by a spreadsheet of links rather than a database. Unlike the internal enrollments, running it straight through the standard ingest would copy the whole corpus into the knowledge base, and the same corpus is also needed for the training workstream. The answer sets the ingest architecture for large external client corpora - reference-versus-replicate is a structural choice that affects cost, token budget, retrieval quality and how every future client onboarding is scoped.

## Why This Matters

The answer sets the ingest architecture for large external client corpora - reference-versus-replicate is a structural choice that affects cost, token budget, retrieval quality and how every future client onboarding is scoped.

## Evidence

> **Jehad Altoutou** [21:18]: So we need to study what that looks like and then figure out the best way to ingest the information that we need

## Expected Answer

A documented ingest pattern for large client file stores, with the selection rule and the reference mechanism, validated against Lucena's index spreadsheet.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

Triage 2026-11-26: no vault evidence found; needs the selective-ingest rule for Lucena's file directory, assigned in the Lucena onboarding, recorded as a decision or a process page.

## Sources

- [[2026-06-08-ai-native-ceo]]
