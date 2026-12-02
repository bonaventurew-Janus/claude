---
type: project
title: Training Environment
slug: training-environment
created: 2026-05-19
updated: 2026-11-04
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-08-11-p-to-j-transition-ceo-weekly, 2026-05-19-p-to-j-transition-ceo-weekly-meeting, 2026-05-25-p-to-j-transition-ceo-weekly-meeting, sources/meetings/2026-05-19-p-to-j-transition-ceo-weekly-meeting.md]
related: [2026-05-19-p-to-j-transition-ceo-weekly-meeting]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-11-04
stub_fill_body_sha: b07b7a374726ee44
---

# Training Environment

## Goal

Build a separate, AWS-hosted simulated training and demonstration environment so Janus can train staff and pilot documentation without configuring or risking a live client system. As first scoped (2026-05-19), it would carry a deployed model, simulated building data, translation, reconfiguration, and testing. As of 2026-05-25, the rationale sharpened: configuration work cannot be done on Keppel's live system, so this environment has to exist before certification content can be practised.

## Key decisions

- No decision page wikilinks directly to this project in the available sources.

## Status

As of 2026-08-11, the project sits downstream of the Prime Radiant training-documentation effort ([[training-modules]]): [[rosa-wu]] reported the knowledge map and process set as finished, with the underlying menus slipping to the following week. The plan was to send the documentation directly to [[matt]] in Singapore (not via the Obsidian vault, which stays withheld until a private channel exists) for a follow-along pilot — Matt would attempt the menus inside the training environment and report back where the manual (still AI-generated and needing a manual human cleanup pass before it can feed [[prime-radiant]]) fell short.

Earlier milestones: on 2026-05-19 the environment was targeted for a May-June build, and cost was a live concern — an AWS edge server was flagged as the expensive option, with a cheaper fixed-IP alternative (e.g., hosted at WeWork) discussed as a substitute. On 2026-05-25, the environment's need was reaffirmed as a blocker on the certification programme: Keppel's live system cannot be used for configuration practice, so this separate environment carries that load instead.

## Open questions

- What form should the training knowledge ultimately take for its users — a written manual, a chat interface, or something else entirely? (raised 2026-08-11)
- Whether a fixed-IP server (e.g., at WeWork, or in another country) can replace an AWS edge server as a cheaper hosting option for the environment — unresolved as of 2026-05-19.

## Related projects

- [[training-modules]] — the training documentation (knowledge map, processes, menus) that the environment is built to host and pilot
- [[prime-radiant]] — the destination knowledge base the cleaned training documentation feeds into
- [[certification-programme]] — the AI-native certification workstream that needs this environment because Keppel's live system cannot be configured on
- [[keppel-poc]] — the live client engagement whose system cannot be used for configuration, making this environment necessary

## Sources

- [[sources/meetings/2026-08-11-p-to-j-transition-ceo-weekly|2026-08-11-p-to-j-transition-ceo-weekly]] — `sources/meetings/2026-08-11-p-to-j-transition-ceo-weekly.md`
- [[sources/meetings/2026-05-19-p-to-j-transition-ceo-weekly-meeting|2026-05-19-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-05-19-p-to-j-transition-ceo-weekly-meeting.md`
- [[sources/meetings/2026-05-25-p-to-j-transition-ceo-weekly-meeting|2026-05-25-p-to-j-transition-ceo-weekly-meeting]] — `sources/meetings/2026-05-25-p-to-j-transition-ceo-weekly-meeting.md`
