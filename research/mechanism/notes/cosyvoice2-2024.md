# CosyVoice 2 (2024): LM-to-flow-matching streaming speech synthesis

- Du, Wang, Chen, Shi, Lv, Zhao, Gao, Yang, Gao, Wang, Yu, Liu, Sheng, Gu, Deng, Wang, Zhang, Yan & Zhou (Alibaba Group). "CosyVoice 2: Scalable Streaming Speech Synthesis with Large Language Models." arXiv:2412.10117v3 [cs.SD], 25 Dec 2024 (v1 13 Dec 2024). https://arxiv.org/abs/2412.10117

**What I read (2026-11-30):** the full arXiv PDF (v3), as extracted text: abstract; §1; §2.1–2.8 (text tokenizer, FSQ speech tokenizer, unified text-speech LM, chunk-aware flow matching, latency analysis, instructed generation, multi-speaker fine-tuning, RL); §3 data and evaluation settings; §4 results (Tables 4–11); §5 conclusion; §6 limitations. Figures are known only from their captions and extracted labels. I also read the top of the FunAudioLLM/CosyVoice GitHub README (model links and comparison table). I did not read the CosyVoice code. Why this note matters here: MiniCPM-o 4.5 uses CosyVoice 2's 25 Hz S3 speech-token space, and its own flow-matching/Token2wav stage descends from this design; see the two MiniCPM-o notes for what it replaced.

## The mechanism (exact)

### Pipeline
Text → **text-speech LM** (semantic speech tokens, 25 Hz) → **chunk-aware causal flow matching** (Mel, 50 Hz, 24 kHz audio) → **pre-trained vocoder** (waveform). The paper's own framing is "gradual semantic decoding": "the text-speech language model (LM) focuses solely on semantic information … In the Flow Matching model, acoustic details, such as timbre, are introduced through speaker embeddings and reference speech".

### Text tokenizer (§2.1)
Raw text, BPE, no G2P front end. A BPE token that encodes more than one Chinese character is masked out, and each character is encoded separately. Other languages get no special handling.

### Speech tokenizer (§2.2)
- An FSQ module is inserted into the SenseVoice-Large ASR encoder after **Encoder1 (six Transformer blocks with RoPE)**.
- Quantisation: H̄ = ROUND(Proj_down(H)), with each of D dimensions bounded to [−K, K]; Ĥ = Proj_up(H̄). Straight-through gradients.
- Token index μ_i = Σ_{j=0}^{D−1} h̄_{i,j}(2K+1)^j. Codebook **6,561, with 100% utilisation** (VQ baseline: 4,096 entries, 23% utilised; Table 4).
- **25 tokens per second.** Trained on 200,000 h of ASR data (110,884 h Chinese, 99,918 h English).
- Speaker information is largely removed by quantisation: speaker identification on quantised tokens "does not converge" (Fig. 5), and t-SNE shows speakers indistinguishable after quantisation.

### Text-speech LM (§2.3)
- **Backbone: Qwen2.5-0.5B.** The text encoder of CosyVoice 1 is dropped. **The speaker embedding is removed from the LM** because the utterance-level vector "contains not only speaker identify but also language and paralanguage information, which harms the prosody naturalness and cross-lingual capability". Removing it lowered content errors at equal speaker similarity (Table 7).
- **Non-streaming sequence:** `S, text…, T, speech…, E`.
- **Streaming sequence:** text and speech mixed at a fixed ratio **N:M = 5:15**. The model predicts a "filling token" when the next N text tokens should be appended. When the text runs out, `T` is placed and the remaining speech follows.
- Inference variants:
  - ICL non-streaming: `S, prompt text, text, T, prompt speech`, continued until `E`.
  - ICL streaming: prompt + target text mixed with prompt speech at N:M; results returned every M tokens.
  - SFT non-streaming: `S, text, T`.
  - SFT streaming: `S, first N text`, then M speech tokens, then the next N text tokens are padded in, and so on. The authors note this "can also be adopted by the speech-to-speech multi-modal large language models to obtain an extremely low latency."

### Chunk-aware flow matching (§2.4)
- **Input.** Mel at 50 Hz, 24 kHz sampling. Tokens are up-sampled ×2. Before that, a look-ahead right-padded 1-D convolution (pad P, kernel P+1; the figure labels it "Lookahead PreConv, size=4"), then chunk-aware causal Transformer blocks.
- **Conditional flow matching with OT path:**
  - ω_t = X₁ − X₀, with φ_t = (1−t)X₀ + tX₁ and X₀ ~ N(0, I);
  - the estimator is a causal conv-Transformer UNet, ν_t = UNet_θ(φ_t, t; **v**, {μ}_{1:L}, X̃₁);
  - **v** = a **speaker embedding** (the footnote points to 3D-Speaker's sv-cam++, i.e. CAM++);
  - μ = up-sampled tokens;
  - X̃₁ = masked Mel. In training, the final 70–100% of frames are masked. At inference it is the Mel of the reference speech.
  - The loss is L1 on the vector field.
- **Inference.**
  - Cosine time schedule t := 1 − cos(tπ/2).
  - Classifier-free guidance ν̃ = (1+β)·ν(·|Ψ) − β·ν(·), with Ψ = {v, μ, X̃₁}. **β = 0.7, NFE = 10.**
- **Streaming.** The 10-step ODE is treated as a 10× unrolled deep network made causal. Four attention masks are sampled uniformly during training:
  - non-causal (offline);
  - full-causal (lowest latency);
  - Chunk-M (past + M future frames; suited to the first chunk);
  - Chunk-2M (near offline quality; suited to later chunks).
  - Table 8 uses chunk size 15 for the streaming modules.

### Latency (§2.5)
- L_TTS = M·d_lm + M·d_fm + M·d_voc (first package).
- In LLM voice chat: L_Chat ≤ N·d_llm + L_TTS.
- No wall-clock numbers are given for these terms.

### Style and emotion control (§2.6): label- and text-based
- 1,500 h of instructed data.
- **Natural-language instructions** are prepended before `<|endofprompt|>`:
  - emotion words: Happy, Sad, Surprised, Angry, Fearful, Disgusted, Calm, Serious;
  - speaking rate: Fast, Very Fast, Slow, Very Slow;
  - six Chinese dialects;
  - role-play styles (e.g. Mysterious, Fierce, Curious, Elegant, Lonely, Robot, Peppa).
- **Fine-grained tags:** `[laughter]`, `[breath]` inserted between text tokens; `<laughter>…</laughter>`, `<strong>…</strong>` around spans.
- Multi-speaker fine-tuning uses speaker prompt tags ("Speaker A<|endofprompt|>", or "unknown<|endofprompt|>"), learning rate 1e-5.
- **Every control is a discrete label or tag in the text stream. There is no continuous style vector.**

### RL (§2.8)
- DPO with WER and speaker-similarity preferences.
- A differentiable ASR reward: LM tokens are mapped back to H̄ (Eq. 14), passed through the frozen ASR back end for L_ASR = −log P(Y | Ĥ), with Gumbel-softmax sampling.

## Numbers

- **LM:** Qwen2.5-0.5B. Released checkpoint "CosyVoice2-0.5B" (README). The paper gives no parameter counts for flow matching or the vocoder.
- **Rates:** speech tokens 25 Hz; Mel 50 Hz; audio 24 kHz; streaming LM ratio 5 text : 15 speech; flow-matching NFE 10, CFG β 0.7; flow-matching chunk 15 (Table 8).
- **Training data** (Table 3): Chinese 130,000 h, English 30,000 h, Japanese 4,600 h, Korean 2,200 h.
- **LibriSpeech test-clean** (Table 5):

  | | WER | NMOS | SS |
  |---|---|---|---|
  | CosyVoice 2 | 2.47 | 3.96 | 0.745 |
  | CosyVoice 2-S (streaming) | 2.45 | 3.90 | 0.751 |
  | Human | 2.66 | 3.84 | 0.697 |

- **SEED** (Table 6, SS by WavLM; ERes2Net in brackets):

  | | test-zh CER / SS | test-en WER / SS | test-hard WER / SS |
  |---|---|---|---|
  | CosyVoice 2 | 1.45 / 0.748 (0.806) | 2.57 / 0.652 (0.736) | 6.83 / 0.724 (0.776) |
  | streaming | 1.45 / 0.753 | 2.38 / 0.654 | 8.08 / 0.732 |

- **Streaming ablation** (Table 8): streaming the LM costs mainly on test-hard (6.83 → 7.88 CER). Streaming flow matching alone: 7.12.
- **Instructed generation** (Table 10, Chinese in-house set, 290 samples, 29 instruction types):

  | | CER | SS | NMOS | MOS-I |
  |---|---|---|---|---|
  | CosyVoice 2 | 1.52 | 0.804 | 3.94 | 4.06 |
  | without instruction | 0.97 | 0.817 | 4.02 | 2.28 |

  The authors' reading: "instruction controllability is difficult to implicitly emerge from content text."
- **SFT:** "as few as 400 audio recordings" per target speaker give reasonable quality (Fig. 6).
- **For contrast,** MiniCPM-o 4.5's report (Table 5) gives CosyVoice2 Expresso 17.9 / ESD 53.4 with neutral reference audio, against MiniCPM-o's 29.8 / 82.1.

## Hooks for an external state
- **Flow-matching speaker embedding v** (CAM++ x-vector). It is a continuous utterance-level vector that conditions every UNet step. Replacing or interpolating it changes timbre. The paper does not test whether non-timbre qualities move with it. In the LM, the same kind of vector was found to carry "language and paralanguage information", which is why it was removed there.
- **Reference Mel X̃₁ (prompt speech).** It sets acoustic context. In MiniCPM-o this is the `prompt_wav` / prompt cache, which is fixed per session.
- **LM prompt (ICL prompt text + prompt speech tokens).** It imitates "accent, prosody, emotion and style" of the reference. This is a discrete-token conditioning route.
- **Instruction text and tags.** These are label-based (emotion words, `[laughter]`). They are **not admissible under the project's no-label / no-prompt-text rule**. They are also absent from MiniCPM-o 4.5's duplex path, which replaced the CosyVoice 2 LM with its own hidden-state-conditioned speech decoder.
- **Speech tokens (25 Hz, 6,561 codes).** Speaker-disentangled by design (Fig. 4–5). Anything affective that must survive into audio has to be encoded in which tokens are chosen, or added at the flow-matching stage.
- **CFG strength β and NFE** are exposed scalars, but they are quality/speed knobs, not style controls.

## Limits and what it does not do
- The authors' limitations (§6): a limited set of languages; degraded performance with overlapping character sets (Japanese CER 18.79); "cannot control acoustic characteristics, such as timbre, through textual instructions"; poor singing.
- Emotion and style control is categorical (instruction words and tags). There is no continuous, learned style input in the LM. Without instructions, instruction-following quality (MOS-I) falls sharply.
- No dialogue or duplex modelling. It is a TTS model. Timing, turn-taking and backchannels are outside its scope.
- The paper gives no wall-clock latency or memory figures for CosyVoice 2. (The README's "latency as low as 150ms" line belongs to the Fun-CosyVoice 3.0 highlights, not CosyVoice 2.)
- The streaming LM degrades on hard cases (repetitions, tongue twisters).

## Sources
- Abstract: https://arxiv.org/abs/2412.10117
- PDF (read, v3): https://arxiv.org/pdf/2412.10117
- GitHub README (top section read): https://github.com/FunAudioLLM/CosyVoice
- Demos (not visited): https://funaudiollm.github.io/cosyvoice2
