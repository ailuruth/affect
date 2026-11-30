# MultiTalk: which paper is meant. Main reading: Wang, Ren et al. 2026, "MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation"; face-side alternative: Kong et al. 2025, "Let Them Talk" (MeiGen MultiTalk)

**Main.** Wang, K., Ren, H., Lu, Z., Yang, Y., Zong, Z., Zhan, M. & Li, H. "MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation." arXiv:2609.36903v1 (29 Sep 2026), cs.CL. NeurIPS 2026. CUHK MMLab and CPII.
- Data: https://huggingface.co/datasets/MultiTalk/MultiTalkPT, …/MultiTalkFT, …/MultiTalkBench.
- Code: https://anonymous.4open.science/r/MultiTalk/

**Face-side alternative.** Kong, Z., Gao, F., Zhang, Y., Kang, Z., Wei, X., Cai, X., Chen, G. & Luo, W. "Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation." arXiv:2505.22647v1 (28 May 2025), cs.CV. Sun Yat-sen University, Meituan and HKUST. Project: https://meigen-ai.github.io/multi-talk/

**Which one is meant.** The operator lists "MultiTalk" among the duplex readings, next to Duplex-MPE, PersonaPlex, BayLing-Duplex and DuplexOmni. arXiv:2609.36903 is the only "MultiTalk" that is a full-duplex model and benchmark, and it evaluates **MiniCPM-o 4.5** as a baseline. I take it as the intended paper. The MeiGen video-generation paper (2505.22647) is the candidate for the face side.

**Other papers titled MultiTalk** (arXiv title search, 2026-11-30; judged on abstract only):
- 2406.14272, Sung-Bin et al., Interspeech 2024: multilingual speech-driven **3D talking head** with a 420 h, 20-language video dataset and language-specific style embeddings. Lip-sync only.
- 2409.16455, Devarakonda et al.: LLM task planning with introspective and extrospective dialogue loops. Robotics; off-topic.
- 2102.01263, Dou et al., AAAI-21: a highly branching written-dialogue dataset. Off-topic.

**What I read (2026-11-30):**
- 2609.36903: arXiv HTML v1, §1–5 and Appendices A–E (E only up to E.4).
- 2505.22647: arXiv HTML v1, abstract, §1–4.1 and the limitations sentence. Results tables only in part.

## What it is / measures (exact)

### 2609.36903 (full-duplex MultiTalk)
**Contributions:**
1. **Data engine and corpus.** 57.6k h of synthetic parallel-stream English–Chinese dialogue:
   - MultiTalkPT: 54.4k h, dyadic, for bilingual pre-training;
   - MultiTalkFT: 3.2k h, multi-party, with per-speaker streams and system prompts.

   Scripts come from two LLM calls (scenario and cast, then a dialogue with 2–9 participants, mostly 3, and 50–300 turns) under explicit protocol rules:
   - backchannels are short turns inserted between another speaker's turns;
   - interruptions are marked with an em-dash;
   - overlap flags;
   - silence turns of 1–5 s;
   - a **5-dim TTS control vector per turn: emotion, intensity, speed, volume, dialect**.

   Rendering: IndexTTS2 with an 8-dim emotion vector (one-hot category × intensity), multi-channel mixing with the assistant on channel 0, and gap compression giving 0.2–0.6 s cross-speaker overlap (1–2 s after an interruption). Montreal Forced Aligner provides word alignment. Emotion seeds come from dair-ai/emotion (discrete labels).
2. **MultiTalkBench.** 104 samples from the test splits of real multi-party corpora with close-talk microphones: AMI, ICSI, CHiME-6, AISHELL-4, AliMeeting, AISHELL-5 and MagicData-RAMC. Average 32.6 min, max 43.6 min, 56.5 h in total.
   - The model plays one named target participant; the others are replayed from ground truth.
   - Scoring: a Gemma-4-31B LLM judge makes **six calls per sample** over a transcript in which the model's **offline output (segmented at 1.2 s silences)** is interleaved with the ground-truth peers.
   - Groups:
     - General (Clarity, Relevance, Agenda fit, Contribution);
     - Multi-Party IQ (Speaker tracking, Differentiated response, Information integration, Disagreement handling, Group awareness, Noise resistance);
     - Role-conditional (Facilitator, Driver, Collaborator or Evaluator).
   - Each dimension is an ordinal 1–5; the three judge groups are weighted ⅓ each.
   - **Participation** is mechanical: r = (span of the target's utterances) / (span of the meeting), and P₁ = 100·max(0, 1 − |r_model − r_GT|).
   - Judge–human Spearman ρ: 0.898 on the Final score; ≥ 0.845 for every group (100 human-rated samples).
   - **The paper states that these content scores "do not directly measure response latency or interruption timing."**
3. **Moshi-MTB.** Moshiko-7B, architecture unchanged, with all non-target speakers mixed into the user channel. Trained on MultiTalkPT for 5,000 steps (peak LR 3e-5), then on MultiTalkFT for 200 steps. Compute: 560 + 33 H800 GPU-hours. TTS rendering took 64 GPUs × 30 days.

### 2505.22647 (MeiGen "MultiTalk", audio-driven multi-person video)
- **Task:** given a multi-stream audio input, a reference image and a text prompt, generate a video of several people conversing, with lip motion bound to the right person.
- **Model:**
  - base: Wan2.1-I2V-14B (DiT, 3D VAE);
  - audio: Wav2Vec features with a ±k-frame context, then an audio adapter (MLP compression to the latent frame rate), entering through a **new audio cross-attention layer after the text cross-attention in each DiT block**;
  - **L-RoPE.** Rotary angles come from per-token *labels*: person 1 latents get labels 0–4, person 2 gets 20–24, background 12; audio stream 1 gets label 2, stream 2 gets label 22. Person regions are found adaptively from the reference-to-video self-attention map. This binds each audio stream to one person.
- **Training:**
  - **only the audio cross-attention and adapter are trained**; the rest is frozen. Full fine-tuning degraded instruction following;
  - multi-task AI2V + I2V, the latter with zeroed audio;
  - 2k h single-person data, then 100 h of two-person conversation; 64 H800 GPUs.
- **Evaluation:** HDTF, CelebV-HQ and EMTD, plus 40 internet videos (MTHM), scored with FID, FVD, E-FID, Sync-C and Sync-D.
- **Limitation (as stated):** facial expression is worse with synthesised than with real audio.

## Numbers

### MultiTalkBench (Table 2, 2609.36903)
| | Qwen3-Omni-30B | **MiniCPM-o-4.5 (9B)** | PersonaPlex-7B | **Moshiko-7B** | Moshi-MTB | Human |
|---|---|---|---|---|---|---|
| General | 6.93 | 16.35 | 2.76 | 4.96 | 18.73 | 80.53 |
| Multi-Party IQ | 2.81 | **9.00** | 1.71 | 2.41 | 8.56 | 64.18 |
| Role-conditional | 5.08 | 7.81 | 3.10 | 6.62 | 12.16 | 61.51 |
| Participation | 13.71 | 37.10 | 97.87 | 97.86 | 91.94 | 100.00 |
| **Final** | 4.94 | 11.05 | 2.52 | 4.66 | 13.15 | 68.74 |
| EN / ZH | 4.54 / 5.49 | 7.25 / 16.23 | 4.27 / 0.14 | 7.82 / 0.36 | 10.87 / 16.27 | 68.35 / 69.28 |

- MiniCPM-o-4.5 sub-scores: Speaker tracking 13.60; Group awareness 14.40; Noise resistance 8.23; Information integration 9.38.
- **Separate interaction-timing measurement** (§3.2 text; the protocol is not described in what I read):

  | Model | Response onset latency | Stop latency | Backchannel continuation | Side-conversation ignoring |
  |---|---|---|---|---|
  | Moshi-MTB | 870 ms | 2230 ms | 94.1% | 98.8% |
  | Moshiko-7B | 782 ms | 5475 ms | 93.7% | 92.0% |

  No such numbers are given for MiniCPM-o.
- MiniCPM-o-4.5's low Participation score (37.10) means its speaking span differs from the human target's.

### 2505.22647
Talking-head tables (HDTF, CelebV-HQ) compare against AniPortrait and others on Sync-C/D, E-FID, FID and FVD. I did not transcribe the full tables; none of them involves listening behaviour or any full-duplex system.

## How a system must be run (protocol)
- **MultiTalkBench.**
  - The model under test receives the other participants' audio, from per-speaker channels, for a meeting of 10–43 min, plus a **persona prompt** (a 10-field profile written by an LLM) and a scenario paragraph.
  - Its own speech is recorded and transcribed into timestamped tokens, segmented at 1.2 s gaps.
  - That **offline output** is spliced into the ground-truth transcript.
  - The judge is Gemma-4-31B-it, with six calls per sample.
  - The other speakers do **not** react to the model: they are replayed from ground truth.
- **Respect for a coupled system** (my reading):
  - The benchmark is **content-level and offline-judged**, with no timing metric except the participation span.
  - It needs **text persona prompts**. For a design that forbids prompt-text control of behaviour, the protocol's own persona prompt is a protocol input, not a coupling channel, and it should be kept as published.
  - It is not one of the three timing benchmarks the operator named. It is a fourth, optional test of long-horizon, multi-party coherence.

## Relevance and limits
- **2609.36903: relevant to the interaction layer, not to the face.**
  - It shows that multi-party and long-horizon competence in a Moshi-style model is driven by training-data composition (adding MultiTalkFT: 7.95 → 13.15).
  - It gives MiniCPM-o-4.5 baselines (Final 11.05, Multi-Party IQ 9.00, the best among baselines).
  - Its data engine already parameterises affect in the training data: an emotion, intensity, speed and volume vector per turn, from **discrete emotion labels**. That conflicts with the brief's no-labels rule if reused as-is. The engine and the 57.6k h corpus could still serve as timing and overlap pre-training data with the affect controls ignored.
  - Its timing numbers (stop latency, backchannel continuation, side-conversation ignoring) come with no protocol in what I read.
- **2505.22647: the face-side candidate, but not label-free state-driven listener motion.**
  - It drives lip sync and expression from **the person's own speech audio** through an adapter-only, cross-attention side network on a frozen 14B video DiT.
  - Methodologically it is relevant as a "frozen base + trained cross-attention" conditioning pattern (cf. the adapter and cross-attention family in the problem file). L-RoPE is a neat way to *bind* a conditioning stream to a region by label-rotated positions.
  - But:
    - it is offline diffusion video generation, far from real time on an M1 Pro;
    - it animates speakers from their audio and says nothing about listening faces, backchannel nods or smiles, or internal state;
    - the text prompt carries the instructions for motion.
  - It does not answer "label-free, state-driven facial motion". At most it is a reference for conditioning-injection design.
- **2406.14272** (3D talking head) is lip-sync only, from the abstract. Not relevant to listener expression.

## Sources
- https://arxiv.org/abs/2609.36903 (HTML v1 read)
- https://arxiv.org/abs/2505.22647 (HTML v1 read, main text)
- https://arxiv.org/abs/2406.14272, https://arxiv.org/abs/2409.16455, https://arxiv.org/abs/2102.01263 (abstracts via the arXiv API only)
- https://huggingface.co/datasets/MultiTalk/MultiTalkBench (cited in the paper; not opened)
- https://meigen-ai.github.io/multi-talk/ (cited; not opened)
