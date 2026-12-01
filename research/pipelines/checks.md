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

## Ming-3.0-tts-0.5B on CPU: three sentences, `[Laughter]`, `[Sigh]`, `[Breathing]` (2026-12-01, 09:23–09:41Z)

**Set-up:**
- Code: `git clone --depth 1 https://github.com/inclusionAI/Ming-3.0-tts`, commit `c88c023` (2026-11-19T17:30+08:00). Weights: HF `inclusionAI/Ming-3.0-tts-0.5B` (lastModified 2026-11-19). `model.safetensors` is 2.8 GB; `campplus.onnx` (the speaker-embedding model) is 27 MB.
- Environment: uv venv, Python 3.12, the repo's `requirements.txt` pins:
  - torch 2.6.0 / torchaudio 2.6.0. The PyPI wheel is the CUDA 12.4 build, run here on CPU.
  - transformers 4.46.3, accelerate 1.3.0, diffusers 0.33.0, x_transformers 2.9.2, onnxruntime 1.32.0, soundfile 0.12.1.
  - No `pynini`, so `text_normalization=False`. No flash-attn: the repo falls back to SDPA itself.
- 4 CPU threads, no GPU.
- **CPU blocker (checked):**
  - `MingTTS(..., device="cpu")` is accepted. But `modeling_bailingmm.py` hard-codes `torch.autocast(device_type='cuda', dtype=torch.bfloat16)` at lines 406, 496 and 530. On a machine without CUDA that autocast is switched off.
  - The first `generate` then fails with `RuntimeError: mat1 and mat2 must have the same dtype, but got Float and BFloat16`.
  - Workaround: my script replaces `torch.autocast` so that `'cuda'` becomes CPU bf16 autocast. No repository file was edited.
  - With the workaround, the first audio came about 3 minutes after the clone.
- Calls (the card's Python API):
  - Cloning: `MingTTS(model_dir, device="cpu", text_normalization=False).synthesize(task="TTS", language_id="English", text=…, prompt_wav_path=<Kokoro af_bella clip, 6.275 s>, prompt_text=<its transcript>, use_spk_emb=True)`. Defaults: `cfg=2.0`, `sigma=0.25`, `temperature=0.0`. Seed set with `torch.manual_seed`.
  - Second voice: the README's built-in voice, `task="IP", controls={"ip": "US_Emma"}, use_zero_spk_emb=True`.
- Tag syntax per the repo cookbook (`cookbooks/instruction_en.md`): inline, case-sensitive, brackets included, "routed around text normalization".
- Analysis of the outputs (16 kHz):
  - faster-whisper 1.2.1 `small.en` (int8) with word timestamps;
  - Silero VAD 6.3 (defaults);
  - SwiftF0 0.3.0 (60–600 Hz);
  - RMS in 40 ms bins, in dB relative to the median speech level;
  - Qwen3-ForcedAligner word times on the transcript with the tags removed (next entry).
- Scripts:
  - `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/scripts/ming_run.py`
  - `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/scripts/analyze_nv.py`
  - `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/scripts/gap_profile.py`
- WAVs (not committed):
  - `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/out/ming_*.wav` (cloned voice);
  - `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/out/ip/ming_*.wav` (US_Emma).

**Results: speed and format**
- Output: 44.1 kHz mono. One decode step is 80 ms of audio (hop 882 × patch 4 in `config.json`).
- Load: 0.93–1.26 s, with the weights already in the page cache. Peak RSS during load plus one sentence: **3.6 GB**.
- Timings on an idle CPU:

| Sentence | Audio | Synthesis | RTF |
|---|---|---|---|
| plain, "I was just thinking about what you said this morning." | 2.40 s | 7.87 s | **3.28** |
| "Oh no, [Laughter] that is the funniest thing I have heard all week." | 4.10 s | 12.41 s | **3.03** |
| US_Emma, five sentences | 3.3–4.3 s | — | 2.96–3.24 |

- The first run shared the CPU with another process and gave RTF 23.6–25.5. Its WAVs were **bit-identical** to the idle-CPU run, so a fixed seed gives deterministic output.
- This is x86 CPU through PyTorch, not the M1/MLX path.

**Results: reliability with the cloned prompt**
- With the Kokoro af_bella clip as the cloning reference, **11 of 16 generations stopped after 4 steps**. Each returned 0.3 s of digital silence (−95 dB; Whisper hallucinated "You").
- The rule is `stop_head` probability > 0.5 and `step > 3` (`modeling_bailingmm.py:440`).

| Text (cloned af_bella voice) | Seeds | Result |
|---|---|---|
| plain | 0 | ok |
| `Oh no, [Laughter] that is…` | 0 | ok |
| `Well, [Sigh] I suppose we will have to start all over again.` | 0 / 1 | fail / ok |
| same text, no tag | 0 | ok |
| `Okay. [Breathing] Let me try to explain it one more time.` | 0–4 | 5 × fail |
| `Okay, [Breathing] let me…` (comma) | 0 | fail |
| `Okay. Let me try…` (**no tag**) | 0 | fail |
| `Let me try to [Breathing] explain it one more time.` | 0 | ok |
| `I know, I know. [Sigh] We will have to start all over again.` | 0–2 | 3 × fail |
| `I know, I know, [Sigh] we will…` (comma) | 0 | fail |

- With the built-in voice `US_Emma`, **all five texts produced full sentences**. That includes `Okay. [Breathing] …`, `I know, I know. [Sigh] …` and `Well, [Sigh] …`, all of which failed with the cloned prompt.
- A float32 trial (my own patch) stopped early on every text, the plain one included. So it tests my patch, not the model, and is not evidence either way.
- The cause is unresolved. It is either this prompt (a Kokoro clip as the reference) or the bf16-on-CPU path.

**Results: did the tag produce a non-speech event?** All times are in seconds within each file. "Gap" means the span between the Qwen-aligned words on either side of the tag.

| Output | Gap (Qwen) | What is in the gap (energy / pitch) | Silero VAD | Whisper |
|---|---|---|---|---|
| cloned, `[Laughter]` | no → that, 0.56–1.76 (1.20 s) | **Event 0.92–1.52 (0.60 s).** 0.16 s of unvoiced aspiration (centroid 2.7–3.0 kHz), then two voiced pulses at 1.12–1.16 and 1.28–1.32 (f0 ≈ 210–250 Hz, up to +6.7 dB above speech), then a breathy tail. Envelope modulation peaks at 5.8 Hz. About 0.36 s of silence before it and 0.24 s after. | counts it as speech (0.9–1.6) | exact words; the laugh is omitted |
| cloned, `[Sigh]` (seed 1) | Well → I, 0.56–1.20 (0.64 s) | **Event 0.88–1.04 (0.16 s)**: loud (+5.6 dB), voiced at f0 ≈ 180–195 Hz, then a high-centroid tail. Silence on both sides. | misses it | exact words |
| cloned, same text without tag | Well → I, 0.40–0.72 (0.32 s) | no bin above −35 dB; decay only | — | exact words |
| cloned, `[Breathing]` (mid-sentence) | to → explain, 0.64–1.52 (0.88 s) | **Event 1.08–1.28 (0.20 s)**: unvoiced noise at −30 to −34 dB below speech, centroid ≈ 3 kHz, no f0 | misses it | stretches "explain" over 0.64–1.78 |
| US_Emma, `[Laughter]` | no → that, 0.72–1.60 | **Event 0.92–1.52 (0.60 s)**: aspirated onset, one voiced pulse at 1.08–1.16 (f0 230–310 Hz), unvoiced breathy part 1.28–1.48. Envelope modulation 5.7 Hz. | merged into speech (0.9–4.0) | laugh omitted |
| US_Emma, `Well, [Sigh] I suppose` | Qwen: Well 0.08–0.48, **"I" 0.72–1.12**, gap 1.12–1.44 | **Event 0.72–1.04 (0.32 s)**: voiced, f0 **falling 234 → 173 Hz**, +4 dB. The real "I" is the voiced stretch at about 1.30–1.42 (227 Hz). | speech | **"Well, hi. I suppose"**: the sigh heard as "hi" |
| US_Emma, `I know, I know. [Sigh] We…` | know → We, 1.28–2.08 (0.80 s) | **Event 1.68–1.96 (0.28 s)**: voiced onset (f0 ≈ 255 → 223 Hz), then unvoiced decay (centroid 2.1–2.4 kHz) | speech | exact words |
| US_Emma, `Okay. [Breathing] Let me` | Okay → Let, 0.64–1.04 (0.40 s) | **The whole gap is unvoiced noise** at −27 to −33 dB below speech. The same text without the tag has the same 0.64–1.04 gap at −40 to −50 dB, so the tag adds about 0.35 s of breath noise 12–15 dB above the pause. | not speech | exact words |

**Licence:**
- Code: MIT (repo `LICENSE`, "Copyright (c) 2025 inclusionAI"). `LEGAL.md` only says the Chinese code comments govern.
- Weights: MIT (HF card metadata `license: mit`; the HF repo carries the same MIT `LICENSE`).
- `campplus.onnx` (CAM++, credited in the card's acknowledgements) has no separate licence statement in the repo **(unverified)**.

**Reading:**
- **Each tag that ran produced a measurable non-speech event at the tag position:**
  - `[Laughter]`: about 0.6 s of aspiration plus voiced "ha" pulses at about 6 Hz.
  - `[Sigh]`: a 0.16–0.32 s voiced exhale. In US_Emma it has a falling pitch. It is short and voiced, not a long breathy sigh. Whether it *sounds* like a sigh was not judged here **(unverified)**.
  - `[Breathing]`: a quiet unvoiced burst, 30 dB below speech.
- **No single off-the-shelf detector marks these events.** Whisper ignores laughs, once heard a sigh as "hi", and stretches a word over a breath. Silero counts laughs as speech and misses breaths and short sighs. Aligner gaps plus energy and voicing locate them (see the next entry), but telling laugh from sigh from breath still needs a classifier.
- **Cloning the project's own af_bella clip failed 11 of 16 times on this CPU path.** It failed even on one text without a tag. The built-in voice did not fail. Before adopting Ming, test cloning on the Mac's MLX port with the real reference clip.
- Speed here is RTF about 3 on x86 PyTorch CPU, which says little about MLX on the M1. The mlx-community card states RTF 0.39 (8-bit, M4 Pro).

## Word aligners on Kokoro audio against Kokoro's own word timings: Qwen3-ForcedAligner, MFA, wav2vec2-espeak CTC, MMS_FA (2026-12-01, 09:28–09:41Z)

**Set-up:**
- Reference: Kokoro 0.9.4 (`KPipeline(lang_code='a')`, voice `af_bella`, `split_pattern=r'\n+'`), word `start_ts`/`end_ts` from `Result.tokens`. Three sentences, 47 words:
  - k1, the d3 file: "Well, I suppose that is one way to look at it. Honestly, I didn't expect you to say that!" (6.275 s);
  - k2: "The weather turned cold last night, so we stayed inside and read a book." (4.8 s);
  - k3: "Do you remember the little cafe near the station? It closed in March, sadly." (5.3 s).
- **Qwen3-ForcedAligner-0.6B:**
  - PyPI `qwen-asr==0.0.6` (Apache-2.0, uploaded 2026-01-30). It pins `transformers==4.57.6` and `accelerate==1.12.0`, which clash with Ming's `transformers==4.46.3`, so it needs its own venv.
  - torch 2.9.1+cpu.
  - Call: `Qwen3ForcedAligner.from_pretrained(<HF Qwen/Qwen3-ForcedAligner-0.6B>, dtype=torch.float32, device_map="cpu").align(audio=(array, sr), text=…, language="English")`, as on the model card except for CPU and float32.
- **Montreal Forced Aligner 3.4.5** (MIT):
  - micromamba 2.10.0, `micromamba create -c conda-forge montreal-forced-aligner=3.4.5 python=3.12`, which pulls kaldi 5.5.1172 and kalpy 0.10.6.
  - `mfa model download acoustic english_us_arpa` failed in this container: it fetches from GitHub, which is blocked here, not on the Mac.
  - The same model is on HF as `MontrealCorpusTools/english_us_arpa` (`acoustic/` and `dictionary/` folders; card licence **CC-BY-4.0**, lastModified 2026-06-09). MFA accepted the folder paths.
  - Command: `mfa align --clean -j 4 --output_format json <corpus of 16 kHz wav + .lab> <…/dictionary/english_us_arpa.dict> <…/acoustic> <out>`.
- **wav2vec2 espeak CTC:**
  - `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (Apache-2.0), transformers `Wav2Vec2ForCTC`.
  - Per-word espeak-ng `en-us` phonemes via `phonemizer-fork` 3.3.2 and `espeakng_loader` 0.2.4 (GPL; phonemizer's exact licence not checked **(unverified)**).
  - `torchaudio.functional.forced_align` and `merge_tokens` (torchaudio 2.9.1). A word runs from its first phone's start to its last phone's end.
- **MMS_FA:** `torchaudio.pipelines.MMS_FA` (CC-BY-NC 4.0), the same method as the d3 check. It reproduced d3's k1 numbers exactly: mean start offset 68.2 ms.
- Scripts: `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/scripts/{kokoro_gen,align_qwen,align_w2v,align_mmsfa,mfa_convert,summarize}.py`.
- Outputs: `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/out/{qwen,mfa,w2v,mmsfa}_kokoro.json`.

**Results:** all four aligners matched all 47 words. Offsets are aligner minus Kokoro, in ms.

| Aligner | Start: mean (signed) | mean \|·\| | median \|·\| | max \|·\| | late / early / equal | within 33 ms (one 30 Hz frame) | After subtracting its median offset: mean \|·\|, max, within 33 ms | Interior word ends (n = 38, words not before punctuation): mean, mean \|·\|, max |
|---|---|---|---|---|---|---|---|---|
| **MFA 3.4.5, english_us_arpa** | **+23.4** | **26.1** | 25 | **70** | 40 / 4 / 3 | **74 %** | 25 ms → 15.5, 57, 85 % | +22.1, 23.2, 60 |
| Qwen3-ForcedAligner-0.6B | +29.6 | 35.2 | 33 | 100 | 33 / 10 / 4 | 51 % | 33 ms → **27.5**, 67, 68 % | +29.5, 36.3, 100 |
| wav2vec2-xlsr-53-espeak + forced_align | +63.5 | 63.5 | 58 | 116 | **47 / 0** / 0 | 2 % | 58 ms → 15.0, 58, 91 % | +0.1, 25.8, 104 |
| MMS_FA | +63.1 | 63.1 | 60 | 137 | **47 / 0** / 0 | 4 % | 60 ms → 16.0, 77, 89 % | +11.7, 23.9, 104 |

- **Word ends including phrase-final words:** mean |·| 55–68 ms for every aligner, max 275–445 ms. Kokoro's word end includes the following pause; for "it", Kokoro ends at 3.150 s and the aligners end between 2.83 and 2.88 s.
- **Qwen's output grid:** every timestamp is a multiple of **80 ms**. `config.json` has `timestamp_segment_time: 80`, and the code multiplies the predicted class by it. Two words came out with zero length ("to" 5.12–5.12, "a" 3.84–3.84).
- **Speed and memory (CPU, 4 threads):**
  - Qwen: load 4.3 s; 0.45–1.04 s per 5–6 s sentence warm (the first call took 8.0 s); peak RSS **5.9 GB** in float32. bf16 on CPU was not tried.
  - MFA: 22.5 s for all eight files, set-up included. It used one job, because the corpus has one speaker.
  - wav2vec2-espeak: 4.1–4.4 s per sentence.

**Reading:**
- **On Kokoro audio, MFA is the most accurate as it stands.** Three quarters of word starts fall within one 30 Hz frame, with a +23 ms bias.
- **The two CTC aligners lag by a nearly constant 58–60 ms.** Every start was late. After subtracting that offset they are as tight as MFA (15–16 ms), and their interior word ends need no correction. A fixed offset calibrated on Kokoro, as the survey suggested, does work.
- **Qwen3-ForcedAligner is limited by its 80 ms grid.** Even after offset correction it is the least precise here (27.5 ms mean, 68 % within a frame). Its stated 37.5 ms English AAS is about what an 80 ms grid allows **(inference)**.
- **Consequence for the survey:** for a 30 Hz viseme track on TTS audio, Qwen should not be the default word-timing source. MFA, or wav2vec2-espeak with a −58 ms correction (Apache weights, phone-level, inside the PyTorch stack), is tighter. Qwen's advantage shows on audio with non-speech events (next entry).
- Three sentences, one voice, 47 words.

## The aligners around Ming's non-speech events (2026-12-01, 09:32–09:40Z)

**Set-up:**
- Ming outputs from the first entry, resampled to 16 kHz, with tags removed from the transcript. Same aligner settings as above.
- Event spans are from the energy and voicing profile in the first entry. MFA and wav2vec2 were run on the cloned-voice outputs only; Qwen also on US_Emma.
- Outputs: `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/out/{qwen,mfa,w2v}_ming.json` and `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d4/out/qwen_ip.json`.

**Results** (the word before the event and the word after it, in seconds):

| Output, event span | Qwen3-ForcedAligner | MFA | wav2vec2-espeak |
|---|---|---|---|
| cloned laughter, event 0.92–1.52 | no –0.56 · that 1.76– | no –0.56 · **"that" 1.13–1.39 (on the two laugh pulses)**, "is" stretched to 1.79–2.06 | no –0.34 · that 1.79– |
| cloned sigh, event 0.88–1.04 | Well –0.56 · I 1.20– | Well –0.55 · I 1.22– | well –0.46 · i 1.25– |
| cloned breathing, event 1.08–1.28 | to –0.64 · explain 1.52– | to –0.68 · explain 1.49– | to –0.58 · explain 1.51– |
| US_Emma laughter, event 0.92–1.52 | no –0.72 · that 1.60– | not run | not run |
| US_Emma sigh, event 0.72–1.04 | **"I" 0.72–1.12 (on the sigh)**, real "I" about 1.30 | not run | not run |
| US_Emma sigh2 and breathing | event left in the gap | not run | not run |

**Reading:**
- **Mostly, the aligners leave a tagged event in the gap between words.** The pattern "gap ≥ ~0.3 s + energy above the pause floor = event" found every event here.
- **Two failure cases:**
  - MFA put a word onto a voiced laugh. The CTC aligner and Qwen did not.
  - Qwen put a short word ("I") onto a voiced, falling-pitch sigh that Whisper also heard as "hi".
- **What this means for the viseme track:**
  - Expect occasional mouth shapes for a word drawn over a laugh or sigh.
  - A check that each aligned word's span contains voicing at a plausible duration would catch both cases here **(inference)**.
  - The project's own non-verbal labels (which tag, where in the text) give the expected order, so a gap search can be anchored on them.
- n = 7 tagged outputs, two voices, one container. Too few to rank the aligners on events. Run more tags before relying on this.

## The project's viseme track against wav2arkit_cpu on the same Kokoro speech (2026-12-01, 09:43–09:45Z)

**Set-up:**
- Three sentences synthesised with `kokoro` 0.9.4, voice af_bella: 399 frames at 30 Hz, about 13 s.
- **Project track:** `engine/output/visemes.track(phones, duration)` (imported read-only), with `phones` = Kokoro's per-word (phonemes, start_ts, end_ts), as `engine/output/tts.py` builds them.
- **wav2arkit_cpu:** the ONNX model on the same audio, resampled to 16 kHz.
- **Envelope:** the audio's RMS envelope at the same 30 Hz.

**Results:**
- **Channels moved:**
  - The project's viseme code moves 7 channels: `jawOpen`, `mouthClose`, `mouthFunnel`, `mouthPucker`, `mouthRollLower`, `mouthStretchLeft` and `mouthStretchRight`.
  - wav2arkit also moves channels the viseme code never sets. Mean/max: `mouthLowerDownLeft` 0.21/0.49, `mouthUpperUpLeft` 0.08/0.35, `mouthShrugUpper` 0.08/0.27, plus small amounts of `mouthRollUpper`, `mouthPress` and `mouthSmile`.
- **Amplitude, mean/max:**
  - `jawOpen`: visemes 0.13/0.45, wav2arkit 0.05/0.23.
  - `mouthClose`: visemes 0.07/**0.60**, wav2arkit 0.03/**0.10**.
  - `mouthFunnel`: visemes 0.04/0.30, wav2arkit 0.005/0.03.
  - `mouthPucker`: visemes 0.06/0.45, wav2arkit 0.06/0.31.
- **Agreement:** per-channel r between the two tracks is 0.09–0.29 (`mouthRollLower` −0.11). `jawOpen` reaches r 0.46 when wav2arkit is shifted ~100 ms later.
- **Against the sound (`jawOpen` vs RMS envelope):**
  - The viseme track fits best at 0 ms (r 0.42).
  - wav2arkit fits best when delayed 67 ms (r 0.34), so it **leads** the sound by about 67 ms.

**Reading:**
- The two are different mouths. The project's code is a sparse, strong, phoneme-locked track: hard bilabial closures, jaw in phase with loudness.
- wav2arkit is a broader, weaker, anticipatory one: lips moving on more channels, opening ~67 ms before the sound.
- Real speakers' mouths also move ahead of the acoustic onset. Which reads as more natural on the LAM head is a judgement for the rendered face, not this check.
- **The data support the blend proposed for B5:**
  - wav2arkit for the lip channels the viseme code leaves at 0;
  - the viseme code for closures and jaw;
  - the 67 ms lead decided on the rendered face.

## A prototype of the adopted extraction job on two Seamless files (2026-12-01, 09:49–09:50Z)

**Set-up:**
- One manifest shard of two naturalistic dev files, P0672 (166 s) and P0467 (88 s), in one CPU process. The script lives in this session's scratch, not in the project.
- **Downloads:** `requests` with connect and read timeouts (10 s, 60 s) and `urllib3` Retry (5 tries, backoff 1 s, retry on 429/5xx). Each file is written to `.part` and then renamed.
- **Face:** MediaPipe 1.2.3 (the pinned `.task`) on the keypoint crop, mapped through `face_map.p0` and `euler_deg`, plus the hand-keypoint occlusion flag.
- **Pitch:** SwiftF0 0.3.0 on the released audio (48 kHz, resampled to 16 kHz), at 30 Hz.
- **Output:** one Parquet file (pyarrow 26.0.1, zstd) with `file_id`, `frame`, `present`, `occluded`, `arkit52` (fixed_size_list<float16, 52>), `p0` (<float16, 33>), `pitch_yaw_roll` (<float32, 3>), `f0_hz` (float16) and `model_sha`.
- Raw media are deleted per file. A `done.json` is written last, by the same rename.

**Results:**
- **Speed:** 7,620 frames (254 s) in 140 s, downloads included, so 1.8× real time in one process.
- **Coverage:** face present on 100 % / 99.5 % of frames; occluded flag on 0.1 % / 0 %.
- **Size:** 1.27 MB of Parquet for 254 s, about **18 MB per participant-hour**. By column: `arkit52` 0.72 MB, `p0` 0.39 MB, `pitch_yaw_roll` 0.13 MB, everything else under 25 kB.
  - Arithmetic: ~72 GB for 4,000 participant-hours, or ~18 GB per 1,000.
  - `p0`'s 10 voice channels are NaN in this path and were stored as 0; storing only its 23 filled channels would shrink it.
- **Restart:** a second run of the same shard printed `skip shard0000 (done)` and did nothing.
- **Read-back:** `pq.read_table` in 0.06 s; `p0` came back as a (7620, 33) float16 array.
- F0 was voiced (confidence > 0.5) on 21 % of frames of these per-participant tracks.

**Reading:**
- The adopted pieces fit together in about 100 lines without a framework: requests + Retry, PyAV, MediaPipe, the project's `face_map`, SwiftF0 and pyarrow.
- The output reads back on the Mac in milliseconds per shard.

## SyncNet audio-video offset on a Seamless participant video, with a known-shift control (2026-12-01, 09:53–09:56Z)

**Why:** research/data-prep/README.md (data-preparation session) lists "a true lip-sync check (for example SyncNet) is **not done**" and open question 6, on filtering flagged files.

**Set-up:**
- `joonson/syncnet_python`: MIT (LICENSE.md), latest commit 2026-04-17. Weights `syncnet_v2.model` from its `download_model.sh` URL (54.6 MB, sha256 961e8696…). Torch CPU, its own `SyncNetInstance.evaluate` (vshift 15, batch 20).
- Clip: naturalistic dev `V00_S0526_I00000307_P0672`, the 20 s window with the most released-VAD speech (22–42 s, 16.6 s of speech). Face crop from Seamless's own keypoints (1.6× the face-point extent, fixed over the window), 224×224, 25 fps, audio 16 kHz mono, via ffmpeg.
- Control: the same clip with the audio delayed 200 ms (`adelay=200`).

**Results:**

| Clip | AV offset (frames at 25 fps) | Confidence |
|---|---|---|
| as released | **0** | 2.75 |
| audio delayed 200 ms | **−5** (= 200 ms) | 2.75 |

**Reading:**
- SyncNet runs on CPU on the keypoint crop and recovers a known 200 ms shift exactly.
- This file's audio and video are in sync to within one 40 ms frame. That agrees with the data session's one-frame agreement with Meta's Imitator stream.
- A per-file SyncNet offset and confidence is a ready QC column for their open question 6: flag |offset| > 1 frame or low confidence. Their file whose released JawDrop does not match its video (P0116) is the obvious first test.
- One file only. The confidence threshold needs a sample.

## Three mouths on the same Kokoro speech: the project's visemes, wav2arkit_cpu, callable-lipsync tiny (2026-12-01, 09:57–09:59Z)

**Why:** the release watch found **callable-lipsync**. It was first released 2026-11-28; PyPI 0.3.1 was uploaded 2026-11-30. Code and weights are Apache-2.0, and it was trained on "Callable's proprietary dataset". It is a streaming audio → FLAME 2023 Open model with a converter to 51 ARKit weights. Its own benchmark reports lips closing on p/b/m 93 % of the time for `tiny`, against 18 % for LAM-A2E, the base of wav2arkit_cpu.

**Set-up:**
- Speech: four sentences synthesised with `kokoro` 0.9.4, voice af_bella: 17.6 s, 29 p/b/m phonemes. One sentence is bilabial-heavy ("Bob bought a big map of Boston, but the bus was bumpy.").
- **visemes:** `engine/output/visemes.track`, read-only.
- **wav2arkit_cpu:** ONNX Runtime, as in the earlier entries.
- **callable-lipsync:** `animate(a16, model="tiny", ahead=0.16, seed=0)` at 25 fps, then `Arkit("tiny")` to 51 weights, linearly resampled to 30 Hz.
- **Closure measure:** at each p/b/m, the minimum `jawOpen` over ±1 frame, relative to the 85th percentile of `jawOpen` in speech. "Closed" means ≤ 30 % of open. The phoneme's time is placed evenly inside its word, as `visemes.py` does, so the test favours the viseme code.

**Results:**

| Track | Channels > 0.05 | `jawOpen` vs sound: best lag (r) | p/b/m with the jaw closed | `mouthClose` at p/b/m (mean max) |
|---|---|---|---|---|
| project visemes | 7 | 0 ms (0.41) | 100 % (by construction) | 0.54 |
| wav2arkit_cpu | 17 | +67 ms lead (0.41) | **14 %** | 0.04 |
| callable-lipsync tiny | **44** | 0 ms (0.28) | **79 %** | 0.04 |

- **Speed:** callable-lipsync tiny ran 17.6 s of audio in 1.38 s on one container thread (13× real time). Its README states 36× on a Ryzen 7 9700X.
- **Size:** `tiny` is 17.7 MB (8-bit ONNX), against wav2arkit_cpu's 0.4 GB.

**Callable's 44 channels include the whole face:** `browInnerUp`, `browOuterUp*`, `eyeBlink*`, all `eyeLook*`, `eyeSquint*`, `eyeWide*`, `cheekPuff`, `mouthSmile*`, `noseSneerLeft` and `jaw*`, besides the lips. Its README says `tiny` makes "new head and eye motion on every run" (seeded here).

**Reading:**
- On these sentences, callable-lipsync closes the mouth for bilabials far more often than wav2arkit (79 % vs 14 %), with no timing lead, at a fraction of the size.
- For this project its brows, blinks, gaze, smiles and head motion must **not** reach the face. They are speech-driven statistics, which the brief's critique of data-driven avatars (and Principle 2) rules out for expression. Only its mouth and jaw channels are admissible, as for wav2arkit.
- Both learned models leave `mouthClose` near 0 and close through the jaw. Whether the LAM head's lips meet is a rendering question, untested.

## pipecat-ai/backchannel-detector on the synthetic dialogue, with and without AEC3 (2026-12-01, 09:59–10:00Z)

**Set-up:**
- `pipecat-ai/backchannel-detector`: `backchannel-fp32.onnx`, BSD-2-Clause, uploaded 2026-10-28. ONNX Runtime on CPU, streamed in 40 ms chunks with its state tensors fed back, as its card specifies.
- **Bot state per 20 ms frame:** speaking, time since onset, time since stop, all from the true agent spans. "Time since last ≥ 200 ms pause" was set equal to time since onset, an approximation.
- **Audio:** the 34 s dialogue of the earlier checks (40 ms reverberant synthetic echo), plus a user "Mm-hmm" (Kokoro am_adam, 5.00–5.49 s) during the agent's first turn.
  - The barge-in span starts at 17.9 s. Its speech starts ≈ 18.28 s, after Kokoro's ~0.375 s leading silence.
  - Three variants: the user's voice alone (no echo); mic with echo; mic after livekit AEC3.
- **Card's rule:** p(backchannel) = continuer + assessment, p(floor) = negative + floor_take, floor threshold 0.7.

**Results:**

| Input | "Mm-hmm": max p(bc) / max p(floor) | agent-only stretches: max p(floor) | barge-in: first p(floor) > 0.7 | VAD mean: barge-in / agent-only |
|---|---|---|---|---|
| user alone, no echo | 0.76 / 0.71 | 0.59 | 18.30 s (~20 ms after speech starts) | 0.74 / 0.00 |
| mic with echo, no AEC | 0.11 / 0.91 | **0.91** | 18.20 s | 1.00 / 0.83 |
| mic after AEC3 | 0.58 / 0.72 | **0.72** | 18.72 s (~440 ms after speech starts) | 0.59 / 0.01 |

**Reading:**
- Without AEC the detector reads the agent's own echo as a floor-take (0.91), so the bot would stop itself. AEC first, as for every detector tested here.
- After AEC3 it catches the barge-in at 18.72 s. Kyutai STT's first barge-in word was emitted around 19.0 s (its 0.5 s delay).
- But after AEC3 its false floor-take peak (0.72) sits just above the card's 0.7 threshold, and it leaned toward floor (0.72) over backchannel (0.58) on the "mm-hmm". The card warns that its training echo was "the partner's channel mixed back in, not real echo cancellation residue".
- **Usable as:** a fast first signal, with a threshold above 0.72 or confirmed by Kyutai words. Not alone.
- Synthetic echo, synthetic voices, approximated bot state. The real test is the Mac.

## callable-lipsync: Python against JavaScript (onnxruntime-web, WebAssembly), same audio and seed (2026-12-01, 10:00–10:01Z)

**Set-up:**
- One Kokoro sentence (af_bella, 4.33 s, resampled to 16 kHz).
- **Python:** `callable-lipsync` 0.3.1 `animate(..., model="tiny", ahead=0.16, seed=0)`.
- **JavaScript:** npm `callable-lipsync` 0.3.1 with `onnxruntime-web` 1.22.0 in Node v22.23.5, `ort.env.wasm.numThreads = 1`, `LipSync.load(ort, {model: "tiny", ahead: 0.16, seed: 0})`, then `process` per 1 s chunk and `flush`.

**Results:**
- **Parity:** 108 frames from each. Max absolute difference over all 118 parameters 4.3e-6 (mean 2.1e-7), so the same output to float rounding. This matches the README's "the same audio and seed give the same frames in both".
- **Speed:** JS WebAssembly 1.10 s for 4.33 s of audio on one thread, 3.9× real time, model load excluded. Python ran the same in 0.31 s. The README states 5× in a browser at 0.16 s lookahead (7× at 0.64 s).

**Reading:**
- The mouth can be computed in the page itself, as a Web Audio node on the same WebAudio graph that `web/speech.js` plays Kokoro through, with the same numbers as a server-side Python run.
- That would keep the mouth in time with what is actually heard, with no change to the server.
- Browser speed on the M1 Pro is unmeasured.

## MaAI on Open Yap 1K (CC BY 4.0 sample): a simplified shift/hold test of the MIT and the NC-ND English weights (2026-12-01, 10:14–10:25Z)

**Why:** A2 recommends fine-tuning the timing model from MaAI's MIT `*_kyoto` weights. The release watch found Open Yap 1K, a dyadic corpus without NC terms: a CC BY 4.0 sample on HF, and the full 1,000 h under a DUA that allows training. This tests both together on data that neither Seamless's licence nor its leakage into `vap_en` touches.

**Set-up:**
- **Data:** one sample conversation, `conv_31bedfc99b53` (friends, 23.1 min, two 48 kHz FLAC tracks), from `open-yap-1k-sample.tar` (1.9 GB, 16 conversations; streamed, one conversation extracted). Resampled to 16 kHz.
- **Speech activity:** Silero VAD 6.3 per channel (min silence 100 ms) at 100 Hz.
- **Events, this session's own simplified protocol, not MaAI's or VAP's published one:**
  - A speaker stops, and both channels stay silent for ≥ 250 ms.
  - Exactly one person speaks next, within 2 s. If it is the other person, the event is a shift; otherwise a hold.
  - 232 events: 27 shifts, 205 holds.
- **Score:** the mean `p_now` of the other speaker over the first 200 ms of the silence. Balanced accuracy at 0.5, and AUC.
- **Models:** `MaaiBatch(configs=[{"mode": "vap", "lang": L}])`, maai 0.2.28, Mimi encoder, noise-robust (mc) variant, CPU, 4 threads.

**Results:**

| Weights | Licence | Balanced acc. @ 0.5 | AUC | Time for 23.1 min |
|---|---|---|---|---|
| `vap_en_kyoto` (mc, Mimi) | MIT | 0.622 | 0.852 | 309 s |
| `vap_en` (mc, Mimi) | CC BY-NC-ND | 0.657 | 0.910 | 304 s |

**Reading:**
- On this one conversation, both rank shifts above holds well (AUC 0.85 and 0.91). The NC-ND weights are somewhat better.
- At the default 0.5 threshold both under-call shifts. The threshold, and the 27-shift sample, make the balanced accuracy noisy.
- The MIT weights are a workable starting point for fine-tuning.
- The Open Yap sample is usable as a public, non-NC evaluation set. Its 16 conversations (8.9 h) were not in either model's stated training data: `vap_en` lists Switchboard, Seamless and an online conversation corpus; `en_kyoto` lists the online corpus only.
- One conversation, a simplified protocol. Not comparable with published VAP scores.

## Learned mouths on Ming-3.0-tts laughs and sighs (2026-12-01, 12:46Z–12:47Z)

**Why:** research/voice/report.md (voice session) ranks Ming-3.0-tts-0.5B first for its non-verbal tags. No tag-capable model returns phoneme timings, and a tag has no phonemes. So the project's viseme track has nothing to move the mouth with during a laugh or sigh. This checks whether an audio-driven mouth does.

**Set-up:**
- Audio: the voice-test outputs from earlier today (checks.md, the Ming-3.0-tts entry), Ming's built-in US_Emma voice on CPU, 44.1 kHz resampled to 16 kHz, with event spans measured there:
  - `[Laughter]` at 0.92–1.52 s;
  - `Well, [Sigh] I suppose`, sigh at 0.72–1.04 s;
  - `I know, I know. [Sigh] We…`, sigh at 1.68–1.96 s.
- callable-lipsync 0.3.1 `tiny` (ahead 0.16 s, seed 0) through its ARKit converter, and wav2arkit_cpu, as in the earlier entries.
- Speech reference: the 75th percentile of `jawOpen` over frames louder than the file's median.

**Results:**

| Event | callable `jawOpen` max (speech p75) | callable jaw vs event loudness, r | wav2arkit `jawOpen` max (speech p75) |
|---|---|---|---|
| laugh 0.92–1.52 s | 0.35 (0.24) | −0.21 | 0.15 (0.10) |
| sigh 0.72–1.04 s | 0.29 (0.22) | 0.66 | 0.16 (0.12) |
| sigh 1.68–1.96 s | 0.48 (0.25) | 0.76 | 0.16 (0.10) |

**Reading:**
- Both learned mouths open during the non-verbal events, at or above their speech level. callable-lipsync moves more, and its jaw follows the sigh's loudness.
- Neither tracks the individual "ha" pulses of the laugh (about 6 Hz) at this resolution.
- A tag-driven voice therefore needs an audio-driven mouth (B5) for its non-verbal sounds. The viseme track cannot produce them.
- How it looks on the rendered head is untested. Three events, one voice.

## The live Ming path's word layout (engine/voice/ming.py `lay_words`) against Kokoro's own timings (2026-12-01, 13:20Z–13:21Z)

**Why:**
- Commit dba230f (voice session) times the mouth for Ming lines with Kokoro's G2P phonemes, "laid over the sentence's voiced time in proportion to their phoneme counts", with silences of 120 ms or more skipped (`voiced_times`, `lay_words`).
- Ming's audio has no ground-truth timings, but Kokoro's has. Running the same function on Kokoro audio measures the method's error.

**Set-up:**
- Six sentences, 77 words, synthesised with `kokoro` 0.9.4, af_bella, 24 kHz. The truth is each token's `start_ts`/`end_ts`.
- `engine.voice.ming.lay_words`, imported read-only, given `KPipeline(..., model=False).g2p(text)[1]` as the live path does, on the same audio.
- Words matched one to one; there was no count mismatch.

**Results (layout minus truth):**

| | mean signed | mean \|err\| | median \|err\| | max \|err\| | within 33 ms (one 30 Hz frame) | within 100 ms |
|---|---|---|---|---|---|---|
| word start | +50 ms | 104 ms | 88 ms | 535 ms | 25 % | 57 % |
| word end | +33 ms | 124 ms | 100 ms | 410 ms | 21 % | 52 % |

- **For comparison (earlier entry, other sentences):** MFA 3.4.5 on Kokoro audio had word starts +23 ms mean, 74 % within 33 ms.

**Reading:**
- The proportional layout misplaces a typical word by about three 30 Hz frames, and some by half a second. That is visible as a mouth out of step with the sound.
- On Ming audio its own note expects more: laughs and breaths count as voiced time and shift the words beside them.
- **Two released alternatives were tested here:**
  - **callable-lipsync** (B5): the mouth from the audio itself, streaming, 13× real time on one CPU thread. It opens during Ming's laughs and sighs, with no alignment step.
  - **MFA**, if word times are needed, for instance for OwnHeard's word ends. Its speed inside a live per-sentence loop is unmeasured.
- Kokoro speech only; the method's error on Ming speech is not measured.

## A tested reference for D181 step 3: research/pipelines/snippets/mouth_from_audio.py (2026-12-01, 13:47–13:47Z)

**What:** `LearnedMouth(ARKIT_52)(audio, fs)` turns one sentence's audio into a mouth track shaped like the engine's viseme track. It runs callable-lipsync `tiny` (ahead 0.16 s, seed 0) and its ARKit converter, resamples from 25 fps to 30 Hz, and keeps only 21 mouth and jaw channels. It leaves out smile, frown and dimple, and every brow, eye, blink and head channel.

**Test:**
- One Kokoro af_bella sentence (24 kHz).
- The engine's own `engine.boundary.face_map.ARKIT_52`, `engine.output.visemes.track`/`FPS` and `engine.output.rig.render_frame`, imported read-only.

**Results:**
- `FPS` equal (30).
- Output shape (130, 52), identical to `track`'s for the same sentence.
- 21 channels move, all in the mouth/jaw list; no other channel moves.
- `render_frame(rendered, t, viseme=frame)` accepts a frame and returns its usual keys (`bs`, `head`, `eyes`, `blink`, `t_display`).

**Dependencies:**
- `callable-lipsync` (it pulls `onnxruntime>=1.17` and `numpy`).
- `scipy` is already in pyproject.toml (1.18.1 in uv.lock).
- `onnxruntime` is not yet in pyproject.toml.
- It runs in the engine's environment, not Ming's MLX one: no MLX, no torch.

## A tested reference for D181 step 4: research/pipelines/snippets/seamless_to_maai.py, validated with MaAI's own loader (2026-12-01, 13:48Z–13:50Z)

**What:** the Seamless → MaAI `train/` adapter, implemented to the field-by-field spec in adopt-maai-timing.md section 4.
- Pairs files by `V…_S…_I…` (full participant string).
- Channel order is the sorted file ids.
- Fetches the 48 kHz WAVs and VAD with timeouts.
- Parses, merges and clips the VAD.
- Drops pairs shorter than 22 s or with < 10 s of speech per speaker.
- Writes one 16 kHz stereo PCM16 WAV per interaction, and CSV rows of 20 s windows whose 22 s VAD lists stay inside the audio.

**Test:**
- Two naturalistic dev pairs: `V00_S0080_I00000135` and `V00_S0080_I00000140`, four files, fetched from the public mirror.
- MaAI cloned at 22d585a (2026-11-28).
- Its `train/dataset.VapDataset(csv, horizon=2, sample_rate=16000, frame_hz=50)` read every row, in a Python 3.11 venv with torch 2.3.0 / torchaudio 2.3.0 CPU.
- MaAI's `utils.get_vad_list_subset` and `vad_list_to_onehot` were applied to the session-level lists for comparison.

**Results:**
- 2 pairs kept, 0 dropped, **18 windows**.
- `VapDataset` returned waveform (2, 320000) and VAD (1100, 2) for every window. Mean VAD activity per channel is 0.41 / 0.37.
- **VAD one-hot identical to MaAI's own subset function in 18 of 18 windows** (22 s × 50 Hz × 2, zero differing frames).
- **Environment trap, confirmed:** with torch 2.15 / torchaudio 2.11, MaAI's `audio.get_audio_info` fails (`torchaudio` has no attribute `info`). The trainer needs its torch 2.3-era environment, as adopt-maai-timing.md says. The script also needs `scipy` (resampling) and `soundfile`.

**Reading:**
- The adapter's output is what MaAI's trainer reads, exactly.
- It is a copy-ready reference for the `training/` job of D181 step 4, alongside the trainer fixes listed in adopt-maai-timing.md.

## A tested reference for D181 step 1: research/pipelines/snippets/live_aec.py, AEC3 with her speech placed on the engine clock (2026-12-01, 13:53Z–13:54Z)

**What:** `LiveAEC` sits between the page's /audio frames (`session.on_audio`) and their readers.
- **Inputs:** `add(rid, audio, fs)` when `SpeechOut.say` sends a reply, `start(rid, t_start)` from the page's start report, `stop(rid, t)` on hush.
- **Per frame:** `process(pcm16, t_arrival)` runs livekit 1.3.0's AEC3 on each 20 ms frame, with her speech `lead_s` ahead as the reference.

**Simulation:**
- The 34 s synthetic dialogue of the earlier checks: agent replies at 0.5–9.6 s and 14.9–25.8 s, a 40 ms reverberant echo, the user speaking between.
- The page is replaced by a clock model:
  - each reply's `t_start` is set on a monotonic clock, optionally off by an error;
  - 20 ms mic frames "arrive" at capture end + a capture latency + |Normal(0, jitter)|.

**First version: the reference cut at each frame's own arrival time.**
- Echo removal was 0.2–14 dB, varying with jitter, `t_start` error and lead. It is unusable.
- Two errors were found and fixed:
  1. the reference must be her speech *ahead* of the frame's moment, not behind it;
  2. **the reference must stay one continuous signal.** Arrival jitter made consecutive reference chunks overlap or skip samples, which breaks AEC3's linear echo model.
- The fixed version advances the reference by exactly n samples per n-sample mic frame (sample clock). It uses arrival times only to anchor at the first frame and to re-anchor on a sustained offset (median over 50 frames > 40 ms).

**Fixed version:**

| lead | capture latency | arrival jitter (sd) | `t_start` error | ERLE, agent-only stretches 1 / 2 | user-only out/in |
|---|---|---|---|---|---|
| 50 ms | 30 ms | 0 | 0 | 29.1 / 31.4 dB | −0.2 dB |
| 50 ms | 30 ms | 5 ms | 0 | 30.9 / 31.4 dB | −0.2 dB |
| 50 ms | 60 ms | 20 ms | 0 | 30.7 / 31.4 dB | −0.2 dB |
| 50 ms | 30 ms | 5 ms | +50 ms | 29.4 / 31.4 dB | −0.2 dB |
| 50 ms | 30 ms | 5 ms | −50 ms | 30.7 / 31.4 dB | −0.2 dB |
| 50 ms | 30 ms | 5 ms | +100 ms | 30.5 / 31.4 dB | −0.2 dB |
| 0 ms | 30 ms | 5 ms | 0 | 24.5 / 31.5 dB | −0.2 dB |
| 150 ms | 30 ms | 5 ms | 0 | 29.5 / 31.4 dB | −0.2 dB |

**Reading:**
- With a continuous reference, AEC3 holds 29–31 dB across all the timing errors tried. That is the same as the directly aligned check (28.8 / 31.4 dB). AEC3's own delay estimation absorbs ±100 ms of `t_start` error and capture latency.
- A lead of 0 costs ~5 dB on the first stretch, so keep a small lead (50 ms).
- The trap is cutting the reference per frame by wall-clock arrival.
- Synthetic echo and a modelled page. The Mac's real numbers come from `tools/echo_check.py` (D181 step 1).

## Two AEC3 stages in series (browser AEC, then server AEC3), on the synthetic dialogue (2026-12-01, 14:01Z–14:03Z)

**Why:**
- D181 step 1's first Mac measurement found that Chrome's own AEC already removes her echo at 13 % volume. The next step adds livekit AEC3 on the server while the page keeps Chrome's AEC on.
- Chrome's AEC is itself WebRTC AEC3 (adopt-renderer-aec.md), so two AEC3 instances in series stand in for that stack.
- adopt-live-audio-chain.md had marked this untested.

**Set-up:** the 34 s dialogue (40 ms reverberant echo). livekit 1.3.0 APM with the agent's PCM as reference, run once, then run again on its own output with the same reference. Each stage's 8 ms delay was compensated.

**Results:**

| | ERLE, agent-only 1 / 2 | user alone, out/in | user during barge-in, retained | Kyutai STT on the barge-in |
|---|---|---|---|---|
| one stage | 28.8 / 31.4 dB | −0.2 dB | −13.6 dB | "Wait, wait, sorry. Can I ask something about the bathtub?" |
| two stages | 29.2 / 31.7 dB | −0.4 dB | **−19.5 dB** | "**Quick, quick**, sorry. Can I ask something about the bathtub?", at the same times |

- Kyutai's end-of-turn head behaved the same with two stages: 0.27 during the barge-in, 0.88 after.

**Reading:**
- A second AEC3 stage adds almost no echo removal (+0.3 dB). It costs the user's voice during double-talk another ~6 dB, enough that Kyutai misheard the first two barge-in words, though it still detected the barge-in at the same moment.
- **Practical consequence for D181 step 1:**
  - If Chrome's AEC already clears the echo at conversation volume, the server stage is redundant and slightly harmful to barge-in. Keep it behind its switch, off.
  - If Chrome's AEC does not clear it, run the server stage with the page's AEC **off** (`?aec=0`), not both.
- Two library AEC3 instances are not Chrome's exact processing, and the echo is synthetic. The Mac comparison (echo_check with the switch on) decides.

## A tested reference for the barge-in gate: research/pipelines/snippets/barge_in_gate.py (2026-12-01, 14:18Z–14:20Z)

**Why:** D181 step 1's remaining items, as the build session listed them at 14:17Z, include "the barge-in gate (the BSD backchannel detector as the first signal, confirmed by Kyutai words)".

**What:** `BargeInGate` is pure logic, with no model. It takes events with engine times:
- her playback on and off;
- the detector's p(floor) per 20 ms frame while she speaks;
- Kyutai words at their emission time.

It acts in three ways:
- **duck:** her voice lowers when p(floor) ≥ threshold holds for 100 ms;
- **stop:** her reply stops on any recognised word while she speaks, outside a 0.5 s grace after her onset;
- **resume:** after a duck, if no word follows within 2 s.

**Test:**
- The 34 s synthetic dialogue with the user's "Mm-hmm" at 5.00–5.49 s (agent speaking) and the barge-in whose speech starts ≈ 18.28 s.
- The mic passed through livekit AEC3.
- `pipecat-ai/backchannel-detector` (fp32 ONNX) was streamed over it.
- Kyutai STT (`stt-1b-en_fr-candle`, PyTorch CPU) was run on the same AEC3 output. It emitted **no word for the "Mm-hmm"**, and "Wait, wait, sorry. Can I ask…" from 19.0 s (emission time).

**Results:**

| floor threshold | agent's first turn (with the "mm-hmm") | agent's second turn before the barge-in | the barge-in |
|---|---|---|---|
| 0.70 | nothing | nothing | duck 18.82 s, stop 19.00 s |
| 0.75 | nothing | nothing | duck 18.90 s, stop 19.00 s |
| 0.80 | nothing | nothing | stop 19.00 s (no duck) |

**Reading:**
- On this dialogue the gate never ducked or stopped her for her own echo residue or for the user's "mm-hmm". The 100 ms hold absorbs the detector's single-frame peak of 0.72 seen in the earlier entry.
- It ducked about 0.55–0.6 s after the user began, and stopped her on Kyutai's first word about 0.7 s after.
- The stop time is set by Kyutai's 0.5 s delay plus its first word. The duck is the faster signal.
- One synthetic dialogue: thresholds and timings must be re-set on the Mac with the operator speaking over her, which the build session has listed.

## AEC3 during the barge-in gate's pause: the reference must pause with her (2026-12-01, 14:35Z–14:38Z)

**Why:** D181 step 1's gate (engine/boundary/bargein.py, commit 29f799a) pauses her playback on the detector's first signal. Its record notes: "The server's AEC3 reference also runs on during a pause; LiveAEC does not yet pause with her." During a pause, the user is exactly the one speaking.

**Set-up:**
- The 34 s dialogue. Her second reply plays from 14.9 s and is **paused at 17.9 s**: the echo in the mic stops there, and the user speaks 17.9–21.6 s (speech from ≈ 18.28 s).
- livekit 1.3.0 AEC3, with two references:
  - (a) her speech continuing through the pause, as the reference does now;
  - (b) her speech paused with her playback.
- User retention is the output projected on the clean user signal.

**Results:**

| AEC3 reference during the pause | user retained, whole pause | user retained, first 0.5 s of speech (18.28–18.78 s) | Kyutai STT on the output |
|---|---|---|---|
| (a) runs on | −14.7 dB | **−30.8 dB** | "Wait, wait, sorry. Can I ask…", first word emitted 18.5 s (+0.5 s delay) |
| (b) paused with her | −8.6 dB | −9.2 dB | "Wait, wait, sorry, can I…", first word emitted 18.4 s |

**Fix in the reference:** `LiveAEC.pause(rid, t)` and `resume(rid, t)` map engine time to her played seconds net of pauses, so the reference falls silent during a pause and continues from the exact sample afterwards.
- Unit check: a ramp reference gave the expected sample indices at 10.5, 10.999, 12.5 and 13.0 s, and silence at 11.2 and 12.4 s, for a pause from 11.0 to 12.5 s.
- The timing regression of the earlier entry is unchanged (29–31 dB).

**Reading:**
- A reference that keeps playing over a real silence makes AEC3's suppressor treat the user's voice as double-talk: −30.8 dB on the very first half-second of the barge-in.
- On this synthetic case Kyutai still caught the words, 0.1 s later. But the user's signal into the detector, MaAI and the voice features is nearly gone in exactly the window the gate's confirmation depends on.
- So the build should pause the reference with her playback, using the same pause and resume events the page reports.
