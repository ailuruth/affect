# Mai, Li, Jeong, Quispe, Kim & Sanner 2022: "Online Continual Learning in Image Classification: An Empirical Survey" (read in the original, 2026-12-01)

Citation: Z. Mai, R. Li, J. Jeong, D. Quispe, H. Kim, S. Sanner. "Online Continual Learning in Image Classification: An Empirical Survey." *Neurocomputing* (2022). The arXiv PDF says "Preprint submitted to Neurocomputing". I took the volume and pages from memory and have not verified them: 469:28–51. arXiv:2101.10423v4 (4 Oct 2021). https://arxiv.org/abs/2101.10423. Code: github.com/RaptorMai/online-continual-learning.

What I read: the arXiv v4 PDF, text-extracted. I read the abstract, §1, §3 (problem definition, scenarios, metrics Eqs. 1–6), §6 intro (recency bias), §7 (online hyperparameter tuning, Algorithm 2), §8 setup paragraphs, the §9–10 conclusions and the App. B paragraph on D_CV. Skimmed: §4–5 method descriptions. Not read: the per-method result tables in detail.

## What it is / protocol (exact)
- **Scenarios (Table 1, following van de Ven):**
  - Task-incremental: task-ID available at train and test.
  - **Class-incremental:** disjoint classes per task, single head, no task-ID at test.
  - **Domain-incremental:** "input distributions are different, while the output spaces and distribution are the same", with no task-ID at all.
  - The survey studies Online Class Incremental (OCI) and Online Domain Incremental (ODI), single-head.
- **Online CL definition (Eq. 1):** A_t^CL : ⟨f_{t−1}, (x_t, y_t), M_{t−1}⟩ → ⟨f_t, M_t⟩.
  - "the algorithm only sees this mini-batch once". The memory M may be reused freely.
  - The stream is locally iid by default, but "can also accommodate the setting in which samples are drawn non-i.i.d from D_i ... where concept drift may occur within D_i".
  - A method is **online-able** "if it does not need to revisit samples it has processed before".
- **Metrics (a_{i,j} = held-out accuracy on task j after training tasks 1…i):**
  - **Average Accuracy A_i = (1/i) Σ_{j=1}^{i} a_{i,j}** (Eq. 3).
  - **Average Forgetting F_i = (1/(i−1)) Σ_{j<i} f_{i,j}, f_{k,j} = max_{l∈{1,…,k−1}} a_{l,j} − a_{k,j}** (Eq. 4, Chaudhry et al.). This uses the best-ever accuracy rather than the just-learned accuracy.
  - **BWT⁺ = max(Σ_{i=2}^{T} Σ_{j<i} (a_{i,j} − a_{j,j}) / (T(T−1)/2), 0)** (Eq. 5).
  - **FWT = Σ_{i<j} a_{i,j} / (T(T−1)/2)** (Eq. 6): the mean of the upper triangle, with *no* baseline subtracted, unlike GEM's FWT.
  - Total running time (train + test).
- **Online hyperparameter tuning (§7, Algorithm 2, following Chaudhry et al. 2019):**
  - The stream is split into D^CV (cross-validation) and D^EV (evaluation).
  - "Multiple passes over D^CV are allowed for tuning, but a CL algorithm can only perform a single pass over D^EV". Select p* by Average Accuracy on D^CV test, then a single pass over D^EV with p* and report on the D^EV test sets.
  - **The first D^CV = 2 tasks** are used for tuning (App. B).
  - The paper's critique (exact): tuning "by sweeping over the whole data sequence ... violates the online CL setting ... the reported results in the CL literature may be too ideal and cannot be reproduced in real online CL applications."
- Run protocol:
  - Reduced ResNet18, SGD, mini-batch 10, memory retrieval batch 10.
  - Averages over 15 runs with random class composition per task (Split CIFAR-100, Split Mini-ImageNet) and 10 runs with the authors' orders for CORe50.
  - "Offline" upper bound: 70 epochs, batch 128, iid.

## Results and conditions
- OCI:
  - iCaRL is competitive with small buffers. GDumb is strong on medium datasets. MIR is best on larger ones.
  - Class imbalance producing **recency bias** in the final FC layer is identified "as the main source of catastrophic forgetting" in OCI.
  - Seven tricks (labels trick, kNN, separated softmax, NCM classifier, review, …) "are beneficial". NCM and review give ~64–80% relative improvement depending on buffer size.
- ODI (CORe50-NI and noise/occlusion/blur variants):
  - "all replay-based methods (ER, MIR, GSS) show comparable performance ... and outperform all other methods".
  - "GDumb ... is no longer effective". "Other OCI methods cannot generalize to the ODI setting."
- Overall: "online CL (with a very small mini-batch) is now approaching offline performance".

## Relevance to the internal-state design
- **Our setting is ODI, not OCI.** Living with one person is a domain-incremental stream: same outputs (the person's behaviour and affect), shifting inputs (days, topics, moods), no task-ID. Replay-based methods are the ones that transfer to ODI in this survey. That supports nightly replay consolidation as the default.
- **Adopt the tuning protocol (our protocol proposal):**
  - All hyperparameters of the online learner (η_t ranges, retention α, consolidation strength, replay ratio) are tuned on D^CV: held-out Seamless persons (or the first two sessions of each target person) with multiple passes allowed.
  - The reported weeks-long run on D^EV (the target person's remaining sessions) is a single pass with frozen hyperparameters.
  - Tuning on the evaluation person's whole history would be exactly the "too ideal" protocol the survey criticises.
- **Report the metric set exactly as defined here:** A_T (Eq. 3), F_T with the max-based forgetting (Eq. 4), BWT⁺ and FWT (upper-triangle mean), plus run time per lived hour. Also report GEM's FWT-with-baseline (lopez-paz-ranzato-2017-gem-metrics.md) and say which definition is used. The two FWT definitions differ (baseline-subtracted vs raw).
- **Average over orders:** where Seamless timestamps do not fix the order of a person's sessions, average metrics over several random session orders, as the survey averages over task compositions.
- **"Online-able" as a hard constraint:** the daytime learner must never need to revisit raw data. Only the nightly consolidation may read its (bounded) memory buffer. The algorithm signature (Eq. 1) is the right contract for the state model's runtime interface.

## Sources
- arXiv:2101.10423v4 PDF, https://arxiv.org/pdf/2101.10423 (downloaded and read 2026-12-01).
