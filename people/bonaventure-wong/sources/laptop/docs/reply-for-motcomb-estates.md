---
type: source
source_type: laptop
title: Reply for Motcomb Estates
slug: reply-for-motcomb-estates
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: 'C:\Users\bonav\Downloads\Janus Slack Download\Reply for Motcomb Estates.docx'
original_size: 6536990
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: '2026-06-08T20:50:31Z'
media_count: 4
media_dir: 'people\bonaventure-wong\sources\laptop\docs\_media\reply-for-motcomb-estates'
language: en
related: [vault-maintenance-review]
---
# Reply for Motcomb Estates

_Extracted from `Downloads/Janus Slack Download/Reply for Motcomb Estates.docx` on 2026-06-08._

**1. How does the "Intervention" differ from traditional BMS control?**



Your reading is partially correct, but there is a fundamental difference

in **depth and logic**. Janus does not only read from, or write to, the

BMS. It reads from a much broader data envelope:



- BMS sensor and setpoint data



- Sub-meter and IoT data installed during integration (where the BMS is

  blind to a critical plant item)



- Occupancy data (access control, booking systems, sometimes Wi-Fi

  association counts)



- Weather feed and short-horizon weather forecast



- Indoor environmental data (CO₂, RH, temperature) at the zone level



- Energy meter and tariff data, including time-of-use signals



Traditional BMS uses **PID (Proportional-Integral-Derivative)**

feedback—a reactive loop that adjusts locally to maintain a setpoint.

**Janus is proactive and systemic.**



- **Building the Ontology:** We create a **Knowledge Graph** (Digital

  Twin) not for visual appeal, but as a machine-readable map. A single

  AHU is no longer just a data point; it is linked to

  upstream/downstream equipment, rated parameters, power supply, and

  occupancy sensors.



<img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\reply-for-motcomb-estates/media/image1.png"

style="width:6.5in;height:3.34971in" />



- **Predictive Strategy vs. Reactive Loop:** Janus runs a predictive,

  multi-objective optimisation across the whole plant. Before making a

  decision, it forecasts the next 4–24 hours of load, simulates dozens

  of candidate operating strategies, and scores them against your chosen

  objective (e.g., lowest energy optimization). The winning strategy is

  pushed to the BMS as setpoints and schedules.



<img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\reply-for-motcomb-estates/media/image4.png"

style="width:6.5in;height:3.38889in" />



- **The Difference:** While a BMS manages a single "cell," Janus manages

  the "entire organism" by correlating cross-domain data that a BMS

  simply cannot see.



<img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\reply-for-motcomb-estates/media/image2.png"

style="width:6.5in;height:3.63889in" />



**2. On Age Limitations and "No-BMS" Scenarios**



You raised three distinct cases; let me take each in turn.



- **No BMS at all.** Janus cannot operate without a digital interface to

  the plant. If a building is fully manual or pneumatic, we would need

  to install a basic digital control layer first.



- **20–30 year old systems, Hardware Obsolescence:** You are absolutely

  right. If a chiller or boiler is at the end of its physical life,

  digital optimization cannot replace a much-needed hardware upgrade.

  Our system makes a system run more intelligently; it cannot make a

  "broken" machine perform like new. We help you get the best possible

  version of your current hardware's performance. But if your system is

  under 20 years, still running smoothly, this is where Janus often

  delivers its strongest results, because older systems carry the most

  embedded inefficiency.



- **Modern, already-efficient systems.** Savings are smaller in

  percentage terms (typically 10–15% rather than 25–35%). However, they

  remain meaningful because most "modern" buildings still operate

  sub-optimally. The equipment is efficient, but the operational logic

  running it is not. New-build savings come from optimisation and demand

  prediction rather than equipment-efficiency uplift.



**3. How easy is Janus to remove?**



A legitimate question, and one we treat directly. Janus is a software

overlay. The IoT sensors and gateways we install are physical assets

that can be removed. The BMS reverts to its native control logic. If

Janus is disconnected, we do not modify or replace the underlying BMS

programming; we sit above it. The Digital Twin, the Asset Audit

deliverable, and all operational data remain the client's property and

are exportable in standard formats. There is no proprietary lock-in

beyond the value being generated; if Janus stops earning its share of

savings, the contract and the system come out cleanly.



<img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\reply-for-motcomb-estates/media/image3.png"

style="width:6.5in;height:3.66667in" />



Your original system is on the left, connected to Janus. After removing

all the Janus products (including Cloud service and edge server), the

original systems will remain the same as before.



**4. The PhD analogy, the code, and the China origins**



A fair and important question, and I will answer it directly.



Janus Digital Global FZE acquired the foundational platform, codebase,

and intellectual property from Persagy Technology, our predecessor

company in China. The underlying AI architecture and the trained model

are the product of 15+ years of R&D conducted there, including training

on a dataset of 10,000+ buildings, which is the largest commercial

buildings dataset of its kind globally, and is the reason the platform

performs as well as it does on cold-start deployments.



What Janus Digital Global owns now is the international IP, the platform

itself, and the right to develop and deploy it independently worldwide.

We are not licensing from a Chinese entity; we are the international

platform owner.



The analogy was meant to convey that the trained intelligence, the

equivalent of the student's accumulated knowledge, travels with the

platform. At the same time, the deployment is entirely local: UK/EU

servers, UK data residency, UK engineering team, UK contracting entity.

The codebase itself is a vehicle for that intelligence; the genuinely

valuable asset is the trained model, which is portable. New code is

being written continuously as we extend the platform to meet European

market requirements. Still, the core intelligence layer is an

inheritance from 15 years of R&D, and that is a feature, not something

to apologise for. No competitor in our segment has anything close to

that depth of training data.

## Review status
This page is awaiting stronger evidence or a human answer before it can be linked to a more specific page.
Review ticket: `review/orphans/people-bonaventure-wong-sources-laptop-docs-reply-for-motcomb-estates.md`

Answer is required:
