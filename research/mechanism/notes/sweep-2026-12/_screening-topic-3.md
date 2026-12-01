# Screening — Topic 3: Continual learning for one agent living with one person

Sweep 2026-12 (done 2026-12-01). Focus: learning online from a single non-stationary stream without task boundaries; plasticity; forgetting; consolidation/replay; CLS-style architectures; Bayesian/Kalman online learning of weights; cheap at inference.

Markers: [read] = note written in this folder; [abs] = abstract only (or abstract + skim), no note; [repo: file] = already noted in the repo.

## Queries run (arXiv API, export.arxiv.org)
Unless stated, with `AND submittedDate:[202501010000 TO 202612312359]`.
- `abs:"sparse memory finetuning"` (no date filter)
- `abs:"streaming" AND abs:"deep reinforcement learning" AND abs:"stream-x"` (no date filter)
- `abs:"loss of plasticity"` (50 results)
- `abs:"streaming" AND abs:"reinforcement learning" AND abs:"replay buffer"`
- `abs:"streaming" AND abs:"eligibility traces"`
- `abs:"Bayesian online" AND abs:"neural network"`
- `abs:"low-rank" AND abs:"Kalman" AND abs:"neural network" AND abs:"online"` (2024–2026)
- `au:Duran_Martin`, `au:"Duran-Martin"` (sorted by date)
- `abs:"non-stationary" AND abs:"online learning" AND abs:"Kalman"` (2024–2026)
- `abs:"natural gradient" AND abs:"online" AND abs:"variational" AND abs:"non-stationary"` (2024–2026)
- `abs:"Bayesian" AND abs:"filtering" AND abs:"neural network" AND abs:"non-stationary"` (2024–2026)
- `abs:"online continual learning" AND abs:"task-free"`
- `abs:"self-distillation" AND abs:"continual learning" AND abs:"forgetting"`
- `abs:"LoRA" AND abs:"forgets less"`; `abs:"RL's razor" OR ti:"forgets less"`
- `abs:"episodic memory" AND abs:"language model" AND abs:"memory" AND abs:"weights" AND abs:"continual"`
- `abs:"sleep" AND abs:"replay" AND abs:"catastrophic forgetting"`
- `abs:"continuous video stream" AND abs:"continual"`; `abs:"single stream" AND abs:"continual learning"`
- `au:Carreira AND abs:"video"` (sorted by date)
- `abs:"Larimar" OR abs:"MemoryLLM" OR abs:"EM-LLM"` (no date filter)
- `abs:"memory consolidation" AND abs:"language model" AND abs:"parametric"`
- `abs:"optimizer state" AND abs:"plasticity"`; `abs:"step-size adaptation" AND abs:"online" AND abs:"continual"`; `abs:"Fisher" AND abs:"online" AND abs:"forgetting" AND abs:"no task boundaries"`; `abs:"without task boundaries" AND abs:"forgetting"` (last three returned few or no hits)
- `abs:"complementary learning systems" AND abs:"language model"`
- `abs:"personalized" AND abs:"test-time training" AND abs:"user" AND abs:"memory"`
- `abs:"hippocampus" AND abs:"neocortex" AND abs:"consolidation" AND abs:"deep"`
Repo checks: grep over `research/` for every arXiv id and key name before writing (none of the 12 noted papers was in the repo).

## Notes written [read]
1. elsayed-2024-streaming-deep-rl-stream-x.md — Stream-X (2410.14606 v3): signal normalisation + LayerNorm/sparse init + per-coordinate running-max bounded update; root of streaming deep RL; ESP32 and 11-h robot runs. [read]
2. sharifnassab-2026-intentional-updates-streaming-rl.md — Intentional updates (2604.19033): step size solved so each step removes η of the TD error / moves log π by η·A/Ā. [read]
3. farr-2026-streaming-rl-partial-observability-rtrl.md — Streaming RL with RTUs + exact RTRL (2605.24709): recurrent internal state learned online at O(|ψ|). [read]
4. elelimy-2026-fsd-adaptive-step-sizes-eligibility-traces.md — FSD (2611.29178): step size must sit inside the trace; Adam has no online backward view; function-space (Gauss–Newton/Fisher) diagonal preconditioner. [read]
5. ramesh-2026-fade-adaptive-weight-decay.md — FADE (2604.27063): per-weight decay (forgetting horizon) learned by IDBD-style meta-gradient. [read]
6. hernandez-garcia-2025-selective-weight-reinitialization.md — selective weight reinit (2508.00212): reset lowest |w·g| weights from init distribution; works where unit resets (CBP, ReDo) fail. [read]
7. rosseau-2026-dynamical-isometry-adamo.md — Gram-deviation penalty + AdamO (2606.09762, ICML 2026): keep singular values ≈1; revives dead ReLUs without resets. [read]
8. han-2025-orthogonal-gradients-streaming-video.md — orthogonal optimiser for one continuous video (2504.01961, CVPR 2025): subtract projection on EMA of past gradients. [read]
9. duran-martin-2025-hilofi-martingale-posterior-nn.md — HiLoFi (2506.11898, NeurIPS 2025): EKF over weights, full last-layer + low-rank hidden covariance, random-walk drift. [read]
10. lin-2025-sparse-memory-finetuning.md — sparse memory finetuning (2510.15103): update only TF-IDF-selected memory-layer slots; 11 % vs 71–89 % held-out drop. [read]
11. shenfeld-2026-self-distillation-continual-learning.md — SDFT (2601.19897): on-policy self-distillation from the demonstration-conditioned self; contested by 2611.34579 and 2610.05872 (noted inside). [read]
12. cui-2026-hola-hippocampal-linear-attention.md — HOLA (2607.02303): Gated DeltaNet + top-w exact KV cache selected by write magnitude β‖e‖, sharpened read. [read]

## Other candidates screened
Plasticity loss (2025–2026)
- Tang et al. 2025, C-CHAIN, "Mitigating Plasticity Loss in Continual RL by Reducing Churn" (2506.00592) — [abs + §4 read] churn ≈ −η N_θ S G_L; regulariser on output change of a reference batch. Needs a reference batch from a buffer, so less suited to pure streaming; no note.
- Kastner, De La Vega, Farahmand 2026, SingularClip (2608.18319) — [abs] periodic clipping of all singular values; hard version of AdamO's penalty (mentioned in the AdamO note).
- Prakash et al. 2025, "Spectral Collapse Drives Loss of Plasticity" (2509.22335) — [abs] Hessian spectral collapse; effective-rank + L2 regularisers. Diagnostic, no new cheap operation.
- Elisii et al. 2026, GXD utility (2605.06834) — [abs] gradient × difference-from-reference utility for resets; refinement of CBP/selective reinit.
- Liu & Mou 2026, "Do NNs lose plasticity in a gradually changing world?" (2602.09234) — [abs] plasticity loss tied to abruptness of task transitions; much smaller when change is gradual. Useful prior for a slowly drifting partner stream.
- Hernandez-Garcia, Figliolia, Millidge 2026, "Can Scale Save Us From Plasticity Loss in LLMs?" (2606.24752) — [abs] plasticity loss in 5M–314M GPT models, onset follows a sublinear scaling law; also under stationary training.
- Sun et al. 2026, ARROW "Vision Transformers that Never Stop Learning" (2603.07787) — [abs] reset methods fail in ViTs; curvature-aware optimiser for attention.
- Lillo et al. 2025, "Activation Function Design Sustains Plasticity" (2509.22562) — [abs] not pursued.
- Razavi Rohani et al. 2025, Adaptive Linearity Injection (2505.09486) — [abs] not pursued.
- Wang, Chandra, Zhang 2025, "Experience Replay Addresses Loss of Plasticity" (2503.20018) — [abs] replay + transformer removes plasticity loss; conflicts with no-replay goal; no note.
- Wang et al. 2026, "Predicting Plasticity in Deep Continual Learning" (2605.09044) — [abs title only] not pursued.
- Joudaki et al. 2025, "Barriers for Learning in an Evolving World" (2510.00304) — [abs title only] theory, not pursued.
- Bekal et al. 2025, "Continual Learning with Query-Only Attention" (2510.00365) — [abs] query-only attention reduces plasticity loss and forgetting; preliminary.
- Kong et al. 2026, "Plasticity of Growing and Elastic Neural Networks in Online CL" (2608.01475) — [title only] not pursued.
- Elsayed & Mahmood 2024, UPGD (2404.00781) — [abs] utility-scaled perturbed GD in streaming CL with unknown task boundaries; pre-2025 root, not in repo; worth a note in a later sweep. Weight clipping (Elsayed et al. 2024) is referenced as prior best in the FADE note.
- Dohare et al. 2024, loss of plasticity / continual backprop — [repo: dohare-2024-loss-of-plasticity.md]; Lyle et al. 2023 — [repo: lyle-2023-understanding-plasticity.md].

Streaming RL
- Nilaksh et al. 2026, "Squeezing More from the Stream" (2602.09396) — [abs] self-predictive representations in streaming RL with orthogonal gradient updates; cited in the Han note.
- De Monte et al. 2026, S2AC / SDAC batch-to-streaming (2603.08588) — [abs] streaming SAC/deterministic AC for on-device finetuning; incremental.
- Tang et al. 2026, Forager testbed (2605.01131) — [title only] benchmark.
- Bordne et al. 2026, plasticity loss in stochastic environments (2610.42100) — [title only].

Bayesian / Kalman online learning of weights
- Duran-Martin et al. 2024, BONE (2411.10153) — [abs] unifying framework (measurement model + auxiliary non-stationarity variable such as run length + conditional prior); cited in HiLoFi note.
- Chang et al. 2023, LoFi (2305.19535) — [abs, not in repo] root of low-rank EKF line; covered via HiLoFi.
- Duran-Martin 2025 thesis (2505.07267) — [abs] umbrella of the above.
- Gerson et al. 2026, AURA "Online Learning via Learned Latent Bayesian Tracking" (2609.31559) — [abs] meta-learned low-dim latent SSM over weights + EKF; promising but needs offline meta-training on shift distributions.
- Shen et al. 2026, "Predictively-Oriented Kalman Filtering" (2606.03230); Duran-Martin 2026 streaming HMMs (2604.09208) — [title only].

LLM continual learning / forgetting
- Gupta et al. 2026 (2605.03229) and Goyal et al. 2026 (2604.05248), SMF follow-ups — [abs] cited in SMF note.
- Shenfeld, Pari, Agrawal 2025, "RL's Razor" (2509.04259) — [abs] forgetting ∝ KL(fine-tuned ‖ base) on the new task; on-policy RL is KL-minimal. Cited in SDFT note.
- Biderman et al. 2024, "LoRA Learns Less and Forgets Less" (2405.09673) — [abs] root finding; repo has [repo: lora-and-hyperlora.md] for LoRA generally.
- Joshi, Srebro, Malach 2026 (2611.34579) — [abs] tuned SFT forgets little, competitive with SDFT. Cited in SDFT note.
- Wu, Zhang, Raghunathan 2026 (2610.05872) — [abs] off-policy merging/grafting beats on-policy self-distillation. Cited in SDFT note.
- Liu, Wang, Zhang 2026, optimizer–model consistency (2605.06654) — [abs] finetuning with the pretraining optimiser forgets less.
- Tiwari et al. 2026, Fast-Slow Training (2605.12484) — [abs] optimised context as fast weights + RL on slow weights; up to 70 % less KL drift. CLS-flavoured; candidate for a later note.
- Wang et al. 2026 "Denser ≠ Better" (2607.01763), Koh et al. 2026 (2610.13113), Uemura 2026 (2610.05200), Davion 2026 (2610.07842), Chen 2026 on-policy replay (2605.29495) — [title only] SDFT follow-ups/critiques, not pursued.

Memory architectures / CLS
- Wang et al. 2025, M+ (2502.00592) — [abs] MemoryLLM + co-trained retriever for long-term latent memory, retention 20k → 160k tokens. Large-GPU design; no note.
- Wang et al. 2024 MemoryLLM (2402.04624), Das et al. 2024 Larimar (2403.11901), Fountas et al. 2024 EM-LLM (2407.09450) — [abs/title] pre-2025 roots, not pursued this sweep (EM-LLM's surprise-based event segmentation overlaps HOLA's β‖e‖ rule).
- Jaiswal et al. 2026, "MemoryLLM: plug-n-play interpretable FFN memory" (2602.00398) — [title only] different from Wang's MemoryLLM.
- Li et al. 2026, Dual-Layer Agentic Memory with slow consolidation (2608.22215) — [abs] write routing + periodic SFT consolidation of external memory; engineering-level.
- Park et al. 2026, ProTTT (2609.32564) — [repo: sweep-2026-12/park-2026-prottt-semantic-user-memory.md] (written by another topic agent in this sweep).
- Also in this sweep from other topics, relevant to consolidation: [repo: sweep-2026-12/behrouz-2026-language-models-need-sleep.md], [repo: sweep-2026-12/zweiger-2025-seal-self-adapting-llms.md], [repo: sweep-2026-12/charakorn-2026-doc-to-lora.md], [repo: sweep-2026-12/dowling-2026-bayesian-layers-memory-by-design.md], [repo: sweep-2026-12/hill-2025-sapin-structural-plasticity.md].
- Stepanyants et al. 2026, "Statistical mechanics of episodic memory in LLMs" (2611.36995) — [abs] theory of storing episodes in gated LoRA modules.
- Lerma-Torres 2026 (2603.29023), Ruiyi Yan 2026 MemDefrag (2607.05969) — [title only].
- McClelland 1995 / Kumaran 2016 CLS — [repo: mcclelland-1995-complementary-learning-systems.md], [repo: kumaran-2016-cls-updated.md]; Teyler & Rudy hippocampal indexing — [repo: teyler-rudy-2007-hippocampal-indexing.md]; Nested Learning/HOPE — [repo: behrouz-2025-nested-learning-hope.md].

Replay / sleep
- Kubo, Delanois, Bazhenov 2025, sleep-like replay for EP-trained RNNs (2508.14081) — [abs] successor of [repo: tadros-2022-sleep-replay-consolidation.md]; task-based, class-incremental.
- Ji & Song 2025, MyGO wake–sleep generative consolidation (2508.21296) — [abs] generative replay variant; [repo: shin-2017-deep-generative-replay.md] covers the root.
- Calcagno et al. 2026, Dream2Learn (2603.01935) — [abs] classifier-driven "dreamed" novel classes via frozen diffusion; heavy.
- Cook 2026, generative replay for EP/Hopfield (2610.37139); Guedes 2026 Hypnos (2611.24637); Smith 2026 hemispheric redundancy (2608.19514) — [title only].
- van de Ven 2020 brain-inspired replay — [repo: van-de-ven-2020-brain-inspired-replay.md]; Rolnick 2019 — [repo: rolnick-2019-experience-replay-continual.md].

Single-stream / egocentric
- Carreira et al. 2023, "Learning from One Continuous Video Stream" (2312.00598) — [abs] root framework; covered via Han 2025.
- Han et al. 2025, "Unique Lives, Shared World: Learning from Single-Life Videos" (2512.04085) — [abs] one person's 30 h egocentric week ≈ 30 h of diverse web data for SSL encoders; supports learning from one life, but mechanism is standard SSL.
- Zoran et al. 2025, Recurrent Video Masked Autoencoders (2512.13684); Erdogan et al. 2025 LayerLock (2509.10156) — [title only].
- Azar et al. 2025, sequence-adaptive video prediction in continuous streams (2511.18255) — [title only].

Other
- van der Veldt, van de Ven et al. 2025, "Learning continually with representational drift" (2512.22045) — [abs] perspective: drift as homeostatic turnover + learning; argues ANN methods should tolerate drift.
- Mai 2022 online CL survey — [repo: mai-2022-online-continual-learning-survey.md]; EWC/SI — [repo: ewc-si-2017-weight-importance.md]; Benna–Fusi — [repo: benna-fusi-2016-synaptic-consolidation.md].
- Not pursued as standalone notes: Parseval regularisation (Chung et al. 2024; not searched separately — the AdamO note's Gram-deviation penalty is the same family of orthogonality regulariser) and regenerative regularisation / L2-Init (Kumar et al. 2023; reinterpreted in §5 of the AdamO paper); shrink-and-perturb is a baseline in the selective-reinit note.
