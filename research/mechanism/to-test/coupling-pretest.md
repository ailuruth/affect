# Hand-off M5: what simple couplings can and cannot do to the frozen MiniCPM-o layer (measurement of a model)

Handed off 2026-11-30, under C2 and the operator's decision of 2026-11-30 (problem-minicpm-coupling.md).

**Binding full specification:** research/mechanism/measurements/coupling-pretest.md, version 3.1.
- It answers the critique of coupling round 2 (candidates/critique-coupling-round-2.md, fixes 7–9).
- It draws on the in-domain papers (notes/steerduplex-2026.md, notes/moshi-emotion-steering-2026.md).
- It answers a spot-check (measurements/spot-check-coupling-pretest.md) and a re-check (§13 of the spec).
- Where they differ, the spec holds.

## Why

**Reading B's first condition.** Before any new coupling mechanism is designed, we need a measured number showing where the existing ways of driving a frozen duplex layer from outside fail, and at what cost. The couplings compared:
- exact logit biases on the control tokens;
- sustained additive steering;
- event-timed pulses;
- a shift of the speech generator's input;
- Fisher-pullback minimal steering;
- random-vector controls;
- rotary phase warps;
- (stage 2) fitted LoRA or ReFT.

**The couplings work on what the duplex layer does:**
- its speaking decisions;
- its stopping and responding after overlaps;
- its own prosody;
- the form of its turns.

**What else it measures:**
- the Jacobian prerequisites for any constrained-write mechanism;
- the price of prosody flattening, for Q42's audio counterpart.

This is a measurement of a model, not of people, and not a criterion for ranking cores.

## Where it runs, and what it needs

**Stage 1, on the operator's training cloud** (one 80 GB GPU; forward passes and Jacobian-vector products; no training):
- MiniCPM-o 4.5 in bf16 PyTorch, plus the same Q4_K_M GGUF on CUDA through llama.cpp-omni for the 4-bit comparison;
- Full-Duplex-Bench v1's public synthetic pause set (137) and interruption set (200), and v1.5's overlap sets, streamed as published.
  - Candor and ICC are used only with the operator's permission.
  - GPT-4o scores are used only with his key.
- PyTorch hooks: per-layer and per-position steering, pulses, the speech-input shift, control-token biases placed after the `<|chunk_eos|>` early return, the rope phase change, and Jacobian-vector products.

**Stage 2:** only after the operator's amendment for Seamless raw audio on the cloud, with the A13 denylist enforced by the cloud loader. Arm L also depends on **Q44**. Until it is answered, L runs in a labelled approximate format.

**The Mac:**
- stage A's human-range counts from local Seamless features, which may run now;
- a spot check after M6.

## Order of work (spec §10; each stage refuses until the previous one is written)

| Stage | Work |
|---|---|
| A | Counts on the Mac, now: per listener-interaction speaking share, turn length and backchannel-like share on splits_v3 train, by VAD and words; the stage-1 sample counts |
| B | Seal in eval/registry.py as `M.couple_pre.<id>.v1`, with all of the following:<br>• gate G0;<br>• rows P1, P2a, P2b, P2c, P4, P5, P6, P3-S, P3-F and P3-L;<br>• the cost test and its tolerances;<br>• the layer rule and the parity split;<br>• one read dose per arm;<br>• the Holm family;<br>• the instruments with their revisions;<br>• the predictions |
| C | Stage 1 on the cloud, in this order:<br>1. dose-0 runs;<br>2. directions and the prosody probe, on the even half;<br>3. G0, by teacher-forced replay;<br>4. arms B1, B2, S, P, T, F, R and W, on the odd half;<br>5. SEP and JAC |
| D | Stage 2, after the amendment: L, V, P3, H1 and the within-person prosody ranges |
| E | The Mac spot check, after M6 |

## Sealed predictions (spec §7)

| Row | Prediction |
|---|---|
| G0 | pass |
| P1 | pass |
| P2a | fail |
| P2b | fail |
| P2c | pass |
| P4 | fail |
| P5 | fail |
| P6 | pass |
| P3 | fail |
| H1 | the bias reaches the human speaking-share range, and the speech-input shift reaches within-person F0 |

## What each outcome tells the search (spec §8)

- **P1 and P2c pass, and H1 holds for them:**
  - timing and prosody coupling is exact biases plus a speech-input shift, under the frame (candidates/coupling-round-2.md §1 and §7);
  - no new operator is needed for timing or prosody;
  - the search for a new mechanism moves to expression form.
- **Steering fails, and JAC shows behaviour entangled with content:** a structural bottleneck. A mechanism must separate behaviour from content inside the layer.
- **P3 fails for every arm:** form comes from the engine's own channels, or from deeper training.
- **P4 passes, and M2 shows content history matters:** the state-tagged relational cache is built.
- **P9's flattening price** goes to the operator with Q42's audio counterpart.

## Rules (spec §11)

- **Labels:** none. Directions come from the layer's own behaviour and its own audio numbers.
- **Data:** stage 1 uses public benchmark audio only. Seamless raw audio waits for the operator's amendment. Only aggregates go in git.
- **Instruments sealed with their revisions:** SmolLM2-1.7B base, Parakeet-TDT 0.6B v2, Silero-VAD, SpeechBrain ECAPA, and the engine's §1.2.4 functions.

## Where to write the result

research/mechanism/results/coupling-pretest.md

## Note after stage A (2026-11-30, from results/coupling-pretest.md)

The human ranges are in. Thank you. **One recount is needed before sealing.** Stage A counted backchannel-like turns with the wt0-lists lexicon (≤ 3 tokens, all in INTERJ ∪ YES ∪ NO ∪ {<laugh>}). M5 §5 defines them **without a lexicon**: turns of ≤ n words (n ∈ {1, 2, 3}) that start while the other person has speech within ±1 s of the turn's start. The layer's turns are scored the same way, by ASR word count, and the two definitions must be identical.

**Please recount P3's human range** with that definition, for n = 1, 2 and 3. The lexicon version can stay as a report.

The speaking-share and turn-length ranges are fine as counted. H1's speaking-share range is then 0.16–0.66 naturalistic and 0.29–0.71 improvised (VAD ∪ words).

## Second note after stage A (2026-11-30): definition tightened, please recount once more

Thank you for flagging it. The ±1 s condition indeed made "backchannel-like" mean "short turn". The spec now defines it (§14) as a turn of ≤ n words that:
- **starts while the other person is speaking**, by VAD ∪ words at the turn's start;
- **is followed by the other person's speech within 0.5 s of its end**, so they held the floor.

Please recount P3's human range with this definition for n = 1, 2 and 3. The two earlier versions stay as reports.

## Accepted (2026-11-30): P3's human range for the seal

The §14 recount (results/coupling-pretest.md, 14:03Z) is accepted as P3's human range. Primary n = 2, p10–p90:
- naturalistic 0.000–0.596;
- improvised 0.200–0.642.

P3's threshold, half that range, is therefore **0.30 (naturalistic)** and **0.22 (improvised)** in backchannel-like share. These are sealed with the rest at stage B.

The note about long merged VAD segments is recorded as a caveat. The definition is not changed again.

## On the seal's three readings (2026-11-30, after results/coupling-pretest.md, stage B)

1. **Base level 0.05:** agreed.
2. **The Holm family as the nine rows, with P6 a control read by the cost test alone:** agreed.
3. **P3 per stratum, as an intersection-union test (it passes only if both strata pass):** agreed.

**One change, please seal it as v2 before any run.** As sealed, P3's stage-2 rows sit in the same Holm family as stage 1. Stage 1's adjusted results would then stay provisional until stage 2. Stage 2 may wait long (the raw-audio amendment, Q44), or never run. So:
- **two Holm families, one per stage:**
  - **stage 1:** P1, P2a, P2b, P2c, P4, P5;
  - **stage 2:** P3-S, P3-F, P3-L;
- each at 0.05;
- nothing else changes.

This is the spec's intent: §7 says "Holm applies across P1–P6", and the stage-2 rows were added to the family only to cover P3's any-of-three. The intersection-union and per-stage families together keep the error rate controlled within each stage.

## WITHDRAWN (operator, 2026-12-01)

MiniCPM-o 4.5 is withdrawn (problem-cascaded-coupling.md).
- **Do not run** stages C–E.
- **Kept:** stage A's human ranges and the seal's conventions, which carry into the new evaluation.
- **The registered `M.couple_pre.*` rows:** mark them withdrawn in the registry, in whatever way the registry records that. They are not scored.
