---
type: question
title: What mechanism will grant departments access to the shared centralised knowledge
slug: what-mechanism-will-grant-departments-access-to-the-shared-centralised-k
created: 2026-07-06
updated: 2026-11-26
status: open
audience: department
captured_at: "2026-09-17T10:44:11.370530+00:00"
captured_by: bonaventure-wong
raised_by: jehad-altoutou
sources: [2026-07-06-ai-native-ceo-alexandria-knowledge-vault]
related: [google-drive, prime-radiant]
---

# What mechanism will grant departments access to the shared centralised knowledge vault alongside their own local vault?

## Context

The team decided the tech-stack knowledge will live in a separate centralised cloud vault that training, project management, engineering and the CEO all draw on, but explicitly noted the access mechanism is undecided. Bonaventure suggested tiering by email address, Google-Drive style; Jehad framed it as role-based access control provisioned from a cloud portal. This decides the access-control architecture for every department vault, and therefore the confidentiality boundary of the whole Prime Radiant federation. Getting it wrong either blocks people who need the knowledge or exposes vaults that should stay separate.

## Why This Matters

This decides the access-control architecture for every department vault, and therefore the confidentiality boundary of the whole Prime Radiant federation. Getting it wrong either blocks people who need the knowledge or exposes vaults that should stay separate.

## Evidence

> Jehad Altoutou: We haven't figured out the exact mechanism, but it'll be a shared resource

## Expected Answer

An architecture decision record naming the access-control mechanism, the provisioning path, and how a department subscribes to the shared vault in addition to its own.

## Answer

Partial (2026-11-26): The architecture direction is set: every vault runs in the cloud with GitHub as the canonical record, synced down to local machines (2026-07-06); the tech-stack knowledge goes in a centralised vault departments subscribe to on top of their own (2026-07-06); and Prime Radiant is to move off laptops onto AWS (2026-10-19). The specific access-control and provisioning mechanism for department subscription is still listed as open on the department-federation project.

Evidence: [[github-canonical-with-cloud-and-local-vaults]], [[centralised-shared-knowledge-vault-for-tech-stack]], [[move-prime-radiant-off-laptops-to-aws]], [[department-federation]]

## Sources

- [[2026-07-06-ai-native-ceo-alexandria-knowledge-vault]]
