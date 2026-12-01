# Behrouz, Razaviyayn, Zhong & Mirrokni 2025: "Nested Learning: The Illusion of Deep Learning Architectures" (Hope, Continuum Memory System) (read in the original, 2026-12-01)

Citation: A. Behrouz, M. Razaviyayn, P. Zhong, V. Mirrokni. "Nested Learning: The Illusion of Deep Learning Architecture[s]." arXiv:2512.24695v1 (31 Dec 2025). https://arxiv.org/abs/2512.24695. The footnote says "A version of this work is published at Neural Information Processing Systems (NeurIPS) 2025". The arXiv v1 is the long version read here and may differ from the NeurIPS camera-ready.

What I read: the arXiv v1 PDF, text-extracted (4.5k lines). I read §1–1.1 (motivation), Defs. 1–4 (associative memory, update frequency, nested system), §4.3 (continual learning with orthogonal tasks and momentum), §6 remarks (test-time training as in-context learning, continual learning, knowledge transfer between levels), §7 (CMS Eqs. 70–74, the M3 optimiser, §7.3 initialising CMS from pretrained MLPs), §8 (self-modifying Titans, Hope Eqs. 94–97) and §9.1 (continual-learning experiments). Skimmed: §2–5 derivations (optimisers as associative memory, DGD). Not read: most of §9.2+ tables and the appendices.

## What it is / protocol (exact)
- **Paradigm:** a model is "a set of nested, multi-level, and/or parallel optimization problems, each of which with its own 'context flow'".
  - Def. 2 orders components by **update frequency** (number of updates per unit time, where one update on one data point is the time unit).
  - Transformers are the extreme case of "two extreme frequencies of update: i.e., ∞ and 0 for attention and MLP blocks".
- **Neuro motivation (§1.1):** two consolidation processes: "rapid 'online' consolidation (also known as synaptic consolidation)" and "'offline' consolidation (also known as systems consolidation)" with replay during sharp-wave ripples. "in this work, we focus on the first stage: memory consolidation as an online process." **Offline/replay consolidation is explicitly not addressed.**
- **Key reframings (boxed claims, §6):**
  - "Test time training and test-time memorization are in fact instances of parametric in-context learning, where the acquired in-context knowledge does not persist once the current context is removed."
  - "Pre-training is In-Context Learning with Ultra-Large Context Length."
  - "No Training or Test Time in Neural Learning Modules."
  - Continual learning fails when there is a "lack of knowledge transfer between levels". Deep-memory models (Titans, Atlas, Miras, TTT) transfer knowledge only "through meta-learning the initial state of memory"; linear recurrent models have none.
- **§4.3, optimiser memory and forgetting:**
  - With momentum β = 0.9, "the last 6 gradients (resp. 43 gradients) are responsible for at least 50% (resp. 99%)" of the momentum.
  - For sequential tasks with orthogonal gradient directions u_i, "the momentum term is gradually shifted ... This can lead to gradual forgetting about past gradients, which in turn may cause catastrophic forgetting ... because the optimizer has no memory of the old gradient subspace that it should avoid."
- **Continuum Memory System (CMS), Eqs. 70–71:** a chain y_t = MLP^(f_k)(MLP^(f_{k−1})(… MLP^(f_1)(x_t))). The ℓ-th block is updated every C^(ℓ) steps:
  **θ_{i+1}^(fℓ) = θ_i^(fℓ) − Σ_{t=i−C^(ℓ)}^{i} η_t^(ℓ) f(θ_t^(fℓ); x_t) if i ≡ 0 (mod C^(ℓ)), else unchanged.**
  - Here f is "the error component of an arbitrary optimizer" (e.g. the gradient of the task loss, next-token prediction for LM). A Transformer block is k = 1 with frequency 0.
  - Variants:
    - (a) Nested (Eq. 72): the initial state of level s+1 is meta-learned at level s, and the level is re-initialised after its context ends.
    - (b) Sequential (Eq. 73): all initial states are meta-learned at the lowest frequency.
    - (c) Independent/head-wise (Eq. 74): y = Agg(MLP^(f_k)(x), …, MLP^(f_1)(x)).
- **Stated account of why CMS resists forgetting (exact):** "when updating an arbitrary block of MLP^(f_s) ... the potentially forgotten knowledge ... is still stored in other components such as MLP^(f_s′), where s′ < s ... the knowledge transfer through backpropagation (for their initial state) can circle back the knowledge to MLP^(f_s), resulting in a loop through time dimension, and so hardly forgetting important knowledge." This is an argument, not a theorem.
- **M3 optimiser (Alg. 1, Eq. 75):**
  - Fast momentum M¹_t = M¹_{t−1} + β₁g_t.
  - Slow momentum M² updated every Ĉ steps with the sum of the last Ĉ gradients.
  - Second moment V.
  - Update Θ_t = Θ_{t−1} − η (NS(M¹) + α NS(M²))/√(V + ε).
  - Called "a proof-of-concept" with "computational overhead".
- **§7.3 ad-hoc level stacking:** initialise CMS blocks from pretrained MLPs, MLP_0^(f_i) = MLP_pretrained_i. "setting η_t^(ℓ) → 0 keeps the updated memory blocks close to their initial states."
- **Self-modifying Titans (§8):**
  - Every projection (k, v, η, α, and the memory) is itself an associative memory M_□ that is updated in-context. q_t = x_tW_q is "the only non-adaptive projection".
  - Each memory generates its own values: v̂_{□,t} = M_{□,t−1}(v_t).
  - Update (Eq. 96, as extracted): **M_{□,t} = M_{□,t−1}(α_t I − η_t k_t k_tᵀ) − η_t ∇L(M_{□,t−1}; k_t, v̂_{□,t})**, with L = ‖M(k) − v‖². This is "DGD with weight decay".
  - All M_{□,0} are meta-learned. Updates are chunk-wise, with two chunk sizes (one for M_memory, one for the rest).
- **Hope (Eqs. 94–97):** self-modifying Titans followed by a CMS, o_t = M_memory,t−1(q_t), y_t = MLP^(f_k)(…MLP^(f_1)(o_t)). Hope-Attention replaces self-modifying Titans with softmax attention.

## Results and conditions
- **Class-incremental text classification (Fig. 6):**
  - Datasets: CLINC (150 intents), Banking (77), DBpedia (70 classes; 10K train / 1K test sampled).
  - Backbones: Llama3-8B and Llama-3B, with MLP blocks converted to CMS levels (§7.3) and 15B tokens of continual pretraining.
  - Baselines: ICL (same continual pretraining, MLPs unchanged), EWC, InCA. "Hope shows the best performance across all continual learning baselines".
  - Only an accuracy plot is given in what I read. I saw no ACC/BWT/FWT matrix and no forgetting curves.
- **Continual Translation of a Novel Language (CTNL):** MTOB (Kalamang) plus Manchu, learned in context sequentially vs separately, scored with ChrF. "ICL faces dramatic performance drop ... (i.e., catastrophic forgetting ...)"; "Hope-3 almost recovers the ICL capability in the first setup". Forgetting here is in-context (within one long prompt), not across weight-reset sessions.
- **Levels ablation (Fig. 7, MK-NIAH, LongHealth, QASPER):** a lower lowest frequency (e.g. 512) gives more persistent but less adaptive memory. "Lowest Frequency = 2K" is offered as the efficient compromise.
- Long-context LM from scratch (§9.2: ~50B tokens, RULER/BABILong): not read in detail.
- **No stability theorem.** No proof that CMS bounds forgetting.

## Relevance to the internal-state design
- **The closest published architecture to "continual learning built into the core":**
  - CMS is exactly a stack of MLPs with update periods C^(ℓ). For the state model at 10 Hz a natural instantiation is C = 1 tick (fast memory, Titans/Atlas-style), C ≈ one turn, C ≈ one session, and C = one day (our proposal).
  - The lowest level is the Seamless-pretrained weights, which by §7.3 can initialise every level.
- **The paper's own claim answers a key design question:** test-time-trained memory "does not persist once the current context is removed". For weeks-to-months living, fast weights must either never be reset (one infinite context, then capacity and plasticity limits bite; see behrouz-2025-atlas.md and dohare-2024-loss-of-plasticity.md) or transfer into slower levels. NL's transfer mechanisms are:
  - (i) backprop into meta-learned initial states, which needs an outer loop, so it is not available online after deployment;
  - (ii) slower CMS levels taking gradient steps on their own chunk.
  - Only (ii) works during deployment. The design then needs its own stability account for each slow level, e.g. a Miras-style retention toward the level below (behrouz-2025-miras.md) or EWC.
- **What NL leaves out and we need:** offline (sleep/replay) consolidation is explicitly out of scope. A nightly replay level is still our addition (see research/rolnick-2019-experience-replay-continual.md, research/van-de-ven-2020-brain-inspired-replay.md, research/kumaran-2016-cls-updated.md).
- **The §4.3 argument is relevant to how we pick the optimiser for slow levels.** Plain momentum forgets the gradient subspace of past "tasks" (days, moods) within ~43 steps. A slow-momentum term (M3's M²) or GEM-style gradient projection (lopez-paz-ranzato-2017-gem-metrics.md) is needed if the slow level is to avoid overwriting earlier weeks.
- **Evaluation gap:** Hope's continual-learning evidence is final-accuracy-style on class-incremental text. To claim stability for our model we must report the full accuracy matrix with BWT/forgetting and continual-evaluation worst-case metrics (de-lange-2023-stability-gap.md) over a sequence of sessions.

## Sources
- arXiv:2512.24695v1 PDF, https://arxiv.org/pdf/2512.24695 (downloaded and read 2026-12-01).
