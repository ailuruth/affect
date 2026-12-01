# Adoption note: one restartable cloud job for Seamless features (words, VAD, pitch, face) in Parquet shards

> **Status (09:56Z): implemented by the data-preparation session in `training/data/`** (commit 4275221; report in research/data-prep/README.md, spec in research/data-prep/seamless-spec.md). Read those first. Where they differ from this note, their choice is the measured one:
> - MediaPipe **0.10.35** (the live version) rather than 1.2.3;
> - a per-video face search (`face.locate`) and a live-like 640×480 crop, rather than Seamless's keypoints;
> - all four vendors, not V00 only;
> - RunPod pods rather than SkyPilot.
>
> This note remains as the rationale and the record of the container checks.

Area A recommendations A4–A6 of README.md, together with A1's face pass (adopt-mediapipe-seamless.md). Written 2026-12-01 (09:50Z) from this session's container checks (checks.md: "A prototype of the adopted extraction job", the SwiftF0/Silero entry, the Kyutai entry). Under D177 the engine as built is stopped. This job serves whatever the next engine and the timing model need; it is not urgent for the current face work. Effort figures are estimates and say so.

## The job, per manifest shard

```
for each file id in the shard (paired participants together):
  fetch (requests + urllib3 Retry, connect/read timeouts, write .part then rename):
    video/{fid}.mp4, boxes_and_keypoints/keypoints/{fid}.npy, audio/{fid}.wav,
    metadata/transcript/{fid}.jsonl, metadata/vad/{fid}.jsonl
  face:  keypoint crop → MediaPipe (pinned .task) → face_map.p0 / euler_deg; hand-keypoint occlusion flag
  audio: SwiftF0 F0 + confidence at 30 Hz; the released VAD and WhisperX words kept as released;
         optional GPU pass: Kyutai STT (the live checkpoint) for word-arrival times
  delete the raw media
write shard.parquet (zstd) via .part → rename; then shard.done.json the same way; skip shards whose done.json exists
```

## Measured in the container (two files, one CPU process)

| Item | Result |
|---|---|
| Speed, downloads included | 254 s of video in 140 s: 1.8× real time per process |
| Face present / occluded | 99.5–100 % / 0–0.1 % |
| Output size | ~18 MB per participant-hour (~72 GB for 4,000 h), most of it `arkit52` and `p0` |
| Restart | a second run skipped the finished shard |
| Read-back on any machine | 0.06 s per shard with pyarrow |

**Not measured here:** Kyutai STT batched on a GPU (stated by its source as up to 400 real-time streams on an H100; live-stack.md), and video decode on Seamless's full 1080p set at scale.

## What changes in the repository

| Where | Change |
|---|---|
| `training/` (new, e.g. `training/features/`) | `setup.sh`: pinned `mediapipe`, `av`, `pyarrow`, `requests`, `swift-f0`, `soundfile`, `scipy`, plus `apt-get install libegl1 libgles2 libgl1`. `extract.py`: the loop above, importing `engine.boundary.face_map` from the repository. `run.sh`: shards in parallel, one process per core, a log, ALL_DONE. |
| `training/prepare_manifest.py` | Shard the train ids, keeping both participants of an interaction in one shard. Add the `video`, `boxes_and_keypoints/keypoints` and `audio` URLs. Record the dataset version (v1 or v4) of any released features kept for comparison. |
| `engine/dyads/loader.py` | On the Mac, a reader for the Parquet shards next to the `.npz` path. `reduce.py`'s block mean applies unchanged to `p0`. |
| models.lock | Nothing new for the CPU pass: the `.task` is already pinned. The optional Kyutai pass uses the pinned `kyutai/stt-1b-en_fr-mlx` weights' PyTorch sibling (`kyutai/stt-1b-en_fr`, `model.safetensors` 8f6e244d…, a different file), so pin it separately. |

## Choices made, and the alternatives skipped (training-data.md part 3)

- **Orchestration:** a plain script per shard. Optionally wrap it in SkyPilot managed jobs or Modal for spot recovery; their restart re-runs the script, and `done.json` makes that safe. Skipped: Ray Data, NeMo Curator, datatrove, Dask.
- **Storage:** Parquet + zstd, one file per shard, fixed-size float16 lists. Skipped for feature tables: WebDataset (kept only for raw media), MDS, LitData, Lance, Zarr.
- **Decode:** PyAV on CPU. torchcodec/NVDEC only if a GPU pass is added. decord is dormant.
- **Downloads:** explicit timeouts and retries. D174 records the M6 run hanging for hours on `urlretrieve`, which has no timeout.

## Risks

- **Principle 7 holds:** the job runs only on public Seamless data. The operator's own recordings are processed on the Mac by the same `extract.py`, and nothing is uploaded.
- **Size of the full run.** Downloads are ~0.5–0.8 GB per participant-hour of video (six files measured), so a few TB for the train side, fetched and deleted shard by shard. CPU time is ~0.55 process-hours per participant-hour at the measured rate. Plan the run's cost from a pilot, not from this arithmetic.
- **Licences:** Seamless and everything derived from it are CC BY-NC. MediaPipe, pyarrow, requests and swift-f0 are permissive. Kyutai STT weights are CC-BY-4.0.

## Effort (estimate)

- About 2–3 days for `extract.py`, setup, the manifest change and a 50-file pilot.
- About 1 day for the Mac-side reader.
- Plus the operator's rental time.
