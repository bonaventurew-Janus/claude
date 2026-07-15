---
type: source
source_type: meeting
title: IT  Meeting
slug: 2026-05-19-it-meeting
created: 2026-05-19
captured_by: bonaventure-wong
attendees: [andrey-timokhov, euclid-wong, jdg-cr01-dxb-room, dhyey-m, joyce-w]
duration_min: 32
fireflies_id: 01KRZR05RBZR615G1HVKG3VCED
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-06-04T13:35:20Z"
parser_version: 3
summary: "The Dubai IT team walked Bonaventure through their current workstream: M365 licensing is now reliably paid via bank invoice (a 6,700 invoice on Friday delivered licences same day) on a single global tenant covering all offices, with full migration off the credit card planned once the monthly trial l"
topics: [m365-licensing, laptop-migration, zendesk-rollout, white-paper-form, av-procurement, singapore-onboarding, website-hosting, iso-priorities]
decisions: [2026-05-19-single-global-m365-tenant, 2026-05-19-hold-white-paper-website, 2026-05-19-zendesk-rollout-this-week]
action_items_count: 7
confidence_overall: medium
migrated_from: people/bonaventure-wong/meetings/2026-05-19-it-meeting.md
canonicalized_at: "2026-07-15T11:16:10Z"
---

# IT  Meeting

**Date:** 2026-05-19
**Attendees:** [[andrey-timokhov]], [[euclid-wong]], [[jdg-cr01-dxb-room]], [[dhyey-m]], [[joyce-w]]
**Duration:** 32 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KRZR05RBZR615G1HVKG3VCED)

---

## Summary

The Dubai IT team walked Bonaventure through their current workstream: M365 licensing is now reliably paid via bank invoice (a 6,700 invoice on Friday delivered licences same day) on a single global tenant covering all offices, with full migration off the credit card planned once the monthly trial licences near expiry. The team is migrating users from Google laptops to managed Microsoft laptops (a new hire 'DA' is handling this) and resolved a Google email-deliverability block on a new Engage/marketing address. A white-paper request form / website rebuild that Andrew requested via the AI team was discussed; Bonaventure put it on hold, questioning why AI natives are building the website, why it is a priority over ISO work, and where the leads would come from. Zendesk is ready to roll out this week with Slack/email/direct intake channels and an SLA priority model. The team also reviewed AV/conferencing procurement (visiting Logitech) and logistics for getting a laptop to new Singapore hire Matthew, whose start date needs confirmation with HR (June 8 vs July).

## Decisions

- [[2026-05-19-single-global-m365-tenant]] — Single global M365 tenant for all offices
- [[2026-05-19-hold-white-paper-website]] — Put white-paper form and website rebuild on hold
- [[2026-05-19-zendesk-rollout-this-week]] — Roll out Zendesk IT service desk this week

## Action items

- [ ] @euclid-wong Request a new consolidated invoice from LW.COM to cover all M365 licences when the monthly trial licences near expiry, then fully migrate billing off the credit card.
- [ ] @euclid-wong Itemise the M365 licences per entity / per user in the budget so costs can be allocated to each office. (raised by @bonaventure-wong)
- [ ] @bonaventure-wong Talk to Andrew about the white-paper request form to clarify why it is needed and where the leads would come from.
- [ ] @euclid-wong Visit Logitech to evaluate conferencing audio/video hardware to improve town-hall and meeting sound quality, and report back. (due: 2026-05-20)
- [ ] @euclid-wong Confirm the Singapore new hire Matthew's actual start date with HR (June 8 vs July). (raised by @bonaventure-wong)
- [ ] @bonaventure-wong Double-check the Singapore new hire's start date with Mary/HR ahead of the 11am hotel meeting tomorrow. (due: 2026-05-20)
- [ ] @euclid-wong Prepare a spare laptop for the Singapore new hire and route it via Rosa to Beijing, then Joyce carries it to Singapore.

## 🎯 This week

- @euclid-wong Complete the remaining laptop migrations from Google to managed Microsoft laptops; only a couple of users remain plus two travellers (Bonaventure and Theresa).
- @IT team (DXB) Handle the white-paper/website request internally and figure out why it is diverting resources away from ISO. (raised by @bonaventure-wong)
- @team Hold the next town hall inside the office open space rather than the outdoor area to test whether it improves audio. (raised by @bonaventure-wong)

## 🏔️ Long horizon

- Introduce an AI agent into the Zendesk service desk to resolve most trouble tickets automatically via a knowledge database. (owner: @euclid-wong)
- Run a joint evaluation of IT setup across the office and Singapore, then use the results to decide how to roll out IT to the UK and other markets. (owner: @euclid-wong; horizon: quarter)
- Explore permanent WeWork offices with built-in meeting rooms (like Singapore) as part of the final-stage office build-up, and add AV/meeting-room requirements to the per-location requirements list. (owner: @euclid-wong; horizon: quarter)

## Findings

- A 6,700 M365 licence invoice paid Friday delivered licences the same day, proving the bank-invoice licensing channel reliable. (stated by @euclid-wong)
- Emails from the new Engage marketing address were being blocked by Google due to low spam reputation as a new address; a ticket with Google resolved it. (stated by @euclid-wong)
- The main website is static HTML hosted as a placeholder; adding a dynamic white-paper form would require a more proper dynamic site, with Hostinger and Cloudflare floated as hosting options. (stated by @euclid-wong)
- The procurement AV demo offered ceiling-microphone/tower setups better suited to a later owned-office program; the demoed mid-size unit has 16 microphones, 10 speakers, and distance-limited pickup up to ~20 metres. (stated by @euclid-wong; confidence: medium)
- The current conferencing device degrades when the battery is low and in the larger town-hall space, possibly due to noise cancellation or an older Bluetooth frequency causing audio delay/dropouts. (stated by @bonaventure-wong; confidence: medium)

## Open questions

- Why is the AI natives / dev team doing website and white-paper work for Andrew? (raised by @bonaventure-wong)
- Where are the white-paper request leads coming from, and why are we sharing the white paper if the lead source is undefined? (raised by @bonaventure-wong)
- What is the new conferencing/AV product we should adopt to fix the current audio quality problems? (raised by @bonaventure-wong)
- Is the Singapore new hire Matthew actually starting June 8, and is he in between jobs? (raised by @bonaventure-wong)

## Blockers

- The white-paper form and website work is blocked pending definition of the lead channel and Bonaventure's review; it is being deprioritised below ISO. (blocks: [[white-paper-form]]; owner: @bonaventure-wong)

## Tool mentions

- [[microsoft-365]] — company-wide licensing on a single global tenant, migrating billing to bank invoice
- [[zendesk]] — IT service desk being rolled out company-wide this week with SLA priority model
- [[slack]] — ticket-submission intake channel for the IT service desk via a read-only channel and request button
- [[google-workspace]] — users migrating off Google laptops; Google support resolved an email-blocking issue
- [[logitech]] — vendor to be visited for conferencing audio/video hardware
- [[hostinger]] — candidate cloud host for a dynamic website rebuild
- [[cloudflare]] — alternative hosting option Michael suggested for the website
- [[wework]] — current office provider; asked to look at permanent offices with built-in meeting rooms

## Topics

- m365-licensing
- laptop-migration
- zendesk-rollout
- white-paper-form
- av-procurement
- singapore-onboarding
- website-hosting
- iso-priorities

## Related

- Person: [[bonaventure-wong]] — CEO chairing the meeting; took the lead on the website decision
- Person: [[andrew-soane]] — marketing curator who requested the white-paper form / website work
- Person: [[michael-bruck]] — AI Office curator who suggested Cloudflare for hosting
- Person: [[jehad-altoutou]] — AI/dev team member pulled into the white-paper form meeting
- Person: [[theresa-wong]] — one of two travelling users whose laptop migration is deferred
- Person: [[joyce-w]] — Singapore staff relaying the new-hire laptop
- Person: [[dhyey-m]] — new IT team member handling laptop replacement
- Person: [[matthew]] — Singapore new hire needing a laptop and confirmed start date
- Person: [[rosa]] — carrying the laptop from to Beijing en route to Singapore
- Vendor: [[microsoft-365]] — licensing discussed at length
- Vendor: [[zendesk]] — service-desk rollout, primary IT initiative
- Vendor: [[logitech]] — AV hardware vendor visit planned
- Concept: [[iso]] — named by CEO as the current priority that should outrank the website work
- Project: [[singapore-marketing-launch]] — context for the white-paper form request

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KRZR05RBZR615G1HVKG3VCED)
