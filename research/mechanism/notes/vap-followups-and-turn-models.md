# VAP follow-ups and comparable small turn-taking models (2020–2026): architectures, the published evaluation protocol, and every conditioning route

Companion to `vap-turn-taking.md`. That note covers VAP 2022, real-time VAP (2401.04868, its CPU timings), Yeah-Un-Oh (2410.15929), Prompt-Guided VAP (2506.21191), Hafsati & Loughzali (2610.01488), Freeze-Omni and DuplexMamba. Those are not repeated here except where the exact evaluation protocol needs a VAP-2022 parameter.

What I read (2026-12-01), all arXiv PDFs converted to text unless marked:
- **In full or nearly in full:** Ekstedt & Skantze 2022 "How much does prosody help" (2209.05161); Ekstedt et al. 2023 TTS turn-cue evaluation (2305.17971); Inoue et al. 2024 multilingual VAP (2403.06487); TurnGPT (2010.10874, §§1–7); RC-TurnGPT (2305.02036); Wang et al. 2024 acoustic+LLM fusion (2401.14717); Lla-VAP (2412.18061); Skantze & Irfan 2025 TurnGPT+VAP in HRI (2501.08946, §§I–VIII and the results); Inoue et al. 2025 multilingual continuous backchannel prediction (2512.14085); Berner et al. 2026 VAP on Seamless Interaction with visual features (2609.14666); DualTurn (2603.08216); hierarchical EOT (2603.13379); Easy Turn (2509.23938); Endpoint Anticipation (2606.13450); LPS-TC / WildTurn (2608.28630, §§1–5); real-time short-response selection (2611.09057, §§1–4.1 and Table 2); HiThink Turn (2609.34096); XTurnix (2610.04400, §§1–5.1 and Tables 3–6).
- **Re-read for exact protocol only:** VAP 2022 (2205.09812) §3 "Zero-shot classification" and §§4–5 (metric, thresholds).
- **Code and model cards read (GitHub raw / Hugging Face raw, 2026-11-30):** ErikEkstedt/VoiceActivityProjection `README.md`, `vap/events.py`, `vap/objective.py`, `vap/train.py` (main branch); MaAI-Kyoto/MaAI `README.md`, `readme/vap.md`, `vap_bc.md`, `vap_bc_2type.md`, `vap_nod.md`, `vap_nod_para.md`, `multiple.md`; pipecat-ai/smart-turn `README.md` and the HF card `pipecat-ai/smart-turn-v3`; HF card `livekit/turn-detector`; HF card `kyutai/stt-1b-en_fr` (only to check its encoder).
- **Partial:** noise-robust VAP (2503.06241, §§I–III); MM-VAP (2505.21043, §§2–3 incl. evaluation); TurnNat (2607.01345, §§III–VI); Talking Turns (2503.01174, §§3–4.8); VoxTurn (2610.21150, abstract, contributions, eot-bench protocol paragraph, Fig. 1/4 text); MuVAP (2606.16731, §§1–4.1); TACT (2609.27372, abstract and §III-A–C).
- **Abstract only:** triadic VAP (2507.07518); Saga & Pelachaud VAP with multimodal encoders (2506.03980); prosodic vs lexical cues in S3R VAP (2601.13835); "Less can be More" EoT ablation (2609.11066); speech genre for EoT training (2610.39742); CoDeTT (2603.25434); Instruct-FD (2607.20460); ModeratorLM (2606.13544); JAL-Turn (2603.26515); dual-process multiparty (2611.19484); AVCC (2611.13957); ACII-DaiKon challenge (2605.02672).
- **Not reachable:** the Smart Turn v3 blog (www.daily.co is outside this session's network). So I have no first-party Smart Turn accuracy numbers, only third-party ones.
- **Not found:** any paper that names an "Ekstedt & Skantze VAP evaluation protocol" paper separate from VAP 2022 §3. The protocol lives in VAP 2022 §3, in the repository's `events.py`, and in how later papers restate it. Those restatements drift; see the protocol section.
- **Apple silicon:** none of the sources reports timing on Apple silicon. Every CPU figure below is x86 or unnamed.

---

## TurnGPT (Ekstedt & Skantze, Findings of EMNLP 2020, arXiv:2010.10874)

- **Architecture.** Fine-tuned GPT-2-base or DialoGPT-small: 12 layers, 12 heads, 768 hidden (about 124M parameters).
  - Three embeddings are summed: word, position and **speaker id**. The speaker id is the only conditioning input.
  - A turn-shift token is inserted at the start of each turn, one per speaker. The TRP probability at a word is the maximum output probability over the speaker tokens.
- **Input.** Lower-cased, unpunctuated text (BPE, vocabulary 50,261). There is no audio, and the frame rate is per word.
- **Training data.**
  - Eight corpora: Taskmaster, MetaLWOZ, MultiWOZ, CCPE, Persona, DailyDialog, Maptask, Switchboard.
  - In the spoken corpora, backchannels are removed if spoken in isolation, more than 1 s from other speech by the same speaker. IPUs separated by less than 500 ms are merged into turns.
- **Metric.** Balanced accuracy over true vs false turn-shifts, bAcc = (TPR + TNR)/2, with the threshold chosen per model to *maximise the test score*. The authors state this choice; it is optimistic.
- **Numbers (trained on Full).**
  - TurnGPT bAcc: Assistant .913; Spoken .823; Written .905.
  - Baselines on Spoken: LSTM .748, POS bigram .675.
  - Context ablation: performance rises with the number of context turns, and drops most when going from some context to none. About 70% of attention goes to the current turn.
- **Cost.** On an RTX 2080 GPU it answers in about 20 ms (Skantze & Irfan 2025).

## RC-TurnGPT: response-conditioned turn prediction (Jiang, Ekstedt & Skantze 2023, arXiv:2305.02036)

- **Conditioning.** The next response R the system *wants to say* is placed *before* the history.
  - The training sequence is ordered {R, H, CU} (a fill-in-the-middle-style permutation), with the loss masked on R and H.
  - A fourth special **response-token embedding** is added to the response words, the way speaker embeddings are added.
  - The architecture is unchanged.
- **Data.** Written dialogue: Assistant (Taskmaster, MetaLWOZ, MultiWOZ) and Written Social (CuriosityDialogs, DailyDialog). 106,830 / 9,362 / 7,897 dialogues.
- **Metrics (threshold tuned on validation).**
  - TL-Acc: the threshold is exceeded at, and only at, the true turn end.
  - NRR: the threshold is never exceeded.
  - BR (barge-in rate): exceeded before the true end.
  - R-PPL: response perplexity.
  - OSR (ordinal spike rate): the maximum probability falls at the true end.

  | Model | TL-Acc | NRR | BR | R-PPL | OSR |
  |---|---|---|---|---|---|
  | TurnGPT | 53.93% | 20.90% | 25.17% | 1.923 | 88.57% |
  | RC-TurnGPT | 55.77% | 19.23% | 24.75% | 1.918 | 89.17% |

- **Where it helps.** Gains concentrate in two cases:
  - a statement followed by a question, where TurnGPT is "greedy" at the first completion point;
  - semantic match between the end of the current utterance and the response.

## How much does prosody help turn-taking? (Ekstedt & Skantze, SIGDIAL 2022, arXiv:2209.05161)

- **Model.** Still the *mono* VAP: CPC on mixed audio, plus VA bits and the 5-d VA-history, then a causal transformer.
  - Here: 4 layers, **8 heads**, linear (ALiBi) attention, hidden 256.
  - Predictor frame rates of 100, 50 and 20 Hz, the last two via one extra convolution.
- **Data.** Switchboard plus Fisher Part 1, 8,288 dialogues. 5% test; the rest split 90/10.
- **Event definitions as stated here:**
  - Shift/Hold frames start 50 ms into the silence and cover 100 ms.
  - Shift-prediction positives: 500 ms before a shift; negatives where a single speaker is active and 2 s away from the other's activity.
  - BC: a VA segment ≤ 1 s, preceded by ≥ 1 s and followed by ≥ 2 s of silence from the same speaker; positives are 500 ms before the BC.
- **Perturbation results** (F0 flat, low-pass 400 Hz, intensity flat, F0 shift):
  - Low-pass hurts most everywhere.
  - F0 flattening hurts least in aggregate.
  - On 9 TTS short/long question pairs (e.g. "did you drive here?" vs "...this morning?"), the 50 Hz model holds at the short completion point of the long version. Under F0 flattening it flips to shift.
- **Frame rate.** 50 Hz performs comparably to 100 Hz, and 100 Hz is more sensitive to artefacts.
- **Shift/Hold baseline.** The majority-class weighted F1 is about 0.77.

## Automatic evaluation of turn-taking cues in TTS with VAP (Ekstedt, Wang, Székely, Gustafson, Skantze, Interspeech 2023, arXiv:2305.17971)

- **Model.** The first published description I found of the **stereo VAP**: two waveforms in, CPC, then a 4-layer transformer with cross-attention between channels, **5.79M parameters**. Trained on Fisher Part 1 plus Switchboard.
  - P_now = 0–600 ms (first two bins).
  - P_fut = 600–2000 ms (last two bins).
  - Each bin is weighted by its probability and summed into one aggregate state, then normalised across speakers.
- **Protocol: VAP as a listener model of the agent's own voice.**
  - Stimuli: 1,482 MultiWOZ agent turns of the form statement + question, with pauses normalised to 400 ms.
  - **Weak Hold:** in the inter-sentence pause, P_fut favours the agent.
  - **Strong Hold:** both P_now and P_fut favour the agent.
  - **Early Yield:** in the last 600 ms of speech, P_fut favours the user.
  - **Late Yield:** after the turn, both favour the user.
- **Results (original text, %).**

  | System | Weak Hold | Strong Hold | Early Yield | Late Yield | MOS | WER |
  |---|---|---|---|---|---|---|
  | Amazon | 87 | 31 | 44 | 95 | 4.2 | 2.7 |
  | Google | 79 | 21 | 28 | 95 | 4.3 | 2.7 |
  | Microsoft | 86 | 20 | 32 | 90 | 4.8 | 2.3 |
  | FastPitch | 84 | 30 | 5 | 39 | 4.4 | 5.6 |
  | Tacotron2 (spontaneous) | 97 | 93 | 4 | 14 | 3.9 | 5.2 |

- **Manipulations.**
  - Replacing the period with a comma raises Strong Hold (Amazon 48, FastPitch 54).
  - Inserting the filler "um," gives Microsoft and Tacotron2 100% Strong Hold.
  - Prosody post-processing (higher intensity, longer, flat F0 on the last syllable) gives Strong Hold of 70–85% but costs MOS.
- **For this project.** This is the only published protocol for scoring whether the *agent's* synthesized voice carries hold/yield cues. It applies directly to Kokoro output; the authors suggest VAP could even be a TTS training objective.

## The stereo VAP repository (ErikEkstedt/VoiceActivityProjection, code read)

- **Model.** GPT-like transformer with ALiBi on frozen CPC features. Stereo input, no VAD input. Multitask loss L = L_vap (256-way cross-entropy) + L_vad (BCE, current VA per channel).
  - Training chunks are 20 s at 50 Hz with a 2 s horizon (1,100 frames).
  - The shipped checkpoint is `VAP_3mmz3t0u_50Hz_ad20s_134-epoch9-val_2.56.pt`.
- **Read-outs (`objective.py`).** `bin_times=[0.2,0.4,0.6,0.8]`; a bin is active when its VA ratio ≥ 0.5.
  - `p_now` sums each speaker's bins 0–1 over all 256 states.
  - `p_future` sums bins 2–3.
  - `p_tot` sums bins 0–3.
  - Each is normalised across speakers.
- **Event extraction defaults (`events.py`, `EventConfig`), at 50 Hz:**
  - `min_context_time` = 3 s; `max_time` = 20 s.
  - `metric_time` = 0.2 s and `metric_pad_time` = 0.05 s, so the minimum silence for hold/shift is 0.25 s.
  - `sh_pre_cond_time` = `sh_post_cond_time` = 1.0 s, with only one speaker active.
  - `prediction_region_time` = 0.5 s; `sh_prediction_region_on_active` = True, so the last VA segment must be ≥ 0.5 s.
  - Backchannel: `bc_pre_cond_time` = 1.0 s, `bc_post_cond_time` = **1.0 s** (the 2022 paper says 2 s), `bc_max_duration` = 1.0 s; negatives padded 1.0 s left and 2.0 s right.
  - Long: `long_onset_condition_time` = 1.0 s (the next-speaker segment must be ≥ 1 s); `long_onset_region_time` = 0.2 s.
  - `equal_hold_shift` = True: holds are **subsampled to the number of shifts**. Pre-hold negatives and BC negatives are also sampled to the shift-prediction count.
  - Silences inside one speaker's turn are filled (`fill_pauses`) before the pre/post-condition checks.
- **How each event is scored (`extract_prediction_and_targets`).**
  - Shift/Hold uses `p_now` of the next speaker over the *whole* silence region (sil_start, onset_start).
  - Shift-prediction uses `p_future` over 0.5 s before the silence.
  - Long/Short uses `p_future` of the onset speaker over the first 0.2 s of a ≥ 1 s shift onset (long) or of a BC (short).
  - BC-prediction is commented out (TODO) in this version.
- **Metrics (`train.py`).** Per-class accuracy, and **weighted F1 with predictions rounded at 0.5**. There is no per-task threshold search in this code.

## Multilingual VAP (Inoue, Jiang, Ekstedt, Kawahara, Skantze, LREC-COLING 2024, arXiv:2403.06487)

- **Architecture.** Stereo, with a per-channel frozen CPC (5-layer CNN plus 1 GRU, LibriSpeech-pretrained, 256-d), then:
  - a 1-layer self-attention transformer per channel;
  - a 3-layer cross-attention transformer (each channel queries the other, and the two outputs are concatenated to 512);
  - 4 heads, dropout 0.1;
  - VAP head (256) and VAD head (2).
  - Input up to 20 s at 16 kHz; frame rate 50 Hz.
- **Bins** 0–200, 200–600, 600–1200, 1200–2000 ms. A bin is voiced if more than half its frames are voiced. Loss L = L_vap + L_vad.
- **Data** (each subsampled to 92.5 h train / 11.5 h validation):
  - Switchboard;
  - HKUST Mandarin;
  - Japanese Travel Agency Task Dialogues (Zoom, role-play).
- **Training.** 20 epochs, batch 8, learning rate 3.63e-4, weight decay 1e-3, AdamW. The model with the best validation loss is kept.
- **Shift/hold protocol as restated here.**
  - Mutual silence > 0.25 s.
  - Preceding and following utterances > 1 s.
  - The value of p_now **0.05 s after silence onset** predicts the next speaker.
  - The metric is **balanced accuracy**, replacing the weighted F1 of VAP 2022 because class balance differs by language.
  - Counts: EN 1,253 shift / 11,432 hold; ZH 718 / 1,807; JA 1,029 / 1,371.
- **Results.**
  - Test L_vap (rows test, columns train EN/ZH/JA/Multi):
    - EN: 2.387 / 2.839 / 3.306 / 2.396
    - ZH: 3.401 / 2.817 / 4.004 / 2.832
    - JA: 2.956 / 3.098 / 2.329 / 2.265
  - Shift/hold balanced accuracy (%), Table 3:
    - matched monolingual: EN 79.59, ZH 84.49, JA 74.20;
    - multilingual: 77.16, 84.60, 76.54;
    - cross-lingual transfer falls to 59–68.
  - Tables 4–6 reuse 79.59 / 84.49 / 74.20 next to multilingual losses. The tables are not mutually consistent, so quote Table 3.
  - An added language-ID head reaches 99.99% weighted F1 but does not help VAP.
  - Pitch flattening costs about 2 points in ZH/JA and nothing in EN.
  - An MMS wav2vec2 CNN front-end is slightly worse than CPC. Unfreezing the encoder hurts.

## Turn-taking and backchannel prediction with acoustic and LLM fusion (Wang, Chen, Khare, Raju, Dheram, He, Wu, Stolcke, Ravichandran, ICASSP 2024, arXiv:2401.14717)

- **Architecture.**
  - Acoustic branch: frozen HuBERT (mean-pooled 768-d), then 256-d.
  - Text branch: GPT-2 (124M, full fine-tune) or RedPajama-3B (LoRA r = 32), using the last-token embedding.
  - **Late fusion:** concatenation, then one linear layer to 3 classes (Continuing speech / Backchannel / Turn-taking).
  - Opt1 trains the LLM together with the fusion layer; Opt2 freezes a separately fine-tuned LLM.
- **Conditioning by instruction.**
  - Multi-task instruction fine-tuning prepends one of three instructions ("Identify if another speaker will backchannel at the end of the sentence", etc.).
  - Each instruction drives its own binary head, so one sample is augmented three times.
  - A variant prepends 2 sentences of history with speaker tokens.
- **Data and labels.** Switchboard split 2000:300:138 by session.
  - Per word: backchannel = the 20 most frequent isolated 1–2-word phrases; turn-taking = the last word before a speaker change; continuing = otherwise.
  - Not frame-continuous: each sample is a partial utterance labelled by its last word.
  - Test counts: 123k C, 2.3k BC, 3.2k T.
- **Metrics.** Per-class AUC and EER, threshold-free.
- **Results.**
  - Best without history: RedPajama + HuBERT Opt1 + instructions, AUC average .8785 (C .9000, BC .8229, T .9127).
  - With history: AUC average .8803, EER 19.30; T rises to .9197 while BC drops to .8184.
  - HuBERT alone: AUC average .7060.
  - On turn-vs-continue only, bAcc is .8578, against .8002 for GPT-2 alone; TurnGPT reported .789/.823 on "Spoken".
  - Backchannel gains little from acoustics; the authors suggest it is "best predicted by syntactic/semantic context".

## Lla-VAP (Jeon, Guintu, Sahni, Emory student project, arXiv:2412.18061)

- **Setup.**
  - Real-time VAP on 1-s chunks, plus Llama-3.2-3B-Instruct prompted yes/no on faster-whisper-small transcripts.
  - Three ensembles: logistic regression on probabilities and rolling statistics; a prompt with "VAP confidence: x" inserted; and a BiLSTM (2 × 128) with 4-head attention over both probability streams (focal loss).
- **Data.**
  - CCPE, synthesised with XTTS-v2 and 2-s silences inserted between turns.
  - ICC (Tufts): 4 stimulus files, with TRPs taken where at least 30% of participants agree.
  - Evaluation window ±75 frames (±1.5 s).
- **Results.**
  - CCPE turn-final: VAP 87.30% accuracy / 86.75% balanced accuracy; LSTM ensemble 93.20% / 96.08%.
  - ICC within-turn TRPs: everything near chance (VAP balanced accuracy 52.16%; LSTM 53.80%; precision ≈ 0.02).
  - RTF on an RTX 3060 Ti: VAP 0.0203, Llama 0.04–0.06, Whisper about 0.32.
- **Weight.** Weak evidence: synthetic TTS turns, a tiny ICC set, and thresholds swept with "flip".

## TurnGPT + VAP in a cascaded robot (Skantze & Irfan, HRI 2025, arXiv:2501.08946)

- **Models.**
  - TurnGPT trained on SODA (385K text conversations).
  - Stereo VAP trained on Fisher Part 1 plus Switchboard (about 1,000 h). It projects at about 10 Hz from the past 30 s and uses P_now (0–600 ms) and P_future (600–2000 ms).
- **Self-monitoring.**
  - The robot's own TTS audio is fed to VAP as the second channel, and the dialogue history including the robot's words is fed to TurnGPT.
  - VAP is also run on the robot's own speech to decide **gaze aversion**: avert in a pause only where VAP says the TTS prosody accidentally yields.
- **Hand-tuned policy** (pilot-tuned, Appendix A):
  - A turn shift is allowed after both P_now and P_future favour the user for at least 0.5 s.
  - Otherwise a timeout of up to 3 s applies, depending on TurnGPT's probability.
  - Tentative LLM+TTS responses start when TurnGPT ≥ 0.2, or 0.2 s after the last ASR increment. They are skipped if the utterance's sentence-embedding similarity to the previous one is ≥ 0.8.
  - Barge-in: stop at the next word boundary if both P_now and P_future favour the user. If only P_now does, it is treated as a backchannel and the robot continues.
  - Robot backchannel opportunity: P_now favours the robot and P_future favours the user. It was not deployed, because they had no fast, matched backchannel TTS.
- **Study.** Within-subject, 39 adults, 7-min ethical-dilemma chats on a Furhat robot with gpt-3.5-turbo and ElevenLabs TTS.
  - Median response time 1.5 s vs 2.7 s for the baseline; mode 0.6 s vs 2.6 s.
  - Interruption rate (participant-annotated) 6.9% vs 16.6%.
  - The proposed system was preferred (Q8, p < 0.001; 9 of 39 preferred the baseline).

## Noise-robust VAP field test (Inoue, Okafuji, Baba, Ohira, Hyodo, Kawahara, arXiv:2503.06241)

- **Model.** The same stereo architecture as multilingual VAP. The paper states the frozen CPC was pretrained on "600,000 hours of data from the LibriSpeech dataset", as written; the multilingual-BC paper says Libri-light, about 60k h.
  - Multi-condition training: CHiME4, DEMAND and MUSAN noise at SNR 5–20 dB.
  - Data: about 161 h of Japanese (Travel plus ERICA Wizard-of-Oz).
  - Runs at **10 Hz with a 5-s transformer context**. The robot channel was set to zero in the deployment.
- **Test L_vap, clean → 5 dB.**
  - Travel: clean model 2.37 → 3.17; multi-condition model 2.48 → 2.62.
  - ERICA: clean model 2.88 → 4.33; multi-condition model 2.90 → 3.42.
- **Field test.** In a shopping mall, against cloud ASR endpointing, it gave faster responses from both robot and users. I did not read the full results.

## MaAI (Kyoto; GitHub MaAI-Kyoto/MaAI, pip `maai`; READMEs read)

- **What it is.** The maintained real-time implementation of the Kyoto/KTH VAP family, CPU-only by default.
- **Modes:**
  - `vap`: 2-channel or dedicated 1-channel models, noise-robust by default (`mc=True`);
  - `vad`;
  - `bc` (backchannel timing, `p_bc`; ja/en/zh/trilingual);
  - `bc_2type` (`p_bc_react` vs `p_bc_emo`, Japanese);
  - `bc_det`;
  - `nod` (three nod types, Japanese);
  - `nod_para` (nod timing plus kinematic parameters: range in rad, speed in rad/s, repetitions 1/2/3+, swing-up 0/1);
  - `vap_prompt`, which is listed among the `MaaiMultiple` modes; I did not find its readme.
- **Two encoders.**
  - `model_type="normal"`: CPC, frame rates 5/10/20 Hz (1-channel ja: 10/20/50).
  - `"normal-ver2"`: **Kyutai Mimi encoder, 12.5 Hz** (CC BY 4.0), run through onnxruntime.
- **Encoder sharing.** `MaaiMultiple` runs the encoder once per frame for several heads (e.g. VAP + BC + nod). `inference_chunk_frames=N` evaluates N frames per forward pass (Mimi only; ONNX supports N = 1–2).
- **Outputs.**
  - 2-channel: `p_now` and `p_future` are normalised between speakers and sum to 1.
  - 1-channel: they are un-normalised activity ratios.
  - `return_p_bins=True` returns per-bin probabilities (0–200, 200–600, 600–1200, 1200–2000 ms).
- **Relevance (an observation; the encoder fact is from the Kyutai STT card).** Kyutai STT consumes Mimi tokens at 12.5 Hz. A Mimi-encoder VAP is therefore on the same frame grid as the project's STT. Whether the STT's discrete tokens can replace MaAI's continuous Mimi embeddings is untested: DualTurn found continuous better than discrete.

## Multilingual continuous backchannel prediction (Inoue et al., arXiv:2512.14085)

- **Architecture.** Stereo VAP trunk (1 self-attention layer per channel, 3 cross-attention layers, d = 256, 4 heads; frozen CPC on Libri-light) with **four heads**:
  - VAD;
  - VAP (256);
  - BC detection (is the listener producing a BC now);
  - **BC prediction**: a BC 0.5 s ahead, made by shifting BC onsets by 0.5 s.
  - Loss L = 1·L_VAD + 1·L_VAP + 5·L_BD + 5·L_BP.
- **Data.**
  - About 300 h of Zoom first-encounter dyads, about 100 h each of ja/en/zh.
  - Backchannels come from Whisper ASR matched against a curated continuer + assessment lexicon.
  - In each 20-s segment, the participant with more backchannels is labelled the listener.
  - Backchannel shares: ja 34.4% of utterances / 16.5% of time; en 28.4% / 11.2%; zh 27.5% / 8.5%.
  - BCs during the speaker's utterance: ja 69.4%, en 60.9%, zh 47.4%.
- **Metric.** **Frame-level F1 at 100 ms frames, threshold 0.5** (following Yeah-Un-Oh).
- **Results.**
  - Matched monolingual F1: ja 33.27, en 22.85, zh 21.37.
  - Multilingual: 33.69 / 23.96 / 22.65.
  - Zero-shot transfer from two languages to the third: 8–17.
  - Removing L_VAP from the multilingual model costs up to 3.59 points.
  - Cepstral liftering (removing phonetic content) costs 12–25 points.
  - With a 1-s context, en and zh drop by 3–7 points; ja is robust.
- **Cost.** The 10 Hz predictor runs in real time CPU-only on an Intel Core Ultra 9 285K, integrated in MaAI.

## Visual cues in VAP: MM-VAP (O'Connor Russell & Harte, Findings of ACL 2025, arXiv:2505.21043) and VAP on Seamless Interaction (Berner, Cavalcanti, Åström, Skantze, arXiv:2609.14666)

- **MM-VAP.**
  - Inputs: CPC audio (50 Hz) plus 60-d OpenFace features per frame (17 FAUs, gaze, head pose, 15 landmarks), upsampled from 30 Hz.
  - Visual features are projected by an MLP to 256 and fused with audio by cross-attention, early or late; **8.7M parameters** against VAP's 5.8M.
  - Data: Candor, a 710-h videoconference subset with ASR alignment; 5-fold cross-validation.
  - **Their hold/shift read-out differs from VAP 2022:**
    - they sum the probability of states where the non-active speaker is active in **both 600–2000 ms bins**, over a 200-ms window;
    - the threshold is tuned on validation to maximise weighted F1 or balanced accuracy;
    - results are reported by floor-transfer-offset bucket (−250 … 1500 ms).
  - Headline: 84% vs 79% hold/shift accuracy (abstract). FAUs contribute most.
- **VAP on Seamless Interaction (directly on this project's training corpus).**
  - Data: about 400 h of Seamless (328 / 41 / 41 h, half improvised and half naturalistic). The splits are conversation-disjoint but **not dyad-disjoint**.
  - Per-speaker 182-d visual vector per frame (gaze 2, head 3, SMPL-H body 21×3, hands 2×15×3, 24 FAUs), interpolated from 30 to 50 Hz.
  - Fusion variants:
    - **M1** concatenates [x; v] (438) and projects to 256.
    - **M2** projects visual features to 256, applies self-attention, then cross-attends visual to audio and audio to the audio-conditioned visual.
    - **M3/M4** add Δ features (deviation from the mean of the last 3 or 10 frames).
    - **M5/M6** add sigmoid gates g = σ(W_g x + b_g) with zero-initialised weights (g = 0.5 at start), early or late.
  - Loss L_VAP + L_VA; model selection on L_VAP.
  - Results (loss / Hold-Shift BA / Short-Long BA / pre-hold vs pre-shift BA):
    - **M0 audio-only:** 2.166 / 76.41 / 84.11 / 63.90;
    - **M5:** 2.100 / 78.31 / 85.26 / 65.14 (paired bootstrap over 694 test conversations; all CIs exclude 0);
    - **M6:** H/S 78.81.
  - FAUs alone: 2.115 / 77.52 / 84.89 / 63.95. The top single AUs by loss increase when zeroed: AU26 jaw drop, AU4 brow lowerer, AU43 eyes closed, AU12, AU10.
  - At the frame before an event, the active speaker smiles more (AU12) when yielding. The listener opens the mouth and smiles before taking the turn.
  - Naturalistic data has lower loss (1.968 vs 2.203) but not higher event accuracy. Shift/hold ratio: improvised 0.24, naturalistic 0.21.
  - The authors flag that turn timing is **"dyadosyncratic"** (Cavalcanti & Skantze 2025, not read). The model has no speaker or dyad conditioning; they name it as future work.
  - **Their event definitions** (restated):
    - H/S: mutual silence ≥ 100 ms, with 1 s pre/post single-speaker constraints;
    - Short/Long: first 200 ms of an onset; short < 1.5 s, long ≥ 1.5 s;
    - Pre-hold vs pre-shift: pre-holds subsampled to the number of pre-shifts, averaged over 10 seeds;
    - all scored by balanced accuracy.

## DualTurn (Rajaa, Anyreach, arXiv:2603.08216): beats VAP at larger size

- **Architecture.**
  - Frozen **Mimi** encoder producing continuous 512-d embeddings per channel at 12.5 Hz, then a per-channel MLP, concatenated into **Qwen2.5-0.5B**.
  - Stage 1: generative pretraining that predicts both speakers' next RVQ tokens through a 10.6M depth predictor, discarded afterwards.
  - Stage 2: **twelve heads (six per channel)**: EOT, HOLD, BOT, BC, VAD and FVAD. FVAD gives four horizons: 0–240, 240–480, 480–960 and 960–2000 ms.
  - Labels are self-supervised from VA:
    - EOT = the other takes the floor within 4 s;
    - BC = isolated ≤ 1 s with ≥ 1 s silence before and after.
  - Asymmetric Gaussian label smoothing (σ = 3 frames before an event, 1 after).
  - Signals map to **five agent actions**: start-talking, continue-listening, start-listening, continue-talking, backchannel. The mapping is by heuristic or a logistic-regression probe.
- **Data.** About 453 h: otoSpeech 289 h of full-duplex English plus Switchboard 220 h. Evaluated on the Switchboard 138-session test split.
- **Cost.** 240-ms stride with a KV cache; about **78 ms per inference on CPU** (CPU unnamed), 27 ms on an A100.
- **Results.**
  - Agent-action wF1 .633 vs VAP-with-LR-probe .389 (VAP native .276). **VAP BC F1 = .000**; DualTurn .349.
  - On **VAP's own frame-level protocol** (1-s conditions, weighted F1):

    | Model | S/H | S/L | S-pred | BC-pred |
    |---|---|---|---|---|
    | VAP (their fixed-split re-evaluation; VAP's 11-fold paper value is S/H .899) | .843 | .916 | .720 | .838 |
    | DualTurn (LoRA) | .985 | .979 | .764 | .864 |

  - Word-level Switchboard AUC average .930 (heuristic) and .963 (LR probe), against .880 for Wang et al.'s 3.1B fusion.
  - Shift/hold AUC rises about 220 ms earlier than VAP's (median −360 vs −140 ms).
- **Ablations.**
  - An 8M LSTM without pretraining ≈ the 0.5B model without pretraining (wF1 .602 vs .604). Pretraining, not size, gives the BC ability.
  - Discrete Mimi codes are worse than continuous ones (BC F1 .072 vs .349).
  - Codebook 0 (semantic) carries about 56% of the shift/hold discrimination.

## Hierarchical EOT with primary-speaker segmentation (arXiv:2603.13379, IEEE CAI 2026)

- **Architecture.**
  - 100 Hz MFCC (20) + pitch (2) + VAD (1) per speaker, plus a 32-d student feature distilled from wav2vec2 (768 → 32).
  - Then an MLP (55 → 256 → 128) and a 2-layer LSTM (128) with state caching.
  - **Horizon-0 head uses only self-features.** Heads for +10/20/30 ms take partner features (32 → 8 d, dropout 0.2) plus self logits.
  - Five classes per speaker: Initial, Speech, Interim, Final (10 frames after the turn end), Backchannel.
  - **1.14M parameters**, about 111 MMAC/s, **1.5–2.0 ms per 10-ms frame** on "modern CPUs".
- **Anti-shortcut augmentation.** Label time-shift jitter (0–1 s) and random channel dropout, so the model does not learn "A ends because B starts".
- **Data.** 350 h, proprietary, English.
- **Results** on 357 samples, against Smart Turn v3 run on 8-s windows with a 100-ms hop.

  | Model | Recall | Precision | F1 | Accuracy | Median latency |
  |---|---|---|---|---|---|
  | Hierarchical EOT | 87.7% | 57.2% | 69.3% | 62.4% | 36 ms |
  | Smart Turn v3 | 58.9% | 68.4% | 63.3% | 69.7% | 900 ms |

  - Backchannel F1 70.6%; multi-class F1 82%.

## Easy Turn (Li et al., ASLP/NWPU, arXiv:2509.23938)

- **Architecture.** Whisper-Medium encoder, then an adaptor (3 conv + 4 transformer layers), then **Qwen2.5-0.5B-Instruct**: 850 MB of parameters.
  - "ASR + Turn-Detection": it first generates the transcript, then one of `<complete>`, `<incomplete>`, `<backchannel>`, `<wait>` ("stop", "shut up").
  - Input is user-only, utterance-level audio.
- **Data.** The Easy Turn trainset is 1,145 h of **Mandarin**: MagicData-RAMC real speech plus CosyVoice2 synthesis. Labels come from Qwen2.5-32B and TEN cross-annotation.
- **Test set.** 300/300/100/100 samples, half real and half synthetic.
- **Results (RTX 4090), accuracy complete / incomplete / backchannel / wait:**

  | Model | Complete | Incomplete | Backchannel | Wait | Latency | GPU memory |
  |---|---|---|---|---|---|---|
  | Easy Turn | 96.33 | 97.67 | 91 | 98 | 263 ms | 2,559 MB |
  | TEN Turn Detection (7B, with Paraformer) | 86.67 | 89.3 | – | 91 | 204 ms | – |
  | Smart Turn v2 | 78.67 | 62 | – | – | 27 ms | 370 MB |

  - Ablation, average accuracy: acoustic-only Whisper + linear 85.50; text-only 86.25; full 95.75.

## Smart Turn v3.x (Pipecat; GitHub README and HF card)

- **Architecture.** Whisper-Tiny encoder plus a linear classifier, about 8M parameters. ONNX int8 is 8 MB (CPU); fp32 is 32 MB.
- **Input.** 16 kHz mono, user-only, up to 8 s, left-padded. It runs once Silero VAD detects silence, on the whole current turn, and is re-run if speech resumes.
- **Output.** A single complete/incomplete probability per call. 23 languages.
- **Timing (README).** "As little as 10 ms on some CPUs", about 65 ms on a Pipecat Cloud 1× instance.
- **Data.** `pipecat-ai/smart-turn-data-v3.2-train/test` (HF). I did not read the data.
- **Conditioning.** None. Text conditioning for "modes" (credit card, phone number) is listed as a goal.
- **Third-party numbers.**
  - Easy Turn test: v2 at 78.67 / 62.
  - Hierarchical EOT: v3 recall 58.9% at 900 ms median latency.
  - VoxTurn's eot-bench figure lists Smart Turn v3.2 at about 37–40% false cut-offs at 300 ms. My parse of the figure text is uncertain.

## LiveKit turn detector (HF card `livekit/turn-detector`)

- **Architecture.** Qwen2.5-0.5B-Instruct fine-tuned, distilled from a Qwen2.5-7B teacher, ONNX int8, CPU-only, under 500 MB RAM.
- **Input.** **Text only**: up to 6 turns / 128 tokens in the Qwen chat template, with the last user message left open.
  - Multilingual preprocessing: NFKC, lowercasing, punctuation removal.
  - Output: P(`<|im_end|>`), thresholded **per language** (`languages.json`), working alongside Silero VAD.
- **Data.** Real call-centre transcripts, synthetic structured-data dialogues (addresses, emails, phone numbers, card numbers), and multi-format STT outputs.
- **Results (multilingual, 14 languages).**
  - True-positive rate 99.3–99.4%.
  - True-negative rate 85.1% (Italian) to 96.3% (Hindi); English 87.0%.
  - 39.23% relative improvement on structured inputs over the prior version.
- **Conditioning.** Dialogue context only, plus a per-language threshold.

## XTurnix (arXiv:2610.04400)

- **Formulation.** A text controller (**Qwen3-0.6B**) that **conditions on the AI's current state**.
  - A system message declares `<|listening|>` or `<|speaking|>`.
  - The legal action set is A(L) = {keep, start} and A(S) = {keep, stop}.
  - VAD/ASR inserts `<|pause|>` into the user message. Each ASR update triggers one inference.
- **Self-supervision.** A state machine over interleaved timestamped two-speaker transcripts:
  - 689,669 clips (44,142 h); 276.9M action examples.
  - Label shares: L/keep 94.46%, L/start 2.62%, S/keep 0.51%, S/stop 2.41%.
  - Re-balanced by an output-first synthetic set (q_y ∝ p_y^{1−λ}, λ = 0.6).
- **Benchmarks used.**
  - Easy-Turn;
  - Smart-Turn v3.2 bench (31,527 examples);
  - SemanticVAD bench (4,391);
  - **LiveKit EoT Bench** (12,471 causal decision points);
  - their own 128-example balanced Chinese multi-turn set: 89.06% vs 68.75% for the best third party.
- **Language.** Mainly Chinese.

## HiThink Turn (arXiv:2609.34096)

- **Architecture.** Qwen3-ASR-1.7B with LoRA r = 32, 240-ms chunks, jointly emitting transcript and state.
  - Eight labels: `<noise>`, `<incomplete>`, `<complete>`, `<response>`, `<backchannel>`, `<interruption>`, plus playback states `<speaking>` / `<listening>`.
  - **The system playback state s_sys is a conditioning input, excluded from the loss.** Backchannel and interruption samples are conditioned only on speaking.
  - "Minimal intent-sufficient prefix" labels (from an LLM) let it interrupt before the user's utterance is complete.
- **Data.** 7,633 h of English and Chinese; 5.55M samples.
- **Results.**
  - Easy Turn macro accuracy: EN 91.9, ZH 99.4.
  - **Full-Duplex-Bench v1–v1.5, as a cascaded system:** average interaction score 0.933.
  - **Ablation without the system state: 0.883.** Pause take-over rate rises from 0.234 to 0.336, and turn-taking take-over rate falls from 0.958 to 0.782.
  - Model latency 0.160 s; end-to-end 0.625 s.

## VoxTurn (arXiv:2610.21150, partly read)

- **Architecture.** A 0.8B speech LLM. It casts turn decisions as multiple-choice questions, scoring each option's hidden state. One pass answers several questions under a block-isolating mask, at **8.3 ms per decision** on GPU (1.9 GB).
- **Inputs.** 8 s of user audio, optionally transcript or partner's last words.
- **eot-bench protocol** (as stated there):
  - real single-speaker user turns in 14 languages, silences labelled hold or end;
  - the model is queried every 100 ms into each silence (minimum silence 100 ms);
  - a harness sweeps policies (threshold, action delay, timeout);
  - **false cut-off** = a hold silence in which the policy takes the turn;
  - latency = mean time from the start of an end-of-turn silence to the response;
  - reported: lowest false cut-off at 300 and 600 ms mean latency, lowest latency at 5% and 10% cut-offs, and hold/end AUC.
- **Results.** VoxTurn: English 11.5% false cut-offs at 300 ms; 14-language mean 19.9%. VAP's 14-language mean is about 50.6% (my parse of Fig. 4 text).
- **TurnBench** (two-party, one channel per speaker; scores end-of-turn and interruption events) is cited. I did not read it.

## Endpoint Anticipation (arXiv:2606.13450): beats VAP at forecasting turn ends

- **Architecture.**
  - Frozen **Mimi** (first 8 codebooks, 12.5 Hz, zero lookahead) for user and system streams.
  - Two streaming transformer encoders, concatenated: a **25M** transformer with 6 layers, 4 heads, FFN 1024, RoPE, 250-frame left context.
  - Binary heads per horizon h ∈ {320, 640, …, 2560} ms, with target y_t^(h) = 1 if 0 ≤ t_EOT − t ≤ h.
  - EPA-S trains one model per horizon; EPA-M shares a trunk with multi-heads.
  - The loss is on the primary speaker only. Turns shorter than 2 s are masked.
- **Data.** SpokenWOZ and Switchboard.
- **Metrics.**
  - MRA: median realised anticipation, t_EOT − t_pred for first predictions inside the window.
  - PAR: percentage of turns with any trigger before t_EOT − h.
  - ERC: expected redundant computation, the number of premature triggers divided by ⌈(T − h)/h⌉.
  - HEA: horizon-entry accuracy, a 2-frame collar at t_EOT − h.
- **Results** (SpokenWOZ; VAP read out from p_future bins and pooled to 12.5 Hz):

  | Operating point | Model | MRA | HEA | PAR |
  |---|---|---|---|---|
  | ERC ≈ 33%, h = 640 | VAP | 160 ms | 19.2% | 68.3% |
  | ERC ≈ 33%, h = 640 | EPA-M | 640 ms | 67.0% | 66.2% |
  | ERC ≈ 15%, h = 1280 | VAP | 80 ms | 7.2% | – |
  | ERC ≈ 15%, h = 1280 | EPA-M | 480 ms | 22.1% | – |

- **Kyutai Unmute integration.** Speculative LLM+TTS prefetch with h = 960 ms cut average latency from 1,195 ms to 690 ms at 28.4% ERC (Full-Duplex-Bench v1 latency definition).

## LPS-TC and WildTurn (arXiv:2608.28630): a style-conditioned turn controller trained partly on Seamless

- **Architecture.**
  - Whisper-large-v3 encoder (causal convolutions, block-causal attention), an adapter, and a **Qwen3-0.6B** backbone, over dual-channel user + assistant audio, with a 20-s sliding window.
  - Predicts z_t ∈ {NA, NTT normal turn-take, ITT interruptive turn-take, BC, BI barge-in / stop} per chunk: 160-ms label resolution in the controller comparisons, 640 ms for the generalist speech LLMs.
  - **Style instruction S** = turn-taking style S_TT ∈ {Patient, Mixed-low, Mixed-medium, Mixed-high, Assertive} plus backchannel style S_BC ∈ {No BC, Low-Late, Low-Early, High-Late, High-Early}.
  - S is **natural-language text** verbalised by GPT-5.2 from quantile thresholds of per-conversation statistics: ITT/NTT ratio, NTT latency, ITT lead time, BC frequency, BC onset timing.
- **WildTurn.** 2,981 h of stereo audio: 1.2k h **Seamless Interaction**, 2k h Fisher, a little BehaviorSD.
  - Chunk labels come from VAD transitions plus a 66-entry BC lexicon, expanded backward into "intent-to-speech" regions.
- **Results.**
  - Chunk-level F1 on Switchboard: without instructions, best NA .93 and NTT .66. With instructions, ITT .60, BC .63, BI .71.
  - **Overriding the instruction shifts behaviour on the same audio:**
    - NTT latency falls from 1,520 ms (Patient) to 490 ms (Assertive);
    - ITT lead time reaches 630 ms;
    - BC rate goes up to 5.17/min for High styles and 0 for No-BC;
    - BC onset is about 200 ms for Early and about 1,000 ms for Late.
  - Style consistency accuracy: Patient and Assertive > 0.95; No-BC 0.91; Mixed styles 0.62–0.88; early-onset BC 0.67.
  - End-to-first-response latency 1.4–1.8 s on an A100 (with Freeze-Omni or Qwen2.5-Omni).

## Real-time short-response selection (Ohnaka, Onishi, Yoshino, arXiv:2611.09057): choosing the *form*

- **Architecture.** A pretrained Japanese 10 Hz VAP (3-s attention context) trunk, plus:
  - a timing head p_tim, which triggers on its rising edge;
  - a class head p_cls (main response vs backchannel);
  - a context encoder g_ctx (MLP → 128) on the VAP feature z(t) = z_u + z_s;
  - a response encoder on HuBERT layers 6/18/24 (3-layer transformer → 128) over pre-synthesised candidate short responses.
  - Selection by argmax cosine; InfoNCE training with τ = 0.07 and 4 negatives.
  - VAP features are **detached** for selection, because back-propagating the selection loss degraded timing.
- **Data.** CEJC: 69 h train / 12 h test.
- **Results.** Text top-1 accuracy:

  | Target | Proposed | Chance | LLM baseline |
  |---|---|---|---|
  | All | 15.72% | 6.41% | 7.55% |
  | Backchannels | 19.51% | 8.39% | 9.55% |

- **For this project.** The *form* of a short vocalisation is read out of the turn model's own state by a contrastive head over a fixed candidate set.

## Evaluation-only frameworks read

- **Talking Turns (Arora et al., ICLR 2025, arXiv:2503.01174).**
  - A supervised **judge model**: Whisper encoder plus a linear layer, causal, predicting at each 40-ms chunk one of {C, BC, I, T, NA} with a 30-s context. Trained on Switchboard (split 2000:300:138).
  - Judge ROC-AUC on Switchboard 92.0 overall.
  - Five metrics compare the system's actual decision at a chunk with the judge's thresholded likelihood difference (e.g. T if f[T] − f[C] > θ₁). Thresholds are tuned for human agreement on validation:
    - (a) when to speak up;
    - (b) when to backchannel;
    - (c) when to interrupt;
    - (d) conveying turn-yield;
    - (e) handling user interruptions.
  - Corpus-level statistics follow Nguyen et al.: IPU, pause, gap and overlap per minute and as share of duration.
  - The cascaded Silero / Whisper-tiny / SmolLM / Melo system took the turn in 37.1% of user pauses (humans 15.9%) and backchanneled 0.01% (humans 0.30%).
- **TurnNat (Zhang et al., arXiv:2607.01345).** Naturalness = negative NLL of the observed 256-state future under a causal VAP-type model, pooled over **turn-boundary units**.
  - TBU construction:
    - merge same-speaker islands with gaps ≤ 1.0 s where the other speaker's active ratio is ≤ 0.2;
    - drop islands under 200 ms;
    - a TBU is the 2 s before each onset and each offset.
  - Score: m = −[λ·MeanNLL + (1−λ)·Top-25%-NLL], with λ = 0.5.
  - Benchmark: paired natural vs perturbed clips covering late response (+1.2–2.0 s), early entry (−1.2–2.5 s), hold-instead-of-shift, shift-instead-of-hold, and excessive BC. 150 pairs validated by human raters.
  - Results:

    | Scorer | Pair accuracy | C-index |
    |---|---|---|
    | Best (DualTurn backbone, 256-way head, auxiliary losses, TBU weight α = 8) | 88.0% | 0.676 |
    | VAP | 80.6% / 80.2% | – |

- **TACT (arXiv:2609.27372, partly read).**
  - Each episode carries a **per-speaker behavioural memory profile** and an intent posterior over six classes.
  - Scoring is a threshold-weighted CRPS of the system's *predictive distribution* over floor-transfer offset, with intent-conditioned weights fitted to human FTO densities.
  - Best of eleven systems 0.47, against a human topline of 0.86. Systems are "nearly invariant to speaker profiles". Spearman with human judgments 0.81, against 0.46 for binary metrics.

---

## The VAP evaluation protocol (exact)

What "the VAP evaluation as published" is, and the variants a new system must state it follows.

**1. Training-objective metric.**
- Report test **L_vap**: the frame-mean 256-way cross-entropy on 2-s windows binned 0–200 / 200–600 / 600–1200 / 1200–2000 ms, with a bin active if VA ≥ 50% of its frames.
- Every VAP follow-up reports it (multilingual, noise-robust, Seamless, MM-VAP). It is the only number comparable across event-definition variants.
- Model selection on validation L_vap (Seamless VAP; multilingual VAP).

**2. Events (VAP 2022 §3, the repository `events.py`).** All on frame-level two-speaker VA, after filling within-speaker pauses. Events are discarded if they start before **3 s of context** (`min_context_time`; VAP 2022 picked 3 s from the loss-vs-context curve).

| Event | Definition | Positive frames | Read-out |
|---|---|---|---|
| **Shift vs Hold (S/H)** | Mutual silence (2022 paper: any; repo: ≥ 0.25 s; multilingual: > 0.25 s; Seamless: ≥ 0.1 s), with **only the previous speaker active for 1 s before** and **only the next speaker active for 1 s after**. Hold if same speaker, shift if not. | 2022 paper: frames from 50 ms into the silence for 100 ms. Repo: the whole silence. Multilingual: the single frame at +50 ms. | p_now of the next speaker (repo; multilingual). The 2022 discrete model compares the summed probability of "only A active (first two bins optional, last two explicitly active)" vs the same for B. |
| **Shift-prediction (S-pred)** | Positives: 500 ms before the end of the last VA segment preceding a shift (that segment ≥ 0.5 s in the repo). Negatives: equal-length regions where one speaker is active and ≥ 2 s from the other's next activity (repo: pre-hold regions, sampled to equal count). | 500 ms | p_future of the other speaker. The 2022 discrete model uses subsets allowing optional current-speaker activity in the near bins. |
| **Backchannel-prediction (BC-pred)** | BC = a VA segment ≤ 1 s with no activity from the same speaker 1 s before and **2 s after** (paper; repo default 1 s after), preceded by the other speaker's VA. Positives: 500 ms before the BC onset. Negatives as for S-pred, but may lie in silence. | 500 ms | 2022 discrete: summed probability of states where the non-active speaker has short near-future activity and the active speaker holds the last bin. The repo has this task commented out. |
| **Short vs Long (S/L)** | At a speaker onset: short = a BC onset as above; long = the onset of a shift whose new segment is ≥ 1 s (repo). Seamless VAP restates it as < 1.5 s vs ≥ 1.5 s. | First 200 ms of the onset | p_future of the onset speaker (low means short). |

**3. Scoring.**
- **VAP 2022:** a threshold per task (S/L, S-pred, BC-pred) is chosen in one pass over the validation set. Then **weighted F1** on test (weights = class proportions), averaged over **11 train/validation folds** (2,000/205 dialogues) with a fixed 135-dialogue Switchboard test set. ANOVA plus post-hoc t-tests.
  - Majority-class references: S/H .843; S/L .565; S-pred and BC-pred .333 (balanced by construction).
- **Repo:** probabilities rounded at 0.5, weighted F1 plus per-class accuracy, with holds subsampled to match shifts (`equal_hold_shift=True`).
- **Since 2024 (multilingual VAP, Seamless VAP):** **balanced accuracy**, because class ratios differ by corpus. Seamless VAP also subsamples pre-holds to pre-shift counts (10 seeds) and uses paired bootstrap CIs over test conversations.
- **Data-split drift.**
  - VAP 2022 tests on 135 Switchboard dialogues.
  - Wang et al., DualTurn and Talking Turns use 138 test sessions (2000:300:138).
  - DualTurn's fixed-split re-evaluation of the public VAP gives S/H wF1 .843, not .899.
- **Requirement for a new system.** State which variant is used (event parameters, read-out, metric, split). Report L_vap plus S/H, S/L, S-pred and BC-pred under the VAP-2022 parameters. Also report balanced accuracy, so the 2022 and 2024+ lines are both comparable. Seamless VAP's split is conversation-disjoint, not dyad-disjoint, which is an upper bound; a dyad-disjoint split is the stricter choice.

**4. Backchannel timing as a supervised task** (Yeah-Un-Oh; multilingual BC):
- Targets are BC onsets shifted 0.5 s earlier.
- **Frame-level F1 at 100-ms frames, threshold 0.5.**
- Reported per language. Context length matters: 1-s context costs 3–7 F1 points in en/zh.

**5. Agent-voice protocol (TTS cues, Ekstedt et al. 2023).** Weak Hold, Strong Hold, Early Yield and Late Yield percentages over synthesized statement + question turns with a normalised 400-ms pause, from P_now/P_fut of a stereo VAP that listens to the agent's audio.

**6. In-system protocols that sit beside VAP:**
- **Response time** (user end to system onset, non-interruption turns) and **interruption rate** (participant-annotated), within-subject (Skantze & Irfan 2025).
- **Full-Duplex-Bench v1/v1.5** run as a cascaded system (HiThink; Endpoint Anticipation; covered in `full-duplex-bench.md`).
- **eot-bench** false cut-off at a 300/600 ms mean-latency budget (VoxTurn).
- **Talking Turns** judge-agreement metrics (a)–(e).
- **TurnNat** paired-perturbation NLL.
- **Endpoint-anticipation** MRA/PAR/ERC/HEA.
- **TACT** twCRPS on a predictive FTO distribution, which suits a model that outputs a distribution.

## Conditioning inputs that exist

Every route I found by which something other than the two audio streams enters a turn-taking model. The method is stated as published.

1. **Additive projected per-frame features** (VAP 2022 mono). The VA bits (2-d) and the VA-history ratios over {−∞:60, 60:30, 30:10, 10:5, 5:0} s (5-d) are each linearly projected to 256 and added to the CPC frame vector. This is time-varying, but hand-defined. The stereo VAP dropped VA input.
2. **The agent's own audio as the second channel** (stereo VAP; Skantze & Irfan 2025).
   - The system's TTS output is the "partner" stream. Everything the agent voices conditions the user-side predictions frame by frame.
   - VAP's reading of the agent's own voice drives gaze aversion.
   - Noise-robust VAP and the 1-channel MaAI models zero or omit this channel.
   - The hierarchical EOT model restricts partner input to the +10/20/30-ms heads (through an 8-d adapter) and uses channel dropout against the "A ends because B starts" shortcut.
3. **Per-frame concatenation + linear projection** of a side vector to the audio feature:
   - Prompt-Guided VAP: a static text embedding (see `vap-turn-taking.md`);
   - Seamless VAP M1: the 182-d visual vector of *each* speaker, including the listener's own face, at 50 Hz.
4. **Cross-attention from a side stream** (Seamless VAP M2; MM-VAP early/late fusion). The side stream gets self-attention, cross-attends to audio, then audio cross-attends to it.
5. **Learned sigmoid gates** on the side stream: g = σ(W_g x + b_g), zero-initialised so g = 0.5 at start (Seamless VAP M5/M6, best models). Δ-features (deviation from the 3-frame mean) are added before gating.
6. **FiLM** of the trunk by a listener vector (Hafsati & Loughzali; see `vap-turn-taking.md`).
7. **Token embeddings in a text turn model:**
   - TurnGPT: speaker-id embedding added to word and position embeddings.
   - RC-TurnGPT: the **planned response** placed first, with a response-token embedding and the loss masked on it.
   - XTurnix: a **state token** `<|listening|>`/`<|speaking|>` in the system message, which also restricts the legal action set.
   - LiveKit: dialogue history only.
8. **Natural-language instructions or prompts in an LLM-based turn model:**
   - Wang et al.: task instruction selects a per-task binary head.
   - **LPS-TC: style instruction text**, verbalised from quantiles of per-conversation behavioural statistics. Changing it on fixed audio moves NTT latency over 1,520 → 490 ms and BC rate over 0 → 5.17/min.
   - ModeratorLM: an assigned role (abstract only).
   - Lla-VAP: VAP confidence verbalised into the Llama prompt.
   - Prompt-Guided VAP: a frozen sentence embedding, not tokens.
9. **A system-state conditioning input excluded from the loss** (HiThink: playback state). Removing it lowers the Full-Duplex-Bench average from 0.933 to 0.883.
10. **Auxiliary-head read-outs of the shared trunk, not inputs:**
    - backchannel timing and type heads (Yeah-Un-Oh; multilingual BC; MaAI `bc_2type`: reactive vs emotional);
    - nod type and kinematic heads (MaAI);
    - language ID (multilingual VAP: learned implicitly, the explicit head adds nothing);
    - DualTurn's 6-per-channel signals mapped to actions by a logistic-regression probe;
    - **contrastive form selection** of a pre-synthesised short response from the VAP feature (short-response selection; selection gradients detached).
11. **Policy hyper-parameters outside the model**, the usual deployed control knob:
    - per-language thresholds (LiveKit);
    - dwell 0.5 s, timeout ≤ 3 s, TurnGPT ≥ 0.2 prefetch (Skantze & Irfan);
    - threshold θ and horizon h (Endpoint Anticipation);
    - eot-bench's swept threshold / delay / timeout.
12. **Benchmark-side conditioning:** TACT gives systems a per-speaker memory profile; current systems are "nearly invariant" to it.

**What does not exist in what I read.**
- No turn-taking model takes a *learned, time-varying internal state of the agent* as an input.
- The time-varying side inputs that do exist are observed signals (VA history, the agent's own audio, either party's face features, playback state).
- Learned *conditioning vectors* are static per segment, per listener or per instruction (Prompt-Guided, FiLM, LPS-TC style, role).
- Seamless VAP explicitly lacks speaker or dyad conditioning and names it as future work.

**Cost and size at a glance** (none measured on Apple silicon):

| Model | Size | Measured cost |
|---|---|---|
| Hierarchical EOT | 1.14M | 1.5–2 ms per 10-ms frame, CPU |
| VAP (stereo) | 5.8M | Real-time CPU per `vap-turn-taking.md`; MaAI BC model real-time at 10 Hz on a Core Ultra 9 285K |
| Smart Turn v3 | 8M | ~10–65 ms per call |
| MM-VAP | 8.7M | – |
| Endpoint Anticipation | 25M + Mimi | No CPU timing given |
| LiveKit turn detector | 0.5B text | CPU, under 500 MB RAM |
| DualTurn | 0.5B + Mimi | 78 ms per 240-ms stride, CPU |
| Easy Turn | 850 MB | 263 ms on an RTX 4090 |
| VoxTurn | 0.8B | 8.3 ms per decision on GPU |
| LPS-TC | ~0.6B + Whisper-large encoder | GPU |
| HiThink Turn | 1.7B | GPU |

## Sources

- Ekstedt, Skantze. TurnGPT. Findings of EMNLP 2020. https://arxiv.org/abs/2010.10874
- Ekstedt, Skantze. Voice Activity Projection. Interspeech 2022. https://arxiv.org/abs/2205.09812 (§§3–5 re-read)
- Ekstedt, Skantze. How Much Does Prosody Help Turn-taking? SIGDIAL 2022. https://arxiv.org/abs/2209.05161
- Jiang, Ekstedt, Skantze. Response-conditioned Turn-taking Prediction. 2023. https://arxiv.org/abs/2305.02036
- Ekstedt, Wang, Székely, Gustafson, Skantze. Automatic Evaluation of Turn-taking Cues in Conversational Speech Synthesis. Interspeech 2023. https://arxiv.org/abs/2305.17971
- Inoue, Jiang, Ekstedt, Kawahara, Skantze. Multilingual Turn-taking Prediction Using Voice Activity Projection. LREC-COLING 2024. https://arxiv.org/abs/2403.06487
- Wang et al. Turn-taking and Backchannel Prediction with Acoustic and Large Language Model Fusion. ICASSP 2024. https://arxiv.org/abs/2401.14717
- Jeon, Guintu, Sahni. Lla-VAP. 2024. https://arxiv.org/abs/2412.18061
- Skantze, Irfan. Applying General Turn-taking Models to Conversational Human-Robot Interaction. HRI 2025. https://arxiv.org/abs/2501.08946
- Inoue, Okafuji, Baba, Ohira, Hyodo, Kawahara. A Noise-Robust Turn-Taking System for Real-World Dialogue Robots. https://arxiv.org/abs/2503.06241
- Arora et al. Talking Turns. ICLR 2025. https://arxiv.org/abs/2503.01174
- O'Connor Russell, Harte. Visual Cues Enhance Predictive Turn-Taking for Two-Party Human Interaction. Findings of ACL 2025. https://arxiv.org/abs/2505.21043
- Li et al. Easy Turn. https://arxiv.org/abs/2509.23938
- Inoue et al. Multilingual and Continuous Backchannel Prediction: A Cross-lingual Study. https://arxiv.org/abs/2512.14085
- Rajaa. DualTurn. https://arxiv.org/abs/2603.08216
- A Hierarchical End-of-Turn Model with Primary Speaker Segmentation for Real-Time Conversational AI. https://arxiv.org/abs/2603.13379
- Endpoint Anticipation for Low-Latency Spoken Dialogue. https://arxiv.org/abs/2606.13450
- Zhang, Thebaud, Tinchev, Ravichandran, Moro-Velázquez. TurnNat. https://arxiv.org/abs/2607.01345
- Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework (LPS-TC, WildTurn). https://arxiv.org/abs/2608.28630
- Berner, Cavalcanti, Åström, Skantze. Exploring Multimodal Turn-Taking Cues in Face-to-Face Conversation using Voice Activity Projection. https://arxiv.org/abs/2609.14666
- HiThink Turn. https://arxiv.org/abs/2609.34096
- TACT: Neither Silence nor Overlap Is Failure. https://arxiv.org/abs/2609.27372 (partly read)
- XTurnix. https://arxiv.org/abs/2610.04400
- VoxTurn. https://arxiv.org/abs/2610.21150 (partly read)
- Ohnaka, Onishi, Yoshino. Real-time Short-Response Selection for Spoken Dialogue Systems. https://arxiv.org/abs/2611.09057
- MuVAP. https://arxiv.org/abs/2606.16731 (partly read)
- Abstract only: https://arxiv.org/abs/2507.07518 · https://arxiv.org/abs/2506.03980 · https://arxiv.org/abs/2601.13835 · https://arxiv.org/abs/2609.11066 · https://arxiv.org/abs/2610.39742 · https://arxiv.org/abs/2603.25434 · https://arxiv.org/abs/2607.20460 · https://arxiv.org/abs/2606.13544 · https://arxiv.org/abs/2603.26515 · https://arxiv.org/abs/2611.19484 · https://arxiv.org/abs/2611.13957 · https://arxiv.org/abs/2605.02672
- Code and model cards: https://github.com/ErikEkstedt/VoiceActivityProjection (README, vap/events.py, vap/objective.py, vap/train.py) · https://github.com/MaAI-Kyoto/MaAI (README and readme/*.md) · https://github.com/pipecat-ai/smart-turn (README) · https://huggingface.co/pipecat-ai/smart-turn-v3 · https://huggingface.co/livekit/turn-detector · https://huggingface.co/kyutai/stt-1b-en_fr (only for its Mimi 12.5 Hz encoder)
