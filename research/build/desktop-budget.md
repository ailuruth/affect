# Desktop resource budget (D189, 2026-12-02): proposed; the Mac's limits stay in force until the desktop is in use

**The machine:** NVIDIA RTX PRO 4000 Blackwell (24 GB GDDR7), 64 GB RAM, 2 TB SSD.

**It replaces, once the desktop runs the live stack, the Mac's limits:**
- the whole live stack ≤ 12 GB peak memory;
- ≥ 26 GB of disk kept free;
- the engine's files ≤ 40 GB.

**Until then those Mac numbers hold unchanged.** The figures here are a plan. Every per-component number marked *est.* is to be measured on arrival with `nvidia-smi` (VRAM) and the engine's own physical-footprint sampler (tools/week0/memory.py, RAM).

## What runs where

**The desktop runs the whole live stack:**
- the engine core;
- Kyutai STT and the utterance recogniser;
- the Claude client pool (its calls go to Anthropic, as now);
- Ming-3.0 TTS;
- the learned mouth;
- AEC3, the backchannel detector and the MaAI turn-taking model;
- the face (Ditto), the WebRTC sender, and the page server.

**The page (browser) runs wherever the operator sits:**
- on the desktop itself, or on the Mac over the LAN;
- it holds the microphone and speakers, the in-page MediaPipe face tracker of the operator's own face, and the `<video>` element.

**The Mac's role:** it stops running models for the live stack. It stays the development machine, and the evaluation machine for anything Mac-specific.

**Principle 7** reads "features only on this Mac". The user's features (his face tracker's output, his voice features) would then be computed on the desktop, on the LAN. **That is the operator's to confirm:** "features stay on the home machines (Mac and desktop, LAN only)". It is listed in research/build/00-where-the-build-stands.md.

## Per component

The VRAM figures are on the RTX PRO 4000; the RAM figures are system memory.

| Component | VRAM | RAM | Basis |
|---|---|---|---|
| Ditto, TensorRT online (HuBERT fp32, LMDM fp32, renderer fp16) | 4–6 GB *est.* | 2–3 GB *est.* | ONNX sizes: HuBERT 1.46 GB fp32, the rest under 1 GB; plus activations at 512². The Mac's unified footprint was 5.8–6.1 GB (fp32 PyTorch) |
| Kyutai STT stt-1b-en_fr (PyTorch, bf16) | 3–4 GB *est.* | 1–2 GB *est.* | 1 B parameters in bf16 ≈ 2 GB, plus the KV cache and the mimi codec |
| Ming-3.0 TTS 0.5 B (PyTorch) | 2–3 GB *est.* | 1–2 GB *est.* | the Mac's MLX 8-bit worker peaked at 3.17 GB unified |
| Engine core, utterance recogniser, Claude pool of 3, MaAI (CPU), learned mouth, AEC3, backchannel | 0–1 GB | 6–7 GB | the Mac's load session measured 5.94 GB (D186's stack run), plus D181's parts at 0.23 GB |
| WebRTC sender (aiortc, H.264 512² at 25 fps) | ≈0 (CPU x264), 0.3 GB with NVENC | 0.5 GB *est.* | — |
| Display and driver (if the desktop also drives a monitor and the page's browser) | 0.5–1.5 GB | 3–4 GB (browser) | — |
| **Live stack total** | **about 10–15 GB** | **about 14–18 GB** | — |

## Proposed limits (in force once the desktop runs the live stack)

| Resource | Total | Live-stack cap | Headroom | Why |
|---|---|---|---|---|
| VRAM | 24 GB | **≤ 18 GB peak** | ≥ 6 GB | Room for the LivePortrait alternative beside Ditto (2–3 GB) during comparisons, TensorRT's build workspace, and fragmentation |
| RAM | 64 GB | **≤ 32 GB peak** | ≥ 32 GB | The OS, the browser, development tools, and the other sessions' work (voice, mechanism) without swapping. The Mac's swap under MuseTalk (Q63) is the case to avoid |
| Disk | 2 TB | **engine files ≤ 400 GB** | **≥ 300 GB kept free** | Models, TensorRT engines, environments and evaluation clips (Q63's five candidates took 14 GB). Room for the recorded-conversation data the held-out programme may need later |

**Same rules as on the Mac:**
- downloads and long runs inside these limits need no approval;
- peaks are measured with the stack under load (the D186/D187 combined-run method), not summed from estimates;
- if a measured component exceeds its estimate by more than 50%, this budget is revised and the change recorded.
