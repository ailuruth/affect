# Fang, Guo & Feng 2026: BayLing-Duplex — full-duplex speech dialogue from four dialogue-state tokens in one autoregressive LLM

Fang, Q., Guo, S. & Feng, Y. "BayLing-Duplex: Native Full-Duplex Speech Dialogue with a Single Autoregressive LLM." arXiv:2606.14528v1 (12 Jun 2026), cs.CL. ICT/CAS. Code: https://github.com/BayLing-Models/BayLing-Duplex

**What I read (2026-11-30):** the full arXiv PDF as extracted text: abstract, §1–6 (introduction, model, data construction, experiments, related work, conclusion), Limitations, Ethical Considerations and the reference list. The paper has no appendix. I read every table (Tables 1–5) and Algorithm 1. I did not open the code repository.

## The mechanism (exact)
- **Backbone.** GLM-4-Voice, used unchanged:
  - speech tokenizer: a Whisper-large-v3 encoder with a vector quantizer, 16 kHz audio → discrete tokens at f_s = 12.5 Hz (one token per 80 ms);
  - LLM: 9B decoder-only, initialised from GLM-4-9B, with speech tokens in its vocabulary;
  - speech decoder: flow matching + HiFi-GAN, adapted from CosyVoice.
- **No new modules or heads.** The only addition is four special dialogue-state tokens in the ordinary vocabulary. The paper says explicitly: "no extra classification head, attention-mask trick, or state machine".
- **Two-channel audio.** User track and assistant track are synthesised at equal length, with silence elsewhere. Both are tokenised: X = (x_1..x_Ts), Y = (y_1..y_Ts). Silence goes through the same encoder ("silence is tokenized by the same encoder rather than replaced by a special token").
- **Block-interleaved sequence (time-division multiplexing at block level).** Block b = [N user-speech tokens | M text tokens | N assistant-speech tokens]. They use N = 10, M = 5, so Δt = 0.8 s per block and 6.25 text tokens/s. The text channel has length T_z = T_s·M/N.
- **Causal shift.** Assistant text and speech are shifted one block ahead of the user channel. Text and assistant-speech tokens of block b correspond to wall-clock window [(b+1)Δt, (b+2)Δt). Minimum response latency is therefore one block, 0.8 s.
- **Text channel = "inner monologue" that carries the decision.** It never reaches the user but conditions the assistant-speech tokens of the same block. It is initialised to [SILENCE] everywhere and overwritten by each assistant utterance k, with boundary indices
  - j_k^ast = ⌊(s_k − Δt) f_s⌋ · M/N − 1,
  - j_k^epad = ⌈(e_k − Δt) f_s⌉ · M/N,
  - where s_k, e_k are the utterance's start and end times.
- **The four dialogue-state tokens:**
  - [SILENCE]: stay silent;
  - [ASSISTANT]: start of a reply;
  - [PAD]: text written, its speech still being emitted;
  - [EPAD]: text and speech of the reply both complete.
- **So the listen/speak/stop decision is next-token prediction** of [SILENCE] vs [ASSISTANT] (onset) and [EPAD] (stop) in the text slots, given the whole interleaved past. Interruption is the model emitting [EPAD]/[SILENCE] after user speech appears in the user channel.
- **Inference (Algorithm 1).** Each block:
  1. receive N user tokens;
  2. sample M text-channel tokens, masked to text + state tokens;
  3. sample N assistant-speech tokens, masked to speech tokens;
  4. decode and play at (b+1)Δt.
  The masking is needed at inference only ("without masking, the LLM occasionally emits cross-channel tokens"). On a mid-block barge-in, the in-flight assistant tokens finish before the next block re-conditions on the new user audio.
- **Backchannels.** No assistant-backchannel mechanism exists. The Limitations say: "backchannels, multi-party conversation, and emotion-aware turn-taking are not explored."

## Training
- **Data.** 200K multi-turn speech-to-speech dialogues (from Fang et al. 2025b; Alpaca and UltraChat rewritten by Llama-3.3-70B-Instruct). Voices: CosyVoice zero-shot cloning, diverse for the user and a single uniform voice for the assistant. Each dialogue is converted twice:
  - **turn-taking:** a fixed **0.8 s gap** from user end to assistant start; the gap from assistant end to the next user utterance ~ Uniform(0.5, 3.0) s;
  - **interruption:** the user re-enters at a random point in the assistant's reply; the assistant stops after δ_react ~ Uniform(0.8, 2.0) s.
  200K of each, mixed 1:1, for **400K samples in total, all synthetic**.
- **Stage I, SFT.** Cross-entropy only on text-channel and assistant-speech positions; the user channel gets no loss. Per-token weights: L_SFT = Σ ω_i ℓ_i / Σ ω_i, with ω_sil for [SILENCE] and ω_role for [ASSISTANT]/[EPAD]. Final setting ω_sil = 0.1, ω_role = 10. Other settings:
  - full fine-tuning of the LLM; tokenizer and decoder frozen;
  - 1 epoch, batch 32, peak LR 1e-5, cosine schedule with 10% warm-up;
  - LLaMA-Factory.
- **Stage II, DPO on timing only.** L = L_DPO + λ_ftx · L_SFT(s+), with π_ref = the Stage I checkpoint. Each positive is an SFT sample; its negative is the same sample with only the assistant timing perturbed:
  - turn-taking negative: the gap is replaced by Uniform(2, 5) s;
  - interruption negative: the reaction delay is replaced by Uniform(3, 5) s.
  Positive and negative share the user audio and the text w_k, "so the DPO objective is forced to focus its update on the dialogue-state tokens". Settings: 200 steps, LR 3e-7, β = 0.5, λ_ftx = 0.5.

## Numbers
All are on synthetic test audio. Temperature 0.8. Timing is measured with Silero VAD on the output waveform; the evaluation never reads the special tokens.
- **Spoken QA, no external VAD (Table 1), accuracy %.**
  - Llama Questions (N=300): Moshi 21.0 / SFT 44.3 / +DPO 46.0.
  - Web Questions (N=2032): Moshi 9.2 / 18.0 / 18.1.
- **Turn-taking and interruption on InstructS2S-Eval (Table 2).** 199 instructions; for interruption, adjacent items are paired into 199 two-utterance audios.

  | Model | TT SR@3s | S2S | Overlap (s) | ISR@2s | Q2 S2S |
  |---|---|---|---|---|---|
  | Moshi | 71.9 | 2.17 | 2.07 | 81.9 | 2.45 |
  | BayLing-Duplex SFT | 88.9 | 3.23 | 1.51 | 91.4 | 2.95 |
  | BayLing-Duplex +DPO | 92.0 | 3.39 | 1.10 | 100.0 | 3.27 |

  - TT SR@3s: the share of items where the reply starts within 3 s of the user's end.
  - S2S: a GPT-4o 1–5 judgement.
  - Overlap: seconds from barge-in to assistant stop.
  - ISR@2s: the share with Overlap ≤ 2 s.
  - Q2 S2S: the S2S score of the reply to the interrupting question.
- **Token-weight ablation (Table 3), TT SR@3s.**
  - Uniform weights (ω = 1) collapse the model to near-permanent silence: 60.3%. Its 100% ISR is degenerate, because a model that rarely speaks needs no time to stop.
  - ω_sil = 0.1 alone: 82.4%. ω_role = 10 alone: 73.9%. Both together: 88.9%.
- **DPO sweep (Table 4).** ISR@2s is 100% in every setting. TT SR@3s ranges 86.4–92.0 and S2S 3.30–3.39.
- **Duplex vs turn-based SFT on the same data (Table 5).** Llama Q. 44.3 vs 45.3, Web Q. 18.0 vs 15.9, Alpaca S2S 3.23 vs 3.16.
- **Full-Duplex-Bench and FD-Bench are not reported.**

## What controls timing and style
- **Timing comes entirely from the training data's timing distributions** (the fixed 0.8 s reply gap, the Uniform(0.8, 2.0) s reaction delay) plus the token weights and the timing-only DPO negatives. The DPO stage is a direct lever on *when* the state tokens fire, separate from *what* is said: positive and negative differ only in timing.
- **Granularity is 0.8 s.** Decisions can occur only at text slots inside 0.8 s blocks.
- **Nothing external modulates timing or style.** There is no persona, emotion, speaker or user-state input; the assistant voice is a single fixed voice. Style of speech is whatever GLM-4-Voice produces from the text channel.

## Limits / open problems (as stated)
- The training and evaluation audio is entirely synthetic: single-speaker, near-field, noise-free. Noise, reverberation and competing speakers are untested.
- Backchannels, multi-party conversation and emotion-aware turn-taking are not explored.
- N = 10 caps minimum latency at 0.8 s; there is no sweep over N.
- The model inherits GLM-4-Voice's biases.
- My observation, not the paper's: the "dialogue state" here is a discrete four-symbol token alphabet, a label-like decision. It offers no hook for a continuous external state.

## Sources
- Abstract: https://arxiv.org/abs/2606.14528
- HTML: https://arxiv.org/html/2606.14528
- PDF (read): https://arxiv.org/pdf/2606.14528
- Code (not opened): https://github.com/BayLing-Models/BayLing-Duplex
