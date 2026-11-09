---
type: source
source_type: meeting
title: Hummingbird Big-Box Energy Savings Benchmark — 16 Sep 2026
slug: 2026-09-16-hummingbird-big-box-energy-savings-benchmark
created: 2026-09-16
recorded_at: "2026-09-16T15:30:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, joe-ibbotson, william-aitken, minette]
duration_min: 23
fireflies_id: 01M2JGRS53SR20BHCMKTZE1DX1
fireflies_url: "https://app.fireflies.ai/view/01M2JGRS53SR20BHCMKTZE1DX1"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:28Z"
parser_version: 6
page_layout: 4
summary: "Follow-up to a written proposal from Joe Ibbotson (Hummingbird Capital), introduced by William Aitken of ACRS Capital, on putting Janus's optimisation layer on top of Hummingbird's energy-savings hardware at large retail and high-consumption sites"
topics: [energy-savings-validation, big-box-retail, ipmvp-measurement, partner-software-layer, uk-pilot, hvac-refrigeration, channel-partnership, nda]
decisions: [benchmark-against-incumbent-energy-software-first, nda-before-partner-technical-disclosure, route-partner-dtu-telemetry-to-janus]
action_items_count: 5
confidence_overall: high
original_title: "Meeting: Janus Follow up"
people_review: pending
speaker_resolution: inferred
people_binding_sha: d2cefb0caf4bf3eb
related: [hummingbird-capital, acrs-capital]
reparse_requested: people-labels
digest_body_sha: 53166fbc43a1e837
---

# Hummingbird Big-Box Energy Savings Benchmark — 16 Sep 2026

**Source:** Fireflies recording, 23 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[joe-ibbotson|joe@hummingbirdcapital.co.uk]], [[william-aitken|William Aitken]] and [[minette|Minette]]. Some speakers were identified from the transcript, not from Fireflies labels. Written by janus-brain from the transcript.

## Summary

Follow-up to a written proposal from Joe Ibbotson (Hummingbird Capital), introduced by William Aitken of ACRS Capital, on putting Janus's optimisation layer on top of Hummingbird's energy-savings hardware at large retail and high-consumption sites. Joe explained that his equipment conditions electrons at the main incomer and is measured whole-site before and after under IPMVP Option C using annualised half-hourly kWh data from the energy provider, reaching roughly 95% confidence only where opening hours are consistent - which is why he is focused on big-box formats where temperature is the dominant variable, with a 30- or 60-day contractual validation period and a 15-day hardware optimisation window. The software layer today belongs to the third-party equipment supplier, whose name nobody could recall; Joe is not contractually obliged to use it, wants to replace it, and can point his DTU telemetry at Janus instead, which would also shield his customer base from that supplier. Bonaventure set the sequence: sign an NDA, have Joe send the existing UK data (Wingstop Hounslow reports plus kWh data), get the Janus technical team to benchmark Janus's layer against the incumbent software on a past project, then run a UK/London pilot before discussing rollout, engineer certification and US deployment through Hummingbird's national installer Curtis Stout. Candidate sites raised were an Aberdeen fish factory at roughly 6 million kWh a year, Wingstop Hounslow, and a Shoreditch hotel (the former Mondrian, still Ennismore-managed after the Reuben Brothers sale) that William offered to open. Left unresolved: the identity and nature of the incumbent platform (true AI or static analytics), whether US deployment needs Janus people on the ground, and whether wholesale energy resale belongs in the model.

## Decisions and directions

- **Benchmark Janus against Hummingbird's incumbent software before any pilot.** The collaboration starts by benchmarking Janus's optimisation layer against the third-party software Hummingbird uses today, using data from a completed site, before committing to a pilot or a bespoke build. See [[benchmark-against-incumbent-energy-software-first]].
- **Execute an NDA before the technical and product-line exchange.** Janus will have its legal team issue an NDA to Hummingbird Capital, and the team-to-team technical session and product-line disclosure happen after it is in place. Not fully settled. See [[nda-before-partner-technical-disclosure]].
- **Point Hummingbird's DTU telemetry at Janus, not the supplier's software.** Hummingbird will direct the data from the DTU it installs at each site to Janus's system rather than to the equipment supplier's software layer, replacing that layer. Not fully settled. See [[route-partner-dtu-telemetry-to-janus]].

## Action items

### This week

- [ ] **Send Wingstop Hounslow kWh reports and validation data to Janus.** Owner: Joe Ibbotson. Raised by [[joe-ibbotson|joe@hummingbirdcapital.co.uk]].
  - Why: The benchmark against Hummingbird's incumbent software cannot start without a completed site's before/after consumption data. Joe committed to sending the UK pack (Wingstop Hounslow) on the 2026-09-16 call.
  - Definition of done: Janus holds the Wingstop Hounslow reports plus half-hourly kWh data, with baseline, post-install consumption and normalisation inputs identifiable.
  - Depends / related: Depends on Hummingbird Capital (Joe Ibbotson, external), the NDA from Janus legal, and half-hourly data from the site's energy provider. Feeds the Janus technical assessment and the benchmark.
  - Owner reasoning: First-person commitment by Joe Ibbotson, who holds the data. He is external (Hummingbird Capital) with no Janus account, so assignee_slug is null and ownership stays narrative.
  - Parent task: Hummingbird Capital energy-savings partnership evaluation
  - Search terms: wingstop hounslow, kilowatt hour data, hummingbird capital, joe ibbotson, main incomer
  - Evidence: Joe ibbotson: I'll send you the reports, the kilowatt hour data that we use and then we can bring our technical guys in
- [ ] **Have Janus legal issue an NDA to Hummingbird Capital.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: Bonaventure set an executed NDA as the gate before Hummingbird shares its full product line and site data, and before the joint technical session.
  - Definition of done: NDA sent to Joe Ibbotson and countersigned by both parties.
  - Depends / related: Depends on Janus legal/compliance drafting and on Joe Ibbotson countersigning. Blocks the joint technical working session and the full product-line disclosure.
  - Owner reasoning: First-person commitment by Bonaventure Wong, who controls the request to Janus legal; he raised the NDA himself rather than waiting for Hummingbird's compliance team. ('illegal' in the transcript is an ASR error for 'legal'.)
  - Parent task: Hummingbird Capital energy-savings partnership evaluation
  - Search terms: nda, hummingbird capital, joe ibbotson, janus legal
  - Evidence: Bonaventure Wong: But I'll get my illegal to send the NDA out as well
- [ ] **Task Janus technical team with benchmarking Hummingbird site data.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: Bonaventure made the benchmark against Hummingbird's current software the first step of the collaboration; Janus needs its own technical read on data granularity and accuracy before scoping anything bespoke.
  - Definition of done: Written technical read on Hummingbird's data plus a like-for-like accuracy comparison against the incumbent software on the same site.
  - Depends / related: Depends on Joe Ibbotson's Wingstop Hounslow data pack and the executed NDA. Informs the UK pilot decision and the DTU data-routing decision.
  - Owner reasoning: First-person commitment by Bonaventure Wong to mobilise his own technical team; he also said he would push resources and time from his level.
  - Parent task: Hummingbird Capital energy-savings partnership evaluation
  - Search terms: benchmark, hummingbird capital, incumbent software layer, half-hourly kwh, main incomer
  - Evidence: Bonaventure Wong: I'll get my technical team sit down and look at that.
- [ ] **Prepare discovery questionnaire on Hummingbird's product line and pain points.** Owner: [[bonaventure-wong|Bonaventure Wong]] (not certain).
  - Why: Bonaventure asked for a line-by-line walk of Hummingbird's product line and pain points in the joint technical session; a questionnaire is how Janus structures that.
  - Definition of done: Questionnaire covering product line, incumbent platform, site types and pain points written and sent to Joe Ibbotson before the joint session.
  - Depends / related: Depends on the NDA and on Hummingbird's product information. Likely reuses the existing Janus POC/discovery questionnaire rather than a new template.
  - Owner reasoning: Bonaventure committed on behalf of Janus ('we'll give you a questionnaire') rather than naming an author; he is the accountable Janus principal on the call, but drafting may land with his technical team.
  - Parent task: Hummingbird Capital energy-savings partnership evaluation
  - Related existing tasks: POC journey costing and questionnaire work
  - Search terms: questionnaire, hummingbird capital, product line, pain points, working session
  - Evidence: Bonaventure Wong: then from there we'll give you a questionnaire when we go through those together and then find out where we can add value
- [ ] **Identify the Ennismore contact for the Shoreditch hotel candidate site.** Owner: William Aitken. Raised by [[joe-ibbotson|joe@hummingbirdcapital.co.uk]].
  - Why: Joe flagged the Shoreditch hotel as a possible starting point; William knows the building intimately and said he would find the right contact at the management company.
  - Definition of done: Named decision-maker at the hotel's management company identified and an approach route agreed with Joe Ibbotson.
  - Depends / related: Depends on William Aitken (ACRS Capital, external) and his Ennismore/Reuben Brothers network. Feeds the UK site shortlist alongside Wingstop Hounslow and the Aberdeen fish factory.
  - Owner reasoning: First-person commitment by William Aitken after Joe raised the Shoreditch property; William knows the building because he held shares in a business that operated inside it. He is external (ACRS Capital) with no Janus account, so assignee_slug is null.
  - Parent task: Hummingbird Capital energy-savings partnership evaluation
  - Search terms: shoreditch hotel, ennismore, mondrian, reuben brothers, william aitken
  - Evidence: William Aitken: So I can find out who the right person to speak to is.
- Stand up a joint Janus-Hummingbird technical working session that walks the product line and the problems to solve line by line, once the data pack and NDA are in place. Owner: Janus and Hummingbird technical teams. Raised by [[bonaventure-wong|Bonaventure Wong]].
- Bonaventure will push the opportunity from his own level, allocating Janus resources and time to progress the partnership discussion. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Janus waits on Joe's email with the UK data before its team starts coordinating the assessment.** Owner: [[bonaventure-wong|Bonaventure Wong]].

### Longer horizon

- Run the first joint pilot in the UK, London preferred, rather than Singapore where Hummingbird has no presence, and treat it as the proof point before any wider rollout. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- If the pilot works, scale by training and certifying Hummingbird's own engineers to deploy the Janus layer, adding channel reach without adding Janus delivery headcount. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **Use Hummingbird's existing US channel.** National installer Curtis Stout, with service contracts across the States - as the route into the US big-box market instead of Janus building its own presence. Horizon: quarter.
- Position Janus as the operating system sitting on partners' installed equipment, reaching big-box retail through partner estates rather than building a big-box go-to-market Janus does not have. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Layer cheap sensors and additional metering on top of the main-incomer feed to unlock premium data yields and continuous, traffic-aware micro-optimisation beyond static before/after reporting. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Build a reciprocal cross-selling relationship in which Janus and ACRS/Hummingbird each open their ecosystems, pairing equipment provision with the Janus overlay.

## Blockers

- Janus's technical assessment and the benchmark cannot start until Joe Ibbotson emails the existing UK data pack - the Wingstop Hounslow reports and half-hourly kWh data; Bonaventure said his team is waiting on that email before coordinating. Owner: [[joe-ibbotson|joe@hummingbirdcapital.co.uk]].

## Findings

- **Hummingbird's hardware conditions electrons at the main incomer and is metered only there.** Whole-site consumption before and after, normalised for temperature and occupancy, using annualised half-hourly kWh data supplied by the energy provider under IPMVP Option C. No ongoing equipment-level telemetry is collected, so there is validation-grade data but no control-grade granularity. (joe@hummingbirdcapital.co.uk)
- The software layer Hummingbird uses today was built by the technology company that supplies its equipment, and Hummingbird is not contractually obliged to use it. Joe wants to replace it, and a major motive is commercial: routing the DTU feed elsewhere means the supplier only sees equipment purchases and loses sight of where units are installed, keeping the customer base under Hummingbird's control. (joe@hummingbirdcapital.co.uk)
- **The commercial mechanics are already fixed on Hummingbird's side.** The contract carries a 30- or 60-day validation period, and the hardware needs about 15 days after switch-on to optimise before consumption is measured against the baseline expected for that point of the year or day. (joe@hummingbirdcapital.co.uk)
- **Hummingbird's accuracy claim is conditional on site type.** About 95% confidence is achievable where opening hours are consistent, which is why the focus is big-box formats and supermarkets where temperature is effectively the only major variable. Manufacturing or demand-driven loads and smaller footprints introduce more variables. (joe@hummingbirdcapital.co.uk)
- Joe has seen the savings pull through on UK utility bills, specifically at Wingstop, and UK data is already available for the Wingstop site in Hounslow. Site metering complexity varies sharply: one Wingstop site has eight incoming supply points where typical formats have one. (joe@hummingbirdcapital.co.uk)
- Hummingbird also owns a second technology purely for HVAC that delivers a higher percentage saving on HVAC than the main-incomer product, but Joe is not comfortable scaling it yet and is deliberately leading with the easier main-incomer installation. (joe@hummingbirdcapital.co.uk)
- Hummingbird's US channel is Curtis Stout, its national installer, which Joe describes as roughly a $4 billion-a-year business, well connected and respected, holding many service contracts across the States and having run large LED rollouts. (joe@hummingbirdcapital.co.uk, not certain)
- **Three candidate sites were named.** A fish factory in Aberdeen, Scotland using roughly 6 million kWh a year; the Wingstop in Hounslow where data already exists; and a hotel in Shoreditch, formerly the Mondrian, which William Aitken knows intimately - he held shares in the Blue Marlin members club that operated inside it - and which he believes Ennismore still manages after the Reuben Brothers sale. (joe@hummingbirdcapital.co.uk)
- **Bonaventure reads Trane as the closest market comparable.** It absorbed BrainBox AI and is now fully integrated, but in his view is constrained by its own-brand orientation, whereas Hummingbird's kit can be positioned across HVAC and refrigeration regardless of equipment brand. He named HVAC and refrigeration as big-box retail's biggest utility consumption and therefore the biggest leak to attack. (Bonaventure Wong, not certain)

## Open questions

- Which third-party platform is Hummingbird's current software layer, and is it a genuine AI optimisation engine or a static data-analytics platform? (Bonaventure Wong)
- Would deploying into the US market require Janus people on the ground, or can Hummingbird's own engineers and installer network be trained and certified to deploy without Janus presence? (Bonaventure Wong)
- Should the joint offer include wholesale energy supply alongside efficiency savings? (Bonaventure Wong)

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M2JGRS53SR20BHCMKTZE1DX1).

## Topics

- energy-savings-validation
- big-box-retail
- ipmvp-measurement
- partner-software-layer
- uk-pilot
- hvac-refrigeration
- channel-partnership
- nda

## Related

- Vendor: [[hummingbird-capital]] — Joe Ibbotson's energy-savings equipment business; counterparty of the proposed partnership
- Vendor: [[acrs-capital]] — William Aitken's firm, which introduced Hummingbird and offered to cross-sell into its network
- Vendor: [[wingstop]] — UK client site (Hounslow) whose kWh reports will be the benchmark dataset
- Vendor: [[curtis-stout]] — Hummingbird's US national installer, discussed as the US channel
- Vendor: [[trane]] — named market comparable for AI HVAC optimisation in big-box retail
- Vendor: [[brainbox-ai]] — AI company now fully integrated into Trane, used to frame the competitive landscape
- Vendor: [[ennismore]] — believed to still manage the Shoreditch hotel candidate site after the Reuben Brothers sale
- Vendor: [[reuben-brothers]] — prior owner of the Shoreditch hotel property William Aitken offered to open
- Concept: [[ipmvp]] — Option C whole-facility measurement is the methodology behind Hummingbird's savings validation
- Project: [[janus-uk-market-entry]] — the proposed first pilot is UK/London-based, inside Janus's UK entry effort

## Tool mentions

- [[curtis-stout]] — Hummingbird's US national installer, floated as the US deployment channel
- [[trane]] — named as the closest market comparable for AI-driven HVAC optimisation
- [[brainbox-ai]] — cited as the AI capability Trane acquired and has now fully absorbed

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- joe@hummingbirdcapital.co.uk: inferred from context; currently `joe-ibbotson`. Email joe@hummingbirdcapital.co.uk is on no person page; joe-ibbotson is the parser's choice.
- William Aitken: inferred from context; currently `william-aitken`. Email waitken@acrscapital.com is on no person page; william-aitken is the parser's choice.
- Minette: inferred from context; currently `minette`. Email minette@acrscapital.com is on no person page; minette is the parser's choice.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.
