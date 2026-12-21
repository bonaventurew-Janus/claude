---
type: project
title: Department Federation
slug: department-federation
created: 2026-05-12
updated: 2026-09-24
status: active
owner: bonaventure-wong
departments: [office-of-ceo]
sources: [2026-07-20-it-ops-security-device-fleet-monday-upgrade, 2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout, 2026-07-06-ai-native-ceo-alexandria-knowledge-vault, 2026-08-11-ceo-ai-office-operating-model-sync, 2026-05-12-ai-native-ceo, 2026-10-27-ai-native-ceo, sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault.md, sources/meetings/2026-05-12-ai-native-ceo.md]
related: [2026-07-06-ai-native-ceo-alexandria-knowledge-vault, 2026-05-12-ai-native-ceo]
audience: department
captured_by: bonaventure-wong
stub_filled_at: 2026-09-24
stub_fill_body_sha: 50b570d6d85aa827
---

# Department Federation

## Goal

Connect Janus's per-department Prime Radiant knowledge vaults into a federated/mesh model — and, longer term, a centralised shared vault ("Alexandria") — so departmental knowledge feeds structured tasks into Monday.com and gives the CEO a near-continuous macro dashboard instead of manual weekly updates.

## Key decisions

- monday-com-seat-for-every-employee — give every employee a Monday.com seat tied to their department, so departmental knowledge bases can drive tasks (2026-07-20).

## Status

As of 2026-08-11, active. On 2026-05-12 Michael Bruck described the federation/mesh model to Bonaventure Wong — replicating Prime Radiant as a template across departments via a peer-to-peer mesh of shared folders, with personal vaults feeding department vaults; Training was chosen as the next department rollout ahead of Marketing because it had fuller existing documentation. The 2026-06-17 company townhall confirmed Prime Radiant (not NotebookLM) as the company knowledge system, with Monday.com holding tasks and Prime Radiant holding decisions/rationale, but left open how separate departmental instances synchronise beyond a manual markdown-over-Slack workaround. On 2026-07-06 the AI office proposed "Alexandria", a centralised cloud vault that departments subscribe to alongside their local vaults (role-based access control, GitHub as the canonical record, a publish/subscribe channel replacing manual sharing) — blocked until every vault runs in the cloud. On 2026-07-20 every employee was given a Monday.com seat and the plan was set to build one departmental knowledge base per function, each owned by its department head. On 2026-08-11 Bonaventure set the internal operating model — no COO, weekly departmental written updates replaced by near-continuous dashboards — and tasked restructuring his Monday.com board to be department-driven as the precondition for that CEO macro dashboard.

## Open questions

- How do separate departmental Prime Radiant instances synchronise and share knowledge with each other, beyond the manual markdown-over-Slack transfer (Obsidian chokes on multiple GitHub repos)?
- What access mechanism will grant departments entry to the shared "Alexandria" vault alongside their own local vault?
- Should privacy and sharing boundaries be determined by user authority per the org chart, and how does that map onto department structure?

## Related projects

- [[prime-radiant]] — the underlying knowledge-base platform this federation model connects.
- [[singapore-launch]] — the townhall that confirmed Prime Radiant as the company knowledge system also covered the Singapore rollout.

## Sources

- [[sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade|2026-07-20-it-ops-security-device-fleet-monday-upgrade]] — `sources/meetings/2026-07-20-it-ops-security-device-fleet-monday-upgrade.md`
- [[sources/meetings/2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout|2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout]] — `sources/meetings/2026-06-17-townhall-singapore-pipeline-prime-radiant-rollout.md`
- [[sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault|2026-07-06-ai-native-ceo-alexandria-knowledge-vault]] — `sources/meetings/2026-07-06-ai-native-ceo-alexandria-knowledge-vault.md`
- [[sources/meetings/2026-08-11-ceo-ai-office-operating-model-sync|2026-08-11-ceo-ai-office-operating-model-sync]] — `sources/meetings/2026-08-11-ceo-ai-office-operating-model-sync.md`
- [[sources/meetings/2026-05-12-ai-native-ceo|2026-05-12-ai-native-ceo]] — `sources/meetings/2026-05-12-ai-native-ceo.md`
- [[sources/meetings/2026-10-27-ai-native-ceo|2026-10-27-ai-native-ceo]] — `sources/meetings/2026-10-27-ai-native-ceo.md`
