# Seamless Interaction: the data spec for training the core

Written 2026-12-01 by the data-preparation session. Code: training/data/. Report and verification: research/data-prep/README.md.

**Purpose.** Make training on the full Seamless Interaction dataset start-ready, whichever core design the operator picks. Every candidate core needs both people's face, voice, words and timing, on the live clock, computed so that what the core sees in training is what it sees on the Mac.

**Marking.**
- Facts from a source name the source.
- Facts measured here say "measured" and give the files.
- Anything neither read nor measured is marked **(unverified)**.

**Adopted from research/pipelines/training-data.md** (the parallel survey of released pipelines; the user asked that proven tools be preferred):
- MediaPipe FaceLandmarker offline, with the live `.task` file;
- Kyutai STT on GPU over the same audio, to record when words arrive live;
- SwiftF0 for pitch, beside the live pyworld features;
- Parquet + zstd feature shards (not tar members);
- the plain idempotent per-unit job (temp file → rename, skip if done);
- Seamless's own VAD and transcripts kept as released;
- no FLAME regressor at scale.

**Not adopted, with reasons:**
- Py-Feat Detectorv2 (its AU, emotion and valence heads are not computed live, and two are classifier outputs barred by Principle 1);
- UniLS-Talk FLAME tracks (their tracker is unreleased, so the Mac cannot produce the same parameters);
- SkyPilot (plain RunPod pods suffice for a one-off job).

## 1. What the dataset ships

Sources:
- the GitHub README and `src/seamless_interaction/{constants,fs}.py` (github.com/facebookresearch/seamless_interaction, main);
- the Hugging Face dataset card and file tree (facebook/seamless-interaction, sha ba9e212, lastModified 2025-07-14, `gated: false`);
- the four metadata CSVs;
- research/seamless-interaction.md (2026-11-25 entry);
- research/pipelines/training-data.md, part 1, for extractor provenance from the paper (arXiv 2506.22554);
- files fetched here, under "measured".

### 1.1 Units, IDs and splits

| Item | What | Source |
|---|---|---|
| File | one participant in one interaction: `V<vendor>_S<session>_I<prompt hash>_P<participant>` | README |
| Interaction | the two files sharing `V_S_I` | README; 64,619 of 64,751 interactions have both (counted from filelist.csv) |
| Files | 129,370 | filelist.csv |
| Labels | `naturalistic` ("prompted conversations that can be carried out by normal people"); `improvised` ("predefined scenarios … with at least one professional actor") | README |
| Official splits, interactions with both people | naturalistic train 45,239, dev 748, test 823; improvised train 17,235, dev 342, test 232 | counted (training/data/index.py) |
| Vendors (collection sites) | V00 21,400 interactions, V01 6,007, V02 15,086, V03 22,126 | counted |
| Person-disjointness of the official splits | 479 of the 2,145 dev/test interactions include a person (vendor-scoped numeric id) who also appears in train | counted |
| Project split rule (splits_v3: person hash 70/15/15, interaction kept only if both people fall on one side) | over all vendors: train 32,581, val 1,378, test 1,528; **29,132 interactions (45 %) straddle and would be dropped** | counted |

### 1.2 Per file (one participant in one interaction)

| Stream | Format and rate | Provenance | Availability | Used here |
|---|---|---|---|---|
| `video/*.mp4` | H.264. Measured on V00: 1080 × 1920 **portrait**, 30 fps (README: "30/29.97 FPS, 1080p") | camera per participant | all files (HEAD 200 on 400/400 sampled) | **yes**: face, head and gaze |
| `audio/*.wav` | measured: 48 kHz, **mono, 32-bit float** (README says 16-bit; wrong for the files read) | "speaker-bleed denoised" with Meta's in-house Beryl canceller (paper via survey) | all | **yes**: voice features, Mimi, live STT |
| `metadata/transcript/*.jsonl` | segments `{start, end, transcript, words: [{word, start, end, score}]}`, seconds from the interaction start | WhisperX on Beryl-processed audio (paper §3.4 via survey) | all; empty in 0–14 % of files by vendor and label (measured on 560 files: V01 naturalistic 9/80, V01 improvised 5/80, others 0–2/80) | **yes**, as released |
| `metadata/vad/*.jsonl` | `{start, end}` segments (README says 100 Hz; the release is segments) | Silero VAD (paper §3.4 via survey) | all | **yes**, as timing numbers only (D154) |
| `movement/*` (Imitator v1) | 30 Hz `.npy`: FAUValue [T,24], is_valid, alignment_head_rotation [T,3], gaze_encodings [T,2], head_encodings, expression [T,128], frame_latent, hypernet_features, FAUToken, **emotion_\*** | Meta internal models, unreleased | V00 only (`has_imitator_movement`) | reference only: FAUValue, is_valid, head rotation, gaze encodings |
| `movement_v4/*` | the same plus `is_occluded`, `pred_vertices` | Imitator v4, December 2025 | V00 and most V02 (HEAD-probed); not V01, V03 | reference only, as above. `is_occluded` and `pred_vertices` are not fetched: both were found to be pickled object arrays (research/seamless-interaction.md; the survey) |
| `smplh/*` | SMPL-H body, 30 Hz | HMR 2.0 + ViTPose + HaMeR (paper via survey) | partial | no: the live system sees no body |
| `boxes_and_keypoints/*` | box, 133 keypoints (COCO-WholeBody layout) | detector **(unverified)** | partial | no |
| `annotations/{1P,3P}-{IS,R,V}` | short free-text internal-state annotations | human | 491 files (1P) and 1,663 (3P) | no: text labels of states (Principle 1). Listed for evaluation only |

**Never requested or opened (A13 denylist, training/data/common.py):** `emotion_scores`, `emotion_valence`, `emotion_arousal`, `EmotionValenceToken`, `EmotionArousalToken`, `is_occluded`.

### 1.3 Per interaction and session (metadata CSVs)

| File | Fields |
|---|---|
| `interactions.csv` | prompt_hash; the two participants' prompt texts; `ipc_a`, `ipc_b` (interpersonal-circumplex codes of the prompt); interaction_type |
| `relationships.csv` | per session: `familiar` / `stranger`, and detail (friends, coworkers, family, romantic partner, …) |
| `participants.csv` | BFI-2 raw scores per person (many "Undisclosed") |

- No dates and no interaction order within a session.
- "Meta time" between prompts is unreleased.
- About 10 % of interactions have time-stamping errors at segment boundaries (README, Known limitations).

### 1.4 Size, licence, access

- **Size.** Hugging Face tree: 25.6 TB (computed from the API's file sizes; README: "~27TB"). The WebDataset tars bundle the mp4, wav, npz and json of each file.
- **Measured** from a random sample of 400 interactions (HEAD requests on the per-file S3 URLs; durations from WAV sizes at 192,000 B/s):

| Vendor, label | Interactions | Mean duration (s) | Video bitrate (MB/s) |
|---|---|---|---|
| V00 improvised | 12,605 | 282 | 0.18 |
| V00 naturalistic | 8,795 | 198 | 0.18 |
| V01 improvised | 3,114 | 229 | 0.26 |
| V01 naturalistic | 2,893 | 160 | 0.64 |
| V02 naturalistic | 15,086 | 183 | 0.34 |
| V03 improvised | 2,090 | 233 | 1.34 |
| V03 naturalistic | 20,036 | 237 | 1.20 |
| **All** | **64,619** | — | — |

- **Video resolution** (ffprobe on 8 random files per vendor and label): V00 and V02 1080×1920 at 30 fps (all 32); V03 2160×3840 at 29.97 fps (all 16); V01 mixed, 13 of 16 at 1080×1920 (30, 29.97 or 29.98 fps) and 3 at 2160×2160. Decoding cost scales with pixels, so V03 dominates the CPU cost (research/data-prep/README.md §3).
- **Totals:**
  - about **4,016 dyad-hours** (8,032 participant-stream hours; the README's "4,000+ hours" counts interactions);
  - video 17.5 TB and audio 5.6 TB to download.
- **Licence:** CC BY-NC 4.0 for data and code (LICENSE on GitHub and HF). Non-commercial use, with attribution.
- **Access:** public. There is no gating, login or form (HF `gated: false`; the S3 mirror `https://dl.fbaipublicfiles.com/seamless_interaction/...` served every file sampled here without credentials).

## 2. Features: what every candidate core needs

**Clock.**
- One clock per interaction: seconds from the start of its files. The two participants' files share it (verified in §3).
- The live system's clock is **100-ms frames**. The loader puts everything on it.
- Native rates are kept in the shards wherever finer timing matters: video 30 Hz, voice 100 Hz, pitch 62.5 Hz, Mimi 12.5 Hz, and word times in seconds.

**Both participants get every feature** (slot A = the lower file id, B = the other, as M6 did). At inference the user is a participant and the agent is the other: the agent's own channels are known exactly (its rendered ARKit weights, its Kokoro audio and its words).

| Feature | Native rate → 100-ms frame | How computed | Model, version, licence | Live (on the Mac) | Cost per participant-hour (measured) |
|---|---|---|---|---|---|
| **Face: 52 ARKit blendshapes** | video frame (30 Hz) → mean over present frames | MediaPipe FaceLandmarker, VIDEO mode, CPU delegate, one face, default confidences. The face is located once per video, then every frame is cropped to a 4:3 window 4.5 face-widths wide and scaled to 640×480, the live capture size (face.py `locate`). Without the crop, V03's 4K full-body videos gave no face in any frame (measured) | `face_landmarker.task` sha256 64184e22… (identical to models.lock); mediapipe 0.10.35 (= the page's tasks-vision 0.10.35); Apache-2.0 | same model file and release, in the browser (web/worker_track.js) | see §8 |
| **Face channels (18 face + 5 head-gaze)** | → 100 ms | engine/boundary/face_map.p0, vectorised in the loader and tested equal | — | same function | loader |
| **Head pose** | 30 Hz | Euler angles from MediaPipe's 4×4 facial transform (face_map.euler_deg), plus translation | as above | same | (in face) |
| **Gaze** | 30 Hz | eyeLook blendshapes → VG, HG (as live), plus 10 iris and 4 eye-corner landmarks | as above | blendshapes yes; **iris points not sent by the page yet** | (in face) |
| **FLAME parameters** | 30 Hz or 100 ms | the linear ARKit→UIKA-FLAME map that drives her face (tools/face/arkit_to_flame.py; loader.flame_from_arkit) | the map is derived from FLAME 2023 (academic licence) and stays outside git | identical | free |
| **Voice: VAD, F0, energy, voice quality** | 100 Hz | engine/boundary/voice.frames, called unchanged on 16-kHz audio: pyworld dio+stonemask F0 (semitones re 100 Hz), RMS energy dB, energy VAD over the person's own floor, BU, r (4–6 Hz modulation depth), q (unvoiced noise tilt), BRE, a_on | pyworld 0.3.5 (MIT) | same function | see §8 |
| **Pitch (SwiftF0)** | 16 ms | SwiftF0 pitch, confidence and loudness | swift-f0 0.3.0 (MIT) | **not run live yet** | see §8 |
| **Released VAD** | segments | as released (Silero) | — | **no** (live VAD is the energy VAD) | free |
| **Learned audio embedding** | 80 ms (12.5 Hz) → last complete code frame at the frame's end | Mimi codes, 32 codebooks, in streaming mode, 80-ms steps (codebook 0 semantic; the 512-d embedding = `mimi.dequantize`) | Kyutai Mimi from stt-1b-en_fr, sha256 09b782f0… (identical to models.lock); CC BY 4.0 | the live recogniser's encoder computes exactly these codes | GPU, with STT |
| **Words (released)** | word start/end | WhisperX timings as released | — | **no** | free |
| **Words (as live)** | 80-ms emission frames | Kyutai stt-1b-en_fr, greedy (temp 0), pieces 0 and 3 dropped, words joined as engine/boundary/asr/kyutai.join_words; a word is known at 0.08 (i+1) s | moshi 0.2.13 PyTorch, CC BY 4.0 | same model and rule (MLX) | see §8 |
| **Utterance embedding** | per released segment, available from its end | all-MiniLM-L6-v2 on the segment, after the live normaliser | sentence-transformers 5.7.0, Apache-2.0 | same model (the live 64-d PCA is fitted later, in fold) | GPU, small |
| **Speech, turns, overlap** | 100 ms | speech = VAD ∪ timed words (D154, as M6); per frame who speaks, floor holder, pause / gap / edge silence, backchannel candidates (< 1 s inside the other's floor, floor kept) | training/data/words.py | live has the agent's speech exactly and his live VAD; the released-VAD part is not available live | loader |
| **Released Imitator reference** | 30 Hz | FAUValue, is_valid, head rotation, gaze encodings, as released, v1 and v4 | Meta, unreleased | **no**: cross-check only, not an input | download only |
| **Per-session metadata** | per interaction | label, official and v3 split, vendor, session, prompt hash and texts, IPC codes, relationship and detail, BFI-2 per person, annotation flags, per-sample QC and versions | index.py, qc.py | relationship is known live (it is the operator) | free |

**Not computed, and why:**
- **The emotion streams:** A13 and Principle 1.
- **An image-based FLAME tracker** (SMIRK, EMOCA and others): the Mac does not run one, so its parameters would be a training-only input. The ARKit→FLAME map covers the avatar's rig.
- **Py-Feat AUs:** not live, and their emotion heads are barred.
- **MaAI CPC frame features (M6's z):** they depend on the timing model the operator chooses (research/build/timing-model.md). If he picks MaAI's CPC model, tools/mech/m6_extract_z.py is the extractor and fits the gpu step unchanged. If a Mimi-based timing model is chosen, the stored Mimi codes already are its input.

## 3. Alignment

**Within a participant.**
- Each video frame keeps its own presentation timestamp from the container, not an assumed rate.
- qc.py records audio and video durations, frame gaps, and `own_speech_jaw_contrast`. The contrast is a weak check that the face belongs to the voice: on the test files it ranged −0.06 to 0.30.

**Between participants.**
- Audio and video durations are compared. They were identical in all test interactions.

**Against the released reference.**
- The lag and r that best align released FAUValue JawDrop with our jawOpen.
- On the test files: −1 frame, r 0.66–0.90; one mismatched release.

**Not measured.**
- A lip-sync offset and an A/B clock offset.
- The energy-based versions of both were tried and dropped (research/data-prep/README.md §2). A SyncNet-style check is not built.

Every shard carries the per-interaction values (meta.json → qc), so a training run can filter on them.

## 4. Training–inference mismatches (flagged)

| # | Mismatch | Size or status | What to do |
|---|---|---|---|
| M1 | **Camera and framing.** Seamless records portrait video: upper body at 1080×1920 (V00, V02), the whole body at 2160×3840 (V03). The Mac uses a 640×480 webcam at arm's length | reduced by the live-like crop. Measured on one V00 participant, uncropped (480 px) → cropped: median eyeBlink 0.62 → 0.22, head z −131 → −44 (cm, MediaPipe units). The apparent field of view still differs, so head angles carry a perspective offset | calibrate per person (median and spread), as the engine already does (engine/dyads/calibrate.py); never feed raw scales across sources |
| M2 | **Gaze geometry.** Seamless partners sit face to face, with cameras not at the partner's eyes; the user looks at a screen below the webcam | measured over the 10 test files: eyeLookDown median 0.40 | per-person calibration of VG and HG; treat absolute gaze as not transferable |
| M3 | **MediaPipe build.** Python 0.10.35 on Linux x86 vs tasks-vision 0.10.35 WASM in the browser (same model file and release) | measured between Python 0.10.35 and 1.2.3: mean abs blendshape difference 0.0005 (max 0.15). WASM vs Python not measured | parity check on the Mac: run one recorded clip through both (open question 3) |
| M4 | **Audio path.** Seamless: per-participant microphone, Beryl echo suppression, 48 kHz float. Mac: built-in mic after the browser's echo canceller, 16 kHz | energy levels and the floor differ. Seamless audio is bleed-suppressed (README); residual bleed was not measurable with an envelope correlation | the energy VAD adapts to each person's floor; calibrate energy per person |
| M5 | **VAD.** Released VAD is Silero; live VAD is the energy VAD | measured agreement per file (README §2) | train on VAD ∪ words (D154) as the speech target if it must match the past measurements; feed the live energy VAD as an input |
| M6 | **Words.** Released words are offline WhisperX, timed at their start; live words come from Kyutai STT later | measured over 2,019 matched words in the 5 test interactions: Kyutai emits a word 0.57 s (median; p10 0.46, p90 0.75) after the WhisperX end time. Word counts agree within about 10 % | as inputs, use the stt words (emission times); use released words only as targets or for evaluation |
| M7 | **Mimi runtime.** Live: rustymimi (Rust, CPU), streaming 80-ms steps. Here: moshi PyTorch, streaming 80-ms steps | measured: PyTorch 80-ms streaming is deterministic. Larger steps diverge after 10 s (frame ~125, when the transformer context fills). PyTorch vs rustymimi not measured | parity check on the Mac (open question 3) |
| M8 | **STT runtime.** Live: MLX bf16 (4-bit or 8-bit if quantised). Here: PyTorch bf16 on GPU | greedy decoding, so differences come only from numerics (not measured) | the same parity check |
| M9 | **SwiftF0 and iris points** are stored but not computed live yet | — | the live system must add them before a core uses them (a change in engine/ and web/; not this session's) |
| M10 | **The agent's side.** In training both sides are humans. Live, the "other" is the agent: a noiseless rendered face, TTS audio, and words known before they are spoken | by construction | the core's design decides how to use the agent's privileged knowledge; the loader offers the human-observed form for both sides |
| M11 | **Broken or mistimed interactions.** About 10 % of interactions have boundary errors (README). Some files have no speech: measured, V01_S0172_I00001223 is silent noise in both files, with empty transcripts and one released VAD segment covering the whole file. Some released Imitator streams do not match their video: measured, V00_S0080_I00000135_P0116 (r = −0.30 with our jawOpen at every lag; our own face for that file has the clearest speech contrast of the ten) | per-sample QC: `audio_silent`, `face_present`, `ref_*_jaw_r` | filter in the loader |
| M12 | **Frame rate.** V00 is 30.000 fps measured; other vendors are possibly 29.97 | timestamps are kept per frame, so this does not matter | — |

## 5. Storage format

**Parquet with zstd**, one directory per shard of about 100–200 interactions. The tables are listed in training/data/shards.py:
- meta: one row per interaction, with full metadata and QC as JSON;
- face, voice, swift and mimi: one row per native frame per participant;
- segments, words (released and stt), vad, text and ref.
- Each shard ends with a `done.json`; `catalog-<pod tag>.jsonl` lists each pod's shards.

**Reading.**
- Shards are readable with pyarrow, polars, DuckDB or HF `datasets`.
- training/data/loader.py streams shards from local paths or any http(s) prefix (presigned S3/R2 URLs, or an HF dataset repository). Each table file is fetched with the timeout-guarded downloader, read and discarded.

**Why Parquet.** Feature rows are small and numeric, so a columnar table fits better than tar members, per the survey. It is directly queryable on the Mac for analysis.

## 6. The loader

`training/data/loader.py` `Windows(sources, window_s, hop_s, split=(field, values), labels, native)` yields windows of both participants:
- per participant: face_bs, face_present, face_ch, head_deg, head_xyz, voice (9 columns), mimi codes, speech, vad, word_onsets, stt_word_emits, text_last;
- per pair: who, floor, silence_kind and backchannel candidates;
- metadata;
- with `native=True`, the raw streams inside the window.

Causality:
- Mimi codes, text embeddings and stt words enter a frame only once complete by its end.
- Face and voice are means over the frame.
- A core that needs strict causality at sub-frame timing uses the native streams.

Shards are shuffled per epoch and split across torch DataLoader workers.

## 7. Splits

Recommended: **the official splits, with dev/test restricted to interactions whose people never appear in official train** (`eval_disjoint`):
- train 62,474 interactions;
- dev and test 1,666 person-disjoint interactions;
- the 479 overlapping ones are left out of evaluation.

The project's splits_v3 rule stays available as `v3_split` in every row. It is identical to research/harness/splits_v3.json for V00. Over all vendors it drops 45 % of interactions, which is why it is not the default (open question 1).

## 8. Size and cost

Measured per participant-hour and extrapolated to the full set: see research/data-prep/README.md §3. That section holds the measured numbers this spec relies on, so they are written in one place.

## 9. What was reused from the project's earlier reading of Seamless, and what changed

Sources read:
- the M3 and M6 extraction: engine/dyads/{loader, transfer, reduce, calibrate, fetch_vad}.py, tools/mech/m6_*.py, research/harness/{splits_v3, fetch}.py, training/prepare_manifest.py;
- the measurement M6 (research/mechanism/measurements/state-uptake.md, to-test/state-uptake.md);
- D154 and D168;
- research/seamless-interaction.md and seamless-interaction-limitations.md.

**Reused as it was:**
- The A13 denylist, extended by `is_occluded`.
- D154's VAD guard (only `start` and `end`, numbers only).
- Speech = VAD ∪ timed words, with M6's frame rounding.
- The splits_v3 person key and hash, kept as `v3_split`.
- M6's slot rule (A = the lower file id).
- transfer.py's lessons: a 60-s socket timeout, retries on network errors but not on HTTP errors, temp file then rename.
- `allow_pickle=False` everywhere.
- The live system's own code, unchanged: voice.frames, face_map.p0 (vectorised and tested equal), the ASR normaliser, MiniLM.
- The person-scale calibration (engine/dyads/calibrate.py) is still the recommended way to put people on one scale. It is applied at training time, so the shards stay raw.

**Changed, and why:**

| # | Before | Now | Why |
|---|---|---|---|
| 1 | Face from Meta's released `FAUValue` (24 AUs from an unreleased Imitator tool; V00 only) mapped to 17 channels (reduce.py AU_MAP) | MediaPipe 52 ARKit blendshapes computed from the video, for every vendor; FAUValue kept only as a reference | The live system computes MediaPipe blendshapes. A core trained on Imitator AUs would see a different extractor at inference. The ARKit rig is also what drives her face |
| 2 | Head and gaze from `alignment_head_rotation` and `gaze_encodings` (Imitator; axes and units unconfirmed, D117) | MediaPipe's transform and eyeLook blendshapes, as live; plus iris points | as row 1 |
| 3 | V00 only (where `has_imitator_movement` = 1), 33 % of files | all four vendors | Own extraction no longer depends on the released movement streams |
| 4 | splits_v3 (person-disjoint, V00) | official splits, with `eval_disjoint` for evaluation | Applied to all vendors, splits_v3 drops 45 % of interactions |
| 5 | Released WhisperX words only | plus the live recogniser's words at their emission times | Live words arrive about 0.57 s later (median) than the released timing implies |
| 6 | M6's audio embedding: MaAI en_kyoto CPC (D168 c) | Mimi codes from the live recogniser's encoder | Mimi already runs on the Mac at no extra cost. CPC belongs to a timing model not yet chosen (§2) |
| 7 | `urllib.request.urlretrieve` with no timeout in loader.fetch, loader.audio_once and research/harness/fetch.py: the source of the earlier hang. transfer.py only escaped it through a global socket timeout | fetch.py: a timeout on every read, a per-file deadline, Range resume, a size check. Every interaction runs in a subprocess with a hard 3-h kill | the hang, and partial files |
| 8 | Per-file npz at 10 Hz float16 (`u10`) plus 30 Hz for three channels | native-rate Parquet shards; the 100-ms frame is made in the loader | keeps fine timing for any core, and is the survey's recommended format |
| 9 | Audio read once and deleted at once on the Mac (D95, D168) | on the cloud pod, the audio waits for the GPU stage (at most 200 interactions), then is deleted. Video is deleted after the face stage | the data rule concerns the Mac. On the pod the data is public and transient |
