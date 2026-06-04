---
type: source
source_type: laptop
title: Ayoub_Reda_Head_of_Infrastructure_Assessment_Package.docx
slug: ayoub-reda-head-of-infrastructure-assessment-package-docx
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: "C:\Users\bonav\Downloads\Ayoub_Reda_Head_of_Infrastructure_Assessment_Package.docx.pdf"
original_size: 332134
original_ext: .pdf
category: pdfs
extracted_with: pdftotext
extracted_at: "2026-06-04T12:52:16Z"
language: en
---

# Ayoub_Reda_Head_of_Infrastructure_Assessment_Package.docx

_Extracted from `Downloads/Ayoub_Reda_Head_of_Infrastructure_Assessment_Package.docx.pdf` on 2026-06-04._

JANUS DIGITAL -- Confidential
JANUS DIGITAL
CONFIDENTIAL -- INTERNAL USE ONLY
Candidate Assessment Package
Head of Infrastructure
Ayoub Reda
Pre-Interview Assessment | First-Round Preparation | Offer Rationale Report Date: March 2026
Source: Cander Recruitment
Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 1

JANUS DIGITAL -- Confidential
PART 1 -- PRE-INTERVIEW CANDIDATE ASSESSMENT

Candidate Snapshot
Candidate Applying For Current Role
Previous Roles
Location Experience
Education
Qualifications
Notice Period Current Compensation Desired Compensation Nationality / Status Source

Ayoub Reda
Head of Infrastructure
Sr. Director of Software Engineering, Miral, Abu Dhabi (Jun 2025�Present)
Head of IT Infrastructure & Platforms, BankDhofar, Oman (Feb�Jun 2025) | Head of Infrastructure, Anghami/OSN+, UAE (Jan 2022�Feb 2025) | Head of Engineering, 360alumni, USA (Jan 2020�Dec 2022) | CTO, Freterium (YC 2021), Morocco
Abu Dhabi, UAE
15+ years across software engineering, cloud infrastructure, platform engineering, data & AI
Master in Logistics (Hassan II University, Morocco); BSc Electronics Engineering (Hassan II University)
No formal certifications noted (no CKA, AWS SA, CISSP). Hands-on credentials across Kubernetes, multi-cloud, observability.
3 months (significant -- Janus needs speed)
AED 58,500/month
AED 60,000/month
Moroccan, based in Abu Dhabi
Cander Recruitment

Career Arc & Relevance to Janus Digital
Ayoub Reda presents a strong infrastructure leadership profile with directly relevant experience at enterprise scale. His career trajectory shows a clear progression from full-stack development (2012�2018) through engineering management (2018�2020) to infrastructure and platform leadership (2020�present). The most relevant chapter for Janus is his three years as Head of Infrastructure at Anghami/OSN+ (2022�2025), the Middle East's leading music streaming platform, where he owned and operated cloud infrastructure serving 70+ million users globally on Kubernetes with a full observability stack (Prometheus, Grafana, Datadog), CI/CD pipelines (GitHub Actions), and Infrastructure as Code (Terraform).
His current role at Miral (Jun 2025�present) adds scale: he oversees digital platforms for major Abu Dhabi entertainment assets including Ferrari World, Warner Bros, SeaWorld, Yas Waterworld, the Yas Island app, and Etihad Arena, managing 40+ engineers with full CAPEX/OPEX budget ownership. Before Anghami, he served as CTO at Freterium (Y Combinator 2021), a logistics startup where he built the MVP and scaled the platform, and as

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 2

JANUS DIGITAL -- Confidential
Head of Engineering at 360alumni (USA), where he led a monolith-to-microservices migration and cloud-native transformation. The combination of large-scale Kubernetes operations, multi-cloud strategy (AWS, Azure, GCP), observability platform design, FinOps governance, and team leadership across startups and enterprises makes Ayoub a credible candidate. However, several critical gaps separate his profile from the JD's specific requirements: no IoT/edge computing experience, no experience with Janus's specific tech stack (Spring Cloud Alibaba, Nacos, Sentinel, Apache Flink, Chinese cloud platforms), no polyglot database management at the JD's complexity level (7 database technologies), no experience with building automation protocols, and no evidence of AI/ML infrastructure management (GPU clusters, model training pipelines, LLM serving).
Key Discussion Themes from CV
1. Large-Scale Kubernetes & Cloud Operations -- Strong Match Anghami/OSN+ (70M+ users) provides the clearest evidence of production-scale Kubernetes operations. He led the K8s platform supporting microservices workloads with emphasis on availability, security, and cost efficiency. He implemented Terraform-based IaC, built CI/CD pipelines via GitHub Actions, and ran observability platforms (Prometheus, Grafana, Datadog). At Miral, he now defines the "Infrastructure Blueprint" for multi-asset digital platforms. This maps well to Janus's Kubernetes (K8S v1.25) / Rancher requirement, though Rancher-specific experience is unconfirmed.
2. Multi-Cloud Strategy -- Partial Match He lists AWS, Azure, and GCP across his experience. At BankDhofar, he defined and drove an on-prem-to-cloud migration using multi-cloud strategy. However, Janus's current infrastructure runs on Chinese cloud platforms (Aliyun, Tencent Cloud, Huawei Cloud) with expansion to AWS/Azure/GCP. He has no evidence of Alibaba Cloud, Tencent Cloud, Huawei Cloud experience, nor of managing Chinese hardware (Huawei Kunpeng 920) or Chinese OS variants (Kylin V10). This is a material gap for the transition period.
3. Observability & Monitoring -- Strong Match His observability stack experience (Prometheus, Grafana, Datadog, Loki, Tempo, ELK stack) aligns closely with Janus's observability requirements (Prometheus, Grafana, SkyWalking, ELK). SkyWalking-specific experience is absent but the distributed tracing concept is covered. This is one of his strongest alignment areas.
4. GAP: IoT / Edge Computing -- Not Present The JD's core requirement is managing infrastructure for a Cloud-Edge Collaborative Architecture processing real-time data from millions of IoT devices. Ayoub's career is entirely in web/mobile/streaming application infrastructure. He has no evidence of: IoT protocol management (Modbus, BACnet, MQTT, OPC UA, KNX, LoRa, M-Bus, oBIX), edge computing
Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 3

JANUS DIGITAL -- Confidential
node management, MQTT broker operations (EMQX), edge gateway infrastructure, IoT device lifecycle management, or real-time sensor data processing from physical environments. This is the single largest gap.
5. GAP: Polyglot Database Management at JD Scale Janus requires managing 7 database technologies simultaneously (MySQL, InfluxDB, HBase, Neo4j, Redis, MinIO, Elasticsearch). Ayoub lists MySQL, Postgres, MongoDB, Redis, Cassandra, and Elasticsearch -- 6 technologies, but different ones. He has no evidence of time-series databases (InfluxDB), graph databases (Neo4j), columnar storage (HBase), or object storage (MinIO) at production scale. The mismatch is not just quantity but type: Janus's polyglot strategy is purpose-built for IoT data patterns that Ayoub has not managed.
6. GAP: Stream Processing & Real-Time Computing Janus uses Apache Flink as the core stream computing engine for its Twin Computing platform and XXL-Job for distributed task scheduling. Ayoub has no Apache Flink experience. He lists Kafka and Pub/Sub for messaging, which is relevant, but the real-time stream processing layer that powers Janus's autonomous building optimisation is a distinct competency he lacks.
7. GAP: AI/ML Infrastructure The JD requires managing GPU/accelerator infrastructure for HGTFT model training, EnergyPlus physics simulation, and LLM deployment (DeepSeek, MiniCPM). Ayoub lists MLflow, agentic frameworks, and n8n under Data & AI skills, but provides no evidence of managing GPU clusters, model training pipelines, or model serving infrastructure in production. His AI exposure appears to be at the application/orchestration layer, not the infrastructure/compute layer the JD requires.
8. GAP: Building Automation / PropTech Domain Zero exposure to PropTech, building management systems, energy management, or building automation. His domains are entertainment/media (Miral, Anghami), banking (BankDhofar), logistics (Freterium), alumni engagement (360alumni), and oil & gas SaaS (NL Fisher). While NL Fisher involved sensor-heavy industrial data, it was as a developer, not infrastructure lead.
9. Team Portability -- Untested The JD has a non-negotiable requirement: bring 3�5 senior infrastructure specialists from Day 1 (SRE, DevOps, DBA, cloud architect). Ayoub currently manages 40+ engineers at Miral. Whether any would relocate from Abu Dhabi to Dubai is feasible (short commute) but untested. This must be addressed immediately in the interview.
10. Strengths: FinOps, Budget Ownership & Operational Maturity
Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 4

JANUS DIGITAL -- Confidential
Ayoub has explicit CAPEX/OPEX budget management experience at both Miral and BankDhofar, plus cloud cost optimisation at Anghami. The JD lists cost efficiency (cloud spend declining quarter-over-quarter) as a success metric. His FinOps background is a genuine differentiator that most pure infrastructure candidates lack.

10-Competency Rating Table

Competency Cloud-Edge Platform Architecture
Kubernetes & Container Orchestration
Polyglot Database Management
IoT Connectivity & Protocol Management
Messaging & Stream Processing
AI/ML Infrastructure
Observability & Incident Management
Security, Compliance & Data Sovereignty
Team Leadership & Scaling
AI-Native Mindset & FinOps

Rating

Evidence & Commentary

Moderate

Strong cloud-only experience (AWS, Azure, GCP, Kubernetes). No edge computing. No Chinese cloud platforms (Aliyun, Tencent, Huawei). Cloud side is strong; edge side is a complete gap.

Strong

Production-scale K8s at Anghami (70M+ users). IaC via Terraform. CI/CD via GitHub Actions, ArgoCD. Service mesh (Istio, Traefik). Multi-cluster experience implied. No Rancher specifically.

Moderate

6 database technologies (MySQL, Postgres, MongoDB, Redis, Cassandra, Elasticsearch). Missing time-series (InfluxDB), graph (Neo4j), columnar (HBase), object storage (MinIO). Different stack, not just smaller.

Not Present

Zero IoT experience. No Modbus, BACnet, MQTT, OPC UA, KNX, LoRa, M-Bus, or oBIX. No edge gateway management. No device lifecycle management. This is the largest gap.

Moderate

Kafka, RabbitMQ, Pub/Sub experience confirmed. No Apache Flink. No EMQX (MQTT broker). Messaging is covered; real-time stream computing for IoT is not.

Weak

Lists MLflow, agentic frameworks, n8n. No evidence of GPU cluster management, model training pipelines, or LLM serving infrastructure. AI exposure is application-level, not infrastructure-level.

Strong

Full stack: Prometheus, Grafana, Datadog, Loki, Tempo, ELK. Aligns closely with Janus requirements. SkyWalking-specific is absent but conceptually equivalent.

Good

Embedded security in AWS/K8s/CI-CD at Anghami. Banking-grade compliance at BankDhofar. No specific ISO 27001/SOC 2 infrastructure certification experience. No multi-jurisdiction data sovereignty architecture.

Strong

40+ engineers at Miral. Built teams at 360alumni, Lyve, Freterium. CTO of a YC startup. Clear leadership trajectory across startups and enterprises. Team portability to Janus is the question.

Good

CAPEX/OPEX ownership at Miral and BankDhofar. FinOps governance at Anghami. AI tools in skills list (MCP, A2A, n8n). Supporting AI initiatives at Miral. Operational maturity is strong.

Interview Scorecard (Pre-Interview Baseline)

Competency

Scor e

Rationale

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 5

JANUS DIGITAL -- Confidential

Cloud-Edge Platform Architecture Kubernetes & Container Orchestration Polyglot Database Management IoT Connectivity & Protocols Messaging & Stream Processing AI/ML Infrastructure
Observability & Incident Management Security & Data Sovereignty
Team Leadership
AI-Native Mindset & FinOps
OVERALL

6

Strong cloud. No edge. No Chinese cloud. Half the JD requirement.

8

Production K8s at 70M+ user scale. IaC, CI/CD, service mesh.

Near-direct match.

5

Different 6 databases, not the JD's 7. Missing InfluxDB, Neo4j,

HBase, MinIO.

1

Zero. This is the JD's core domain. Complete gap.

5

Kafka/RabbitMQ yes. No Flink, no EMQX. Missing the real-time IoT

layer.

3

Application-level AI awareness. No GPU/model training/LLM serving

infra.

8

Full Prometheus/Grafana/ELK stack at scale. Strong alignment.

6

Banking compliance + embedded security. No multi-jurisdiction data

sovereignty.

8

40+ engineers. CTO experience. Startup + enterprise. Strong

trajectory.

7

FinOps governance. AI tool awareness. CAPEX/OPEX ownership.

Good.

5.7 Strong cloud/K8s/observability infrastructure leader. Critical gaps in IoT/edge, polyglot databases, stream processing, and AI/ML infrastructure. The JD's core domain (Cloud-Edge IoT platform) is outside his experience. Pool position: 1st (first candidate assessed for this role).

Key Strengths
� Production-scale Kubernetes at 70M+ user scale: Anghami/OSN+ is the most directly relevant infrastructure leadership evidence. He owned availability, security, cost, and CI/CD for a platform at genuine scale. This maps to the Janus K8s/Rancher requirement.
� Full observability stack builder: Prometheus, Grafana, Datadog, Loki, Tempo, ELK. He has built the exact monitoring/observability infrastructure Janus needs, minus SkyWalking (which is conceptually equivalent to distributed tracing he already knows).
� FinOps and budget ownership: CAPEX/OPEX at Miral and BankDhofar. Cloud cost optimisation at Anghami. The JD's cost-per-building declining metric requires exactly this financial governance discipline. Most infrastructure candidates lack this.
� Team leadership across scale: 40+ at Miral, CTO at YC startup, team builder at 360alumni and Lyve. He can lead from both ends of the spectrum. Abu Dhabi to Dubai team portability is geographically feasible.
� Multi-cloud and IaC maturity: AWS, Azure, GCP with Terraform, Ansible, ArgoCD. The globalisation from Chinese clouds to Western clouds is the direction Janus is heading -- his expertise is on the destination side.
� UAE-based with regional stability: Already in Abu Dhabi. No international relocation required. Short commute to Dubai. Understands UAE business culture.

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 6

JANUS DIGITAL -- Confidential
Risk Areas to Probe in Interview
� CRITICAL -- Zero IoT/edge computing experience: The JD's core is Cloud-Edge Collaborative Architecture with 3M+ IoT devices across industrial protocols. He has never managed edge nodes, IoT gateways, MQTT brokers, or device lifecycle infrastructure. This is not a knowledge gap that can be closed in 30 days.
� CRITICAL -- No Apache Flink or real-time stream processing: Janus's Twin Computing engine runs on Flink. He has Kafka experience but not the stream computing layer that powers autonomous building optimisation.
� SIGNIFICANT -- No AI/ML infrastructure at production scale: The JD requires GPU cluster management, HGTFT model training, EnergyPlus simulation, and LLM serving (DeepSeek, MiniCPM). His AI exposure is application-layer, not compute-infrastructure.
� SIGNIFICANT -- Different database paradigm: He knows 6 databases but not Janus's 7. The missing ones (InfluxDB, Neo4j, HBase, MinIO) are IoT-specific data stores. This is not just a technology gap -- it reflects a fundamentally different data architecture worldview.
� MODERATE -- No Chinese cloud platform experience: Janus currently runs on Aliyun, Tencent Cloud, and Huawei Cloud. He would need to manage these alongside the Western clouds he knows. Also no Huawei Kunpeng or Kylin OS experience.
� MODERATE -- 3-month notice period: Janus needs speed. Three months is a significant delay. Must probe negotiability and whether he could start part-time or in an advisory capacity sooner.
� MODERATE -- No PropTech/building domain experience: Entertainment (Miral), music streaming (Anghami), banking (BankDhofar), logistics (Freterium). No buildings, energy, or BMS context. The operational domain is entirely new.
Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 7

JANUS DIGITAL -- Confidential
PART 2 -- FIRST-ROUND INTERVIEW PREPARATION

Recommended Interview Structure

Time

Block

0�10 min Welcome & Context

10�30 min

Cloud & K8s Deep-Dive

30�50 min

IoT & Edge Gap Test

50�65 min
65�80 min

Database & Stream Processing
AI/ML Infra & Team

80�90 min

Candidate Q&A

Focus
Janus overview, AI for Good mission, infrastructure complexity, technology heritage (15 years, 4th-gen platform).
Production K8s scale at Anghami. Multi-cloud strategy. IaC maturity. Rancher experience. Chinese cloud platform awareness.
Conceptual reasoning on edge computing, IoT protocols, MQTT brokerage, device lifecycle. Can he learn this domain? How fast?
Polyglot database strategy. Time-series (InfluxDB) and graph (Neo4j) conceptual understanding. Apache Flink awareness. Real-time processing architecture.
GPU infrastructure experience or vision. Model training pipeline understanding. Team portability: who can he bring? 3-month notice negotiability.
Candidate questions, next steps, practical test briefing.

Led By CTO CTO CTO CTO CTO + HR CTO + HR

CTO-Led Technical Questions

Cloud-Edge Architecture (Core Validation)
Q1: At Anghami you managed cloud infrastructure for 70M+ users. Janus's architecture is fundamentally different: we run a Cloud-Edge Collaborative platform where containerised microservices run on edge nodes inside buildings, communicating with cloud backends across varying network conditions. Walk me through how you would approach managing infrastructure that exists in two places -- the cloud and inside a physical building -- simultaneously.
What this probes: Can he conceptualise edge computing without having done it? Look for: understanding of network unreliability, local compute requirements, edge-cloud synchronisation challenges, and device management at scale. This is the make-or-break question.
Q2: Janus currently runs on Aliyun, Tencent Cloud, and Huawei Cloud. We are globalising to AWS, Azure, and GCP. How would you manage a transition period where both Chinese and Western cloud platforms coexist, with different APIs, compliance frameworks, and tooling?
What this probes: Multi-cloud management beyond theory. He has AWS/Azure/GCP but not Chinese platforms. Look for: abstraction strategies, Kubernetes as the portability layer, and awareness of the regulatory differences (data sovereignty in China vs. UAE vs. EU).

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 8

JANUS DIGITAL -- Confidential
IoT & Edge (Critical Gap Test) Q3: Janus connects 3M+ devices across protocols including Modbus, BACnet, MQTT, OPC UA, KNX, and LoRa. Each building deployment adds hundreds of thousands of data points. You have no IoT infrastructure experience. Be honest: how would you get to competence in this domain, and how long would it take? What this probes: Self-awareness and learning plan. The best answer is honest about the gap and proposes a structured approach (hire an IoT specialist, pair with the existing engineering team, study the protocol stack). Red flag: minimising the gap or claiming IoT is "just another data source."
Database & Stream Processing Q4: Janus uses 7 database technologies, each purpose-selected: MySQL for business data, InfluxDB for time-series sensor data, HBase for historical IoT data, Neo4j for graph relationships (water flow, power networks), Redis for caching, MinIO for object storage, Elasticsearch for search. You've managed MySQL, Postgres, MongoDB, Redis, Cassandra, and Elasticsearch. How would you approach taking ownership of database technologies you haven't operated before -- specifically InfluxDB, Neo4j, and HBase? What this probes: Can he learn new database paradigms quickly? Look for: understanding of why different data shapes need different storage engines, a plan for ramping up (documentation, vendor relationships, hiring specialists), and honesty about the learning curve.
Q5: Our Twin Computing engine runs on Apache Flink, processing real-time data streams to calculate virtual sensor values. You have Kafka experience but no Flink. Describe your understanding of stream processing versus batch processing, and how you would prepare to manage a Flink cluster in production. What this probes: Conceptual understanding of stream processing. Kafka is the ingestion layer; Flink is the computation layer. Does he understand this distinction? Red flag: conflating Kafka Streams with Apache Flink.
AI/ML Infrastructure Q6: Janus trains a proprietary HGTFT model using GPU infrastructure and runs EnergyPlus physics simulations for synthetic data generation. We also serve fine-tuned LLMs (DeepSeek, MiniCPM) in production. Have you ever managed GPU clusters, model training pipelines, or model serving infrastructure? If not, how would you approach this? What this probes: Tests whether his AI skills list reflects infrastructure-level competence or application-level familiarity. Look for: understanding of GPU provisioning, model training vs. inference workloads, cost implications of GPU compute, and MLOps pipeline concepts.
Practical Test Brief
TEST ASSIGNMENT: Infrastructure Globalisation & Cloud-Edge Architecture Plan
Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 9

JANUS DIGITAL -- Confidential
Context Janus Digital operates a Cloud-Edge Collaborative platform currently deployed on Aliyun, Tencent Cloud, and Huawei Cloud, processing real-time data from 3M+ IoT devices across 253 cities. The platform uses Kubernetes (K8S v1.25) with Rancher cluster management, 7 database technologies, Apache Flink for stream processing, Kafka/RabbitMQ/EMQX for messaging, and a full observability stack. We are globalising to 10+ countries in 2026, requiring multi-cloud expansion to AWS/Azure/GCP while maintaining existing Chinese cloud operations.
Deliverable A: Infrastructure Globalisation Roadmap (90 Days) � Days 1�30: Audit existing infrastructure. Map current architecture, identify single points of failure, assess cloud provider dependencies. Define the multi-cloud abstraction strategy for Chinese-to-Western cloud coexistence. � Days 31�60: Design the global deployment architecture. How do you provision a new country (UAE  Singapore  UK  Turkey  Spain) with local data sovereignty compliance? What is the "infrastructure in a box" for each new market? How do you handle edge node deployment in buildings? � Days 61�90: Observability, incident management, and team structure. How do you build 24/7 global coverage? What is your SRE model? How do you achieve the JD's target of 99.99% uptime and <5 min MTTD?
Deliverable B: Cloud-Edge Architecture Concept � Design a high-level architecture diagram showing how data flows from an IoT sensor in a building (edge) through the gateway, messaging layer, stream processing (Flink), database storage, and up to the AI inference engine and dashboard. � Identify which components you are confident managing today and which require learning or specialist hiring. � Propose a team structure (roles, headcount, hiring timeline) to manage this infrastructure globally.
Deliverable C: Technology Gap Mitigation Plan � For each technology in the Janus stack that you have not managed before (InfluxDB, Neo4j, HBase, MinIO, Apache Flink, EMQX, EnergyPlus, DeepSeek/MiniCPM serving), propose a specific mitigation: self-study timeline, specialist hire, vendor partnership, or external advisory. � Be honest about what you can own immediately and what requires support.
Format: PowerPoint or PDF. Maximum 20 slides. Present in 25 minutes with 20 minutes Q&A. Submission deadline: 72 hours from receipt.
Behavioural Questions for HR
Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 10

JANUS DIGITAL -- Confidential
Gap 1: Domain Transfer (Critical) Q1: You've worked in entertainment, music streaming, banking, logistics, and alumni engagement. You have never worked in building management, IoT, or energy. What excites you about this transition, and what do you think will be the hardest part? What this probes: Self-awareness and genuine motivation for the domain shift. Red flag: generic answers about "infrastructure is infrastructure." The JD's IoT/edge/physics layer makes this fundamentally different from web application infrastructure.
Gap 2: Team Portability (Dealbreaker) Q2: The JD requires you to bring 3�5 senior infrastructure specialists from Day 1. You manage 40+ engineers at Miral. Realistically, who could you bring to Janus, and would they relocate from Abu Dhabi to Dubai? What this probes: Binary: if zero, the JD says he's not considered. Abu Dhabi to Dubai is feasible (~90 min commute), so this is more realistic than UK-to-Dubai portability. But must be validated.
Gap 3: Notice Period (Significant) Q3: Your notice period is 3 months. Janus is scaling to 10 countries this year. What is the earliest you could realistically start, and is there any flexibility to reduce the notice period? What this probes: Practical readiness. Three months is a serious delay. Look for: negotiation with current employer, part-time advisory start, weekend overlap period. If truly fixed at 3 months, this may disqualify given Janus's urgency.
Probe: Startup Readiness Q4: You've worked at Miral (massive enterprise), BankDhofar (regulated bank), and Anghami (growth-stage). But also at Freterium (YC startup) and 360alumni (startup). Which environment did you perform best in, and why? What this probes: Janus is a startup scaling at startup speed with enterprise-grade requirements. His CTO experience at Freterium (YC 2021) is the most relevant data point for startup readiness.
Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 11

JANUS DIGITAL -- Confidential
PART 3 -- OFFER RATIONALE

Recommendation
CONDITIONAL ADVANCE TO FIRST ROUND -- SIGNIFICANT GAPS TO TEST
Ayoub Reda is the first candidate assessed for the Head of Infrastructure role. His overall score of 5.7/10 reflects a profile that is strong in conventional cloud infrastructure (Kubernetes, observability, CI/CD, FinOps) but has critical gaps in the JD's core domain: IoT/edge computing, real-time stream processing (Flink), polyglot database management at the JD's specific complexity, and AI/ML infrastructure at the compute layer.
The advance is conditional because the IoT/edge gap is structural, not incidental -- it represents the fundamental difference between web/mobile application infrastructure and physical-world IoT platform infrastructure. The first-round interview must determine whether Ayoub can credibly bridge this gap through learning speed, specialist hiring, and conceptual reasoning, or whether the gap is too large to close within the timeframe Janus requires.
Key decision gate: If his practical test demonstrates a credible, honest technology gap mitigation plan (Deliverable C) and a conceptually sound Cloud-Edge architecture (Deliverable B), the recommendation would upgrade. If he minimises the IoT/edge gap or produces a generic cloud migration plan without addressing the physical-world infrastructure layer, do not proceed.

Strategic Fit Matrix

Janus Requirement

Candidate Evidence

Cloud-Edge Platform Architecture

Strong cloud (AWS/Azure/GCP, K8s, IaC). No edge. No Chinese clouds. Half the requirement.

Kubernetes at Production Scale

70M+ users at Anghami. Multi-cluster, IaC, CI/CD, service mesh. Strong.

Polyglot Database (7 technologies)

6 databases but different ones. Missing InfluxDB, Neo4j, HBase, MinIO. Different paradigm.

IoT Connectivity & Edge Computing

Zero. No protocols, no edge nodes, no device management. Core JD gap.

Stream Processing (Apache Flink)

Kafka/RabbitMQ yes. No Flink. No real-time IoT stream computing.

AI/ML Infrastructure (GPU/LLM)

Application-layer AI. No GPU clusters, model training, or LLM serving.

Observability & Monitoring

Full Prometheus/Grafana/ELK at scale. Strong alignment.

Security & Compliance Banking compliance + embedded security. No multi-jurisdiction data sovereignty.

Team Leadership

40+ engineers. CTO at YC startup. Strong across scale.

Fit Partial Strong Partial
Gap Gap Gap Strong Good Strong

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 12

JANUS DIGITAL -- Confidential

FinOps & Cost Governance
Building Automation Domain
Team Portability (3�5 specialists)

CAPEX/OPEX ownership. Cloud cost optimisation. Genuine differentiator.
Zero. Entertainment, streaming, banking, logistics. No PropTech.
Abu Dhabi  Dubai is feasible. 40+ team gives a pool. Untested.

Strong Gap
Unknown

Six Reasons to Advance (Despite Gaps)

#

Reason

1 Production-scale K8s is the foundation

2 Observability stack is a direct match
3 FinOps discipline is rare and valuable

4 UAE-based with no relocation friction
5 CTO + startup experience validates adaptability
6 Team pool of 40+ provides portability options

Evidence
The JD's infrastructure runs on Kubernetes. His Anghami experience (70M+ users, microservices, K8s, IaC) provides the operational foundation everything else sits on. Without K8s competence, no candidate can succeed.
Prometheus, Grafana, ELK at scale. This is 80% of Janus's monitoring stack. He could take ownership of observability from Day 1 while ramping on IoT-specific monitoring.
CAPEX/OPEX governance, cloud cost optimisation, and budget management at enterprise scale. Most infrastructure candidates are pure technicians. Ayoub brings the financial governance the CFO and CEO will value.
Abu Dhabi to Dubai is a commute, not a relocation. No visa complications, no family upheaval, no 6-week onboarding delay. He can start working immediately upon notice period completion.
Freterium (YC 2021) as CTO proves he can operate in a startup with zero infrastructure and build from scratch. This is different from the Janus role (inheriting mature infra) but demonstrates the right mindset.
Managing 40+ engineers at Miral gives a realistic pool for the 3�5 specialist team requirement. Abu Dhabi  Dubai portability is far more feasible than international relocation.

Risk Mitigations

Risk
Zero IoT/edge experience

Severity Critical

No Apache Flink Significant

No AI/ML infrastructure

Significant

Mitigation
Hire a senior IoT/edge specialist as the #1 team hire. Pair Ayoub with the existing engineering team from the technology heritage company for 60-day knowledge transfer. If practical test shows no conceptual grasp of edge computing, do not proceed.
Flink expertise can be hired. Senior Flink engineer as team hire #2. Ayoub's Kafka experience provides adjacent understanding. Assess conceptual grasp in interview.
Collaborate with the AI team (Li Dung's team at Vatic Labs / the Head of AI). GPU infrastructure can be managed with cloud provider managed services initially (AWS SageMaker, Azure ML). Specialist hire as team hire #3.

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 13

JANUS DIGITAL -- Confidential

Different database paradigm
No Chinese cloud platforms

Moderate Moderate

3-month notice period

Moderate

InfluxDB, Neo4j, HBase are learnable. Vendor training + documentation. Hire a polyglot DBA. His 6-database experience demonstrates ability to manage multiple paradigms.
Janus is moving toward AWS/Azure/GCP. Chinese cloud operations can be co-managed with existing engineering team during transition. This gap shrinks over time as globalisation progresses.
Negotiate with Miral for early release. Propose part-time advisory engagement during notice period. If fixed at 3 months, assess whether Janus can wait or needs an interim solution.

Suggested Offer Structure (Pending Interview Clearance)

Title Location Base Salary
Performance Bonus
Equity Team Budget Start Date Spin-Off Path

Head of Infrastructure, reporting to CTO
Dubai, UAE (commute from Abu Dhabi feasible; no relocation package required)
AED 58,000�62,000/month (current AED 58,500; desired AED 60,000. Match at AED 60,000 if interview validates. Stretch to AED 62,000 only if practical test is exceptional and he brings confirmed team.)
15�20% of base, tied to: uptime (99.99%), MTTD (<5 min), deployment velocity (new market in 2 weeks), cost-per-building reduction, AI adoption in infrastructure operations.
Standard allocation. 4-year vesting with 1-year cliff. Critical for retention in a scaling infrastructure role.
Budget for 3�5 immediate hires. Priority: IoT/Edge Specialist, Flink/Stream Processing Engineer, Polyglot DBA.
3 months from offer acceptance (notice period). Negotiate for earlier start if possible. Consider part-time advisory overlap during notice.
As Janus scales to 60 entities, VP Infrastructure or Global CTO-Infrastructure opportunities emerge. Equity participation provides upside alignment.

Day-by-Day Timeline to Close

Day Day 1
Day 4 Day 5
Day 6

Action
Send practical test brief (72-hour window). Infrastructure Globalisation Roadmap + Cloud-Edge Architecture + Gap Mitigation Plan.
Receive practical test submission.
First round: CTO technical interview (50 min) + practical test presentation (25 min + 20 min Q&A) + HR behavioural (20 min). Total: ~115 min.
Internal debrief: go/no-go. Key question: is the IoT/edge gap addressable through hiring and learning, or is it structural? Reference checks initiated.

Owner HR
Candidate CTO + HR
CTO + CEO

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 14

JANUS DIGITAL -- Confidential

Day 7�8 Day 10

If go: draft offer. Verbal offer from CTO. Emphasise team budget, equity, and scaling opportunity.
Target offer acceptance. Begin notice period. Establish part-time advisory engagement if possible during 3-month notice.

End of Document -- Confidential

HR + CTO HR

Ayoub Reda -- Head of Infrastructure Assessment Package -- Page 15

