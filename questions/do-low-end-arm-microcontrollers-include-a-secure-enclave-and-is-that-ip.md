---
type: question
title: "Do low-end ARM microcontrollers include a secure enclave, and is that IP license"
slug: do-low-end-arm-microcontrollers-include-a-secure-enclave-and-is-that-ip
created: 2026-06-08
status: open
audience: department
captured_at: "2026-09-28T13:20:43.921832+00:00"
captured_by: bonaventure-wong
raised_by: meeting
sources: [2026-06-08-ai-native-ceo]
related: []
updated: 2026-11-26
---

# Do low-end ARM microcontrollers include a secure enclave, and is that IP licensed to the vendors who actually make IoT chips such as Broadcom or MediaTek?

## Context

ARM licenses IP rather than selling the chips that go into microcontrollers, and historically did not sell into the low end; Chinese manufacturers are also moving to RISC-V to avoid ARM royalties. The provenance concept only works if the security primitive is present in the class of part that actually ships inside building sensors. If the secure enclave is absent from low-end MCUs or not licensed through to the vendors who build IoT silicon, the entire hardware-rooted provenance direction is unavailable and Janus has to stay with person-based certification.

## Why This Matters

If the secure enclave is absent from low-end MCUs or not licensed through to the vendors who build IoT silicon, the entire hardware-rooted provenance direction is unavailable and Janus has to stay with person-based certification.

## Evidence

> Jehad Altoutou: I don't know if the low end ones do or don't, but there's a kind of security key in there.

## Expected Answer

A technical answer from ARM (Alexander) on part families and licensing, enough to write a short feasibility brief.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

Triage 2026-11-26: no vault evidence found; needs a technical answer from ARM or its public MCU documentation on secure-enclave availability in low-end part families.

## Sources

- [[2026-06-08-ai-native-ceo]]
