# Lin, Shi, Pathak & Ramanan 2021: "The CLEAR Benchmark: Continual LEArning on Real-World Imagery" (read in the original, 2026-12-01)

Citation: Z. Lin, J. Shi, D. Pathak, D. Ramanan. "The CLEAR Benchmark: Continual LEArning on Real-World Imagery." NeurIPS 2021 Datasets and Benchmarks Track. arXiv:2201.06289v3 (9 Jun 2022). https://arxiv.org/abs/2201.06289. Project: https://clear-benchmark.github.io

What I read: the arXiv v3 PDF, text-extracted. I read the abstract, §1 (contributions), §2 (locally-iid critique), §3 (dataset construction), §4 (iid and streaming protocols, Eq. 1), §5 (baselines), the §6 text and Table 1 (layout mode), and Supplement §3 (metric equations 1–5). Skimmed: the curation pipeline details. Not read: other supplement sections.

## What it is / protocol (exact)
- **Data:**
  - YFCC100M images with timestamps from 2004–2014. ~7.8M images are sorted in time and split into **11 buckets of ~700K images**.
  - Bucket 0 is unlabeled and used only for self-supervised pretraining (MoCo V2 → features "YFCC-B0").
  - Buckets 1–10 each have a class-balanced labeled subset over **10 "dynamic visual concepts" + background** (3.3K labeled per bucket, e.g. computer, camera, cosplay). Labels were curated with CLIP retrieval plus crowd verification.
  - Natural temporal drift: e.g. the "computer" class runs from Powerbook G4 (2004) to MacBook Pro (2011).
- **Locally-iid critique:** "mainstream CL evaluation protocols that sample train and test data from the same iid distribution make sense only when this iid assumption holds."
- **IID protocol (§4.1):**
  - Each bucket is split ~70/30 into Tr_i/Te_i. Predictors h_1…h_N are trained sequentially, giving R_{i,j} = accuracy of h_i on Te_j.
  - The paper treats CLEAR as domain-incremental (fixed output space).
  - Metrics (Supp. Eqs. 1–5):
    - **Accuracy = Σ_{i≥j} R_{i,j} / (N(N+1)/2)**
    - **Backward Transfer = Σ_{i>j} R_{i,j} / (N(N−1)/2)**
    - **Forward Transfer = Σ_{i<j} R_{i,j} / (N(N−1)/2)**
    - **In-Domain Accuracy = Σ_i R_{i,i}/N**
    - **Next-Domain Accuracy = Σ_{i=1}^{N−1} R_{i,i+1}/(N−1)**
  - They note their BWT "slightly differ[s]" from Díaz-Rodríguez et al., which subtracts the diagonal. Theirs is a plain lower-triangle mean, "symmetric with Forward Transfer".
- **Streaming protocol (§4.2, exact):** "after training on S_i, we evaluate h_i on S_{i+1}, which are samples of the next timestamp. Once evaluation is done, S_{i+1} can be repurposed as the new trainset". Like online learning, "the current predictor h_i will first make prediction on S_{i+1}, and the environment then reveals ground-truth labels".
  - Uses 100% of each bucket for both testing (when first met) and training (afterwards).
  - The price: "we can no longer evaluate on historical tasks for 'learning-without-forgetting'". Only Next-Domain Accuracy and Forward Transfer are reported under streaming.
- Training regime: "the most relaxed offline CL setup", i.e. multiple passes within a bucket. Replay buffer = one bucket (2310 iid / 3300 streaming).

## Results and conditions
- Under the iid protocol, "In-domain Acc ... is consistently larger than Next-domain Acc ... classic (70%-30%) iid train-test construction overestimates performance of real-world CL systems". The further the test bucket from the training time, the lower the accuracy.
- Example (Table 1, ResNet18 from scratch):

  | Method | in-domain | next-domain (iid) | next-domain (streaming) |
  |---|---|---|---|
  | ER | 77.3% | 75.6% | 78.1% |
  | LwF | 77.8% | 75.7% | 78.8% |
  | EWC | 76.6% | 74.3% | 77.1% |

  Streaming improves next-domain accuracy because it trains on all of the previous bucket.
- Unsupervised pretraining on bucket 0 (YFCC-B0 + linear head) "boost[s] performances of all baseline algorithms". Linear models on these features are "far more effective than ResNet18 trained from scratch". With biased reservoir sampling, accuracies are ~88–91%.
- Supplement: "it is always better to finetune than to train from scratch per timestamp".

## Relevance to the internal-state design
- **Natural temporal drift is exactly our case.** A person's behaviour and context drift smoothly over weeks. Evaluating on held-out data from the *same* session overestimates what the agent will do *tomorrow*.
- **Primary lived metric (our protocol proposal):** **Next-Domain performance R_{i,i+1}** = the agent's predictive performance on session i+1 *before* it lives through it, after having lived sessions 1…i.
  - This is literally "predict-then-update", which is what the agent does online anyway.
  - It uses all of each session for both test and training, which matters because Seamless sessions per person are few and short.
- **Pair it with an iid/held-out arm for forgetting:** streaming cannot measure BWT. Keep a held-out 20–30% slice of each past session as fixed probes for BWT/min-ACC (lopez-paz-ranzato-2017-gem-metrics.md, de-lange-2023-stability-gap.md). Report both arms, as CLEAR does.
- **The bucket-0 lesson maps onto our architecture:** a frozen, broadly pretrained representation with a small continually-updated readout beat end-to-end continual training. That supports keeping the Seamless-pretrained trunk mostly fixed and putting continual learning into a small fast-weight/readout level. It also supports reporting a "linear probe on frozen features" baseline.
- **Unlabeled-majority framing:** most lived data has no affect labels. CLEAR's continual semi-supervised framing (a small labeled subset plus a large unlabeled set per period) is the right shape for "self-supervised prediction every tick, sparse explicit feedback".

## Sources
- arXiv:2201.06289v3 PDF, https://arxiv.org/pdf/2201.06289 (downloaded and read 2026-12-01).
