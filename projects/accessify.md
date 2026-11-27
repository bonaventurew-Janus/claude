---
type: project
title: Accessify
slug: accessify
created: 2026-08-31
updated: 2026-09-24
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-08-31-townhall-singapore-pipeline-global-hiring, 2026-08-03-marketing-recruitment-rubric-screening-sync, 2026-08-31-ai-native-ceo-accessify-and-poc-priorities, 2026-11-05-company-town-hall-payroll-pipeline-roadmap, 2026-11-09-ai-native-ceo-decision-layer-value-metrics, 2026-11-23-ai-native-ceo, sources/meetings/2026-08-31-ai-native-ceo-accessify-and-poc-priorities.md, sources/meetings/2026-08-03-marketing-recruitment-rubric-screening-sync.md]
related: [2026-08-31-ai-native-ceo-accessify-and-poc-priorities, 2026-08-03-marketing-recruitment-rubric-screening-sync]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-24
stub_fill_body_sha: 6355672b4a81aeb7
---

# Accessify

## Goal

Build an in-house HR, recruiting and finance/payroll platform — covering country-specific tax data, per-country payroll runs, a Workable-style recruitment pipeline with rubric-based candidate scoring, and AI-driven candidate search — to reduce Janus Digital's dependence on Workable and paid LinkedIn Recruiter as it scales hiring across new countries.

## Key decisions

- use-exa-for-candidate-search — use Exa for candidate sourcing rather than rebuilding search in-house or buying LinkedIn Recruiter.
- multi-source-tax-data-with-third-party-validation — country tax tables need one blessed source plus third-party accounting-firm validation before they drive payroll.

## Status

- Active, in build.
- As of 2026-08-03, the in-house rubric-based screening engine was still under construction, so marketing-role candidates were screened in the interim via Andrew Soane's rubric loaded into Workable; roughly 55 Workable-sourced applicants could not be exported to the in-house engine because Workable blocks mass download.
- As of 2026-08-31, the finance/payroll module could dynamically pull income-tax brackets for the UAE, Singapore and the UK and pay out externally through Airwallex, but some payslips still rendered as zero and the payroll-period UI was unfinished. The recruitment pipeline (modelled on Workable) scored candidates against a rubric from job description plus resume, but a case where a roughly 79%-fit candidate performed poorly at interview showed paper scores can mispredict fit; post-interview scoring did not yet exist and Fireflies was not wired into the platform. In a head-to-head test, Exa outsourced candidate search beat the recruiter's existing sourcing at a fraction of LinkedIn Recruiter's cost.
- As of 2026-08-31, HR also reported country-annexed policies feeding into Accessify, plus an internship programme starting in Singapore, the UK and the UAE.
- The next 30 days from 2026-08-31 were explicitly redirected away from Accessify/HR work and toward Steve's BIM data ahead of Singapore POC delivery from 1 October, meaning further Accessify build was deprioritised in the near term.

## Open questions

- Which tax data source is the blessed, authoritative version for each jurisdiction, and does HR or Finance own declaring it?
- How should candidate interview recordings be captured and ingested for post-interview scoring, given interviews happen across different devices and accounts?
- Who owns finishing the zero-payslip bug and the per-country payroll-period UI now that priority has shifted to POC delivery?

## Related projects

- [[prime-radiant]]
- [[singapore-hiring]]

## Sources

- [[sources/meetings/2026-08-31-townhall-singapore-pipeline-global-hiring|2026-08-31-townhall-singapore-pipeline-global-hiring]] — `sources/meetings/2026-08-31-townhall-singapore-pipeline-global-hiring.md`
- [[sources/meetings/2026-08-03-marketing-recruitment-rubric-screening-sync|2026-08-03-marketing-recruitment-rubric-screening-sync]] — `sources/meetings/2026-08-03-marketing-recruitment-rubric-screening-sync.md`
- [[sources/meetings/2026-08-31-ai-native-ceo-accessify-and-poc-priorities|2026-08-31-ai-native-ceo-accessify-and-poc-priorities]] — `sources/meetings/2026-08-31-ai-native-ceo-accessify-and-poc-priorities.md`
- [[sources/meetings/2026-11-05-company-town-hall-payroll-pipeline-roadmap|2026-11-05-company-town-hall-payroll-pipeline-roadmap]] — `sources/meetings/2026-11-05-company-town-hall-payroll-pipeline-roadmap.md`
- [[sources/meetings/2026-11-09-ai-native-ceo-decision-layer-value-metrics|2026-11-09-ai-native-ceo-decision-layer-value-metrics]] — `sources/meetings/2026-11-09-ai-native-ceo-decision-layer-value-metrics.md`
- [[sources/meetings/2026-11-23-ai-native-ceo|2026-11-23-ai-native-ceo]] — `sources/meetings/2026-11-23-ai-native-ceo.md`
