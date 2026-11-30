# Roy et al. 2026: PersonaPlex, voice and role control for full-duplex speech models

Roy, R., Raiman, J., Lee, S., Ene, T.-D., Kirby, R., Kim, S., Kim, J. & Catanzaro, B. (NVIDIA). "PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models." arXiv:2602.06053v1 [cs.CL], 14 Jan 2026. Preprint under review at ICASSP 2026. https://arxiv.org/abs/2602.06053

**What I read (2026-11-30):**
- **The arXiv v1 PDF, all 7 pages, as extracted text:** §1–5, Appendix A and A.1, and Tables 1–7. Table 2 and Table 6 were checked against the layout-preserving extraction. Fig. 1 was read only from its caption and the extracted labels.
- **The repository NVIDIA/personaplex (main branch, fetched 2026-11-30):**
  - README.md;
  - `moshi/moshi/models/lm.py`: the LMGen system-prompt code, `load_voice_prompt*`, `step_embeddings`, the sine and silence frames, prompt pinning;
  - `moshi/moshi/server.py`: per-session prompt handling;
  - `moshi/moshi/offline.py`: `wrap_with_system_tags`.
- **Not reached:** the Hugging Face model card (the proxy refused huggingface.co).
- **Not read:** the Full-Duplex-Bench paper that defines the metrics. Its metric definitions below are general knowledge, not read.

## The mechanism (exact)

**Architecture.**
- PersonaPlex is Moshi unchanged: weights initialized from Moshi, "without altering their underlying architecture".
- It has three input streams: user audio, agent text and agent audio. It uses the Temporal and Depth Transformers and the Mimi codec at 12.5 Hz.
- All duplex behaviour (turn-taking, backchannel, interruption) is learned in the joint token distribution, as in Moshi. There is no gate or VAD head.
- One caveat: when the authors evaluate Qwen-2.5-Omni, they borrow Freeze-Omni's VAD, because "none was originally provided".

**Hybrid System Prompt.** Two segments are concatenated in time before the dialogue starts:
- **Text prompt segment (role):** "forcing scenario-specific text tokens on the agent text channel while keeping the agent audio channel silent".
  - The text is wrapped as `<system> … <system>`.
  - In code, `_step_text_prompt_core` steps one frame per text token, with agent audio set to a fixed SILENCE token frame.
- **Voice prompt segment (voice):** "supplying a short speech sample on the agent audio channel while padding the agent text channel". Later agent speech then clones that voice zero-shot.
- **User channel during the prompt:** "replaced with a 440 Hz sine wave", for stable conditioning. In code this is a constant SINE_TOKENS frame.
- **Delimiters:** custom text and audio delimiters mark the boundary. In code, 0.5 s of silence frames follow the prompts.
- **Order:** the order of the two segments makes no difference to performance. Voice comes first, so a fixed voice can be prefilled.
- **Loss:**
  - the loss on the system prompt is masked;
  - "non-semantic audio tokens" are down-weighted by 0.02;
  - padded text tokens are down-weighted by 0.3, "following Moshi".

**Code facts (repository, beyond the paper):**
- **Pre-packaged voices are `.pt` files**, not speaker embeddings in the usual sense. `load_voice_prompt_embeddings` loads
  - `embeddings`: the per-frame Temporal-Transformer input embeddings saved while stepping through a voice clip;
  - `cache`: the token cache.
- `step_embeddings(embeddings)` replays these **continuous input embeddings directly into the Temporal Transformer**, bypassing token embedding lookup. This is the only path in the code read that feeds a non-token vector in. It is used to replay a recorded prompt, not to inject an external state.
- **Prompt pinning** (on by default): the system prompt's KV entries stay in context for the whole conversation and also act as the attention sink. The rest of the 2048-frame window slides, so memory is about (2048 − prompt frames)/12.5 s, roughly 2.5 min.
  - A prompt costs 12.5 frames per second of voice, plus 1 frame per text token, plus 11.
  - `max_pinned_frames` defaults to 512.
  - Pinning "must be decided here, before streaming starts".
- **Prompts are per session:** `server.py` reads `voice_prompt` and `text_prompt` from the connection query, then resets streaming state.
- `step()` accepts forced `moshi_tokens` and `text_token` at any frame. Mid-conversation forcing is thus mechanically possible, but the paper neither trains nor evaluates it.

**Training data (paper, §3.2 and §4):**
- **Transcripts:** written by Qwen3-32B and GPT-OSS-120B.
  - Service dialogs are generated hierarchically: domain, then scenario, then a description, then a full transcript, then a role context.
  - QA dialogs are two-turn and use one fixed role: "You are a wise and friendly teacher. Answer questions or provide advice in a clear and engaging way."
- **Voices:** 26,296 single-speaker samples from VoxCeleb, Libriheavy, LibriTTS, CommonAccent and Fisher; 2,630 are held out for similarity tests.
- **Audio synthesis:**
  - service dialogs use Dia, a two-speaker TTS that captures "timing, interruptions, and room tone";
  - QA dialogs use Chatterbox, with turns stitched together;
  - silence padding between turns simulates turn-taking, and **"inserting negative-duration silence … simulates barge-in and interruption."**
- **Totals:** 1840 h / 105,410 service dialogs and 410 h / 39,322 QA dialogs.
- **Fine-tune:**
  - Adam with cosine schedule;
  - LR 4e-6 for the Depth Transformer and 2e-6 for the Temporal Transformer;
  - 24,576 steps, batch 32;
  - maximum sequence 2048 tokens, which equals 163.84 s;
  - **6 h on 8×A100.**
- **Released checkpoint (App. A), which differs from the paper:**
  - additionally trained on **7,303 Fisher conversations (1,217 h)** "to improve natural backchanneling, expressions, and emotional responses";
  - each conversation is labelled by GPT-OSS-120B with a prompt at minimal, topic-specific or highly detailed level, for example "You enjoy having a good conversation.";
  - synthetic dialogs use TortoiseTTS voices with Praat pitch and formant augmentation, and Chatterbox for all speech.

## Numbers

**Full-Duplex-Bench (Table 2, paper model).**
- Latency units are not stated in the table; they are seconds in FD-Bench (general knowledge, not read).
- Columns: Pause handling on synthetic and Candor data (takeover rate TOR, ↓); Backchannel (TOR ↓, frequency ↑, JSD ↓); Smooth turn-taking (TOR ↑, latency ↓); User interruption (TOR ↑, GPT-4o score ↑, latency ↓).

| model | Pause syn TOR | Pause Candor TOR | BC TOR | BC freq | BC JSD | Turn TOR | Turn lat | Interr. TOR | GPT-4o | Interr. lat |
|---|---|---|---|---|---|---|---|---|---|---|
| PersonaPlex | 0.584 | 0.662 | 0.327 | 0.025 | 0.649 | 0.992 | 0.070 | 1.000 | 4.210 | 0.400 |
| Qwen-2.5-Omni | – | – | – | – | – | – | – | – | 4.590 | 2.740 |
| Freeze-Omni | 0.642 | 0.481 | 0.636 | 0.001 | 0.997 | 0.336 | 0.953 | 0.867 | 3.615 | 1.409 |
| Gemini | 0.255 | 0.310 | 0.091 | 0.012 | 0.896 | 0.655 | 1.301 | 0.891 | 3.376 | 1.183 |
| Moshi | 0.985 | 0.980 | 1.000 | 0.001 | 0.957 | 0.941 | 0.265 | 1.000 | 0.765 | 0.257 |
| dGSLM | 0.934 | 0.935 | 0.691 | 0.015 | 0.934 | 0.975 | 0.352 | 0.917 | 0.201 | 2.531 |

**Released checkpoint (Table 6).**

| Pause syn | Pause Candor | BC TOR | BC freq | BC JSD | Turn TOR | Turn lat | Interr. TOR | GPT-4o | Interr. lat |
|---|---|---|---|---|---|---|---|---|---|
| 0.358 | 0.431 | 0.273 | 0.042 | 0.662 | 0.908 | 0.170 | 0.950 | 4.290 | 0.240 |

- Adding real Fisher dialogue lowers false takeovers during pauses (0.584 → 0.358) and raises backchannel frequency (0.025 → 0.042).
- It also makes turn-taking slower and less certain: latency 0.070 → 0.170, TOR 0.992 → 0.908.
- Moshi's pause TOR of about 0.98 means it takes the turn during almost every user pause.

**Other results:**
- **Naturalness DMOS (Table 1, AMT raters, 1–5):**
  - PersonaPlex 3.90 ± 0.15 on the FD-Bench user-interruption category and 3.59 ± 0.12 on Service-Duplex-Bench;
  - Gemini 3.72 / 3.22; Moshi 3.11 / 2.83;
  - 202 raters / 1616 samples (service) and 152 / 1216 (interruption).
  - Released-checkpoint DMOS with a separate pool (Table 7): 2.95 ± 0.25 vs Gemini 2.80 and Moshi 2.44, "not directly comparable to Table 1".
- **Speaker similarity** (WavLM-TDNN cosine between voice prompt and output): PersonaPlex 0.57; the released checkpoint 0.65; Moshi 0.10; Gemini 0.00.
- **Service-Duplex-Bench:** 50 roles × 7 single-turn probes = 350 questions, scored by GPT-4o. Mean: Gemini 4.73, PersonaPlex 4.48, Freeze-Omni 4.02, Qwen-2.5-Omni 2.76, Moshi 1.75.
- **Data scale (Table 5):** at 25% of the data, SSIM is 0.54 and FD-Bench GPT-4o is 4.44. Service adherence rises with data: 4.20 → 4.24 → 4.48. FD-Bench is already strong with little data.
- **Compute and memory:**
  - The paper gives no latency-in-ms profile, no memory figure and no Mac or edge figure.
  - The README offers `--cpu-offload` "if your GPU has insufficient memory", and cites 96 concurrent real-time requests on an RTX Pro 6000 via vLLM-Omni.
  - The model is the 7B Moshi architecture (`personaplex-7b-v1`).

## How conditioning enters (and can it change within a conversation)

- **Role** is conditioned by **text tokens forced on the agent's own text channel** before the dialogue: a prefix in the model's own output stream, not a separate instruction channel.
- **Voice** is conditioned by **audio tokens forced on the agent's own audio channel**: an in-context sample, which in code is stored as replayable input embeddings.
- **Static within a conversation.** Both prompts are prepended once per session, pinned in the KV cache, and set from connection parameters. The paper has no mechanism, training signal or evaluation for changing role, voice or style mid-dialogue.
- There is **no adapter, no speaker-embedding vector, no conditioning token stream running in parallel, and no continuous control.**
- Emotional and expressive behaviour ("expressions, and emotional responses") is attributed to the Fisher training data and to prompt text such as "Have an empathetic discussion…", not to any control.
- The only per-frame levers available are Moshi's: forcing tokens and sampling parameters. The README's prompting guide prescribes "You enjoy having a good conversation." for the pause, backchannel and turn-taking categories of FD-Bench. This shows the text prompt also shifts timing behaviour, but this is not quantified.

## Limits

- Timing evaluation is FD-Bench only. There is no analysis of *why* timing changes, and no condition-to-timing mapping. The large backchannel and turn-taking shifts between the paper and released checkpoints come from data changes alone.
- Persona means role text plus voice timbre. Prosody, emotion and expressivity are not conditioned or measured, beyond DMOS.
- There is no visual channel and no face.
- The system prompt is frozen per session. Long conversations slide a window of about 2.5 min behind a pinned prompt.
- Training is almost entirely on synthetic LLM and TTS dialogue. Interruption is simulated by negative silence in stitched single-speaker TTS. Realism of overlap rests on Dia and, in the release, Fisher.
- No ablation separates the text-prompt and voice-prompt contributions to duplex timing.
- Evaluation of role adherence is by a GPT-4o judge on single-turn probes.

## Sources

- arXiv abstract and PDF: https://arxiv.org/abs/2602.06053, https://arxiv.org/pdf/2602.06053 (v1)
- Repository: https://github.com/NVIDIA/personaplex. Files read: README.md, moshi/moshi/models/lm.py, moshi/moshi/server.py, moshi/moshi/offline.py.
- Weights: https://huggingface.co/nvidia/personaplex-7b-v1 (not reached; proxy 403)
- Base model: Défossez et al. 2024, see defossez-2024-moshi.md
