---
type: source
source_type: laptop
title: HGTFT_NeurIPS2025
slug: hgtft-neurips2025
created: 2026-06-20
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: 'C:\Users\bonav\Downloads\HGTFT_NeurIPS2025.pdf'
original_size: 0
original_ext: .pdf
category: pdfs
extracted_with: pdftotext
extracted_at: '2026-06-20T13:03:03Z'
media_count: 7
media_dir: 'people\bonaventure-wong\sources\laptop\pdfs\_media\hgtft-neurips2025'
language: en
---

# HGTFT_NeurIPS2025

_Extracted from `Downloads/HGTFT_NeurIPS2025.pdf` on 2026-06-20._

Heterogeneous Graph Temporal Fusion Transformer for Time Series Forecasting in Multiphysics Systems

Anonymous Author(s) Affiliation Address email

Abstract

1

Existing Transformer-based methods effectively capture multivariate time series

2

dependencies, while pre-trained large models excel in generalizing across forecast-

3

ing tasks, albeit typically in single-physics fields. Spatial-temporal approaches

4

integrate graph structures to enhance forecasting, but often fall short in modeling

5

the complexity of heterogeneous fields with diverse inter-variable interactions.

6

These models also lack a comprehensive understanding of the underlying physical

7

mechanisms in multiphysics fields, leading to dimensional inconsistencies. To

8

address these challenges, we propose a pre-training and fine-tuning paradigm tai-

9

lored for spatially and temporally structured physical environments. By tokenizing

10

observation points and generating embeddings that capture temporal patterns and

11

spatial correlations, our model, the heterogeneous graph temporal fusion trans-

12

former (HGTFT), effectively integrates multivariable dependencies and relational

13

semantics. We also design a task pipeline with specialized loss functions and

14

training strategies. Applied to temperature, flow, and energy-related field data in

15

building environments, our method demonstrates strong zero-shot generalization

16

and achieves substantial accuracy improvements through few-shot fine-tuning with

17

domain-specific data.

18 1 Introduction
19 Time-series prediction in multiphysics systems is commonly handled by constructing separate models 20 for each variable or group, using methods like Long Short-Term Memory (LSTM) [1], XGBoost 21 [2], and ARIMA [3]. While effective in narrow domains, such models often lack generalization, 22 relying heavily on project-specific data and ignoring broader contextual dependencies, which limits 23 their adaptability across tasks. Large language models (LLMs), such as GPT-3 [4], demonstrate 24 strong zero-shot and few-shot learning abilities in natural language processing. Some recent works 25 explore their extension to time-series tasks [5, 6], yet they struggle to capture temporal patterns and 26 domain-specific physical dynamics critical for accurate forecasting. Recent large time-series models 27 (LTMs) [7, 8, 9, 10] exhibit promising generalization capabilities and perform well in multivariate 28 forecasting across diverse domains. However, their focus on general temporal patterns limits the 29 integration of static attributes, structural priors, and field-specific physical semantics, reducing their 30 effectiveness in representing complex spatiotemporal interactions within physical fields.
31 To address the aforementioned limitations, we propose a novel time-series prediction framework built 32 upon the heterogeneous graph temporal fusion transformer (HGTFT). Each token represents the state 33 of a node at a specific time point, embedding both dynamic observations and static attributes. HGTFT 34 jointly models temporal evolution and graph-structured spatial relationships, effectively capturing 35 multi-scale dependencies within multiphysics systems. The framework adopts an encoder-decoder 36 architecture. The encoder integrates temporal trajectories with heterogeneous spatial relations to
Submitted to 39th Conference on Neural Information Processing Systems (NeurIPS 2025). Do not distribute.

37 model system-wide physical dynamics. The decoder refines this representation to generate task38 specific forecasts. This separation enables the encoder to learn generalizable physical patterns, while 39 allowing the decoder to adapt flexibly to diverse downstream tasks. We design a multi-stage training 40 pipeline that leverages the model architecture to capture both observed variability and underlying 41 physical mechanisms, thereby enhancing adaptability across tasks. Our contributions are threefold: 42 (1) We define the Heterogeneous Graph Forecasting in Multiphysics Systems problem, which applies 43 to a broader range of real-world physical systems; (2) We propose the HGTFT framework and a 44 multi-stage training pipeline designed to capture physical dynamics and improve generalization across 45 diverse forecasting tasks; (3) Our method demonstrates strong performance on a self-constructed 46 multiphysics building system dataset and other public benchmarks.
47 2 Related Work
48 Transformer for Time Series Forecasting. The Transformer model [11] has revolutionized time 49 series forecasting by capturing long-range dependencies with attention mechanisms. Extensions like 50 Informer [12] use probabilistic sparse attention for improved performance, while Frozen Pretrained 51 Transformer [5] adapts pre-trained models from other domains, linking self-attention with principal 52 component analysis. For multivariate forecasting, Crossformer [13] implements a two-stage attention 53 mechanism to capture both temporal and cross-dimensional dependencies, and Temporal Fusion 54 Transformer (TFT) [14] offers interpretable forecasting with mixed input handling. Recent approaches 55 like TimeSiam [7] and Timer [8], leverage unlabeled data for representation learning. Unified training 56 paradigms [9] enable single models to handle various forecasting tasks, while decoder-only models 57 [10] enhance prediction efficiency. These efforts demonstrate the potential of pre-training to improve 58 generalization and accuracy in time series forecasting.
59 Spatial-Temporal Forecasting. Graph Neural Networks (GNNs) have made strides in graph-based 60 learning through structural and positional encoding. Approaches like LSPE [15] and NodeFormer 61 [16] address scalability, while LETR [17] and Molecule Attention Transformer [18] apply Trans62 formers to specialized tasks. For heterogeneous graphs, HDGT [19] and HAN [20] use hierarchical 63 attention to capture diverse node and edge types. In spatiotemporal forecasting, Spacetimeformer 64 [21] and heuristic graphs [22] model complex temporal-spatial sequences, while Graph Neural ODEs 65 [23] incorporate differential equations for capturing dynamic temporal dependencies. Models like 66 STSGCN [24] and STSGT [25] combine GCNs and Transformers to model synchronous spatial67 temporal dependencies, applied to traffic and pandemic forecasting. Architectures such as HGT [26] 68 and PromptST [27] leverage pretraining and adaptive tuning for heterogeneous, multi-attribute graph 69 predictions. Similarly, UniST [28] employs prompt-based learning and extensive pre-training to 70 enhance generalization in urban spatio-temporal prediction.
71 Large Language Models for Time Series. Large Language Models (LLMs) have been adapted for 72 time series tasks, particularly in few-shot and zero-shot settings. TimeGPT-1 [29] reprograms LLMs 73 for time series prediction by aligning embeddings with time-domain features, while Gruver [30] 74 demonstrates zero-shot forecasting without fine-tuning. LLM4TS [31] and TIME-LLM [32] optimize 75 LLMs for time series, improving adaptability to specialized datasets and temporal patterns. TimeCMA 76 [33] introduces cross-modality alignment to enhance temporal understanding, and TimeChat [34] 77 expands this to multimodal contexts, integrating temporal information for applications like video 78 understanding. These studies highlight LLMs' potential as general-purpose forecasters, though 79 challenges in temporal representation, data efficiency, and interpretability remain.
80 3 Problem Definition
81 General Spatial-Temporal Forecasting Problem. Spatial-temporal forecasting problems, such 82 as those involving traffic networks, the COVID-19 pandemic, or power grids [35, 25, 36], can 83 typically be formulated using a spatial network G = (V, E, A), where V is the set of node vertices, 84 E represents the set of edges, and A is the adjacency matrix describing relationships between nodes. 85 The goal is often to predict future observations for a single node type with a single relationship type. 86 Each node entity vi in the graph is associated with a graph signal matrix X(t)G  RN�F , where F 87 is the number of features per node, and t denotes the time step. X(t)G captures the spatial network 88 observations at time t, with each entry Xi,t representing the feature vector of node vi at time t. The 89 task is to predict future spatial-temporal data by learning a mapping function F that maps historical
2

Subtask Model Layer

Transformer Layer

Mean Pooling Self
K Types Relations Graph Attention Network

Transformer Layer

Encoding Alignment Static Variable Selection Dynamic Variable Selection

Input Data All-node
static/dynamic features + graph

Node Embedding



















Cross-temporal Aggregation Graph-relation Aggregation

BILSTM





































Output Data Forecasting dynamic data for all nodes







BILSTM































For all connected node types �N
Figure 1: Architecture of the proposed HGTFT. The Fusion Layer converts heterogeneous data into unified-dimensional vectors, with colored bars indicating different object types. The Temporal Layer depicts processing for a single object, shared across all objects. The Graph Layer shows processing at one time point, replicated across all time steps.

90 series {X(t - Tpast + 1)G, . . . , X(t)G} to future observations {X(t + 1)G, . . . , X(t + Tfuture)G}, 91 where Tpast is the length of historical data and Tfuture is the forecast horizon.
92 Extension to Heterogeneous Graph Forecasting in Multiphysics Systems. In contrast, our problem 93 involves a more complex heterogeneous graph comprising multiple node types and relationships. 94 Each node vi is characterized by static attributes si and time-variant features, which are further 95 grouped into: 1) variables known for both past and future xi, 2) variables known only for the past zi, 96 and 3) the prediction variable yi. The problem can be formulated as:

y^i,t+1:t+Tfuture = F (si, x , i,t-Tpast+1:t+Tfuture zi,t-Tpast+1:t, yi,t-Tpast+1:t, N (vi)),

(1)

97

N (vi) = Nl(vi),

(2)

rl R

98 where y^i,t+1:t+Tfuture denotes the predicted target sequence for node vi over the future horizon 99 [t + 1, . . . , t + Tfuture], and F is the learned forecasting function. N (vi) aggregates neighborhood 100 information for node vi across relation types rl.
101 This extension is significant due to its ability to model complex multiphysics systems with diverse 102 node types, features, and interrelationships, prevalent in real-world applications such as nuclear 103 reactors, aerospace vehicles, biomedical devices, combined heat and power systems, and smart 104 buildings. These systems necessitate advanced forecasting models capable of capturing intricate inter105 dependencies and dynamic interactions across different physical domains. For illustrative examples 106 and a discussion on the necessity of sophisticated modeling approaches, refer to Appendix A.

107 4 Model Architecture

108 The proposed HGTFT model, outlined in Figure 1, is designed for the previously defined problem 109 by aggregating multi-dimensional data across static and dynamic node features within a heteroge110 neous graph structure. Features are aligned into unified embeddings per entity and time point, and 111 these embeddings pass through neural layers that aggregate information across temporal and graph 112 dimensions, resulting in fixed-dimension representations. The representations are then forwarded to 113 task-specific model layer for dimension transformation tailored to each task.

114 Fusion Layer. Each node vi is associated with static covariates si and time-varying features: future115 known variables xi,t, past-only variables zi,t, and the target variable yi,t. We first map all available 116 inputs into a shared d-dimensional latent space and fuse them using a Variable Selection Network
117 (VSN) inspired by TFT [14]. This produces a time-dependent node representation:

hin,otde = VSN Proj(si), Proj(xi,t), Proj(zi,t), Proj(yi,t) ,

(3)

118 where Proj(�) denotes a linear transformation that maps each input variable to a fixed-dimensional 119 vector, ensuring compatibility with subsequent layers.

3

120 Temporal Layer. To capture temporal dependencies, we employ a unified Transformer-based 121 architecture for all temporal processing layers. Specifically, we apply Transformer encoder layer to 122 the historical node representations across time:

hti,etmp = Transformer {hin,ot-deTpast+1, . . . , hni,otde} t,

(4)

123 where the output hti,etmp denotes the temporally encoded representation of node vi at time step t. To 124 effectively capture temporal dependencies, Transformer-based temporal layers are positioned both
125 between the fusion and graph layers, and following the graph layer. This design enables the model to
126 capture temporal dependencies in the node representations before and after relational aggregation,
127 facilitating deeper modeling of time-evolving dynamics across heterogeneous entities.

128 Graph Layer. We adopt the two-step relation-aware aggregation strategy from HetGNN [37], which 129 separates message passing into intra-relation and inter-relation stages. Intra-relation aggregation 130 independently encodes type-specific context by aggregating neighbor information within each relation 131 type. The inter-relation step then fuses these intermediate features across relation types to form 132 the final node representation. To enhance this process, we make two key modifications. First, we 133 replace HetGNN's neural inter-relation fusion with a multi-head graph attention mechanism (GAT), 134 enabling the model to assign adaptive importance to each relation type. Second, instead of grouping 135 neighbors by node type, we explicitly distinguish edge relations and assign separate parameters 136 per relation. This design captures finer-grained dependencies and mitigates semantic entanglement 137 arising from heterogeneous physical or logical interactions. At each time step t, the system is 138 modeled as a heterogeneous graph Gt = (V, E, R), where each node aggregates information from its 139 multi-relational neighbors. For each relation type r  R, we first compute:

hai,gg (t)

=

1 |N(vi)|

BiLSTM(htje,tmp),
vj N(vi)

(5)

140

k = softmax LeakyReLU ak[W khit,etmpW khia,gg(t)] ,

(6)

141

hig,rtaph

=

1 K

K

L
kW khia,gg(t),

(7)

k=1 =1

142 where K is the number of attention heads and L = |R| is the number of relation types. W k  Rd�d 143 is the learnable projection matrix for the k-th head, and ak  R2d is the shared attention vector

144 for computing attention scores. This enables the model to selectively aggregate information from

145 heterogeneous neighbor types in a multi-head attention manner.

146 Subtask Model Layer. To support diverse downstream forecasting objectives across heterogeneous 147 entities, we adopt a modular subtask modeling framework. Each subtask shares a unified decoder 148 architecture that transforms encoded representations into future predictions, as illustrated in Figure 9 149 in Appendix F.1.

150 The decoder leverages a masked multi-head attention (MHA) mechanism to align the encoded

151

inputs

{h }t+Tfuture
i,t t=t-Tpast+1

with

their

respective

future

time

steps.

The

output

is

then

passed

through

a

152

task-specific

dense

projection

to

generate

the

predicted

dynamics

{y^i,t

}t+Tfuture
t =t+1

:

{y^i,t

}t+Tfuture
t =t+1

=

Dense(MHA({hi,t

}t+Tfuture
t=t-Tpast

+1

)).

(8)

153 To ensure stable information flow and consistent representation, the decoder incorporates Gated 154 Residual Networks (GRNs), gating mechanisms, and Add & Norm layers.

155 The HGTFT framework has been validated for convergence on a simplified example in Appendix A.1.

156 5 Model Training Methodology
157 To forecast spatio-temporal dynamics in complex multiphysics systems, we design a targeted HGTFT 158 training pipeline that sequentially combines self-supervised learning, multi-task training, and subtask 159 fine-tuning to progressively improve modeling of heterogeneity and physical dependencies.

4

160 5.1 Multi-instance Normalization
161 Normalization is critical for improving model stability, convergence, and generalization. However, 162 standard methods often fall short in our setting due to large intra-type variability (e.g., cooling loads 163 significantly differ by room size) resulting in suboptimal gradient updates and biased loss weighting. 164 To address this, we propose Multi-Instance Normalization. For each variable type j and instance i, 165 we compute the time-series min and max values, then aggregate these across instances to derive the 166 10th percentile of minima and 90th percentile of maxima. These are used as normalization bounds:

v~i,j (t)

=

vi,j(t) - Percentile10({mint vi,j(t)}i)

.

Percentile90({maxt vi,j(t)}i) - Percentile10({mint vi,j(t)}i)

(9)

167 This method ensures consistent scaling across instances of the same object type, improving learning 168 dynamics and overall prediction accuracy. Further comparisons are provided in Appendix H.

169 5.2 Self-supervised Learning
170 Training the HGTFT model requires strategies that effectively encode temporal and relational dynam171 ics. Self-supervised learning (SSL) offers a scalable approach by utilizing unlabeled spatio-temporal 172 data via pretext tasks with pseudo-labels. Common tasks such as masked prediction and contrastive 173 learning have demonstrated success in both graph and time-series domains [38, 39, 40]. We formulate 174 SSL as the joint optimization of the foundation model f and auxiliary heads p on an unlabeled 175 dataset D1:

(, ) = arg min Lssl(f, p, D1),

(10)

,

176 where Lssl combines two tasks to capture both temporal dependencies and structural relationships.
177 Masked Time-Series Modeling. Following [41], portions of the input sequence are masked and 178 reconstructed using Mean Squared Error (MSE) loss.
179 Masked Edge Modeling. A subset of graph edges are masked, and the model predicts them using 180 Binary Cross-Entropy (BCE) loss, distinguishing between true and randomly sampled negative edges.
181 Both loss formulations are provided in Appendix E.1. To balance the tasks, we adopt an alternating 182 training strategy: the two SSL tasks switch throughout training, beginning and ending with time-series 183 modeling. This highlights sequence learning while integrating relational understanding.

184 5.3 Multi-task Supervised Learning 185 Building on the pre-trained foundation model f from SSL, we introduce a multi-task supervised 186 learning (MTSL) framework to further fine-tune parameters  with task-specific heads q:

(, ) = arg min LMTSL(f , q, D2, Y ),

(11)

 ,

187 where D2 is the labeled spatio-temporal dataset and Y denotes the task labels. Instead of simultaneous 188 MTSL, which scales poorly with task count, we adopt a sequential training strategy that optimizes 189 tasks one-by-one, reducing memory usage and promoting convergence in imbalanced multiphysics 190 settings [42, 43].

191 Convergence Criterion. To determine when to stop sequential training, we monitor the relative loss 192 change for each task i at iteration k:

Ltask,i

=

|L(tkas)k,i - L(tkas-k1,i)| Lt(kas-k1,i)

,

1N

Lavg = N

Ltask,i,

i=1

(12)

193 where Lt(kas)k,i is the loss of task i at iteration k, and N is the number of tasks. Training is considered 194 converged when the average change Lavg falls below a threshold (e.g., 2%).

5

195 Metrics. To align predictions with physical consistency, we augment the MSE loss with three terms: 196 (1) Reasonableness Checks Score (RCS) discourages predictions that contradict domain-specific 197 operational constraints or physical laws Appendix F.4; (2) Correlation-Based Score (CRS) promotes 198 consistency with correlation patterns in real-world multivariate time-series data Appendix F.5; (3) 199 Frequency Domain Similarity (FDS) aligns the spectral characteristics of predictions with those of 200 the ground truth, using Fourier-based analysis Appendix F.6. The total loss for task i is:

Ltask,i = a1LMSE + a2LRCS + a3LCRS + a4LFDS,

(13)

201 where a1, a2, a3, a4 denote the respective weights of each loss component.
202 We adopt a hard parameter sharing scheme with a shared encoder and task-specific decoders, enabling 203 both generalization and specialization. The complete MTSL training pipeline is organized into three 204 stages, each with distinct settings and loss weights to support progressive specialization, as detailed 205 in Appendix F.7.

206 5.4 Subtask Fine-tuning
207 The subtask fine-tuning process consists of two stages: task fine-tuning and project-specific fine208 tuning, each targeting different adaptation needs.
209 Task fine-tuning adapts the pre-trained model to specific forecasting tasks. In this stage, the 210 shared encoder layers are frozen, and only task-specific parameters are updated. This enhances task 211 performance and serves as a pre-adaptation step for downstream applications.
212 Project-specific fine-tuning focuses on adapting the model to real-world scenarios with limited 213 labeled data. Only lightweight components, such as the dense projection layer, are updated to align 214 with new data distributions while retaining general representations learned during pretraining.

215 6 Experiments
216 We evaluate HGTFT on three dataset types: standard time series, graph-structured spatiotemporal 217 data, and a multiphysics building system dataset. Baselines include traditional machine learning, 218 deep learning models, and large model-based approaches. Evaluation metrics follow established 219 practices for each dataset type. Ablation studies and further analyses are provided in later sections.
220 6.1 Datasets
221 Standard Time-Series Forecasting Datasets
222 We employ several widely-used time-series forecasting benchmarks, including ETT, Weather, Elec223 tricity, Traffic and Exchange, to assess general temporal prediction capabilities. These datasets are 224 publicly available in [44] and have been extensively used in prior forecasting studies.
225 Graph-Structured Spatiotemporal Datasets
226 To evaluate the model's capacity to incorporate relational information, we conduct spatiotemporal 227 forecasting on graph-structured datasets, including PeMSD4 and PeMSD8 traffic data from Caltrans 228 PeMS [45], and COVID-19 case data from Johns Hopkins University [46] and the New York Times 229 [47]. Each node is associated with a time series, and the graph structures encode spatial dependencies.
230 Multiphysics Building System Dataset
231 We evaluate our model on the Multiphysics Building System Dataset (MBS), which contains multivari232 ate time-series data covering key variables across diverse objects. The dataset includes heterogeneous 233 graphs that encode physical relationships among system elements, providing a complex and rep234 resentative setting closely aligned with the challenges addressed in this work. The MBS dataset 235 integrates data from 500 real-world buildings and 5,000 simulated buildings, the latter generated 236 using EnergyPlus [48], a simulation tool developed by the U.S. Department of Energy. Real-world 237 data undergo both algorithmic and expert-driven quality control, while simulated data are validated 238 through scenario plausibility checks. All time series are sampled at 15-minute intervals. Further

6

Table 1: Performance on standard time-series forecasting and spatiotemporal datasets. ETT results are averaged over four subsets: ETTh1, ETTh2, ETTm1, and ETTm2. COVID-19 (JHU): daily infection counts from 83 Michigan counties; COVID-19 (NYT): daily death counts from 50 U.S. states. All models are trained or fine-tuned on 10% of each dataset. Best results are in bold, second best are underlined.

Dataset

Metric

ETT
Weather
Electricity
Traffic
ILI
PeMSD4
PeMSD8 COVID-19
(JHU) COVID-19
(NYT)

MSE MAE
MSE MAE
MSE MAE
MSE MAE
MSE MAE
MAE RMSE
MAE RMSE
MAE RMSE
MAE RMSE

LSTM
0.589 0.597
0.332 0.363
0.268 0.365
0.804 0.509
4.753 1.580
32.48 55.51
24.98 41.71
122.42 232.11
70.59 139.18

Autoformer TFT

0.465 0.459
0.338 0.382
0.227 0.338
0.628 0.379
3.125 1.168
32.39 53.19
25.56 41.65
115.77 198.67
62.37 133.35

0.400 0.412
0.292 0.311
0.239 0.318
0.646 0.398
3.343 1.281
31.32 48.37
24.63 39.74
121.81 261.77
71.36 158.93

HTGNN
0.455 0.484
0.335 0.366
0.263 0.358
0.552 0.389
4.365 1.550
21.01 36.44
18.22 27.04
46.24 102.73
31.16 75.98

STDMAE
0.480 0.534
0.393 0.383
0.257 0.394
0.596 0.433
3.894 1.489
17.85 29.72
13.67 22.62
47.75 92.62
26.69 72.98

TimesFM MOIRAI

LLMTime

TimeLLM

0.421 0.437

0.391 0.404

0.575 0.577

0.408 0.428

0.299 0.321

0.259 0.287

0.345 0.412

0.237 0.264

0.245 0.330

0.192 0.295

0.276 0.390

0.163 0.264

0.521 0.344

0.620 0.336

0.813 0.498

0.383 0.264

2.435 1.021

1.573 0.935

2.868 1.047

1.437 0.805

32.57 55.94

33.31 55.51

33.69 52.49

32.23 52.18

23.93 42.41

24.03 42.49

26.68 43.94

27.74 40.01

99.75 105.74 115.37 95.01 216.63 234.24 216.74 201.14

57.07 81.05 72.24 83.17 113.45 134.57 157.31 146.45

HGTFT (Ours)
0.425 0.441
0.299 0.334
0.219 0.317
0.481 0.350
2.432 1.077
19.94 32.16
16.43 25.08
41.54 94.38
25.69 65.64

Table 2: Average forecasting performance over 10 runs on 50 randomly selected building cases from the multiphysics system dataset. Best results in bold, second best underlined.

Metric
MSE RCS CRS FDS

LSTM
0.0049 0.0376 0.476 0.438

Autoformer TFT

0.0053 0.0298 0.521 0.455

0.0044 0.0152 0.503 0.429

HTGNN

STDMAE

0.0048 0.0133 0.386 0.476

0.0051 0.0206 0.280 0.493

TimesFM

MOIRAI

LLMTime

TimeLLM

0.0064 0.0287 0.531 0.368

0.0072 0.0243 0.526 0.380

0.0093 0.0320 0.553 0.578

0.0085 0.0307 0.569 0.514

HGTFT zeroshot
0.0027 0.0012 0.312 0.405

HGTFT fewshot
0.0023 0.0029 0.258 0.292

239 details of the MBS dataset can be found in Appendix B, and a subset of the dataset is available in 240 (https://drive.google.com/drive/folders/1fOG6SdFXXdJ0LtaELQA6o7obRxgTBfpg?usp=sharing).
241 6.2 Baselines
242 We compare our approach against a diverse set of baselines, encompassing traditional machine 243 learning models, graph-based methods, and recent advancements in large pre-trained time-series 244 models. Traditional models such as LSTM [1], as well as more recent architectures like Autoformer 245 [49], forecast each variable independently without incorporating structural information. TFT [14] 246 integrates static covariates with dynamic time-series inputs for multivariate forecasting. HTGNN 247 [50] and STD-MAE [51] operate on graph-structured time-series data, with heterogeneous and 248 homogeneous structures, respectively. Recent developments in large pre-trained models have shown 249 significant promise. TimesFM [10] and MOIRAI [9] represent general pre-trained time-series models. 250 LLM-based approaches, including Time-LLM [32] and LLMTimed [30], leverage large language 251 models for time-series prediction. Further details on baseline selection are provided in Appendix G.
252 6.3 Main Results
253 We evaluate our method and selected baselines on standard time-series and spatiotemporal forecasting 254 datasets, using MSE and MAE for the former, and MAE and RMSE for the latter, with results 255 presented in Table 1. Our method achieves performance comparable to state-of-the-art models 256 on standard benchmarks, particularly for spatiotemporal forecasting tasks. Our method addresses 257 time-series forecasting in multiphysics systems with heterogeneous entities and interacting physical
7

Table 3: Results of ablation studies on model architecture modifications and simplifications.

Metric HGTFT

MSE RCS CRS FDS

0.0027 0.0012 0.312 0.405

Fusion: dense
0.0053 0.0247 0.523 0.417

Graph: Graph: Temporal: Temporal: Temporal: Subtask: Subtask: removed HTGNN removed Pre-G Post-G w/o GRU dense

0.0065 0.0343 0.355 0.414

0.0032 0.0037 0.338 0.416

0.0072 0.0157 0.632 0.589

0.0063 0.0112 0.536 0.512

0.0064 0.0103 0.529 0.515

0.0048 0.0136 0.462 0.496

0.0067 0.0297 0.544 0.580

258 processes. We evaluate HGTFT on the MBS dataset, which contains time-series data from diverse 259 building operation scenarios. Each forecasting task uses the previous 7 days (672 time steps) to predict 260 the next day (96 time steps), at 15 minute intervals. Due to large inter-variable scale differences, all 261 metrics (MSE, RCS, CRS, and FDS) are computed on normalized values. For each of 50 randomly 262 selected building cases, six months of data are randomly chosen for training or fine-tuning (for 263 baselines and HGTFT few-shot), and the remaining six months for testing. HGTFT is evaluated 264 under two settings: (i) zero-shot, where the pre-trained model predicts future values for unseen 265 cases without access to their data, and (ii) few-shot, where limited case-specific data is used for 266 adaptation. Each experiment is repeated 10 times with different seeds, and results are averaged. As 267 shown in Table 2, HGTFT achieves strong zero-shot performance and further improves with few-shot 268 fine-tuning, highlighting its generalization to complex physical environments.
269 6.4 Ablation Study
270 We perform ablation studies to evaluate the contribution of key HGTFT components. For static271 dynamic fusion, VSNs are replaced with dense layers. For structural modeling, we either remove 272 the graph encoder or replace it with HTGNN-style aggregation. For temporal modeling, we reduce 273 Transformer depth, test a single layer placed before or after the graph layer (denoted as Pre-G and 274 Post-G), or remove it entirely. The subtask layer is simplified by removing GRU and Add & Norm 275 units or keeping only a dense projection. Results on MSE, RCS, CRS, and FDS are reported in 276 Table 3. Model scaling results (see Appendix D) indicate that performance improves with size up to 277 310M parameters, beyond which marginal gains diminish, suggesting 310M as a favorable balance 278 between model capacity and efficiency.
279 6.5 Further Analysis
280 To evaluate the model's capacity to capture multiphysics interactions, Figure 2 visualizes predicted 281 temperature fields on a sample floor at a selected time slice. The HGTFT model using full inputs 282 (dynamic, static, and graph data) accurately reconstructs spatial temperature patterns. In contrast, 283 the variant excluding static features (e.g., zone type, orientation) and spatial adjacency yields less 284 coherent results, underscoring the importance of incorporating static and graph information.
285 To evaluate generalization under distributional shifts, we test rare control actions on the selected 286 day--such as activating 2 or 4 chillers--that deviate from typical operating conditions. As shown in 287 Figure 3, the model trained with multi-metric supervision yields consistent and physically plausible



d











 

Figure 2: Predicted temperature fields for a sample floor at a selected time slice. (a) ground truth, (b) prediction by HGTFT using full input, and (c) prediction without static or graph information.

8

/ZZ Z
Z

      











    

 



     

    
    


 

Figure 3: Predicted system responses to changes in control actions (solid: multi-metric training model; dashed: MSE-only training model).

288 responses across chilled water flow, indoor temperature, and humidity. Compared to the MSE-only 289 model, it exhibits greater sensitivity to large-scale control changes. For instance, when increasing 290 the number of chillers from 3 to 4, the multi-metric model captures the expected rise in chilled 291 water flow and drop in indoor temperature, whereas the MSE-only model produces overly smooth 292 or saturated outputs, with predictions under 4-chiller operation remaining too close to those under 293 3-chiller conditions--indicating weaker generalization to rare or unseen control patterns. Metric 294 ablation further shows that removing RCS, CRS, or FDS increases their respective evaluation scores 295 from 0.0012 to 0.0134 (RCS), 0.312 to 0.384 (CRS), and 0.405 to 0.423 (FDS), while other metrics 296 remain nearly unchanged. This highlights RCS as the most impactful among the three.
297 To further validate our methodology, we conduct extensive analyses. First, we compare normalization 298 strategies using CV-RMSE across variable types and observe that the proposed Multi-Instance 299 Normalization consistently improves optimization stability and generalization over Min-Max and 300 Z-Score methods (Appendix H). For self-supervised learning, we evaluate three training strategies 301 and find that while simultaneous task training impairs forecasting quality, our alternating task 302 training method effectively balances time-series and relational representations with lower losses 303 (Appendix J.1). In supervised fine-tuning, sequential multi-task training yields stable convergence, 304 and reducing either task types or data coverage leads to moderate performance drops, highlighting 305 the importance of task and case diversity (Appendix J.2). Input/output horizon analysis reveals that 306 longer input patches enhance short- to mid-term forecasting accuracy, demonstrating the value of 307 extended temporal context (Appendix J.3).
308 7 Conclusion
309 This paper proposes a unified framework for time series forecasting in multiphysics systems, grounded 310 in a clear problem formulation. Our key contributions include a novel tokenization strategy for 311 heterogeneous entities, embedding and aggregation algorithms (HGTFT) that jointly capture temporal 312 and relational dependencies, as well as specialized training techniques, evaluation metrics, and task 313 design strategies. While our method achieves performance comparable to state-of-the-art models 314 on widely used benchmarks, it shows clear advantages in complex, realistic scenarios involving 315 heterogeneous multiphysics systems. We validate this on a new dataset designed to reflect diverse 316 object types, physical interactions, and control scenarios in building systems, where our model 317 demonstrates strong zero-shot performance and further gains through few-shot finetuning, confirming 318 its suitability for real-world applications.
319 Despite promising results, several challenges remain. The dataset requires broader coverage of 320 scenarios and components to support generalization across diverse multiphysics environments. While 321 few-shot finetuning improves performance under short-term or similar conditions, it may degrade over 322 longer horizons or under significant distributional shifts. Future work will explore selective adaptation 323 strategies that automatically identify relevant finetuning targets. The current need for retraining 324 across different temporal granularities and spans also highlights the importance of improving model 325 flexibility. Further refinement of normalization strategies is needed to ensure consistency across 326 heterogeneous variables. Addressing these issues will enhance the model's robustness and scalability 327 in real-world physical systems.
9

328 References

329 [1] S Hochreiter. Long short-term memory. Neural Computation MIT-Press, 1997.

330 [2] Tianqi Chen and Carlos Guestrin. Xgboost: A scalable tree boosting system. In Proceedings of

331

the 22nd acm sigkdd international conference on knowledge discovery and data mining, pages

332

785�794, 2016.

333 [3] Brian K Nelson. Time series analysis using autoregressive integrated moving average (arima)

334

models. Academic emergency medicine, 5(7):739�744, 1998.

335 [4] Tom B Brown. Language models are few-shot learners. arXiv preprint arXiv:2005.14165, 2020.

336 [5] Tian Zhou, Peisong Niu, Liang Sun, Rong Jin, et al. One fits all: Power general time series

337

analysis by pretrained lm. Advances in neural information processing systems, 36:43322�43355,

338

2023.

339 [6] Chenxi Liu, Sun Yang, Qianxiong Xu, Zhishuai Li, Cheng Long, Ziyue Li, and Rui Zhao.

340

Spatial-temporal large language model for traffic prediction. arXiv preprint arXiv:2401.10134,

341

2024.

342 [7] Jiaxiang Dong, Haixu Wu, Yuxuan Wang, Yunzhong Qiu, Li Zhang, Jianmin Wang, and

343

Mingsheng Long. Timesiam: A pre-training framework for siamese time-series modeling. arXiv

344

preprint arXiv:2402.02475, 2024.

345 [8] Yong Liu, Haoran Zhang, Chenyu Li, Xiangdong Huang, Jianmin Wang, and Mingsheng

346

Long. Timer: Generative pre-trained transformers are large time series models. In Forty-first

347

International Conference on Machine Learning, 2024.

348 [9] Gerald Woo, Chenghao Liu, Akshat Kumar, Caiming Xiong, Silvio Savarese, and Doyen

349

Sahoo. Unified training of universal time series forecasting transformers. arXiv preprint

350

arXiv:2402.02592, 2024.

351 [10] Abhimanyu Das, Weihao Kong, Rajat Sen, and Yichen Zhou. A decoder-only foundation model

352

for time-series forecasting. arXiv preprint arXiv:2310.10688, 2023.

353 [11] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez,

354

Lukasz Kaiser, and Illia Polosukhin. Attention is all you need.(nips), 2017. arXiv preprint

355

arXiv:1706.03762, 10:S0140525X16001837, 2017.

356 [12] Haoyi Zhou, Shanghang Zhang, Jieqi Peng, Shuai Zhang, Jianxin Li, Hui Xiong, and Wancai

357

Zhang. Informer: Beyond efficient transformer for long sequence time-series forecasting. In

358

Proceedings of the AAAI conference on artificial intelligence, volume 35, pages 11106�11115,

359

2021.

360 [13] Yunhao Zhang and Junchi Yan. Crossformer: Transformer utilizing cross-dimension dependency

361

for multivariate time series forecasting. In The eleventh international conference on learning

362

representations, 2023.

363 [14] Bryan Lim, Sercan � Arik, Nicolas Loeff, and Tomas Pfister. Temporal fusion transformers

364

for interpretable multi-horizon time series forecasting. International Journal of Forecasting,

365

37(4):1748�1764, 2021.

366 [15] Chengxuan Ying, Tianle Cai, Shengjie Luo, Shuxin Zheng, Guolin Ke, Di He, Yanming Shen,

367

and Tie-Yan Liu. Do transformers really perform badly for graph representation? Advances in

368

neural information processing systems, 34:28877�28888, 2021.

369 [16] Qitian Wu, Wentao Zhao, Zenan Li, David P Wipf, and Junchi Yan. Nodeformer: A scalable

370

graph structure learning transformer for node classification. Advances in Neural Information

371

Processing Systems, 35:27387�27401, 2022.

372 [17] Yifan Xu, Weijian Xu, David Cheung, and Zhuowen Tu. Line segment detection using trans-

373

formers without edges. In Proceedings of the IEEE/CVF Conference on Computer Vision and

374

Pattern Recognition, pages 4257�4266, 2021.

10

375 [18] Lukasz Maziarka, Tomasz Danel, Slawomir Mucha, Krzysztof Rataj, Jacek Tabor, and Stanislaw

376

Jastrzebski. Molecule attention transformer. arXiv preprint arXiv:2002.08264, 2020.

377 [19] Xiaosong Jia, Penghao Wu, Li Chen, Yu Liu, Hongyang Li, and Junchi Yan. Hdgt: Heteroge-

378

neous driving graph transformer for multi-agent trajectory prediction via scene encoding. IEEE

379

transactions on pattern analysis and machine intelligence, 2023.

380 [20] Xiao Wang, Houye Ji, Chuan Shi, Bai Wang, Yanfang Ye, Peng Cui, and Philip S Yu. Het-

381

erogeneous graph attention network. In The world wide web conference, pages 2022�2032,

382

2019.

383 [21] Jake Grigsby, Zhe Wang, Nam Nguyen, and Yanjun Qi. Long-range transformers for dynamic

384

spatiotemporal forecasting. arXiv preprint arXiv:2109.12218, 2021.

385 [22] Wei Shao, Zhiling Jin, Shuo Wang, Yufan Kang, Xiao Xiao, Hamid Menouar, Zhaofeng

386

Zhang, Junshan Zhang, and Flora Salim. Long-term spatio-temporal forecasting via dynamic

387

multiple-graph attention. arXiv preprint arXiv:2204.11008, 2022.

388 [23] Michael Poli, Stefano Massaroli, Junyoung Park, Atsushi Yamashita, Hajime Asama, and

389

Jinkyoo Park. Graph neural ordinary differential equations. arXiv preprint arXiv:1911.07532,

390

2019.

391 [24] Chao Song, Youfang Lin, Shengnan Guo, and Huaiyu Wan. Spatial-temporal synchronous

392

graph convolutional networks: A new framework for spatial-temporal network data forecasting.

393

In Proceedings of the AAAI conference on artificial intelligence, volume 34, pages 914�921,

394

2020.

395 [25] Soumyanil Banerjee, Ming Dong, and Weisong Shi. Spatial�temporal synchronous graph

396

transformer network (stsgt) for covid-19 forecasting. Smart Health, 26:100348, 2022.

397 [26] Ziniu Hu, Yuxiao Dong, Kuansan Wang, and Yizhou Sun. Heterogeneous graph transformer. In

398

Proceedings of the web conference 2020, pages 2704�2710, 2020.

399 [27] Zijian Zhang, Xiangyu Zhao, Qidong Liu, Chunxu Zhang, Qian Ma, Wanyu Wang, Hongwei

400

Zhao, Yiqi Wang, and Zitao Liu. Promptst: Prompt-enhanced spatio-temporal multi-attribute

401

prediction. In Proceedings of the 32nd ACM International Conference on Information and

402

Knowledge Management, pages 3195�3205, 2023.

403 [28] Yuan Yuan, Jingtao Ding, Jie Feng, Depeng Jin, and Yong Li. Unist: A prompt-empowered

404

universal model for urban spatio-temporal prediction. In Proceedings of the 30th ACM SIGKDD

405

Conference on Knowledge Discovery and Data Mining, pages 4095�4106, 2024.

406 [29] Azul Garza, Cristian Challu, and Max Mergenthaler-Canseco. Timegpt-1. arXiv preprint

407

arXiv:2310.03589, 2023.

408 [30] Nate Gruver, Marc Finzi, Shikai Qiu, and Andrew G Wilson. Large language models are

409

zero-shot time series forecasters. Advances in Neural Information Processing Systems, 36,

410

2024.

411 [31] Ching Chang, Wei-Yao Wang, Wen-Chih Peng, and Tien-Fu Chen. Llm4ts: Aligning pre-trained

412

llms as data-efficient time-series forecasters. arXiv preprint arXiv:2308.08469, 2024.

413 [32] Ming Jin, Shiyu Wang, Lintao Ma, Zhixuan Chu, James Y Zhang, Xiaoming Shi, Pin-Yu

414

Chen, Yuxuan Liang, Yuan-Fang Li, Shirui Pan, et al. Time-llm: Time series forecasting by

415

reprogramming large language models. arXiv preprint arXiv:2310.01728, 2023.

416 [33] Chenxi Liu, Qianxiong Xu, Hao Miao, Sun Yang, Lingzheng Zhang, Cheng Long, Ziyue Li,

417

and Rui Zhao. Timecma: Towards llm-empowered time series forecasting via cross-modality

418

alignment. arXiv preprint arXiv:2406.01638, 2024.

419 [34] Shuhuai Ren, Linli Yao, Shicheng Li, Xu Sun, and Lu Hou. Timechat: A time-sensitive

420

multimodal large language model for long video understanding. In Proceedings of the IEEE/CVF

421

Conference on Computer Vision and Pattern Recognition, pages 14313�14323, 2024.

11

422 [35] Shengnan Guo, Youfang Lin, Ning Feng, Chao Song, and Huaiyu Wan. Attention based spatial-

423

temporal graph convolutional networks for traffic flow forecasting. In Proceedings of the AAAI

424

conference on artificial intelligence, volume 33, pages 922�929, 2019.

425 [36] Jiansong Liu, Yan Kang, Hao Li, Haining Wang, and Xuekun Yang. Stghtn: Spatial-

426

temporal gated hybrid transformer network for traffic flow forecasting. Applied Intelligence,

427

53(10):12472�12488, 2023.

428 [37] Chuxu Zhang, Dongjin Song, Chao Huang, Ananthram Swami, and Nitesh V Chawla. Het-

429

erogeneous graph neural network. In Proceedings of the 25th ACM SIGKDD international

430

conference on knowledge discovery & data mining, pages 793�803, 2019.

431 [38] Veenu Rani, Syed Tufael Nabi, Munish Kumar, Ajay Mittal, and Krishan Kumar. Self-supervised

432

learning: A succinct review. Archives of Computational Methods in Engineering, 30(4):2761�

433

2775, 2023.

434 [39] Yaochen Xie, Zhao Xu, Jingtun Zhang, Zhengyang Wang, and Shuiwang Ji. Self-supervised

435

learning of graph neural networks: A unified review. IEEE transactions on pattern analysis and

436

machine intelligence, 45(2):2412�2429, 2022.

437 [40] Kexin Zhang, Qingsong Wen, Chaoli Zhang, Rongyao Cai, Ming Jin, Yong Liu, James Y Zhang,

438

Yuxuan Liang, Guansong Pang, Dongjin Song, et al. Self-supervised learning for time series

439

analysis: Taxonomy, progress, and prospects. IEEE Transactions on Pattern Analysis and

440

Machine Intelligence, 2024.

441 [41] George Zerveas, Srideepika Jayaraman, Dhaval Patel, Anuradha Bhamidipaty, and Carsten

442

Eickhoff. A transformer-based framework for multivariate time series representation learning.

443

In Proceedings of the 27th ACM SIGKDD conference on knowledge discovery & data mining,

444

pages 2114�2124, 2021.

445 [42] Simon Vandenhende, Stamatios Georgoulis, Wouter Van Gansbeke, Marc Proesmans, Dengxin

446

Dai, and Luc Van Gool. Multi-task learning for dense prediction tasks: A survey. IEEE

447

transactions on pattern analysis and machine intelligence, 44(7):3614�3633, 2021.

448 [43] Jun Yu, Yutong Dai, Xiaokang Liu, Jin Huang, Yishan Shen, Ke Zhang, Rong Zhou, Eashan

449

Adhikarla, Wenxuan Ye, Yixin Liu, et al. Unleashing the power of multi-task learning: A

450

comprehensive survey spanning traditional, deep, and pretrained foundation model eras. arXiv

451

preprint arXiv:2404.18961, 2024.

452 [44] W Haixu, X Jiehui, J Wang, and L Mingsheng. Decomposition transformers with auto-

453

correlation for long-term series forecasting, 2022.

454 [45] Chao Chen, Karl F Petty, Alexander Skabardonis, Pravin P Varaiya, and Zhigang Jia. Freeway

455

performance measurement system: mining loop detector data. In Proceedings of the 80th

456

Annual Meeting of the Transportation Research Board. Citeseer, 2001.

457 [46] Ensheng Dong, Hongru Du, and Lauren Gardner. An interactive web-based dashboard to track

458

covid-19 in real time. The Lancet infectious diseases, 20(5):533�534, 2020.

459 [47] Covid-19 data repository by the new york times. https://github.com/nytimes/

460

covid-19-data. Accessed: 2025-04-27.

461 [48] US DOE. Application guide for ems energy management system�user guide, 2015.

462 [49] Haixu Wu, Jiehui Xu, Jianmin Wang, and Mingsheng Long. Autoformer: Decomposition trans-

463

formers with auto-correlation for long-term series forecasting. Advances in neural information

464

processing systems, 34:22419�22430, 2021.

465 [50] Yujie Fan, Mingxuan Ju, Chuxu Zhang, and Yanfang Ye. Heterogeneous temporal graph neural

466

network. In Proceedings of the 2022 SIAM International Conference on Data Mining (SDM),

467

pages 657�665. SIAM, 2022.

468 [51] Haotian Gao, Renhe Jiang, Zheng Dong, Jinliang Deng, Yuxin Ma, and Xuan Song. Spatial-

469

temporal-decoupled masked pre-training for spatiotemporal forecasting. arXiv preprint

470

arXiv:2312.00516, 2023.

12

471 [52] Haoyu Han, Mengdi Zhang, Min Hou, Fuzheng Zhang, Zhongyuan Wang, Enhong Chen,

472

Hongwei Wang, Jianhui Ma, and Qi Liu. Stgcn: a spatial-temporal aware graph learning method

473

for poi recommendation. In 2020 IEEE International Conference on Data Mining (ICDM),

474

pages 1052�1057. IEEE, 2020.

475 [53] Mengzhang Li and Zhanxing Zhu. Spatial-temporal fusion graph neural networks for traffic

476

flow forecasting. In Proceedings of the AAAI conference on artificial intelligence, volume 35,

477

pages 4189�4196, 2021.

478 [54] Zheng Fang, Qingqing Long, Guojie Song, and Kunqing Xie. Spatial-temporal graph ode

479

networks for traffic flow forecasting. In Proceedings of the 27th ACM SIGKDD conference on

480

knowledge discovery & data mining, pages 364�373, 2021.

481 [55] Jinliang Deng, Xiusi Chen, Renhe Jiang, Xuan Song, and Ivor W Tsang. St-norm: Spatial and

482

temporal normalization for multi-variate time series forecasting. In Proceedings of the 27th

483

ACM SIGKDD conference on knowledge discovery & data mining, pages 269�278, 2021.

484 [56] Shiyong Lan, Yitong Ma, Weikang Huang, Wenwu Wang, Hongyu Yang, and Pyang Li. Dstagnn:

485

Dynamic spatial-temporal aware graph neural network for traffic flow forecasting. In Interna-

486

tional conference on machine learning, pages 11906�11917. PMLR, 2022.

487 [57] Jiawei Jiang, Chengkai Han, Wayne Xin Zhao, and Jingyuan Wang. Pdformer: Propagation

488

delay-aware dynamic long-range transformer for traffic flow prediction. In Proceedings of the

489

AAAI conference on artificial intelligence, volume 37, pages 4365�4373, 2023.

490 [58] Hangchen Liu, Zheng Dong, Renhe Jiang, Jiewen Deng, Jinliang Deng, Quanjun Chen, and

491

Xuan Song. Staeformer: spatio-temporal adaptive embedding makes vanilla transformer sota

492

for traffic forecasting. arXiv preprint arXiv:2308.10425, 2023.

13

493 A Description of Typical Problems
494 We present two examples to highlight the significance of extending the problem within the context of 495 multiphysics systems (e.g., building systems). The first example involves a relatively simple dynamic 496 system model, which begins with the fan coil unit (FCU) in relation to the space and cooling source. 497 We then extend to a more complex system, which includes multiple types of objects and relationships, 498 with each type of object potentially having a large number of instances.

499 A.1 Example 1: Heat Exchange in Fan Coil Unit (FCU)
500 In the FCU, heat exchange occurs between air and water, and this process can be modeled using 501 differential equations. Let's define the problem and derive the equations step by step. 502 Problem Definition
503 The heat exchange process involves the flow of air and water through the FCU, where air absorbs heat 504 from the water and vice versa. The temperature dynamics for air and water are described as follows:
505 We first describe the air temperature dynamics. The rate of change of air temperature is governed by 506 the following equation:

m aircair

dTair(t) dt

=

m aircair(Tin,air(t) - Tout,air(t)) - Qheat,air(t)

(14)

507 where: - m air is the mass flow rate of air (kg/s), - cair is the specific heat capacity of air (J/kg�K), 508 Tin,air(t) and Tout,air(t) are the inlet and outlet air temperatures at time t (�C or K), - Qheat,air(t) is 509 the heat exchanged between air and water at time t (W).
510 Next, we consider the water temperature dynamics. The change in water temperature over time can 511 be described as:

m water

cwater

dTwater(t) dt

=

Qheat,water(t) -

Qwater,out(t)

(15)

512 where: - m water is the mass flow rate of water (kg/s), - cwater is the specific heat capacity of water 513 (J/kg�K), - Twater(t) is the water temperature at time t (�C or K), - Qheat,water(t) is the heat exchanged 514 between air and water at time t (W), - Qwater,out(t) is the heat lost by water to external factors at 515 time t (W).
516 The heat exchange between air and water is modeled by the following equation:

Qheat,air(t) = Qheat,water(t) = hair-waterAheat(Tair(t) - Twater(t))

(16)

517 where: - hair-water is the heat transfer coefficient between air and water (W/m��K), - Aheat is the 518 heat exchange area (m�), - Tair(t) and Twater(t) are the air and water temperatures at time t (K).
519 Derivation of Differential Equations
520 Combining the heat exchange formulas with the temperature dynamics, we get a system of differential 521 equations:

m aircair

dTair(t) dt

= m aircair(Tin,air(t) - Tout,air(t)) - hair-waterAheat(Tair(t) - Twater(t))

(17)

m water

cwater

dTwater dt

(t)

=

hair-waterAheat(Tair(t) - Twater(t)) - Qwater,out(t)

(18)

522 Introducing Temperature Difference 523 To simplify the equations, introduce the temperature difference:

14

T (t) = Tair(t) - Twater(t)

(19)

524 Thus, the air temperature and water temperature can be expressed as:

Tair(t) = Twater(t) + T (t)

(20)

525 Substituting this into the differential equations, we get: 526 For the air temperature equation:

dT (t)

m aircair dt = m aircair(Tin,air(t) - Tout,air(t)) - hair-waterAheatT (t)

(21)

527 For the water temperature equation:

m watercwater

dTwater dt

(t)

=

hair-waterAheatT (t) - Qwater,out(t)

(22)

528 Analytical Solution

529 For the temperature difference equation T (t), we obtain:

dT (t)

m aircair dt = m aircair(Tin,air(t) - Tout,air(t)) - hair-waterAheatT (t)

(23)

530 This is a first-order linear differential equation, which can be solved as:

T (t) = m aircair(Tin,air(t) - Tout,air(t))

1 - e-

hair-water Aheat m aircair

t

hair-waterAheat

531 Using the initial condition T0 = Tair,0 - Twater,0, we obtain:

(24)

Tair(t)

=

Twater(t)

+

m aircair(Tin,air(t) - Tout,air(t)) hair-waterAheat

1 - e-

hair-water Aheat m aircair

t

532 The analytical solution for the water temperature is:

(25)

Twater(t)

=

Twater,0

+

hair-waterAheatT0 m watercwater

1 - e-

hair-water Aheat m aircair

t

- Qwater,out(t) m watercwater

(26)

533 Challenges and Complexities
534 The heat lost by water, Qwater,out, is influenced by heat/cooling source objects, while Tin,air and 535 Tout,air are connected to spaces. Both heat/cooling source objects and spaces have their own distinct 536 features and dynamics. The primary challenge in modeling such a system lies in the complex 537 coupling of air and water dynamics, as well as the interactions between multiple spaces and Fan Coil 538 Units (FCUs). As the number of spaces and FCUs increases, the complexity of the system grows 539 exponentially, making it increasingly difficult to derive a closed-form solution. Therefore, the ability 540 to integrate multiple object types and relationships through neural network algorithms is a critical 541 requirement for addressing such problems.
542 Numerical Simulation and Prediction Using HGTFT
543 In this study, we assign different values to the static parameters in the previously defined mathematical 544 model and apply time-varying functions to the external variables, Qwater,out(t), Tin,air(t), and 545 Tout,air(t). Through numerical simulations, a dataset is generated, which is then used to train the 546 HGTFT-based model. The objective of this training is to predict the temperature profiles Twater(t) 547 and Tair(t) based on the temporal variations of the external variables and the given static parameters.

15

548 Figure 4 illustrates a numerical simulation where time-series values are generated under the assump549 tion of sinusoidal variations for Qwater,out(t), Tin,air(t), and Tout,air(t). The figure also shows the 550 corresponding predictions of Twater(t) and Tair(t) obtained using the HGTFT model.

,Z ZZ

K 

     
      
 



 




 


























































/ 

 

t 





 















'Z

WZ

Figure 4: Numerical simulation for Example 1 and predictions using the HGTFT model.

551 A.2 Example 2: Forecasting in a Heterogeneous Multiphysics HVAC Network
552 This example highlights a forecasting task in a complex HVAC operation scenario involving hetero553 geneous entities with interconnected physical relationships. As shown in Table 4, the task spans 554 multiple object types--such as environmental sensors, thermal zones, chillers, pumps, and air-side 555 equipment--each with distinct static attributes and time-dependent dynamics. The temporal fore556 casting goal varies across objects, with certain variables provided as future inputs (e.g., control 557 signals or setpoints), while others are to be predicted. This setup reflects real-world complexity 558 where forecasting depends on both physical coupling (e.g., energy and fluid flow) and system control 559 behavior.
16

Table 4: An example of an HVAC operation task, covering multiple object types--such as environment, general zone, chiller, chilled water pump (ACCCCP), cooling water pump (ACCCOP), cooling tower (ACCCOT), fan coil unit (ACATFC), and supply air fan (ACATFU)--along with their associated input and output variable types.

Object type
Environment GeneralZone
Chiller
ACCCCP ACCCOP ACCCOT
ACATFC
ACATFU

Static attribute
Area, volume, orientation
Rated cooling capacity, rated power
Rated power, rated flow rate, rated head Rated power, rated flow rate, rated head Rated power, rated air flow, number of fans, design outdoor wet-bulb temperature
Rated power, rated air flow, rated chilled water flow rate
Rated power, rated air flow

Input
Dynamic variable for the past
Outdoor temperature Indoor temperature, relative humidity Chilled water supply temperature, chilled water return temperature, chilled water flow rate Operating status, operating power, flow rate Operating status, operating power, flow rate Number of operating fans, air flow rate, leaving water temperature, water flow rate, leaving water temperature setpoint Supply air temperature, return air temperature, supply air temperature setpoint Fresh air flow rate, fan speed

Dynamic attribute for the future Outdoor temperature
Operating status Operating status Leaving water temperature Setpoint
Supply air temperature setpoint
Fan speed

Output
Dynamic attribute for the future
Indoor temperature, relative humidity Chilled water supply temperature, chilled water return temperature, chilled water flow rate Operating power, flow rate
Operating power, flow rate
Number of Operating fans, air flow rate, leaving water temperature, water flow rate
Supply air temperature, return air temperature
Fresh air flow rate

560 B MBS Dataset Details
561 The definitions of objects and relationships in the building operation systems are derived from a 562 publicly available, standardized data dictionary commonly used in the building automation domain. 563 The training dataset primarily consists of HVAC-related data, incorporating both empirical data 564 aggregated from diverse real-world deployments and synthetic data produced through a high-fidelity 565 simulation environment. Figure 5 presents an example of a partial 3D visualization from the 566 simulation setup, illustrating mappings between equipment and spatial zones, as well as detailed 567 interconnections such as piping and ductwork.
568 B.1 Real Project Data
569 We have accumulated a substantial dataset from a multitude of real-world projects, encompassing 570 various building subsystems such as energy management systems, security surveillance systems, 571 equipment and facility management systems, and building automation systems. The dataset comprises 572 a total of 1045 projects, with 508 projects containing relatively comprehensive information. The 573 dataset contains about 5B tokens and 16B time points data.
574 B.2 Simulation Data
575 Compared to real-world project data, simulations can involve a much larger number of variables, 576 including many that are difficult or even impossible to measure in the real world project but can be 577 calculated in a simulation environment. Additionally, simulations allow for the alteration of many 578 operating conditions, covering a much broader range of scenarios than real projects can achieve. 579 Given the astronomical number of possible parameter combinations, it is necessary to reduce the 580 number of generated simulation cases. This can be achieved by carefully selecting variable parameters 581 and applying orthogonal testing to optimize the case generation process. We constructed a massive 582 dataset of building energy simulations using EnergyPlus [48]. By systematically varying key building 583 parameters across 12 diverse base building models, we generated approximately 5,000 simulation 584 scenario cases. Each case provides high-resolution 15-minute data for a year, resulting in a dataset of 585 over 80B tokens and 600B time points data.
17

Figure 5: 3D illustration of a simulated building environment, showing spatial layout, service relationships between equipment and zones, and extensive duct and piping connections representing air and water flows in HVAC systems.

586 B.3 Comparison between Real Project and Simulation Data

587 We collected both simulated and real-world data for various variables, and Figure 6 illustrates a daily 588 profile of chiller plant cooling power, for instance. Overall, the simulated data closely aligns with 589 the real-world data, demonstrating a strong consistency. Due to the ability to simulate a wider range 590 of operating conditions, the simulated data offers a broader coverage of scenarios. This increased 591 diversity in the simulated conditions allows for a more comprehensive representation of potential 592 system behaviors, enhancing the robustness of the model training and its ability to generalize to
different operational contexts.



ZZ



^

EZZZZ





                 dZ
Figure 6: Comparison of a daily profile for chiller plant cooling power between real-world data and simulated data.
593

594 C Supplementary Explanation of Network Units and Formulas
595 C.1 Gated Residual Network (GRN)
596 The following description of the Gated Residual Network (GRN) is primarily based on the relevant 597 sections from the Temporal Fusion Transformer (TFT) paper [14]. The GRN introduces a gating

18

598 mechanism via the Gated Linear Unit (GLU) to regulate the flow of information and selectively pass 599 only the most relevant inputs. This design is critical for handling diverse data inputs effectively. The 600 GRN structure is described by Equations 27-29. The primary input a and the context input c are 601 processed through the Exponential Linear Unit (ELU) activation function, linear transformation, GLU, 602 and layer normalization. Weight matrices W1, W2, W3, and biases b1, b2 govern the transformation, 603 providing flexibility through selective non-linear processing.

GRN(a, c) = LayerNorm(a + GLU(1)),

(27)

604

605

1 = W12 + b1,

(28)

2 = ELU(W2a + W3c + b2).

(29)

606 The GLU is defined in Equation 30, where X is the input, W4 and W5 are learnable weights, b3 607 and b4 are biases, and  is the sigmoid function. The Hadamard product  modulates the GRN's 608 influence on the input a, allowing it to potentially skip processing when the GLU output approaches
609 zero. If no context vector is provided, c is set to zero.

GLU(X) = (W4X + b3)  (W5X + b4).

(30)

610 This modular structure enables the GRN to adapt flexibly to different input types and feature 611 combinations, enhancing the Variable Selection Networks' (VSNs) ability to identify and prioritize 612 key variables efficiently.

613 C.2 Variable Selection Network (VSN)

614 The variable selection weights  are computed to determine the contribution of each time-variant 615 feature xi to the aggregated embedding eagg. This is achieved through a Gated Residual Network
616 (GRN) and a softmax function as shown below:

 = [1, . . . , i, . . . , m] = Softmax(GRN([e1, . . . , ei, . . . , em], cs)),

(31)

617 where cs is the static covariate encoder and ei is the embedding vector of feature xi. The aggregated 618 entity embedding vector eagg is a weighted sum of all the m time-variant variable embeddings:

m

eagg = i GRN(ei).

(32)

i=1

619 VSN can be also used for static feature selection, and Figure 7 presents the VSN architecture, with 620 using GRN.

621 C.3 Transformer
622 The self-attention mechanism in Transformer layers enhances the embeddings by considering the 623 relationships between all elements in the input sequence, allowing the model to capture global context 624 and complex dependencies. The mechanism works by calculating a similarity score between each 625 query (Q) and key (K) pair, producing attention weights that reflect the importance of each element 626 in relation to others. These attention weights enable each element to be influenced by other relevant 627 elements in the sequence, leading to a dynamic and context-aware representation.
628 The self-attention mechanism computes the attention weights for a given set of query, key, and value 629 matrices Q, K, and V as follows:

QK T

Attention(Q, K, V ) = softmax  V,

(33)

dk

630 where Q, K, and V are the query, key, and value matrices, respectively. dk is the dimensionality of

631

the key vectors. The term

QK T dk

ensures that the dot-product similarity is normalized by the square

632 root of the dimensionality, preventing large values that could make the softmax function too sharp.

633 The softmax function is applied to the similarity scores to generate a probability distribution, which

634 is then used to weight the values in V .

635 The multi-head attention mechanism allows the model to capture information from multiple repre636 sentation subspaces. Instead of computing a single attention output, multiple attention heads are

19

Static Inputs

Static Data Alignment

Dynamic Inputs

Dynamic Data Alignment

Variable Selection
Variable Selection

Static Covariate Encoders
Fusion Embeddings

1
  

[1... ] (optional)

GRN

1

  

GRN



GRN Softmax

�



Figure 7: Overview of the entire workflow of the Fusion Layer, where both static and dynamic data pass through two Variable Selection Networks (VSN) with distinct parameters. The static features are selected by themselves, while dynamic data is filtered based on selected static covariates. The calculation mechanism of the VSN is also depicted in the diagram.

637 computed in parallel, and their results are concatenated and projected back to the original space. The 638 multi-head attention mechanism is defined as:

MultiHead(Q, K, V ) = [H1  � � �  Hh  � � �  HH ]WH ,

(34)

639 where Hh represents the output of the h-th attention head, computed as:

Hh = Attention(QWhQ, KWhK , V WhV ),

(35)

640 and WhQ, WhK , and WhV are learned weight matrices for the query, key, and value matrices, re641 spectively, for the h-th head. The symbol  denotes concatenation, meaning the outputs from all 642 attention heads are concatenated into a single vector. WH is a learned weight matrix that projects the 643 concatenated output back into the model's desired output dimension.
644 After the multi-head attention step, a feed-forward network (FFN) is applied to introduce non-linearity. 645 The FFN consists of two fully connected layers with a ReLU activation function applied between 646 them. This non-linearity enables the model to capture more complex relationships and dependencies 647 within the data.
648 Thus, the combination of self-attention and multi-head attention allows the Transformer model 649 to focus on different parts of the input sequence simultaneously, creating a more dynamic and 650 contextually aware representation, especially useful for tasks involving long-range dependencies and 651 complex sequence data.

652 C.4 Intra-relation Aggregation
653 To preserve graph heterogeneity and enable fine-grained relation modeling, we perform relation654 specific neighborhood aggregation using distinct BiLSTM encoders for each relation type.

20

655 At time step t, the system is represented as a heterogeneous graph Gt = (V, E, R), where R denotes 656 the set of edge relation types. For each node vi  V and relation r  R, we aggregate temporal 657 embeddings htje,tmp from neighbors vj  N(vi) using:

hia,gg (t)

=

1 |N(vi)|

BiLSTM(htje,tmp),
vj N(vi)

(36)

658 Unlike HetGNN, which shares encoders across neighbor types, we assign a distinct BiLSTM per 659 relation type r, allowing the model to disentangle heterogeneous physical or logical interactions. 660 For example, a room might be connected to others via either airflow or control signals--relations that 661 are semantically different and thus require different encoding strategies.

662 C.5 Inter-relation Aggregation
663 To integrate information from multiple relation types, we adopt a multi-head attention mechanism 664 over the aggregated embeddings hai,gg(t). For each attention head k = 1, . . . , K, attention coefficients 665 k are computed as:

k = softmax LeakyReLU ak[W khit,etmpW khai,gg(t)] ,

(37)

666 where W k  Rd�d is a learnable projection matrix and ak  R2d is a shared attention vector for 667 the k-th head. The final graph-based embedding for node vi is:

hig,rtaph

=

1 K

K

L
kW khia,gg(t),

k=1 =1

(38)

668 This fusion mechanism allows the model to assign adaptive weights to different relation types per 669 attention head, enabling robust modeling of heterogeneous dependencies. Compared to early fusion 670 approaches, this method provides enhanced flexibility and improved representation quality for nodes 671 participating in multi-relational contexts.

672 D Model Version Comparison
673 This section presents a systematic comparison of different model variants for time-series forecasting 674 in complex building operation systems. All models are trained on the MBS dataset, using the proposed 675 HGTFT architecture. The resulting pretrained model, specialized for the building domain, is termed 676 BOSG (Building Operation System Generator). We explore a range of model configurations by 677 varying embedding dimensions, network depth, and overall parameter count to analyze trade-offs 678 between predictive performance, model size, and training efficiency.
679 D.1 Embedding Dimension Adjustment
680 We tested four embedding dimensions (64, 128, 256, and 512), while keeping the architecture 681 constant: one temporal layer, one graph layer, and two additional temporal layers. Results in Table 5 682 show that 256-d offers a strong trade-off between accuracy and efficiency. Although 512-d provides 683 marginal MSE improvements, the parameter increase is substantial, with limited performance benefit.
684 D.2 Model Layer Adjustment
685 We compared multiple network layer configurations, modifying the order and count of temporal and 686 graph layers (see Table 6). Results indicate that placing a temporal layer before the graph layer is 687 essential for capturing temporal context prior to modeling inter-object relations. Additional temporal 688 layers after the graph layer further improve performance, but benefits plateau beyond two layers.

21

Table 5: Performance comparison of various model configurations with different embedding dimensions.

Embedding dimension
64-d 128-d 256-d 512-d

Model size
22,241,773 81,437,154 310,800,689 1,173,418,849

MSE
0.0098 0.0059 0.0027 0.0026

RCS
0.0168 0.0045 0.0012 0.0012

CRS
0.434 0.396 0.312 0.320

FDS
0.491 0.448 0.405 0.413

Table 6: Performance comparison of various model configurations with different network layer architectures.

Layer configuration
Graph+Temporal Temporal+Graph Temporal+Graph�2 (Temporal+Graph)�2 (Temporal+Graph)�3 Temporal+Graph+Temporal Temporal�2+Graph+Temporal Temporal�2+Graph+Temporal�2 Temporal+Graph+Temporal�2 Temporal+Graph+Temporal�3

Model size
197,075,249 197,075,249 213,697,841 270,560,561 344,045,873 253,937,969 310,800,689 367,663,409 310,800,689 367,663,409

MSE
0.0068 0.0056 0.0053 0.0039 0.0033 0.0037 0.0036 0.0028 0.0027 0.0026

RCS
0.0025 0.0021 0.0020 0.0018 0.0015 0.0016 0.0016 0.0013 0.0012 0.0012

CRS
0.487 0.469 0.454 0.413 0.375 0.395 0.386 0.306 0.312 0.304

FDS
0.536 0.480 0.477 0.439 0.414 0.468 0.442 0.399 0.405 0.397

689 D.3 Scaling Study and Model Variants
690 We conducted a scaling study on the BOSG model to investigate the relationship between model size, 691 computation, and forecasting performance. Four BOSG configurations were trained with parameter 692 sizes of 20M, 80M, 310M, and 1.26B, each using 30K iterations and a fixed global batch size of 64. 693 All model variants adopted 8 attention heads and incorporated up/down projection layers to enhance 694 feature representation. Their architectural details and evaluation results are summarized in Table 7. 695 As model size increased, the primary forecasting metric (MSE) consistently decreased from 0.0107 696 to 0.0025, with notable gains up to 310M parameters. However, performance improvement between 697 the 310M and 1.26B models was marginal, indicating diminishing returns at larger scales.
698 To better understand compute-performance efficiency, we saved model checkpoints at specific 699 FLOPS intervals during training and plotted the resulting MSE values on a log scale. As shown 700 in Figure 8, training performance improved with increasing computational budget, although the 701 rate of improvement flattened beyond the 310M model. All experiments were conducted on a high702 performance system consisting of eight NVIDIA A800 GPUs (80GB memory each), providing 3456 703 tensor cores in total. This setup enabled efficient parallel training, with the largest model (1.26B) 704 completing 30K iterations in approximately three days. These findings provide practical guidance for 705 compute-optimal scaling in time-series modeling.

Table 7: Performance comparison of BOSG model variants with varying parameter sizes and configurations.

Version
20M 80M 310M 1.26B

Params

Embedding Layer configuration

19,164,316 64-d 77,202,922 128-d 310,800,689 256-d 1,258,271,153 512-d

Graph+Temporal Temporal+Graph+Temporal Temporal+Graph+Temporal�2 Temporal+Graph+Temporal�3

MSE RCS CRS
0.0107 0.0184 0.496 0.0073 0.0055 0.435 0.0027 0.0012 0.312 0.0025 0.0012 0.307

FDS
0.519 0.481 0.405 0.416

22



D

D



D





D^













&>KW^Z

Figure 8: Training MSE vs. FLOPS (log scale) for different BOSG model sizes (20M, 80M, 310M, 1.26B) on the SSL masked time-series modeling task.

706 E Self-supervised Learning
707 E.1 Loss Function Details for Self-supervised Learning
708 The following describes the loss functions employed in our self-supervised learning (SSL) tasks, 709 aimed at ensuring clarity and reproducibility. For masked time-series modeling, the reconstruction 710 error is quantified using the Mean Squared Error (MSE) as follows:

MSE =

1 N

 N1
i=1  Fi



Fi

1

f =1  Mi,f

Mi,f



(yi,f (t) - y^i,f (t))2 ,

t=1

(39)

711 where N represents the number of nodes, Fi denotes the number of features for the i-th node, and 712 Mi,f is the number of masked time points for each feature.
713 For the graph-based task, the Binary Cross-Entropy (BCE) loss function is utilized to evaluate the 714 classification accuracy of edge predictions, defined as:

1 Nr

BCE

=

- Nr

i=1

(ri log(r^i) +

(1

- ri) log(1 -

r^i)) ,

(40)

715 where Nr represents the number of samples, r^i is the predicted relation, and ri denotes the true 716 relation value.

717 E.2 Model Training Experiments for Self-supervised Relationship Learning Task
718 We conducted experiments for self-supervised relationship learning task with the HGTFT model to 719 identify which network layers are essential to update and which can remain fixed. Additionally, we 720 evaluated the prediction results when the parameters of the task-specific linear transformation layer 721 were either initialized randomly without updates or jointly updated alongside HGTFT. Further, we 722 examined the effect of initializing HGTFT parameters either randomly or using pre-trained weights 723 from a masked time-series modeling task. The results of these validation experiments are summarized 724 in Table 8.
725 The experimental results revealed that updating the network layers responsible for the temporal and 726 graph embeddings is crucial for task performance. Additionally, reusing the pre-trained parame727 ters from the masked time-series modeling task provided a significant improvement over random 728 initialization. Interestingly, the task-specific linear output layer primarily acted as a dimensionality 729 transformation and had minimal impact on the prediction results. Based on these observations, we 730 determined that the optimal approach involves initializing the base HGTFT model parameters from 731 the trained masked time-series modeling task, updating only the temporal and graph embeddings, and 732 leaving the task-specific linear output layer randomly initialized and fixed during training.

23

Table 8: Experimental results of masked edge modeling for various model update approaches.

Case No.
Case 1 Case 2 Case 3 Case 4 Case 5

HGTFT update layer
node, temporal, graph temporal, graph graph temporal, graph temporal, graph

Task NW
Update Update Update w/o update w/o update

Initialization
Random Random Random Random Masked time-series modeling

loss (BCE)
0.34 0.35 0.42 0.35 0.28

733 E.3 Training Pipeline for Self-Supervised Learning

734 In our self-supervised learning approach, we prioritized the masked time-series modeling task as 735 the primary objective, with the masked edge modeling task as a secondary target. The goal was to 736 minimize the loss of the masked edge modeling task while ensuring that the loss of the masked time737 series modeling task increased by no more than 10% from its optimal value. A series of sequential 738 training experiments were conducted to achieve this balance, and the results are summarized in 739 Table 9.

Table 9: Experiment results for the self-supervised learning pipeline.

Step No.
Step 1 Step 2 Step 3 Step 4 Step 5 Step 6 Step 7

Masked time-series modeling

Task on/off Starting loss Ending loss

On

1.8421

0.0027

Off

0.0027

0.6439

On

0.6439

0.0028

Off

0.0028

0.2781

On

0.2781

0.0026

Off

0.0026

0.2673

On

0.2673

0.0026

Masked edge modeling

Task on/off Starting loss Ending loss

Off

N/A

0.6942

On

0.6942

0.2885

Off

0.2885

0.4526

On

0.4526

0.2640

Off

0.2640

0.3304

On

0.3304

0.2595

Off

0.2595

0.3184

740 Through a total of seven rounds of alternating training between the two tasks, we observe a consistent 741 decrease in the loss for the masked time-series modeling task before each training session, with little 742 change in the loss after training. In contrast, for the masked edge modeling task, the loss values 743 showed noticeable reductions both before and after training in each round. Notably, the final round 744 of training for the masked time-series modeling task had minimal impact on the graph relationship 745 prediction, suggesting that the model had converged and further training on this task no longer 746 significantly affected the performance of the masked edge modeling task.

747 F Supervised Learning
748 F.1 Supervised Learning subtask model
749 Each subtask shares a unified decoder structure (see Figure 9), where masked attention connects 750 historical embeddings to future targets. GRN blocks and lightweight dense projections are included 751 for stable adaptation. Fine-tuning is performed in two stages: task-level tuning updates only task752 specific parameters, while project-level tuning adjusts the dense head to align with limited real-world 753 data, preserving general representations learned during pretraining.
754 F.2 Supervised Learning Training Task
755 Forecasting tasks in multiphysics systems exhibit substantial diversity due to the heterogeneity 756 of entities, variable types, and interaction structures. To capture this complexity, we construct a 757 suite of supervised learning tasks based on scenario-specific interaction topologies. Each scenario 758 is represented as a heterogeneous graph comprising distinct physical entities (e.g., thermal zones, 759 fluid circulation units, environmental sensors) and their relationships, as illustrated in Figure 10 for 760 scenario 3.3.

24

(a) Task fine-tuning







(b) Project

fine-tuning

Dense

GRN

Gate Add & Norm

Masked Multi-head Attention













Dense

GRN

Gate Add & Norm

Figure 9: Model structure for a typical prediction subtask with two fine-tuning phases.

Task

Object

Containment relationship

Link relationship

Figure 10: Topology of tasks and entity types in a building multiphysics system. Each scenario defines a specific combination of interconnected entities, identified by a unique scenario ID. Highlighted example 3.3 includes Environment, General Zone, Chiller, Chilled/ Cooling Water Pumps (ACCCCP/ACCCOP), Cooling Tower (ACCCOT), Fan Coil Unit (ACATFC), and Supply Air Fan (ACATFU).

761 Beyond structural diversity, variations in variable availability across entities further contribute to task 762 differentiation. We first define original tasks by selecting strongly correlated entities and predicting 763 all of their dynamic variables for future time points. Derived tasks are then generated by selectively 764 masking or revealing subsets of variables in the future, simulating diverse observability conditions. 765 An example of such task construction is provided in Table 4.

766 F.3 Mean Square Error for Supervised Learning

767 The accuracy loss, denoted as LMSE, is quantified using the Mean Squared Error (MSE) across all 768 entities for each task, as formally defined below:

1 LMSE = N

N
(yi(t, Tfuture) - y^i(t, Tfuture))2 ,

(41)

i=1

25

769 where N represents the number of entities, which may vary across different tasks. The terms 770 yi(t, Tfuture) and y^i(t, Tfuture) refer to the true and predicted values, respectively, for the time period 771 from t + 1 to t + Tfuture, corresponding to all dynamic prediction features of the i-th entity. For the 772 sake of brevity and clarity, the feature dimension is omitted from the formula.

773 F.4 Reasonableness Checks Score

774 In complex physical systems, time series predictions must not only achieve numerical accuracy but 775 also respect fundamental physical laws and operational constraints. We propose the Reasonableness 776 Checks Score (RCS) as an auxiliary evaluation metric to quantify the degree to which predicted values 777 conform to domain-specific physical expectations. Rather than being limited to any particular field, 778 the RCS framework is designed to be modular and extensible, supporting multi-domain constraints 779 across various physical and engineered systems.
780 To structure this assessment, we categorize reasonableness checks into four generalized dimensions:

781

1. Physical State Bounds: Core physical quantities (e.g., temperature, pressure, flow rate,

782

power) should remain within known feasible or safe ranges, derived from empirical knowl-

783

edge or physical laws.

784

2. Energy and Resource Balance: Energy usage, mass flow, or material consumption should

785

be consistent with input-output relationships and operational schedules. Sudden discon-

786

tinuities or unrealistic surges may indicate violations of conservation principles or faulty

787

control.

788

3. System Operating Constraints: Devices or subsystems should operate in valid configura-

789

tions, respecting timing constraints, activation conditions, and logical dependencies (e.g.,

790

cooling should not activate when the system is already below the lower threshold).

791

4. Inter-Component Consistency: Multiple subsystems interacting within the same envi-

792

ronment should exhibit consistent behavior. For example, responses to a shared external

793

stimulus should not contradict each other or physical causality.

794 Each reasonableness check can be modeled as a differentiable function that penalizes violations of 795 soft physical constraints. The total RCS loss is defined as:

K

LRCS = gk (y^k(t, Tfuture)) ,

(42)

k=1

796 where gk(�) denotes the k-th check function applied to the predicted output y^k(t, Tfuture), and K is 797 the total number of checks relevant to the task.

798 Example 1: Bounded Range Check. For a physical variable y^(t) constrained within a range 799 [ymin, ymax], the penalty term can be formulated as:

grange(y^(t)) =  � max (0, y^(t) - ymax)2 + max (0, ymin - y^(t))2 ,

(43)

800 where  is a weighting coefficient controlling the penalty strength at each time point t.
801 Example 2: Energy Conservation Check. In multi-physical systems, the principle of energy 802 conservation often serves as a key constraint. For instance, in a thermal process involving heat 803 exchange, the heat entering a system at time t should approximately equal the sum of the heat 804 leaving the system and the internal losses, i.e., Qin(t)  Qout(t) + Qloss(t). To enforce this physical 805 constraint on predicted outputs, we define the energy conservation check function as:

genergy(t) =  �

Q^in(t) - Q^out(t) - Qloss(t)

2
,

(44)

806 where Q^in(t) and Q^out(t) denote the predicted input and output energy at time t, and Qloss(t) is a 807 predefined (or estimated) time-dependent loss term. The scalar  controls the importance of this 808 check. This function penalizes deviations from the expected energy balance at each timestep, thereby 809 promoting physically consistent predictions.

26

810 F.5 Correlation-Based Score
811 The Correlation-Based Score (CBS) evaluates the statistical correlation between predicted and true 812 values in time-series forecasting by computing the Pearson correlation coefficients for both predicted 813 and true values, determining the deviation between these correlations for each variable pair, and then 814 calculating the loss as the Mean Squared Error (MSE) of these deviations.
815 The formula for the CBS loss Lcorr is given by:

1L LCBS = L

|(y^i, y^j) - (yi, yj)|2 ,

(45)

l=1

816 Where L is the number of variable pairs in the prediction task. (y^i, y^j) is the Pearson correlation 817 coefficient between the predicted values y^i and y^j, and (yi, yj) is the Pearson correlation coefficient 818 between the true values yi and yj.

819 F.6 Frequency Domain Similarity

820 To calculate the similarity between two time-series datasets in the frequency domain, we can use the 821 Fourier Transform to convert both datasets from the time domain to the frequency domain and then 822 compare their frequency components. The steps are stated as following:

823

1. Fourier Transform: Apply the Fourier Transform to each time series to obtain the amplitude

824

and phase spectra. Let AX (f ) and X (f ) be the amplitude and phase of the first time-series

825

data across frequencies f . Similarly, AY (f ) and Y (f ) represent the amplitude and phase

826

of the second time series.

827

2. Amplitude Cosine Similarity: Define the cosine similarity for the amplitude spectra of the

828

two time-series datasets as follows:

Samp =

N f =1

AX

(f

)

�

AY

(f

)

(46)

N f =1

AX

(f

)2

�

N f =1

AY

(f

)2

829

where N is the number of frequency components. This metric evaluates the similarity in

830

amplitude between the two datasets.

831

3. Phase Cosine Similarity: Define the cosine similarity for the phase spectra by converting

832

the phase angles into their respective sine and cosine components:

Sphase =

N f =1

(cos(X

(f

))

�

cos(Y

(f

))

+

sin(X

(f

))

�

sin(Y

(f

)))

N f =1

(cos(X

(f

))2

+

sin(X

(f

))2)

�

N f =1

(cos(Y

(f

))2

+

sin(Y

(f

))2)

(47)

833

This metric evaluates the alignment of phase angles between the two time series.

834

4. Combined Frequency Domain Similarity: Finally, define the combined frequency domain

835

similarity Sfreq using a weighted sum of the amplitude and phase similarities:

Sfreq = Samp + Sphase

(48)

836

where  and  are weights that can be adjusted based on the relative importance of amplitude

837

and phase similarity. This combined metric Sfreq captures both amplitude and phase

838

alignment, offering a comprehensive measure of similarity between the two time-series

839

datasets in the frequency domain. The loss for Frequency Domain Similarity (FDS), LFDS,

840

is 1 - Sfreq.

841 F.7 Supervised Learning Pipeline
842 The supervised learning pipeline is organized into five stages to enhance the foundation model's 843 ability to aggregate and represent information, building on the self-supervised phase and improving 844 its applicability to generalizable time-series prediction tasks. The primary objective is to enhance the

27

Table 10: Supervised learning pipeline with loss weights.

Stage No. Foundation model update Task model update Learning rate a1 a2 a3 a4

Stage 1

N

Stage 2

Y

Stage 3

Y

Stage 4

Y

Stage 5

Y

Y

0.1

1000

Y

0.01

0.5 0.1 0.2 0.2

N

0.005

0.7 0.1 0.1 0.1

N

0.003

0.7 0.3 0 0

N

0.001

0.5 0.5 0 0

845 adaptability and representational capacity of the foundation model, rather than focusing solely on 846 maximizing accuracy for individual time-series subtasks. Each stage refines a specific aspect of the 847 model, as summarized in Table 10.
848 In Stage 1, the parameters of the foundation model, initialized from the self-supervised phase, are 849 frozen, with only the task-specific parameters being updated. This allows the model to quickly adapt 850 to a reasonable accuracy range, using a learning rate of 0.1, while prioritizing the MSE loss function.
851 In Stage 2, both the foundation model and task-specific models are jointly trained, with the learning 852 rate gradually decaying from 0.1 to 0.01. This stage aims to improve prediction accuracy and 853 gradually bring it closer to optimal performance. The loss weights are adjusted to strike a balanced 854 consideration of the different loss functions.
855 In Stages 3, 4, and 5, the task-specific parameters are frozen, and the foundation model is further 856 refined to enhance generalization capability. The learning rate is progressively reduced to 0.005, 857 0.003, and 0.001, respectively. During these stages, the loss weights are adjusted to refine model 858 performance. In Stage 3, the focus is on improving accuracy with minimal adjustments to the 859 consistency and rationality losses. In Stages 4 and 5, the loss weights are updated to place greater 860 emphasis on LRCS, promoting improved rationality and domain-specific reasoning.
861 Data is allocated across the five stages following a 1:3:4:1:1 ratio. The majority of the data is 862 utilized during the second and third stages for joint training and generalization, while the final stages 863 concentrate on fine-tuning the foundation model for improved rationality and consistency.

864 G Baseline Methods Selection

865 To evaluate the performance of HGTFT across zero-shot and few-shot forecasting tasks, we compare 866 it against diverse baselines, including classic models (No LMs), time-series large models (Time LMs), 867 and large language model-based methods (LLMs). These methods differ in how they handle input 868 modalities such as time-series (TS), static metadata (Static), and graph structure (Graph), as detailed 869 in Table 11. For each method, we selected the most capable open-source version available to ensure a 870 fair comparison.
871 Below, we provide an overview of the selected baseline methods and their respective adaptations to 872 our setting:

873

� LSTM and Autoformer: Forecast each variable independently, without incorporating static

874

or relational information. Their outputs are aggregated through post-processing to construct

875

full multivariate predictions.

876

� TFT: Combines multivariate time-series data with static features to perform object-level

877

forecasting. It supports variable selection and interpretable attention mechanisms but does

878

not model inter-object dependencies.

879

� HTGNN: Utilizes graph-structured time-series inputs, leveraging the relationships between

880

objects to perform dynamic variable forecasting in a heterogeneous setting.

881

� STD-MAE: Utilizes graph-structured time-series inputs in a homogeneous setting, where

882

the system is decomposed into multiple homogeneous subgraphs. Each subgraph is mod-

883

eled independently to capture localized spatial-temporal patterns, and the predictions are

884

subsequently aggregated to form the overall system-level forecast.

28

885

� TimesFM and MOIRAI: Encode each object type's time-series data sequentially, forecast-

886

ing each variable independently. These models do not utilize static or graph information;

887

instead, multivariate predictions are obtained by batching univariate forecasts.

888

� LLMTime and Time-LLM: Process multiple object instances simultaneously using only

889

time-series data. These LLM-based models do not account for static metadata or inter-

890

instance relationships, but benefit from large-scale pretraining and context-aware generation.

Table 11: Baseline methods summary.

Method
LSTM Autoformer TFT HTGNN STD-MAE TimesFM MOIRAI LLMTime Time-LLM

Input Type
TS TS TS, Static TS, Graph TS, Graph TS TS TS TS

Category
No LM No LM No LM No LM No LM Time LM Time LM LLM LLM

Model Version
-- -- -- -- -- 200M 1.1-R-large LLaMA-2 70B LLaMA 7B

891 In recent years, there has been a large number of work focusing on spatial-temporal forecasting 892 in relatively simple settings involving homogeneous object types and graph structures. Although 893 these works differ from the problem definition and setting in our study, we include several widely 894 recognized spatial-temporal forecasting algorithms from the past 4 years for a more comprehensive 895 comparison. We evaluate their performance on four standard datasets: PEMS04, PEMS08, COVID896 19 (JHU), and COVID-19 (NYT). As shown in Table 12, while recent methods continue to make 897 marginal improvements in these benchmarks, the performance gap is narrowing. This highlights a 898 critical limitation: the lack of methods and datasets capable of handling more complex scenarios. 899 Addressing this gap is the primary motivation of our work.

Table 12: Performance comparison on PEMS04, PEMS08, COVID-19 (JHU), COVID-19 (NYT) datasets. Best results are in bold, second best are underlined.

Model

PEMS04

MAE

RMSE

PEMS08

MAE

RMSE

COVID-19 (JHU)

MAE

RMSE

COVID-19 (NYT)

MAE

RMSE

LSTM [1] Autoformer [49] TFT [14] STformer [21] TimesFM [10] MOIRAI [9] LLMTime [30] Time-LLM [32] ASTGCN [35] STGCN [52] STSGCN [24] STFGNN [53] STGODE [54] STNorm [55] DSTAGNN [56] HTGNN [50] PDFormer [57] STAEformer [58] STD-MAE [51]

32.48 � 0.38 32.39 � 0.43 31.32 � 0.35 31.69 � 0.48 32.57 � 0.43 33.31 � 0.45 33.69 � 0.52 32.23 � 0.40 23.46 � 0.27 21.72 � 0.34 21.26 � 0.28 19.24 � 0.25 21.63 � 0.31 19.07 � 0.28 19.87 � 0.33 21.01 � 0.37 18.60 � 0.29 18.62 � 0.30 17.85 � 0.27

55.51 � 0.74 53.19 � 0.75 48.37 � 0.67 55.70 � 0.71 55.94 � 0.68 55.51 � 0.72 52.49 � 0.76 52.18 � 0.67 34.88 � 0.59 34.61 � 0.57 34.42 � 0.50 31.18 � 0.55 33.30 � 0.49 31.91 � 0.52 30.80 � 0.53 36.44 � 0.56 29.94 � 0.51 29.65 � 0.44 29.72 � 0.44

24.98 � 0.38 25.56 � 0.34 24.63 � 0.36 24.91 � 0.44 23.93 � 0.38 24.03 � 0.32 26.68 � 0.40 27.74 � 0.48 17.91 � 0.31 18.73 � 0.35 17.86 � 0.32 16.76 � 0.29 16.14 � 0.31 15.05 � 0.27 15.95 � 0.32 18.22 � 0.38 12.82 � 0.26 12.97 � 0.26 13.67 � 0.28

41.71 � 0.43 41.65 � 0.44 39.74 � 0.42 43.23 � 0.59 42.41 � 0.56 42.49 � 0.56 43.94 � 0.44 40.01 � 0.44 28.80 � 0.47 28.05 � 0.50 27.45 � 0.45 25.74 � 0.44 25.46 � 0.45 25.64 � 0.41 24.53 � 0.38 27.04 � 0.48 22.62 � 0.35 24.21 � 0.35 22.62 � 0.36

122.42 � 1.41 115.77 � 1.08 121.81 � 1.43 72.42 � 0.90 99.75 � 1.10 105.74 � 1.26 115.37 � 1.22 95.01 � 1.13 58.10 � 0.61 52.94 � 0.63 53.19 � 0.55 51.45 � 0.56 56.84 � 0.66 46.68 � 0.53 50.45 � 0.57 46.24 � 0.51 46.57 � 0.58 47.58 � 0.59 47.75 � 0.60

232.11 � 3.51 198.67 � 2.48 261.77 � 3.20 166.86 � 2.13 216.63 � 2.99 234.24 � 2.70 216.74 � 2.71 201.14 � 2.68 109.14 � 1.91 110.63 � 1.68 111.51 � 1.65 101.48 � 1.72 106.01 � 1.66 99.34 � 1.58 100.51 � 1.57 102.73 � 1.56 93.48 � 1.21 96.87 � 1.34 92.62 � 1.27

70.59 � 0.85 62.37 � 0.76 71.36 � 0.84 49.63 � 0.64 57.07 � 0.72 81.05 � 0.96 72.24 � 0.90 83.17 � 1.01 33.71 � 0.48 37.25 � 0.44 34.58 � 0.46 33.00 � 0.48 32.09 � 0.44 30.59 � 0.40 31.49 � 0.46 31.16 � 0.49 28.69 � 0.44 24.62 � 0.41 26.69 � 0.45

139.18 � 1.71 133.35 � 1.68 158.93 � 2.30 123.01 � 1.51 113.45 � 1.62 134.57 � 1.94 157.31 � 1.87 146.45 � 2.02 93.55 � 1.37 88.62 � 1.27 89.42 � 1.31 82.17 � 1.38 81.72 � 1.33 80.32 � 1.21 76.50 � 1.31 75.98 � 1.29 71.70 � 1.12 77.43 � 1.30 72.98 � 1.21

HGTFT (Ours) 19.94 � 0.34 32.16 � 0.54 16.43 � 0.34 25.08 � 0.41 41.54 � 0.44 94.38 � 1.20 25.69 � 0.42 65.64 � 1.04

900 H Normalization Methods
901 To evaluate the effectiveness of different normalization methods, using MSE directly on normalized 902 data is not appropriate, as each method applies a unique scaling to the variables, which would 903 make MSE comparisons unfair. Instead, we reverse-normalize the variables before calculating the 904 evaluation metrics to ensure a fair comparison of methods. However, the diverse ranges of the 905 original variables after reverse normalization pose challenges in balancing weights across variables. 906 To address this, we focus on key variables from the training tasks and compute statistical metrics
29

/ZZ 

ZZt2

    
            

             

             

             

'Z

ZZ

&Z

/tZ2

Figure 11: Visualization of time-series forecasting for key variables of a room object, predicting the next 7 days based on the past 7 days. Predictions include zero-shot and few-shot (with one month of fine-tuning data).

907 for each individually. Their CV-RMSE values are listed in Table 13. As shown, the "Multi-Instance 908 Normalization" method achieves more balanced prediction performance across various variables 909 compared to the other methods.

Table 13: Comparison of average relative errors among various normalization methods. The average error is calculated using the difference between the maximum and minimum values of the actual data for each instance variable as the base for CV-RMSE computation, excluding outlier instances such as devices that have been continuously inactive. The average CV-RMSE is computed for all instances of the same variable type.

Object Type Room Chiller
Chilled Water Pump Cooling Water Pump Cooling Tower Fan Coil Unit Supply Air Fan

Typical Variable
Indoor Temperature CO2
Chilled Water Supply Temperature Chilled Water Return Temperature Chilled Water Flow Rate
Operating Power Flow Rate
Operating Power Flow Rate
Leaving Tower Water Temperature Water Flow Rate
Supply Air Temperature Return Air Temperature
Fresh Air Flow Rate

Normalization Method

Min-Max Z-score Multi-Instance

2.1% 2.4%

2.0% 2.5%

2.9% 2.6%

7.9% 16.3% 45.6%

8.1% 14.6% 33.9%

6.8% 11.2% 16.8%

34.6% 39.9%

33.7% 38.2%

13.6% 12.8%

42.5% 45.5%

42.6% 48.4%

15.7% 16.1%

23.0% 35.3%

24.3% 33.8%

7.6% 15.5%

9.8% 5.7%

9.2% 6.1%

8.3% 3.6%

41.1% 40.7%

21.3%

30

t



Z ^ Z





  



       

             

             

             

'Z

ZZ

&Z



Figure 12: Visualization of time-series forecasting for key variables of a fan coil unit object, predicting the next 7 days based on the past 7 days. Predictions include zero-shot and few-shot (with one month of fine-tuning data).

ZZZ t

 3Z

   
      
      
  

             

             

             

'Z

ZZ

&Z

Z t

Figure 13: Visualization of time-series forecasting for key variables of a chiller system object, predicting the next 7 days based on the past 7 days. Predictions include zero-shot and few-shot (with one month of fine-tuning data).

31

/Zt2 ZZt2 /ZZ Z ^ Zt
Zt Z3 ZZZt





























  







   









   



    

   





 






  

    

 









   



    























 







   







   

    

'Z

ZZ

Figure 14: Curves for one day of three related object instances: Room, Fan Coil Unit, and Chiller System, along with their zero-shot prediction results. The left column shows three key variables for the Room object, the middle column for the Fan Coil Unit, and the right column for the Chiller System.

^^>

^^>





D^ZZ^^> ZZ^^>





 






 DZ

DZ

DZ 

Figure 15: Comparison of three SSL training strategies: separate training, simultaneous training, and alternating training. Task 1 (masked time-series modeling) uses MSE loss, while Task 2 (masked edge modeling) uses BCE loss.

32

D^

     K^'D
     K^'D

, ,

, ,

&^

Z^





 K^'D       K^'D

, ,

, ,

Z^

Figure 16: Performance comparison of the BOSG-310M model under three settings: full training, half the number of training cases, and half the number of tasks. Evaluation is based on multiple metrics.

D^



/



/



/ /



/ / /





 













W

Figure 17: Prediction accuracy for daily rolling forecasts over a 7-day horizon. Each line represents a different input patch length, ranging from 1 to 7 days.

910 I Time Series Forecasting Visualization
911 To facilitate a qualitative analysis of the zero-shot and few-shot prediction results based on the 912 BOSG-310M, we present time-series prediction plots for several key variables. The plots illustrate the 913 forecasting performance of the proposed model on three critical objects: room, fan coil unit (FCU), 914 and chiller system, under both zero-shot and fine-tuned conditions.
915 As shown in Figures 11 to 13, the zero-shot predictions capture the overall trends and patterns for 916 each variable, although the accuracy of the predictions varies across different variables. While the 917 model is able to predict the general shape of the curves, the degree of precision differs, reflecting the 918 inherent challenges of making predictions without prior task-specific fine-tuning. In addition, we 919 present the results of predictions following fine-tuning with one month of data. The improvements are 920 evident, with significantly enhanced accuracy across all variables, particularly in capturing short-term 921 dynamics. However, it is important to note that fine-tuning with a relatively short period of data, 922 although it improves predictions for recent time period and conditions similar to those seen in the 923 fine-tuning phase, may deteriorate predictions for longer time horizons or when faced with highly 924 divergent operational scenarios. To investigate this, we also tested fine-tuning with longer data 925 windows (three months and six months), and found that, overall, predictions for extended timeframes 926 benefited from the use of larger fine-tuning datasets. This suggests that a more extended fine-tuning 927 period helps to mitigate overfitting and ensures better generalization for long-term predictions. 928 However, a key challenge remains: how to fine-tune effectively with limited data while avoiding
33

929 overfitting and preserving our foundation model's ability to learn the underlying physical dynamics. 930 This continues to be an area of significant research interest. 931 We present daily profile curves for multiple dynamic variables of three different types of objects, 932 along with their zero-shot prediction results. In Figure 14, we observe that the temporal relationships 933 between the associated objects are effectively captured. In particular, the predictions for the chiller 934 system and FCU demonstrate that the forecasted surge in cooling power for the Chiller System 935 at time point 42 closely aligns with the predicted supply air temperature of the FCU at the same 936 time. Similarly, the slight decrease in the room's indoor temperature at time point 66 is well937 aligned with the small increase in the electricity power consumption of the FCU. In some instances, 938 these temporal relationships are even more pronounced in the predicted data than in the actual 939 observations, highlighting the model's capability to effectively capture interdependencies across 940 various components in the system.
941 J Additional Results
942 J.1 Self-supervised Learning Comparison.
943 We investigate the interaction between two self-supervised learning (SSL) tasks: masked time-series 944 modeling and masked edge prediction. Figure 15 compares three SSL training strategies: (1) training 945 each task independently, (2) simultaneous multi-task training, and (3) our proposed alternating task 946 training. Results show that while simultaneous training impairs the performance of the time-series 947 task, the alternating training method maintains low loss for both tasks, offering a better trade-off 948 between sequence forecasting and structural relation modeling.
949 J.2 Impact of Task Diversity and Data Quantity.
950 Leveraging SSL-pretrained weights, we adopt a sequential multi-task learning framework where 951 downstream tasks are optimized one after another. During training, the average task loss consistently 952 decreases across rounds, and the rate of change stabilizes, indicating convergence under the serialized 953 learning schedule. We further conduct ablation studies by halving the number of training tasks and 954 the number of training cases, respectively. As shown in Figure 16, both reductions lead to moderate 955 performance degradation, highlighting the importance of maintaining sufficient task diversity and 956 data coverage for robust generalization.
957 J.3 Effect of Input Patch Length and Forecasting Horizon.
958 We evaluate the model's performance across different input and output durations, ranging from 1 959 to 7 days. Figure 17 presents the results of daily rolling forecasts, where the x-axis denotes the 960 target prediction day and the y-axis represents the corresponding MSE. Each curve corresponds to 961 a different input patch length. The results demonstrate that longer input sequences generally yield 962 improved accuracy, particularly for longer forecasting horizons.
963 K Impact Statement
964 This paper presents work whose goal is to advance the field of Machine Learning. There are many 965 potential societal consequences of our work, none which we feel must be specifically highlighted 966 here.
34

967 NeurIPS Paper Checklist

968

1. Claims

969

Question: Do the main claims made in the abstract and introduction accurately reflect the

970

paper's contributions and scope?

971

Answer: [Yes]

972

Justification: The abstract and introduction clearly summarize the paper's contributions, in-

973

cluding the HGTFT model, its training paradigm, and validated performance in multiphysics

974

forecasting tasks.

975

Guidelines:

976

� The answer NA means that the abstract and introduction do not include the claims

977

made in the paper.

978

� The abstract and/or introduction should clearly state the claims made, including the

979

contributions made in the paper and important assumptions and limitations. A No or

980

NA answer to this question will not be perceived well by the reviewers.

981

� The claims made should match theoretical and experimental results, and reflect how

982

much the results can be expected to generalize to other settings.

983

� It is fine to include aspirational goals as motivation as long as it is clear that these goals

984

are not attained by the paper.

985

2. Limitations

986

Question: Does the paper discuss the limitations of the work performed by the authors?

987

Answer: [Yes]

988

Justification: We have discussed the limitations of our work in Conclusion.

989

Guidelines:

990

� The answer NA means that the paper has no limitation while the answer No means that

991

the paper has limitations, but those are not discussed in the paper.

992

� The authors are encouraged to create a separate "Limitations" section in their paper.

993

� The paper should point out any strong assumptions and how robust the results are to

994

violations of these assumptions (e.g., independence assumptions, noiseless settings,

995

model well-specification, asymptotic approximations only holding locally). The authors

996

should reflect on how these assumptions might be violated in practice and what the

997

implications would be.

998

� The authors should reflect on the scope of the claims made, e.g., if the approach was

999

only tested on a few datasets or with a few runs. In general, empirical results often

1000

depend on implicit assumptions, which should be articulated.

1001

� The authors should reflect on the factors that influence the performance of the approach.

1002

For example, a facial recognition algorithm may perform poorly when image resolution

1003

is low or images are taken in low lighting. Or a speech-to-text system might not be

1004

used reliably to provide closed captions for online lectures because it fails to handle

1005

technical jargon.

1006

� The authors should discuss the computational efficiency of the proposed algorithms

1007

and how they scale with dataset size.

1008

� If applicable, the authors should discuss possible limitations of their approach to

1009

address problems of privacy and fairness.

1010

� While the authors might fear that complete honesty about limitations might be used by

1011

reviewers as grounds for rejection, a worse outcome might be that reviewers discover

1012

limitations that aren't acknowledged in the paper. The authors should use their best

1013

judgment and recognize that individual actions in favor of transparency play an impor-

1014

tant role in developing norms that preserve the integrity of the community. Reviewers

1015

will be specifically instructed to not penalize honesty concerning limitations.

1016

3. Theory assumptions and proofs

1017

Question: For each theoretical result, does the paper provide the full set of assumptions and

1018

a complete (and correct) proof?

35

1019

Answer: [NA]

1020

Justification: No theoretical results.

1021

Guidelines:

1022

� The answer NA means that the paper does not include theoretical results.

1023

� All the theorems, formulas, and proofs in the paper should be numbered and cross-

1024

referenced.

1025

� All assumptions should be clearly stated or referenced in the statement of any theorems.

1026

� The proofs can either appear in the main paper or the supplemental material, but if

1027

they appear in the supplemental material, the authors are encouraged to provide a short

1028

proof sketch to provide intuition.

1029

� Inversely, any informal proof provided in the core of the paper should be complemented

1030

by formal proofs provided in appendix or supplemental material.

1031

� Theorems and Lemmas that the proof relies upon should be properly referenced.

1032

4. Experimental result reproducibility

1033

Question: Does the paper fully disclose all the information needed to reproduce the main ex-

1034

perimental results of the paper to the extent that it affects the main claims and/or conclusions

1035

of the paper (regardless of whether the code and data are provided or not)?

1036

Answer: [Yes]

1037

Justification: We provide the model architecture and training methodology in Section 4

1038

and Section 5, with additional implementation and reproducibility details presented in

1039

Appendix E and Appendix F.

1040

Guidelines:

1041

� The answer NA means that the paper does not include experiments.

1042

� If the paper includes experiments, a No answer to this question will not be perceived

1043

well by the reviewers: Making the paper reproducible is important, regardless of

1044

whether the code and data are provided or not.

1045

� If the contribution is a dataset and/or model, the authors should describe the steps taken

1046

to make their results reproducible or verifiable.

1047

� Depending on the contribution, reproducibility can be accomplished in various ways.

1048

For example, if the contribution is a novel architecture, describing the architecture fully

1049

might suffice, or if the contribution is a specific model and empirical evaluation, it may

1050

be necessary to either make it possible for others to replicate the model with the same

1051

dataset, or provide access to the model. In general. releasing code and data is often

1052

one good way to accomplish this, but reproducibility can also be provided via detailed

1053

instructions for how to replicate the results, access to a hosted model (e.g., in the case

1054

of a large language model), releasing of a model checkpoint, or other means that are

1055

appropriate to the research performed.

1056

� While NeurIPS does not require releasing code, the conference does require all submis-

1057

sions to provide some reasonable avenue for reproducibility, which may depend on the

1058

nature of the contribution. For example

1059

(a) If the contribution is primarily a new algorithm, the paper should make it clear how

1060

to reproduce that algorithm.

1061

(b) If the contribution is primarily a new model architecture, the paper should describe

1062

the architecture clearly and fully.

1063

(c) If the contribution is a new model (e.g., a large language model), then there should

1064

either be a way to access this model for reproducing the results or a way to reproduce

1065

the model (e.g., with an open-source dataset or instructions for how to construct

1066

the dataset).

1067

(d) We recognize that reproducibility may be tricky in some cases, in which case

1068

authors are welcome to describe the particular way they provide for reproducibility.

1069

In the case of closed-source models, it may be that access to the model is limited in

1070

some way (e.g., to registered users), but it should be possible for other researchers

1071

to have some path to reproducing or verifying the results.

1072

5. Open access to data and code

36

1073

Question: Does the paper provide open access to the data and code, with sufficient instruc-

1074

tions to faithfully reproduce the main experimental results, as described in supplemental

1075

material?

1076

Answer: [Yes]

1077

Justification: We have provided anonymized code in the Supplementary Material for review

1078

purposes. The code will be publicly released upon acceptance. The dataset used for the main

1079

experiments is accessible via an anonymous URL as provided in Section 6.1, and additional

1080

public datasets are also described in Section 6.1.

1081

Guidelines:

1082

� The answer NA means that paper does not include experiments requiring code.

1083

� Please see the NeurIPS code and data submission guidelines (https://nips.cc/

1084

public/guides/CodeSubmissionPolicy) for more details.

1085

� While we encourage the release of code and data, we understand that this might not be

1086

possible, so "No" is an acceptable answer. Papers cannot be rejected simply for not

1087

including code, unless this is central to the contribution (e.g., for a new open-source

1088

benchmark).

1089

� The instructions should contain the exact command and environment needed to run to

1090

reproduce the results. See the NeurIPS code and data submission guidelines (https:

1091

//nips.cc/public/guides/CodeSubmissionPolicy) for more details.

1092

� The authors should provide instructions on data access and preparation, including how

1093

to access the raw data, preprocessed data, intermediate data, and generated data, etc.

1094

� The authors should provide scripts to reproduce all experimental results for the new

1095

proposed method and baselines. If only a subset of experiments are reproducible, they

1096

should state which ones are omitted from the script and why.

1097

� At submission time, to preserve anonymity, the authors should release anonymized

1098

versions (if applicable).

1099

� Providing as much information as possible in supplemental material (appended to the

1100

paper) is recommended, but including URLs to data and code is permitted.

1101

6. Experimental setting/details

1102

Question: Does the paper specify all the training and test details (e.g., data splits, hyper-

1103

parameters, how they were chosen, type of optimizer, etc.) necessary to understand the

1104

results?

1105

Answer: [Yes]

1106

Justification: We have included the training and test details in Appendix E.3, Appendix F.7,

1107

and Section 6.3.

1108

Guidelines:

1109

� The answer NA means that the paper does not include experiments.

1110

� The experimental setting should be presented in the core of the paper to a level of detail

1111

that is necessary to appreciate the results and make sense of them.

1112

� The full details can be provided either with the code, in appendix, or as supplemental

1113

material.

1114

7. Experiment statistical significance

1115

Question: Does the paper report error bars suitably and correctly defined or other appropriate

1116

information about the statistical significance of the experiments?

1117

Answer: [Yes]

1118

Justification: We conduct 10 independent runs of each main experiment on the multiphysics

1119

system dataset and report the average performance metrics in Table 2. We also show the

1120

confidence intervals in Table 12 for the benchmarks.

1121

Guidelines:

1122

� The answer NA means that the paper does not include experiments.

1123

� The authors should answer "Yes" if the results are accompanied by error bars, confi-

1124

dence intervals, or statistical significance tests, at least for the experiments that support

1125

the main claims of the paper.

37

1126

� The factors of variability that the error bars are capturing should be clearly stated (for

1127

example, train/test split, initialization, random drawing of some parameter, or overall

1128

run with given experimental conditions).

1129

� The method for calculating the error bars should be explained (closed form formula,

1130

call to a library function, bootstrap, etc.)

1131

� The assumptions made should be given (e.g., Normally distributed errors).

1132

� It should be clear whether the error bar is the standard deviation or the standard error

1133

of the mean.

1134

� It is OK to report 1-sigma error bars, but one should state it. The authors should

1135

preferably report a 2-sigma error bar than state that they have a 96% CI, if the hypothesis

1136

of Normality of errors is not verified.

1137

� For asymmetric distributions, the authors should be careful not to show in tables or

1138

figures symmetric error bars that would yield results that are out of range (e.g. negative

1139

error rates).

1140

� If error bars are reported in tables or plots, The authors should explain in the text how

1141

they were calculated and reference the corresponding figures or tables in the text.

1142

8. Experiments compute resources

1143

Question: For each experiment, does the paper provide sufficient information on the com-

1144

puter resources (type of compute workers, memory, time of execution) needed to reproduce

1145

the experiments?

1146

Answer: [Yes]

1147

Justification: We provide computer resources and training time in Appendix D.3.

1148

Guidelines:

1149

� The answer NA means that the paper does not include experiments.

1150

� The paper should indicate the type of compute workers CPU or GPU, internal cluster,

1151

or cloud provider, including relevant memory and storage.

1152

� The paper should provide the amount of compute required for each of the individual

1153

experimental runs as well as estimate the total compute.

1154

� The paper should disclose whether the full research project required more compute

1155

than the experiments reported in the paper (e.g., preliminary or failed experiments that

1156

didn't make it into the paper).

1157

9. Code of ethics

1158

Question: Does the research conducted in the paper conform, in every respect, with the

1159

NeurIPS Code of Ethics https://neurips.cc/public/EthicsGuidelines?

1160

Answer: [Yes]

1161

Justification: This research complies with the NeurIPS Code of Ethics in all aspects.

1162

Guidelines:

1163

� The answer NA means that the authors have not reviewed the NeurIPS Code of Ethics.

1164

� If the authors answer No, they should explain the special circumstances that require a

1165

deviation from the Code of Ethics.

1166

� The authors should make sure to preserve anonymity (e.g., if there is a special consid-

1167

eration due to laws or regulations in their jurisdiction).

1168

10. Broader impacts

1169

Question: Does the paper discuss both potential positive societal impacts and negative

1170

societal impacts of the work performed?

1171

Answer: [Yes]

1172

Justification: This work aims to improve time-series forecasting in complex physical systems,

1173

such as energy-efficient building management and infrastructure monitoring, potentially

1174

contributing to sustainability and operational optimization. While the model may be applied

1175

in other domains, care should be taken to ensure responsible deployment, especially regard-

1176

ing data quality and domain-specific safety requirements. We foresee no direct negative

1177

societal impacts.

38

1178

Guidelines:

1179

� The answer NA means that there is no societal impact of the work performed.

1180

� If the authors answer NA or No, they should explain why their work has no societal

1181

impact or why the paper does not address societal impact.

1182

� Examples of negative societal impacts include potential malicious or unintended uses

1183

(e.g., disinformation, generating fake profiles, surveillance), fairness considerations

1184

(e.g., deployment of technologies that could make decisions that unfairly impact specific

1185

groups), privacy considerations, and security considerations.

1186

� The conference expects that many papers will be foundational research and not tied

1187

to particular applications, let alone deployments. However, if there is a direct path to

1188

any negative applications, the authors should point it out. For example, it is legitimate

1189

to point out that an improvement in the quality of generative models could be used to

1190

generate deepfakes for disinformation. On the other hand, it is not needed to point out

1191

that a generic algorithm for optimizing neural networks could enable people to train

1192

models that generate Deepfakes faster.

1193

� The authors should consider possible harms that could arise when the technology is

1194

being used as intended and functioning correctly, harms that could arise when the

1195

technology is being used as intended but gives incorrect results, and harms following

1196

from (intentional or unintentional) misuse of the technology.

1197

� If there are negative societal impacts, the authors could also discuss possible mitigation

1198

strategies (e.g., gated release of models, providing defenses in addition to attacks,

1199

mechanisms for monitoring misuse, mechanisms to monitor how a system learns from

1200

feedback over time, improving the efficiency and accessibility of ML).

1201

11. Safeguards

1202

Question: Does the paper describe safeguards that have been put in place for responsible

1203

release of data or models that have a high risk for misuse (e.g., pretrained language models,

1204

image generators, or scraped datasets)?

1205

Answer: [NA]

1206

Justification: No risks.

1207

Guidelines:

1208

� The answer NA means that the paper poses no such risks.

1209

� Released models that have a high risk for misuse or dual-use should be released with

1210

necessary safeguards to allow for controlled use of the model, for example by requiring

1211

that users adhere to usage guidelines or restrictions to access the model or implementing

1212

safety filters.

1213

� Datasets that have been scraped from the Internet could pose safety risks. The authors

1214

should describe how they avoided releasing unsafe images.

1215

� We recognize that providing effective safeguards is challenging, and many papers do

1216

not require this, but we encourage authors to take this into account and make a best

1217

faith effort.

1218

12. Licenses for existing assets

1219

Question: Are the creators or original owners of assets (e.g., code, data, models), used in

1220

the paper, properly credited and are the license and terms of use explicitly mentioned and

1221

properly respected?

1222

Answer: [Yes]

1223

Justification: All external assets (code, data, models) used in this paper have been properly

1224

credited, and their licenses and terms of use are explicitly mentioned and fully respected.

1225

Guidelines:

1226

� The answer NA means that the paper does not use existing assets.

1227

� The authors should cite the original paper that produced the code package or dataset.

1228

� The authors should state which version of the asset is used and, if possible, include a

1229

URL.

1230

� The name of the license (e.g., CC-BY 4.0) should be included for each asset.

39

1231

� For scraped data from a particular source (e.g., website), the copyright and terms of

1232

service of that source should be provided.

1233

� If assets are released, the license, copyright information, and terms of use in the

1234

package should be provided. For popular datasets, paperswithcode.com/datasets

1235

has curated licenses for some datasets. Their licensing guide can help determine the

1236

license of a dataset.

1237

� For existing datasets that are re-packaged, both the original license and the license of

1238

the derived asset (if it has changed) should be provided.

1239

� If this information is not available online, the authors are encouraged to reach out to

1240

the asset's creators.

1241

13. New assets

1242

Question: Are new assets introduced in the paper well documented and is the documentation

1243

provided alongside the assets?

1244

Answer: [Yes]

1245

Justification: New assets, including the datasets and models, are provided via an anonymous

1246

link in the paper, while the code can be found in the submitted Supplementary Material.

1247

These assets will be made publicly available once the paper is accepted.

1248

Guidelines:

1249

� The answer NA means that the paper does not release new assets.

1250

� Researchers should communicate the details of the dataset/code/model as part of their

1251

submissions via structured templates. This includes details about training, license,

1252

limitations, etc.

1253

� The paper should discuss whether and how consent was obtained from people whose

1254

asset is used.

1255

� At submission time, remember to anonymize your assets (if applicable). You can either

1256

create an anonymized URL or include an anonymized zip file.

1257

14. Crowdsourcing and research with human subjects

1258

Question: For crowdsourcing experiments and research with human subjects, does the paper

1259

include the full text of instructions given to participants and screenshots, if applicable, as

1260

well as details about compensation (if any)?

1261

Answer: [NA]

1262

Justification: This paper does not involve crowdsourcing or research with human subjects.

1263

Guidelines:

1264

� The answer NA means that the paper does not involve crowdsourcing nor research with

1265

human subjects.

1266

� Including this information in the supplemental material is fine, but if the main contribu-

1267

tion of the paper involves human subjects, then as much detail as possible should be

1268

included in the main paper.

1269

� According to the NeurIPS Code of Ethics, workers involved in data collection, curation,

1270

or other labor should be paid at least the minimum wage in the country of the data

1271

collector.

1272

15. Institutional review board (IRB) approvals or equivalent for research with human

1273

subjects

1274

Question: Does the paper describe potential risks incurred by study participants, whether

1275

such risks were disclosed to the subjects, and whether Institutional Review Board (IRB)

1276

approvals (or an equivalent approval/review based on the requirements of your country or

1277

institution) were obtained?

1278

Answer: [NA]

1279

Justification: This work doesn't involve research requiring IRB review.

1280

Guidelines:

1281

� The answer NA means that the paper does not involve crowdsourcing nor research with

1282

human subjects.

40

1283

� Depending on the country in which research is conducted, IRB approval (or equivalent)

1284

may be required for any human subjects research. If you obtained IRB approval, you

1285

should clearly state this in the paper.

1286

� We recognize that the procedures for this may vary significantly between institutions

1287

and locations, and we expect authors to adhere to the NeurIPS Code of Ethics and the

1288

guidelines for their institution.

1289

� For initial submissions, do not include any information that would break anonymity (if

1290

applicable), such as the institution conducting the review.

1291

16. Declaration of LLM usage

1292

Question: Does the paper describe the usage of LLMs if it is an important, original, or

1293

non-standard component of the core methods in this research? Note that if the LLM is used

1294

only for writing, editing, or formatting purposes and does not impact the core methodology,

1295

scientific rigorousness, or originality of the research, declaration is not required.

1296

Answer: [NA]

1297

Justification: This research does not involve the usage of large language models (LLMs) as

1298

a core component of the methodology.

1299

Guidelines:

1300

� The answer NA means that the core method development in this research does not

1301

involve LLMs as any important, original, or non-standard components.

1302

� Please refer to our LLM policy (https://neurips.cc/Conferences/2025/LLM)

1303

for what should or should not be described.

41



## Embedded images

![[_media/hgtft-neurips2025/img-000.png]]
![[_media/hgtft-neurips2025/img-001.png]]
![[_media/hgtft-neurips2025/img-002.png]]
![[_media/hgtft-neurips2025/img-003.png]]
![[_media/hgtft-neurips2025/img-004.png]]
![[_media/hgtft-neurips2025/img-005.png]]
![[_media/hgtft-neurips2025/img-006.png]]
