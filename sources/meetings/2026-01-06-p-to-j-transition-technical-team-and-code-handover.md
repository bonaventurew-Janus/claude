---
type: source
source_type: meeting
title: "P to J Transition: Technical Team and Code Handover — 6 Jan 2026"
slug: 2026-01-06-p-to-j-transition-technical-team-and-code-handover
created: 2026-01-06
recorded_at: "2026-01-06T07:00:00Z"
captured_by: bonaventure-wong
attendees: [euclid-wong, rosa-wu, bonaventure-wong]
duration_min: 60
fireflies_id: 01KE64WMK83MJZK8GMTDAYVDBQ
fireflies_url: "https://app.fireflies.ai/view/01KE64WMK83MJZK8GMTDAYVDBQ"
audience: ceo-only
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-06T08:25:47Z"
parser_version: 6
page_layout: 2
summary: "Bonaventure Wong signed off the first concrete shape of the Persagy-to-Janus transition: four Persagy delivery staff move to Dubai on the Janus payroll after passing Janus HR interviews, and roughly ten Persagy developers stay in Chengdu on an 18-month joint R&D programme that Janus funds at about U"
topics: [persagy transition, technical team transfer, joint r&d funding, code handover, translation and documentation, singapore entity, ai-native operating model, commercial model]
decisions: [persagy-delivery-staff-go-through-janus-hr-interviews, rotate-senior-digital-twin-engineers-monthly, pair-persagy-engineers-with-a-singapore-hired-double, janus-takes-delivery-documentation-in-english-only, recruit-mandarin-proficient-technical-writer-in-singapore, rosa-office-does-qa-not-documentation-production, persagy-staff-get-no-janus-infrastructure-access, no-code-handover-before-an-agreed-feature-freeze, transfer-source-code-offline-from-tencent-cloud-to-aws, standardise-on-one-git-platform-for-everyone, deliver-current-key-accounts-the-legacy-way, set-up-the-singapore-entity-as-the-contracting-hub, slack-is-the-company-wide-communication-platform, janus-covers-living-costs-for-inbound-persagy-staff]
action_items_count: 12
confidence_overall: high
original_title: P to J Transition CEO weekly meeting
people_review: clear
speaker_resolution: labelled
people_binding_sha: 78b12ce3df2bb949
digest_body_sha: c7f64f233d8f4aef
related: [p-to-j-transition, persagy]
---

# P to J Transition: Technical Team and Code Handover — 6 Jan 2026

**Source:** Fireflies recording, 60 minutes, with [[euclid-wong|Euclid Wong]], [[rosa-wu|Rosa Wu]] and [[bonaventure-wong|Bonaventure Wong]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Bonaventure Wong signed off the first concrete shape of the Persagy-to-Janus transition: four Persagy delivery staff move to Dubai on the Janus payroll after passing Janus HR interviews, and roughly ten Persagy developers stay in Chengdu on an 18-month joint R&D programme that Janus funds at about USD 1m. He will negotiate the breakdown, monthly terms and a possible six-month deferral with Dr. Jiang, and he set a hard boundary that Persagy staff get no Janus infrastructure, no Slack and no email, enforced by contract. Rosa Wu owns the Janus-side timeline that will be used to audit Persagy's milestones; her office does QA on the translated delivery documentation rather than producing it, and a Mandarin-proficient technical writer will be recruited in Singapore and screened with a written test.

The code handover route is settled: the building digital twin platform freezes on 30 June for a 1 July transition, the traditional software reaches a stable version at year end with Persagy covering bugs and features until then, and the AI-native products wait for the CTO to be on site. The repository moves offline from Tencent Cloud onto a drive Rosa carries to the UAE and up into AWS, with Chinese comments cleaned by AI first. Still open: whether Janus pursues the Hong Kong market at all, whether the commercial model is per-feature or a share of client management fees, where the AI model layer sits in the three-way handover split, and which endpoint and project-management setup the Dubai team uses. Bonaventure is carrying every C-suite function until the CFO arrives in February or March.

## Decisions and directions

- **Put the four Persagy delivery staff through Janus HR interviews before accepting them.** The four full-time Persagy delivery staff moving to Dubai must have their CVs submitted to Janus HR and go through the standard Janus interview process before Bonaventure decides whether to accept them, and they sit on the Janus budget. See [[persagy-delivery-staff-go-through-janus-hr-interviews]].
- **Ask Persagy for its two best digital twin engineers first, then rotate the next two in.** Rather than accept whichever digital twin delivery engineers Persagy is willing to release, Janus will ask Dr. Jiang for the top two for one month and the other two as replacements in months two and three. Not fully settled: it is a negotiating position Rosa still has to put to Dr. Jiang, who has not decided which engineers Janus gets. See [[rotate-senior-digital-twin-engineers-monthly]].
- **Pair each Persagy specialist with a locally hired double who learns the labelling conventions.** For each Persagy specialist coming in, Janus will hire a counterpart from Singapore or the region with adjacent domain expertise whose job is to absorb the transferable knowledge, with weak English on the Persagy side treated as acceptable. Not fully settled: the technical spec and job description behind the role do not exist yet, so the hiring profile is still undefined. See [[pair-persagy-engineers-with-a-singapore-hired-double]].
- **Janus takes delivery of the transition documentation in English only.** Whatever process Persagy uses internally, the artefact Janus accepts is the finished English version of the delivery workflow documentation; Janus then converts the internal draft into externally publishable material. Not fully settled: it still depends on finding a verification conduit for the terminology, which is why the technical writer search was opened. See [[janus-takes-delivery-documentation-in-english-only]].
- **Recruit a Mandarin-proficient technical writer in Singapore and screen them with a test.** Janus will search in Singapore for a technical writer whose mandatory language requirement is Mandarin proficiency, and will judge candidates by sending them a written test before hiring. Not fully settled: bonaventure framed it as putting a pin in it and seeing what comes up, and no recruiting owner was named. See [[recruit-mandarin-proficient-technical-writer-in-singapore]].
- **Rosa's office monitors and QAs the transition, it does not produce the documentation.** The transition office does not do the drafting and translation work itself; AI, Persagy and the four seconded staff do it, and Rosa's office monitors milestones, checks quality and identifies the gaps that drive hiring. See [[rosa-office-does-qa-not-documentation-production]].
- **Persagy staff get no access to Janus infrastructure, enforced by contract.** The Persagy development team will not touch Janus infrastructure in any way: no Slack, no Janus email, no systems access. The relationship is treated as a pure outsourced service and the restriction is written into the contract. See [[persagy-staff-get-no-janus-infrastructure-access]].
- **No code handover starts before an agreed feature freeze.** Code documentation and transfer only begin once a stable, feature-frozen version exists and the freeze has been agreed between the Janus CTO and Dr. Jiang; only the product introduction material is translated before that point. Not fully settled: the Janus CTO who has to agree the freeze is not yet on site, so the gate has no counterparty today. See [[no-code-handover-before-an-agreed-feature-freeze]].
- **Move the source code offline from Tencent Cloud to AWS on a physical drive.** The Persagy repositories will be downloaded from Tencent Cloud onto a drive that Rosa carries to the UAE, where the maintenance engineer uploads them into AWS and the Janus Git platform. Not fully settled: it depends on the AWS-familiar maintenance engineer whose start date is still unconfirmed. See [[transfer-source-code-offline-from-tencent-cloud-to-aws]].
- **Standardise the whole company on one Git platform for source control.** Janus will require everyone to use a single Git platform as the source code repository, and the transferred Persagy code goes into it. Not fully settled: the transcript is ambiguous about whether the platform is GitLab or GitHub: Rosa asked about GitLab and Bonaventure then referred to GitHub. See [[standardise-on-one-git-platform-for-everyone]].
- **Deliver the current key accounts the legacy way while the AI-native process is built.** Keppel and the other existing key accounts are delivered using the existing legacy process now; the AI-native process and tooling are fine-tuned afterwards rather than being imposed on live accounts. See [[deliver-current-key-accounts-the-legacy-way]].
- **Set up the Singapore entity now as the contracting and hiring hub.** Bonaventure will incorporate the Singapore company immediately so Janus can onboard clients, sign contracts and hire from Singapore, and Singapore becomes the bridge between Persagy and Janus. See [[set-up-the-singapore-entity-as-the-contracting-hub]].
- **Slack is the company's go-to platform for everything.** Slack becomes the default channel for all Janus communication, with channels used to scale onboarding, and Janus will bring in someone with Slack expertise to set it up properly. Not fully settled: the companion project-management tool is explicitly unresolved, and no owner was named for the Slack expertise hire. See [[slack-is-the-company-wide-communication-platform]].
- **Janus covers housing, meals, per diems and flights for the inbound Persagy staff.** Janus will put the incoming Persagy staff in hotel accommodation, arrange catered breakfast, lunch and dinner, pay per diems, cover return air tickets including extra Chinese New Year travel, and cover housing; this is agreed with Dr. Jiang. See [[janus-covers-living-costs-for-inbound-persagy-staff]].

## This week

- [ ] **Negotiate joint R&D payment terms and a six-month deferral with Dr. Jiang.** The first cash call has to be manageable from a cash flow perspective, and deferring six months buys time to reassess how much Janus can afford once the C-suite and revenue are in place. Owner: [[bonaventure-wong|Bonaventure Wong]].
- [ ] **Incorporate the Singapore entity for onboarding, contracts and hiring.** Two investors sourced through Joyce are interested and Bonaventure plans to close them at the end of January, which needs an entity to contract through; Singapore is also the hiring base for the technical writer and the local doubles. Owner: [[bonaventure-wong|Bonaventure Wong]].
- [ ] **Define the technical spec and JD for the local digital twin delivery double.** The Persagy seniors will only come on a short rotation, so Janus needs a permanent local counterpart in place to absorb the knowledge before they leave. Owner: [[bonaventure-wong|Bonaventure Wong]] (not certain).
- **Open the Singapore technical writer search.** Find a candidate with mandatory Mandarin proficiency and screen them with a written test before any offer; no recruiting owner was named in the meeting. Owner: the team.
- **Hong Kong Airport Authority meeting.** Rosa covers the online session for now, pending a decision on whether Janus wants the Hong Kong market at all. Owner: [[rosa-wu|Rosa Wu]].
- **Device and endpoint security for the inbound team.** Decide what hardware and security setup the seconded staff use, given there is no permanent office. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Bring in Slack expertise.** Find someone who can set up the channel structure so onboarding and communication scale as headcount grows. Owner: the team.
- Chase Persagy's own transition timeline, since the Janus milestone baseline cannot be built until it arrives. Owner: [[rosa-wu|Rosa Wu]].

## Longer horizon

- [ ] **Travel to Singapore end of January to close the two interested investors.** The investors are already interested and are waiting on a number; closing them funds the Singapore entity, the joint R&D commitment and the Dubai build-out. Owner: [[bonaventure-wong|Bonaventure Wong]]. Due Sat 31 Jan.
- **Three-phase Persagy handover.** Joint R&D to a stable version, then technical handover, then fully independent Janus operation, over eighteen months funded at roughly USD 1m. Owner: [[rosa-wu|Rosa Wu]]. Horizon: year.
- **Phased platform handover by product line.** The building digital twin platform freezes 30 June for a 1 July transition, the traditional software reaches a stable version at year end, and the AI-native products transition only after the CTO is on site. Owner: [[rosa-wu|Rosa Wu]]. Horizon: year.
- **AI-native operating model.** A benchmark of USD 10m of revenue per person, with AI deployed wherever headcount would otherwise grow. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Customer-built interfaces in real time.** A customer-level user interface written in Python that, on approval, automatically updates the client's platform, led by the AI product line. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Commercial model shift.** The USD 10,000 to 15,000 monthly connection fee is the cost-recovery floor, with the destination a share of the client's management fees earned through AI-driven efficiency and margin gains. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Acquire Persagy and IPO.** Janus expects to acquire Persagy and list well before a twenty-year horizon, which is why it will share tooling and advice with them. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **Three-tier geographic redundancy.** A Dubai team of around sixteen inside a global team of about thirty, a Singapore entity as the contracting and bridging hub, and a mirror team positioned to move into Europe. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **ISO and AI governance under Michael's office.** ISO process work is being combined with AI governance and security to prepare Janus for EU regulatory scrutiny. Owner: [[michael-bruck|Michael Bruck]]. Horizon: quarter.
- **Training as the scaling mechanism.** Build product domain expertise through formal training so Janus can place a trained product owner in every market with built-in redundancy. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: year.
- **C-suite build-out.** The CFO is the earliest arrival, in February or March, with Bonaventure personally covering every function until then. Owner: [[bonaventure-wong|Bonaventure Wong]]. Horizon: quarter.
- **Field-first engineering tooling.** Engineers in the field should capture data through the phone, camera and GPS on devices they already carry, rather than through bespoke hardware.

## Context

- **Technical team transfer.** The four Persagy delivery staff go through Janus HR interviews and sit on the Janus budget; the two senior digital-twin engineers are still unresolved, with a one-month rotation proposed to Dr. Jiang.
- **Joint R&D funding.** Bonaventure accepted the roughly USD 1m, 18-month structure in principle and will negotiate a cost breakdown, monthly payments and a possible six-month deferral directly with Dr. Jiang.
- **Documentation and translation.** Persagy and AI produce the first draft, Rosa's office only does QA, and a Mandarin-proficient technical writer will be recruited in Singapore and screened with a written test.
- **Code handover.** The digital twin platform freezes 30 June for a 1 July transition; the code moves offline from Tencent Cloud to AWS on a drive Rosa carries, after AI cleans the Chinese comments.
- **AI-native terminology.** Bonaventure rejected 'AI-native product' as a product category, recast it as internal infrastructure plus productivity, and deferred the split rather than resolving it.
- **Markets.** Singapore is the priority and the entity is being set up now; Hong Kong stays undecided, with Dnata and Dubai preferred over the Hong Kong Airport Authority approach.
- **Keppel data lost in the AWS upload.** Because AWS and Tencent Cloud settings differ, the engineer configured the AWS side wrongly and a period of Keppel data was lost. (Rosa Wu)
- **Mainland Chinese terminology defeats plain translation.** Euclid found platform text that even a Chinese reader from outside the mainland could not understand. (Euclid Wong)
- **Chinese content in the code base is only metadata.** Comments, descriptions and owner fields are in Chinese while filenames and code are English. (Rosa Wu)
- **The Chengdu ten never come to Dubai.** The joint R&D developers stay in China for the full eighteen months, and only the delivery and training cohort travels. (Rosa Wu)
- **Persagy covers bugs and features until year end.** The current projects stay supported by the Persagy team at no cost beyond the ten funded people. (Rosa Wu, not certain)
- **Dubai headcount shape.** Rosa expects around eight Persagy people in Dubai, at least four, plus a mirror team of eight, inside a global team of about thirty. (Rosa Wu, not certain)
- **The delivery four can already cover three markets.** They hold solution architect, project manager, consultant and product manager roles, speak fluent English, and one holds a Singapore employment pass. (Rosa Wu)
- **The scarce digital twin skill is labelling, not modelling.** Modelling is outsourced, so Janus needs a manager of outsourced modelling rather than modellers. (Bonaventure Wong)
- **IoT engineers are not the bottleneck.** They are easy to hire in the UAE and Singapore, and the only training need is connecting them to the Janus platform. (Rosa Wu)
- **Dr. Jiang will not name the Chengdu ten.** He has committed the headcount from this month but cannot provide a name list. (Rosa Wu)
- **Connection fee as the revenue floor.** USD 10,000 to 15,000 per month gives a client access to all Janus models and features and is treated as cost recovery. (Bonaventure Wong, not certain)
- **Persagy's commercial model is outcome-based.** Less profit share on IoT installation, more on measured efficiency and margin improvement for the client. (Bonaventure Wong, not certain)
- **Is 'AI-native product' a real product category, or a property of how the company operates?**
  - Rosa Wu: Presented Dr. Jiang's three-way split in which AI-native products are a distinct product line alongside the digital twin platform and the traditional software, built by a group that creates in a different way but also uses AI. (23:42, 27:01)
  - Bonaventure Wong: Argued there is no such thing as an AI-native product: Janus is an AI-native company, the so-called AI-native product is really internal infrastructure extended outward, and the foundational non-AI skills still have to be there. Analogy: a car is not an AI product but will be AI-fied; you still need an engine. (24:31, 25:48, 27:28)
  - Not settled: Bonaventure rejected the category framing and recast AI-native as internal infrastructure plus productivity, but explicitly deferred the split: 'we'll figure this out... this one is going to be later on'. Depends on the CTO being on site and on clarity about where the AI model layer sits.
- **Does Janus need to hire a technical writer, or is AI translation plus the seconded Persagy staff enough?**
  - Rosa Wu: Argued AI can do most of the writing because writing is not the hard part; understanding the process, objectives and validation requirements is, and the four seconded staff already have that understanding and can validate the translation. (11:44, 14:31)
  - Euclid Wong: Argued a technical writer is necessary beyond translation, because the ISO compliance policies on two projects need rewriting by someone who understands the jargon, and because mainland Chinese terminology needs a verifying conduit. (13:02, 15:10)
  - Bonaventure Wong: Agreed a technical writer is needed because the internal first draft has to be converted into externally publishable material, and resolved it by sourcing a Mandarin-proficient writer in Singapore and testing them before hiring. (14:51, 15:36)
  - Agreed: Recruit one. Janus will search in Singapore for a technical writer with Mandarin proficiency and screen candidates with a written test; Persagy and AI still do the first draft.
- **Does the AI product owner role require deep platform knowledge, or mainly AI fluency?**
  - Euclid Wong: Observed that the Persagy AI product owner clearly holds a lot of platform knowledge and that the role is not simply writing prompts. (49:24)
  - Rosa Wu: Agreed he is familiar with the platform but argued the knowledge is not hard to learn for someone who already thinks in AI terms. (49:40)
  - Bonaventure Wong: Insisted the product owner must be experienced in the product inside out before being allowed to lean on AI, because Janus has no time for people to learn the product on the job; AI multiplies existing domain expertise rather than replacing it. (50:00, 51:07)
  - Agreed: Deep product knowledge is mandatory. Bonaventure set the rule that a product owner must know the product inside out and use AI for the grunt work, and that training is the mechanism to scale that domain expertise.
- **Should Janus pursue the Hong Kong market and the Airport Authority approach?**
  - Euclid Wong: Raised the Hong Kong airports and aviation opportunity, noting the Airport Authority has asked for a meeting, understood to be online. (55:03, 55:12)
  - Rosa Wu: Can support the meeting now, but wants a decision on whether Janus wants the Hong Kong market, because otherwise it has to be handed to someone else. (55:31)
  - Bonaventure Wong: Sees Hong Kong mainly as a market where an investor could be brought on board, questions what key accounts it offers, and prefers Dnata and Dubai because that covers 143 airports against Hong Kong's one. (55:48, 56:26)
  - Not settled: Rosa will cover the online meeting for now; Bonaventure wants to know what key accounts Hong Kong would bring and prefers focusing on Dnata and Dubai. Depends on whether an investor or key account can be attached to Hong Kong.
- **Blocked.** Dr. Jiang has not decided which two senior digital twin delivery engineers Janus gets, and the candidates are still undecided about moving to Dubai permanently. Blocks [[p-to-j-transition]]. Owner: [[rosa-wu|Rosa Wu]].
- **Blocked: Janus cannot build its own transition timeline until Persagy confirms theirs.** Blocks [[p-to-j-transition]]. Owner: [[rosa-wu|Rosa Wu]].
- **Blocked: The code upload to AWS and Git is waiting on the maintenance engineer's start date being confirmed.** Blocks [[p-to-j-transition]]. Owner: [[rosa-wu|Rosa Wu]].
- **Blocked: The patent and software copyright filings cannot proceed until a lawyer is engaged.** Blocks [[p-to-j-transition]]. Owner: [[rosa-wu|Rosa Wu]].
- **Blocked.** The feature freeze agreement and the AI-native product transition cannot start until the Janus CTO is on site. Blocks [[p-to-j-transition]]. Owner: [[bonaventure-wong|Bonaventure Wong]].
- **Blocked.** Pricing model work is deferred until the CFO arrives in February or March, and Bonaventure is personally covering every C-suite function until then. Blocks [[bonaventure-wong]]. Owner: [[bonaventure-wong|Bonaventure Wong]].

## Open questions

- Does Janus want to enter the Hong Kong market, and if not, who takes over the Hong Kong Airport Authority relationship? (Rosa Wu)
- Should Janus charge clients per feature used, or take a share of the client's management fees based on measured efficiency and margin gains? (Bonaventure Wong)
- Where does the AI model layer sit in the three-way platform handover split between the digital twin platform, the traditional software and the AI-native products? (Bonaventure Wong)
- What device and endpoint security setup should the seconded Persagy team use in Dubai, given there is no permanent office? (Bonaventure Wong)
- Should the Persagy patent and software copyright be filed in the UAE or in the United States? (Rosa Wu)
- Which project management tool will Janus standardise on alongside Slack? (Bonaventure Wong)
- Can the eighteen-month joint R&D term with Persagy be shortened, and would that reduce the roughly USD 1m cost? (Bonaventure Wong)

## External / other-department follow-ups

- [ ] **Send the four Persagy delivery candidates' CVs to Janus HR.** These four are full-time Janus hires on Janus visas and budget, not secondees, so the CEO wants the normal hiring control applied before he approves the cost. Owner: [[rosa-wu|Rosa Wu]].
- [ ] **Put the one-month senior engineer rotation proposal to Dr. Jiang.** Dr. Jiang has not decided which engineers Janus gets and the candidates are reluctant to move to Dubai permanently; a short rotation lowers the commitment enough for him to release the strongest people. Owner: [[rosa-wu|Rosa Wu]].
- [ ] **Get a cost breakdown of the USD 1m joint R&D budget from Dr. Jiang.** Bonaventure cannot budget a large multi-year commitment from a single headline figure, and the opex versus capex split changes how it is funded and accounted for. Owner: [[rosa-wu|Rosa Wu]].
- [ ] **Confirm the Dubai-bound Persagy headcount and arrival dates.** Bonaventure is booking office space, hotel accommodation, catering and flights against this number, and the working assumption of eight in Dubai, at least four, plus a mirror team of eight is not yet confirmed. Owner: [[rosa-wu|Rosa Wu]].
- [ ] **Build the Janus transition timeline to audit Persagy milestones.** Janus is committing roughly USD 1m against Persagy's delivery and is making schedule promises to its own customers, so it needs its own milestone baseline rather than accepting Persagy's. Owner: [[rosa-wu|Rosa Wu]].
- [ ] **Confirm the AWS maintenance engineer's start date and create the code repository.** The whole offline code transfer route stalls at the upload step until someone with AWS experience is in place to create the repository and receive the drive. Owner: [[rosa-wu|Rosa Wu]] (not certain).
- [ ] **Clean Chinese-language content from the Persagy code base and verify code integrity.** Janus has to be able to verify there is no hacked or unlicensed code and no unexplained Chinese software in the base it is taking over, and an English-readable base is a precondition for the handover being usable. Owner: [[rosa-wu|Rosa Wu]] (not certain).
- [ ] **Engage a lawyer to file the patent and software copyright in the UAE or the US.** The IP sits behind the platform Janus is taking over and behind the ISO work; Rosa flagged it as urgent alongside the infrastructure issue. Owner: [[rosa-wu|Rosa Wu]] (not certain).

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01KE64WMK83MJZK8GMTDAYVDBQ).

## Related

- Project: [[p-to-j-transition]] — primary subject of the meeting
- Project: [[keppel-poc]] — the delivery four are staffed on it and it suffered the AWS data loss
- Project: [[singapore-entity-setup]] — Bonaventure is incorporating the entity now as the contracting and hiring hub
- Project: [[iso-compliance]] — ISO policies need rewriting and are being combined with AI governance under Michael's office
- Project: [[aws-migration]] — code and telemetry are moving from Tencent Cloud to AWS
- Project: [[capital-raising]] — two Singapore investors are interested and a January closing trip is planned
- Vendor: [[persagy]] — counterparty for the whole transition, the joint R&D funding and the code handover
- Vendor: [[dnata]] — preferred aviation focus over the Hong Kong Airport Authority, covering 143 airports
- Vendor: [[keppel]] — key account to be delivered the legacy way during the transition
- Vendor: [[tencent-cloud]] — source environment for the code and telemetry being migrated
- Vendor: [[aws]] — destination environment for the platform and code base
- Vendor: [[slack]] — confirmed as the company-wide communication platform
- Person: [[dr-jiang]] — Persagy counterpart who controls the technical team release and the joint R&D cost
- Person: [[joyce-woo]] — sourced the two Singapore investors Bonaventure plans to close in January
- Person: [[michael-bruck]] — named as taking the ISO processes into his office alongside AI governance and security
- Person: [[lysander-liu]] — named among the Persagy delivery staff moving to Dubai
- Concept candidate: Ai Native Operating Model — Bonaventure defined it at length: fundamental domain skills plus AI as a multiplier, benchmarked at USD 10m revenue per head

## Tool mentions

- [[tencent-cloud]] — current host of the Persagy code repositories and telemetry, being migrated away from
- [[aws]] — destination for the code base and client telemetry, and the source of the Keppel data loss
- [[gitlab]] — raised as the Git platform for the transferred code
- [[github]] — named by Bonaventure when discussing who would handle the upload, alongside AWS
- [[slack]] — confirmed as the company-wide communication platform, and explicitly withheld from Persagy staff
