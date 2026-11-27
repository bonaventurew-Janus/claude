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
fact_checked_at: 2026-11-27
fact_checked_claims: 29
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

Claims from the meeting and the open questions it raised, checked against primary sources and the vault on 27 Nov 2026. Legal and regulatory points are a starting brief for Legal, not legal advice.

| Claim | Finding |
|---|---|
| Splitting the training into two (video and text) was discussed last time and is not confirmed yet (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No vault page from before the meeting records a proposal to split the training into video and text. The 2026-10-19 townhall page only notes that text-heavy DS004 screens are being replaced with short videos, which is a different change. |
| Putting the Prime Radiant architecture in place is Jonah's mandate (Bonaventure) | Consistent with [[jono-austin]]. The speaker said that putting the architecture in place is Jonah's (Jono's) mandate. The vault's profile of Jono Austin names him as responsible for infrastructure and hosting decisions and as the infrastructure counterpart on Prime Radiant platform architecture. |
| Enduro (a multi-market, cross-border client) operates in multiple markets and has access to different models in each because of regulation (Bonaventure) | Unverified. Not in the vault. No page describes which markets Enduro operates in or which models it can use under regulation. Searched Enduro, multi-market and regulation. |
| The speaker recalls an earlier plan to push Enduro further out in time (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Unverified. Not in the vault. No page records a plan to push Enduro further out in time. Searched Enduro and Prime Radiant sequencing. |
| The team has been talking to Jono about setting Prime Radiant up on AWS (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[move-prime-radiant-off-laptops-to-aws]], [[jono-austin]]. The decision of 2026-10-19 moves Prime Radiant from laptops to a cloud deployment on AWS. Jono Austin's page, described as an ex-AWS architect, names him as responsible for Prime Radiant hosting and infrastructure. No page gives the content of the talks themselves. |
| The team using Prime Radiant internally is all in Singapore (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page settles where the people who use Prime Radiant internally are based. Searched Singapore team and internal use. |
| Data that is not allowed outside a given zone can be handled by splitting it across two different availability zones (jdg-cr02 DXB Office, unconfirmed) | Partly right. Availability Zones are separate data-centre locations inside one AWS Region, and data stays in a Region unless you copy it elsewhere, so spreading data across two AZs keeps it in that Region. But a zone is not a country boundary: this only meets a residency rule if the Region is in the required country, and AWS docs do not say it outright. ([AWS Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/), [Regions - AWS Fault Isolation Boundaries](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/regions.html), [Availability Zones - AWS Fault Isolation Boundaries](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/availability-zones.html)) |
| AWS lets the team spin up a hosting zone anywhere it needs to (jdg-cr02 DXB Office, unconfirmed) | Wrong. AWS lets customers use its existing Regions, listed by country (34 Regions as of the documentation read). They cannot create a zone in any country they choose; AWS only invites customers to register interest in local region delivery. ([AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html), [AWS Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/)) |
| Prime Radiant cannot be hosted in the UAE because AWS is broken there (jdg-cr02 DXB Office, unconfirmed) | Partly right. The AWS UAE Region (me-central-1) was damaged in March 2026 and was only partly working: AWS said it cannot recover data held only in one of its three zones and told customers to move workloads. It is not fully unusable, and the only source read is a press report from about mid-September 2026, so the status on 2026-10-27 and today is unconfirmed. ([AWS tells Gulf customers to migrate after data center damage](https://cloudnews.tech/aws-tells-gulf-customers-to-migrate-workloads-after-months-of-data-center-damage/), [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html)) |
| The team is in the UAE (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No page settles where the team sits in the sense meant here. The speaker is arguing that the Dubai-based team would be allowed to use a Singapore-hosted server. The pages found only mention UAE entities and a Dubai office in other contexts. |
| Prime Radiant currently runs on everybody's laptops (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[move-prime-radiant-off-laptops-to-aws]]. The decision of 2026-10-19 says Prime Radiant runs on individual laptops today and is to move to AWS, because the system stops working when a laptop is closed. |
| The first cloud iteration of Prime Radiant targets Singapore because it cannot be done in the UAE (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. No independent page says the first cloud iteration targets Singapore because the UAE is not possible. The related question page rests only on this meeting and records it as open. Searched Singapore, UAE and AWS region. |
| Connecting to a Singapore-hosted Prime Radiant from the UAE is not very high latency (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Round-trip latency between Dubai and Singapore is about 80 to 90 ms on average (latest run 84 ms on 2026-11-27, with occasional spikes to about 100 to 115 ms). That is fine for typical web and business applications, though chatty database or real-time workloads would feel it. This is a current measurement, not one dated 2026-10-27. ([Ping times Dubai to Singapore](https://wondernetwork.com/pings/Dubai/Singapore)) |
| Cloud providers' contracts state that if services in one country are damaged, a server in another country takes over as backup (jdg-cr02 DXB Office, unconfirmed) | Wrong. Standard cloud terms do not promise cross-country failover. AWS says a Region failure stays within that Region and data does not exist in another Region unless the customer replicates it; the compute SLA offers only service credits for downtime. Cross-region backup is something the customer must design and configure. ([AWS Fault Isolation Boundaries: Regions](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/regions.html), [Amazon Compute Service Level Agreement](https://aws.amazon.com/compute/sla/)) |
| Germany is the only country that does not allow its data to leave the country (jdg-cr02 DXB Office, unconfirmed) (the speaker was unsure) | Wrong. Germany has no general rule that data must stay in the country; it has only a narrow rule on storing certain telecoms metadata domestically. Several other countries, including Russia, China, Indonesia and India, have data localisation rules of their own for various data types. ([Data localization](https://en.wikipedia.org/wiki/Data_localization)) |
| Prime Radiant can be built on-premises in any country as long as AWS serves that country (jdg-cr02 DXB Office, unconfirmed) | Partly right. Customers can pick the Region that hosts a workload, but only from Regions their account can use: some Regions need opting in, and GovCloud and China Regions need separate accounts. AWS also has a presence (e.g. edge locations) in places that are not full Regions, so not every country with a presence can host a system. ([AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html), [AWS Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/)) |
| John (Jono) is responsible for the infrastructure, and the team follows his advice on where it should be hosted (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[jono-austin]]. Jono Austin's page names him as responsible for infrastructure and hosting decisions and as the person Prime Radiant hosting choices follow. That matches the claim that he is responsible for infrastructure and the team follows his advice on hosting. |
| A company may own the IP centrally but might still have to set up a local entity because it serves that market (Bonaventure) (the speaker was unsure) | Unverified. I did not find and open a reliable source that settles this. It depends on the country and the activity, since some markets require a local entity for licensing, tax or employment and others do not. |
| Certain countries have privacy regulations on things like capturing people's meetings (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Yes. For example, Section 201 of the German Criminal Code makes it a crime to record another person's privately spoken words without authorisation (up to three years' prison or a fine). Some Australian states and US states also require all-party consent. Rules vary by country and by whether you are a participant. ([German Criminal Code (English), Section 201](https://www.gesetze-im-internet.de/englisch_stgb/englisch_stgb.html), [Is it illegal to record a conversation?](https://fireflies.ai/blog/is-it-illegal-to-record-a-conversation)) |
| Data sovereignty rules mean users in a market are not allowed to access other markets' data or models (Bonaventure) | Unverified. I found no opened source that settles this as written. The EU's transfer guidelines show data-transfer rules can restrict cross-border access, but they condition it on safeguards rather than barring it outright, and I did not check national localisation laws elsewhere. |
| A UK user accessing Claude does not necessarily get the model running on a UK server (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Anthropic's API documentation says the default global setting lets inference run in any available geography. The only regional alternative documented is US-only, and no UK-only option is listed, so a UK user is not necessarily served from a UK server. Cloud-platform regional endpoints (e.g. Europe) are a separate route. ([Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency), [Deploy Claude confidently, wherever you are](https://claude.com/regional-compliance)) |
| A UK-based user using Claude has to connect to the UK Prime Radiant, not Singapore or Hong Kong (Bonaventure) | Unverified. Not in the vault. No decision or design page says a UK-based user must connect to a UK Prime Radiant instance. Searched per-country instances, data residency and UK. |
| Prime Radiant is built by departments (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[how-do-the-separate-departmental-prime-radiant-instances-share-and-synch]], [[2026-08-31-townhall-singapore-pipeline-global-hiring]]. The 2026-06-17 question page records that different departments run their own accounts and instances of Prime Radiant, and the 2026-08-31 townhall page describes running separate instances per department. That matches the speaker's point that Prime Radiant is built per department. |
| The team previously said it would build a master index that records what knowledge sits where across Prime Radiant instances (jdg-cr02 DXB Office, unconfirmed) | Unverified. Not in the vault. The speaker says the team earlier agreed to build a master index. No vault page from before 2026-10-27 mentions a master index. The only pages that do come from this meeting, and they record it as planned and not yet built. |
| Knowledge is currently shared manually between Prime Radiant instances (jdg-cr02 DXB Office, unconfirmed) | Consistent with [[how-do-the-separate-departmental-prime-radiant-instances-share-and-synch]]. The 2026-06-17 question page says the only working cross-instance mechanism is to produce a markdown file, send it over Slack and ingest it by hand, and it describes this as a hack. It was still open and unresolved, so sharing was manual as of the meeting. |
| Data sovereignty is not about data going across borders but about where the data is being accessed (Bonaventure) | Confirmed. Under the EU's GDPR, the European Data Protection Board says remote access to EU-held data from a third country can itself be a transfer, even if the data never moves. Caveat: this applies where the accessor is a separate party from the data holder; the guidance covers EU law only. ([Guidelines 05/2021 on Article 3 and Chapter V GDPR (v2.0, 24 Feb 2023)](https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_guidelines_05-2021_interplay_between_the_application_of_art3-chapter_v_of_the_gdpr_v2_en_0.pdf)) |
| If a Prime Radiant is hosted on AWS Singapore and its user travels to the UK, it can stay in Singapore and works invisibly, like email (jdg-cr02 DXB Office, unconfirmed) | Confirmed. A cloud system can stay in its home region while its user accesses it remotely from abroad. The EDPB's worked example says an EU employee on a business trip accessing their own employer's EU databases is not an international transfer. Caveat: other countries' laws may treat access from abroad differently. ([Guidelines 05/2021 on Article 3 and Chapter V GDPR (v2.0, 24 Feb 2023)](https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_guidelines_05-2021_interplay_between_the_application_of_art3-chapter_v_of_the_gdpr_v2_en_0.pdf)) |

### Open questions researched

| Question | Finding |
|---|---|
| Open question: is the company allowed to run an AWS service in Singapore for its UAE employees? (jdg-cr02 DXB Office, unconfirmed) | Partly answered. Often yes, but it depends. The UAE federal data protection law covers employee data and allows transfers abroad where the destination is adequate or safeguards such as standard contractual clauses are in place (per a March 2025 law-firm note). Sector rules (banking, payments, health, certain government data) require data to stay in the UAE, and DIFC/ADGM have their own regimes. This is not legal advice. ([Doing business in the Middle East: data transfers in the UAE and KSA](https://www.cliffordchance.com/insights/resources/blogs/talking-tech/en/articles/2025/03/doing-business-in-the-middle-east--data-transfers-in-the-uae-and-ksa.html)) |
| Open question: is the knowledge created through Prime Radiant owned by the global company or by each country locally? (jdg-cr02 DXB Office, unconfirmed) | Unverified. No page answers who owns the knowledge Prime Radiant creates, globally or per country. The only page on it is an open question that cites this meeting alone. |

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
