# CEO RoundTable tracker: 2 November 2026

Compounded from the 27 October RoundTable (full transcript), carried-forward items from 28 September, 5 October and 14 October, and evidence logged between 28 and 31 October.

## Where we stand

| Status | Count | What it means |
|---|---|---|
| On track | 10 | Moving, with evidence since 27 October, and the date still holds |
| At risk | 7 | Date set but evidence is thin, or a dependency is slipping |
| Off track | 4 | Date already missed, or no owner on a critical item |
| No date | 6 | Agreed but no target date, so it can't be tracked |

Three things to settle at today's RoundTable

- Commercial is the critical path. POCs-to-contracts in Q1 2027 needs signed POCs this quarter, and there are still none live. Certification, BIM and deployment are all paced to POCs that haven't started.
- Certification ready by end of January is the right target, but it rests on one producer (Emma) for 72-80 modules. Lock the review support and a module-by-module schedule today.
- Four items have no owner: AWS cost monitoring, BIM data-ingestion requirements, country data-sovereignty rules, and Singapore/London POC preparation. Assign them in the room.

---

## 1. Certification

| # | Commitment | Owner | Target | Status | Evidence since 27 Oct |
|---|---|---|---|---|---|
| 1.1 | DS004 trial module live for internal trial users | Emma / DXB office | Week of 2 Nov | On track | 28 Oct: trial "nearing completion", internal volunteers lined up. No release note found in Slack yet. |
| 1.2 | All three tracks (DE, PM, SDC) usable for POC teams | Emma | 31 Jan 2027 | At risk | 28 Oct: end of January confirmed as target. Six DE pilot blueprints started. No module-level schedule yet; around 80 modules with one producer. |
| 1.3 | Clean representative module to measure production time | Emma | Not set | No date | 28 Oct action. This data is what lets you set the deadlines you asked for on 27 Oct. |
| 1.4 | Emma self-serving production (handover from Michael and Jehad) | Michael B / Jehad / Emma | After DS004 and pilot | On track | 28 Oct: handover of tools started. Path agreed: they fly, then co-pilot, then Emma solo. No calendar date. |
| 1.5 | Review support so Emma isn't the bottleneck (PJ team technical review; Chen How and Kelvin as learners) | Bon / Emma | Not set | At risk | 28 Oct: identified as needed; PJ team meeting pending. |
| 1.6 | PJ team support handed back so they can move to Singapore POCs | Bon | Mid-November | At risk | Depends on Singapore POCs starting, which hasn't happened. |
| 1.7 | New joiners do UAT as onboarding: SDC (Chen How) 9 Nov, PM first week of January | Emma / Theresa | 9 Nov / Jan 2027 | On track | Start dates confirmed on 27 Oct. |
| 1.8 | Certification portability (engineer records moving across markets) | Jon | Not set | No date | 27 Oct: no design yet. Bon framed it as the "Uber for engineers" end game, to be built into the architecture now. |

Date drift: the monday.com objective "Delivery-role learning tracks complete" was due 30 September 2026 and is marked At risk. The working target is now 31 January 2027, a slip of four months.

---

## 2. BIM

| # | Commitment | Owner | Target | Status | Evidence since 27 Oct |
|---|---|---|---|---|---|
| 2.1 | BIM MVP: reproduce today's manual digital twin from blueprints with AI and export into DTX (MEOS) | Steve | 30 Nov 2026 | On track | 27 Oct: aiming for a first rough Rixos twin from DWG files "this week". 29 Oct: rough platform video. 30 Oct: test tower built from his own DWGs; BIM development session held. DTX export not yet shown. |
| 2.2 | Keep scope to the MVP (no LLM-as-BIM or camera capture yet) | Bon | Ongoing | At risk | 27 Oct: you redirected Steve twice. 28 Oct: "closer management to reduce distraction" agreed. 28 Oct Slack: reality-capture links shared. |
| 2.3 | Capacity for 1,000 BIMs a month | Not set | 3-6 months (from 27 Oct) | No date | Depends on 2.1. Both own-build and outsourced routes are open. |
| 2.4 | Define BIM data-ingestion requirements | Unassigned | Not set | Off track | Raised 27 Oct with no owner. Needed before scaling. |
| 2.5 | Hire a BIM modeller | Bon / Mike L | Not set | On track | 27 Oct: screening interviews held. Search continues. |

---

## 3. Platform, infrastructure and Prime Radiant

| # | Commitment | Owner | Target | Status | Evidence since 27 Oct |
|---|---|---|---|---|---|
| 3.1 | Country-by-country deployment roadmap shared | Jon | Week of 27 Oct | At risk | 27 Oct: "drafted, to be shared this week". 28 Oct CTO update: deployment automation to execute "next week". No circulation found in Slack. |
| 3.2 | Source code and IP moved to Janus Digital | Jon | Week of 2 Nov | On track | 28 Oct CTO update: targeted for this week. Percloud transfer under way since 19 Oct. |
| 3.3 | Technical and security pack | Jon | Before JLL call, 2 Nov 18:00 | At risk | 28 Oct action. Your 25 Oct email to JLL said it was "ready". Check it exists before the call. |
| 3.4 | Monitor AWS usage and cost of the autopilot/chatbot trial | Unassigned | Not set | Off track | 27 Oct: trial running internally, cost impact unknown, no owner. |
| 3.5 | Prime Radiant cloud: validate architecture, test latency | Jon / Michael B / Nas | Not set | On track | 28 Oct CTO update and Always-On Agents session. Architecture review assigned. |
| 3.6 | User instrumentation proposal (track how people use the platform) | Michael B, with Rosa and Jon | Not set | No date | 27 Oct: taken offline. You asked for tools, resources and cost as a proposal. |
| 3.7 | Decouple the "context" layer (Prime Radiant asset scope) | Bon / Michael B / Rosa / Jon | Not set | No date | 27 Oct: to be built into the architecture quietly, with no contractual exposure yet. |
| 3.8 | Full technology autonomy from the sister company | Jon / Euclid | March 2027 | On track | Set 14 Oct. Percloud and source-code transfers are the visible steps. |

---

## 4. Commercial and POCs

| # | Commitment | Owner | Target | Status | Evidence since 27 Oct |
|---|---|---|---|---|---|
| 4.1 | POCs converted into contracts | Bon | Q1 2027 | At risk | Cap of 10 POCs agreed 27 Oct. No live POCs as of 26 Oct. |
| 4.2 | Several funded Singapore POCs | Bon / Joyce | 31 Dec 2026 | Off track | Target moved three times (see drift below). 26 Oct: none in place. Keppel still blocked on commercial and legal terms. |
| 4.3 | JLL / P&G: two POCs (Singapore innovation centre, London corporate office) | Bon / Rosa | Call 2 Nov 18:00 | On track | 25 Oct pilot pack sent. 26 Oct forwarded to James Fitchett. 27 Oct video call agreed. |
| 4.4 | Resorts World Sentosa CEO meeting | Joyce | 10 Nov | On track | Confirmed at the 27 Oct RoundTable. |
| 4.5 | Prepare Singapore and London POCs | Unassigned | Not set | Off track | 27 Oct action with no owner. |
| 4.6 | Keppel POC | Bon / Joyce | Not set | No date | NDA signed mid-September. 5 Oct: NDA review on 8 Oct. 26 Oct: blocked on commercial and legal terms. |

Date drift on Singapore POCs:
- 7 Sep: POC launch in October.
- 5 Oct: 4-5 POCs, consolidated into about one month.
- 14 Oct: November-December. One summary of the same meeting said "pushed to 2027".
- 26 Oct: "several by year-end".

---

## 5. Decisions on record (no action, for reference)

- 27 Oct: POCs capped at 10. Initial deployments are high-touch from Janus before certified client teams take over.
- 27 Oct: BIM priority is to reproduce what we already do manually, faster. New capabilities only when a client need drives them.
- 27 Oct: certification is free for POC engineers during the POC, and is the stickiness play ("certification begins the journey").
- 14 Oct: UAE office kept through the lease end in February 2028. Thailand is a contingency, not a mandatory move. Europe narrowed to three markets.

---

## Talking points for today's RoundTable (14:00)

- Ask Emma for a module-by-module schedule to 31 January, with named reviewers. Confirm DS004 is live this week.
- Ask Steve for a dated DTX export demo before 30 November, and keep him on the MVP.
- Ask Jon to circulate the deployment roadmap and the security pack today. Confirm the IP transfer this week.
- Assign owners for AWS monitoring, BIM ingestion requirements, data-sovereignty rules and POC preparation.
- Commercial: what has to be true for the first signed Singapore POC by 31 December, and who owns each step.

Source notes: Fireflies (27 Oct full transcript, read in full; 28 Sep, 5 Oct and 14 Oct summaries; 28 Oct Certification, CTO update and P to J summaries), Slack (#pj-platform-design, Steve's DMs, #hr-ceo), monday.com (Training & Certification objectives board). The 27 Oct recording used a shared Dubai-office microphone, so most speaker labels read "DXB Office". Owners are taken from content and follow-up meetings, and are unconfirmed where the transcript alone is the source. There was no 12 Oct summary.
