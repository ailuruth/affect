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
