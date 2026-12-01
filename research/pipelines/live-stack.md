# Real-time conversational avatar pipelines that run locally (area B)

Survey of released, maintained tooling for the live loop, 2026-12-01. Plumbing only; the core mechanism is out of scope. Every fact is from the source named in each entry (README, LICENSE, paper, model card, PyPI, npm, or the repository's latest commit read by a shallow clone); anything a source did not confirm is marked **(unverified)**. Speed figures are the sources' own and almost never on an M1 Pro; the few measured in this session's container are labelled as such and in `checks.md`. Verdicts are relative to the live stack as it stands: a browser page (AudioWorklet 16 kHz, browser AEC on, MediaPipe FaceLandmarker in a worker, LAM_WebRender WebGL face) talking over websockets to the project's own Python server; Kyutai STT (moshi-mlx) for live words, Whisper-small (mlx-whisper) for the transcript, Claude through its CLI off the fast loop, Kokoro-82M (af_bella) with the project's own phoneme → 52-blendshape viseme code, a learned timing model (VAP / MaAI) under measurement; all on a 16 GB M1 Pro within 12 GB.

## The verdicts at a glance

| Need | Adopt | Adapt / borrow | Skip (main ones) |
|---|---|---|---|
| Orchestration and transport | **keep the project's own websocket server** | Pipecat patterns (interruption frames, in-order message frames for RenderFrames, external turn strategies); LiveKit's false-interruption resume; Unmute's semantic-VAD barge-in gate and ~3 s post-start VAD grace | LiveKit Agents (best barge-in parts are cloud inference; turn-detector weights licensed only inside LiveKit), OpenAvatarChat as runtime (CUDA PC, DashScope defaults), Unmute as runtime (CUDA only), TEN, Vocode, Bolna |
| Migration target if the server ever becomes the problem | — | **Pipecat** (BSD-2; SmallWebRTC, MLX Whisper, Kokoro, Smart Turn, Silero all local on Apple Silicon) | — |
| Reference wiring for LAM in a live chat | — | **OpenAvatarChat** (Apache-2.0): the only stack already wiring LAM + LAM_Audio2Expression + the LAM WebGL client over websockets | — |
| Echo cancellation | browser AEC kept as stage 1, **measured first** | server-side **WebRTC AEC3** (`livekit.rtc.AudioProcessingModule` or `pywebrtc-audio`, macOS arm64 wheels) fed the exact TTS PCM, or TTS played through an RTCPeerConnection; `echoCancellation: "all"` where offered | macOS VPIO except as plan C (moves audio I/O out of the browser); SpeexDSP |
| Barge-in, turn-taking, backchannels | **MaAI 2-channel models** (mic after AEC + TTS reference): `vap`, `vad`, `bc_det`, `bc`, `nod` | Smart Turn v3, Kyutai semantic VAD, VAD + min-duration + resume, as baselines | LiveKit turn-detector |
| Streaming voice | **Kokoro-82M kept**, sentence by sentence, through **mlx-audio `KokoroPipeline`** (word `start_ts`/`end_ts`); `kokoro` pip as parity reference | Pocket TTS or Qwen3-TTS 0.6B if a streaming or cloned voice becomes a requirement (no timings: needs audio → face); Kyutai TTS 1.6B as the memory-bound high end | kokoro-onnx (stock export drops durations), kokoro.js, CSM, Orpheus, Dia, Chatterbox (retired), XTTS-v2 and Spark-TTS (NC weights) |
| Mouth and face from audio | — | **LAM_Audio2Expression** (Apache-2.0; ARKit-52 in LAM's convention), first via the CPU ONNX export `wav2arkit_cpu`, run per sentence before playback; own viseme code kept as fallback or blended | NVIDIA Audio2Face-3D live (CUDA/TensorRT only), FaceFormer, CodeTalker, SelfTalk, EmoTalk, UniTalker, DiffPoseTalk, ARTalk (FLAME codes) |
| Browser face renderer | **LAM_WebRender kept**, version pinned, bundle and source map archived | **Spark** (MIT, active, skinned/dynamic splats) as the fallback with LAM's deformation ported | Visionary, Brush, MetalSplatter, gsplat, GaussianAvatars (NC) |
| Mac runtimes | **MLX** + moshi-mlx (pinned; no PyPI release since 2025-08) + **mlx-audio**; Silero VAD on CPU; ONNX Runtime for small models | **parakeet-mlx** benchmarked against mlx-whisper small for the transcript; TEN VAD | — |
| Swift escape hatch | — | FluidAudio (Core ML/ANE ASR, VAD, TTS, beta AEC), WhisperKit, kokoro-coreml as a sidecar if memory or GPU contention with the renderer binds | — |

## The gaps no released tool fills

- No open, local, permissively licensed learned barge-in / backchannel classifier. LiveKit's adaptive interruption runs on its cloud; MaAI's English VAP and VAD weights are CC BY-NC-ND (research only; the `*_kyoto` and backchannel/nod weights are MIT).
- No open, causal, low-latency audio → ARKit model with a published Mac runtime and stated latency.
- No published Apple Silicon numbers for the things that bind: Kokoro time to first audio from Python, LAM_WebRender or Spark fps, loudspeaker self-echo leakage into the ASR on a MacBook. Each must be measured on the operator's Mac.

The two parts below were researched by separate agents; their entries are kept as written, with headings one level down.


---

## Part 1. Real-time conversational avatar stacks; echo cancellation, barge-in and turn-taking

**Summary (2026-12-01).**
- **Orchestration and transport: keep your own websocket server.** No open stack ships all of these together: local ASR, a Claude LLM that runs off the fast loop, Kokoro with phoneme timings, and a browser-side blendshape renderer.
- **Pipecat (BSD-2) is the best framework to borrow from or migrate to later.**
  - It runs fully locally on Apple Silicon: SmallWebRTC P2P transport, MLX Whisper, Kokoro (onnx), Smart Turn v3 (local ONNX), Silero.
  - Its `ExternalUserTurnStrategies` let a learned model (VAP/MaAI) decide when turns start and stop.
  - Non-urgent message frames are queued in order with the audio, which suits blendshape frames.
  - Migrating would mean rewriting working code for little gain.
- **LiveKit Agents: skip for this project.** Its best barge-in feature (the adaptive interruption model) and its streaming EOT/backchannel detector run on LiveKit Cloud inference. Its open turn-detector weights are licensed for use only inside LiveKit Agents.
- **OpenAvatarChat: skip as a runtime, keep as a reference.** It is the only stack already wired to LAM + LAM_Audio2Expression + the LAM WebGL client over websockets (Apache-2.0). But it targets CUDA PCs and its default LLM/TTS/duplex-interrupt judging go to DashScope cloud APIs.
- **Kyutai Unmute: skip as a runtime.** It needs CUDA and is not supported on Mac. But it is the closest design twin: browser AudioWorklet, websocket, Kyutai STT. Copy two of its ideas: interrupt on the STT's semantic-VAD score, and ignore VAD interrupts for the first ~3 s because echo cancellation on Mac takes time to converge.
- **AEC and barge-in.**
  - Chrome's AEC is reported (users, Chromium bug 687574) to cancel reliably only audio played through an RTCPeerConnection. WebAudio and media-element playback are not reliably cancelled. Chrome added `echoCancellation: "all" | "remote-only"` values in an intent to ship for M141 (Aug 2025).
  - The robust fix is to own the reference signal on the server. Run a WebRTC AEC3 module (`livekit.rtc.AudioProcessingModule` or `pywebrtc-audio`, both with macOS arm64 wheels) in the Python server, fed with the exact TTS PCM. Keep the browser AEC on as a first stage.
  - For the learned barge-in model, feed MaAI's 2-channel models with mic = ch1 and the TTS signal = ch2. MaAI's VAD and backchannel-detection models use cross-channel attention made to separate crosstalk.
- **Main gaps.**
  - No open, local, learned barge-in/backchannel classifier with a permissive licence. LiveKit's is cloud-only. FireRedChat pVAD is Apache-2.0 but dormant and conditioned on the user's voice, not on echo.
  - MaAI English VAP/VAD weights are CC BY-NC-ND (fine for research, not for commercial use).
  - None of the sources measures loudspeaker self-echo leakage into ASR on a MacBook. The project will have to measure it itself.

---

### 1. Open stacks (ASR + LLM + TTS + face, real time)

#### Pipecat (pipecat-ai/pipecat)
- **What it does:** A Python framework for real-time voice and multimodal agents.
  - **Architecture:** A linear `Pipeline` of `FrameProcessor`s that pass typed frames: audio, text, `InterruptionFrame`, transport messages.
  - **Transports:** SmallWebRTC (aiortc, serverless P2P), FastAPI/websocket server, local PyAudio, Daily, LiveKit, telephony, HeyGen/Tavus/LemonSlice.
  - **Turn control:** `UserTurnStrategies` with pluggable start strategies (VAD, transcription, min-words, wake phrase, external) and stop strategies. The default stop strategy is `LocalSmartTurnAnalyzerV3`; others are speech timeout, an LLM turn-completion marker, a classifier, eager EOT and external.
  - **User-mute strategies:** Mute the user until the bot's first reply completes, during function calls, and similar.
  - **Output ordering:** In `BaseOutputTransport`, non-urgent `OutputTransportMessageFrame`s and frames with `pts` go through the audio sender's sync/clock path. Messages therefore stay in order with audio, which is useful for blendshape frames.
- **Link:** https://github.com/pipecat-ai/pipecat ; docs https://docs.pipecat.ai
- **Licence:** code BSD-2-Clause. Bundled Silero VAD ONNX and smart-turn-v3.2 CPU ONNX (BSD-2).
- **Status:** latest commit 2026-11-30 (git). PyPI `pipecat-ai` 1.17.0, 2026-11-22. Active; production-grade.
- **Hardware / local on Apple Silicon:** These services run locally:
  - `WhisperSTTServiceMLX` (mlx-whisper extra)
  - Kokoro TTS (via `kokoro-onnx`; no word or phoneme timings in that service file)
  - Piper
  - Pocket TTS
  - Moonshine STT
  - Ollama / OpenAI-compatible local LLMs (LM Studio, mlx-lm server)
  - Smart Turn v3 (ONNX, CPU)
  - Silero VAD
  - SmallWebRTC transport (aiortc, no server)

  There is no Kyutai/moshi-mlx STT service in the services directory, only Gradium (cloud). Latency claim: Daily's `kwindla/macos-local-voice-agents` (Pipecat + MLX Whisper + Smart Turn v2 + Gemma3n 4B + Kokoro/mlx-audio + SmallWebRTC) says "<800 ms" voice-to-voice on an M-series Mac. That repo's last commit was 2025-08-26 (dormant).
- **Claude as LLM:** Yes, through the `anthropic` extra (Anthropic API with a key, not the Claude CLI). Using the CLI would need a custom `LLMService`. The project's design (Claude off the fast loop) does not need Pipecat's LLM slot at all.
- **Avatar services:** Simli, Tavus, HeyGen and LemonSlice are all cloud video services, so they break the "no cloud during live use" rule. There is no local blendshape/3DGS avatar service.
- **Custom face engine:** Medium effort.
  - Write a `FrameProcessor` after TTS that consumes `TTSAudioRawFrame`s plus your own timing frames and emits `OutputTransportMessageFrame`s (RenderFrames as JSON) to the client.
  - On SmallWebRTC these travel on the data channel, and Pipecat's RTVI client SDK receives them.
  - Interruption handling (flushing queued audio and messages on `InterruptionFrame`) comes for free.
  - A learned turn model can drive turns through `ProposedUserStartedSpeakingFrame` / `ProposedUserStoppedSpeakingFrame` with `ExternalUserTurnStrategies` (docstrings in `turns/user_turn_strategies.py`).
  - Costs: you would re-wrap Kyutai STT (moshi-mlx) and your Kokoro-with-phonemes as custom `STTService`/`TTSService`s, and your browser page would have to speak RTVI/WebRTC or Pipecat's websocket serializer.
- **Could replace or serve in this project:** Could replace the hand-written websocket server, turn bookkeeping and interruption plumbing. The most valuable piece to adopt is the SmallWebRTC transport: browser playback over WebRTC is the path Chrome's AEC reliably cancels (see section 2). That transport can be used without the rest of Pipecat only with significant work (unverified).
- **Verdict:** **adapt.** Use it as the reference design, and as the migration target if the home-grown server becomes a maintenance burden. Do not migrate now, because every model slot would be a custom service anyway.

#### Pipecat Smart Turn v3 (pipecat-ai/smart-turn)
- **What it does:** An audio-native end-of-turn classifier (complete / incomplete). It runs on the user's audio after Silero VAD detects silence.
  - Model: Whisper-Tiny encoder plus a linear head, ~8M parameters. CPU int8 is 8 MB; GPU fp32 is 32 MB.
  - Languages: 23.
  - Input: 16 kHz, up to 8 s of the current turn, left-padded.
  - Latency claims: "as little as 10ms on some CPUs"; ~65 ms on a Pipecat Cloud instance.
  - Datasets and training code are open.
- **Link:** https://github.com/pipecat-ai/smart-turn ; weights https://huggingface.co/pipecat-ai/smart-turn-v3
- **Licence:** code BSD-2; weights BSD-2 (HF card); data: `pipecat-ai/smart-turn-data-v3.1-train/test` on HF (licence of the data not checked; **unverified**).
- **Status:** latest commit 2026-11-09; HF model updated 2026-01-07. Active; usable tool.
- **Hardware:** CPU via ONNX Runtime, trivially within budget on M1 Pro. An older CoreML analyzer is deprecated in Pipecat in favour of the ONNX V3.
- **Could replace or serve in this project:** It is only an end-of-turn detector. It does not predict backchannels or barge-ins, does not use the system channel, and does not project future voice activity. It is useful as a baseline or fallback for VAP/MaAI's turn-end decision, and as a second opinion before committing a turn.
- **Verdict:** **adopt as a baseline** in the turn-taking measurement (cheap, permissive). It is not the learned full-duplex model the project wants.

#### LiveKit Agents (livekit/agents) + LiveKit server (livekit/livekit)
- **What it does:** A Python (and JS) agent framework that joins a LiveKit SFU room as a participant.
  - `AgentSession` wires up VAD, STT, LLM, TTS, a turn detector and interruption options.
  - **Interruption options** (`voice/turn.py`):
    - `mode` "adaptive" | "vad"
    - `min_duration` 0.5 s
    - `min_words`
    - `resume_false_interruption`, default True
    - `false_interruption_timeout`, default 2.0 s
    - `backchannel_boundary`, default (1.0, 1.0)
    - `discard_audio_if_uninterruptible`
  - **Avatar plugin API:** `VideoGenerator` / `AvatarSession`, which push audio and receive `rtc.VideoFrame`s. It is pixel video, not blendshapes. Plugins: bitHuman, Tavus, Simli, Anam, LemonSlice, D-ID and others. bitHuman can render locally on CPU from an `.imx` file but needs a bitHuman API secret.
  - The server installs on macOS with `brew install livekit` and runs as `livekit-server --dev`.
- **Link:** https://github.com/livekit/agents ; https://github.com/livekit/livekit ; https://docs.livekit.io/agents/logic/turns/adaptive-interruption-handling/
- **Licence:** code Apache-2.0 (agents, server, python-sdks). Turn-detector weights: the **LiveKit Model License**, which allows use "only together with the LiveKit Agents framework. You cannot use the LiveKit models on a standalone basis or with any other frameworks."
- **Status:** agents commit 2026-12-01; PyPI `livekit-agents` 1.9.0, 2026-11-25; server commit 2026-12-01. Active; production-grade.
- **Hardware / local:**
  - The server, agents worker, Silero and the turn detector (Qwen2.5-0.5B distilled, int8 ONNX, CPU, "<500 MB" RAM; text-based, 14 languages) run locally.
  - The **adaptive interruption model** (audio encoder + CNN; vendor figures: 86 % precision / 100 % recall at 500 ms overlap, ≤30 ms inference, rejects 51 % of VAD barge-ins) "runs … on LiveKit Cloud's inference infrastructure". Self-hosted agents call it with project credentials and use a monthly development allowance. If it is unreachable, the session falls back to VAD.
  - The newer streaming EOT detector with `backchannel_probability` lives in `livekit/agents/inference/eot` (LiveKit Inference, cloud).
  - A community thread asks whether open weights will be released; no answer was found.
- **Claude as LLM:** Yes, through `livekit-plugins-anthropic` (API key).
- **Custom face engine:** Harder than Pipecat. The avatar abstraction expects rendered video, so blendshape frames would go over data streams/RPC to a custom web client, and the browser page would become a LiveKit client.
- **Could replace or serve in this project:** It would replace the server and transport with an SFU plus agent worker, which is heavier than needed for one user on one laptop. Its two best features (adaptive interruption, streaming EOT/backchannel) break the no-cloud rule, and its local turn-detector licence ties you to the framework. Two ideas are worth copying into your own loop: **false-interruption resume** (pause TTS on a suspected barge-in, resume if no words follow within ~2 s) and the start/end **backchannel boundary**.
- **Verdict:** **skip** the framework; **copy** its false-interruption-resume and backchannel-boundary logic.

#### OpenAvatarChat (HumanAIGC-Engineering/OpenAvatarChat)
- **What it does:** A modular digital-human chat system. YAML-configured handlers (client, VAD, ASR, LLM, TTS, avatar) are connected by typed data streams.
  - **Clients:** gradio-webrtc RTC client, a plain websocket client, and a websocket **LAM client** (`client/ws_lam_client`), which ships LAM 3DGS assets (barbara/james zips) to the browser for client-side WebGL rendering.
  - **LAM handler** (`avatar_handler_lam_audio2expression`): runs LAM_Audio2Expression (wav2vec2-base-960h + A2E streaming model) and emits 52-channel ARKit `arkit_face` arrays.
  - **Other avatars:** LiteAvatar (2D, CPU 30 FPS on i9), MuseTalk (CUDA), SoulX-FlashHead (diffusion, CUDA).
  - **v0.6.0 (2026-04):** front/back-end split (OpenAvatarChat-WebUI); manual and duplex interrupt for all avatars.
  - **Duplex config** (`chat_with_lam_duplex.yaml`): a duplex Silero VAD, Smart Turn v3.1 EOU, and a "SemanticTurnDetector" that asks a cloud LLM (DashScope qwen-plus) whether user speech during bot speech is a real interruption.
  - **Latency claim:** ~2.2 s average end-of-speech to avatar-speech on i9-13900KF + RTX 4090 (includes RTC round trip and VAD delay).
- **Link:** https://github.com/HumanAIGC-Engineering/OpenAvatarChat ; https://github.com/aigc3d/LAM_Audio2Expression
- **Licence:** OAC code Apache-2.0; LAM_Audio2Expression code Apache-2.0; A2E weights on HF `3DAIGC/LAM_audio2exp` (licence not checked; **unverified**); wav2vec2-base-960h Apache-2.0 (**unverified** here).
- **Status:** OAC latest commit 2026-07-31 (slow); WebUI 2026-06-09; LAM_Audio2Expression 2025-10-24 (dormant); LAM_WebRender 2025-12-25 (slow). Maturity: usable tool / research demo.
- **Hardware:**
  - Docs require "CUDA-enabled GPU" and Python ≥3.11.7, <3.12.
  - The LAM preset runs "only VAD and ASR locally" (SenseVoice); the LLM (OpenAI-compatible) and TTS (Bailian CosyVoice) are cloud APIs by default.
  - LAM_Audio2Expression's own install scripts are CUDA 11.8/12.1 only.
  - Mac support is not documented (**unverified**). LiteAvatar is the only avatar documented as real-time on CPU.
- **Claude as LLM:** Through the OpenAI-compatible handler pointed at Anthropic's OpenAI-compatible endpoint (**unverified** in OAC docs). Not through the CLI.
- **Custom face engine:** Easy in principle: write a new avatar handler that outputs `arkit_face`. But you inherit OAC's whole engine and Gradio/RTC stack.
- **Could replace or serve in this project:** It overlaps most with the project's face path (LAM + ARKit 52 + browser WebGL). Its websocket LAM-client protocol and A2E handler are a useful reference, and A2E could be a learned audio-to-blendshape baseline against the project's phoneme-to-viseme code. Do not run it as the live system: CUDA-oriented, cloud LLM/TTS defaults, and LLM-based interrupt judging.
- **Verdict:** **skip as a runtime; adapt code and protocol as a reference** (Apache-2.0). Optionally benchmark A2E vs. own visemes offline.

#### Kyutai Unmute (kyutai-labs/unmute)
- **What it does:** A cascaded voice system: browser frontend → websocket → Python backend → Kyutai STT (websocket server, Rust) + any OpenAI-compatible text LLM (vLLM/OpenRouter) + Kyutai TTS.
  - The backend uses FastRTC's `AsyncStreamHandler` abstraction over plain websockets.
  - The frontend uses `getUserMedia({echoCancellation: true})` and plays TTS through an AudioWorklet (WebAudio).
  - **Turn-taking:** Kyutai STT's semantic-VAD `pause_prediction` (>0.6 = pause, so reply).
  - **Barge-in:** interrupt when the bot is speaking and `pause_prediction < 0.4`, but only after `UNINTERRUPTIBLE_BY_VAD_TIME_SEC = 3`. The code comment says: "at least on Mac, the echo cancellation takes a while to kick in, at the start, so the ASR sometimes hears a bit of the TTS audio and interrupts the bot… A word from the ASR can still interrupt the bot."
  - **Latency:** TTS latency ~750 ms on one L40S, ~450 ms with STT/TTS/LLM on separate GPUs.
- **Link:** https://github.com/kyutai-labs/unmute ; https://github.com/kyutai-labs/delayed-streams-modeling
- **Licence:** code MIT. Kyutai STT/TTS weights: see the model cards (not re-checked here).
- **Status:** latest commit 2026-09-09 (slow); delayed-streams-modeling 2026-01-26 (dormant). Usable tool.
- **Hardware:** "a GPU with CUDA support and at least 16 GB VRAM… x86_64"; "Neither is running on Mac" supported.
- **Claude as LLM:** Any OpenAI-compatible endpoint (Anthropic's compat endpoint: **unverified**).
- **Could replace or serve in this project:** Not as a runtime. But it confirms the project's architecture: browser AudioWorklet + browser AEC + websocket + Kyutai STT. It also gives a ready barge-in rule using **the semantic VAD the project already has**. delayed-streams-modeling's `stt_from_mic_mlx.py --vad` exposes the same heads in MLX (`gen.step_with_extra_heads(...)`, `vad_heads[2]` as end-of-turn probability; it uses the `kyutai/stt-1b-en_fr-candle` repo for VAD weights).
- **Verdict:** **skip as a runtime; adopt its semantic-VAD barge-in gate and the echo-convergence grace period** as baselines to beat with VAP/MaAI.

#### TEN Framework / TEN Agent (TEN-framework/ten-framework), TEN VAD, TEN Turn Detection
- **What it does:** A multi-language (C++/Go/Python/TS) graph-based framework for real-time voice agents, with a visual designer (TMAN). The default examples use Agora RTC (App ID/certificate), OpenAI, Deepgram and ElevenLabs. A websocket example exists, as do lip-sync avatars through vendors (Trulience, HeyGen, …). Docker-based.
  - **TEN VAD:** streaming VAD; Python on Linux/macOS/Windows.
  - **TEN Turn Detection:** a text classifier (finished / unfinished / wait) built on Qwen2.5-7B.
- **Link:** https://github.com/TEN-framework/ten-framework ; https://github.com/TEN-framework/ten-vad ; https://github.com/TEN-framework/ten-turn-detection
- **Licence:** "Apache License v2.0 … with the following additional conditions". Among them: "You may not (i) host the TEN Framework or the Derivative Works on any End User devices… or (ii) Deploy the TEN Framework in a way that competes with Agora's offerings". The same pattern applies to ten-vad and ten-turn-detection. Running it on your own laptop may conflict with the end-user-device clause; treat it as legally awkward.
- **Status:** framework commit 2026-11-30; ten-vad 2026-12-01 (PyPI 1.0.6.10, 2026-11-27); turn-detection 2026-11-04. Active; production-grade (framework).
- **Hardware:** Docker-centric; Agora RTC is a cloud service. The 7B turn detector does not fit comfortably next to the rest within 12 GB.
- **Claude as LLM:** Through extensions (not checked; **unverified**).
- **Could replace or serve in this project:** No. FireRedChat's paper measured a 78.1 % false barge-in rate for "Ten" (vs LiveKit 33.4 %, FireRedChat 10.2 %) on their 1,000-utterance test.
- **Verdict:** **skip** (licence conditions, Agora dependency, weight).

#### FastRTC (gradio-app/fastrtc)
- **What it does:** Turns a Python function into a WebRTC or websocket audio/video stream mounted on FastAPI. It includes `ReplyOnPause` (Silero VAD) turn-taking, optional TTS/STT extras, and a "Talk to Claude" demo (Anthropic API).
- **Link:** https://github.com/gradio-app/fastrtc
- **Licence:** MIT.
- **Status:** latest commit 2026-10-21; PyPI 0.0.34, 2025-11-24. Slow; usable tool (pre-1.0).
- **Hardware:** Pure Python + aiortc; runs on Mac.
- **Could replace or serve in this project:** A light way to get a WebRTC return path from an existing Python server without adopting a full framework. Unmute uses its handler abstraction. Its turn-taking is VAD-pause only.
- **Verdict:** **adapt (optional).** It is the lightest route if you want browser playback over RTCPeerConnection for Chrome AEC while keeping your own server logic. Otherwise skip.

#### RealtimeSTT / RealtimeTTS / Linguflex (KoljaB)
- **What it does:** RealtimeSTT is a mic-to-text library with VAD, wake words and a browser streaming server; its default engine is faster-whisper, with newer Parakeet/Nemotron ORT engines and turn "preview". RealtimeTTS is a streaming TTS wrapper over many engines (Qwen recommended on NVIDIA; a CPU Qwen engine for Apple Silicon). Linguflex is a local voice assistant built on both (XTTS + RVC, Ollama/OpenAI).
- **Link:** https://github.com/KoljaB/RealtimeSTT ; https://github.com/KoljaB/RealtimeTTS ; https://github.com/KoljaB/Linguflex
- **Licence:** repos Apache-2.0 (RealtimeTTS PyPI metadata says MIT, which conflicts with the repo LICENSE); engines keep their own licences.
- **Status:** STT 2026-11-11 (PyPI 1.2.0), TTS 2026-11-10 (PyPI 0.8.10, 2026-09-27), Linguflex 2026-11-10. Active; usable tools.
- **Hardware:** CUDA preferred; Mac paths exist but are secondary.
- **Could replace or serve in this project:** No. The project already has better-fitting STT (Kyutai via MLX) and TTS (Kokoro with phoneme timings). There is no avatar path and no AEC.
- **Verdict:** **skip.**

#### Vocode (vocodedev/vocode-core)
- **What it does:** Voice-agent orchestration aimed at telephony and Zoom; supports Anthropic.
- **Link:** https://github.com/vocodedev/vocode-core
- **Licence:** MIT.
- **Status:** latest commit 2024-11-15; PyPI 0.1.113, 2024-06-17; README asks for community maintainers. Dormant.
- **Verdict:** **skip** (dormant, telephony focus).

#### Bolna (bolna-ai/bolna)
- **What it does:** Telephony voice-agent orchestration (Twilio/Plivo) over cloud ASR/LLM/TTS providers; Docker local setup.
- **Link:** https://github.com/bolna-ai/bolna
- **Licence:** MIT-style text (copyright 2023 Bolna).
- **Status:** latest commit 2026-12-01; PyPI 0.11.66. Active; production for telephony.
- **Verdict:** **skip** (telephony and cloud providers; no avatar or local Mac story).

#### Hugging Face speech-to-speech (huggingface/speech-to-speech)
- **What it does:** A local voice agent: Silero VAD → Parakeet TDT → Qwen3.5-4B → Qwen3-TTS, every stage swappable.
  - The server speaks the **OpenAI Realtime protocol** over websocket and WebRTC.
  - The Mac config runs fully locally (MLX LM, mlx-audio); it suggests 16 GB unified memory for the LLM.
  - Kokoro is optional (Python <3.13 on macOS).
  - The packaged mic client has `--echo-cancellation`: an `EchoCanceller` built on `pywebrtc_audio.AudioProcessor`, which queues speaker references by their playback time and aligns them to capture times on a shared clock.
- **Link:** https://github.com/huggingface/speech-to-speech
- **Licence:** Apache-2.0 (code).
- **Status:** latest commit 2026-12-01. Active; usable tool.
- **Could replace or serve in this project:** Not as orchestration (it has no avatar, and the LLM sits in the loop). Its **`echo_canceller.py` is a working reference** for server-side AEC3 with playback-time alignment, which is exactly the piece the project needs if it does AEC in Python.
- **Verdict:** **adapt** (copy the AEC alignment pattern); skip the pipeline.

#### mlx-audio (Blaizzy/mlx-audio)
- **What it does:** An MLX library for TTS, STT and STS on Apple Silicon. It includes Kokoro, Silero VAD (MLX), Voxtral Realtime, and STS models including a full-duplex "Haru-4B". It has a web/API server.
- **Link:** https://github.com/Blaizzy/mlx-audio
- **Licence:** MIT (code); models vary.
- **Status:** latest commit 2026-11-30; PyPI 0.6.9. Active; usable tool.
- **Verdict:** **skip as orchestration.** It is a model runtime, relevant to other sections (Kokoro on MLX).

#### Local Chinese digital-human stacks (VideoChat, Duix, LiveTalking, DH_live)
- **VideoChat (Henry-23/VideoChat):** cascaded ASR-LLM-TTS-THG or end-to-end GLM-4-Voice. First packet ~3 s (cascade) or ~7 s (end-to-end) on one A100. CUDA 12.2. MIT. Last commit 2025-12-18 (slow). **skip.**
- **Duix-Avatar (duixcom):** a video-trained 2D avatar, Docker + NVIDIA GPU. "DUIX.COM COMMUNITY LICENSE": free commercial use below 100k users or $10M revenue. Last commit 2026-04-21. **skip.**
- **Duix-Mobile:** an on-device Android/iOS avatar SDK; claims <120 ms on Snapdragon 8 Gen 2; supports barge-in; same community licence; 2026-08-05. **skip** (mobile SDK, 2D video avatar).
- **LiveTalking (lipku, formerly metahuman-stream):** wav2lip/MuseTalk-style streaming avatar with WebRTC/RTMP output; badge says linux/win/mac but tested on CUDA 12.8. Apache-2.0. Active (2026-11-30). **skip** (pixel video avatar, CUDA).
- **DH_live / DH_live_mini (kleinlee):** a 2D web-inference avatar running on CPU, plus a VAD-ASR-LLM-TTS demo server. README says MIT, but there is no LICENSE file at the repo root. Last commit 2026-08-16. **skip.**
- All of these render pixel video of a 2D or video avatar. None drives a FLAME/3DGS head from ARKit blendshapes, so none fits the LAM path.

#### FireRedChat (FireRedTeam/FireRedChat)
- **What it does:** A fully self-hosted full-duplex cascade built on **forks of livekit/agents and the agents-playground**, with a LiveKit RTC server, Redis, and FireRedASR/FireRedTTS servers.
  - **pVAD:** personalized, conditioned on an ECAPA-TDNN target-speaker embedding; 10 ms steps; causal convolutions + GRU.
  - **EoT model:** 170M parameters.
  - **Paper (Table 2):** false barge-in rate 10.2 % vs LiveKit 33.4 % vs TEN 78.1 %.
  - pVAD targets "background noise and non-target speakers". The paper does not discuss AEC or self-echo.
- **Link:** https://github.com/FireRedTeam/FireRedChat ; https://arxiv.org/abs/2509.06502
- **Licence:** repo badge Apache-2.0; pVAD/EoT weight licences on HF not checked (**unverified**).
- **Status:** latest commit 2025-09-28. Dormant; research code.
- **Hardware:** CUDA servers (**unverified** for Mac).
- **Verdict:** **skip as a stack.** The pVAD idea (reject anything that is not the enrolled user's voice, which includes the avatar's own voice) is worth testing as a barge-in gate if the weights are usable.

---

### 2. Echo cancellation, barge-in and turn-taking

#### Browser AEC (Chrome WebRTC AEC3 via `getUserMedia({echoCancellation})`)
- **What sources say:**
  - **Which playback is cancelled:**
    - A Chromium blog post (M68 era) says Chrome's software canceller "uses an internal loopback to get the playout audio to cancel"; it does not name the playout paths.
    - Users on webrtc/samples#1243 (opened 2019, still open) report that "Chrome (both desktop and Android) does not support echo cancellation of any non-webrtc audio"; only audio received on an RTCPeerConnection track is cancelled. They cite Chromium bug 687574.
    - A `chrome://flags/#chrome-wide-echo-cancellation` flag moved processing into the audio service "thereby cancelling echoes from more audio sources", with mixed user reports (2022). Whether it is default-on in current Chrome is **unverified**.
    - A vendor (Atmoky) and Babylon.js forum users describe the workaround: route WebAudio output through a loopback RTCPeerConnection pair into an `<audio>` element. Secondary source, page unavailable at fetch time.
    - Safari reportedly cancels non-WebRTC audio (user report).
  - **New constraint values:** Chromium "Intent to Ship: echoCancellationMode" (2025-08-22) adds `echoCancellation: "all" | "remote-only"` to control "how much of the user system playout (all, or only audio received from PeerConnections) is removed". The estimated milestone was **M141**, on all six Blink platforms. MDN: `true` "must attempt to cancel at least as much as remote-only and should attempt to cancel as much as all". Shipped status in current stable is **unverified**; feature-detect it via `getCapabilities()`.
  - **Firefox:** cancels only when mic and playback are in the same audio graph at the native rate (Mozilla engineer, quoted on #1243).
  - **Different output device:** the M68 post says early macOS native AEC "could only cancel echo from the default output device". With headphones, no echo reaches the mic.
  - **Counter-evidence:** Unmute plays through an AudioWorklet and relies on `echoCancellation: true`, noting only that on Mac it "takes a while to kick in". So WebAudio output may be cancelled in some current browser/OS combinations (browser not stated).
- **Link:** https://developer.chrome.com/blog/more-native-echo-cancellation ; https://github.com/webrtc/samples/issues/1243 ; https://groups.google.com/a/chromium.org/g/blink-dev/c/x5nfoaUAUWY ; https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation
- **Licence:** n/a (browser).
- **Status:** shipping; the `"all"` mode is new.
- **Could replace or serve in this project:** Keep it on as stage 1. **Test it now**: play Kokoro through the current WebAudio path at desk volume, record the post-AEC mic stream, and run Kyutai STT on it. If echo leaks, the order of fixes is:
  1. Request `echoCancellation: "all"` when `getCapabilities()` lists it.
  2. Play TTS through a loopback RTCPeerConnection (or a real WebRTC return path: Pipecat SmallWebRTC or FastRTC).
  3. Add server-side AEC3 (next entry).
- **Verdict:** **adopt (keep), but verify with a measurement.** Do not rely on it alone for barge-in.

#### WebRTC AEC3 standalone in Python
- **What it does:** The same AudioProcessing module that Chrome uses (AEC3 + noise suppression + AGC + high-pass filter). You feed it the far-end (TTS) and near-end (mic) streams in 10 ms frames. Options:
  - **`livekit` (pip, `livekit.rtc.AudioProcessingModule`):** `process_reverse_stream(far)`, `process_stream(near)`, `set_stream_delay_ms()`; 10 ms frames required; wheels for macOS arm64 (1.3.0, 2026-11-16). Works without a LiveKit server: it is an FFI to the Rust/WebRTC core and its test processes WAV files offline. Apache-2.0. Active.
  - **`pywebrtc-audio` (strands-labs):** `AudioProcessor(sample_rate, echo_cancellation, noise_suppression, auto_gain_control, stream_delay_ms)`, `process(near, far)`, plus `speech_probability`. Wheels for macOS arm64, Python 3.10–3.14. Apache-2.0. Commit 2026-09-03, PyPI 0.2.0. Used by HF speech-to-speech.
  - **freedesktop `webrtc-audio-processing` (C++ library, v2.1):** the packaging-friendly upstream copy used by PulseAudio/PipeWire; commit 2025-11-10; meson build; BSD-style licence (WebRTC; **unverified** exact text).
  - **`webrtc-audio-processing` (xiongyihui, pip 0.1.3, 2019):** old SWIG binding of the pre-AEC3 code. Dormant; **skip**.
  - **`aec-audio-processing` (pip 1.0.1, 2025-09):** Windows wheels only. **skip**.
- **Link:** https://github.com/livekit/python-sdks (livekit-rtc/livekit/rtc/apm.py) ; https://github.com/strands-labs/pywebrtc-audio ; https://gitlab.freedesktop.org/pulseaudio/webrtc-audio-processing
- **Hardware:** CPU, negligible load.
- **Could replace or serve in this project:** The Python server knows exactly what TTS PCM it sent, so it can run AEC3 on the incoming mic stream with that as the reference.
  - **The hard part is delay alignment:** browser playout latency + AudioWorklet buffering + the websocket hop.
    - AEC3 has an internal delay estimator, but needs a rough `stream_delay_ms`.
    - Better: have the page report its AudioContext `outputLatency` / playback timestamps per chunk, as HF speech-to-speech's `EchoCanceller` does with DAC times.
  - **Stacking with the browser AEC:** running it after Chrome's AEC means two cancellers in series. Expect some non-linear-processing artefacts on double-talk (**unverified**; measure).
  - **Alternative:** turn browser AEC off and do AEC only on the server, using the raw mic plus the reference.
- **Verdict:** **adopt `livekit.rtc.AudioProcessingModule` or `pywebrtc-audio`** as server-side stage 2, with timestamps from the page. Prefer `pywebrtc-audio`: it is smaller, and it has a public end-to-end example for voice agents.

#### SpeexDSP echo canceller
- **What it does:** Classic MDF/NLMS echo canceller plus preprocessor.
- **Link:** https://github.com/xiph/speexdsp ; Python binding https://github.com/xiongyihui/speexdsp-python
- **Licence:** BSD-style (Xiph.org copyright).
- **Status:** speexdsp commit 2025-07-05 (slow). Python binding 2018 (PyPI 0.1.1, sdist only): dormant.
- **Verdict:** **skip.** AEC3 bindings with arm64 wheels exist and are better maintained.

#### macOS Voice Processing I/O (AVAudioEngine `setVoiceProcessingEnabled`, `kAudioUnitSubType_VoiceProcessingIO`)
- **What it does:** Apple's system echo canceller, noise suppressor and AGC.
  - Per WWDC19 session 510 it cancels audio the device itself produces. Both input and output nodes must be in voice-processing mode, set while the engine is stopped.
  - Apple-engineer forum answer: needs "a short convergence period… typically >20 dB" suppression.
  - Developer reports:
    - errors when input and output devices differ;
    - the input format can jump to 5 channels;
    - other-audio ducking is controllable on macOS 14+.
  - It works only for audio rendered through the same engine/aggregate device. Audio played by the browser is not referenced unless VPIO is the system path (**unverified**).
- **Link:** https://developer.apple.com/videos/play/wwdc2019/510/ ; https://developer.apple.com/forums/thread/829771 ; https://developer.apple.com/forums/thread/810129 ; https://developer.apple.com/forums/thread/771530
- **Licence:** OS API (proprietary, free to use).
- **Status:** shipping OS feature.
- **Hardware:** native on M1 Pro.
- **Could replace or serve in this project:** Only if audio I/O moves out of the browser into a native helper (Swift, or PyObjC) that both plays Kokoro and captures the mic. That would replace the browser AudioWorklet path. It is likely the best-quality AEC on a MacBook's built-in speakers and mics (**unverified**, no benchmark found), but it changes the architecture.
- **Verdict:** **skip for now.** Keep as plan C if browser + server AEC3 still leaks enough to cause false barge-ins.

#### Barge-in strategies in frameworks (what to copy)
- **LiveKit:**
  - VAD-based interruption with `min_duration` 0.5 s and optional `min_words`.
  - **`resume_false_interruption`** (default on): pause, then resume the agent's speech if the user goes silent for `false_interruption_timeout` (2 s).
  - `backchannel_boundary` (1 s at the start and end of each agent turn).
  - The adaptive interruption model: cloud only.
- **Pipecat:**
  - Start strategies: VAD; transcription; `MinWordsUserTurnStartStrategy(min_words=3)` (example `turn-management-interruption-config.py`); wake phrase; external.
  - User-mute strategies: always, first speech, during function calls, until the first bot reply completes.
  - Interruptions are broadcast as `InterruptionFrame`, which flushes TTS and output queues.
- **Unmute:** semantic-VAD threshold (`pause_prediction < 0.4`) plus a 3 s grace period at session start, because Mac AEC converges slowly. ASR words can still interrupt.
- **OpenAvatarChat duplex:** a cloud LLM judges whether overlapping speech is a real interruption (2–3 s request timeout). Too slow and not local.
- **What sources say about self-voice leakage and false barge-ins:**
  - Unmute's comment, quoted above: ASR hears TTS before AEC converges on Mac.
  - FireRedChat's measured false barge-in rates: LiveKit 33.4 %, TEN 78.1 %, FireRedChat 10.2 %.
  - LiveKit's claim: its model rejects 51 % of VAD-triggered barge-ins as false.
  - None of these reports separate self-echo from other false triggers.
- **Verdict:** **adopt the mechanics, not the frameworks:**
  - a pause-then-resume false-interruption policy;
  - a grace window after the bot starts speaking;
  - requiring Kyutai-STT words or semantic-VAD evidence before a hard interrupt.

  Replace the hand thresholds with the learned model's outputs once it is measured. The project rule is that full-duplex behaviour comes from a learned model.

#### LiveKit turn detector (livekit/turn-detector)
- **What it does:** Text end-of-utterance model: Qwen2.5-0.5B-Instruct distilled; int8 ONNX; CPU; <500 MB RAM; 14 languages; last 6 turns / 128 tokens of transcript.
- **Link:** https://huggingface.co/livekit/turn-detector
- **Licence:** weights under the LiveKit Model License (framework-locked; see above).
- **Status:** HF updated 2026-02-11; plugin 1.9.0 (2026-11-25). Active.
- **Verdict:** **skip** (licence forbids use outside LiveKit Agents; text-only).

#### TEN Turn Detection / TEN VAD
- **TEN Turn Detection:** Qwen2.5-7B text classifier (finished / unfinished / wait). Too heavy, and Apache-2.0 with TEN's additional conditions. **skip.**
- **TEN VAD:** fine as a Silero alternative, but carries the same licence conditions. **skip** (Silero, MIT, or the MaAI VAD are cleaner).

#### Smart Turn v3
See section 1. **Adopt as the end-of-turn baseline only.**

#### VAP (ErikEkstedt/VoiceActivityProjection)
- **What it does:** The original Voice Activity Projection model. A stereo (user and system channel) CPC encoder plus a cross-attention transformer predicts near-future voice activity bins, from which turn shift/hold is derived.
- **Link:** https://github.com/ErikEkstedt/VoiceActivityProjection
- **Licence:** code MIT; weights: see the repo (not re-checked).
- **Status:** latest commit 2023-03-22. Dormant; research code.
- **Verdict:** **skip the original repo for live use.** MaAI is its maintained real-time packaging.

#### MaAI (MaAI-Kyoto/MaAI, pip `maai`)
- **What it does:** A real-time, CPU-capable packaging of VAP and related models: turn-taking VAP (`p_now`, `p_future`), backchannel prediction, nodding, three-party VAP (in development), and, new in 2026:
  - a **cross-channel VAD** (2026-08-09) that "even when one speaker's voice leaks into the other speaker's microphone (crosstalk)… can still decide who is actually talking";
  - **backchannel detection `bc_det`** (detect that the user's short utterance *is* a backchannel, not a turn start);
  - a single-channel VAP (2026-08-30);
  - noise-robust ("mc") models as the default.

  Encoders: CPC (10/20/50 Hz) or Mimi (12.5 Hz, `normal-ver2`). `MaaiMultiple` shares one encoder across several heads. English VAD training data includes Switchboard and **Seamless Interaction**.
- **Link:** https://github.com/MaAI-Kyoto/MaAI ; https://huggingface.co/maai-kyoto
- **Licence:** code MIT. Weights per HF card: `vap_en`, `vap_mc_en`, `vad_en` are **CC BY-NC-ND 4.0**; `vap_bc_en` MIT; `bc_det_en` has no licence field (**no licence stated**).
- **Status:** latest commit 2026-11-28; PyPI 0.2.28, 2026-11-28. Active; research-grade, usable.
- **Hardware:** CPU (the PyPI default installs CPU PyTorch); fits easily.
- **Could replace or serve in this project:** It is the strongest candidate for the learned live barge-in and backchannel layer.
  - **Inputs:** channel 1 = mic after AEC; channel 2 = the TTS signal the engine is playing (clean, known exactly).
  - **Model roles:**
    - `vad` (2-ch) separates residual self-echo from user speech. Note: it was trained on crosstalk between human mics; loudspeaker echo through AEC residue is **unverified**.
    - `bc_det` decides that a user "mm-hm" during bot speech is not a barge-in.
    - `vap` `p_future` decides shift/hold.
    - `bc` / `nod` drive listener behaviour in the RenderFrames.
  - **Licence:** NC-ND weights are acceptable for non-commercial research. ND forbids distributing fine-tuned derivatives.
- **Verdict:** **adopt** as the live learned turn/barge-in/backchannel model (already a project candidate). Run it 2-channel with the TTS reference.

#### Learned full-duplex barge-in handling: other sources
- **LiveKit adaptive interruption:** audio encoder + CNN, trained on "hundreds of hours of real human speech", cloud only. See above.
- **FireRedChat pVAD:** speaker-conditioned; Apache repo; dormant. See above.
- **FlexDuo (arXiv 2502.13472):** a pluggable duplex control module; reports a 24.9 % lower false-interruption rate than integrated full-duplex baselines on Fisher. Code availability not checked (**unverified**).
- **SALMONN-omni (arXiv 2411.18138):** an end-to-end model with state tokens covering barge-in and echo. Replaces the LLM, so it cannot carry Claude. **skip.**
- **Moshi (kyutai-labs/moshi):** full-duplex speech-to-speech; runs on MLX; last commit 2026-05-16; code Apache/MIT. Replaces the LLM, so it does not fit a Claude-based design. **skip** for orchestration.
- **mlx-audio's "Haru-4B" full-duplex STS:** listed in mlx-audio. Not evaluated; **unverified.**

---

### Verdicts for this project

1. **Live orchestration and transport: keep your own Python websocket server.**
   - Borrow Pipecat's patterns:
     - frame types for interruption;
     - in-order message frames for RenderFrames;
     - external-turn-strategy hooks for a learned model.
   - Borrow LiveKit's false-interruption resume and backchannel boundary.
   - Borrow Unmute's semantic-VAD barge-in gate. The Kyutai STT `step_with_extra_heads` VAD heads are available in moshi-mlx.
   - Reconsider Pipecat (BSD-2, SmallWebRTC, fully local on Mac) only if the server becomes hard to maintain. Skip LiveKit Agents, OpenAvatarChat, Unmute and TEN as runtimes.
2. **AEC, in this order:**
   1. Measure the current browser AEC with WebAudio playback (record the post-AEC mic during Kokoro speech; count Kyutai STT words and VAD triggers).
   2. Request `echoCancellation: "all"` where `getCapabilities()` offers it.
   3. If leakage remains, either play TTS through an RTCPeerConnection (loopback in the page, or a FastRTC/aiortc return path) or add server-side WebRTC AEC3 (`pywebrtc-audio` or `livekit.rtc.AudioProcessingModule`), using the exact TTS PCM as reference and playback timestamps reported by the page, following HF speech-to-speech's `EchoCanceller`.
   4. Native macOS VPIO only as plan C, since it means moving audio I/O out of the browser.
3. **Barge-in and turn-taking:**
   - **Primary:** MaAI 2-channel (mic-after-AEC + TTS reference): `vap` for shift/hold, `vad` for who-is-talking under crosstalk, `bc_det` to ignore user backchannels, `bc`/`nod` for listener behaviour.
   - **Baselines to measure against:** Smart Turn v3 (end of turn), Kyutai semantic VAD, LiveKit-style VAD + min-duration + false-interruption resume.
   - **Licence:** MaAI English VAP/VAD weights are CC BY-NC-ND (research only).

---

### Sources
- https://github.com/pipecat-ai/pipecat (README, pyproject.toml, src/pipecat/services/*, transports/*, turns/*, audio/turn/*, examples/turn-management/*, examples/video-avatar/*; git log)
- https://pypi.org/pypi/pipecat-ai/json
- https://github.com/pipecat-ai/smart-turn (README; git log) ; https://huggingface.co/api/models/pipecat-ai/smart-turn-v3
- https://github.com/pipecat-ai/small-webrtc-prebuilt (git log) ; https://github.com/pipecat-ai/pipecat-examples (tree)
- https://github.com/kwindla/macos-local-voice-agents (README; git log)
- https://github.com/livekit/agents (README, livekit-agents/livekit/agents/voice/turn.py, inference/interruption.py, voice/avatar/_types.py, plugins bithuman/anthropic READMEs; git log)
- https://github.com/livekit/livekit (README) ; https://github.com/livekit/python-sdks (livekit-rtc/livekit/rtc/apm.py, tests/rtc/test_apm.py)
- https://pypi.org/pypi/livekit/json ; https://pypi.org/pypi/livekit-agents/json ; https://pypi.org/pypi/livekit-plugins-turn-detector/json
- https://huggingface.co/livekit/turn-detector (README, LICENSE)
- https://docs.livekit.io/agents/logic/turns/adaptive-interruption-handling.md
- https://livekit.com/blog/adaptive-interruption-handling
- https://community.livekit.io/t/roadmap-for-adaptive-interruption-handling-in-self-hosted-livekit-workers/1172 (search snippet only)
- https://github.com/HumanAIGC-Engineering/OpenAvatarChat (readme_en.md, docs/en/*, config/chat_with_lam_duplex.yaml, src/handlers/*; git log)
- https://github.com/HumanAIGC-Engineering/OpenAvatarChat-WebUI (git log) ; https://github.com/aigc3d/LAM_Audio2Expression (README; git log) ; https://github.com/aigc3d/LAM_WebRender (git log)
- https://github.com/TMElyralab/MuseTalk (README, LICENSE)
- https://github.com/kyutai-labs/unmute (README, unmute/unmute_handler.py, frontend/src/app/useAudioProcessor.ts, pyproject.toml)
- https://github.com/kyutai-labs/delayed-streams-modeling (README, scripts/stt_from_mic_mlx.py)
- https://github.com/kyutai-labs/moshi (git log, licences)
- https://github.com/TEN-framework/ten-framework (README, LICENSE) ; https://github.com/TEN-framework/ten-vad (README) ; https://github.com/TEN-framework/ten-turn-detection (README)
- https://github.com/gradio-app/fastrtc (README, pyproject.toml)
- https://github.com/KoljaB/RealtimeSTT ; https://github.com/KoljaB/RealtimeTTS ; https://github.com/KoljaB/Linguflex (READMEs, LICENSE)
- https://github.com/vocodedev/vocode-core (README) ; https://github.com/bolna-ai/bolna (README, LICENSE)
- https://github.com/huggingface/speech-to-speech (README, src/speech_to_speech/api/openai_realtime/echo_canceller.py, audio_client.py)
- https://github.com/Blaizzy/mlx-audio (README)
- https://github.com/Henry-23/VideoChat ; https://github.com/duixcom/Duix-Avatar ; https://github.com/duixcom/Duix-Mobile ; https://github.com/lipku/LiveTalking ; https://github.com/kleinlee/DH_live (READMEs, LICENSE)
- https://github.com/FireRedTeam/FireRedChat (README) ; https://arxiv.org/html/2509.06502v1
- https://arxiv.org/html/2502.13472v1 (FlexDuo; search snippet) ; https://br.arxiv.org/pdf/2411.18138 (SALMONN-omni; search snippet)
- https://github.com/MaAI-Kyoto/MaAI (README, readme/vap.md, readme/vad.md, readme/bc_det.md) ; https://huggingface.co/api/models?author=maai-kyoto ; https://huggingface.co/api/models/maai-kyoto/{vap_en,vap_mc_en,vad_en,bc_det_en,vap_bc_en} ; https://pypi.org/pypi/maai/json
- https://github.com/ErikEkstedt/VoiceActivityProjection (LICENSE; git log)
- https://github.com/strands-labs/pywebrtc-audio (README, LICENSE) ; https://pypi.org/pypi/pywebrtc-audio/json
- https://gitlab.freedesktop.org/pulseaudio/webrtc-audio-processing (README, meson.build)
- https://github.com/xiongyihui/python-webrtc-audio-processing (README) ; https://pypi.org/pypi/webrtc-audio-processing/json ; https://pypi.org/pypi/aec-audio-processing/json
- https://github.com/xiph/speexdsp (COPYING) ; https://pypi.org/pypi/speexdsp/json
- https://developer.chrome.com/blog/more-native-echo-cancellation
- https://github.com/webrtc/samples/issues/1243
- https://groups.google.com/a/chromium.org/g/blink-dev/c/x5nfoaUAUWY
- https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation
- https://docs.atmoky.com/known-issues and https://forum.babylonjs.com/t/browser-audio-cancellation-doesnt-work-using-babylons-sound-component/16759 (search snippets only; page returned 503)
- https://developer.apple.com/videos/play/wwdc2019/510/ ; https://developer.apple.com/forums/thread/829771 ; https://developer.apple.com/forums/thread/810129 ; https://developer.apple.com/forums/thread/771530 (search snippets)

---

## Part 2. Streaming TTS, audio-to-face, Gaussian-avatar renderers and Apple Silicon runtimes

**Summary (as of 2026-12-01).**
- **Voice:** keep Kokoro-82M. It is still the only small, Apache-licensed TTS whose inference code returns per-phoneme durations, and the project's viseme code depends on those. Kokoro does not stream inside an utterance (it is non-autoregressive), so "streaming" means splitting the reply into sentences. The best path inside the Python+MLX engine is mlx-audio's `KokoroPipeline` (active, MIT, same `join_timestamps` code as `kokoro` pip). Keep `kokoro` pip (dormant since 2025-08) as the fallback.
- **Voice alternatives:** Kyutai TTS 1.6B is the only TTS that streams text in and returns word timestamps, but at 1.8B parameters it is heavy for a 12 GB budget. Kyutai Pocket TTS (100M, CPU, ~200 ms to first audio) is the light streaming alternative, but it returns no timings. The LLM-codec TTS models (CSM, Orpheus, Chatterbox, Qwen3-TTS, VoxCPM, NeuTTS, VibeVoice) give no phoneme timings, and several are dormant or retired.
- **Mouth/face from audio:** LAM_Audio2Expression (Apache) outputs 52 ARKit blendshapes adapted to LAM's FLAME head, so it matches the project's renderer exactly. It has a chunked streaming mode with 64 frames (~2.1 s) of context. A fused CPU ONNX export exists (`myned-ai/wav2arkit_cpu`, Apache, card claims 22x real time). TTS audio is produced ahead of playback, so its chunk latency can be hidden. NVIDIA Audio2Face-3D is open (MIT SDK, NVIDIA Open Model License weights) but needs CUDA/TensorRT; there is no Mac path. Most academic models (FaceFormer, CodeTalker, SelfTalk, EmoTalk, UniTalker, DiffPoseTalk) are dormant, offline, vertex- or FLAME-space, or NC-licensed.
- **Renderer:** keep LAM_WebRender (npm `gaussian-splat-renderer-for-lam`, MIT). It is the only renderer that loads LAM's avatar ZIP and applies ARKit blendshapes. Its risk: it is a built-only fork of the unmaintained GaussianSplats3D (WebGL, CPU/WASM sort), and its last npm release is an alpha from 2026-04. The best fallback is Spark (sparkjs, MIT, active, dynamic and skinned splats), with LAM's deformation ported to it.
- **Mac runtimes:** MLX (active) remains the backbone. moshi-mlx has had no PyPI release since 2025-08. parakeet-mlx (active, streaming) is a good alternative to mlx-whisper (no PyPI release since 2025-08) for the final transcript. Use Silero VAD or TEN VAD on CPU, and ONNX Runtime (CoreML EP or CPU) for small ONNX models such as wav2arkit. The best Core ML tools (WhisperKit, FluidAudio, kokoro-coreml) are Swift-only, so they need a sidecar.
- **Main gaps:** no open, causal, low-latency audio-to-ARKit model with a published Mac runtime and stated latency. No published Apple Silicon fps for LAM_WebRender or Spark. No source-verified time-to-first-audio figure for Kokoro on M1 Pro (measure it).

---

### 1. Sentence-level / streaming TTS on Apple Silicon

#### Kokoro-82M (the model)
- **What it does:** 82M-parameter StyleTTS2-style TTS (non-autoregressive). It predicts a duration per phoneme (`pred_dur`, 40 frames/s at 24 kHz). The pipelines turn these into per-token `start_ts`/`end_ts`. Phonemisation uses misaki, with an espeak-ng fallback.
- **Link:** https://huggingface.co/hexgrad/Kokoro-82M
- **Licence:** weights Apache-2.0 (HF card). misaki Apache. espeak-ng (optional fallback) is GPL. HeadTTS notes that it avoids GPL modules.
- **Status:** HF weights last modified 2025-04-10. Stable, no newer version. Mature.
- **Hardware:** small enough for CPU, MPS, MLX, ONNX/WebGPU and Core ML (see the paths below).
- **Could replace or serve in this project:** already in use (af_bella). It is the only small TTS here whose timings come directly from the model, which the 52-blendshape viseme track needs.
- **Verdict:** **adopt (keep)**: Apache, tiny, and it returns phoneme durations. No newer model beats it on that combination.

#### kokoro (pip, `KPipeline` generator)
- **What it does:** official PyTorch inference library. `KPipeline(text, voice, split_pattern=r'\n+')` is a generator yielding `(graphemes, phonemes, audio)` per segment. It splits long segments at ≤510 phonemes using punctuation ("waterfall" `!.?…` → `:;` → `,—`). `Result.tokens` carry `start_ts`/`end_ts` from `join_timestamps(tokens, pred_dur)`. Mac GPU is used via `PYTORCH_ENABLE_MPS_FALLBACK=1` (README).
- **Link:** https://github.com/hexgrad/kokoro · https://pypi.org/project/kokoro/
- **Licence:** code Apache-2.0. Weights Apache-2.0.
- **Status:** latest commit 2025-08-06 (git). PyPI 0.9.4 on 2025-04-05. Dormant. Usable tool.
- **Hardware:** CPU or MPS. A user report (HF discussion, anecdotal) gives ~11x real time on M3 Max CPU **(unverified)**.
- **Could replace or serve in this project:** the current path, presumably. To start speech early, pass one sentence at a time (set `split_pattern` to sentence punctuation, or feed sentences as Claude produces them). Time to first audio then equals the synthesis time of the first sentence.
- **Verdict:** **adopt as fallback**: correct timestamps, but upstream is dormant.

#### Kokoro in mlx-audio (`mlx_audio.tts.models.kokoro`)
- **What it does:** MLX port of Kokoro (bf16/8/6/4-bit weights at `mlx-community/Kokoro-82M-*`). Its `KokoroPipeline` is a copy of the `kokoro` pip pipeline, including `join_timestamps` → `MToken.start_ts/end_ts` (checked in source, `pipeline.py`). Caveat: the high-level `model.generate()` yields `GenerationResult` (audio, RTF, peak memory) **without** `pred_dur`/tokens. To get timings, call the `KokoroPipeline` directly.
- **Link:** https://github.com/Blaizzy/mlx-audio (`mlx_audio/tts/models/kokoro/`)
- **Licence:** code MIT. Weights Apache-2.0.
- **Status:** latest commit 2026-11-30 (git). PyPI 0.6.9 on 2026-11-30. Active. Usable tool.
- **Hardware:** Apple Silicon (MLX). The kokoro-coreml card reports mlx-audio 0.4.3 peak memory of 801 MB on an M1 Mini (16 GB) for a 30 s clip, and says "the pinned mlx-audio fails every 3 s input" in its test. An HF discussion reports NaN/silent output with mlx-audio 0.4.4 bf16 **(both third-party; re-test on 0.6.x)**.
- **Could replace or serve in this project:** keeps TTS on MLX next to moshi-mlx and mlx-whisper (one framework, one process). It runs sentence by sentence and keeps phoneme timings.
- **Verdict:** **adopt** as the primary Kokoro path. Call `KokoroPipeline` for timings, and check audio parity against `kokoro` pip before switching.

#### kokoro-onnx
- **What it does:** ONNX Runtime inference for Kokoro. `create_stream()` is an async generator over batches. `create_timed()` returns per-phoneme `Timing(start, end)` **only** for models exported with a `duration` output (`has_timings`): the zh v1.1 export or any model built with `scripts/export.py`. The default `kokoro-v1.0.onnx` does not report durations (per `examples/with_timestamps.py`). README: "near real-time on macOS M1", ~300 MB (~80 MB quantised).
- **Link:** https://github.com/thewh1teagle/kokoro-onnx
- **Licence:** code MIT. Model Apache-2.0.
- **Status:** latest commit 2026-09-01 (git). PyPI 0.6.1 on 2026-08-19. Slow. Usable tool.
- **Hardware:** CPU (ORT). The CoreML EP is selectable through providers **(not benchmarked by source)**.
- **Could replace or serve in this project:** a PyTorch-free Kokoro, if MLX or PyTorch is unwanted in the TTS worker. It needs a self-exported duration model for visemes.
- **Verdict:** **skip** unless dropping PyTorch/MLX. It brings no timing advantage and needs an extra export step.

#### kokoro.js / HeadTTS (browser Kokoro)
- **What it does:** `kokoro-js` (Transformers.js) runs Kokoro in the browser on WebGPU or WASM. `tts.stream(TextSplitterStream)` accepts text pushed word by word (LLM-style) and yields `{text, phonemes, audio}` per sentence. It gives **no timestamps**. HeadTTS (met4citizen) wraps `onnx-community/Kokoro-82M-v1.0-ONNX-timestamped` and returns **phoneme-level timestamps and Oculus viseme IDs** in the browser (WebGPU/WASM) or from a Node server. Its README notes it is English only and that the WASM fallback is "much slower".
- **Link:** https://github.com/hexgrad/kokoro/tree/main/kokoro.js · https://github.com/met4citizen/HeadTTS
- **Licence:** kokoro-js Apache-2.0 (repo licence). HeadTTS MIT, with an Apache-2.0 model.
- **Status:** kokoro-js npm 1.2.1 on 2025-05-03 (dormant). HeadTTS latest commit 2026-11-28 (active). Usable tools.
- **Hardware:** browser WebGPU (Chrome/Safari on Mac). No M1 figures stated.
- **Could replace or serve in this project:** moving TTS into the page would take it out of the Python engine's process and memory. It would also cut out the TTS-audio websocket hop. HeadTTS's phoneme→Oculus viseme tables are a reference for the project's own mapping.
- **Verdict:** **skip for now**: the engine orchestrates timing in Python. Revisit HeadTTS if TTS moves to the browser.

#### kokoro-coreml (Core ML / ANE)
- **What it does:** Kokoro-82M split into Core ML stages across ANE, GPU and CPU (Swift). Card table: M1 Mini synthesises 3 s of audio in 95 ms and 27.4 s in 309 ms. Peak memory on M1 Mini at 30 s is 375 MB vs 801 MB for mlx-audio 0.4.3. The author calls it "2x faster than MLX" (self-reported).
- **Link:** https://huggingface.co/mattmireles/kokoro-coreml
- **Licence:** Apache-2.0 (HF card).
- **Status:** HF last modified 2026-10-25. Active. Single-author port.
- **Hardware:** Apple Silicon (macOS/iOS).
- **Could replace or serve in this project:** fastest and lowest-memory Kokoro on M1, but Swift-only. Using it means a sidecar process. Whether it exposes durations is not stated **(unverified)**.
- **Verdict:** **skip** (Swift sidecar). Note it as the ceiling for Kokoro speed on this Mac.

#### Kyutai TTS (Delayed Streams Modeling, `kyutai/tts-1.6b-en_fr`)
- **What it does:** streams in text and out audio. It starts audio after "the first few words" and outputs **word timestamps** with the audio (Kyutai project page). Kyutai states 220 ms from first text token to first audio chunk (GPU). The model card says it is "actually 1.8B parameters": a 1B backbone plus a 600M depth transformer, Mimi codec at 12.5 Hz, audio delayed 1.28 s relative to text. Voice conditioning uses precomputed embeddings only (no free cloning). The MLX script `scripts/tts_mlx.py` advises `--quantize 8` or `4` "if the model is not fast enough to keep with real-time".
- **Link:** https://github.com/kyutai-labs/delayed-streams-modeling · https://huggingface.co/kyutai/tts-1.6b-en_fr · https://arxiv.org/abs/2509.08753
- **Licence:** code MIT (Python) and Apache (Rust). Weights CC-BY-4.0.
- **Status:** latest commit 2026-01-26 (git). Slow. moshi-mlx PyPI 0.3.0 on 2025-08-04. Research-to-usable.
- **Hardware:** MLX on Mac. No M1 Pro speed stated. By arithmetic, bf16 weights are about 3.6 GB **(estimate, not stated)**.
- **Could replace or serve in this project:** the only open TTS that consumes Claude's tokens as they stream *and* gives word timings. It shares the moshi-mlx stack the project already uses for STT. It costs several GB next to Kyutai STT, and English/French only.
- **Verdict:** **adapt / benchmark** only if sentence-chunked Kokoro latency proves too high. It is too heavy to be the default on a 16 GB M1 Pro.

#### Kyutai Pocket TTS
- **What it does:** 100M-parameter streaming TTS with voice cloning, CPU-only. README: "~200ms to get the first audio chunk", "~6x real-time on a CPU of MacBook Air M4", "uses only 2 CPU cores". Smaller English variants go down to 1.9M parameters (2026-10). It has a standalone Rust binary for macOS ARM and in-browser (WASM) community ports. It gives **no timestamps natively**; a community fork, `dpm63/pocket-tts-timestamped`, adds word-level timestamps. mlx-audio also has a `pocket_tts` implementation (used for Gradium "Phonon" models), and FluidAudio ships PocketTTS on Core ML/ANE.
- **Link:** https://github.com/kyutai-labs/pocket-tts · https://huggingface.co/kyutai/pocket-tts · https://arxiv.org/abs/2509.06926
- **Licence:** code MIT. Weights CC-BY-4.0 (HF, gated "auto"). Voices: per-voice licences in `kyutai/tts-voices`.
- **Status:** latest commit 2026-11-30 (git). PyPI 4.0.1 on 2026-10-21. Active. Usable tool.
- **Hardware:** CPU (2 cores). Leaves the GPU free for MLX STT and the renderer.
- **Could replace or serve in this project:** the best light streaming alternative to Kokoro, with cloning (for example the operator's chosen voice). It only works with the project's viseme code if word or phoneme timings come from the fork or from an aligner. Otherwise it needs an audio-driven face (LAM A2E).
- **Verdict:** **adapt (second choice)**: try it if Kokoro's voice or latency disappoints. Pair it with LAM A2E for the mouth.

#### mlx-audio (Blaizzy / Neywa Labs) as a TTS platform
- **What it does:** a single MLX library for TTS, STT, STS, VAD and diarisation on Apple Silicon. TTS models listed include Kokoro, KittenTTS, Qwen3-TTS, CSM/MisoTTS, Dia, OuteTTS, Spark, Chatterbox (v2/v3, Turbo), Soprano, Pocket TTS/Phonon, VoxCPM/VoxCPM2, VibeVoice, MeloTTS, MOSS-TTS, Higgs Audio, Voxtral TTS, OmniVoice and more. It has `--stream` / `stream=True` for autoregressive models, quantisation (3–8 bit), an OpenAI-compatible server and a Swift package. `GenerationResult` reports RTF and peak memory.
- **Link:** https://github.com/Blaizzy/mlx-audio
- **Licence:** code MIT. Model weights are under each model's own licence.
- **Status:** latest commit 2026-11-30. PyPI 0.6.9 on 2026-11-30. Active (very fast-moving). Usable tool.
- **Hardware:** macOS on Apple Silicon only.
- **Could replace or serve in this project:** one dependency gives Kokoro plus a bench of alternative voices to A/B under the same API. It also includes Silero VAD, Parakeet and Whisper on MLX.
- **Verdict:** **adopt**: pin a version, because the API churns.

#### Sesame CSM-1B
- **What it does:** conversational speech model (Llama backbone with a Mimi RVQ audio decoder), conditioned on context and voice prompt. The official repo has MPS device selection. It has no official streaming, and mlx-audio includes it.
- **Link:** https://github.com/SesameAILabs/csm · https://huggingface.co/sesame/csm-1b
- **Licence:** code Apache-2.0. Weights Apache-2.0 (HF, gated). It needs Llama-3.2-1B tokenizer access **(per README, unverified here)**.
- **Status:** latest commit 2025-05-27. Dormant. Research code.
- **Hardware:** MPS / MLX. No Mac speed stated.
- **Could replace or serve in this project:** expressive voice, but no timings, no streaming and 1B parameters.
- **Verdict:** **skip.**

#### Marvis TTS
- **What it does:** CSM-architecture TTS (250M backbone + 60M decoder) built for real-time streaming and 10 s voice cloning on edge devices. Run with `mlx_audio.tts.generate --model Marvis-AI/marvis-tts-250m-v0.1 --stream`. README: "Minimum Requirements: 1GB RAM, GPU recommended".
- **Link:** https://github.com/Marvis-Labs/marvis-tts · https://huggingface.co/Marvis-AI/marvis-tts-250m-v0.2
- **Licence:** Apache-2.0 (README and HF).
- **Status:** latest commit 2025-08-28. Dormant. Research/early tool.
- **Hardware:** MLX on Mac and iOS.
- **Could replace or serve in this project:** streaming voice clone via MLX. No timings.
- **Verdict:** **skip**: dormant, no timings.

#### Orpheus TTS (Canopy Labs)
- **What it does:** Llama-3B-based speech LLM emitting SNAC tokens. README states "~200ms streaming latency, reducible to ~100ms with input streaming" (GPU, vLLM). The roadmap of smaller sizes (1B/400M/150M) is unticked.
- **Link:** https://github.com/canopyai/Orpheus-TTS
- **Licence:** code Apache-2.0. HF card for `orpheus-3b-0.1-ft` says apache-2.0, but the model is Llama-derived, so check Llama terms **(unverified)**.
- **Status:** latest commit 2025-12-05. Dormant (about 12 months). Usable on GPU.
- **Hardware:** stated figures are for GPU. On Mac it would need llama.cpp or MLX community ports **(unverified)**.
- **Could replace or serve in this project:** a 3B model would take a large share of the 12 GB budget, and it gives no timings.
- **Verdict:** **skip.**

#### Chatterbox / Chatterbox-Turbo / chatterbox-streaming
- **What it does:** Resemble AI TTS: original 0.5B (with emotion exaggeration), multilingual, Turbo (350M, paralinguistic tags) and Nano (110M, "3x faster than realtime on 8 CPU cores"). Every output is watermarked with Perth. The `davidbrowne17/chatterbox-streaming` fork adds `generate_stream()` with `chunk_size` and reports first-chunk latency and RTF metrics. mlx-audio has Chatterbox and Chatterbox Turbo.
- **Link:** https://github.com/resemble-ai/chatterbox · https://github.com/davidbrowne17/chatterbox-streaming
- **Licence:** code MIT. Weights MIT (HF).
- **Status:** the README says: "As of August 2026, Chatterbox is retired research and is no longer maintained" (latest commit 2026-11-04). The streaming fork's last commit was 2025-06-15. Both are dormant/archived.
- **Hardware:** CUDA, CPU or MPS (README device list).
- **Could replace or serve in this project:** it gives no timings, and upstream is retired.
- **Verdict:** **skip.**

#### CosyVoice 2 / Fun-CosyVoice 3
- **What it does:** LLM + flow-matching TTS with "Bi-Streaming" (text in, audio out) and latency "as low as 150ms" (README, GPU).
- **Link:** https://github.com/FunAudioLLM/CosyVoice · https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- **Licence:** code Apache-2.0. Weights Apache-2.0 (HF).
- **Status:** latest commit 2026-05-26. Slow. Usable tool (it is the TTS used in OpenAvatarChat).
- **Hardware:** stated latency is on NVIDIA GPU. There is no MLX port in mlx-audio's list, and Mac support is not stated **(unverified)**.
- **Could replace or serve in this project:** none practical on M1 Pro, and it gives no timings.
- **Verdict:** **skip.**

#### Qwen3-TTS
- **What it does:** 0.6B/1.7B 12 Hz-codec TTS with "Dual-Track" streaming. README: "first audio packet immediately after a single character is input, with end-to-end synthesis latency as low as 97ms" (GPU). It offers CustomVoice, VoiceDesign and 3 s cloning. mlx-audio's quick-start example uses it with `--stream`, and Argmax's open TTSKit (Swift/Core ML) uses Qwen-TTS.
- **Link:** https://github.com/QwenLM/Qwen3-TTS
- **Licence:** code Apache-2.0. Weights Apache-2.0 (HF).
- **Status:** latest commit 2026-03-17. Slow. Usable tool.
- **Hardware:** GPU figures stated. On Mac it runs via mlx-audio (8-bit 0.6B), with no M1 numbers stated.
- **Could replace or serve in this project:** a higher-quality cloned or designed voice that streams. It gives no phoneme timings, so it needs audio-driven visemes or forced alignment (mlx-audio ships `Qwen3-ForcedAligner`).
- **Verdict:** **adapt / benchmark later**: the strongest 2026 candidate if the voice must change, paired with LAM A2E.

#### VibeVoice-Realtime-0.5B (Microsoft)
- **What it does:** streaming text-input TTS, "~300 milliseconds first audible latency", long-form. Experimental multilingual speakers were added 2025-12. mlx-audio has `vibevoice`.
- **Link:** https://github.com/microsoft/VibeVoice · https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B
- **Licence:** code MIT. Weights MIT.
- **Status:** latest commit 2026-10-08. Active. Usable tool.
- **Hardware:** stated latency hardware is not given in the README **(unverified)**.
- **Could replace or serve in this project:** a streaming alternative. No timings.
- **Verdict:** **skip** (watch).

#### VoxCPM / VoxCPM2 (OpenBMB)
- **What it does:** tokenizer-free diffusion-AR TTS. VoxCPM2 is 2B, 30 languages, 48 kHz, voice design and cloning, with a `generate_streaming()` API. README RTF is "~0.3 on NVIDIA RTX 4090". mlx-audio has bf16, 8-bit and 4-bit builds.
- **Link:** https://github.com/OpenBMB/VoxCPM · https://huggingface.co/openbmb/VoxCPM2
- **Licence:** code Apache-2.0. Weights Apache-2.0.
- **Status:** latest commit 2026-11-09. Active. Usable tool.
- **Hardware:** a 2B model on M1 Pro is unlikely to be real time **(no Mac figure stated)**.
- **Verdict:** **skip** (too heavy for the budget).

#### NeuTTS (Air / Nano / 2E)
- **What it does:** on-device speech LMs with instant cloning, shipped as GGUF (Q4/Q8). Streaming is "GGUF only". Air has ~360M active parameters, Nano ~120M. README: "Real-time generation on mid-range devices".
- **Link:** https://github.com/neuphonic/neutts
- **Licence:** Air is Apache-2.0. Nano and 2E use the "NeuTTS Open License 1.0" (custom; read it before use).
- **Status:** latest commit 2026-07-22. Slow. Usable tool.
- **Hardware:** llama.cpp/GGUF (Metal on Mac). No M1 figure stated.
- **Verdict:** **skip**: no timings, and no advantage over Kokoro for this use.

#### Dia (Nari Labs)
- **What it does:** 1.6B dialogue TTS (two speakers, non-verbals). README benchmark on RTX 4090: x2.1 real time (bf16, compiled), ~4.4 GB VRAM. mlx-audio has it.
- **Link:** https://github.com/nari-labs/dia
- **Licence:** Apache-2.0 (code and weights).
- **Status:** latest commit 2025-11-19. Dormant. Research/usable.
- **Verdict:** **skip**: not real time on M1 class hardware by its own GPU numbers, and no streaming.

#### Spark-TTS
- **What it does:** 0.5B Qwen-based TTS (single-stream BiCodec). mlx-audio has it.
- **Link:** https://github.com/SparkAudio/Spark-TTS
- **Licence:** code Apache-2.0. **Weights CC-BY-NC-SA-4.0** (HF).
- **Status:** latest commit 2025-04-09. Dormant.
- **Verdict:** **skip**: NC weights, no streaming or timings.

#### Fish Speech / OpenAudio (S2-Pro etc.)
- **What it does:** large multilingual TTS. README states "RTF 0.195 on a single H200, about 100 ms to first audio".
- **Link:** https://github.com/fishaudio/fish-speech
- **Licence:** **Fish Audio Community License** (code and weights). S2-Pro weights are under the Fish Audio Research License. Not Apache or MIT.
- **Status:** latest commit 2026-10-30. Active.
- **Verdict:** **skip**: the 4B and larger models are datacentre-class, and the licence is restrictive.

#### Piper (OHF-Voice/piper1-gpl)
- **What it does:** fast VITS TTS with espeak-ng embedded. Experimental **phoneme alignments**: patch a voice with `python3 -m piper.patch_voice_with_alignment`, then load with `include_alignments=True`. Audio chunks then carry `phoneme_alignments` (sample counts per phoneme), documented in `docs/ALIGNMENTS.md`.
- **Link:** https://github.com/OHF-Voice/piper1-gpl
- **Licence:** **GPL-3.0-or-later** (code; the original MIT rhasspy/piper is archived). Voices are licensed per voice.
- **Status:** latest commit 2026-11-30. PyPI piper-tts 1.8.0 on 2026-09-04. Active, though the maintainers are looking for new maintainers. Production-grade (Home Assistant).
- **Hardware:** CPU (ONNX).
- **Could replace or serve in this project:** a CPU fallback voice that also gives phoneme timings, at lower quality than Kokoro.
- **Verdict:** **skip**: GPL and lower quality. Kokoro already gives timings.

#### KittenTTS (KittenML)
- **What it does:** tiny TTS family. Kitten-TTS-2 Pico is ~7M parameters and 4 MB, "40–50 MB peak memory", faster than real time on one phone CPU thread. Larger models go up to 1.7B with cloning. `generate_stream()` splits at sentences. There is an optional MLX backend (`pip install "kittenml[mlx]"`) and README says "Several times realtime on Apple silicon".
- **Link:** https://github.com/KittenML/KittenTTS
- **Licence:** code Apache-2.0. Weights not checked per model **(unverified)**.
- **Status:** latest commit 2026-11-19. PyPI kittenml 0.9.8 on 2026-11-13. Active. Usable tool.
- **Verdict:** **skip**: no timings, and quality below Kokoro at the small sizes **(unverified)**. Useful only as an emergency low-memory voice.

#### Supertonic (Supertone)
- **What it does:** 99M-parameter ONNX TTS (31 languages in v3) for desktop, browser (WebGPU) and mobile.
- **Link:** https://github.com/supertone-inc/supertonic
- **Licence:** code MIT. Weights OpenRAIL (HF).
- **Status:** the repository is **archived** ("Development and support have ended"). Latest commit 2026-09-09.
- **Verdict:** **skip** (archived).

#### XTTS-v2 (coqui; idiap fork `coqui-tts`)
- **What it does:** GPT-style cloning TTS with `inference_stream()`. Docs claim "Streaming inference with < 200ms latency" (GPU).
- **Link:** https://github.com/idiap/coqui-ai-TTS · https://huggingface.co/coqui/XTTS-v2
- **Licence:** code MPL-2.0. **Weights Coqui Public Model License (non-commercial).**
- **Status:** the idiap fork is active (2026-11-30, PyPI 0.28.0 on 2026-10-19). The original coqui-ai/TTS has been archived since 2024.
- **Verdict:** **skip**: NC weights, no timings, and slow on Mac **(unverified)**.

#### TTS comparison (only what sources state)

| Model | Streams? | First audio / speed (stated) | Timings for visemes | Weights licence |
|---|---|---|---|---|
| Kokoro-82M (pip / mlx-audio) | per sentence | M1 Mini Core ML: 3 s audio in 95 ms (kokoro-coreml card); no TTFA for pip/MLX | **phoneme + word** (`pred_dur` → `start_ts/end_ts`) | Apache-2.0 |
| kokoro-onnx | per batch (`create_stream`) | "near real-time on macOS M1" | phoneme, only with a duration-exported model | Apache-2.0 |
| HeadTTS (Kokoro, browser) | per sentence | not stated | **phoneme + Oculus visemes** | Apache-2.0 |
| Kyutai TTS 1.6B | text-in and audio-out | 220 ms (GPU) | **word** | CC-BY-4.0 |
| Pocket TTS | audio-out | ~200 ms; ~6x RT on M4 Air CPU | none (fork adds words) | CC-BY-4.0 |
| Qwen3-TTS 0.6B | text-in and audio-out | 97 ms (GPU) | none (separate aligner) | Apache-2.0 |
| VibeVoice-Realtime 0.5B | text-in | ~300 ms | none | MIT |
| Piper | per sentence | not stated | phoneme (patched voice) | voice-dependent; code GPL-3 |
| Orpheus 3B | audio-out | ~200 ms (GPU) | none | Apache-2.0 (Llama-derived, unverified) |
| CosyVoice 2/3 | bi-streaming | 150 ms (GPU) | none | Apache-2.0 |

---

### 2. Audio-driven face animation (ARKit-52 or FLAME)

#### LAM_Audio2Expression (LAM-A2E, aigc3d)
- **What it does:** wav2vec2-base-960h encoder (~94M parameters) with a decoder giving **52 ARKit blendshapes at 30 fps**. The blendshapes were "adapted ... to align with FLAME's facial topology" so they drive LAM avatars directly. The streaming config (`lam_audio2exp_config_streaming.py`, weights `LAM_audio2exp_streaming.tar`) works through `infer_streaming_audio(audio, ssr, context)`. Each call takes a new chunk (the example feeds 1 s), left-pads it with the previous audio to a 64-frame (~2.13 s) window, and returns only the new frames. Post-processing smooths across calls and adds random blinks. It outputs no head pose (`"headpose": None`). It is not causal within a chunk: latency is at least the chunk length plus compute. The code hard-codes `.cuda()`, so running on MPS or CPU needs small edits.
- **Link:** https://github.com/aigc3d/LAM_Audio2Expression · https://huggingface.co/3DAIGC/LAM_audio2exp
- **Licence:** code Apache-2.0. Weights Apache-2.0 (HF). wav2vec2-base Apache-2.0.
- **Status:** latest commit 2025-10-24. Dormant. Research code with a working streaming demo (also used inside OpenAvatarChat).
- **Hardware:** CUDA as shipped. No latency or fps figure stated.
- **Could replace or serve in this project:** replaces or augments the project's phoneme→viseme code for the mouth, adding co-articulation and some brow and cheek motion, in exactly the blendshape space LAM_WebRender consumes. It is TTS-agnostic, so a later switch to Pocket TTS or Qwen3-TTS would not break the face. TTS synthesises faster than real time, so A2E can run on each synthesised sentence before playback and its window latency never shows. Expression or emotion beyond the voice should still come from the project's affect model.
- **Verdict:** **adapt**: port to MPS or ONNX and run it on the TTS output per sentence. A/B it against, or blend it with, the own viseme track.

#### wav2arkit_cpu (myned-ai, ONNX export of LAM-A2E)
- **What it does:** "fused, end-to-end ONNX" model: raw 16 kHz audio → `[batch, frames, 52]` ARKit blendshapes at 30 fps. Card claims "~45ms per second of audio", "22× faster than realtime", and "1.8 MB" (graph file; weights sit in `.onnx.data`). The hardware for those numbers is not stated. The card includes Python, C++ and onnxruntime-web examples.
- **Link:** https://huggingface.co/myned-ai/wav2arkit_cpu
- **Licence:** Apache-2.0 (base model 3DAIGC/LAM_audio2exp).
- **Status:** HF last modified 2026-02-22. Single-author export.
- **Hardware:** ORT CPU, so it should also run under the CoreML EP or in the browser via onnxruntime-web **(unverified)**.
- **Could replace or serve in this project:** the shortest path to LAM-A2E on the Mac, with no PyTorch/CUDA port. Check that it matches the official streaming checkpoint, because which LAM-A2E variant was exported is not stated.
- **Verdict:** **adopt for evaluation**: try it first, before porting the PyTorch repo.

#### NVIDIA Audio2Face-3D (open-sourced 2025)
- **What it does:** the **regression** network (v2.3, per identity: Mark, Claire, James) takes a 0.52 s window (8320 samples at 16 kHz) and emits one frame of 169 coefficients (140 skin PCA, 10 tongue, 15 jaw, 4 eyes). The **diffusion** network (v3.0, 180M parameters, HuBERT) takes 1 s chunks with a 0.5 s stride and emits raw vertices, using 2 diffusion steps. A blendshape solve converts the output to **ARKit weights** (0.3 ms). Paper figures on an RTX 4090 with TensorRT: v2.3-Claire 453 fps, v3.0 3269 fps. The SDK claims "Faster than 60 FPS". The v3.0 window includes future audio, so it is not strictly causal. Audio2Emotion models infer emotion from the voice.
- **Link:** https://github.com/NVIDIA/Audio2Face-3D · SDK https://github.com/NVIDIA/Audio2Face-3D-SDK · training https://github.com/NVIDIA/Audio2Face-3D-training-framework · https://arxiv.org/abs/2508.16401
- **Licence:** SDK MIT. Training framework Apache-2.0. A2F-3D weights NVIDIA Open Model License (commercial use allowed). **Audio2Emotion "use allowed with Audio2Face only"**. Sample dataset evaluation-only.
- **Status:** hub repo 2025-09-24, SDK 2025-08-28, training 2025-09-25. Dormant since release. Production-grade on NVIDIA hardware.
- **Hardware:** **Windows/Linux, NVIDIA GPU, CUDA ≥12.8, TensorRT ≥10.13** (SDK README). The model card lists only NVIDIA architectures and Linux/Windows. **No Mac support.** The HF repos do ship `network.onnx` and `bs_skin.npz`, so a Mac ORT port of the network plus the PCA and blendshape solve is conceivable but undocumented **(unverified)**. The training framework (Docker, ≥6 GB VRAM) could run on the rented cloud GPU.
- **Could replace or serve in this project:** not in the live loop on the M1 Pro. The training framework could, in principle, train a custom ARKit regressor from the project's data on the cloud, but the per-identity rig data format differs from FLAME/LAM.
- **Verdict:** **skip** for live use (CUDA-only). Revisit only if someone ports the ONNX network and solver to CPU.

#### ARTalk (U. Tokyo, 2025)
- **What it does:** autoregressive speech → multi-scale motion codebook. It produces **FLAME** motion: 100 expression + 6 pose (base + jaw) per frame, plus head pose and blinks. Style comes from a 2 s (50-frame) style clip. The abstract claims "real-time generation". GAGAvatar is an optional renderer.
- **Link:** https://github.com/xg-chu/ARTalk · https://arxiv.org/abs/2502.20323
- **Licence:** code MIT. FLAME assets are under the FLAME licence (registration required, non-commercial terms) and must be supplied manually.
- **Status:** latest commit 2026-09-16. Slow. Research code (conda, CUDA rasteriser for GAGAvatar).
- **Hardware:** no Mac support stated, and no latency figure in the README.
- **Could replace or serve in this project:** gives head pose and blinks from audio as well as the mouth. The output is FLAME expression codes, not ARKit, while LAM_WebRender is ARKit-driven; LAM itself animates via FLAME LBS plus blendshapes, so a FLAME→ARKit mapping or a renderer change would be needed.
- **Verdict:** **skip** for now. It is the reference if the project moves to FLAME-parameter driving.

#### FaceFormer / CodeTalker / SelfTalk (VOCASET / BIWI vertex models)
- **What it does:** transformer autoregressive (FaceFormer), discrete-codebook (CodeTalker) and self-supervised lip-reading (SelfTalk) speech→mesh models. They output vertex offsets on the VOCASET FLAME topology (5023 vertices) or BIWI. They are offline, sequence-level models.
- **Link:** https://github.com/EvelynFan/FaceFormer · https://github.com/Doubiiu/CodeTalker · https://github.com/psyai-net/SelfTalk_release
- **Licence:** FaceFormer MIT. CodeTalker MIT. **SelfTalk CC BY-NC 4.0.** VOCASET data is under its own (research) licence.
- **Status:** last commits 2022-03, 2023-09 and 2023-10. Dormant. Research code.
- **Verdict:** **skip**: vertex output and offline, not ARKit.

#### EmoTalk
- **What it does:** speech → **52 ARKit blendshapes**, with emotion disentangled from content. Ships the 3D-ETF dataset.
- **Link:** https://github.com/psyai-net/EmoTalk_release · https://arxiv.org/abs/2303.11089
- **Licence:** **CC BY-NC 4.0** (code and model). Commercial licensing by contact.
- **Status:** latest commit 2024-02-23. Dormant. Research code.
- **Could replace or serve in this project:** right output space, NC licence (acceptable for now), but offline. Not tested for streaming.
- **Verdict:** **skip**: superseded by LAM-A2E for this renderer.

#### UniTalker
- **What it does:** a multi-head model trained across 8 datasets (A2F-Bench, 18.5 h), including FLAME-vertex and 3D-ETF blendshape heads. Positioned as a foundation model for fine-tuning.
- **Link:** https://github.com/X-niper/UniTalker · https://arxiv.org/abs/2408.00762
- **Licence:** code Apache-2.0. Datasets are under mixed licences.
- **Status:** latest commit 2024-09-05. Dormant. Research code.
- **Could replace or serve in this project:** a pretrained backbone to fine-tune an ARKit or AU head on the project's own data, as a cloud job. LAM-A2E credits it.
- **Verdict:** **skip** live. Possible fine-tuning base later.

#### Learn2Talk
- **What it does:** a 3D talking face (FLAME vertices) trained with a 3D lip-sync expert and a 2D teacher. The paper demos driving 3DGS avatars.
- **Link:** https://arxiv.org/abs/2404.12888 (code repository not located **(unverified)**)
- **Licence:** unknown.
- **Status:** paper 2024.
- **Verdict:** **skip** (no confirmed code).

#### DiffPoseTalk
- **What it does:** diffusion model with a style encoder. Speech → **FLAME expression + jaw + head pose**, style taken from a reference clip. Not real time (iterative sampling).
- **Link:** https://github.com/DiffPoseTalk/DiffPoseTalk · https://arxiv.org/abs/2310.00434
- **Licence:** **no LICENSE file found** (404). Pretrained weights are on Google Drive.
- **Status:** latest commit 2025-03-11. Dormant. Research code.
- **Verdict:** **skip** (offline, no licence).

#### NeuroSync (AnimaVR)
- **What it does:** transformer seq2seq from audio features to blendshapes, streamed to UE5 via LiveLink. Third-party listings disagree on the output: 52 ARKit, or 61 ARKit plus 7 "emotion" channels (68 total). Advertised as 60 fps.
- **Link:** https://huggingface.co/AnimaVR/NEUROSYNC_Audio_To_Face_Blendshape (gated)
- **Licence:** a mirror lists a dual licence (MIT for entities under $1M revenue) **(unverified)**.
- **Status:** the GitHub repos `AnimaVR/NeuroSync_Player` and `NeuroSync_Local_API` could not be cloned (moved or removed) **(unverified)**.
- **Verdict:** **skip**: status and licence are unclear.

#### StreamingTalker / EchoAvatar (2025–26 papers)
- **What it does:** StreamingTalker (arXiv 2511.14223) is a streaming autoregressive-diffusion 3D face model. EchoAvatar (arXiv 2605.28272) uses a causal GPT plus a flow-matching head that outputs **52 ARKit coefficients from streaming audio**.
- **Licence / Status:** no released code confirmed **(unverified)**.
- **Verdict:** **watch.** EchoAvatar is the closest in design to what this project needs (causal, ARKit).

#### HeadAudio (met4citizen)
- **What it does:** an AudioWorklet node that runs MFCC features through Gaussian-prototype (Mahalanobis) classifiers to give **Oculus viseme** values in real time, fully in the browser. It needs no transcript. README: processing latency 50–100 ms (compensate with a `DelayNode`). It admits weak VAD and accuracy at low SNR, and says it is "less accurate ... than TalkingHead's text-driven approach".
- **Link:** https://github.com/met4citizen/HeadAudio
- **Licence:** MIT.
- **Status:** latest commit 2026-11-16. Active. Usable tool.
- **Hardware:** browser CPU (tested on Chrome, Edge, Firefox and Safari).
- **Could replace or serve in this project:** a zero-cost browser fallback for mouth motion when no timings exist. It needs a mapping from the 15 Oculus visemes to ARKit-52.
- **Verdict:** **skip** (LAM-A2E gives ARKit directly). Keep it as a fallback idea.

#### TalkingHead (met4citizen) lip-sync modules
- **What it does:** a browser 3D avatar (GLB, Mixamo rig plus ARKit and Oculus viseme blendshapes). It has text-driven lip-sync modules (en, de, fr, fi, ...) and `speakAudio()` with word timings, and works with HeadTTS and HeadAudio.
- **Link:** https://github.com/met4citizen/TalkingHead
- **Licence:** MIT.
- **Status:** latest commit 2026-11-04. Active.
- **Could replace or serve in this project:** a mesh avatar, not Gaussian. Its lip-sync language modules and viseme timing logic are a reference for the project's own phoneme→viseme code.
- **Verdict:** **skip** as a renderer. Consult it as reference code.

#### Meta (Oculus) Lipsync
- **What it does:** audio → 15 visemes (sil, PP, FF, TH, DD, kk, CH, SS, nn, RR, aa, E, ih, oh, ou). Native C++ library for Windows and macOS.
- **Link:** https://developers.meta.com/horizon/documentation/native/audio-ovrlipsync-native
- **Licence:** Meta SDK terms (proprietary) **(unverified)**.
- **Status:** **end-of-life**: "will not receive further updates or support". Meta points to the Movement SDK (`XR_META_face_tracking_visemes`).
- **Verdict:** **skip** (EOL, proprietary).

#### Rhubarb Lip Sync
- **What it does:** offline CLI from audio (plus optional transcript) to 6–9 cartoon mouth shapes (Preston Blair set). Not streaming.
- **Link:** https://github.com/DanielSWolf/rhubarb-lip-sync
- **Licence:** MIT.
- **Status:** latest commit 2025-04-03. Dormant. Usable tool.
- **Verdict:** **skip** (offline, too coarse for 52 ARKit).

#### OpenAvatarChat (integration reference)
- **What it does:** modular chat-avatar stack (Silero VAD, SenseVoice ASR, LLM, CosyVoice TTS) with avatar handlers LiteAvatar, **LAM (LAM-A2E + WebGL renderer)**, MuseTalk and SoulX-FlashHead. v0.6.0 (2026-04) split the front end into a separate repository and added manual and duplex interruption. README quotes an "average response time of only 2.2 seconds".
- **Link:** https://github.com/HumanAIGC-Engineering/OpenAvatarChat
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-07-31. Slow. Usable tool (GPU and cloud APIs oriented).
- **Could replace or serve in this project:** the reference integration of LAM-A2E streaming with the LAM WebGL renderer. Read its LAM handler for the chunking and websocket protocol, rather than adopting the stack.
- **Verdict:** **adapt (read only)**: copy the A2E-to-renderer data path, not the framework.

---

### 3. Gaussian-avatar renderers (browser / Apple Silicon)

#### LAM_WebRender (`gaussian-splat-renderer-for-lam`)
- **What it does:** WebGL renderer for LAM avatar ZIPs driven by ARKit expression JSON or streams. The npm bundle's source map shows a fork of mkkellogg's GaussianSplats3D (PLY/splat loaders, `sortWorker`, `splatSortDistanceMapPrecision`), built on three 0.173 with `WebGLRenderer`. The GitHub repo contains only a demo (`src/gaussianAvatar.ts`) that depends on the npm package. The renderer source is not published there; only the built bundle and its source map are. The LAM README reports "110+FPS" animating and rendering on a Xiaomi 14 phone, and 562.9 fps on A100. No Mac figure is stated.
- **Link:** https://github.com/aigc3d/LAM_WebRender · https://www.npmjs.com/package/gaussian-splat-renderer-for-lam
- **Licence:** MIT (copyright Mark Kellogg, inherited).
- **Status:** repo latest commit 2025-12-25. npm 0.0.9-alpha.2 on 2026-04-02. Slow. Alpha.
- **Hardware:** WebGL2, CPU (WASM) splat sort in a worker (inherited design).
- **Could replace or serve in this project:** already in use, and the only drop-in renderer for LAM exports with ARKit driving.
- **Verdict:** **adopt (keep)**. Pin the version, and keep a copy of the bundle and source map in case it disappears.

#### Spark (sparkjs, World Labs)
- **What it does:** THREE.js Gaussian-splat renderer, "targeting 98%+ WebGL2 support". It is "Fully dynamic: each splat can be transformed and edited for animation", with skeletal animation, displacement and a GPU shader-graph for editing splats. It sorts multiple splat objects together, reads PLY, SPZ and other formats, and mixes splats with meshes.
- **Link:** https://github.com/sparkjsdev/spark · https://sparkjs.dev
- **Licence:** MIT.
- **Status:** latest commit 2026-11-19. npm `@sparkjsdev/spark` 2.4.0 on 2026-10-20. Active. Usable and production-oriented.
- **Hardware:** WebGL2 (any Mac browser). No avatar fps stated.
- **Could replace or serve in this project:** a maintained successor if LAM_WebRender breaks. LAM's FLAME LBS plus per-Gaussian ARKit blendshape offsets would have to be reimplemented in Spark's dynamic or skinned splat path (moderate work). GaussianSplats3D's author recommends Spark as the alternative.
- **Verdict:** **adapt (fallback)**: prototype the LAM deformation on Spark only if LAM_WebRender limits the project.

#### GaussianSplats3D (mkkellogg)
- **What it does:** THREE.js 3DGS viewer with a WASM SIMD sort and an octree cull. It is the base of LAM_WebRender.
- **Link:** https://github.com/mkkellogg/GaussianSplats3D
- **Licence:** MIT.
- **Status:** latest commit 2025-10-19. npm 0.4.7 on 2025-01-25. README: "no longer in active development ... I recommend checking out Spark". Dormant.
- **Verdict:** **skip** (upstream of the current renderer, unmaintained).

#### gsplat.js (Hugging Face)
- **What it does:** a small WebGL 3DGS library.
- **Link:** https://github.com/huggingface/gsplat.js
- **Licence:** MIT.
- **Status:** latest commit 2026-09-23. npm 1.2.9 on 2025-07-12. Slow.
- **Verdict:** **skip** (static scenes, no avatar rigging).

#### antimatter15/splat
- **What it does:** the original minimal WebGL splat viewer.
- **Link:** https://github.com/antimatter15/splat
- **Licence:** MIT.
- **Status:** latest commit 2025-11-16. Slow.
- **Verdict:** **skip.**

#### Brush (Rust / WebGPU)
- **What it does:** 3DGS reconstruction and viewing engine in Rust/Burn on WebGPU. It runs natively on macOS and in the browser via WASM (Chrome 134+ on macOS). It can play a zip of splat frames or delta-frame PLYs as an animation.
- **Link:** https://github.com/ArthurBrussee/brush
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-11-22. Active. Usable tool.
- **Verdict:** **skip**: a training and viewing tool, with no rig or blendshape driving.

#### PlayCanvas engine + SuperSplat
- **What it does:** a WebGPU/WebGL2 engine with "first-class" Gaussian splat loading, streaming and rendering. SuperSplat is its splat editor. `@playcanvas/splat-transform` is a CLI for converting and compressing splats.
- **Link:** https://github.com/playcanvas/engine · https://github.com/playcanvas/supersplat
- **Licence:** MIT.
- **Status:** engine 2026-11-30 (npm 2.24.3 on 2026-11-23). SuperSplat 2026-11-30. Active. Production-grade.
- **Could replace or serve in this project:** a possible WebGPU host for a custom avatar shader. It has no FLAME or ARKit avatar support out of the box.
- **Verdict:** **skip** (Spark is the closer fit, being THREE.js like the current renderer).

#### Visionary (WebGPU + ONNX Runtime Web)
- **What it does:** web platform rendering 3DGS, 4DGS and "Neural Avatars" (exported to ONNX, run with ORT-Web) using WebGPU sorting.
- **Link:** https://github.com/Visionary-Laboratory/visionary · https://arxiv.org/abs/2512.08478
- **Licence:** Apache-2.0.
- **Status:** latest commit 2026-10-15. Active or slow. Research platform.
- **Hardware:** README: "GPU performance on most Macs is limited ... Unless you are using a high-end chip (e.g., M4 Max or better), we do not recommend macOS".
- **Verdict:** **skip** (the authors advise against M1-class Macs).

#### MetalSplatter
- **What it does:** Swift/Metal 3DGS renderer for macOS, iOS and visionOS. A community fork, DeformableMetalSplatter, does dynamic 3DGS.
- **Link:** https://github.com/scier/MetalSplatter
- **Licence:** MIT.
- **Status:** latest commit 2026-09-01. Slow. Usable library.
- **Verdict:** **skip**: native Swift, while the project renders in the browser.

#### gsplat (nerfstudio) and Mac ports
- **What it does:** a CUDA rasterisation and training library. Mac options are community ports: `iffyloop/gsplat-mps` (based on gsplat 0.1.3, **AGPL-3.0** because of OpenSplat-derived code, "not thoroughly tested"), `rayanht/msplat` (Metal), and MetalSplat.
- **Link:** https://github.com/nerfstudio-project/gsplat
- **Licence:** Apache-2.0 (gsplat).
- **Status:** gsplat 2026-09-19. Slow. Production-grade on CUDA.
- **Verdict:** **skip** for the Mac. Avatar building already runs on cloud GPUs.

#### GaussianAvatars (FLAME-rigged 3DGS heads)
- **What it does:** FLAME-rigged Gaussian head avatars from multi-view video, with a local/remote Python viewer. No WebGPU viewer was found.
- **Link:** https://github.com/ShenhanQian/GaussianAvatars
- **Licence:** **CC BY-NC-SA 4.0**.
- **Status:** latest commit 2026-02-11. Slow. Research code.
- **Verdict:** **skip**: LAM already covers one-shot, browser-renderable heads. No FLAME-Gaussian avatar with a maintained WebGPU viewer was found. The CVPR 2026 paper "High-Fidelity Mobile Avatars with Pruned Local Blendshapes" targets WebGPU, but its code was not checked **(unverified)**.

---

### 4. What runs at real-time speed on Apple Silicon (16 GB M1 Pro)

#### MLX / mlx-lm
- **What it does:** Apple's array framework with unified memory. mlx-lm runs LLM inference and quantisation.
- **Link:** https://github.com/ml-explore/mlx · https://github.com/ml-explore/mlx-lm
- **Licence:** MIT.
- **Status:** mlx 0.32.5 on PyPI 2026-11-25. mlx-lm 0.32.2 on 2026-10-16. Repos committed 2026-12-01. Active. Production-grade.
- **Verdict:** **adopt (keep)**: the base for STT, TTS (mlx-audio) and any local small LM.

#### mlx-whisper / lightning-whisper-mlx
- **What it does:** Whisper on MLX. lightning-whisper-mlx adds batched and quantised decoding.
- **Link:** https://github.com/ml-explore/mlx-examples/tree/main/whisper · https://github.com/mustafaaljadery/lightning-whisper-mlx
- **Licence:** mlx-whisper MIT. lightning-whisper-mlx has no LICENSE file (404).
- **Status:** mlx-whisper PyPI 0.4.3 on 2025-08-29 (slow; mlx-examples last commit 2026-04-06). lightning-whisper-mlx PyPI 0.0.10 on 2024-04 (dormant).
- **Verdict:** **keep mlx-whisper for now, skip lightning**. Whisper is also inside mlx-audio, which is maintained.

#### parakeet-mlx
- **What it does:** NVIDIA Parakeet (TDT/CTC) on MLX with `transcribe_stream()` (local attention for streaming), word timestamps and keyword boosting.
- **Link:** https://github.com/senstella/parakeet-mlx
- **Licence:** code Apache-2.0. Weights `parakeet-tdt-0.6b-v3` CC-BY-4.0 (627M parameters per HF safetensors).
- **Status:** latest commit 2026-11-28. PyPI 0.8.0 on 2026-11-28. Active. Usable tool.
- **Could replace or serve in this project:** a candidate replacement for Whisper-small as the final transcript, with native word timestamps (English and 25 EU languages in v3).
- **Verdict:** **adapt / benchmark** against Whisper-small on the operator's audio.

#### moshi-mlx + Kyutai STT (MLX)
- **What it does:** Kyutai STT 1B (en/fr, 0.5 s delay, semantic VAD) and 2.6B (en, 2.5 s delay) on MLX, with word timestamps. `scripts/stt_from_mic_mlx.py` runs it live.
- **Link:** https://github.com/kyutai-labs/delayed-streams-modeling · https://pypi.org/project/moshi-mlx/
- **Licence:** code MIT. STT weights CC-BY-4.0.
- **Status:** moshi-mlx PyPI 0.3.0 on 2025-08-04 (dormant on PyPI). moshi repo latest commit 2026-05-16 (slow). Usable tool.
- **Verdict:** **adopt (keep)**. Pin the version, because PyPI releases have stopped.

#### WhisperKit (Argmax open-source SDK, Swift)
- **What it does:** Whisper on Core ML/ANE (large-v3-turbo compressed 626 MB, small, base). The open SDK also includes SpeakerKit and TTSKit (Qwen-TTS). Real-time transcription with speakers is a **Pro (paid)** feature.
- **Link:** https://github.com/argmaxinc/WhisperKit (now argmax-oss-swift)
- **Licence:** MIT. The Pro SDK is commercial.
- **Status:** latest commit 2026-10-10. Active. Production-grade (Swift).
- **Verdict:** **skip**: Swift-only, and the Python MLX path already covers this.

#### whisper.cpp (Metal / Core ML)
- **What it does:** C/C++ Whisper with Metal, plus an optional Core ML (ANE) encoder: "more than x3 faster compared with CPU-only". Stated memory: small ~852 MB, base ~388 MB, medium ~2.1 GB. Python bindings: `pywhispercpp` (1.5.1, 2026-08).
- **Link:** https://github.com/ggml-org/whisper.cpp
- **Licence:** MIT.
- **Status:** latest commit 2026-12-01. Active. Production-grade.
- **Verdict:** **skip** unless MLX memory pressure forces an ANE offload of the final-transcript model.

#### FluidAudio (Core ML: ASR, VAD, diarisation, TTS, AEC)
- **What it does:** Swift SDK on ANE: Parakeet TDT and streaming EOU ASR, Silero VAD, online and offline diarisation, Kokoro and PocketTTS TTS, and **LocalVQE** (4.8M parameters) for echo, noise and reverb removal at 16 kHz with "16 ms latency (beta)".
- **Link:** https://github.com/FluidInference/FluidAudio
- **Licence:** Apache-2.0. Models are MIT or Apache per README.
- **Status:** latest commit 2026-12-01. Active. Production-grade (many shipping macOS apps).
- **Could replace or serve in this project:** moving ASR, VAD and TTS onto the ANE would free GPU and unified memory for MLX and the renderer. It is Swift-only, so it needs a sidecar process. LocalVQE is a candidate if the browser echo canceller proves inadequate.
- **Verdict:** **skip now**. Keep it in mind as the memory escape hatch.

#### Silero VAD
- **What it does:** a small VAD. One 30+ ms chunk takes "less than 1ms" on a single CPU thread. It runs under PyTorch or ONNX, and there is also an MLX port in mlx-audio.
- **Link:** https://github.com/snakers4/silero-vad
- **Licence:** MIT.
- **Status:** PyPI 6.3 on 2026-11-23. Active. Production-grade.
- **Verdict:** **adopt** (CPU). Its cost is negligible.

#### TEN VAD
- **What it does:** frame-level streaming VAD with 16 ms frames (256 samples at 16 kHz). Stated RTF: 0.016 on M1 (macOS, 731 KB library) and 0.010 in the web build on an M1 Mac. It claims faster speech→silence transitions than Silero.
- **Link:** https://github.com/TEN-framework/ten-vad
- **Licence:** **Apache-2.0 "with additional conditions"** (read before use). `pitch_est.cc` is derived from LPCNet.
- **Status:** latest commit 2026-12-01. PyPI 1.0.6.10 on 2026-11-27. Active.
- **Verdict:** **adapt**: an alternative to Silero if end-of-speech lag matters for turn-taking. It can also run in the browser (WASM).

#### ONNX Runtime + CoreML Execution Provider
- **What it does:** ORT on CPU, or on the CoreML EP (MLProgram format needs macOS 12+; compute units ALL, CPUAndGPU or CPUAndNeuralEngine). Many ops have restrictions (for example Conv weights must be constant, Pad only in constant mode), control-flow subgraphs are off by default, and dynamic shapes "may hurt performance".
- **Link:** https://onnxruntime.ai/docs/execution-providers/CoreML-ExecutionProvider.html
- **Licence:** MIT.
- **Status:** onnxruntime 1.32.0 on 2026-11-13. Active. Production-grade.
- **Verdict:** **adopt** for small ONNX models (wav2arkit, Silero, TEN VAD). Measure CPU against CoreML EP. With dynamic audio lengths, fixed-size chunks will likely suit the CoreML EP better.

#### Memory notes for a 12 GB live budget (source-stated where given)
- Kokoro on MLX: 801 MB peak for a 30 s clip on M1 Mini (mlx-audio 0.4.3, kokoro-coreml card). Core ML: 375 MB. Sentence-sized clips use less.
- whisper.cpp small: ~852 MB. Kyutai STT 1B and Kyutai TTS 1.8B: no memory figures stated. At bf16 the weights alone are about 2 GB and 3.6 GB **(arithmetic estimate)**.
- Pocket TTS: 2 CPU cores, no RAM figure. KittenTTS Pico: 40–50 MB peak.
- LAM-A2E: wav2vec2-base (94.4M parameters, so ~380 MB in fp32 by arithmetic) plus a small decoder.
- Audio2Face-3D SDK: "8GB+ RAM, 4GB+ GPU memory" (NVIDIA only).

---

### Verdicts for this project

1. **Voice: keep Kokoro-82M.** Run it sentence by sentence through **mlx-audio's `KokoroPipeline`**: split Claude's streamed text at sentence or clause punctuation, synthesise the first (short) clause immediately, and read `token.start_ts/end_ts` (or raw `pred_dur`) for the viseme track. Keep the `kokoro` pip `KPipeline` as a parity reference and fallback. Do not adopt kokoro-onnx (no durations from the stock export) or kokoro.js (no timestamps). Measure time to first audio on the M1 Pro yourself, because no source states it for Python Kokoro paths. If a streaming or cloned voice becomes a requirement, try **Pocket TTS** (CPU, ~200 ms first chunk, CC-BY-4.0) or **Qwen3-TTS 0.6B in mlx-audio** (Apache). Either one requires point 2, because neither gives phoneme timings. Treat **Kyutai TTS** (text streaming plus word timestamps) as the high-end option, constrained by memory.
2. **Mouth/face from audio: evaluate LAM-A2E against the own phoneme→viseme code.** Start with the `wav2arkit_cpu` ONNX export (ORT, CPU or CoreML EP), then the official streaming checkpoint ported from `.cuda()` to MPS. Run it on each synthesised TTS sentence before playback, so its ~2 s context window adds no perceived delay. It outputs ARKit-52 in LAM's own FLAME-adapted convention, so it plugs straight into RenderFrames. Keep the own viseme code as the deterministic fallback, and possibly blend the two (A2E for co-articulation, phoneme timings for hard closures such as p/b/m). Do not use NVIDIA Audio2Face-3D live (CUDA/TensorRT only). Skip the academic vertex/FLAME models. Watch EchoAvatar or StreamingTalker for a causal ARKit model with code.
3. **Browser renderer: keep LAM_WebRender** and pin `gaussian-splat-renderer-for-lam`. Archive the bundle and source map. Benchmark fps on the M1 Pro in Safari and Chrome, since none is published. The fallback is **Spark** (MIT, active), with LAM's FLAME-LBS plus blendshape deformation ported into its dynamic-splat path. Skip Visionary (authors say M1-class Macs are not recommended), Brush, MetalSplatter, gsplat and GaussianAvatars (NC).
4. **Mac runtimes:** keep **MLX** with moshi-mlx (pin it), and add **mlx-audio** (TTS, plus Silero VAD and Parakeet if wanted). Benchmark **parakeet-mlx** as the final-transcript model against mlx-whisper small. Use **Silero VAD** on CPU, with **TEN VAD** as a lower-lag alternative. Use **ONNX Runtime** for small ONNX models. Keep **FluidAudio** (Core ML/ANE ASR, VAD, TTS, AEC) and **kokoro-coreml** as the Swift-sidecar escape hatch if unified memory or GPU contention with the renderer becomes the bottleneck.

---

### Sources
- https://github.com/hexgrad/kokoro (README, `kokoro/pipeline.py`, `kokoro.js/README.md`, `kokoro.js/package.json`); https://pypi.org/pypi/kokoro/json; https://pypi.org/pypi/misaki/json; https://huggingface.co/api/models/hexgrad/Kokoro-82M; https://registry.npmjs.org/kokoro-js
- https://github.com/thewh1teagle/kokoro-onnx (README, `src/kokoro_onnx/__init__.py`, `examples/with_timestamps.py`); https://pypi.org/pypi/kokoro-onnx/json
- https://github.com/Blaizzy/mlx-audio (README, `mlx_audio/tts/models/kokoro/kokoro.py`, `pipeline.py`, `mlx_audio/tts/models/pocket_tts/README.md`, `mlx_audio/tts/models/base.py`); https://pypi.org/pypi/mlx-audio/json
- https://huggingface.co/mattmireles/kokoro-coreml (model card)
- https://github.com/met4citizen/HeadTTS (README); https://github.com/met4citizen/HeadAudio (README); https://github.com/met4citizen/TalkingHead (README)
- https://github.com/kyutai-labs/delayed-streams-modeling (README); https://huggingface.co/kyutai/tts-1.6b-en_fr (model card); https://kyutai.org/next/tts (via search snippet); https://arxiv.org/abs/2509.08753
- https://github.com/kyutai-labs/pocket-tts (README, LICENSE); https://huggingface.co/api/models/kyutai/pocket-tts; https://pypi.org/pypi/pocket-tts/json
- https://github.com/kyutai-labs/moshi (README); https://pypi.org/pypi/moshi-mlx/json; https://huggingface.co/api/models/kyutai/stt-1b-en_fr-mlx
- https://github.com/SesameAILabs/csm; https://huggingface.co/api/models/sesame/csm-1b
- https://github.com/Marvis-Labs/marvis-tts; https://huggingface.co/api/models/Marvis-AI/marvis-tts-250m-v0.2
- https://github.com/canopyai/Orpheus-TTS; https://huggingface.co/api/models/canopylabs/orpheus-3b-0.1-ft
- https://github.com/resemble-ai/chatterbox; https://github.com/davidbrowne17/chatterbox-streaming; https://huggingface.co/api/models/ResembleAI/chatterbox-turbo
- https://github.com/FunAudioLLM/CosyVoice; https://huggingface.co/api/models/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- https://github.com/QwenLM/Qwen3-TTS; https://huggingface.co/api/models/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- https://github.com/microsoft/VibeVoice; https://huggingface.co/api/models/microsoft/VibeVoice-Realtime-0.5B
- https://github.com/OpenBMB/VoxCPM; https://huggingface.co/api/models/openbmb/VoxCPM2
- https://github.com/neuphonic/neutts; https://github.com/nari-labs/dia; https://github.com/SparkAudio/Spark-TTS; https://huggingface.co/api/models/SparkAudio/Spark-TTS-0.5B
- https://github.com/fishaudio/fish-speech; https://github.com/KittenML/KittenTTS; https://github.com/supertone-inc/supertonic
- https://github.com/OHF-Voice/piper1-gpl (README, COPYING, `docs/ALIGNMENTS.md`); https://pypi.org/pypi/piper-tts/json
- https://raw.githubusercontent.com/idiap/coqui-ai-TTS/main/docs/source/models/xtts.md; https://huggingface.co/api/models/coqui/XTTS-v2
- https://github.com/aigc3d/LAM_Audio2Expression (README, `configs/lam_audio2exp_config_streaming.py`, `engines/infer.py`, `inference_streaming_audio.py`); https://huggingface.co/api/models/3DAIGC/LAM_audio2exp
- https://huggingface.co/myned-ai/wav2arkit_cpu (model card)
- https://github.com/NVIDIA/Audio2Face-3D; https://github.com/NVIDIA/Audio2Face-3D-SDK; https://github.com/NVIDIA/Audio2Face-3D-training-framework; https://huggingface.co/nvidia/Audio2Face-3D-v3.0 (model card); https://huggingface.co/api/models/nvidia/Audio2Face-3D-v2.3-Mark; https://arxiv.org/html/2508.16401v1
- https://github.com/xg-chu/ARTalk; https://arxiv.org/abs/2502.20323
- https://github.com/EvelynFan/FaceFormer; https://github.com/Doubiiu/CodeTalker; https://github.com/psyai-net/SelfTalk_release; https://github.com/psyai-net/EmoTalk_release; https://github.com/X-niper/UniTalker; https://github.com/DiffPoseTalk/DiffPoseTalk; arXiv abstracts 2112.05329, 2301.02379, 2306.10799, 2303.11089, 2408.00762, 2404.12888, 2310.00434, 2502.17796 (export.arxiv.org API)
- https://huggingface.co/AnimaVR/NEUROSYNC_Audio_To_Face_Blendshape and https://huggingface.co/convaitech/NEUROSYNC (via search snippets only)
- https://arxiv.org/pdf/2605.28272 (EchoAvatar) and https://arxiv.org/abs/2511.14223 (StreamingTalker) (via search snippets only)
- https://developers.meta.com/horizon/documentation/native/audio-ovrlipsync-native and the viseme reference (via search snippets)
- https://github.com/DanielSWolf/rhubarb-lip-sync (LICENSE.md)
- https://github.com/HumanAIGC-Engineering/OpenAvatarChat (README)
- https://github.com/aigc3d/LAM_WebRender (README, package.json, src); https://registry.npmjs.org/gaussian-splat-renderer-for-lam (bundle and source map inspected); https://github.com/aigc3d/LAM (README)
- https://github.com/sparkjsdev/spark; https://github.com/mkkellogg/GaussianSplats3D; https://github.com/huggingface/gsplat.js; https://github.com/antimatter15/splat; https://github.com/ArthurBrussee/brush; https://github.com/playcanvas/engine; https://github.com/playcanvas/supersplat; https://github.com/scier/MetalSplatter; https://github.com/nerfstudio-project/gsplat; https://github.com/ShenhanQian/GaussianAvatars; https://github.com/Visionary-Laboratory/visionary; npm registry entries for @sparkjsdev/spark, @mkkellogg/gaussian-splats-3d, gsplat, playcanvas, @playcanvas/splat-transform
- https://github.com/iffyloop/gsplat-mps, https://github.com/rayanht/msplat (via search snippets only)
- https://github.com/ml-explore/mlx; https://github.com/ml-explore/mlx-lm; https://github.com/ml-explore/mlx-examples; https://github.com/mustafaaljadery/lightning-whisper-mlx; https://github.com/senstella/parakeet-mlx; https://huggingface.co/api/models/nvidia/parakeet-tdt-0.6b-v3; https://github.com/argmaxinc/WhisperKit; https://github.com/ggml-org/whisper.cpp; https://github.com/FluidInference/FluidAudio; https://github.com/snakers4/silero-vad; https://github.com/TEN-framework/ten-vad; https://onnxruntime.ai/docs/execution-providers/CoreML-ExecutionProvider.html
- PyPI JSON for mlx, mlx-lm, mlx-whisper, lightning-whisper-mlx, parakeet-mlx, silero-vad, ten-vad, onnxruntime, pywhispercpp, kittenml, chatterbox-tts, chatterbox-streaming, orpheus-speech, qwen-tts, voxcpm, neutts, coqui-tts
- Latest-commit dates: shallow `git clone --filter=blob:none` of each GitHub repo listed, run 2026-12-01.
- HF discussion https://huggingface.co/mlx-community/Kokoro-82M-bf16/discussions/5 (via search snippet only)
