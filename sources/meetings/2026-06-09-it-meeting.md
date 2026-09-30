---
type: source
source_type: meeting
title: IT Meeting
slug: 2026-06-09-it-meeting
created: 2026-06-09
captured_by: bonaventure-wong
attendees: [bonaventure-wong, andrey-timokhov]
duration_min: 23
fireflies_id: 01KT0VV5TZCGHQ53Q37FGK8MQA
audience: department
departments: [it-ops, office-of-ceo]
dept_scope: [it-ops, office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-09T09:10:13Z"
parser_version: 3
summary: "IT team presented monthly M365 licensing costs ($2,385 for 30 seats) and budget alignment issues with 2026-06-09-finance"
topics: [m365-licensing, budget-alignment, hardware-procurement, onboarding, device-management, subscription-review, fireflies-reliability]
decisions: [2026-06-09-m365-approval-to-ann, 2026-06-09-laptop-contingency, 2026-06-09-budget-first-sheet, 2026-06-09-1password-review, 2026-06-09-fireflies-debug]
action_items_count: 5
confidence_overall: high
migrated_from: people/bonaventure-wong/meetings/2026-06-09-it-meeting.md
canonicalized_at: "2026-07-15T11:16:10Z"
people_review: pending
---

# IT Meeting

**Date:** 2026-06-09
**Attendees:** [[bonaventure-wong]], [[andrey-timokhov]]
**Duration:** 23 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KT0VV5TZCGHQ53Q37FGK8MQA)

---

## Summary

IT team presented monthly M365 licensing costs ($2,385 for 30 seats) and budget alignment issues with 2026-06-09-finance. Bonaventure directed IT to coordinate with Ann Greed for approval rather than CEO sign-off, noting budget and actuals are out of sync. Discussed upcoming hardware needs for CLO and training hires, with laptop costs rising 50% and need for alternative vendors (Dell, ASUS). Team reviewed onboarding process improvements, Apple device management testing, subscription costs, and concerns about Fireflies reliability; Michael offered to debug Fireflies issues and Whisper mentioned as alternative.

## Decisions

- [[m365-approval-to-ann]] — M365 approval delegated to Finance (Ann Greed)
- [[laptop-contingency]] — Establish contingency plan for laptop sourcing
- [[budget-first-sheet]] — Create per-seat cost model as first sheet in budget
- [[1password-review]] — Review 1Password necessity and cheaper alternatives
- [[fireflies-debug]] — Debug Fireflies or evaluate alternatives

## Action items

- [ ] @andrey-timokhov Coordinate with Ann Greed in Finance to obtain approval and ensure M365 budget is in sync with actual costs. (due: 2026-06-13; raised by @bonaventure-wong)
- [ ] @IT team Process M365 license payment before Monday (2026-06-16) when current licenses expire. (due: 2026-06-13; raised by @andrey-timokhov)
- [ ] @andrey-timokhov Test Apple device management profile and certificate on spare MacBook.
- [ ] @andrey-timokhov Identify alternative laptop vendors (Dell, retail ASUS models) and obtain quotes in case primary supplier is unavailable or prices increase further. (raised by @bonaventure-wong)
- [ ] @andrey-timokhov Align IT budget with HR and other departments' headcount plans to ensure accurate per-seat cost modeling. (raised by @bonaventure-wong)

## 🎯 This week

- @IT team Finalize and submit M365 payment to 2026-06-09-finance before licenses expire on Monday. (raised by @andrey-timokhov)
- @andrey-timokhov Begin testing Apple device management implementation on spare device.

## 🏔️ Long horizon

- Plan for server infrastructure for engineering team, anticipated to begin in August onwards as organization scales. (horizon: weeks)
- Define cloud hosting strategy for training resources, AI sandboxes, and company website separate from business infrastructure. (horizon: weeks)
- Streamline M365 and IT procurement process to reduce cross-functional approval dependencies and improve cycle time. (owner: @andrey-timokhov; horizon: quarter)
- Align IT budget model with company headcount planning and departmental growth to eliminate budget-actuals mismatch. (owner: @andrey-timokhov; horizon: quarter)

## Findings

- Laptop hardware costs have increased 50% for the standard model (now 6000 from previous forecast), driven by CPU and memory component inflation. (stated by @andrey-timokhov)
- Matthew's onboarding was smooth overall; minor confusion emerged around password management with separate passwords for computer vs Google systems that will be standardized in future onboarding messaging. (stated by @andrey-timokhov)
- Two new hires are planned: CLO and training person, which will require hardware procurement and IT onboarding. (stated by @andrey-timokhov)
- ASUS Singapore vendor recommends purchasing current models immediately due to expected price increases. (stated by @andrey-timokhov)
- IT currently lacks visibility into per-seat cost modeling and cannot accurately forecast costs without headcount information from HR. (stated by @bonaventure-wong)
- Fireflies has experienced significant reliability issues over the past couple months including app sign-on looping and file disappearance. (stated by @andrey-timokhov)
- UK laptop warranty coverage is superior compared to other markets, though business-grade models are significantly more expensive than retail alternatives. (stated by @andrey-timokhov; confidence: medium)

## Open questions

- What is the optimal approach to streamline the M365 payment and approval process to avoid multi-level sign-off bottlenecks in the future? (raised by @andrey-timokhov)
- Should IT purchase business-grade enterprise laptops with extended warranty or retail models with post-warranty repair coverage? (raised by @bonaventure-wong)
- What cloud hosting strategy should be used for training resources, AI sandboxes, and the company website? (raised by @bonaventure-wong)
- Is 1Password cost-justified for the entire organization or should cheaper password management alternatives be adopted? (raised by @bonaventure-wong)

## Blockers

- M365 licenses expire on Monday 2026-06-16 and require payment this week to maintain service continuity. (blocks: m365-licensing; owner: @andrey-timokhov)
- Fireflies reliability issues (looping, file disappearance) are blocking effective use of the tool and require urgent debugging or replacement evaluation. (blocks: [[fireflies]]; owner: @michael-bruck)

## Tool mentions

- [[microsoft-365]] — Monthly licensing costs and payment approval process
- [[asus]] — Primary laptop vendor with price increases and availability concerns
- [[dell]] — Alternative laptop vendor being considered as contingency
- [[monday-com]] — Subscription tool with single sign-on integration
- [[slack]] — Single sign-on integration with IT infrastructure
- [[fireflies]] — Meeting recording tool experiencing reliability issues, may be replaced

## Topics

- m365-licensing
- budget-alignment
- hardware-procurement
- onboarding
- device-management
- subscription-review
- fireflies-reliability

## Related

- Person: [[ann-greed]] — Finance lead responsible for M365 budget approval and VAT recovery
- Person: [[michael-bruck]] — Tasked with debugging Fireflies issues and evaluating alternatives
- Vendor: [[asus]] — Primary laptop supplier with price increases and potential stock constraints
- Vendor: [[dell]] — Alternative laptop vendor being considered

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KT0VV5TZCGHQ53Q37FGK8MQA)

## People review
Checked against Fireflies' current speaker labels (people retrofit). This page was edited by a person, so nothing on it was changed; please confirm:

- `andrey-timokhov` is on the page, but Fireflies does not list them as a speaker.
- Fireflies gives 'jdg cr01 dxb office' to more than one voice.
