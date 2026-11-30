# Backchannel, laughter and listener-response prediction (2017–2026): tasks, protocols, and whether anything conditions on a listener state

What I read (2026-12-01), all from arXiv HTML (converted to text) unless stated:
- **In full or nearly in full (method, data, metrics, results):**
  - Ruede et al. 2017 (1706.01340);
  - Ortega et al. 2020 (2304.04478) and Ortega et al. 2023 (2304.04472);
  - Wang et al. 2024, acoustic + LLM fusion (2401.14717);
  - Inoue et al. 2025, multilingual continuous backchannels (2512.14085);
  - Kim et al. 2026, CAMA-BC (2607.22729), main text and Table 6;
  - Züfle et al. 2026, a backchannel head in full-duplex models (2609.29418);
  - Qian & Skantze 2026, context–backchannel contrastive embeddings (2604.16622);
  - Bilalpur et al. 2024, backchannel smiles (2402.08837);
  - Liao et al. 2026, GLARE (2609.40317), main text and Appendices B and D;
  - Inoue, Lala & Kawahara 2022, shared laughter (Frontiers in Robotics and AI 9:933261, read on frontiersin.org; sections 1–5.1).
- **Method and results sections only:**
  - Kato et al. 2025, VAP nodding (2507.23298);
  - Lin et al. 2025, MM-F2F (2505.12654);
  - Mori & Kimura 2023, laughter "language model" (2306.03465), §1–4 only;
  - MultiMediate '22 (2209.09578);
  - CMIS-Net (2510.17855), ablation only;
  - Jain et al. 2021 (2101.01899), the personality analysis and the agent design;
  - ViCo (2112.13548) and ELP (2310.00068), conditioning and user-study passages only;
  - CustomListener (2403.00274) and VividListener (2504.21718), conditioning and annotation passages;
  - F-Actor (2601.11329), backchannel-count metric only;
  - Kong et al. 2025 (2508.00205), introduction only.
- **Abstract only:** Window Likelihood (2610.35581); "Does Listening Matter?" AI clone (2608.19527); TANDE (2607.13357); MFR-Net (2308.16635); DiTaiListener (2504.04010); Amer et al. 2023 (2306.01656); Inoue et al. 2025 laughable contexts (2501.16635); Pan et al. 2026 back-channel scheduling (2611.24086).
- **Not reachable (ACL Anthology, ISCA, ACM, Semantic Scholar and OpenAlex were all blocked or rate-limited), so not read:**
  - Jang et al. 2021, BPM_MT (EMNLP). It is described below only as other papers describe it;
  - Park et al. 2024 ("Improving backchannel prediction with LMs"; venue not checked);
  - Adiba et al. 2021 (venue not checked);
  - Fukunaga et al. 2025, Interspeech;
  - Ishii et al. 2021, IVA.
- **Already in the repo, not re-read today; cited from those notes:**
  - VAP, Yeah-Un-Oh, Prompt-Guided VAP and Hafsati & Loughzali: notes/vap-turn-taking.md;
  - Full-Duplex-Bench: notes/full-duplex-bench.md;
  - Ward & Tsukahara 2000: research/ward-tsukahara-2000-backchannel-low-pitch.md;
  - Learning to Listen: research/ng-2022-learning-to-listen.md;
  - LM-Listener: research/ng-2023-lm-listener.md;
  - DiffListener: research/jung-2025-difflistener.md;
  - REACT: research/react-challenge-baselines.md, song-2025/2026-react*.md and react-followups-reactface-reactdiff-perfrdiff.md;
  - IFRGA: notes/zhang-wang-song-2026-ifrga-intentional-facial-reaction-agent.md.

---

## 1. Timing-only predictors from speaker audio (the classic line)

**Ruede, Müller, Stüker & Waibel 2017/2018, "Yeah, right, uh-huh" (IWSDS).**
- **Task.** Timing only: "we only try to predict the trigger times for any type of BC". Causal: it uses only past context.
- **Inputs.** Speaker-channel power, pitch, FFV and MFCC, 10 ms frames. Optionally word2vec of the last word from the *reference* transcript, i.e. an oracle ASR.
- **Model.** Two LSTM layers (70:35), about 38k weights. 1500 ms of context at stride 2.
  - **Positives:** the 1.5 s before each backchannel onset.
  - **Negatives:** "a few seconds before each BC", giving a balanced training set.
  - **Post-processing:** a causal Gaussian low-pass on the output, then a threshold; trigger at the region start or the first local maximum. Filter σ and threshold are tuned by Bayesian optimisation on validation F1.
- **Data.** Switchboard: 2,000/200/238 conversations. Backchannels are the 150 most common SwDA-labelled backchannel utterances ("yeah", "um-hum", "uh-huh", "right" make up 68%).
- **Results.**
  - Validation F1 0.375 (power, pitch, FFV) and 0.390 with word2vec (dim 30). The abstract states 0.37 and 0.39.
  - Evaluation set, margin [−200, +200] ms: P 0.172, R 0.377, F1 0.237.
  - Margin [−500, +500] ms: F1 0.339.
  - Random baselines at [0, +1000] ms: F1 0.071 (correct count) and 0.127 (8× count).
  - The extraction lost the final model's row at [0, +1000] ms.
- **Listener state:** none.

**Ward & Tsukahara 2000** (repo note) is the rule-based reference: low pitch ≥ 110 ms after ≥ 700 ms of speech, a refractory period, a fixed response latency, scored at ±500 ms. Its ceiling analysis is the one fact everything later reconfirms: 44% of the Japanese rule's misses were places where a backchannel "could naturally have appeared" but the listener chose silence. The authors attribute the remainder to respondent-internal factors.

## 2. Timing + type, with listener-identity embeddings (Ortega et al.)

**Ortega, Li & Vu 2020, "Oh, Jeez! or Uh-huh?" (arXiv 2304.04478, posted 2023; cited as 2020 by later papers).**
- **Task.** Three-way classification at a given time point: No-BC / BC-Continuer / BC-Assessment. Not continuous.
- **Inputs:**
  - the 5 previous speaker words, from manual (MT) or Kaldi-ASR (AT) transcripts, 20.5% test WER;
  - 13 MFCC over the last 1.5 s of the speaker channel;
  - a **listener ID** → 5-d embedding layer → two FFN layers.
- **Model.** Parallel CNNs (lexical, acoustic) concatenated with the listener vector, then softmax.
- **Data.** Switchboard with Ruede's time stamps and splits. About 61k BC and an equal number of No-BC.
  - Class shares: No-BC 50%, Continuer 22.5%, Assessment 27.5%.
  - The 670 unique BC forms were labelled by hand; 68 count as continuers.
  - **519 listener embeddings.** Splits are by conversation and each speaker takes part in about 10 conversations, so test listeners are almost certainly seen in training (my inference; the paper does not discuss it).
- **Results (accuracy, %).**

  | Model | MT | AT |
  |---|---|---|
  | Acoustic | 54.7 | – |
  | Acoustic + listener | 57.1 | – |
  | Lexical | 53.9 | 53.7 |
  | Lexico-acoustic | 56.7 | 56.4 |
  | Lexico-acoustic + listener | 58.9 | 58.6 |

  The model fails on No-BC "almost the half of the time". The authors suggest "a parameter in the model to control the backchanneling rate".

**Ortega, Meyer, Schweitzer & Vu 2023, speaker–listener interaction (arXiv 2304.04472).**
- **Task.** No-BC / "Yeah" / "Uh-huh" from 2 s of speaker MFCC.
- **Conditioning.** 5-d speaker and listener ID embeddings, combined by sum, a bilinear map, or a neural tensor network: SL = Uᵀ tanh(Sᵀ W^{[1:k]} L + V[S; L]) + b.
- **Data:**
  - SwDA: 15.4k Yeah and 24.4k Uh-huh, 520 interlocutors, splits as Ruede;
  - GECO (German): 46 dialogues, 13 speakers.
- **Results (accuracy / F1).**

  | Model | SwDA | GECO |
  |---|---|---|
  | Acoustic only | 56.9 / 0.42 | 49.3 / 0.35 |
  | + S + L | 60.7 / 0.53 | 60.0 / 0.44 |
  | NTN | 61.0 / 0.55 | 64.7 / 0.51 |

- **Listener state:** a *learned but static per-identity lookup*. It is usable only for people seen in training.

**BPM_MT (Jang et al., EMNLP 2021): not read.** As CAMA-BC and Qian & Skantze describe it, it is a text + audio predictor (BERT-family text) with sentiment classification as an auxiliary task. Its four classes, NoBC / Continuer / Understanding / Empathy, were reused by CAMA-BC on Korean counselling data. In CAMA-BC's re-run it scores macro-F1 47.97 on KC-Dialog.

**Park et al. 2024, Adiba et al. 2021 and Fukunaga et al. 2025: not read.**
- Hafsati & Loughzali's related work (vap note) describes Park et al. as using "conversation-pattern features" and Fukunaga et al. as conditioning on age, gender and relationship.
- Qian & Skantze list Fukunaga et al. as "using general speaker and listener information".

## 3. LLM-based predictors and form (what to say, not when)

**Wang et al. 2024 (Amazon; arXiv January 2024), turn-taking and backchannel prediction with acoustic + LLM fusion (arXiv 2401.14717).**
- **Task.** Per word (at the end of a partial utterance): Continuing / Backchannel / Turn-taking.
- **Inputs and models:**
  - HuBERT, frozen and mean-pooled to 256-d;
  - GPT-2 (124M, fully fine-tuned) or RedPajama 3B (LoRA rank 32, about 10M trainable);
  - late fusion by concatenation into a linear layer.
- **Multi-task instruction tuning.** Three binary tasks with natural-language instructions ("Identify if another speaker will backchannel at the end of the sentence"), with an optional 2-sentence history.
- **Data.**
  - Switchboard, 2000/300/138 sessions.
  - Backchannels are the 20 most frequent one- and two-word phrases.
  - Training is downsampled to 71k/56k/86k. **Test is not downsampled:** 123k / 2.3k / 3.2k.
- **Metric.** Per-class AUC and EER on softmax scores.
- **Results.**
  - Backchannel AUC: HuBERT 0.6455; GPT-2 0.7744; RedPajama + HuBERT 0.7862; with instruction tuning 0.8229.
  - Best average AUC 0.8803 (with history).
  - The authors: backchannel benefits from instruction tuning more than from acoustics, while turn-taking shows the reverse.
- **Listener state:** none.

**Qian & Skantze 2026 (ACL), aligning backchannel and context representations via contrastive LLM fine-tuning (arXiv 2604.16622).**
- **Task.** *Form*, not timing: score how suitable a backchannel realisation (lexical form plus prosody) is for a context.
- **Model:**
  - Stage 1: QLoRA fine-tuning of Gemma 3 4B, Llama 3.1 8B, Qwen2.5 7B or Mistral 7B on Fisher transcripts.
  - Stage 2: the context is the LLM's last hidden state (the next-token position) concatenated with WavLM mean-pooled over the speaker's last 1 s, then an MLP. The backchannel is the mean-pooled WavLM of its audio through a linear layer.
  - Symmetric InfoNCE, temperature 0.07. 105,209 context–backchannel pairs (18 forms). 80/10/10 split with **disjoint speakers and dialogues**.
- **Results.**
  - Top-10% retrieval accuracy (random 10): 49.8 with Llama 3.1 8B, text + audio, 5 turns of context.
  - Context-matching task (3 candidates, random 33.3): joint model 72.3 with 5 turns, 62.0 with 1 turn; **humans 47.4** with 1 turn. The authors read this as evidence that one context admits several valid backchannels.
  - Linear probes on the backchannel embedding against rated Energy / Polarity / Surprisal: R² 0.465 / 0.341 / 0.552, against 0.406 / 0.287 / 0.502 for raw WavLM.
  - Perplexity on backchannels falls with longer context. Their conclusion: "backchannel form is highly sensitive to extended conversational context".
- **Listener state:** none. The affective dimensions are *probes read off*, not inputs.

**Zero-shot LLMs as backchannel predictors (from CAMA-BC Table 6, KC-Dialog, macro-F1):**
- GPT-4.1, text only: 26.75;
- Llama 4 Scout, text only: 23.71;
- Gemini-2.5-Flash, audio + text + video: 14.74;
- fine-tuned KoBERT: 47.57.

Off-the-shelf LLMs are far below small fine-tuned models on this task.

## 4. VAP-based continuous predictors (frame-level hazards)

- **Yeah-Un-Oh (Inoue et al. 2025) and Hafsati & Loughzali 2026:** see vap-turn-taking.md.
  - Yeah-Un-Oh: a VAP trunk plus a BC head, timing plus type (continuer or assessment) 500 ms ahead, frame F1 > 30.
  - Hafsati & Loughzali: dyadic BC heads are at chance on meetings; FiLM listener-style conditioning helps seen listeners only (+0.016 AUROC); backchannel rate varies about twice as much across people as turn-onset rate.

**Inoue et al. 2025/2026, multilingual continuous backchannel prediction (IWSDS 2026; arXiv 2512.14085).**
- **Task.** Timing only (continuer and assessment forms merged): will the listener begin a backchannel **0.5 s in the future**, per frame.
- **Model.** Stereo VAP:
  - frozen CPC (Libri-light 60k h);
  - 1 self-attention layer per speaker, then 3 cross-attention layers, d = 256, 4 heads;
  - four heads: VAD, VAP (256 joint states over bins 0–200, 200–600, 600–1200 and 1200–2000 ms), backchannel detection (now), backchannel prediction (+0.5 s).
  - Loss: L = 1.0·L_VAD + 1.0·L_VAP + 5.0·L_BD + 5.0·L_BP.
- **Data.** About 300 h of first-encounter Zoom dyads (about 100 h each of Japanese, English and Chinese).
  - Backchannels come from Whisper ASR plus native-speaker-verified surface-form lists.
  - In each 20-s segment the participant who backchannels more is labelled the "listener".
  - 80/10/10 random dialogue split.
- **Human facts (Tables 1–2, Fig. 1):**

  | | Japanese | English | Chinese |
  |---|---|---|---|
  | Backchannel share of utterances | 34.4% | 28.4% | 27.5% |
  | Backchannel share of time | 16.5% | 11.2% | 8.5% |
  | Share produced during the other's utterance | 69.4% | 60.9% | 47.4% |
  | Peak post-utterance silence before a backchannel | 0.2–0.3 s | ~0.5 s | ~0.5 s |
  | Mean post-utterance silence | – | ~0.6 s | ~0.9 s |

- **Results.**
  - Frame-level (100 ms) F1 at threshold 0.5, multilingual model: JA 33.69, EN 23.96, ZH 22.65.
  - Monolingual: 33.27 / 22.85 / 21.37.
  - Zero-shot cross-language transfer collapses, e.g. Japanese-trained on English 15.41.
  - Removing L_VAP costs 1–3 points in the multilingual model.
  - Perturbations: cepstral liftering (removing phonetic content) costs 12–25 points; pause removal costs about 6 points for English and Chinese.
  - Context: 1 s instead of 20 s costs 7 points for Chinese and 1.5 for Japanese.
  - The authors claim CPU-only real-time inference (no numbers in what I read).
- **Listener state:** none (no language ID either).

**Kato, Inoue, Lala, Ochi et al. 2025, real-time nodding types (arXiv 2507.23298).** Non-verbal, but the same machinery.
- **Task.** Per frame, nod timing, and type (short / long / long-with-upswing), 500 ms ahead.
- **Model and training.** A VAP trunk plus a nod head. Optional multi-task verbal-backchannel head; VAP pre-training on 203 WoZ dialogues.
- **Data.** Listener gestures re-performed by the ERICA operator on 90 attentive-listening dialogues (72/9/9).
- **Results.**
  - Frame F1: 55.93 (multi-task + pre-training) against 48.61 for a monaural speaker-only model and 37.20 for always-nod.
  - Multi-task and pre-training gains were not significant (bootstrap p = .074 to .483).
  - Crowd study (45 workers, 7-point scale): independent backchannel and nod prediction beats "nod whenever a backchannel".
- Integrated into an AI clone with verbal backchannels (2608.19527, abstract only): perceived attentiveness, "talking with the real person" and co-presence all improved (N = 35, within-subjects).

## 5. Multimodal (video) backchannel predictors

**Lin et al. 2025, MM-F2F (arXiv 2505.12654).**
- **Task.** Word-level KEEP / TURN / BACKCHANNEL.
- **Inputs.** The speaker's GPT-2 text (last-token state), HuBERT audio and VideoMAE on the **speaker's face crop** (last 16 frames).
- **Model.** Gated fusion with random modality dropout.
- **Data.** 210 h of in-the-wild face-to-face video, auto-annotated: 1.5M words, about 20M frames.
- **Results (accuracy, per-class F1).**
  - Tri-modal: accuracy 0.823; F1 Keep 0.806, Turn 0.811, **BC 0.906**.
  - Video only: BC F1 0.513. Text + audio: 0.894.
  - Their re-implementation of Wang et al. 2024 on this data: BC F1 0.680.
- **Caveat.** I did not see the test-set class balance, so the F1 values are not comparable to the frame-level F1 values in §4.

**Kim, Moon, Sung & Park 2026, CAMA-BC (arXiv 2607.22729).**
- **Task.** Four-class, at backchannel onsets and at balanced NoBC points: NoBC / Continuer / Understanding / Empathy.
- **Inputs.** The preceding 1.5 s of audio (HuBERT), 5 words (KoBERT) and 12 uniformly sampled video frames (VideoMAE). The other speaker's utterances are masked.
- **Model.** Cross-attention "Multi-Layer Multimodal Alignment" (audio as anchor, shared weights across layers).
  - Stage 1: an unsupervised contrastive alignment stage on whole dialogues (MMA-CA).
  - Stage 2: cross-entropy plus 0.1 × alignment loss.
- **Data:**
  - KC-Dialog: Korean counsellor–client video, 69,420 labelled samples;
  - BACKSpeech: Korean media, 9,814;
  - Switchboard with *generated* video (Appendix C, not read).
  - **"We do not enforce a speaker-disjoint split."**
- **Results (macro-F1, 3 seeds).**
  - KC-Dialog: CAMA-BC 58.53; BPM-V (BPM_MT plus VideoMAE) 53.77; BPM_MT 47.97; Ortega 44.23. Empathy class 21.49.
  - BACKSpeech: 39.20.
- **Listener state:** none.

**MultiMediate '22 (Müller et al., arXiv 2209.09578), plus follow-ups.**
- **Two tasks, on 4-person group discussions** (MPIIGroupInteraction):
  - (a) backchannel *detection* in a 10-s window, balanced, scored by accuracy;
  - (b) **agreement estimation**: the continuous level of agreement a backchannel expresses, rated on [−1, 1] in steps of 0.1, averaged over annotators (leave-one-out Spearman ρ = 0.62), scored by MSE.
- **Data.** 7,234 backchannels.
- **Baselines** (OpenFace AUs, head pose, gaze, body pose, voice → SVM):
  - detection test accuracy 0.596;
  - agreement test MSE 0.061 against a trivial 0.066. Only head-pose or gaze feature sets beat trivial.
- **Follow-ups:**
  - Amer et al. 2023 (abstract): 66.4% accuracy, MSE 0.0604.
  - CMIS-Net 2025: validation MSE 0.05796. It subtracts a **person-specific neutral baseline** learned from other clips of the same individual.
- This is the one place where a *continuous* listener quantity is a target. It is a perceived, annotated label, and it is recognised, not generated.

## 6. Backchannels inside full-duplex speech models

**Züfle, Polák, Eskimez, Niehues, Bell & Klejch 2026, controlling backchannels in streamable full-duplex models (arXiv 2609.29418).**
- **Mechanism.**
  - A 2-layer MLP head on the backbone's temporal-transformer hidden state h_t gives p_t = P(a backchannel onset at t + 1).
  - Focal loss (α = 0.9, γ = 2), computed only on frames where the partner speaks and the agent is silent. Onsets are about 1% of frames.
  - At inference, if p_t ≥ τ, a `[BC]` token is force-decoded into the text stream, and the model then generates the form ("yeah", "uh-huh"). The loss on `[BC]` is masked, so the backbone never initiates a backchannel itself.
- **Models.**
  - PersonaPlex 7B (LoRA; about 10 h on one H100).
  - F-Actor 1B, made streamable with the Mimi codec and a CSM-1B depth transformer.
  - Trained on Fisher (about 2,000 h), with backchannels augmented into the data.
- **Evaluation.**
  - (i) A probe per layer for onset at the exact frame (F1; ±2 frames also reported), on TurnBench: 12 conversations, 574 backchannels, leave-one-conversation-out.
  - (ii) Full-Duplex-Bench v1 backchannel TOR / Freq / JSD. PersonaPlex goes from JSD 0.841 and Freq 0.046 to 0.778 / 0.088 (τ matched to the human rate) and 0.672 / 0.259 (τ max).
  - (iii) Human ratings, 1–5 for "appropriate backchanneling": 35 samples × 3 versions, 12 raters (4 per sample). Human 4.34, model 4.37, **random re-insertion 3.77**. Model vs human p = 0.47; Krippendorff's α = 0.42.
- **Form.** The models roughly double the human share of "yeah".
- **Listener state:** only the scalar threshold τ, a global rate knob.

**F-Actor (Züfle et al., ACL Findings 2026; 2601.11329).** A full-duplex model whose system prompt states backchannel and interruption *counts*. It is scored by Pearson r between prompted and generated counts (value not extracted). The control is text.

**Window Likelihood (2610.35581, abstract).** Concerns discriminating the *user's* backchannel from the user's interruption in full-duplex models. GRPO post-training mainly shifts how readily the model stops rather than improving discrimination. Computing the probability of stopping within the window exactly, instead of estimating it from sampled rollouts, lowers both error rates on HumDial-FDBench.

## 7. Laughter: shared laughter timing and laugh form

**Inoue, Lala & Kawahara 2022, "Can a robot laugh with you?" (Frontiers in Robotics and AI).**
- **Task.** Three cascaded per-IPU decisions, not continuous:
  - (1) does the user's IPU end with a laugh;
  - (2) should the system answer with a laugh ("shared laughter": a system laugh within **2 s** of the end of the user's laugh);
  - (3) mirthful or social laugh.
- **Data.** 82 Japanese speed-dating sessions with the tele-operated android ERICA.
  - 2,453 user laugh IPUs (8.2% of 29,896).
  - After filtering, 1,657 initial laughs, of which **268 were shared (16.2%)**.
  - Response types: 186 social, 82 mirthful (5 annotators, Fleiss κ = 0.404).
- **Models and results (10-fold CV).**
  - (1) BiGRU on 40-d log-mel: F1 82.6.
  - (2) Logistic regression on the initial laugh's acoustic and prosodic statistics: F1 30.3 (P 21.2, R 53.4) against random 16.2. Linguistic features (BoW, BERT) did not help.
  - (3) Logistic regression on prosody: macro-F1 70.2.
- **Subjective test.** Crowd listeners rated recorded dialogues. The full system was perceived as more empathic than no laugh or "always a social laugh"; I did not extract the numbers.
- **Listener state:** none. The response is driven only by the partner's laugh features.

**Mori & Kimura 2023, a generative framework for conversational laughter (arXiv 2306.03465).**
- **Form, not timing.** A laughter "phones generator" (a language model over calls and inhalations) and a sound synthesizer, both conditioned on **speaker ID and two continuous emotion dimensions (pleasantness, arousal)**.
- The emotion values are perceived emotion, rated by two annotators on 1–7 scales, per laugh, on Japanese game voice-chat data (OGVC).
- **Laugh length** follows a Poisson GLM: log λ = b + 0.527·x_ple + 0.750·x_ple·x_aro, where b is a per-speaker baseline (1.433 and 0.936). The stopping hazard is P_end(n) = f(n; λ) / (1 − F(n−1; λ)).
- **Morphology facts:**
  - unvoiced calls are 55.4% of single-call bouts against 18.7% of multi-call bouts;
  - the share of episodes with voiced inhalation ranges from under 1% to 27% across speakers.
- Listening test: conditioning both stages on the dimensions gave the best control of perceived emotion.

**Inoue et al. 2025, "Why do we laugh?" (2501.16635, abstract).** Laughable contexts annotated in Japanese text dialogue; GPT-4o reaches F1 43.14% on the majority label.

**Laughing as a listener facial reaction:** GLARE (§8) has a "laughing" class: 8,320 events overall, 5,923 of them in Seamless.

## 8. Listener facial-response generation

**Liao et al. 2026, GLARE (arXiv 2609.40317).** Built partly on **Seamless Interaction**.
- **Data.**
  - 107,149 speaker-audio / listener-video pairs (about 147 h) from RealTalk and Seamless.
  - 64,557 listener reaction events in six classes: nodding, head shaking, smiling, laughing, frowning, surprised. **Seamless contributes 46,130:** 7,197 / 9,202 / 10,963 / 5,923 / 7,241 / 5,604.
  - Events come from a **hand-designed detector**: landmark dynamics, AU responses (e.g. AU04 for frowning) and emotion predictions, with class thresholds and temporal rules, plus manual verification of detections.
- **Model.**
  - A flow-matching DiT over LIA motion latents.
  - Conditioning: Wav2Vec2 speaker audio, a speech-emotion latent, the listener's previous motion latents, and a frame-level "prosody intensity" scalar derived from Qwen2-Audio-7B timestamps.
  - Plus a **temporal reaction loss**: six 32-d class subspaces → sigmoid → Smooth-L1 against the detector's frame scores (λ_react = 0.05).
  - Trained on 4 × L40S, 9:1 split. I did not see whether the split is by speaker.
- **Seamless test (vs DyStream / L2L):**

  | Metric | GLARE | DyStream | L2L |
  |---|---|---|---|
  | R-F1 | 0.460 | 0.414 | 0.409 |
  | R-tIoU | 0.582 | 0.553 | 0.554 |
  | R-ATD | 102.1 | 110.8 | 112.9 |
  | R-FID | 28.86 | 30.77 | 35.70 |

  - RealTalk: R-F1 0.594, R-tIoU 0.704.
  - Prosody conditioning raises R-F1 for every class, most for laughing (+29.3%), but worsens R-ATD.
- **Human evaluation.** Of GLARE's own outputs only, 165 events; human agreement rates of 0.899 / 0.894 / 0.935 for naturalness / contextual appropriateness / timing. Laughing has the lowest appropriateness (0.836).
- **Listener state:** none, beyond the listener's own previous motion.

**Bilalpur, Inan, Zeinali, Cohn & Alikhani 2024, context-sensitive backchannel smiles (arXiv 2402.08837).**
- **Data.** 191 backchannel smiles hand-annotated in 48 RealTalk dyads; 157 kept; 142 used for generation, plus an equal number of non-smile instances.
- **Analysis.**
  - A GLM for smile intensity: R² 0.243. Significant predictors are speaker sex, speaker negations, the listener's comparison words and the listener's mean pitch.
  - Duration differs by listener sex × relationship (ANOVA p = .0017).
- **Model.**
  - A GRU encoder over VGGish of the **speaker's current turn**.
  - The encoder's hidden state is **initialised from the mean of the listener's own last turn**.
  - The final state is concatenated with a "conditioning vector" of the significant predictors, which decodes 1 s of landmark displacements.
- **Results (10 repeats).**
  - APE 9.552 → 9.346 with the listener's turn → 9.279 with the listener's turn and the conditioning vector.
  - PCK 0.219 → 0.223.
  - Speaker + conditioning vector without the listener's turn: no gain.
- **Listener state.** The listener's *own recent behaviour* sets the initial state; the static conditioning vector is hand-selected.

**ViCo (Zhou et al. 2022, arXiv 2112.13548).**
- 483 clips, 76 listeners. Each clip is labelled with one of three **attitudes** (positive / neutral / negative), with sub-attitudes such as agree and interested. The attitude is assumed constant over the clip; the authors list this as a limitation.
- The baseline conditions on the attitude label and has 248K parameters.
- User study: raters identify the requested attitude from generated clips.

**ELP (Song et al. 2023, arXiv 2310.00068).** A one-hot emotion vector e ∈ ℝ^N selects and expands a discrete motion-codeword space ("Transformed Space"), giving attitude-controllable generation.

**MFR-Net (2308.16635, abstract).** Claims "attitude and viewpoint expression"; the mechanism was not read.

**CustomListener (Liu et al. 2024; 2403.00274).**
- User-set listener attributes (identity, personality, relationship, attitude) plus the speaker's speech go to **GPT**, which writes a text "portrait prior".
- RoBERTa encodes it into a static token, which is made dynamic with the speaker's audio and motion and fed to a diffusion generator.
- The training text was produced from detected AUs, emotion labels and Hopenet head motions, in TalkCLIP format.

**VividListener (Li et al. 2025; 2504.21718).**
- Conditions on VLM-written text descriptions of the listener's expressions plus **Emotional Intensity Tags** derived from an external valence/arousal estimator.
- ListenerX dataset: 1.4M frames, FLAME.
- The control is continuous, but it is an *external affect estimator's output* used as a label.

**Learning to Listen, LM-Listener and DiffListener (repo notes).**
- One model per listener (Trevor, Conan, …). Identity enters by training separate models.
- Metrics: L2, FD, P-FD, variation, diversity, PCC, TLCC; LM-Listener adds L2-affect from EMOCA valence.

**REACT 2025/2026 and PerFRDiff (repo notes).**
- The REACT 2026 personalised tasks condition on the target listener's **historical facial behaviour (LHFB)** and/or **Big-Five scores**. PerFRDiff personalises by weight editing from the listener's past behaviour.
- The organisers' own finding: personalised variants are not better on appropriateness, and copying the speaker (B_Mime) still ties them on FRCorr.

**IFRGA (repo note).** The listener's state is an LLM-written thought plus lexicon VAD. It is the 2026 design that this project's constraints exclude.

**Kong et al. 2025 (2508.00205, introduction).** Represents an individual's "internal cognition" as **a set of network weights**, inferred in one forward pass from a short clip, that make a generic facial-reaction generator reproduce *that person's* reactions. The weights are then read for real-personality recognition, not used to drive generation. It is the only learned, label-free, person-level latent I found.

**Jain et al. 2021, semi-supervised listener backchannels (Hindi Vyaktitv; 2101.01899).**
- Visual and verbal backchannels annotated: nod, head-shake, mouth, eyebrow, short utterance (Fleiss κ = 0.86 for presence).
- **Extraversion** shifts modality: P(multimodal) is 0.51 for extroverts against 0.35 for introverts.
- The agent ("Arjun"/"Karan") uses these probabilities by inverse-transform sampling. The personality is a hand-set label; the probabilities are estimated from the data.

---

## Evaluation protocols in use (exact)

**Event-matching timing metrics (verbal backchannels).**
- **Ruede 2017.**
  - A prediction is correct if it falls within a margin of a true backchannel onset. Main margin [0, +1000] ms; others reported: [−200, 200], [−100, 500], [−500, 500].
  - Scored only on "monologuing segments": ≥ 5 s in which one person talks and the other only backchannels.
  - Baseline: a random predictor given the true backchannel count (and 8× the count).
- **Ward & Tsukahara 2000.** ±500 ms of the observed onset; coverage (recall) and accuracy (precision) against a random rule.

**Frame-level hazards.**
- **Inoue et al. 2025 and Yeah-Un-Oh.**
  - Labels are backchannel onsets shifted 0.5 s earlier.
  - F1 on 100 ms frames at a fixed threshold of 0.5, on 20-s segments in which the "listener" is the participant with more backchannels.
- **Kato 2025, nodding.** Frame P/R/F1, labels shifted 500 ms earlier, bootstrap (1,000) one-tailed tests.
- **Hafsati & Loughzali 2026.** AUROC and AUPRC on listener-silent frames, horizon 1 s.
- **Züfle 2026.** Exact-frame onset F1 of a per-layer probe (and ±2 frames = ±0.16 s), plus predicted rate against the human rate; leave-one-conversation-out on TurnBench.

**Classification at sampled points (not streaming).**
- **Ortega 2020/2023.** Accuracy (and F1) at backchannel onsets against No-BC points sampled "a few seconds before each BC", balanced 50/50.
- **CAMA-BC.** Macro-F1 over NoBC, Continuer, Understanding and Empathy; NoBC and BC equal; split 8 : 0.5 : 1.5; not speaker-disjoint; 3 seeds.
- **Wang 2024.** Per-class AUC and EER on all word positions of the test sessions (unbalanced: 2.3k backchannels among 128.5k samples).
- **MM-F2F.** Accuracy and per-class F1 for Keep, Turn and BC at word level.

**Full-duplex system level.**
- **Full-Duplex-Bench v1 backchannel block** (full-duplex-bench.md):
  - TOR ↓;
  - Freq = backchannel events per second;
  - JSD between the model's one-hot backchannel events and the human backchannel distribution on 200 ms windows, computed only when there is no takeover (uniform if silent).
  - Lexical backchannels only: laughs are invisible.
- **F-Actor.** Pearson r between prompted and generated backchannel counts.
- **Human appropriateness.** 1–5 ratings against human and random-insertion versions (Züfle); 7-point crowd ratings of human-likeness, naturalness, attentiveness and facilitation (Kato).

**Form and pragmatics.** Qian & Skantze 2026:
- top-k% retrieval accuracy (random = k%);
- triadic similarity agreement with ≥ 80%-consensus human choices;
- 3-way context-matching accuracy against humans;
- ridge-probe R² for rated Energy, Polarity and Surprisal.

**Laughter.**
- Inoue 2022:
  - IPU-level P/R/F1 for laugh detection;
  - shared-laugh P/R/F1 (random = the 16.2% base rate, 2-s response window);
  - mirthful/social macro-F1, all 10-fold CV;
  - crowd ratings of empathy, naturalness, human-likeness and understanding.
- Mori & Kimura: a listening test on perceived emotion.

**Agreement.** MultiMediate '22: detection accuracy on balanced 10-s windows; agreement MSE against the annotator mean on [−1, 1]; trivial baseline = the training mean.

**Listener face.**
- **GLARE (event-level), from the detector's events on generated and real video:**
  - A match requires the same class and tIoU ≥ 0.5, one-to-one, picking the highest tIoU per ground-truth event.
  - R-F1 over matches.
  - R-tIoU = mean tIoU over matches.
  - R-ATD = mean over matches of φ(δ_s) + φ(δ_e) + φ(δ_Δt), where the δ are start, end and duration deviations normalised by the ground-truth duration, φ(δ) = α|δ| if δ < 0 and β|δ| otherwise, with α = 2 and β = 0.5, so early, short or truncated reactions cost 4× more.
  - R-FID = FID on frames inside reaction intervals only.
  - Also reported: FID, FVD-16, PSNR, SSIM, LPIPS, variation, residual PCC, DI-Sync.
  - Human agreement rates per event.
- **Learning to Listen / LM-Listener / DiffListener:** L2, FD, P-FD on concatenated listener–speaker motion, variation, diversity / SI, PCC of smile and nod, TLCC lag; LM-Listener adds L2-affect (repo notes).
- **REACT:** FRCorr, FRDist, FRDiv, FRVar, FRDvs, FRRea, FRSyn (repo note). FRCorr and FRDist need an appropriate-neighbour matrix that Seamless lacks.
- **Bilalpur 2024:** APE = mean landmark L2; PCK_σ for σ = 0.1 and 0.2.

**Things the protocols share:**
1. Almost all are single-reference, and the papers themselves note backchannels are multi-valid: Qian & Skantze's humans pick the real backchannel 47.4% of the time, and GLARE calls its metrics "reference-consistency".
2. Splits are rarely person-disjoint (CAMA-BC explicitly not; Ortega implicitly not). Qian & Skantze is the exception.
3. Absolute scores are low and depend on base rates: frame F1 of 0.2–0.35; shared-laugh F1 of 0.30.
4. Random timing is judged only moderately worse by third parties: 3.77 against 4.34 (Züfle). This echoes Ward & Tsukahara's finding that random backchannels sound odd to judges, while the people talking to the system were not obviously affected.

---

## Conditioning on listener state: what exists, label vs learned

| Work | What conditions listener behaviour | Form | Label or learned | Time-varying? |
|---|---|---|---|---|
| Ortega 2020/2023 | listener ID (and speaker ID), 5-d embeddings; sum, bilinear or NTN interaction | lookup table | learned per identity; seen people only | static |
| Hafsati & Loughzali 2026 | 64-d "amortized listener style" z, FiLM before the heads | vector | learned; +0.016 AUROC seen, +0.005 unseen | static |
| Prompt-Guided VAP 2025 | LLM-written text prompt → sentence embedding | vector | label (synthetic text) | static per 20 s |
| Fukunaga 2025 (not read) | age, gender, relationship | categorical | label | static |
| F-Actor 2026 | system prompt with backchannel counts | text | label | static |
| Züfle 2026 | threshold τ on p_t | scalar | hand-set knob | static |
| Jain 2021 | extraversion → P(multimodal) | probability | label + data frequencies | static |
| Bilalpur 2024 | listener's own last turn initialises the GRU; hand-picked predictor vector | vector | the initial state is learned from behaviour; the vector is selected by a GLM | per turn |
| ViCo 2022 / ELP 2023 / MFR-Net | attitude or emotion class | one-hot | label | static per clip |
| CustomListener 2024 | GPT text from user-set personality, relationship, attitude | text embedding | label (LLM-written) | static, made dynamic by speaker cues |
| VividListener 2025 | text + valence/arousal "intensity tags" from an affect estimator | continuous + text | label (external estimator) | per segment |
| Mori & Kimura 2023 (laugh form) | pleasantness, arousal (rated) + speaker ID | 2 continuous dimensions | label (human ratings) | per laugh |
| L2L, LM-Listener, DiffListener | one model per listener | weights | learned, by separate training | static |
| REACT 2026 / PerFRDiff | listener's historical facial behaviour and/or Big-Five | behaviour clip / 5 scores | behaviour (learned encoding) / label | static per listener |
| Kong 2025 | person-specific weights inferred from a short clip | weights | learned, label-free; used for recognition only | static |
| CMIS-Net 2025 | person-specific neutral baseline subtracted | vector | learned from the same person's other clips; recognition | static |
| GLARE 2026 | listener's own previous motion latents (plus speaker emotion and prosody) | latent | learned, but this is history, not state | per window |
| IFRGA 2026 | LLM "thought" text + lexicon VAD | text + 3 values | LLM + lexicon (label-like) | per 4 s |
| Inoue 2022 shared laughter; Wang 2024; Inoue 2025 multilingual; CAMA-BC; MM-F2F; Qian & Skantze; Kato 2025 | none | – | – | – |

**What exists.** Three kinds of conditioning:
1. **Static identity or trait** codes: IDs, Big-Five, attitude classes, text personas. They are labels or per-identity lookups, and the one test on unseen people (Hafsati) shows they do not transfer.
2. **Continuous affect values used as labels**: rated pleasantness/arousal for laughs; estimator valence/arousal tags for faces. These are named dimensions supplied from outside.
3. **The listener's own recent behaviour** as a running input: Bilalpur's listener-turn initial state; GLARE's previous listener motion; REACT's listener history. This is the closest thing to a state, but it is the observed past output, not a latent.

**What I did not find.** Any backchannel, laugh or listener-face model in which a **time-varying latent state of the listener, learned without emotion or attitude labels**, sets *both* when the agent responds and in what form. Specifically, none of these exist:
- a VAP-style hazard modulated by such a state;
- a laugh-onset policy conditioned on one;
- a face generator whose per-channel strengths come from one.

Kong 2025 (weights as an implicit person-level latent) and Hafsati's amortised style vector are the only label-free latents, and both are static per person.

**Bearing on this project (reader's notes, not claims of the papers).**
- **Timing is mostly a hazard read off partner audio, and the rest is "listener choice".**
  - Ward & Tsukahara attribute much of the miss rate to optional silences: 44% of misses were points where a backchannel could naturally have gone.
  - Hafsati: the backchannel rate varies about twice as much across people as turn-onset rate.
  - Inoue 2022: only 16% of partner laughs are answered.
  - The state's natural point of entry is therefore the *uptake* of a partner-cued opportunity, and the choice of form, not the cue detector. A VAP or Züfle-style per-frame hazard p_t is the published, cheap read-out to modulate. The thresholded force-decode design shows that rate and placement can be separated.
- **Form needs context beyond the last second.** Qian & Skantze's learned context→form space, probe-aligned with Energy, Polarity and Surprisal, is the strongest published account. It is learned contrastively from real pairs, without form labels, which fits the no-labels rule for training. The probe dimensions would be for evaluation only.
- **Seamless already has a published listener-reaction protocol.** GLARE's event-level R-F1, R-tIoU and R-ATD were defined and run on Seamless, with 46k events across the six classes. Of those classes, smiling, laughing, frowning and surprised are facial; nodding and head shaking are not.
  - Its event detector is hand-ruled. Using it only to *score* would not put rules into the engine, but its thresholds should be reported as an evaluation instrument.
  - The verbal-backchannel side can be scored on Seamless transcripts and VAD with the surface-form-list convention of Inoue 2025 and Wang 2024, frame F1 at +0.5 s, and FDB-style JSD.
- **Laughs need their own base rate and window:** a 2-s response window, a 16% shared rate, and social laughs outnumbering mirthful ones 186 to 82 in Japanese speed dating. Laugh *length* in Mori & Kimura scales log-linearly with pleasantness × arousal. That is a published, falsifiable shape a learned state could be checked against without being trained on it.
- **Evaluation must be distributional and per person.** The protocols are single-reference, often not person-disjoint, and random placement scores 3.77 of 5. Rates, latency distributions and JSD per listener carry more evidence than F1 against one reference. M5's sealed human backchannel-share ranges (problem file) fit this.

## Sources

- Ruede, Müller, Stüker, Waibel. Yeah, Right, Uh-Huh: A Deep Learning Backchannel Predictor. IWSDS 2018. https://arxiv.org/abs/1706.01340 (HTML read)
- Ortega, Li, Vu. Oh, Jeez! or Uh-huh? A Listener-aware Backchannel Predictor on ASR Transcriptions. https://arxiv.org/abs/2304.04478 (HTML read)
- Ortega, Meyer, Schweitzer, Vu. Modeling Speaker-Listener Interaction for Backchannel Prediction. https://arxiv.org/abs/2304.04472 (HTML read)
- Wang, Chen, Khare, Raju, Dheram, He, Wu, Stolcke, Ravichandran. Turn-taking and Backchannel Prediction with Acoustic and Large Language Model Fusion. https://arxiv.org/abs/2401.14717 (HTML read)
- Inoue, Elmers, Fu, Pang, Mori, Lala, Ochi, Kawahara. Multilingual and Continuous Backchannel Prediction: A Cross-lingual Study. IWSDS 2026. https://arxiv.org/abs/2512.14085 (HTML read)
- Kato, Inoue, Lala, Ochi, et al. Real-time Generation of Various Types of Nodding for Avatar Attentive Listening System. https://arxiv.org/abs/2507.23298 (HTML, method and results)
- Inoue, Kato, Kawahara, Kasahara. Does Listening Matter? Backchanneling and Nodding in AI Clone. https://arxiv.org/abs/2608.19527 (abstract)
- Lin, Zheng, Zeng, Shi, et al. Predicting Turn-Taking and Backchannel in Human-Machine Conversations Using Linguistic, Acoustic, and Visual Signals (MM-F2F). https://arxiv.org/abs/2505.12654 (HTML, method and results)
- Kim, Moon, Sung, Park. Open Your Model's Eyes: Video and Context-Aware Multimodal Backchannel Prediction (CAMA-BC). https://arxiv.org/abs/2607.22729 (HTML, main text)
- Müller, Dietz, Schiller, Thomas, et al. MultiMediate '22: Backchannel Detection and Agreement Estimation in Group Interactions. https://arxiv.org/abs/2209.09578 (HTML, tasks and baselines)
- Amer, Bhuvaneshwara, Addluri, Shaik, et al. Backchannel Detection and Agreement Estimation from Video with Transformer Networks. https://arxiv.org/abs/2306.01656 (abstract)
- Huang, Wang, Fu, Ngai, et al. CMIS-Net: A Cascaded Multi-Scale Individual Standardization Network for Backchannel Agreement Estimation. https://arxiv.org/abs/2510.17855 (HTML, method and ablation)
- Züfle, Polák, Eskimez, Niehues, Bell, Klejch. Controlling Backchannels in Streamable Full-duplex Models. https://arxiv.org/abs/2609.29418 (HTML read)
- Züfle, Klejch, Sanders, Niehues, et al. F-Actor: Controllable Conversational Behaviour in Full-Duplex Models. ACL Findings 2026. https://arxiv.org/abs/2601.11329 (metric section only)
- Hu, Zhang, Peng, Luo, et al. Integrate the Reward, Don't Sample It: Window Likelihood for Interruptions and Backchannels in Full-Duplex Speech Models. https://arxiv.org/abs/2610.35581 (abstract)
- Qian, Skantze. Aligning Backchannel and Dialogue Context Representations via Contrastive LLM Fine-Tuning. ACL 2026. https://arxiv.org/abs/2604.16622 (HTML read)
- Qian, Skantze. Joint Learning of Context and Feedback Embeddings in Spoken Dialogue. https://arxiv.org/abs/2406.07291 (abstract only; superseded by the 2026 paper)
- Inoue, Lala, Kawahara. Can a robot laugh with you?: Shared laughter generation for empathetic spoken dialogue. Front. Robot. AI 9:933261 (2022). https://doi.org/10.3389/frobt.2022.933261 (frontiersin.org full text, §1–5.1)
- Mori, Kimura. A generative framework for conversational laughter: Its 'language model' and laughter sound synthesis. https://arxiv.org/abs/2306.03465 (HTML, §1–4)
- Inoue, Elmers, Lala, Kawahara. Why Do We Laugh? Annotation and Taxonomy Generation for Laughable Contexts in Spontaneous Text Conversation. https://arxiv.org/abs/2501.16635 (abstract)
- Liao, Suh, Ouyang, Lee, Tsai, Yin. GLARE: Generating Listening Heads with Appropriate Reactions. https://arxiv.org/abs/2609.40317 (HTML read, with Appendices B and D)
- Bilalpur, Inan, Zeinali, Cohn, Alikhani. Learning to Generate Context-Sensitive Backchannel Smiles for Embodied AI Agents with Applications in Mental Health Dialogues. ML4CMH @ AAAI 2024. https://arxiv.org/abs/2402.08837 (HTML read)
- Zhou, Bai, Zhang, Yao, et al. Responsive Listening Head Generation: A Benchmark Dataset and Baseline (ViCo). ECCV 2022. https://arxiv.org/abs/2112.13548 (conditioning and user study only)
- Song, Yin, Jin, Dong, et al. Emotional Listener Portrait: Neural Listener Head Generation with Emotion. https://arxiv.org/abs/2310.00068 (conditioning only)
- Liu, Wang, Fu, Chai, et al. MFR-Net: Multi-faceted Responsive Listening Head Generation via Denoising Diffusion Model. https://arxiv.org/abs/2308.16635 (abstract)
- Liu, Guo, Zhen, Li, et al. CustomListener: Text-guided Responsive Interaction for User-friendly Listening Head Generation. https://arxiv.org/abs/2403.00274 (conditioning and annotation only)
- Li, Qi, Yang, Weile, et al. VividListener: Expressive and Controllable Listener Dynamics Modeling for Multi-Modal Responsive Interaction. https://arxiv.org/abs/2504.21718 (conditioning and annotation only)
- Siniukov, Chang, Tran, Gong, et al. DiTaiListener: Controllable High Fidelity Listener Video Generation with Diffusion. https://arxiv.org/abs/2504.04010 (abstract)
- Kong, Zhu, Sun, Guo, et al. Learning Personalised Human Internal Cognition from External Expressive Behaviours for Real Personality Recognition. https://arxiv.org/abs/2508.00205 (introduction)
- Jain, Leekha, Shah, Shukla. Exploring Semi-Supervised Learning for Predicting Listener Backchannels. https://arxiv.org/abs/2101.01899 (dataset, personality analysis, agent)
- Gedeus, Good, Wagener, Taylor. TANDE: Disentangling Verbal and Nonverbal Backchannels in Emotional AI-Avatar Conversations with Young Adults. https://arxiv.org/abs/2607.13357 (abstract)
- Pan, Landreth, Singh. Constructing Dynamic Conversations with Neural Back-channel Generation and Voice-line Scheduling. https://arxiv.org/abs/2611.24086 (abstract)
- Not read (unreachable hosts): Jang et al. 2021, BPM_MT (EMNLP 2021); Park et al. 2024; Adiba et al. 2021; Fukunaga et al. 2025 (Interspeech); Ishii et al. 2021 (IVA). Described only as cited by the papers above.
- Repo notes relied on, not re-read today: notes/vap-turn-taking.md; notes/full-duplex-bench.md; notes/zhang-wang-song-2026-ifrga-intentional-facial-reaction-agent.md; research/ward-tsukahara-2000-backchannel-low-pitch.md; research/ng-2022-learning-to-listen.md; research/ng-2023-lm-listener.md; research/jung-2025-difflistener.md; research/react-challenge-baselines.md; research/song-2026-react2026-challenge.md; research/react-followups-reactface-reactdiff-perfrdiff.md.
