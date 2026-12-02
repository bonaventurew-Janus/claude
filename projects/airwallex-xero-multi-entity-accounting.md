---
type: project
title: Airwallex Xero Multi Entity Accounting
slug: airwallex-xero-multi-entity-accounting
created: 2026-07-28
updated: 2026-09-26
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-07-28-ceo-finance-multi-entity-airwallex-xero-review, sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md, 2026-05-18-townhall-beijing-term-sheet-data-rating, 2026-01-05-singapore-country-head-onboarding-launch-plan, sources/meetings/2026-06-09-finance-payroll-budget-control-cayman-treasury.md, sources/meetings/2026-05-19-finance.md]
related: [2026-07-28-ceo-finance-multi-entity-airwallex-xero-review, 2026-06-09-finance-payroll-budget-control-cayman-treasury, 2026-05-19-finance]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-26
stub_fill_body_sha: 0649963d8f81fc42
---

# Airwallex Xero Multi Entity Accounting

## Goal

Make Janus Digital's multi-entity accounting — Janus Global/UAE, Janus Digital Singapore and Janus Great Britain — reconcile automatically across Airwallex and Xero, replacing the manual CSV journal re-bookings finance has been doing every few weeks, so entity-level financials are accurate enough for investor reporting and repeatable as new country markets come online.

## Key decisions

- global-pays-all-with-monthly-intercompany-invoicing — Fund everything from Janus Global and settle local entities by monthly intercompany invoice on actuals (a transfer-pricing margin to be added later), replacing manual CSV journals.
- trial-separate-airwallex-organisation-for-singapore — Trial a genuinely separate Airwallex organisation for Singapore first, then the UK, with UAE parked.
- no-audited-accounts-this-year-or-next — Run on unaudited actuals for this year and next rather than committing to an audit while the entity structure is still unsettled.

## Status

- As of 2026-07-28, active. The structural constraint is established: Airwallex's legal-entity field maps every entity to a single Xero organisation, Xero requires one organisation per legal entity, Xero bank rules cannot operate across organisations, and Airwallex will not onboard the UAE entity at all because it does not serve that market (even though Janus Global is itself UAE-registered).
- Interim model agreed: keep all funding, cards and payroll inside the single Global Airwallex account, treat every employee worldwide as a Global employee, and settle local entities with monthly intercompany invoices on actuals instead of manual CSV re-bookings.
- In motion: create a genuinely separate Airwallex organisation for Janus Digital Singapore and map it to the Singapore Xero organisation; start the July intercompany invoice run from Global to each local entity; unwind the existing manual CSV journals in Singapore back into invoices; get written confirmation from Airwallex on second-organisation and UAE onboarding.
- Blocker: automated per-entity accounting is blocked by Airwallex's rule that onboarding requires company registration in a market Airwallex serves, which the UAE is not — so Global-plus-invoice may be the permanent model rather than a stopgap.

## Open questions

- Will Airwallex ever allow Janus Digital to onboard a second organisation for the same group, or onboard the UAE entity at all?
- What transfer-pricing margin should Janus Global charge local entities on the intercompany invoices?
- Should Janus Digital keep using Xero at all, or build its own finance and reporting layer?
- Should clients pay Janus Digital by card on account (vendor-style) or by invoice (partner-style)?

## Related projects

- [[cayman-holding-company-setup]] — the group corporate-structure work that wraps around the same multi-entity accounting problem.

## Sources

(Auto-populated by `backlink-sources-to-entities.py`.)
- [[sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review|2026-07-28-ceo-finance-multi-entity-airwallex-xero-review]] — `sources/meetings/2026-07-28-ceo-finance-multi-entity-airwallex-xero-review.md`
- [[sources/meetings/2026-05-18-townhall-beijing-term-sheet-data-rating|2026-05-18-townhall-beijing-term-sheet-data-rating]] — `sources/meetings/2026-05-18-townhall-beijing-term-sheet-data-rating.md`
- [[sources/meetings/2026-01-05-singapore-country-head-onboarding-launch-plan|2026-01-05-singapore-country-head-onboarding-launch-plan]] — `sources/meetings/2026-01-05-singapore-country-head-onboarding-launch-plan.md`

---

_Stub created from meeting [[2026-07-28-ceo-finance-multi-entity-airwallex-xero-review]] on 2026-07-28._
_Mention context:_ the ninety-minute working subject of the meeting
