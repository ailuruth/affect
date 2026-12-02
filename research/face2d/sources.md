# Q63 sources: licences, Apple Silicon paths and successors (fetched 2026-12-02)

Compiled from each project's own pages (URLs given). Where a licence is not stated, it says so.

## LivePortrait — https://github.com/KwaiVGI/LivePortrait

**Code:** MIT. The LICENSE file adds that InsightFace's code is MIT but "the models of InsightFace are for non-commercial research purposes only"; for commercial use it says to replace InsightFace's detection models (https://raw.githubusercontent.com/KwaiVGI/LivePortrait/main/LICENSE).

**Weights:** HF `KlingTeam/LivePortrait`, metadata MIT (https://huggingface.co/KlingTeam/LivePortrait).
- **Bundled InsightFace models:** `insightface/models/buffalo_l/{det_10g,2d106det}.onnx`. InsightFace's own page says its models are for non-commercial research only, with commercial licences available on request (https://github.com/deepinsight/insightface).
- **XPose** (animals only): non-commercial research use.
- **Size:** 2.14 GB for the whole repo; humans only, 0.64 GB plus 0.02 GB of InsightFace.

**macOS:** `requirements_macOS.txt` (torch 2.3.0, onnxruntime-silicon), run with `PYTORCH_ENABLE_MPS_FALLBACK=1`. Animals mode and torch.compile are not supported. The README's only speed note is "maybe 20x slower than RTX 4090".

**RTX 4090 per frame** (assets/docs/speed.md): warping 5.2 ms, SPADE generator 7.6 ms, the rest about 2 ms.

**Controls:**
- **Driving:** a video or a .pkl motion template; no audio.
- **The app's image retargeting** (src/gradio_pipeline.py, app.py slider ranges): eye-open and lip-open ratios (0–0.8), relative pitch, yaw and roll, x/y/z movement, pouting, pursing, grin, lip open/close, smile, wink, eyebrow, gaze x/y.
- **Motion space:** 21×3 implicit keypoints plus pose. It has no ARKit input.

### FasterLivePortrait — https://github.com/warmshao/FasterLivePortrait

- **Licence:** MIT code; its models are "subject to their respective licenses".
- **macOS:** `requirements_macos.txt` with plain onnxruntime (no Core ML), run with `webui.py --mode onnx`. The README says M1/M2 is "still quite slow". It claims 30+ fps on an RTX 3090 with TensorRT.
- **Features:** `--mp` replaces InsightFace with MediaPipe; it supports JoyVASA audio driving.

### FasterLivePortrait-MLX — https://github.com/ivanfioravanti/fasterliveportrait-mlx

- **Licence:** MIT code. Weights are HF `ivanfioravanti/FasterLivePortrait-MLX-weights` (MIT, inheriting the originals).
- **Setup:** Python 3.11+, `uv sync`.
- **Features:** real-time webcam mode, experimental JoyVASA audio; uses OpenCV plus an MLX landmark model, with no InsightFace mentioned. It publishes no fps figures.

### ComfyUI-AdvancedLivePortrait — https://github.com/PowerHouseMan/ComfyUI-AdvancedLivePortrait

- **Licence:** not stated.
- **Controls:** the Expression Editor's sliders are hand-tuned edits of LivePortrait's keypoints (rotate pitch/yaw/roll ±20, blink −20..5, eyebrow −10..15, wink, pupil x/y, aaa, eee, woo, smile −0.3..1.3). The same edits are in upstream LivePortrait's app.

## Ditto — https://github.com/antgroup/ditto-talkinghead

- **Code:** Apache-2.0.
- **Weights:** HF `digital-avatar/ditto-talkinghead`. The README says Apache-2.0; there is no licence metadata.
  - **Bundled:** HuBERT ONNX, InsightFace `det_10g`/`2d106det` (non-commercial, as above) and a MediaPipe face_landmarker.task.
  - **Size:** the full clone is 6.93 GB; `ditto_pytorch/` is 2.31 GB, of which HuBERT is 1.46 GB.
- **Platform:** tested on CentOS with an A100 and TensorRT 8.6. The PyTorch LMDM defaults to `cuda`. There is no macOS path.
- **Controls:**
  - audio drives the mouth;
  - `emo` (an 8-way index or per-frame array; the code comment names Angry … Contempt);
  - per frame `ctrl_info`: delta and alpha pitch/yaw/roll, `delta_exp` (a keypoint delta), vad_alpha, fade_alpha;
  - setup: drive_eye, delta_eye_arr, sampling_timesteps (default 50), online_mode.

  It uses LivePortrait's keypoint space.

## MuseTalk 1.5 — https://github.com/TMElyralab/MuseTalk

- **Code:** MIT; HF `TMElyralab/MuseTalk`, MIT.
- **NOTICE** (licences of what it uses): sd-vae-ft-mse MIT, whisper MIT (HF whisper-tiny says Apache-2.0), face-parsing MIT (the `79999_iter.pth` checkpoint states no licence), DWPose Apache-2.0, SyncNet (from LatentSync, openrail++), face-alignment BSD-3, S3FD no licence stated.
- **Training data:** HDTF plus a private set. The README says to ask HDTF's owner about commercial use.
- **Platform:** CUDA 11.7/11.8, torch 2.0.1, and mmcv/mmdet/mmpose through mim. There is no macOS path. It claims 30+ fps on a V100.
- **Size:** about 9.2 GB in all, about 4.3 GB without v1.0 and the training SyncNet.
- **Controls:** audio-driven lip inpainting over a base video. No expression, pose or gaze controls.

## Successors since 2025 that claim real time on one consumer GPU

| Method | Licence | Claimed speed | Inputs | Platform |
|---|---|---|---|---|
| **SoulX-FlashHead** (Feb 2026), github.com/Soul-AILab/SoulX-FlashHead | code Apache-2.0; weights mixed, the LTX VAE is RAIL-M | Lite 96 fps on an RTX 4090 | audio | CUDA and FlashAttention |
| **IMTalker** (Nov 2025), github.com/cbsjtu01/IMTalker | code Apache-2.0, weights MIT | 42 fps (audio-driven) at 512² on an RTX 4090 | pose and gaze | CUDA |
| **PersonaLive** (Dec 2025, CVPR 2026), github.com/GVCLab/PersonaLive | Apache-2.0, but "academic research only" | — | video or webcam | diffusion, TensorRT |
| **JoyVASA**, github.com/jdh-algo/JoyVASA | MIT | no real-time claim | audio → LivePortrait motion | — |

None of the successors has an Apple Silicon path.

## Cloud GPU, on demand

- **RunPod** (https://www.runpod.io/pricing): RTX 4090 $0.89/h, L4 $0.69/h, A40 $0.59/h, A100 80 GB $2.09–2.19/h.
- **Modal** (https://modal.com/pricing): A10 $0.99/h, L4 $0.74/h.
