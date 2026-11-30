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
