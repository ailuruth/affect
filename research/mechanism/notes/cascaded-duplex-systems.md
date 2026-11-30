# Cascaded and semi-cascaded full-duplex dialogue systems, 2023–2026: where the duplex decision lives, how backchannels are made, what conditions timing and tone

**What I read (2026-12-01):** all from arXiv PDFs (pdftotext). For tables that came out garbled I used the arXiv HTML. Unless a section says otherwise, I read the full text up to the references.
- **The 2025 systems:** FireRedChat 2509.06502v1; FlexDuo 2502.13472v2; ChipChat 2509.00078v2.
- **Freeze-Omni 2411.00774v5:** §1–2 and the duplex, latency and configuration passages only. Its training-stage details I only skimmed.
- **2025–2026 cascaded systems and turn modules:** X-Talk 2512.18706v2; SoulX-Duplug 2603.14877v1; Easy Turn 2509.23938v1; FastTurn 2604.01897v7; DuplexCascade 2603.09180v1 (plus HTML Table 1); Unit-Based Agent 2601.20230v2; Voice-Light 2609.20995v1; LLM-enhanced dialogue management (Tencent semantic VAD) 2502.14145v3.
- **Turn-state predictors:**
  - HiThink Turn 2609.34096v1 (abstract, method and HTML tables; the body only as grep hits);
  - X2-Turn 2608.10878v3 (abstract, introduction, grep hits and HTML tables);
  - TurnFSM 2609.04240v1 (abstract, introduction, grep hits).
- **LLM control-token systems:**
  - MThreads neural FSM 2405.19487v2 (abstract and grep hits);
  - Decoupled-data FSM 2609.03321v1 (abstract, introduction, §4.1–4.2 passages, HTML tables);
  - "An LLM Is All You Need" 2611.14774v1 (abstract, introduction, Table 1–7 via HTML, appendix passages).
- **Peripheral, abstract plus targeted passages:** PersonaKit 2605.06007v1 (read in full, short); DSM / Kyutai 2509.08753v2; Semantic VAD 2305.12450v1; SpeculativeETD 2503.23439v2; DuplexJev 2610.02638v1; KABURI-TTS 2609.07200v1; ELLSA 2 2610.21452v1; "Controlling Backchannels" 2609.29418v1; FD-VAD 2609.35791v1.
- **HumDial challenge 2601.05564v2:** read in full.
- **Not opened:** demo pages, GitHub repositories, MinMo, VITA, Phoenix-VAD, TEN/LiveKit/Pipecat documentation.
- **Already covered elsewhere, not repeated here:**
  - full-duplex-survey-2026.md (the L0–L3 taxonomy and FSM);
  - full-duplex-bench.md (the FDB protocol and the MiniCPM/Freeze-Omni rows);
  - fd-bench.md;
  - fast-slow-dialogue-agents.md (RelayS2S, SALMONN-duo, MoshiRAG and others);
  - vap-turn-taking.md;
  - steerduplex-2026.md and personaplex-2026.md.

**Conventions used throughout:**
- **Notation.** TOR = take-over rate. RL = response latency. SL = stop latency. RsR = resume rate after a user backchannel. RpR = respond rate after a user interruption (FDB v1.5). Latencies are in seconds unless marked ms.
- **Labels.** "Not stated" means I looked and the paper does not say. "General knowledge, not read" marks content from memory.

---

## FireRedChat (Xiaohongshu, 2509.06502, Sep 2025): pVAD + BERT end-of-turn, cascaded and semi-cascaded

**Modules.** There are three parts: a turn-taking controller, an interaction module, and a dialogue manager.
- **Turn-taking controller:**
  - a streaming *personalised VAD* (pVAD);
  - a semantic end-of-turn (EoT) classifier.
- **Interaction module, cascaded variant:** FireRedASR, then Qwen2.5 (7B-Instruct in the evaluation), then FireRedTTS-1s (streaming).
- **Interaction module, semi-cascaded variant:**
  - an in-house AudioLLM with the Qwen2-Audio architecture, trained from scratch on ASR, SER, acoustic-scene, vocal-sound and captioning data, plus 250k TTS-synthesised dialogues;
  - FireRedTTS-2.
- **Dialogue manager:** Dify, for tools and context. Tool output is prefixed "You may refer to the following content:".

**Duplex decision.**
- **pVAD.** Mel features go through causal convolutions. An ECAPA-TDNN target-speaker embedding is concatenated on the channel axis. Then come a GRU and a per-10 ms speaking probability.
  - Training data: 2,000 h of clean Mandarin and English, mixed 50/50 with an interfering speaker or noise at 0–30 dB SNR.
  - **Whenever the primary speaker is detected, TTS playback is suspended immediately.**
  - pVAD only timestamps. Downstream modules receive the *original*, non-denoised audio, so that paralinguistics survive.
- **EoT.** A BERT-base-multilingual classifier (170M) decides "continue vs stop" on the concatenated ASR hypotheses so far. It was trained on ~830k text instances: partial spans as "unfinished", full utterances as "finished".
- **No backchannel class and no system-initiated interruption.** The paper's footnote says "full duplex" here means the user can interrupt the agent.

**Backchannels and interruptions.** The system produces no backchannels. A user barge-in means halting TTS.

**Prosody and style.**
- In the semi-cascaded variant, FireRedTTS-2 "re-condition[s] on the user's speech during synthesis to produce emotionally consistent, context-aware responses". It was trained on 1.1M h of single-sentence speech, then 300k h of dialogue, then fine-tuned on signature timbres.
- The cascaded variant has no style control beyond the timbre.

**Evaluation and latency.**
- **Barge-in** (1,000 zh + 1,000 en utterances; noise at 5 dB, a secondary speaker at 20 dB):

  | System | T90 (ms) | False barge-in |
  |---|---|---|
  | LiveKit | 140 | 33.4% |
  | TEN | 90 | 78.1% |
  | FireRedChat | 170 | 10.2% |

- **EoT accuracy on the TEN turn-detection test set (zh / en):**

  | System | Size | zh | en |
  |---|---|---|---|
  | FireRedChat | 170M | 96.0 | 94.9 |
  | LiveKit | 373M | 70.8 | 86.2 |
  | TEN | 7B | 95.8 | 94.4 |

- **End-of-input to first audio** (25 utterances, screen-recorded, phone client):

  | System | P50 (s) | P95 (s) |
  |---|---|---|
  | FireRedChat | 2.341 | 3.015 |
  | DouBao | 2.075 | 2.407 |
  | Ten | 3.375 | 3.802 |
  | LiveKit | 3.598 | 4.649 |

- **Hardware:** not stated. **Benchmark:** no Full-Duplex-Bench.

**Persona, emotion or state conditioning.** Speaker identity only (the pVAD embedding). The only emotion route is the semi-cascaded TTS conditioning on the user's audio.

## FlexDuo (Kuaishou, 2502.13472, Feb 2025): a pluggable 7B audio-LLM controller with an explicit Idle state

**Modules.**
- A **context manager**, a **state manager** and a **sliding window** sit in front of any half-duplex speech LLM. They were tested with GLM-4-Voice and MiniCPM-o.
- The controller is **Qwen2-Audio-7B-Instruct** with a frozen audio encoder. The LLM was fine-tuned with special action tokens on 8×H800, 40k steps.

**Duplex decision.**
- **Rate and inputs.** Every **120 ms** it emits one of seven FSM actions. The inputs are the dialogue history C, the previous state S_{t−1} and the window W_t: π_t = F(C, S_{t−1}, W_t).
- **The seven actions:**
  - K.S keep speaking;
  - K.L keep listening;
  - K.I keep idling (noise, *user backchannels* or third-party speech);
  - S2L, the user interrupts;
  - S2I, the assistant finishes;
  - L2S, the assistant "responds to or interrupts the user";
  - I2L.
- **Window.** It accumulates while in Listen; otherwise it slides with w = 4 chunks.
- **Idle filters audio.** Backchannels and third-party audio do not reach the half-duplex LLM's context.

**Labels.**
- Built from Fisher: 671 h English, 263 h Chinese. VAD gives IPUs, merged when the gap is under 160 ms.
- IPUs fully overlapped by the other speaker are labelled backchannels. GPT-4o filters third-party segments (84% human acceptance).
- Assistant take-overs are placed strictly after the user's turn ends.
- **Listening is marked 500 ms after the user's onset**, to leave semantic-judgement latency.

**Backchannels and interruptions.** User backchannels are absorbed into Idle. **Agent backchannels are not produced.**

**Prosody.** Not addressed.

**Evaluation (English Fisher test).**
- **Turn-taking F1@1/5/10 frames:**

  | System | Assistant | User |
  |---|---|---|
  | FlexDuo | 0.68 / 0.91 / 0.93 | 0.89 / 1.0 / 1.0 |
  | VAD + same LLM | 0.0 / 1.0 / 1.0 | 0.64 / 0.96 / 0.98 |

- **Combined turn-taking and false-interruption rate:** FlexDuo 0.79 and 0.30; VAD 0.32 and 0.53.
- **Idle ablation:** without Idle, combined turn-taking drops to 0.63 and false interruption rises to 0.44.
- **Conditional perplexity:** EN 28.94 vs 64.32 for VAD; ZH 44.45 vs 63.51.
- **Mean response latency:** 343.47 ms, against a 500 ms VAD threshold.
- **Hardware and benchmark:** inference hardware not stated; no FDB.

**State conditioning.** Only the FSM's own previous state.

## ChipChat (Apple, 2509.00078v2, Aug 2025 / Jul 2026): fully on-device cascade in MLX on Apple silicon

**Modules.** All run as separate processes over RabbitMQ:
- **Streaming ASR:** CTC Transformer with 4-expert MoE, ~650M parameters, causal, KV cache, batched 16 frames.
- **Speaker model:** diarization. It enrols on the first 3 s, then uses a 1.5 s sliding window and runs only when more than 20% of the window is speech.
- **Dialogue LLM "with state-action" (SAGE, arXiv 2503.03040):** Mixtral 8×7B, 45B total parameters. MLX-LM with a rotating KV cache and the prompt pre-encoded.
- **TTS:** SpeakStream, a 300M decoder over dMel at 40 Hz. It starts after 5 words and resets per sentence.
- **Vocoder:** VocStream, a causal ParallelWaveGAN of 13M.

**Duplex decision.**
- The **ASR doubles as the VAD**. When it detects "a non-silence token", it "instantaneously signals all downstream components to halt generation".
- The audio player reports the n-gram being spoken at the cut. The **LLM then clears its KV cache of generated-but-unvocalised text.**
- Interruption sensitivity is "a configurable parameter that controls the pause duration". The LLM waits on a 100–400 ms pause (Table I).
- No learned end-of-turn model, no backchannel class.

**Backchannels.** None.

**Prosody.**
- A pre-encoded audio prefix per sentence keeps style consistent. Short prefixes end in pauses so the first frame is phonetic.
- No emotion control of TTS is described.

**Latency and hardware (Table I, Mac Studio M2 Ultra, 192 GB, 2023).** Cumulative total:
- mel at 11 ms;
- ASR at 165–175 ms;
- LLM states at ~560 ms;
- LLM first token ~576 ms;
- TTS ~880 ms;
- vocoder and player ~920 ms.

A naive PyTorch version took more than 4 s. **These are the only Apple-silicon end-to-end numbers I found.** They are on an M2 Ultra with 192 GB running a 45B LLM, so they do not transfer to an M1 Pro 16 GB.

**Evaluation.** No turn-taking or duplex benchmark, and no quality evaluation in the paper.

**State conditioning (the one example of an "internal state" in a cascade).**
- The LLM, following SAGE, "first infers the user's motivation and emotion, then … predicts the agent's motivation and emotion, and finally … the agent's response".
- The states are written as **text by the LLM** and shown in a Gradio viewer.
- Whether they reach the TTS is not stated. I saw no such path.

## Freeze-Omni (2411.00774, Nov 2024; ICML 2025): semi-cascaded, frozen LLM with a chunk-state head

**Modules.**
- A streaming speech encoder: ~350M parameters, 24-layer Transformer, 12.5 Hz output.
- A **frozen Qwen2-7B-Instruct**.
- A speech decoder: NAR-prefix plus AR, 4-layer Llama blocks each, ~120M total, over a single-codebook TiCodec at 40 Hz, 24 kHz output.

**Duplex decision.**
- Acoustic **Silero VAD** detects the onset. Audio then goes chunk by chunk into the LLM.
- A classification layer after the last LLM layer predicts at the **last frame of each chunk** one of three states: 0 = keep receiving; 1 = end of speech, interrupt and generate; 2 = end of speech, no interruption.
- It is trained multi-task with the LLM loss, in stage 3.
- A "model as a server" pool schedules chunks to idle model replicas, so there is no fixed monitor/generator pair.

**Backchannels.** None generated. User backchannels go through VAD (see below).

**Prosody.** Speech is decoded from the LLM's hidden states. "To change the style of the LLM's response … fine-tune the LLM with text data in the corresponding style". No emotion or prosody control.

**Latency.**
- Non-statistical latency (from the real endpoint to the state output) is about 1–2 encoder chunks, **160–320 ms**.
- With 200–300 ms of network, it is about **1.2 s** average in real use. GPU not stated, beyond "8 GPUs" for training.

**FDB numbers.** Freeze-Omni is the standard cascaded-like baseline on FDB (full-duplex-bench.md). Its v1 row as reproduced by DuplexCascade:
- pause TOR 0.642 synthetic / 0.481 Candor;
- backchannel TOR 0.636, Freq 0.001, JSD 0.997;
- smooth turn TOR 0.336, latency 0.953;
- interruption TOR 0.867, latency 1.409.

FlexDuo notes that Freeze-Omni's "user-related metric results are consistent with those of VAD-controlled systems".

## X-Talk (SJTU X-LANCE et al., 2512.18706v2, Dec 2025 / Nov 2026): an event-bus modular framework, rules for false interruptions, the LLM picks the TTS emotion

**Modules.** Client and server share a publish/subscribe event bus. Integrated models (Table 1):
- **Front end:** FastEnhancer and Silero VAD, client-side.
- **Speech understanding:**
  - ASR: SenseVoice, Paraformer, Qwen3-ASR-Flash;
  - Qwen3-Omni-Captioner, called on a 15 s rolling buffer and injected into the **system prompt**;
  - WeSpeaker ResNet34 speaker ID with an EMA-updated voiceprint;
  - **emotion2vec** for paralinguistics.
- **LLM:** any OpenAI-compatible endpoint, with LangChain tools.
- **TTS:** IndexTTS 1.5/2, CosyVoice-3-Flash, GPT-SoVITS, ElevenLabs, Edge TTS.

**Duplex decision.**
- The client VAD **pauses playback immediately on speech**, followed by "lightweight semantic verification". If the barge-in is not confirmed, playback resumes.
- The end of utterance is a **500 ms silence threshold**.
- **False-interruption rules:**
  - audio under 0.5 s is a false interruption;
  - so is empty ASR output or a single letter or digit;
  - so is a transcript made only of words on a filler-word list.
- **"False Interruption Tolerance through Rules"** is the section title.

**Backchannels.** None generated. During tool latency the system "injects short phatic utterances (e.g., 'Let me check this for you…')".

**Prosody and style.** Two LLM tools:
- **Timbre Switching** maps the requested voice to a reference audio.
- **Emotion Switching:**
  - for a TTS without native emotion control, the system switches between "pre-defined emotional reference audio prompts within the same voice profile";
  - for one with native control (IndexTTS 2), "the LLM directly modifies the emotion vectors".
  - "By treating the TTS engine as a controllable tool, the LLM can adjust prosody and emotional expression on-the-fly."

**Latency.** 4×RTX 4090, Qwen3-30B-A3B quantised, IndexTTS 1.5, excluding the 500 ms VAD threshold:
- 264–610 ms with streaming ASR for 5–60 s inputs;
- 635–3,798 ms with offline SenseVoice.

**Benchmarks.** None.

## SoulX-Duplug (Soul AI Lab / SJTU, 2603.14877, Mar 2026): a 0.6B streaming state predictor with joint ASR, plugged into Qwen2.5-7B + IndexTTS-1.5

**Module.**
- GLM-4-Voice tokenizer (12.5 Hz, frozen) into a **Qwen3-0.6B** backbone.
- Per **160 ms chunk** it encodes 960 ms look-back and 40 ms look-ahead, then emits ASR tokens T_t, then a state token S_t (interleaved A, T, S).
- **Five states:** `user_idle`, `user_nonidle`, `user_backchannel`, `user_complete`, `user_incomplete`.
- **Training:**
  1. non-streaming ASR;
  2. streaming ASR;
  3. state SFT with LoRA r = 32.
- **Data:** ~47k h zh and ~31k h en of ASR data. State data is Fisher (thousand-hour level) for en and a ten-thousand-hour in-house corpus for zh, with states labelled by Qwen2.5-72B.
- **Inference uses teacher-forced external ASR** (SenseVoice Small for en, Paraformer for zh). Without it, Easy Turn zh accuracy drops from 84.33 to 73.50.

**Latency.**
- Theoretical average 80 + 160 = 240 ms.
- Measured inside the system: **205 ms en / 295 ms zh** (FlexDuo 343 ms; VAD 500 ms).
- Measured on one L20 GPU (simulated streaming). Training on H20.

**Backchannels.** User backchannels are recognised. **Agent backchannels are not generated** by the system built on it.

**FDB v1/v1.5, English** (a cascaded system: SoulX-Duplug + Qwen2.5-7B-Instruct + IndexTTS-1.5):

| Metric | SoulX-Duplug system |
|---|---|
| Pause TOR (↓, mean of synthetic and Candor) | 0.352 |
| Turn-taking TOR | 0.933 |
| Turn-taking RL | 0.511 |
| User-backchannel RsR | 0.740 |
| Interruption v1 TOR | 0.970 |
| Interruption v1 RL | 0.773 |
| Interruption v1.5 RpR | 0.770 |
| Interruption v1.5 SL | 0.450 |
| Interruption v1.5 RL | 1.030 |
| Overall accuracy | 0.812 |
| Mean latency | 0.691 |

They also built a Chinese FDB ("Full-Duplex-Bench-Zh": 155 / 239 / 199 / 161 samples). There SoulX-Duplug scores 0.916 against Freeze-Omni's 0.745.

**The authors' trade-off remark:** "models with high Resume Rates tend to exhibit longer stop latency … GPT-4o … stop latency of 0.23 s but … Resume Rate of 0.7".

## Easy Turn (ASLP-NPU, 2509.23938, Sep 2025): 4-class audio+ASR turn detector and a 1,145 h corpus

**Model.**
- Whisper-Medium encoder, then an adaptor (3 conv + 4 Transformer layers), then **Qwen2.5-0.5B-Instruct**. Total 850M.
- "ASR + Turn-Detection" paradigm: it outputs the transcript, then a label.
- **Four states:**
  - complete;
  - incomplete;
  - backchannel;
  - **wait** ("shut up", "please stop": an explicit stop request).
- Utterance-level, not streaming: it needs an external VAD segment.

**Corpus.** Total 1,145 h:
- real: MagicData-RAMC, cross-annotated by Qwen2.5-32B and TEN;
- synthetic: DeepSeek-V3 / Qwen2.5-72B text rendered with CosyVoice 2.
- Test set: 300/300/100/100, half real and half synthetic.

**Results on one RTX 4090:**

| Model | Size | Latency | Memory | Complete | Incomplete | Backchannel | Wait |
|---|---|---|---|---|---|---|---|
| Easy Turn | 850M | 263 ms | 2,559 MB | 96.33 | 97.67 | 91 | 98 |
| Paraformer + TEN | 7.2B | 204 ms | 15.4 GB | 86.67 | 89.3 | – | 91 |
| Smart Turn V2 | 95M | 27 ms | 370 MB | 78.67 | 62 | – | – |

Mandarin only.

## FastTurn (2604.01897v7, Apr 2026): streaming CTC + Qwen3-0.6B + acoustic fusion

**Model.** Three variants, built up in steps:
- **FastTurn-Cascaded:** a Conformer encoder (12 layers, ~80M) with a CTC prompt feeding Qwen3-0.6B.
- **FastTurn-Semantic:** adds encoder features through a 4-layer, 24M "LLM adapter".
- **FastTurn-Unified:** fuses intermediate Conformer states (via a 4-layer, 24M acoustic adapter) with the LLM hidden states. A 3-layer MLP turn head predicts complete / incomplete / backchannel / wait.
- **Training:** four stages. Prompt dropout with p < 0.5 on the CTC text. 8×A6000.
- **Data:** the Easy Turn train set plus internal and synthetic (IndexTTS2) data.

**FastTurn test set.** Real dual-channel human dialogue with emotion, overlap and backchannel annotations:
- 14,709 complete, 3,643 incomplete and 3,080 backchannel samples (all real);
- 1,000 synthetic wait samples.

**Results.**
- **Parameters and latency:** FastTurn-Unified ~700M at ~120–139 ms average latency across three test sets, against Easy Turn's 850M at 297–688 ms.
- **Complete-class accuracy on the FastTurn test set:** 81.64 vs Easy Turn 80.10.
- **Overall accuracy on the FastTurn set:** 79.62 vs 78.05.
- **Unreliable cells:** other per-class cells were garbled in extraction, so I do not quote them.
- **The authors' summary:** the semantics-only routes (Paraformer + TEN, FastTurn-Cascaded) do poorly on real overlapped speech. Acoustic–semantic fusion is needed.

## Tencent "LLM-Enhanced Dialogue Management" (2502.14145v3) and Alibaba "Semantic VAD" (2305.12450)

**Tencent pipeline.** AEC, then a speaker- and distance-aware acoustic VAD, then ASR, then a **semantic VAD**: a Hunyuan **0.5B** LLM fine-tuned as the dialogue manager.
- **Four control tokens:** `<|C-L|>`, `<|S-S|>`, `<|S-L|>`, `<|C-S|>`.
- It runs at "short intervals". The core dialogue engine, a larger LLM, is invoked only on `<|S-S|>`.
- **"Fake INT"** (backchannel, speech to others) keeps speaking. **"Real INT"** stops.
- **Data:** 11,990 synthetic Chinese conversations (80,338 rounds), generated by the Yuanbao LLM from 200 topics × 10 personas.
- **Results:**
  - synthetic test, 4,000 samples: accuracy 0.9785;
  - real recordings: accuracy 0.935–0.971 against acoustic-VAD thresholds of 300–1,800 ms.
- **Only user-initiated interruptions are allowed**, by design.

**Alibaba Semantic VAD (2023).** A frame-level VAD with an added punctuation-prediction task, an "artificial endpoint" class and an ASR-related semantic loss. It gives a −53.3% average latency against a traditional VAD (internal data).

## DuplexCascade (SB Intuitions, 2603.09180, Mar 2026): VAD-free micro-turns, control tokens in a LoRA'd 7B text LLM, canned backchannel clips

**Pipeline.**
- Streaming **DSM-ASR** (Kyutai). Its partial text is flushed every **Δt = 0.6 s** into a user "micro-turn".
- **Qwen2-7B-Instruct**, LoRA r = 16 on q/v, with new token embeddings and the head trained. It emits a system micro-turn of at most 10 tokens or a control token, which goes to streaming **DSM-TTS**.
- **Tokens:**
  - `<no voice>`;
  - `<user is speaking>`;
  - `<user finish speaking>` followed by content;
  - `<user is interrupting>`;
  - `<user backchannel>` (continue);
  - `<user is thinking>`;
  - `<system backchannel>`.
- **Training data:** 50k UltraChat text dialogues turned into micro-turns, with simulated pauses (p = 0.10), interruptions (p = 0.30), user backchannels (p = 0.01) and thinking silences (1–20 micro-turns).
- Qwen2-72B inserts `<BC/>` markers for system-backchannel supervision.
- Class weights range from 1 to 10.
- 5k steps on 8×H100, about 5 h.

**Backchannels.** "Once the LLM outputs `<system backchannel>`, we immediately play a **pre-synthesised backchannel audio clip (sampled at random)**." So the timing comes from the LLM and the form is canned.

**FDB v1** (paper Table 1, from HTML; synthetic / Candor where two values are given):

| | Pause TOR↓ | BC TOR↓ | BC Freq↑ | BC JSD↓ | Smooth TOR↑ | Smooth lat. | Int. TOR↑ | GPT-4o↑ | Int. lat. | Avg acc |
|---|---|---|---|---|---|---|---|---|---|---|
| DuplexCascade | 0.058 / 0.222 | 0.218 | 0.009 | 0.949 | 0.832 | 1.724 | 0.955 | 4.016 | 1.225 | 0.858 |
| DuplexCascade-β (with system BC) | 0.343 / 0.458 | 0.309 | 0.034 | 0.811 | 0.899 | 0.567 | 0.950 | 4.011 | 0.850 | 0.748 |
| PersonaPlex (for reference) | 0.358 / 0.431 | 0.273 | 0.042 | 0.662 | 0.908 | 0.170 | 0.950 | 4.290 | 0.240 | 0.759 |

**Other results.**
- **Micro-turn length Δt:** accuracy peaks at Δt = 1.2 s, while latency rises monotonically with Δt.
- **VoiceBench overall:** 65.4–65.8, against Freeze-Omni 55.2 and the naive DSM-ASR + Qwen2-7B pipeline 69.66.
- **Inference hardware:** not stated.

## Unit-Based Agent (team "Badcat", 2601.20230, Jan 2026): train-free semi-cascade, Qwen3-Omni decides continue/switch

**Pipeline.**
- Silero VAD and optional CAM++ speaker verification.
- Asynchronous Paraformer ASR, used only as cached context.
- **Qwen3-Omni** is prompted per state to output **continue** or **switch**:
  - in Listen: incomplete → continue, complete → switch;
  - in Speak: backchannel → continue, interruption → switch.
- Responses are synthesised by IndexTTS 1.5 (vLLM).
- No training at all.
- Run on 2×A100.

**HumDial Track II.**
- **Test:** interruption 89.7, rejection 57.8, total delay 1.632 s; **2nd place**, final score 73.5.
- **Baseline:** 80.2 / 45.6 / 2.436 s.

## Voice-Light (2609.20995, Sep 2026): Kyutai TTS cascade with a 183k-parameter causal adapter, and an honest negative result

**Runtime.**
- Browser 16 kHz PCM over a WebSocket.
- Silero onset.
- Persistent **Nemotron Speech Streaming 0.6B** (cache-aware FastConformer-RNNT).
- A **causal adapter (~183k trainable parameters)**:
  - taps encoder layers 6/12/18/24 at **80 ms** frames;
  - projects each tap to 32 dimensions and fuses to 64;
  - applies causal depthwise convolutions;
  - **is combined with the assistant-speaking state**;
  - ends in a 64-unit GRU.
- The adapter's heads:
  - completion/yield;
  - interaction events (floor take, *non-floor feedback*);
  - future activity.
- Qwen3-4B with typed tools.
- **Kyutai TTS** on a dedicated GPU (2×A10 in production).

**Controller.** A hybrid of learned evidence and fixed rules:
- **Onset is reversible.** The browser fades to −15 dB over 450 ms and pauses by 500 ms.
- Floor-take above 0.82 commits cancellation. Non-floor feedback above 0.82 resumes the same generation.
- Sustained speech commits floor-taking after 900 ms.
- Speculative generation opens 80–160 ms into the silence. It stays private until ASR revisions permit promotion.
- **History includes only audio the browser confirms it rendered.**

**Results.**
- **Locked real-conversation test** (1,673 silence candidates; 11 conversations; only 37 HOLD cases):

  | Policy | EOT recall | False cutoffs |
  |---|---|---|
  | Learned (historical checkpoint) | 12.53% | 2.70% |
  | **Silero timing policy** | **95.60%** | 2.70% |
  | LiveKit | 91.50% | – |

- **Synthetic-to-human transfer of completion:** AUROC 0.926 on synthetic data, 0.565 on human data, 0.597 after human fine-tuning.
- **The deployed system keeps the hybrid controller.**
- **Latency** (36 turns, one operator): median final-VAD to first server audio **758 ms** (range 528–1,652). Kyutai first-word-to-PCM was 346–353 ms on a dedicated GPU.
- **Backchannels:** none generated.

## X2-Turn (X Square Robot, 2608.10878v3): frame-synchronous turn head on Voxtral Realtime

**Model.**
- Voxtral-Mini-4B-Realtime, a delayed-streams ASR that emits one token every 80 ms at 12.5 Hz.
- A **parallel turn-state head** shares the decoder representations, at target delay τ = 480 ms.
- Labels are projected onto the 80 ms token timeline, anchored at word onsets.

**EasyTurn results.**
- **zh:** complete 91.0, incomplete 93.0, backchannel 96.0, latency 288 ms.
- **en:** complete 92.1, incomplete 84.6, latency 225 ms.
- **τ = 320 ms:** 65 ms latency in English, at 85.1 average.

**FDB, English** (cascaded system as in SoulX-Duplug):

| Metric | X2-Turn system |
|---|---|
| Pause TOR | 0.224 |
| Turn-taking TOR / RL | 0.807 / 0.901 |
| Backchannel RsR | 0.925 |
| Interruption v1 TOR / RL | 0.935 / 0.659 |
| Interruption v1.5 RpR / SL / RL | 0.855 / 0.574 / 0.942 |
| Accuracy | 0.860 |
| Latency | 0.769 |

## HiThink Turn (2609.34096, Sep 2026): turn states conditioned on the system's playback state

**Model.** Qwen3-ASR-1.7B with LoRA, using **240 ms chunks**. Eight labels on three axes:
- **audio:** noise, incomplete, complete-without-response-intent;
- **user intent:** response, backchannel, interruption;
- **system:** speaking, listening.

**Conditioning and supervision.**
- **The system playback state is given as conditioning input and excluded from the loss.**
- "Minimal intent-sufficient prefix" labels come from LLM judgements plus alignment, so an interruption can fire before the user's utterance is complete.

**FDB v1–v1.5 (cascaded system as in SoulX-Duplug).**

| Metric | HiThink Turn |
|---|---|
| Pause TOR | 0.234 |
| Turn-taking TOR / RL | 0.958 / 0.625 |
| Backchannel RsR | 0.959 |
| Interruption v1 TOR | 1.000 |
| RpR | 0.980 |
| SL | 1.322 |
| Overall | **0.933** |

- **Without the system-state input:** overall 0.883.
- **Non-target speech (FDB v1.5) resume:** background 0.600, talk-to-others 0.870.
- **Intent-prefix triggering:** interruption success rises from 89% to 98%, and mean stop latency falls by 60.9%.
- **Hardware:** trained on 8×H100.

## TurnFSM (Huawei / Tsinghua, 2609.04240): streaming semantic VAD and rejection as first-order FSM states in one LLM

**Model.**
- A streaming audio encoder (25 Hz) feeds Qwen2.5-7B-Instruct, with decisions **every 80 ms**.
- First it decides Submit vs Wait (semantic completeness). After Submit, it decides Accept vs Reject (whether the input is valid and intent-bearing).
- A "first-order state transition" conditions only on S_{t−1}, so state tokens do not accumulate.

**Results.** It is reported as better than a binary-head baseline and competitive with single-task models. I did not extract the numbers.

## Neural FSM (MThreads, 2405.19487, NeurIPS 2024) and the decoupled-data FSM (Kyoto, 2609.03321, Sep 2026)

**NFSM.**
- **Llama-3-8B-Instruct** fine-tuned on a serialised "tape". Streaming ASR results arrive in **640 ms chunks** (U2++ Conformer). The motor module is XTTS-v2.
- The LLM emits text or a control token for a two-state SPEAK/LISTEN machine. **It can start responding, wait, or interrupt the user.**
- In simulation, more than 50% of responses come within 500 ms, about 3× lower average latency than half-duplex. Interruption precision is 8% above the best commercial system.

**Decoupled FSM.**
- It keeps the NFSM tape but learns turn-taking from **real human–human dialogue** (Fisher and Switchboard, 4:1), converted by rule-based event mapping. It learns semantics from restyled ShareGPT text.
- A "Source-Aware Calibrated" loss handles the long-tailed state tokens.
- **Qwen3-4B.** Perception is SimulStreaming or Silero + Faster-Whisper (Whisper-Turbo).
- **The motor module is Kokoro TTS**, on clause-level resegmented text, chosen for time-to-first-audio.
- Backchannels are agent text tokens on the tape, learned from human–human data and spoken by Kokoro.

**FDB results.**
- **v1:**
  - pause TOR 0.825 / 0.653 (poor);
  - backchannel TOR 0.127, **Freq 0.119**, JSD 0.764;
  - smooth TOR 0.891, latency 0.181;
  - interruption TOR 0.875, GPT-4o 3.589, latency 0.579.
- **v1.5:** user-backchannel RESUME 0.98, interruption RESPOND 0.69.
- **Inference hardware:** not stated.

## "An LLM Is All You Need" (AveraLabs, 2611.14774, Nov 2026): thinker–talker on an 80 ms clock, frozen Qwen3-Omni

**Model.**
- **Thinker:** frozen Qwen3-Omni-30B-A3B thinker, plus adapters, 17 new token embeddings, an audio adapter and a channel-fusion layer (97M trained parameters).
- **Every 80 ms frame it emits one agent-text token.** Pauses, yields (SS) and onsets (SE) are tokens "kept legal by a finite-state machine".
- **Talker:** reads only the thinker's tokens. It is a Moshi/PersonaPlex-style temporal transformer (8 layers, width 4,096) plus a depth transformer over 8 codebooks, initialised from PersonaPlex. It is trained independently.
- **Curriculum:** 4 stages, ~30.5 GPU-hours on one B200. The backchannel run uses 701 unique dialogues × 8.
- **Backchannels** ("mm-hm", "yeah") are thinker text tokens.
- **The persona is a text system prompt**: a "warm, witty AI companion", reproduced in the appendix.

**FDB v1** (3 seeds; SDs in the paper):
- pause TOR 0.170 / 0.267;
- backchannel TOR 0.145, **Freq 0.073**, JSD 0.753;
- smooth TOR 0.997, latency 0.44;
- interruption TOR 0.998, relevance 2.68, latency 0.598.

**FDB v1.5:**
- interruption Resp 0.42, stop 0.75;
- user backchannel Resp 0.02, Res 0.24.

**InteractionBench.**
- Timing: 63%.
- Backchannel scenario: 4/20.
- Whisper and volume: 1/20.

## Kyutai DSM / Unmute (2509.08753v2): the STT and TTS the operator uses

- DSM-ASR and DSM-TTS are delayed-streams models. **The paper's only statement about the dialogue system:** "We combine DSM-ASR, DSM-TTS, and Gemma 3 … into an LLM voice chat application with sub-second latency" (unmute.sh).
- **The paper describes no turn-taking, VAD or end-of-turn mechanism.** I searched for VAD, end-of-turn and pause and found nothing on dialogue control.
- DSM-TTS conditioning:
  - up to 5 speaker embeddings from 10 s audio extracts;
  - classifier-free guidance, α = 3;
  - an "action" stream that predicts word positions and pauses, with a lookahead text stream.
- *General knowledge, not read:* Kyutai's STT release exposes a semantic-VAD / pause-prediction output used by Unmute for end-of-turn. Check it against Kyutai's documentation before relying on it.

## PersonaKit (2605.06007, May 2026): persona-conditioned interruption policy, as a hand-written probability matrix

**Pipeline.**
- WebRTC with a client-side volume-gate VAD that halts playback on barge-in. It logs the vocalised cut-off text and the unsaid remainder.
- Server-side ASR. A **zero-shot LLM** classifies the user's intent as Competitive, Cooperative, Topic Change or Backchannel.
- **interruption_config.json maps each intent to probabilities over Yield / Resume-Hold / Bridge / Override.** Example: a dominant persona weights Competitive as 50% Resume, 25% Override, 15% Bridge, 10% Yield.
- The sampled action is **injected into the LLM system prompt** ("[STRATEGY=RESUME]: finish your previous sentence, ignoring the user").
- A third style lets the LLM choose zero-shot from the persona prompt.
- OpenAI LLM with ElevenLabs TTS. Barge-in latency is about 1–2 s.

**Pilot study.** N = 5, 8 personas, 120 sessions.
- **High-agency personas:** reaction naturalness rose from 0.20 (always-yield) to 0.60 (probabilistic).
- **Low-agency, high-communion personas:** 70% preferred always-yield.

**Limitations (the authors').** The intent classifier is not validated. Prosodic cues are excluded.

## Peripheral items relevant to the coupling question

- **DuplexJev (2610.02638):**
  - ASR-encoder states (Qwen3-ASR-0.6B, frozen) pass through a small connector into a **frozen Qwen3-32B**. Each closed decision is read as a **single next-token distribution** over lettered options; nothing is decoded.
  - The decisions: turn complete, backchannel vs barge-in, **"which pre-recorded filler fits"** (selected from a library, not generated), speaker, emotion.
  - Emotion accuracy rose from 28% to 90% with a cross-attention connector trained on answer tokens, with spoken QA 83% → 82%.
  - In their deployed in-car assistant, a 5k-token LLM call was spent per 20-token filler.
- **FD-VAD (2609.35791):** an ASR-free streaming CONTINUE/STOP endpointer, built from a frozen encoder, an adapter and a PEFT LM. EOT recall is 0.853 at FP ≤ 0.10 on the TurnBench dev set, zero-shot.
- **SpeculativeETD (2503.23439):** a small on-device GRU detects non-speech, then a server wav2vec model decides end-of-turn vs pause. It comes with the OpenETD dataset.
- **KABURI-TTS (2609.07200, Japanese):**
  - A two-channel rectified-flow DiT, 12 layers, 32 ODE steps at CFG 2.5.
  - It is **conditioned on an externally supplied per-frame phoneme raster and activity raster**, so overlap and backchannel timing come from a separate module.
  - It is used for data synthesis, not streaming.
- **ELLSA 2 (2610.21452):**
  - An end-to-end full-duplex model with a streaming gesture and FLAME-expression synthesizer. It is driven by distinct *listening* and *speaking* hidden states and keeps producing listener behaviour while verbally silent.
  - Its facial supervision comes from **Seamless Interaction**: 1,318 selected recordings, 81 speakers.
  - **Against cascaded face baselines** (ARTalk, UniLS, DualTalk on speech streams), ELLSA 2 has lower error on all six facial metrics, e.g. LVE 8.77 vs 9.35–13.52 mm.
- **Controlling Backchannels (2609.29418):** this one is end-to-end, not a cascade. A lightweight head on a full-duplex model's hidden states predicts backchannel onset. Above a tunable threshold, a backchannel token is force-decoded. It was tested on PersonaPlex 7B and F-Actor 1B.

---

## How cascaded systems make duplex decisions (taxonomy)

Ordered from outside the response model to inside it. "Rate" is the decision clock.

1. **Acoustic VAD plus a silence timeout**, sometimes with rule filters.
   - **Systems:**
     - X-Talk: Silero, a 500 ms end threshold, rules on duration under 0.5 s, empty ASR and filler-only transcripts;
     - ChipChat: a CTC non-blank token is the onset, with a configurable pause;
     - PersonaKit: a volume gate;
     - Freeze-Omni: Silero for the onset;
     - Voice-Light: Silero with an 800 ms timeout fallback.
   - **Onset handling:** onset halts playback immediately (FireRedChat, ChipChat, X-Talk). Voice-Light ducks reversibly instead.
   - Voice-Light's locked test is the one place where this baseline was shown to **beat** a learned completion model on real conversation (EOT recall 95.6% vs 12.5% at equal false cutoffs).
2. **VAD, then ASR, then a text end-of-turn classifier**, utterance-level and binary.
   - FireRedChat: BERT, 170M.
   - TEN Turn Detection: 7B; finished / unfinished / wait.
   - LiveKit turn detector: 373M.
   - **Weakness:** latency on top of the VAD, and no access to acoustics.
3. **Audio (+ASR) multi-class turn classifier**, utterance-level.
   - Easy Turn: 850M; complete / incomplete / backchannel / wait.
   - FastTurn: ~700M; adds acoustic fusion, ~120–140 ms.
   - Smart Turn: 32–95M, wav2vec-based, binary.
   - FD-VAD and SpeculativeETD.
   - **Weakness:** they still need a VAD segment.
4. **Streaming plug-in state predictor on a chunk or frame clock.** It runs continuously, in parallel with the response model.

   | System | Clock | Backbone | States |
   |---|---|---|---|
   | SoulX-Duplug | 160 ms | Qwen3-0.6B, joint ASR | 5 |
   | X2-Turn | 80 ms | Voxtral 4B | ASR head plus turn head |
   | HiThink Turn | 240 ms | Qwen3-ASR-1.7B | 8; **conditioned on playback state** |
   | TurnFSM | 80 ms | 7B | Submit/Wait, then Accept/Reject |
   | FlexDuo | 120 ms | Qwen2-Audio 7B | 7 FSM actions including Idle; conditioned on S_{t−1} |
   | Voice-Light adapter | 80 ms | 183k parameters on shared ASR encoder taps | completion, floor and feedback heads plus the speaking state |

   This is the family with published **FDB numbers for complete cascaded systems** (overall 0.81–0.93).
5. **A text-LLM dialogue manager emitting control tokens on transcribed micro-turns.**
   - Tencent semantic VAD: 0.5B; 4 tokens; only the large LLM generates.
   - NFSM: 8B; 640 ms ASR chunks.
   - DuplexCascade: 7B; 0.6 s micro-turns.
   - Decoupled FSM: Qwen3-4B; HH-trained.
   - Unit-Based Agent: prompt-only Qwen3-Omni continue/switch.
   - **In NFSM and DuplexCascade the duplex controller and the content generator are the same LLM.** That is impossible when the content model is a remote LLM with seconds of latency.
6. **Hidden-state sidecar on the response model:** Freeze-Omni's 3-state head on the frozen LLM's last layer, at chunk ends. MinMo is per the survey.
7. **A frame-clock "thinker" that emits a token every 80 ms**, with legal FSM transitions ("An LLM Is All You Need"). It is the closest a cascade gets to Moshi-style timing.

**How backchannels and fillers are produced (agent side):**

| Mechanism | Systems |
|---|---|
| Not produced at all; user backchannels only recognised and ignored | FireRedChat, FlexDuo (Idle), SoulX-Duplug, Easy Turn, FastTurn, X2-Turn, HiThink, Tencent, TurnFSM, ChipChat, X-Talk, Voice-Light, Unit-Based Agent |
| Timing from the LLM, form a random pre-synthesised clip | DuplexCascade-β (Freq 0.034, JSD 0.811) |
| Backchannel words as LLM text, rendered by the TTS | Decoupled FSM (Kokoro; Freq 0.119), "LLM Is All" (talker; Freq 0.073) |
| Selected from a pre-recorded library by a single-token decision | DuplexJev fillers |
| Phatic bridges to mask tool latency | X-Talk, Voice-Light |
| An external activity raster drives the overlap timing, offline only | KABURI-TTS |

No cascaded system I read produces laughs.

**Agent-initiated interruption of the user.**
- **Allowed:** NFSM ("interrupt the user"); FlexDuo's L2S ("responds to or interrupts").
- **Explicitly disallowed:** Tencent ("only user-initiated interruptions").
- **Not modelled:** everywhere else. HiThink's "interruption" label is the *user's*.

## Anything conditioned on an external state

**No cascaded or semi-cascaded system I read conditions turn-taking timing, backchannel timing or TTS prosody on a continuous persona, affect or internal-state vector learned outside the LLM.** What exists:

- **Dialogue-control state as an input to the turn model:**
  - HiThink Turn (playback state; removing it costs 0.05 of overall FDB score);
  - Voice-Light (assistant-speaking curve fed into the GRU);
  - FlexDuo and TurnFSM (previous FSM state);
  - SoulX-Duplug (interleaved history of state tokens).
  
  These are binary or categorical, and partner-free in the operator's sense.
- **A persona as a policy table plus prompt injection:** PersonaKit samples Yield / Resume / Bridge / Override from a hand-written per-persona matrix and writes the action into the system prompt. It is the only precedent for "who the agent is changes how it handles overlap". It is rule-and-prompt based, which the operator's brief forbids. Pilot N = 5.
- **A persona as text in the LLM prompt:** "LLM Is All You Need" (its timing is learned under one fixed persona prompt); Freeze-Omni (style by text fine-tuning).
- **Affect as text inside the LLM:** ChipChat/SAGE writes the user's and the agent's emotion and motivation before replying. X-Talk puts emotion2vec and captioner output into the system prompt.
- **Affect into the TTS:**
  - X-Talk: the **LLM calls a tool** to switch the emotion reference audio or IndexTTS 2 emotion vectors.
  - FireRedChat semi-cascaded: FireRedTTS-2 conditions on the **user's input audio**, so the source of reply prosody is the user's voice.
  - DSM-TTS: speaker embedding and CFG only.
- **Perception-side identity gates:** FireRedChat pVAD (ECAPA embedding), X-Talk and ChipChat speaker ID, Tencent speaker- and distance-aware VAD.
- **Paralinguistic decisions without words in the LLM's text:** DuplexJev puts encoder states into a frozen LLM and reads lettered single-token answers. It shows that a frozen LLM can be made to *use* non-textual input through a trained connector, but the input is the user's voice, not an agent state.
- **The face:** only ELLSA 2 (end-to-end) generates listener and speaker FLAME expression from dialogue hidden states. It beats cascaded audio-driven face generators on Seamless Interaction. No cascade couples the face to a turn controller.

*Mine, not stated by any author:*
- In every cascaded system above, the place an external state could enter without touching the remote LLM's prompt is **the streaming turn-state predictor's conditioning input**. That is exactly where HiThink puts the playback state.
- Plus **the backchannel/filler selection** step (DuplexCascade-β's clip choice, DuplexJev's library readout) and **the TTS conditioning**.
- None of the papers tests whether such conditioning changes timing distributions.

## Benchmarks that fit a cascaded system, and how they are run

- **Full-Duplex-Bench v1 / v1.5** (protocol in full-duplex-bench.md). Cascades are run as complete systems on recorded input:
  - SoulX-Duplug, X2-Turn and HiThink all use **turn module + Qwen2.5-7B-Instruct + IndexTTS-1.5**;
  - DuplexCascade uses DSM-ASR + LoRA'd Qwen2-7B + DSM-TTS;
  - Decoupled FSM uses Faster-Whisper + Qwen3-4B + Kokoro.
- **Their latencies include LLM and TTS first-packet time.** SoulX-Duplug isolates module latency by subtracting the measured first-packet time of the LLM and TTS.
- **Aggregates used:**
  - SoulX, X2-Turn and HiThink average (1 − pause TOR), turn-taking TOR, RsR and RpR into "overall";
  - DuplexCascade averages (1 − TOR) for pause and backchannel with TOR for smooth turn and interruption.

  These aggregates are not comparable with each other. HiThink's table reports DuplexCascade at 0.862, against the 0.858 in DuplexCascade's own paper.
- **Inference hardware.** For the open cascaded FDB entries, the stated inference hardware is NVIDIA GPUs (L20 for SoulX-Duplug) or not stated (DuplexCascade, Decoupled FSM). **No FDB result exists on Apple silicon.**
- **Coverage gap.** Systems that produce no agent backchannels (the majority) have backchannel Freq ≈ 0 on v1. The v1 backchannel metric scores only lexical backchannels, so laughs and nonverbal sounds earn nothing.
- **Turn-module-only test sets** need no TTS:
  - Easy Turn test set: zh, 300/300/100/100, four classes;
  - SoulX-Duplug-Eval: adds English complete/incomplete, 318/299;
  - FastTurn test set: real dual-channel recordings with overlap and noise;
  - TEN turn-detection test set (used by FireRedChat);
  - TurnBench (FD-VAD; Voice-Light uses its Mundo conversations).

  Accuracy and latency are reported per class. Non-streaming models must add the VAD latency.
- **HumDial Track II (ICASSP 2026):**
  - actor-performed scripted overlaps, not synthetic mixing;
  - interruption (follow-up, negation, repeat, topic switch, stop) and rejection (user backchannel, pause, third-party speech, speech to others);
  - run in standardised Docker on RTX A6000;
  - **score = 0.4·Int + 0.4·Rej + 0.2·Delay**.
  - Rejection scores were lower than interruption scores for all teams. A cascade ("AISpeech Cascade") placed last at 37.7, the Unit-Based Agent second at 73.5.
- **System-level metrics for a modular stack** (FireRedChat):
  - barge-in T90, the latency to 90% stop accuracy;
  - false barge-in rate under noise and second speakers;
  - EoT accuracy;
  - P50/P95 end-of-input to first audio, measured at the client.
- **FlexDuo's Fisher metrics:** turn-taking F1@K frames and false-interruption rates by duration. These need Fisher, and its test split is not released.
- **Content preservation:** VoiceBench (DuplexCascade) and InteractionBench (timing, spoken tasks, whisper and volume, groundedness; used by "LLM Is All").
- **None of these benchmarks scores face, laughter, affect-appropriate timing, or per-partner adaptation.**

## Sources
- FireRedChat: https://arxiv.org/abs/2509.06502 (PDF v1 read)
- FlexDuo: https://arxiv.org/abs/2502.13472 (PDF v2)
- ChipChat: https://arxiv.org/abs/2509.00078 (PDF v2)
- Freeze-Omni: https://arxiv.org/abs/2411.00774 (PDF v5, partial)
- X-Talk: https://arxiv.org/abs/2512.18706 (PDF v2)
- SoulX-Duplug: https://arxiv.org/abs/2603.14877 (PDF v1)
- Easy Turn: https://arxiv.org/abs/2509.23938 (PDF v1)
- FastTurn: https://arxiv.org/abs/2604.01897 (PDF v7)
- LLM-Enhanced Dialogue Management: https://arxiv.org/abs/2502.14145 (PDF v3)
- Semantic VAD: https://arxiv.org/abs/2305.12450 (abstract)
- DuplexCascade: https://arxiv.org/abs/2603.09180 (PDF v1; HTML v1 Table 1)
- Unit-Based Agent: https://arxiv.org/abs/2601.20230 (PDF v2)
- HumDial Challenge: https://arxiv.org/abs/2601.05564 (PDF v2)
- Voice-Light: https://arxiv.org/abs/2609.20995 (PDF v1)
- X2-Turn: https://arxiv.org/abs/2608.10878 (PDF v3 partial; HTML tables)
- HiThink Turn: https://arxiv.org/abs/2609.34096 (PDF v1 partial; HTML tables)
- TurnFSM: https://arxiv.org/abs/2609.04240 (PDF v1, abstract and passages)
- Neural FSM (MThreads): https://arxiv.org/abs/2405.19487 (PDF v2, abstract and passages)
- Decoupled-data FSM: https://arxiv.org/abs/2609.03321 (PDF v1 partial; HTML tables)
- An LLM Is All You Need: https://arxiv.org/abs/2611.14774 (PDF v1 partial; HTML tables)
- DSM (Kyutai): https://arxiv.org/abs/2509.08753 (PDF v2, passages)
- PersonaKit: https://arxiv.org/abs/2605.06007 (PDF v1)
- DuplexJev: https://arxiv.org/abs/2610.02638 (PDF v1, abstract and passages)
- FD-VAD: https://arxiv.org/abs/2609.35791 (abstract)
- SpeculativeETD: https://arxiv.org/abs/2503.23439 (abstract)
- KABURI-TTS: https://arxiv.org/abs/2609.07200 (abstract and §II–III start)
- ELLSA 2: https://arxiv.org/abs/2610.21452 (abstract and HTML tables)
- Controlling Backchannels: https://arxiv.org/abs/2609.29418 (abstract)
- CharDuplex (abstract only; end-to-end, persona via SFT and RL): https://arxiv.org/abs/2609.34461
