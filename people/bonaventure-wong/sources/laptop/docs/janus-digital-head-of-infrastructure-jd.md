---
type: source
source_type: laptop
title: Janus_Digital_Head_of_Infrastructure_JD
slug: janus-digital-head-of-infrastructure-jd
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.90
original_path: 'C:\Users\bonav\Downloads\Janus JD\JD FEB26\Janus_Digital_Head_of_Infrastructure_JD.docx'
original_size: 33797
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: '2026-06-08T02:04:59Z'
media_count: 1
media_dir: 'people\bonaventure-wong\sources\laptop\docs\_media\janus-digital-head-of-infrastructure-jd'
language: en
sensitivity_reason: "Public-facing job description for Head of Infrastructure role with detailed tech stack information; no personal data."
related: [vault-maintenance-review]
---
> **Related:** data-sovereignty, digital-twin, physics-based-ai

# Janus_Digital_Head_of_Infrastructure_JD

_Extracted from `Downloads/Janus JD/JD FEB26/Janus_Digital_Head_of_Infrastructure_JD.docx` on 2026-06-08._

<img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\janus-digital-head-of-infrastructure-jd/media/d4061a229611f332d500266aed7908437fecb9b3.jpg"

title="Janus Digital Logo" style="width:2.08333in;height:0.83333in"

alt="Janus Digital company logo" />



*Autonomous Intelligence for Real Assets*



Dubai, UAE \| Global Operations



**HEAD OF INFRASTRUCTURE**



**About Janus Digital**



**Company Overview**



Janus Digital is a technology company with global operations based in

the UAE, delivering Autonomous Intelligence for Real Assets. The company

provides an enterprise-grade, AI-powered platform that functions as the

central operating system for intelligent buildings, transforming how

real-world assets are managed, optimised, and operated worldwide.



Founded by Hamad Saeed Al Badi and Bonaventure Wong, Janus Digital was

established to acquire and internationalise our Intelligent Building

Operating System—a mature, fourth-generation technology platform built

on over 15 years of dedicated research and development and more than

\$100 million in invested R&D capital alone.



**Mission**



Janus was founded with the conviction that artificial intelligence

should serve a greater purpose than mere efficiency. Buildings account

for nearly 40% of global energy consumption and carbon emissions, yet

most remain managed by outdated, fragmented systems that react to

problems rather than prevent them. Janus exists to change that—proving

that AI for Good is also good business.



**The Technology: An MRI for Buildings**



Think of Janus as an MRI for buildings and critical infrastructure. The

platform creates millimetre-accurate digital twins of entire

structures—every pipe, wire, and duct—and continuously monitors, in real

time, how energy, water, and air flow through every system.



Traditional building management relies on reactive alerts (after

problems occur), siloed systems (HVAC, lighting, and security that don't

communicate), and manual optimisation (relying on staff to fine-tune

settings and diagnose issues). Janus replaces this entirely with:



- **Predictive Intelligence:** Anticipates maintenance needs days in

  advance, preventing failures before they happen



- **Unified Dashboard:** Integrates all building systems into one

  intelligent view for complete visibility



- **Autonomous AI Optimisation:** Physics-grounded AI making thousands

  of micro-adjustments 24/7



Unlike language-based AI models that can hallucinate, Janus is built on

physics—thermodynamics, pressure dynamics, energy conservation, and

fluid mechanics. The platform is powered by HGTFT (Heterogeneous Graph

Temporal Fusion Transformer), a proprietary forecasting framework

combining Transformer layers for temporal pattern recognition with Graph

Attention layers for physical relationships. Custom metrics penalise

predictions that violate real-world physical laws. The result: 91%

improvement in physical realism compared to standard models. Janus

calculates—it doesn't guess.



**Technology Heritage & Global Platform**



The technology powering Janus is not new—it is battle-hardened.

Development began in 2009, and the platform has evolved through four

generations of continuous refinement, each iteration informed by

real-world deployments across increasingly complex building portfolios

and critical infrastructure.



Janus Digital was established in Dubai as a purpose-built vehicle for

global expansion, housing intellectual property in a common-law

jurisdiction that provides robust IP protection, transparent governance,

and international enforceability.



**The Results: Tangible Impact**



Clients achieve measurable outcomes that compound over time:



- **~29% Energy Cost Savings:** AI-driven efficiency begins immediately

  and grows as the system learns



- **~29% Reduced Staffing Needs:** Automated optimisation frees teams to

  focus on high-value tasks



- **~28% Less Equipment Downtime:** Predictive maintenance prevents

  system failures before they happen



Deployments span Universal Studios theme parks, hospitals, shopping

malls, airports, nuclear plants, power grids, and manufacturing

facilities—more than 10,000 building datasets spanning 253 cities, and

3M+ connected devices.



**Strategic Context: Inheriting and Scaling a Cloud-Edge Collaborative

Platform**



Janus Digital's technology strategy is built on a distinctive Cloud-Edge

Collaborative Architecture utilising a microservices approach, primarily

built on a Java/Spring stack with extensive use of cloud-native

technologies. The Head of Infrastructure will inherit and scale this

battle-tested platform across 50+ global markets while implementing our

'Local but Global' sovereign infrastructure philosophy.



The architecture operates like a currency exchange: each local

infrastructure maintains its own data, models, and compliance posture,

interconnected only through our UAE global hub. This allows us to

respect local data protection standards, mitigate geopolitical risks,

and enable localised AI models while providing a unified global platform

experience.



**Current Technology Stack**



The Head of Infrastructure will be responsible for operating,

optimising, and scaling the following inherited technology stack:



**1. Infrastructure & Orchestration**



- **Container Orchestration:** Kubernetes (K8s) v1.25 for deploying and

  managing services; Rancher v2.7 as the cluster management tool



- **Operating System:** Linux (CentOS), with compatibility for domestic

  Chinese OSs like Kylin V10 and hardware like Huawei Kunpeng 920



- **Cloud Support:** Multi-cloud architecture supporting public clouds

  (Aliyun, Tencent Cloud, Huawei Cloud) and private cloud deployments



**2. Core Databases & Storage (Polyglot Persistence Strategy)**



The platform uses a polyglot persistence strategy, choosing specific

databases for specific data types:



- **Relational Data (Business & Metadata):** MySQL v8.0 stores the

  'Physical World' model (objects, relationships) and business data



- **Time-Series Data (IoT) - Edge:** InfluxDB v1.8.9 for high-frequency

  raw sensor data storage at the Edge



- **Time-Series Data (IoT) - Cloud:** HBase v2.3.5 for massive-scale

  persistent storage of historical IoT data and calculation results



- **Graph Data (Topological Relationships):** Neo4j v5.2.0 handles

  complex relationship queries (e.g., routing water flow through pipes,

  power distribution networks)



- **Caching:** Redis v5.0 for caching business data and real-time 'Twin

  Data' calculations



- **File Storage:** MinIO v8.3.0 as the object storage service for

  documents, images, and BIM models



- **Search:** Elasticsearch v7.10.0 for log analysis and full-text

  search capabilities



**3. Middleware & Message Queues**



- **IoT & High-Throughput Messaging:** Kafka v2.4.1 handles massive

  ingestion of IoT data and acts as the pipe for the streaming

  calculation engine



- **Business Messaging:** RabbitMQ v3.8.30 manages asynchronous

  communication between business microservices



- **IoT Broker:** EMQX at the edge for MQTT message brokerage



- **Service Governance:** Nacos v2.2.0 for service registration,

  discovery, and configuration management; Sentinel for traffic flow

  control and circuit breaking; Spring Cloud Gateway as the API gateway



**4. Backend & Computing**



- **Frameworks:** Spring Boot v2.7 and Spring Cloud Alibaba v2021.0 form

  the core microservices framework



- **Stream Computing:** Apache Flink v1.13 is the engine for 'Twin

  Computing'—processing real-time data streams to calculate virtual

  sensor values and rules



- **Job Scheduling:** XXL-Job handles distributed task scheduling



**5. Frontend & Visualisation**



- **Web Framework:** Vue 3.0 is the primary frontend framework



- **3D Visualisation:** Unity3D and WebGL for rendering 3D digital twin

  models with visual interactivity



- **Build Tools:** Vite for frontend building



**6. AI & Simulation Stack**



- **Physics Simulation:** EnergyPlus for creating synthetic training

  data (digital cousins)



- **Proprietary Models:** HGTFT (Heterogeneous Graph Temporal Fusion

  Transformer)—the core physics-informed AI model



- **LLM Integration:** Fine-tuned versions of DeepSeek (Generative

  Language) and MiniCPM (Multi-modal) for specific tasks



**7. Observability (DevOps)**



- **Monitoring:** Prometheus for metrics collection



- **Visualisation:** Grafana and custom dashboards



- **Tracing:** SkyWalking v9.0.0 for distributed tracing and APM



- **Logging:** ELK Stack (Filebeat, Kafka, Logstash, Elasticsearch,

  Kibana)



**8. IoT Connectivity**



- **Protocols:** Extensive protocol library including Modbus (RTU/TCP),

  BACnet (IP/MSTP), MQTT, OPC UA, KNX, LoRa, M-Bus, and oBIX



**Position Overview**



We seek an exceptional Head of Infrastructure to inherit, operate, and

scale Janus Digital's Cloud-Edge Collaborative platform across our

global 'Local but Global' sovereign deployments. This role owns all

platform engineering, cloud infrastructure, DevOps, Site Reliability

Engineering (SRE), and infrastructure security across sovereign

deployments in 50+ markets worldwide.



Reporting to the Office of the COO, the Head of Infrastructure will

ensure that Janus Digital's platform delivers enterprise-grade

reliability, security, and performance while respecting data sovereignty

requirements in each jurisdiction. This role requires a leader who can

balance operational excellence with rapid scaling, managing 99.99%

availability targets while deploying new market infrastructure within

weeks.



The Head of Infrastructure will work in close partnership with the CTO

organisation (which owns AI/ML platform development and R&D) to ensure

seamless integration between AI capabilities and the underlying

infrastructure that powers them.



**Key Responsibilities**



**Platform Operations & Technology Stack Management**



- Own end-to-end operations of the inherited Cloud-Edge Collaborative

  Architecture across all production environments



- Manage and optimise the Kubernetes v1.25 / Rancher v2.7 container

  orchestration infrastructure for global scale



- Operate the polyglot persistence layer: MySQL v8.0, InfluxDB v1.8.9

  (Edge), HBase v2.3.5 (Cloud), Neo4j v5.2.0, Redis v5.0, MinIO v8.3.0,

  Elasticsearch v7.10.0



- Maintain and scale the messaging infrastructure: Kafka v2.4.1

  (IoT/streaming), RabbitMQ v3.8.30 (business), EMQX (MQTT)



- Support Spring Boot v2.7 / Spring Cloud Alibaba v2021.0 microservices

  and Apache Flink v1.13 stream computing workloads



- Manage service governance stack: Nacos v2.2.0, Sentinel, Spring Cloud

  Gateway



- Ensure infrastructure readiness for AI workloads including HGTFT model

  inference and LLM integrations (DeepSeek, MiniCPM)



**AI-Native Infrastructure Operations**



- Champion AI-native approaches across all infrastructure operations,

  demonstrating how an AI company should manage global platforms



- Deploy AI-powered infrastructure monitoring: intelligent anomaly

  detection, predictive alerting, and automated root cause analysis



- Implement AI-driven capacity planning: demand forecasting, resource

  optimisation, and cost prediction across all sovereign instances



- Leverage AI for automated incident response: intelligent runbook

  execution, self-healing infrastructure, and escalation prediction



- Build AI-powered security operations: automated threat detection,

  vulnerability prioritisation, and compliance monitoring



- Partner with Head of AI Office on enterprise AI tool adoption for

  infrastructure team productivity



**Sovereign Infrastructure Architecture**



- Design and implement 'Local but Global' sovereign infrastructure

  architecture across all operating markets



- Build isolated, compliant infrastructure in each jurisdiction

  connected only through the UAE global hub



- Ensure no cross-border data flows while maintaining unified platform

  capabilities and user experience



- Architect geopolitically resilient infrastructure that can operate

  independently in each jurisdiction if required



- Implement multi-tenant architecture supporting complete data isolation

  between partners within each sovereign instance



- Build edge computing and on-premise deployment capabilities for

  partners requiring complete data locality



- Support expansion to global cloud providers (AWS, Google Cloud, Azure)

  as markets require while maintaining multi-cloud portability from

  current Aliyun/Tencent/Huawei foundation



**Observability & Site Reliability Engineering**



- Operate and enhance the Prometheus + Grafana monitoring stack with

  custom dashboards for platform health



- Manage SkyWalking v9.0.0 distributed tracing for microservices

  performance visibility



- Optimise the ELK Stack (Filebeat → Kafka → Logstash → Elasticsearch →

  Kibana) for log aggregation at global scale



- Establish SRE practices ensuring 99.99% availability across all

  sovereign instances globally



- Define and maintain Service Level Objectives (SLOs), Service Level

  Indicators (SLIs), and error budgets



- Build incident management processes: on-call rotations, escalation

  procedures, and post-incident reviews



- Implement chaos engineering practices validating platform resilience

  and failure recovery



**IoT Infrastructure & Edge Computing**



- Manage infrastructure supporting the extensive IoT protocol library:

  Modbus (RTU/TCP), BACnet (IP/MSTP), MQTT, OPC UA, KNX, LoRa, M-Bus,

  oBIX



- Scale EMQX MQTT broker infrastructure at the edge for high-volume IoT

  data ingestion



- Optimise InfluxDB v1.8.9 edge deployments for high-frequency sensor

  data collection



- Ensure reliable data flow from edge to cloud through Kafka v2.4.1

  streaming infrastructure



- Support edge device management and firmware update infrastructure

  across global deployments



**Platform Engineering and DevOps**



- Build and lead a platform engineering team responsible for developer

  experience, CI/CD pipelines, and infrastructure automation



- Implement Infrastructure as Code (IaC) across all environments using

  Terraform, Pulumi, or equivalent



- Build rapid deployment capabilities enabling new market infrastructure

  to be operational within 4 weeks



- Create partner onboarding automation enabling new partners to go live

  within 48 hours of contract signature



- Implement GitOps workflows ensuring consistent, auditable

  infrastructure changes across all markets



- Build internal developer platform (IDP) improving engineering

  productivity and reducing deployment friction



**Cloud Infrastructure and Cost Management**



- Manage multi-cloud infrastructure across Aliyun, Tencent Cloud, Huawei

  Cloud, and expansion to AWS, Google Cloud, Azure



- Optimise cloud spend while maintaining performance and sovereignty

  requirements—target industry-leading cost efficiency



- Implement FinOps practices: cost allocation, chargeback models, and

  spend visibility across business units



- Build reserved capacity and spot instance strategies balancing cost

  optimisation with availability requirements



**Infrastructure Security**



- Own infrastructure security, ensuring protection of the platform,

  customer data, and AI models across all sovereign instances



- Implement Zero Trust network architecture across all infrastructure

  components and access patterns



- Design and maintain encryption strategies: data at rest, in transit,

  and in use across all jurisdictions



- Implement container security: image scanning, runtime protection, and

  supply chain security



- Ensure infrastructure compliance with ISO 27001, SOC 2 Type II, and

  regional security frameworks



- Build security monitoring and SIEM capabilities with AI-powered threat

  detection across all instances



**Data Sovereignty and Compliance**



- Ensure 100% compliance with data locality requirements in each

  operating market



- Implement technical controls preventing cross-border data flows while

  enabling unified platform experience



- Design data residency architecture meeting GDPR, PDPA, PIPL, UAE Data

  Law, and emerging regulations



- Build audit trails and compliance reporting demonstrating data

  sovereignty adherence to regulators and partners



**Team Leadership and Development**



- Build and lead a global infrastructure team including platform

  engineers, SREs, DevOps engineers, and security specialists



- Recruit world-class infrastructure talent with experience at

  hyperscale technology companies



- Establish infrastructure team structure supporting global operations

  with appropriate regional presence



- Develop infrastructure competency frameworks ensuring team members

  maintain relevant certifications



**Bring and Build: Assembling the Global Infrastructure Team**



- Bring a core team of trusted, senior infrastructure professionals from

  your existing network—engineers you have worked with and whose

  capabilities you can personally vouch for



- Leverage this core team to accelerate time-to-execution: Janus Digital

  cannot afford a 6–12 month hiring cycle before infrastructure delivery

  begins



- Ensure the team you bring covers critical capability gaps: Kubernetes

  at scale, Java/Spring microservices operations, Kafka/Flink streaming,

  polyglot database management, HBase administration, and SRE



**Success Metrics**



- **Platform Reliability:** 99.99% availability across all sovereign

  instances globally



- **Infrastructure Sovereignty:** 100% compliance with data locality

  requirements in each market



- **Deployment Velocity:** New market infrastructure operational within

  4 weeks; new partner live within 48 hours



- **AI-Native Operations:** Measurable efficiency gains from AI-powered

  infrastructure management; 60%+ incidents auto-resolved



- **Cost Efficiency:** Infrastructure cost per building optimised; cloud

  spend within budget with demonstrated savings



- **Security Posture:** Zero significant security incidents; clean audit

  results for infrastructure controls



- **Performance:** Sub-second AI inference latency; platform response

  times meeting SLO targets



- **Scale:** Infrastructure supporting 10,000+ buildings across 50+

  markets without proportional cost increase



**Required Qualifications**



**Experience**



- **PREREQUISITE — Existing Team:** Must have an established team of

  senior infrastructure professionals (minimum 3–5 engineers) ready to

  join Janus Digital. Candidates who cannot bring a core team capable of

  executing from day one will not be considered



- 12+ years of progressive infrastructure/platform engineering

  experience, including 5+ years in leadership roles



- Experience at hyperscale technology companies or global SaaS platforms

  operating similar technology stacks



- Proven track record in building and operating multi-region, globally

  distributed infrastructure at scale



- Experience managing infrastructure teams across multiple geographies

  and time zones



- Background in high-availability systems with demonstrated 99.99%+

  uptime achievement



- Track record implementing data sovereignty and compliance requirements

  across multiple jurisdictions



**Technical Expertise (Required)**



- **Container Orchestration:** Deep expertise in Kubernetes at

  enterprise scale; experience with Rancher or equivalent cluster

  management



- **Java/Spring Ecosystem:** Strong understanding of Spring Boot, Spring

  Cloud microservices architecture and operational requirements



- **Streaming & Messaging:** Experience operating Kafka at scale for

  high-throughput IoT workloads; familiarity with Apache Flink stream

  processing



- **Polyglot Databases:** Experience managing MySQL, Redis,

  Elasticsearch in production; exposure to time-series databases

  (InfluxDB, HBase) and graph databases (Neo4j)



- **Service Governance:** Familiarity with Nacos, Sentinel, or

  equivalent service mesh/governance technologies



- **Observability:** Expertise with Prometheus, Grafana, distributed

  tracing (SkyWalking/Jaeger), and ELK stack



- **Infrastructure as Code:** Strong background in Terraform, Pulumi, or

  CloudFormation; GitOps workflows



- **Cloud Platforms:** Experience with Alibaba Cloud, Tencent Cloud, or

  Huawei Cloud; ability to expand to AWS, Google Cloud, Azure



- **Security:** Knowledge of Zero Trust architecture, container

  security, and compliance frameworks (ISO 27001, SOC 2)



**Leadership Competencies**



- Proven ability to build and lead infrastructure teams across multiple

  locations



- Strong vendor management skills with experience negotiating cloud

  provider agreements



- Excellent communication skills with ability to translate

  infrastructure concepts for business stakeholders



- Strategic thinking balanced with hands-on operational capability



- Enthusiasm for AI-native operations and continuous innovation in

  infrastructure management



**Preferred Qualifications**



- Experience in PropTech, IoT platforms, building automation, or

  operational technology environments



- Background operating infrastructure across Middle East, Asia-Pacific,

  and European markets



- Experience with edge computing and hybrid cloud deployments



- Knowledge of building automation protocols (BACnet, Modbus, MQTT, OPC

  UA, KNX, LoRa, M-Bus, oBIX)



- Experience with XXL-Job or similar distributed task scheduling systems



- Background with Unity3D/WebGL infrastructure requirements for 3D

  visualisation



- Experience supporting EnergyPlus simulation workloads



- Background in AI/ML platform infrastructure: training clusters,

  inference serving, model deployment



- Certifications: CKA (Certified Kubernetes Administrator), cloud

  platform certifications



- Prior experience at companies that scaled from startup to enterprise



**The Opportunity**



This role offers the opportunity to inherit and scale a battle-tested

Cloud-Edge Collaborative platform to global markets. You will not be

building from scratch—you will be taking a proven, fourth-generation

technology stack and deploying it across 50+ sovereign instances while

implementing our 'Local but Global' infrastructure philosophy.



You will work with a sophisticated polyglot architecture spanning

Kubernetes, Java/Spring microservices, Kafka streaming, Apache Flink

computing, HBase at scale, and a comprehensive database ecosystem. Every

architectural decision you make will shape how we scale globally while

respecting local sovereignty requirements.



As Head of Infrastructure, you will pioneer AI-native infrastructure

operations—demonstrating how an AI company should manage its platform.

When partners evaluate our platform reliability, they should see AI

embedded in how we operate.



The successful candidate will join a leadership team committed to

operational excellence, building infrastructure that is simultaneously

local and global, sovereign and connected, reliable and rapidly

scalable—the platform backbone for an AI company transforming the built

environment worldwide.



**Location**



Dubai, UAE (Global Headquarters) with travel to operating markets

(Singapore, Turkey, Spain, UK) and cloud provider engagements as

required (20-30%).



**Application Process**



Qualified candidates should submit:



- Resume/CV demonstrating experience with similar technology stacks

  (Kubernetes, Java/Spring, Kafka, Flink, HBase, polyglot databases)



- Examples of building and operating multi-region, sovereign

  infrastructure at scale



- Perspective on architecting 'Local but Global' infrastructure that

  balances data sovereignty with unified platform capabilities



- Approach to achieving 99.99% availability across geographically

  distributed sovereign instances



- Examples of implementing AI-powered infrastructure operations and

  automation



Janus Digital is committed to building a diverse team. We encourage

applications from candidates of all backgrounds who share our passion

for building world-class infrastructure that powers AI transformation of

the built environment.

## Review status
This page is awaiting stronger evidence or a human answer before it can be linked to a more specific page.
Review ticket: `review/orphans/people-bonaventure-wong-sources-laptop-docs-janus-digital-head-of-infrastructure-jd.md`

Answer is required:
