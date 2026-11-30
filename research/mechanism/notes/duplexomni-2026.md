# Huang et al. 2026: DuplexOmni — a 480 ms time-sliced Thinker–Talker interaction layer with an asynchronous pluggable thinking layer

Huang, M., Zhang, L., Yu, X., Shi, L., Ma, Z., Xu, J., Gao, J., Hao, J., He, R. & Liu, J. "DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction." arXiv:2606.09186v1 (8 Jun 2026), cs.HC. Xi'an Jiaotong University, Peking University, Meituan.

**What I read (2026-11-30):** the full arXiv PDF as extracted text: abstract, §1–5, Limitations, the references and Appendices A–C:
- A: the full control-token set (Table 4);
- B: four verbatim Writer-Director examples;
- C: data statistics (Tables 5–7).

I read Tables 1–3 in the layout-preserving extraction, so the columns are aligned. The main text promises that the Appendix discusses how real recordings are processed differently from synthetic TTS data; I found no such discussion in the appendix I read.

## The mechanism (exact)
- **Two layers, run asynchronously.**
  - **Interaction layer:** the DuplexOmni model. It does streaming audio and video in, text and speech out.
  - **Thinking layer:** pluggable; any LLM or tool agent. In the experiments it is Gemini-3.1-Flash-Lite.
  - The interaction layer issues non-blocking "thinking requests" carrying dialogue text, video information and task state. The thinking layer streams intermediate results back, wrapped in special control tokens. The interaction layer can stop the thinking layer with a control token.
- **Time slicing.** Fixed **480 ms slices**, which the paper likens to Moshi and MiniCPM-o.
  - At slice t the model consumes the dialogue history, the intermediate results returned by the thinking layer, and slice t−1's inputs: 480 ms of audio plus a video frame sampled from that slice.
  - Each slice produces **three outputs**:
    1. a thinking-control signal;
    2. "a semantic interpretation of the latest user input";
    3. the assistant's text and 480 ms of speech.
  - Figure 2(b) shows these per-slice fields as "User: … / Speak: … / Trigger: None|Start". A slice in which the assistant is silent shows an empty Speak field ("Speak: “ ”").
  - The paper defines **no separate is_listen/speak token or classifier head**. On my reading of the figure, silence is an empty assistant-text output for the slice, but the text does not state this.
- **Architecture: Qwen-Omni Thinker–Talker, initialised from Qwen3-Omni.**
  - The Thinker (the MLLM) emits the assistant text tokens of slice t, with embeddings E_t and hidden states H_t.
  - Talker conditioning: c_{t,ℓ} = f_text(e_{t,ℓ}) + f_hidden(h_{t,ℓ}), ℓ = 1..m_t, giving C_t = (c_{t,1}..c_{t,m_t}).
  - Talker prefix: P_t = [(C_i, b_BOS, R_i, b_EOS) for i = 1..t−1, C_t, b_BOS], where R_i is the summed RVQ codec embeddings of slice i: r_{i,j} = u_0(q⁰_{i,j}) + Σ_{k=1}^{K−1} u_k(q^k_{i,j}).
  - The Talker predicts the layer-0 codec token autoregressively, q⁰_{t,j} = Talker(P_t, q⁰_{t,<j}). An MTP module predicts the residual codebooks from the Talker hidden state and q⁰.
  - **Six codec frames per slice (480 ms)**, decoded by Code2Wav.
  - The Talker therefore sees the Thinker's hidden states, not only its text. This is the only continuous conditioning path in the system.
- **Inference.** Thinker and Talker run as an asynchronous pipeline, with a target of RTF < 1. The Talker uses KV-cache incremental decoding and graph-execution optimisation.

## Training data and losses
- **Writer-Director pipeline.**
  - 620K scenario seeds plus 3.02M raw conversations, including 10K video-call conversations; about 70% Chinese and 30% English.
  - Scenario seeds "annotate attributes such as interaction type, required events, and **user style**".
  - The **Writer** (an LLM) writes a natural script for the seed. The **Director** (an LLM) inserts temporal control tokens. All generation and annotation uses Qwen3.5-397B-A27B.
  - Speech is synthesised with Qwen3-TTS and encoded with Mimi.
- **Control tokens (Table 4).**

  | Token | Meaning |
  |---|---|
  | [THINK] | trigger background reasoning, placed at the end of a user utterance |
  | <…> | inject a thinking-layer result fragment before the relevant assistant sentence |
  | ^ | character offset where the other speaker begins |
  | [CUT] | where the assistant audio actually stops; any text after it is "ghost text" kept for the loss; "omitted for pure backchannel overlap" |
  | [WAIT] | suspend and reset reasoning |
  | [PENDNS] | N = 1–35 s of shared silence |

  The tokens are **stripped before TTS and forced alignment**. Their character-level timestamps are used to build the time-sliced training samples.
- **Pattern frequencies (Table 5).**
  - delayed reasoning 94.3%;
  - shared silence 68.2%;
  - assistant-initiated turn 50.0%;
  - overlap (^ + [CUT]) 49.8%;
  - interruption with reset 41.9%;
  - **pure (user) backchannel 3.1%**.
- **Scenario types (Table 6).** Step-by-step guidance 32.1%, standard turn-taking 31.3%, condition revision 18.4%, troubleshooting 13.9%, extended listening 4.4%.
- **Losses.** Two-stage SFT:
  - stage 1: large-scale speech interaction data;
  - stage 2: high-quality interaction plus video-call data.
  Within each stage, Thinker and Talker are optimised alternately, each with the other frozen and with cross-entropy only (Talker MoE + MTP), at a 1:1 data ratio. Settings: LR 1e-5 (Thinker) and 1e-4 (Talker), batch 128, 128 H20 GPUs, Megatron-swift 3.12. No preference or RL stage.

## Numbers
Table 1 compares models in real-time mode.

| Model | Full-Duplex-Bench v1.5 ToR (%) | Big Bench Audio (%) | Daily-Omni (%) | LibriSpeech WER | Latency (s) |
|---|---|---|---|---|---|
| DuplexOmni | 72.6 | 77.2 | 53.8 | 0.1192 | 0.506 |
| MiniCPM-o 4.5 | 36.3 | 36.0 | 80.2 | – | 0.502 |
| Doubao | 27.8 | 47.9 | – | – | 1.82 |
| Qwen3-Omni-Realtime-Flash | 25.2 | 32.1 | 76.2 | 0.013 | 1.28 |
| Qwen3.5-Omni-Realtime-Flash | 26.4 | 35.0 | 81.8 | 0.011 | 1.25 |
| Gemini-3.1-Flash-Live | 24.1 | 57.9 | – | 0.041 | 2.57 |
| Gemini-3.1-Flash-Lite | – | 58.9 | 59.0 | 0.038 | – |

- **Caveat on ToR.** The paper reports one aggregate "ToR" for Full-Duplex-Bench v1.5 (cited as Lin et al. 2025). It does not define it, does not say which scenarios are pooled, and does not say whether higher is always better. As general knowledge, not read here: FDB v1.5 computes the take-over rate per overlap scenario, and for user backchannels or background speech a *lower* take-over rate is the desired behaviour. A single "higher is better" ToR is therefore hard to interpret. The MiniCPM-o 4.5 value (36.3%) should not be read as a turn-taking quality score without the per-scenario breakdown.
- **Ablation (Table 2), ToR / Big Bench Audio.**
  - full: 72.6 / 77.2;
  - weak thinking layer: 72.1 / 50.3;
  - no thinking layer: 65.2 / 22.2;
  - no thinking layer and no ASR output: 67.2 / 18.1;
  - thinking layer only: – / 58.9.
  The paper concludes that interaction quality depends mainly on the interaction model.
- **ASR error by utterance length (Table 3).** DuplexOmni: 25.1% for 1–5 words, falling to 8.8% for 21+ words; 11.92 overall. Gemini Lite 3.75 overall, Gemini Live 4.09 overall. Short fragments are the hard case in duplex streaming.
- **Not reported:** FD-Bench (Peng et al.), FDB v1 or v2, and any backchannel, interruption-latency or expression metric.

## What controls timing and style
- **Timing is learned only from Director-inserted timestamps in synthetic TTS dialogues.** The Director decides where ^, [CUT] and [PENDNS] fall. The model learns to reproduce those placements, at a resolution of 480 ms.
- **Backchannels: only the user's are modelled**, as ^ without [CUT], with the assistant continuing; they are 3.1% of samples. The paper does not describe the assistant *producing* backchannels.
- **External modulation:**
  - The thinking layer's returned text fragments (<…>) change *content* and pacing ("Multiple <…> fragments arrive in sequence, pacing the assistant's factual delivery").
  - "User style" exists only as a scenario-seed attribute at data-generation time (Example 1 shows a user instruction "Warm and caring…" for story tone). It is text content, not a conditioning input at inference.
  - There is **no persona, emotion or listener-state input** and no prosody or expression control.
- **Video** is one frame per 480 ms slice. The paper says video ability is limited by scarce video-call data.

## Limits / open problems (as stated)
- Limited video capability, from little video-call and visually grounded data.
- Weak English speech, because the data is Chinese-dominated.
- My observation: the evaluation covers no backchannel or expression behaviour, and the ToR metric is not unpacked.

## Sources
- Abstract: https://arxiv.org/abs/2606.09186
- HTML: https://arxiv.org/html/2606.09186
- PDF (read): https://arxiv.org/pdf/2606.09186
