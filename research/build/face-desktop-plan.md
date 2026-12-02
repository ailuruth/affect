# The face on the home desktop: plan (D189, 2026-12-02)

**The decision (Q63, operator):**
- **The target:** the 2D neural talking head, on the home desktop that is coming. That desktop has an NVIDIA RTX PRO 4000 Blackwell (24 GB GDDR7, about 75% of an RTX 4090; CUDA 12.8+, PyTorch 2.7+), 64 GB RAM and a 2 TB SSD.
- **No cloud GPU** for the live face.
- **Until the desktop arrives:** her FATE face stays live on the Mac, with no further work on it.
- **The evidence:** Q63's measurements, and research/face2d/ (harness, sources.md).

## 1. The method

### Main candidate: Ditto (antgroup/ditto-talkinghead), on its TensorRT online path

**Why Ditto** (measured on the Mac):
- **Lip sync:** the best of all candidates, Sync-C 6.24 / Sync-D 8.60 (5.61 / 9.21 streaming), because its mouth comes from the voice audio.
- **Identity:** CSIM 0.93 to front.png.
- **Controls:** its renderer is LivePortrait's, so the engine's expression and head pose enter as keypoint offsets.

**Its published real-time path:**
- **Engines:** the TensorRT engines (`ditto_trt_*`) with the online config `v0.4_hubert_cfg_trt_online.pkl` (online_mode, sampling_timesteps 10, overlap_v2 70).
- **Pipeline:** `stream_pipeline_online.StreamSDK`, fed audio chunks of (3, 5, 2) × 40 ms. Each step makes 5 frames (200 ms of video) with 80 ms of audio look-ahead.

**What has to be rebuilt for Blackwell (sm_120):**
- **The engines.** The shipped `ditto_trt_Ampere_Plus` engines were built with TensorRT 8.6, which does not run on Blackwell. Rebuild them from `ditto_onnx/` with `scripts/cvt_onnx_to_trt.py` under TensorRT ≥ 10.8 (the first release with Blackwell), keeping its precisions: fp16, except hubert, lmdm and motion_extractor, which stay fp32.
- **The grid-sample plugin.** The warp network needs Ditto's custom 3-D grid-sample plugin (`libgrid_sample_3d_plugin.so`, shipped prebuilt for TensorRT 8.6/x86-64). It must be rebuilt from source against TensorRT 10 for sm_120. Ditto's README does not name the source repository; locating it is the first task on the desktop.
  - **Fallback:** run the warp network through Ditto's PyTorch path on cu128, with the rest on TensorRT, and measure.
- **No code port.** Ditto's TensorRT wrapper (`core/utils/tensorrt_utils.py`) already uses the name-based tensor API (`num_io_tensors`, `set_tensor_address`, `execute_async_v3`), which TensorRT 10 kept.

**Expected speed:**
- **Published:** none. Ditto's README gives no fps; its authors tested on an A100.
- **Measured on the Mac:** 0.85 fps (PyTorch on MPS, fp32), which is no guide to TensorRT on CUDA.
- **The first measurement on the desktop:** fps at its native output, first-frame latency, and VRAM, with the same clips (research/face2d/ditto_clips.py, moved to the TensorRT config).

### Alternative: LivePortrait (KwaiVGI/LivePortrait), or FasterLivePortrait's TensorRT path

**When:** if direct expression control matters more than lip sync, or Ditto's plugin cannot be rebuilt.
- **Identity:** the best, CSIM 0.94.
- **Speed:** about 15 ms per frame on an RTX 4090 (its speed table). On this GPU expect roughly 20 ms, i.e. 50 fps.
- **Its weakness is lip sync:** with only the engine's jaw and pucker mapped, Sync-C was 1.27. It needs either a fuller mouth mapping (its "aaa / eee / woo", pursing and grin edits from the ARKit mouth channels) or JoyVASA's audio-to-motion model (FasterLivePortrait supports it).
- **The same plugin risk:** FasterLivePortrait's TensorRT path also needs its 3-D grid-sample plugin rebuilt for TensorRT 10 / sm_120. Plain PyTorch on cu128 has a native CUDA grid_sample_3d, so no plugin is needed there.

## 2. How the engine feeds it

**Voice audio for the mouth.** The agent's synthesised speech (Ming af_bella, as live) goes to Ditto as 16-kHz audio.
- Each sentence is synthesised before playback, so the face can be rendered ahead of time and released in lockstep with the audio. The 200 + 80 ms chunking is then hidden behind the sentence lead.
- When she is silent, Ditto is fed silence: it keeps her alive with its own blinks and small head motion, and the expression offsets below still apply.

**The ARKit-52 stream** (engine/output) becomes keypoint offsets, through Ditto's per-frame `ctrl_info` (motion_stitch.ctrl_motion):

| Engine channels | Ditto input | How |
|---|---|---|
| smile (mouthSmileLeft/Right) | `delta_exp` | LivePortrait's published "smile" edit (research/face2d/measure.lp_delta), as in the Q63 clips |
| brows up (browInnerUp, browOuterUp*) | `delta_exp` | LivePortrait's "eyebrow" edit, positive side |
| brows down (browDown*) | `delta_exp` | the same edit, negative side |
| gaze (eyeLook*) | `delta_exp` | LivePortrait's eyeball-direction edit, on keypoints 11 and 15 |
| blink (eyeBlink*) | Ditto's eye condition | Ditto generates its own blinks (`drive_eye`); engine blinks go through its eye-open input (`delta_eye_arr` / `use_eye_open`), verified on the desktop |
| head pitch, yaw and roll | `delta_pitch`, `delta_yaw`, `delta_roll` (degrees) | as in the turn clip |
| the mouth and jaw channels | not used for Ditto | the audio drives the mouth; for the LivePortrait alternative, the fuller mapping in §1 |

**`emo` stays fixed at its default (4) and is never driven.** It is an 8-way emotion category, and Principle 1 allows no emotion labels below Claude. The engine's expression reaches the face only through the offsets above.

**The mapping is the engine's drive, not the method's.** The ARKit-to-offset gains (slider units) are LivePortrait's published ranges. They are read back on the rendered face, as the FATE readback table did, before going live.

## 3. How frames reach the page

**One WebRTC session from the desktop to the page,** carrying her video and her voice as two tracks of the same peer connection.
- **Why one session:** the browser plays them in sync from their RTP timestamps, so the mouth and voice stay aligned without the page doing anything.
- **Video:** the 512×512 render (or the pasted-back frame), encoded as H.264 at 25 fps. At this size the CPU encoder is enough; NVENC is available if needed.
- **Library:** aiortc (BSD-3, Python) on the LAN, peer to peer. LiveKit (Apache-2.0; the engine already uses its AEC3) is the alternative if a media server helps.
- **The page:** replaces the FATE canvas with a `<video>` element. The microphone path, AEC, recognisers and turn-taking are unchanged.
- **Network:** LAN only; nothing goes to the internet except what already does (Claude).

## 4. Dependencies that must move to CUDA 12.8+ / PyTorch 2.7+

| Component | Today (Mac) | On the desktop |
|---|---|---|
| Ditto | torch 2.5.1 cu121, TensorRT 8.6.1, cuda-python 12.6, cuDNN 9.6 (Linux pins) | torch ≥ 2.7 cu128, TensorRT ≥ 10.8, cuda-python ≥ 12.8, cuDNN 9.8+ (CUDA-12.8 build), polygraphy to match, engines and plugin rebuilt (§1) |
| LivePortrait / FasterLivePortrait | torch 2.3.0, onnxruntime-silicon 1.16 | torch ≥ 2.7 cu128, onnxruntime-gpu ≥ 1.21 (CUDA 12), TensorRT ≥ 10.8 for FasterLivePortrait (plugin rebuilt) |
| Engine (pyproject `engine` extra) | torch unpinned (MPS/CPU), onnxruntime ≥ 1.17, kokoro 0.9.4, callable-lipsync 0.3.1, livekit 1.3.0 | torch ≥ 2.7 from the cu128 index; onnxruntime-gpu optional; livekit 1.3.0's Linux x86-64 wheel to check; the rest unchanged |
| Kyutai STT | moshi-mlx (Mac-only extra) | Kyutai's PyTorch `moshi` package (or its Rust `moshi-server` on CUDA), same stt-1b-en_fr weights |
| Ming-3.0 TTS (af_bella clone) | MLX 8-bit build in the voice session's MLX env | its PyTorch release on cu128. **The voice session's call:** its folder and adapters are the voice session's (engine/voice, research/voice) |
| MaAI turn-taking model (runtime/timing env) | torch on CPU | unchanged (CPU), or cu128 if latency calls for it |
| ArcFace (CSIM) and SyncNet (evaluation only) | CPU | unchanged; onnxruntime-gpu and torch cu128 if speed matters |

**The operating system** is not stated yet. TensorRT and CUDA 12.8 favour Ubuntu 24.04, or Windows with WSL2.

## 5. First steps when the desktop arrives (the loop restarts then)

1. **Install:** driver, CUDA 12.8, TensorRT 10.x, and torch 2.7 cu128. Check `nvidia-smi` and torch's `cuda.get_device_capability() == (12, 0)`.
2. **Ditto's engines:** rebuild the grid-sample plugin, run `cvt_onnx_to_trt.py`, then run the Q63 clips through the online TensorRT config. Measure fps, first frame, VRAM, CSIM and Sync-C/D, and compare with Q63's table.
3. **The feed and the page:** the ctrl_info feed from the ARKit stream, and the WebRTC page, with the readback check of the offsets.
4. **LivePortrait on cu128:** only if step 2 fails, or if direct control is wanted.
5. **The budget:** measure the whole stack against research/build/desktop-budget.md.
