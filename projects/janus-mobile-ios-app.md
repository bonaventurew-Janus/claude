---
type: project
title: Janus Mobile Ios App
slug: janus-mobile-ios-app
created: 2025-11-25
updated: 2026-11-06
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2025-11-25-janus-digital-group-meeting, 2026-10-28-cto-update-prime-radiant-cloud-it-spend, 2026-10-27-ai-native-ceo]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-11-06
stub_fill_body_sha: bcaa1c72e48671bf
---

# Janus Mobile Ios App

## Goal

Ship Janus Digital's own-branded iOS app to the Apple App Store, released and hosted entirely within the UAE — physical upload, AWS UAE-region backend — with no connectivity back to China, as part of separating Janus's data footprint from the sister company.

## Key decisions

- [[uae-only-ios-release-and-data-separation]] — iOS release and backend must be UAE-resident with no China connectivity

## Status

As of 2025-11-25, two of the Apple App Store prerequisites — a live company website and a D-U-N-S (Dun & Bradstreet) number — are both satisfied. The remaining gate is enrolling in the Apple Developer Program: [[bonaventure-wong]] asked [[euclid-wong]] to open the Apple Developer account for Janus Digital, and the app cannot be uploaded to the App Store until that account exists. The group also planned a separate Wednesday session to settle one standard for the China/UAE operating boundary and the end-to-end iOS release process, rather than leaving it ad hoc.

As of 2026-10-28, a second practical gap surfaced during a CEO/CTO update on Prime Radiant cloud and IT spend: the team needs an iOS device to test the mobile app and currently only has Android hardware, and shipping a device internationally was ruled out as impractical. Sourcing a spare iPhone on the latest iOS for mobile app testing was logged as an action item owned by [[bonaventure-wong]]. No update on the Apple Developer Program enrolment itself was recorded in that later meeting.

## Open questions

- What is the agreed, documented process (not just the constraint) for the China/UAE operating boundary across the release pipeline?
- Has the Apple Developer Program account for Janus Digital actually been opened, and has a test iOS device been sourced?

## Related projects

No other project page is evidenced as a dependency. The UAE-only hosting requirement connects to the group's wider data-sovereignty debate discussed in the 2025-11-25 meeting, and the 2026-10-28 CTO update mentions this project only in passing (the need for an iOS test device) alongside unrelated Prime Radiant cloud-architecture discussion — the two projects are not shown to depend on each other.

## Sources

- [[sources/meetings/2025-11-25-janus-digital-group-meeting|2025-11-25-janus-digital-group-meeting]] — `sources/meetings/2025-11-25-janus-digital-group-meeting.md`
- [[sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend|2026-10-28-cto-update-prime-radiant-cloud-it-spend]] — `sources/meetings/2026-10-28-cto-update-prime-radiant-cloud-it-spend.md`
- [[sources/meetings/2026-10-27-ai-native-ceo|2026-10-27-ai-native-ceo]] — `sources/meetings/2026-10-27-ai-native-ceo.md`
