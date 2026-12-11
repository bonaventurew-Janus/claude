---
type: question
title: "Where should Janus host development infrastructure - UAE colocation, DIFC, or a"
slug: where-should-janus-host-development-infrastructure-uae-colocation-difc-o
created: 2026-06-17
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-27T08:17:58.315424+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-17-dubai-it-infrastructure-procurement-review]
related: [difc, wework, dwtc]
---

# Where should Janus host development infrastructure - UAE colocation, DIFC, or a 12-month bridge site in Thailand or Malaysia?

## Context

WeWork cannot interconnect offices and will not host Janus's own equipment, so the plan to convert a third room into a server room is shelved. DIFC offers incentives but Janus holds a two-year WeWork contract at DWTC, and UAE bandwidth is an expensive duopoly, while UAE tax substance requirements mean some presence must stay in-country. The answer sets the architecture the incoming CTO will design against, the hiring location for roughly 10-15 infrastructure and UI/UX headcount, and whether the platform and UI rebuild can land by year end. Bonaventure set an explicit August deadline because waiting until September to November breaks that sequence.

## Why This Matters

The answer sets the architecture the incoming CTO will design against, the hiring location for roughly 10-15 infrastructure and UI/UX headcount, and whether the platform and UI rebuild can land by year end. Bonaventure set an explicit August deadline because waiting until September to November breaks that sequence.

## Evidence

> Bonaventure Wong [16:45]: if we need more bandwidth, cheap location, well more affordable location is to do one in Thailand for 12 months.

## Expected Answer

A location decision in August, supported by the DIFC/DWTC/Thailand infrastructure comparison and a CTO-authored proposal on the best scenario.

## Answer

Partial (2026-11-26): Development infrastructure will not sit in the Dubai WeWork office (2026-06-17). The cloud knowledge system was first deployed on Hostinger servers in Malaysia with AWS as the long-term platform (2026-08-24), the remaining Tencent Cloud assets are being consolidated into AWS, and Thailand was later named the tech team's office. No vault page records the DIFC/DWTC/Thailand comparison or a CTO proposal that formally closes the UAE-colocation-versus-DIFC question.

Evidence: [[no-development-infrastructure-in-dubai-office]], [[defer-major-infra-to-august]], [[hostinger-first-aws-long-term-platform]], [[tencent-cloud-assets-consolidate-into-aws]], [[thailand-office-for-the-tech-team-only]]

## Sources

- [[2026-06-17-dubai-it-infrastructure-procurement-review]]
