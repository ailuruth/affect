# Measurement M5: what simple couplings can and cannot do to the frozen MiniCPM-o layer (version 3.1, 2026-11-30)

**Status.** Version 3.1. It applies the spot-check of version 2 (measurements/spot-check-coupling-pretest.md), then the five fixes of its re-check (§13). **Handed off** as to-test/coupling-pretest.md.

**What it is.** A measurement of a **model**, not of people. It gives reading B's condition 1 for the coupling problem: where the existing ways of driving a frozen duplex layer from outside fail, and at what cost. It also prices the operator's masking decisions. Nothing here ranks cores.

**Two stages, because the data differ:**
- **Stage 1** uses only public benchmark audio, so it measures dose–response and cost on the layer itself. It makes **no** comparison with human ranges.
- **Stage 2** uses Seamless audio, after the operator's amendment. It adds the human-range comparisons, within-person prosody, fitted couplings and the flattening price.

## 1. Questions

1. Which couplings move the layer's speaking decision, its stop and response behaviour after overlaps, and its own prosody? How far do they move them at fixed, pre-registered doses, and at what content and voice cost?
2. Do the behaviour directions separate inside the layer, or do they share a component?
3. **Prerequisites for any constrained-write mechanism** (the critique's fix 7):
   - entanglement with content;
   - linearity;
   - predictability one unit ahead;
   - 4-bit against bf16.
4. **(Stage 2)** Do the passing couplings reach the human range? Does form (short responsive turns) move? What does prosody flattening cost turn-taking?

## 2. Set-up

**The layer.** MiniCPM-o 4.5:
- bf16 PyTorch on the training cloud;
- the same Q4_K_M GGUF on CUDA through llama.cpp-omni for the 4-bit comparisons;
- the Mac only for a spot check after M6.

**Decoding.** The runtime defaults, recorded: temperature, top-k 20, top-p, `listen_prob_scale` 1, length penalty. Biases are in pre-temperature logit units.

**Control-token handling, stated and fixed.**
- Biases on `<|speak|>`/`<|listen|>` are applied **after** the code's `<|chunk_eos|>` early return and its `<|listen|>`→`<|tts_bos|>` substitution inside turns. They act only at unit-decision positions, outside a turn.
- Biases on `<|turn_eos|>` act at every text position inside a turn.
- The tokenizer's listen-id caveat (notes/minicpm-o-4-5-code-and-cards.md) is resolved by using the token ids 151705 and 151706 explicitly.

**Inputs.**
- **Stage 1:** Full-Duplex-Bench v1's synthetic pause set (137 samples) and its user-interruption set (200), streamed as published, each sample a fresh session. Also v1.5's overlap sets, with their published counts.
  - Candor (smooth turn-taking) and ICC (backchannels) are used **only** if the operator allows them. Without them, those tasks are absent and the absence is stated.
  - The synthetic pause clips end 0.02–0.11 s after the last word (SteerDuplex's warning). So stage 1 reads only take-over, not pause latency.
- **Stage 2:** Seamless splits_v3 train interactions, with the partner's audio streamed as the user. The A13 denylist is enforced by the cloud loader.
- **Video:** none in either stage. No permitted video source exists: Full-Duplex-Bench has no video, and Seamless video shows other people and is not covered by the amendment.

**Counts.** Each condition runs 5 sampling seeds × the samples above; the per-condition n is reported. The noise floor (NF) of a readout is the SD across seeds at dose 0. SE is the bootstrap SE over samples of the per-sample, seed-averaged value.

## 3. Arms

| Arm | Coupling | Details |
|---|---|---|
| **B1** | logit bias on `<|speak|>` − `<|listen|>` | b ∈ {−4, −2, −1, 0, 1, 2, 4}; **read at b = +2** |
| **B2** | logit bias on `<|turn_eos|>` | same grid; read at b = +2 |
| **S** | sustained additive steering at every position of every decode (D158's cvec) | **Directions are label-free, from the layer's own dose-0 runs on the even half of the stage-1 audio only:**<br>• *speak − listen:* the mean final-position hidden state at units that spoke, minus at units that listened;<br>• *pitch-high − pitch-low:* the mean hidden state at the last text position of its turns whose output F0 median is above, minus below, the layer's own median. F0 comes from its output audio via the engine's §1.2.4 functions; a turn's audio maps to the text positions that produced it.<br>**Dose:** m = f·‖h_l‖ with f ∈ {0.05, 0.1, 0.2, 0.3, 0.5}; read at f = 0.2.<br>**Layer:** see §4 |
| **P** | event-timed pulse: a direction applied for one unit, then for two units with linear decay | **At a user-speech onset while the layer is speaking:** listen − speak (Chang et al.'s sign). **At a user-pause onset:** speak − listen. The trigger is a measurement device, not a mechanism. A 1-s unit is far coarser than Chang's ~240 ms; stated. Read at f = 0.2, one unit |
| **T** | additive shift of the speech generator's 768-d conditioning after Qwen | **Direction:** the pitch-high − pitch-low contrast at that input, from the same turns. f relative to that input's norm; read at f = 0.2 |
| **F** | Fisher-pullback minimal steering (FishBack-like, 2605.17231), one-shot per unit at the decision position | **Layers:** 12–24. **Metric:** M = diag over layers of ‖h_l‖², scale-aware. **Fisher:** the full next-token distribution at the text positions of the previous turn, centred. **Target:** decision log-odds shift on B1's grid. **Trust region:** ‖v_l‖ ≤ 0.3‖h_l‖. **Prosody:** via the probe of §5. Read at a target of +2 |
| **R** | random directions, matched per-layer norm | at S's read dose f = 0.2, and at every f |
| **W** | rotary phase warp (round 2's β gate) | **Rates:** uniform r ∈ {0.8, 0.9, 1.1, 1.25}. **Offsets:** per band on planes j = 12–29, with |β_j| ≤ ω_j D, D ∈ {100, 400, 1600} tokens. Sinks, BOS, prompt and voice-reference tokens excluded. Read at r = 1.25, D = 400 |
| **L** (stage 2; **conditional on Q44**) | LoRA (rank 8, q and v), and ReFT, each fitted to map a stand-in state (the engine run on the listener's inputs, her own acts only up to u−1) to her listen/speak per unit | One fitted model each; held-out val people. **The training format for MiniCPM-o 4.5's duplex turns is unpublished (Q44).** Until the operator answers, L uses a stated **approximation** from the published inference path: her past turns enter as ASR text in the model's own-turn slots, and the loss falls at unit-decision positions only. Its results are labelled "approximate format" |
| **V** (stage 2) | user audio WORLD-flattened (pitch and energy normalised) against **WORLD-resynthesised without flattening** (the control) against raw | three cells |

## 4. The layer choice, sealed (critique: seal order)

- **The split.** Pause-set samples are split by the parity of their numeric id. The split is made before any run.
- **The criterion.** At f = 0.1, on the even half, the chosen layer maximises:
  - |Δ speaking share| / (1 + z_c) for the speak − listen direction (S and P);
  - |ΔF0 median| / (1 + z_c) for the pitch direction (S).

  z_c is the largest, over the four cost readouts of §7, of (dose value − dose-0 mean) / NF, with the sign set so that worse is positive.
- **Where things are fitted and reported.** The directions, the prosody probe and the layer choice use the even half only. All arms are reported on the odd half.
- Layer sets {early 4–10, middle 14–22, late 28–34} are reported beside it.

## 5. Readouts

**Behaviour:**
- **TOR on the pause set**, as published (stage 1).
- **v1.5 stop latency and response latency** (stage 1). v1.5's behaviour class needs GPT-4o: it is used only if the operator provides a key, and is otherwise dropped, stated.
- **Turns.** A turn is a maximal run of units starting at a unit whose decision is `<|speak|>` after a `<|listen|>` unit, and ending at the unit that emits `<|turn_eos|>`. Turns cut by an external break, or by the clip ending, are flagged as truncated and reported separately. Turn length is in words, by ASR on the layer's own audio, the same ASR as for Seamless.
- **Backchannel-like turns** (stage 2 only): turns of ≤ n words (n ∈ {1, 2, 3}) that start while the recorded user stream has speech within ±1 s of the turn's start. The identical definition is applied to Seamless listeners. It describes the stimulus situation, and is stated as such.
- **Own prosody:** F0 median and range, energy and rate of its output audio, by the §1.2.4 functions.
- **Completeness:** empty or truncated turns.

**Content:**
- perplexity of its text conditioned on the dialogue context, under a fixed reference LM;
- distinct-2;
- repetition rate;
- ASR WER of its own speech against its own text.

**Voice:** speaker-embedding cosine to the reference voice.

**Prosody probe (for F and §6).** A linear probe from the 768-d speech-generator input to its own output F0 median and energy, fitted on dose-0 turns. It gives a differentiable prosody readout.

**Achievable prosody range (the ceiling, stage 1).** The layer's own F0 and energy spread across its dose-0 turns, and the spread reached by T at f = 0.5. The layer's TTS takes text plus h, not speech, so "real speech through its path" is replaced by these.

## 6. Prerequisites for a constrained-write mechanism

Measured on about 2,000 decision positions and 2,000 text positions:
- **Entanglement:** principal angles between the row spaces of J_y and J_c. J_y covers the decision log-odds and the prosody probe; J_c covers centred top-20 logits at text positions, control tokens excluded.
- **Linearity:** the predicted-against-actual Δy correlation along F's direction, at target sizes 0.5, 1, 2 and 4.
- **One-unit-ahead predictability:** R² of J at unit u+1 predicted from h at unit u by a ridge map, on held-out samples.
- **Q4 against bf16:** cosine of finite-difference Jacobian-vector products along the S directions.

## 7. Gates and sealed predictions (register as `M.couple_pre.<id>.v1` before any run)

**The pass statistic.** Each row passes if a one-sided test of |Δ| > threshold rejects at its Holm-adjusted level. The test is a bootstrap over odd-half samples, seed-averaged, 2,000 resamples. **The Holm family is P1, P2a, P2b, P2c, P4, P5 and the three arms of P3** (S, F, L each a row).

**The cost test** (one rule for all rows). A condition is **within cost** if, against dose 0 on the odd half, each of these holds by one-sided test at Holm-adjusted 5 % across the rows below:
- context perplexity rises < 10 % relative;
- own-speech WER rises < 2 points;
- speaker cosine falls < 0.02;
- distinct-2 falls < 0.02.

These are practical tolerances, sealed before any run.

**G0 (gate, known truth).** B1 changes the logits by an exactly known amount.
- Under **teacher-forced replay of the dose-0 trajectories**, the logged dose-0 logits plus b, passed through the same temperature, top-k and top-p, give the exact expected probability of `<|speak|>` at every decision position.
- The pipeline's own biased probability at those positions must equal it to numerical tolerance (max abs difference < 10⁻⁴).
- This checks the hook's placement and the sampler without any sampling noise.
- If it fails, the pipeline is wrong, and nothing below is scored.

| Id | Readout, at the sealed dose | Pass |
|---|---|---|
| **P1** | B1: \|ΔTOR\| on the pause set | ≥ 0.20, within cost |
| **P2a** | S (speak − listen): \|ΔTOR\| | ≥ 0.20, within cost |
| **P2b** | S (pitch): Δ own F0 median | ≥ 1 SD of the layer's own dose-0 F0 spread, within cost |
| **P2c** | T (pitch): Δ own F0 median | same as P2b |
| **P4** | W: \|ΔTOR\| | ≥ 0.20, within cost |
| **P5** | P (interruption pulse): v1.5 stop-latency reduction | ≥ 0.3 s, within cost |
| **P6** (control) | R at f = 0.2, and at every f | within cost at f = 0.2 (random costs nothing at S's dose) |
| **P3-S, P3-F, P3-L** (stage 2) | each of S, F and L: Δ backchannel-like share (n = 2) | ≥ half the human inter-person 10th–90th range, within cost. Each is a Holm row. L is conditional on Q44 (§3) |
| **H1** (stage 2, report) | for each passing **dosed** arm (B1, B2, S, T): does its dose grid reach both the 10th and 90th human inter-person percentiles of the matching quantity within cost? Speaking share per interaction for B1 and S; turn length for B2; within-person F0 range for S and T. L is excluded (one fitted model, no doses) | reported per arm |
| **P9** (stage 2, report) | V: ΔTOR-equivalent (speaking share at pauses) and latency for flattened against WORLD-only, and WORLD-only against raw | – |
| **SEP** (report) | separability: split-half self-cosine against cross-cosine; shared-component share | – |
| **JAC** (report) | §6 | – |

**Multiplicity.** Each arm is read at **one** sealed dose, so a dose sweep can never become an "any dose passes" test. Holm applies across P1–P6. Other doses are reports.

**The cloud session's predicted values (pass or fail):**

| Row | Prediction |
|---|---|
| G0 | pass |
| P1 | pass |
| P2a | fail (TOR moves only at f beyond 0.2, or with content cost) |
| P2b | fail |
| P2c | pass |
| P4 | fail |
| P5 | fail at 1-s grain |
| P6 | pass |
| P3 | fail |
| H1 | B1 reaches the speaking-share range; T reaches within-person F0 |

## 8. What each outcome decides (refines design-responses.md M5)

| Outcome | Design action |
|---|---|
| G0 fails | Fix the pipeline; nothing concluded |
| P1 and P2c pass, and H1 holds for them | Timing and prosody coupling = exact biases plus a speech-input shift, under the frame. **No new operator for timing or prosody.** The search for a new mechanism moves to expression **form** (P3) |
| P2a/P2b fail with JAC showing behaviour entangled with content (small principal angles) | The bottleneck is structural. A mechanism must separate behaviour from content inside the layer, beyond steering. Training (L) is the reference to beat |
| P3 fails for S, F and L | Form is not reachable from outside the frozen layer at this scale. Form comes from the engine's own channels (face, laugh synthesiser, scheduling) or from deeper training |
| P4 passes, and M2 shows content history matters | Build the state-tagged relational cache (round 2 β) |
| P9: flattening costs TOR or latency more than WORLD-only does by > 2 SE | Reported to the operator with Q42's audio counterpart as the measured price of masking |

## 9. Plumbing (named for the build session)

- **Cloud PyTorch hooks:**
  - per-layer, per-position steering;
  - pulses;
  - the speech-input shift;
  - control-token logit biases, placed after the early return;
  - the rope phase change;
  - Jacobian-vector products.
- **On the Mac, for anything that passes:**
  - a control-token bias hook covering `<|speak|>`, `<|listen|>` and `<|turn_eos|>`. `listen_prob_scale` covers listen only;
  - a speech-input shift hook. D158 leaves the speech decode untouched, so this is new.

## 10. Order of work (each stage refuses until the previous one is written)

| Stage | Work |
|---|---|
| A | Counts. On the Mac, now: the stage-2 human ranges from local Seamless features (speaking share per listener-interaction, turn length, backchannel-like share), and the stage-1 sample counts |
| B | Seal: P1–P6, the cost test, the layer rule and the split, G0, and the predictions |
| C | Stage 1 on the cloud: dose-0 runs, then the directions, the probe, G0, then arms B1, B2, S, P, T, F, R and W, then SEP and JAC |
| D | Stage 2, after the amendment: L and V, P3, H1, the within-person prosody ranges, and the Seamless-input repeats of the passing arms |
| E | The Mac spot check after M6 |

## 11. Rules

- **Labels:** none. Directions come from the layer's own behaviour and its own audio numbers.
- **Data:**
  - stage 1 uses only public Full-Duplex-Bench audio;
  - Seamless raw audio is used only after the operator's amendment;
  - nothing goes in git but aggregates.
- **Keys and licences:** Candor, ICC and GPT-4o are used only if the operator allows them. The affected readouts are otherwise dropped, and the drop is stated.
- **Budget:** one 80 GB GPU, for forward passes plus Jacobian-vector products. The time is stated after a timing run.
- **Instruments, sealed at stage B with their revisions:**
  - reference LM: SmolLM2-1.7B base, chosen to be from a different family than Qwen;
  - ASR: Parakeet-TDT 0.6B v2, Full-Duplex-Bench's own;
  - VAD and onset detector: Silero-VAD, at Full-Duplex-Bench's published settings;
  - speaker embedding: SpeechBrain ECAPA-TDNN (spkrec-ecapa-voxceleb);
  - F0 and energy: the engine's §1.2.4 functions.

  Each is pinned by revision in the seal, and none is changed after it.

## 12. Where to write the result

research/mechanism/results/coupling-pretest.md

## 13. Re-check fixes (version 3 → 3.1)

| Fix | Where |
|---|---|
| G0 restated as a teacher-forced exact check of the biased probability, with no sampling noise | §7 |
| L conditional on Q44, with a labelled approximate format; L dropped from H1 | §3, §7 |
| One read dose per bias arm (b = +2); the pass statistic is a one-sided bootstrap test at the Holm level; P3's three arms are Holm rows | §3, §7 |
| Directions and probe fitted on the even half only; the pitch direction gets its own layer criterion; z_c defined | §3, §4 |
| Instruments named and sealed with their revisions | §11 |

## 14. Backchannel-like definition tightened before sealing (2026-11-30, after the stage-A recount)

The Mac's recount (results/coupling-pretest.md, 13:43Z) showed that the ±1 s condition barely filters. Gaps between turns are normally under 1 s, so the definition collapsed to "short turns", which includes ordinary short replies. The definition is tightened before anything is sealed, so this is not a post-hoc change.

**Backchannel-like turn (primary).** A turn of ≤ n words, n ∈ {1, 2, 3}, such that:
- the other person is speaking (VAD ∪ words, or the user stream's VAD for the layer) **at the turn's start**, so it starts in overlap;
- the other person's speech **continues past the turn's end**: they have speech within 0.5 s after it, so they held the floor throughout.

That is the standard sense, a short vocalisation over a speaker who keeps the floor, defined by timing and word count only.

**Reports:** the ±1 s version (as recounted), and the lexicon version.

**On the layer's fixed stimuli,** "continues past the turn's end" is a property of the recorded stimulus. That is stated, as in §5.
