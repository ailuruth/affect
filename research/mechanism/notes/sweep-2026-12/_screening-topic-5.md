# Screening — Topic 5: generative models of dyadic face-to-face interaction (sweep 2026-12)

Scope: listener and speaker face/voice generation, turn-taking and full-duplex models, Seamless Interaction follow-ups, full-duplex models with explicit listener state or backchannel modelling, joint audio-visual dyadic generation, turn-taking from the partner's face. This topic is already heavily covered in the repo (Moshi, PersonaPlex, MiniCPM-o, SteerDuplex, BayLing-Duplex, DuplexOmni, Thinking Machines, FD-Bench, Full-Duplex-Bench, VAP and follow-ups, Seamless Interaction, REACT challenges, DiffListener, INFP, ARIG, AVTR-1, MultiTalk, Audio2Photoreal, Learning-to-Listen, DIM, EvolvingAvatar, IFRGA, GLARE, backchannel survey note). This pass goes deeper on papers the earlier sweep screened by abstract only, plus Oct–Nov 2026 papers.

Legend: [read] note written in this folder; [read, no note] methods read, judged not worth a note; [abs] abstract only; [title] title only; [repo: file] already noted in the repo; [skip] off-target.

## Queries run (arXiv API, export.arxiv.org)
- id_list fetches for the assigned papers: 2607.10313, 2609.05506, 2607.23840, 2512.17900, 2505.21724, 2606.27779, 2602.23165, 2610.08125, 2611.27327, 2512.20296, 2604.08125 (GLARE 2609.40317 found already noted)
- abs:"Seamless Interaction" AND submittedDate:[2025-09 → 2026-12] (sorted by date, 50)
- abs:"full-duplex" AND abs:backchannel AND submittedDate:[2025-09 → 2026-12]
- abs:"full-duplex" AND abs:listener AND submittedDate:[2025-09 → 2026-12]
- abs:"full-duplex" AND (abs:video OR abs:visual OR abs:face) AND submittedDate:[2025-09 → 2026-12]
- abs:"turn-taking" AND (abs:facial OR abs:gaze OR abs:visual) AND abs:prediction AND submittedDate:[2025-09 → 2026-12]
- abs:dyadic AND abs:"audio-visual" AND abs:generation AND submittedDate:[2025-09 → 2026-12]
- (abs:"listening head" OR abs:"listener head" OR abs:"talking-listening" OR abs:"speaking and listening") AND submittedDate:[2025-09 → 2026-12]
- (abs:dyadic OR abs:listener OR abs:"face-to-face") AND (abs:generation OR abs:avatar OR abs:motion) AND submittedDate:[2026-10 → 2026-12] (sorted by date)
- abs:backchannel AND submittedDate:[2026-10 → 2026-12] (sorted by date)
- (abs:"spoken dialogue" OR abs:"full-duplex") AND (abs:emotion OR abs:affective OR abs:empathy) AND submittedDate:[2026-10 → 2026-12]
- Repo checks: grep of every arXiv id below over research/; ls of research/ and research/mechanism/notes/ for the topic keywords listed in the task; arxiv-sweep-2025-2026.md section "Dyadic and interactive face / listener models".

## Assigned papers (deeper reads)
- Learn2Chat (2607.10313) [read] huang-2026-learn2chat-interaction-modulation.md. Dyadic motion = monologic motion modulated by an interaction latent learned with swap and cycle losses.
- ECHO (2609.05506) [read] cai-2026-echo-anchor-residual-dyadic-face.md. Deterministic anchor + flow-matching residual with per-channel gains; Seamless-derived 120 h benchmark.
- STEER (2607.23840) [read] teotia-2026-steer-gap-driven-behaviour-control.md. Gap-driven residual control (inject requested minus self-predicted behaviour); causal, 25 fps live.
- Diffusion Forcing for Multi-Agent Interaction / MAGNet (2512.17900) [read] maluleke-2025-magnet-multi-agent-diffusion-forcing.md. Per-token noise levels give every conditional over agents and times from one model.
- OmniResponse (2505.21724) [read] luo-2025-omniresponse-chrono-text-markup.md. [PAUSE]/[LASTING] markup puts text on the frame clock.
- MindFlow (2606.27779) [read] chen-2026-mindflow-chunk-state-two-rate.md. Slow MLLM emotion-state chain (1.5 s) plus fast flow-matching face (25 fps).
- Embodied Interaction Policy (2611.27327) [read] gui-2026-embodied-interaction-policy.md. Motion expert with layer-wise joint attention into a frozen duplex model; committed vs decoding KV caches.
- Conversation Is a Two-Body Problem / DyaFDB (2610.08125) [read] kim-2026-dyafdb-two-body-duplex-evaluation.md. Model-vs-model duplex evaluation with model / partner / interaction variance decomposition.
- DyaDiT (2602.23165) [read, no note]. Offline DDPM DiT for upper-body gestures on 182 h of Seamless, conditioned on relationship type and Big-Five scores. "ORCA" subtracts an MLP-projected partner component from self audio, then gates two cross-attentions with one learned scalar. A 1000-prototype motion dictionary is used as style. Useful facts only: Seamless SMPL-H lower body is unreliable, and the IPC (interpersonal communicative dynamics) tags were found too noisy and ambiguous to use. Personality conditioning separates t-SNE clusters; relationship conditioning barely does.
- PolySLGen (2604.08125) [read, no note]. Llama3-8B + LoRA for polyadic (5-person DnD) reaction generation: text, StyleTTS2 style vector, body motion and a speaking-state score. The only new operation is a "social cue" score $s_i^k=\cos(\mathbf u_i^k,\mathbf v^k_{i\to P})$ (others' head direction toward the target) fed through an MLP. Speaking-state AP 0.67 vs chance for baselines; the social cue helps only together with pose fusion. About 5 FPS on an A100. Polyadic and offline-ish, so little for a dyad.
- TAVID (2512.20296) [read, no note]. Offline text-to-dialogue generator (Hallo2 video UNet + CoVoMix-style speech) with an MMDiT-style joint-attention "motion mapper" over two semantic-token streams and a face-to-voice "speaker mapper". Uses Seamless faces. No partner-state or online mechanism.
- GLARE (2609.40317) [repo: backchannel-and-listener-response.md].

## Newer or additional candidates found
Notes written:
- Duo: A Reciprocal World Model for Full-Duplex Interaction (2611.15131) [read] cao-2026-duo-reciprocal-world-model.md. Per-chunk `<wait>`/`<speak>` Intent LM whose hidden states drive a causal AV diffusion generator; DMD with dual rollout.
- Moshi-Face (2606.21970) [read] jiang-2026-moshi-face-full-duplex-face-tokens.md. User and agent face tokens as extra Moshi streams on Seamless (180 h).
- DyaPlex (2606.03874) [read] nagano-2026-dyaplex-speech-motion-duplex.md. Motion tower cross-attending per layer to frozen PersonaPlex; both people's motion in one interleaved prior; shuffled-partner Δ-User metric; 3,400 h Seamless.
- FLAIR / The Silent Thought (2603.17837) [read] wu-2026-flair-latent-thinking-while-listening.md. Soft-embedding latent thoughts while listening, trained by an ELBO with a non-causal expert.
- CounselPlex (2610.32702) [read] kim-2026-counselplex-stressor-state-injection.md. Explicit partner (stressor) state updated in silence, force-injected into PAD slots while listening.
- Synchronization and Turn-Taking in Full-Duplex Speech Dialogue Models (2605.20356) [read] riera-2026-duplex-representational-synchrony.md. Lagged CKA between two Moshis; listener-side probes predict the partner's turn moves.
- UniLS (2512.09327) [read] chu-2025-unils-internal-motion-prior-listener.md. Listener = audio-free internal motion prior + LoRA-added dual-audio modulation; 657 h Seamless.
- Why Full-Duplex Speech Models Collapse in Long Conversations / FD-LHB (2610.32349) [read] kim-2026-fd-lhb-long-conversation-collapse.md. Anchor eviction and self-reinforcing repetition; O(1) inference fixes.
- BASE (2611.30388) [read] yang-2026-base-backend-agnostic-embodiment.md. Speech-only interface to any backend; exposure-bias diagnosis; drift-aware history perturbation.

Abstract only (no note):
- FacePlex (2606.30145) [abs]. Full-duplex speech + face with predicted speech continuation for anticipatory articulation and a semantic behaviour router (SemReact dataset). Candidate for a later read.
- TIMAR / Towards Seamless Interaction: causal turn-level 3D head dynamics (2512.15340) [abs]. Turn-level interleaved masked autoregression with a diffusion head; FD/MSE −15–30% on DualTalk.
- DuplexPO (2607.07148) [abs]. RL that decouples when-to-speak from what-to-say with a factorised reward (initiation, backchannel, yielding, participation), GRPO.
- Gaspard (2611.24862) [abs]. Unified speech + gesture continuous AR flow matching on Seamless; decoupled CFG per modality.
- GENEA Challenge 2026 on Seamless Interaction (2608.10839) [title]. Gesture-evaluation challenge; not a mechanism.
- ModularReactor (2611.40088) [abs]. Offline placement → body → hands/face reaction hierarchy with inferred intent embeddings.
- Dyship (2611.14241) [title]. Speaker-relationship classification from dyadic acoustics (Seamless).
- Self-Listening for full-duplex models (2609.05592) [abs]. Feeds the model's actually played speech back as input to recover from interruptions; related to EIP's committed cache.
- Beyond Monologue: talking-listening avatar with Gaussian temporal kernels (2604.10367) [abs].
- EmbodiedHead (2604.17211) [abs]. Single-stream audio with an explicit per-frame listen/speak state flag, 4-step rectified-flow DiT.
- AV-Dialog (2511.11124) [abs]. Audio-visual spoken dialogue for target-speaker tracking and turn-taking under interference.
- Using Semantic Uncertainty to Estimate Transition Relevance (2609.10934) [abs]. LLM continuation-sampling uncertainty as a predictor of transition-relevance places.
- Predicting turn-taking outcomes in multi-party conversation with gaze and closeness (2608.27988) [abs]; Audio-visual turn-taking in cocktail-party scenes (2609.17056) [abs]; MM-VAP for social robots (2607.07294) [abs]; Modeling turn-taking with semantically informed gestures (2510.19350) [abs]. Turn-taking-from-face work beyond the repo's VAP notes; all incremental on multimodal VAP.
- Full-Duplex Speech Models Take the Floor When Asked, Not When Needed (2609.19596) [abs]. Duplex models self-select on address and silence, rarely on false facts or hazards.
- Diagnosing and Mitigating Long-Session Degradation (2610.34991) [abs]. Self-distillation LoRA for long sessions; complements FD-LHB.
- Continue, Adapt, or Yield (2609.13117) [abs]; DIVE (2610.28405) [abs]; VideoFDB (2605.30256) [abs]; UUBench (2611.30157) [abs]. Benchmarks (in-turn adaptation; visual engagement; AV-to-AV nonverbal dynamics; unspoken needs).
- CHAT, conversational audio-visual dialogue generation from text (2607.02799) [abs]. Offline data generator.
- Contrastive neural embeddings of dyadic EEG (2610.03410) [abs]. Off-target for generation.
- EchoChat (2610.04826) [abs]. Structured empathy reasoning in a SpeechLLM; text-reasoning, not duplex state.
- DuplexDrama (2609.12872), Kezek (2611.16933), ConversationalVoice (2609.08147) [title]. Duplex data construction.

Already in the repo (not redone):
- AffAdapt (2608.22702) [repo: candidates/face-led-speech.md]; Exploring multimodal turn-taking cues with VAP (2609.14666) [repo: vap-followups-and-turn-models.md]; MuVAP (2606.16731), dual-process multiparty turn-taking (2611.19484), VoxTurn (2610.21150) [repo: vap-followups-and-turn-models.md]; Multimodal VAP for social-robot mediation (2609.28317) [repo: vap-turn-taking.md]; Multi-party backchannel prediction (2610.01488) [repo: vap-turn-taking.md]; Controlling Backchannels in streamable full-duplex models (2609.29418) and Full-Duplex Interaction with Speech, Expressions and Gestures (2610.21452) [repo: cascaded-duplex-systems.md]; HiPLEX (2610.07727), Duopra (2611.25773), An LLM Is All You Need (2611.14774) [repo: fd-bench.md]; Window Likelihood (2610.35581) and F-Actor (2601.11329) [repo: backchannel-and-listener-response.md]; Steering follows geometry (2610.08887) [repo: moshi-emotion-steering-2026.md]; Multi-faceted interactivity alignment (2606.11167) [repo: steerduplex-2026.md]; ECHO interactive head generation (2603.17427, a different ECHO) [repo: candidates/critique-concern-attention-novelty.md]; Proactive spoken turns (2608.28630) [repo: vap-followups-and-turn-models.md]; Batched speech decisions without decoding (2610.02638) [repo: cascaded-duplex-systems.md]; GDPO-Listener (2603.25020) [repo: arxiv-sweep-2025-2026.md, abstract only there; not read here].
