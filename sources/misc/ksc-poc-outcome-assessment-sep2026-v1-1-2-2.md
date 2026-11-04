---
type: source
source_type: pdf
slug: ksc-poc-outcome-assessment-sep2026-v1-1-2-2
title: "ksc-poc-outcome-assessment-sep2026-v1-1-2"
created: 2026-09-25
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: sources/articles/ksc-poc-outcome-assessment-sep2026-v1-1-2.pdf
original_size: 383821
derived: true
derived_from: sources/articles/ksc-poc-outcome-assessment-sep2026-v1-1-2.pdf
source_sha256: aac2fd0d80214294bbcc2cc18d01bec459dc0fe5c34f1f47ea4394cb43c5b912
extracted_with: pdftotext
extracted_by: guard-binaries
---

# ksc-poc-outcome-assessment-sep2026-v1-1-2

KEP P EL S O UT H CENT RAL � P O C O UT CO ME AS S ES S MENT � S EP T EMBER 2 02 6
What the platform is worth to KSC, in dollars
Quantified outcomes of the proof of concept, January to May 2026
Draft for discussion with Keppel. Measured PoC quantities are kept apart from modelled values: every line says whether it is metered, annualised, estimated or modelled, and every assumption is shown so it can be replaced with Keppel's own numbers. Base case throughout; the full report carries low and high.

� Janus Digital Singapore Pte. Ltd, 2026

01

CO NCLUSIO N
S$88k a year evidenced today, plus S$288k of modelled year-5 risk value
Labour and energy are observed at roughly 30% occupancy with the platform in advisory mode. Loss avoided is a separate expected-value model on selected fault classes, projected to a year-5 plant at 80% occupancy. The second stage adds what the same system is estimated to deliver at 80% occupancy with the control module live.

EVID ENCED AT T HE CURRENT S T AG E
S$88k
S$11.2k of electricity at the annualised submetered run-rate, the only direct cash-cost reduction, plus S$76.7k of technician capacity released (about 3,100 hours a year). The team stays the same size, so the labour line is capacity value, not cash saved.

MO D E LLE D YE AR -5 R IS K VALUE
S$288k
Expected loss exposure addressed: 450 faults in selected classes, from the 2,858 logged in 2026 to date, priced at what each would cost if it escalated unseen. Rests on assumed escalation probabilities, costs, 8% a year ageing and 80% occupancy. S$188k on a year-1 basis; sensitivity S$110k to S$432k.

MO D E LLE D AT 8 0 % O C C UP AN C Y, CO NT RO L LIVE
S$437k
Adds S$60.8k of energy: a diagnosed AHU weekend schedule change (S$10.3k) and Janus Digital estimates for closed-loop chiller MPC, AHU and VAV optimisation and occupancy scaling (S$50.5k). There is no whole-building control data yet; the A/B test in the extension period replaces the estimates.

� Janus Digital Singapore Pte. Ltd, 2026

02

CO NCLUSIO N

Three kinds of money, two stages

Every dollar sits in exactly one cell. Rows are how a building owner books value; the basis column says how firm each number is. Base case, S$ per year.

KIND O F MO NEY
A. Labour efficiency: about 3,100 hours a year released for analysis and prevention
B. Energy cost reduced, at KSC's Sep 2025 invoiced S$0.1722 per kWh
Evidenced operat ional value (A + B)
C. Loss avoided: expected cost of failures in selected fault classes, year-5 basis (aged plant, 80% occupancy)
T ot al, including modelled value
One-off: modelled risk exposure reduced by three site-data errors corrected

BAS IS Capacity released, not cash; two inputs assu m ed Cash; annualised metered run-rate (stage two mostly estimated)
Modelled expected value
M o d elled

CU RRENT S T AG E 76,700
11,200
87 ,900 288,000
37 5,900 17,700

AD D ED AT 80% O C C U P AN C Y, U N D E R
CO NT RO L not counted
60,800
6 0 ,8 0 0 �
6 0 ,80 0

AN N U AL AT 80% , UNDER CO NT RO L
76,700
72,000
14 8,7 00 288,000
4 36,7 00

Only the energy line is cash. Of the S$60,800 added, S$10,300 is a diagnosed AHU schedule change awaiting action and S$50,500 is estimated closed-loop optimisation of plant and terminals plus schedule savings scaling with occupied floors. Loss avoided is shown once, on its year-5 basis; the year-1 figure is S$188k. Labour is valued at what the hours cost; the team stays the same size.

� Janus Digital Singapore Pte. Ltd, 2026

03

CO NCLUSIO N
What the PoC observed, before any dollar was attached
Observed at KSC during the live test run, January to May 2026, in Janus Digital PoC records; subject to validation against Keppel source systems.

FAULT D ET ECT IO N
3,839 to 179
alarms a month, January to May, after rule tuning and de-noising; 91% of what remains auto-clears on recovery. A before-and-after observation, not a controlled comparison.
Under 5 min
from alarm to work order, down from 1 to 3 hours; root cause ranked in under 60 seconds.

ENERG Y
5,400 kWh
a month saved by re-scheduling MV fans (4,500) and ten AHUs (900), on sub-meters; a further 60,000 kWh a year diagnosed.
96.8 vs 115
kWh/m��yr adjusted EUI (Janus Digital calculation, cross-checked with utility bills within 5%) against BCA's Super Low Energy threshold for large offices.

O P ERAT IO NS AND D AT A
42 + 86
daily inspection and periodic maintenance items in the app; completion 90% and rising to 100%; 31,722+ logged actions.
3 errors
in the building's own documents caught by cross-referencing five data sources: a power label, an AHU nameplate, a pump manual.

� Janus Digital Singapore Pte. Ltd, 2026

04

Appendices
Working detail for the technical teams: how each number was built, and what would confirm it

� Janus Digital Singapore Pte. Ltd, 2026

05

AP P END IX � T HINKING P RO CES S
From five data sources to three kinds of money
One unified data layer feeds every capability; each capability is credited once, and each dollar is booked once. The fan energy the fault-detection layer found is attributed here and counted under B, not twice.

5 data so urce s
BMS � meters � IoT asset ledger � documents

Onto lo gy and kno wle dge graph
every source cross-referenced

FDD diagno sis, auto wo rk o rde r
Bayesian fault tree, ranked causes
Alarm de -no ising
rule tuning, auto-withdrawal, suppression
Ene rgy ano maly de te ctio n
energy model, off-schedule running
MPC age nt (adviso ry)
chiller and terminal strategies, benchmark
Wo rk-o rde r e ngine and app
inspections, dispatch, self-writing reports

A � Labo ur e f f icie ncy
A1 incident response (FDD) A2 routine operations digitised A3 capacity headroom (not counted)
B � Ene rgy co st re duce d
B1 B2 B3 found by anomaly detection B4 B5 closed-loop MPC (estimates) priced at S$0.1722 per kWh
C � Lo ss avo ide d (mo de lle d)
C1 precursors caught early, year-5 basis C2 three data errors corrected

� Janus Digital Singapore Pte. Ltd, 2026

06

AP P END IX � MET HO D
Measured quantity � cited unit price, base case

T hree levels of f irmness
Current stage: quantities observed January to May 2026, valued at market rates. Energy is an annualised sub-metered run-rate; labour hours rest on two inputs still to validate. At 80% occupancy and under control: a diagnosed schedule change KSC has not yet actioned, plus estimated closed-loop MPC and occupancy scaling, to be verified by the A/B test. Loss avoided: an expected-value model with stated assumptions and a sensitivity range.
T wo things deliberately lef t out
Tenant productivity loss (a floor of 150 staff idles at roughly S$9k an hour, but that is the tenant's cost) and any Green Mark SLE rental or valuation premium, covered in the separate evidence-mapping work.

P ARAMET ER

BAS E VALU E S O U RCE

Electricity, variable cost (S$/kWh ex GST)

0.1722 Sep 2025 Keppel Electric invoice, per-kWh charges only; historical, to be refreshed with a post-April 2026 invoice

Technician cost (S$/h, fully loaded)

25 Indeed SG average S$44,874/yr (read Aug 2026); +17% employer CPF (employees aged 55 and below) and AWS; � 190 h

Engineer cost (S$/h, fully loaded)

30 Glassdoor SG S$4,509/month, loaded the same way

Building

63,000 m� GFA Derived: 6.1 GWh � 96.8 kWh/m��yr (internal, to reconcile). About 650,000 sq ft, 33 storeys (Keppel)

Grade A rent (S$/sq ft/month)

10.50

Set below published Q1 2026 figures: C&W S$10.98 (Shenton Way / Tanjong Pagar); CBRE S$12.40 (Core CBD Grade A)

Rent-equivalent value of one floor-hour (S$)

575 20,000 sq ft floor rent � 12 � (365 days � 12 h); a proxy for service value at risk

� Janus Digital Singapore Pte. Ltd, 2026

07

AP P END IX � A � LABO UR EFFICIENCY
About 3,100 hours a year move from mechanical work to judgement work
Phoning, walking rounds, watching screens and re-typing paper into Excel give way to record-keeping, trend analysis and preventive planning. KSC keeps the same team, so this is capacity released, not cash saved: valued at S$25 an hour, S$77k a year.

SO URCE
A1 Alarm handling made faster: about 2,150 alarms a year at the May run-rate (179 a month), of which half are taken as genuine faults, each two hours shorter to diagnose and close
A2 Routine operations digitised: periodic instead of continuous screen monitoring, parameter rounds, scheduling, inspection forms, reports, Excel records
A. Curre nt stage (capacity value )
A3 Capacity headroom at 80% occupancy: the tower fills without adding a technician (S$56,900 fully loaded)

HO URS PER YE AR
2,148
918
3,066 not counted

S$ PER YE AR
53,700
23,000
7 6,7 00 0

Nothing counted twice. A1 counts genuine alarms once; false and self-clearing alarms are not claimed as hours. A2 counts every routine task once. One technician rate, S$25 an hour fully loaded, is used for both.
The two inputs to validate. Half of alarms genuine, and two hours saved on each (the PoC team measured three per incident). Every extra half hour is S$13k a year; a twoweek time log by the KSC team would make both figures Keppel's own.

� Janus Digital Singapore Pte. Ltd, 2026

08

AP P END IX � B � ENERG Y CO S T
Every kWh priced at KSC's last invoiced rate: S$0.1722
The sum of the per-kWh charges on KSC's Sep 2025 Keppel Electric invoice, before GST and excluding fixed capacity charges. A historical marginal rate: that contract ended in March 2026, and a current invoice will replace it.

LI N E

S T AG E

B1 MV fan night-run and AHU schedules

Metered, annualised

B2 AHU weekend running, diagnosed, awaiting schedule change

Under control

B3 Schedule savings scaled to 80% occupancy

At 80%

B4 Chiller-plant MPC, closed loop (estimate; no Under control, A/B

whole-building control data yet)

test

B5 AHU and VAV terminal optimisation (setpoint and pressure resets): 10% of terminal load net of the AHU share of B1 to B3

Under control, estimate

B. Current st age

B. Added at 80%, under cont rol

KWH PER YE AR
64,800 60,000
32,400
200,000
60,700
64 ,800 35 3,1 0 0

S$ PER YE AR
11,200 10,300
5,600
34,400
10,500
11,2 00 6 0 ,80 0

ANNUALIS ED , FRO M S UB-MET ERS
64,800 kWh
a year, from 5,400 kWh a month on sub-meters: S$11,200 and 26 tCOe at the 0.402 kgCO/kWh grid factor, at under a third of design occupancy.
Control is the bigger lever, still an estimate. The building has not yet run under whole-building control, so no measured closed-loop saving exists; B4 and B5 are Janus Digital estimates, together about 5% of whole-building energy at 80%. The A/B test replaces them with a measured number.

� Janus Digital Singapore Pte. Ltd, 2026

09

AP P END IX � C � LO S S AVO ID ED
Loss avoided: about S$290k a year of modelled exposure by year 5
An expected-value model on selected fault classes, 450 of the 2,858 faults recorded in 2026 to date: annualised, three alarms to one incident, then frequency � P(escalates unseen) � cost. Assumed: failure rates grow ~8% a year (�1.36 by year 5); comfort exposure �2.67 at 80% occupancy. Year-1 value: S$188k.

F AU LT C LAS S (P LAT F O R M R E C O R D , 2 0 2 6 YT D ) AN D WH AT I T BECO MES IF UNSEEN

F AU LT S YT D

I N C I D E N T S / YR P (E S C . )

CO S T IF ES CALAT ED

S $ / YR , YE AR 5

Pump VFD faults (CWP 40, CHWP 42): flow loss, chiller low-flow trip, drive damage

82

36

12%

S$10k + 1 floor-h

62,900

Chiller condensing pressure high (36), evaporator outlet low (38): trip, tube freeze, compressor damage

74

33

2%

S$60k + 4 floor-h

55,700

Comfort: AHU off when required (50), supply air out of range (64), VAV (25), FAHU (3); scaled

142

to 80%

63

20%

2 floor-h

52,700

CHWP motor overload: winding burnout, motor replacement

50

22

10%

S$15k

45,300

Cooling-tower fan VFD faults: tower capacity lost, condensing pressure rises, chiller trips

40

18

15%

S$8k + 2 floor-h

33,200

Cooling-tower mechanical and water side: fan (4), bearing (4), float or make-up (5), level (4)

17

8

25%

S$8k + 1 floor-h

22,000

LV switchgear voltage low (21), supply interrupted (19): board outage, slow restoration

40

18

8%

S$5k + 4 floor-h

14,100

C1 � Expe ct e d annual lo s s avo ide d, ye ar-5 bas is (incl. S$1,90 0 fo r 5 lift st o ppage s)

4 50

200

288,0 0 0

Probabilities and costs are Janus Digital assum ptions pending Keppel's m aintenance history. Not priced: m otor-frequency alarm s (threshold artefact), power-factor warnings (suppressed by agreem ent), T and supply-temperature deviations (under energy). A floor-hour is S$575.

� Janus Digital Singapore Pte. Ltd, 2026

10

AP P END IX � C � LO S S AVO ID ED
What moves the S$288k: one assumption at a time
The model is linear in escalation probability and escalated cost, so each can be tested on its own. Every other input is held at base.

AS S U MP T IO N CH AN G ED

BAS E

Base case, year 5

Failure-rate growth with age 8% a year (�1.36)

Comfort exposure

80% occ. (�2.67)

Both factors removed (year-1 basis)

Escalation probabilities, or escalated cost

as stated per class

Combined downside

T EST ED
4% a year (�1.17) today's ~30% �1.0, today's occupancy half / 1.5�
4 % ageing, 30% occ., half probabilit ies

C 1, S $ / YR 2 88,000 248,000 255,000 188,000
144,000 / 432,000
1 1 0 ,0 0 0

Read it as a range, not a point. On these tests the year-5 value sits between about S$110k and S$432k. The base case is Janus Digital's central estimate; it becomes a saving only once Keppel's own records confirm the inputs.
What would make it Keppel's number. Asset-level failure histories or OEM and insurer ageing data; Keppelapproved repair and outage costs; the incident-to-alarm consolidation rule agreed with the FM team.

� Janus Digital Singapore Pte. Ltd, 2026

11

AP P END IX � C � LO S S AVO ID ED
Three documentation errors caught before anyone acted on them: S$18k of modelled exposure
Found by cross-referencing nameplate, manual, meter register and live telemetry. A single source of truth cannot detect its own errors; five sources crossreferenced can. Priced as the probability someone acts on the wrong document � the damage and outage that follows: a risk exposure reduced, not a realised loss.

ERRO R FO U N D AN D CO N S EQ U EN CE AVO ID ED
Power label and meter register assign one feeder to different floors: isolation could cut the wrong 11 floors while the intended circuits stay live
AHU nameplate 35,000 L/s versus manual 35,000 m�/h: 3.6� airflow if commissioned to the nameplate
Pump motors: manual 50 Hz, nameplate 150 Hz: wrong spares or protection settings
C2 to tal, mo de lle d

P (ACT ED O N)
20%
20%
10%

S$ O NE-
O FF
5,800
8,500
3,500
17 ,7 00

The safety exposure is not priced. The label error would have put a technician on a live circuit they believed was dead; only the outage and investigation are in the number.
The 50 Hz error also fired 395 false alarms a month until the thresholds were re-set; that noise is part of the denoising story, not a labour saving.

� Janus Digital Singapore Pte. Ltd, 2026

12

AP P END IX � FO RMULAS
The arithmetic behind each line, base case

LI N E A1 Alarm handling A2 Routine operations B1 Metered savings B4 Chiller-plant MPC B5 Terminal optimisation
C1 Loss avoided, year 5
C2 One-off Floor-hour Electricity rate Technician rate

FO RMU LA

WO RKED , BAS E CAS E

alarms per year � share genuine � hours saved per alarm � technician rate

2,148 � 50% � 2 h � S$25 = S$53,700

 (manual hours - platform hours) per task � technician rate

918 h � S$25 = S$23,000

monthly sub-metered kWh � 12 � variable cost per kWh

5,400 � 12 = 64,800 kWh � S$0.1722 = S$11,200

estimated kWh � S$0.1722

200,000 kWh � S$0.1722 = S$34,400

10% � (terminal kWh at 80% - AHU share of B1 to B3) � S$0.1722; MV fan savings are not AHU share: 10,800 (B1) + 60,000 (B2) + 5,400 (B3) = 76,200 kWh. 10% � (683,000 -

terminal load, so are not netted

76,200) � S$0.1722 = S$10,500

 over selected fault classes: (faults YTD � 12/9 � 3) � P(escalates unseen) � (repair cost  of eight classes = S$288,000; without the year-5 factors S$187,500 + floor-hours � S$575) � 1.36 ageing � occupancy factor (comfort only, 2.67)

P(wrong document acted on) � (damage cost + floor-hours � S$575)

 of three errors = S$17,700

monthly floor rent � 12 � (365 days � 12 operating hours)

20,000 sq ft � S$10.50 � 12 � 4,380 = S$575

 per-kWh charges on the Sep 2025 invoice, ex GST, fixed charges excluded

0.1508 + 0.0060 + 0.0032 + 0.0019 + 0.0103 = S$0.1722

average monthly salary � 1.17 employer CPF (employees aged 55 and below) � 13 months S$3,740 � 1.17 � 13 � 12 � 190 = S$25 � 12 � 190 h

� Janus Digital Singapore Pte. Ltd, 2026

13

AP P END IX � ENERG Y P RICE
The price of a kWh at KSC, from the Sep 2025 invoice
Keppel Electric tax invoice to K-Commercial Pte Ltd, 22 kV supply, consumption 1 to 30 Sep 2025: 274,272 kWh, S$72,851 before GST. Only the charges that move with consumption are saved when a kWh is not used.

CH ARG E O N T H E IN VO ICE
Energy charge, fixed all day
Network use-of-system, peak and offpeak weighted (79% peak)
Energy market charges (EMC, uplift, PSO)
MSS market development charge
Carbon tax pass-through
Variable co st pe r kWh, be f o re GST
Contracted capacity 1,700 kW � S$15.07, meters

S $/KWH S AVED P ER KWH ?
0.15080 Yes 0.00600 Yes
0.00318 Yes
0.00190 Yes 0.01030 Yes 0.17 218 Applie d to e ve ry
e ne rgy line S$25,628 /month No: fixed

� Janus Digital Singapore Pte. Ltd, 2026

GST left out. K-Commercial recovers the 9% as input tax; including it would give S$0.1877 per kWh.
A historical rate, to be refreshed. The retail contract on this invoice ended 31 Mar 2026. Carbon tax rose from S$25 to S$45 per tCOe on 1 Jan 2026, about S$0.008 per kWh at the 0.402 kgCO/kWh grid factor; how much reaches KSC depends on the new contract. A post-April 2026 invoice will set the current rate.
14

AP P END IX � VALID AT IO N
What turns each figure into Keppel's own number
Before external circulation or commercial reliance, each line is checked against Keppel source systems. The extension period is designed to produce this evidence.

A � Labour
Keppel sign-off on the May alarm run-rate A two-week time log for the genuine-fault share and time saved per incident Raw pre and post alarm extracts, rulechange logs and work-order timestamps

B � Energy
Sub-meter exports for the 5,400 kWh a month, normalised for weather, occupancy and operating hours
A post-April 2026 invoice, with the charges that vary with consumption confirmed
The controlled A/B test for chiller, AHU and VAV measures

C � Loss avoided and data
Asset failure histories or OEM and insurer evidence for ageing and escalation
Keppel-approved repair costs, outage consequences and consolidation rules
Closure records for the three data errors; a reconciliation of GFA, NLA, annual energy and adjusted EUI

� Janus Digital Singapore Pte. Ltd, 2026

15

AP P END IX � S O URCES
Where each number comes from

PoC evidence (Janus Digital int er na l)
KSC workshop findings deck (15 May 2026): alarm statistics and monthly trend (slides 15 to 20), verified alarms Apr and May (slide 17), platform-versus-manual time tables (slides 21 and 27), energy wins (slide 34), EUI and Green Mark SLE verification (slide 36), on-site data errors (slides 38 to 40). KSC PoC outcomes summary and PoC performance evaluation proposal. Platform risk statistics, KSC project, 2026 to date (2,858 faults, 8,602 issues), read Sep 2026.

Prices, rates and benchmarks
Keppel Electric tax invoice, account CA00002132, consumption 1 to 30 Sep 2025. NCCS: grid emission factor 0.402 kgCO/kWh (2024). NEA and NCCS: carbon tax S$45/tCOe for 2026 and 2027. BCA, Green Mark 2021 Energy Efficiency Technical Guide, R2.1 (27 Aug 2024): 115 kWh/m��yr SLE threshold, large office buildings. SP Group regulated tariff, context only; not KSC's rate.

Labour and property
Indeed Singapore, facilities maintenance technician, average salary (read Aug 2026). CPF Board, employer contribution rates (17%, employees aged 55 and below). Glassdoor Singapore, maintenance engineer salary. Keppel, Keppel South Central release and project page: about 650,000 sq ft, 33 storeys, Green Mark Platinum SLE, ~20,000 sq ft typical floor. Cushman & Wakefield, Singapore Office MarketBeat Q1 2026 (Shenton Way / Tanjong Pagar). CBRE Singapore, Q1 2026 office market release (Core CBD Grade A).

� Janus Digital Singapore Pte. Ltd, 2026

16
