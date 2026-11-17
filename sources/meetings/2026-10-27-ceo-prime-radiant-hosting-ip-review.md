---
type: source
source_type: meeting
title: CEO Prime Radiant Hosting and IP Review — 27 Oct 2026
slug: 2026-10-27-ceo-prime-radiant-hosting-ip-review
created: 2026-10-27
recorded_at: "2026-10-27T08:15:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, jdg-cr02]
duration_min: 29
fireflies_id: 01M5Y8K94XCVC99YQVRSDBMXYR
fireflies_url: "https://app.fireflies.ai/view/01M5Y8K94XCVC99YQVRSDBMXYR"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-06T05:33:31Z"
parser_version: 6
page_layout: 5
summary: "Bonaventure Wong pressed the Dubai office to settle how Prime Radiant will be hosted once it leaves people's laptops, and the meeting ended without an answer"
topics: [prime-radiant, data-sovereignty, aws-hosting, ip-ownership, go-to-market, build-and-transfer, training-content, onboarding]
decisions: [build-and-transfer-not-maintain, multi-market-architecture-starts-now, ip-value-is-the-moat-not-integrations, internal-prime-radiant-on-aws-singapore-first]
action_items_count: 3
confidence_overall: medium
original_title: AI Native - CEO
people_review: pending
speaker_resolution: labelled
merged_speaker_ids: [jdg-cr02@janusd.com]
people_binding_sha: d95247d1510756bc
fact_checked_at: 2026-11-06
fact_checked_claims: 10
related: [prime-radiant]
meeting_qa_at: 2026-11-07T08:32:11Z
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, person_merge"
meeting_qa_blocked_count: 3
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.78
digest_body_sha: 12b99a72e5c824af
---

# CEO Prime Radiant Hosting and IP Review — 27 Oct 2026

**Source:** Fireflies recording, 29 minutes, with [[bonaventure-wong|Bonaventure Wong]] and [[jdg-cr02|jdg-cr02 DXB Office]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong pressed the Dubai office to settle how Prime Radiant will be hosted once it leaves people's laptops, and the meeting ended without an answer. The Dubai side wants one AWS deployment per country, Singapore first because AWS in the UAE is unusable and the UK next, with each department's Prime Radiant living in its own country and a planned master index allowing selective sharing between them; Bonaventure wants a full mirror of everything in every market, kept in sync, on the grounds that per-market segregation makes the product only as good as what one market feeds it. Neither side moved and the recording cuts off mid-argument.

Around that, Bonaventure set three directions: Janus builds and hands over rather than maintains, so implementation people stop being the support desk for finished applications; the multi-market architecture work starts now even though Endura delivery stays further out; and the go-to-market is the IP itself, as an asset class, with integrations into whatever a client already runs treated as table stakes rather than a moat. Legal, in the person of Peter, will be asked whether UAE-based staff may be served from AWS Singapore, and who ultimately owns the knowledge each country's Prime Radiant produces is still open. On training, Emma McCall is refining the learner screens and balancing video against written documentation. Naz starts onboarding next week, once Bonaventure clears some items and his laptop provisioning is finished.

## Decisions and directions

- **Janus builds and transfers applications rather than maintaining them.** Delivery teams hand finished applications over to the people who will run them and drop back to support, so Janus staff are not consumed maintaining applications after launch. Not fully settled: the principle was agreed without pushback, but who handles post-handover updates was explicitly left as something to think about. See [[build-and-transfer-not-maintain]].
- **Start the multi-market Prime Radiant architecture now, ahead of any client delivery.** Design work on how Prime Radiant is hosted and connected across markets begins immediately rather than waiting for the Endura engagement or the Korea opening. Not fully settled: stated as a CEO direction over an objection; the Dubai side never explicitly accepted it and no owner or date was attached. See multi-market-architecture-starts-now.
- **The moat is the IP in the knowledge bank, not the integrations around it.** The go-to-market is to build and protect the value of the knowledge as an IP asset class, treating integrations into whatever tools a client already runs as easy, necessary, and not a differentiator. Not fully settled: stated as settled CEO strategy but not tested or confirmed by anyone else in the meeting, and no mechanism for protecting or valuing the IP was agreed. See ip-value-is-the-moat-not-integrations.
- **Stand the internal Prime Radiant up on AWS, Singapore first, UK next.** The internal cloud deployment of Prime Radiant goes on AWS starting with the Singapore region, with the UK following and other regions added where Janus has a presence. Not fully settled: the region choice stands, but whether UAE staff may lawfully be served from Singapore is going to legal and the wider mirror-versus-single-instance model was still being argued when the call ended. See internal-prime-radiant-on-aws-singapore-first.

## Action items

### This week

- [ ] **Get legal opinion on hosting UAE staff data on AWS Singapore.** Owner: jdg-cr02 DXB Office (addressed as Michael) (not certain). Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: The hosting region for the internal Prime Radiant cannot be fixed until legal confirms whether UAE-based staff may be served from AWS Singapore. The room agreed the blocker is legal, not technical.
  - Definition of done: Written legal position from Peter on hosting UAE employee data in AWS Singapore, including any conditions, shared with the CEO.
  - Depends / related: Depends on Peter in legal and on Mike; feeds the AWS Singapore-first hosting decision and Jono's infrastructure design.
  - Owner reasoning: A first-person commitment, but the speaker sits behind the shared jdg-cr02 DXB Office room account and only a first name, Michael, is spoken in the room, so the commitment cannot be bound to a roster person.
  - Parent task: Prime Radiant cloud hosting and AWS migration
  - Related existing tasks: AWS Migration, Infrastructure Migration
  - Search terms: data sovereignty, AWS Singapore, UAE, legal opinion, Prime Radiant hosting, Peter
  - Evidence: jdg-cr02 DXB Office [13:41]: I guess I'll have to ask legal.
- [ ] **Confirm Naz's arrival date with Mike before onboarding starts.** Owner: jdg-cr02 DXB Office (addressed as Michael) (not certain).
  - Why: Naz was expected to arrive the week of 2 November to start ramping up, but the date was never confirmed and the CEO has items to clear first.
  - Definition of done: Arrival date confirmed with Mike and onboarding scheduled around it.
  - Depends / related: Depends on Mike and on Bonaventure clearing outstanding items; related to the laptop provisioning work already underway.
  - Owner reasoning: First-person commitment from the shared Dubai room account; no surname is spoken, so the owner cannot be bound to a roster person. Bonaventure accepted it without reassigning it.
  - Parent task: Naz onboarding
  - Search terms: Naz, onboarding, arrival date, Mike, ramp up
  - Evidence: jdg-cr02 DXB Office [03:51]: And I need to confirm with Mike with NASA's supposed to show up next week
- [ ] **Send Bonaventure the highlights of the training content call with Emma.** Owner: jdg-cr02 DXB Office (addressed as Michael) (not certain).
  - Why: The CEO received only a verbal update on training content; written highlights give him the detail on the video-versus-text split without another call.
  - Definition of done: Written highlights of the Emma McCall training call sent to Bonaventure.
  - Depends / related: Depends on Emma McCall's work on the learner screens and storyboards; relates to the training modules and certification programme.
  - Owner reasoning: Offered in the first person from the shared Dubai room account; the offer was conditional on Bonaventure wanting the detail and no surname identifies the speaker.
  - Parent task: Training content production
  - Related existing tasks: Training Modules, Certification Programme
  - Search terms: training highlights, Emma McCall, storyboards, learner screens, video documentation balance
  - Evidence: jdg-cr02 DXB Office [01:30]: The highlights of our call after we do this.
- **Internal Prime Radiant first.** Get it running in the cloud for Janus's own use before any client deployment, with Janus treated as the first client. Owner: the team.
- **Naz laptop provisioning.** Finish it and clear the issues it has surfaced before he arrives to start ramping up. Owner: the team.
- **Learner screens.** Emma McCall settles the screens and the video-versus-documentation balance, after which the rest of the training build follows the existing structure. Owner: Emma McCall.

### Longer horizon

- **Knowledge bank monetisation.** Decouple the knowledge and datasets from the buildings they came from, benchmark how much better a model performs with the primary source than without it, and sell that value. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Certification service for ingestion.** Turn the work of ingesting a client's business into Prime Radiant into a certifiable service that trained people deliver in their own markets. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Market-by-market rollout.** Singapore first, the UK next, then any market where Janus has a presence. Horizon: quarter.
- **Endura as the friendly first cross-border case.** A multi-market private-equity client expected to teach Janus a lot before the harder, larger firms.
- **Integrate into whatever clients already run.** Collaboration tools, code editors, even FileMaker or COBOL, so legacy estates never become the bottleneck.

## Blockers

- **Naz cannot be brought over to start ramping up until Bonaventure clears outstanding items.** Owner: [[bonaventure-wong|Bonaventure Wong]].
- The hosting and residency design cannot be settled until legal answers whether UAE staff may be served from AWS Singapore; the Dubai side holds that technically nothing stands in the way. Blocks [[prime-radiant]].

## Findings

- **AWS UAE is unusable.** The Gulf team has to be served from Singapore, which is what forces the legal question. (not certain)
- **Prime Radiant still runs on laptops.** There is no cloud instance yet, so hosting is a greenfield choice.
- **Master index not built yet.** Sharing between Prime Radiants is manual today.
- **Two learner types drive the training build.** Video and written documentation are both required. (not certain)
- **Infrastructure sits with Jono.** Hosting decisions follow his advice and mandate. (not certain)

## Open questions

- Who ultimately owns the knowledge each country's Prime Radiant produces: Janus Digital globally, or the local entity in that market?
- Should Prime Radiant be mirrored and synchronised across every market, or should each country hold only its own knowledge with selective sharing through a master index? (Bonaventure Wong)
- Is Janus allowed to host UAE-based employees' Prime Radiant data on an AWS region in Singapore? (Bonaventure Wong)

## Context

- **Prime Radiant hosting.** Unresolved. Dubai argues one instance per country on AWS, Singapore first; Bonaventure argues a synchronised mirror in every market. The call cut off mid-argument with no agreed model.
- **Data sovereignty definition.** Bonaventure's position stood last, that sovereignty follows where the user accesses the data from, not only where it is stored. This superseded the earlier framing that storage location settles it.
- **Legal clearance.** Whether UAE staff can be served from AWS Singapore was handed to legal, to Peter, rather than answered in the meeting.
- **IP ownership.** Bonaventure said ownership of the knowledge does not matter and could sit in a separate entity, then added that serving a market may still force a local entity. Left open.
- **Endura timing.** Delivery stays further out, but the architecture that would support a cross-border client has to start now. This revised the Dubai assumption that the whole thing waited for Korea.
- **Build and transfer.** Agreed as the operating model, with the open part being which pool of people, likely the development team, handles updates after handover.
- **Should Prime Radiant be a synchronised mirror of everything in every market, or one instance per country holding only that country's knowledge?**
  - Bonaventure Wong: Every market should hold a mirror of everything, with a mechanism to keep the copies updated. Segregating knowledge by market or department makes Prime Radiant only as good as what that one market feeds it, which does not build the global core deliverable a company with hundreds of offices needs. (24:34, 25:20, 25:45)
  - jdg-cr02 DXB Office (speaker unconfirmed): Each country, and within it each department, should keep its own Prime Radiant hosted in that country, with a master index that knows what knowledge sits where and permits selective sharing, much like sending an email. Mirroring everything everywhere would break data sovereignty by putting Singapore data in the UK, Spain or Brazil. (21:18, 23:06, 25:47)
  - Not settled: It depends on legal advice on data sovereignty and privacy per market, on whether the planned master index can carry selective sharing between instances, and on whether the CEO accepts per-market knowledge gaps.
- **What does data sovereignty actually constrain: where the data is stored, or where the user accessing it is?**
  - Bonaventure Wong: Sovereignty is about the user and how they access the data, not about data crossing borders. A UK-based user reaching Prime Radiant through Claude has to land on the UK instance, so the product must deliver that flexibility; a travelling CEO still has to reach his own knowledge from wherever he is. (19:43, 26:00, 26:55)
  - jdg-cr02 DXB Office (speaker unconfirmed): Where the instance is hosted is what matters and travel changes nothing, because the hosting does not move with the user and access stays invisible, like email. Technically any zone can be spun up, so the constraint is legal rather than architectural. (12:18, 26:43, 27:11)
  - Not settled: Bonaventure's framing was the last stated and went unchallenged before the call ended, but it was never confirmed against legal advice.
- **Should the cross-border architecture work wait until the Endura engagement is live?**
  - jdg-cr02 DXB Office (speaker unconfirmed): Understood the Endura work to have been pushed out in time, waiting until Korea opens up, and assumed the architecture would inherently be able to connect to any number of third-party systems when the time came. (08:43, 09:09)
  - Bonaventure Wong: The architecture must start today even though nothing is being delivered to Endura yet. Nothing is a given while the hosting, sovereignty and ownership questions are still being argued, and that validation is the point of the exercise. (08:59, 09:22)
  - Agreed: No. Delivery to Endura stays further out, but the architecture that would support a multi-market client starts now, because the design questions have to be validated before anything is built.

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources on 6 Nov 2026. Legal and regulatory points are a starting brief for Legal, not legal advice.

| Claim | Finding |
|---|---|
| Cloud workloads cannot be hosted in the UAE because the AWS presence there is broken and not working (jdg-cr02 DXB Office, unconfirmed) | Wrong. AWS does have a UAE region. As of 2026-11-06 its own endpoints documentation lists "Middle East (UAE)" with the region code me-central-1 as a live Region, alongside Middle East (Bahrain), me-south-1. It is a general-availability region, not an announced-but-unbuilt one. ([AWS service endpoints (Region names and codes)](https://docs.aws.amazon.com/general/latest/gr/rande.html)) |
| Germany is the only country that does not allow its data to leave the country (jdg-cr02 DXB Office, unconfirmed) | Wrong. Germany is neither the only country with localisation rules nor a country with a blanket ban. India's central bank directive of 6 April 2018 requires that "the entire data relating to payment systems operated by them are stored in a system only in India". Inside the EU, GDPR Article 1(3) says free movement of personal data within the Union "shall be neither restricted nor prohibited", so Germany cannot impose a general export ban; its restrictions are sector-specific. ([Storage of Payment System Data (6 April 2018)](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11244), [Art. 1 GDPR - Subject-matter and objectives](https://gdpr-info.eu/art-1-gdpr/)) |
| Latency from the Gulf to a Singapore cloud region is low enough not to be a problem for users (jdg-cr02 DXB Office, unconfirmed) | Partly right. It depends on how chatty the application is. Microsoft's published median (P50) round-trip latency between its UAE North and Southeast Asia (Singapore) regions is 83 ms, measured on the provider backbone and published mid-2026. That is well under the 1-second limit for keeping a user in flow, but above the ~0.1 second at which a response feels instantaneous, and it counts network time only: an interaction needing several round trips plus server processing will be noticeable. ([Azure network round-trip latency statistics](https://learn.microsoft.com/en-us/azure/networking/azure-network-latency), [Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)) |
| A cloud zone can be spun up in whatever country is needed, because that is what the platform is architected for (jdg-cr02 DXB Office, unconfirmed) | Wrong. A workload can only be placed where AWS already operates a Region. As of 2026-11-06 the AWS endpoints documentation lists about three dozen Region codes spread across fewer than 30 countries (plus the separately operated China Regions); most countries have none. Local Zones and Outposts extend reach, but they do not make every country available on demand. ([AWS service endpoints (Region names and codes)](https://docs.aws.amazon.com/general/latest/gr/rande.html), [AWS Global Infrastructure - Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/)) |
| Any technical services contract carries a clause allowing a server in another country to take over as backup when services in the contracted country are damaged (jdg-cr02 DXB Office, unconfirmed) | Wrong. The major providers' standard terms do the opposite. AWS states "We will not move or replicate your content outside of your chosen AWS Region(s) without your agreement", excepting only service delivery and legal compulsion, and Microsoft 365 sells durable data-location commitments for 27 named geographies. Cross-country failover is an architecture the customer configures, and AWS's own guidance treats residency-constrained recovery as a deliberate design decision. ([Data Privacy FAQ](https://aws.amazon.com/compliance/data-privacy-faq/), [Microsoft 365 services data locations](https://learn.microsoft.com/en-us/microsoft-365/enterprise/o365-data-locations), [Recovery strategies to meet data residency requirements](https://aws.amazon.com/blogs/architecture/recovery-strategies-to-meet-data-residency-requirements/)) |
| A user in the UK accessing Claude is not necessarily talking to a model running on a UK server (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Correct as of 2026-11-06. Anthropic's data residency documentation offers only two inference geographies, "us" (US infrastructure only) and "global" (any available geography), and workspace geo is currently limited to "us". There is no UK or EU option, so a UK user has no guarantee the serving infrastructure sits in the UK; the nearest available controls are US-only inference or running Claude through a cloud partner's regional endpoint. ([Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency)) |
| Some countries have privacy regulations covering the capture of people's meetings (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Both recording and retention are restricted in places. Across the EU and EEA, GDPR Article 5(1)(e) requires personal data to be kept in identifiable form "no longer than is necessary", and Article 5(1)(a) requires a lawful, fair and transparent basis for recording in the first place. Some jurisdictions go further on consent: California Penal Code 632 makes recording a confidential communication without every party's consent an offence, with fines up to $2,500 per violation. ([Art. 5 GDPR - Principles relating to processing of personal data](https://gdpr-info.eu/art-5-gdpr/), [California Penal Code Section 632](https://california.public.law/codes/ca_penal_code_section_632)) |
| Data sovereignty is not about data moving across borders, it is about where the data being accessed is accessed from (Bonaventure) | Wrong. Access location is one factor, not the determining one. GDPR Article 3 ties application to whether the controller or processor has an establishment in the Union and whether the data subjects are in the Union, "regardless of whether the processing takes place in the Union or not" - not to where a user logs in from. Storage location and border crossing matter independently: India's central bank requires payment system data to be stored only in India, and the GDPR separately restricts transfers out of the EEA. ([Art. 3 GDPR - Territorial scope](https://gdpr-info.eu/art-3-gdpr/), [Storage of Payment System Data (6 April 2018)](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11244)) |
| A single server cannot hold a knowledge base of this size, so it has to be split across several servers with the others absorbing load when the main one is saturated (jdg-cr02 DXB Office, unconfirmed) | Wrong. Splitting across servers is an option, not a requirement, and the fallback described is narrower than stated. PostgreSQL's high-availability documentation presents replication and load balancing as choices for availability and read scaling, not a precondition for serving a large dataset. It also says a hot standby "serves read-only queries" - writes stay on the single primary, so secondaries absorb read traffic only. ([High Availability, Load Balancing, and Replication](https://www.postgresql.org/docs/current/high-availability.html)) |

### Open questions researched

| Question | Finding |
|---|---|
| Is an employer whose staff are based in one country allowed to run their working knowledge system on a cloud server in another country? (jdg-cr02 DXB Office, unconfirmed) | Partly answered. Usually yes, but conditionally, and it turns on facts the question does not give. Under the UAE Personal Data Protection Law (Federal Decree-Law No. 45 of 2021), data may leave the UAE where the UAE Data Office finds the destination adequate, or under binding safeguards, explicit consent or contract necessity - though as of 2026 the implementing regulations are still unissued. Sector rules can override this: health data must stay in the UAE under Federal Law No. 2 of 2019, banking data must remain onshore, and DIFC and ADGM entities follow separate regimes. General information, not legal advice. ([Doing Business in the Middle East: Data Transfers in the UAE and the KSA](https://www.cliffordchance.com/insights/resources/blogs/talking-tech/en/articles/2025/03/doing-business-in-the-middle-east--data-transfers-in-the-uae-and-ksa.html), [Data Protection & Privacy 2026 - UAE, Trends and Developments](https://practiceguides.chambers.com/practice-guides/data-protection-privacy-2026/uae/trends-and-developments/O24528)) |

## Topics

- prime-radiant
- data-sovereignty
- aws-hosting
- ip-ownership
- go-to-market
- build-and-transfer
- training-content
- onboarding

## Related

- Project: [[prime-radiant]] — the subject of the meeting: hosting, sovereignty, ownership and rollout
- Project: [[aws-migration]] — the internal Prime Radiant is to be stood up on AWS, Singapore first then the UK
- Project: [[training-modules]] — learner screens, storyboards and the video-versus-documentation split opened the meeting
- Project: [[certification-programme]] — Bonaventure floated turning Prime Radiant ingestion into a certification service
- Vendor: [[aws]] — the hosting platform under discussion, including its reportedly unusable UAE presence
- Vendor: [[anthropic]] — Claude named as the model users access Prime Radiant through, in the residency argument
- Vendor: [[endura]] — named as the cross-border private-equity client that drives the multi-market architecture question
- Person: [[emma-mccall]] — refining the learner screens and balancing video against documentation; not in the call
- Person: [[jono-austin]] — named as responsible for infrastructure and the person the hosting choice follows; heard also as John and Jonah
- Concept: [[data-sovereignty]] — argued at length and defined differently by each side: where data sits versus where it is accessed from
- Concept candidate: Master Index — the planned index of what knowledge sits in which Prime Radiant, enabling selective sharing between them

## Tool mentions

- [[aws]] — the chosen platform for the first cloud deployment of Prime Radiant, Singapore region first
- [[claude]] — the model users go through to reach Prime Radiant, raised in the routing and residency argument
- [[google-workspace]] — used as the counter-analogy for whether knowledge systems need to be country-local

## People review

Some speaker identities in this meeting are not confirmed. Statements by an unconfirmed speaker are left unattributed on this page.

- jdg-cr02@janusd.com: Fireflies gives this name to more than one voice; currently `jdg-cr02`. 'jdg cr02 dxb office' is jdg-cr02, not jdg-cr02-dxb-office; Fireflies gives this name to more than one speaker id, so statements on those voices are unattributed.

To fix: rename the speakers in Fireflies (the speaker-reconcile pass queues this meeting to be fetched and parsed again), or edit this page directly. Hand edits are never overwritten.

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M5Y8K94XCVC99YQVRSDBMXYR).
