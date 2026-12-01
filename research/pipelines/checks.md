# In-container checks

Tools run inside this survey's cloud container (Linux x86-64, 4 CPU threads, no GPU, no paid resources). The numbers say what the tool does, not how fast it is on the operator's M1 Pro. Each entry gives the date, the version and exactly what was run.

## Kokoro 0.9.4 (`kokoro` pip), `KPipeline` with word timestamps (2026-12-01, 08:45Z (before commit 61e4351))

- **Set-up:** fresh venv, Python 3.12, `kokoro==0.9.4`, torch 2.15.0+cpu, `KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')`, voice `af_bella`, `split_pattern=r'(?<=[.!?])\s+'` (one segment per sentence).
- **Timestamps (checked):** each yielded `Result` carries `.tokens`, one per word, each with its phonemes and `start_ts` / `end_ts` in seconds from the segment start. Example: `Hello` `həlˈO` 0.375–0.65 s; `there` `ðˈɛɹ` 0.65–1.25 s. The timings are per word. Per-phoneme durations stay inside the model (`pred_dur`), which is what the project's viseme code needs. The word timings are a ready check on that code.
- **Speed in this container (CPU, first call, warm-up included):** the first sentence (1.55 s of audio) came back after 1.62 s. The whole two-sentence reply (6.12 s of audio) took 2.64 s, a real-time factor of 0.43. Loading the pipeline took 10.9 s. This is not an M1 number.
- **Install trap (checked):** on first use the pipeline downloads and installs spaCy's `en_core_web_sm` 3.8.0 from GitHub releases. An offline Mac install has to supply it in advance, or the first call fails without network. The project's offline-hub rule (engine/output/tts.py) applies to the Hugging Face hub; check whether it also covers this spaCy download.

## wav2arkit_cpu (LAM Audio2Expression as a fused ONNX) on Kokoro speech (2026-12-01, before 08:52Z (commit 19c0070))

- **Model:**
  - `myned-ai/wav2arkit_cpu` (HF, Apache-2.0, last modified 2026-02-22). Its base model `3DAIGC/LAM_audio2exp` is also Apache-2.0 per its card.
  - Files: `wav2arkit_cpu.onnx` (1.9 MB graph) plus `wav2arkit_cpu.onnx.data` (402 MB of external weights). The card's "1.8 MB" is the graph only. Plan for ~0.4 GB on disk and in memory.
- **Set-up:**
  - onnxruntime 1.32.0, CPUExecutionProvider, 4 intra-op threads.
  - Input: Kokoro af_bella audio (24 kHz), resampled to 16 kHz with `scipy.signal.resample_poly(2, 3)`, one whole sentence per call.
  - Graph signature as read from the session: input `audio_waveform` [batch, samples]; output `blendshapes` [1, ceil(30·samples/16000), 52].
- **Speed in this container:**
  - 3.95 s sentence: 0.147 s, 26.8× real time.
  - 2.83 s sentence: 0.117 s, 24.2× real time.
  - 10 s of noise: 0.445 s.
  - The card claims 22× real time (hardware not stated). This is not an M1 number.
- **Output sanity:**
  - Values lie in [0, 0.51].
  - Mean `jawOpen` inside Kokoro's word spans is 0.052, against 0.016–0.021 outside them, so the mouth moves with the speech.
  - The most active channels are `mouthLowerDown{Left,Right}`, `mouthUpperUp{L,R}`, `mouthPucker` and `mouthShrugUpper`. Overall amplitude is modest, so it may need a gain before the LAM head reads clearly. That is a judgement for the rendered face, not made here.
- **What this settles for live-stack item B5:**
  - It runs on CPU through ONNX Runtime with no CUDA port.
  - A sentence-at-a-time call fits inside the time Kokoro already takes to synthesise the sentence.
  - It can be fed the same PCM the page plays.

## MaAI 0.2.28: do its 2-channel models reject the agent's own voice leaking into the mic? (2026-12-01, before 08:52Z (commit 19c0070))

The live-stack survey suggested feeding MaAI the mic as channel 1 and the TTS signal as channel 2, and leaning on the crosstalk-aware `vad` to separate the agent's leaked voice from the user. This check tests that suggestion on synthetic audio.

**Set-up:**
- `pip install maai==0.2.28` (it needs the system `portaudio19-dev` for PyAudio), torch CPU, `MaaiBatch(configs=[{"mode": ..., "lang": "en"}])`, Mimi encoder (`normal-ver2`, the default, 12.5 Hz).
- 34 s of synthetic dialogue built from Kokoro voices: agent `af_bella`, user `am_adam`, both resampled to 16 kHz.
  - Agent speaks 0.5–9.6 s.
  - User speaks 10.2–14.4 s.
  - Agent speaks 14.9–25.8 s, and the user barges in at 17.9–21.6 s.
- Mic = user + echo of the agent + white noise at 0.002.
  - Echo path: 40 ms delay, a 250 ms exponentially decaying random tail (τ = 50 ms, 0.15 relative), a 2-tap low-pass, gain 0.35.
  - Channel 2 = the agent's clean TTS signal.
- This is not a measured room. A real MacBook echo path is unknown here.

**Results (mean per span, channel 1 = user, channel 2 = agent):**

| Model, input | agent alone (0.5–9.6 s) | user alone | agent alone before barge-in | barge-in (overlap) |
|---|---|---|---|---|
| `vad`, clean mic (no echo) | ch1 **0.0002**, ch2 0.83 | ch1 0.80 | ch1 0.00005 | ch1 0.74 |
| `vad`, mic with echo | ch1 **0.83**, ch2 0.84 | ch1 0.80 | ch1 **0.74** | ch1 1.00 |
| `vap` p_now, clean mic | [0.05, 0.95] | [0.90, 0.10] | [0.04, 0.96] | [0.45, 0.55] |
| `vap` p_now, mic with echo | [0.38, 0.62] | [0.90, 0.10] | [0.36, 0.64] | [0.51, 0.49] |
| `bc_det` | ≤ 0.03 everywhere, both inputs | | | |

**Reading:**
- On this echo, MaAI's 2-channel `vad` takes the leaked agent voice as user speech: 0.83, against 0.0002 with a clean mic.
- `vap` shifts about a third of the way towards "user holds the floor" while only the agent speaks.
- So the TTS channel does **not** replace echo cancellation. Its source notes say the crosstalk-aware VAD was made for bleed between human lapel mics. Loudspeaker echo is a different case, and this one synthetic test agrees.
- Each model ran 34 s of audio in about 4.5 s on 4 CPU threads, model loading included.

**MaAI's own canceller (`maai.bleed`, MIT, in the same package):** a 2-pass PBFDAF linear AEC with a 192 ms filter, plus an ERB-band residual suppressor. It is made for lapel-mic bleed, with the partner's mic as the reference. Here the TTS signal was used as the reference.

| Echo path | ERLE, offline `process_pair` (two agent-only stretches) |
|---|---|
| pure delay 10 ms, gain 0.3 | 30.6 / 32.6 dB |
| pure delay 25 / 40 / 80 ms | 31.1 / 29.4 / 29.0 dB (first stretch) |
| 25 ms + reverb tail + low-pass | 14.2 / 15.7 dB |
| 40 ms + reverb tail + low-pass | 3.7 / 7.5 dB |
| 80 ms + reverb tail + low-pass | 1.8 / 4.4 dB |

- The real-time `BleedCanceller` (block 256, latency 448 samples, about 12× real time on CPU) on the 40 ms + tail mic removed 1.0–1.1 dB. After it, `vad` still read 0.82 on the leaked agent voice.
- The user's own speech passed unchanged (−0.06 dB) in every case.
- **Reading:**
  - The canceller works on clean delays.
  - With a reverberant, low-passed path it degrades as the delay grows, and its delay estimate goes wrong (−23.9 ms estimated for 40 ms).
  - It is not a drop-in loudspeaker AEC.
  - The WebRTC AEC3 check (live-stack item B1) is the comparison to make on the same files.

## SwiftF0 0.3.0, pyworld 0.3.5 and Silero VAD 6.3 on the same synthetic audio (2026-12-01, before 08:54Z (commit ada5437))

**Set-up:**
- PyPI `swift-f0==0.3.0` (MIT, uploaded 2026-09-25), `silero-vad==6.3` and `pyworld==0.3.5`, on 1 CPU thread (Silero runs on torch).
- Audio: the 34 s files from the MaAI check. The user voice is am_adam, the agent voice af_bella, 16 kHz.

**SwiftF0:**
- API, read from the installed package: `SwiftF0(threads=…, spin=…)`, `.detect(audio, sample_rate, fmin, fmax)` returning `PitchResult(pitch_hz, confidence, loudness_db, timestamps)` with a 16 ms frame step. There is also `.stream()` / `PitchStream` for live use. The parameter names differ from older examples (`fmin` belongs to `detect`, not the constructor), so pin the version.
- Speed: 68 s of audio in 0.60 s on one thread, 114× real time. Its README claims about 180×; hardware differs.
- Median F0 at confidence > 0.9: user 120.3 Hz, agent 206.4 Hz. That is plausible for a male and a female voice. pyworld's `harvest` gave a user median of 116.2 Hz on the same audio.
- Only 94 of ~260 user frames passed confidence 0.9. The threshold needs tuning against pyworld on real speech.

**pyworld 0.3.5 (the version the project pins):**
- **Install trap:** it does `import pkg_resources`, which fails on a fresh Python 3.12 venv without `setuptools` (`ModuleNotFoundError`). Here it needed `setuptools<81` installed.
- `harvest` ran 8.3× real time on one thread, so SwiftF0 is about 14× faster on this machine.

**Silero VAD 6.3:**
- `get_speech_timestamps`, defaults, 137–168× real time on one thread.
- **Clean user channel:** found (10.5–13.8), (18.1–19.2), (19.3–21.0) against true spans of 10.2–14.4 and 17.9–21.6 s. Onsets are about 0.2–0.3 s late and ends about 0.6 s early with the default padding.
- **Mic with the agent's echo:** five extra segments fall inside the agent-only stretches. Silero, like MaAI, takes echo as speech. That confirms the AEC-first order.

## MediaPipe FaceLandmarker 1.2.3 in Python, VIDEO mode, as the offline extractor (2026-12-01, before 08:55Z (commit 1056417))

**Set-up:**
- PyPI `mediapipe==1.2.3` (Apache-2.0, uploaded 2026-11-11), `opencv-python-headless`, Python 3.12, CPU.
- Model: `face_landmarker.task` downloaded from storage.googleapis.com (`…/float16/latest/`). Its SHA-256, `64184e22…c9ff`, is **the same file** the project already pins in `engine/config/models.lock`.
- Input: MediaPipe's own sample `portrait.jpg` (820×1024), rolled ±12° by a sine over 150 frames, fed with `detect_for_video` at 30 fps timestamps. One still face, so expressions do not change.

**Results:**
- **Install trap:** on a headless Linux box the library fails to load without `libEGL.so.1`. Here it needed `apt-get install libegl1 libgles2 libgl1`. A cloud job's setup script needs the same.
- **Speed:** 150 of 150 frames detected, 12.5 ms per frame on one process, including the rotation warp. That is about 80 frames/s per process on this x86 CPU.
  - Arithmetic, not a measurement of the job: Seamless's ~432 M frames at 32 such processes (~2,560 frames/s) would take about 47 h.
- **Output:**
  - 478 landmarks;
  - 52 blendshape categories, beginning with `_neutral`. MediaPipe's 52 are not ARKit's 52: it has `_neutral` and no `tongueOut`. The project already maps this in `engine/boundary/face_map.py`, which the offline job should import rather than re-implement;
  - a 4×4 transformation matrix.
- **Head pose:** roll recovered from the matrix (`atan2(R10, R00)`) follows the applied roll with correlation 0.999 and slope 1.01.
- **Stability:** the largest blendshape standard deviation across the rotated copies of the same still face was 0.044 (`browDownLeft`). Rotation alone barely moves the expression readout.
- **Not tested here:** expression accuracy, profile views, occlusion, and video decode cost on real Seamless 1080p files.

## Seamless `movement/` (v1) against `movement_v4/` for one file (2026-12-01, before 08:56Z (commit 7ff6399))

**Why:** the project's loader (`engine/dyads/loader.py`, `ALLOW_FIELDS`) already fetches Seamless one feature at a time, from `movement/`. The dataset README's December 2025 news says "Imitator v4 features now available! … improved … facial action units, and new occlusion tracking", served under `movement_v4/` and "being gradually rolled out". The question is whether v4 only adds a mask, or replaces the features.

**Set-up:**
- HTTPS GET of `https://dl.fbaipublicfiles.com/seamless_interaction/improvised/dev/{movement,movement_v4}/{feature}/V00_S0644_I00000129_P0799.npy`.
- Read with `np.load(allow_pickle=False)`.
- One dev file only (5,280 frames, ~176 s at 30 fps).

**Results:**

| Feature | v1 → v4 |
|---|---|
| `FAUValue` (5280, 24) | **differs**, max abs diff 1.94 (on a 0–2 scale) |
| `is_valid` (5280, 1) | **differs**: valid frames 34.1 % in v1, 25.0 % in v4 |
| `alignment_head_rotation` (5280, 3) | **differs**, max abs diff 0.55 (v1 valid range about −0.25…+0.44, radian-like) |
| `gaze_encodings` (5280, 2) | **differs**, max abs diff 2.64 |
| `head_encodings` (5280, 3) | **differs**, max abs diff 45.4 |
| `is_occluded` | v4 only (v1 returns 403); 0 % of frames occluded in this file |

- In both versions, every valid frame has non-zero FAUs. In v4 the zero-FAU frames are exactly the invalid ones in this file.

**Reading:**
- v4 is a re-extraction of every movement feature, not an added mask.
- The project's numbers, ceilings and calibrations computed on `movement/` are **not** interchangeable with v4.
- Moving to v4 means recomputing them, and handling files where v4 is not yet available. The package's `check_movement_v4_availability()` HEAD-probes this.
- Which version is better is not settled by one file.
- This is for the data-preparation session to decide. Note it in the manifest either way, so a job does not mix versions.

## MediaPipe FaceLandmarker on a real Seamless video, through the project's own `face_map.p0` (2026-12-01, 09:02–09:07Z)

**Set-up:**
- File: dev file `V00_S0644_I00000129_P0799`, its `video/*.mp4` (HTTPS from dl.fbaipublicfiles.com) and its `boxes_and_keypoints/keypoints`.
- Model: mediapipe 1.2.3 with the project's pinned `face_landmarker.task` (SHA-256 identical), VIDEO mode, decoded with PyAV, one CPU process.
- Mapping: blendshapes ordered by `engine.boundary.face_map.ARKIT_52` (MediaPipe's `_neutral` dropped, `tongueOut` = 0), then `face_map.p0(bs, M)` and `face_map.euler_deg(M)`, imported read-only from the repository.
- One person, one file. Everything below may not generalise.

**The video:**
- H.264, 1080×1920 portrait, 30 fps, 5,280 frames (176 s), 38.9 MB, so about 0.8 GB per participant-hour.
- It shows the participant **full body, standing**, against a grey wall. The face is about 190×160 px.

**Results:**
1. **The whole frame does not work.** On full frames, FaceLandmarker found a face in **0 %** of frames. Its face detector sees a downscaled whole frame, where this face is too small.
2. **A keypoint crop does.** A square crop of 2.5× the extent of Seamless's own 68 face keypoints (`keypoints[:, 23:91]`, confidence 0.96–0.98), smoothed over frames, found a face in **99.3 %** of frames.
   - Time per frame: decode 2.5 ms, landmarker 8.4 ms.
   - The whole file took 58.9 s, 3.0× real time in one process.
   - `boxes_and_keypoints/boxes` is a pickled object array and was not opened. `keypoints` is a plain (T, 133, 3) float32 array.
3. **`p0` takes the Python output unchanged** and returns the 33-dimensional channel vector `u` with its 23 face and head-gaze channels filled. The voice channels are NaN, as in the live path. Gaze (VG, HG) comes from the eyeLook blendshapes, so it is in the live space, unlike `gaze_encodings`.
4. **Seamless's `is_valid` against a visible face.**
   - `movement/is_valid` marks 34.1 % of frames valid (v4: 25.0 %), always in whole 60-frame (2 s) blocks.
   - MediaPipe tracked 65.2 % of all frames that Seamless marks invalid.
   - Of 12 sampled crops, 11 fell in invalid blocks; 10 of those 11 show a clear, unoccluded face. Frame 3500 has a hand over the mouth, and MediaPipe still returns a face there.
   - Reading: in this file `is_valid` drops many usable frames in 2 s blocks. MediaPipe gives no occlusion flag, so a re-extraction needs its own (for example, hand keypoints near the face from the same `keypoints` array). v4's `is_occluded` was 0 % for this file, including frame 3500.
5. **FAUValue against MediaPipe blendshapes** (Pearson r, 1,800 frames valid in both):

   | Pair | r |
   |---|---|
   | EyesClosed ~ eyeBlink | 0.89 |
   | InnerBrowRaiser ~ browInnerUp | 0.85 |
   | UpperLidRaiser ~ eyeWide | 0.83 |
   | LipCornerPuller ~ mouthSmile | 0.80 |
   | JawDrop ~ jawOpen | 0.74 |
   | BrowLowerer ~ browDown | 0.62 |
   | CheekRaiser ~ cheekSquint | 0.05 |
   | LipPuckerer ~ mouthPucker | 0.04 |
   | LipCornerDepressor ~ mouthFrown | −0.02 |

   - Brows, eyes, smile and jaw agree.
   - Cheek raise, pucker and corner depressor do not agree in this file. Either one extractor misses them, or this person barely moves them.
   - A FAU → ARKit regression (option b of A1) would be weak on those channels.
6. **`movement/alignment_head_rotation` units and axes** (600 valid frames, against `face_map.euler_deg` on MediaPipe's matrix):

   | Column | MediaPipe angle | Slope (deg per unit) | Offset | r |
   |---|---|---|---|---|
   | 0 | pitch | 59.3 | −5.6° | 0.90 |
   | 1 | yaw | 53.8 | +4.4° | 0.96 |
   | 2 | roll | 61.1 | −0.2° | 0.99 |

   - The columns are **[pitch, yaw, roll] in radians** (180/π = 57.3), with the same signs as the project's own Euler convention on MediaPipe's transform.
   - This answers `engine/dyads/loader.py`'s note "signs not yet confirmed; units radian-like" for this file. The camera here is Seamless's, so it says nothing about the operator's camera.

## The MediaPipe-on-Seamless check on five more files (2026-12-01, 09:09–09:13Z)

**Set-up:**
- The same pipeline as the entry above, but every 3rd frame only.
- Whole-frame detection tried on 10 frames per file, in IMAGE mode.
- Files: dev-split files with `has_imitator_movement=1`, picked at random (seed 1): three naturalistic, one improvised, plus the partner of the first file (`P0299A`, a letter-suffixed id).
- Videos were deleted after each file.

| File | Frames | Size | Median face height | Whole-frame detection | Crop detection | `is_valid` (v1) | MediaPipe on invalid frames | Head r (pitch, yaw, roll) | Slopes, deg/unit |
|---|---|---|---|---|---|---|---|---|---|
| naturalistic V00_S0526_I00000307_P0672 | 4,980 | 43.9 MB | 144 px | 0/10 | 100.0 % | 96.4 % | 100 % | 0.95, 0.93, 1.00 | 71, 49, 61 |
| naturalistic V00_S1045_I00000605_P1067 | 7,500 | 37.7 MB | 133 px | 0/10 | 100.0 % | 96.8 % | 100 % | 0.94, 0.98, 0.99 | 58, 48, 57 |
| naturalistic V00_S0554_I00000501_P0467 | 2,640 | 17.3 MB | 165 px | 0/10 | 99.5 % | **6.8 %** | 99.5 % | 0.77, 0.99, 1.00 | 34, 43, 60 |
| improvised V00_S0809_I00000307_P0947 | 9,180 | 67.0 MB | 139 px | 0/10 | 99.9 % | 99.3 % | 85.0 % | 0.95, 0.98, 0.98 | 56, 48, 59 |
| improvised V00_S0644_I00000129_P0299A | 5,280 | 32.7 MB | 149 px | 0/10 | 99.6 % | 97.7 % | 82.5 % | 0.97, 0.98, 1.00 | 61, 49, 62 |
| (first check) improvised …P0799 | 5,280 | 38.9 MB | ~190 px wide | 0 % | 99.3 % | 34.1 % | 65 % of all frames | 0.92, 0.96, 0.99 | 59, 54, 61 |

**Reading:**
- **The crop is always needed and always works.** All six videos are 1080×1920 portrait with faces of 133–190 px. Whole-frame detection failed on all of them. The keypoint crop found the face on 99.3–100 % of frames.
- **`is_valid` varies by file, not systematically.** Four of six files are 96–99 % valid. One is 34 % and one is 7 %, and in both MediaPipe tracks nearly every frame. The earlier "roughly three times the usable data" holds only for such files. Across the set, the gain depends on how many files have low `is_valid`, which this sample cannot say.
- **The head axes hold.** `alignment_head_rotation` is [pitch, yaw, roll] in radians, with r ≥ 0.93 for yaw and roll in every file. Pitch is 0.77–0.97, and its slope varies (34–71 deg/unit).
- **The yaw slope is consistently below 57.3** (43–54). Either MediaPipe's yaw under-reads relative to Seamless, or the reverse. Calibration per person absorbs a constant gain.
- **Bitrate:** 0.47–0.80 GB per participant-hour across these files.

## WebRTC AEC3 (livekit 1.3.0) on the Kokoro echo files, then MaAI and Silero (2026-12-01, 09:14Z)

**Set-up:**
- The 34 s files of the MaAI check: a 40 ms delay, a reverberant tail and a low-pass on the echo, where `maai.bleed` removed only 1–8 dB.
- AEC: `livekit==1.3.0` `rtc.AudioProcessingModule(echo_cancellation=True)`, 16 kHz int16, 10 ms frames. Reference = the agent's clean TTS signal via `process_reverse_stream`, `set_stream_delay_ms(0)`.
- The output was shifted by AEC3's 8 ms processing delay, as measured by the renderer/AEC note (adopt-renderer-aec.md).
- Then MaAI `vad` and `vap` (en, Mimi), with the cleaned mic as channel 1 and the TTS signal as channel 2, and Silero 6.3 on the cleaned mic.

**Results:**
- **AEC3:**
  - Echo removed: 28.8 dB and 31.4 dB on the two agent-only stretches.
  - User-only speech passed at −0.2 dB.
  - Speed: 34 s in 0.24 s on one container CPU.
  - During the barge-in (user over agent), the user's component in the output, projected on the clean user signal, is **−13.6 dB**. AEC3's suppressor cuts the user's voice during double-talk. This matches the renderer/AEC note's synthetic double-talk results (−15 to −16 dB for a user under a loud echo).

| MaAI on | `vad` ch1, agent alone | `vad` ch1, agent alone before barge-in | `vad` ch1, barge-in | `vap` p_now, agent alone |
|---|---|---|---|---|
| clean mic (no echo) | 0.0002 | 0.00005 | 0.74 | [0.05, 0.95] |
| mic with echo | 0.83 | 0.74 | 1.00 | [0.38, 0.62] |
| **mic after AEC3** | **0.002** | **0.00005** | **0.44** | **[0.04, 0.96]** |

- **Silero after AEC3:**
  - The false segments during the agent's speech are gone.
  - The first user turn is found (10.5–13.7 s).
  - The barge-in comes back only as fragments (18.7–19.0, 19.3–19.8, 20.2–20.9 s).

**Reading:**
- On this echo path, AEC3 is what makes MaAI and Silero usable: the agent's own voice no longer reads as the user.
- What remains hard is barge-in itself. During double-talk the user's voice is attenuated and MaAI's `vad` falls from 0.74 to 0.44.
- Options, none tested here:
  - a lower interrupt threshold while the agent speaks;
  - Kyutai STT's semantic VAD on the AEC output (as Unmute does);
  - LiveKit-style "pause, then resume if no words follow".
- Synthetic echo; the real MacBook path is unmeasured.

## Kyutai STT words and end-of-turn head as the barge-in signal, with and without AEC3 (2026-12-01, 09:16–09:19Z)

**Set-up:**
- PyPI `moshi==0.2.13` (PyTorch, CPU, float32), checkpoint `kyutai/stt-1b-en_fr-candle` (CC-BY-4.0). This is the repo that carries the extra VAD heads; its `stt_config` reads `audio_delay_seconds` 0.5, `audio_silence_prefix_seconds` 0.0.
- `LMGen(temp=0)`, `step_with_extra_heads` per 80 ms Mimi frame, as in Kyutai's `stt_from_file_pytorch.py`. `heads[2]` is the end-of-turn probability their scripts threshold at 0.5.
- Same 34 s synthetic files as the MaAI and AEC3 checks:
  - user's clean voice alone;
  - mic with the agent's echo (40 ms, reverberant);
  - that mic after livekit AEC3.
- Word times below are emission time minus the model's 0.5 s delay. The barge-in starts at 17.9 s (Kokoro adds ~0.4 s of leading silence).
- Speed: 53–75 s per 34 s file on 4 container CPU threads. The project runs the MLX build on the Mac, so this is not its speed.

**Results:**

| Mic | Words emitted | End-of-turn head: during barge-in / 0.5 s after it ends |
|---|---|---|
| user clean | "Really, I always thought it was just the moon pulling the water around." (10.8–13.7 s) and "Wait, wait, sorry, can I ask something about the bathtub?" (18.4–20.9 s) | 0.26 / 0.88 |
| mic with echo, no AEC | **the agent's whole speech as user words** ("I was reading about tides this morning …", 1.1–9.1 s, 15.7–25.2 s), interleaved with the user's words | 0.02 / 0.00 |
| mic after AEC3 | exactly the user's words, at the same times as clean (barge-in "Wait, wait, sorry. Can I ask something about the bathtub?" 18.5–20.9 s); no agent words | 0.25 / 0.85 |

**Reading:**
- After AEC3, Kyutai STT recovered the barge-in completely, even though AEC3 attenuated the user's voice there by ~14 dB. MaAI's `vad` fell to 0.44 there, and Silero saw only fragments.
- Its end-of-turn head behaves as on clean audio.
- Without AEC, it transcribes the agent's own voice as the user, and the end-of-turn head collapses during the agent's speech.
- So the barge-in gate can be "Kyutai words on the AEC3 output", with the end-of-turn head for yielding back, as Unmute does. It still needs AEC in front.
- On a real MacBook echo path (unmeasured), AEC residue could differ.

## What Seamless's `gaze_encodings` measure, against MediaPipe gaze and head channels (2026-12-01, 09:19–09:22Z)

**Set-up:**
- Two more dev files: improvised `V00_S0809_I00000307_P0947` and naturalistic `V00_S1045_I00000605_P1067`. For P0799 only correlations were computed (it is the file of the first entry).
- The same keypoint-crop MediaPipe pipeline, every 3rd frame, through `face_map.p0`.
- On Seamless-valid frames, each `movement/gaze_encodings` column was fitted by least squares on p0's VG (eye up − down), HG (eye left − right), HP (head pitch) and YAW, with an intercept.

**Results:**

| File | Column | R² | VG | HG | HP | YAW |
|---|---|---|---|---|---|---|
| improvised P0947 | `[0]` | 0.54 | 0.04 | **−0.80** | −0.18 | **−0.76** |
| improvised P0947 | `[1]` | 0.62 | **0.55** | 0.02 | **−0.53** | 0.11 |
| naturalistic P1067 | `[0]` | **0.02** | 0.35 | −0.25 | 0.13 | −0.62 |
| naturalistic P1067 | `[1]` | 0.55 | **0.69** | 0.06 | **−0.69** | 0.15 |

- P0799, correlations only: `[0]` with VG 0.44 and HG −0.16; `[1]` with VG 0.53 and HP −0.39.

**Reading (three people, moderate fits):**
- `gaze_encodings[1]` is a **vertical gaze** signal. It rises with eyes-up (VG) and with head pitch at the opposite sign, in every file. So it looks like gaze direction including the head, not eye-in-head.
- `gaze_encodings[0]` is a **horizontal** signal, opposite in sign to the project's HG and YAW, in one file. In the naturalistic file it is unexplained (R² 0.02).
- This partly answers `engine/dyads/loader.py`'s "axes are not yet confirmed": column 1 is vertical, column 0 probably horizontal, and both mix eye and head.
- Where gaze matters, MediaPipe's eyeLook-based VG/HG (the live definition) is the consistent choice.

## An occlusion flag from Seamless's hand keypoints, for the MediaPipe route (2026-12-01, 09:24Z)

**Set-up:**
- File P0799 (the file of the first MediaPipe entry), `boxes_and_keypoints/keypoints` (COCO-WholeBody, 133 points).
- A frame is flagged when ≥ 3 hand points (indices 91–132) with confidence > 0.3 fall inside the box of the 68 face points (indices 23–90, confidence > 0.3).

**Results:**
- 51 of 5,280 frames flagged (1.0 %), in three runs: 3337–3354, 3487–3515 (including frame 3500, the hand-over-mouth frame of the first entry, with 17 hand points inside) and 3814–3817.
- Of 6 flagged frames viewed, 5 show a hand over the mouth or chin. The 6th (3817) shows a blurred hand rising in front of the chin, a borderline case.
- `movement_v4/is_occluded` flags 0 frames in this file.

**Reading:**
- The rule catches the visible hand-over-face episodes this file has, at a 1 % flag rate, and MediaPipe needs it because it returns a face regardless.
- Its recall over all occlusions (hair, objects, turned-away faces) is unknown. One file.
- v4's own occlusion flag missed these frames.

## FAUValue against MediaPipe blendshapes across five people, and three dead FAU columns (2026-12-01, 09:26–09:30Z)

**Set-up:**
- Four more dev files: P0947, P1067, P0672 and P0299A. The keypoint-crop MediaPipe pipeline, every 3rd frame. Pearson r on Seamless-valid frames between a FAUValue column (v1) and the mean of the matching blendshapes.
- Per-column standard deviations over valid frames, for those four files and for P0799 (v1 and v4).
- For P0799, the FAU column that best matches each blendshape group.

**Results:**

| FAU ~ blendshape | P0947 | P1067 | P0672 | P0299A | P0799 (first entry) |
|---|---|---|---|---|---|
| EyesClosed ~ eyeBlink | 0.90 | 0.87 | 0.89 | 0.93 | 0.89 |
| OuterBrowRaiser ~ browOuterUp | 0.89 | 0.79 | 0.75 | 0.91 | — |
| LipCornerPuller ~ mouthSmile | 0.92 | 0.84 | 0.95 | 0.92 | 0.80 |
| InnerBrowRaiser ~ browInnerUp | 0.96 | 0.88 | 0.68 | 0.78 | 0.85 |
| JawDrop ~ jawOpen | 0.58 | 0.60 | 0.57 | 0.81 | 0.74 |
| BrowLowerer ~ browDown | 0.56 | 0.47 | 0.46 | 0.77 | 0.62 |
| ChinRaiser ~ mouthShrugLower | 0.32 | 0.77 | 0.55 | 0.55 | — |
| LipCornerDepressor ~ mouthFrown | 0.89 | 0.71 | 0.13 | 0.73 | −0.02 |
| UpperLidRaiser ~ eyeWide | 0.24 | 0.20 | 0.44 | 0.70 | 0.83 |
| CheekRaiser ~ cheekSquint | 0.14 | −0.25 | 0.61 | 0.18 | 0.05 |
| LipPuckerer ~ mouthPucker | 0.19 | 0.23 | 0.61 | 0.17 | 0.04 |
| LipStretcher ~ mouthStretch | 0.17 | 0.34 | −0.09 | 0.26 | — |
| Dimpler ~ mouthDimple | 0.12 | 0.04 | 0.17 | 0.44 | — |
| NoseWrinkler ~ noseSneer | −0.37 | −0.33 | −0.09 | −0.18 | — |
| LipPressor ~ mouthPress | undefined (FAU constant) | undefined | undefined | undefined | undefined |

**Dead columns:**
- Over valid frames, FAUValue columns **16 LipFunneler, 17 LipTightener and 18 LipPressor have std ≤ 0.001 in every file**: all five v1 files and P0799's v4.
- Columns 12 (LowerLipDepressor) and 19 (LipsParts) are identical, as `engine/dyads/reduce.py` already notes.
- LipCornerDepressor (11) varies little: std 0.002–0.084.

**Names:**
- In P0799, the best-matching FAU column for jawOpen is JawDrop (0.74), for mouthSmile LipCornerPuller (0.80), for eyeWide the brow and lid raisers (0.83–0.90), and for eyeSquint LidTightener (0.65).
- So the README's column names hold for the robust channels.
- Mouth-detail groups (pucker, press, stretch, cheekSquint) match no column clearly.

**Reading:**
- **Agree across people** (r ≥ 0.46 in every file): eyes closed, both brow raisers, smile, jaw, brow lowerer. These are the channels where Seamless's FAUs and the live MediaPipe space can be mapped onto each other.
- **Vary by person:** corner depressor, chin raiser, lid raiser.
- **Do not agree:** cheek raise, pucker, stretch, dimple, nose wrinkle.
- **For the data-preparation session:** the engine's `AU_MAP` maps **FUN (LipFunneler) and LPR (LipPressor)**, which are constant in the released data. Those two channels carry nothing from Seamless (v1 or v4). Re-extraction with MediaPipe (`mouthFunnel`, `mouthPress`) is the only way to get them.

## mlx-audio 0.6.9 `KokoroPipeline` against `kokoro` 0.9.4: same word timings? (2026-12-01, 09:34–09:36Z)

**Set-up:**
- PyPI `mlx[cpu]==0.32.5` (MLX's Linux CPU build; uploaded 2026-11-25) and `mlx-audio==0.6.9` (2026-11-30). Model `mlx-community/Kokoro-82M-bf16`.
- `KokoroPipeline(lang_code='a', model=load_model(repo), repo_id=repo)`, voice af_bella. The same text and sentence split as the `kokoro` pip check at the top of this file.

**Results:**
- **Install:** `misaki` is not installed with mlx-audio. The pipeline raises `ImportError` until `pip install "misaki[en]"` (0.9.4). Like `kokoro` pip, its first run downloads spaCy `en_core_web_sm` 3.8.0 from GitHub.
- **Timings:** identical to `kokoro` 0.9.4 on every token printed. For example, "Hello" 0.375–0.65, "there" 0.65–1.25, "thinking" 0.675–1.025, "you" 1.425–1.5875, and the same segment lengths (1.55 s and 4.58 s). The pipelines share `join_timestamps` (pred_dur × 600 samples at 24 kHz) per its source.
- **Speed:** on MLX's x86 CPU build, 6.12 s of audio took 160 s (first sentence 42 s). That is not meaningful for Apple Silicon, where MLX uses the GPU. The M1 Pro speed is still to be measured on the Mac.

**Reading:**
- Swapping `engine/output/tts.py`'s backend to mlx-audio keeps the timings the viseme code relies on.
- The Mac install must add `misaki[en]` and pre-supply the spaCy model.
