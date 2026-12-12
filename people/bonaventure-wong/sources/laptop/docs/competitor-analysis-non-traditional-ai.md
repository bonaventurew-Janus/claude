---
type: source
source_type: laptop
title: Competitor Analysis_ Non-Traditional AI
slug: competitor-analysis-non-traditional-ai
created: 2026-06-20
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.95
original_path: 'C:\Users\bonav\Downloads\Competitor Analysis_ Non-Traditional AI.docx'
original_size: 1661349
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: '2026-06-22T00:53:14Z'
media_count: 4
media_dir: 'people\bonaventure-wong\sources\laptop\docs\_media\competitor-analysis-non-traditional-ai'
language: en
sensitivity_reason: "Public third-party competitive research on non-traditional AI paradigms (physics-informed, causal, embodied, neuromorphic); no Janus deal economics, employee PII, or confidential corporate content."
---
> **Related:** hgtft, physics-based-ai, [[multiphysics-time-series-forecasting]], [[building-generative-operation-simulator]], digital-twin, singapore-first-strategy

# Competitor Analysis_ Non-Traditional AI

_Extracted from `Downloads/Competitor Analysis_ Non-Traditional AI.docx` on 2026-06-22._

# Strategic Analysis of Next-Generation Artificial Intelligence Models: Physics, Causality, Embodiment, and Neuromorphic Paradigms



The artificial intelligence landscape is currently undergoing a massive

structural divergence. While autoregressive architectures trained on

vast textual corpora and large language models (LLMs) continue to

dominate the mainstream technological narrative, their reliance on

purely linguistic, numerical, or superficial pattern-recognition

foundations makes them fundamentally unsuitable for numerous critical

engineering and scientific applications. In domains where strict

physical laws, spatial-temporal dynamics, and explicit cause-and-effect

relationships govern outcomes, a parallel and arguably more disruptive

paradigm shift is occurring. This report provides an exhaustive

competitive and architectural analysis of artificial intelligence models

that eschew pure statistical correlation. Instead, these models operate

on non-Euclidean geometries, enforce thermodynamic conservation laws,

deduce structural causal graphs, actuate within physical environments,

and process event-driven spikes inspired by biological brains.



The scope of this analysis encompasses five distinct computational

arenas that represent the vanguard of non-linguistic artificial

intelligence: Physics-Informed and Geometric Deep Learning

(revolutionizing multiphysics simulation), Advanced Spatial-Temporal

Graph Networks (modeling heterogeneous physical systems), Causal

Artificial Intelligence (pioneering intervention-based decision

architectures), Embodied Artificial Intelligence (scaling robotic

foundation models), and Neuromorphic Computing (powering event-based

edge intelligence).



## The Multiphysics AI Revolution: Neural Operators and Geometric Deep Learning



For decades, the simulation of complex multiphysics systems—spanning

computational fluid dynamics (CFD), finite element analysis (FEA),

electromagnetics, and structural mechanics—has relied heavily on solving

intricate Partial Differential Equations (PDEs) through traditional

numerical methods. These traditional solvers, while exceptionally

accurate, present severe computational bottlenecks. They frequently

require massive high-performance computing (HPC) clusters and days of

processing time to validate a single design iteration.<sup>1</sup> This

operational latency forces engineering teams to limit the number of

design variations they explore. The emergence of artificial intelligence

models engineered specifically for physics-based predictions has

fundamentally altered this workflow, shifting the industry from slow,

iterative validation to real-time generative design space

exploration.<sup>3</sup>



### 



### Foundational Architectures: PINNs, FNOs, and PINOs



The theoretical foundation of physics-based artificial intelligence is

divided into distinct architectural philosophies, each with specific

mathematical advantages and operational limitations. These models do not

merely recognize patterns in data; they learn the underlying governing

equations of the physical universe.



Physics-Informed Neural Networks (PINNs) represent a paradigm where the

governing physical equations, such as the Navier-Stokes equations for

fluid dynamics or Maxwell's equations for electromagnetics, are embedded

directly into the neural network's training loop.<sup>1</sup> This is

achieved by penalizing PDE violations within the loss

function.<sup>5</sup> The network approximates the solution function

directly without requiring a discretized grid. Automatic differentiation

is utilized to compute exact derivatives across scattered collocation

points throughout the physical domain.<sup>1</sup> PINNs excel in

inverse problems and data-sparse regimes.<sup>1</sup> They can operate

with absolutely zero training data by deriving solutions entirely from

the governing equations, acting as a powerful regularizer to recover

unobserved physical quantities from scattered sensor

measurements.<sup>1</sup> Furthermore, they exhibit a property of

failing visibly; if the model struggles to approximate the solution, the

PDE residual spikes, allowing engineers to diagnose the precise spatial

location of the mathematical failure.<sup>1</sup> However, the primary

limitation is the lack of generalization.<sup>1</sup> A PINN solves a

single trajectory for a specific set of boundary and initial

conditions.<sup>1</sup> Any alteration to the geometry or initial state

necessitates a complete retraining of the model.<sup>1</sup>

Additionally, PINNs suffer from spectral bias, natively learning

low-frequency features while struggling to capture high-frequency

phenomena such as shock formations or sharp thermal gradients due to the

optimization difficulties inherent in balancing residual, boundary, and

data loss terms.<sup>1</sup>



To overcome the generalization limitations of PINNs, Fourier Neural

Operators (FNOs) shift the paradigm entirely. Instead of learning a

specific solution trajectory, FNOs learn the infinite-dimensional

mapping—the solution operator—between entire function

spaces.<sup>1</sup> FNOs apply learned linear transformations in the

Fourier domain, capturing global, long-range physical dependencies with

an algorithmic complexity of <img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\competitor-analysis-non-traditional-ai/media/image1.png"

style="width:0.94157in;height:0.27201in" /> rather than the <img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\competitor-analysis-non-traditional-ai/media/image4.png"

style="width:0.55054in;height:0.27008in" /> complexity seen in standard

spatial convolutions.<sup>1</sup> FNOs are inherently

discretization-invariant.<sup>1</sup> This means a model trained on a

low-resolution grid can be evaluated on a high-resolution grid without

retraining, preserving operational flexibility.<sup>1</sup> Once

trained, inference is near-instantaneous, rendering FNOs highly scalable

for parametric sweeps and massive surrogate simulations.<sup>1</sup>

Despite these advantages, FNOs are exceptionally data-hungry, requiring

thousands of solver-generated pairs to learn the mapping, which demands

massive upfront computational costs to generate the initial training

data.<sup>1</sup> Furthermore, they lack inherent physical constraints

during inference. If an FNO is presented with out-of-distribution

inputs, it may produce physically impossible solutions with high

confidence, leading to silent failures that can compromise engineering

integrity.<sup>1</sup>



The Physics-Informed Neural Operator (PINO) represents the synthesis of

the aforementioned paradigms, aiming to capture the strengths of both

while mitigating their respective weaknesses. PINO merges

operator-learning neural architectures with embedded physical law

constraints to derive mesh-free, infinite-dimensional mappings that

rigorously respect underlying physics.<sup>10</sup> By incorporating

both input-output data and the strong enforcement of the governing PDE

as a multi-resolution physics loss, PINOs achieve zero-shot

super-resolution while actively mitigating the silent extrapolation

failures characteristic of standard FNOs.<sup>9</sup> This hybrid

approach utilizes one neural operator model for both equation solving

and operator learning, allowing for instance-wise fine-tuning that

adapts to new boundary conditions with exceptional accuracy.<sup>9</sup>



<img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\competitor-analysis-non-traditional-ai/media/image2.png"

style="width:6.45833in;height:4.86458in" />



### Competitive Landscape of Geometric and Physics-Based AI Platforms



The commercialization of these advanced architectures has triggered an

arms race among traditional Computer-Aided Engineering (CAE) software

vendors and specialized deep-tech startups. The market is bifurcating

into independent 3D deep learning platforms and cloud-native AI

surrogate modules deeply integrated into legacy simulation ecosystems.

This competitive landscape is rapidly evolving as organizations seek to

reduce the time-to-market for complex industrial products.



| **Platform** | **Core Architecture & Methodology** | **Target Industries & Key Advantages** | **Identified Limitations** |

|----|----|----|----|

| **Neural Concept (NCS)** <sup>3</sup> | Geometric Deep Learning (GDL); directly processes raw 3D non-Euclidean mesh data without parametrization. | Automotive, Aerospace. Reduces product development times by up to 75%; evaluates 10,000+ variants in minutes. | High dependency on historical simulation data; requires expensive GPU infrastructure (NVIDIA A100/H100). |

| **Ansys SimAI** <sup>4</sup> | Cloud-native, physics-neutral SaaS utilizing the structural shape itself as input. GPU-accelerated ROMs. | Electronics, Aerospace, General Manufacturing. Boosts performance prediction by 10-100x; strong PLM integration. | Accuracy is directly constrained by the user's willingness to collect and upload massive solver-generated datasets. |

| **Siemens Simcenter PhysicsAI** <sup>15</sup> | Geometric Deep Learning integrated into STAR-CCM+. Built-in geometric similarity metric to flag out-of-distribution designs. | Automotive, Marine, Electronics. 1000x faster than traditional solvers; seamless legacy data ingestion. | Cannot completely replace traditional solvers for final critical validation; high hardware requirements for training. |

| **Altair PhysicsAI** <sup>2</sup> | AI/ML focusing on explicit dynamic simulations (e.g., crash tests, high-speed metal forming) using legacy .h3d files. | Automotive (Crashworthiness), Manufacturing, Defense. Bypasses the need for extremely small time steps required in explicit solvers. | Struggles with generalization to unseen geometries with significant topological changes; requires large DOE investment. |

| **SimScale AI** <sup>4</sup> | Pre-trained AI Foundation Models (e.g., for centrifugal pumps) running on NVIDIA PhysicsNeMo. Purely cloud-native. | Turbomachinery, Energy, HVAC. Zero local hardware requirements; instantaneous design space exploration. | The initial foundation model is heavily restricted to specific component families (e.g., centrifugal pumps only). |

| **Quanscient** <sup>19</sup> | Multiphysics simulation coupling cloud infrastructure with quantum computing algorithms. | R&D, Academic Research. Reduces simulation time significantly by leveraging quantum-cloud architectures. | Still in emerging stages relative to classical deep learning counterparts; high dependency on nascent quantum hardware. |



Neural Concept has established a dominant market position by pioneering

Geometric Deep Learning for industrial applications.<sup>3</sup> Unlike

traditional Convolutional Neural Networks (CNNs) that require regular

grids such as pixels or voxels, the Neural Concept Shape (NCS) platform

directly processes non-Euclidean data structures.<sup>3</sup> It ingests

raw 3D mesh data without the need for feature extraction or parametric

simplification, making it exceptionally versatile across different CAD

software.<sup>3</sup> The core technology utilizes Geometric

Convolutional Neural Networks to predict structural, fluid, and thermal

performance in approximately 30 milliseconds, enabling engineers to

democratize simulation access to non-experts.<sup>3</sup> Neural Concept

currently serves over 70 global OEMs, capturing significant market share

in the automotive sector, including utilization by four out of ten

Formula 1 teams.<sup>3</sup>



Ansys has aggressively entered the space with SimAI, a cloud-native,

physics-neutral Software-as-a-Service application.<sup>4</sup> SimAI

leverages the geometric shape of the design itself as input,

facilitating design exploration even when the structural topology is

completely inconsistent across the training data.<sup>14</sup> The

platform utilizes GPU-accelerated cloud infrastructure to combine

previously generated Ansys or non-Ansys data with generative AI,

specifically targeting computationally heavy projects such as chip

thermal design, where nonlinear, unexpected behavior is

common.<sup>13</sup>



Siemens has embedded its Geometric Deep Learning capabilities directly

into its Simcenter STAR-CCM+ and Hypermesh ecosystems.<sup>15</sup>

Simcenter PhysicsAI learns the relationship between geometry and

physical performance from relatively small historical datasets

containing tens to hundreds of simulations.<sup>15</sup> A critical

differentiating feature of the Siemens offering is its built-in

similarity metric. This feature performs a rigorous geometric similarity

assessment to identify out-of-distribution designs, ensuring engineers

know precisely when they can rely on the AI surrogate and when a

full-fidelity traditional solver run is strictly necessary to prevent

engineering failures.<sup>15</sup>



Altair's approach centers on exploiting historical CAE data to bypass

the severe computational limitations of explicit dynamic

simulations.<sup>2</sup> Traditional explicit solvers, used for

automotive crash tests and high-speed metal forming, require extremely

small time steps for numerical stability, often taking weeks to compute

on massive HPC clusters.<sup>2</sup> Altair PhysicsAI utilizes

historical simulation files to train models capable of predicting

stress, strain, and displacement in seconds with remarkably high

accuracy, achieving error rates as low as 1.006% for displacement in

complex bumper crash simulations.<sup>2</sup>



SimScale has introduced a highly specialized approach by releasing

pre-trained AI Foundation Models tailored for specific component

families, beginning with centrifugal pumps.<sup>4</sup> Powered by the

underlying NVIDIA PhysicsNeMo framework, SimScale AI offers an

out-of-the-box solution where the foundation model serves as a highly

competent baseline.<sup>4</sup> Organizations can subsequently fine-tune

this baseline with their own proprietary datasets.<sup>4</sup> The

platform integrates an orchestration agent with its physics prediction

engine in a purely cloud-native environment, eliminating local hardware

requirements entirely and drastically lowering the barrier to entry for

smaller engineering firms.<sup>4</sup>



### Underlying Infrastructure: NVIDIA Modulus (PhysicsNeMo)



The rapid proliferation of physics-based AI across these commercial

platforms is heavily supported by the foundational infrastructure

provided by NVIDIA. NVIDIA Modulus, which has been recently rebranded as

PhysicsNeMo, is an open-source deep learning framework designed

specifically for developing physics-ML models.<sup>22</sup> Built on

PyTorch, it provides the underlying mathematical architecture for the

PINNs, FNOs, PINOs, and DeepONet implementations utilized by downstream

commercial entities.<sup>23</sup>



PhysicsNeMo addresses critical scaling challenges by incorporating

advanced mathematical features. These include Selective Equations Term

Suppression (SETS), which allows the framework to handle widely varying

scales within a single multiphysics system, and causal weighting schemes

that mitigate bias in continuous-time PINNs for transient

problems.<sup>24</sup> Furthermore, the integration of FuncTorch enables

vastly accelerated gradient calculations during training, significantly

reducing the compute time required to develop these massive surrogate

models.<sup>24</sup> The framework's inherent flexibility also enables

tight coupling with conventional numerical solvers, such as the

open-source OpenFOAM, allowing for complex conjugate heat transfer and

multiphase flow applications where AI and traditional physics solvers

run in tandem.<sup>25</sup>



## Earth Systems and Spatial-Temporal Heterogeneous Graph Networks



While models operating in the multiphysics space excel at bounded

geometric simulations, a separate class of non-linguistic AI has emerged

to handle vast spatial-temporal networks. These networks, which include

global meteorological systems, urban traffic grids, and heterogeneous

industrial facilities, require models that can interpret the complex

flow of information across space and time simultaneously.



### Global Meteorological Modeling: DeepMind GraphCast



The application of non-linguistic AI reaches its zenith in global

meteorological forecasting. Traditional Numerical Weather Prediction

(NWP), such as the European Centre for Medium-Range Weather Forecasts

(ECMWF) Integrated Forecasting System (IFS), relies on deductive

inference.<sup>27</sup> These systems explicitly solve atmospheric

primitive equations on massive supercomputers, a process that is highly

accurate but computationally exorbitant.<sup>27</sup> Google DeepMind's

GraphCast has successfully established a disruptive inductive paradigm,

utilizing a multi-scale graph neural network trained on four decades of

ERA5 reanalysis data to learn the non-linear spatiotemporal dynamics of

the Earth system directly, bypassing explicit physics equations

entirely.<sup>27</sup>



GraphCast operates on a highly detailed 0.25-degree latitude-longitude

grid, which equates to approximately 25 by 25 kilometers at the

equator.<sup>28</sup> Utilizing a sophisticated

encoder-processor-decoder architecture, it requires only two atmospheric

states as input: the weather state from six hours prior and the current

state.<sup>29</sup> From these inputs, it generates a highly accurate

10-day forecast in under one minute utilizing a single TPU

v4.<sup>29</sup> Extensive validation confirms that GraphCast

consistently outperforms deterministic NWP baselines across numerous

atmospheric variables, pressure levels, and extreme event

characterizations, such as precise cyclone tracking.<sup>27</sup> The

operational advantage is profound; the inference process delivers

predictions at a speed several orders of magnitude faster and at a

fraction of the computational cost of traditional

supercomputing.<sup>27</sup>



### Modeling Heterogeneous Topologies: The HGTFT Architecture



While GraphCast processes relatively homogeneous global atmospheric

grids, many physical systems are highly heterogeneous. Systems such as

industrial manufacturing facilities, complex HVAC networks, and smart

buildings comprise diverse physical entities—including environmental

sensors, thermal zones, fluid pumps, and cooling towers—that interact

through varied topological relationships over time.<sup>32</sup>

Standard multivariate time-series transformers or homogeneous graph

networks fail to capture the distinct physical semantics and varying

temporal dynamics of these environments.<sup>32</sup>



The Heterogeneous Graph Temporal Fusion Transformer (HGTFT) represents a

state-of-the-art paradigm designed explicitly for time-series

forecasting in these complex multiphysics systems.<sup>32</sup> The

architecture directly addresses the critical challenge of semantic

entanglement, where different physical interactions—such as

thermodynamic heat transfer versus electrical control signaling—require

distinct computational treatment to avoid predictive

degradation.<sup>32</sup>



The mechanics of the HGTFT architecture are highly specialized. Unlike

generic time-series models that treat all data streams equally, HGTFT

tokenizes every physical object as a discrete node with unique static

attributes and dynamic variables.<sup>32</sup> It employs Variable

Selection Networks (VSNs), heavily modulated by Gated Residual Networks

(GRNs) featuring Exponential Linear Units (ELUs), to intelligently

filter and fuse these high-dimensional heterogeneous inputs into a

unified latent space embedding.<sup>32</sup> To handle the massive scale

differences between variables, such as comparing airflow volume in cubic

meters to temperature in Celsius, the system applies Multi-Instance

Normalization. This technique secures consistent scaling boundaries

based specifically on the 10th and 90th percentiles of historical

variations for each specific entity.<sup>32</sup>



For structural modeling, HGTFT distinguishes edge relations explicitly

rather than grouping all neighbor nodes uniformly. It employs distinct

Bidirectional LSTM (BiLSTM) encoders for intra-relation aggregation,

preserving the specific physical context of the

interaction.<sup>32</sup> Subsequently, a multi-head graph attention

mechanism dynamically assigns importance scores to different interaction

types, effectively fusing these features into a final spatial-temporal

representation.<sup>32</sup>



Furthermore, to ensure predictions do not violate fundamental

thermodynamic laws, the HGTFT supervised fine-tuning pipeline

incorporates highly specialized loss functions that extend beyond

standard error metrics. The Reasonableness Checks Score (RCS) actively

penalizes predictions that breach physical state bounds or energy

conservation principles.<sup>32</sup> The Correlation-Based Score (CBS)

maintains the statistical relationships between coupled variables, and

Frequency Domain Similarity (FDS) utilizes Fourier transforms to

strictly align the spectral characteristics of the predictions with

ground truth physical data.<sup>32</sup>



### Pre-training Methodologies: STD-MAE



In parallel with the development of architectures like HGTFT, the

Spatial-Temporal-Decoupled Masked Autoencoder (STD-MAE) framework

addresses the exceptionally high cost of acquiring labeled data in

large-scale sensor networks, such as urban traffic grids and vast energy

distribution networks.<sup>34</sup> STD-MAE utilizes a self-supervised

pre-training paradigm that fundamentally alters how models learn spatial

and temporal heterogeneity by completely decoupling spatial and temporal

masking processes.<sup>36</sup>



By forcing separate masked autoencoders to reconstruct the masked

temporal sequences and the masked spatial topologies independently, the

model generates highly robust, context-rich representations without the

interference of coupled masking artifacts.<sup>37</sup> These

high-fidelity representations can subsequently be injected into

arbitrary downstream predictors—such as Graph WaveNet, DCRNN, or

MTGNN—without altering their core structural architecture.<sup>35</sup>

This decoupled pre-training methodology significantly augments

prediction accuracy across complex spatiotemporal forecasting

benchmarks, effectively mitigating the spatiotemporal mirage phenomenon

where similar input series lead to vastly dissimilar future

values.<sup>35</sup>



<img

src="C:\Users\bonav\janus\prime-radiant\people\bonaventure-wong\sources\laptop\docs\_media\competitor-analysis-non-traditional-ai/media/image3.png"

style="width:6.45833in;height:6.59375in" />



## Causal Artificial Intelligence: Transitioning from Correlation to Intervention



The overwhelming majority of modern machine learning, including highly

advanced deep neural networks and transformers, operates on the

principle of statistical correlation. These models identify patterns in

historical data to map inputs to outputs. However, this associative

logic is fundamentally flawed in enterprise and scientific

decision-making environments where understanding the underlying

mechanism is paramount. Purely predictive models cannot accurately

simulate counterfactuals or determine the precise effect of a deliberate

intervention in a complex system. Causal Artificial Intelligence bridges

this critical gap by employing structural causal models (SCMs), causal

graphs, and counterfactual reasoning to determine exactly why an event

occurred and how an intentional intervention will alter future

states.<sup>38</sup>



### The Maturation of the Causal AI Landscape



The Causal AI sector is rapidly maturing, moving aggressively from

academic theory to enterprise-grade operating systems designed to

optimize highly complex operations, including supply chain routing,

retail pricing elasticity, and the design of advanced biomedical

trials.<sup>39</sup> This sector is characterized by specialized

deep-tech firms prioritizing logic and inference over pure data volume.



| **Company** | **Core Platform & Focus** | **Key Technological Methodologies** | **Target Applications** |

|----|----|----|----|

| **causaLens** <sup>40</sup> | **decisionOS:** Enterprise operating system for cause-and-effect reasoning. | Causal Decision Trees (CLDTs) with linear leaves; autonomous causal discovery algorithms. | Financial fraud reduction, retail pricing, manufacturing optimization, grounding LLMs. |

| **Geminos** <sup>38</sup> | **Causeway:** Low-code platform for Causal Digital Twins. | Simulates interventions and counterfactuals using integrated domain knowledge and causal graphs. | Logistics, supply chain risk management, operations research. |

| **Databricks** <sup>45</sup> | Unified data intelligence platform facilitating Causal AI. | Native integration with popular open-source causal libraries (e.g., DoWhy) within a massive data ecosystem. | General enterprise data science, cross-functional collaboration. |

| **Causal-rnb** <sup>44</sup> | **Ari platform:** Cloud-based augmented intelligence. | Leverages causal ML techniques to simplify complex systemic troubleshooting. | Industrial sector optimization, complex manufacturing. |

| **IBM Research** <sup>39</sup> | Biomedical causal inference research initiatives. | Uncovering causal relationships between gene expression, protein function, and disease progression. | Drug target discovery, clinical trial design, synthetic control trials. |



causaLens is the dominant pioneer in this sector, having launched

decisionOS, which is recognized as the first enterprise operating system

dedicated entirely to cause-and-effect reasoning.<sup>40</sup> The

technological framework of decisionOS is built on integrating human

domain expertise with autonomous causal discovery algorithms, mapping

the underlying causal structure of a business environment without

relying strictly on massive historical datasets.<sup>42</sup> The

platform utilizes proprietary Causal Decision Trees (CLDTs) equipped

with causal regularization.<sup>43</sup> This regularization forces the

machine learning model to respect the established causal graphs, thereby

preventing the system from overfitting to spurious statistical

correlations.<sup>43</sup> Furthermore, the leaves of these trees can be

fitted with linear models, which maintains high explainability—a

critical requirement for regulatory compliance in 2026-06-09-finance-payroll-budget-control-cayman-treasury and

healthcare.<sup>43</sup>



The operational integration of such systems allows enterprises to

evaluate dynamic scenarios and optimize actions rather than merely

forecasting them passively.<sup>40</sup> In the financial sector,

causaLens has demonstrated the capability to accelerate battle-ready

model development by up to 30x and reduce the total burden of fraud by

approximately 70%.<sup>41</sup> This is achieved by moving beyond

superficial pattern matching to understanding the fundamental causal

drivers of fraudulent behavior.<sup>41</sup> Additionally, decisionOS

provides robust frameworks to "ground" Large Language

Models.<sup>46</sup> By allowing LLMs to query causal graphs, the AI can

reason about cause-and-effect relationships and answer complex

operational questions reliably, severely mitigating the hallucination

risks inherent in purely linguistic models.<sup>46</sup>



While causaLens provides a broad operating system, several challengers

and niche platforms are establishing strong footholds. Geminos offers

the Causeway platform, a powerful low-code environment focused heavily

on developing Causal Digital Twins to ascertain the root causes of

systemic events in logistics and operations.<sup>44</sup> Causal-rnb

provides augmented intelligence tailored specifically for resolving

complex supply chain and heavy industrial sector problems using causal

ML.<sup>44</sup> Furthermore, while not a dedicated Causal AI startup,

Databricks provides the unified data infrastructure necessary for causal

implementations at scale, offering native, highly optimized integration

with major open-source causal libraries like DoWhy.<sup>45</sup>



In specialized scientific domains, Causal AI is driving massive

transformations. Pharmaceutical companies and biomedical researchers,

led by institutions like IBM Research, use causal inference to discover

new drug targets and accelerate drug repurposing.<sup>39</sup> Standard

computational biology approaches often rely on statistical associations

that are plagued by confounding factors. Causal methods, however,

identify true biological drivers of disease.<sup>39</sup> This

technology enables synthetic control trials, where real-world

observational data mimics a randomized controlled trial when actual

physical trials are infeasible, and facilitates counterfactual

simulations that predict patient responses under unobserved treatment

regimens.<sup>39</sup>



## Embodied Artificial Intelligence: Foundation Models for the Physical World



Embodied AI represents the profound convergence of machine learning,

multi-modal perception, and physical actuation. The objective of this

field is to develop Robotic Foundation Models (RFMs)—specifically

Vision-Language-Action (VLA) models—capable of generalizing across

diverse physical environments, unstructured tasks, and entirely

different robot morphologies.<sup>47</sup> This marks a radical

departure from traditional robotics, which relies almost exclusively on

rigid, hand-coded control programs tailored to highly structured,

immutable environments like automotive factory assembly

lines.<sup>49</sup> Embodied AI requires the model to understand

physics, geometry, and spatial reasoning natively.



### The Data Challenge and the Autonomy Flywheel



The critical barrier to scaling Embodied AI, and what separates it

fundamentally from LLMs, is the severe scarcity and extreme cost of

acquiring real-world physical data. Unlike text or digital images that

can be scraped effortlessly from the internet in the billions, gathering

a single high-quality manipulation demonstration requires physical

hardware, a complex task setup, and a highly trained human

teleoperator.<sup>49</sup> A single demonstration takes significant time

to collect, and at scale, acquiring tens of thousands of demonstrations

for a single task can cost hundreds of thousands of dollars in operator

time and hardware degradation.<sup>49</sup>



To circumvent this massive bottleneck, the industry has universally

adopted the data flywheel strategy.<sup>49</sup> In this paradigm,

robots are deployed autonomously in the real world to perform tasks.

When they inevitably fail or encounter edge cases, a human teleoperator

intervenes seamlessly to correct the action in real-time.<sup>49</sup>

This specific correction is recorded as exceptionally high-value

training data, the policy is rapidly retrained, and the robot is

redeployed.<sup>49</sup> Each cycle geometrically improves the policy

while driving down the intervention rate, generating better data more

cheaply, closely mirroring the autonomous driving data pipelines

pioneered by Tesla.<sup>49</sup>



Furthermore, the paradigm of cross-embodiment training is proving highly

effective at generalizing physical laws. The Google DeepMind-led Open

X-Embodiment initiative aggregated over one million episodes of

manipulation data across 22 different robot platforms and 527 unique

skills.<sup>49</sup> By training on this highly diverse dataset,

researchers demonstrated that VLA models learn fundamental physical

concepts—such as gravity, friction, and spatial manipulation—far better

when trained on diverse hardware rather than a single, isolated robot

type.<sup>49</sup>



### Architectural Infrastructure and Market Leaders



The hardware and software infrastructure required to train VLA models

differs fundamentally from standard generative AI used for language or

image synthesis. It requires a sophisticated tripartite computing

architecture: massive supercomputers to train the overarching VLA

models, high-fidelity physical simulators to generate synthetic

reinforcement learning environments, and highly efficient edge-computing

units deployed directly on the robot for real-time inference under

extreme physical power constraints.<sup>50</sup>



NVIDIA currently dominates the infrastructure layer for Embodied AI. The

company provides a fully integrated stack: DGX systems for massive model

training, Isaac platforms and Omniverse for high-fidelity physical

simulation, and Jetson AGX architectures tailored specifically for edge

deployment on autonomous machines.<sup>50</sup> Google DeepMind leads

the algorithmic frontier, developing highly capable models like RT-2

(Robotic Transformer 2) and Gemini Robotics, while heavily spearheading

the Open X-Embodiment datasets to establish industry

standards.<sup>47</sup> Concurrently, Physical AI OEMs such as Figure

AI, 1X Technologies, Boston Dynamics (partnered strategically with

Toyota Research Institute), and Tesla are actively building the

extensive data flywheels and humanoid hardware platforms required to

execute these foundation models in unpredictable, generalized

environments.<sup>48</sup>



## Neuromorphic Computing: Biologically Inspired Hardware Paradigms



As physical AI, robotics, and edge sensors proliferate globally, the

energy requirements of traditional Von Neumann computing architectures

and standard GPU clusters have become entirely unsustainable for

continuous, remote deployment. Neuromorphic computing addresses this

critical limitation by developing silicon architectures inspired

directly by the structure and function of the biological brain,

specifically leveraging event-driven processing and spiking neural

networks (SNNs).<sup>53</sup>



### Event-Driven Processing vs. Clock-Driven Computation



In standard artificial intelligence accelerators (GPUs and TPUs), data

is processed synchronously according to a rigid system clock. This means

energy is consumed constantly, regardless of the actual information

content being processed at any given microsecond. Neuromorphic chips

utilize asynchronous, event-driven processing; computation and power

consumption occur strictly when a sensory event triggers a neural

spike.<sup>54</sup> Furthermore, neurons share data locally and only on

a need-to-know basis, entirely eliminating the massive, energy-intensive

data transfers between memory blocks and the CPU, which constitutes the

bulk of power consumption in traditional computing

architectures.<sup>54</sup>



### Commercial Leaders and Hardware Architecture



The neuromorphic hardware landscape is characterized by a mix of

established semiconductor giants and highly specialized startups pushing

the boundaries of analog and event-driven computation.



| **Company** | **Neuromorphic Architecture / Chip** | **Core Technologies & Operational Focus** | **Target Applications** |

|----|----|----|----|

| **BrainChip** <sup>53</sup> | **Akida Processor** (AKD1000 / AKD2000) | 30mW power envelope; uses Rank Order Coding (ROC). MetaTF software suite for ANN-to-SNN conversion. | Smart sensing, keyword spotting, edge AI, gesture recognition. |

| **Intel Labs** <sup>57</sup> | **Loihi** / Intel Neuromorphic Research Community | Advanced spiking network research architectures; highly experimental multichip scaling. | Next-generation intelligent devices, academic and government research. |

| **Qualcomm** <sup>57</sup> | **Zeroth Processor** | Brain-inspired computing integrated into standard mobile processing architectures for fixed cognition. | Mobile edge devices, real-time data processing, IoT. |

| **TDK Corporation** <sup>58</sup> | **Spin-memristor** (Spintronics & MRAM) | Claims potential for 99% AI power reduction by combining spintronics with neuromorphic layouts. | Ultra-low power embedded systems, advanced sensor integration. |

| **Innatera** <sup>59</sup> | Analog Neuromorphic Processor | Utilizes continuous-time analog computing rather than digital spikes for extreme efficiency. | Ultra-low-power spiking neural processors specifically for sensor devices. |

| **SynSense** <sup>59</sup> | High-speed neuromorphic chips | Integrates sensing and computation directly to deliver ultra-low-latency AI solutions. | Bio-signals, smart cameras, auditory systems. |

| **Vivum Computing** <sup>59</sup> | Biologically-inspired dynamic neural models | Leverages spiking networks and FPGAs to deliver real-time autonomous intelligence. | Uncrewed systems, robotics, edge autonomy. |



BrainChip is a prominent commercial leader with its Akida

ultra-low-power neuromorphic processor series.<sup>53</sup> The

architecture of Akida is highly specialized; it operates at a remarkably

low power envelope of approximately 30 milliwatts, making it ideal for

battery-powered edge devices.<sup>53</sup> It converts continuous

inputs, such as video pixels or audio waveforms, into discrete events

and processes them using Rank Order Coding (ROC) rather than the

standard Leaky Integrate-and-Fire (LIF) dynamics.<sup>53</sup> The

architecture supports highly configurable synapses with 8MB of SRAM,

accelerating Convolutional Neural Networks (CNNs), Vision Transformers

(ViTs), and proprietary Temporal Event-based Neural Nets (TENNs)

natively.<sup>53</sup> Crucially, the chip supports on-chip continual

learning at the edge, allowing deployed models to adapt locally to new

stimuli without requiring cloud connectivity or massive retraining

cycles.<sup>53</sup>



To drastically lower the barrier to entry for engineers accustomed to

standard deep learning, BrainChip provides the MetaTF software

framework.<sup>53</sup> This framework allows engineers to train

standard Keras models in TensorFlow as they normally would.<sup>53</sup>

The software pipeline automatically quantizes the weights down to 1, 2,

4, or 8 bits, performs rigorous weight calibration to recover accuracy,

and uses specific conversion tools (CNN2SNN) to transform the standard

Artificial Neural Network into a Spiking Neural Network fully compatible

with the Akida hardware.<sup>53</sup>



The broader industry is also heavily invested in this paradigm shift.

Intel Labs drives the Intel Neuromorphic Research Community (INRC) and

continues to iterate on the Loihi architectures for advanced spiking

operations.<sup>57</sup> Qualcomm developed the Zeroth processor,

seeking to integrate brain-inspired computing for fixed cognition tasks

directly into mobile edge devices.<sup>57</sup> TDK Corporation is

actively pushing the physical boundaries of the hardware by developing

spin-memristor technology utilizing Spintronics and MRAM, claiming a

potential 99% reduction in AI power consumption.<sup>58</sup>



Concurrently, a robust ecosystem of startups is targeting specific

niches within the neuromorphic space. Innatera is bypassing digital

spikes entirely to develop ultra-low-power processors utilizing analog

computing for sensor arrays.<sup>59</sup> Aspirare Semi is building

analog AI accelerators specifically geared toward sustainable computing

in data centers, while SynSense focuses on high-speed chips that

integrate sensing and computation directly for smart cameras and

auditory systems.<sup>59</sup> Companies like Vivum Computing and

Neurobus are applying these biologically inspired dynamic networks to

highly complex uncrewed systems and space exploration hardware,

respectively.<sup>59</sup>



## Conclusion



The artificial intelligence ecosystem extends vastly beyond the

generative capabilities of language models and standard numerical

pattern recognition. As industries increasingly demand highly precise

physical simulations, resilient physical automation, transparent

enterprise decision-making, and sustainable edge computing, distinct and

highly specialized new paradigms have matured to meet these rigorous

requirements.



Physics-Informed Neural Networks, Fourier Neural Operators, and

Geometric Deep Learning platforms have fundamentally restructured the

engineering simulation landscape. They collapse computational validation

timelines from days to mere milliseconds, unlocking generative physical

design at an unprecedented scale. Concurrently, Heterogeneous Graph

Transformers and decoupled spatial-temporal masking techniques are

proving uniquely capable of managing the chaotic temporal dynamics of

vast, interconnected infrastructure systems, from global weather

patterns to urban energy grids. In the realm of high-stakes enterprise

strategy, Causal AI has introduced necessary mathematical rigor,

allowing systems to propose interventions and evaluate counterfactuals

rather than merely extrapolating historical correlations. Finally, the

actual physical deployment of these intelligent systems into the real

world is being realized through the convergence of Embodied AI

foundation models and hyper-efficient, brain-inspired Neuromorphic

hardware. Together, these technologies do not merely process human

knowledge or language; they actively simulate, manipulate, and optimize

the fundamental mechanics of the physical world.



#### Works cited



1.  PINNs and Neural Operators: Two Competing Visions of Scientific AI

    ..., accessed June 20, 2026,

    [<u>https://pub.towardsai.net/pinns-and-neural-operators-two-competing-visions-of-scientific-ai-c5be098aa2c5</u>](https://pub.towardsai.net/pinns-and-neural-operators-two-competing-visions-of-scientific-ai-c5be098aa2c5)



2.  Altair Physics AI - Revolutionizing Explicit Dynamic Simulations

    ..., accessed June 20, 2026,

    [<u>https://www.cyient.com/whitepaper/altair-physics-ai-revolutionizing-explicit-dynamic-simulations-cyient</u>](https://www.cyient.com/whitepaper/altair-physics-ai-revolutionizing-explicit-dynamic-simulations-cyient)



3.  Volume 28. Neural Concept: AI-First 3D Deep Learning ... - AI PAUL,

    accessed June 20, 2026,

    [<u>https://www.paulncompanies.com/post/volume-28-neural-concept-ai-first-3d-deep-learning-platform-transforming-engineering-design-vs-tr</u>](https://www.paulncompanies.com/post/volume-28-neural-concept-ai-first-3d-deep-learning-platform-transforming-engineering-design-vs-tr)



4.  The first AI Foundation Model for Pump Simulation \| SimScale,

    accessed June 20, 2026,

    [<u>https://www.simscale.com/blog/the-first-ai-foundation-model-for-pump-simulation-with-nvidia/</u>](https://www.simscale.com/blog/the-first-ai-foundation-model-for-pump-simulation-with-nvidia/)



5.  Neural Operator: Is data all you need to model the world? An insight

    into the paradigm of data-driven scientific ML - arXiv, accessed

    June 20, 2026,

    [<u>https://arxiv.org/html/2301.13331v3</u>](https://arxiv.org/html/2301.13331v3)



6.  Review of Physics-Informed Neural Networks: Challenges in Loss

    Function Design and Geometric Integration - MDPI, accessed June 20,

    2026,

    [<u>https://www.mdpi.com/2227-7390/13/20/3289</u>](https://www.mdpi.com/2227-7390/13/20/3289)



7.  Physics-Informed Neural Networks and Neural Operators for Parametric

    PDEs: A Human-AI Collaborative AnalysisWhile artificial intelligence

    (AI) demonstrates significant potential for accelerating scientific

    research, this work represents, to our knowledge, the first

    AI-collaborative survey in the AI for PDEs domain. It has been

    submitted to the AI Track (Research Generated - arXiv, accessed June

    20, 2026,

    [<u>https://arxiv.org/html/2511.04576v1</u>](https://arxiv.org/html/2511.04576v1)



8.  MACHINE LEARNING ON FUNCTION SPACES \# NEURAL OPERATORS, accessed

    June 20, 2026,

    [<u>https://icml.cc/media/icml-2024/Slides/35235.pdf</u>](https://icml.cc/media/icml-2024/Slides/35235.pdf)



9.  Paper Insights: Fourier Neural Operators and Physics-Informed Neural

    Operators \| by Shanmuka Sadhu \| Apr, 2026 \| Medium, accessed June

    20, 2026,

    [<u>https://medium.com/@shanmuka.sadhu/paper-insights-fourier-neural-operators-and-physics-informed-neural-operators-735e05dc5dc9</u>](https://medium.com/@shanmuka.sadhu/paper-insights-fourier-neural-operators-and-physics-informed-neural-operators-735e05dc5dc9)



10. Physics-Informed Neural Operators - Emergent Mind, accessed June 20,

    2026,

    [<u>https://www.emergentmind.com/topics/physics-informed-neural-operators-pinos</u>](https://www.emergentmind.com/topics/physics-informed-neural-operators-pinos)



11. Physics-Informed Neural Operator (PINO) - Emergent Mind, accessed

    June 20, 2026,

    [<u>https://www.emergentmind.com/topics/physics-informed-neural-operator-pino</u>](https://www.emergentmind.com/topics/physics-informed-neural-operator-pino)



12. Neural Concept marks exceptional growth in 2023, expanding customer

    base, accessed June 20, 2026,

    [<u>https://www.neuralconcept.com/post/3d-deep-learning-pioneers-neural-concept-marks-exceptional-growth-in-2023-expanding-customer-base-to-60-customers</u>](https://www.neuralconcept.com/post/3d-deep-learning-pioneers-neural-concept-marks-exceptional-growth-in-2023-expanding-customer-base-to-60-customers)



13. From Chips to Ships: Optimize Design With the Ansys SimAI Platform,

    accessed June 20, 2026,

    [<u>https://www.ansys.com/blog/chips-ships-optimize-design-ansys-simai-platform</u>](https://www.ansys.com/blog/chips-ships-optimize-design-ansys-simai-platform)



14. Read This Before You Develop a Surrogate Simulation Model - Digital

    Engineering 24/7, accessed June 20, 2026,

    [<u>https://www.digitalengineering247.com/article/read-this-before-you-develop-a-surrogate-simulation-model</u>](https://www.digitalengineering247.com/article/read-this-before-you-develop-a-surrogate-simulation-model)



15. Simcenter PhysicsAI software \| Siemens, accessed June 20, 2026,

    [<u>https://www.siemens.com/en-us/products/simcenter/engineering-data-science-ai/physicsai/</u>](https://www.siemens.com/en-us/products/simcenter/engineering-data-science-ai/physicsai/)



16. Engineering data science and AI \| Siemens, accessed June 20, 2026,

    [<u>https://www.siemens.com/en-us/products/simcenter/engineering-data-science-ai/</u>](https://www.siemens.com/en-us/products/simcenter/engineering-data-science-ai/)



17. Principles and Metrics for Curating Large Engineering Simulation

    Data Sets for ML, accessed June 20, 2026,

    [<u>https://www.honda-ri.de/pubs/pdf/6438.pdf</u>](https://www.honda-ri.de/pubs/pdf/6438.pdf)



18. AI Simulation \| SimScale, accessed June 20, 2026,

    [<u>https://www.simscale.com/simulations/ai-simulation/</u>](https://www.simscale.com/simulations/ai-simulation/)



19. Quanscient: Multiphysics Simulation Software for the AI Era,

    accessed June 20, 2026,

    [<u>https://quanscient.com/</u>](https://quanscient.com/)



20. Multi-fidelity optimization of a fixed-wing drone using Geometric

    Convolutional Neural Networks. - AirShaper, accessed June 20, 2026,

    [<u>https://airshaper.com/assets/research/2020_01_29\_-\_Neural_Concept\_-\_AirShaper\_%20technical_paper.pdf</u>](https://airshaper.com/assets/research/2020_01_29_-_Neural_Concept_-_AirShaper_%20technical_paper.pdf)



21. AI Infrastructure - SimScale, accessed June 20, 2026,

    [<u>https://www.simscale.com/product/ai-infrastructure/</u>](https://www.simscale.com/product/ai-infrastructure/)



22. PINN with NVIDIA Modulus Bootcamp - Open Hackathons, accessed June

    20, 2026,

    [<u>https://www.openhackathons.org/s/siteevent/a0C5e000005U5qLEAS/se000123</u>](https://www.openhackathons.org/s/siteevent/a0C5e000005U5qLEAS/se000123)



23. Optimization of Two-Element Airfoils Using Nvidia Modulus, a

    Physics-Informed Neural Network Solver \| Journal of Aircraft -

    Aerospace Research Central, accessed June 20, 2026,

    [<u>https://arc.aiaa.org/doi/10.2514/1.C038303</u>](https://arc.aiaa.org/doi/10.2514/1.C038303)



24. Enhancing Digital Twin Models and Simulations with NVIDIA

    PhysicsNeMo v22.09, accessed June 20, 2026,

    [<u>https://developer.nvidia.com/blog/enhancing-digital-twin-models-and-simulations-with-nvidia-modulus-v22-09/</u>](https://developer.nvidia.com/blog/enhancing-digital-twin-models-and-simulations-with-nvidia-modulus-v22-09/)



25. About Modulus multi-physics coupling - NVIDIA Developer Forums,

    accessed June 20, 2026,

    [<u>https://forums.developer.nvidia.com/t/about-modulus-multi-physics-coupling/230033</u>](https://forums.developer.nvidia.com/t/about-modulus-multi-physics-coupling/230033)



26. Coupling physics-informed neural networks from Nvidia Modulus with

    conventional models using preCICE - mediaTUM, accessed June 20,

    2026,

    [<u>https://mediatum.ub.tum.de/doc/1780225/0wqfickgtyztvoj7pox8lunjz.pdf</u>](https://mediatum.ub.tum.de/doc/1780225/0wqfickgtyztvoj7pox8lunjz.pdf)



27. Performance Evaluation of GraphCast for Medium-Range Weather

    Forecasting over Brazil, accessed June 20, 2026,

    [<u>https://arxiv.org/html/2606.06348</u>](https://arxiv.org/html/2606.06348)



28. GraphCast for weather forecasting — NVIDIA PhysicsNeMo Framework,

    accessed June 20, 2026,

    [<u>https://docs.nvidia.com/deeplearning/physicsnemo/physicsnemo-core/examples/weather/graphcast/README.html</u>](https://docs.nvidia.com/deeplearning/physicsnemo/physicsnemo-core/examples/weather/graphcast/README.html)



29. GraphCast: AI model for faster and more accurate global weather

    forecasting, accessed June 20, 2026,

    [<u>https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/</u>](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/)



30. Assessment of the GraphCast AI model for precipitation forecasting

    and its potential in extreme event prediction over Bangladesh \|

    PLOS Climate - Research journals, accessed June 20, 2026,

    [<u>https://journals.plos.org/climate/article?id=10.1371/journal.pclm.0000791</u>](https://journals.plos.org/climate/article?id=10.1371/journal.pclm.0000791)



31. Artificial intelligence could improve weather forecasting - Revista

    Fapesp, accessed June 20, 2026,

    [<u>https://revistapesquisa.fapesp.br/en/artificial-intelligence-could-improve-weather-forecasting/</u>](https://revistapesquisa.fapesp.br/en/artificial-intelligence-could-improve-weather-forecasting/)



32. HGTFT_NeurIPS2025.pdf



33. \[2407.18691\] Graph Neural Networks for Virtual Sensing in Complex

    Systems: Addressing Heterogeneous Temporal Dynamics - arXiv,

    accessed June 20, 2026,

    [<u>https://arxiv.org/abs/2407.18691</u>](https://arxiv.org/abs/2407.18691)



34. Spatial-Temporal-Decoupled Masked Pre-training for Spatiotemporal

    Forecasting, accessed June 20, 2026,

    [<u>https://www.semanticscholar.org/paper/Spatial-Temporal-Decoupled-Masked-Pre-training-for-Gao-Jiang/144d95575e4ef2b9e46a064415ec032e0644420b</u>](https://www.semanticscholar.org/paper/Spatial-Temporal-Decoupled-Masked-Pre-training-for-Gao-Jiang/144d95575e4ef2b9e46a064415ec032e0644420b)



35. Spatial-Temporal-Decoupled Masked Pre-training for Spatiotemporal

    Forecasting - IJCAI, accessed June 20, 2026,

    [<u>https://www.ijcai.org/proceedings/2024/0442.pdf</u>](https://www.ijcai.org/proceedings/2024/0442.pdf)



36. Spatio-Temporal-Decoupled Masked Pre-training Framework (STD-MAE) -

    ResearchGate, accessed June 20, 2026,

    [<u>https://www.researchgate.net/figure/Spatio-Temporal-Decoupled-Masked-Pre-training-Framework-STD-MAE_fig2_385750956</u>](https://www.researchgate.net/figure/Spatio-Temporal-Decoupled-Masked-Pre-training-Framework-STD-MAE_fig2_385750956)



37. Spatial-Temporal-Decoupled Masked Pre-training for Spatiotemporal

    Forecasting - arXiv, accessed June 20, 2026,

    [<u>https://arxiv.org/html/2312.00516v3</u>](https://arxiv.org/html/2312.00516v3)



38. Causal AI Startup/SMEs Companies Assessment, 2026 - 360 Quadrants,

    accessed June 20, 2026,

    [<u>https://www.360quadrants.com/software/causal-ai-startups</u>](https://www.360quadrants.com/software/causal-ai-startups)



39. Causal AI: Current State-of-the-Art & Future Directions \| by

    Alex G. Lee \| Medium, accessed June 20, 2026,

    [<u>https://medium.com/@alexglee/causal-ai-current-state-of-the-art-future-directions-c17ad57ff879</u>](https://medium.com/@alexglee/causal-ai-current-state-of-the-art-future-directions-c17ad57ff879)



40. causaLens launches the first operating system for decision-making

    ..., accessed June 20, 2026,

    [<u>https://via.tt.se/pressmeddelande/3338745/causalens-launches-the-first-operating-system-for-decision-making---powered-by-causal-ai?publisherId=259167</u>](https://via.tt.se/pressmeddelande/3338745/causalens-launches-the-first-operating-system-for-decision-making---powered-by-causal-ai?publisherId=259167)



41. How Human-Machine Teams Can Out-Think Fraudsters \| causaLens,

    accessed June 20, 2026,

    [<u>https://causalai.causalens.com/resources/white-papers/how-human-machine-teams-can-out-think-fraudsters/</u>](https://causalai.causalens.com/resources/white-papers/how-human-machine-teams-can-out-think-fraudsters/)



42. How Can AI Discover Cause and Effect? \| causaLens, accessed June

    20, 2026,

    [<u>https://causalai.causalens.com/resources/white-papers/how-can-ai-discover-cause-and-effect/</u>](https://causalai.causalens.com/resources/white-papers/how-can-ai-discover-cause-and-effect/)



43. Develop a Causal Model with our Decision Trees - causaLens, accessed

    June 20, 2026,

    [<u>https://causalai.causalens.com/decision-trees/</u>](https://causalai.causalens.com/decision-trees/)



44. The Causal AI Marketplace - Medium, accessed June 20, 2026,

    [<u>https://medium.com/@slhebner/the-causal-ai-marketplace-2c6b301f25c7</u>](https://medium.com/@slhebner/the-causal-ai-marketplace-2c6b301f25c7)



45. Manufacturing Root Cause Analysis with Causal AI \| Databricks Blog,

    accessed June 20, 2026,

    [<u>https://www.databricks.com/blog/manufacturing-root-cause-analysis-causal-ai</u>](https://www.databricks.com/blog/manufacturing-root-cause-analysis-causal-ai)



46. Grounding LLMs: Your Competitive Advantage in the GenAI Revolution -

    causaLens, accessed June 20, 2026,

    [<u>https://causalai.causalens.com/resources/blog/grounding-llms-your-competitive-advantage/</u>](https://causalai.causalens.com/resources/blog/grounding-llms-your-competitive-advantage/)



47. A Survey on Vision-Language-Action Models for Embodied AI - arXiv,

    accessed June 20, 2026,

    [<u>https://arxiv.org/html/2405.14093v8</u>](https://arxiv.org/html/2405.14093v8)



48. Embodied AI Robot Large Model (Including VLA) Research -

    GlobeNewswire, accessed June 20, 2026,

    [<u>https://www.globenewswire.com/news-release/2026/05/13/3293694/28124/en/embodied-ai-robot-large-model-including-vla-research-report-2026-world-models-are-about-to-become-standard-and-oems-enter-and-accelerate-mass-production-and-application.html</u>](https://www.globenewswire.com/news-release/2026/05/13/3293694/28124/en/embodied-ai-robot-large-model-including-vla-research-report-2026-world-models-are-about-to-become-standard-and-oems-enter-and-accelerate-mass-production-and-application.html)



49. What Is Physical AI? The Complete Guide to Embodied

    Intelligence (2026) \| SVRC, accessed June 20, 2026,

    [<u>https://www.roboticscenter.ai/guides/what-is-physical-ai</u>](https://www.roboticscenter.ai/guides/what-is-physical-ai)



50. Embodied AI Infrastructure: GPU Requirements for Robotics and

    Physical AI - Introl, accessed June 20, 2026,

    [<u>https://introl.com/blog/embodied-ai-infrastructure-robotics-gpu-requirements-2025</u>](https://introl.com/blog/embodied-ai-infrastructure-robotics-gpu-requirements-2025)



51. NVIDIA SIMNET™ 21.06: AI BASED SIMULATION PLATFORM, accessed June

    20, 2026,

    [<u>https://indico.ihep.ac.cn/event/17357/sessions/3811/attachments/62339/72133/AI%20For%20Science%20Framework%20modulus.pdf</u>](https://indico.ihep.ac.cn/event/17357/sessions/3811/attachments/62339/72133/AI%20For%20Science%20Framework%20modulus.pdf)



52. Top Robotics Foundation Model & Embodied AI Companies 2026, accessed

    June 20, 2026,

    [<u>https://www.evsint.com/top-robotics-foundation-model-embodied-ai-companies-2026/</u>](https://www.evsint.com/top-robotics-foundation-model-embodied-ai-companies-2026/)



53. A Look at Akida - BrainChip - Neuromorphic Chip - Open ..., accessed

    June 20, 2026,

    [<u>https://open-neuromorphic.org/neuromorphic-computing/hardware/akida-brainchip/</u>](https://open-neuromorphic.org/neuromorphic-computing/hardware/akida-brainchip/)



54. Sparse Edge AI & Akida Processor - BrainChip Technology, accessed

    June 20, 2026,

    [<u>https://brainchip.com/technology/</u>](https://brainchip.com/technology/)



55. AI Software Development Tools - BrainChip, accessed June 20, 2026,

    [<u>https://brainchip.com/metatf-dev-tools/</u>](https://brainchip.com/metatf-dev-tools/)



56. BrainChip Simplifies Deep Learning with Launch of MetaTF, accessed

    June 20, 2026,

    [<u>https://brainchip.com/brainchip-simplifies-deep-learning-launch-metatf/</u>](https://brainchip.com/brainchip-simplifies-deep-learning-launch-metatf/)



57. Top 10 Neuromorphic Computing Companies in Market - Fortune Business

    Insights, accessed June 20, 2026,

    [<u>https://www.fortunebusinessinsights.com/blog/top-neuromorphic-computing-companies-11038</u>](https://www.fortunebusinessinsights.com/blog/top-neuromorphic-computing-companies-11038)



58. 28 Neuromorphic Computing Companies in 2026, accessed June 20, 2026,

    [<u>https://computecompass.com/technologies/neuromorphic/</u>](https://computecompass.com/technologies/neuromorphic/)



59. Top 7 Neuromorphic Computing Companies (2026) \| StartUs Insights,

    accessed June 20, 2026,

    [<u>https://www.startus-insights.com/innovators-guide/neuromorphic-computing-companies/</u>](https://www.startus-insights.com/innovators-guide/neuromorphic-computing-companies/)



60. \[D\] Special-purpose "neuromorphic" chips for AI - current state of

    the art? - Reddit, accessed June 20, 2026,

    [<u>https://www.reddit.com/r/MachineLearning/comments/104admo/d_specialpurpose_neuromorphic_chips_for_ai/</u>](https://www.reddit.com/r/MachineLearning/comments/104admo/d_specialpurpose_neuromorphic_chips_for_ai/)
