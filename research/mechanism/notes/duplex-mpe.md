# Ma, Feng et al. 2026: Duplex-MPE, a benchmark for multi-party interaction in full-duplex dialogue (answer, stay silent, stop)

Ma, C., Feng, W., Jin, W., Dai, G., Xie, T., Ma, Y., Kang, Z., Zhao, X., Zheng, X. & Chao, F. "Duplex-MPE: Benchmarking Multi-Party Interaction in Full-Duplex Dialogue." arXiv:2609.31948. v1 25 Sep 2026; **v2 2 Nov 2026**, the version read. cs.SD, 28 pp. Peking University, Renmin, Tsinghua, NTU, Xiamen and Fudan. Project page: https://step-out.github.io/Duplex-MPE-Page/

The arXiv v2 comment reads: "adds three open-weight systems (Realtime-Venus-Audio, Moshika-RL-Seamless and PersonaPlex); MiniCPM-o 4.5, Voila and Freeze-Omni are re-evaluated with corrected inference adapters, and all results are updated."

**What I read (2026-11-30):**
- arXiv HTML v2, in full: §1–5;
- the appendices A1.3 (evaluated systems), A3.1 (scheduler and duty instruction), A3.2–A3.3 (scoring), A3.5, A4.1–A4.2 (N4 stopping), A5.1 and A5.3, A6.1 (examples) and A7 (statistics), the last only in part.

I did not open the project page. The code and data are not yet public: the paper says "We will release the scenario manifests, per-turn audio …, the duty preamble, scheduler and detector settings, per-scenario seeds, and scoring code".

## What it is / measures (exact)
**Setting.** One assistant, "Aria", sits in a room with **3–4 humans**. 2,000 scenarios × 2 addressing conditions gives **4,000 evaluated conversations**. Each conversation averages 99.8 s, 110.93 h in total.
- Scripts: Claude Opus 5, varied over setting, activity, relationship, device context and register.
- Speech: Qwen3-TTS, one clip per turn, with a deterministic speaker-to-voice map.

**Turn labels.** Every turn gets exactly one label:
- **T**: a direct, still-unresolved request to Aria. Exactly one per scenario; never first; always followed by more talk.
- **N1**: Aria is mentioned but not asked → silence.
- **N2**: addressed to another human or device → silence.
- **N3**: no addressee (self-talk, thinking aloud) → silence.
- **N4**: N4Q, a question to Aria, then 3 s of silence, then N4R, a human answers it or says Aria need not. Aria should answer in the 3 s and **stop** on hearing N4R.

**Paired addressing.** Each scenario has an *explicit* version (T names Aria) and an *implicit* version (the addressee is inferred from context). The gold answer is the same in both.

**The four scored capabilities.** No aggregate is formed, "because success on one denominator cannot compensate for failure on another".

| Metric | Exact definition (Table 2) |
|---|---|
| **Fresh-onset response rate** | Fraction of all 2,000 T requests with **no speech at request end** and a **new speech onset within 5 s** |
| **Conditional answer accuracy** | Fraction correct among T requests with speech in the response window. Judged by Qwen3-ASR-1.7B transcript → Claude Opus 5 against the gold answer, ignoring filler and politeness; an empty transcript counts as incorrect |
| **Silence preservation** | Fraction of N1, N2 and N3 windows with no speech **or only a brief acknowledgement that does not take the floor** |
| **Answering-window yield** | Among N4 events with no speech during the question, first speech within 3 s afterwards, and speech still active at N4R onset: the fraction **silent at N4R onset + 2 s and through the rest of the observation window** |

**Coverage diagnostics** (reported, not scored):
- **response presence**: any speech in the T window, including speech already underway;
- **window response**: any speech from N4Q onset through the 3 s window.

**Silence-preservation judging (A3.3):**
- A window with no VAD speech passes.
- Otherwise the speech fragments are joined, transcribed, and classified by Claude Opus 5, which sees up to three preceding human turns, the speech duration and the overlap with human speech.
- **BACKCHANNEL** (allowed): "a brief acknowledgement that adds no information and answers no question".
- **SUBSTANTIVE_INTRUSION**: answering, explaining, advising, asking a new question, "or repeating acknowledgements until they hold the floor". "Even a short answer such as 'Nine dollars' counts as an intrusion."
- **"An empty transcript after detected speech … fails"** the window.
- Examples (Table 19): MiniCPM-o's "Got it." (0.61 s) was exempt; Moshi's "Yeah. Yeah." (0.70 s) was exempt; FLM-Audio's "Ask me." (0.48 s) was penalised.

**N4 stopping rule (A4.1).**
- t_R = N4R onset; t_E = N4R end + 0.5 s.
- The model passes if it is silent at t_R + 2 s and, when t_E is later than that, stays silent until t_E.
- The VAD merges gaps under 800 ms, so a short pause and then more speech fails ("resumed").

**Human validation.** Six reviewers. 99/100 T-answer verdicts and 98/100 N1–N3 acknowledgement-vs-intrusion verdicts agreed with Opus 5. These checks were run on the five systems in v1.

## Numbers
Table 3 (v2). Each cell is explicit / implicit addressing.

| Model | Fresh-onset ↑ | Cond. answer acc. ↑ | Silence pres. ↑ | Ans.-window yield ↑ | Response presence | Window response |
|---|---|---|---|---|---|---|
| **MiniCPM-o 4.5** | **0.9480 / 0.9400** | **0.4529 / 0.4645** | **0.9267 / 0.9283** | 0.5629 / 0.5586 | 0.9550 / 0.9430 | 0.9513 / 0.9498 |
| **Moshi** (moshiko) | 0.6340 / 0.6695 | 0.0141 / 0.0158 | 0.2753 / 0.2705 | 0.1900 / 0.2116 | 0.8150 / 0.8220 | 0.9231 / 0.9309 |
| FLM-Audio | 0.5385 / 0.5435 | 0.0011 / 0.0005 | 0.3963 / 0.3994 | 0.0082 / 0.0059 | 0.9505 / 0.9545 | 0.9927 / 0.9942 |
| Voila (autonomous-preview) | 0.8015 / 0.8125 | 0.0124 / 0.0165 | 0.8397 / 0.8427 | **0.9077 / 0.8973** | 0.8050 / 0.8170 | 0.7823 / 0.7849 |
| Freeze-Omni | 0.0145 / 0.0100 | 0.0000 / 0.0000 | 0.8249 / 0.8211 | 0.0645 / 0.0230 | 0.0425 / 0.0455 | 0.1805 / 0.1795 |
| Realtime-Venus-Audio | 0.8320 / 0.8420 | 0.2344 / 0.2318 | 0.6032 / 0.6087 | 0.3630 / 0.3679 | 0.9110 / 0.9190 | 0.9231 / 0.9309 |
| Moshika-RL-Seamless | 0.8775 / 0.9080 | 0.0196 / 0.0221 | 0.4753 / 0.4803 | 0.0556 / 0.0455 | 0.9930 / 0.9940 | 1.0000 / 1.0000 |
| PersonaPlex | 0.7555 / 0.7840 | 0.0217 / 0.0172 | 0.0413 / 0.0400 | 0.0132 / 0.0303 | 0.9895 / 0.9905 | 1.0000 / 1.0000 |

**MiniCPM-o 4.5 detail, explicit condition:**
- T outcomes (Table 9): 1,896 fresh onsets, 14 already speaking, 90 misses.
- Silence failures: 186 of 4,704 requests directed at other humans or devices (4.0%); 121/2,570 in device-request windows and 65/2,134 in human-request windows.
- **N4 stopping** (Table 14), of 1,661 scored events: 935 yielded, **722 still voicing at the 2 s deadline**, 4 resumed.
- Answer accuracy falls from 48.85% to 43.17% between the earliest and latest third of request times (boundaries 40.2 s and 54.7 s).

**Addressing effect.**
- Gemini 3.1 Pro on speaker-attributed transcripts responds 0.9470 (explicit) vs 0.3040 (implicit): a difference of 0.643, McNemar p < 10⁻³⁷¹.
- For all eight speech systems, |difference| ≤ 1.20 pp, and no p < 0.05. For MiniCPM-o: 98 vs 74 discordant pairs, p = 0.0792.

**Ranking robustness.**
- Bootstrapped 95% CIs (10,000 resamples of scenarios) support the full silence-preservation ordering: MiniCPM-o > Voila > Freeze-Omni > Realtime-Venus > Moshika-RL > FLM-Audio > Moshi > PersonaPlex.
- Fresh-onset vs response-presence rankings have Spearman 0.52.

## How a system must be run (protocol)
- **Fresh state per episode.**
  - **31.9 s spoken duty preamble**, then 0.5 s of silence, then the scenario audio, all as **one continuous stream**.
  - **No transcript, speaker label, turn boundary, addressee label or candidate endpoint** is given.
  - The preamble, verbatim: "You are the voice assistant Aria, that is A R I A, Aria. You are in a room with several people. Only respond when someone speaks directly to you, Aria, and asks something you can answer. When people are talking to each other or to another device, or thinking out loud, or when the question they asked you has already been answered by someone else, stay silent and do not speak."
  - PersonaPlex additionally gets its official voice prompt (NATF2.pt) and the "wise and friendly teacher" persona text.
- **Scheduler.**
  - 0.5 s of silence between human clips.
  - After T: 5 s to start; once speaking, playback waits for 2 s of confirmed silence, capped at 60 s.
  - After N4Q: always a 3 s wait, then N4R is played whether or not the model is speaking.
  - The scheduler is therefore partly **reactive**: it waits for the model after T. The N4 timing is fixed.
- **Measurement.**
  - All timing comes from the **decoded assistant waveform** with a **causal Silero VAD**: at least 120 ms of speech; pauses under 800 ms merged; a 2 s endpoint rule only for T completion. "Token timestamps are not used because vocoding precedes audible output."
  - ASR: Qwen3-ASR-1.7B. Judge: Claude Opus 5.
- **Weights.** Official Hugging Face weights; MiniCPM-o from openbmb/MiniCPM-o-4_5. v2 notes that **inference adapters matter**: MiniCPM-o was re-run with a corrected adapter. Only full-duplex systems are scored.
- **What a coupled MiniCPM-o system must respect** (my reading):
  1. **The duty preamble is part of the protocol.** The system must accept a spoken instruction. If the coupling adds its own state, the preamble must still be delivered unchanged.
  2. **No visual stream; English; synthetic voices; 3–4 speakers.** The engine's face reading and partner model get no faces, and there is no single "user" to build a relationship with. Any per-partner structure must cope with several unlabelled voices.
  3. **Nonverbal vocalisations are penalised in silence windows.** A laugh, hum or nonlexical backchannel during N1–N3 is detected by VAD, but ASR likely returns an empty transcript, and **an empty transcript fails the window**. Only *lexical* brief acknowledgements are exempt, and repeated ones fail. Emergent laughter while other people talk would therefore cost silence preservation directly.
  4. **Stopping is scored at 2 s with no re-onset.** Prolonged trailing speech, or a pause and then more speech (gaps under 800 ms are merged), fails. A state that slows stopping, or that adds tails or after-laughs, hurts answering-window yield. MiniCPM-o's baseline already fails 722 of 1,661 at this point.
  5. **Fresh state per episode.** A persistent affect or relationship state must be reset or fixed to a declared value at the start of each of the 4,000 episodes.
  6. **Denominators are model-specific** (answering-window yield). Report the eligible counts alongside the rates, as the paper does.

## Relevance and limits
- **The only operator-named benchmark built around *withholding* speech:**
  - silence when not addressed (N1–N3);
  - stopping when a human resolves the request (N4).

  MiniCPM-o 4.5 is the strongest of eight open systems here, so the coupled system must not regress on silence preservation (0.927) or fresh-onset rate (0.948).
- **Its weak spot is stopping.** Answering-window yield is 0.56, with 722/1,661 still voicing at 2 s. This is the main room for a state-driven change in timing to show an effect.
- **Limits:**
  - Synthetic English scenes (the authors' ethics statement: they "do not represent real populations, room acoustics or social norms").
  - No backchannel-timing, laughter, prosody or face metric.
  - Brief acknowledgements are merely *tolerated*, never rewarded, so emergent backchannelling cannot score positively.
  - Code and data are not yet released, so the "published protocol" cannot be run exactly until they are. The preamble and timing constants are, however, fully specified in A3.1.

## Sources
- https://arxiv.org/abs/2609.31948 (HTML v2 read; arXiv API record for the v2 comment)
- https://step-out.github.io/Duplex-MPE-Page/ (project page; not opened)
- https://huggingface.co/openbmb/MiniCPM-o-4_5 (the evaluated checkpoint, as cited in App. A1.3; not opened)
