---
type: question
title: Do the low-end ARM microcontrollers used in sensors actually include a secure en
slug: do-the-low-end-arm-microcontrollers-used-in-sensors-actually-include-a-s
created: 2026-06-08
status: open
audience: department
captured_at: "2026-09-27T13:17:27.013353+00:00"
captured_by: bonaventure-wong
raised_by: jehad-altoutou
sources: [2026-06-08-ai-native-ceo, sources/meetings/2026-06-08-ai-native-ceo.md]
related: [2026-06-08-ai-native-ceo]
updated: 2026-11-26
---

# Do the low-end ARM microcontrollers used in sensors actually include a secure enclave, and is that IP present in the parts Broadcom, MediaTek or Qualcomm ship?

## Context

The whole provenance-signing concept rests on the assumption that the cheap MCUs inside IoT sensors carry the same secure-enclave capability as ARM's higher-end designs. ARM licenses IP rather than selling these chips, so what reaches the device depends on the licensee. If low-end parts lack the enclave, the provenance layer needs new silicon and a multi-year adoption cycle rather than a firmware and application layer on existing chips - a completely different cost and timeline.

## Why This Matters

If low-end parts lack the enclave, the provenance layer needs new silicon and a multi-year adoption cycle rather than a firmware and application layer on existing chips - a completely different cost and timeline.

## Evidence

> **Jehad Altoutou** [34:38]: I don't know if the low end ones do or don't, but there's a kind of security key in there.

## Expected Answer

A technical answer from Alexander at ARM or from ARM's public MCU documentation, captured as a source note.

## Answer

Pending evidence-backed resolution by the Phase 7.5 evolution pass or curator input.

Triage 2026-11-26: no vault evidence found; needs a technical answer from ARM or its public MCU documentation, captured as a source note.

## Sources

- [[2026-06-08-ai-native-ceo]]
