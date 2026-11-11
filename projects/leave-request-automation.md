---
type: project
title: Leave Request Automation
slug: leave-request-automation
created: 2026-06-16
updated: 2026-11-11
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-06-16-ai-native-ceo]
related: []
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-11-11
stub_fill_body_sha: aabb4f8910900206
---

# Leave Request Automation

## Goal

Replace manual HR leave-request handling with a self-service automated system, built and tested by HR, and stand it up as the first worked example for the company's wider ISO process-documentation effort.

## Key decisions

- No decision page directly targets this project yet — populate when one surfaces. The 2026-06-16 meeting did record a working decision that the GitHub handover to IT-Ops is itself the finished-product handover (not a request for further AI Office work), but no dedicated decision entity has been created for it yet.

## Status

As of 2026-06-16, the leave-request automation service had been built and tested successfully by HR ([[mariam-mahmood]]) and was running on a Hostinger dev server, but was blocked from production: IT-Ops ([[euclid-wong]], [[andrey-timokhov]]) would not accept the AI Office's sign-off and wanted to independently verify the testing before promoting it, asking for an account in the AI Office system to do so — a request the AI Office had not agreed to. Bonaventure Wong's position was that the GitHub handover to IT-Ops is a finished-product deliverable (likened to an IKEA manual) and that further testing is IT-Ops' own responsibility rather than something owed back to them. [[jehad-altoutou]] (the AI Office side of the call) was tasked this week with resolving the deadlock with IT-Ops, either by granting a test account or by confirming the GitHub handover is the full deliverable, so that [[andrey-timokhov]] can bring up the production server from the janusd.com GitHub handover.

## Open questions

- What does IT-Ops need to see to sign off on production promotion, and has that verification happened since 2026-06-16?
- Will the AI Office grant IT-Ops a test account in its own system, or will the deadlock instead be resolved by holding the line that the GitHub handover is already the complete deliverable?

## Related projects

- [[iso-process-standardization]] — the wider ISO process-documentation initiative that planned to use this system as its first demonstrated "easy win" once a documentation methodology was in place.

## Sources

- [[sources/meetings/2026-06-16-ai-native-ceo|2026-06-16-ai-native-ceo]] — `sources/meetings/2026-06-16-ai-native-ceo.md`
