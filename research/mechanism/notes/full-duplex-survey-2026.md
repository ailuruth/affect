# Lu et al. 2026: A survey of full-duplex spoken dialogue systems — L0–L3 hierarchy, T×I×R ontology, five-state decision machine

Lu, J., Wang, Y., Luo, J., Chen, Y., Liang, T., Ji, S., Jiang, Z., Yang, X., Zhang, Y., Cheng, X., Wen, C., Pan, C., Wang, H., Ye, C., Wu, J., Jiang, X., Jiang, G. & Zhao, Z. "A Survey of Full-Duplex Spoken Dialogue Systems: Architectural Hierarchy, Interaction Ontology, and Decision State Machine." arXiv:2606.19453v1 (17 Jun 2026), eess.AS. 34 pp. Zhejiang University, Alibaba Qwen, Tencent HunYuan, ByteDance. Project: https://github.com/DuplexLM/DuplexSurvey

**What I read (2026-11-30):** the full arXiv PDF as extracted text: §1–9, Limitations and the reference list. I read Tables 1–7 and the text of Figures 1–5 as extracted; the figures themselves I did not view. I did not open the companion demo site or the GitHub repository.

## Taxonomy
**1. L0–L3 Architectural Hierarchy: where the listen/speak/wait/dual decision is made.**
- **L0, module-level.** An external scheduler (VAD + end-of-turn classifier + dialogue manager) sits outside the LLM. Systems:
  - FireRedChat: a personalised VAD with a "speaker-condition channel", an EoT classifier over streaming ASR (~96% zh / ~95% en), and a dialogue manager; barge-in T90 ≈ 170 ms; first response P50 2.34 s, P95 3.02 s;
  - FlexDuo: adds an IDLE state;
  - X-Talk: a position paper;
  - SoulX-Duplug: a plug-in state predictor on a frozen LLM;
  - Easy Turn: a four-class detector (complete / incomplete / backchannel / wait) with a 1145 h corpus;
  - FastTurn: fuses prosody, pitch, pause and rhythm features with streaming CTC partial transcripts into a turn head.
  The stated structural latency floor is ~500 ms.
- **L1, hidden-state-level.** A sidecar predictor reads the LLM hidden state h_t.
  - MinMo: a Full-Duplex Predictor, a single-layer Transformer with a linear softmax, randomly initialised, giving a binary decision. While silent it decides respond-now vs keep-waiting; while speaking it decides barge-in vs backchannel. Trained on 4000 h of dialogue (3000 real, 1000 simulated) with heuristic auto-labels. Latency ~600 ms in theory, 800 ms in practice.
  - Freeze-Omni: the LLM is frozen; L0/L1 boundary.
  - The Qwen2.5/3.5-Omni Thinker–Talker and Step-Audio R1.1 have the same shape but do not claim full duplex. The survey calls L1 a "structural attractor".
- **L2, token-level.** The decision is encoded in the generated token stream. The survey lists four sub-modes:
  - **multi-stream:** Moshi (Mimi 12.5 Hz × 8 RVQ, RQ-Transformer, Inner Monologue, ~200 ms practical latency), dGSLM, Fun-Audio-Chat;
  - **flatten:** OmniFlatten (four streams flattened, with silent_speech_token), Mini-Omni/Mini-Omni2 (keyword "Stop Omni" interrupt via irq/n-irq tokens);
  - **chunk-alternation:** SyncLLM (160/200/240 ms chunks with [S0]/[S1] sync tokens). The survey calls it "apparent, not substantive" full duplex because it cannot react within a chunk;
  - **channel-fusion:** LSLM (listening channel fused at a middle layer).
  - Also L2: Covo-Audio (THINK while listening, SHIFT to speak, BREAK to stop), DuplexMamba (SSM backbone), SALMONN-omni (codec-free continuous embeddings).
  - GLM-4-Voice is L2-shaped but makes no FD claim.
- **L3, representation-level.** User and assistant share one continuous latent. **No published system.** The three candidates of §9 are:
  1. continuous-latent autoregressive streaming (MAR plus flow matching);
  2. JEPA-style dual-stream latent prediction;
  3. world-model-conditioned dialogue, "the latent would encode the dialogue state … IDLE/LISTEN/SPEAK/WAIT/DUAL … would correspond to latent regions, not external state variables".

**2. T × I × R Interaction Ontology.**
- **T (temporal):** T1 sequential, T2 latched, T3 overlap, T4 concurrent, T5 silence.
- **I (user intent):** I1 information, I2 backchannel, I3 repair, I4 floor-claim, I5 floor-yield, I6 disfluency, I7 third-party.
- **R (system response):** R1 continue, R2 stop, R3 wait, R4 backchannel, R5 ignore, R6 initiate.
- 210 nominal cells. **Six acid-test cells:**
  - standard turn (T1, I1, R6);
  - latched zero-gap (T2, I1, R6);
  - cooperative barge-in (T3, I4, R2), where the system should stop within ~200 ms;
  - backchannel during system speech (T3, I2, R1), "the single most-cited failure mode in user feedback"; the system should continue, "possibly with subtle prosodic accommodation";
  - third-party speech (T3, I7, R5);
  - hesitation with long silence (T5, I6, R3).
- Sustained concurrent speech (T4, I1, R1) is the open frontier cell.
- R4, the *system* producing a backchannel, appears on the axis but is not one of the acid-test cells.

**3. Decision State Machine.**
- Five states, IDLE / LISTEN / SPEAK / WAIT / DUAL, and 11 transitions τ1–τ11, each labelled with a (T, I) trigger and an R action.
- Three families: onset (τ1, τ2), turn-handoff (τ3–τ7), overlap (τ8–τ11).
- A half-duplex system "cannot tell backchannel from interruption" in the formal sense that it implements τ8 as an immediate handoff and does not separate τ9 (yield), τ10 (backchannel → continue) and τ11 (third-party → ignore).
- The authors stress the FSM "is not a controller": it describes observable behaviour, not how any system computes a transition.
- No system stably sustains the DUAL self-loop on T4.

## Benchmarks listed (§8) and what each measures
- **Talking Turns** (Arora et al. 2025, arXiv:2503.01174). A supervised judge trained on Switchboard scores whether per-frame speak/pause/backchannel behaviour matches human distributions. Covers T1, T2 and T3·I4; silent on T3·I2 and T3·I7.
- **Full-Duplex-Bench v1** (Lin et al. 2025a, arXiv:2503.04721). Pause, backchannel, turn-taking and interruption, with automated metrics. Single-turn, English, static.
- **FDB v1.5** (Lin et al., ICASSP 2026). Overlap split into user interruption, user backchannel, talking-to-others and background speech, nearly one-to-one with the T3 row. Its **stop-latency** metric is called the closest public operationalisation of substantive full duplex. Reported finding: systems split into "response-first" (fast, confused by backchannels) and "floor-holding" (stable, slow on barge-in). The survey recommends it as the empirical anchor.
- **FDB v2** (Lin et al. 2025b, arXiv:2510.07838). A multi-turn automated examiner across daily, correction, entity-tracking and safety tasks at fast and slow pace. Partially probes T4.
- **FDB v3** (Lin et al. 2026b, arXiv:2604.04847). Tool use by voice agents under disfluency.
- **FD-Bench** (Peng et al. 2025, arXiv:2507.19040). A separate "Series B": a configurable pipeline and scenario generator for throughput, latency and robustness. The survey warns its numbers are **not comparable** with the FDB series.
- **MTR-Duplex(Bench)** (Zhang et al. 2025b, arXiv:2511.10262). Multi-round content quality: dialogue features, quality, instruction following, safety.
- **Easy Turn test set.** Four-class turn classification.
- **HumDial Challenge 2026.** A dual-channel real-dialogue corpus, a leaderboard and a protocol.
- **Coverage (Table 7).** No benchmark tests T4 as a primary metric. T1 and barge-in are over-served.
- **Not in the list:** no benchmark of paralinguistic, emotional or expressive appropriateness of duplex behaviour, and nothing visual.

## Numbers
The survey reports no new experiments. The figures it quotes from other papers:
- MinMo backchannel accuracy "~70–80%".
- Moshi theoretical latency 160 ms, ~200 ms in practice; pretraining ~7M h, with full-duplex fine-tuning on Fisher.
- MinMo duplex data 4000 h.
- Public Type-C (two-channel) data total ~5k h, dominated by Fisher (~2000 h). Other corpora: Switchboard ~260 h, CallHome ~60 h EN, CANDOR ~850 h (Zoom, 2-channel), MagicData-RAMC 180 h, Easy Turn 1145 h, HumDial Track 2 107 h.
- Synthesis recipes: dual-role TTS; overlap injection (MinMo's inter-turn gap T ~ N(0.6, 0.4²)); backchannel insertion; silent-token augmentation; time-anchor tokens.

## What controls timing and style
- **The central thesis.** Full-duplex behaviour is a "joint product of architectural reach, training-data coverage, and per-moment policy". "Data sets the ceiling of behavior while architecture sets the gain". This is the **data-bottleneck thesis**, bounded to L0–L2.
- **The realization gap.** Architecturally identical systems (Mini-Omni2 vs OmniFlatten) differ in demonstrated backchannel and concurrent-speech behaviour because of training-data cell coverage.
- **Where timing is decided** depends on the layer: an external module (L0), a hidden-state sidecar (L1) or the token stream (L2). Style is not treated as a controlled variable anywhere in the taxonomy.
- **External conditioning mentioned:**
  - FireRedChat's pVAD uses a speaker-condition channel, a speaker embedding, to reject third-party speech. This is perception gating, not expression.
  - PersonaPlex (Roy et al. 2026, arXiv:2602.06053, "voice/role control") and MoshiRAG are named and then **declared out of scope**.
  - FastTurn uses prosodic features of the *user* as input to the turn decision.
  - dGSLM is credited with learning laughter and sighs end-to-end from Fisher.
  - **No cited work conditions a duplex model's timing or expression on an external continuous state** (affect, persona vector, user model). The closest idea is the speculative L3 option (iii), a world-model latent encoding dialogue state, for which no system exists.

## Limits / open problems
**Stated by the authors:**
- T4 sustained concurrent speech is the primary residual gap, in both data and evaluation.
- L3 is empty for three reasons: tokenizer-ecosystem inertia, streaming continuous AR not yet real-time at 200–500 ms, and no agreed formulation.
- Benchmarks are static and pre-recorded.
- Benchmark audio is English, telephone or Zoom, and biased.
- No causal-influence (counterfactual) probe distinguishes substantive from apparent full duplex.
- Public vs industrial data asymmetry.
- Six data directions, the highest-leverage being training objectives such as RL with conversational rewards (dual-axis generative reward, Chen et al. 2026, arXiv:2604.14920).
- The audits rely on self-reported claims.
- The ontology is open to extension, e.g. "an I8 (sustained meta-conversational signal such as long-form laughter)".

**Not addressed, my observation:** paralinguistics, emotion, facial or visual channels, personalisation and controllability are **not** listed as open problems. The only traces are:
- "prosodic accommodation" mentioned once in passing;
- the laughter remark above;
- PersonaPlex excluded from scope;
- vision mentioned only for Mini-Omni2 and the AMI corpus ("multi-channel + video").

**Citation inconsistency noticed:** the text cites "HumDial Track 2 [Wang et al., 2026c]", but the reference entry for Wang et al. 2026c is "HumDial-EIBench: A human-recorded multi-turn emotional intelligence benchmark for audio language models", arXiv:2604.11594. The citation key appears to point to the wrong paper, or the two are conflated; I did not resolve which.

## Sources
- Abstract: https://arxiv.org/abs/2606.19453
- HTML: https://arxiv.org/html/2606.19453
- PDF (read): https://arxiv.org/pdf/2606.19453
- Demo site (not opened): https://duplexlm.github.io/DuplexLM/demo.html
