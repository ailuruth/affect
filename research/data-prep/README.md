# Seamless data preparation: report

Data-preparation session, 2026-12-01. Spec: research/data-prep/seamless-spec.md. Code and job package: training/data/
(training/data/README.md has the run instructions).

**Rules kept:**
- No data, recordings, features or weights are committed.
- Nothing was uploaded, and no paid work was started.
- Test downloads lived only in this container's scratch space and are deleted at the end.
- The A13 denylist (emotion fields, `is_occluded`) is enforced on every URL; none were requested.

**Adopted from research/pipelines/training-data.md**, which appeared mid-session:
- Parquet + zstd shards;
- SwiftF0;
- iris landmarks;
- Kyutai STT run offline for live word timing;
- the plain idempotent job.

Every case where the survey's advice was not followed is listed with its reason at the top of the spec.

## 1. What is ready

| Piece | Status |
|---|---|
| Spec: what the dataset ships, every feature with its model, version, licence and cost, the live counterpart, the 12 flagged mismatches, format, splits | research/data-prep/seamless-spec.md |
| Index of all 64,619 two-person interactions with metadata and splits (official, the project's v3 rule, and the recommended `eval_disjoint`) | `training/data/index.py`; built and counted here from the released CSVs |
| Downloads that cannot hang (per-read timeout, per-file deadline, Range resume, size check, retries; 403 → "missing"); the denylist on every URL | `fetch.py`, tested on synthetic stalls, short reads, ignored Range, 403 and the deadline |
| Face: MediaPipe 0.10.35 with the live model file (sha256 checked), CPU, VIDEO mode, after a per-video face search and a live-like 640×480 crop; 52 ARKit blendshapes, the 4×4 head transform, 14 eye points | `face.py`; run on 10 real participant-files |
| Voice: the live `engine/boundary/voice.frames` unchanged, and SwiftF0 | `voice.py`; run on 10 files |
| The live recogniser: Kyutai stt-1b-en_fr, which gives both the Mimi codes and the live word stream with emission frames | `stt.py`; run on 10 files on CPU here |
| Utterance embeddings (MiniLM after the live normaliser), released words and VAD, turns | `text.py`, `words.py` |
| Per-interaction QC inside every sample | `qc.py` |
| The job: `cpu` (one killable subprocess per interaction, 3-h limit), `gpu` (batched STT and Mimi, plus text), `pack` (Parquet shards), resumable at every step | `extract.py`, run end to end here on 5 interactions |
| Parquet + zstd shards and a streaming reader (local or http(s)) | `shards.py`; read back here from a local path and over HTTP (same 44 windows) |
| Loader: aligned windows of both people at 100 ms, plus native streams; causal codes, text and words; turn structure; `flame_from_arkit` | `loader.py`; tested on planted events and run on the real shards. `flame_from_arkit` is untested: the map lives on the Mac, outside git |
| Cloud package: setup.sh, run.sh, requirements (pinned), pack.sh | `training/data/job/`. The packed archive (about 80 KB) passes its own tests standalone. `run.sh` ran here from the archive on one interaction with `STT=0` (index → cpu → gpu → pack → report → ALL_DONE). A second run resumed, redid nothing and wrote no duplicate shard. **setup.sh and a cloud GPU: not run** |
| Report over shards | `report.py` |

## 2. What was verified, and on what

**Where.** This container (4 vCPU Intel Xeon @ 2.1 GHz with AVX-512, no GPU). The public S3 mirror was reachable, so the pipeline ran on **real Seamless files**, not synthetic ones.

**Sessions.** 5 dev interactions, 10 participant-files, 15.5 min of dyadic time, one per vendor and label:

| Interaction | Label | Video |
|---|---|---|
| V00_S0080_I00000135 | naturalistic | 1080×1920 |
| V00_S0644_I00000125 | improvised | 1080×1920 |
| V01_S0172_I00001223 | improvised | 2160×2160 |
| V02_S5035_I00000125 | naturalistic | 1080×1920 |
| V03_S0120_I00000125 | naturalistic | 2160×3840, 29.97 fps |

**How.** `extract cpu` → `extract gpu` (the STT and Mimi pass, on CPU here) → `extract pack` → `report` → `loader.Windows`. Tests: 12 on synthetic inputs of the released shapes (`training/data/tests`), passing in the repository and in the packed archive.

### Sanity per feature

From report.py over the shard; p1 / p50 / p99 over all participant frames.

| Feature | Result |
|---|---|
| Face presence | ≥ 0.987 of frames in every file (p50 1.0), after the live-like crop. **Before the crop, V03 gave 0.0**: the face is about 1/30 of a 4K full-body frame and MediaPipe's short-range detector finds nothing. That is now handled by `face.locate` |
| Blendshapes | jawOpen 0 / 0.007 / 0.53; mouthSmileLeft 0 / 0.08 / 0.94; eyeBlinkLeft 0.02 / 0.22 / 0.81; browInnerUp 0 / 0.003 / 0.67; eyeLookDownLeft 0.04 / 0.40 / 0.87. All in [0, 1] |
| Head pose (degrees) | pitch −24 / −6 / 18; yaw −26 / 1 / 16; roll −14 / 0 / 18. Head z −51 / −44 / −39 (webcam-like distance after the crop) |
| Agreement with Meta's released Imitator JawDrop (V00, V02: 6 files) | 5 files: r = 0.66–0.90, best at a lag of −1 frame (−0.033 s), so our video timing matches theirs to one frame. **1 file (V00_S0080_I00000135_P0116): r = −0.30 at every lag.** Our face for that file has the strongest speech contrast of the ten, so the released stream does not match its video. The QC catches this |
| Live voice (100 Hz) | F0 −7.1 / 9.8 / 25.1 semitones re 100 Hz (≈ 66–425 Hz); energy −91 / −71 / −20 dB; live VAD share 0 / 0.53 / 0.86 |
| SwiftF0 | voiced pitch 78 / 179 / 456 Hz |
| Live VAD vs released (Silero) VAD | frame agreement 0.79–0.91 on files with speech |
| Mimi codes | all in [0, 2047]. No gaps: every 100-ms frame has a complete code frame |
| PyTorch streaming parity | 80-ms streaming equals the separate `mimi.py` encoder exactly. Larger chunks diverge after 10 s (frame ~125, where the transformer context fills): 78 % equal with 2-s chunks, so only 80-ms steps are used, as live |
| Live STT words vs released | counts within about 10 % (for example 252 vs 256, 499 vs 508, 326 vs 299). Emission comes after the released word end by 0.46 / 0.57 / 0.75 s (p10 / p50 / p90, 2,019 matched words). The model's own delay is 0.5 s |
| Turns (loader) | A-only, B-only, both and none shares are plausible (for example 0.40 / 0.39 / 0.06 / 0.14); 6–10 gaps per interaction; backchannel candidates 0–54 per person |
| Empty or broken files | V01_S0172_I00001223 has silent audio in both files (energy p5–p95 within 2 dB), no words, and a released VAD segment spanning the whole of B's file. Flagged `audio_silent`. Empty transcripts: 0–14 % of files by vendor and label (HEAD on 560 random files) |

### Alignment

- **Within a participant:** audio and video durations are equal to 0.02 s or better in all 10 files. Frame timestamps are regular (no gaps over 50 ms, except one in one V01 file). V00, V01 and V02 run at 30.000 fps, V03 at 29.97.
- **Between participants:** audio and video durations are identical for A and B in all five interactions (difference 0.000 s).
- **Not established:**
  - Audio–video lip sync and the A/B clock offset could not be measured reliably.
  - jawOpen against the energy envelope, and the cross-correlation of the two energy envelopes, both gave r < 0.4 with lags at the window edges. Reasons: the audio is bleed-suppressed, and jaws move while listening.
  - Both metrics were dropped. What stands: one-frame agreement with Meta's own Imitator stream, and identical durations.
  - A true lip-sync check (for example SyncNet) is **not done** (open question 6 covers filtering).
- **Loader:**
  - Planted events in face, voice, Mimi, words, live STT words and text land in the expected 100-ms frames for both people (tests).
  - On the real shard, 44 windows of 20 s for both people were read in 3.9 s.
  - Face channels equal engine/boundary/face_map.p0 to 1e-9.

### Not verified here

- **The cloud set-up itself.** `setup.sh` with CUDA, and `run.sh` on a pod. run.sh's orchestration was run here from the packed archive, on CPU.
- **GPU throughput** of the STT and Mimi pass. On this 4-core CPU, 10 streams (31 min of audio) took 32 min in fp32 while competing with other work.
- **The three Mac parity checks** (mismatches M3, M7, M8).

## 3. Full-run cost and time

### Inputs

All are measured here unless marked.

| Quantity | Value | Source |
|---|---|---|
| Interactions with both people | 64,619 | index.py |
| Dyad-hours | 4,016 (8,032 participant-stream hours) | WAV sizes of 400 random interactions, by vendor and label |
| Download | 17.5 TB video + 5.6 TB audio = 23.1 TB, plus about 6 GB of transcripts, VAD and Imitator reference | the same sample |
| Download rate | 20–25 MB/s per stream from this container | fetch.py on the test files |
| CPU, 1080-line video (V00, V02, most of V01) | 0.61 core-s per video-second (locate + decode + crop + MediaPipe) | one core, 60-s clip |
| CPU, 4K video (V03; about 19 % of V01) | 1.40 core-s per video-second (4K decoding is 1.0 of it) | one core, 60-s clip |
| CPU, voice | live features 0.021 and SwiftF0 0.010 core-s per audio-second | one core, 60-s clip |
| Output | 82 MB per dyad-hour (face 48, Imitator reference 21 (V00 and V02 only), voice 5, SwiftF0 4, Mimi 2.4, text 0.6, words and the rest 0.3) | report.py on the test shard |
| RunPod Secure Cloud prices, 2026-12-01 | RTX 3090 $0.50/h with ≥ 32 vCPU and 125 GB RAM; RTX A5000 $0.27/h with 9 vCPU; L4 $0.69/h with 12 vCPU; A40 $0.59/h with 9 vCPU. Storage: volume disk $0.10/GB/month while running; network volume $0.07/GB/month under 1 TB | RunPod's public GraphQL API (gpuTypes, lowestPrice, secureCloud) and runpod.io/pricing, read today |

### The estimate

**CPU work.**
- 1080-line files: 18.0 M participant-seconds × 0.641 core-s = 11.6 M core-s.
- 4K files: 10.9 M participant-seconds × 1.431 core-s = 15.6 M core-s.
- Total: **27.2 M core-s = 7,550 core-hours** on this container's core.
- A cloud vCPU is a hyperthread. With every thread busy, assume 0.55–1.0 of this core. That gives **7,600–15,800 vCPU-hours**, about 11,600 central.

**The job is CPU-bound.**
- MediaPipe runs on CPU, as it does live. Its GPU path in Python would also change numerics against the live CPU delegate.
- The GPU only runs the STT and Mimi pass. Each pod processes about 20 participant-seconds per second, so its GPU must run Kyutai STT at ≥ 20× real time.
- **(unverified; estimated)** A 1-B-parameter model in bf16, batched 64 streams wide, on an RTX 3090, is expected to manage well over that.
- The pilot measures it (gpu.out logs every batch). If the GPU falls behind, the CPU side throttles itself (at most 200 samples wait), and `STT=0` is the fallback.

**Machine.**
- **RTX 3090 pods, Secure Cloud.** They give the most vCPUs per dollar: $0.0156 per vCPU-hour, against $0.030 for an A5000 and $0.058 for an L4. One GPU each.
- 150 GB volume disk each (raw files in flight, waiting audio, shards).
- Container image: RunPod's PyTorch template, Ubuntu with CUDA 12.x and Python 3.12. setup.sh installs the rest.
- Stock of 3090s was "Low" today; A5000 pods are the fallback, at about 2× the cost.

| Plan | Pods | Wall time | Compute | Disk | Total |
|---|---|---|---|---|---|
| **Recommended:** 12 × RTX 3090 | 12 | 21–44 h (central 32 h) | $126–$263 (central $194) | 12 × 150 GB, about $8 | **about $200 ($135–$270)** |
| Faster | 24 × RTX 3090 | 11–22 h | same | about $8 | same |
| Fallback | 12 × A5000 (9 vCPU) | about 4× longer | about 2× | — | about $400 |
| Pilot first | 1 × RTX 3090, 1 h | 1 h | $0.50 | — | $0.50 |

**Download.**
- 23.1 TB over 12 pods is 1.9 TB each, about 17 MB/s per pod over 32 h.
- 30 parallel workers per pod each fetch one file at a time; one stream ran at 20–25 MB/s here.
- The S3 mirror's rate limits for sustained bulk download are not documented **(unverified)**.

**Output and storage.**
- 4,016 h × 82 MB = **about 0.33 TB** of Parquet shards (0.25 TB without the Imitator reference).
- A RunPod network volume of 400 GB costs about $28/month. A Cloudflare R2 bucket would be about $5/month at its list price of $0.015/GB **(unverified, not read today)**.
- Shards go to `SHARDS` on each pod (default `/workspace/seamless/shards`). With `UPLOAD_CMD`, each finished shard is also copied to the operator's bucket.

## 4. What the operator must do

1. **Access:** nothing to request. Seamless Interaction is public: no login, no form, and the S3 mirror serves every file. The licence is CC BY-NC 4.0, so non-commercial use with attribution.
2. **Accounts:**
   - **RunPod** (Secure Cloud), with a payment method;
   - storage for the outputs. Recommended: a RunPod network volume in the same data centre as the later training pods. Optionally a Cloudflare R2 or Backblaze B2 bucket for a durable copy, with `rclone` configured on the pods (the job's `UPLOAD_CMD` hook).
3. **Build the archive:** in a checkout, run `bash training/data/job/pack.sh`. This produces `seamless_job.tar.gz`.
4. **Pilot first:**
   - Start **one** pod of the type in §3.
   - Copy the archive and run `bash setup.sh`. It must end with `SETUP_DONE`, after its tests pass.
   - Run `POD=0 PODS=200 bash run.sh` for about an hour. Pod 0 of 200 is a 0.5 % slice.
   - Read the throughput in `run.log`, `cpu.out` and `gpu.out` (each GPU batch logs its seconds), and the report.
   - The pilot replaces this report's CPU-container estimate of the GPU stage with a measured one.
5. **Full run:**
   - Start N pods.
   - On pod k, run `POD=k PODS=N bash run.sh` (with `UPLOAD_CMD` if a bucket is used).
   - Each pod prints `ALL_DONE`. Running run.sh again resumes and retries failures.
6. **Stop the pods** when they print ALL_DONE. A stopped pod with a volume disk still bills storage.

## 5. Open questions, each with a recommended answer

1. **Which split?**
   - The official splits keep every interaction. But 479 of their 2,145 dev/test interactions share a person with train.
   - The project's splits_v3 rule is person-disjoint, but over all vendors it drops 45 % of interactions, because people meet several partners.
   - **Recommended:** train on official train (62,474 interactions); evaluate on `eval_disjoint` (1,666 person-disjoint dev/test interactions).
   - `v3_split` stays in every row, so measurements that replicate M3 or M6 on V00 can still use it.
2. **All four vendors, or V00 only (where the released Imitator reference exists)?**
   - **Recommended:** all four. Our own face features no longer depend on the reference.
   - V03 is 34 % of the data. It costs more CPU because of its 4K video (§3), but it adds many people.
3. **Train/live parity checks before training (mismatches M3, M7 and M8 in the spec).**
   - **Recommended:** the build session runs one short recorded clip of the operator through:
     - (a) the page's tracker and `face.py`;
     - (b) rustymimi and `mimi.py`;
     - (c) the MLX recogniser and `stt.py`.
   - It then reports the differences, before the core trains on these features. About an hour on the Mac; the operator's clip never leaves the Mac.
4. **Live STT words on or off (`STT=0`)?**
   - **Recommended:** on. Without them, a core that learns from released word times would expect words about 0.57 s (median) earlier than the Mac can give them.
   - The GPU stage is a small part of the cost (§3).
5. **Should the live system add SwiftF0 and the iris points?**
   - Both are stored, and neither is computed live yet (mismatch M9).
   - **Recommended:** add the iris points to the page's message: they come free from the same landmarker call.
   - Add SwiftF0 only if the chosen core uses pitch beyond the live pyworld F0.
   - Either way, these are build-session changes in engine/ and web/.
6. **What to do with interactions the QC flags:** silent audio, a face present in less than 90 % of frames, unequal A/B durations, or a released stream that does not match its video.
   - **Recommended:** keep them in the shards and filter in the loader: `min_face` already exists; filter `audio_silent` likewise.
   - The flags are measured; the thresholds are a training decision.
7. **MaAI CPC frame features (M6's z).**
   - **Recommended:** not part of this job. Add them only if the operator chooses MaAI's CPC timing model; tools/mech/m6_extract_z.py would then slot into the gpu step.
8. **Where the shards live during training.**
   - **Recommended:** a RunPod network volume (Secure Cloud) in the training pods' data centre. That is about 0.6 TB at $0.07/GB/month under 1 TB, see §3.
   - Optionally copy them to R2 or B2 for durability.
   - Pushing the derived features to a private Hugging Face dataset may be allowed under CC BY-NC (attribution, non-commercial) **(unverified)**. It is not needed.
