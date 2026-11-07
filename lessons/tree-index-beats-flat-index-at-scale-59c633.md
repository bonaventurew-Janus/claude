---
type: lesson
title: A flat knowledge index stops working as it grows; branch it into a tree
slug: tree-index-beats-flat-index-at-scale-59c633
created: 2026-10-27
updated: 2026-10-27
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by:
sources: [2026-10-27-ai-native-ceo]
related: [prime-radiant]
confidence: high
---

# A flat knowledge index stops working as it grows; branch it into a tree

## What happened

Index file outgrew the search: Jehad rebuilt it as a tree search, and it is faster, more accurate and takes much bigger indexes

## Why it matters

Retrieval quality is the product. A single index file that grows past what the retriever can usefully scan degrades search silently - results get slower and less accurate without anything visibly breaking - and the fix changes how every future vault is built and how large it can grow.

## The pattern

When a retrieval index is one flat file, its usable size is capped by the search budget. Breaking it into a hierarchy the agent descends - find the branch, then search within it - removes the cap and improves both latency and precision, because less irrelevant text is ever considered.

## Going forward

Build Prime Radiant indexes as trees from the start and treat index length as a monitored quantity rather than something discovered when search degrades.

## Watch for

Branch boundaries that split a topic across trees, so the agent descends the wrong branch and silently misses knowledge; and tree depth that adds retrieval hops back onto the latency the restructure saved.

## Source

- [[2026-10-27-ai-native-ceo]]

## Evidence

> jdg-cr02 DXB Office: So jhad restructured it to be a tree search.
