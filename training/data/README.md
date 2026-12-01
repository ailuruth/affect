# Seamless features for training the core: the cloud job

One archive up, one command per pod, Parquet shards out. It computes, for both people of every Seamless Interaction
conversation, the features the live system computes on the Mac (research/data-prep/seamless-spec.md): the face (MediaPipe,
the live model file), head and gaze, the live voice features, SwiftF0 pitch, the live recogniser's Mimi codes and
words, utterance embeddings, the released words and VAD, turn structure in the loader, and per-session metadata.
**Nothing here uploads anything, and nothing starts paid work:** accounts, logins, payment and starting the pods are
the operator's. No data, recordings, features or weights are in git.

## Files

| File | What |
|---|---|
| `common.py` | stream names, pinned model hashes, the A13 denylist (checked on every URL), the split rules |
| `fetch.py` | downloads that cannot hang: per-read timeout, per-file deadline, Range resume, size check, retries; 403/404 → "missing" |
| `index.py` | the work list: 64,619 interactions with both people, metadata, official / v3 / eval-disjoint splits |
| `face.py` | MediaPipe FaceLandmarker 0.10.35 (live model file, CPU, VIDEO mode): 52 ARKit blendshapes, 4×4 head transform, iris and eye-corner points, per video frame with its own timestamp |
| `voice.py` | engine/boundary/voice.frames unchanged (the live voice features, 100 Hz) and SwiftF0 |
| `stt.py` | Kyutai stt-1b-en_fr in one streaming pass: the live Mimi codes and the live words with their emission frames |
| `mimi.py` | Mimi alone (`--no-stt`), and `dequantize` codes → 512-d embedding |
| `text.py` | all-MiniLM-L6-v2 on released transcript segments, after the live normaliser |
| `words.py` | VAD and transcript parsing with the D154 guards; speech = VAD ∪ words; turns, gaps, pauses, overlaps, backchannel candidates |
| `qc.py` | per-interaction checks written into every sample: durations, face presence, A/V lag, A/B clock lag, VAD agreement, agreement with the released Imitator stream |
| `extract.py` | the job: `cpu` (fetch + face + voice + words, one killable subprocess per interaction with a 3-h limit), `gpu` (STT/Mimi + text, batched), `pack` (Parquet shards) |
| `shards.py` | Parquet + zstd shard writer and the streaming reader |
| `loader.py` | `Windows`: aligned windows of both people at 100 ms (and native streams), for training |
| `report.py` | hours, bytes per hour, QC and feature ranges over finished shards |
| `job/` | `setup.sh`, `run.sh`, `requirements.txt`, `pack.sh` |
| `tests/` | the code paths on synthetic inputs (run by setup.sh) |

## Run

1. Anywhere with the repository: `bash training/data/job/pack.sh` → `seamless_job.tar.gz` (scripts plus the engine
   files the live features are computed with; about 0.1 MB).
2. On each pod (see "Machines" for which), with the archive copied to `/workspace`:
   ```bash
   cd /workspace && tar -xzf seamless_job.tar.gz && cd seamless_job
   bash setup.sh                       # ~5 min; ends with SETUP_DONE (runs the tests)
   POD=0 PODS=10 bash run.sh           # pod k of n takes interactions k, k+n, k+2n, ...
   ```
   Optional: `UPLOAD_CMD='rclone copy {} r2:<bucket>/seamless-v1/{name}'` uploads each finished shard as it is made
   (the operator's own storage and credentials); `SPLITS=train` or `STT=0` as in run.sh's header.
3. `run.sh` writes `run.log`, keeps going after any failure, and prints **ALL_DONE** at the end with a report
   (`/workspace/seamless/report.json`). Running it again resumes: finished interactions and shards are skipped,
   failed ones retried.
4. Outputs: `$SHARDS/shard-pXX-NNNNNN/` (default `/workspace/seamless/shards`; Parquet tables + `done.json`) and `catalog-pXX.jsonl`.
   Train straight from them (loader.py reads local paths or http(s) prefixes), or copy them to the storage the
   training pods mount.

## Machines, time and cost

The measurements behind these numbers are in research/data-prep/README.md §3.

- **The job is CPU-bound.** MediaPipe runs on CPU, as live; 4K decoding of V03 video is the largest single cost.
  - Use **RTX 3090 pods on RunPod Secure Cloud**: $0.50/h, ≥ 32 vCPU, 125 GB RAM, one GPU for the STT and Mimi pass.
  - Fallback: RTX A5000 pods ($0.27/h, 9 vCPU), at about 2× the cost.
- **Recommended:** 12 pods, each with a 150 GB volume disk.
  - About **32 h** wall time (21–44 h).
  - About **$200** in all ($135–$270): 7,600–15,800 vCPU-hours of work, plus about $8 of disk.
  - 24 pods halve the time at the same cost.
- **Input:** 23.1 TB downloaded from the public S3 mirror (no credentials).
- **Output:** about **0.33 TB** of Parquet shards, about 82 MB per dyad-hour.
- **Pilot first:** one pod, `POD=0 PODS=200`, for an hour ($0.50). It measures the GPU stage, which this session could only run on CPU.

## What runs where, and what it never does

- **Fetched:** only the allow-listed public streams (common.py).
  - Video and audio are deleted as soon as their features exist.
  - The streams named in `common.DENY` (the A13 denylist) are refused by name on every URL.
- **Not fetched:** body and keypoint streams.
- **Pickled arrays:** never loaded (`allow_pickle=False` everywhere).
- **The operator's recordings:** never touched by this job. The same face and voice code can run on the Mac for his own clips (the parity check in research/data-prep/README.md, open question 3).
