---
type: question
title: Can Janus build middleware that assigns the correct entity to Airwallex bills an
slug: can-janus-build-middleware-that-assigns-the-correct-entity-to-airwallex
created: 2026-07-06
status: resolved
audience: department
captured_at: "2026-09-17T10:44:11.372543+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-07-06-ai-native-ceo-alexandria-knowledge-vault]
related: []
updated: 2026-10-02
resolved_at: 2026-10-02
resolved_by: evolution-pass
---

# Can Janus build middleware that assigns the correct entity to Airwallex bills and invoices before they post into Xero?

## Context

Entity assignment is hard to change once a transaction is in Xero, so the fix has to happen on the feed from Airwallex. Bonaventure asked Ann to look at it with the AI office but then parked it, saying to keep it in mind rather than act now. It is the difference between automated multi-entity accounting and permanent manual reconciliation by one 2026-06-09-finance person, and it shapes whether a fintech engineering hire is needed.

## Why This Matters

It is the difference between automated multi-entity accounting and permanent manual reconciliation by one 2026-06-09-finance person, and it shapes whether a fintech engineering hire is needed.

## Evidence

> Bonaventure Wong: Can we build something in between?

## Expected Answer

A technical feasibility assessment of an Airwallex-to-Xero entity-tagging layer, with the alternative of a code-built accounting system costed alongside.

## Answer

The middleware was not built; the problem was solved structurally instead. On 2026-07-10 it was established that Airwallex can only sync to one organisation, so entity separation has to happen on the Xero side: each legal entity gets its own Xero organisation as a sub-organisation under the single parent login. On 2026-07-28 Airwallex confirmed that a separate Xero organisation requires a separate Airwallex account, and Janus decided to trial a genuinely separate Airwallex organisation for Singapore mapped to its own Xero organisation, extending the pattern to the UK if it works and leaving the UAE inside Global because Airwallex does not serve that market; the trial was judged low risk because re-onboarding Singapore takes under a day. A related constraint recorded on 2026-07-06 is that Xero's own API surface is effectively read-only, so any automation has to sit upstream of Xero - the same reason a tagging layer was unattractive. The spurious-dues symptom was separately removed on 2026-05-19 by turning off automatic bill import.

### Evidence

- [[one-xero-organisation-per-legal-entity]] - `decisions/one-xero-organisation-per-legal-entity.md`
- [[trial-separate-airwallex-organisation-for-singapore]] - `decisions/trial-separate-airwallex-organisation-for-singapore.md`
- [[stay-on-xero-for-airwallex-compatibility]] - `decisions/stay-on-xero-for-airwallex-compatibility.md`
- [[disable-airwallex-bill-import]] - `decisions/disable-airwallex-bill-import.md`

## Sources

- [[2026-07-06-ai-native-ceo-alexandria-knowledge-vault]]
