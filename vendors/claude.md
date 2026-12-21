---
type: vendor
slug: claude
title: Claude
created: 2026-06-04
audience: department
sensitivity: dept
stub: false
sources: [2026-09-15-bim-data-architecture-database-vs-prime-radiant, 2026-07-20-townhall-data-as-capital-ai-native-definition, 2026-07-20-it-ops-security-device-fleet-monday-upgrade, 2026-06-24-company-townhall-singapore-market-hiring, 2026-06-05-round-hill-fairfax-revised-deck, 2026-08-31-townhall-singapore-pipeline-global-hiring, 2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring, 2026-07-21-steve-gray-hiring-keppel-strategy-catchup, 2025-12-08-janus-digital-transition-singapore-sync, 2025-12-11-singapore-offsite-entity-investors-ai-policy, 2026-07-27-townhall-knowledge-base-bim-engine-market-expansion, 2026-08-03-marketing-recruitment-rubric-screening-sync, 2026-07-10-steve-gray-role-platform-strategy-equity, 2026-07-02-singapore-reit-pipeline-starhill-haier-keppel, 2026-07-06-ai-native-ceo-alexandria-knowledge-vault, 2026-07-10-infrastructure-market-forks-edge-data-sovereignty, 2026-08-03-marketing-ceo-white-paper-website-hiring, 2026-08-24-townhall-keppel-uk-pipeline-recruitment, 2026-08-11-ceo-ai-office-operating-model-sync, 2026-09-14-ceo-roundtable, 2026-08-31-ai-native-ceo, 2026-08-24-ceo-knowledge-platform-commercialization, 2026-08-11-cto-update-assurance-narrative-keppel-priority, 2026-06-10-janus-obsidian-ai-architecture, 2026-04-27-marketing-ceo-go-to-market-sync, 2026-04-27-ceo-ai-native-iso-strategy, 2026-04-06-ai-native-ceo, 2026-02-18-hiring-for-ai-native-office, 2026-01-05-janus-digital-2026-kickoff-strategy-briefing, janus-digital-chief-legal-officer-jd, janus-clo-job-description, 2026-09-14-p-to-j-transition-ceo-weekly-meeting, 2026-09-11-marketing-competitive-analysis-criteria-format, 2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic, 2026-09-08-ceo-platform-bim-productisation-strategy, 2026-08-12-morgan-stanley-janus-valuation-ipo-discussion, 2026-09-02-hr-recruitment-collateral-hiring-bar-review, 2026-05-11-townhall, 2026-02-19-sweden-market-expansion-bjorn-niclas, 2026-09-02-poc-journey-costing-and-questionnaire-review, 2026-06-17-druul-creative-work, 2026-05-11-p-to-j-transition-ceo-weekly-meeting, 2026-05-11-simar-bonaventure, 2026-04-27-p-to-j-transition-ceo-weekly-meeting, 2026-04-29-joyce-call, 2026-04-27-it-ops-status-review, 2026-04-08-ahmed-tewfik-advisory-tech-c-suite-ai-talent, 2026-04-07-advisor-market-contingency-tech-org-design, janus-competitor-charts, 2026-09-22-ceo-finance-runway-poc-fundraising-review, 2026-07-27-ceo-day-prime-radiant-keppel-hr-website, 2026-09-21-russia-market-pitch-ceo-ai-office-sync, 2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel, 2026-07-15-emma-sync-persona-certification-keppel-white-label-model, 2026-06-25-jake-wimbush-singapore-ir-role-exploration, 2026-06-17-dubai-it-infrastructure-procurement-review, 2026-06-12-druul-brand-concepts-and-singapore-reit-pipeline, 2026-04-09-ceo-marketing-onboarding-jll-positioning, 2026-04-13-marketing-onboarding-go-to-market-strategy, 2026-06-11-meeting-discussion-with-jon-ngcvvp, 2026-06-11-ai-native-stack-intro-jono-austin, 2026-06-03-training-certification-design-market-update, 2026-05-20-adia-wanda, 2026-05-25-townhall-singapore-launch-ai-tooling, 2026-05-21-singapore-market-entry-readiness-review, 2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing, 2026-06-17-it-meeting, 2026-05-18-ai-native-ceo-weekly-platform-review, 2026-11-02-ceo-roundtable, 2026-10-28-p-to-j-transition-ceo-weekly-meeting, 2026-10-27-ceo-prime-radiant-hosting-ip-review, 2026-10-28-cto-update-prime-radiant-cloud-it-spend, 2026-01-08-ceo-market-expansion-briefing-bjorn-niclas, 2026-10-27-ceo-roundtable, 2026-10-27-ai-native-ceo, 2026-10-20-jd-build-process, 2026-10-20-cto-update, 2026-10-19-townhall, 2026-10-19-townhall-prime-radiant-showcase, 2026-11-09-ai-native-ceo-decision-layer-value-metrics, 2026-10-07-finance-01m48cfb, 2026-11-23-ai-native-ceo, 2026-11-24-cto-update, janus-digital-chief-legal-officer-jd-3, druul-creative-topics, janus-digital-internal-messaging-guide-draft-v1-2-redline, 2026-12-08-ceo-roundtable-9x2ga]
captured_by: bonaventure-wong
status: active
confidence: 0.5
---
# Claude

Claude is Anthropic's AI model and product family, and the core AI vendor underpinning Janus's AI-native operating model. It is used across the ai-native-office for generating decks and RFQs, reading and writing process specs, CV screening, and coding via Claude Code / Cowork. The AI Office's stack is built on a Google + Anthropic core, with Claude as the primary model running under the hood — accessed via the [[anthropic-api]] and intended to sit behind [[slack]] as a single front-end through the Anthropic SDK.

Claude powers the team's AI-native loop and the internal "janus-brain" knowledge base: [[michael-bruck]] and [[jehad-altoutou]] built a working knowledge-base prototype in roughly two days using Claude, and a custom Claude "skill" pulls Fireflies standup transcripts to update [[linear]] and [[notion]] in about five minutes. Claude's skill spec (also followed by OpenAI) is treated as a way to describe processes as near-English programming, with ISO process flows potentially turned directly into skills.

Janus deliberately stays model-agnostic, continuously benchmarking Claude against alternatives such as [[openai-codex]] (GPT-5.5) and [[gemini]] for coding and RFQ work. Claude API usage has also surfaced cost-governance issues: unexplained recurring [[anthropic-api]] charges traced to the infrastructure team ([[lysander]]), and rising Claude charges tied to unapproved [[openclaw]] usage attributed to [[michael-bruck]], which prompted the move to per-vendor payment cards.

## Sources

- [[sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant|2026-09-15-bim-data-architecture-database-vs-prime-radiant]] — `sources/meetings/2026-09-15-bim-data-architecture-database-vs-prime-radiant.md`
- [[sources/meetings/2026-07-20-townhall-data-as-capital-ai-native-definition|2026-07-20-townhall-data-as-capital-ai-native-definition]] — `sources/meetings/2026-07-20-townhall-data-as-capital-ai-native-definition.md`
- [[sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade|2026-07-20-it-ops-security-device-fleet-monday-upgrade]] — `sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade.md`
- [[sources/meetings/2026-06-24-company-townhall-singapore-market-hiring|2026-06-24-company-townhall-singapore-market-hiring]] — `sources/meetings/2026-06-24-company-townhall-singapore-market-hiring.md`
- [[sources/meetings/2026-06-05-round-hill-fairfax-revised-deck|2026-06-05-round-hill-fairfax-revised-deck]] — `sources/meetings/2026-06-05-round-hill-fairfax-revised-deck.md`
- [[sources/meetings/2026-08-31-townhall-singapore-pipeline-global-hiring|2026-08-31-townhall-singapore-pipeline-global-hiring]] — `sources/meetings/2026-08-31-townhall-singapore-pipeline-global-hiring.md`
- [[sources/meetings/2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring|2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring]] — `sources/meetings/2026-08-24-townhall-keppel-buy-in-uk-pipeline-hiring.md`
- [[sources/meetings/2026-07-21-steve-gray-hiring-keppel-strategy-catchup|2026-07-21-steve-gray-hiring-keppel-strategy-catchup]] — `sources/meetings/2026-07-21-steve-gray-hiring-keppel-strategy-catchup.md`
- [[sources/meetings/2025-12-08-janus-digital-transition-singapore-sync|2025-12-08-janus-digital-transition-singapore-sync]] — `sources/meetings/2025-12-08-janus-digital-transition-singapore-sync.md`
- [[sources/meetings/2025-12-11-singapore-offsite-entity-investors-ai-policy|2025-12-11-singapore-offsite-entity-investors-ai-policy]] — `sources/meetings/2025-12-11-singapore-offsite-entity-investors-ai-policy.md`
- [[sources/meetings/2026-07-27-townhall-knowledge-base-bim-engine-market-expansion|2026-07-27-townhall-knowledge-base-bim-engine-market-expansion]] — `sources/meetings/2026-07-27-townhall-knowledge-base-bim-engine-market-expansion.md`
- [[sources/meetings/2026-08-03-marketing-recruitment-rubric-screening-sync|2026-08-03-marketing-recruitment-rubric-screening-sync]] — `sources/meetings/2026-08-03-marketing-recruitment-rubric-screening-sync.md`
- [[sources/meetings/2026-07-10-steve-gray-role-platform-strategy-equity|2026-07-10-steve-gray-role-platform-strategy-equity]] — `sources/meetings/2026-07-10-steve-gray-role-platform-strategy-equity.md`
- [[sources/meetings/2026-07-02-singapore-reit-pipeline-starhill-haier-keppel|2026-07-02-singapore-reit-pipeline-starhill-haier-keppel]] — `sources/meetings/2026-07-02-singapore-reit-pipeline-starhill-haier-keppel.md`
- [[sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault|2026-07-06-ai-native-ceo-alexandria-knowledge-vault]] — `sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault.md`
- [[sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty|2026-07-10-infrastructure-market-forks-edge-data-sovereignty]] — `sources/meetings/2026-07-10-infrastructure-market-forks-edge-data-sovereignty.md`
- [[sources/meetings/2026-08-03-marketing-ceo-white-paper-website-hiring|2026-08-03-marketing-ceo-white-paper-website-hiring]] — `sources/meetings/2026-08-03-marketing-ceo-white-paper-website-hiring.md`
- [[sources/meetings/2026-08-24-townhall-keppel-uk-pipeline-recruitment|2026-08-24-townhall-keppel-uk-pipeline-recruitment]] — `sources/meetings/2026-08-24-townhall-keppel-uk-pipeline-recruitment.md`
- [[sources/meetings/2026-08-11-ceo-ai-office-operating-model-sync|2026-08-11-ceo-ai-office-operating-model-sync]] — `sources/meetings/2026-08-11-ceo-ai-office-operating-model-sync.md`
- [[sources/meetings/2026-09-14-ceo-roundtable|2026-09-14-ceo-roundtable]] — `sources/meetings/2026-09-14-ceo-roundtable.md`
- [[sources/meetings/2026-08-31-ai-native-ceo|2026-08-31-ai-native-ceo]] — `sources/meetings/2026-08-31-ai-native-ceo.md`
- [[sources/meetings/2026-08-24-ceo-knowledge-platform-commercialization|2026-08-24-ceo-knowledge-platform-commercialization]] — `sources/meetings/2026-08-24-ceo-knowledge-platform-commercialization.md`
- [[sources/meetings/2026-08-11-cto-update-assurance-narrative-keppel-priority|2026-08-11-cto-update-assurance-narrative-keppel-priority]] — `sources/meetings/2026-08-11-cto-update-assurance-narrative-keppel-priority.md`
- [[sources/meetings/2026-06-10-janus-obsidian-ai-architecture|2026-06-10-janus-obsidian-ai-architecture]] — `sources/meetings/2026-06-10-janus-obsidian-ai-architecture.md`
- [[sources/meetings/2026-04-27-marketing-ceo-go-to-market-sync|2026-04-27-marketing-ceo-go-to-market-sync]] — `sources/meetings/2026-04-27-marketing-ceo-go-to-market-sync.md`
- [[sources/meetings/2026-04-27-ceo-ai-native-iso-strategy|2026-04-27-ceo-ai-native-iso-strategy]] — `sources/meetings/2026-04-27-ceo-ai-native-iso-strategy.md`
- [[sources/meetings/2026-04-06-ai-native-ceo|2026-04-06-ai-native-ceo]] — `sources/meetings/2026-04-06-ai-native-ceo.md`
- [[sources/meetings/2026-02-18-hiring-for-ai-native-office|2026-02-18-hiring-for-ai-native-office]] — `sources/meetings/2026-02-18-hiring-for-ai-native-office.md`
- [[sources/meetings/2026-01-05-janus-digital-2026-kickoff-strategy-briefing|2026-01-05-janus-digital-2026-kickoff-strategy-briefing]] — `sources/meetings/2026-01-05-janus-digital-2026-kickoff-strategy-briefing.md`
- [[people/bonaventure-wong/sources/laptop/html/janus-digital-chief-legal-officer-jd|janus-digital-chief-legal-officer-jd]] — `people/bonaventure-wong/sources/laptop/html/janus-digital-chief-legal-officer-jd.md`
- [[people/bonaventure-wong/sources/laptop/html/janus-clo-job-description|janus-clo-job-description]] — `people/bonaventure-wong/sources/laptop/html/janus-clo-job-description.md`
- [[sources/meetings/2026-09-14-p-to-j-transition-ceo-weekly-meeting|2026-09-14-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-09-14-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-09-11-marketing-competitive-analysis-criteria-format|2026-09-11-marketing-competitive-analysis-criteria-format]] — `sources/meetings/2026-09-11-marketing-competitive-analysis-criteria-format.md`
- [[sources/meetings/2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic|2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic]] — `sources/meetings/2026-08-26-ceo-marketing-client-one-pagers-roundtable-topic.md`
- [[sources/meetings/2026-09-08-ceo-platform-bim-productisation-strategy|2026-09-08-ceo-platform-bim-productisation-strategy]] — `sources/meetings/2026-09-08-ceo-platform-bim-productisation-strategy.md`
- [[sources/meetings/2026-08-12-morgan-stanley-janus-valuation-ipo-discussion|2026-08-12-morgan-stanley-janus-valuation-ipo-discussion]] — `sources/meetings/2026-08-12-morgan-stanley-janus-valuation-ipo-discussion.md`
- [[sources/meetings/2026-09-02-hr-recruitment-collateral-hiring-bar-review|2026-09-02-hr-recruitment-collateral-hiring-bar-review]] — `sources/meetings/2026-09-02-hr-recruitment-collateral-hiring-bar-review.md`
- [[sources/meetings/2026-05-11-townhall|2026-05-11-townhall]] — `sources/meetings/2026-05-11-townhall.md`
- [[sources/meetings/2026-02-19-sweden-market-expansion-bjorn-niclas|2026-02-19-sweden-market-expansion-bjorn-niclas]] — `sources/meetings/2026-02-19-sweden-market-expansion-bjorn-niclas.md`
- [[sources/meetings/2026-09-02-poc-journey-costing-and-questionnaire-review|2026-09-02-poc-journey-costing-and-questionnaire-review]] — `sources/meetings/2026-09-02-poc-journey-costing-and-questionnaire-review.md`
- [[sources/meetings/2026-06-17-druul-creative-work|2026-06-17-druul-creative-work]] — `sources/meetings/2026-06-17-druul-creative-work.md`
- [[sources/meetings/2026-05-11-p-to-j-transition-ceo-weekly-meeting|2026-05-11-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-05-11-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-05-11-simar-bonaventure|2026-05-11-simar-bonaventure]] — `sources/meetings/2026-05-11-simar-bonaventure.md`
- [[sources/meetings/2026-04-27-p-to-j-transition-ceo-weekly-meeting|2026-04-27-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-04-27-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-04-29-joyce-call|2026-04-29-joyce-call]] — `sources/meetings/2026-04-29-joyce-call.md`
- [[sources/meetings/2026-04-27-it-ops-status-review|2026-04-27-it-ops-status-review]] — `sources/meetings/2026-04-27-it-ops-status-review.md`
- [[sources/meetings/2026-04-08-ahmed-tewfik-advisory-tech-c-suite-ai-talent|2026-04-08-ahmed-tewfik-advisory-tech-c-suite-ai-talent]] — `sources/meetings/2026-04-08-ahmed-tewfik-advisory-tech-c-suite-ai-talent.md`
- [[sources/meetings/2026-04-07-advisor-market-contingency-tech-org-design|2026-04-07-advisor-market-contingency-tech-org-design]] — `sources/meetings/2026-04-07-advisor-market-contingency-tech-org-design.md`
- [[people/bonaventure-wong/sources/laptop/pdfs/janus-competitor-charts|janus-competitor-charts]] — `people/bonaventure-wong/sources/laptop/pdfs/janus-competitor-charts.md`
- [[sources/meetings/2026-09-22-ceo-finance-runway-poc-fundraising-review|2026-09-22-ceo-finance-runway-poc-fundraising-review]] — `sources/meetings/2026-09-22-ceo-finance-runway-poc-fundraising-review.md`
- [[sources/meetings/2026-07-27-ceo-day-prime-radiant-keppel-hr-website|2026-07-27-ceo-day-prime-radiant-keppel-hr-website]] — `sources/meetings/2026-07-27-ceo-day-prime-radiant-keppel-hr-website.md`
- [[sources/meetings/2026-09-21-russia-market-pitch-ceo-ai-office-sync|2026-09-21-russia-market-pitch-ceo-ai-office-sync]] — `sources/meetings/2026-09-21-russia-market-pitch-ceo-ai-office-sync.md`
- [[sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel|2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel]] — `sources/meetings/2026-07-20-ceo-day-prime-radiant-enrolment-it-ops-keppel.md`
- [[sources/meetings/2026-07-15-emma-sync-persona-certification-keppel-white-label-model|2026-07-15-emma-sync-persona-certification-keppel-white-label-model]] — `sources/meetings/2026-07-15-emma-sync-persona-certification-keppel-white-label-model.md`
- [[sources/meetings/2026-06-25-jake-wimbush-singapore-ir-role-exploration|2026-06-25-jake-wimbush-singapore-ir-role-exploration]] — `sources/meetings/2026-06-25-jake-wimbush-singapore-ir-role-exploration.md`
- [[sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review|2026-06-17-dubai-it-infrastructure-procurement-review]] — `sources/meetings/2026-06-17-dubai-it-infrastructure-procurement-review.md`
- [[sources/meetings/2026-06-12-druul-brand-concepts-and-singapore-reit-pipeline|2026-06-12-druul-brand-concepts-and-singapore-reit-pipeline]] — `sources/meetings/2026-06-12-druul-brand-concepts-and-singapore-reit-pipeline.md`
- [[sources/meetings/2026-04-09-ceo-marketing-onboarding-jll-positioning|2026-04-09-ceo-marketing-onboarding-jll-positioning]] — `sources/meetings/2026-04-09-ceo-marketing-onboarding-jll-positioning.md`
- [[sources/meetings/2026-04-13-marketing-onboarding-go-to-market-strategy|2026-04-13-marketing-onboarding-go-to-market-strategy]] — `sources/meetings/2026-04-13-marketing-onboarding-go-to-market-strategy.md`
- [[sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp|2026-06-11-meeting-discussion-with-jon-ngcvvp]] — `sources/meetings/2026-06-11-meeting-discussion-with-jon-ngcvvp.md`
- [[sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin|2026-06-11-ai-native-stack-intro-jono-austin]] — `sources/meetings/2026-06-11-ai-native-stack-intro-jono-austin.md`
- [[sources/meetings/2026-06-03-training-certification-design-market-update|2026-06-03-training-certification-design-market-update]] — `sources/meetings/2026-06-03-training-certification-design-market-update.md`
- [[sources/meetings/2026-05-20-adia-wanda|2026-05-20-adia-wanda]] — `sources/meetings/2026-05-20-adia-wanda.md`
- [[sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling|2026-05-25-townhall-singapore-launch-ai-tooling]] — `sources/meetings/2026-05-25-townhall-singapore-launch-ai-tooling.md`
- [[sources/meetings/2026-05-21-singapore-market-entry-readiness-review|2026-05-21-singapore-market-entry-readiness-review]] — `sources/meetings/2026-05-21-singapore-market-entry-readiness-review.md`
- [[sources/meetings/2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing|2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing]] — `sources/meetings/2026-10-05-ceo-roundtable-prime-radiant-poc-sequencing.md`
- [[sources/meetings/2026-06-17-it-meeting|2026-06-17-it-meeting]] — `sources/meetings/2026-06-17-it-meeting.md`
- [[sources/meetings/2026-05-18-ai-native-ceo-weekly-platform-review|2026-05-18-ai-native-ceo-weekly-platform-review]] — `sources/meetings/2026-05-18-ai-native-ceo-weekly-platform-review.md`
- [[sources/meetings/2026-11-02-ceo-roundtable|2026-11-02-ceo-roundtable]] — `sources/meetings/2026-11-02-ceo-roundtable.md`
- [[sources/meetings/2026-10-28-p-to-j-transition-ceo-weekly-meeting|2026-10-28-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-10-28-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review|2026-10-27-ceo-prime-radiant-hosting-ip-review]] — `sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review.md`
- [[sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend|2026-10-28-cto-update-prime-radiant-cloud-it-spend]] — `sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend.md`
- [[sources/meetings/2026-01-08-ceo-market-expansion-briefing-bjorn-niclas|2026-01-08-ceo-market-expansion-briefing-bjorn-niclas]] — `sources/meetings/2026-01-08-ceo-market-expansion-briefing-bjorn-niclas.md`
- [[sources/meetings/2026-10-27-ceo-roundtable|2026-10-27-ceo-roundtable]] — `sources/meetings/2026-10-27-ceo-roundtable.md`
- [[sources/meetings/2026-10-27-ai-native-ceo|2026-10-27-ai-native-ceo]] — `sources/meetings/2026-10-27-ai-native-ceo.md`
- [[sources/meetings/2026-10-20-jd-build-process|2026-10-20-jd-build-process]] — `sources/meetings/2026-10-20-jd-build-process.md`
- [[sources/meetings/2026-10-20-cto-update|2026-10-20-cto-update]] — `sources/meetings/2026-10-20-cto-update.md`
- [[sources/meetings/2026-10-19-townhall|2026-10-19-townhall]] — `sources/meetings/2026-10-19-townhall.md`
- [[sources/meetings/2026-10-19-townhall-prime-radiant-showcase|2026-10-19-townhall-prime-radiant-showcase]] — `sources/meetings/2026-10-19-townhall-prime-radiant-showcase.md`
- [[sources/meetings/2026-11-09-ai-native-ceo-decision-layer-value-metrics|2026-11-09-ai-native-ceo-decision-layer-value-metrics]] — `sources/meetings/2026-11-09-ai-native-ceo-decision-layer-value-metrics.md`
- [[sources/meetings/2026-10-07-finance-01m48cfb|2026-10-07-finance-01m48cfb]] — `sources/meetings/2026-10-07-finance-01m48cfb.md`
- [[sources/meetings/2026-11-23-ai-native-ceo|2026-11-23-ai-native-ceo]] — `sources/meetings/2026-11-23-ai-native-ceo.md`
- [[sources/meetings/2026-11-24-cto-update|2026-11-24-cto-update]] — `sources/meetings/2026-11-24-cto-update.md`
- [[people/bonaventure-wong/sources/laptop/docs/janus-digital-chief-legal-officer-jd-3|janus-digital-chief-legal-officer-jd-3]] — `people/bonaventure-wong/sources/laptop/docs/janus-digital-chief-legal-officer-jd-3.md`
- [[people/bonaventure-wong/sources/laptop/notes/druul-creative-topics|druul-creative-topics]] — `people/bonaventure-wong/sources/laptop/notes/druul-creative-topics.md`
- [[people/bonaventure-wong/sources/laptop/docs/janus-digital-internal-messaging-guide-draft-v1-2-redline|janus-digital-internal-messaging-guide-draft-v1-2-redline]] — `people/bonaventure-wong/sources/laptop/docs/janus-digital-internal-messaging-guide-draft-v1-2-redline.md`
- [[sources/meetings/2026-12-08-ceo-roundtable-9x2ga|2026-12-08-ceo-roundtable-9x2ga]] — `sources/meetings/2026-12-08-ceo-roundtable-9x2ga.md`
