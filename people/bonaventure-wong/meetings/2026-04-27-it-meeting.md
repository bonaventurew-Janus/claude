---
type: source
source_type: meeting
title: IT  Meeting
slug: 2026-04-27-it-meeting
created: 2026-04-27
captured_by: bonaventure-wong
attendees: [bonaventure-wong, euclid-wong, andrey-timokhov, dxb-wework-cr01, jdg-cr01]
duration_min: 57
fireflies_id: 01KPMP9WBYBQGD407DVNHYGCJJ
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
sensitivity_reason: "IT status review covering AWS migration costs, Windows licensing, and vendor payment setup — business-operational, no personal salary or private data."
task_tracker: none
parsed_at: "2026-06-04T13:46:07Z"
parser_version: 3
summary: "IT status review covering the AWS data-retrieval case (running ~7,600 USD this month, with a ~3,000 USD overrun tied to data synchronisation; AWS assigned extra technical staff and a partner is helping at no cost to Janus)"
topics: [aws-migration, windows-licensing, email-signatures, offboarding, av-vendor, vendor-payment-cards, domains]
decisions: [2026-04-27-self-host-signature-images, 2026-04-27-per-vendor-payment-cards]
action_items_count: 6
confidence_overall: high
---

# IT  Meeting

**Date:** 2026-04-27
**Attendees:** [[bonaventure-wong]], [[euclid-wong]], [[andrey-timokhov]], [[dxb-wework-cr01]], [[jdg-cr01]]
**Duration:** 57 min
**Fireflies:** [original meeting](https://app.fireflies.ai/view/01KPMP9WBYBQGD407DVNHYGCJJ)

---

## Summary

IT status review covering the AWS data-retrieval case (running ~7,600 USD this month, with a ~3,000 USD overrun tied to data synchronisation; AWS assigned extra technical staff and a partner is helping at no cost to Janus). The team is still working through the Windows 11 Pro licence issue, blocked by a broken workflow at distributor Ingram/lw.com, which in turn blocks the Microsoft 365 licence request. Andrey demoed a new automated email-signature manager (Google Apps Script pulling from Google Workspace, with images now self-hosted on the genusd.com site) that lets Janus close the old Signature Hound account. Offboarding of Jonathan was the first run of the new process (Google account removal plus revoking all OAuth app authorizations including Slack). An AV vendor (AVI-SPL) visited and will send a proposal covering conference-room AV, room-booking panels, and worldwide laptop supply. Bonaventure directed a move to per-vendor payment cards (coordinated via Finance/Ann) to control subscription spend, prompted partly by rising Claude/OpenClaw charges.

## Decisions

- [[2026-04-27-self-host-signature-images]] — Self-host email-signature images and retire Signature Hound
- [[2026-04-27-per-vendor-payment-cards]] — Issue one payment card per vendor

## Action items

- [ ] @andrey-timokhov Check with Rosa on the POC charges Persechi paid, since that cost should come back to Janus, and locate the contract. (raised by @bonaventure-wong)
- [ ] @andrey-timokhov Send Bonaventure the invoice for the ~3,400 USD Microsoft licence payment once it is ready.
- [ ] @bonaventure-wong Bring in a spare LG phone tomorrow for Andrey to use for mobile-device testing. (due: 2026-04-28; raised by @andrey-timokhov)
- [ ] @andrey-timokhov Go through the full list of managed vendors and document each vendor's normal daily and monthly charge limits for Finance to set up cards. (raised by @bonaventure-wong)
- [ ] @bonaventure-wong Get Ann to create the per-vendor payment cards once the vendor limits are documented.
- [ ] @bonaventure-wong Talk with Michael about the Claude/OpenClaw charges, since OpenClaw is not yet approved.

## 🎯 This week

- @andrey-timokhov Resolve the Windows 11 Pro licence issue with the vendor, which should unblock the Microsoft 365 licence request.
- @team Reconfirm Bonaventure's mobile number on the EuroDNS / domain registrar tomorrow for the five registered domains. (raised by @andrey-timokhov)

## 🏔️ Long horizon

- Roll out IT management across countries, starting with those in closer time zones before adding the UK, to learn how operations are managed at scale. (owner: @bonaventure-wong)
- Structure the organisation so IT infrastructure sits under a CTO, splitting into two divisions. (owner: @bonaventure-wong)
- Build a map showing which countries and cities are covered, to avoid surprises in global rollout. (owner: @euclid-wong)

## Findings

- AWS spend was over 7,600 USD as of last Friday, with a ~3,000 USD overrun attributable to data synchronisation; last month was 11,000 and this month may fluctuate while data integrity is not yet in place. (stated by @euclid-wong)
- AWS assigned additional technical people and the local partner is helping retrieve data to the Singapore hub at no cost to Janus (the partner bills AWS). (stated by @euclid-wong)
- The Windows 11 licence delay stems from a broken/automated workflow at Ingram (a Microsoft-certified distributor reached via vendor lw.com), not direct Microsoft contact. (stated by @andrey-timokhov)
- The new email-signature manager is a Google Apps Script that pulls staff data from Google Workspace into a Google Sheet, generates and previews signatures, and shows each user's current signature. (stated by @andrey-timokhov)
- Jonathan's offboarding was the first run of the new process: the Google account was removed (with data pulled out) and all OAuth app authorizations, including Slack, were revoked. (stated by @andrey-timokhov)
- AVI-SPL (AV vendor, US-based with Singapore and London offices) can support global operations, carries Cisco, Logitech and other audio devices plus a Mango collaboration platform, and offered worldwide laptop supply with model options already sent. (stated by @euclid-wong; confidence: medium)

## Open questions

- How long should the Claude/OpenClaw testing run before it stops, given the ongoing charges? (raised by @bonaventure-wong)
- Should Janus continue using the Windows-licence vendor going forward given its unclear, repeatedly broken process? (raised by @bonaventure-wong)

## Blockers

- The unresolved Windows 11 Pro licence issue (broken Ingram/lw.com workflow) blocks the Microsoft 365 licence request. (owner: @andrey-timokhov)

## Tool mentions

- [[aws]] — data-retrieval case and migration cost to Singapore hub
- [[ingram-micro]] — Microsoft-certified distributor behind the stalled Windows licence
- [[microsoft-365]] — licences to be requested after Windows 11 licence resolved
- [[google-workspace]] — source of data for signature manager and offboarding/OAuth revocation
- [[signature-hound]] — old external signature-image host being retired
- [[avi-spl]] — AV equipment and global laptop-supply vendor that visited the office
- [[eurodns]] — domain registrar where identity was confirmed and five domains registered
- [[claude]] — rising charges under review, tied to unapproved OpenClaw usage
- [[openclaw]] — unapproved tool driving Claude charges, attributed to Michael
- [[slack]] — access revoked during Jonathan offboarding via Google OAuth removal
- [[notion]] — used to document each IT project's structure, decisions, and backlog

## Topics

- aws-migration
- windows-licensing
- email-signatures
- offboarding
- av-vendor
- vendor-payment-cards
- domains

## Related

- Vendor: [[aws]] — data-retrieval case and migration costs discussed at length
- Vendor: [[avi-spl]] — AV vendor that visited; proposal pending
- Vendor: [[ingram-micro]] — distributor blocking the Windows licence
- Vendor: [[eurodns]] — domain registrar requiring number reconfirmation
- Person: [[michael-bruck]] — owns the unapproved OpenClaw account driving Claude charges
- Person: [[ann-greed]] — Finance lead who will create the per-vendor payment cards
- Person: [[rosa]] — to be checked re the Persechi POC charges and contract
- Person: [[jonathan]] — first employee run through the new offboarding process
- Concept: [[offboarding-process]] — new offboarding workflow first executed for Jonathan

---

## Transcript

Raw transcript stays in Fireflies — fetch via MCP when needed.
Fireflies: [original meeting](https://app.fireflies.ai/view/01KPMP9WBYBQGD407DVNHYGCJJ)
