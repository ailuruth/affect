# Screening — Topic 1: new sequence and memory primitives beyond softmax attention (sweep 2026-12)

Scope: SSMs, gated linear attention / delta-rule memories, test-time-regression views and their 2025–2026 successors, Titans/ATLAS/MIRAS/Nested-Learning successors, modern Hopfield / dense associative memory, energy-based transformers, recurrent depth (HRM/TRM), expressivity / state tracking. Priority: small, persistent, continuously updated states; uncertainty-carrying states; state-tracking results.

Legend: [read] note written in this folder; [abs] abstract only (no note); [repo: file] already noted in the repo; [sweep: file] noted by another sweep-2026-12 agent; [skip] seen, judged off-target.

## Queries run (arXiv API, export.arxiv.org)
- ti:"Energy-Based Transformers"
- ti:"Log-Linear Attention"
- ti:"Mamba-3"
- ti:"Kimi Linear"
- ti:Comba AND abs:linear
- ti:MesaNet
- ti:"Hierarchical Reasoning Model"
- ti:"Tiny Recursive" OR ti:"Less is More: Recursive Reasoning"
- ti:"Forgetting Transformer"
- ti:"stick-breaking attention"
- abs:"linear attention" AND abs:"state tracking" AND submittedDate:[2026-01 → 2026-12] (sorted by date)
- abs:"linear RNN" AND abs:"state tracking" AND submittedDate:[2025-07 → 2026-12]
- abs:"test-time training" AND abs:"memory" AND abs:"sequence model" AND submittedDate:[2026]
- au:Behrouz AND submittedDate:[2025-09 → 2026-12]; au:"Ali Behrouz" (all, by date); au:Mirrokni AND abs:memory AND submittedDate:[2025-09 → 2026-12]
- (abs:"dense associative memory" OR abs:"modern Hopfield") AND submittedDate:[2025–2026]
- ti:"Native Sparse Attention"; ti:"Mixture-of-Memories"; ti:LoLA AND abs:attention; ti:"Gated Slot Attention"; ti:"input-driven" AND abs:Hopfield; ti:"Gated KalmaNet"
- abs:"hybrid" AND abs:"linear attention" AND abs:"systematic" AND submittedDate:[2025-05 → 2026-12]
- abs:"delta rule" AND (abs:"linear attention" OR abs:"recurrent") AND submittedDate:[2026-02 → 2026-12]
- ti:"Test-Time Training Done Right" OR (abs:"large chunk" AND abs:"test-time training")
- abs:"Titans" AND abs:"memory" AND abs:"revisit" AND submittedDate:[2025-05 → 2026-12]
- abs:"continuous-time" AND (abs:"linear attention" OR abs:"state space model") AND abs:"irregular" AND submittedDate:[2025-06 → 2026-12]
- abs:"associative memory" AND abs:"uncertainty" AND abs:"recurrent" AND submittedDate:[2026]
- Repo checks: grep of every arXiv id below over research/; ls of research/ and research/mechanism/notes/ for author names; research/mechanism/notes/arxiv-sweep-2025-2026.md (no overlap with this topic).

## Notes written [read]
- Lahoti et al. 2026, *Mamba-3* (2603.15569) [read] → lahoti-2026-mamba-3.md. Exponential-trapezoidal discretisation, complex/rotating state = data-dependent RoPE (parity, modular arithmetic), MIMO.
- Kimi Team 2025, *Kimi Linear / Kimi Delta Attention* (2510.26692) [read] → kimi-team-2025-kimi-linear-kda.md. Delta rule with per-channel data-dependent decay; production 3:1 hybrid.
- von Oswald et al. 2025, *MesaNet* (2506.05233) [read] → von-oswald-2025-mesanet.md. Exact ridge-regression fast weights each step (G, H states + CG solve); adaptive test-time compute.
- Hejabi, Dehghani & Piray 2026, *Voltic* (2610.05700) [read] → hejabi-2026-voltic.md. Kalman-gain delta rule separating volatility from stochasticity; GDN/KDA = isotropic case.
- Shaj et al. 2026, *Kalman Linear Attention* (2602.10743) [read] → shaj-2026-kalman-linear-attention.md. Per-channel Kalman filter in information form; Möbius precision scan; solves $A_5$ at constant depth.
- Dowling, Jeon, Savin & Park 2026, *Memory by Design: Bayesian Layers* (2605.31163) [read, PDF] → dowling-2026-bayesian-layers-memory-by-design.md. Dense-covariance Kalman memory; covariance reset ⇒ delta rule; latent-input model ⇒ additive family.
- Gladstone et al. 2025, *Energy-Based Transformers* (2507.02092) [read] → gladstone-2025-energy-based-transformers.md. Prediction by energy descent; think longer / self-verify.
- Guo et al. 2025, *Log-Linear Attention* (2506.04761) [read] → guo-2025-log-linear-attention.md. Fenwick-tree multi-scale states, O(log T) memory.
- Lin et al. 2025, *Forgetting Transformer (FoX)* (2503.02130) [read] → lin-2025-forgetting-transformer.md. Softmax attention with data-dependent forget gate (cited before only in mechanism/candidates/cascade-round-1.md).
- Jolicoeur-Martineau 2025, *Tiny Recursive Model* (2510.04871) [read] → jolicoeur-martineau-2025-tiny-recursive-model.md. Also covers HRM (2506.21734) via TRM's summary.
- Hu et al. 2025, *Comba* (2506.02475) [read] → hu-2025-comba.md. Closed-loop (state + output feedback) bilinear RNN, SPLR transition.
- Behrouz, Hashemi, Javanmard & Mirrokni 2026, *Language Models Need Sleep* (2606.03979) [read] → behrouz-2026-language-models-need-sleep.md. Google Titans/HOPE line's successor: wake/sleep consolidation into new low-rank experts + dreaming.
- Brandoit et al. 2026, *Length-Independent State Tracking Under a Parallel Scan (NFSM)* (2609.32447) [read] → brandoit-2026-length-independent-state-tracking-nfsm.md. Affine recurrences realise at most definite automata at finite precision; multistable table-lookup RNN fixes it.
- Betteti, Baggio & Zampieri 2026, *Dynamical theory of sequential retrieval in input-driven Hopfield networks* (2603.03201) [read] → betteti-2026-sequential-retrieval-input-driven-hopfield.md. Slow saliency variable reshapes the energy landscape; exact gain threshold κ≥4 for self-sustained sequences.

## Already in repo (not redone)
- Titans [repo: behrouz-2025-titans.md]; ATLAS [repo: behrouz-2025-atlas.md]; MIRAS incl. Moneta/Yaad/Memora (2504.13173) [repo: behrouz-2025-miras.md]; Nested Learning/HOPE (2512.24695) [repo: behrouz-2025-nested-learning-hope.md]; xLSTM [repo: beck-2024-xlstm.md]; TTT layers [repo: sun-2024-ttt-layers.md]; LaCT = "Test-Time Training Done Right" (2505.23884) [repo: zhang-2025-lact-large-chunk-ttt.md]; DeltaNet, Gated DeltaNet, DeltaProduct, RWKV-7, PaTH, test-time regression (Wang/Shi/Fox), Mamba, Mamba-2/SSD, S5, LRU, negative eigenvalues (Grazzi) [repo: respective files]; Hopfield-is-all-you-need [repo: ramsauer-2021-hopfield-is-all-you-need.md]; illusion of state [repo: merrill-2024-illusion-of-state-ssm.md].

## Noted by other sweep-2026-12 agents (overlapping this topic; not redone)
- HOLA, hippocampal exact cache for linear attention (2607.02303) [sweep: cui-2026-hola-hippocampal-linear-attention.md]
- LinOSS / D-LinOSS oscillatory SSMs [sweep: rusch-2025-linoss-oscillatory-state-space.md, boyer-2025-d-linoss-learned-damping.md]; Riccati SSM [sweep: farsang-2026-riccati-ssm.md]; fractional SSM [sweep: kobyzev-2026-frac-fractional-ssm.md]; coupled oscillatory SSM [sweep: rahman-2026-camos-coupled-oscillatory-ssm.md]; HiPPO zoo [sweep: goffinet-2026-hippo-zoo.md]
- Hopfield–Kuramoto memory [sweep: fanaskov-2025-hopfield-kuramoto-memory.md]
- TTT variants: TTT-E2E [sweep: tandon-2025-ttt-e2e-long-context.md], In-place TTT [sweep: feng-2026-in-place-ttt.md], TTT KV-binding = linear attention [sweep: liu-2026-ttt-kv-binding-is-linear-attention.md], elastic TTT [sweep: ma-2026-elastic-ttt-fast-spatial-memory.md], slow–fast TTT world models [sweep: niu-2026-slow-fast-ttt-latent-world-models.md]
- Sleep-time compute [sweep: lin-2025-sleep-time-compute.md]; SEAL [sweep: zweiger-2025-seal-self-adapting-llms.md]

## Screened, no note
Delta-rule / linear-attention family (2025–2026)
- Gated KalmaNet (Peng et al., 2511.21016) [abs]. KF-grounded layer with full error covariance ⇒ online ridge regression with Chebyshev iteration; shows DeltaNet/GDN/KDA are identity-covariance approximations. Same idea space as Voltic/Bayesian Layers (which I read); kept as abstract.
- Kalman Delta Networks (Bui, Huang, Ying, 2609.07816) [abs]. Diagonal/isotropic KF uncertainty on a delta memory, scan-parallel; overlaps Voltic.
- Gated DeltaNet-2 (Hatamizadeh, Choi, Kautz, 2605.22791) [abs]. Separate channel-wise erase and write gates; best of Mamba-2/GDN/KDA/Mamba-3 at 1.3B. Incremental; covered via the Voltic/KLA comparisons.
- Complex KDA (Siems et al., 2609.24797) [abs]. KDA with gates in [−1,1], β in [0,2] realises rotations; one layer tracks finite subgroups of SO(3). Summarised inside the KDA note.
- Preconditioned DeltaNet (2604.21100) [abs]. Curvature-aware delta rule (between DeltaNet and MesaNet). Interesting but MesaNet note covers the exact end.
- Toaster (Li, Behrouz, ..., Mirrokni, 2611.23648) [abs]. Two-layer nonlinear memory from two delta-rule memories via target propagation; Google line successor. Possible future note.
- Memory Caching (Behrouz et al., 2602.24281) [abs]. Cache checkpoints of RNN states so memory grows with length; interpolates RNN↔Transformer.
- TNT (Li et al., 2511.07343) [abs]. Training scheme for deep test-time memories (chunk size decoupling). Training-only.
- Trellis (Karami et al., 2512.23852) [abs]; MS-SSM (Karami et al., 2512.23824) [abs]. Google bounded-KV compression and multi-scale SSM; log-linear note covers the multi-scale idea.
- Proteus (Bayat et al., 2608.16844) [abs]. Progressive memory-capacity activation. Skip.
- Titan-Llama (Pan et al., 2610.19210) [abs]. Retrofitting LLMs with Titans memories. Engineering.
- Fast-weight Product Key Memory (2601.00671) [abs]. Sparse TTT-updated slots. Possible relevance for large episodic store; not read.
- Q-Delta (2606.08804), Erase-then-Delta (2606.26560), Dual DeltaNet (2610.38578), Triadic Linear Attention (2609.36529), Integral DeltaNet (2611.32063), Kaczmarz Linear Attention (2605.08587), Kronecker Delta Rule (2610.26834), SWGDN (2611.33257), FG²-GDN (2604.19021), CyFA (2609.36259), The Query Knows What to Forget (2608.13668), Semidirect Fourier Delta Attention (2607.11897), Interference-aware DeltaNet (2611.34985) [title only]. Many 2026 delta-rule variants; no evidence from titles of a new capability beyond those noted.
- Kernel/system papers: cuDNN linear attention (2611.36424), ReWY (2611.01940), STEPQuant (2609.38169), LinQuant (2610.39418), TreeWY (2608.20961), triangular inversion (2605.21325), SANE (2608.22354), NVFP4 GDN (2609.04098), joint KV/state quantization (2611.38968) [title only, skip].
- Gated Slot Attention (2409.07146) [title only; 2024] and Gated Slot Attention-2 (2610.02816) [abs]: two-stage slot memory + Gated Oja rule for key-side correction. Possible future note.
- MoM, Mixture-of-Memories (2502.13685) [abs]. Router sends tokens to multiple independent memory states. Relevant pattern (separate memories per context), not read.
- LoLA (2505.23666) [abs]. Training-free: sliding window + sparse global cache of hard-to-memorise pairs + recurrent state.
- A Systematic Analysis of Hybrid Linear Attention (2507.06457) [abs]. 72 models; which linear component works in hybrids. Background only.
- Native Sparse Attention [title search only: application papers VideoNSA 2510.02295, TabNSA 2503.09850, LeanSparse 2611.04671]. Original NSA paper not surfaced by title query; KV-cache method, not a small state; skip.
- Stick-breaking attention (Tan et al., 2410.17980) [title only; 2024]. FoX note covers learned-recency attention.
- Linear Attention Architectures survey/cross-layer routing (2607.07953) [title only].

Expressivity / state tracking
- Rethinking State Tracking Through Error Control Dynamics (Chung et al., 2605.07755) [abs]. Concurrent proof that affine recurrences cannot correct drift along state-separating directions; complements NFSM note.
- M²RNN (Mishra et al., 2603.14360) [abs]. Nonlinear matrix-state RNN with perfect state-tracking generalisation, scalable LM. Possible future note.
- Learning State-Tracking from Code Using Linear RNNs (Siems et al., 2602.14814) [abs]. Permutation composition as REPL traces; linear RNNs with state tracking succeed, Transformers fail.
- Anatomy of Associative Recall in Fixed-State Recurrences (2609.16183) [abs]. Short convolution explains much of the recall gap (~+0.5); rank-1 delta beats diagonal by +0.19/+0.32. Useful caution for baselines.
- Yggdrasil (2611.29954) [abs]. Tree-routed bank of recurrent experts; state tracking + fast CPU inference by decoupling capacity from per-step compute. Relevant to Mac inference; not read.
- ADPTNet (2609.34034), Chess-World-Model benchmark (2605.30100), Householder additive-pathway attractor (2609.18966), LT2 looped transformers (2605.20670), event-based vision memory (2611.37880) [title only].
- Kalman/Bayesian SSM extras: KOSS (2512.16723) [title only]; Scan-parallel VI for latent jump models (2610.12986) [title only — possibly relevant to discrete affect regimes]; reservoir basin geometry (2609.01914) [title only].

Recurrent depth
- Hierarchical Reasoning Model (Wang et al., 2506.21734) [abs via TRM §2]. Root of TRM; summarised in the TRM note.
- HRM perspectives/misconceptions (2510.00355), dynamical-systems theory of HRM (2603.22871), mechanistic HRM studies (2609.22197, 2601.10679) [title only].
- Probabilistic TRM (2605.19943), Simpler TRM (2611.23677), Tiny Recursive Message Passing (2610.18649), TTA of TRM (2511.02886), TRM with Mamba-2 hybrid (2602.12078) [title only].

Hopfield / dense associative memory / energy-based
- Dense Associative Memory with Epanechnikov Energy (Hoover et al., 2506.10801) [abs; HTML fetched, not read in depth]. Log-sum-ReLU energy: exact retrieval with exponential capacity plus many emergent local minima (generative "new memories"). Candidate for a later note.
- Sequential Retrieval in Dense Associative Memory (Mishima et al., 2609.13987) [abs]. Asymmetric n-body DenseAM; stable limit-cycle sequential retrieval and its capacity. Complements the Betteti note.
- Continual Learning in Modern Hopfield Networks (Takeda et al., 2605.27975) [abs]. "Intrinsic forgetting" as Hopfield-energy increase after task change; replay prioritisation. Possibly relevant to consolidation; not read.
- Phase Kernel Lifts Capacity of DenseAM (2610.21493), Dense Holographic Associative Memories (2606.18492), Graph Memory via Dirichlet energy (2609.32365), bifurcation theory of modern Hopfield equilibria (2609.07757), statistical mechanics of attention (2610.17347), saddle hierarchy (2508.19151), memory flows in input-driven Hopfield (2611.09995), stochastic thermodynamics of associative memory (2601.01253), modern Hopfield with continuous-time memories (2502.10122), Energy-based dynamical models review (2604.05042) [title only].
- Energy-Based Transformers as predictors of reading difficulty (2606.23382) [title only; application].

## Gaps / suggestions for a later pass
- No paper found that runs these memories as a continuously-ticking internal state with real-time sensor streams; all evaluate on token sequences. The 10 Hz affect use is our extrapolation.
- Candidates worth a second pass: Toaster (2611.23648), M²RNN (2603.14360), Gated Slot Attention-2 (2610.02816), Epanechnikov DenseAM (2506.10801), Gated KalmaNet (2511.21016), Yggdrasil (2611.29954).
