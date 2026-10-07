---
type: vendor
slug: claude
title: Claude
created: 2026-06-04
audience: department
sensitivity: dept
stub: false
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant, 2026-07-20-townhall-data-as-capital-ai-native-definition, 2026-07-20-it-ops-security-device-fleet-monday-upgrade, 2026-06-24-company-townhall-singapore-market-hiring, 2026-06-05-round-hill-fairfax-revised-deck, 2026-08-31-townhall-singapore-pipeline-global-hiring, 2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring, 2026-07-21-steve-gray-hiring-keppel-strategy-catchup, 2025-12-08-janus-digital-transition-singapore-sync, 2025-12-11-singapore-offsite-entity-investors-ai-policy, 2026-07-27-townhall-knowledge-base-bim-engine-market-expansion, 2026-08-03-marketing-recruitment-rubric-screening-sync, 2026-07-10-steve-gray-role-platform-strategy-equity, 2026-07-02-singapore-reit-pipeline-starhill-haier-keppel, 2026-07-06-ai-native-ceo-alexandria-knowledge-vault, 2026-07-10-infrastructure-market-forks-edge-data-sovereignty, 2026-08-03-marketing-ceo-white-paper-website-hiring, 2026-08-31-company-townhall-apac-uk-pipeline-hiring, 2026-08-24-townhall-keppel-uk-pipeline-recruitment, 2026-08-11-ceo-ai-office-operating-model-sync, 2026-09-14-ceo-roundtable, 2026-08-31-ai-native-ceo, 2026-08-24-ceo-knowledge-platform-commercialization, 2026-08-11-cto-update-assurance-narrative-keppel-priority, 2026-06-10-janus-obsidian-ai-architecture, 2026-04-27-marketing-ceo-go-to-market-sync, 2026-04-27-ceo-ai-native-iso-strategy, 2026-04-06-ai-native-ceo, 2026-02-18-hiring-for-ai-native-office, 2026-01-05-janus-digital-2026-kickoff-strategy-briefing, janus-digital-chief-legal-officer-jd, janus-clo-job-description, janus-digital-chief-legal-officer-jd-3, 2026-09-14-p-to-j-transition-ceo-weekly-meeting, 2026-09-11-marketing-competitive-analysis-criteria-format, 2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic, 2026-09-08-ceo-platform-bim-productisation-strategy, 2026-08-12-morgan-stanley-janus-valuation-ipo-discussion, 2026-09-02-hr-recruitment-collateral-hiring-bar-review, 2026-05-11-townhall, 2026-02-19-sweden-market-expansion-bjorn-niclas, 2026-09-02-poc-journey-costing-and-questionnaire-review, 2026-06-17-druul-creative-work, 2026-05-11-p-to-j-transition-ceo-weekly-meeting, 2026-05-11-simar-bonaventure, 2026-04-27-p-to-j-transition-ceo-weekly-meeting, 2026-04-29-joyce-call, 2026-04-27-it-ops-status-review, 2026-04-08-ahmed-tewfik-advisory-tech-c-suite-ai-talent, 2026-04-07-advisor-market-contingency-tech-org-design, druul-creative-topics, janus-digital-internal-messaging-guide-draft-v1-2-redline, janus-competitor-charts, 2026-09-22-ceo-finance-runway-poc-fundraising-review, 2026-07-27-ceo-day-prime-radiant-keppel-hr-website, 2026-09-21-russia-market-pitch-ceo-ai-office-sync, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-07-15-emma-sync-persona-certification-keppel-white-label-model, 2026-06-25-jake-wimbush-singapore-ir-role-exploration, 2026-06-17-dubai-it-infrastructure-procurement-review, 2026-06-12-druul-brand-concepts-and-singapore-reit-pipeline, 2026-04-09-ceo-marketing-onboarding-jll-positioning, 2026-04-13-marketing-onboarding-go-to-market-strategy, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-06-11-ai-native-stack-intro-jono-austin, 2026-06-03-training-certification-design-market-update, 2026-05-20-adia-wanda, 2026-05-25-townhall-singapore-launch-ai-tooling, 2026-05-21-singapore-market-entry-readiness-review, 2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing, 2026-06-17-it-meeting, 2026-05-18-ai-native-ceo-weekly-platform-review]
captured_by: bonaventure-wong
status: active
confidence: 0.5
---
# Claude

Claude is Anthropic's AI model and product family, and the core AI vendor underpinning Janus's AI-native operating model. It is used across the ai-native-office for generating decks and RFQs, reading and writing process specs, CV screening, and coding via Claude Code / Cowork. The AI Office's stack is built on a Google + Anthropic core, with Claude as the primary model running under the hood — accessed via the [[anthropic-api]] and intended to sit behind [[slack]] as a single front-end through the Anthropic SDK.

Claude powers the team's AI-native loop and the internal "janus-brain" knowledge base: [[michael-bruck]] and [[jehad-altoutou]] built a working knowledge-base prototype in roughly two days using Claude, and a custom Claude "skill" pulls Fireflies standup transcripts to update [[linear]] and [[notion]] in about five minutes. Claude's skill spec (also followed by OpenAI) is treated as a way to describe processes as near-English programming, with ISO process flows potentially turned directly into skills.

Janus deliberately stays model-agnostic, continuously benchmarking Claude against alternatives such as [[openai-codex]] (GPT-5.5) and [[gemini]] for coding and RFQ work. Claude API usage has also surfaced cost-governance issues: unexplained recurring [[anthropic-api]] charges traced to the infrastructure team ([[lysander]]), and rising Claude charges tied to unapproved [[openclaw]] usage attributed to [[michael-bruck]], which prompted the move to per-vendor payment cards.

## Sources

- [[2026-09-15-bim-data-architecture-database-vs-prime-radiant]] — `sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant.md`
- [[2026-07-20-townhall-data-as-capital-ai-native-definition]] — `sources/meetings/2026-07-20-townhall-data-as-capital-ai-native-definition.md`
- [[2026-07-20-it-ops-security-device-fleet-monday-upgrade]] — `sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade.md`
- [[2026-06-24-company-townhall-singapore-market-hiring]] — `sources/meetings/2026-06-24-company-townhall-singapore-market-hiring.md`
- [[2026-06-05-round-hill-fairfax-revised-deck]] — `sources/meetings/2026-06-05-round-hill-fairfax-revised-deck.md`
- [[2026-08-31-townhall-singapore-pipeline-global-hiring]] — `sources/meetings/2026-08-31-townhall-singapore-pipeline-global-hiring.md`
- [[2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring]] — `sources/meetings/2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring.md`
- [[2026-07-21-steve-gray-hiring-keppel-strategy-catchup]] — `sources/meetings/2026-07-21-steve-gray-hiring-keppel-strategy-catchup.md`
- [[2025-12-08-janus-digital-transition-singapore-sync]] — `sources/meetings/2025-12-08-janus-digital-transition-singapore-sync.md`
- [[2025-12-11-singapore-offsite-entity-investors-ai-policy]] — `sources/meetings/2025-12-11-singapore-offsite-entity-investors-ai-policy.md`
- [[2026-07-27-townhall-knowledge-base-bim-engine-market-expansion]] — `sources/meetings/2026-07-27-townhall-knowledge-base-bim-engine-market-expansion.md`
- [[2026-08-03-marketing-recruitment-rubric-screening-sync]] — `sources/meetings/2026-08-03-marketing-recruitment-rubric-screening-sync.md`
- [[2026-07-10-steve-gray-role-platform-strategy-equity]] — `sources/meetings/2026-07-10-steve-gray-role-platform-strategy-equity.md`
- [[2026-07-02-singapore-reit-pipeline-starhill-haier-keppel]] — `sources/meetings/2026-07-02-singapore-reit-pipeline-starhill-haier-keppel.md`
- [[2026-07-06-ai-native-ceo-alexandria-knowledge-vault]] — `sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault.md`
- [[2026-07-10-infrastructure-market-forks-edge-data-sovereignty]] — `sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty.md`
- [[2026-08-03-marketing-ceo-white-paper-website-hiring]] — `sources/meetings/2026-08-03-marketing-ceo-white-paper-website-hiring.md`
- [[2026-08-31-company-townhall-apac-uk-pipeline-hiring]] — `sources/meetings/2026-08-31-company-townhall-apac-uk-pipeline-hiring.md`
- [[2026-08-24-townhall-keppel-uk-pipeline-recruitment]] — `sources/meetings/2026-08-24-townhall-keppel-uk-pipeline-recruitment.md`
- [[2026-08-11-ceo-ai-office-operating-model-sync]] — `sources/meetings/2026-08-11-ceo-ai-office-operating-model-sync.md`
- [[2026-09-14-ceo-roundtable]] — `sources/meetings/2026-09-14-ceo-roundtable.md`
- [[2026-08-31-ai-native-ceo]] — `sources/meetings/2026-08-31-ai-native-ceo.md`
- [[2026-08-24-ceo-knowledge-platform-commercialization]] — `sources/meetings/2026-08-24-ceo-knowledge-platform-commercialization.md`
- [[2026-08-11-cto-update-assurance-narrative-keppel-priority]] — `sources/meetings/2026-08-11-cto-update-assurance-narrative-keppel-priority.md`
- [[2026-06-10-janus-obsidian-ai-architecture]] — `sources/meetings/2026-06-10-janus-obsidian-ai-architecture.md`
- [[2026-04-27-marketing-ceo-go-to-market-sync]] — `sources/meetings/2026-04-27-marketing-ceo-go-to-market-sync.md`
- [[2026-04-27-ceo-ai-native-iso-strategy]] — `sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md`
- [[2026-04-06-ai-native-ceo]] — `sources/meetings/2026-04-06-ai-native-ceo.md`
- [[2026-02-18-hiring-for-ai-native-office]] — `sources/meetings/2026-02-18-hiring-for-ai-native-office.md`
- [[2026-01-05-janus-digital-2026-kickoff-strategy-briefing]] — `sources/meetings/2026-01-05-janus-digital-2026-kickoff-strategy-briefing.md`
- [[janus-digital-chief-legal-officer-jd]] — `people/bonaventure-wong/sources/laptop/html/janus-digital-chief-legal-officer-jd.md`
- [[janus-clo-job-description]] — `people/bonaventure-wong/sources/laptop/html/janus-clo-job-description.md`
- [[janus-digital-chief-legal-officer-jd-3]] — `people/bonaventure-wong/sources/laptop/docs/janus-digital-chief-legal-officer-jd-3.md`
- [[2026-09-14-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-09-14-p-to-j-transition-ceo-weekly-meeting.md`
- [[2026-09-11-marketing-competitive-analysis-criteria-format]] — `sources/meetings/2026-09-11-marketing-competitive-analysis-criteria-format.md`
- [[2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic]] — `sources/meetings/2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic.md`
- [[2026-09-08-ceo-platform-bim-productisation-strategy]] — `sources/meetings/2026-09-08-ceo-platform-bim-productisation-strategy.md`
- [[2026-08-12-morgan-stanley-janus-valuation-ipo-discussion]] — `sources/meetings/2026-08-12-morgan-stanley-janus-valuation-ipo-discussion.md`
- [[2026-09-02-hr-recruitment-collateral-hiring-bar-review]] — `sources/meetings/2026-09-02-hr-recruitment-collateral-hiring-bar-review.md`
- [[2026-05-11-townhall]] — `sources/meetings/2026-05-11-townhall.md`
- [[2026-02-19-sweden-market-expansion-bjorn-niclas]] — `sources/meetings/2026-02-19-sweden-market-expansion-bjorn-niclas.md`
- [[2026-09-02-poc-journey-costing-and-questionnaire-review]] — `sources/meetings/2026-09-02-poc-journey-costing-and-questionnaire-review.md`
- [[2026-06-17-druul-creative-work]] — `sources/meetings/2026-06-17-druul-creative-work.md`
- [[2026-05-11-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-05-11-p-to-j-transition-ceo-weekly-meeting.md`
- [[2026-05-11-simar-bonaventure]] — `sources/meetings/2026-05-11-simar-bonaventure.md`
- [[2026-04-27-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-04-27-p-to-j-transition-ceo-weekly-meeting.md`
- [[2026-04-29-joyce-call]] — `sources/meetings/2026-04-29-joyce-call.md`
- [[2026-04-27-it-ops-status-review]] — `sources/meetings/2026-04-27-it-ops-status-review.md`
- [[2026-04-08-ahmed-tewfik-advisory-tech-c-suite-ai-talent]] — `sources/meetings/2026-04-08-ahmed-tewfik-advisory-tech-c-suite-ai-talent.md`
- [[2026-04-07-advisor-market-contingency-tech-org-design]] — `sources/meetings/2026-04-07-advisor-market-contingency-tech-org-design.md`
- [[druul-creative-topics]] — `people/bonaventure-wong/sources/laptop/notes/druul-creative-topics.md`
- [[janus-digital-internal-messaging-guide-draft-v1-2-redline]] — `people/bonaventure-wong/sources/laptop/docs/janus-digital-internal-messaging-guide-draft-v1-2-redline.md`
- [[janus-competitor-charts]] — `people/bonaventure-wong/sources/laptop/pdfs/janus-competitor-charts.md`
- [[2026-09-22-ceo-finance-runway-poc-fundraising-review]] — `sources/meetings/2026-09-22-ceo-finance-runway-poc-fundraising-review.md`
- [[2026-07-27-ceo-day-prime-radiant-keppel-hr-website]] — `sources/meetings/2026-07-27-ceo-day-prime-radiant-keppel-hr-website.md`
- [[2026-09-21-russia-market-pitch-ceo-ai-office-sync]] — `sources/meetings/2026-09-21-russia-market-pitch-ceo-ai-office-sync.md`
- [[2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
- [[2026-07-15-emma-sync-persona-certification-keppel-white-label-model]] — `sources/meetings/2026-07-15-emma-sync-persona-certification-keppel-white-label-model.md`
- [[2026-06-25-jake-wimbush-singapore-ir-role-exploration]] — `sources/meetings/2026-06-25-jake-wimbush-singapore-ir-role-exploration.md`
- [[2026-06-17-dubai-it-infrastructure-procurement-review]] — `sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md`
- [[2026-06-12-druul-brand-concepts-and-singapore-reit-pipeline]] — `sources/meetings/2026-06-12-druul-brand-concepts-and-singapore-reit-pipeline.md`
- [[2026-04-09-ceo-marketing-onboarding-jll-positioning]] — `sources/meetings/2026-04-09-ceo-marketing-onboarding-jll-positioning.md`
- [[2026-04-13-marketing-onboarding-go-to-market-strategy]] — `sources/meetings/2026-04-13-marketing-onboarding-go-to-market-strategy.md`
- [[2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`
- [[2026-06-03-training-certification-design-market-update]] — `sources/meetings/2026-06-03-training-certification-design-market-update.md`
- [[2026-05-20-adia-wanda]] — `sources/meetings/2026-05-20-adia-wanda.md`
- [[2026-05-25-townhall-singapore-launch-ai-tooling]] — `sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling.md`
- [[2026-05-21-singapore-market-entry-readiness-review]] — `sources/meetings/2026-05-21-singapore-market-entry-readiness-review.md`
- [[2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing]] — `sources/meetings/2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing.md`
- [[2026-06-17-it-meeting]] — `sources/meetings/2026-06-17-it-meeting.md`
- [[2026-05-18-ai-native-ceo-weekly-platform-review]] — `sources/meetings/2026-05-18-ai-native-ceo-weekly-platform-review.md`
