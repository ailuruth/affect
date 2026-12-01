# Training-data pipelines for dyadic face-to-face interaction (area A)

Survey of released, maintained tooling the project can adopt instead of building, 2026-12-01. Plumbing only; the core mechanism is out of scope. Every fact is from the source named in each entry (README, LICENSE, paper, model card, PyPI, or the repository's latest commit read by a shallow clone); anything a source did not confirm is marked **(unverified)**. Throughput figures are the sources' own, usually on hardware other than the operator's. Verdicts are relative to this project as it stands: Seamless Interaction downloaded and reduced on a rented GPU by `training/prepare_manifest.py` and `engine/dyads/reduce.py`; MediaPipe FaceLandmarker, Kyutai STT, Whisper-small, Kokoro and LAM live on a 16 GB M1 Pro; a small learned timing model (VAP or MaAI) under measurement (research/build/timing-model.md).

## The verdicts at a glance

| Need | Adopt | Adapt | Skip (main ones) |
|---|---|---|---|
| Getting Seamless | `seamless_interaction` package for listing; per-feature S3 fetch built by the job (no mp4 unless re-extracting) | its `dataloader_webdataset.py` example (broken as written, per its code) | the HF video tars when only features are needed |
| Seamless's released features | `is_valid` / `is_occluded` masks always; `has_imitator_movement==1` filter | FAUValue → ARKit map learned on a subset processed both ways | treating `head_encodings` / `gaze_encodings` as the live space: they come from Meta's internal Imitator models (units of `head_encodings` unverified), not from MediaPipe |
| Face, head, gaze on video (Seamless and own recordings) | **MediaPipe FaceLandmarker** offline, the same `.task` file as the browser (52 ARKit + 4×4 head pose + eyeLook/iris) | Py-Feat `Detectorv2` for AUs as a cross-check (its emotion and valence/arousal heads must be dropped: Principle 1, A13 denylist); GLARE's `visual_reaction_annotation` as the worked example on Seamless | FLAME regressors at scale (SMIRK, EMOCA, DECA, SPECTRE, TEASER); photometric trackers except for the avatar build |
| FLAME-space dyadic motion, if ever needed | — | UniLS-Talk FLAME tracks (657.5 h paired Seamless, 25 fps, LMDB) | re-tracking Seamless in FLAME ourselves |
| Word-timed transcripts | **Parakeet-TDT-0.6b-v2/v3 via NeMo** (CC BY 4.0, word timestamps) or WhisperX | **Kyutai STT on GPU** over the same audio, to record when words *arrive* live | moshi-finetune's annotation script (one channel, AGPL dependency) |
| VAD | Seamless's own 100 Hz VAD; **Silero VAD** (MIT) on own mic audio; agent channel from Kokoro phoneme timings | TEN VAD (Apache-2.0 with extra terms) | diarisation (pyannote, Sortformer, DiariZen): per-channel audio makes it unnecessary |
| Prosody | **pyworld** (kept) + **SwiftF0** (MIT, ONNX, same extractor offline and live) | Parselmouth (GPL-3) for voice quality | openSMILE beyond analysis (audEERING non-commercial licence; PyPI's "MIT" is wrong) |
| Timing-model training | **MaAI `train/`** (MIT, active) with a Seamless → MaAI CSV adapter; start from MIT `*_kyoto` weights | Mimi-encoder branch, backchannel and nod heads (not released; MaAI's inference model files as reference) | Moshi-class training (≥ 40 GB H100 to fine-tune); PersonaPlex, SyncLLM, LSLM, Freeze-Omni (no training code) |
| Turn-end baseline | Pipecat **Smart Turn v3** (BSD-2, CC BY 4.0 data, trains on one L4) as a comparison | — | LiveKit turn-detector (licence ties it to LiveKit Agents) |
| Dyadic reference pipelines | **REACT 2025/2026 metric code** (MIT) | UniLS (`sitalk_data.py` loader, CC BY-NC weights), STEER input spec, DualTalk loader | Learning2Listen, Audio2Photoreal, DIM, DiffListener, AVTR-1, Avatar Forcing, DyStream as data-prep sources |
| Job orchestration | **plain idempotent shard script** (temp file → rename, `done.json`, skip on restart) | SkyPilot managed jobs or Modal around it, pick one | Ray Data, NeMo Curator, datatrove, Dask |
| Feature storage | **Parquet + zstd**, one file per shard, fixed-size float16 list columns | — | MDS, LitData, Lance, Zarr for feature tables; WebDataset only for raw media |
| Video decoding | PyAV / FFmpeg (CPU, for MediaPipe); torchcodec with NVDEC (GPU pass) | NVIDIA DALI | decord (dormant since 2022) |

## The gaps no released tool fills

- Meta's feature extractors behind Seamless (FAUValue "internal tool", Imitator head/gaze/expression encodings, the Beryl echo canceller) are not released. The operator's own recordings cannot be featurised the way Seamless was, so train-time and live features come from different extractors unless Seamless is re-extracted with MediaPipe (part 3) or a cross-map is learned (part 1).
- No released code trains a small, causal, audio-only timing model with backchannel and nod heads on a Mimi encoder. MaAI ships such models; its public trainer covers only the CPC turn-taking model.
- Almost every trained face model and every Seamless-derived release is non-commercial or has no licence file. Only MediaPipe is clean on the face side.

The three parts below were researched by separate agents; their entries are kept as written, with headings one level down.


---

## Part 1. Seamless tooling, listener / dyadic generation pipelines

**Summary.**
- **Keep Meta's `seamless_interaction` package for downloading, but adapt how it is called.** Meta released only the download and browse tooling. The extractors behind the released features are internal and unreleased: Imitator (expression, head and gaze encodings), the "internal tool" for FAUs and valence/arousal, and the Beryl echo canceller. The motion models, renderers and speech tokenizer are also internal. So the project cannot compute `FAUValue`, `head_encodings` or `gaze_encodings` on its own recordings. That is the biggest gap in this area: features from Seamless and features from the operator's webcam will not come from the same extractor.
- **Seamless can be fetched one feature at a time.** The S3 mirror serves every feature as its own `.npy` file, and I tested this from the container. The cloud job can fetch only `movement_v4/*`, `metadata/*` and the audio, and skip the about-100 MB mp4 unless video is needed. Only 42,932 of 129,370 file ids (33%) have `has_imitator_movement=1`. In the one file I sampled, only 34% of frames were valid, so the `is_valid` mask (and `is_occluded` in v4) must be applied.
- **Two community releases close part of the gap.**
  - **UniLS-Talk** (HF `xg-chu/UniLSTalkDataset`): FLAME tracks at 25 fps for 657.5 h of *paired* Seamless conversation. It ships with a ready LMDB loader for paired dyadic windows. FLAME matches LAM, but the tracker itself is not released.
  - **GLARE's `visual_reaction_annotation`**: it runs **MediaPipe FaceLandmarker (with blendshapes)** plus FER over Seamless listener videos and derives nod, head-shake, smile and laugh intensities. This is the same extractor the live stack uses, so it can run unchanged on the operator's own recordings. Caveat: the repo has no licence file.
- **Reference generation pipelines worth studying.** All are CC BY-NC or unlicensed unless stated.
  - **UniLS:** end-to-end, dual-track audio to FLAME, trained on Seamless, training code released.
  - **STEER:** causal; conditioned on the partner's motion and audio plus the target's audio; FLAME 61-D; inference only.
  - **DualTalk:** dual audio plus partner blendshapes to FLAME; MIT weights; training code released.
  - **REACT 2025/2026 baselines:** MIT. Their appropriateness, diversity and synchrony metric code (FRC/FRD/FRDvs/FRVar/S-MSE/TLCC) can be adopted directly to evaluate listener behaviour.
- **Skip as data-prep sources:** Learning2Listen, Audio2Photoreal, DIM, DiffListener, AVTR-1, Avatar Forcing and DyStream. They rely on DECA/EMOCA, proprietary codec-avatar codes, or LivePortrait/LIA video latents. Most of them ship no feature extractor anyway.
- **No code released:** INFP, ARIG, DyaPlex (trained on Seamless), FacePlex (evaluated on Seamless), EvolvingAvatar and most other 2026 full-duplex avatar papers.

---

### 1. Meta Seamless Interaction: what is released

#### seamless_interaction (download / browse package)
- **What it does:** Python package (`seamless_interaction.fs.SeamlessInteractionFS` + `DatasetConfig`) for listing, sampling and downloading the Seamless Interaction dataset. It has two backends.
  - **S3:** `https://dl.fbaipublicfiles.com/seamless_interaction/{label}/{split}/{group}/{feature}/{file_id}.npy|.jsonl|.wav|.mp4`. `gather_file_id_data_from_s3` fetches *every* modality of a file id in parallel, merges all `.npy` into one `{file_id}.npz` (keys `group:feature`, cast to float32) and all `.jsonl`/`.json` into one `{file_id}.json`. It silently skips 403s, treating them as optional files.
  - **HuggingFace:** `download_batch_from_hf` / `download_archive_from_hf` fetch WebDataset tars `{label}/{split}/{batch:04d}/{archive:04d}.tar` (about 1.0–1.1 GB each in `improvised/dev/0000`, per the HF tree API) and extract them.
  - **Helpers:** pair, session-group and random sampling from `assets/filelist.csv`; `check_movement_v4_availability()` HEAD-probes v4 features.
  - **Metadata CSVs:** `interactions.csv` (prompt hash, IPC agency/communion codes), `participants.csv`, `relationships.csv`. `filelist.csv` has 129,370 rows with columns `file_id,label,split,batch_idx,archive_idx,has_imitator_movement,has_annotation_1p,has_annotation_3p`.
  - **Visualisation:** a Streamlit browser (Welcome / Overview / Download / Interaction pages) with side-by-side participant video playback. This is the only visualisation tool released.
- **Link:** https://github.com/facebookresearch/seamless_interaction (note the underscore; `seamless-interaction` with a hyphen 404s). Dataset: https://huggingface.co/datasets/facebook/seamless-interaction
- **Licence:** code and data CC BY-NC 4.0 (the repo LICENSE; pyproject classifier "CC BY-NC 4.0"). Source headers say "BSD-style license found in the LICENSE file", but that LICENSE file is CC BY-NC 4.0, so treat the code as NC as well. Not on PyPI (`pypi.org/pypi/seamless-interaction` returns 404).
- **Status:** latest commit 2025-12-13 (git clone), the "movement_v4 / Imitator v4" addition. Version 0.1.0 (CHANGELOG 2025-06-27). HF dataset `lastModified` 2025-07-14. **Slow/dormant** (no commit for about 11.5 months). Maturity: usable tool.
- **Hardware:** CPU, network and disk only. Full dataset about 27 TB; dev/test about 500 GB each; train 200+ batches of about 50 GB (README).
- **Details that matter for the project's cloud job:**
  - **Feature-only fetch works.** I fetched single feature files over HTTPS from this container, for example `movement_v4/FAUValue/V00_S0644_I00000129_P0799.npy`. A job can build these URLs itself, with the same pattern as `get_path_list_for_file_id_s3`, and skip `video/*.mp4`. That is far cheaper than `gather_file_id_data_from_s3`, which always pulls the mp4 and wav.
  - **movement_v4 is S3-only in practice.** It was added in December 2025, and the HF tars were last modified 2025-07-14. That they lack v4 is an inference from the dates; I did not open a tar to confirm. v4 adds `is_occluded` and `pred_vertices`. `pred_vertices` was a 111-byte *pickled object* array in my sample (`np.load(..., allow_pickle=False)` refuses it; I did not unpickle it). Its content is **unverified**; it is likely a placeholder.
  - **`_filelist_path` is repo-relative** (`Path(__file__).parent.parent.parent/"assets/filelist.csv"`). The package therefore only works when installed editable from a git checkout; inferred from the code.
  - **`scripts/dataloader_webdataset.py` passes `idx=` to `download_archive_from_hf`,** whose signature has no `idx` parameter. As written it would raise a TypeError (inferred from the code, not run).
  - **Only 33% of file ids have Imitator movement features** (42,932 of 129,370, counted from `filelist.csv`). By label and split: naturalistic/train 90,478; improvised/train 34,602; naturalistic dev 1,496 and test 1,646; improvised dev 684 and test 464.
- **Could replace or serve in this project:** it already serves as the download layer. Keep it for `filelist.csv` metadata and pairing (`get_interaction_pairs`), but have the job fetch only the needed per-feature URLs. Pin the commit, because the data layout changed in December 2025 without a version bump.
- **Verdict:** **adapt.** Use its metadata, pairing and URL scheme; skip its all-modalities gatherer for bulk extraction, and filter on `has_imitator_movement`.

#### Seamless released per-file features: format and provenance
Shapes are from one dev file, `V00_S0644_I00000129_P0799` (5,280 frames, about 176 s at 30 fps). Provenance is from the paper (arXiv 2506.22554v2) and the README.

| Feature (S3 path) | Observed shape / dtype | How it was extracted (source) | Extractor released? |
|---|---|---|---|
| `movement[_v4]/FAUValue` | (T, 24) float64, values 0–2 | "an internal tool". The paper's §4.4.2 says the tool yields a 46-D FAU vector; the release has 24 named AUs (README list: InnerBrowRaiser … EyesClosed) | **No** |
| `movement[_v4]/FAUToken` | (T, 1) | quantised FAUs (README) | n/a |
| `movement[_v4]/head_encodings` | (T, 3); observed range about −45…+31 | Imitator alignment encoder (ResNet-34; head rotation R_head ∈ ℝ³) (paper §3.2). Units: the paper's controllability section uses radians, but the observed range looks like degrees; **unverified** | **No** (Imitator is internal) |
| `movement[_v4]/gaze_encodings` | (T, 2); observed range about −1.6…+1.9 | "Neural encodings of gaze direction from computed blendshapes" (README); 2-D pitch/yaw (paper §4.4.2) | **No** |
| `movement[_v4]/expression` | (T, 128) | Imitator expression encoder (ResNet-34 on a roll-normalised face crop), trained unsupervised with an internal talking-head decoder (paper §3.2) | **No** |
| `movement/emotion_valence`, `emotion_arousal`, `emotion_scores` | (T, 1), (T, 1), (T, 8) | "an internal tool" (paper §4.4.1) | **No** |
| `movement/is_valid`, `movement_v4/is_occluded` | (T, 1) | validity flags. In this sample 34% of frames were valid in v1, and 25% of frames had non-zero FAUs in v4 | — |
| `movement/frame_latent`, `hypernet_features`, `alignment_*` | — | "HyperModel related… proprietary models that are not yet being released" (README) | **No** |
| `smplh/*` | `body_pose` (T, 21, 3) float32 | HMR 2.0 for body, ViTPose plus HaMeR for hands, wrist-alignment post-process, β = 0 (paper §3.1) | Components are public; the glue code is **not** released |
| `boxes_and_keypoints/keypoints` | (T, 133, 3) | 133 points matches the COCO-WholeBody layout. The paper uses Sapiens for 2-D keypoints in its rendering pipeline; which detector produced the release is **unverified** | glue not released |
| `metadata/transcript` (jsonl) | per segment `{words:[{word,start,end,score}],start,end,transcript}` | WhisperX on peak-normalised, Beryl-AEC-processed audio (paper §3.4) | WhisperX is public; Beryl AEC is in-house |
| `metadata/vad` (jsonl) | `{start,end}` segments; README says 100 Hz | Silero VAD (paper §3.4) | Silero is public |
| `audio/*.wav` | 48 kHz, 16-bit (README) | speaker-bleed-removed with Beryl AEC, "an in-house echo cancellation and suppression algorithm" | **No** |

Observation from this one file only: in `movement_v4/FAUValue`, columns 16–18 (LipFunneler, LipTightener, LipPressor) had zero variance. This may relate to the project using 17 of the 24 FAUs; check on more files before relying on it.

- **Could replace or serve:** the transcript and VAD steps can be reproduced exactly on the operator's recordings, using Silero VAD and WhisperX. The FAU, head, gaze and emotion streams cannot be reproduced. Pick one of these:
  - (a) re-extract a shared face representation on both Seamless video and own recordings, for example MediaPipe blendshapes (see GLARE below);
  - (b) learn a mapping FAUValue ↔ MediaPipe ARKit blendshapes on a Seamless subset where both exist;
  - (c) use FLAME tracks (UniLS-Talk) for Seamless and a FLAME tracker on own data, accepting a tracker mismatch.
- **Verdict:** **adapt.** Use FAUValue only together with a cross-extractor mapping; otherwise re-extract a shared representation.

#### Seamless Interaction paper models (Dyadic Motion Models, Imitator, renderers)
- **What it does (paper):**
  - DiT trained with flow matching; RMSNorm with key-query norm; speech tokens added to motion features (not cross-attended).
  - Face features are 137-D Imitator: 128 expression + 3 head rotation + 6 translation. Body features are 258-D SMPL-H in 6D rotations, Savitzky–Golay smoothed, legs dropped.
  - Speech tokens come from an *internal* speech tokenizer at 12.5 Hz, resampled to 30 fps.
  - Variants: audio-only dyadic; audiovisual, where the user's Imitator latents condition the model; face+body joint and cascaded models (Face2Body, Body2Face).
  - Controllability: valence/arousal buckets (a 12-token codebook); expressivity controls (head-rotation dynamism, brow FAUs, mouth FAUs, gaze); semantic gesture VQ.
  - LLM-guided codebook adapters.
  - Renderers: a 2-D video DiT and 3-D Codec Avatars.
  - Evaluation: FFD (Fréchet distance of Imitator features), Sync-C/D, FID, jerk-based smoothness, plus human-study protocols (DFP/DBP) in the appendix.
- **Link:** https://arxiv.org/abs/2506.22554 ; https://ai.meta.com/research/publications/seamless-interaction-dyadic-audiovisual-motion-modeling-and-large-scale-dataset/
- **Licence:** paper only. No code or weights are released for the motion models, Imitator, speech tokenizer or renderers. The repo contains none of them, no HF model under `facebook` matches, and the Meta blog lists only the dataset, the technical report, the evaluation methodology and an explorer demo.
- **Status:** paper v2, 2025-07-01. Research paper; nothing runnable.
- **Hardware:** n/a.
- **Could replace or serve:** a design reference only. The useful parts are: dyadic audio conditioning by addition rather than cross-attention; bucketised valence/arousal conditioning; "motion dynamism" control signals built from FAU groups; and the human-evaluation protocols in Appendix B. The automatic FFD metric needs Imitator, so it cannot be reproduced.
- **Verdict:** **skip as code**; read §4.1–4.4 and Appendix B as a design and evaluation reference.

#### Community data products derived from Seamless (relevant to data prep)
| Name | What | Licence | Updated | Notes |
|---|---|---|---|---|
| **UniLS-Talk** (`xg-chu/UniLSTalkDataset`) | FLAME expression, jaw, head-pose and eye-gaze tracks at 25 fps for **657.5 h of paired Seamless conversation** (622.5 h train / 4.8 h val / 30.2 h test) plus 546.5 h of unpaired in-the-wild motion. Paired data includes audio. LMDB `SeamlessInteractionTalk/data_lmdb/data.mdb` is about 129.7 GB; pairs JSON keys look like `V00_S0030_I00000128_P####_start_0224` → (P0045 clip, P0046 clip, 400 frames) | no licence field on the card; derived from CC BY-NC data, so treat as NC. The UniLS model card says cc-by-nc-4.0 | 2026-03-12 | The paper only says "a carefully designed tracking pipeline"; **tracker not released** |
| **GLARE data** (via `lzk901372/visual_reaction_annotation`) | pipeline, not data: see the GLARE entry in §2 | no LICENSE file | 2026-09-30 | runs MediaPipe FaceLandmarker (`face_landmarker_v2_with_blendshapes.task`) and FER on Seamless and RealTalk listener crops |
| `pengyizhou/seamless-interaction-audio-only` | audio-only re-pack: 24 kHz 16-bit FLAC parquet with the original VAD, transcript and annotation fields; 374 GB | CC BY-NC 4.0 | 2026-09-25 | cheap source of audio + VAD + transcripts without video (useful for turn-taking work) |
| `ThBel/seamless-interaction-transcripts` | 3,335 dialogues re-transcribed with Whisper Large V3 Turbo (card claims about 2.8% WER on about 200 reviewed) | CC BY-NC 4.0 | 2026-03-14 | text-only, chat-format |
| `kennethli319/seamless-interaction-jefferson-annotations` | automatic Jefferson-style conversation-analysis layer, speech acts and interactional signals; 5,120 conversations; no audio | CC BY-NC 4.0 | 2026-08-01 | **unverified** quality; may help backchannel labelling |
| `MaximilianH/seamless-interaction-lipread`, `JimHue/seamless_interaction_processed`, `frankie137/aligned-…`, `ChristianYang/Qwen-ASR-aligned-…` | various re-packs, gated or without a licence field | mixed / none stated | 2026 | not inspected beyond the HF API |
| **GENEA Challenge 2026** (arXiv 2608.10839) | gesture-generation challenge on Seamless: 3,400 h dyadic subset plus a 380 h grounded-gesture subset. Describes a VAD-based listener-window selection (merge VAD gaps ≤ 0.5 s, sliding-window overlap, pick the lower-talk-time speaker as listener) | paper CC BY-NC-SA | 2026 | body gestures; no data-prep repo found. The selection recipe is reusable |

---

### 2. Listener / speaker / dyadic motion generation pipelines

#### Learning2Listen (Ng et al., CVPR 2022)
- **What it does:** listener facial motion prediction. A VQ-VAE codebook of listener motion plus an autoregressive predictor conditioned on speaker motion and audio. Data: talk-show YouTube channels (Conan, Devi, Fallon, Kimmel, Stephen, Trevor).
  - **Released preprocessing:** none as scripts, only a recipe in the README. Steps: SyncNet for who-speaks-when; Multi Sensory to remove listener backchannels from the speaker audio; **DECA** per frame (50 expression + 6 pose, plus 128 detail in the released files, i.e. 184-D); speaker audio as a `librosa` mel spectrogram at 4× the video rate (T × 4 × 128).
  - **Windowing:** 64-frame motion windows paired with 256 audio steps.
- **Link:** https://github.com/evonneng/learning2listen ; data at `http://learning2listen.berkeleyvision.org/*_data.tar` (still HTTP 200 on 2026-12-01)
- **Licence:** **no LICENSE file** in the repo. Data comes from YouTube talk shows (no licence stated); weights on Google Drive (no licence).
- **Status:** latest commit 2024-08-18; dormant; research code (Python 3.6, CUDA 9, needs a manual patch to `torch/nn/modules/conv.py`).
- **Hardware:** an old CUDA GPU for training.
- **Could replace or serve:** no. DECA features do not match the project's representation, the subjects are celebrities, and there is no licence.
- **Verdict:** **skip.** Historical baseline only.

#### LM-Listener ("Can Language Models Learn to Listen?", Ng et al. 2023)
- **What it does:** a text-conditioned listener on the L2L data with EMOCA features. The repo has data download, VQ, evaluation (EMOCA emotion/valence) and visualisation scripts. In June 2026 the authors added de-overlapped test files after finding train/test leakage.
- **Link:** https://github.com/sanjayss34/lm-listener
- **Licence:** no LICENSE file found at the repo root.
- **Status:** latest commit 2026-06-04; slow; research code.
- **Hardware:** CUDA GPU.
- **Could replace or serve:** no (EMOCA/DECA representation, talk-show data).
- **Verdict:** **skip.** Note the leakage fix if anyone compares against L2L numbers.

#### Audio2Photoreal (Ng et al., CVPR 2024)
- **What it does:** dyadic conversational face and body motion from two-channel audio. Diffusion for face; VQ + transformer guide poses + diffusion for body. Includes a Gradio demo and renders with Codec Avatar bodies (`ca_body`).
  - **Data:** 4 subjects (PXB184, RLW104, TXB805, GQS883), about 26 scenes each.
  - **Per-scene files:** `audio.wav` at 48 kHz, two channels (self, partner); `body_pose.npy` (T × 104 joint angles); `face_expression.npy` (T × 256 *codec-avatar face codes*); `missing_face_frames.npy`; per-subject `data_stats.pth`.
  - **Splits:** last 6 scenes held out (2 val, 4 test).
  - **Feature extraction (multi-view dome capture and codec encoders):** not released.
- **Link:** https://github.com/facebookresearch/audio2photoreal ; data at `github.com/facebookresearch/audio2photoreal/releases/download/v1.0/<id>.zip` (about 1.5 GB for PXB184)
- **Licence:** CC BY-NC 4.0 (repo LICENSE); `visualize/ca_body` carries its own LICENSE (not read).
- **Status:** latest commit 2024-09-14; dormant; research code with a demo.
- **Hardware:** CUDA GPU, PyTorch3D.
- **Could replace or serve:** no. The face codes are tied to Meta's proprietary codec avatars, and the extraction cannot run on Seamless or webcam data. The dataloader pattern (two-channel audio with self and partner on fixed channels) is a sensible convention to copy.
- **Verdict:** **skip.** Copy only the "channel 0 = self, channel 1 = partner" convention.

#### REACT 2023 / 2024 challenge baselines (MAFRG on NoXi / RECOLA / UDIVA)
- **What it does:** offline and online Multiple Appropriate Facial Reaction Generation. Baselines: Trans-VAE, BeLFusion, and REGNN (2024). Data: 30 s speaker/listener clip pairs cut from NoXi, RECOLA and UDIVA (2024: NoXi and RECOLA only).
  - **Per-clip features:** 25-D "facial attributes" (15 AU occurrences, valence, arousal, 8 expression probabilities); 58-D FaceVerse 3DMM coefficients (52 expression + 3 rotation + 3 translation); audio.
  - **Rendering:** a re-trained PIRender produces 2-D frames.
  - **Metrics:** `metric/` with FRC, FRD, FRDvs, FRVar, S_MSE, TLCC (appropriateness, diversity, synchrony).
  - **Preprocessing:** the repo has only clip cutting (`tool/audio_visual_clip.py`) and REGNN feature extraction (Swin video, VGGish audio); the AU and emotion extractors are not included.
- **Link:** https://github.com/reactmultimodalchallenge/baseline_react2023 ; https://github.com/reactmultimodalchallenge/baseline_react2024
- **Licence:** **no top-level LICENSE** in either repo (only `external/FaceVerse/LICENSE` and `external/PIRender/LICENSE.md`). Data via the source datasets' agreements.
- **Status:** latest commits 2024-02-12 and 2024-03-08; dormant; research code.
- **Hardware:** CUDA plus PyTorch3D.
- **Could replace or serve:** the metrics only (but see the 2025/2026 repos, which are MIT-licensed).
- **Verdict:** **skip** in favour of the 2025/2026 repos.

#### REACT 2025 / REACT 2026 baselines (MARS dataset; "MAFRG")
- **What it does:** same tasks; 2026 adds personalised MAFRG and EEG reaction prediction.
  - **MARS dataset:** 137 dyadic clips (23 speakers, 137 listeners); 20–35 min each; recorded over **Microsoft Teams** (remote, webcam); 23 scripted sessions per clip, giving 2,856 session pairs.
  - **MARS release contents:** raw video, 384² face crops, audio, transcripts, EEG (MUSE-2), demographics; 2026 adds Big-Five labels.
  - **MARS features:** 15 AUs (GraphAU-style extractors cited: Song et al. 2022; Luo et al. 2022); 8 expression probabilities plus valence/arousal from **EmoNet**; 58-D FaceVerse 3DMM; 768-D **wav2vec 2.0** audio.
  - **Released code:** `dataset/data_preprocess/audio_feature_extraction.py`, which aligns wav2vec2-base-960h features to video frame count at a configurable fps (default 30); dataset classes with random clip windows (`clip_length`, default 1000 frames for the emotion autoencoder), zero-padding and variable listener counts per speaker; baselines Trans-VAE, PerFRDiff (motion diffusion) and REGNN; FaceVerse/PIRender rendering; the full metric suite. Hydra configs.
- **Link:** https://github.com/reactmultimodalchallenge/baseline_react2025 ; https://github.com/reactmultimodalchallenge/baseline_react2026 ; papers arXiv 2505.17223 and 2606.07935
- **Licence:** code **MIT** (2025 and 2026). MARS data under a signed EULA (`EULA_MARS dataset.pdf`, sent to the organiser by email); EULA terms not read.
- **Status:** 2025 repo 2025-06-23 (dormant). 2026 repo 2026-07-10 (slow; about 5 months). Research code; the 2026 repo includes `__pycache__` folders.
- **Hardware:** CUDA, PyTorch 2.0, PyTorch3D for rendering.
- **Could replace or serve:**
  - **The metric code** (`framework/metrics/*`: FRC, FRD, FRDvs, FRVar, S_MSE, TLCC) evaluates exactly what the project needs from a listener model: appropriate, diverse, synchronised reactions. It works on any per-frame facial attribute vector, so it could run on the project's 17 FAU + head + gaze streams.
  - **The audio-to-frame alignment helper** is reusable.
  - **MARS** is webcam-over-Teams data, closer to the project's live setting than Seamless studio footage, but it is small and EULA-gated.
- **Verdict:** **adapt.** Lift the metrics module, which is MIT; consider MARS as an EULA-gated validation set.

#### DIM — Dyadic Interaction Modeling (Tran et al., ECCV 2024)
- **What it does:** jointly pre-trains speaker and listener motion as VQ-VAE tokens on **CANDOR** (video-call conversations), then fine-tunes DIM-Listener / DIM-Speaker. Evaluated on L2L, ViCo, LM-Listener and BIWI.
  - **Preprocessing scripts** (`preprocessing.py`, `vico_preprocessing.py`, `elp_preprocessing.py`, `voca_preprocessing.py`) assume pre-extracted **EMOCA** pickles and 768-D **HuBERT** pickles at 50 Hz. CANDOR is resampled to 5 fps; ViCo is downsampled 50 → 30 fps by windowed mean. Utterances are cut from CANDOR transcripts, with a 200 ms "REACT_TIME" offset.
  - The EMOCA and HuBERT extraction itself is not in the repo. A PIRender port renders EMOCA to video.
- **Link:** https://github.com/Boese0601/Dyadic-Interaction-Modeling ; https://arxiv.org/abs/2403.09069
- **Licence:** USC research licence: educational, research and non-profit use only; commercial use requires contacting USC Stevens.
- **Status:** latest commit 2025-04-23; dormant; research code.
- **Hardware:** tested on 2× L40S, CUDA 12.5.
- **Could replace or serve:** pattern only. Pre-training on unlabelled *dyadic pairs* before fine-tuning is relevant to Seamless pre-training. The scripts are hard-wired to EMOCA and CANDOR paths.
- **Verdict:** **skip** the code; borrow the dyadic pre-training idea.

#### DiffListener (Jung & Kim, ICASSP 2025)
- **What it does:** listener head generation. Multiple VQ-VAEs plus non-autoregressive discrete diffusion, conditioned on speaker face, audio and text, plus "facial differential" features. Data and environments come from Learning2Listen and LM-Listener (`segment_to_my_fit.py`, `data_preprocessing.py`).
- **Link:** https://github.com/SiyeolJung/DiffListener ; https://arxiv.org/abs/2502.06822
- **Licence:** MIT (LICENSE.txt; the header says "Copyright (c) Microsoft Corporation", apparently inherited from vendored code).
- **Status:** latest commit 2025-12-22; slow; research code (committed `__pycache__`).
- **Hardware:** CUDA GPU.
- **Could replace or serve:** no (L2L/DECA domain; not real-time, since it is non-autoregressive over whole sequences).
- **Verdict:** **skip.**

#### DualTalk (Peng et al., CVPR 2025)
- **What it does:** one model for both speaking and listening 3-D heads over multi-round conversation. Inputs: both speakers' audio (separate wav2vec 2.0 encoders) plus Speaker-A's FLAME-based "blendshape" coefficients (paper b = 56). Output: Speaker-B coefficients.
  - **Dataset:** 5,858 clips, about 50 h, 1,052 speakers; train 4,935 / test 539 / OOD 384. Per side: `xxx_speakerN.wav` + `xxx_speakerN.npz` (FLAME `exp`, `jaw_pose`, `neck`).
  - **Released loader:** cuts 25 fps windows and slices 16 kHz audio accordingly (`dataset_train.py`).
  - **Not released:** the dataset-construction pipeline (YouTube video, diarisation and separation per the cited pyannote and IIANet, FLAME fitting) is only described in the supplement; the tracker is not named in the main paper (**unverified**).
  - Includes FLAME rendering and two-person video stitching.
- **Link:** https://github.com/ZiqiaoPeng/DualTalk ; weights https://huggingface.co/ZiqiaoPeng/DualTalk ; data https://huggingface.co/datasets/ZiqiaoPeng/DualTalk_Dataset
- **Licence:** repo has **no LICENSE file**. HF weights card: MIT. HF dataset card: an Apache-2.0 *badge only* (no `license` field in the metadata). The data is derived from internet video; treat redistribution rights as **unclear**.
- **Status:** repo 2025-07-12; HF 2025-07-12; dormant; research code (Python 3.8, PyTorch 1.12, CUDA 11.3).
- **Hardware:** CUDA plus PyTorch3D and MPI-IS/mesh for rendering. The model itself is about 647 M parameters (per UniLS Table 4).
- **Could replace or serve:** its loader is a clean, minimal example of a dual-channel-audio-plus-partner-motion window dataset. Its FLAME output matches LAM's head model family. The model needs the partner's precomputed motion, so it is not end-to-end; UniLS notes it is not real-time.
- **Verdict:** **adapt** the loader pattern; use it as a secondary reference baseline.

#### UniLS (Chu et al., CVPR 2026) — trained on Seamless
- **What it does:** end-to-end unified speak/listen FLAME generation from **dual-track audio only**. Three stages: a motion codec with BSQ quantiser; an audio-free autoregressive motion prior ("freegen"); dual-audio LoRA fine-tune.
  - **Representation:** 108-D motion (100 expression + 3 + 1 + 2 + 2, per the config comment) at 25 fps; 16 kHz audio.
  - **Audio encoder:** wav2vec2-xls-r-300m by default; **Kyutai Mimi** is a config option (`AUDIO_ENCODER: mimi`).
  - **Released code:** `core/data/sitalk_data.py` (the paired-Seamless LMDB loader: 400-frame/16 s pair records, 50-frame stride with random jitter, 100-frame clip + 100-frame history + 100-frame style context) and full training, eval and inference (`infer_audio.py -a speaker0.wav --audio2 speaker1.wav`).
  - **Data:** UniLS-Talk (see §1). Paper Table 4: 560.6 fps, 421.3 M parameters, 739 GFLOPs; the GPU used is not stated in the extracted text.
- **Link:** https://github.com/xg-chu/UniLS ; https://huggingface.co/xg-chu/UniLS ; https://huggingface.co/datasets/xg-chu/UniLSTalkDataset ; arXiv 2512.09327
- **Licence:** repo has no LICENSE file; HF weights **CC BY-NC 4.0**; dataset card has no licence field (treat as NC, since it derives from Seamless). FLAME 2020 needs its own registration.
- **Status:** latest commit 2026-09-16 (about 2.5 months ago); **active**; research code.
- **Hardware:** training uses `accelerate` with batch 128 (a multi-GPU cloud job). Inference on Apple MPS is **unverified**; 421 M parameters is plausible within the 12 GB budget, but untested.
- **Could replace or serve:**
  - **(1) Data:** ready FLAME tracks of 657.5 h of paired Seamless, with no video download needed. Caveat: the tracker is unreleased, so own recordings cannot be tracked identically.
  - **(2) Dataloader:** `sitalk_data.py` is the best existing template for *paired* Seamless windows.
  - **(3) Reference baseline:** dual-audio → face motion, the "full-duplex face" generator the project would otherwise build. Its FLAME output fits LAM after conversion; ARKit-driven LAM_WebRender would need a FLAME → ARKit mapping (not researched here).
- **Verdict:** **adopt as reference pipeline and dataloader template.** Evaluate the UniLS-Talk tracks as an alternative face target for Seamless.

#### STEER (Teotia et al., SIGGRAPH Asia 2026)
- **What it does:** a causal flow-matching motion prior. It generates the target's **61-D FLAME state** (exp50 + jaw3 + neck3 + eye3 + eyelid2) at 25 fps, conditioned on the partner's tracked motion, the partner's audio, the target's audio and a 3-D partner-gaze cue (frame-on-partner flag, head deviation / 30, eye deviation / 20). It adds explicit controls for gaze, head rhythm and emotion. A causal wav2vec2 encoder and a causal temporal motion autoencoder are included.
  - **Released:** inference only, plus 6 packaged RealTalk examples (`inputs.npz`).
  - **Own-data recipe** (README): 61-D **SMIRK**/FLAME tracking of the partner, 16 kHz per-speaker audio, and the gaze cue. The SMIRK tracking script is not in the repo.
- **Link:** https://github.com/Kartik-Teotia/STEER ; project page https://kartik-teotia.github.io/STEER/
- **Licence:** code, checkpoints and example features **CC BY-NC 4.0**; FLAME separate.
- **Status:** latest commit 2026-11-01; **active**; research code (inference only).
- **Hardware:** the README says "a GPU is required" for EGL rendering; `--no-render` gives motion only. MPS behaviour **unverified**.
- **Could replace or serve:** the closest released *causal* dyadic face model conditioned on the user's face *and* audio, i.e. the shape of the project's live problem. Its input contract (partner FLAME + audio + gaze cue) is a concrete feature spec the data pipeline could target. Not trained on Seamless.
- **Verdict:** **adapt** as a reference; adopt its input contract as a candidate feature spec.

#### GLARE (Generating Listening Heads with Appropriate Reactions, NeurIPS 2026) and visual_reaction_annotation
- **What it does:** a listening-head video generator (FLOAT/LIA motion latents with flow matching; Wav2Vec2 audio; speech-emotion encoder; Qwen2-Audio-7B for speaker prosody), trained on **RealTalk + Seamless** (`--datasets RealTalkListening SeamlessV3Listening`; loader classes `SeamlessV1/V2/V3…ListeningDataset`, 25 fps). The training data is HDF5 with groups `r_s` (LIA motion latents), `audio`, `reaction` and `intensity`.
- **The companion annotation repo** is the reusable part:
  - **Steps:** (1) FER emotion extraction; (2) **MediaPipe FaceLandmarker with blendshapes** per frame (`face_landmarker_v2_with_blendshapes.task` is vendored); (3) completeness checks; (4) six rule/feature-based reaction detectors (nodding, head-shaking, smiling, laughing, frowning, surprised), each emitting frame-wise intensities; (5) HDF5 injection; (6) optional Qwen2-Audio speaker-prosody "fluctuation" extraction.
  - **Seamless-specific code:** includes `fix_truncated_seamless_filenames.py`.
  - **Upstream steps not included** (README): raw-video filtering, portrait cropping, source separation, diarisation and speaker–listener pairing.
- **Link:** https://github.com/lzk901372/glare ; https://github.com/lzk901372/visual_reaction_annotation ; arXiv 2609.40317
- **Licence:** **no LICENSE file** in either repo, so default copyright applies; ask the authors before reuse. Upstream data: RealTalk Apache-2.0 (HF card); Seamless CC BY-NC.
- **Status:** both repos last committed 2026-09-30; slow (2 months); research code.
- **Hardware:** generator: 4 GPUs (paper setting). Annotation: multi-GPU scripts for FER and Qwen; MediaPipe runs on CPU.
- **Could replace or serve:** the annotation pipeline runs **the same MediaPipe FaceLandmarker the live stack uses**. Running it over Seamless face crops would give training features on the *same* extractor as live and as own recordings, which removes the FAUValue domain gap. Its nod, shake and smile detectors give backchannel labels. The generator itself (video latents) is not relevant.
- **Verdict:** **adapt** the annotation pipeline as the model for a "re-extract with MediaPipe" job (licence permitting, or re-implement it); **skip** the generator.

#### AVTR-1 (Avaturn, 2026)
- **What it does:** a production-oriented flow-matching autoregressive model. It takes a portrait plus **dual-stream audio** (self and listen) and renders lip-sync and active listening at 25 fps in 5-frame (200 ms) chunks. Motion is in LivePortrait keypoint space (LivePortrait ONNX weights from `digital-avatar/ditto-talkinghead`) with HuBERT audio; TensorRT engines; a WebRTC streamer.
  - **Released:** weights, inference code and a streaming demo. **No training or data-prep code**; the technical report is "coming soon".
  - **Latency per 5-frame chunk:** 84 ms (L40) to 232 ms (RTX 4060).
- **Link:** https://github.com/avaturn-live/avtr-1 ; https://huggingface.co/avaturn-live/avtr-1 ; arXiv 2609.22913
- **Licence:** model under the "AVTR-1 Community License" (custom; HF gated "auto"); renderer and streamer under **PolyForm Noncommercial 1.0.0**; PATENTS.md present.
- **Status:** latest commit 2026-05-26; slow (about 6 months); usable tool (inference).
- **Hardware:** Linux, NVIDIA GPU (Ampere or later), CUDA 12 + TensorRT 10. **Not runnable on M1.**
- **Could replace or serve:** nothing in data prep. Its live architecture (dual-stream audio → chunked motion → renderer, with a speech scheduler and event bus) is a useful reference for the live loop.
- **Verdict:** **skip** for this area.

#### Avatar Forcing (Ki et al., CVPR 2026)
- **What it does:** a real-time interactive head *video* avatar. Diffusion forcing with KV caching over FLOAT-style motion latents, conditioned on the user's audio and motion plus the avatar's audio, with DPO on synthetic losing samples. About 500 ms latency (paper). Data: RealTalk and ViCo; PySceneDetect clips, Face-Alignment tracking and cropping. The repo has inference plus `preprocess_user_video.py` (25 fps frames + face crop) and recommends IIANet / ClearVoice for target-speaker extraction.
- **Link:** https://github.com/TaekyungKi/AvatarForcing ; arXiv 2601.00664
- **Licence:** CC BY-NC 4.0 (LICENSE.md).
- **Status:** latest commit 2026-06-04; slow; research code (inference only).
- **Hardware:** CUDA GPU.
- **Could replace or serve:** no; it is pixel or latent-video based and not FLAME/ARKit.
- **Verdict:** **skip.**

#### DyStream (2025/2026)
- **What it does:** streaming dyadic talking-head video. A flow-matching autoregressive model over LivePortrait/LIA-style motion latents, 34 ms per frame (paper). Preprocessing is "similar to LatentSync". The repo provides offline inference plus Gradio; "Training code" and "Online video generation" are unchecked TODOs.
- **Link:** https://github.com/RobinWitch/DyStream ; arXiv 2512.24408
- **Licence:** no LICENSE file.
- **Status:** latest commit 2026-02-07; dormant; research code.
- **Hardware:** GPU with at least 10 GB VRAM (README).
- **Verdict:** **skip.**

#### Papers with no released code (checked on project pages or repos, 2026-12-01)
| Work | Relevance | Code status |
|---|---|---|
| **INFP** (Zhu et al., CVPR 2025; DyConv dataset >200 h from the internet) | audio-driven interactive head, motion-imitation then audio-to-motion | project page has no repo link; DyConv not released (**unverified**) |
| **ARIG** (Guo et al., ICCV 2025) | frame-wise autoregressive interactive head, conversational-state module | the repo `jinyugy21/ARIG` is only the project-page template; its "Code" link is `#` |
| **DyaPlex** (NVIDIA, arXiv 2606.03874) | full-duplex speech + motion, **trained on the 4,000 h Seamless dataset** | project page shows no code |
| **FacePlex** (arXiv 2606.30145) | full-duplex speech + facial motion; benchmarked on Seamless against ARTalk, DualTalk, UniLS and "Moshi-Face" | no code link |
| **EvolvingAvatar** (arXiv 2609.35616) | interactive 3-D head with a causal FLAME codec and test-time adaptation | project blog only |
| MindFlow (ECCV 2026), Learn2Chat, EmbodiedHead ("Code coming soon"), Beyond Monologue, InterTalk, ECHO, GDPO-Listener, InterDyad, VividListener | dyadic and listening heads | no code link (MindFlow, Learn2Chat and EmbodiedHead pages checked; the rest per the Kedreamix tracker only) |
| PolySLGen, ReactMotion, MIBURI, ViBES, ELLSA 2, A²-LLM | code exists, but polyadic, body-gesture or LLM-avatar focused (MIBURI: Moshi + BEAT2 + SMPL-X; ReactMotion: Mimi codes + HumanML3D) | out of scope for face data prep; not evaluated |

---

### Verdicts for the project (data-prep and reference choices)

1. **Seamless download layer:** keep `seamless_interaction`, but have the cloud job build the per-feature S3 URLs itself and fetch `movement_v4/{FAUValue,head_encodings,gaze_encodings,is_valid,is_occluded}`, `metadata/{vad,transcript}` and `audio`. Skip `video` unless re-extracting. Filter on `has_imitator_movement==1`; fall back to `movement/` when v4 returns 403; always apply `is_valid` / `is_occluded`.
2. **The domain gap must be designed for.** Seamless FAU, head and gaze features come from unreleased Meta extractors, so own recordings cannot be featurised the same way. Use one of:
   - (a) **re-extract MediaPipe blendshapes + head pose on Seamless face crops.** GLARE's `visual_reaction_annotation` shows the job end to end, including nod, shake and smile labels. This is the only option that matches the live extractor exactly. Cost: downloading the mp4s.
   - (b) learn a FAUValue → ARKit-blendshape map on a Seamless subset processed both ways;
   - (c) use **UniLS-Talk** FLAME tracks (657.5 h, paired, 25 fps) when the target is FLAME/LAM-space motion, accepting a tracker mismatch on own data.
3. **Dataloader templates:**
   - UniLS `sitalk_data.py` for paired Seamless windows (history + style + target clip, dual 16 kHz audio);
   - REACT 2025 `react_2025.py` + `audio_feature_extraction.py` (MIT) for speaker → listener windows with frame-aligned wav2vec features;
   - DualTalk `dataset_train.py` as a minimal dual-audio + partner-coefficient window.
4. **Reference generation baselines:**
   - **UniLS** (dual-audio → face, trained on Seamless, active, NC);
   - **STEER** (causal, partner motion + audio + gaze cue; NC; inference only);
   - **DualTalk** (secondary).
   - For evaluation, adopt the **REACT metrics** (MIT).
   - Audio2Photoreal, Learning2Listen, DIM, DiffListener, AVTR-1, Avatar Forcing and DyStream are not useful as data-prep sources for this project.
5. **Licences:** everything in this area that touches Seamless is non-commercial (Seamless, UniLS weights, STEER, Avatar Forcing and Audio2Photoreal are all CC BY-NC; AVTR-1 is PolyForm NC). REACT 2025/2026 code and DiffListener are MIT. Learning2Listen, the REACT 2023/2024 repos, DualTalk's GitHub repo, DyStream, the UniLS repo and both GLARE repos have **no licence file**.

### Sources
- https://github.com/facebookresearch/seamless_interaction (cloned: README.md, LICENSE, CHANGELOG.md, pyproject.toml, src/seamless_interaction/{fs.py,constants.py}, scripts/dataloader_webdataset.py, assets/filelist.csv)
- https://huggingface.co/api/datasets/facebook/seamless-interaction ; https://huggingface.co/api/datasets/facebook/seamless-interaction/tree/main/improvised/dev/0000
- https://dl.fbaipublicfiles.com/seamless_interaction/improvised/dev/… (sample .npy/.jsonl files for V00_S0644_I00000129_P0799)
- https://arxiv.org/html/2506.22554v2 (Seamless Interaction paper)
- https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics/
- https://github.com/evonneng/learning2listen (README; file list)
- https://github.com/sanjayss34/lm-listener (README)
- https://github.com/facebookresearch/audio2photoreal (README, LICENSE, file list)
- https://github.com/reactmultimodalchallenge/baseline_react2023 ; …/baseline_react2024 ; …/baseline_react2025 (README, LICENSE, dataset code) ; …/baseline_react2026 (README, LICENSE)
- https://arxiv.org/html/2505.17223v1 (REACT 2025) ; https://arxiv.org/html/2606.07935 (REACT 2026)
- https://github.com/Boese0601/Dyadic-Interaction-Modeling (README, LICENSE.txt, preprocessing scripts)
- https://github.com/SiyeolJung/DiffListener (README, LICENSE.txt) ; https://siyeoljung.github.io/DiffListener/
- https://github.com/ZiqiaoPeng/DualTalk (README, dataset_train.py) ; https://arxiv.org/html/2505.18096v2 ; https://huggingface.co/api/models/ZiqiaoPeng/DualTalk ; https://huggingface.co/datasets/ZiqiaoPeng/DualTalk_Dataset (README)
- https://github.com/xg-chu/UniLS (README, configs, core/data/sitalk_data.py) ; https://arxiv.org/html/2512.09327 ; https://huggingface.co/api/models/xg-chu/UniLS ; https://huggingface.co/datasets/xg-chu/UniLSTalkDataset (README, stats/pairs JSON, tree API)
- https://github.com/Kartik-Teotia/STEER (README, file list)
- https://github.com/lzk901372/glare (README, float/data/dataset.py) ; https://github.com/lzk901372/visual_reaction_annotation (README, file list)
- https://github.com/avaturn-live/avtr-1 (README, LICENSE*.md) ; https://huggingface.co/api/models/avaturn-live/avtr-1
- https://github.com/TaekyungKi/AvatarForcing (README, LICENSE.md) ; https://arxiv.org/html/2601.00664
- https://github.com/RobinWitch/DyStream (README) ; https://arxiv.org/html/2512.24408
- https://github.com/jinyugy21/ARIG (project page source) ; https://grisoon.github.io/INFP/ ; https://research.nvidia.com/labs/amri/projects/DyaPlex/ ; https://hahminlew.github.io/faceplex/ ; https://blog.evolving-avatar.com/ ; https://harryxd2018.github.io/MindFlow/ ; https://zikaihuangscut.github.io/Learn2Chat/ ; https://vpx-ecnu.github.io/EmbodiedHead-Website/
- https://arxiv.org/html/2608.10839 (GENEA Challenge 2026)
- https://raw.githubusercontent.com/Kedreamix/Awesome-Talking-Head-Synthesis/main/README.md (tracker used to enumerate 2025–2026 work)
- https://github.com/m-hamza-mughal/miburi, https://github.com/Juzezhang/ViBES, https://github.com/zylinzy/PolySLGen, https://github.com/awakening-ai/ReactMotion (README skims only)
- HF dataset API and cards: pengyizhou/seamless-interaction-audio-only, ThBel/seamless-interaction-transcripts, kennethli319/seamless-interaction-jefferson-annotations, MaximilianH/seamless-interaction-lipread, JimHue/seamless_interaction_processed, frankie137/aligned-seamless-interaction, ChristianYang/Qwen-ASR-aligned-seamless-interaction, scottgeng00/realtalk
- http://learning2listen.berkeleyvision.org/conan_data.tar and https://github.com/facebookresearch/audio2photoreal/releases/download/v1.0/PXB184.zip (HEAD checks only)

---

## Part 2. Full-duplex and turn-taking training pipelines; audio extraction tools at scale

**Summary (status as of 2026-12-01)**
- **Training pipeline for the small timing model: adopt MaAI's `train/` folder** (github.com/MaAI-Kyoto/MaAI, MIT code, last commit 2026-11-28). It is the only maintained, public VAP trainer. It takes exactly what Seamless Interaction ships: two per-speaker channels at 16 kHz plus per-speaker VAD segments, in 20 s windows that include 2 s of future VAD. The public trainer covers only the CPC encoder. The Mimi-encoder ("normal-ver2") training code and the backchannel and nod training heads are not in it, so adding those is the project's own work. Erik Ekstedt's original VAP repo (MIT, dormant since 2023-03) is the reference implementation.
- **Labels: Seamless already ships per-participant audio (speaker-bleed denoised, 48 kHz), time-aligned transcripts and 100 Hz VAD.** VAP-style training needs no diarisation and no new VAD for Seamless. For the project's own recordings, the agent channel's VAD comes free from Kokoro's phoneme timings, and the mic channel needs only Silero VAD.
- **Word-timed transcripts on cloud GPUs:** use **NVIDIA Parakeet-TDT-0.6b-v2/v3** through NeMo (CC BY 4.0, native word timestamps, RTFx 3380 at batch 128 per the card) or **WhisperX** (BSD-2; faster-whisper + wav2vec2 alignment). In addition, run **Kyutai STT** (the live model, CC BY 4.0 weights, batched on GPU) over the same audio. This records when words *arrive* in the live stack, which a timing model trained on accurate offline timestamps would not otherwise see.
- **Prosody:** keep **pyworld** (MIT). Add **SwiftF0** (MIT, ONNX, about 180x real time on one CPU core per its README), because the same extractor can also run live on the Mac. Use **Parselmouth** (GPL-3) for voice-quality measures. Use **openSMILE/eGeMAPS** only for analysis: its licence is audEERING's non-commercial research licence, not MIT (the opensmile-python PyPI classifier says MIT, but the LICENSE file says otherwise).
- **Main gaps:**
  - No released code trains a *small, causal, audio-only* full-duplex timing model with backchannels or nods on a modern encoder (Mimi). MaAI ships such models but only the CPC turn-taking trainer.
  - Most full-duplex LLMs (SyncLLM, LSLM, Freeze-Omni, PersonaPlex) release no training code.
  - Several useful weights are non-commercial or no-derivatives: MaAI `vap_en` is CC BY-NC-ND, and DiariZen, CrisperWhisper and the MMS aligner are NC.

---

### 1. Full-duplex and turn-taking model training pipelines

#### MaAI (Kyoto University; real-time VAP, backchannel, nod, VAD) — training code
- **What it does:** pip package `maai` for real-time turn-taking (VAP), backchannel timing (two types), backchannel detection, nodding (timing and kinematic parameters), 2-channel VAD and a 3-party VAP. Models run on CPU at 5/10/20/50 Hz (CPC encoder) or 12.5 Hz (Mimi encoder, `model_type="normal-ver2"`). `MaaiMultiple` shares one encoder across several heads. A `train/` subfolder holds the VAP training code: PyTorch Lightning, `train.py`, `evaluation.py` and `datamodule.py`.
- **Training data format (from `train/README.md`):**
  - A CSV with columns `audio_path, start, end, vad_list, session, dataset`.
  - Audio is stereo, 16 kHz, 16-bit, one channel per participant, one file per whole session.
  - Each row is a 20 s window.
  - `vad_list` is `[[[s,e],...],[[s,e],...]]` per speaker, relative to the window start, and runs to 22 s (2 s of future activity for the projection target).
  - Example CLI: `--vap_encoder_type cpc --vap_freeze_encoder 1 --vap_channel_layers 1 --vap_cross_layers 3 --vap_frame_hz 50 --data_batch_size 8 --opt_max_epochs 25`.
  - Metrics: VAP loss, VAD loss, hold/shift balanced accuracy and F1.
- **Labels:** stereo VAD only. No word timings or text are needed.
- **What is not public:** `train/model.py` implements only `encoder_type="cpc"`; the wav2vec2 and HuBERT branches are commented out and there is no Mimi branch. The backchannel metrics in `train.py` are commented out. Training code for the Mimi-based, backchannel, nod and VAD models is therefore not released (as checked in the repo tree on 2026-12-01).
- **Training data of released weights (readme/vap.md):**
  - `en`: Switchboard, **Seamless Interaction**, and the Online Conversation Dataset (Seamless is not used for `vap_mc`).
  - `*_kyoto`: Online Conversation Dataset only.
- **Link:** https://github.com/MaAI-Kyoto/MaAI · weights https://huggingface.co/maai-kyoto · papers arXiv 2401.04868 (real-time VAP on CPU), LREC-COLING 2024 (multilingual VAP)
- **Licence:**
  - Code: MIT.
  - Weights vary by model. `vap_en`, `vap_mc_en`, `vap_jp`, `vap_ch`, `vad_*` and `bc_det_*` are **CC BY-NC-ND 4.0**. `*_kyoto` variants, `vap_bc_en/jp/ch/tri` and `vap_nod_*` are **MIT**. `vap_tri` is CC BY-NC-SA 4.0.
  - The Mimi encoder is CC BY 4.0.
  - Note: ND forbids sharing a fine-tuned derivative of `vap_en`. To fine-tune and publish, start from `vap_en_kyoto` or `vap_mc_en_kyoto` (MIT).
- **Status:** latest commit 2026-11-28 (git); PyPI `maai` 0.2.28 uploaded 2026-11-28. Active. Usable tool; the trainer is research code ("under development" per its README).
- **Hardware:** inference runs on CPU (README). For training the README says "We highly recommend using GPUs"; `requirements-train.txt` pins torch 2.3.0 / CUDA 11.8. No GPU memory or time figures are given **(unverified)**. One rented GPU should be enough for a frozen CPC encoder plus a small transformer **(unverified)**.
- **Could replace or serve in this project:** the training pipeline for the small real-time timing model, and the reference for Seamless → VAP data preparation. Seamless already provides per-participant audio and VAD, so a short adapter (resample 48 → 16 kHz, stack two participants into stereo, convert VAD JSONL to `vad_list` windows) feeds `train.py` directly.
- **Verdict:** **adopt.** It is the only maintained public VAP trainer, its data format matches Seamless, it is MIT, and the inference side is already a project candidate. Extending it to the Mimi encoder or to backchannel heads is the project's own work.

#### VoiceActivityProjection (Ekstedt & Skantze, KTH)
- **What it does:** the original VAP. CPC encoder (frozen, from facebookresearch CPC_audio) → per-channel and cross-attention GPT with ALiBi → 256-class projection of 2 s of future voice activity plus a VAD head. The stereo model needs separate channels; bleed is tolerated if VAD labels exist.
- **Data format (README):** the batch is `batch['vad'] (B, n_frames+horizon, 2)` and `batch['waveform'] (B, 2, n_samples)`. For 20 s chunks at 50 Hz with a 2 s window this is 1100 frames and 320k samples. Splits are CSV files.
- **Status of the data tooling:** the README says the `vap_dataset` repo is **private** (it would not clone) and that training needs Switchboard, Fisher or Candor. The repo does ship `vap/train.py`, `vap/events.py`, `vap/objective.py`, Switchboard word and dialogue-act CSVs, and a CPC checkpoint.
- **Link:** https://github.com/ErikEkstedt/VoiceActivityProjection · arXiv 2205.09812
- **Licence:** code MIT; checkpoint in repo (licence not separately stated); training corpora are LDC (licensed).
- **Status:** latest commit 2023-03-22 (git). Dormant. Research code.
- **Hardware:** not stated.
- **Could replace or serve in this project:** reference for the objective and event metrics (hold/shift, backchannel prediction). MaAI's `train/` is a maintained descendant of this code.
- **Verdict:** **adapt (reference only).** Read it for the objective and zero-shot event definitions, and train with MaAI.

#### Kyutai Moshi and moshi-finetune
- **What it does:** Moshi is a 7B full-duplex speech-text model over the Mimi codec (12.5 Hz) with parallel user and system streams. moshi-finetune is LoRA or full fine-tuning of Moshi on your own stereo conversations.
- **Data format (README):**
  - Stereo WAVs: **left channel = Moshi (the system), right = user**.
  - A `.jsonl` of `{"path", "duration"}`.
  - For each WAV, a `.json` holding `{"alignments": [[word, [start, end], "SPEAKER_MAIN"], ...]}`.
  - Sample dataset: `kyutai/DailyTalkContiguous` (14 GB).
- **Annotation pipeline:** `annotate.py` runs **whisper-timestamped** (AGPL-3) on **channel 0 only**, with Whisper "medium" recommended for stereo, auditok VAD for clips over 10 s, beam 5. It labels every word `SPEAKER_MAIN`, and can shard over SLURM with submitit. The parser text says "transcripts and diarization", but the code does no diarisation: the user channel is not transcribed. The interleaver inserts BOS/EOS at main-speaker turn changes.
- **Link:** https://github.com/kyutai-labs/moshi · https://github.com/kyutai-labs/moshi-finetune · arXiv 2410.00037
- **Licence:** moshi code MIT/Apache-2.0 (Python/Rust); moshi-finetune Apache-2.0; weights CC BY 4.0 (moshiko/moshika, Mimi); whisper-timestamped AGPL-3.
- **Status:**
  - moshi: latest commit 2026-05-16; PyPI `moshi` 0.2.13 (2026-02-12). Slow.
  - moshi-finetune: latest commit 2025-07-07. Dormant. Usable tool.
  - Moshi's pre-training code is not released; only fine-tuning is.
- **Hardware:** fine-tuning with LoRA rank 128, 100 s sequences and batch 16 runs at about 12k tokens/s with 39.6 GB peak on 1×H100 (README). Inference of a 7B model on Mac exists via `moshi_mlx` at q4/q8 (README; tested on an M3).
- **Could replace or serve in this project:** not as the live timing model. A 7B speech LLM does not fit the 12 GB budget next to everything else, and the project's words come from Claude. Two things are reusable:
  - the stereo "left = agent, right = user" plus word-alignment JSON convention, as a storage format;
  - Mimi as a shared encoder, since it is already in the live Kyutai stack and MaAI has a Mimi variant.
- **Verdict:** **skip as a model; adapt the data conventions.** Don't reuse `annotate.py`: it transcribes one channel and is AGPL.

#### NVIDIA PersonaPlex (2026)
- **What it does:** a Moshi-based 7B full-duplex model with a text role prompt and a voice prompt. It is trained on synthetic LLM+TTS conversations and on Fisher with LLM-labelled prompts.
- **Link:** https://github.com/NVIDIA/personaplex · https://huggingface.co/nvidia/personaplex-7b-v1 · arXiv 2602.06053
- **Licence:** code MIT; weights NVIDIA Open Model License (gated on HF).
- **Status:** latest commit 2026-11-29 (git). Active. Inference and server only. **No training or data-preparation code** is in the repo tree.
- **Hardware:** server GPU; a `--cpu-offload` option exists.
- **Could replace or serve in this project:** no; too large, and no training pipeline.
- **Verdict:** **skip.**

#### NVIDIA NeMo speechlm2 duplex models (DuplexS2S / DuplexSTT / Nemotron VoiceChat)
- **What it does:** NeMo Speech (now the `NVIDIA-NeMo/Speech` repo) ships **training code** for duplex speech-to-speech and duplex STT models: `nemo/collections/speechlm2/models/duplex_s2s_model.py`, `duplex_stt_model.py`, `nemotron_voicechat.py`, and configs `examples/speechlm2/conf/s2s_duplex.yaml`. Data are Lhotse CutSets with `supervisions` holding text, speaker role (`user`/`agent`) and start/duration, plus `target_audio`. Token streams are laid out per frame using `compute_num_frames(supervision.start, ...)`. The NemotronLabs VoiceChat 11B card (hybrid Mamba/Transformer, about 550k h of audio) points to a `nemotron-labs-voicechat` branch.
- **Link:** https://github.com/NVIDIA-NeMo/NeMo (redirects to NVIDIA-NeMo/Speech) · https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B
- **Licence:** code Apache-2.0; VoiceChat 11B weights OpenMDW-1.1.
- **Status:** latest commit 2026-11-30; `nemo-toolkit` 3.0.0 (2026-08-07). Active. Production-grade framework.
- **Hardware:** multi-GPU LLM-scale training.
- **Could replace or serve in this project:** far too large for the live budget. The Lhotse duplex manifest (per-turn supervisions with roles and timings) is a well-specified interchange format if the project ever trains a text-aware duplex model.
- **Verdict:** **skip** for the timing model; note the manifest format.

#### dGSLM (Meta, fairseq `examples/textless_nlp/dgslm`)
- **What it does:** a textless two-tower dialogue LM over HuBERT units, one stream per channel, trained on 2000 h of Fisher.
- **Data format (README):** HuBERT k-means units per channel (`train.unitA`, `train.unitB`, same line and unit counts), built with `hubert_fisher` and `quantize_with_kmeans.py`. Includes a HiFi-GAN unit vocoder. The training recipe is released.
- **Link:** https://github.com/facebookresearch/fairseq/tree/main/examples/textless_nlp/dgslm
- **Licence:** fairseq MIT; Fisher is LDC.
- **Status:** fairseq latest commit 2025-09-30. Slow/legacy. Research code.
- **Hardware:** not stated in the README **(unverified)**.
- **Could replace or serve in this project:** historical baseline only.
- **Verdict:** **skip.**

#### SyncLLM (Meta / UW, EMNLP 2024)
- **What it does:** a Llama-3-8B full-duplex model synchronised to a real-time clock.
- **Link:** https://syncllm.cs.washington.edu · arXiv 2409.15594
- **Licence / status:** no code repository found on the project page or the arXiv record (search, 2026-12-01) **(unverified that none exists)**.
- **Verdict:** **skip.** No released pipeline.

#### LSLM (SJTU / ByteDance, AAAI 2025)
- **What it does:** a "listening-while-speaking" LM: a token-based TTS decoder plus a streaming SSL encoder, which models interruption.
- **Link:** https://ddlbojack.github.io/LSLM · arXiv 2408.02622
- **Licence / status:** demo page only; no code repository found **(unverified that none exists)**.
- **Verdict:** **skip.**

#### Freeze-Omni (Tencent VITA-MLLM)
- **What it does:** a frozen LLM with a streaming speech encoder and AR speech decoder. A chunk-level state classifier gives duplex behaviour.
- **Link:** https://github.com/VITA-MLLM/Freeze-Omni · arXiv 2411.00774
- **Licence:** custom Tencent terms in `License.txt`, "only for academic, research and education purposes"; HF card says Apache-2.0.
- **Status:** latest commit 2025-05-27. Dormant. The repo holds only inference and server code (`bin/inference.py`, `bin/server.py`); there is **no training code**.
- **Verdict:** **skip.**

#### Sesame CSM (and its fine-tuning)
- **What it does:** a 1B conversational TTS (Llama backbone + Mimi codes), context-conditioned. It is not a duplex or turn-taking model.
- **Link:** https://github.com/SesameAILabs/csm · https://huggingface.co/sesame/csm-1b
- **Licence:** weights Apache-2.0 (gated).
- **Status:** latest commit 2025-05-27. Dormant. The official repo has no fine-tuning or training code; the README states the released model is a base generation model. Community fine-tuning exists elsewhere **(unverified, not examined)**.
- **Verdict:** **skip.** It is a TTS, out of scope for timing; Kokoro is the voice.

#### Pipecat Smart Turn v3.x
- **What it does:** end-of-turn classifier for a single user turn. Whisper-Tiny encoder plus linear head, about 8M params. Input is up to 8 s of 16 kHz mono, left-padded. It runs after VAD detects silence (200 ms), with 23 languages and an int8 CPU model of 8 MB.
- **Training data and code:**
  - `train.py`: 4 epochs, batch 384, BCE with `pos_weight`, label column `endpoint_bool`. `train_modal.py` runs on Modal (L4 for training, T4 for other steps). The datasets download from HF.
  - Data: `pipecat-ai/smart-turn-data-v3.2-train` / `-test` (CC BY 4.0, 100K–1M samples).
  - Labels are binary complete/incomplete per audio clip. Incomplete clips end in fillers or connectives, are never cut mid-word, and end with about 200 ms of silence (contribution guide).
- **Link:** https://github.com/pipecat-ai/smart-turn · https://huggingface.co/pipecat-ai/smart-turn-v3
- **Licence:** code BSD-2; weights BSD-2; data CC BY 4.0.
- **Status:** latest commit 2026-11-09. Active. Production-grade (used in Pipecat).
- **Hardware:** trains on one L4 (Modal config); inference takes about 10 ms on some CPUs (README).
- **Could replace or serve in this project:** a strong, permissive baseline or complementary end-of-turn detector. It cannot do backchannels, overlap or continuous prediction, and it only runs at silences, which is what VAP-style models add. The training script is a clean template for a clip-level classifier head on the project's own data.
- **Verdict:** **adapt as a baseline/complement**; not the full-duplex model.

#### LiveKit turn-detector
- **What it does:** a text-only end-of-utterance model: Qwen2.5-0.5B-Instruct distilled from a fine-tuned Qwen2.5-7B teacher. It reads up to 6 turns and 128 tokens and predicts the probability of `<|im_end|>`. It ships as int8 ONNX for CPU. Training data is call-centre transcripts plus synthetic structured-data dialogues (model card).
- **Link:** https://huggingface.co/livekit/turn-detector · plugin in https://github.com/livekit/agents
- **Licence:** **LiveKit Model License**: weights may be used only together with LiveKit Agents. Plugin code is Apache-2.0.
- **Status:** model card updated 2026-02-11; plugin 1.9.0 (2026-11-25). Active. **Training code and data not released.**
- **Verdict:** **skip.** No training pipeline, restrictive licence, text-only.

#### TurnGPT (Ekstedt & Skantze)
- **What it does:** a GPT-2 fine-tune that predicts turn-shift tokens from lower-cased, ASR-like text with speaker tokens. Training code is released and depends on `datasets_turntaking`. The "simplified" branch omits Switchboard and MapTask.
- **Link:** https://github.com/ErikEkstedt/TurnGPT
- **Licence:** MIT.
- **Status:** latest commit 2022-10-02. Dormant. Research code.
- **Verdict:** **skip** as a pipeline. The idea, a lexical turn-completion probability from the streaming Kyutai words, could be a feature, but the project's timing model must be audio-native.

#### TEN Turn Detection / Easy Turn / F-Actor (2025–26 additions)
- **TEN Turn Detection:**
  - What it does: text-based, built on Qwen2.5-7B.
  - Licence: Apache-2.0 *with extra conditions*, including no hosting on end-user devices. Repo latest commit 2026-11-04.
  - Verdict: **skip**. It is 7B and its licence bars on-device use.
- **Easy Turn (ASLP-NPU, 2025):**
  - What it does: ASR+LLM turn-state classifier with four states: complete, incomplete, backchannel, wait.
  - Licence and data: Apache-2.0 weights; train and test sets on HF (about 580 h "complete" + 532 h "incomplete" + …).
  - Fit: the card compares it on an RTX 4090. Training code not confirmed **(unverified)**; mostly Mandarin.
  - Verdict: **skip**.
- **F-Actor (arXiv 2601.11329, Jan 2026):**
  - What it does: an instruction-following full-duplex model trained on about 2000 h with a frozen audio encoder.
  - Status: the abstract says model and training code are released, but no URL is on the arXiv page **(unverified)**.
  - Verdict: **watch**.

---

### 2. Extraction tools at scale

#### 2a. ASR with word timings and forced alignment

##### NVIDIA Parakeet-TDT-0.6b-v2 (English) / -v3 (25 languages) via NeMo
- **What it does:** FastConformer-TDT ASR with punctuation and casing, and native char, word and segment timestamps (`transcribe(..., timestamps=True)`). Handles up to 24 min per pass with full attention (v3: up to 3 h with local attention).
- **Link:** https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2 · https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- **Licence:** weights CC BY 4.0 (not gated); NeMo Apache-2.0.
- **Status:** cards updated 2026-11-19 (v2) and 2026-08-05 (v3); NeMo active (2026-11-30). Production-grade.
- **Hardware:** NVIDIA GPU; **RTFx 3380 at batch 128** on the HF Open ASR leaderboard (v2 card).
- **Could replace or serve in this project:** the bulk word-timed transcript pass over Seamless (if its released transcripts lack word timings **(unverified)**) and over own recordings. Permissive and fast.
- **Verdict:** **adopt** as the primary offline word-timed ASR on cloud GPUs.

##### NeMo Forced Aligner (NFA)
- **What it does:** token-, word- and segment-level timestamps from NeMo CTC models, with your own reference text or ASR text. Handles files of 1 h or more and writes CTM/ASS output. Lives at `tools/nemo_forced_aligner`.
- **Link:** https://github.com/NVIDIA-NeMo/NeMo/tree/main/tools/nemo_forced_aligner
- **Licence:** Apache-2.0; model licence depends on the chosen checkpoint.
- **Status:** active (NeMo 2026-11-30). Production-grade.
- **Verdict:** **adopt if** re-timing existing Seamless transcript text; otherwise use Parakeet's own timestamps.

##### WhisperX
- **What it does:** batched faster-whisper ASR with VAD pre-segmentation, wav2vec2 phoneme forced alignment for word timestamps (`align`), and optional pyannote diarisation (`community-1`). Default English and other alignment models come from torchaudio or HF. Numba speeds alignment up 30–100× (README).
- **Link:** https://github.com/m-bain/whisperX
- **Licence:** code BSD-2; Whisper weights MIT; alignment models vary (torchaudio wav2vec2 bundles; HF models per language); pyannote `community-1` is CC BY 4.0, gated.
- **Status:** latest commit 2026-11-21; PyPI 3.8.6 (2026-05-25). Active. Usable tool, widely used.
- **Hardware:** "70x realtime with large-v2", under 8 GB of GPU memory for large-v2 at beam 5 (README).
- **Could replace or serve in this project:** an alternative to Parakeet when consistency with the Whisper-small final transcript matters. It handles overlapping speech poorly, but per-channel Seamless audio avoids most overlap.
- **Verdict:** **adopt as the alternative** (Whisper-family transcripts plus aligned word times); choose one of Parakeet and WhisperX and stick to it.

##### faster-whisper
- **What it does:** a CTranslate2 Whisper backend with `word_timestamps=True` (cross-attention DTW), a `BatchedInferencePipeline`, and Silero VAD filtering.
- **Link:** https://github.com/SYSTRAN/faster-whisper
- **Licence:** MIT.
- **Status:** latest commit 2026-11-12; PyPI 1.2.1 (2025-10-31). Active. Production-grade.
- **Hardware:** 13 min of audio with large-v2 fp16 batch 8 took 17 s and 6.1 GB on an RTX 3070 Ti (README).
- **Verdict:** **adopt indirectly** (it is WhisperX's backend). Its DTW word times are less precise than forced alignment.

##### Kyutai STT (delayed-streams-modeling) for offline extraction
- **What it does:** streaming STT, 1B en/fr with 0.5 s delay plus semantic VAD, or 2.6B en with 2.5 s delay. It returns word-level timestamps (`--timestamps`) and the semantic-VAD output (`--vad`), and batches well.
- **Link:** https://github.com/kyutai-labs/delayed-streams-modeling · https://huggingface.co/kyutai/stt-1b-en_fr
- **Licence:** Python code MIT; Rust backend Apache-2.0; weights CC BY 4.0.
- **Status:** latest commit 2026-01-26. Slow. Production-grade (powers Unmute).
- **Hardware:** "a H100 can process 400 streams in real-time"; on an L40S, batch 64 runs at about 3× real time (README).
- **Could replace or serve in this project:** it is the live ASR. Running the same model over training audio on the cloud reproduces the timing of live word arrival (delay and jitter) and the semantic-VAD signal, which can be stored as input features for the timing model. Accurate offline timestamps (Parakeet or WhisperX) are then the *labels*.
- **Verdict:** **adopt** as the "as-live" feature extractor alongside one accurate offline aligner.

##### ctc-forced-aligner (MahmoudAshraf97)
- **What it does:** a memory-efficient CTC forced aligner over HF wav2vec2, HuBERT or MMS models, covering 1130 languages with romanisation. Claims at least 5× less memory than the torchaudio API. Supports GPU.
- **Link:** https://github.com/MahmoudAshraf97/ctc-forced-aligner
- **Licence:** code BSD-2; **the default model `MahmoudAshraf/mms-300m-1130-forced-aligner` is CC BY-NC 4.0** (README and HF).
- **Status:** latest commit 2026-11-25; the PyPI `ctc-forced-aligner` 1.0.2 (2025-02-09) points to a different fork (deskpai). Active. Usable tool.
- **Verdict:** **adapt.** Acceptable for NC research; use an English wav2vec2 model for a permissive path. Redundant if NFA or WhisperX is adopted.

##### torchaudio `forced_align` / MMS_FA
- **What it does:** CTC forced-alignment primitive plus the `MMS_FA` pipeline bundle.
- **Link:** https://github.com/pytorch/audio
- **Licence:** BSD-2 code; MMS weights CC BY-NC 4.0 **(unverified for the bundled checkpoint)**.
- **Status:** latest commit 2026-11-19. TorchAudio is in a **maintenance phase**: features were deprecated in 2.8 and removed in 2.9. `forced_align` and `MMS_FA` remain in 2.11 (README and source tree).
- **Verdict:** **skip as a top-level tool.** It sits underneath WhisperX and ctc-forced-aligner anyway.

##### Montreal Forced Aligner (MFA)
- **What it does:** Kaldi-based phone- and word-level forced alignment with pronunciation dictionaries and trainable acoustic models. Writes TextGrid.
- **Link:** https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner
- **Licence:** MIT; pretrained models per their own cards.
- **Status:** latest commit 2026-11-24; v3.4.5 (2026-11-25). Active. Production-grade.
- **Hardware:** CPU (Kaldi); installed through conda-forge.
- **Could replace or serve in this project:** phone-level timing, if the project ever needs phone boundaries of human speech (for example, mouth-shape labels from Seamless). Not needed for word timing.
- **Verdict:** **skip for now.**

##### stable-ts
- **What it does:** stabilises Whisper timestamps through VAD, silence suppression and regrouping. Supports faster-whisper and HF backends, and can align given text.
- **Link:** https://github.com/jianfch/stable-ts
- **Licence:** MIT.
- **Status:** latest commit 2026-05-30; PyPI 2.19.1 (2025-08-16). Slow. Usable tool.
- **Verdict:** **skip.** WhisperX or Parakeet cover the need.

##### CrisperWhisper 2.0 (Nyra Health)
- **What it does:** verbatim ASR that keeps fillers, repetitions, cut-offs and vocal sounds. The README claims about 30 ms mean word-boundary error on read speech and 41 ms on conversational speech. An optional English forced aligner adds `kind` = word/filler/sound/cutoff.
- **Link:** https://github.com/nyrahealth/CrisperWhisper
- **Licence:** code MIT; **weights under the Nyra Health Non-Commercial Research License**; "Pro" weights are commercial only.
- **Status:** latest commit 2026-11-10; PyPI `crisperwhisper` 2.1.0 (2026-11-10). Active. Usable tool.
- **Could replace or serve in this project:** fillers ("um", "uh") and cut-offs are turn-holding cues, and standard ASR drops them. Useful as an *extra* label stream for turn and backchannel training under the NC research scope.
- **Verdict:** **adapt (optional, NC).** It is the only tool here that labels disfluencies with timings.

##### whisper-timestamped
- **Licence:** AGPL-3. Latest commit 2026-09-28. Used by moshi-finetune's `annotate.py`.
- **Verdict:** **skip.** Copyleft, and superseded by WhisperX or Parakeet.

#### 2b. Diarisation and speaker separation

Seamless provides per-participant, bleed-denoised audio, and the project's own sessions have a known agent channel (TTS output). Diarisation is therefore **not on the critical path**. It is useful only to check bleed or to process mixed-channel corpora.

##### pyannote.audio 4.x with `speaker-diarization-community-1`
- **What it does:** a diarisation pipeline with better speaker counting and assignment than 3.1, and exclusive (non-overlapping) diarisation output. `segmentation-3.0` gives frame-level speech and overlap.
- **Link:** https://github.com/pyannote/pyannote-audio · https://huggingface.co/pyannote/speaker-diarization-community-1
- **Licence:**
  - Code MIT.
  - `community-1` weights CC BY 4.0, `3.1` and `segmentation-3.0` MIT, but all are **gated on HF**: you accept the user conditions and need a token.
  - `precision-2` is a paid pyannoteAI service.
- **Status:** latest commit 2026-11-30; PyPI 4.1.1 (2026-11-19). Active. Production-grade.
- **Hardware:** `community-1` takes about 31 s per hour of audio (AMI) and 37 s per hour (DIHARD3) on an H100 (README).
- **Verdict:** **adapt (optional)**, only for bleed checks or mixed recordings. Download weights once with a token into the job image.

##### NVIDIA Sortformer (streaming 4-speaker v2)
- **What it does:** end-to-end, optionally streaming diarisation for up to 4 speakers, in NeMo.
- **Link:** https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2
- **Licence:** v2 CC BY 4.0; v1 `diar_sortformer_4spk-v1` is CC BY-NC 4.0.
- **Status:** card updated 2026-09-23. Active.
- **Verdict:** **skip.** Not needed with per-channel audio.

##### DiariZen (BUT)
- **What it does:** WavLM plus Conformer EEND on the pyannote 3.1 pipeline. Reports lower DER than pyannote 3.1 (README table).
- **Link:** https://github.com/BUTSpeechFIT/DiariZen
- **Licence:** code MIT; **weights CC BY-NC 4.0** (README and MODEL_LICENSE).
- **Status:** latest commit 2026-08-04. Slow. Research code.
- **Verdict:** **skip.**

#### 2c. VAD

##### Silero VAD v6
- **What it does:** a small neural VAD for PyTorch or ONNX. Chunks of 30 ms or more take under 1 ms on one CPU thread (README); trained on more than 6000 languages. `get_speech_timestamps` gives segments.
- **Link:** https://github.com/snakers4/silero-vad
- **Licence:** MIT.
- **Status:** latest commit 2026-11-26; PyPI 6.3 (2026-11-23). Active. Production-grade.
- **Could replace or serve in this project:** VAD for the user channel of own recordings (offline on the Mac or cloud, and live). Also the VAD inside faster-whisper and WhisperX.
- **Verdict:** **adopt.**

##### TEN VAD
- **What it does:** a low-latency frame-level VAD (10/16 ms hops at 16 kHz). The README claims faster speech-to-silence transitions than Silero and lower RTF. C, ONNX, Python and WASM builds.
- **Link:** https://github.com/TEN-framework/ten-vad
- **Licence:** **Apache-2.0 with additional conditions**, including "may not Deploy … in a way that competes with Agora's offerings" (LICENSE).
- **Status:** latest commit 2026-12-01; PyPI 1.0.6.10. Active.
- **Verdict:** **adapt (optional).** Its offset latency is attractive for live end-of-speech, but the licence has extra terms. Benchmark it against Silero before using it.

##### pyannote `segmentation-3.0`
- **What it does:** frame-level speech, overlapping speech and up to 3 local speakers.
- **Licence:** MIT, gated.
- **Verdict:** **skip** unless overlap labels are needed on mixed audio.

##### NeMo Frame-VAD Multilingual MarbleNet v2.0
- **What it does:** 91.5K-parameter CNN giving a speech probability every 20 ms; ONNX available.
- **Licence:** NVIDIA Open Model License.
- **Status:** card 2025-05-14.
- **Verdict:** **skip.** Silero covers this with an MIT licence.

##### WebRTC VAD (`py-webrtcvad`)
- **Licence:** MIT.
- **Status:** latest commit 2021-02-15; PyPI 2.0.10 (2017). Dormant.
- **Verdict:** **skip.** Superseded.

##### Seamless's own VAD annotations
- **What it does:** per-participant VAD JSONL at **100 Hz** plus time-aligned transcript JSONL shipped in the dataset (seamless_interaction README). Audio is per participant, speaker-bleed denoised, 48 kHz, 16-bit.
- **Licence:** CC BY-NC 4.0.
- **Verdict:** **adopt as the VAP training labels** for Seamless. Recompute only if spot checks show problems.

#### 2d. Prosody

##### pyworld (WORLD vocoder wrapper)
- **What it does:** F0 (DIO/Harvest + StoneMask), spectral envelope, aperiodicity.
- **Link:** https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder
- **Licence:** MIT.
- **Status:** latest commit 2026-08-20; PyPI 0.3.6. Slow but maintained. Production-grade.
- **Hardware:** CPU; Harvest is slow **(unverified figure)**.
- **Verdict:** **adopt (keep)**, already in use.

##### SwiftF0
- **What it does:** a tiny ONNX pitch tracker: 14,386 params per the current README (the arXiv v1 paper says 95,842), 16 ms frames, with pitch, confidence and loudness per frame. Highest pitch F1 of 19 trackers in the author's benchmark, statistically tied with RMVPE, and "180 times real time on a single laptop CPU core" (README). Dependencies are only numpy and onnxruntime; a training repo is public.
- **Link:** https://github.com/lars76/swift-f0 · arXiv 2508.18440 · https://github.com/lars76/swift-f0-training
- **Licence:** MIT.
- **Status:** latest commit 2026-09-25; PyPI 0.3.0. Active. Usable tool.
- **Could replace or serve in this project:** the same F0 extractor offline (cloud CPU) and live (M1, negligible cost). This removes train/live feature skew, which pyworld Harvest has because it is not real-time.
- **Verdict:** **adopt** for F0 streams used by the timing model.

##### PENN (FCNF0++)
- **What it does:** neural pitch and periodicity on GPU, batched.
- **Link:** https://github.com/interactiveaudiolab/penn
- **Licence:** MIT.
- **Status:** latest commit 2025-04-02; PyPI 1.0.0. Dormant. Research code.
- **Verdict:** **skip** (SwiftF0 is enough). An option if GPU batch pitch is wanted.

##### torchcrepe / CREPE
- **torchcrepe:** MIT; latest commit 2025-05-16. Dormant.
- **CREPE:** TensorFlow; MIT; latest commit 2024-08-19. Dormant.
- Both are accurate but heavy, and the SwiftF0 paper reports itself about 42× faster than CREPE on CPU.
- **Verdict:** **skip.**

##### RMVPE
- **What it does:** robust vocal pitch estimation (popular in singing voice conversion).
- **Link:** https://github.com/yxlllc/RMVPE
- **Licence:** **no LICENSE file in the repo** (git tree checked).
- **Status:** latest commit 2026-03-12. Slow.
- **Verdict:** **skip.** No licence.

##### openSMILE (eGeMAPS / ComParE)
- **What it does:** the standard paralinguistic feature sets. eGeMAPS has 88 functionals or frame-level LLDs (F0, jitter, shimmer, loudness, HNR, formants, spectral slope). The Python wrapper is `opensmile`.
- **Link:** https://github.com/audeering/opensmile · https://github.com/audeering/opensmile-python
- **Licence:**
  - The LICENSE file is the **audEERING Research License**. It allows non-commercial use (teaching, academic research, personal use) and limited "commercial research".
  - It explicitly forbids use "in a product", including "indirect (models, features extracted with the software)" use, without a commercial licence.
  - The PyPI classifier for `opensmile` says "MIT", which **contradicts the LICENSE file**; trust the file.
- **Status:** C++ core latest commit 2025-10-27; Python wrapper 2026-09-15 (PyPI 2.6.0, 2025-07-31). Slow but maintained. Production-grade.
- **Hardware:** CPU, fast.
- **Could replace or serve in this project:** analysis and benchmarking of prosody against the literature. Any model trained on eGeMAPS features inherits the product restriction.
- **Verdict:** **adapt (analysis only).** Don't make it a dependency of the timing model's input features.

##### Parselmouth (Praat in Python)
- **What it does:** full Praat access: pitch, intensity, formants, jitter, shimmer, HNR, TextGrid I/O.
- **Link:** https://github.com/YannickJadoul/Parselmouth
- **Licence:** **GPL-3.0** (Praat is GPL).
- **Status:** latest commit 2026-11-26; PyPI 0.4.7 (2025-11-27). Active. Production-grade.
- **Verdict:** **adopt for offline voice-quality features** (research). GPL matters only if the project distributes code linking it.

##### DisVoice
- **What it does:** phonation, articulation, prosody and glottal feature sets, aimed at pathological speech. Needs the Praat binary, and Kaldi for some outputs.
- **Link:** https://github.com/jcvasquezc/DisVoice
- **Licence:** MIT.
- **Status:** latest commit 2025-02-19; PyPI 0.1.10. Dormant. Research code.
- **Verdict:** **skip.**

---

### 3. Verdicts for this project

**A. Cloud extraction job (Seamless and own recordings), one self-contained script per stage:**
1. **Audio and VAD:**
   - Seamless: use the released per-participant WAV and the 100 Hz VAD JSONL directly. Resample to 16 kHz and pair the two participants of an interaction as a stereo file. For storage under the features-only rule, keep VAD segments, not audio.
   - Own recordings: run Silero VAD on the mic channel. The agent channel's VAD comes from Kokoro phoneme timings.
2. **Accurate word timings (labels):** Parakeet-TDT-0.6b-v2 via NeMo, `timestamps=True` (CC BY 4.0, very high throughput). Alternatively WhisperX with large-v3 plus wav2vec2 alignment, if Whisper-family text is preferred. Use NFA only to re-time text that already exists.
3. **"As-live" word stream (inputs):** Kyutai STT (the live checkpoint) batched on GPU with `--timestamps --vad`, which reproduces the delay and semantic-VAD signal the live model will actually see.
4. **Optional disfluency labels:** CrisperWhisper 2.0 (NC research licence).
5. **Prosody streams:**
   - SwiftF0 for F0 and confidence at 16 ms, the same code offline and live.
   - pyworld retained for its existing uses.
   - Parselmouth for jitter, shimmer and HNR if wanted.
   - openSMILE eGeMAPS only for analysis.
6. **Skip diarisation.** Per-channel audio makes pyannote, Sortformer and DiariZen unnecessary. Keep pyannote `community-1` (gated) in reserve for bleed checks.

**B. Training pipeline for the small real-time timing model:**
- **Adopt MaAI `train/`** (MIT): a CSV of 20 s windows over 16 kHz stereo with 22 s VAD lists, a CPC encoder, a PyTorch Lightning trainer, and hold/shift evaluation. Run it on one rented GPU.
- **Write the adapter** Seamless (and own sessions) → MaAI CSV. Seamless already has the needed two-channel audio and VAD, and MaAI's own `vap_en` was trained partly on Seamless.
- **Start from MIT weights** (`vap_mc_en_kyoto`, `vap_en_kyoto`) if fine-tuning. The `vap_en` weights are CC BY-NC-ND, which forbids sharing derivatives.
- **Project-side extensions** (no released code):
  - a Mimi encoder branch in `train/model.py` (to share Mimi with the live Kyutai stack, as MaAI's `normal-ver2` inference does);
  - backchannel and nod heads, using MaAI's inference-side model definitions in `src/maai/models/vap_bc*.py` and `vap_nod*.py` as the architecture reference;
  - extra input streams (F0, Kyutai word-arrival events).
- **Baseline to compare against:** Pipecat Smart Turn v3 (BSD-2, CC BY 4.0 data, `train.py` on one L4). It is an end-of-turn-only check, not the full-duplex model.
- **Don't train Moshi-class models** (moshi-finetune, NeMo duplex S2S, PersonaPlex) for this purpose. They need 40 GB or more of H100 memory to fine-tune and cannot meet the 12 GB live budget alongside the rest of the stack.

---

### Sources
- https://github.com/MaAI-Kyoto/MaAI (README.md, readme/vap.md, readme/vad.md, readme/vap_bc.md, train/README.md, train/train.py, train/model.py, train/sample/train.csv, train/requirements-train.txt, LICENSE; git log)
- https://huggingface.co/api/models?author=maai-kyoto (licence tags)
- https://pypi.org/pypi/maai/json
- https://github.com/ErikEkstedt/VoiceActivityProjection (README.md, LICENSE, file tree; git log)
- https://github.com/inokoj/VAP-Realtime (file tree; git log)
- https://arxiv.org/abs/2205.09812 · https://arxiv.org/abs/2401.04868
- https://github.com/kyutai-labs/moshi-finetune (README.md, annotate.py, finetune/data/interleaver.py, LICENSE)
- https://github.com/kyutai-labs/moshi (README.md, LICENSE files) · https://arxiv.org/abs/2410.00037
- https://huggingface.co/api/models/kyutai/moshiko-pytorch-bf16 · https://huggingface.co/api/models/kyutai/mimi · https://huggingface.co/api/models/kyutai/stt-1b-en_fr · https://huggingface.co/api/models/kyutai/stt-2.6b-en
- https://github.com/kyutai-labs/delayed-streams-modeling (README.md)
- https://github.com/NVIDIA/personaplex (README.md, file tree) · https://arxiv.org/abs/2602.06053 · https://huggingface.co/api/models/nvidia/personaplex-7b-v1
- https://github.com/NVIDIA-NeMo/NeMo (README.md, docs/source/speechlm2/datasets.rst, tools/nemo_forced_aligner/README.md, file tree)
- https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B (model card)
- https://raw.githubusercontent.com/facebookresearch/fairseq/main/examples/textless_nlp/dgslm/README.md
- https://syncllm.cs.washington.edu · https://arxiv.org/abs/2409.15594 (via search)
- https://ddlbojack.github.io/LSLM · https://arxiv.org/abs/2408.02622 (via search)
- https://github.com/VITA-MLLM/Freeze-Omni (README.md, License.txt, file tree)
- https://github.com/SesameAILabs/csm (README.md, file tree) · https://huggingface.co/api/models/sesame/csm-1b
- https://github.com/pipecat-ai/smart-turn (README.md, LICENSE, train.py, train_modal.py, docs/data_generation_contribution_guide.md) · https://huggingface.co/api/models/pipecat-ai/smart-turn-v3 · https://huggingface.co/api/datasets/pipecat-ai/smart-turn-data-v3.2-train
- https://huggingface.co/livekit/turn-detector (README.md, LICENSE) · https://pypi.org/pypi/livekit-plugins-turn-detector/json
- https://github.com/ErikEkstedt/TurnGPT (README.md, LICENSE)
- https://github.com/TEN-framework/ten-turn-detection (LICENSE) · https://huggingface.co/ASLP-lab/Easy-Turn (model card) · https://arxiv.org/abs/2601.11329
- https://github.com/facebookresearch/seamless_interaction (README.md)
- https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2 · https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3 · https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2 · https://huggingface.co/api/models/nvidia/diar_sortformer_4spk-v1 · https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
- https://github.com/m-bain/whisperX (README.md, LICENSE) · https://pypi.org/pypi/whisperx/json
- https://github.com/SYSTRAN/faster-whisper (README.md) · https://pypi.org/pypi/faster-whisper/json
- https://github.com/pytorch/audio (README.md, src/torchaudio/pipelines/__init__.py)
- https://github.com/MahmoudAshraf97/ctc-forced-aligner (README.md, LICENSE) · https://huggingface.co/api/models/MahmoudAshraf/mms-300m-1130-forced-aligner
- https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner (README.md, LICENSE) · https://pypi.org/pypi/montreal-forced-aligner/json
- https://github.com/jianfch/stable-ts (README.md, LICENSE)
- https://github.com/nyrahealth/CrisperWhisper (README.md, LICENSE) · https://pypi.org/pypi/crisperwhisper/json
- https://github.com/linto-ai/whisper-timestamped (LICENSE)
- https://github.com/pyannote/pyannote-audio (README.md) · https://huggingface.co/api/models/pyannote/speaker-diarization-community-1 · https://huggingface.co/api/models/pyannote/segmentation-3.0
- https://github.com/BUTSpeechFIT/DiariZen (README.md, LICENSE)
- https://github.com/snakers4/silero-vad (README.md) · https://pypi.org/pypi/silero-vad/json
- https://github.com/TEN-framework/ten-vad (README.md, LICENSE)
- https://github.com/wiseman/py-webrtcvad (git log) · https://pypi.org/pypi/webrtcvad/json
- https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder (LICENSE) · https://pypi.org/pypi/pyworld/json
- https://github.com/lars76/swift-f0 (README.md, LICENSE) · https://arxiv.org/abs/2508.18440
- https://github.com/interactiveaudiolab/penn (README.md) · https://github.com/maxrmorrison/torchcrepe (README.md) · https://github.com/marl/crepe (git log)
- https://github.com/yxlllc/RMVPE (README.md, file tree)
- https://github.com/audeering/opensmile (LICENSE) · https://github.com/audeering/opensmile-python (LICENSE, README.rst) · https://pypi.org/pypi/opensmile/json
- https://github.com/YannickJadoul/Parselmouth (README.md, LICENSE)
- https://github.com/jcvasquezc/DisVoice (README.md, LICENSE)

---

## Part 3. Extracting face, head and gaze features at scale, and the data tooling around it

**Summary.**
- **Main face extractor: MediaPipe FaceLandmarker (Apache-2.0).** The live loop already runs it, and its output space is the 52 ARKit blendshapes that LAM's renderer consumes. One pass gives the 52 blendshapes, 478 landmarks (including iris points) and a 4×4 face transform (head pose). Its `eyeLook*` blendshapes and iris landmarks give gaze in the same space. Running the same `face_landmarker.task` file offline on Seamless video and on the operator's Mac recordings gives one feature space across training data, live input and avatar output. There is no batch API, and GPU in Python is "limited to Ubuntu platforms" (per the source code), so it scales across CPU processes rather than across a GPU.
- **Second pass for AUs, gaze, valence/arousal and pose: Py-Feat `Detectorv2` (MIT code; research-only weights).** From one face crop it returns 20 AUs, gaze, 6-DoF pose, valence/arousal and 52 blendshapes. It is actively maintained (v2.1.5, 2026-10-08). On its model card it beats OpenFace 3.0 and LibreFace on DISFA+ AU F1.
- **FLAME regressors (SMIRK, TEASER, SHeaP, EMOCA, DECA, SPECTRE): not needed at Seamless scale.** All of them depend on the MPI FLAME model, which is non-commercial unless the "FLAME 2023 Open" (CC BY) variant is used. The avatar is driven by ARKit, and LAM ships an ARKit basis defined on FLAME, so FLAME parameters would be an intermediate step with no consumer. If FLAME is ever needed, use SMIRK or SHeaP (feed-forward), or PeizhiYan's released linear MediaPipe→FLAME mapping. The photometric trackers (metrical-tracker, VHAP, Pixel3DMM, flame-head-tracker, GAGAvatar_track) run at seconds per frame. Keep them for the one-off avatar build.
- **Gaze specialists:**
  - UniGaze (2025) is the strongest open gaze model, but its weights are non-commercial (ModelGo NC).
  - L2CS-Net is MIT-licensed code, but its weights come with dataset restrictions.
  - Gaze-LLE predicts where in a scene a person looks, not gaze direction relative to the head. It is not needed here.
- **Job orchestration: a plain idempotent shard-level script.** Use one output object per manifest shard, write it to a temporary name and rename it, skip shards whose output already exists, and log a manifest of completed shards. Optionally wrap it in SkyPilot managed jobs to recover from spot preemption. SkyPilot restarts the job script from scratch, so the skip-if-done logic is what makes it resumable. Ray Data, NeMo Curator, datatrove and Dask are more machinery than one operator on one rented machine needs.
- **Feature shard format: Parquet (zstd)**, one file per shard, with one row per (file_id, participant, frame) and fixed-size float16 list columns. It is readable with pyarrow/polars on the Mac, and `datasets.load_dataset("parquet")` and HF streaming load it directly. WebDataset is what Seamless itself ships raw media in; it is right for media and wrong for small numeric feature tables.
- **Main gaps:**
  - None of the face tools publish batch throughput on a datacenter GPU or CPU. Every number below is the source's own and mostly refers to other hardware.
  - Seamless's own "gaze_encodings"/"head_encodings" are neural encodings tied to Meta's unreleased "Imitator" models, not angles or ARKit values. So the project must extract gaze and head pose itself if it wants them in the live space.
  - Nearly every trained face model carries non-commercial terms, on the weights or on the training data.

Scale for planning: Seamless is "4,000+ hours" of 1080p 30 fps H.264 video, ~27 TB in full (seamless-interaction README). By arithmetic, 4,000 h × 3,600 s × 30 fps ≈ 432 M frames. Whether the 4,000 h counts each participant's stream separately is **(unverified)**. At a sustained 1,000 frames/s across all workers that is ~120 h of wall clock, and at 3,000 frames/s ~40 h. These are budgeting arithmetic, not measurements.

---

### 1. Face → blendshape / FLAME / AU / pose / gaze extractors

#### 1a. Landmark + blendshape (ARKit-52 space)

#### MediaPipe FaceLandmarker (Face Mesh V2 + Blendshape V2)
- **What it does:** A bundle of three models in `face_landmarker.task` (3.76 MB, FP16): the BlazeFace short-range detector (128×128), Face Mesh V2 (256×256 input, 478 3D landmarks including 10 iris points, plus a `tongue_out` score), and an MLP-Mixer that maps 146 landmarks to **52 ARKit-named blendshapes** in [0,1]. It can also output a 4×4 facial transformation matrix (head pose). Running modes are IMAGE, VIDEO (every frame in order, with temporal tracking) and LIVE_STREAM (drops frames when busy). The docs mention no batch API; you call it one image at a time. `*Left`/`*Right` blendshapes refer to the subject's side, so mirrored frames invert them.
- **Link:** https://github.com/google-ai-edge/mediapipe · model card https://huggingface.co/litert-community/MediaPipe-FaceLandmarker · docs https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker
- **Licence:** code Apache-2.0; model bundle Apache-2.0 (HF card metadata); data: Google model cards (no training data released).
- **Status:** latest commit 2026-11-30; PyPI `mediapipe` 1.2.3 (2026-11-11); active; production-grade.
- **Hardware:** CPU (XNNPACK) by default. In the Python source, `BaseOptions.delegate` says "GPU support is currently limited to Ubuntu platforms". Published latency covers only BlazeFace (2.94 ms Pixel 6 CPU / 7.41 ms GPU, per the HF card). No server throughput is published **(unverified)**. It scales by running one landmarker per process across CPU cores, since VIDEO mode keeps state per stream.
- **Could replace or serve in this project:** It is the **primary offline extractor**, using the same model the live web worker uses. The result is 30 Hz ARKit blendshapes, head pose from the transform matrix, and gaze from `eyeLookIn/Out/Up/Down` plus iris landmarks, for every Seamless participant video and every operator recording. Pin the exact `.task` file by SHA-256 so offline (Python/C++) and live (web/WASM) use the same weights. Whether the Python and WASM runtimes give numerically identical results is **(unverified)**; spot-check before relying on it.
- **Verdict:** **adopt.** Its output space is exactly the live input space and the RenderFrames space, it carries a permissive licence, and it runs on a CPU.

#### Py-Feat (v2 multitask `Detectorv2`, `face_multitask_v28`)
- **What it does:** One ConvNeXt-V2-Tiny multitask net (~30M params, 224×224 crop from RetinaFace + py-feat alignment). It predicts **20 AU probabilities** (AU01,02,04,05,06,07,09,10,11,12,14,15,17,20,23,24,25,26,28,43), 7-class emotion, valence/arousal, gaze yaw/pitch, a 478-point mesh, 6-DoF head pose and **52 MediaPipe/ARKit blendshapes**. The model card reports DISFA+ common-8 AU macro-F1 0.774 vs OpenFace 3.0 0.732 vs LibreFace 0.492 (end-to-end on raw frames). Gaze mean angular error is 4.76° on ETH-XGaze test and 13.04° on Gaze360. The card says AU20 is "effectively non-functional", and gaze pitch is weakest for frontal, screen-directed gaze.
- **Link:** https://github.com/cosanlab/py-feat · https://huggingface.co/py-feat/face_multitask_v2
- **Licence:** code MIT. The v2 **weights are designated "noncommercial research"**: the ConvNeXt-V2 init weights are CC BY-NC 4.0, and Gaze360/ETH-XGaze terms forbid commercial models. Data: a long dataset register (BP4D, DISFA, AffectNet etc., all research-only). The repo's `LICENSES/` folder documents this per checkpoint (reviewed 2026-10-08).
- **Status:** latest commit 2026-10-08; PyPI py-feat 2.1.5 (2026-10-08); weights updated 2026-10-08; active; usable tool.
- **Hardware:** CPU, CUDA, and Apple MPS (since v0.7, per README). Python ≥3.11. No throughput is published **(unverified)**.
- **Could replace or serve in this project:** A **second GPU pass** that adds AUs, emotion, V/A and independent gaze and pose. It is a cross-check on MediaPipe, and an AU stream comparable in kind to Seamless's FAUValue (24 named AUs, a different set). Because it runs on MPS, the same code can process the operator's own recordings on the Mac.
- **Verdict:** **adopt** as the AU/gaze/affect pass. It is the most complete single model, maintained and well documented; the non-commercial weights are acceptable for now.

#### OpenFace 3.0
- **What it does:** A pip toolkit (`openface-test`) with RetinaFace detection, STAR landmarks, and one multitask net for AU intensity, 8-class emotion and gaze yaw/pitch. Output is a TSV per frame. The paper claims it runs "in real-time without specialized hardware". Per the Py-Feat card, it predicts 8 AUs.
- **Link:** https://github.com/CMU-MultiComp-Lab/OpenFace-3.0 · https://arxiv.org/abs/2506.02891
- **Licence:** code and weights under CMU "academic or non-profit organization noncommercial research use only" agreement.
- **Status:** latest commit 2025-06-10; PyPI `openface-test` 0.1.26 (2025-06-11); slow/dormant; research code with a pip wrapper.
- **Hardware:** CPU or CUDA.
- **Could replace or serve in this project:** An alternative AU + gaze pass. It is weaker than Py-Feat v2 on Py-Feat's own benchmark, and the package name ("openface-test") signals immaturity.
- **Verdict:** **skip.** Py-Feat v2 covers the same outputs and is maintained.

#### OpenFace 2.x
- **What it does:** A C++ toolkit giving 68 landmarks, head pose, eye gaze, and 17 AU intensities plus 18 AU presences (classic OpenFace 2 outputs; per-AU detail **(unverified)** here).
- **Link:** https://github.com/TadasBaltrusaitis/OpenFace
- **Licence:** CMU academic/non-profit non-commercial research only (`OpenFace-license.txt`).
- **Status:** latest commit 2021-05-28; dormant; once production-grade, now legacy.
- **Hardware:** CPU (C++ build with dlib/OpenCV).
- **Could replace or serve in this project:** Its 17-AU intensity set is the classic reference set, close to the project's "17 facial action units". The build cost is high for one operator.
- **Verdict:** **skip.** It is dormant and hard to build; LibreFace's paper reports beating it on accuracy and running 2× faster.

#### LibreFace (1.x / 2.0)
- **What it does:** A pip/CLI toolkit for AU detection, AU intensity (12 DISFA AUs), facial expression, and (2.0, May 2026) gaze yaw/pitch. Video is processed in batches (`--batch_size` default 256). The WACV 2024 paper reports DISFA PCC 0.63, "7% higher than OpenFace 2.0", and inference "two times faster than OpenFace 2.0". There is an ONNX/.NET port.
- **Link:** https://github.com/ihp-lab/LibreFace · https://arxiv.org/abs/2308.10713
- **Licence:** USC research licence: "educational, research and non-profit purposes"; commercial use by contacting USC.
- **Status:** latest commit 2026-06-19; PyPI libreface 0.2.0 (2026-05-21); active; usable tool.
- **Hardware:** CPU or CUDA.
- **Could replace or serve in this project:** A batch AU-intensity pass. Per the Py-Feat card, it trails Py-Feat v2 end-to-end.
- **Verdict:** **skip** (keep as a fallback if Py-Feat v2 misbehaves).

#### ME-GraphAU / OpenGraphAU
- **What it does:** A research model for AU recognition with a learned AU-relation graph (BP4D/DISFA). OpenGraphAU (2022) was trained on a larger hybrid set. Py-Feat v2 reuses its graph head.
- **Link:** https://github.com/CVI-SZU/ME-GraphAU · https://arxiv.org/abs/2205.01782
- **Licence:** code MIT; weights trained on BP4D/DISFA (research-only datasets).
- **Status:** latest commit 2025-08-21 (README news); slow; research code.
- **Hardware:** GPU (ResNet/Swin backbones).
- **Could replace or serve in this project:** Only via Py-Feat.
- **Verdict:** **skip** standalone.

#### 1b. Feed-forward FLAME regressors (per frame, fast)

#### SMIRK (CVPR 2024)
- **What it does:** Per-image FLAME regression from a 224 crop (cropped with MediaPipe). It has three timm MobileNetV3 encoders: pose+cam (3+3), shape (300), and expression of **50 FLAME expression + 2 eyelid + 3 jaw** (from `src/smirk_encoder.py`). It is trained with a neural-renderer cycle for extreme and asymmetric expressions. There is a video demo script. No FPS is stated **(unverified)**; the backbones are mobile-class.
- **Link:** https://github.com/georgeretsi/smirk · https://arxiv.org/abs/2404.04104
- **Licence:** code MIT; needs the FLAME model (MPI non-commercial, registration); weights on Google Drive with no separate licence stated **(unverified)**; data LRS3/MEAD/CelebA/FFHQ.
- **Status:** latest commit 2024-05-31; dormant; research code (PyTorch3D pinned to cu117/py39).
- **Hardware:** CUDA GPU.
- **Could replace or serve in this project:** Gives FLAME expression codes if a FLAME-space training target is ever needed (e.g. to train against LAM's FLAME head directly).
- **Verdict:** **skip for now**; it is the first pick if FLAME codes are needed.

#### TEASER (ICLR 2025)
- **What it does:** SMIRK-derived. It adds a multi-scale appearance tokenizer and pose-dependent landmark loss for finer expression, and outputs FLAME parameters plus interpretable tokens. There are video demo scripts.
- **Link:** https://github.com/Pixel-Talk/TEASER · https://arxiv.org/abs/2502.10982
- **Licence:** code: **no licence file in repo**; FLAME (MPI NC).
- **Status:** latest commit 2025-04-22; dormant; research code.
- **Hardware:** CUDA GPU.
- **Could replace or serve in this project:** Same role as SMIRK, but with no licence.
- **Verdict:** **skip.** No licence; SMIRK covers the role.

#### SHeaP (2025)
- **What it does:** Self-supervised FLAME predictor trained with 2D-Gaussian rendering. Input is a 224×224 head crop and output is a dict of FLAME parameters. It offers a "paper" and an "expressive" model and a `video_demo.py`. It installs with `pip install .`/`uv sync`, needs only `torch>=2.0`, and needs no PyTorch3D for parameter inference. The abstract frames it for "accurate, real-time" reconstruction; no FPS is given in the README **(unverified)**.
- **Link:** https://github.com/nlml/sheap · https://arxiv.org/abs/2504.12292
- **Licence:** code and models CC BY-NC 4.0; FLAME 2020 (MPI NC) needed only for vertices/rendering.
- **Status:** latest commit 2026-05-05; slow; research code but light dependencies.
- **Hardware:** any PyTorch device (CUDA expected).
- **Could replace or serve in this project:** The easiest FLAME regressor to drop into a batch job: a uv project with no custom CUDA extensions.
- **Verdict:** **skip for now**; the alternative to SMIRK if FLAME codes are needed.

#### EMOCA v2 / INFERNO (EMICA)
- **What it does:** EMOCA (CVPR 2022) is an emotion-aware DECA-based FLAME regressor. v2 adds MediaPipe landmarks and a lip-reading loss. The README says "**EMOCA is now deprecated**" in favour of INFERNO's FaceReconstruction (EMICA = DECA+EMOCA+SPECTRE+MICA). INFERNO also hosts EMOTE and THUNDER.
- **Link:** https://github.com/radekd91/emoca · https://github.com/radekd91/inferno
- **Licence:** MPI "non-commercial scientific research" licence (code and model); FLAME NC.
- **Status:** emoca 2024-12-06 (deprecated); inferno 2026-10-29 (active); research code (conda, PyTorch 1.12/PyTorch3D 0.6.2 for EMOCA).
- **Hardware:** CUDA GPU.
- **Could replace or serve in this project:** Only as a FLAME source; heavy environment.
- **Verdict:** **skip.**

#### DECA
- **What it does:** Single-image FLAME regression (100 shape, **50 expression**, 6 pose per config) plus detail displacement.
- **Link:** https://github.com/yfeng95/DECA
- **Licence:** MPI non-commercial scientific research; FLAME NC.
- **Status:** latest commit 2023-02-22; dormant; research code.
- **Hardware:** CUDA GPU.
- **Could replace or serve in this project:** Superseded by SMIRK, SHeaP and EMICA.
- **Verdict:** **skip.**

#### SPECTRE
- **What it does:** Video, speech-aware FLAME expression reconstruction (lip-reading perceptual loss), built on DECA. It is now integrated into EMOCA v2.
- **Link:** https://github.com/filby89/spectre · https://arxiv.org/abs/2207.11094
- **Licence:** CC BY-NC-SA 4.0; FLAME NC.
- **Status:** latest commit 2025-03-24; dormant; research code.
- **Hardware:** CUDA GPU.
- **Could replace or serve in this project:** Better mouth articulation in FLAME space, not needed in ARKit space.
- **Verdict:** **skip.**

#### KaoLRM, Pix2NPHM, RealDenseFace (2025–26 newcomers)
- **What it does:**
  - KaoLRM (arXiv 2601.12736) is a feed-forward single-image FLAME regressor built on a large reconstruction model.
  - Pix2NPHM (2512.17773) regresses NPHM (not FLAME) "at interactive frame rates".
  - RealDenseFace (2608.09238) does Gauss-Newton FLAME fitting to dense UV priors for real-time tracking. Its abstract characterises prior dense-prior optimisation as "often taking tens of seconds per image".
- **Link:** https://arxiv.org/abs/2601.12736 (code per search result: github.com/CyberAgentAILab/KaoLRM **(unverified)**) · https://arxiv.org/abs/2512.17773 · https://arxiv.org/abs/2608.09238
- **Licence:** not checked **(unverified)**.
- **Status:** papers 2025-12 to 2026-08; code status **(unverified)**.
- **Hardware:** GPU.
- **Could replace or serve in this project:** None needed now.
- **Verdict:** **skip**; watch RealDenseFace if a fast FLAME tracker is ever needed.

#### 1c. Optimisation-based FLAME trackers (seconds per frame; for avatar builds)

#### MICA + metrical-tracker
- **What it does:** MICA predicts metric FLAME identity (shape) from an image using an InsightFace ArcFace backbone. metrical-tracker then runs photometric optimisation per video, outputting FLAME mesh, texture and camera per frame, with MediaPipe landmarks. It is used by INSTA, IMITATOR and others.
- **Link:** https://github.com/Zielon/MICA · https://github.com/Zielon/metrical-tracker
- **Licence:** MPI non-commercial scientific research (both); FLAME NC; InsightFace antelopev2/buffalo_l weights are non-commercial.
- **Status:** MICA 2025-03-17 (slow); metrical-tracker 2023-07-23 (dormant); research code.
- **Hardware:** CUDA GPU; per-sequence optimisation.
- **Could replace or serve in this project:** Already in the project's avatar-build list. Not suited to 400M-frame extraction.
- **Verdict:** **skip at scale** (keep for the one-off avatar build).

#### VHAP (GaussianAvatars' tracker)
- **What it does:** Photometric FLAME (2023, with jaw) alignment using nvdiffrast, with adaptive appearance priors for hair, ears and neck. It handles mono and multi-view input, and its output is ready for GaussianAvatars. An update on 2025-07-08 gives "~3x acceleration via batchifying frames (batch_size=16)". LAM vendors a copy (`vhap/` in the LAM repo) for its tracking.
- **Link:** https://github.com/ShenhanQian/VHAP · https://github.com/ShenhanQian/GaussianAvatars
- **Licence:** CC BY-NC-SA 4.0 plus a Toyota Motor Europe IP statement (no commercial use without licence); FLAME NC; GaussianAvatars also carries the Inria Gaussian-Splatting licence.
- **Status:** VHAP 2026-08-24 (active); GaussianAvatars 2026-02-11 (slow); research code.
- **Hardware:** CUDA GPU, CUDA toolkit for compilation.
- **Could replace or serve in this project:** The avatar-build tracker.
- **Verdict:** **skip at scale.**

#### Pixel3DMM (2025)
- **What it does:** DINO-based ViTs predict per-pixel normals and UV coordinates, then a FLAME fitting optimisation runs per frame (online plus joint stages). The pipeline is MICA preprocessing → network inference → `track.py`, with `early_stopping_delta`/`global_iters` to trade speed for fidelity. It supports FLAME 2023.
- **Link:** https://github.com/SimonGiebenhain/pixel3dmm · https://arxiv.org/abs/2505.00615
- **Licence:** CC BY-NC 4.0; FLAME NC.
- **Status:** latest commit 2026-01-12; slow; research code (PyTorch3D + nvdiffrast, cu118).
- **Hardware:** CUDA GPU; optimisation per frame.
- **Could replace or serve in this project:** Highest-fidelity single-image FLAME per the paper; avatar build only.
- **Verdict:** **skip at scale.**

#### flame-head-tracker (PeizhiYan)
- **What it does:** FLAME tracker with a landmark mode and a photometric mode. Per frame it outputs shape 300, **exp 100**, jaw/eye pose, camera and FOV, and also the **52 MediaPipe blendshape scores**. v4.1 (2025-08-02) claims "~0.9s/frame in landmark-based fitting mode" and "~1.9s/frame in photometric fitting mode (on Nvidia 4090)".
- **Link:** https://github.com/PeizhiYan/flame-head-tracker
- **Licence:** MIT for its own code; depends on FLAME, DECA, MICA etc. under their NC terms.
- **Status:** latest commit 2026-06-27; active; research code.
- **Hardware:** CUDA GPU (≥8 GB recommended).
- **Could replace or serve in this project:** Too slow for Seamless (about 1 s/frame). It is the tool used to fit the MP→FLAME mapping below.
- **Verdict:** **skip.**

#### GAGAvatar_track
- **What it does:** Monocular FLAME tracker for GAGAvatar, outputting FLAME params "including **eyeball pose**", camera, bbox and landmarks. It uses EMICA and VGGHead and can track LMDB datasets.
- **Link:** https://github.com/xg-chu/GAGAvatar_track · https://github.com/xg-chu/GAGAvatar
- **Licence:** tracker CC BY-NC 4.0 (GAGAvatar itself MIT); FLAME NC.
- **Status:** tracker 2025-03-13 (dormant); GAGAvatar 2026-11-11 (active); research code.
- **Hardware:** CUDA GPU.
- **Could replace or serve in this project:** No.
- **Verdict:** **skip.**

#### 1d. Mappings between spaces (ARKit ⇄ FLAME ⇄ AU)

#### LAM's ARKit-on-FLAME basis (`flame_arkit.py`)
- **What it does:** LAM replaces FLAME's expression `shapedirs` with **52 ARKit blendshapes defined on FLAME topology** (`flame_arkit_bs_path`, loaded and concatenated after the shape basis). LAM_Audio2Expression states: "we adapted ARKit blendshapes to align with FLAME's facial topology through manual customization". This is why ARKit-52 is LAM's native driving space.
- **Link:** https://github.com/aigc3d/LAM (lam/models/rendering/flame_model/flame_arkit.py) · https://github.com/aigc3d/LAM_Audio2Expression
- **Licence:** LAM code Apache-2.0; LAM weights CC BY-NC 4.0 (`LICENSE_WEIGHT`); FLAME NC. The blendshape asset ships with LAM's downloadable assets; its exact location and licence are **(unverified)**.
- **Status:** LAM 2026-06-10 (slow); A2E 2025-10-24; research code.
- **Hardware:** n/a.
- **Could replace or serve in this project:** Confirms that features extracted as ARKit-52 need **no conversion** to drive the avatar.
- **Verdict:** **adopt** (as the reason ARKit-52 is the target space).

#### mediapipe-blendshapes-to-flame (PeizhiYan)
- **What it does:** A released linear mapping from MediaPipe's 52 blendshapes to **FLAME 2020's 100 expression coefficients**, jaw pose and eye pose (`bs2exp.npy`, `bs2jaw.npy`, `bs2eye.npy`, plus an MLP). It was fitted on flame-head-tracker v4.1 outputs from PointAvatar and INSTA data (2025-09-26 update). It includes a head-pose-from-MediaPipe helper.
- **Link:** https://github.com/PeizhiYan/mediapipe-blendshapes-to-flame
- **Licence:** no licence file; the README disclaimer says "research and educational purposes only … may not be used for commercial purposes"; FLAME NC.
- **Status:** latest commit 2025-09-26; slow; research code.
- **Hardware:** CPU (matrix multiply).
- **Could replace or serve in this project:** A cheap ARKit→FLAME bridge if a FLAME-space target is ever needed, without running a FLAME regressor on 400M frames.
- **Verdict:** **adapt** (only if needed).

#### Other mappings (noted, not adopted)
- EmoTalk (https://github.com/psyai-net/EmoTalk_release, last commit 2024-02-23) converts 52 blendshapes to FLAME via 52 artist-built FLAME templates (per its paper, arXiv 2303.11089).
- The B2F paper (arXiv 2511.13988) mentions a "released ARKit-to-FLAME transformation matrix" used for BEAT data. The source of that matrix is **(unverified)**.
- A CNR 2026 paper proposes a MediaPipe-blendshape→AU clinical mapping. It was not checked in detail **(unverified)**.
- **Verdict:** **skip.**

#### 1e. Head pose

#### 6DRepNet
- **What it does:** Head-pose regression with a 6D rotation representation (RepVGG backbone, 300W-LP/BIWI).
- **Link:** https://github.com/thohemp/6DRepNet
- **Licence:** code MIT; weights trained on 300W-LP (research datasets; weight terms **(unverified)**).
- **Status:** latest commit 2024-03-27; PyPI `sixdrepnet` 0.1.6 (2023-03-29); dormant; usable.
- **Hardware:** GPU or CPU.
- **Could replace or serve in this project:** A cross-check on MediaPipe's transform-matrix head pose.
- **Verdict:** **skip.** MediaPipe and Py-Feat already give pose.

#### img2pose
- **What it does:** Detector-free 6DoF face pose (Faster R-CNN style). It is a teacher for Py-Feat's pose head.
- **Link:** https://github.com/vitoralbiero/img2pose
- **Licence:** CC BY-NC 4.0.
- **Status:** latest commit 2022-08-29; dormant; research code.
- **Hardware:** GPU.
- **Could replace or serve in this project:** No.
- **Verdict:** **skip.**

#### SynergyNet
- **What it does:** 3DMM (BFM) landmarks, mesh and pose. The README claims "Fast inference with 3000fps on a laptop RTX 2080"; best pose MAE 3.31. The weights were re-uploaded 2026-02-24.
- **Link:** https://github.com/choyingw/SynergyNet
- **Licence:** code MIT; BFM-based (Basel Face Model has its own terms **(unverified)**).
- **Status:** latest commit 2026-02-24; slow; research code.
- **Hardware:** CUDA GPU.
- **Could replace or serve in this project:** A fast pose cross-check. It works in BFM, not ARKit or FLAME.
- **Verdict:** **skip.**

#### 1f. Gaze

#### UniGaze (WACV 2026)
- **What it does:** MAE-pretrained ViT (B/L/H) gaze estimators with strong cross-domain generalisation. It installs via pip (`unigaze.load("unigaze_h14_joint")`) and has a `predict_gaze_video.py` script. Gaze-normalisation code was released March 2026.
- **Link:** https://github.com/ut-vision/UniGaze · https://arxiv.org/abs/2502.02307
- **Licence:** ModelGo Attribution-NonCommercial-ResponsibleAI 2.0 (code and models).
- **Status:** latest commit 2026-03-10; PyPI unigaze 0.1.3 (2025-11-25); slow; usable.
- **Hardware:** CUDA GPU (ViT-H is heavy).
- **Could replace or serve in this project:** The highest-accuracy gaze labels if MediaPipe eyeLook blendshapes and Py-Feat gaze prove too coarse. It can run on a subset first.
- **Verdict:** **adapt** (optional, on a sample).

#### L2CS-Net
- **What it does:** ResNet-50 gaze yaw/pitch with a webcam pipeline (`l2cs.Pipeline`). Py-Feat v1 wraps it.
- **Link:** https://github.com/Ahmednull/L2CS-Net
- **Licence:** code MIT; the Gaze360 checkpoint's dataset licence excludes commercial applications (per Py-Feat's licence review).
- **Status:** latest commit 2023-11-06; dormant; usable.
- **Hardware:** CPU or GPU.
- **Could replace or serve in this project:** Superseded by UniGaze and Py-Feat v2.
- **Verdict:** **skip.**

#### ETH-XGaze baseline
- **What it does:** Reference ResNet gaze baseline and data-normalisation code for ETH-XGaze. Test labels were released June 2026.
- **Link:** https://github.com/xucong-zhang/ETH-XGaze
- **Licence:** CC BY-NC-SA 4.0; dataset terms forbid commercial products.
- **Status:** latest commit 2026-07-11; slow; research code (PyTorch 1.1-era).
- **Hardware:** GPU.
- **Could replace or serve in this project:** No.
- **Verdict:** **skip.**

#### Gaze-LLE (CVPR 2025)
- **What it does:** **Gaze-target** estimation (a heatmap over the scene of where a person looks) on a frozen DINOv2. Multi-person, via torch.hub.
- **Link:** https://github.com/fkryan/gazelle · https://arxiv.org/abs/2412.09586
- **Licence:** code MIT; DINOv2 backbone (Apache-2.0, per Meta **(unverified)**); GazeFollow/VAT training data terms **(unverified)**.
- **Status:** latest commit 2026-03-18; slow; research code.
- **Hardware:** CUDA GPU (ViT-B/L).
- **Could replace or serve in this project:** Seamless is face-to-face footage. Head-relative gaze direction (eye contact, aversion) is what the avatar needs, not a scene target.
- **Verdict:** **skip.**

#### 1g. Detection and alignment front-ends

#### InsightFace (RetinaFace/SCRFD, ArcFace, buffalo_l/antelopev2)
- **What it does:** Face detection, recognition and alignment model zoo; pip `insightface` 2.1 (2026-10-03). MICA depends on its models.
- **Link:** https://github.com/deepinsight/insightface
- **Licence:** code MIT. The README says training data "(and the models trained with these data) are available for non-commercial research purposes only". A 2025-11-24 update says to contact InsightFace for licensing of buffalo_l and the recognition packs.
- **Status:** latest commit 2026-10-19; active; production-grade.
- **Hardware:** CPU/GPU (ONNX Runtime).
- **Could replace or serve in this project:** Not needed. MediaPipe has BlazeFace built in, and Py-Feat bundles RetinaFace.
- **Verdict:** **skip.**

#### face-alignment (Bulat)
- **What it does:** 2D/3D 68-point FAN landmarks with pluggable detectors (SFD, BlazeFace, YuNet, RetinaFace, SCRFD) and batching (`max_batch_size`). CUDA or MPS.
- **Link:** https://github.com/1adrianb/face-alignment
- **Licence:** code BSD-3; weights **(unverified)**.
- **Status:** latest commit 2026-04-06; PyPI 1.5.0 (2026-04-06); slow; usable.
- **Hardware:** GPU recommended.
- **Could replace or serve in this project:** No; landmarks come from MediaPipe.
- **Verdict:** **skip.**

#### RetinaFace (biubug6 PyTorch; serengil `retina-face`)
- **What it does:** Face detection with 5 landmarks. biubug6 is the PyTorch port (used by OpenFace 3.0 and Py-Feat). serengil's `retina-face` is a pip package on TF/PyTorch/ONNX Runtime.
- **Link:** https://github.com/biubug6/Pytorch_Retinaface · https://github.com/serengil/retinaface
- **Licence:** both MIT code; WIDER FACE data non-commercial (per Py-Feat's review).
- **Status:** biubug6 2020-04-20 (dormant); serengil 2026-10-09 (active).
- **Hardware:** CPU/GPU.
- **Could replace or serve in this project:** Comes inside Py-Feat already.
- **Verdict:** **skip** standalone.

---

### 2. Large-scale data tooling

#### 2a. Sharded storage formats

#### Apache Parquet / Arrow (pyarrow)
- **What it does:** Columnar file format (Parquet) and in-memory format (Arrow). It supports zstd compression, fixed-size list columns, predicate and column pushdown, and readers in every language.
- **Link:** https://github.com/apache/arrow
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-12-01; pyarrow 26.0.1 (2026-11-03); active; production-grade.
- **Hardware:** CPU.
- **Could replace or serve in this project:** **The feature-shard format.** Per-frame rows are tiny (~80 floats), so a columnar table fits better than tar members. HF `datasets` loads Parquet natively (`load_dataset('parquet', data_files=...)`) and streams it. Polars/DuckDB can query it on the Mac. Writing is atomic per file.
- **Adoption cost for one operator:** near zero (pip install; `pq.write_table`).
- **Verdict:** **adopt.**

#### WebDataset
- **What it does:** A POSIX tar shard convention, where files sharing a basename form a sample. The library provides a PyTorch IterableDataset with sequential I/O. Ray Data has WDS sources and sinks. **Seamless itself is distributed as WebDataset tarballs on HF**, loaded with `load_dataset("webdataset", ..., streaming=True)` (seamless-interaction README).
- **Link:** https://github.com/webdataset/webdataset
- **Licence:** BSD-3-style (NVIDIA copyright).
- **Status:** latest commit 2026-02-05; PyPI 1.0.2 (2025-06-19); slow; production-grade.
- **Hardware:** CPU.
- **Could replace or serve in this project:** The **input** side: stream Seamless shards straight from HF into the extractor without staging to disk. It is a poor fit for the small numeric outputs.
- **Adoption cost:** low (already the dataset's format).
- **Verdict:** **adopt for reading Seamless**; not for features.

#### MosaicML Streaming (MDS)
- **What it does:** Its own MDS shard format plus a StreamingDataset with deterministic order, "instant mid-epoch resumption" and elastic determinism across node counts. It supports S3/GCS/Azure/OCI and others.
- **Link:** https://github.com/mosaicml/streaming
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-11-03; PyPI 0.13.0 (2025-07-15); active repo, slow releases; production-grade.
- **Hardware:** CPU.
- **Could replace or serve in this project:** Matters for multi-node training resumption, not for extraction. Feature data at this size (~tens of GB) fits on one disk.
- **Adoption cost:** a conversion step and a new format.
- **Verdict:** **skip.**

#### LitData (Lightning)
- **What it does:** An `optimize()` writer to its own chunk format, plus a `StreamingDataset`/`StreamingDataLoader` with `state_dict()` resume. It can also stream raw files, Parquet or MDS. Its `map()` runs distributed preprocessing.
- **Link:** https://github.com/Lightning-AI/litData
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-11-17; PyPI 0.2.76 (2026-09-30); active; usable to production.
- **Hardware:** CPU.
- **Could replace or serve in this project:** It could stream Parquet features during training. Not needed while the features fit on local disk.
- **Adoption cost:** low to moderate.
- **Verdict:** **skip** (revisit if training moves to many GPUs).

#### Hugging Face datasets (streaming)
- **What it does:** Loads and streams Parquet, Arrow, WebDataset and others from local disk or the Hub (`streaming=True`). The Xet backend is claimed "up to 100x faster".
- **Link:** https://github.com/huggingface/datasets
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-11-30; PyPI 5.2.0 (2026-11-09); active; production-grade.
- **Hardware:** CPU.
- **Could replace or serve in this project:** The reader for both Seamless WDS input and the Parquet feature shards. A private HF dataset repo is a possible home for the feature shards. Check whether CC BY-NC allows that for derived features **(unverified)**; keep the repo private.
- **Adoption cost:** near zero.
- **Verdict:** **adopt.**

#### Lance
- **What it does:** Columnar lakehouse format with fast random access ("100x faster than Parquet" for random access, per README), blob encoding for media, and zero-copy versioning.
- **Link:** https://github.com/lancedb/lance
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-12-01; pylance 15.0.0 (2026-11-30); active, with fast release churn.
- **Hardware:** CPU.
- **Could replace or serve in this project:** Random-access features for windowed sampling. Parquet plus an in-memory index does the same at this size.
- **Adoption cost:** moderate (new format, frequent releases).
- **Verdict:** **skip.**

#### Zarr v3 / TensorStore
- **What it does:** Chunked, compressed N-d arrays on local disk or object stores (Zarr: Python; TensorStore: C++ with Python bindings, from Google).
- **Link:** https://github.com/zarr-developers/zarr-python · https://github.com/google/tensorstore
- **Licence:** Zarr MIT; TensorStore Apache-2.0.
- **Status:** zarr 3.4.2 (2026-10-27), commit 2026-11-30; tensorstore 0.1.87 (2026-11-26); active.
- **Hardware:** CPU.
- **Could replace or serve in this project:** A good fit for dense (frames × dims) arrays per video. Concurrent writes from many workers need care, and tabular metadata (file_id, participant, validity) fits Parquet better.
- **Adoption cost:** low to moderate.
- **Verdict:** **skip** (Parquet suffices).

#### 2b. Video decoding

#### torchcodec
- **What it does:** PyTorch-native decoder/encoder over the system FFmpeg (versions 4–9). CUDA (NVDEC) decoding is on by default in Linux wheels. It has frame-index and timestamp access (`get_frames_at`, `get_frames_played_at`).
- **Link:** https://github.com/pytorch/torchcodec
- **Licence:** BSD-3.
- **Status:** latest commit 2026-11-23; PyPI 0.17.0 (2026-09-30); active; production-grade.
- **Hardware:** CPU or NVIDIA GPU with NVDEC (the FFmpeg build must include NVDEC).
- **Could replace or serve in this project:** The decoder for the GPU pass (Py-Feat). It decodes 1080p H.264 straight to CUDA tensors.
- **Adoption cost:** low (pip; check `ffmpeg -decoders | grep -i nvidia`).
- **Verdict:** **adopt** for GPU stages.

#### PyAV / FFmpeg CLI
- **What it does:** Pythonic FFmpeg bindings (PyAV) or the FFmpeg CLI. Frames go to numpy; `-vf scale` or `fps` filters can downsample before Python.
- **Link:** https://github.com/PyAV-Org/PyAV
- **Licence:** PyAV BSD-3; FFmpeg LGPL/GPL depending on build.
- **Status:** latest commit 2026-11-28; av 19.0.2 (2026-10-21); active; production-grade.
- **Hardware:** CPU (NVDEC via FFmpeg `-hwaccel cuda` is possible).
- **Could replace or serve in this project:** The decoder for the CPU MediaPipe workers. MediaPipe takes CPU numpy frames, so GPU decode gains little there.
- **Adoption cost:** near zero.
- **Verdict:** **adopt** for the CPU stage.

#### decord
- **What it does:** Random-access video loader (CPU/GPU).
- **Link:** https://github.com/dmlc/decord
- **Licence:** Apache-2.0.
- **Status:** latest commit 2022-07-19; PyPI 0.6.0 (2021-06-14); dormant.
- **Verdict:** **skip** (dormant; torchcodec replaces it).

#### NVIDIA DALI
- **What it does:** GPU data-loading pipelines (decode, resize, augment) for images, video and audio, with its own execution engine.
- **Link:** https://github.com/NVIDIA/DALI
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-12-01; nvidia-dali-cuda120 2.4.0 (2026-10-26); active; production-grade.
- **Hardware:** NVIDIA GPU.
- **Could replace or serve in this project:** Overkill for inference-only extraction; torchcodec covers NVDEC.
- **Adoption cost:** moderate (own graph API).
- **Verdict:** **skip.**

#### 2c. Running resumable jobs on rented machines

#### Simple idempotent shard-level job (pattern, no library)
- **What it does:**
  - Split the manifest into N shards of K file_ids.
  - Each worker claims a shard, processes it, writes `features/shard-XXXXX.parquet.tmp`, then renames or uploads it as `shard-XXXXX.parquet` plus a small `shard-XXXXX.done.json` (counts, model SHA-256, code git hash).
  - On restart, list the `done` files and skip those shards.
  - Run in parallel with `xargs -P`/`multiprocessing` across CPU cores, plus one GPU process for the second pass.
- **Licence:** n/a.
- **Could replace or serve in this project:** It matches the project's existing "self-contained script on a rented GPU" model. It survives preemption with no framework, works on any provider, and runs unchanged on the Mac for the operator's own recordings.
- **Adoption cost:** a few dozen lines.
- **Verdict:** **adopt.**

#### SkyPilot (managed jobs)
- **What it does:** Launches the same YAML task on 20+ clouds and GPU marketplaces (RunPod, Lambda, Vast.ai, and others). Managed jobs auto-recover from spot preemption by reprovisioning and restarting the job. The docs say "By default, a job will be restarted from scratch after each recovery", so you must checkpoint to a bucket or volume yourself. The default consolidation mode needs no controller VM; the legacy controller costs about $0.25/h when running.
- **Link:** https://github.com/skypilot-org/skypilot · https://docs.skypilot.ai/en/latest/examples/managed-jobs.html
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-11-30; PyPI 0.14.3 (2026-11-16); active; production-grade.
- **Hardware:** any.
- **Could replace or serve in this project:** Optional wrapper around the idempotent script, giving cheapest-GPU search across providers and spot recovery.
- **Adoption cost:** low to moderate: cloud credentials per provider and one YAML file.
- **Verdict:** **adapt.** Use it only if spot instances are cheap enough to justify it; the skip-if-done logic is what makes it safe.

#### Modal
- **What it does:** Hosted serverless Python. Functions run on its GPUs, billed per second (e.g. L4 $0.000222/s ≈ $0.80/h, A10 ≈ $1.10/h, H100 ≈ $3.95/h; $30/month free credits on Starter, per the pricing page). It has `.map()` fan-out and volumes.
- **Link:** https://github.com/modal-labs/modal-client · https://modal.com/pricing
- **Licence:** client Apache-2.0; the platform is proprietary.
- **Status:** client commit 2026-12-01; modal 1.7.0 (2026-12-01); active; production-grade.
- **Hardware:** Modal's GPUs and CPUs.
- **Could replace or serve in this project:** Easiest massive fan-out of CPU MediaPipe workers. It ties the job to one vendor rather than "any provider".
- **Adoption cost:** low (decorators), but it requires a Modal account.
- **Verdict:** **adapt** (a valid alternative to SkyPilot if the operator accepts one vendor).

#### Ray Data
- **What it does:** Distributed dataset transforms (`map_batches` with GPU actors) and WDS/Parquet readers and writers.
- **Link:** https://github.com/ray-project/ray
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-12-01; ray 2.60.1 (2026-11-23); active; production-grade.
- **Hardware:** any; built for clusters.
- **Could replace or serve in this project:** Pipelines CPU decode → GPU inference inside one machine. Resumption after preemption still has to be built per shard.
- **Adoption cost:** moderate (a cluster runtime to learn and debug).
- **Verdict:** **skip** for one machine.

#### NVIDIA NeMo Curator (video)
- **What it does:** Ray-based GPU curation pipelines (since 26.02). Its video stages are scene detection, clip extraction, motion filtering and dedup. Quickstart needs CUDA 13, Linux x86_64 and ~16 GB GPU memory; video uses a custom Docker image with FFmpeg.
- **Link:** https://github.com/NVIDIA-NeMo/Curator
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-11-30; nemo-curator 1.4.0 (2026-10-09); active; production-grade.
- **Hardware:** NVIDIA GPUs, multi-node.
- **Could replace or serve in this project:** It has no face, blendshape or AU stages, and its clip curation is not what this project needs.
- **Adoption cost:** high.
- **Verdict:** **skip.**

#### datatrove (Hugging Face)
- **What it does:** Pipeline/executor framework (Local, Slurm, Ray, Jobs). Each `task` processes a shard, and datatrove "keeps track of which tasks have completed", so a rerun skips finished tasks. It is designed for text (Common Crawl).
- **Link:** https://github.com/huggingface/datatrove
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-11-30; PyPI 0.10.1 (2026-09-30); active; production-grade.
- **Hardware:** CPU-oriented.
- **Could replace or serve in this project:** Its completion-tracking model is the same as the pattern above. Adopting the framework adds little for video.
- **Adoption cost:** moderate.
- **Verdict:** **skip** (copy the pattern, not the library).

#### Dask
- **What it does:** Parallel and distributed Python (delayed, bag, dataframe).
- **Link:** https://github.com/dask/dask
- **Licence:** BSD-3.
- **Status:** latest commit 2026-12-01; dask 2026.11.0; active; production-grade.
- **Could replace or serve in this project:** Not needed; multiprocessing covers one box.
- **Verdict:** **skip.**

---

### Verdicts for this project

**Extraction stack (Seamless video, resumable cloud job):**
1. **Input:** the Seamless WebDataset tarballs from HF (or the dataset's own S3 tooling), shard by shard, following the manifest. Decode with PyAV/FFmpeg on CPU, or torchcodec (NVDEC) for the GPU pass.
2. **Pass A, CPU (adopt): MediaPipe FaceLandmarker, VIDEO mode**, one process per participant-video. It writes, per frame at 30 Hz:
   - 52 ARKit blendshapes;
   - head pose from the 4×4 transform matrix;
   - gaze from the eyeLook blendshapes, plus raw iris landmarks if wanted;
   - face-present flag and confidence.

   Pin `face_landmarker.task` by SHA-256 and use the same file in the browser. A many-core CPU instance is enough for this pass; no GPU is needed.
3. **Pass B, GPU (adopt): Py-Feat `Detectorv2`** to add 20 AUs, valence/arousal, emotion, and its own gaze, pose and blendshapes for cross-checking. Record its weight file name.
4. **Optional:**
   - UniGaze on a sample, if gaze quality matters more than the NC licence.
   - SMIRK or SHeaP, or the PeizhiYan MP→FLAME matrix, only if a FLAME-space target appears.
5. **Keep Seamless's released features** (FAUValue, movement) next to the extracted ones. They are free, but their gaze/head "encodings" are not in the live space.
6. **Operator's own recordings:** run passes A and B **on the Mac** with the same script (MediaPipe on CPU, Py-Feat on MPS), so raw media never leave it, in line with the project's data rule.

**Orchestration:** the plain idempotent shard script (adopt). Wrap it in SkyPilot managed jobs for spot recovery across providers, or Modal for one-vendor fan-out (adapt, pick one). Skip Ray Data, NeMo Curator, datatrove and Dask.

**Feature shard format: Parquet with zstd compression.**
- One file per manifest shard.
- Columns:
  - `file_id`, `participant`, `frame_idx`, `t_ms`, `present`;
  - `arkit52: fixed_size_list<float16,52>`, `head_rot: fixed_size_list<float32,3|4>`, `head_trans`, `gaze_yaw_pitch`;
  - `au20: fixed_size_list<float16,20>`, `va`, plus a `source_model_sha` column.
- A sidecar `done.json` per shard.
- By arithmetic, ~432 M frames × ~100 float16 values ≈ 86 GB before compression. It reads with pyarrow, polars or HF `datasets` on the M1 Pro.
- Use WebDataset only for reading raw Seamless media. Do not use MDS, LitData, Lance or Zarr at this scale.

**Licence picture:**
- Clean: MediaPipe (Apache-2.0), Parquet/Arrow and every data-tooling library (Apache/BSD/MIT).
- Non-commercial: Py-Feat v2 weights, UniGaze, LibreFace/OpenFace, all FLAME-based tools (MPI FLAME licence, except FLAME 2023 Open which is CC BY), LAM weights (CC BY-NC), and InsightFace models. Seamless itself is CC BY-NC.
- Everything here fits the project's non-commercial research status. Moving beyond it would leave only MediaPipe as a usable face extractor.

---

### Sources
- https://github.com/google-ai-edge/mediapipe (README; `mediapipe/tasks/python/core/base_options.py`)
- https://huggingface.co/litert-community/MediaPipe-FaceLandmarker
- https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker
- https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker/python
- https://github.com/cosanlab/py-feat (README, LICENSES/PYFEAT-V1.md, PYFEAT-V2.md, DATASETS.md, COMMERCIAL-RETRAINING.md)
- https://huggingface.co/py-feat/face_multitask_v2
- https://github.com/CMU-MultiComp-Lab/OpenFace-3.0 · https://arxiv.org/abs/2506.02891
- https://github.com/TadasBaltrusaitis/OpenFace (OpenFace-license.txt)
- https://github.com/ihp-lab/LibreFace · https://arxiv.org/abs/2308.10713
- https://github.com/CVI-SZU/ME-GraphAU · https://arxiv.org/abs/2205.01782
- https://github.com/georgeretsi/smirk (readme, src/smirk_encoder.py, demo_video.py) · https://arxiv.org/abs/2404.04104
- https://github.com/Pixel-Talk/TEASER · https://arxiv.org/abs/2502.10982
- https://github.com/nlml/sheap · https://arxiv.org/abs/2504.12292
- https://github.com/radekd91/emoca · https://github.com/radekd91/inferno
- https://github.com/yfeng95/DECA (README, decalib/utils/config.py)
- https://github.com/filby89/spectre · https://arxiv.org/abs/2207.11094
- https://github.com/Zielon/MICA · https://github.com/Zielon/metrical-tracker
- https://github.com/ShenhanQian/VHAP · https://github.com/ShenhanQian/GaussianAvatars
- https://github.com/SimonGiebenhain/pixel3dmm · https://arxiv.org/abs/2505.00615
- https://github.com/PeizhiYan/flame-head-tracker
- https://github.com/PeizhiYan/mediapipe-blendshapes-to-flame
- https://github.com/xg-chu/GAGAvatar · https://github.com/xg-chu/GAGAvatar_track
- https://github.com/aigc3d/LAM (README, LICENSE, LICENSE_WEIGHT, lam/models/rendering/flame_model/flame_arkit.py) · https://github.com/aigc3d/LAM_Audio2Expression
- https://github.com/TimoBolkart/FLAME-Universe
- https://flame.is.tue.mpg.de/modellicense.html
- https://github.com/psyai-net/EmoTalk_release
- https://arxiv.org/abs/2601.12736 · https://arxiv.org/abs/2512.17773 · https://arxiv.org/abs/2608.09238 (abstracts)
- https://arxiv.org/pdf/2511.13988 · https://arxiv.org/pdf/2510.25234 (via search results only)
- https://github.com/thohemp/6DRepNet · https://github.com/vitoralbiero/img2pose · https://github.com/choyingw/SynergyNet
- https://github.com/ut-vision/UniGaze · https://arxiv.org/abs/2502.02307
- https://github.com/Ahmednull/L2CS-Net · https://github.com/xucong-zhang/ETH-XGaze
- https://github.com/fkryan/gazelle · https://arxiv.org/abs/2412.09586
- https://github.com/deepinsight/insightface · https://github.com/1adrianb/face-alignment · https://github.com/biubug6/Pytorch_Retinaface · https://github.com/serengil/retinaface
- https://raw.githubusercontent.com/facebookresearch/seamless_interaction/main/README.md
- https://github.com/webdataset/webdataset · https://github.com/mosaicml/streaming · https://github.com/Lightning-AI/litData · https://github.com/huggingface/datasets · https://github.com/lancedb/lance · https://github.com/zarr-developers/zarr-python · https://github.com/google/tensorstore · https://github.com/apache/arrow
- https://github.com/pytorch/torchcodec · https://github.com/dmlc/decord · https://github.com/PyAV-Org/PyAV · https://github.com/NVIDIA/DALI
- https://github.com/ray-project/ray · https://github.com/skypilot-org/skypilot · https://docs.skypilot.ai/en/latest/examples/managed-jobs.html · https://github.com/modal-labs/modal-client · https://modal.com/pricing · https://github.com/dask/dask · https://github.com/huggingface/datatrove · https://github.com/NVIDIA-NeMo/Curator
- PyPI JSON for: py-feat, libreface, openface-test, mediapipe, unigaze, sixdrepnet, face-alignment, insightface, retina-face, webdataset, mosaicml-streaming, litdata, datasets, pylance, zarr, tensorstore, pyarrow, torchcodec, decord, av, nvidia-dali-cuda120, ray, skypilot, modal, dask, datatrove, nemo-curator
- Latest-commit dates: shallow `git clone --filter=blob:none` of each repo listed above, on 2026-12-01.
