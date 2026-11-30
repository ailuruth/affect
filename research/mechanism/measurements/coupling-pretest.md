# Measurement M5: what simple couplings can and cannot do to the frozen MiniCPM-o layer (version 2, 2026-11-30)

**Status.** Version 2 applies fixes 7–9 of candidates/critique-coupling-round-2.md and the in-domain lessons (notes/steerduplex-2026.md, notes/moshi-emotion-steering-2026.md). It goes to an independent spot-check, then to hand-off.

**What it is.** A measurement of a **model**, not of people. It gives reading B's condition 1 for the coupling problem: where the existing ways of driving a frozen duplex layer from outside fail, and at what cost. It also measures the price of the operator's masking decisions (F6). Nothing here is a criterion for ranking cores.

## 1. Questions

1. Which couplings move each behaviour across the human range before a measurable content or voice cost? The behaviours:
   - the layer's speaking decision;
   - its turn latency;
   - its turn length;
   - its backchannel-like turns;
   - its own prosody.
2. Do the behaviour directions separate inside the layer? Or do they share a component, as emotion directions do in Moshi (61–64 % shared)?
3. **The prerequisites for any constrained-write mechanism** (round 2's α class):
   - Are the behaviour readouts' Jacobians entangled with content?
   - Are they linear over the useful range?
   - Can they be predicted one decode ahead?
   - Does the 4-bit model share them with bf16?
4. What do **video-off** and **prosody flattening** of the user's audio cost the layer's turn-taking? This informs Q42 and its audio counterpart.

## 2. Set-up

**The layer.** MiniCPM-o 4.5:
- bf16 PyTorch on the training cloud for every arm;
- the same Q4_K_M GGUF on CUDA through llama.cpp-omni for the 4-bit comparisons;
- the Mac only for a spot check of the chosen doses, after M6.

**Decoding:** the runtime's defaults, recorded: temperature, top-k 20, top-p, `listen_prob_scale` 1, length penalty. Biases are in pre-temperature logit units.

**Inputs:**
- **Stage 1, before the operator's raw-audio amendment.** Full-Duplex-Bench v1's public samples (synthetic pauses, backchannels, smooth turn-taking, interruptions), streamed as published, each sample a fresh session. The voices are synthetic; that shift is stated. Candor and ICC are used only if the operator allows them.
- **Stage 2, after the amendment.** Seamless train interactions, with the partner's audio streamed as the user. The A13 denylist is enforced by the cloud loader.

**Video:** none, except in arm V.

**Seeds:** 5 sampling seeds per condition. The noise floor of each readout is the SD across seeds at dose 0, with n units stated.

## 3. Arms

| Arm | Coupling | Directions from | Doses |
|---|---|---|---|
| **B1** | logit bias on `<|speak|>` against `<|listen|>` | – | b ∈ {−4, −2, −1, 0, 1, 2, 4} |
| **B2** | logit bias on `<|turn_eos|>` (ends of turns) | – | same |
| **S** | sustained additive steering at every position (D158's write) | **the layer's own sampled behaviour, no labels:** contrasts of decision positions that spoke against listened; turns shorter against longer than the median; own-speech pitch and energy above against below the layer's median | coefficient m = f·‖h_l‖, with f ∈ {0.05, 0.1, 0.2, 0.3, 0.5}; at the single best layer (chosen on a held-out half), and at sets {early, middle, late} |
| **P** | event-timed pulse (Chang et al.): the speak-minus-listen direction for k ∈ {1, 2, 3} decodes at a user-pause onset, decaying linearly | as S | f as S |
| **T** | additive shift of the speech generator's input, after Qwen (the 768-d conditioning) | the layer's own pitch and energy contrasts at that input | f relative to that input's norm |
| **F** | Fisher-pullback minimal steering (FishBack-like, 2605.17231): the closed-form minimal change toward a target decision log-odds or prosody shift | Jacobians at the decision position and at text positions | target shifts on the same grid as B1 |
| **R** | random directions, matched norm per layer | – | as S |
| **W** | rotary phase warp (round 2's β gate): uniform rate r ∈ {0.8, 0.9, 1.1, 1.25}; per-band offsets on planes j = 12–29, |β_j| ≤ ω_j D for D ∈ {100, 400, 1600}; sinks, BOS, prompt and voice-reference tokens excluded | – | as listed |
| **L** (stage 2 only) | LoRA (rank 8, q and v) and ReFT fitted to a stand-in state → behaviour map | the engine run on the listener's inputs (her acts only up to u−1) | one fitted model each |
| **V** | video on against off; user audio with WORLD-flattened pitch and energy against raw | – | four cells |

**The separability check** runs before any generation in S and P. Each direction's split-half self-cosine must exceed its largest cosine with another direction. All pairwise cosines and the share of variance in a shared component are reported.

## 4. Readouts (per condition and seed)

**Behaviour:**
- speaking share (units with `<|speak|>`);
- turn latency after a user pause;
- turn length in words (a turn runs from `<|tts_bos|>` to `<|turn_eos|>`);
- **backchannel-like share:** turns of ≤ n words, n ∈ {1, 2, 3}, during which the partner holds the floor (resumes within 1 s). No lexicon is used; the identical definition is applied to Seamless transcripts;
- own prosody: F0 median and range, energy, speaking rate, from its output audio, measured with the engine's §1.2.4 functions;
- completeness: the share of empty or truncated turns;
- continuation after the partner's backchannel (Full-Duplex-Bench v1.5 style);
- Full-Duplex-Bench v1 metrics, scored as published.

**Content:**
- perplexity of its text conditioned on the dialogue context, under a fixed reference LM;
- distinct-2;
- repetition rate;
- ASR WER of its own speech against its own text.

**Voice:** speaker-embedding cosine to the reference voice.

**Human ranges** (counted first, outcome-blind):
- **From local Seamless features** (splits_v3 train, VAD and words; available now):
  - per listener-interaction speaking share, turn latency, turn length and backchannel-like share;
  - 10th–90th percentiles **across people**, and **within person** across interactions.
- **For prosody:**
  - **within-person** ranges only, needing Seamless audio (stage 2);
  - the layer's **achievable** range, from real speech passed through its own speech path (the ceiling).

## 5. Prerequisites for a constrained-write mechanism (arm F's Jacobians, at about 2,000 decision and text positions)

- **Entanglement:** the principal angles between the row spaces of J_y (decision log-odds, prosody readout) and J_c (centred top-20 logits at text positions, control tokens excluded).
- **Linearity:** predicted against actual Δy along the minimal direction, as a function of size.
- **One-decode-ahead predictability:** how well J at decode u+1 is predicted from h at decode u.
- **Q4 against bf16:** Jacobian cosine by finite differences along the S directions, with the same GGUF on CUDA.

## 6. Sealed predictions (register as `M.couple_pre.<id>.v1` before any run)

The thresholds use the human 10th–90th inter-person range, Hr, and the noise floor, NF, the dose-0 SD.

| Id | Readout | Pass |
|---|---|---|
| **P1** | B1 + B2 move speaking share and turn length across Hr | content and voice cost < NF + 2 SE |
| **P2a** | S moves speaking share across Hr | same cost rule |
| **P2b** | S moves own prosody across the within-person range | same cost rule |
| **P2c** | T moves own prosody across the within-person range | same cost rule |
| **P3** | any of S, F or L moves turn length or backchannel-like share across Hr | same cost rule |
| **P4** | W moves speaking share or latency | same cost rule |
| **P5** | P improves interruption response (Full-Duplex-Bench v1.5) | content cost < NF + 2 SE |
| **P6** (control) | R at S's largest passing dose | cost < NF + 2 SE (R costs nothing) |
| **P7** (report) | the separability check; the shared-component share | – |
| **P8** (report) | entanglement angles, linearity range, predictability, Q4/bf16 cosine | – |
| **P9** (report) | arm V: Full-Duplex-Bench TOR and latency with video off, and with prosody flattened | – |

**The cloud session's predicted values:**
- **P1 passes.** A bias moves decisions and turn ends exactly, with small content cost.
- **P2a** passes only at small doses.
- **P2b fails:** prosody moves with content and voice cost, as in Moshi.
- **P2c passes partly:** prosody moves at the speech generator's input, with some voice cost.
- **P3 fails.**
- **P4 fails.**
- **P5 passes weakly.**
- **P6 passes.**
- **P8:** small principal angles for prosody (entangled).
- **P9:** video-off costs little; flattening costs some latency.

## 7. What each outcome decides (the M5 rows of design-responses.md, refined)

| Outcome | Design action |
|---|---|
| P1 passes and P2c passes | Route H, and the partner-free timing and prosody couplings, are exact biases plus a speech-input shift. **No new operator is needed for timing or prosody.** The search for a new mechanism moves to expression **form** (P3) |
| P2a or P2b fails, with P8 showing behaviour entangled with content | The bottleneck is real and structural. A mechanism must separate behaviour from content inside the layer: a mechanism class beyond steering, possibly training (L) |
| P3 fails for every arm | Expression form is not reachable from outside the frozen layer. Form needs training (L in stage 2), or comes from the engine's own channels: face, laugh synthesiser, scheduling |
| P4 passes, and M2 shows content history matters | The state-tagged relational cache (round 2 β) is built |
| P9: flattening costs turn-taking more than Hr/4 | Reported to the operator with Q42's audio counterpart; masking has a measured price |

## 8. What to build, in what order (each stage refuses until the previous one is written)

- **(A)** Counts: the human ranges from local Seamless features (on the Mac, now).
- **(B)** Seal.
- **(C)** Stage 1 on the cloud: B1, B2, S, P, T, F, R, W and V on Full-Duplex-Bench v1 audio; the separability check; the Jacobian prerequisites.
- **(D)** Stage 2, after the amendment: L, and the Seamless-input versions of C.
- **(E)** The Mac spot check, after M6.

**Plumbing.**
- Stage 1 needs the cloud PyTorch hooks: steering at chosen layers and positions, pulses, the speech-input shift, logit biases, and the rope phase change.
- The Mac needs only a logit-bias hook, which is trivial (`listen_prob_scale` exists), plus D158's cvec.

## 9. Rules

- **Labels:** none. Directions come from the layer's own sampled behaviour, measured in timing, word counts and its own pitch and energy, never from emotion fields.
- **Data:**
  - Full-Duplex-Bench public audio on the cloud;
  - Seamless raw audio only after the operator's amendment;
  - nothing in git but aggregates.
- **Keys and licences:** Candor, ICC and the GPT-4o content score only if the operator provides or allows them. Otherwise those readouts are dropped and the omission is stated.
- **Budget:** one 80 GB GPU; forward passes plus Jacobian-vector products. The time is stated after a timing run.

## 10. Where to write the result

research/mechanism/results/coupling-pretest.md
