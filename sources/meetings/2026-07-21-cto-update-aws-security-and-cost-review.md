---
type: source
source_type: meeting
title: "CTO Update: AWS Security and Cost Review"
slug: 2026-07-21-cto-update-aws-security-and-cost-review
created: 2026-07-21
captured_by: bonaventure-wong
attendees: [jon-austin, bonaventure-wong]
duration_min: 71
fireflies_id: 01KXWFREXX5Y50C9F1TJS0XXXT
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-09-20T08:11:51Z"
parser_version: 5
summary: "First structured weekly CTO one-to-one between Jon Austin and Bonaventure Wong, run off a rough deck that Jon intends to become a rolling living document"
topics: [aws security audit, s3 data exposure, backup and encryption gaps, cloud cost optimisation, multi-region infrastructure as code, data sovereignty, edge deployment, sister company separation]
decisions: [remediate-aws-security-gaps-before-client-audit, singapore-first-then-infrastructure-as-code-template, customer-owns-production-edge-cost-and-responsibility, in-country-data-and-model-localisation-posture, separate-from-sister-company-and-fork-the-stack]
action_items_count: 7
confidence_overall: high
original_title: CTO update
people_review: pending
---

# CTO Update: AWS Security and Cost Review

**Date:** 2026-07-21
**Attendees:** [[jono-austin]], [[bonaventure-wong]]
**Duration:** 71 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KXWFREXX5Y50C9F1TJS0XXXT)

---

## Summary

First structured weekly CTO one-to-one between Jon Austin and Bonaventure Wong, run off a rough deck that Jon intends to become a rolling living document. The bulk of the call was Jon's first-pass audit of the AWS estate behind the Singapore deployment: an internet-facing S3 bucket holding what appears to be a proprietary code archive and a database knowledge dump left over from the Dubai-to-Singapore migration, virtual machines with SSH exposed (one with all ports open), root-account MFA tied to a personal software token rather than a hardware key, IAM users not forced into MFA, one-year-lived API keys, over-permissive service IAM roles, unencrypted EBS volumes, no snapshots or backups at all, and AWS credentials sitting outside corporate SSO with passwords emailed. Jon put the fix at roughly 100-120 hours and proposed a prioritised two-tier remediation plan this week; Bonaventure initially framed remediation as something a commercial audit would force, then agreed to do it now and named it top priority. They also agreed to harden Singapore first and then turn that deployment into an infrastructure-as-code template for the UK and other regions, discussed trimming the roughly $10k/month AWS bill by $4-5k, and set the posture that production edge hardware in customer buildings is the client's cost and contractual responsibility. Bonaventure clarified a scope boundary Jon had misread: the models are owned by the sister company's ten China-based developers on a deferred-payment turnkey arrangement, Michael's AI office is internal-use only and never customer-facing, and the Rosa/Euclid PJ department is the clean room. Unresolved: how Janus engages if Keppel demands deployment in its own data centre, and how fast the separation from the sister company can run - Jon pushing for about three months against Bonaventure's twelve-month, commercially-gated earmark.

## Decisions

- [[remediate-aws-security-gaps-before-client-audit]] — Fix the AWS security gaps now rather than waiting for a client audit
- [[singapore-first-then-infrastructure-as-code-template]] — Harden Singapore first, then template it as infrastructure as code
- [[customer-owns-production-edge-cost-and-responsibility]] — Production edge hardware is the customer's cost and responsibility
- [[in-country-data-and-model-localisation-posture]] — Keep data and the model in-country as the commercial moat
- [[separate-from-sister-company-and-fork-the-stack]] — Separate from the sister company and fork the stack

## Action items

- [ ] @jono-austin Write prioritised AWS remediation plan with urgent and non-urgent tiers (due: 2026-07-25)
  - Why: Jon's first audit of the AWS estate found an internet-facing S3 bucket holding proprietary code and a database dump, a VM with all ports open, root MFA tied to a personal software token, one-year API keys, unencrypted EBS volumes and no backups at all, plus around a hundred further items. A sequenced plan is needed to close the live exposure before a customer security review.
  - Definition of done: Written line-by-line remediation plan with fix procedure per finding, split into immediate and non-urgent tiers, shared with Bonaventure and the infrastructure team.
  - Depends / related: Depends on Bonaventure's go-ahead (given in this meeting) and on Henry and the PJ infrastructure team to execute. Estimated 100-120 hours of effort in total.
  - Owner reasoning: First-person commitment - Jon proposed the plan and twice said he would build it this week; Bonaventure then named it top priority.
  - Parent task hint: AWS infrastructure hygiene and security remediation
  - Dedupe search terms: aws remediation, security hygiene, s3 bucket, ebs encryption, jon austin
  - Evidence: Jon Austin: So recommendation is we just build like a prioritised remediation plan which I can put together this week.
- [ ] @jono-austin Clean up the public Singapore S3 bucket of migration leftovers (owner confidence: medium)
  - Why: An internet-facing S3 bucket in Singapore, intended only to serve web application content, also holds a zip of what Jon believes is Janus proprietary code and a database knowledge dump, apparently left over from the Dubai to Singapore migration. S3 exposure is the most common form of IP and PII leakage.
  - Definition of done: Bucket contents classified; non-public artefacts deleted or moved to a private store; only web application content remains publicly readable.
  - Depends / related: Needs Henry and whoever ran the Dubai to Singapore migration to confirm what the database dump contains before deletion. Part of the wider AWS remediation plan.
  - Owner reasoning: Jon found the issue and stated the need in the first person, but execution will run through Henry and the infrastructure team once the remediation plan is agreed.
  - Parent task hint: AWS infrastructure hygiene and security remediation
  - Dedupe search terms: s3 bucket, singapore, migration leftovers, source code exposure, public bucket
  - Evidence: Jon Austin: So I think we definitely need to go back and clean up this, this S3 bucket.
- [ ] @jono-austin Identify AWS cost reductions to cut the monthly bill by 4-5k USD
  - Why: AWS spend has plateaued at about $10k USD per month because the Singapore environment is production-sized and runs 24/7 while only serving a POC. Bonaventure wants per-building cost held down against a $10-15k per building per month recovery fee, and Jon believes $4-5k a month can be trimmed without service impact.
  - Definition of done: Costed list of resources to resize, schedule or decommission with projected monthly saving, agreed with Bonaventure before changes are applied.
  - Depends / related: Confirmed in the meeting that the AI office (Michael) runs on Google Cloud and Vertex, not this estate, so that footprint can be scaled back. Note Janus gets no infrastructure line item from the sister company's development environments.
  - Owner reasoning: First-person commitment - Jon raised the cost question, proposed the saving range and explicitly took the item away after Bonaventure confirmed the AI office runs on separate Google infrastructure.
  - Parent task hint: AWS infrastructure hygiene and security remediation
  - Dedupe search terms: aws cost optimisation, singapore footprint, 10k per month, right-sizing, unit economics
  - Evidence: Jon Austin: All right, I'll take that one away.
- [ ] @jono-austin Review in-building edge server security, connectivity and deployment model (raised by @bonaventure-wong)
  - Why: Bonaventure asked for the in-building edge server to be assessed for security and residual data, and flagged that connectivity quality varies by market. The edge becomes the client's cost and contractual responsibility in production, so Janus needs a defined, low-friction recommended configuration rather than handing over a raw solution.
  - Definition of done: Written edge design review covering security, residual data, per-market connectivity requirements, and a recommended customer configuration and deployment procedure.
  - Depends / related: Needs input from Rosa and the PJ department on what the developers have shipped, and engagement with the building management technology team on the customer side.
  - Owner reasoning: Direct delegation - Bonaventure asked Jon to look at edge security, then raised connectivity quality, and Jon took notes on both and on the friction problem.
  - Parent task hint: Path to production - Singapore
  - Dedupe search terms: edge server, in-building deployment, connectivity, customer edge, security review
  - Evidence: jdg-cr02 DXB Office: So I would like you to have a look at that as well.
- [ ] @jono-austin Draft data sovereignty white paper covering the five key markets
  - Why: Janus expects to pursue UK deals within roughly three months and wants sovereignty objections preempted rather than raised in the customer meeting. Bonaventure also wants localisation positioned as a competitive moat and as the source of platform policy, such as barring customer card data from leaving the country.
  - Definition of done: White paper covering the five key markets, a scenario matrix against Dubai head office, China and the sister company, and the resulting policy positions, shared with Bonaventure.
  - Depends / related: Long-tail item requiring legal and compliance input per market; feeds the sales narrative for UK, Malaysia and Thailand entry.
  - Owner reasoning: First-person commitment - Jon proposed the white paper as his approach to the sovereignty workstream and Bonaventure endorsed it as a good approach.
  - Parent task hint: Data sovereignty study
  - Dedupe search terms: data sovereignty, white paper, five markets, localisation, compliance matrix
  - Evidence: Jon Austin: What my thinking is in terms of an approach is to just put together like a bit of a white paper
- [ ] @jono-austin Send Bonaventure a note on SaaS versus on-prem tenancy economics
  - Why: Keppel owns a data centre and is a landlord to AWS, so a request to run on customer infrastructure is likely. Jon warned that on-prem deployment across ten customers changes management cost and unit economics exponentially, and Bonaventure wants to retain ownership of the platform and source code.
  - Definition of done: Written note comparing SaaS versus on-prem and multi- versus single-tenant models with operational and unit-economic consequences, sent to Bonaventure.
  - Depends / related: Links to the data sovereignty white paper and to whatever Keppel ultimately asks for on hosting. PII masking capability could reduce resistance in risk assessments.
  - Owner reasoning: First-person commitment - Jon said he would send a note and made himself a reminder during the call.
  - Parent task hint: Data sovereignty study
  - Dedupe search terms: multi-tenant, on-prem, unit economics, tenancy model, keppel data centre
  - Evidence: Jon Austin: I'll just, I'll just send you a note on this because there is huge implications.
- [ ] @jono-austin Draft the transition plan for bringing development in house (due: 2026-07-28; raised by @bonaventure-wong)
  - Why: Bonaventure wants Janus disconnected from the sister company with its own fork within twelve months, and says the team build worries him more than contracts. Jon has flagged a roughly monthly release cadence as below startup velocity, so this plan carries both the separation and the velocity question.
  - Definition of done: Written transition plan covering headcount, infrastructure, AI-assisted delivery and team build, tabled at the next weekly CTO one-to-one.
  - Depends / related: Jon expects to lean heavily on Rosa. Gated by commercial readiness - Bonaventure wants ten markets before the model is sustainable and pushed Jon's three-month ambition to a twelve-month earmark.
  - Owner reasoning: Bonaventure raised the transition question and the team concern; Jon committed in the first person to prioritise the plan and to add it to next week's agenda.
  - Parent task hint: Separation from the sister company
  - Dedupe search terms: transition plan, in-housing, sister company, developer headcount, release velocity
  - Evidence: Jon Austin: Well I'll prioritise putting together that plan.

## 🎯 This week

- @jono-austin Share the weekly CTO deck with Bonaventure and establish it as the rolling agenda and living document for the one-to-one.
- @jono-austin Track down and start using the AI skills the team has already shared in Slack rather than building weekly material by hand. (raised by @bonaventure-wong)
- @team Infrastructure hygiene and the Singapore path to production are the top priority ahead of the longer-tail sovereignty and clean-room work. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Expand into roughly ten countries - UK next after Singapore, then Malaysia and Thailand - because Singapore POC revenue alone will not sustain the business and global hotel and mall operators such as Radisson, Accor and Shangri-La need presence in their other markets. (owner: @bonaventure-wong; horizon: year)
- Build a high-performance, AI-native delivery team inside Janus to replace reliance on the sister company's traditional developers. (owner: @bonaventure-wong; horizon: year)
- Move infrastructure definition into the development process so developers own the infrastructure-as-code alongside the software, making deployment a single package rather than software plus separately-managed infrastructure. (owner: @jono-austin)

## Findings

- The internet-facing S3 bucket serving the Singapore web application also contains a zip of what Jon believes is Janus proprietary code and a database knowledge dump, apparently staged during the Dubai-to-Singapore migration and never removed; some objects are even annotated with 'migration'. (stated by @jono-austin)
- There are no EBS snapshots and no form of backup at all in the Singapore deployment - the same gap the team had to rebuild from scratch after Dubai. (stated by @jono-austin)
- AWS identity posture is weak across the board: the root account's MFA is a software token on someone's personal device rather than a hardware key in a safe, IAM users are not forced to enrol in MFA, API keys carry one-year validity instead of about thirty days, service-level IAM roles are over-permissive, and AWS credentials sit outside Janus corporate identity - Jon's own password arrived by email. (stated by @jono-austin)
- AWS spend has plateaued at roughly $10,000 USD per month because the Singapore environment was deployed production-ready and runs 24/7 while serving only a POC; Jon believes $4,000-5,000 a month could be trimmed. (stated by @jono-austin)
- Jon sized the whole remediation programme at roughly 100-120 hours of effort, with most individual fixes taking five to ten minutes. (stated by @jono-austin)
- The customer-facing solution is containerised and portable with no meaningful AWS lock-in, so it would move to Google or another cloud; the only AWS-specific pieces Jon saw relate to machine-learning services. (stated by @jono-austin; confidence: medium)
- The models are owned by the sister company, which runs ten China-based developers on a turnkey monthly fee with payment deferred for one to two years; Michael's AI office is internal-use only and never customer-facing, and everything routes through Rosa and Euclid's PJ department, which is the clean room. (stated by @bonaventure-wong)
- Release cadence is roughly once a month, which Jon named as below startup velocity and the main technology-side gap, distinct from commercial progress. (stated by @jono-austin; confidence: medium)
- Keppel is the strategic template account and also a landlord to AWS with its own data centre, so a platform audit and a request to host on Keppel infrastructure are both foreseeable. (stated by @jono-austin; confidence: medium)

## Open questions

- If Keppel insists on running the platform in its own data centre or cloud, how does Janus engage commercially and technically? (raised by @bonaventure-wong)
- How fast should the separation from the sister company and the move to an in-house AI-native team actually happen? (raised by @jono-austin)

## Blockers

- Commercial readiness blocks accelerating the separation from the sister company: Singapore contracts are all POCs and will not generate enough revenue to sustain the global model, so Bonaventure needs presence in around ten markets before committing to an in-house team. (blocks: [[separate-from-sister-company-and-fork-the-stack]]; owner: @bonaventure-wong)

## Tool mentions

- [[aws]] — the platform's current cloud, audited in detail for security gaps and cost
- [[google-cloud]] — the AI office's isolated infrastructure, using Vertex, separate from the AWS estate
- [[tencent-cloud]] — the sister company's cheaper development cloud, contrasted with the AWS deployment
- [[mission-plus]] — agreed as the system for tracking Jon's capped monthly hours instead of timesheets

## Topics

- aws security audit
- s3 data exposure
- backup and encryption gaps
- cloud cost optimisation
- multi-region infrastructure as code
- data sovereignty
- edge deployment
- sister company separation

## Related

- Vendor: [[keppel]] — the strategic template client whose audit expectations set the security bar, and a potential on-prem host
- Vendor: [[persagy]] — sister company that owns the models and the ten China-based developers; rendered as 'Posagi' by the transcriber
- Vendor: [[morgan-stanley]] — named as an opening pipeline opportunity around preparing fragmented business data for AI
- Person: [[michael-bruck]] — AI office lead, clarified as internal-use only and running on Google Vertex, not on the AWS estate
- Person: [[rosa]] — PJ department lead Jon will lean on for the transition and edge work; praised by both as especially helpful
- Person: [[euclid]] — long-standing colleague of Bonaventure heading the PJ department; rendered as 'isolude' and 'Lucid' by the transcriber
- Person: [[henry]] — infrastructure team member in the PJ department who will receive the security findings
- Person: [[william-aikens]] — Europe representative arranging Bonaventure's UK and France schedule
- Concept candidate: Data Sovereignty — subject of a planned white paper and the basis of the in-country localisation moat
- Concept candidate: Data Clean Room — controlled, auditable channel for moving data between Janus and the sister company; solution design underway
- Concept candidate: Infrastructure As Code — the mechanism for turning the Singapore deployment into a reusable multi-region template

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KXWFREXX5Y50C9F1TJS0XXXT)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `bonaventure-wong` is on the page, but Fireflies does not list them as a speaker.
- Fireflies lists `jdg-cr02` as a speaker, but the page does not.
