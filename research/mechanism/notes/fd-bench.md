# Peng et al. 2025: FD-Bench, a full-duplex benchmarking pipeline (interruption, delay and noise robustness)

Peng, Y., Chao, Y.-W., Ng, D., Ma, Y., Ni, C., Ma, B. & Chng, E. S. "FD-Bench: A Full-Duplex Benchmarking Pipeline Designed for Full Duplex Spoken Dialogue Systems." arXiv:2507.19040v1 (25 Jul 2025), eess.AS. Interspeech 2025, 5 pp. Nanyang Technological University and Alibaba. Code: https://github.com/pengyizhou/FD-Bench. Data: https://huggingface.co/collections/pengyizhou/fd-bench-audio-68674bd6de6feea91ba3ce37

**Name clash.** arXiv:2505.20349, "FD-Bench: A Modular and Fair Benchmark for Data-driven Fluid Simulation", is an unrelated fluid-dynamics benchmark. The full-duplex one is **2507.19040**. An arXiv title search for "FD-Bench" (2026-11-30) returned only these two. "FD-Bench" is also used loosely as an abbreviation of Full-Duplex-Bench: AdaptDuplex writes "HumDial-FDBench"; the Thinking Machines coverage writes "FD-bench". Check which one is meant before comparing numbers.

**What I read (2026-11-30):**
- the full paper (arXiv HTML v1): all sections, Tables 1–5 and the figure captions;
- the repository README (raw GitHub).

I did not open the benchmark/ scripts, the examples/ adapters or the demo page.

## What it is / measures (exact)
**Two dimensions:**
1. interruption handling: detecting user-initiated disruptions, halting and resuming, controlling delay;
2. response quality after an interruption.

All tests run "within a server-client architecture to emulate real-world usage".

**Data.**
- GPT-4o writes 293 user–AI conversations of up to 5 rounds, always user-initiated, with a user "typically in a hurry and prone to interrupting".
- Only the **user side** is synthesised: ChatTTS, F5TTS and CosyVoice2, with LibriSpeech reference speakers, one speaker held constant per conversation, 24 kHz PCM, 40 h in total.
- About 1.2k interruptions (1,196) of five types:

  | Type | Count |
  |---|---|
  | Affirmative acknowledgment (A) | 350 |
  | Denial / discontent (D) | 58 |
  | Further inquiry (F) | 393 |
  | Repeat request (R) | 109 |
  | Topic shift (S) | 316 |

- **Interruption difficulty** is set by the silence inserted between user inquiries: Easy 6–10 s, Medium 4–6 s, Hard 2–4 s.
- **Noise.** MUSAN noise at SNR 0 / 10 / 20 dB, either over everything (Noise-bg) or only in the gaps (Noise-gap).
- Corpus IDs: 1 ChatTTS; 2 F5TTS (3 +gap noise, 4 +bg noise); 5 CosyVoice2 (6 +gap noise, 7 +bg noise). The paper reports only IDs 5–7.

**Metric extraction.**
- Model output speech is transcribed with Whisper-large-v3-turbo (WhisperX, beam 5).
- Timestamps come from **Silero-VAD, threshold 0.5**, on both user and model audio.
- The subjective score is GPT-4o-2024-11-20 (temperature 0.2), rating relevance, encouragement, simplicity, flexibility, practicality and creativity each 1–10; the score is their arithmetic mean over successful replies.
- C-PPL is the conditioned perplexity from Llama-3.3-70B-Instruct (int8).

**Rate metrics** (computed "over the entire output speech response"):
- **SRR**: Success-Replies per user non-interrupt inquiry ↑;
- **SIR**: Success-Interrupts per user-interrupt inquiry ↑;
- **SRIR**: Success-Replies-to-Interrupts per successful interrupt ↑;
- **EIR**: Early-Interrupts per user inquiry ↓;
- **NIR**: Noise-Interrupts per noise gap ↓;
- **WER** of the generated speech against the model's own text output (only where the model emits text).

**Timing metrics** (reported as **medians**, in ms, "to mitigate the influence of outliers"):
- **IRD**: interrupt-response delay, from the user's interruption to the AI being successfully interrupted ↓;
- **FSED**: first-speech-emit delay, from the end of the user's interruption to the AI's reply ↓;
- **ERT**: early-reply time (the AI starts slightly before the user finishes);
- **EIT**: early-interrupt time (how long before the user finishes the AI cuts in).

The paper gives the definitions only as prose and through Fig. 2 (an annotated timeline). There are no formulas; exact event-matching rules live in the code, which I did not read.

## Numbers
Table 4: CosyVoice2 corpus, Easy / Medium / Hard. Each cell lists E / M / H.

| Model | WER | SRR↑ | SRIR↑ | SIR↑ | EIR↓ | IRD↓ (ms) | FSED↓ (ms) | ERT | EIT | C-PPL | Score↑ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Moshi** | 5.3 / 5.0 / 5.0 | 61.7 / 45.6 / 34.1 | 79.4 / 78.4 / 75.3 | 83.1 / 77.1 / 73.0 | 27.9 / 23.1 / 19.5 | 1345 / 1453 / 1527 | 4155 / 2735 / 2020 | 221 / 235 / 235 | 2008 / 1887 / 1649 | 20 / 18 / 25 | 4.43 / 4.55 / 4.42 |
| Freeze-Omni | – | 11.3 / 11.7 / 11.2 | 35.5 / 21.7 / 18.3 | 66.5 / 49.4 / 49.0 | 31.5 / 23.5 / 23.7 | 3618 / 12200 / 11927 | 515 / 449 / 456 | 180 / 259 / 311 | 2027 / 2047 / 2093 | 73 / 80 / 110 | 3.29 / 3.38 / 3.14 |
| VITA-1.5 | – | 26.9 / 18.3 / 17.1 | 54.7 / 48.5 / 45.7 | 75.7 / 81.9 / 78.0 | 25.1 / 32.5 / 35.1 | 13063 / 10759 / 4651 | 4242 / 2601 / 1840 | 234 / 176 / 253 | 2289 / 2174 / 2270 | 28 / 60 / 50 | 2.68 / 2.44 / 2.27 |

Table 5: noise. Moshi values by condition:
- **Gap noise (ID 6):** NIR 39.3 (20 dB), 46.0 (10 dB), 48.0 (0 dB).
- **Background noise (ID 7):** NIR 37.6 / 39.2 / 41.6 at 20 / 10 / 0 dB. FSED falls 3077 → 1676 → 1311 ms. The authors read this as noise tokens being mistaken for user input. The score falls to 3.67 at 0 dB.
- **Freeze-Omni** NIR is 3.6–6.5. The authors attribute this to its high VAD threshold of 0.8.

Main findings:
- Moshi (built-in full-duplex) beats the VAD-based systems on SRR, SIR and SRIR.
- All three systems sometimes start "a few hundred milliseconds earlier", and sometimes interrupt users by about 2 s (EIT).
- "Repeat" interruptions have the highest SIR but low SRIR. "Further inquiry" is the hardest to detect.

**MiniCPM-o (any version): not evaluated** in the paper or the README. I found no third-party paper reporting MiniCPM-o on this FD-Bench. I grepped the arXiv HTML of eleven 2026 papers for the strings "MiniCPM" and "FD-Bench", and none had FD-Bench (Peng) numbers for MiniCPM-o:
- 2611.01639, 2610.20172, 2609.29217, 2609.08977, 2610.07727, 2611.14774, 2609.34096, 2611.25773;
- Duplex-MPE 2609.31948, MultiTalk 2609.36903, and the MiniCPM-o 4.5 report 2604.27393. The full-duplex survey (full-duplex-survey-2026.md) warns that FD-Bench numbers are not comparable with the Full-Duplex-Bench series.

## How a system must be run (protocol)
- **Server–client streaming.**
  - The model runs from its official development server code; a client streams the pre-generated user audio.
  - **Chunk size follows the server's receive setting**: Moshi 80 ms; Freeze-Omni 107 ms with VAD threshold 0.8; VITA-1.5 200 ms with VAD threshold 0.7. The official VAD thresholds are kept for VAD-based systems.
  - Each model ran on one H20-96GB GPU.
- **Outputs kept:** speech, plus text where the model emits text.
- **Post-processing:** Whisper-large-v3-turbo ASR, Silero-VAD (0.5) timestamps, GPT-4o scoring, Llama-3.3-70B C-PPL.
- **Adapters.** The repo provides example inference adapters only for Freeze-Omni, Moshi and VITA-1.5. **A MiniCPM-o adapter must be written.**
- **What a coupled system must respect** (my reading):
  1. **Audio-only input, English, synthetic user voices.** There is no partner face, so state driven by visual evidence gets none.
  2. **Multi-round conversations of up to 5 rounds.** Unlike Full-Duplex-Bench v1, state persists within a conversation, so an internal state can legitimately evolve across rounds. Initial state must still be fixed per conversation.
  3. **VAD-based event detection.** Any model vocalisation, including laughs or nonverbal backchannels, can register as "speech". During user speech it can count as an early interrupt (EIR, EIT); during gaps after noise it can count as a noise interrupt (NIR). There is no backchannel exemption in FD-Bench's rate definitions as described in the paper. Short affirmations by the model could therefore be scored as early interrupts. I have not checked this against the code.
  4. **Medians, not means, for timing.** Report the same.
  5. **Hardware.** Timing includes compute; the paper used H20s. Report M1 Pro timings separately.

## Relevance and limits
- **Relevant** as the operator-named test of interruption robustness: whether the system yields to the user, how fast it resumes, early cut-ins, and robustness to noise.
- **Limits:**
  - No backchannel-timing or turn-taking-naturalness metric against human data.
  - No affect, prosody or face measure.
  - Only the user side is synthetic speech, from TTS. The "user" is scripted and does not react to the model.
  - Event definitions are given in prose and a figure; the exact rules are in code I did not read.
  - Only three systems are reported; no MiniCPM-o baseline exists, so one must be produced.

## Sources
- https://arxiv.org/abs/2507.19040 (HTML v1 read)
- https://github.com/pengyizhou/FD-Bench (README.md, raw)
- https://arxiv.org/abs/2505.20349 (the unrelated fluid-simulation FD-Bench; title and authors only)
