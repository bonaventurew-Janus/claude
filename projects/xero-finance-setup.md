---
type: project
title: Xero Finance Setup
slug: xero-finance-setup
created: 2026-04-06
updated: 2026-11-09
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-04-06-ai-native-ceo]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-11-09
stub_fill_body_sha: eb0e04328a6e8b31
---

# Xero Finance Setup

## Goal

Stand up Janus's Xero accounting structure and bring Airwallex online for outbound payments, giving finance a stable system of record before any AI Office tooling is layered on top.

## Key decisions

- [[hold-ai-office-help-on-xero-one-week]] — the AI Office will hold off helping with the Xero/finance setup for one week so finance can finish the core structure, revenue booking and tax setup without interference.

## Status

As of 2026-04-06, finance is actively populating the Xero structure, and Airwallex is beginning to handle outbound payments the same week. Bonaventure asked the AI Office to stay hands-off on Xero until that foundation is stable; once stable, Michael will engage on tools to supplement the finance person's work. Michael separately flagged [[artefact]], a finance-focused AI/ERP layer that runs on top of Xero (claims to auto-ingest invoices, payments and revenue data, ISO certified), as worth a deeper look for that future engagement. See vendor [[xero]] for broader Xero usage/status across Janus beyond this specific setup effort.

## Open questions

- What is the quality of Artefact's output, and which payment platforms (e.g. Airwallex) does it actually ingest from?
- Once the Xero/Airwallex structure is stable, what should AI Office augmentation look like — building directly on Xero's API versus adopting a layer like Artefact?

## Related projects

- No other vault projects currently link to this one. Related vendors: [[xero]] (accounting system of record), [[airwallex]] (outbound payments, going live alongside this setup), [[artefact]] (candidate AI/ERP layer on Xero).

## Sources

(Auto-populated by `backlink-sources-to-entities.py`.)
- [[sources/meetings/2026-04-06-ai-native-ceo|2026-04-06-ai-native-ceo]] — `sources/meetings/2026-04-06-ai-native-ceo.md`

---

_Stub created from meeting [[2026-04-06-ai-native-ceo]] on 2026-04-06._
_Mention context:_ finance system rollout that gates AI Office engagement by one week
