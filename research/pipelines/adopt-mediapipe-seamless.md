# Adoption note: re-extract Seamless faces with MediaPipe FaceLandmarker, in the live channel space

> **Status (09:56Z): implemented by the data-preparation session in `training/data/`** (commit 4275221; report in research/data-prep/README.md, spec in research/data-prep/seamless-spec.md). Read those first. Where they differ from this note, their choice is the measured one:
> - MediaPipe **0.10.35** (the live version) rather than 1.2.3;
> - a per-video face search (`face.locate`) and a live-like 640×480 crop, rather than Seamless's keypoints;
> - all four vendors, not V00 only;
> - RunPod pods rather than SkyPilot.
>
> This note remains as the rationale and the record of the container checks.

Recommendation A1 of README.md. Written 2026-12-01 (09:08Z) from the container checks in checks.md: "MediaPipe FaceLandmarker 1.2.3 in Python" and "MediaPipe FaceLandmarker on a real Seamless video". Effort figures are this session's estimates and say so. Everything measured comes from **one Seamless file and one person**.

## What it replaces, and why

**Today:**
- `engine/dyads/loader.py` fetches Seamless's released `movement/FAUValue` (17 of 24 columns mapped), `movement/alignment_head_rotation` and `movement/gaze_encodings`.
- `engine/dyads/reduce.py` reduces them to `u10`/`hi30`.
- Live, the operator's face enters through MediaPipe and `engine/boundary/face_map.p0`.

So the engine learns from Meta's unreleased extractors and lives on MediaPipe.

**With this note:**
- One extractor, the pinned `face_landmarker.task`, produces the same `p0` channel vector for Seamless partners, for the operator and for the agent's own rendered face (P3).

**What the check adds to the case:**
- `p0` accepts the Python output unchanged.
- On the one file, MediaPipe tracked the face on 99.3 % of frames, while Seamless's `is_valid` keeps 34.1 % (v4: 25 %), in whole 2 s blocks. In 10 of 11 sampled "invalid" frames the face was clear. If that holds across files, re-extraction gives roughly three times the usable face data.

**What it does not replace:**
- Seamless's transcripts and VAD (WhisperX and Silero, kept as released).
- Its audio.
- `alignment_head_rotation`, which the check showed is MediaPipe-compatible already: [pitch, yaw, roll] in radians, same signs, r 0.90–0.99. Keep it as a cross-check.

## What changes in the repository

| Where | Change |
|---|---|
| `training/face_mp/` (new) | `setup.sh`, which installs `mediapipe==1.2.3`, `av` and `pyarrow`, plus `apt-get install libegl1 libgles2 libgl1`. `extract.py`, one manifest shard per run: fetch `video/{fid}.mp4` and `boxes_and_keypoints/keypoints/{fid}.npy`, crop, landmark, `p0`, write one Parquet file, rename on completion, skip if `done.json` exists. Delete the mp4 at once. |
| `training/prepare_manifest.py` | Add the `video` and `boxes_and_keypoints/keypoints` URLs. Keep the A13 denylist. Record the dataset version used (v1/v4) for the comparison columns. |
| `engine/dyads/reduce.py` | A second input: the per-frame `p0` vector and a face-present flag, reduced to 10 Hz with the same block mean, next to (not instead of) the FAU path until the two are compared. |
| `engine/dyads/loader.py` | Nothing, unless the operator wants the job to run on the Mac for a subset (the same script runs there). |
| `engine/config/models.lock` | Nothing new: the job uses the file already pinned (SHA-256 `64184e22…c9ff`). The job checks the hash before running. |
| Operator's own recordings | Not needed. Live features already come from the same model in the browser. If a recording is re-processed offline, the same `extract.py` runs on the Mac, and nothing leaves it (Principle 7). |

## Steps

1. **Crop from Seamless's keypoints.** Take a square box of 2.5× the extent of `keypoints[t, 23:91, :2]`, using points with confidence > 0.3, smoothed with an exponential factor of 0.8 across frames. Without the crop, the full-body 1080×1920 frames gave 0 % detection.
2. **Run FaceLandmarker.** Use VIDEO mode at 30 fps timestamps on the crop. Keep the 52 scores reordered to `ARKIT_52`, the 4×4 matrix, and the 478 landmarks only if gaze from iris points is wanted.
3. **Add an occlusion flag.** MediaPipe returns a face even with a hand over the mouth (frame 3500 in the check).
   - **Rule:** flag a frame when ≥ 3 confident hand keypoints from the same array (COCO-WholeBody points 91–132, confidence > 0.3) fall inside the face-point box.
   - **Checked on P0799 (checks.md):** it flagged 1 % of frames in three runs, and 5 of 6 viewed flags were a hand over the mouth or chin. v4's `is_occluded` flagged none of them.
   - Recall over other occluders is unknown.
4. **Map to the live channels.** Run `face_map.p0` and `euler_deg` per frame. Write Parquet + zstd per shard with:
   - `file_id`, `frame`, `present`, `occluded`;
   - `arkit52` (float16 × 52), `p0` (float16 × 33, of which 23 are filled: the face and head-gaze channels, gaze from eyeLook);
   - `pitch_yaw_roll`;
   - `model_sha`.
5. **Validate on a pilot of ~50 files before the full run:**
   - detection rate;
   - agreement with `alignment_head_rotation`;
   - the share of Seamless-invalid frames that show a usable face (by eye on a sample);
   - FAU ↔ blendshape correlations across people. In the check, CheekRaiser, LipPuckerer and LipCornerDepressor did not correlate (r ≈ 0); that may be this person.
6. **Run the train side of splits_v3,** then let `reduce.py` consume it, and compare the engine's existing calibrations on the two inputs.

## Cost, from the check (arithmetic, not a measurement of the job)

- **Throughput:** one x86 CPU process managed 3.0× real time (decode 2.5 ms + landmarker 8.4 ms per frame).
  - At that rate, 1,000 participant-hours take about 330 process-hours, about 10 h on a 32-core machine.
  - The full ~4,000 h takes about 1,330 process-hours.
  - No GPU is needed. MediaPipe's Python GPU path is Ubuntu-only anyway.
- **Download:** about 0.8 GB per participant-hour of video (39 MB for 176 s), so about 0.8 TB per 1,000 participant-hours, fetched and deleted shard by shard.
- **Output:** 30 fps × ~90 float16 ≈ 19 MB per participant-hour before compression.
- **Effort (estimate):**
  - about 2 days for `extract.py` and setup, with the pilot;
  - about 1 day for the `reduce.py` second input and the comparison;
  - plus the operator's machine time.

## Risks

- **One file.** The 0 % → 99.3 % detection, the 3× usable frames and the correlations all come from one standing participant. Seamless also has seated "naturalistic" sessions, which this file is not. The pilot (step 5) is what decides.
- **Domain shift remains.** Seamless's camera and framing (a ~190 px face in a portrait 1080p frame) differ from the operator's webcam (a large face). MediaPipe's blendshape gain may differ with face size. Calibrating per person by median and spread, as the engine already does, absorbs part of it.
- **Occlusion and quality.** There is no confidence per blendshape, and no occlusion flag. Step 3 is needed.
- **Licences.**
  - MediaPipe and the model are Apache-2.0.
  - Seamless is CC BY-NC, so derived features stay non-commercial.
  - Seamless's keypoints come from an unreleased glue around public detectors. Using them as crop boxes is allowed under the same CC BY-NC terms.
- **Principle 1.** Nothing here is an emotion classifier. Py-Feat's emotion heads and Seamless's `emotion_*` fields stay excluded (A13).
- **Version mixing.** If v4 is adopted for the comparison columns, record it. v1 and v4 differ in every movement feature (checks.md).

## Sources

- checks.md, the two MediaPipe entries (this session's runs).
- `engine/boundary/face_map.py`, `engine/dyads/loader.py`, `engine/dyads/reduce.py` (read-only).
- Seamless Interaction README (github.com/facebookresearch/seamless_interaction): file layout and the v4 news.
- PyPI mediapipe 1.2.3 (Apache-2.0, 2026-11-11).
