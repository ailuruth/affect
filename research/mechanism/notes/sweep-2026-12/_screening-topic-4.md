# Screening, topic 4: world models and latent prediction (JEPA and successors) for bodies, faces, voices and social interaction

Date: 2026-12-01. Already in repo before this sweep (not redone): V-JEPA (bardes-2024-v-jepa.md), V-JEPA 2 / V-JEPA 2-AC (assran-2025-v-jepa-2.md), DreamerV3 (hafner-2023-dreamerv3-rssm-sizes.md), TD-MPC2 (hansen-2024-td-mpc2.md), SPR (schwarzer-2021-spr.md), DIM (tran-2024-dim-joint-latent.md), time-contrastive networks (sermanet-2018-time-contrastive-networks.md), Dreaming Of Others 2605.31361 and Persistence Barrier 2611.05896 (arxiv-sweep-2025-2026.md), parent-infant MHNG 2605.07524 (tsubamoto-horii-2026-parent-infant-mhng-co-regulation.md).

Marks: [read] = note written in this folder; [skim] = methods read, no note; [abs] = abstract only; [title] = title only; [repo: file] = already noted.

## Queries run
arXiv API, each with `AND submittedDate:[202501010000 TO 202612312359]`, sortBy=relevance unless noted, 10–25 results:
- `abs:LeJEPA`; `abs:SIGReg`; `abs:JEPA AND abs:collapse`; `abs:"LLM-JEPA"`; `abs:"VL-JEPA"`; `abs:JEPA AND abs:audio`; `abs:JEPA AND abs:speech`
- `abs:JEPA AND abs:skeleton`; `abs:JEPA AND (abs:motion OR abs:pose)`; `abs:JEPA AND (abs:facial OR abs:face)`; `abs:JEPA AND (abs:emotion OR abs:affective)`; `abs:JEPA AND (abs:dyadic OR abs:interaction OR abs:conversation)`; `abs:"Brain-JEPA" OR abs:JEPA AND abs:EEG`; `abs:"LeWorldModel" OR ti:"LeWorldModel"`
- `ti:"whole-body conditioned egocentric video prediction"`; `abs:"world model" AND abs:egocentric AND abs:body`; `abs:"Dreamer 4" OR ti:"Training Agents Inside of Scalable World Models"`; `abs:"social world model"`; `abs:"DINO-WM" OR ti:"DINO-world"`; `ti:"Navigation World Models"`; `abs:"latent action" AND abs:human AND (abs:motion OR abs:video)`; `abs:"world model" AND (abs:dyadic OR abs:"two-person" OR abs:interlocutor)`
- `abs:JEPA AND (abs:online OR abs:streaming OR abs:continual)`; `abs:"latent prediction" AND (abs:face OR abs:facial OR abs:listener)`; `abs:"world model" AND (abs:facial OR abs:"talking head" OR abs:"listener")`; `abs:"predictive" AND abs:"self-supervised" AND abs:"human motion" AND abs:latent` (0 hits); `abs:JEPA AND abs:"theory of mind"` (0 hits); `abs:"world model" AND abs:"human behavior" AND abs:latent AND abs:predict`; `abs:"non-contrastive" AND abs:collapse AND abs:dynamics AND abs:predictor` (0 hits)
- `abs:"joint embedding" AND abs:predictive AND (abs:"human motion" OR abs:skeleton OR abs:gesture)`; `abs:"masked" AND abs:"latent" AND abs:predict AND abs:"facial action units"` (0 hits); `abs:"self-supervised" AND abs:dyadic AND abs:forecast` (0 hits); `abs:"predict" AND abs:"partner" AND abs:latent AND abs:"self-supervised"` (0 hits); `abs:"world model" AND abs:"human motion" AND abs:latent`; `abs:"V-JEPA 2" AND abs:human`
- `abs:"predictive state" AND (abs:conversation OR abs:dyadic OR abs:interaction) AND abs:latent`; `abs:"self-supervised" AND abs:"face-to-face" AND abs:predict`; `abs:"interlocutor" AND abs:forecast AND abs:latent` (0 hits); `abs:dyadic AND abs:"world model"`; `au:Klindt AND abs:JEPA`; `abs:JEPA AND abs:identifiability`; `ti:"When does LeJEPA learn a world model"`

Main gap found: no 2025–2026 paper does JEPA-style latent prediction of a conversational partner's face/voice at frame rate (searches for dyadic, listener, partner, facial action units, interlocutor with latent prediction returned nothing on point). The usable pieces are the anti-collapse objectives and the small end-to-end world-model recipe, plus human-video anticipation and multimodal social predictive states.

## Anti-collapse objectives and their theory
- LeJEPA, 2511.08544 [read] -> balestriero-2025-lejepa-sigreg.md. SIGReg: sliced Epps–Pulley test to N(0,1); one hyperparameter; linear cost.
- When Does LeJEPA Learn a World Model?, 2605.26379 [read] -> klindt-2026-when-lejepa-learns-world-model.md. Linear identifiability iff Gaussian latents under OU-type transitions.
- Local Synaptic Rules Can Implement a SIGReg Gradient, 2607.21622 [read] -> andrews-2026-local-synaptic-sigreg.md. STDP⁺ + homeostatic variance set-point = exact gradient of prediction + weak SIGReg.
- Temporally Centered SIGReg, 2607.26924 [read] -> liu-2026-temporally-centered-sigreg.md. SIGReg on $z_t-\bar z_t$ protects fast features.
- Drive vs. Decay, 2610.02344 [read] -> demelocosta-2026-drive-vs-decay-jepa.md. Per-mode μ = drive/decay; identity-initialised predictor.
- No Gaussian Required (AC-MTM), 2608.17542 [read] -> boylan-2026-action-contrastive-inverse-dynamics.md. Action-InfoNCE inverse head as anti-collapse.
- Gaussian Embeddings / JEPA-SCORE, 2510.05949 [read] -> balestriero-2025-jepa-score-gaussian-embeddings.md. Log-density = sum log singular values of encoder Jacobian.
- SIGReg as Variational Free Energy, 2607.13612 [read] -> arnez-2026-sigreg-variational-free-energy.md. SIGReg makes JEPA loss an exact free energy; missing state-epistemic term.
- A Stochastic Latent Variable Generalization of JEPA (S-JEPA), 2611.09302 [skim] (§3 read). CVAE in representation space: posterior $q(z\mid s_x,s_y)$, context prior $p(z\mid s_x)$, loss MSE + β·KL; diverse completions and uncertainty maps at ~1% params; image masking, still EMA. Relevant idea (multi-modal futures) but no temporal/social use; no note.
- Var-JEPA, 2603.20111 [abs]. JEPA as deterministic special case of a coupled latent-variable ELBO; tabular. Superseded for us by S-JEPA and the VFE reading.
- LeJEPA Features Are Not Isotropic, and Should Not Be (PolarReg), 2611.31216 [abs]. SIGReg is weak in practice and its alignment term couples magnitude and direction; PolarReg regularises magnitude and direction marginals separately; ImageNet-1k parity in 4.7x fewer epochs. Worth a note in a later pass.
- KerJEPA, 2512.19605 [abs]. SIGReg = sliced MMD with Gaussian kernel; other kernels/priors, closed-form high-dim limit.
- Weak-SIGReg, 2603.05924 [abs]. Covariance-only sketch of SIGReg as a supervised-training stabiliser (used by 2607.21622).
- QQWorld, 2607.28415 [abs]. Epps–Pulley gradients vanish for tail samples; quantile-quantile matching with cross-batch ranking pool improves LeWM.
- Dataset-Level Regularization (out-of-batch SIGReg), 2610.20158 [abs]. Keeps dataset-level state in CPU memory to estimate the regulariser beyond the minibatch; largest gains at small batch. Relevant to online, small-batch training.
- λ-JEPA / SACReg, 2609.35288 [abs]. Spectral anti-collapse on the backbone via λ-balance across layers; beats LeJEPA and V-JEPA 2 on SSv2/K400.
- Beyond Isotropy: HamJEPA, 2605.20107 [abs]. Structural bias should go into the cross-view coupling (learned Hamiltonian leapfrog predictor on (q,p)), not a fixed marginal.
- UR-JEPA, 2606.01443 [title]; LocaLeJEPA, 2610.28458 [title]; SPHERE-JEPA, 2605.26900 [title]; Shared Gaussianization, 2610.10299 [title]; Lorentz symmetry in SSL, 2611.31011 [title].
- MotionJEPA (DISReg), 2609.23881 [abs]. JEPA's slow-feature bias suppresses dynamic features; regulariser predicting difference-image embeddings. Same diagnosis as 2607.26924 and 2610.04585.
- DSReg, 2610.09457 [abs]. Post-hoc recovery of individual latents (signed permutation) from a LeJEPA-identified space under "structural diversity".
- I Act Therefore I Am (A-JEPA), 2609.31161 [abs]. Identifiability of causal states needs sufficient action-induced variation in transitions.
- Sub-JEPA, 2605.09241 [title]; Σ-LeWM (backward + inverse dynamics losses), 2611.12732 [abs]; Delta-JEPA, 2606.31232 [title]; Flow-JEPA, 2608.29029 [title]; CF-JEPA controllability factorization, 2610.00727 [title]; Predictive Closure, 2610.27364 [title]; Why and How Auxiliary Tasks Improve JEPA, 2509.12249 [title]; Factorized Latent Dynamics for Video JEPA, 2605.17165 [abs] (appearance/dynamics subspaces, small-scale study).

## Latent world models (end-to-end, small, online)
- LeWorldModel, 2603.19312 [read] -> maes-2026-leworldmodel.md.
- Frozen in a Frame (TI-JEPA), 2610.04585 [read] -> zhang-2026-frozen-in-a-frame-ti-jepa.md.
- JEPA-TTT, 2610.00722 [read] -> zhang-2026-jepa-ttt-persistent-test-time-training.md.
- SE-JEPA: Self-Evolving Latent World Models, 2611.39434 [abs]. Groups predictively compatible trajectories into domains, one slow predictor per domain, prediction error selects the predictor; continual adaptation under recurring changes. Candidate for a later note (relevant to a partner whose dynamics switch with context).
- Fast LeWorldModel, 2606.26217 [abs]. Predicts latents after action prefixes in parallel instead of rolling one step at a time; faster planning, slower error growth.
- Temporally/structurally related LeWM follow-ups [title/abs]: Does LeWM Preserve Local Action Geometry? 2610.31716; Mind the Gap: hierarchical planning in LeWM 2607.12547; independent LeWM reproduction on TwoRoom 2608.10145 (protocol determines result); goal-image attacks 2611.00427; GOLeWM object-centric 2611.41536; Anisotropic Representations Improve Planning 2609.37441; Motion-guided Contrastive Regularization 2611.06901; VIScore 2608.11174; Diagnosing JEPA WMs with action-conditioned predictive consistency 2608.12939; Planning Limits of Latent WMs 2609.39235; What Drives Success in Physical Planning with JEPA WMs 2512.24497.
- Persistence Floors, 2611.39709 [abs]. Copying the last observation clears 0.5 on 28 of 38 world-model evaluation cells (DINO-WM, JEPA-WM, LeWM); report lift = (v − floor)/(ceiling − floor). Directly relevant to the repo's persistence-barrier finding; strong candidate for a note.
- DINO-WM, 2411.04983 [abs] (2024, root of the frozen-foundation-encoder line; not in repo; superseded for us by LeWM, which compares against it).
- Dreamer 4 (Training Agents Inside of Scalable World Models), 2509.24527 [skim] (§2–3 read). Causal tokenizer (MAE-trained) + dynamics transformer trained with "shortcut forcing": diffusion forcing + shortcut models, x-prediction (predict clean latent, not velocity) to stop error accumulation, ramp loss weight $w(\tau)=0.9\tau+0.1$, K=4 sampling steps per frame, context noised to τ=0.1; agent tokens attend to everything but nothing attends to them (avoids causal confusion); PMPO sign-of-advantage policy loss. 2B params on TPU-v5p; Minecraft diamonds offline. Generative and too large for the Mac; no note.
- V-JEPA 2.1, 2603.14482 [abs]. Dense predictive loss on visible and masked tokens, deep self-supervision; basis of Human-JEPA.
- MemWM associative-memory latent WM, 2610.19683 [title]; Latent Energy Action Planning 2609.03294 [title]; UWM-JEPA belief-space imagination 2605.25313 [title]; JEPA-Anything 2609.20800 [title]; Causal-JEPA object-level masking 2602.11389 [title]; Slot-JEPA 2610.28074 [title]; Entity-Centric WMs 2605.15466 [title]; World Model Interpretability 2610.25296 [title].
- Worth Remembering: Surprise-Gated Robot Episodic Memory, 2606.03787 [abs]. Bayesian surprise in V-JEPA 2 latent space gates episodic memory formation; unsupervised causal event segmentation. Relevant mechanism (surprise-gated memory) for a later pass.

## Bodies, faces, voices, people
- Human-JEPA, 2608.21160 [read] -> wei-2026-human-jepa.md.
- PEVA, 2506.21552 [read] -> bai-2025-peva-whole-body-egocentric-prediction.md.
- GLaS-JEPA, 2609.37798 [read] -> botte-2026-glas-jepa-speech-sigreg.md.
- Video JEPAs for Facial Expression Recognition, 2601.09524 [abs]. Frozen V-JEPA encoder + shallow classifier; SOTA on RAVDESS, best vision-only on CREMA-D; recognition only, no prediction.
- Behavioral Geometric Supervision, 2510.01502 [abs]. V-JEPA 2/2.1 fail to match human social similarity judgements; LoRA with 49k odd-one-out judgements nearly triples alignment; valence/arousal/dominance emerge. Relevant if a small human-judgement signal is available.
- EgoAgent, 2502.05857 [abs]. One transformer jointly represents, predicts future egocentric states and predicts 3D human motion (interleaved state–action sequence, asymmetric predictor/observer branches).
- Emotion-Conditioned Short-Horizon Pose Forecasting with a Lightweight Predictive World Model, 2604.23532 [abs]. 2-layer LSTM, gated fusion of facial-emotion embeddings with pose; small datasets; naive fusion does not help, gated fusion does.
- Semantic Belief-State World Model for 3D Human Motion Prediction, 2601.03517 [abs]. RSSM-style belief over SMPL-X-aligned latent; addresses mean-pose collapse.
- BeJEPA humanoid behaviour world model, 2610.23127 [abs]. JEPA with a dynamic predictor and a successor predictor (discounted future embedding in one vector) from human motion priors.
- Real-Time Human-Centric World Modeling for Upper-Body HOI, 2607.23517 [abs]. Fuses body, hand, face motion latents into one shared latent for generation; generative.
- MultiControl multi-agent egocentric video WM with 3D full-body pose control, 2611.38893 [abs]. Cross-view attention; conditions each view on other agents' joints; generative.
- MotionWAM 2606.09215 [title]; EgoExo-WM 2605.15477 [title]; LOME 2603.27449 [title]; AnyWorld 2608.29242 [title]; World Models for Dexterous HOI from human videos 2512.13644 [title]; V-JEPA Hand 2610.26780 [title]; WiFi-JEPA pose 2607.11064 [title]; W-JEPA wearable activity 2610.19411 [title]; Re-JEPA EMG tracking 2611.27299 [title]; EgoJEPA 2610.20904 [title].
- Latent-action models from human video [title/abs]: GeoLAM 2609.17099; LAPT-Scale 2610.13732; CLAP 2601.04061; ConLA 2602.00557; Skeleton-Grounded Latent Action Model (SkeLAM) 2610.31474 [abs] (kinematic + residual latent action split); World Models as Native Latent Action Models 2611.30898; OpenNWM 2611.01844. All robot-transfer oriented; none applied to conversational motion.
- Speech/audio JEPAs: Audio-JEPA 2507.02915 [title]; S-JEPA soft clustering anchors for speech 2606.19398 / 2602.09040 [abs] (soft cluster targets); Cluster assignments in S-JEPA 2608.19084 [title]; JEPA as a neural tokenizer for speech 2512.07168 [title]; Echo diarization+ASR JEPA 2606.01909 [abs] (25M ViT, speaker/content in one latent); AV-JEPA (LeJEPA audio-visual) 2607.15295 [abs]; LeAVJEPA 2610.06226 [title]; MJEPA audio-visual 2606.25225 [title]; MacJEPA egocentric AV 2610.08192 [title]; Arti-JEPA vocal-tract MRI 2609.09757 [title]; vocal-tract motion JEPA alignment 2607.11772 [title]; JEPA-conditioned latent reasoning for audio LMs 2609.34407 [title].
- Brain/EEG JEPAs: Brain-JEPA 2409.19407 [title] (2024); EEG-JEPA 2608.00114 [title]; Laya (LeJEPA for EEG) 2603.16281 [title]; EEG-World 2611.32825 [title]; STST-JEPA 2607.06629 [title]. Off-topic for camera+mic.

## Social and dyadic world models
- PSM-WSM, 2611.25835 [read] -> meng-2026-psm-wsm-predictive-social-state.md.
- Social World Models (S3AP), 2509.00559 [abs]. Structured text formalism of states/actions/mental states for LLM social reasoning (+51% on FANToM over o1); text-level, not perceptual.
- Anticipating Social Consequences with Distributional World Models (DSWM), 2610.30657 [abs]. 4B LLM predicts several alternative responses with probabilities and values per candidate action in one pass; text.
- MaineCoon real-time audio-visual social world model, 2606.17800 [abs]. 22B AR audio-visual generator, 47.5 FPS on one GPU; generation, not a latent partner model; far beyond Mac budget.
- Dreaming Of Others, 2605.31361 [repo: arxiv-sweep-2025-2026.md].
- Social World Model for Lifelong Social Intelligence 2606.21315 [title]; Building SWMs with LLMs 2606.11482 [title]; SWM evaluation gap 2610.33014 [title]; On Emergent Social World Models in LMs 2602.10298 [title]; ARIS relationship intelligence for social robots 2605.00943 [title]; Counterfactual semantic-social WMs for MARL 2610.07704 [title].

## Language / vision-language JEPAs (screened, low relevance)
- LLM-JEPA, 2509.14252 [abs]. Adds an embedding-space prediction loss between paired views (e.g. text and code) to LLM fine-tuning/pretraining; gains on NL-RX, GSM8K, Spider. Only relevant if the agent's language model were trained, which it is not (frozen black-box LLM).
- VL-JEPA, 2512.10942 [abs]. Predicts continuous text embeddings from video instead of tokens; selective decoding cuts decode operations 2.85x. Idea of "decode to text only when the latent changes" is relevant to a 10 Hz state with a slow language channel.
- ER-JEPA 2609.36952 [title]; DLLM-JEPA 2606.00091 [title]; Semantic Tube Prediction 2602.22617 [title]; BERT-JEPA 2601.00366 [title]; The JEPA Paradox in Language 2607.23531 [title].

## Not pursued
- Genie 3 and PoE-World: not searched separately (environment simulators; no body/face/social content expected). Navigation world models (OmniNWM 2510.18313, NavWM 2606.24101, RAE-NWM 2603.09241, Logic-guided socially-aware navigation WM 2510.23509, others) [title]: environment/ego-motion simulators; the NWM line's body-conditioned successor is PEVA (noted).
