---
type: question
title: "Should Janus hold and secure client property data itself, effectively becoming a"
slug: should-janus-hold-and-secure-client-property-data-itself-effectively-bec
created: 2026-06-15
updated: 2026-11-26
status: resolved
audience: department
captured_at: "2026-10-05T01:46:11.071943+00:00"
captured_by: bonaventure-wong
raised_by: bonaventure-wong
sources: [2026-06-15-catchup-grey-b]
related: []
---

# Should Janus hold and secure client property data itself, effectively becoming a bank for data, and if so how does it create economic value from that custody rather than merely safekeeping it?

## Context

Janus already holds high-value client property data on its own systems or cloud because that is how the model works, and the incoming CTO comes from banking core infrastructure specifically for security and governance. Bonaventure wants clients to be able to use that data for their own AI agents at the same time as Janus monetises it, and he said explicitly that the two paths have not been decided. It determines the platform architecture, the commercial model, the contractual position with REIT clients on data ownership, and the regulatory and security posture the CTO is being hired to build. Deferring it blocks downstream product design, which Bonaventure acknowledged.

## Why This Matters

It determines the platform architecture, the commercial model, the contractual position with REIT clients on data ownership, and the regulatory and security posture the CTO is being hired to build. Deferring it blocks downstream product design, which Bonaventure acknowledged.

## Evidence

> Bonaventure Wong: It's quite interesting because there are two paths we haven't really decided. We're kicking this can down the road

## Expected Answer

A decision record on data custody and monetisation naming whether Janus stores client data, under what contractual terms, what clients may do with it, and what revenue model sits on top, endorsed by the incoming CTO.

## Answer

Resolved 2026-11-26: Yes, as custodian rather than owner. Janus will handle client context and IP to a bank-grade vault standard (audited access, provable non-training on client data) and uses that posture as the reason clients choose Janus as custodian. Clients keep full ownership of their data, and lock-in comes from Janus tooling rather than holding the data. Any external Prime Radiant offering follows the client's own data classification.

Evidence: [[bank-grade-vault-standard-for-client-context]], [[lock-in-through-tools-not-data-ownership]], [[align-external-offering-with-customer-data-classification]]

## Sources

- [[2026-06-15-catchup-grey-b]]
