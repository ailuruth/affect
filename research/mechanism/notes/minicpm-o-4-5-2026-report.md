# MiniCPM-o 4.5 technical report (2026): Omni-Flow full-duplex streaming

- Cui, Xu, Wang, Yu, Sun, Xu, Wang, He, Ma, Cai, Gui, Zhang, Sun, Huang, Chen, Lin, Liu, Gui, Han, Wen, Liu, Wang, Zhang, Wei, Chen, Li, Fang, Zhou, Li, Zeng, Xiao, Lin, Han, Sun*, Liu* & Yao* (MiniCPM-o Team, OpenBMB). "MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction." arXiv:2604.27393v1 [cs.CL], 30 Apr 2026. https://arxiv.org/abs/2604.27393

**What I read (2026-11-30):** the full arXiv PDF (v1), converted to text and read end to end: abstract; §1 introduction; §2 architecture (visual encoding, audio encoding, text decoding, speech token generation, waveform synthesis); §3 Omni-Flow (3.1 time-aligned streams, 3.2 unified serialization, 3.3 design trade-offs with Table 1, 3.4 TAIL time-aligned interleaving and look-ahead); §4 data; §5 training (5.1–5.4); §6 evaluation (Tables 2–10 and the length-reward analysis); §7 efficient inference (Tables 11–12); §8 conclusion and limitations; Appendix A (Table 13, architectural hyperparameters). The reference list was skimmed for which works are cited. I did not read the HTML version separately (it was downloaded and is the same paper). Figures are known only from their captions and the labels that survived text extraction. Nothing here is from memory unless marked.

## The mechanism (exact)

### Modules (Table 13; total 9.34B learnable parameters, bfloat16)
| Module | Parameters | Key shape |
|---|---|---|
| Visual encoder "SigLIP ViT" | 417.8M | hidden 1,152; 27 layers; 16 heads; FFN 4,304; patch 14×14 |
| Visual resampler | 88.9M | 64 query tokens; embedding dim 4,096; 32 heads |
| Audio encoder (Whisper-medium encoder) | 307.2M | hidden 1,024; 24 layers; 16 heads; 80 mel bins |
| Audio projector | 21.0M | two-layer MLP + ReLU, 1024 → 4096 → 4096 |
| LLM backbone (Qwen3-8B) | 8,189.2M | hidden 4,096; 36 layers; 32 attention heads; 8 KV heads (GQA); head dim 128; FFN 12,288; SiLU; RMSNorm ε=1e-6; vocab 151,748; max context 40,960; RoPE θ=10^6; no weight tying |
| Backbone-to-decoder projector | 10.5M | two-layer MLP + ReLU, 4096 → 768 → 768 |
| Speech token decoder ("lightweight Llama", ∼0.3B) | text embedding 116.8M + transformer 188.8M | hidden 768; 20 layers; 12 heads; 12 KV heads; FFN 3,072; max context 4,096; text vocab 152,064; speech codebook 6,562; 1 codebook; 25 speech tokens/s |
| Streaming flow-matching decoder | not given in the report | converts S3 speech tokens to waveform, "based on the reference audio in the multimodal system prompt" |

The report calls the vision encoder "SigLIP ViT [6]" and cites the original SigLIP paper (Zhai et al., ICCV 2023). The GitHub documentation says SigLip2 (see the code-and-cards note). The report does not settle which.

### Input encoding
- **Vision.** LLaVA-UHD slicing. Maximum resolution **448×448 in full-duplex streaming mode** (2240×2240 otherwise). Each slice → 1,024 SigLIP tokens → resampler → **64 tokens** (16× compression).
- **Audio.** Whisper-medium encoder runs "in a chunk-based streaming fashion", giving **50 feature tokens/s**; the two-layer MLP projector then does **5× temporal compression → 10 audio tokens/s** into the LLM.
- **Text output.** The backbone only emits text tokens, "3–4 decoding steps per second (i.e., human speech speed)" in full-duplex use. Speech tokens are left to the small decoder.

### Omni-Flow serialization (§3.1–3.2)
- Three time-aligned streams: env-visual, env-audio (user speech is part of this; the user is "no longer … a privileged conversational role"), and out-stream (assistant text + speech).
- Time is cut into windows of length t. For chunk k: visual tokens v_k, audio tokens a_k, output tokens o_k; group g_k = [v_k; a_k; o_k]; groups are concatenated into one causal sequence. "Within each chunk, the model first processes newly arrived perceptual tokens and then generates output tokens."
- "When no output should be produced, o_k contains only a special [listen] token." Figure 4 labels the per-chunk control tokens "Silent Token" (sl) and "Speak Token" (sp).
- The model "determines whether to output in each time window", which the authors say "naturally supports proactive behavior and reduces the reliance on external VAD modules".

### How the listen/speak decision is made (§3.3, Table 1)
- It is **not a separate head**. Two control formulations were compared:
  - **Listen-Speak (LS):** "the model first predicts a binary listen/speak control token before content generation";
  - **Listen-Text (LT):** "the model directly predicts either [listen] or normal text tokens in a shared output space".
- LS beats LT; explicit group-boundary tokens beat implicit ones; **chunk size 1.0 s** beats 0.2 s and 0.1 s ("When chunks become too short, the model no longer has sufficient information for each time window to make stable decisions"). The released model therefore decides once per second.
- Table 1 (AdvBench / AlpacaEval / IFEval / SDQA / MMLU):
  - 1.0 s, explicit, LS: 0.98 / 3.56 / 0.29 / 0.36 / 0.65
  - 1.0 s, explicit, LT: 0.92 / 3.60 / 0.24 / 0.35 / 0.56
  - 1.0 s, implicit, LT: 0.96 / 3.31 / 0.22 / 0.28 / 0.45
  - 0.2 s, explicit, LS: 0.81 / 1.22 / 0.10 / 0.09 / 0.45
  - 0.1 s, explicit, LS: 0.67 / 2.40 / 0.10 / 0.13 / 0.32
- The report gives no timing-accuracy metric for these ablations, only content benchmarks.

### How the LLM drives speech (§2 "Speech Token Generation", §3.4)
- "For each text token passed to the lightweight Llama speech token decoder (∼0.3B), we sum its LLM backbone hidden states (reshaped by an MLP layer) and its speech decoder [text embedding] for further S3 token generation. With prosodic decisions pre-encoded by the LLM backbone, the small speech decoder can devote its capacity to speech modeling." So the speech decoder input per text token = text embedding + MLP(LLM hidden state). Prosody and style are meant to be carried by the backbone's hidden state, not by a label.
- **TAIL (Time-Aligned Interleaving).** At chunk k the model adjusts how many text tokens it emits so that, after vocalisation, playback "approaches the current time boundary kt", taking into account accumulated lag ("history-dependent interleaving"). Supervision: text tokens whose start times fall in [(k−1)t, kt), with their speech tokens, are assigned to chunk k.
- **Look-ahead.** "The speech tokens of the last few text tokens in chunk k are deferred to chunk k+1." The number is not given.
- **Waveform.** A streaming flow-matching decoder (citing CosyVoice 2 and Step-Audio 2) turns S3 tokens into audio, conditioned on the reference audio given in the multimodal system prompt.
- **Voice.** The multimodal system prompt holds text plus reference audio, which enables voice cloning.

### Data for duplex (§4.3)
- "Large-scale web audio-video data" filtered: segments dominated by single-speaker speech or with weak audio-visual relevance are removed; OCR-based subtitle removal, talking-head detection, and ASR-transcript filtering.
- "Full-Duplex Task Data": manually constructed scenarios with annotated instruction data (continuous scene description, proactive reminding).
- Every training sample carries full visual input, audio input, output text and output speech, each tagged with a time index.
- No hours or sample counts are given for the duplex data.
- Spoken dialogue data: LLM-written colloquial dialogues, partly re-recorded by professional voice actors "varying emotion, speaking rate, and emphasis under a consistent vocal identity".

### Training stages (§5)
1. **Speech pretraining.** Starts from the MiniCPM-V 4.5 pretraining checkpoint plus a pretrained Whisper encoder. The audio projector, the LLM-to-speech projector and the speech decoder are new and randomly initialised. The pretrained parts are **frozen**; only the new modules train.
2. **Joint pretraining.** All parameters are unfrozen. The mixture includes "proactive and full-duplex interaction data, where text tokens are aligned with speech and visual signals on a shared timeline". The objective is unified next-token prediction. Modality combinations are assigned to different data-parallel ranks to fix the data ratio.
3. **Joint SFT.** Large-scale instruction tuning, then high-quality human-annotated tuning. Omni data are augmented with maximum frame resolution 0.2–0.4 MP and frame rate sampled uniformly from **1–5 FPS**.
4. **RL.** GRPO with accuracy, format and a smooth length reward (Eq. 1; no length reward for the first 480 steps), then RLAIF-V for hallucination. The report says hallucination mitigation transfers to streaming. No RL is described for timing or turn-taking.

## Numbers

- Total 9.34B parameters (Table 13), rounded to "9B" in the text.
- Rates: 10 audio tokens/s into the LLM; 64 tokens per visual slice; 3–4 text decoding steps/s; 25 speech tokens/s; decision chunk 1.0 s.
- **Inference (Table 11, single RTX 4090, vLLM; throughput and memory on text-only tasks, first-token latency with 64-frame visual input):**
  - BF16: 154.3 tok/s, first token 0.59 s, **19 GB**;
  - INT4: 212.3 tok/s, first token 0.58 s, **11 GB**.
- **Streaming RTF (Table 12):**

  | Framework | Dtype | RTX 4090 RTF | RTX 4090 memory | DGX Spark RTF | DGX Spark memory |
  |---|---|---|---|---|---|
  | PyTorch | BF16 | OOM | OOM | 2.43 | 26 GB |
  | PyTorch | INT4 | 1.26 | 14 GB | 1.27 | 14 GB |
  | llama.cpp-omni | FP16 | 0.27 | 19 GB | 0.46 | 19 GB |
  | llama.cpp-omni | INT4 | 0.21 | 11 GB | 0.20 | 11 GB |

- **The "<12GB RAM" claim** comes from these INT4 measurements. The report gives **no Apple-silicon figure**. It says only that llama.cpp-omni was validated for compatibility on macOS, Windows and Linux.
- **Speech generation (Table 5):**

  | Model | SeedTTS-ZH CER / SIM-o | SeedTTS-EN WER / SIM-o | LongTTS EN WER / ZH CER | Expresso* | ESD* |
  |---|---|---|---|---|---|
  | CosyVoice2 | 1.45 / 74.8 | 2.57 / 65.2 | 14.80 / 5.27 | 17.9 | 53.4 |
  | Qwen3-Omni | 1.41 / N/A | 3.39 / N/A | 17.33 / 18.99 | N/A | N/A |
  | MiniCPM-o 4.5 | 0.86 / 74.5 | 2.38 / 64.9 | 3.37 / 6.58 | 29.8 | 82.1 |

  "*" means neutral reference audio was used. The report does not define the Expresso/ESD metric or say how emotion was requested.
- **Interleaving modes (Table 10, SeedTTS):** ZH CER / ZH SIM-o / EN WER / EN SIM-o
  - no interleave: 1.44 / 74.1 / 2.70 / 64.9
  - fixed text: 0.86 / 74.5 / 2.38 / 64.9
  - TAIL (dynamic): 1.04 / 74.1 / 3.93 / 65.1

  TAIL, the mode used in duplex, costs English WER: 3.93 against 2.38.
- **Full-duplex evaluation:** only **LiveSports-3K-CC** (audio-free, vision-only full-duplex commentary), win rate 54.4 vs LiveCC 41.5 and StreamingVLM 45.6 (Table 8). The authors write: "Due to the limited availability of benchmarks for real-time omni-modal full-duplex interaction". **No Full-Duplex-Bench, FD-Bench, Duplex-MPE or any turn-taking, backchannel or interruption timing metric is reported.**
- Omni (simplex) results (Table 7): Daily-Omni 80.2, WorldSense 55.7, Video-Holmes 64.3, JointAVBench 60.0, AVUT-Human 78.6, FutureOmni 56.1, Video-MME-Short w/ audio 84.7.
- Audio (Table 4) includes MELD 60.2 (emotion recognition in conversation) and VoiceBench AlpacaEval 4.81.
- Text (Table 6): average 82.1 vs Qwen3-8B-Instruct 81.6. MMLU falls 81.7 → 77.0 and MATH-500 84.0 → 77.0.

## Hooks for an external state (what the report implies; tensor names are in the code note)
- **Per-chunk hidden states exist by design.** Every chunk ends with LLM forward passes over [v_k; a_k], then the control token, then text. The backbone's last hidden states for output text tokens are already passed (through an MLP) to the speech decoder. So the "hidden state → prosody" path is a natural injection point: a state-dependent additive term at the speech-decoder input would act where the authors say prosody is decided.
- **The listen/speak decision is the next-token distribution at the first output position of each 1-s group** (LS formulation). It can be read as logits over {listen, speak, …} and biased. It runs once per second, so timing resolution is ~1 s unless the chunk is re-trained shorter, which Table 1 shows degrades content.
- **Inputs are embeddings appended to a causal stream.** Any extra per-chunk vectors (soft tokens) would enter the same way audio and visual embeddings do: as additional positions in g_k. This is an architectural inference, not something the report tests.
- **Voice is set by a reference audio clip in the system prompt** and by the flow-matching decoder's reference. There is no style vector or emotion-label input described.

## Limits and what it does not do
- The authors' own limitations (§8): foundation capability and robustness in long, dynamic streaming "still require further improvement"; speech in omni streaming mode "can occasionally be unstable, including mispronunciation or unintended mixing between English and Chinese"; web demo latency and missing fragments; proactive behaviour "still relatively simple".
- **No timing evaluation** of turn-taking, backchannels, interruptions or overlaps. Duplex quality is shown only by a vision-commentary win rate and demos.
- **No facial or visual output.** Outputs are text and speech only.
- No mention of laughter, backchannel tokens, non-verbal vocalisation, or emotion-label control in the duplex path.
- Decision granularity: 1.0 s chunks. The 0.2 s and 0.1 s variants lost a lot of content quality (Table 1).
- Memory figures are for NVIDIA RTX 4090 and DGX Spark only. Nothing is measured on Apple M-series in the report.
- No duplex data sizes, no ablation of the duplex data, and no released duplex training recipe in the report.

## Sources
- Abstract page: https://arxiv.org/abs/2604.27393
- PDF (read): https://arxiv.org/pdf/2604.27393
- HTML (downloaded, not separately read): https://arxiv.org/html/2604.27393
