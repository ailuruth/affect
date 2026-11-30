# Défossez et al. 2024: Moshi, a speech-text foundation model for real-time dialogue

Défossez, A., Mazaré, L., Orsini, M., Royer, A., Pérez, P., Jégou, H., Grave, E. & Zeghidour, N. "Moshi: a speech-text foundation model for real-time dialogue." Kyutai technical report, arXiv:2410.00037v2 [eess.AS], 2 Oct 2024 (v1 submitted 17 Sep 2024). https://arxiv.org/abs/2410.00037

**What I read (2026-11-30):**
- **The arXiv v2 PDF (67 pages), as extracted text:**
  - abstract, §1, §2 (the spoken-dialogue part), §3.1–3.4 in full (Helium, Mimi, RQ-Transformer, audio modelling, multi-stream, Inner Monologue, eq. 1–6);
  - §4.1–4.4 in full (data, synthetic instruct data, training stages, loss eq. 7, augmentation);
  - Table 1 (hyper-parameters);
  - §5.3 (generative ablations), §5.4 (results paragraph), §5.6 with Table 9, §5.7, §5.8 with Tables 10–12;
  - §6.2 (the protocol paragraphs), §6.3 with Table 14, §7;
  - Appendix C (delayed text LM as streaming ASR/TTS), Appendix F.3, Table 19.
- **Skimmed or not read:** §2 except the spoken-dialogue paragraph; §5.1–5.2 and §5.5 (text LM, codec, spoken QA numbers); §6.1 and §6.4; Appendices A, B, D, E, F.1–F.2. Figures were read only through their captions.
- **The kyutai-labs/moshi repository (main branch, fetched 2026-11-30):** README.md, FAQ.md, moshi_mlx/README.md; source files `moshi/moshi/models/lm.py`, `moshi/moshi/models/loaders.py`, `moshi/moshi/conditioners/base.py` and `tensors.py`.
- **kyutai-labs/moshi-finetune:** README.md.
- **Not reachable:** the Hugging Face model pages (the proxy refused huggingface.co). MLX checkpoint file sizes are therefore not reported.

## The mechanism (exact)

**Components.**
- **Helium:** a 7B text LM.
  - 32 layers, d = 4096, MLP 11264, 32 heads, RoPE, SwiGLU, RMSNorm.
  - Context of 4096 tokens; SentencePiece vocabulary of 32,000.
  - Pretrained on 2.1T English tokens.
- **Mimi:** a causal codec.
  - Takes 24 kHz audio to 12.5 Hz frames (80 ms) of latent dimension 512.
  - Split RVQ, Q = 8 codebooks of 2048 entries each, 1.1 kbps:
    - codebook 1 is a plain VQ distilled from WavLM, which makes it "semantic";
    - codebooks 2–8 are an acoustic RVQ in parallel;
    - the outputs of the two are summed.
  - Transformer bottlenecks have a 250-frame context. Training is adversarial-only (feature loss and discriminator loss).

**RQ-Transformer (eq. 1–3).**
- **Temporal Transformer** (Helium-initialized): z_s = Tr_Temp(V_0..V_{s−1}) ∈ R^d, one step per 80 ms frame. Its input at step s is the **sum of K learnt embedding tables** of the previous step's tokens.
- **Depth Transformer:** 6 layers, d = 1024, 16 heads, randomly initialized. It produces l_{s,k} = Tr_Depth(z_s, V_{s,1..k−1}) autoregressively over the K sub-streams within a frame.
  - Its input is z_s plus a learnt embedding of V_{s,k−1}.
  - Weights are separate for each k ("depthwise parametrization").
  - l_{s,1} = Lin(z_s).

**Multi-stream joint sequence (eq. 6).** There are K = 2Q + 1 = 17 sub-streams per frame:
- V_{s,1} = W_s, Moshi's text (the Inner Monologue);
- V_{s,2} = A_{s,1}, Moshi's semantic token;
- V_{s,1+q} = A_{s−τ,q}, Moshi's acoustic tokens, delayed by τ;
- V_{s,1+Q+1} = A′_{s,1}, the user's semantic token;
- V_{s,1+Q+q} = A′_{s−τ,q}, the user's acoustic tokens.

There is **no user text stream**: transcribing the user in real time "contradicts our end-to-end speech-to-speech approach".

At inference:
- Moshi's text and audio tokens are sampled.
- The model's predictions for the user stream are discarded, and the real user tokens are fed in.
- Modelling the user as an output lets the model generate both sides offline (used in §5.6).

**Inner Monologue (eq. 5).**
- Moshi's text is the Whisper transcript, aligned to 12.5 Hz using word timestamps.
- Each word's tokens are placed at its start frame, PAD fills the gap, and EPAD is written one frame before the next word.
- About 65% of text tokens are padding in English conversational speech.
- Ablations (§5.3) find Inner Monologue gives "the most drastic improvement" to the quality and length of generated speech.

**Delays and latency.**
- The acoustic delay τ is 2 in pretraining and 1 in all later stages (Table 1).
- The released config's `delays` = [0, 0, 1,1,1,1,1,1,1, 0, 1,1,1,1,1,1,1] (loaders.py): text, then semantic, then acoustic, for each stream.
- Theoretical latency is 160 ms: 80 ms Mimi frame plus 80 ms acoustic delay. It is "200ms in practice"; the README adds "on an L4 GPU".
- Ablated patterns (§5.3):
  - [0..7] gives 640 ms;
  - [0,2,2,…] gives 240 ms;
  - all-zero gives the 80 ms minimum, with markedly worse speech.

**How turn-taking, backchannels, overlap and interruption arise: entirely learned, with no gate.**
- "there is no explicit boundaries for the change of turns between the user and Moshi: Moshi can speak and listen at all time, and do both at once if needed."
- When Moshi is silent, its audio tokens decode to "natural silence" and its text stream fills with PAD.
- Whether to speak is therefore a per-frame sampling outcome of the joint distribution.
- No VAD and no `is_listen`-style head exist in the paper.
- The one control the authors point out is token forcing on the text stream: "forcing the sampling of a EPAD token will make Moshi start talking immediately."
- Backchannel behaviour in the instruct stage comes from data: LLM-written transcripts with the instructions "Use some backchanneling. Use short turns." or "Use a lot of backchanneling."

**Training stages (Table 1, §4.4).**

| stage | data | steps / batch | LR (Temporal / Depth) | delays |
|---|---|---|---|---|
| Helium | 2.1T text tokens (12.5% curated, 87.5% filtered CommonCrawl) | 500k / 4.2M tok | 3e-4 / – | – |
| Pre-training | 7M h unsupervised audio, Whisper-large-v3 transcripts, **single stream** of all speakers; text batches half the time (separate optimizer state); text masked 30% | 1M / 16 h audio (5-min items) | 3e-5 / 2e-4 | acoustic 2, text ±0.6 s random |
| Post-training | same audio, **PyAnnote diarization** splits one speaker from the residual, giving simulated two streams; text batches 10% | 100k / 8 h | 3e-6 / 5e-5 | 1, 0 |
| Fisher fine-tune | **Fisher**, 2000 h of telephone dialogue, separate channels, upsampled from 8 kHz to 24 kHz with AudioSR; one side randomly made "Moshi" | 10k / 40 min | 2e-6 / 4e-6 | 1, 0 |
| Instruct fine-tune | **>20k h synthetic** speech from the multi-stream TTS. Moshi's side is in one actor's voice (>70 styles in the text; Table 19 lists 92); the user voice is random | 30k / 2.7 h | 2e-6 / 2e-6 | 1, 0 |

Why Fisher: diarization-simulated streams have "no overlap, and the stream of an inactive speaker is perfectly silent", so real overlapping dialogue was needed.

Instruct-stage augmentation on the user stream:
- random gain from −24 to +15 dB, 50% of the time;
- DNS noise, 30% of the time, with silent stretches;
- simulated echo of Moshi into the user mic (scale 0–0.2, delay 100–500 ms);
- reverb.

**Loss (eq. 7).** L = (1/S) Σ_s [CE(text) + (Σ_{k≥2} α_k CE_k) / Σ α_k]. Text and audio carry equal weight overall; α = 100 for semantic tokens and 1 for acoustic tokens. In pretraining, PAD tokens are down-weighted by 50%.

**Synthetic data generator (§4.3, App. C).**
- A separate streaming multi-stream TTS is built from the same model with audio delayed 2 s behind text.
- It is fine-tuned on a 170 h set of real two-channel conversations, which Moshi itself never trains on.
- Voice is fixed by prefixing text and audio.
- Speech rate is controlled online by "a small bonus on [PAD] logits when this fraction [of padding] falls below a given target value".
- F.3 transcripts carry per-utterance style tags such as "(relieved)" and "(annoyed)". The paper does not state how the TTS consumes these tags.

## Numbers

**Generated-dialogue turn-taking (Table 9).**
- Protocol: Nguyen et al. 2023 (dGSLM).
- Moshi continues 1000 random 10 s Fisher prompts, 32 continuations each, at 3 temperatures, generating both sides.
- Definitions:
  - IPU: speech bounded by silences of at least 0.2 s;
  - Pause: a silence within one speaker;
  - Gap: a silence between speakers;
  - Overlap: both speakers active.
- Results:

| model | temp | cond. PPL | IPU | Pause | Gap | Overlap |
|---|---|---|---|---|---|---|
| Moshi | 0.8 | 41.9 | 35.1 s | 13.2 s | 12.5 s | 1.2 s |
| Moshi | 0.9 | 56.7 | 44.7 s | 9.1 s | 7.5 s | 2.2 s |
| Moshi | 1.0 | 79.3 | 50.8 s | 7.0 s | 4.5 s | 4.1 s |
| Ground truth (1000) | – | 59.6 | 51.1 s | 6.4 s | 4.2 s | 3.3 s |
| dGSLM best non-cascaded (50) | 1.0 | 195.9 | 41.4 s | 13.8 s | 10.7 s | 6.1 s |
| Cascaded (50) | 1.0 | 45.9 | 54.8 s | 0.0 s | 5.3 s | 0.0 s |

- **Sampling temperature alone moves overlap 1.2 → 4.1 s and gap 12.5 → 4.5 s.** Timing statistics are therefore a property of the sampled distribution, not of a gate.
- The paper does not report Full-Duplex-Bench; that benchmark postdates it.
- For Moshi's numbers on Full-Duplex-Bench as measured by others, see personaplex-2026.md, Table 2: for example, backchannel frequency 0.001 and smooth-turn-taking latency 0.265.

**Streaming ASR/TTS (§5.7), both with a 2 s delay.** TTS: 4.7% WER on LibriSpeech test-clean. ASR: 5.7% WER, with word alignment at 80 ms precision.

**Voice consistency (§6.3).**
- Over 100 h of generated conversation, Moshi's segment is closer to its own reference than to the user's in 98.7% of cases (10,249 vs 133).
- There is no drift between 20 and 45 s (98.4–99.3%, Table 14).
- This comes from training on one voice only, with no inference-time control.

**Model size and quantization (§5.8, Table 11b: Moshi after multi-stream instruct; sizes include quantization parameters, block 32).**

| format | size | MMLU (block 256 / 32) |
|---|---|---|
| BF16A8 | 16.74 GB | 49.7 |
| W8A8 | 9.20 GB | 47.6 / 47.6 |
| W6A8 | 7.70 GB | 48.1 / 48.3 |
| W4A8 | 5.18 GB | 39.8 / 42.2 |
| W3A8 | 4.18 GB | 27.7 / 29.9 |
| W2A8 | 3.17 GB | 24.5 / 24.9 |

- Audio quality holds down to 4 bits; artifacts grow at 3 bits and are severe at 2 bits (MOSNet and an entropy-based artifact detector).
- Linguistic ability is more fragile: 4-bit loses 5–10 MMLU points.
- The online demo keeps 8-bit weights.

**Mac and edge (repository):**
- MLX builds exist at int4, int8 and bf16. They are "tested … on a MacBook Pro M3".
- The FAQ's answer to "Can Moshi run on a M1, or smaller GPUs?" is "Sadly we do not think this is currently possible. Quantizing beyond 4 bits lead to dramatic decrease in quality."
- 12 GB GPU: "possible following instructions in issue #54"; 8 GB: "not possible at the moment".
- PyTorch without quantization needs a 24 GB GPU.
- MLX and Rust use a fixed buffer, and Moshi "stopped talking after 5 min" is expected. The PyTorch version can in principle run longer, but "we expect the quality to degrade … (we have no attention sink …)".
- The code's default context is 3000 steps (240 s); Table 1 says "3000 steps, e.g. 4 min".
- The repository gives no RAM-usage figures for the Mac.

**Fine-tuning (moshi-finetune README):**
- LoRA with rank 128 and scaling 2.
- Data: stereo WAV with Moshi on the left channel and the user on the right, plus timestamped transcripts.
- With 100 s sequences and batch 16: ≈12k tokens/s and a peak of 39.6 GB on one H100; 23.7 GB per GPU on 8×H100.

## How conditioning enters (and can it change within a conversation)

**Persona and voice in the paper.**
- Persona and voice are **baked in by fine-tuning**: one actor's voice is used for all of Moshi's synthetic instruct data.
- The FAQ says changing voice or personality "would require fine tuning".
- There is no speaker embedding, style vector or persona prompt in the released Moshi.
- Speaking style in a conversation (angry, "like a pirate") is requested **by the user in speech**. The model learned to follow such requests from synthetic dialogues. Style is thus conditioned through conversation content, and it can change mid-conversation only in that way.

**Time-varying controls the paper names (inference-time, discrete):**
1. **Token forcing on the text stream:** forcing EPAD starts speech immediately. This is per frame, so it can vary at every 80 ms step, but it is a hard intervention on one token.
2. **A logit bias on PAD** to hold a target speech rate. It is applied in the TTS derivative, as an online, state-dependent additive bias on logits.
3. **Temperature,** which moves gap and overlap statistics strongly (Table 9).

**Continuous-vector paths in the code (kyutai-labs/moshi; not described in the paper):**
- `LMModel` accepts a `condition_provider` and a `ConditionFuser` with fusing modes `sum` and `cross`; `prepend` is listed but rejected.
  - In `forward_text`, the `sum` condition is added to the summed token embeddings at the Temporal Transformer input: `input_ = input_ + sum_condition`.
  - The `cross` source is fed to cross-attention layers.
  - Conditioners are `lut` (a lookup table over discrete text labels) or `tensor`. The `TensorConditioner` "does basically nothing": it passes a [B, T, D] tensor and mask straight through.
  - Classifier-free guidance on text logits is implemented (`cfg_coef`, giving logits_null + (logits − logits_null)·cfg_coef).
- **The released Moshi config (`_lm_kwargs`) defines no conditioners and no fuser.** Released Moshi has no conditioning input.
- In `LMGen`, the sum and cross tensors are computed **once, when the streaming state is created**, and stored in `_LMGenState`. The fuser docstring calls `sum` "an extra sum offset shared for each step". The code exposes no per-step update. Changing the vector within a conversation would need a code change, though nothing architectural forbids it.
- Which Kyutai models use these hooks: Hibiki and the delayed-streams TTS/STT share this codebase (per the README). I did not read their configs, so I do not claim what they condition on.
- **Readouts:** `extra_heads` are optional linear heads (dimension 6 by default) on the Temporal Transformer output, softmaxed per step by `step_with_extra_heads`. `on_text_logits_hook` and `on_audio_hook` expose per-step logits and tokens. These are read-out hooks, not injection hooks. The released Moshi config sets no extra heads.

## Limits

- **Timing is never evaluated against a person's live behaviour** in the paper, only on self-generated two-sided Fisher continuations (Table 9). There is no evaluation of interruption handling, of backchannel timing as such, or of conditioning of timing on anything.
- The **user side has no text stream**, so all user understanding passes through audio tokens.
- **No visual input. No continuous affect or state input. No expressive control** except through what the user says and data style.
- Turn-taking is not separable from the rest of generation: the same sampling that picks words picks silence. There is no `is_listen` gate to couple to, unlike MiniCPM-o's design.
- English only. The MLX and Rust builds stop at about 5 min of context, and PyTorch beyond the training context is expected to degrade.
- Quantization below 8 bits costs reasoning quickly: 4-bit loses 5–10 MMLU points.
- Kyutai's own FAQ answer is that M1 is not currently possible.
- Instruct data is synthetic from a TTS that Moshi never sees real data for. The paper's style tags in F.3 have an unstated mechanism.

## Sources

- arXiv abstract and PDF: https://arxiv.org/abs/2410.00037, https://arxiv.org/pdf/2410.00037 (v2)
- Repository: https://github.com/kyutai-labs/moshi. Files read: README.md, FAQ.md, moshi_mlx/README.md, moshi/moshi/models/lm.py, moshi/moshi/models/loaders.py, moshi/moshi/conditioners/base.py, moshi/moshi/conditioners/tensors.py.
- Fine-tuning: https://github.com/kyutai-labs/moshi-finetune (README.md)
- Not reached: huggingface.co model cards (proxy 403).
