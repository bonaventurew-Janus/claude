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
page_layout: 2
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
meeting_qa_at: 2026-11-06T08:28:44Z
meeting_qa_version: 1
meeting_qa_blocked_on: "ambiguous_source, person_merge"
meeting_qa_blocked_count: 3
meeting_qa_status: awaiting-curator
meeting_qa_score: 0.78
digest_body_sha: b4753507a17255db
---

# CEO Prime Radiant Hosting and IP Review — 27 Oct 2026

**Source:** Fireflies recording, 29 minutes, with [[bonaventure-wong|Bonaventure Wong]] and [[jdg-cr02|jdg-cr02 DXB Office]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong pressed the Dubai office to settle how Prime Radiant will be hosted once it leaves people's laptops, and the meeting ended without an answer. The Dubai side wants one AWS deployment per country, Singapore first because AWS in the UAE is unusable and the UK next, with each department's Prime Radiant living in its own country and a planned master index allowing selective sharing between them; Bonaventure wants a full mirror of everything in every market, kept in sync, on the grounds that per-market segregation makes the product only as good as what one market feeds it. Neither side moved and the recording cuts off mid-argument.

Around that, Bonaventure set three directions: Janus builds and hands over rather than maintains, so implementation people stop being the support desk for finished applications; the multi-market architecture work starts now even though Endura delivery stays further out; and the go-to-market is the IP itself, as an asset class, with integrations into whatever a client already runs treated as table stakes rather than a moat. Legal, in the person of Peter, will be asked whether UAE-based staff may be served from AWS Singapore, and who ultimately owns the knowledge each country's Prime Radiant produces is still open. On training, Emma McCall is refining the learner screens and balancing video against written documentation. Naz starts onboarding next week, once Bonaventure clears some items and his laptop provisioning is finished.

## Decisions and directions

- **Janus builds and transfers applications rather than maintaining them.** Delivery teams hand finished applications over to the people who will run them and drop back to support, so Janus staff are not consumed maintaining applications after launch. Not fully settled: the principle was agreed without pushback, but who handles post-handover updates was explicitly left as something to think about. See [[build-and-transfer-not-maintain]].
- **Start the multi-market Prime Radiant architecture now, ahead of any client delivery.** Design work on how Prime Radiant is hosted and connected across markets begins immediately rather than waiting for the Endura engagement or the Korea opening. Not fully settled: stated as a CEO direction over an objection; the Dubai side never explicitly accepted it and no owner or date was attached. See [[multi-market-architecture-starts-now]].
- **The moat is the IP in the knowledge bank, not the integrations around it.** The go-to-market is to build and protect the value of the knowledge as an IP asset class, treating integrations into whatever tools a client already runs as easy, necessary, and not a differentiator. Not fully settled: stated as settled CEO strategy but not tested or confirmed by anyone else in the meeting, and no mechanism for protecting or valuing the IP was agreed. See [[ip-value-is-the-moat-not-integrations]].
- **Stand the internal Prime Radiant up on AWS, Singapore first, UK next.** The internal cloud deployment of Prime Radiant goes on AWS starting with the Singapore region, with the UK following and other regions added where Janus has a presence. Not fully settled: the region choice stands, but whether UAE staff may lawfully be served from Singapore is going to legal and the wider mirror-versus-single-instance model was still being argued when the call ended. See [[internal-prime-radiant-on-aws-singapore-first]].

## This week

- [ ] **Get legal opinion on hosting UAE staff data on AWS Singapore.** Bonaventure refused to let the hosting design proceed on the assumption that serving UAE staff from Singapore is permitted, and the room agreed the constraint is legal rather than technical. Nothing about region choice can be settled until legal answers. Owner: jdg-cr02 DXB Office (addressed as Michael) (not certain).
- [ ] **Confirm Naz's arrival date with Mike before onboarding starts.** Naz's ramp-up was planned for the week of 2026-11-02 but was not confirmed, and Bonaventure separately said he has to clear some items before Naz comes over. Without confirmation the ramp-up plan and laptop provisioning have no date to work to. Owner: jdg-cr02 DXB Office (addressed as Michael) (not certain).
- [ ] **Send Bonaventure the highlights of the training content call with Emma.** Bonaventure only got a verbal summary of where the training content stands. The written highlights give him the detail on the video-versus-text balance without another call. Owner: jdg-cr02 DXB Office (addressed as Michael) (not certain).
- **Internal Prime Radiant first.** Get it running in the cloud for Janus's own use before any client deployment, with Janus treated as the first client. Owner: the team.
- **Naz laptop provisioning.** Finish it and clear the issues it has surfaced before he arrives to start ramping up. Owner: the team.
- **Learner screens.** Emma McCall settles the screens and the video-versus-documentation balance, after which the rest of the training build follows the existing structure. Owner: Emma McCall.

## Longer horizon

- **Knowledge bank monetisation.** Decouple the knowledge and datasets from the buildings they came from, benchmark how much better a model performs with the primary source than without it, and sell that value. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Certification service for ingestion.** Turn the work of ingesting a client's business into Prime Radiant into a certifiable service that trained people deliver in their own markets. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Market-by-market rollout.** Singapore first, the UK next, then any market where Janus has a presence. Horizon: quarter.
- **Endura as the friendly first cross-border case.** A multi-market private-equity client expected to teach Janus a lot before the harder, larger firms.
- **Integrate into whatever clients already run.** Collaboration tools, code editors, even FileMaker or COBOL, so legacy estates never become the bottleneck.

## Context

- **Prime Radiant hosting.** Unresolved. Dubai argues one instance per country on AWS, Singapore first; Bonaventure argues a synchronised mirror in every market. The call cut off mid-argument with no agreed model.
- **Data sovereignty definition.** Bonaventure's position stood last, that sovereignty follows where the user accesses the data from, not only where it is stored. This superseded the earlier framing that storage location settles it.
- **Legal clearance.** Whether UAE staff can be served from AWS Singapore was handed to legal, to Peter, rather than answered in the meeting.
- **IP ownership.** Bonaventure said ownership of the knowledge does not matter and could sit in a separate entity, then added that serving a market may still force a local entity. Left open.
- **Endura timing.** Delivery stays further out, but the architecture that would support a cross-border client has to start now. This revised the Dubai assumption that the whole thing waited for Korea.
- **Build and transfer.** Agreed as the operating model, with the open part being which pool of people, likely the development team, handles updates after handover.
- **AWS UAE is unusable.** The Gulf team has to be served from Singapore, which is what forces the legal question.
- **Prime Radiant still runs on laptops.** There is no cloud instance yet, so hosting is a greenfield choice.
- **Master index not built yet.** Sharing between Prime Radiants is manual today.
- **Two learner types drive the training build.** Video and written documentation are both required.
- **Infrastructure sits with Jono.** Hosting decisions follow his advice and mandate.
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
- **Blocked: Naz cannot be brought over to start ramping up until Bonaventure clears outstanding items.** Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Blocked.** The hosting and residency design cannot be settled until legal answers whether UAE staff may be served from AWS Singapore; the Dubai side holds that technically nothing stands in the way. Blocks [[prime-radiant]].

## Open questions

- Who ultimately owns the knowledge each country's Prime Radiant produces: Janus Digital globally, or the local entity in that market?
- Should Prime Radiant be mirrored and synchronised across every market, or should each country hold only its own knowledge with selective sharing through a master index? (Bonaventure Wong)
- Is Janus allowed to host UAE-based employees' Prime Radiant data on an AWS region in Singapore? (Bonaventure Wong)

## Fact-check

Claims from the meeting and the open questions it raised, checked against primary sources on 6 Nov 2026. Legal and regulatory points are a starting brief for Legal, not legal advice.

| Claim | Finding |
|---|---|
| Cloud workloads cannot be hosted in the UAE because the AWS presence there is broken and not working (jdg-cr02 DXB Office, unconfirmed) | Unverified. No source was cited for the finding. ([AWS service endpoints (Region names and codes)](https://docs.aws.amazon.com/general/latest/gr/rande.html)) |
| Germany is the only country that does not allow its data to leave the country (jdg-cr02 DXB Office, unconfirmed) | Wrong. Germany is neither the only country with localisation rules nor a country with a blanket ban. India's central bank directive of 6 April 2018 requires that "the entire data relating to payment systems operated by them are stored in a system only in India". Inside the EU, GDPR Article 1(3) says free movement of personal data within the Union "shall be neither restricted nor prohibited", so Germany cannot impose a general export ban; its restrictions are sector-specific. ([Storage of Payment System Data (6 April 2018)](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11244), [Art. 1 GDPR - Subject-matter and objectives](https://gdpr-info.eu/art-1-gdpr/)) |
| Latency from the Gulf to a Singapore cloud region is low enough not to be a problem for users (jdg-cr02 DXB Office, unconfirmed) | Partly right. It depends on how chatty the application is. Microsoft's published median (P50) round-trip latency between its UAE North and Southeast Asia (Singapore) regions is 83 ms, measured on the provider backbone and published mid-2026. That is well under the 1-second limit for keeping a user in flow, but above the ~0.1 second at which a response feels instantaneous, and it counts network time only: an interaction needing several round trips plus server processing will be noticeable. ([Azure network round-trip latency statistics](https://learn.microsoft.com/en-us/azure/networking/azure-network-latency), [Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)) |
| A cloud zone can be spun up in whatever country is needed, because that is what the platform is architected for (jdg-cr02 DXB Office, unconfirmed) | Unverified. No source was cited for the finding. ([AWS service endpoints (Region names and codes)](https://docs.aws.amazon.com/general/latest/gr/rande.html), [AWS Global Infrastructure - Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/)) |
| Any technical services contract carries a clause allowing a server in another country to take over as backup when services in the contracted country are damaged (jdg-cr02 DXB Office, unconfirmed) | Unverified. No source was cited for the finding. ([Data Privacy FAQ](https://aws.amazon.com/compliance/data-privacy-faq/), [Microsoft 365 services data locations](https://learn.microsoft.com/en-us/microsoft-365/enterprise/o365-data-locations), [Recovery strategies to meet data residency requirements](https://aws.amazon.com/blogs/architecture/recovery-strategies-to-meet-data-residency-requirements/)) |
| A user in the UK accessing Claude is not necessarily talking to a model running on a UK server (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Correct as of 2026-11-06. Anthropic's data residency documentation offers only two inference geographies, "us" (US infrastructure only) and "global" (any available geography), and workspace geo is currently limited to "us". There is no UK or EU option, so a UK user has no guarantee the serving infrastructure sits in the UK; the nearest available controls are US-only inference or running Claude through a cloud partner's regional endpoint. ([Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency)) |
| Some countries have privacy regulations covering the capture of people's meetings (jdg-cr02 DXB Office, unconfirmed) | Confirmed. Both recording and retention are restricted in places. Across the EU and EEA, GDPR Article 5(1)(e) requires personal data to be kept in identifiable form "no longer than is necessary", and Article 5(1)(a) requires a lawful, fair and transparent basis for recording in the first place. Some jurisdictions go further on consent: California Penal Code 632 makes recording a confidential communication without every party's consent an offence, with fines up to $2,500 per violation. ([Art. 5 GDPR - Principles relating to processing of personal data](https://gdpr-info.eu/art-5-gdpr/), [California Penal Code Section 632](https://california.public.law/codes/ca_penal_code_section_632)) |
| Data sovereignty is not about data moving across borders, it is about where the data being accessed is accessed from (Bonaventure) | Wrong. Access location is one factor, not the determining one. GDPR Article 3 ties application to whether the controller or processor has an establishment in the Union and whether the data subjects are in the Union, "regardless of whether the processing takes place in the Union or not" - not to where a user logs in from. Storage location and border crossing matter independently: India's central bank requires payment system data to be stored only in India, and the GDPR separately restricts transfers out of the EEA. ([Art. 3 GDPR - Territorial scope](https://gdpr-info.eu/art-3-gdpr/), [Storage of Payment System Data (6 April 2018)](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11244)) |
| A single server cannot hold a knowledge base of this size, so it has to be split across several servers with the others absorbing load when the main one is saturated (jdg-cr02 DXB Office, unconfirmed) | Wrong. Splitting across servers is an option, not a requirement, and the fallback described is narrower than stated. PostgreSQL's high-availability documentation presents replication and load balancing as choices for availability and read scaling, not a precondition for serving a large dataset. It also says a hot standby "serves read-only queries" - writes stay on the single primary, so secondaries absorb read traffic only. ([High Availability, Load Balancing, and Replication](https://www.postgresql.org/docs/current/high-availability.html)) |

### Open questions researched

| Question | Finding |
|---|---|
| Is an employer whose staff are based in one country allowed to run their working knowledge system on a cloud server in another country? (jdg-cr02 DXB Office, unconfirmed) | Unverified. No source was cited for the finding. ([Doing Business in the Middle East: Data Transfers in the UAE and the KSA](https://www.cliffordchance.com/insights/resources/blogs/talking-tech/en/articles/2025/03/doing-business-in-the-middle-east--data-transfers-in-the-uae-and-ksa.html), [Data Protection & Privacy 2026 - UAE, Trends and Developments](https://practiceguides.chambers.com/practice-guides/data-protection-privacy-2026/uae/trends-and-developments/O24528)) |

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01M5Y8K94XCVC99YQVRSDBMXYR).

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

## Meeting QA Enrichment
- Status: revise
- Quality score: 0.78
- Rationale: The digest is thorough and well-evidenced: all four decisions and three open questions already exist as correctly-sourced vault pages, the summary and context sections are rich, and the parser's own caution about the shared jdg-cr02 DXB Office label is appropriate. Revise is needed because the meeting note's own Related section already links [[jono-austin]] on an unconfirmed first-name-only hearing ('Jono'/'John'/'Jonah', never 'Austin'), which is exactly the issue #87 mis-binding pattern, and because the vault carries severe pre-existing name fragmentation for both 'Peter' (six candidate pages) and 'Michael' (ten-plus candidate pages) that this meeting's unresolved action items touch. The existing prime-radiant.md project page also has a stale open question this meeting directly advances and should be enriched.
- Transcript coverage: full
- Applied:
  - linked projects/prime-radiant.md to sources/meetings/2026-10-27-ceo-prime-radiant-hosting-ip-review.md
- Recommended knowledge updates:
  - enrich_existing: projects/prime-radiant (0.85)
  - link_only: projects/aws-migration (0.5)
- Review required:
  - ambiguous_source: people/jono-austin.md - The published meeting note's Related section already links [[jono-austin]] as 'named as responsible for infrastructure and the person the hosting choice follows.' In this transcript the name is only ever heard as 'Jonah' (Bonaventure, 06:34: 'which is Jonah's kind of mandate'), 'Jono' (jdg-cr02, 09:42 and 11:18), and 'John' (jdg-cr02, 16:55 and 17:43: 'John will understand...', 'that's what John is going to be'). The surname 'Austin' is never spoken. The vault carries four candidate pages for this first name — people/jono-austin.md (status stub, person_status: external, filled, CTO), people/john-austin.md (status stub, no person_status given, also described as CTO, filled), people/jon-austin.md (status stub, person_status: internal, alias 'Jona', unfilled), and people/jono.md (empty stub) — with conflicting internal/external tags and no cross-linking between them. This is the issue #87 pattern: a name inferred from context and linked to one specific page without a surname ever being confirmed in this meeting. Withdraw the [[jono-austin]] link from this meeting until a curator confirms identity and merges the four Austin/Jono/John/Jon pages.
  - person_merge: people/peter.md - This meeting's action item 'Get legal opinion on hosting UAE staff data on AWS Singapore' depends on 'Peter (legal counsel)' by first name only — no surname is spoken anywhere in the transcript. The vault already holds six stub pages that each independently describe an external legal counsel named Peter under a different guessed surname: people/peter.md, people/peter-lawyer.md, people/peter-legal-counsel.md, people/peter-sawaqed.md, people/peter-sawat.md, and people/peter-swire.md. These are very likely the same real person, fragmented by repeated Fireflies mishearings across meetings. Do not bind this meeting's 'Peter' reference to any single one of them (none was linked, which is correct); a curator needs to consolidate the six pages before any future pass auto-resolves 'Peter' to a specific page.
  - ambiguous_source: people/michael-dxb-office.md - Two of this meeting's three action items are owned by the shared jdg-cr02 DXB Office voice addressed as 'Michael,' and a third item's dependency is a distinct 'Mike' ('Peter and, and Mike come back to me' at 13:43, followed by Bonaventure asking 'What's Mike got to do?' at 13:47, implying Mike is not the Michael being addressed). The digest correctly left all three owners unbound (owner_confidence: low, assignee_slug empty), which is the right call: the vault holds at least ten similarly-named stub pages (people/michael-long.md, michael-bickford.md, michael-bidford.md, michael-bigfoot.md, michael-redrey.md, michael-riadi.md, michael-riady.md, michael-riyadi.md, michael-yadi.md, michael-chung.md) that look like phonetic-mishearing fragments of one or two real people, plus the existing generic placeholder people/michael-dxb-office.md. Keep both 'Michael' and 'Mike' unbound in any future pass; do not default to michael-long.md (the only one of the set that is a plausible 'Mike L.' match) without further corroboration.
