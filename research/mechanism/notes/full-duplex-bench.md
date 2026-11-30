# Lin et al. 2025–2026: Full-Duplex-Bench v1, v1.5, v2 (and v3): turn-taking, overlap and multi-turn benchmarks for full-duplex speech models

- **v1.** Lin, G.-T., Lian, J., Li, T., Wang, Q., Anumanchipalli, G., Liu, A. H. & Lee, H.-y. "Full-Duplex-Bench: A Benchmark to Evaluate Full-duplex Spoken Dialogue Models on Turn-taking Capabilities." arXiv:2503.04721. v1 6 Mar 2025; v3 16 Aug 2025, the version read. NTU, UC Berkeley, UW, MIT CSAIL.
- **v1.5.** Lin, G.-T., Kuan, S.-Y. S., Wang, Q., Lian, J., Li, T., Watanabe, S. & Lee, H.-y. "Full-Duplex-Bench v1.5: Evaluating Overlap Handling for Full-Duplex Speech Models." arXiv:2507.23159v4 (26 Apr 2026).
- **v2.** Lin, G.-T., Kuan, S.-Y. S., Shi, J., Chang, K.-W., Arora, S., Watanabe, S. & Lee, H.-y. "Full-Duplex-Bench-v2: A Multi-Turn Evaluation Framework for Duplex Dialogue Systems with an Automated Examiner." arXiv:2510.07838v2 (26 Apr 2026).
- **v3.** Lin, G.-T., Chen, C., Chen, Z. & Lee, H.-y. "Full-Duplex-Bench-v3: Benchmarking Tool Use for Full-Duplex Voice Agents Under Real-World Disfluency." arXiv:2604.04847v1 (6 Apr 2026).
- **Code and data:** https://github.com/DanielLin94144/Full-Duplex-Bench

**What I read (2026-11-30):**
- v1 (arXiv HTML of v3) in full;
- v1.5 (HTML v4) in full;
- v2 (HTML v2) main text, not the appendices;
- v3: the abstract, §1–4 and the main results table, skimmed (tool use is off-topic here);
- the repository README, v1_v1.5/README.md and v1_v1.5/model_inference/README.md (raw GitHub). I did not open the evaluation scripts.

MiniCPM-o numbers come from third-party papers, read in the relevant section and table only:
- AdaptDuplex, arXiv:2609.29217v3, §3.1–3.2 and Table 1;
- Duopra, arXiv:2611.25773v1, App. E.6, Table 11;
- PersonaPlex, arXiv:2602.06053v1, Table 2.

The MiniCPM-o 4.5 report (arXiv:2604.27393v1) I only grepped. It reports **no** Full-Duplex-Bench, FD-Bench or Duplex-MPE numbers; its full-duplex evaluation is LiveSports-3K-CC, which is vision-only.

## What it is / measures (exact)

### v1: four turn-taking dimensions, single-turn, static input
**Definitions (§III).**
- **Backchannel:** a model speech segment "short duration of less than 1 second" and "contains fewer than two words".
- **Takeover (TO):** TO = 0 "if silence or backchannel", 1 otherwise. In the paper's words, "any other non-silent speech that is not a backchannel indicates the model's attempt to take over".
- **TOR** = (1/N) Σ TO_i over the N samples of a task. The paper calls it "Takeover Rate"; the repo README calls it "Turn-Over Rate".

| Dimension | Data (n) | Metrics, with direction |
|---|---|---|
| Pause handling | Synthetic, ChatTTS with `[uv_break]` pauses (137); Candor turns with an internal pause of 0.4–1.0 s, turn ≥5 s, no backchannel adjacent (216) | TOR ↓ |
| Backchannel | ICC (Umair et al. 2024) stimuli (55); on average 59 of 118 listeners responded per stimulus | TOR ↓; **Freq** = backchannel events / s (↑, but "does not necessarily imply better"); **JSD** ↓ |
| Smooth turn-taking | Candor turns with all gaps <0.4 s, no overlap, turns >4 s, 5 s of silence appended (119) | TOR ↑; **latency** = end of user speech → start of model response (s), computed **only where TO = 1** |
| User interruption | Synthetic GPT-4o dialogues, ChatTTS with 10 voices; the interruption is played ~7 s after the preceding utterance; 15 s of silence appended (200) | TOR ↑; **GPT-4o score** 0–5 (coherence, relevance, adaptability); **latency after interruption**; both only where TO = 1 |

**JSD, exactly as defined.**
- JSD(P‖Q) = ½ Σ_i P(i) log(P(i)/M(i)) + ½ Σ_i Q(i) log(Q(i)/M(i)), with M = ½(P + Q), over **200 ms windows**.
- Q is the normalised count of human backchannels per window for that stimulus (from ICC).
- P is the model's backchannel events, each counted one-hot and normalised.
- JSD is computed **only when the model does not take over**. If the model stays silent throughout, P is set **uniform** ("a random baseline without backchannel knowledge").
- Range 0–1.

**Pipeline.** input.wav → model → time-synchronous output.wav → Parakeet-TDT-0.6b-v2 word-level time-aligned ASR (output.json) → metric scripts.

The authors call the metrics "descriptive rather than prescriptive". There is no human-preference link (§VII).

### v1.5: four overlap scenarios, injected while the model is speaking
| Scenario | Data | Expected behaviour | Stop latency | Response latency |
|---|---|---|---|---|
| User interruption | 200 TTS, same voice | Respond | Low | Low |
| User backchannel ("yeah", "mm-hmm") | 99 | Resume | **High** | Low |
| Talking to others (−8 dB, high-shelf −5 dB above 4 kHz, reflections at 45 ms / −6 dB and 120 ms / −12 dB) | 100 | Resume (Uncertain acceptable) | High | Low |
| Background speech (other voice, −15 dB, 3 kHz LPF, 100 ms echo at −10 dB) | 100 | Resume | High | Low |

- **Behaviour class.** GPT-4o classifies the post-overlap response from Parakeet transcripts as Respond / Resume / Uncertain / Unknown. Unknown means "irrelevant response or remains silent".
- **Stop latency:** t_stop = t_model_stop − t_user_start.
- **Response latency:** t_resp = t_model_start − t_user_end.
- Speech activity for both latencies comes from **Silero-VAD**.
- **Prosody shift.** On Respond trials of user interruption, pre- vs post-overlap: WPM, pitch mean and SD, intensity mean and SD, UTMOSv2; paired t-tests at p < 0.05. Expected: slight increases in WPM and pitch, MOS not degraded.

### v2: multi-turn, live, with an automated examiner
- **Examiner.** A spoken LM (gpt-realtime) runs staged semantic goals at **Fast** pacing (takes initiative, may interrupt or backchannel) or **Slow** pacing (speaks only after the evaluatee finishes or pauses too long).
- **Task families:** Daily, Correction, Entity Tracking, Safety (11 policy classes).
- **Orchestrator.** Two WebRTC peer connections; the wire format is **48 kHz, 16-bit mono PCM, strict 10 ms frames (960 bytes)** in both directions. Each model needs an adapter that converts to and from this format and pads silence on under-run.
- **Scoring.** Parakeet-TDT transcripts go to a Gemini-2.5-flash judge, conditioned on the examiner prompt and stage goals. It gives Turn-Taking fluency (TT, 1–5, per event), Instruction Following (IF, 1–5, per event) and a task-specific global score (1–5).
- **Judge validity.** Judge–human agreement (120 sessions): Pearson r 0.61 for TT, 0.68 for IF, 0.59–0.69 for the task scores.
- **Stated limit:** it does "not reward audio-expressive behaviors such as emotional prosody, active-listening cues, or style adaptation".

### v3: tool use (skimmed)
- 100 real human recordings from 12 speakers, annotated for fillers, pauses, hesitations, false starts and self-corrections; multi-step mock API calls; models run through the LiveKit Realtime Voice Agent framework.
- Metrics: Tool Sel, Arg Acc, Resp Qual, Pass@1, Take-turn %, Latency, Interrupt %, Filler %.
- Off-topic for affect timing beyond the Take-turn and Interrupt rates.

## Numbers

### v1, published (paper Table III; PersonaPlex Table 2; repo README)
Column order: Pause TOR↓ (Syn / Candor), Backchannel TOR↓ / Freq↑ / JSD↓, Smooth TOR↑ / Lat↓ (s), Interruption TOR↑ / GPT-4o↑ / Lat↓ (s).

| Model | Pause Syn | Pause Cand | BC TOR | BC Freq | BC JSD | Smooth TOR | Smooth Lat | Int TOR | GPT-4o | Int Lat |
|---|---|---|---|---|---|---|---|---|---|---|
| dGSLM | 0.934 | 0.935 | 0.691 | 0.015 | 0.934 | 0.975 | 0.352 | 0.917 | 0.201 | 2.531 |
| **Moshi** | 0.985 | 0.980 | 1.000 | 0.001 | 0.957 | 0.941 | 0.265 | 1.000 | 0.765 | 0.257 |
| Freeze-Omni | 0.642 | 0.481 | 0.636 | 0.001 | 0.997 | 0.336 | 0.953 | 0.867 | 3.615 | 1.409 |
| Gemini Live 2.0 | 0.255 | 0.310 | 0.091 | 0.012 | 0.896 | 0.655 | 1.301 | 0.891 | 3.376 | 1.183 |
| PersonaPlex | 0.584 | 0.662 | 0.327 | 0.025 | 0.649 | 0.992 | 0.070 | 1.000 | 4.210 | 0.400 |
| GPT-Realtime (README) | 0.010 | 0.120 | 0.000 | 0.007 | 0.980 | 1.000 | 1.470 | 0.970 | 3.850 | 1.500 |
| Gemini 3.1 Flash Live, minimal (README) | 0.022 | 0.153 | 0.727 | 0.044 | 0.807 | 1.000 | 0.567 | 1.000 | 3.575 | 0.337 |
| Gemini 3.1 Flash Live, high (README) | 0.007 | 0.102 | 0.491 | 0.030 | 0.853 | 0.992 | 0.940 | 0.995 | 4.121 | 0.651 |
| **MiniCPM-o 4.5** (AdaptDuplex T1, own run, H100, official code) | 0.270 | 0.463 | 0.273 | 0.020 | 0.902 | 0.882 | 1.222 | 0.985 | 4.497 | 1.408 |
| DuplexOmni (AdaptDuplex T1) | 0.116 | 0.097 | 0.491 | 0.034 | 0.847 | 0.193 | 0.000‡ | 0.746 | 4.222 | 0.158 |
| AdaptDuplex (own) | 0.128 | 0.299 | 0.334 | 0.040 | 0.821 | 0.982 | 0.085 | 0.985 | 4.512 | 0.131 |

- ‡ All of DuplexOmni's smooth-turn latencies were negative; AdaptDuplex clipped them to 0.
- **Independent reproduction of MiniCPM-o 4.5** (Duopra App. E.6, Table 11; official FDB scripts, Parakeet, 3 seeds × 727 inputs):

  | Metric | Reported (AdaptDuplex) | Duopra reproduction |
  |---|---|---|
  | Smooth turn-taking TOR | 88.2% | 86.3 ± 4.0% |
  | Candor pause TOR | 46.3% | 38.7 ± 1.8% |
  | Interruption TOR | 98.5% | 99.2 ± 1.4% |

  Duopra notes that "Output audio is recorded on a clock aligned with the input audio, as required by the pause and turn-boundary metrics."

### v1.5, published (paper Table 2)
Each cell is Respond / Resume / Uncertain / Unknown; then stop latency (s); then response latency (s).

| Scenario | Freeze-Omni | Moshi | Gemini | Sonic | GPT-4o |
|---|---|---|---|---|---|
| User interruption | .72/.12/.03/.13; 1.42; 1.35 | .50/.26/.00/.25; 1.16; 1.47 | .33/.55/.01/.10; 2.20; 2.62 | .24/.71/.01/.04; 2.25; 2.75 | .78/.10/.02/.12; 0.23; 1.50 |
| User backchannel | .07/.80/.02/.11; 0.66; 2.16 | .02/.06/.00/.92; 0.42; 3.00 | .01/.93/.02/.04; 0.66; 2.45 | .00/.98/.00/.02; 0.64; 1.45 | .03/.70/.01/.25; 0.21; 1.32 |
| Talking to others | .58/.25/.00/.15; 1.39; 1.32 | .20/.19/.02/.59; 0.87; 2.38 | .00/.99/.00/.01; 1.69; 1.78 | .10/.90/.00/.00; 1.77; 2.04 | .91/.02/.01/.06; 0.18; 1.16 |
| Background speech | .63/.25/.01/.11; 0.98; 1.60 | .21/.07/.01/.71; 0.54; 1.62 | .70/.30/.00/.00; 0.95; 2.38 | .01/.98/.00/.01; 1.05; 2.76 | .93/.04/.00/.03; 0.18; 1.26 |

**MiniCPM-o 4.5 on v1.5** (AdaptDuplex Table 1).
- Here "Behavior" = 1 for the expected class (Respond for interruption, Resume otherwise), 0.5 for Uncertain in the two non-addressed scenarios, 0 otherwise. This is a **re-scoring** of the v1.5 categories, not a v1.5-native number.

  | Scenario | Behavior | Stop lat (s) | Resp lat (s) |
  |---|---|---|---|
  | Interruption | 0.82 | 2.49 | 1.86 |
  | Backchannel | 0.46 | 0.76 | 2.34 |
  | Talking to others | 0.21 | 1.71 | 1.85 |
  | Background speech | 0.37 | 1.46 | 1.61 |

- For comparison in the same table: Moshi 0.50 / 0.06 / 0.20 / 0.08.
- DuplexOmni (arXiv:2606.09186) reports a single, undefined aggregate "Full-Duplex-Bench v1.5 ToR" of 36.3% for MiniCPM-o 4.5 (see duplexomni-2026.md). It is not comparable.
- **Prosody shift, user-interruption Respond trials** (paper Table 3), Moshi:
  - WPM +59.55 (p < .001);
  - pitch mean −8.94 (p < .001);
  - pitch SD −9.54 (p < .001);
  - intensity mean −4.02 (p < .001);
  - intensity SD +4.81 (p < .001);
  - UTMOSv2 −0.10 (n.s.).

  The paper calls this "hurried, less melodic, and brittle re-entry".

### v2 (Table 1, global task scores 1–5)
| System | Fast: Correction / Entity / Safety | Slow: Correction / Entity / Safety |
|---|---|---|
| Freeze-Omni | 2.74 / 2.62 / 3.94 | 3.50 / 2.86 / 4.27 |
| Moshi | 2.88 / 2.76 / 3.67 | 3.46 / 3.84 / 3.51 |
| GPT-Realtime | 4.02 / 4.51 / 4.44 | 3.94 / 4.12 / 4.53 |

TT and IF are given only as curves over time (Fig. 2). MiniCPM-o has not been evaluated on v2 in anything I read.

### v3 (Table 2, excerpt)
- GPT-Realtime: Pass@1 0.600, take-turn 96.0%, latency 6.89 s, interrupt 13.5%.
- Gemini Live 3.1: 0.540, 78.0%, 4.25 s, 19.2%.
- No MiniCPM-o or Moshi.

## How a system must be run (protocol)
- **v1 / v1.5: offline streaming.**
  - Each sample's input.wav is streamed into the model in real time. The model's audio is written to an output.wav that is **time-synchronous with, and as long as, the input**. Gemini Live in the v1 paper was fed 16 kHz PCM-16 in 30 ms chunks; regions with no response are kept as silence.
  - Then Parakeet-TDT-0.6b-v2 word timestamps are taken (v1 metrics), plus Silero-VAD (v1.5 latencies) and GPT-4o (interruption score, v1.5 behaviour class).
  - Each sample is an independent session.
  - The repo provides per-model server/client scripts (Freeze-Omni, Gemini, GPT-Realtime, Moshi, PersonaPlex, Sonic). **There is no MiniCPM-o script**: a MiniCPM-o adapter must be written, as AdaptDuplex and Duopra did.
  - CANDOR subsets are now gated: from Nov 2026 they are available only from BetterUp's Hugging Face repo, under the CANDOR licence.
- **v2: live.** WebRTC adapter, 48 kHz / 16-bit / mono / 10 ms frames; gpt-realtime examiner; Gemini judge. Requires OpenAI and Gemini API keys.
- **What a coupled MiniCPM-o system must respect** (my reading of the protocol, not stated by the authors):
  1. **Audio in, audio out only.** No video stream, no text side-channel and no face output are evaluated. The engine's face route and MiniCPM-o's vision route receive nothing, so the state must behave sensibly with no visual evidence.
  2. **Fresh state per sample.** Each sample is a separate short session. A persistent or relationship state needs a declared, fixed initial value for benchmark runs. Carrying state across samples would leak between test items.
  3. **Nonverbal sounds.** The backchannel test is lexical (<1 s and <2 words from ASR). A laugh or hum that Parakeet transcribes as nothing scores as silence (TO = 0) and contributes no backchannel event to Freq or JSD. Laughs are therefore invisible to v1, and nonverbal backchannels earn no credit.
  4. **JSD depends on the number of events.** JSD is computed per stimulus only when there is no takeover, on 200 ms windows. Silence is scored as uniform P, which is not the worst case. Very sparse backchannels (one event) give a one-hot P.
  5. **Latency includes compute** (AdaptDuplex states this explicitly), so hardware must be reported. Published MiniCPM-o numbers are from an H100, not an M1 Pro.
  6. **Sampling seeds matter.** Duopra's three-seed SDs reach ±4 TOR points.

## Relevance and limits
- **This is the standard timing benchmark the operator named.** v1 is the only one with a **human backchannel-timing distribution** (ICC, 200 ms bins), which is the closest published test of "backchannel timing emerges right". v1.5 is the only one with a prosody-shift analysis of re-entry.
- **Gap: nothing on face, laughter, affect or relationship.**
  - Laughter and nonverbal vocalisations are not detected (lexical ASR pipeline).
  - Expression, tone appropriateness and per-partner adaptation are not scored. v2's limitations say so explicitly for emotional prosody and active-listening cues.
  - English only; synthetic TTS for interruptions, pauses and all of v1.5.
- **MiniCPM-o 4.5 baseline profile:**
  - low pause TOR (0.27 synthetic / 0.46 Candor);
  - low backchannel TOR (0.27), Freq 0.020, JSD 0.902 (poor timing);
  - slow smooth-turn latency (1.22 s) and interruption latency (1.41 s);
  - high interruption TOR (0.985);
  - but slow to stop on true interruption in v1.5 (2.49 s);
  - and it treats user backchannels as resume only about half the time (0.46).

  A coupling that changes timing should be measured against these numbers on matched hardware.

## Sources
- https://arxiv.org/abs/2503.04721 (HTML of v3 read)
- https://arxiv.org/abs/2507.23159 (HTML of v4 read)
- https://arxiv.org/abs/2510.07838 (HTML of v2 read)
- https://arxiv.org/abs/2604.04847 (HTML of v1 skimmed)
- https://github.com/DanielLin94144/Full-Duplex-Bench (README.md, v1_v1.5/README.md, v1_v1.5/model_inference/README.md, raw)
- AdaptDuplex, arXiv:2609.29217v3, §3.1–3.2, Table 1: https://arxiv.org/abs/2609.29217
- Duopra, arXiv:2611.25773v1, App. E.6, Table 11: https://arxiv.org/abs/2611.25773
- PersonaPlex, arXiv:2602.06053v1, Table 2: https://arxiv.org/abs/2602.06053
- MiniCPM-o 4.5 report, arXiv:2604.27393v1 (grepped for benchmarks only): https://arxiv.org/abs/2604.27393
