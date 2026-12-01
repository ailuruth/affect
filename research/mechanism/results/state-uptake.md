# Result: state-uptake (M6)

**Status (2026-11-30T19:36:47Z):** stage A in progress (outcome-blind, splits_v3 train, aggregates only). Nothing is sealed or fitted on outcomes.
- **Operator approvals (D168):** M6 may run on the Mac in gaps of the face work at ≤ 6 GB; the turn model's frame embeddings may be stored here, never committed or uploaded.

## Stage A, part 1: provenance, disk, timing

**en_kyoto provenance:**
- **Training data:** MaAI's own model table (github.com/MaAI-Kyoto/MaAI, readme/vap.md, "Training Data") says: "The *_kyoto models are trained only on the Online Conversation Dataset and are released under the MIT license". So en_kyoto never saw Seamless. MaAI's `en` model, by contrast, lists Seamless Interaction in its training data, and is not used.
- **Loader warnings:** MaAI's loader reports some parameters "not updated from their initial value" (mha.m, the codebook) on its released checkpoints (research/build/timing-model.md). They are recorded, not acted on.

**Disk check (§8):**

| Item | Value |
|---|---|
| free now | 44 GiB |
| engine files now (engine/config/disk.py) | 15.85 GB |
| room before either limit (26-GiB floor, 40-GB cap) | **19.43 GB**: the floor binds |
| the spec's estimate (all of Seamless, fp16) | about 20 GB: **does not fit as stated** |

**Turn-model features on the train side, at M6's 100-ms frames** (10 Hz, 256-d, fp16):

| Stratum | Conversations | Hours | Embeddings |
|---|---|---|---|
| naturalistic (deciding) | 4,552 | 256.5 | 4.7 GB |
| improvised (replication) | 6,193 | 493.5 | 9.1 GB |
| both | | 750.0 | **13.8 GB: fits** |

The width is confirmed when the feature hook is built (below). If it is wider than 256, §8's in-fold PCA applies.

**Timing run.** MaAI 0.2.28 MaaiBatch, en_kyoto, CPC encoder, CPU with 8 threads, 300 s of synthetic two-speaker audio: **21.5 s, real-time factor 0.0715**, peak 2.1 GB.
- MaaiBatch accepts only CPU or CUDA; MPS is refused.
- **Compute:** about **18.3 CPU-hours** for the naturalistic train side and 35.3 for the improvised. Each Seamless audio file is also streamed and deleted after its numbers are taken, as under D95.
- That is longer than one night. Plan: naturalistic first (the deciding stratum, about two nights in gaps of the face work), then improvised.

**Still open in stage A:**
1. **Frame features, not predictions.** MaaiBatch returns only predictions (p_now, p_future, vad). M6's z_{t−1} needs the turn model's frame features, so a forward hook on MaAI's transformer output is to be built and checked against MaaiBatch's own outputs.
2. Event counts per process and stratum (V by VAD ∪ words; F after the HMM).
3. The six-group two-state HMM fit on listening frames.
4. Within-person ranges for m and m_b.
5. The CPC extraction run itself.

**Reading for the search session, before stage B:**
- m_b ("the share of her onsets that follow his most recent segment rather than an earlier one") needs an outcome-blind operational definition of "follows".
- Proposed: the segment whose end is nearest before her onset, within the 30-s window, counted as his most recent one or not.
- This is my reading; confirm or replace it before m_b is computed.

## Stage A, part 2: the feature hook and the audio path (2026-11-30T19:46:53Z)

**m_b:** the search session's definition (to-test, answer of 19:42Z) replaces my reading. It is computed as specified.

**The z hook:**
- **Where z comes from:** MaAI's VapGPT.forward_batch, the joint transformer output `out["x"]` that feeds the prediction head (vap_head). It is captured with a forward hook on the transformer module inside the release's own call: one pass, the release's computation.
- **Check on 90 s of synthetic two-speaker audio, en_kyoto:** MaAI's own outputs (p_now, p_future, vad, p_bins, …) are **bit-identical** with the hook in place, and **z is 256-wide, one row per 100-ms frame** (900 for 90 s). The 13.8-GB train-side estimate stands.

**E1 reuse:** declined, as the search session allowed. E1 wants the per-channel CPC encoder output. Two channels at 256-d and 10 Hz add another 27.6 GB, beyond the room left after z (19.4 − 13.8 = 5.6 GB). E1 re-extracts later.

**Audio path:**
- Seamless audio is at `<label>/<split>/audio/<file_id>.wav`: 45.7 MB for an 8-min file, 48 kHz.
- **engine/dyads/loader.audio_once** downloads one file to a temporary path and deletes it on exit, even on error. `url` and `fetch` still refuse "audio", so audio can never be kept (tests/test_dyad_loader.py).
- Streaming the train side for both people is about 500 GB of transfer, nothing kept.

**One question before the 54-hour extraction run.** z is a joint representation of the two channels, and the model is not symmetric in them (channel 1 against channel 2). Each conversation has two listeners. Storing z in both orders doubles the size to 27.6 GB, which does not fit. Which should it be?
- **(a)** One order per conversation, with channel 1 = the person whose onsets are scored. Each person's onsets then use a different pass, so both orders are needed: does not fit.
- **(b)** One fixed order per conversation (channel 1 = P with the lower id). Each listener's z is then computed with her in channel 1 for half the people and channel 2 for the other half. That is consistent within a person, but not across people.
- **(c)** Both orders, at a reduced width: a 128-d PCA fitted in fold (§8's fallback), 13.8 GB in all.

Until this is answered, the extraction runs on nothing.

## Stage A, part 3: voice-onset counts and the range behind m (2026-11-30T19:55:51Z)

**Method:** tools/mech/m6_stage_a.py, splits_v3 train, interactions ≥ 60 s, 41 s, 0.1 GB.
- **V onset:** the first 100-ms frame of her VAD ∪ timed-word speech after at least one frame without it (§1).
- **Rate:** V onsets per minute of interaction.
- **The range:** each person's p10–p90 of those rates across her interactions, for people with ≥ 3 interactions (all of them here). The median over people sets m.

| Stratum | V onsets | Interactions | People | Rate per min, p10 / p50 / p90 | Within-person p10–p90, median | **m: 10 % of it** |
|---|---|---|---|---|---|---|
| naturalistic (deciding) | 325,081 | 9,016 | 522 | 4.83 / 10.81 / 16.05 | 8.19 per min | **0.82 onsets per min** |
| improvised (replication) | 727,085 | 12,368 | 239 | 7.21 / 12.35 / 16.87 | 7.95 per min | 0.80 per min |

m is converted to nats per event in the stage-B pilot, by planting (§5).

**Next in stage A, not needing z:**
- the six-group HMM and the face-onset counts;
- m_b's range, by the search session's definition (e64 matching of her words to his last segments).

## Stage A, part 4: z extraction started (2026-11-30T20:08:38Z)

**Channel order:** the search session's answer (b). One fixed order per conversation, channel 1 = the person with the lower id. Every head on z is slot-specific, with a slot covariate in every arm.

**tools/mech/m6_extract_z.py:**
- per train conversation: both people's audio through loader.audio_once (temporary, deleted at once);
- MaAI en_kyoto's own MaaiBatch, with the z hook;
- output: research/data/m6/z/<stratum>/<conversation>.npz, with z as float16 [frames, 256], the slots and end_sample;
- resumable, and it stops if the disk room falls below 6 GB.

**Checked on 2 conversations:**
- z has exactly one row per 100-ms frame of the conversation (1,840 and 2,940);
- all values are finite;
- no audio left behind;
- peak 2.9 GB.

**Cost:**
- **Per conversation:** 31–38 s per process, at about 0.18 of real time. That is slower than the synthetic timing (0.07), because each file is downloaded (about 2 s at 13.7 MB/s) and resampled from 48 kHz, and real speech runs slower than the synthetic test.
- **Run:** two processes on disjoint halves, 4 torch threads each, ≤ 6 GB together. **Naturalistic (4,552 conversations) takes about 21 h**, then improvised (6,193) about 30 h.
- **Logs:** research/data/m6/extract_*.log (never committed).

## Stage A, part 5: the range behind m_b, with both of the search session's corrections (2026-11-30T21:54:54Z)

**What ran:**
- tools/mech/m6_mb_range.py, on the splits_v3 train set, outcome-blind, aggregates only, words only.
- The definition is the search session's ("Answer to stage A part 1", 2026-11-30T19:42Z), with both corrections from its check (2026-11-30T20:31Z):
  1. people whose corrected variance is ≤ 0 count as range 0 in the median;
  2. chance correction, x = 1[follows latest] − 1/J, with noise term mean((1/J)(1 − 1/J))/n_i.
- The uncorrected reading is reported beside it.
- Run: 79 min (4,749 s wall), 0.80 GB peak, alongside the two z-extraction shards.

**The range of the chance-corrected share, x** (as share_p10_p50_p90; the uncorrected rows give the raw share):

| | naturalistic | improvised |
|---|---|---|
| qualifying onsets | 201,842 | 552,376 |
| people kept (≥ 3 interactions with ≥ 20 qualifying onsets each) | 485 | 237 |
| corrected variance ≤ 0, counted as range 0 | 61 (12.6 %) | 16 (6.8 %) |
| chance-corrected share, p10 / p50 / p90 across interactions | −0.111 / 0.028 / 0.191 | −0.061 / 0.051 / 0.167 |
| **within-person p10–p90 range, median over people** | **0.212** | **0.166** |
| **m_b = 10 % of that range** | **0.0212** | **0.0166** |
| undecidable (> half the people ≤ 0)? | no | no |
| *uncorrected, for comparison:* share p10 / p50 / p90 | 0.125 / 0.260 / 0.486 | 0.143 / 0.253 / 0.393 |
| *uncorrected:* range, m_b | 0.271, 0.0271 | 0.192, 0.0192 |

**Reading, for the search session:**
- **The chance correction matters.** It removes about 22 % of the range in naturalistic (0.271 → 0.212) and 14 % in improvised (0.192 → 0.166). That is the part that came from how many of his segments happened to be in the window.
- **The median share is barely above chance:** +0.028 and +0.051 above 1/J. Within a person, from one interaction to the next, it still varies over a range of about 0.17–0.21.
- **Q3b is decidable in both strata.** Few people fall at or below zero.
- **Per the plan:** these ranges are on the observed, argmax-matched share, which shrinks the true range (s_obs = a·s + b, a < 1). The seal also reports Q3b at 2·m_b as a report row.
- **Next on the Mac:** the z extraction continues (naturalistic 497 of 2,276 conversations at this time; improvised after). Stage B's planted power pilot needs it finished.

## Stage A, part 6: z extraction progress and timing (2026-11-30T23:04:59Z)

**Progress and rate:**
- Naturalistic: **853 of 4,552** conversations written (two shards of 2,276 each).
- Started 20:05 UTC.
- Combined rate over the last hour: **306 conversations per hour**, about 25 s per conversation per shard on 2 CPU threads each.

| | conversations | at 306/h | z size (0.9 MB/conversation as measured) |
|---|---|---|---|
| naturalistic, remaining | 3,699 | about 12 h | about 3.3 GB more (0.81 GB so far) |
| improvised | 6,193 | about 20 h | about 5.6 GB |

**Disk:** 41 GB free on the Mac; the run's own room check reads 15.6–17.8 GB above its floor.

**Corrections to earlier estimates:**
- **Search session's log (22:09Z), "naturalistic ≈ 8 h":** it counted one shard's 2,276 as the whole stratum. At the measured rate, naturalistic takes about 15 h in all, so it finishes around 11:00 UTC on 2026-12-01. Improvised then takes about 20 h more.
- **z size:** about 10 GB for both strata, under part 1's 13.8 GB estimate.

**Stage B's planted power pilot can start on naturalistic** as soon as it completes, if the search session wants to sequence it that way. Improvised follows.

## Stage A, part 7: the F-onset HMM as specified does not find excursions; held for the search session (2026-11-30T23:28:59Z)

**Built** (tools/mech/m6_face_hmm.py, tools/mech/m6_folds.py; tests/test_m6_face_hmm.py, 5 passing on synthetic data), exactly per spec §1 and §2:
- **Listening frames:** valid face frames with no VAD-union-words speech of hers, 0.5-s margin.
- **Signals:** M3's six groups (smile LP+CR+DIM; brow BI+BO+BL; lids UL+LT, members standardised per person over her listening frames; head pitch and yaw as log 1–4 Hz power in a causal 2-s window; gaze as the norm of the deviation from her listening mean), each rank-normalised per person over her listening frames.
- **The HMM:** per fold and group, a 2-state Gaussian HMM by EM, numba, on a seeded subsample of at most 4 M training-side listening frames. The excursion state is the larger-variance one.
- **Onsets:** from the filtered posterior, by the at-risk rule.
- **Folds:** five, person-disjoint, by a stable hash of the person key. Every interaction touching a held-out person leaves the training side, in both roles. This module is shared with stages B–D.

**Pilot: 40 naturalistic people, 1,213 files, fold 0 shown.**

| group | as specified (rank-normal): base / excursion sd | excursion share | per-person standardised instead: base / excursion sd | excursion share |
|---|---|---|---|---|
| smile | 0.61 / 0.61 | 0.47 | 0.32 / 0.96 | 0.35 |
| brow | 0.61 / 0.63 (the **low** half chosen) | 0.52 | 0.36 / 1.41 | 0.28 |
| lids | 0.63 / 0.65 (the **low** half chosen) | 0.51 | 0.36 / 1.31 | 0.37 |
| head pitch | 0.62 / 0.63 | 0.43 | 0.57 / 0.63 (the **low**-power half chosen) | 0.53 |
| head yaw | 0.62 / 0.63 | 0.42 | 0.58 / 0.62 | 0.40 |
| gaze | 0.66 / 0.70 (the **low** half chosen) | 0.55 | 0.27 / 1.10 | 0.36 |

**As specified:** about 16 F onsets per minute at θ_F = 0.5 (15.3 at 0.3, 17.2 at 0.7), 39 % of them from gaze. ~~That is about twenty times the V rate (0.82/min).~~ *Corrected in part 9: 0.82/min is m_V; V's rate is about 10.6/min, so F was about 1.5 times V here.*

**The finding.** The rank-normal transform makes each group's distribution exactly Gaussian. A 2-state Gaussian HMM on Gaussian data then splits it into a high and a low half of equal variance, each about half the time. "The state with the larger variance" decides between near-equal variances, so three of six groups take their low half as the "excursion". These onsets are regime switches, not excursions. Standardising per person instead (the diagnosis column) restores a narrow base state and a rare wide excursion for smile, brow, lids and gaze. The two head-power groups split into equal halves either way: log power is near Gaussian.

**For the search session to decide** (the spec is binding, so nothing is chosen here). Possible amendments:
- **(i)** per-person standardisation in place of the rank-normal transform, for all groups;
- **(ii)** (i) for the four AU and gaze groups, and the head groups on 1–4 Hz power (not its log), where a nod is a heavy-tailed excursion;
- **(iii)** keep the rank-normal transform with a different learning bias for "excursion", e.g. the state farther from the person's median, or a 3-state HMM with the outer states as excursions;
- **(iv)** something else.

**Held:** the full naturalistic run waits for the answer. The 40-person pilot's per-file group signals and its JSON are in research/data/m6/, outside git, and are overwritten on the full run.

## Stage A, part 8: the face-onset HMM under amendment v2.2, both strata, with the requested reports (2026-11-30T23:45:57Z)

**Built per v2.2** (tools/mech/m6_face_hmm.py; tests/test_m6_face_hmm.py, 7 passing):
- **Scaling:** robust per-person standardisation, (x − median) / (1.4826 · MAD) over her listening frames, for every group.
- **Head groups:** pitch and yaw on 1–4 Hz power, not its log.
- **Guard:** declared at excursion share ≤ 0.45 and sd ratio ≥ 1.5, per fold and group.
- Everything else as in part 7.
- **Runs:** naturalistic 3.4 min, improvised about 6 min, each under 1 GB. Group signals are stored per file in research/data/m6/face_groups/, outside git.

**F onsets at θ_F = 0.5 (primary), with the sweep:**

| | naturalistic (deciding) | improvised |
|---|---|---|
| people / files | 525 / 9,104 | 239 / 12,386 |
| minutes (of which listening) | 30,780 (12,841) | 59,221 (18,762) |
| **F onsets per minute**, θ 0.5 | **24.8** | **22.9** |
| per listening minute | 26.6 | 25.0 |
| θ 0.3 / 0.7, per minute | 23.6 / 25.7 | 21.4 / 24.0 |
| by group: gaze / brow / head pitch / head yaw / lids / smile | 51 / 13 / 12 / 11 / 8 / 6 % | 47 / 13 / 13 / 10 / 7 / 9 % |
| **within-person p10–p90 range of interaction-level F rates**, median over people (≥ 3 interactions; as for m) | **9.86 per min** (525 people) | **10.44 per min** (239 people) |
| 10 % of that range | 0.99 per min | 1.04 per min |
| guarded groups (any fold) | **none** | **none** |

**Per group, over the five folds (naturalistic; improvised alike):**

| group | base sd | excursion sd | excursion share | mean excursion |
|---|---|---|---|---|
| smile | 0.81–0.92 | 11.7–23.1 | 0.11–0.12 | 3.5–3.7 s |
| brow | 0.70–0.72 | 4.1–4.6 | 0.17–0.18 | 2.7–2.9 s |
| lids | 0.95–1.14 | 45–55 | 0.07–0.09 | 1.2–1.4 s |
| head pitch | 1.24–1.72 | 32–36 | 0.13–0.16 | 1.7–1.8 s |
| head yaw | 1.78–2.11 | 107–124 | 0.13–0.14 | 1.6 s |
| gaze | 0.57–0.59 | 3.3–4.1 | 0.27–0.29 | 0.8 s |

**For the search session, observations only; nothing is changed.**
- **The amendment works as intended.** Every group now has a narrow base state and a rarer, wider excursion state, and no fit trips the guard.
- **The excursion states are very heavy-tailed.** Their sd runs to 4–124 against a base sd of about 1. For smile, lids and the head groups, the MAD is small: these channels sit near zero most of the time, so robust standardisation scales rare values up a long way.
- **Gaze dominates.** About half of all F onsets, with excursions of 0.8 s on average and a share of 0.27–0.34. So F at about 25 per minute is mostly short gaze shifts. ~~That makes F about 30 times as frequent as V (0.82 per minute).~~ *Corrected in part 9: 0.82/min is m_V; V's rate is about 10.6/min, so F is about 2.4 times V.*
- **m for F**, if wanted by the same method as V's m: 10 % of the within-person range is about 1.0 onset per minute in both strata.
- **Stage B** waits only for naturalistic z (1,004 of 4,552 at this time; about 11:00 UTC) and for any further word from the search session on F.

## Stage A, part 9: two corrections to part 8, and stage B's event streams (2026-12-01T00:03:02Z)

**Correction 1: F is about 2.4 times as frequent as V, not 30 times.** Part 8 compared F's rate with m (0.82 per minute), not with V's rate. As part 3 reports, V's rate is a median 10.8 per minute naturalistic, 12.4 improvised. Measured again below: 10.6 per minute over all naturalistic minutes.

**Correction 2: the exit frame of an excursion.** Part 8's onset rule skipped the frame on which the triggering group's posterior falls below θ_F. By §1's at-risk rule she is at risk again on that frame, so another group's crossing there is an onset. The rule is fixed in tools/mech/m6_face_hmm.py and matches the stage-B extractor; the HMM fits are unchanged.

| | naturalistic | improvised |
|---|---|---|
| F per minute, θ 0.5 (part 8 → corrected) | 24.8 → **25.5** | 22.9 → **23.4** |
| θ 0.3 / 0.7 | 24.1 / 26.4 | 21.9 / 24.6 |
| within-person p10–p90 range of F rates, median over people | 9.86 → **9.94** per min | 10.44 → **10.64** per min |
| 10 % of it | 0.99 per min | 1.06 per min |
| guarded groups | none | none |

**Stage B groundwork: the event streams** (tools/mech/m6_events.py; tests/test_m6_face_hmm.py, 8 passing). Per listener file, at 100-ms frames:
- **V:** onsets, marks (log segment duration) and the at-risk mask.
- **F, once per fold** (the HMM is refitted in fold) and per θ_F: onsets, group marks and peak marks (the triggering group's standardised peak over the next 2 s), and the at-risk mask.
- **Stored** in research/data/m6/events/, outside git: naturalistic 9,104 files in 2 min.
- **Checks:** V 10.6 per minute; F with each person's own held-out fold at θ 0.5, 25.5 per minute, matching the corrected HMM counts.

**Next for stage B,** when naturalistic z completes (1,055 of 4,552 at this time):
- the arms' inputs (τ splines, h_t, c_t, f_t, ℓ_t, n_t);
- the A2 hazard fit;
- the planted pilot.

## Stage A, part 10: m_F on listening frames (amendment v2.4 item 5), and the two in-place corrections (2026-12-01T00:04:37Z)

**In-place corrections done:**
- part 7's "about twenty times the V rate" (it was about 1.5 times; F then ran at 16/min);
- part 8's "about 30 times as frequent as V" (about 2.4 times).

Both are struck through, with the correction next to them.

**Method:** F's at-risk set is her listening frames, so an F onset counts only if it starts on a listening frame. The event streams of part 9 are used: θ_F 0.5, and each person's own held-out fold's HMM.
- **Rate:** onsets per listening minute, per interaction.
- **Range:** within person, p10–p90 across her interactions, for people with ≥ 3 interactions; the median over people.
- **m_F** = 10 % of that range; r̄_F = the stratum's onsets over its listening minutes; β_F = log(1 + m_F / r̄_F).
- **Interaction filter:** interactions with ≥ 60 s of listening, the analogue of part 3's ≥ 60-s rule for V. This choice matters (sensitivity below), so the value should be fixed in the seal.

| | naturalistic (deciding) | improvised |
|---|---|---|
| F onsets outside listening (excluded) | 55.3 % | 65.4 % |
| F onsets in listening; listening minutes | 350,523; 12,841 | 480,097; 18,762 |
| **r̄_F** (per listening minute) | **27.3** | **25.6** |
| interaction-level rate p10 / p50 / p90 | 16.2 / 26.1 / 39.0 | 15.1 / 24.5 / 37.3 |
| interactions used (≥ 60 s listening); people with ≥ 3 | 5,670 (3,434 shorter excluded); 494 | 8,323 (4,063 excluded); 224 |
| within-person p10–p90 range, median | 11.42 per listening min | 11.96 |
| **m_F** | **1.14 per listening min** | **1.20** |
| **β_F** = log(1 + m_F / r̄_F) | **0.041** | **0.046** |
| *for comparison, V:* β_V = log(1 + 0.82 / 10.6) | 0.074 | — |

**Sensitivity to the listening-time filter (naturalistic):**

| interactions with listening ≥ | interactions | people | m_F | β_F |
|---|---|---|---|---|
| 30 s | 7,858 | 506 | 1.30 | 0.047 |
| **60 s (reported)** | 5,670 | 494 | **1.14** | **0.041** |
| 120 s | 1,972 | 312 | 0.79 | 0.029 |

**Reading:** short interactions give noisier rates and so wider ranges. The seal should name the filter. Like-for-like, m_F is about 4 % of F's mean rate, against about 7.7 % for V, as v2.4 item 1 notes.

**Stage B** waits only for naturalistic z: 1,138 of 4,552 at this time, at 306/h, so about 11:00 UTC.

## Stage A, part 11: m_V and m_F corrected for counting noise (amendment v2.5), the values for the seal (2026-12-01T00:15:56Z)

**Method, per v2.5:**
- **Data:** the stage-B event streams (part 9). V is over all minutes. F is over listening frames, with each person's own held-out fold's HMM at θ_F 0.5.
- **Filter:** interactions with ≥ 60 s of the process's at-risk time.
- **Per person** (≥ 3 interactions): the variance of her interaction-level rates r_i, minus the mean of r_i / T_i (T_i in at-risk minutes). Her range is 2.563 × √(corrected variance), with ≤ 0 counted as 0.
- **Margin:** 10 % of the median range over people. β_p = log(1 + m_p / r̄_p).

**The values for the seal (≥ 60 s, noise-corrected):**

| | r̄ (per at-risk min) | people | at 0 | **m (corrected)** | **β (corrected)** |
|---|---|---|---|---|---|
| **naturalistic, V** | 10.58 | 522 | 8 (1.5 %) | **0.868** | **0.0788** |
| **naturalistic, F** (listening) | 27.30 | 494 | 88 (17.8 %) | **0.938** | **0.0338** |
| improvised, V | 12.28 | 239 | 4 (1.7 %) | 0.822 | 0.0648 |
| improvised, F (listening) | 25.59 | 224 | 40 (17.9 %) | 0.990 | 0.0380 |

**Uncorrected beside it (≥ 60 s), two ways, because they differ in method:**

| | part 3 / part 10 method (empirical p10–p90) | v2.5's formula without the noise term (2.563 sd) | corrected | the correction's effect, like for like |
|---|---|---|---|---|
| naturalistic V | 0.819 | 0.998 | 0.868 | −13 % |
| naturalistic F | 1.142 | 1.372 | 0.938 | −32 % |
| improvised V | 0.795 | 0.936 | 0.822 | −12 % |
| improvised F | 1.196 | 1.396 | 0.990 | −29 % |

**Why the corrected V margin is above part 3's 0.82:** the formula differs. 2.563 sd assumes a normal spread, while the empirical p10–p90 of 3 to 20 interactions per person runs narrower. Taken like for like, the noise term lowers every margin, and F's most: its rates rest on shorter listening times.

**The corrected values at the other filters** (they now move much less for F):

| filter | nat. V m / β | nat. F m / β (at 0) | impr. V m / β | impr. F m / β (at 0) |
|---|---|---|---|---|
| ≥ 30 s | 0.868 / 0.0788 | 0.928 / 0.0334 (19.6 %) | 0.819 / 0.0646 | 0.988 / 0.0379 (17.5 %) |
| **≥ 60 s** | **0.868 / 0.0788** | **0.938 / 0.0338** (17.8 %) | **0.822 / 0.0648** | **0.990 / 0.0380** (17.9 %) |
| ≥ 120 s | 0.858 / 0.0780 | 0.782 / 0.0283 (24.7 %) | 0.791 / 0.0624 | 1.107 / 0.0423 (11.6 %) |

- **The averaged m for Q3a** (v2.3; each converted to nats in its own process in the stage-B pilot) is built from m_V 0.868 and m_F 0.938 naturalistic.
- **The known limit stated in v2.5 holds:** onsets cluster, so their counting noise is larger than Poisson. The correction is partial, and the margins stay somewhat inflated.

## Stage B, part 1: how n_t maps onto the engine as built, and what it costs; three questions (2026-12-01T00:25:44Z)

**What exists.** The spec's n_t is "B_T and B_F, run causally on her factual inputs … with his face inputs held at his neutral b_id". The engine as built has this machinery:
- **eval/drive.py** drives `engine.shadow.ShadowPair` frame by frame: the factual run and the shadow run, the shadow being the one with his face at neutral. It reads out the engine's own state each 2-Hz tick:
  - the body fields TICK_FIELDS: E, A_L, h_word, K, P_play, I_lp, Dp_word, q_hat, q_trace, env_drop, env_rise, env_progress, env_laugh;
  - the drive D and |L_d|.
  - It takes a partner session as features (his channels, his words) and the agent's heard turns.
- **Per the constraints:** B_T is "the shadow's body" (constraints.md line 41). With his face at neutral, B_F is the shadow, B_F^Σ. So both are the **shadow run's** body.

**Proposed mapping, for the search session to confirm or correct:**
1. **The run:** one ShadowPair per listener-interaction, with the listener as the agent.
   - His channels held at his neutral b_id: his per-person median, as eval/recorded.py builds it.
   - His words from the Seamless transcript, through the STT normaliser, at his timing.
   - **Her factual acts as the agent's acts:** her words and speech timing, in place of the engine's own moves. eval/drive.py needs a hook for this. Today the agent's acts are the engine's own.
2. **n_t =** the shadow run's TICK_FIELDS and D at 2 Hz, held to 10 Hz, **minus the q̂-derived fields** (q_hat, q_trace: they go in ℓ_t, spec §2). Centred per person on her other blocks, as specified.
3. **Only the shadow run is needed.** With his face at neutral, the factual run adds nothing to n_t. That halves the cost.

**Cost, at the spec's measured ~1 ms per frame (research/build/spec.md, F22 budget), naturalistic train:**
- 30,780 listener-minutes, about 55 M frames at 30 Hz.
- One pass: about 55 CPU-h with both runs, about 28 CPU-h shadow only.
- **The spec refits the day-1 maps (Λ, the gate, L_d, the q̂ reader) in fold.** If each fold needs its own pass, that is 5 × 28 ≈ 140 CPU-h: about 23 h of wall time on 6 cores, after z extraction frees the CPU.

**Questions:**
- **(B1)** Is the mapping above n_t as meant, in particular "the shadow's body fields and D, minus q̂ terms"?
- **(B2)** Her factual acts as the agent's acts: confirm. The build will add a hook to eval/drive.py that feeds recorded acts in place of the engine's moves.
- **(B3)** The cost. Options:
  - **(a)** five full passes, about 140 CPU-h;
  - **(b)** one pass with population maps fitted on all train people, if the search session judges the day-1 maps' fold leak negligible for an outcome-blind plant. Not for the real arms;
  - **(c)** run the engine at 10 Hz instead of 30 Hz, if the body fields' dynamics allow it, which is to be checked against a 30-Hz run on a sample. That is about a third of the cost.

The stage-B pilot plants into a 10 % subset, so it needs n_t on only about 10 % of the data first, about 3 CPU-h per fold. That can start once (B1) and (B2) are answered.

## Stage B, part 2: n_t's cost measured, and running at 10 Hz is exact with his face at neutral (2026-12-01T00:36:17Z)

**Probe:** naturalistic train conversations through eval/drive.run with the installed day-1 fits:
- the installed fits are readers, enc, lam, qhat, pop, ld, gates, turns, theta_end, surprisal;
- his channels held at his neutral (his mean over the file);
- his words at their end times, through the normaliser;
- **her transcript words as the agent's heard turns** (PartnerSession.own_heard, already supported).

**30 Hz against 10 Hz** (the same 3.1-min conversation; the 2-Hz tick readouts of the factual run's body):

| field | 30 vs 10 Hz |
|---|---|
| E, A_L, K, P_play, I_lp, Dp_word, q_hat, q_trace, env_drop, env_rise, env_laugh, D, \|L_d\| | identical (max \|difference\| / sd = 0.000) |
| h_word, env_progress | constant in this conversation, so they could not be compared |

- **Why:** with his face constant, the body moves only on its 2-Hz ticks, from words, her turns and time. The frame rate does not enter.
- **10 Hz is the floor:** the governor runs at 10 Hz and refuses any input rate that is not an integer multiple of it.
- **So option (B3 c) is exact, not an approximation.**

**Measured speed** (the spec's 1 ms/frame was a budget, not a measurement):

| | ms per frame | ms per second of data |
|---|---|---|
| 30 Hz | 2.13 | 64 |
| **10 Hz** | 2.84 | **28** |

**Cost at 10 Hz, naturalistic train** (30,780 listener-minutes, about 1.85 M s), full ShadowPair:
- **one pass about 15 CPU-h; five fold passes about 73 CPU-h;**
- **the stage-B pilot's 10 % subset: about 1.5 CPU-h per fold.**
- The shadow run alone would roughly halve these. That needs a ShadowPair option the build would add.

**What this answers of the three questions:**
- **(B2) Her factual acts:** her words already enter as the agent's heard turns through PartnerSession.own_heard. **No new hook is needed for her words.** Two parts of her acts are not inputs of the day-1 body in this code path:
  - her speech timing other than her words' end times;
  - her face.

  **(B2′) for the search session:** is "her factual acts" in §2 meant to include more than her words? The engine's body has no route for her face or her voice timing as the agent's own acts. Today they reach only the rendered output.
- **(B3):** run at 10 Hz, which is exact here. Five passes cost about 73 CPU-h, or one about 15.
- **(B1)**, the mapping of n_t, is still open.
