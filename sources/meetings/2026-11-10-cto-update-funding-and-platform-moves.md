---
type: source
source_type: meeting
title: "CTO Update: Funding and Platform Moves — 10 Nov 2026"
slug: 2026-11-10-cto-update-funding-and-platform-moves
created: 2026-11-10
recorded_at: "2026-11-10T06:15:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jon-austin]
duration_min: 43
fireflies_id: 01M720HCF3BE4NJWZZPCJE96VA
fireflies_url: "https://app.fireflies.ai/view/01M720HCF3BE4NJWZZPCJE96VA"
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-10T08:21:13Z"
parser_version: 6
page_layout: 5
summary: "Bonaventure Wong is bridging a cash-timing gap while the client pipeline keeps building: a government payment is three weeks late and now crosses payroll, so he is hustling bridge financing for the next couple of months and re-pitching a reworked raise today rather than waiting on the delayed money "
topics: [fundraising, bridge-financing, client-pipeline, prime-radiant, cloud-migration, e2j-transition, data-classification, platform-restructuring]
decisions: [open-the-raise-beyond-singapore, new-investor-money-into-singapore-account, internal-prime-radiant-cloud-before-product, align-external-offering-with-customer-data-classification, gradual-detachment-from-incumbent-partner]
action_items_count: 6
confidence_overall: medium
original_title: CTO update
people_review: clear
speaker_resolution: labelled
people_binding_sha: 9a99eb6bca7b714c
meeting_qa_score: 0.84
meeting_qa_status: awaiting-curator
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, person_merge, topic_merge"
meeting_qa_blocked_count: 8
meeting_qa_at: 2026-11-11T08:36:26Z
digest_body_sha: 11afe837a93bcf70
---

# CTO Update: Funding and Platform Moves — 10 Nov 2026

**Source:** Fireflies recording, 43 minutes, with [[bonaventure-wong|Bonaventure Wong]] and [[jono-austin|Jon Austin]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong is bridging a cash-timing gap while the client pipeline keeps building: a government payment is three weeks late and now crosses payroll, so he is hustling bridge financing for the next couple of months and re-pitching a reworked raise today rather than waiting on the delayed money or on existing investors, several of whom answered a second approach with the line that they had already given him the money. The board approved opening the mandate beyond Singapore after one wobbling investor argued his money should buy exposure to other markets too, and Bonaventure will absorb the dilution; new money is to land in the Singapore account rather than the existing one. He meets Richard Livingston tomorrow, pitches Equinox today on a build-operate-transfer case built around availability deductions, has the PHG Singapore meeting with JLL tomorrow and OUE with Holiday Inn Crowne Plaza on Thursday, while Keppel's NDA still sits unsigned over a POC that is already running.

Jon Austin reported the E2J handover is roughly a day from the platform sitting in a janusd.com-owned GitHub with controls, hardening and configuration in place, with Henry and Andrey doing the heavy lifting, and he and Naz will design the move of Prime Radiant to the cloud inside about two weeks. Bonaventure set the sequence: get the internal cloud version running for the whole team first, then work out which context is the decoupled IP, then think about the product. Jon will write up a deliberately radical restructuring plan for the digital platform to lower its cost and accelerate delivery, and wants any external offering to ride the customer's own data-classification framework rather than Janus managing classification on their behalf. How that is implemented, what counts as decoupled IP, and how the platform should express the time it saves are all still open, and Jon is still waiting on source code access and on calendar invites for the client meetings.

## Decisions and directions

- **Open the raise beyond Singapore and run it as a regional mandate.** The raise will be pitched as a regional Asia mandate rather than a Singapore-only story, with Bonaventure Wong absorbing the resulting dilution. Not fully settled: bonaventure himself called the dilution management kicking the can down the road, and no investor has yet signed on the regional terms. See [[open-the-raise-beyond-singapore]].
- **Route new investor money into the Singapore account.** Funds from the current re-pitch are to be received in the Singapore account rather than the account the delayed money is tied to. Not fully settled: stated as intent while no investor has committed yet, and the mechanics were not walked through. See [[new-investor-money-into-singapore-account]].
- **Stand up Prime Radiant on the cloud internally before shaping any product.** Prime Radiant goes to the cloud for the whole internal team first, and only then does the work on decoupling and productising begin. See [[internal-prime-radiant-cloud-before-product]].
- **Align any external Prime Radiant offering with the customer's own data classification.** If Prime Radiant is ever offered externally, it will map to each enterprise customer's existing data labelling and classification framework and leave the responsibility for classifying data with the customer. Not fully settled: jon said plainly that how it is actually implemented has not been figured out and still needs a design. See [[align-external-offering-with-customer-data-classification]].
- **Detach from the incumbent platform partner gradually, not abruptly.** The separation from Persagy (heard in the transcript as Passier) stays a gradual detachment for now rather than an immediate cut, with the clean break deferred to the point a UK deployment forces it. Not fully settled: A UK deployment would force a clean break, and the contingency plan that would replace this posture has not been written yet. See [[gradual-detachment-from-incumbent-partner]].

## Action items

### By Wed 11 Nov

- [ ] **Re-pitch the regional raise to the two uncommitted investors.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Tue 10 Nov.
  - Why: Two investors stalled on closing, one arguing his money should buy exposure beyond Singapore. The board approved a regional mandate, so the pitch was rebuilt and goes back out today.
  - Definition of done: The reworked regional deck is in front of both investors and each has given a yes, a no, or a named next step.
  - Depends / related: Depends on the board approval to go regional, the reworked materials, and the Singapore receiving account. Related to the bridge financing task.
  - Owner reasoning: First-person commitment: Bonaventure redid the materials himself and said he would pitch them out later today.
  - Parent task: Janus Fundraising
  - Related existing tasks: Janus Fundraising, Capital Raising, Investment One Pager
  - Search terms: regional raise, investor pitch, dilution, Singapore, fundraising
  - Evidence: **Bonaventure Wong** [07:47]: So we're reaching out to them this today with a new, you know, I had to redo everything.
- [ ] **Confirm the time for tomorrow's Richard Livingston meeting.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Wed 11 Nov.
  - Why: Richard Livingston has been pursued for five months and previously said he would invest across the whole of Europe, which fits the newly approved regional mandate.
  - Definition of done: The meeting time is confirmed in the calendar and the meeting takes place, with a clear read on whether he will participate.
  - Depends / related: Depends on Richard Livingston's availability and the regional mandate materials. Related to the regional raise re-pitch.
  - Owner reasoning: First-person commitment: Bonaventure said he is meeting Richard Livingston tomorrow and that the time is not yet set.
  - Parent task: Janus Fundraising
  - Related existing tasks: Janus Fundraising, Capital Raising
  - Search terms: Richard Livingston, investor meeting, regional mandate, fundraising
  - Evidence: **Bonaventure Wong** [08:44]: Haven't set the time that we've been calling for him for the last five months.
- [ ] **Forward the client meeting invites to Jon Austin.** Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Tue 10 Nov. Raised by [[jono-austin|Jon Austin]].
  - Why: Jon has none of the client meeting invites because they come from external hosts, so he cannot reliably join the sessions where technical questions will land.
  - Definition of done: Jon holds calendar invites for every client meeting he is expected to attend this week, including Equinox, PHG with JLL and OUE Crowne Plaza.
  - Depends / related: Depends on invites issued by external hosts and on Bonaventure forwarding from his own calendar. He added Jon to the Equinox Google Meet during this call.
  - Owner reasoning: Direct request: Jon asked Bonaventure to forward the invites he wants him on, and Bonaventure added him to the Equinox Google Meet during the call.
  - Search terms: meeting invites, Equinox, Crowne Plaza, Jon Austin, calendar
  - Evidence: **Jon Austin** [36:03]: Yeah, I just, I just don't have any of the meeting invites.

### This week

- [ ] **Secure bridge financing to cover the next two months of payroll.** Owner: [[bonaventure-wong|Bonaventure Wong]].
  - Why: A government payment is three weeks late and now crosses payroll. Bonaventure has decided the delayed payment cannot be the only avenue, so bridge financing covers the gap while the regional raise runs.
  - Definition of done: A bridge facility or equivalent deal is agreed and funded, covering payroll and operating costs for the next two months.
  - Depends / related: Depends on the delayed government disbursement, lender and investor conversations already under way, and the Singapore account being usable to receive funds. Related to the regional raise re-pitch.
  - Owner reasoning: First-person commitment: Bonaventure described hustling and cutting a deal for bridge financing himself, and no one else in the company was named on it.
  - Parent task: Janus Fundraising
  - Related existing tasks: Janus Fundraising, Capital Raising, Three Million Safe Raise
  - Search terms: bridge financing, payroll, runway, fundraising, Bonaventure Wong
  - Evidence: **Bonaventure Wong** [09:17]: And then some bridge financing just to cover us for the next couple of months.
- [ ] **Write the radical digital-platform restructuring plan into Prime Radiant.** Owner: [[jono-austin|Jon Austin]]. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Jon believes the platform can be built far more cheaply and delivered faster, and Bonaventure wants a worked-out alternative to hold in reserve when talking to investors.
  - Definition of done: A written plan exists in Prime Radiant setting out the restructuring, its cost reduction and its acceleration, and Bonaventure has read it.
  - Depends / related: Depends on Jon getting source code access to the digital platform, on Prime Radiant being available to capture the document, and on Bonaventure's review. Informal and between the two of them.
  - Owner reasoning: Jon offered it in the first person and Bonaventure asked him to send it over and to put it in Prime Radiant, so both the offer and the request point at Jon.
  - Parent task: P To J Transition
  - Related existing tasks: Prime Radiant, P To J Transition, Ai Native Infrastructure
  - Search terms: restructuring plan, digital platform, cost reduction, Jon Austin, Prime Radiant
  - Evidence: **Bonaventure Wong** [35:02]: Well, put it in prime radiant.
- **Equinox pitch today.** A build-operate-transfer case where availability deductions, uptime and clean handover data drive the economics, at 6pm Singapore with Jon joining by Google Meet. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **PHG Singapore with JLL tomorrow.** A preliminary meeting at 3pm Singapore, which Bonaventure rehearses this afternoon. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **OUE and Crowne Plaza on Thursday.** An execution-level conversation about the outcomes they want and whether Janus can deliver them, with Jon invited. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **PHE RFP expected today or Monday.** Send the response out and get it back in as soon as it lands. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].
- **E2J cutover finishing.** The platform should be in a janusd.com-owned GitHub with controls in place in about a day. Owner: [[jono-austin|Jon Austin]].
- **NUS introduction tomorrow.** A one-to-one on the side of a board meeting to pitch and set up the next conversation. Owner: the team. Raised by [[bonaventure-wong|Bonaventure Wong]].

### Longer horizon

- [ ] **Design the Prime Radiant cloud deployment with Naz.** Owner: [[jono-austin|Jon Austin]]. Due Tue 24 Nov.
  - Why: Bonaventure wants the internal cloud version running for the whole team before any decoupling or product work starts, and Jon expects a much better experience than the current internal setup.
  - Definition of done: A cloud deployment design for Prime Radiant is agreed between Jon and Naz and the internal environment is reachable by team members.
  - Depends / related: Depends on Naz, the E2J handover into the janusd.com-owned GitHub, and the hardening work already under way with Henry and Andrey.
  - Owner reasoning: First-person commitment: Jon said he and Naz would put their heads together on the design and estimated a couple of weeks at most, which is where the date comes from.
  - Parent task: Prime Radiant
  - Related existing tasks: Prime Radiant, Infrastructure Migration, Ai Native Infrastructure
  - Search terms: Prime Radiant, cloud, deployment design, Naz, internal rollout
  - Evidence: **Jon Austin** [21:47]: And then with navs on board, we're just going to figure out the design for bringing Prime Radiant to cloud.
- **Regional investor mandate.** A couple of large investors comfortable with Asia matter more than a clean Singapore-only story, with dilution managed later. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **Prime Radiant as a product.** Decouple the context layer, decide what is IP, then build the product around it. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **Radical platform restructuring.** Lower the cost of building this and accelerate delivery, with aggressive management ownership. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Clean break before UK deployment.** The gradual detachment ends when the company has to deploy in the UK. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Technology partner to growing funds.** The platform helps funds win capital already in the market, so they drive adoption themselves. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Rapid data integrations.** Turning customer integration requests round in days, not three to six months. Owner: [[jono-austin|Jon Austin]]. Horizon: quarter.
- **Time-saved clock in the offering.** A metric beside the time clock so the value is not taken for granted.

## Blockers

- The government payment is three weeks late and now crosses payroll, forcing a scramble for bridge financing. Blocks [[janus-fundraising]]. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Keppel's NDA is still pending their commercial approval even though the POC is already running.** Blocks [[keppel-poc]].
- Jon Austin is waiting on source code access before he can properly understand the digital platform and finish his restructuring thinking. Blocks [[p-to-j-transition]].
- Jon Austin has none of the client meeting invites, so he cannot reliably join the sessions he is expected to attend. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Findings

- **One funding avenue is never enough.** Existing investors pushed back on a second ask. (Bonaventure Wong)
- **Deals are lost on communication, not on the product.** (Bonaventure Wong, not certain)
- **Keppel POC runs while the NDA is still unsigned.** Commercial approval is the gate. (Bonaventure Wong)
- **Equinox is an outcome-based build-operate-transfer.** Downtime deducts their fees. (Bonaventure Wong)
- **JLL is moving faster than expected.** A Singapore opportunity plus one via PHG. (Bonaventure Wong, not certain)
- **Prime Radiant without its context returns gibberish on the same prompt.** (Bonaventure Wong)
- **Three to six month data integrations will not survive the POC stage.** (Jon Austin)
- **E2J handover accelerated in days.** Henry and Andrey did the heavy lifting. (Jon Austin)
- **ESR buys on time saved.** Timing is what the pitch lands on. (Bonaventure Wong, not certain)

## Open questions

- How should an external Prime Radiant offering actually implement alignment with each enterprise customer's data classification framework? (Jon Austin)
- Which parts of the Prime Radiant context are the IP that must be decoupled before anything is productised? (Bonaventure Wong)
- What metric should express the time Prime Radiant saves its users? (Bonaventure Wong)

## Context

- **Funding.** Bridge financing plus a reworked regional re-pitch today, with Richard Livingston tomorrow; the earlier Singapore-only framing is gone after the board approved going regional.
- **Client pipeline.** Equinox today, PHG with JLL tomorrow, OUE and Crowne Plaza on Thursday, Keppel still waiting on commercial approval of its NDA.
- **E2J handover.** About a day from the platform living in a janusd.com-owned GitHub with controls and hardening in place.
- **Prime Radiant cloud.** Jon and Naz design it, roughly two weeks; internal rollout to the whole team first, product questions after.
- **Platform restructuring.** Jon writes his radical plan informally for Bonaventure, and detachment from Persagy stays gradual because UK deployment is sensitive.
- **Meeting invites.** Bonaventure forwards the client invites Jon is missing, having added him to the Equinox Google Meet during the call.
- **How fast and how radically should the digital platform be restructured and detached from the incumbent partner?**
  - Jon Austin: Jon wants a more radical restructuring of how the platform is built, aimed at lowering cost and accelerating delivery, and thinks the work can start well before January or February. He would rather take aggressive management ownership now, and notes that the more time distance there is between the steps, the easier they are to explain. (29:13, 31:32, 32:00, 32:46)
  - Bonaventure Wong: Bonaventure is open to radical, and likes having a contingency plan, but wants the housekeeping and alignment done first so nothing backfires. He is clear that cutting the incumbent off now is not where the company is today, while accepting that a UK deployment will eventually force a clean break. (30:39, 31:43, 32:22, 32:40)
  - Agreed: Move faster than the January-February frame and to write the plan down now, but to keep the detachment gradual rather than abrupt, because UK deployment is sensitive and more time between the steps is easier to explain.

## Fact-check

Not checked: this meeting is private.

## Topics

- fundraising
- bridge-financing
- client-pipeline
- prime-radiant
- cloud-migration
- e2j-transition
- data-classification
- platform-restructuring

## Related

- Project: [[prime-radiant]] — cloud move, internal rollout and productisation were the technical half of the meeting
- Project: [[p-to-j-transition]] — the E2J handover and the gradual detachment from the incumbent platform partner
- Project: [[janus-fundraising]] — the regional re-pitch, bridge financing and the Richard Livingston meeting
- Project: [[keppel-poc]] — POC running while the NDA waits on commercial approval
- Project: [[uk-market-entry]] — a UK deployment is what would force the clean break from the incumbent partner
- Project: [[singapore-market-entry]] — the raise was originally framed as Singapore-only and the new money is to land in Singapore
- Vendor: [[jll]] — moving faster than expected, sourcing a Singapore opportunity and one via PHG
- Vendor: [[equinox]] — build-operate-transfer pitch held the same day, discussed at length
- Vendor: [[keppel]] — live POC with an unsigned NDA
- Vendor: [[oue]] — Thursday meeting alongside Holiday Inn Crowne Plaza
- Vendor: [[esr]] — prospect being pitched, framing value in terms of time saved
- Vendor: [[resorts-world-sentosa]] — Joyce taking the RWS conversation, described as plain vanilla work for Janus
- Vendor: [[nus]] — introduction on the side of a board meeting, feedback expected
- Vendor: [[persagy]] — the incumbent platform partner being gradually detached from; heard in the transcript as Passier
- Person: [[richard-livingston]] — billionaire real estate investor being met tomorrow, previously open to investing across Europe
- Person: [[joyce-woo]] — running the RWS conversation and the board-meeting introduction
- Person: [[michael-bruck]] — discussed the Prime Radiant pivot and the time-saved clock idea with Bonaventure the day before
- Person: [[jehad-altoutou]] — in the Prime Radiant conversation with Michael and Bonaventure the day before
- Person: [[andrey-timokhov]] — credited with the E2J handover work; heard in the transcript as Andre
- Person: [[rosa-wu]] — named among the people Jon is working with through the current noise
- Concept candidate: Build Operate Transfer — the contract model that defines the Equinox economics and the availability-deduction case

## Tool mentions

- [[github]] — destination for the platform under janusd.com ownership as part of the E2J handover
- google-meet — the Equinox host's meeting link, which Bonaventure used to add Jon to the session

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M720HCF3BE4NJWZZPCJE96VA).
