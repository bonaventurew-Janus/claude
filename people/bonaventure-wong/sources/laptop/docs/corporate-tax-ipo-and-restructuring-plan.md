---
type: source
source_type: laptop
title: "Corporate Tax, IPO, and Restructuring Plan"
slug: corporate-tax-ipo-and-restructuring-plan
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: "C:\Users\bonav\Downloads\Corporate Tax, IPO, and Restructuring Plan.docx"
original_size: 4267755
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: "2026-06-04T12:52:21Z"
media_count: 1
media_dir: people\bonaventure-wong\sources\laptop\docs\_media\corporate-tax-ipo-and-restructuring-plan
language: en
---

# Corporate Tax, IPO, and Restructuring Plan

_Extracted from `Downloads/Corporate Tax, IPO, and Restructuring Plan.docx` on 2026-06-04._

# Strategic Corporate Structuring, Taxation, and Capital Markets Readiness in the UAE: A Comprehensive Framework for AI and SaaS Enterprises

The United Arab Emirates (UAE) has rapidly transitioned from a
traditional zero-tax environment into a highly regulated,
internationally compliant fiscal jurisdiction, fundamentally altering
the calculus for multinational enterprises operating within the region.
The implementation of the Federal Decree-Law No. 47 of 2022 on the
Taxation of Corporations and Businesses (Corporate Tax Law) established
a baseline 9% corporate tax rate on taxable income exceeding AED
375,000, aligning the nation with global economic standards.<sup>1</sup>
Concurrently, the UAE has preserved its competitive advantage through
the Qualifying Free Zone Person (QFZP) regime, which offers a 0% tax
rate strictly contingent upon rigorous economic substance, precise
revenue classification, and absolute adherence to global transfer
pricing standards.<sup>3</sup> Furthermore, as part of its integration
into the Organisation for Economic Co-operation and Development (OECD)
Base Erosion and Profit Shifting (BEPS) framework, the UAE has also
implemented a 15% domestic minimum top-up tax for large multinational
groups meeting the global revenue threshold of EUR 750 million,
effective from January 2025.<sup>2</sup>

For technology enterprises—particularly those developing generative
artificial intelligence, complex physical-world modeling, and
Software-as-a-Service (SaaS) platforms—the intersection of these new tax
laws with international accounting standards (IFRS 15) and cross-border
expansion strategies presents a formidable structural
challenge.<sup>6</sup> Furthermore, as the UAE capital markets, notably
the Abu Dhabi Securities Exchange (ADX), experience unprecedented
liquidity and IPO activity fueled by aggressive privatization programs,
early-stage structural decisions dictate long-term exit
valuations.<sup>8</sup>

This comprehensive analysis provides an exhaustive, highly technical
examination of the required architecture for an AI and SaaS native
company operating out of a UAE Free Zone, such as the Abu Dhabi Global
Market (ADGM) or Dubai World Trade Centre (DWTC). It explores the
mechanics of maintaining a 0% corporate tax rate, the accounting
intricacies of outcome-based pricing models, the transfer pricing
mechanisms required for decentralized global operations, the mitigation
of permanent establishment risks through international tax treaties, and
the sequential regulatory pathway to a public listing.

## The UAE Corporate Tax Framework and Free Zone Dynamics

The UAE Corporate Tax Law universally applies to Taxable Persons, which
include both Resident Persons and Non-Resident Persons.<sup>2</sup> A
Resident Person is defined as any juridical entity incorporated,
established, or recognized in the UAE, inherently encompassing entities
registered within any of the UAE's numerous Free Zones.<sup>2</sup>
Natural persons conducting business activities in the UAE are also
subject to corporate tax if their annual turnover exceeds AED 1 million,
provided the income does not stem from personal investments or real
estate that does not require a commercial license.<sup>2</sup>

The critical distinction in the modern UAE fiscal landscape is the
dichotomy between a standard Free Zone Person (FZP) and a Qualifying
Free Zone Person (QFZP).<sup>3</sup> The 0% corporate tax rate is no
longer an automatic geographic privilege granted simply by holding a
Free Zone license; rather, it is a highly conditional status that must
be continuously earned, meticulously documented, and actively
maintained.<sup>3</sup>

### Conditions for Qualifying Free Zone Person (QFZP) Status

To benefit from the 0% corporate tax rate on Qualifying Income, an
entity established in a recognized Free Zone must satisfy an absolute,
unyielding set of criteria established by the Federal Tax Authority
(FTA) and various Ministerial Decisions.<sup>4</sup> The conditions are
cumulative; failing to meet even a single parameter results in the
complete loss of the preferential tax status.<sup>4</sup>

| **QFZP Condition** | **Regulatory Requirement and Mechanism** |
|----|----|
| **Jurisdictional Status** | The entity must be a juridical person incorporated, established, or otherwise registered in a designated Free Zone, including branches of domestic or foreign entities.<sup>9</sup> |
| **Adequate Substance** | The entity must conduct its Core Income-Generating Activities (CIGA) within the Free Zone, maintaining sufficient assets, operating expenditures, and qualified full-time employees relative to its activities.<sup>9</sup> |
| **Derivation of Qualifying Income** | The entity must derive income that is strictly classified as Qualifying Income under UAE law, segregated clearly from non-qualifying revenue streams.<sup>4</sup> |
| **Standard Tax Election** | The entity must not have voluntarily elected to be subject to the standard UAE corporate tax regime of 9%.<sup>9</sup> |
| **Transfer Pricing Compliance** | The entity must completely comply with the arm's length principle and maintain all statutory transfer pricing documentation.<sup>9</sup> |
| **De Minimis Threshold** | The entity's non-qualifying revenue must not exceed the strict *de minimis* threshold of either 5% of total revenue or AED 5 million, whichever is lower.<sup>9</sup> |
| **Audited Financial Statements** | The entity must prepare and maintain audited financial statements in accordance with International Financial Reporting Standards (IFRS).<sup>4</sup> |

If a Free Zone entity fails to satisfy any of these conditions, it
immediately loses its QFZP status.<sup>4</sup> The consequence is
severe: the entity is subsequently treated as a standard taxable person,
subject to the 9% rate on its entire global income for the current tax
period and the subsequent four tax periods.<sup>4</sup> This five-year
punitive "tainting" period underscores the existential necessity of
rigorous continuous compliance monitoring. For example, if a company
inadvertently breaches the revenue threshold in 2024, it will remain
subject to the 9% tax rate through the entirety of the 2028 fiscal year,
only regaining the opportunity to retest for QFZP status on January 1,
2029.<sup>10</sup> For newly established entities or startups that do
not earn any qualifying income in their initial tax period due to a lack
of revenue generation, the FTA provides leniency; the entity will not be
disqualified from QFZP status simply due to zero revenue, provided it
does not earn non-qualifying revenue exceeding the
threshold.<sup>10</sup>

<img
src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\corporate-tax-ipo-and-restructuring-plan/media/image1.png"
style="width:6.45833in;height:4.84375in" />

### The Taxonomy of Qualifying Income and Structural Vulnerabilities

Qualifying Income is strictly defined by the FTA and Ministerial
Decisions. For a technology or SaaS enterprise, revenue streams must be
meticulously classified to ensure they fall within the protected
parameters.<sup>9</sup> The classification depends on the nature of the
transaction and the jurisdiction of the counterparty. Income derived
from transactions with other Free Zone entities qualifies for the 0%
rate, provided that the Free Zone counterparty is the actual "Beneficial
Recipient" of the goods or services.<sup>9</sup> If the Free Zone
counterparty acts merely as a conduit, intermediary, agent, or nominee
for a mainland or foreign entity, the transaction fails the Beneficial
Recipient test, and the income is disqualified.<sup>10</sup>

When a Free Zone entity conducts transactions with Non-Free Zone Persons
(including domestic mainland UAE clients and international foreign
clients), the income only qualifies if the specific service provided
falls under a designated "Qualifying Activity".<sup>4</sup> Ministerial
decisions explicitly list these Qualifying Activities, which include
fund and wealth management, headquarter services to related parties,
financing and leasing of aircraft, logistics services, reinsurance
services, and the ownership or exploitation of qualifying intellectual
property assets.<sup>4</sup> Ancillary activities that naturally and
integrally complement these core Qualifying Activities are also
permitted, provided they serve no independent function without the core
activity.<sup>13</sup> However, for a SaaS company providing general
software subscriptions or AI data analysis to international clients
(e.g., in the UK, Singapore, or the UAE mainland), these services do not
generally fall under the enumerated Qualifying Activities.<sup>6</sup>
Consequently, such revenue is classified as Non-Qualifying
Revenue.<sup>9</sup>

The most critical operational vulnerability for a scaling technology
enterprise is the *de minimis* threshold. A QFZP may only generate
Non-Qualifying Income up to a maximum limit of 5% of its total revenue
or AED 5 million, whichever is lower.<sup>9</sup> For a rapidly
expanding SaaS enterprise, AED 5 million (approximately USD 1.36
million) is a ceiling that is easily and rapidly breached.<sup>7</sup> A
small SaaS team operating an outcome-based pricing model or charging
high-margin monthly subscription fees can generate millions of dirhams
in recurring revenue with minimal physical overhead, pushing the entity
into taxable territory much faster than traditional
industries.<sup>7</sup> Once this threshold is crossed, the entire
entity loses its QFZP status, subjecting all previously sheltered
qualifying income to the 9% tax rate.<sup>4</sup>

To navigate this, companies must understand the interplay between the
Free Zone entity and Permanent Establishments. A UAE Free Zone Person
represents the juridical person as a whole, which may include a Domestic
Permanent Establishment (DPE) operating in the UAE mainland or a Foreign
Permanent Establishment (FPE) operating abroad.<sup>10</sup> Income that
is legally and functionally allocated to a DPE or an FPE is
automatically subject to the 9% standard corporate tax rate; crucially,
however, this specific income is excluded from the *de minimis*
calculations of the Free Zone entity.<sup>10</sup> This provides a
highly effective structural mechanism: if non-qualifying sales to the
mainland or foreign jurisdictions are actively routed through a properly
established DPE or FPE, that specific branch pays the 9% tax, but the
parent Free Zone entity protects its 0% status on its intellectual
property and inter-Free Zone revenues by keeping its non-qualifying
revenue below the AED 5 million threshold.<sup>10</sup>

## Economic Substance Regulations (ESR) and Core Income-Generating Activities

To access the QFZP 0% rate, and to comply with the UAE's broader
commitment to global tax transparency standards, entities must satisfy
the Economic Substance Regulations (ESR).<sup>11</sup> The ESR mandates
that businesses undertaking "Relevant Activities" must demonstrate a
genuine economic presence within the jurisdiction to curb harmful tax
practices.<sup>16</sup> For a technology holding company, Relevant
Activities typically include "Intellectual Property Businesses" and
"Holding Company Businesses".<sup>18</sup> The regulations apply
universally across both mainland and Free Zone entities, with exemptions
primarily limited to entities directly or indirectly owned by the
government.<sup>18</sup>

### The Mechanics of Adequate Substance and CIGA

Adequate substance is not evaluated through a static mathematical
formula but rather through a qualitative assessment based on the
specific nature and scale of the business.<sup>10</sup> The core
requirement is that the entity must direct and manage its operations
within the UAE, retain adequate physical assets, incur proportional
operating expenditures, and employ an adequate number of full-time,
qualified staff.<sup>4</sup>

Most critically, the entity must perform its Core Income-Generating
Activities (CIGA) physically within the Free Zone.<sup>10</sup> CIGA
represents the central, essential, and value-adding functions that
directly generate the entity's revenue, rather than mere support or
administrative functions.<sup>10</sup> Employees responsible for CIGA
must operate from within the Free Zone, although incidental travel
outside the Free Zone is permissible.<sup>10</sup> Any CIGA performed
through a Domestic Permanent Establishment on the mainland is entirely
ignored for the purposes of the Free Zone substance test.<sup>10</sup>

A vital compliance nuance introduced by the FTA involves the computation
of employees. The regulations strictly prohibit the double-counting of
employees across different substance categories.<sup>9</sup> If a Free
Zone entity conducts multiple distinct Qualifying Activities—for
instance, exploiting intellectual property while simultaneously
providing headquarter services to foreign subsidiaries—it cannot present
the same C-suite executive or lead engineer as fulfilling the substance
requirement for both activities simultaneously.<sup>9</sup> Each
specific CIGA must be assessed separately and supported by distinct,
dedicated personnel.<sup>9</sup>

For early-stage startups where founders frequently double-hat as CEO,
CTO, and Head of Sales, this represents a severe structural risk and a
significant operational bottleneck.<sup>6</sup> The tax architecture
demands a rapid scaling of specialized headcount to satisfy distinct
CIGA requirements if multiple revenue streams are pursued. While the
regulations permit a QFZP to outsource its CIGA to a related party or an
independent third party within the same Free Zone (or, specifically for
Qualifying IP income, to any person within the UAE or a non-related
party outside the UAE), the QFZP must maintain and demonstrate adequate
supervision and control over the outsourced activity.<sup>4</sup>

## Structuring Intellectual Property: The Qualifying IP Regime

For generative AI platforms and advanced software developers,
intellectual property (IP) serves as the primary engine of corporate
valuation and revenue generation. The UAE has meticulously aligned its
intellectual property tax regime with the OECD's Modified Nexus
Approach, ensuring that preferential tax rates are only granted when the
income generated is directly correlated with localized Research and
Development (R&D) expenditures.<sup>21</sup> This approach prevents the
artificial shifting of IP assets into low-tax jurisdictions without
transferring the corresponding economic activity.

### Defining Qualifying Intellectual Property (QIP)

Under UAE corporate tax law, Qualifying Intellectual Property is
narrowly defined. It explicitly includes patents and "Copyrighted
Software," alongside functionally equivalent legal rights that are
subject to similar approval and registration processes, such as utility
models, orphan drug designations, and extensions of patent
protection.<sup>15</sup> Critically, the law explicitly excludes all
marketing-related intellectual property assets, such as trademarks,
brands, and domain names, from receiving the 0% preferential
rate.<sup>15</sup>

For SaaS enterprises, the underlying code, algorithms, and AI models
must be legally protected under copyright or patent law, either granted
under the laws regulating patents and copyrights in the UAE or under the
relevant laws of a foreign jurisdiction, to be classified as
QIP.<sup>15</sup> Revenue derived from the ownership or exploitation of
this QIP is classified as Qualifying Income, subject to the 0% tax rate,
but only to the extent dictated by the Modified Nexus
ratio.<sup>21</sup> Any income derived from non-qualifying IP is
automatically taxed at 9%.<sup>15</sup>

### The Modified Nexus Approach and DEMPE Functions

The Modified Nexus Approach requires a direct mathematical nexus between
the income derived from the QIP and the Qualifying Expenditures that the
QFZP incurs to generate that specific income.<sup>9</sup> Qualifying
Expenditures are defined as the costs incurred to fund actual R&D
activities.<sup>22</sup> These activities can be conducted directly by
the QFZP, outsourced to any person within the UAE, or outsourced to a
non-related person outside the UAE.<sup>22</sup> However, expenditures
paid to foreign related parties (such as a foreign subsidiary or a
sister company operating in China or the UK) for R&D purposes do not
qualify and negatively impact the nexus ratio.<sup>22</sup>

To provide a degree of flexibility, the OECD framework adopted by the
UAE permits taxpayers to apply a 30% "up-lift" to their Qualifying
Expenditures to account for certain non-qualifying costs or IP
acquisition expenses, provided that the total uplifted amount does not
exceed the overall expenditures incurred.<sup>22</sup> The QFZP is
legally mandated to maintain exhaustive records, books, and documents
demonstrating the precise nexus between Qualifying Expenditures and the
qualifying income generated from each distinct QIP asset or
product.<sup>10</sup>

This creates a profound operational imperative: to optimize the 0% tax
rate on software and AI income, the engineers, data scientists, and
developers creating the code must be physically located and employed
within the UAE, or their functions must be outsourced to independent
third parties.<sup>4</sup> This domestic tax legislation interacts
directly with international Transfer Pricing standards regarding
intangibles. The OECD Transfer Pricing Guidelines dictate that the
allocation of returns from IP must align with the specific entities
performing the DEMPE functions: Development, Enhancement, Maintenance,
Protection, and Exploitation.<sup>1</sup>

A multinational company cannot simply register an AI patent or software
copyright in the ADGM and subsequently shift global profits to the 0%
tax zone; the ADGM entity must substantively control the DEMPE
functions, employing the technological brain trust that directs the
software's continuous evolution.<sup>1</sup> If the engineering talent
remains in a foreign jurisdiction while the IP is merely legally housed
in the UAE, foreign tax authorities will aggressively challenge the
arrangement, reallocating the profits back to the jurisdiction where the
actual DEMPE functions occurred, thereby triggering foreign corporate
tax liabilities and neutralizing the UAE free zone
advantage.<sup>1</sup>

## Revenue Recognition for SaaS and Outcome-Based Models (IFRS 15)

The statutory requirement for QFZPs to prepare and maintain audited
financial statements in accordance with IFRS places immense strategic
importance on international accounting standards.<sup>4</sup> For
technology companies, the determination of revenue recognition
fundamentally shapes the corporate tax calculation, directly influencing
whether the entity breaches the AED 5 million *de minimis*
threshold.<sup>7</sup> Specifically, the application of IFRS 15
("Revenue from Contracts with Customers") to modern SaaS and AI business
models is highly complex and structurally determinative.<sup>24</sup>

### The Five-Step Architecture of IFRS 15

IFRS 15 mandates a unified, universally applicable five-step approach to
revenue recognition, designed to ensure that businesses across
jurisdictions report revenue in a consistent manner.<sup>24</sup> The
core principle is that an entity recognizes revenue at an amount that
reflects the consideration it expects to receive in exchange for
transferring promised goods or services to a customer.<sup>25</sup>

| **IFRS 15 Step** | **Application to SaaS and AI Business Models** |
|----|----|
| **1. Identify the Contract** | Establishing an agreement that creates enforceable rights and obligations. Entities must evaluate if multiple contracts should be combined if negotiated as a package or if the price of one depends on the other.<sup>26</sup> |
| **2. Identify Performance Obligations** | Determining if goods or services are "distinct." In SaaS, providing continuous access to software is typically viewed as a "series of distinct goods or services" that are substantially the same and have the same pattern of transfer, thus accounted for as a single performance obligation.<sup>26</sup> |
| **3. Determine Transaction Price** | Calculating the expected consideration. This includes analyzing custom and mixed pricing plans, excluding amounts collected on behalf of third parties (e.g., sales taxes), and estimating variable consideration.<sup>26</sup> |
| **4. Allocate Transaction Price** | Distributing the total price across the identified performance obligations based on their relative stand-alone selling prices. The "residual approach" may be utilized if prices are highly variable or unobservable.<sup>26</sup> |
| **5. Recognize Revenue** | Recognizing revenue when or as control transfers. Distinct software licenses may be recognized at a point in time, whereas stand-ready obligations (like technical support or SaaS access) are recognized over time using a time-elapsed measure of progress.<sup>26</sup> |

### Navigating Outcome-Based Pricing and Variable Consideration

Advanced AI platforms frequently deploy "outcome-based" pricing models.
For instance, an AI firm might autonomously manage a commercial
building's utility consumption and charge a fee based solely on a 30%
delta of the realized electricity savings, rather than a fixed monthly
subscription.<sup>6</sup> Under IFRS 15, this creates a scenario
characterized almost entirely by "variable consideration," as the final
transaction price is contingent upon future, uncertain
events.<sup>25</sup>

When a transaction price is variable, IFRS 15 requires the entity to
estimate the consideration at contract inception.<sup>30</sup> The
standard permits two methods depending on which better predicts the
outcome: the "expected value" method (calculating the sum of
probability-weighted amounts in a range of possible outcomes) or the
"most likely amount" method (identifying the single most probable
outcome).<sup>25</sup> For an AI system generating specific, measurable
cost recoveries across multiple variables, the expected value method,
utilizing robust historical data sets and predictive modeling, is
usually required.<sup>25</sup>

However, this estimation process is subject to a strict accounting
constraint. An entity can only include variable amounts in the
transaction price to the extent that it is "highly probable that a
significant reversal in the amount of cumulative revenue recognized will
not occur" when the uncertainty is ultimately resolved.<sup>26</sup> If
an AI firm lacks sufficient historical data to prove that its projected
energy savings are highly probable, it cannot recognize the revenue
upfront. Furthermore, when assessing the probability of collectability,
the entity must consider the customer's intent and ability to pay, and
factor in potential price concessions.<sup>27</sup>

The application of the IFRS 15 'highly probable' constraint dictates the
timing of revenue recognition, directly impacting when a firm approaches
the critical AED 5 million non-qualifying revenue limit under UAE
Corporate Tax Law. By deferring revenue recognition due to variable
consideration constraints, an entity incidentally manages its immediate
corporate tax exposure, preventing premature triggering of the de
minimis threshold. Conversely, aggressive revenue recognition that
triggers subsequent reversals distorts the annual threshold
calculations, potentially triggering a catastrophic retroactive loss of
QFZP status.<sup>7</sup>

### Allocation within a Series and Contract Modifications

For hybrid commercial models involving a fixed upfront deployment fee
combined with variable monthly outcome-based fees (e.g., a flat
integration fee plus a usage-based charge), IFRS 15 provides specific
allocation guidance.<sup>28</sup> The fixed upfront portion is typically
recognized ratably over the contract term using a time-based measure of
progress, reflecting the continuous benefit the customer receives from
the stand-ready SaaS obligation.<sup>28</sup> The variable outcome-based
fees, however, are allocated entirely to the distinct time periods
(e.g., the specific day or month) to which they relate, provided the
allocation is consistent with the value delivered to the
customer.<sup>28</sup> Therefore, the 30% savings fee generated
explicitly in January is recognized solely in January's financial
statements.<sup>28</sup>

Furthermore, standard commercial practices such as "blend-and-extend"
modifications—where a client extends their contract term in exchange for
revised pricing—are treated distinctly under IFRS 15.<sup>28</sup> If
the additional services are not priced at their Stand-alone Selling
Price, the modification is accounted for prospectively as a complete
termination of the existing contract and the creation of a new one,
altering the revenue recognition schedule moving forward.<sup>28</sup>

## Transfer Pricing Mechanisms in a Multinational Tech Environment

As a UAE holding company scales globally—establishing regional delivery
teams, sales outposts, and operational hubs in jurisdictions like the
UK, Singapore, and China—it inherently creates a complex ecosystem of
interconnected corporate entities.<sup>6</sup> Under Chapter 10 of the
UAE Corporate Tax Law (Articles 34, 35, and 36), all transactions
executed between Related Parties and Connected Persons must strictly
adhere to the Arm's Length Principle.<sup>1</sup> Transfer pricing
regulations demand that intercompany payments align with market
standards and are made for legitimate, documentable business purposes,
effectively treating intra-group transactions as if they were conducted
between independent third parties.<sup>31</sup> The Federal Tax
Authority has broadly aligned its provisions with the OECD Transfer
Pricing Guidelines for Multinational Enterprises and Tax
Administrations.<sup>1</sup>

### Compliance Thresholds and Required Documentation

The administrative burden of transfer pricing compliance in the UAE is
substantial and scaled based on entity size and transaction volume,
governed primarily by Article 55 of the Corporate Tax Law.<sup>1</sup>

| **Transfer Pricing Requirement** | **Applicability Threshold and Submission Timeline** |
|----|----|
| **Disclosure Form (Related Parties)** | Required if the aggregate value of Related Party transactions reaches AED 40 million. Once met, individual transaction types exceeding AED 4 million must be reported. Submitted within nine months of the tax period end.<sup>1</sup> |
| **Disclosure Form (Connected Persons)** | Required for payments or benefits provided to Connected Persons (e.g., directors, officers) with an aggregate value exceeding AED 500,000. Submitted with the annual CT return.<sup>1</sup> |
| **Master File and Local File** | Mandatory for entities with standalone revenue of AED 200 million or more, or part of an MNE group with consolidated revenues of AED 3.15 billion or more. Submitted within 30 days of an FTA request.<sup>1</sup> |
| **Country-by-Country Reporting (CbCR)** | Applicable only to UAE-headquartered MNE Groups with consolidated revenue of AED 3.15 billion or more in the preceding fiscal year. Due within 12 months from the end of the accounting period.<sup>1</sup> |

The Master File provides a high-level overview of the MNE group’s global
business, transfer pricing policies, and the global allocation of income
and economic activity, with a specific focus on the group's intangibles
and intercompany financial activities.<sup>1</sup> The Local File
focuses on specific controlled transactions, detailing the comparability
analysis and the justification for the selected transfer pricing
method.<sup>1</sup> Exemptions exist for UAE-headquartered groups with
no business establishments outside the UAE, relieving them from
maintaining a Master File.<sup>1</sup> Additionally, the UAE applies the
authorized OECD approach for the attribution of profits to Permanent
Establishments, treating them as separate entities subject to standard
transfer pricing documentation.<sup>33</sup>

### Operationalizing Transfer Pricing for SaaS

For a centralized AI or SaaS business model where the core intellectual
property, C-suite leadership, and primary infrastructure reside within
the ADGM, but regional support, onboarding, and sales are executed by
foreign subsidiaries, establishing the correct transfer pricing
methodology is paramount.<sup>1</sup>

The standard, tax-efficient architecture involves the ADGM entity acting
as the "Principal".<sup>1</sup> In this capacity, the ADGM entity
legally and economically owns the IP, funds the R&D, and bears the
primary entrepreneurial risk.<sup>1</sup> The foreign subsidiaries
operate strictly as limited-risk distributors or routine service
providers.<sup>6</sup> Under this model, the regional subsidiaries are
remunerated based on a routine, cost-plus margin for their localized
delivery and support functions.<sup>1</sup> The residual profit—the
excess margin generated by the technological superiority and scalability
of the AI model—flows back to the ADGM holding company as royalties,
licencing fees, or residual business profits.<sup>33</sup>

However, this structure necessitates rigorous, contemporaneous
functional analysis. If the ADGM entity recharges cloud infrastructure
costs (e.g., AWS usage) or central corporate overhead to its foreign
entities, these recharges must be meticulously justified, marked up
appropriately (or passed through at cost, depending on the precise
nature of the service), and documented.<sup>6</sup> The tax interplay is
critical: mispricing intercompany services not only invites immediate
tax audits and penalties from foreign jurisdictions but can artificially
inflate the revenue of the ADGM entity, dangerously impacting the QFZP
*de minimis* revenue calculations and threatening the 0% status of the
entire operation.<sup>1</sup>

## Cross-Border Expansion: The UAE-China Double Tax Treaty

Global expansion, particularly into highly regulated and economically
massive markets like China, introduces immediate exposure to foreign
taxation. The acquisition of foreign subsidiaries, the establishment of
joint ventures, or the direct delivery of SaaS platforms to
international key accounts triggers the application of international tax
treaties, specifically regarding Withholding Taxes (WHT) and Permanent
Establishment (PE) risks.<sup>6</sup> Relying solely on the UAE's low
domestic tax rate is insufficient if foreign jurisdictions aggressively
tax the revenue before it is repatriated.

### Royalty Withholding and Software Services

When a UAE entity licenses its proprietary software or AI model to a
Chinese client or a wholly-owned Chinese subsidiary, the payment is
typically classified as a royalty. Under Chinese domestic tax law,
outbound royalties are heavily taxed to prevent profit
shifting.<sup>36</sup> However, the UAE and the People's Republic of
China are signatories to a comprehensive Agreement for the Avoidance of
Double Taxation (DTA), initially signed in 1993, which provides
significant relief.<sup>37</sup>

Under the provisions of the UAE-China DTA, withholding tax rates are
substantially reduced compared to standard domestic rates.<sup>37</sup>

| **Payment Type**                  | **UAE-China DTA Withholding Tax Rate** |
|-----------------------------------|----------------------------------------|
| **Business Profits (without PE)** | 0% <sup>37</sup>                       |
| **Technical Services**            | 0% <sup>37</sup>                       |
| **Dividends**                     | 7% <sup>37</sup>                       |
| **Interest (General)**            | 7% <sup>37</sup>                       |
| **Royalties**                     | 10% <sup>37</sup>                      |

The determination of whether an outcome-based AI service constitutes a
"royalty" (payment for the use of copyright or intellectual property) or
a "business profit" (payment for a rendered service) is a critical legal
classification.<sup>37</sup> If classified as a technical service or
general business profit, the income is generally taxed at 0% in China
and is solely taxable in the UAE (potentially at 0% if it qualifies
under the QFZP regime).<sup>37</sup> If classified as a royalty, China
retains the right to withhold 10% of the gross revenue.<sup>37</sup>
Using DTA clauses, UAE companies can significantly enhance profitability
and cash flow on outbound service fees.<sup>38</sup> The treaty also
provides a tax credit mechanism; where a resident of China derives
income from the UAE, the tax paid in the UAE can be deducted from the
tax payable in China, though the UAE's lack of outbound withholding tax
currently renders this mostly beneficial in the reverse
direction.<sup>39</sup>

### Mitigating Permanent Establishment (PE) Risks

The DTA provides a protective fiscal shield against foreign taxation,
but this shield evaporates entirely if the UAE enterprise inadvertently
creates a Permanent Establishment in the foreign
jurisdiction.<sup>35</sup> A PE is generally defined in international
tax law as a fixed place of business lasting more than six months—such
as a branch, office, factory, or management site—indicating a sustained,
taxable economic presence.<sup>35</sup>

If a UAE SaaS company dispatches engineers to China for extended on-site
deployments, or maintains a local office that habitually exercises the
authority to conclude sales contracts on behalf of the ADGM parent,
Chinese tax authorities will assert that a PE has been
established.<sup>36</sup> If a PE is established, all business profits
and royalty service fees that have a "substantial connection" to that PE
will be subjected to China's standard corporate income tax rate (up to
25%), fundamentally undermining the tax efficiency of the entire ADGM
holding structure.<sup>36</sup>

### The UAE Participation Exemption

As the ADGM holding company executes its acquisition strategy—for
example, formally acquiring an independently operated sister company in
China—the subsequent repatriation of profits and the taxation of future
capital gains must be structured efficiently.<sup>6</sup> The UAE
Corporate Tax Law provides a robust "Participation Exemption," updated
via Ministerial Decision No. 302 of 2024, explicitly designed to
eliminate the double taxation of dividends and capital gains derived
from foreign subsidiaries.<sup>41</sup>

To qualify for the exemption on capital gains and dividends, the UAE
parent entity must satisfy a series of stringent, concurrent conditions
<sup>41</sup>:

- **Ownership Threshold:** The parent must own at least 5% of the shares
  in the foreign subsidiary.<sup>41</sup>

- **Holding Period:** The parent must have held, or intend to hold, the
  ownership interest for an uninterrupted period of at least 12
  months.<sup>41</sup>

- **Subject to Tax Test:** The foreign subsidiary must be subject to a
  corporate tax (or similar tax on profits) at a rate of at least 9% in
  its home jurisdiction.<sup>41</sup>

- **Asset Test:** For the exemption on capital gains to apply upon the
  sale of shares, not more than 50% of the direct and indirect assets of
  the subsidiary can consist of ownership interests or entitlements that
  would fail the participation exemption if held directly by the
  parent.<sup>41</sup> Additionally, the exemption may be denied if more
  than 50% of the subsidiary's assets consist of UAE real
  estate.<sup>43</sup>

Because China's corporate tax rate comfortably exceeds the 9% floor
required by the Subject to Tax test, dividends flowing from a Chinese
tech subsidiary to an ADGM holding company, and any capital gains
realized upon the eventual sale of that subsidiary, will be fully exempt
from UAE corporate tax, provided the holding period and ownership
thresholds are meticulously maintained.<sup>43</sup>

## Capital Markets Roadmap: Navigating the ADGM to ADX IPO Pathway

The ultimate strategic objective for high-growth, venture-backed
technology enterprises is frequently an Initial Public Offering (IPO),
representing a critical mechanism to access capital and allow founders
to monetize their investments.<sup>6</sup> The UAE has aggressively
positioned itself as a dynamic, highly liquid hub for public listings,
driven by proactive government-led economic diversification strategies
and a robust regulatory framework overseen by the Securities and
Commodities Authority (SCA).<sup>8</sup> Historically, listing on the
onshore Abu Dhabi Securities Exchange (ADX) or Dubai Financial Market
(DFM) required the listing vehicle to be an onshore mainland
entity.<sup>8</sup> However, landmark listings have catalyzed a
structural evolution, allowing companies incorporated within the ADGM
Free Zone to directly access onshore liquidity.<sup>8</sup>

### Phase 1: Tech Startup Incorporation in ADGM

The journey to the public markets begins with the correct foundational
legal structure. ADGM offers tailored, highly competitive Tech Startup
Licences specifically designed to integrate with the Hub71 ecosystem,
enabling entrepreneurs to rapidly scale within an English common law
framework.<sup>45</sup> To initiate the incorporation process, startups
must first secure an official eligibility approval letter from
Hub71.<sup>45</sup>

The application requires the submission of a comprehensive business
plan, the identification and registration of an office space lease
(fulfilling the baseline ESR physical presence requirement), and the
selection of the appropriate legal structure.<sup>45</sup> Crucially,
ADGM tech startups are mandated to take the legal form of a Private
Company Limited by Shares, with the company name ending in "Limited" or
"Ltd.".<sup>48</sup> Operating under English common law, the ADGM
provides a globally recognized governance framework that permits 100%
foreign ownership and imposes no restrictions on capital
repatriation.<sup>46</sup> This structure is inherently attractive to
international venture capital, facilitating the seamless execution of
multiple funding rounds and the management of complex capitalization
tables prior to going public.<sup>46</sup>

### Phase 2: Structural Conversion and Pre-IPO Readiness

A Private Company Limited by Shares cannot list directly on the ADX or
DFM. Prior to an IPO, the entity must undergo a statutory conversion
into a Public Joint Stock Company (PJSC) or an ADGM Public Limited
Company (PLC).<sup>40</sup> This conversion process, governed by Federal
Law No. 2 of 2015 and Amended Decision No. 25 of 2020, represents a
massive escalation in regulatory oversight, governance standards, and
capital requirements.<sup>44</sup>

According to SCA regulations and ADX market rules, a Free Zone company
targeting a primary listing must meet arduous financial and operational
milestones <sup>50</sup>:

- **Capitalization:** The company must be registered with the Ministry
  of Economy and possess a minimum paid-up capital of AED 30
  million.<sup>50</sup> The nominal values of the issued shares must be
  paid up in full.<sup>49</sup> Furthermore, shareholder equity must not
  fall below the paid-up capital threshold.<sup>50</sup> Free zone
  companies face an additional stipulation requiring net shareholder
  equity to be at least equal to the paid-up capital.<sup>50</sup>

- **Operational History and Profitability:** The entity must demonstrate
  independent operations (either directly or through subsidiaries) in
  its core business for at least two financial years, supported by fully
  audited accounts.<sup>50</sup> More stringently, it must demonstrate
  net operating profits available for distribution averaging not less
  than 10% of capital within the two preceding financial years, or
  simply have been profitable in both years immediately preceding the
  offering, depending on the specific legal vehicle and market
  rules.<sup>44</sup>

- **Corporate Governance:** The transition requires a special resolution
  of shareholders, the adoption of specialized Articles of Association,
  the appointment of a company secretary (mandatory for public
  companies), and the structuring of a board of directors (typically
  between three and eleven members) that complies with strict
  independence and diversity quotas.<sup>40</sup> Furthermore, founders
  must retain ownership of not less than 30% and not more than 70% of
  the total issued share capital.<sup>44</sup>

### Phase 3: Execution on the ADX

The final execution of the IPO on the ADX requires the company to float
a mandatory minimum percentage of its shares—typically 20%—to the
public, unless the ADX specifically waives this requirement due to the
expectation of sufficient free float liquidity.<sup>50</sup> The listing
process demands total transparency; financials must be published in two
daily newspapers (one in Arabic and one in English) at least ten days
prior to the listing date.<sup>50</sup> Furthermore, the SCA expects the
establishment of a minimum shareholder base, usually requiring at least
100 independent investors at the time of listing.<sup>50</sup>

For growth-stage enterprises and SMEs that may not yet meet the
stringent profitability metrics or the AED 30 million capital
requirements of the primary market, the ADX Second Market (Growth
Market) provides a highly viable alternative pathway.<sup>50</sup>
Listing as a Private Joint Stock Company (PrJSC) on the Growth Market
offers more flexible terms, aimed specifically at accelerating SME
capital access.<sup>50</sup> While it still requires a two-year audited
track record and mandates that shareholder equity equals or exceeds
paid-up capital, the minimum shareholder base requirement is reduced to
just 30 shareholders, providing a vital stepping stone for maturing SaaS
companies.<sup>50</sup>

### Matrix Summary: ADX IPO Listing Requirements

The transition from a private ADGM entity to a publicly listed entity
involves specific thresholds across different market tiers.

| **Requirement Category** | **Primary Market (PJSC / PLC)** | **Second/Growth Market (PrJSC)** |
|----|----|----|
| **Minimum Paid-Up Capital** | AED 30 Million (fully paid) <sup>49</sup> | Not rigidly specified; equity must equal/exceed capital <sup>50</sup> |
| **Audited Track Record** | Minimum 2 Financial Years <sup>50</sup> | Minimum 2 Financial Years <sup>50</sup> |
| **Profitability Metric** | Profitable in 2 preceding years (or 10% avg distribution) <sup>44</sup> | Not strictly mandated; subject to market assessment |
| **Minimum Public Float** | 20% (subject to ADX waiver) <sup>50</sup> | Varies; focused on SME capital access |
| **Founder Retention** | 30% to 70% of issued share capital <sup>44</sup> | Varies based on offering structure |
| **Minimum Shareholder Base** | 100 Investors <sup>50</sup> | 30 Shareholders <sup>50</sup> |
| **Corporate Governance** | High (Mandatory Secretary, Strict Board Structuring) <sup>40</sup> | Moderate |
| **Publication Requirements** | Financials in two daily newspapers (Arabic/English) <sup>50</sup> | Financials in two daily newspapers (Arabic/English) <sup>50</sup> |

By synthesizing rigorous tax structuring with precise IFRS 15 accounting
compliance, robust transfer pricing documentation, and strategic
corporate governance scaling, technology enterprises can fully
capitalize on the UAE's integrated financial ecosystem, building a
sustainable, highly tax-efficient pathway from startup incorporation to
a successful public market exit.

#### Works cited

1.  A Deep-Dive into the UAE Transfer Pricing Rules - Alvarez & Marsal,
    accessed March 27, 2026,
    [<u>https://www.alvarezandmarsal.com/thought-leadership/a-deep-dive-into-the-uae-transfer-pricing-rules</u>](https://www.alvarezandmarsal.com/thought-leadership/a-deep-dive-into-the-uae-transfer-pricing-rules)

2.  UAE Corporate Tax and Transfer Pricing \| Alvarez & Marsal \|
    Management Consulting, accessed March 27, 2026,
    [<u>https://www.alvarezandmarsal.com/thought-leadership/uae-corporate-tax-and-transfer-pricing</u>](https://www.alvarezandmarsal.com/thought-leadership/uae-corporate-tax-and-transfer-pricing)

3.  UAE Free Zone 0% Corporate Tax: Myth vs Reality \| QFZP, accessed
    March 27, 2026,
    [<u>https://dubaibusinessandtaxadvisors.ae/uae-free-zone-0-percent-corporate-tax-qfzp/</u>](https://dubaibusinessandtaxadvisors.ae/uae-free-zone-0-percent-corporate-tax-qfzp/)

4.  United Arab Emirates - Corporate - Tax credits and incentives,
    accessed March 27, 2026,
    [<u>https://taxsummaries.pwc.com/united-arab-emirates/corporate/tax-credits-and-incentives</u>](https://taxsummaries.pwc.com/united-arab-emirates/corporate/tax-credits-and-incentives)

5.  Is ADGM tax free? - SSCOGlobal, accessed March 27, 2026,
    [<u>https://sscoglobal.com/is-adgm-tax-free/</u>](https://sscoglobal.com/is-adgm-tax-free/)

6.  TAX-advice-Janus-Digital-aaacd2d6-9cf3.docx

7.  How UAE Corporate Tax Actually Affects Your Tech Business (And What
    to Do About It), accessed March 27, 2026,
    [<u>https://www.mexc.co/en-PH/news/985835</u>](https://www.mexc.co/en-PH/news/985835)

8.  Initial Public Offerings Laws & Regulations 2025 \| UAE - Global
    Legal Insights, accessed March 27, 2026,
    [<u>https://www.globallegalinsights.com/practice-areas/initial-public-offerings-laws-and-regulations/uae/</u>](https://www.globallegalinsights.com/practice-areas/initial-public-offerings-laws-and-regulations/uae/)

9.  UAE Federal Tax Authority releases Corporate Income Tax Guide on
    Free Zone Persons, accessed March 27, 2026,
    [<u>https://www.dlapiper.com/insights/publications/gulf-tax-insights/2024/gulf-tax-insights-august-2024/uae-federal-tax-authority-releases-corporate-income-tax-guide-on-free-zone-persons</u>](https://www.dlapiper.com/insights/publications/gulf-tax-insights/2024/gulf-tax-insights-august-2024/uae-federal-tax-authority-releases-corporate-income-tax-guide-on-free-zone-persons)

10. UAE Corporate Tax - "Free Zone Persons" Guide - PwC, accessed March
    27, 2026,
    [<u>https://www.pwc.com/m1/en/services/tax/middle-east-tax-news-alerts/2024/uae-ct-free-zone-persons-guide.html</u>](https://www.pwc.com/m1/en/services/tax/middle-east-tax-news-alerts/2024/uae-ct-free-zone-persons-guide.html)

11. The requirement to ensure adequate substance for taxation purposes
    appeared in article 18(1)(a) of the Corporate Tax Law - Pepeliaev
    Group, accessed March 27, 2026,
    [<u>https://www.pgplaw.com/analytics-and-brochures/alerts/how-to-maintain-adequate-substance-in-a-free-zone-to-enjoy-a-0-corporate-tax-rate/</u>](https://www.pgplaw.com/analytics-and-brochures/alerts/how-to-maintain-adequate-substance-in-a-free-zone-to-enjoy-a-0-corporate-tax-rate/)

12. Qualifying Income in UAE Under Corporate Tax, accessed March 27,
    2026,
    [<u>https://www.shuraatax.com/qualifying-income-in-the-uae-under-corporate-tax/</u>](https://www.shuraatax.com/qualifying-income-in-the-uae-under-corporate-tax/)

13. UAE Corporate Tax Law: What Constitutes Qualifying Income for Free
    Zone Persons?, accessed March 27, 2026,
    [<u>https://cms.law/en/omn/legal-updates/uae-corporate-tax-law-what-constitutes-qualifying-income-for-free-zone-persons</u>](https://cms.law/en/omn/legal-updates/uae-corporate-tax-law-what-constitutes-qualifying-income-for-free-zone-persons)

14. Corporate tax in the UAE: how much will Free Zone Residents pay? -
    Pepeliaev Group, accessed March 27, 2026,
    [<u>https://www.pgplaw.com/analytics-and-brochures/articles-comments-interviews/corporate-tax-in-the-uae-how-much-will-free-zone-residents-pay-/</u>](https://www.pgplaw.com/analytics-and-brochures/articles-comments-interviews/corporate-tax-in-the-uae-how-much-will-free-zone-residents-pay-/)

15. taxation of income from qualifying intellectual ... - Invest in
    Dubai, accessed March 27, 2026,
    [<u>https://www.investindubai.gov.ae/en/insights-and-resources/news-insights/-/media/files/faqs/ct-alert-6-qualifying-ip-3122025.pdf</u>](https://www.investindubai.gov.ae/en/insights-and-resources/news-insights/-/media/files/faqs/ct-alert-6-qualifying-ip-3122025.pdf)

16. Economic Substance Regulations (ESR) \| Ministry of Finance - United
    Arab Emirates, accessed March 27, 2026,
    [<u>https://mof.gov.ae/en/public-finance/international-relations/economic-substance-regulations-esr/</u>](https://mof.gov.ae/en/public-finance/international-relations/economic-substance-regulations-esr/)

17. Economic Substance Regulations: What you need to know - Reed Smith
    LLP, accessed March 27, 2026,
    [<u>https://www.reedsmith.com/articles/economic-substance-regulations-what-you-need-to-know/</u>](https://www.reedsmith.com/articles/economic-substance-regulations-what-you-need-to-know/)

18. Economic Substance Regulations for IP Rights Holders - BSA LAW,
    accessed March 27, 2026,
    [<u>https://bsalaw.com/insight/economic-substance-regulations-for-ip-rights-holders/</u>](https://bsalaw.com/insight/economic-substance-regulations-for-ip-rights-holders/)

19. Decisions on Qualifying Free Zone Income \| Deloitte Middle East,
    accessed March 27, 2026,
    [<u>https://www.deloitte.com/middle-east/en/services/tax/perspectives/decisions-on-qualifying-free-zone-income.html</u>](https://www.deloitte.com/middle-east/en/services/tax/perspectives/decisions-on-qualifying-free-zone-income.html)

20. Substance Requirements in UAE Free Zones Explained - AKM Global,
    accessed March 27, 2026,
    [<u>https://www.akmglobal.com/blog/decoding-substance-requirement-in-uae-free-zones/</u>](https://www.akmglobal.com/blog/decoding-substance-requirement-in-uae-free-zones/)

21. Taxation of income from IP rights - Invest in Dubai, accessed March
    27, 2026,
    [<u>https://www.investindubai.gov.ae/en/insights-and-resources/news-insights/taxation-of-qualifying-intellectual-property</u>](https://www.investindubai.gov.ae/en/insights-and-resources/news-insights/taxation-of-qualifying-intellectual-property)

22. 0% Corporate Tax for IP but 9% for embedded IP used in Qualifying
    Activities, and more, accessed March 27, 2026,
    [<u>https://www.pgplaw.com/analytics-and-brochures/articles-comments-interviews/0-corporate-tax-for-ip-but-9-for-embedded-ip-used-in-qualifying-activities-and-more-/</u>](https://www.pgplaw.com/analytics-and-brochures/articles-comments-interviews/0-corporate-tax-for-ip-but-9-for-embedded-ip-used-in-qualifying-activities-and-more-/)

23. 1 Cabinet Decision No. 100 of 2023 on Determining Qualifying Income
    for the Qualifying Free Zone Person for the Purposes of Fede,
    accessed March 27, 2026,
    [<u>https://mof.gov.ae/wp-content/uploads/2023/11/Cabinet-Decision-No.-100-of-2023-on-Determining-Qualifying-Income-for-the-Qualifying-Free-Zone-Person.pdf</u>](https://mof.gov.ae/wp-content/uploads/2023/11/Cabinet-Decision-No.-100-of-2023-on-Determining-Qualifying-Income-for-the-Qualifying-Free-Zone-Person.pdf)

24. A guide to revenue recognition for SaaS businesses - Stripe,
    accessed March 27, 2026,
    [<u>https://stripe.com/resources/more/a-guide-to-revenue-recognition-for-saas-businesses</u>](https://stripe.com/resources/more/a-guide-to-revenue-recognition-for-saas-businesses)

25. How to account for outcome-based payment arrangements in life
    sciences \| EY - It, accessed March 27, 2026,
    [<u>https://www.ey.com/en_it/insights/life-sciences/how-to-account-for-outcome-based-payment-arrangements-in-life-sciences</u>](https://www.ey.com/en_it/insights/life-sciences/how-to-account-for-outcome-based-payment-arrangements-in-life-sciences)

26. Software as a service –revenue recognition considerations, accessed
    March 27, 2026,
    [<u>https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2024/09/chapter-1-software-as-a-service-revenue-recognition-considerations.pdf.coredownload.inline.pdf</u>](https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2024/09/chapter-1-software-as-a-service-revenue-recognition-considerations.pdf.coredownload.inline.pdf)

27. ifrs-15-revenue-from-contracts-with-customers.pdf, accessed March
    27, 2026,
    [<u>https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2021/issued/part-a/ifrs-15-revenue-from-contracts-with-customers.pdf</u>](https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2021/issued/part-a/ifrs-15-revenue-from-contracts-with-customers.pdf)

28. Revenue Recognition: An IFRS 15 Guide for ... - Viewpoint - PwC,
    accessed March 27, 2026,
    [<u>https://viewpoint.pwc.com/content/dam/pwc-madison/ditaroot/gx/en/pwc/industry/software/revenue-recognition-an-ifrs-15-guide-for-software-and-saas-sellers/assets/Revenue_Recognition_An_IFRS_15_Guide_for_Software_and_SaaS_sellers_2022.pdf</u>](https://viewpoint.pwc.com/content/dam/pwc-madison/ditaroot/gx/en/pwc/industry/software/revenue-recognition-an-ifrs-15-guide-for-software-and-saas-sellers/assets/Revenue_Recognition_An_IFRS_15_Guide_for_Software_and_SaaS_sellers_2022.pdf)

29. Xaas outcome based pricing \| Deloitte Insights, accessed March 27,
    2026,
    [<u>https://www.deloitte.com/us/en/insights/industry/manufacturing-industrial-products/industry-4-0/xaas-outcome-based-pricing.html</u>](https://www.deloitte.com/us/en/insights/industry/manufacturing-industrial-products/industry-4-0/xaas-outcome-based-pricing.html)

30. IFRS 15 in the Spotlight: Variable consideration - BDO, accessed
    March 27, 2026,
    [<u>https://www.bdo.co.uk/en-gb/insights/business-edge/business-edge-2017/ifrs-15-in-the-spotlight-variable-consideration</u>](https://www.bdo.co.uk/en-gb/insights/business-edge/business-edge-2017/ifrs-15-in-the-spotlight-variable-consideration)

31. United Arab Emirates \| UAE Transfer Pricing Solutions \| Crowe UAE,
    accessed March 27, 2026,
    [<u>https://www.crowe.com/ae/services/tax/transfer-pricing</u>](https://www.crowe.com/ae/services/tax/transfer-pricing)

32. OECD Transfer Pricing Guidelines for Multinational Enterprises and
    Tax Administrations 2022, accessed March 27, 2026,
    [<u>https://www.oecd.org/en/publications/oecd-transfer-pricing-guidelines-for-multinational-enterprises-and-tax-administrations-2022_0e655865-en.html</u>](https://www.oecd.org/en/publications/oecd-transfer-pricing-guidelines-for-multinational-enterprises-and-tax-administrations-2022_0e655865-en.html)

33. Transfer Pricing in the UAE - Dentons, accessed March 27, 2026,
    [<u>https://www.dentons.com/en/insights/articles/2024/april/26/transfer-pricing-in-the-uae</u>](https://www.dentons.com/en/insights/articles/2024/april/26/transfer-pricing-in-the-uae)

34. Doing Business in the UAE – Tax and Legal Guide - PwC, accessed
    March 27, 2026,
    [<u>https://www.pwc.com/m1/en/tax/documents/doing-business-guides/dbiu-new.pdf</u>](https://www.pwc.com/m1/en/tax/documents/doing-business-guides/dbiu-new.pdf)

35. UAE's Double Tax Treaties List: Benefits for Expats - Titan Wealth
    International, accessed March 27, 2026,
    [<u>https://titanwealthinternational.com/learn/uae-double-tax-treaties-list/</u>](https://titanwealthinternational.com/learn/uae-double-tax-treaties-list/)

36. China's Double Taxation Avoidance Agreements - China Guide \| Doing
    Business in China, accessed March 27, 2026,
    [<u>https://www.china-briefing.com/doing-business-guide/china/why-china/china-s-double-taxation-avoidance-agreements</u>](https://www.china-briefing.com/doing-business-guide/china/why-china/china-s-double-taxation-avoidance-agreements)

37. UAE Tax Treaties with China - - Dubai - EvershineCPA, accessed March
    27, 2026,
    [<u>https://dxb.evershinecpa.com/uae-tax-treaties-with-china</u>](https://dxb.evershinecpa.com/uae-tax-treaties-with-china)

38. Navigating Double Taxation Agreements (DTAs) from UAE for Global
    Firms - Flying Colour Tax, accessed March 27, 2026,
    [<u>https://www.flyingcolourtax.com/blog/double-taxation-agreements-uae-global-firms/</u>](https://www.flyingcolourtax.com/blog/double-taxation-agreements-uae-global-firms/)

39. AGREEMENT, accessed March 27, 2026,
    [<u>https://treaty.mfa.gov.cn/tykfiles/20181115/1542256052675.pdf</u>](https://treaty.mfa.gov.cn/tykfiles/20181115/1542256052675.pdf)

40. Global tax guide to doing business in the UAE - Dentons, accessed
    March 27, 2026,
    [<u>https://www.dentons.com/en/services-and-solutions/global-tax-guide-to-doing-business-in/uae</u>](https://www.dentons.com/en/services-and-solutions/global-tax-guide-to-doing-business-in/uae)

41. The UAE's Corporate Income Tax regime's impact on M&A transactions
    \| DLA Piper, accessed March 27, 2026,
    [<u>https://www.dlapiper.com/insights/publications/gulf-tax-insights/the-uaes-corporate-income-tax-regimes-impact-on-ma-transactions</u>](https://www.dlapiper.com/insights/publications/gulf-tax-insights/the-uaes-corporate-income-tax-regimes-impact-on-ma-transactions)

42. UAE: Updated guidance on participation exemption and foreign
    permanent establishment exemption - KPMG International, accessed
    March 27, 2026,
    [<u>https://kpmg.com/us/en/taxnewsflash/news/2025/02/tnf-uae-updated-guidance-participation-exemption-foreign-pe-exemption.html</u>](https://kpmg.com/us/en/taxnewsflash/news/2025/02/tnf-uae-updated-guidance-participation-exemption-foreign-pe-exemption.html)

43. Taxability of Foreign-Sourced Income in the UAE - Excellence
    Accounting Services, accessed March 27, 2026,
    [<u>https://www.easmea.com/taxability-of-foreign-sourced-income-in-the-uae/</u>](https://www.easmea.com/taxability-of-foreign-sourced-income-in-the-uae/)

44. IPO in the UAE - Garant Business Consultancy, accessed March 27,
    2026,
    [<u>https://garant.ae/en/insights/ipo-in-the-uae</u>](https://garant.ae/en/insights/ipo-in-the-uae)

45. Tech Startup - your new business as a tech startup in the UAE starts
    here - ADGM, accessed March 27, 2026,
    [<u>https://www.adgm.com/business-areas/tech-startup</u>](https://www.adgm.com/business-areas/tech-startup)

46. Comprehensive Guide to Setting Up Company in ADGM in 2026, accessed
    March 27, 2026,
    [<u>https://taxadepts.com/complete-guide-to-setting-up-holding-company-adgm</u>](https://taxadepts.com/complete-guide-to-setting-up-holding-company-adgm)

47. Setting up in ADGM, accessed March 27, 2026,
    [<u>https://www.adgm.com/setting-up</u>](https://www.adgm.com/setting-up)

48. Setting up with ADGM Frequently Asked Questions (FAQs), accessed
    March 27, 2026,
    [<u>https://www.adgm.com/faqs/setting-up</u>](https://www.adgm.com/faqs/setting-up)

49. Introduction to UAE IPOs - Gibson Dunn, accessed March 27, 2026,
    [<u>https://www.gibsondunn.com/wp-content/uploads/2025/05/WebcastSlides-IPO-and-Public-Company-Readiness-Advance-Planning-for-2025-and-2026-IPOs-Key-Developments-in-the-UK-and-Middle-East-14-MAY-2025.pdf</u>](https://www.gibsondunn.com/wp-content/uploads/2025/05/WebcastSlides-IPO-and-Public-Company-Readiness-Advance-Planning-for-2025-and-2026-IPOs-Key-Developments-in-the-UK-and-Middle-East-14-MAY-2025.pdf)

50. A Legal Guide to Listing on the Abu Dhabi Securities Exchange (ADX),
    accessed March 27, 2026,
    [<u>https://atblegal.com/blog/investment-guide/listing-on-adx-abu-dhabi-securities-exchange/</u>](https://atblegal.com/blog/investment-guide/listing-on-adx-abu-dhabi-securities-exchange/)
