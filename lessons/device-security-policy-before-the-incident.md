---
type: lesson
title: "Write the device security and replacement policy before the travel incident, not after"
slug: device-security-policy-before-the-incident
created: 2026-08-11
updated: 2026-08-11
captured_by: bonaventure-wong
audience: department
departments: [office-of-ceo]
status: observed
stated_by: bonaventure-wong
sources: [2026-08-11-cto-update-assurance-narrative-keppel-priority]
related: [euclid-wong, bonaventure-wong, saas-tool-intake-before-live-use]
confidence: high
---

# Write the device security and replacement policy before the travel incident, not after

## What happened

Bonaventure's work phone was snatched in London at 06:51 while he was on a call; he returned home, remotely locked and wiped it, and was fully operational again on eSIM within about two hours even though the store was closed. The incident exposed that Janus has no mobile device security or replacement policy, and that a Samsung-native backup restores applications whereas a Google backup restores only content.

## Why it matters

Janus issues single phones that blend work and personal use and that carry banking applications, one-time passcodes and company data, and staff travel constantly into markets where street theft of phones is organised and fast. Without a pre-written policy each incident is improvised by the victim, and the company has no stated position on replacement, reporting or recovery. Getting this wrong once is a data-exposure event, not an inconvenience.

## The pattern

Operational security policy is almost always written retrospectively, after someone has personally absorbed the failure. The reusable move is to pre-provision the controls and the replacement rules for the class of incident you can already foresee - travelling staff, single-device passcode concentration, untested restores - rather than waiting for an incident to define the requirement.

## Going forward

Write a mobile device policy covering mandatory PIN and biometrics on company phones; eSIM rather than physical SIM; a second, unpublished number used only for one-time passcode delivery; daily vendor-native backup (Samsung rather than Google on Android, because Google backs up content but not applications); a tested restore; and a company replacement rule conditioned on a police report for a device lost on company business. Brief staff on the lock-and-wipe sequence before they travel.

## Watch for

Untested restores - Jon has his full one-time-passcode setup backed up but has never tested recovery. Also the tension between wiping a device to protect data and losing the ability to track it afterwards, and the extortion risk if any content was accessible before the wipe.

## Source

- [[2026-08-11-cto-update-assurance-narrative-keppel-priority]]

## Evidence

> Bonaventure Wong: And just basically, you know, just taking precaution and then putting a policy on replacements.
