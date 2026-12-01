# Release watch, 2026-12-01 (first sweep)

Scope: every tool README.md adopts or adapts (part 1), and new releases since 2026-10-01 that could change a verdict (part 2). Sources: PyPI JSON, npm registry, Hugging Face API, shallow clones (`git log`), raw.githubusercontent.com and web search. "In window" means released on or after 2026-11-17 (about 14 days).

**Summary: what should change a verdict**
1. **B3 vs B4, a dependency conflict found here.** mlx-audio 0.6.9 requires `mlx>=0.32.4` (every mlx-audio since 0.4.3 needs ≥0.31.1). moshi-mlx 0.3.0 (the live Kyutai STT, no release since 2025-08-04) requires `mlx<0.27,>=0.26.0`, and the project's uv.lock pins mlx 0.26.5. The two cannot share one environment. The last mlx-audio that allows mlx 0.26 is 0.4.2 (2026-03-30), and its Kokoro parity is unchecked. So B3 as written ("add `mlx-audio==0.6.9` to the mac extras") breaks the current STT. The options are a separate process, or Kyutai STT outside moshi-mlx.
2. **B5: callable-lipsync (Apache-2.0 code and weights, first release 2026-11-28)** is a streaming audio → FLAME 2023 Open + ARKit-51 model. It runs on one CPU thread (1.1 ms per 40 ms frame in Python), runs in the browser (WebAudio node), and takes 0–0.64 s lookahead. In its own benchmark, LAM-A2E closes the lips on p/b/m 18 % of the time and callable-lipsync 93 %. That matches the project's finding that wav2arkit closes weakly. It should be benchmarked against wav2arkit_cpu as B5's learned path. It is 4 days old, the numbers are the vendor's, and the training data is proprietary.
3. **B4/B2: pipecat-ai/backchannel-detector (BSD-2 weights, 2026-10-28).** It is a 734k-parameter streaming model on 40 ms chunks of the AEC'd user mic plus the bot's state. It outputs backchannel vs floor-take intent, VAD and VAP. It is trained on non-NC data (Open Yap 1K, otoSpeech, both usable commercially). It is a direct candidate for the barge-in gate and for the NC-free `bc_det` role. Its code repository was not reachable from here (unverified).
4. **B6:** `@myned-ai/gsplat-flame-avatar-renderer` (MIT, 1.4.0, 2026-07-10) is not new, but the survey does not mention it. It is an open-source renderer derived from `gaussian-splat-renderer-for-lam`, with 52 ARKit blendshapes and LAM avatar support. That contradicts B6's "the source map is the only place the library source exists", and it is a better fallback than Spark.
5. **A2:** Open Yap 1K (1,000 h of dual-channel 48 kHz conversation; the full corpus is under a DUA that allows training and commercial models) and otoSpeech-full-duplex-280h (CC BY 4.0) are non-NC dyadic audio corpora. They could train or validate the MaAI timing model without the NC and Seamless-leakage issues of `vap_en`.
6. **Watch only:** Silero VAD 6.3 (new weights, 2026-11-20/23) is the version checks.md already used, so pin it. mlx main dropped its macOS 14 build job (2026-11-29). 0.32.5 still ships `macosx_14_0` wheels; whether the next release does is unverified.

No verdict change found for: MediaPipe (the HF-hosted `face_landmarker.task` is the same SHA-256 as models.lock), MaAI trainer, Seamless (no update since 2025-12-13), Kyutai STT weights, LAM / LAM-A2E / LAM_WebRender, Spark (still no blendshapes), Ming-3.0-tts (licence file uploaded, still MIT), UniLS, REACT, py-feat, Smart Turn (still v3.2, no v4 found).

## Part 1: tools the README adopts or adapts

| Tool | Latest version / commit | Date | Source | Change relevant to the project? |
|---|---|---|---|---|
| mediapipe (PyPI) | 1.2.3; GitHub master `878e3e0` | 2026-11-11; commit 2026-12-01 | pypi.org/pypi/mediapipe/json; shallow clone | **No.** 67 commits since 11-17, none mention face landmarker or blendshapes (WebGPU plumbing, macOS 3-channel SRGB input, Linux GPU FP32 default). npm `@mediapipe/tasks-vision` latest 1.2.3 (2026-11-11), nightly 1.3.0-rc.20261122. The page vendors tasks-vision 0.10.35 (npm 2026-04-27). New HF mirror `litert-community/MediaPipe-FaceLandmarker` (created 2026-11-18): its `face_landmarker.task` SHA-256 `64184e22…c9ff` is **identical** to the models.lock pin. |
| maai (PyPI) | 0.2.28 | 2026-11-28 (in window) | PyPI | Minor. 0.2.28 = commit `22d585a` "Turn off ONNX Runtime thread spinning for Mimi by default" (Mimi path CPU use). Checks already ran 0.2.28. |
| MaAI-Kyoto/MaAI | `22d585a` | 2026-11-28 | shallow clone | `train/` untouched in window. Within 60 days: `mode="vap"` now auto-selects the noise-robust `mc` model, with `vap_mc`/`vap_mono` **deprecated** (commit `a141d6c`, 2026-10-01; matters for B2 code that names modes). Also `MaaiBatch` offline inference (2026-11-09), experimental three-party `MaaiTri` (2026-10-20, `vap_3party_jp`, MIT, Japanese), bleed canceller (2026-10-14). HF `vap_en_kyoto` last modified 2026-10-01 (Mimi 12.5 Hz state dict). |
| seamless_interaction | repo `b61b032` | 2025-12-13 | shallow clone; HF dataset API (`ba9e212ab9`, lastModified 2025-07-14); not on PyPI (404) | **No.** No new extractors or Imitator code. |
| NeMo | nemo_toolkit 3.0.0; main `d2e512a` | 2026-08-07; commit 2026-11-30 | PyPI; clone | Not for the project's path. 76 commits since 11-17 (sequence-packed Conformer, streaming-pipeline refactors, "raise for EOU models in the streaming inference pipelines"). |
| parakeet models / parakeet-mlx | `nvidia/parakeet-tdt-0.6b-v3` `541d1f99c6`; v2 `c00e38779b`; parakeet-mlx 0.8.0 (`4a0c839`) | v3 2026-08-05; v2 2026-11-19; parakeet-mlx 2026-11-28 (in window) | HF API commits; PyPI; clone | v2 change is card-only ("Add new_version pointer to v3"). parakeet-mlx 0.8.0 computes the mel filter bank in numpy and drops librosa. Features could shift slightly, so benchmark B7 on 0.8.0 (effect unverified). 0.7.x loads local model directories. Licence CC BY 4.0 unchanged. |
| whisperx | 3.8.6 (3.8.7rc1 2026-06-26); repo `8d8e43b` | 2026-05-25; commit 2026-11-21 | PyPI; clone | No (README edit only). |
| silero-vad | 6.3; repo `446da2a` | 2026-11-23 (in window); commit 2026-11-26 | PyPI; clone | **Yes, pin it.** Commit "v6.3 models" (2026-11-20) ships new weights. It also fixes speech dropped at a forced `max_speech_duration_s` split and removes the OpenVINO conversion. LICENSE still MIT. checks.md already used 6.3, so the A5 results stand. |
| swift-f0 | 0.3.0; repo `d1ba77f` | 2026-09-25 | PyPI; clone | No. |
| pyworld | 0.3.6; repo `f31ad88` | 2026-08-20 | PyPI; clone | Project pins 0.3.5. 0.3.6 = "Resolve all existing PRs (#109)". Whether it removes the `setuptools` import need is unverified. |
| livekit (PyPI) / python-sdks | livekit 1.3.0; python-sdks `ccd8448` | 2026-11-16; commit 2026-11-30 | PyPI; clone | No. 1.3.0's release commit only bumps the FFI to 0.14.0. Later commits fix `combine_audio_frames` byte allocation and read-only frame buffers. No APM/AEC change. README already uses 1.3.0. |
| pywebrtc-audio | 0.2.0; repo `1bc860a` | 2026-09-03 | PyPI; clone | No. |
| moshi / moshi-mlx (PyPI) | moshi 0.2.13; moshi-mlx 0.3.0; repo `e6a55d2` | 2026-02-12; **2025-08-04**; 2026-05-16 | PyPI; clone | **Yes (conflict).** moshi-mlx 0.3.0 requires `mlx<0.27,>=0.26.0` (requires_dist), and uv.lock pins mlx 0.26.5. This is incompatible with mlx-audio ≥0.4.3 (see that row). No new release. |
| Kyutai STT HF repos | `stt-1b-en_fr-mlx` `2b995724ee`; `-candle` `095e38f624`; `stt-1b-en_fr` `1c34c6b4f7`; `stt-2.6b-en` `a07aec56d2`; `-mlx` `5ccfc8f844` | 2025-06-19; 2025-07-08; 2025-11-18; 2025-06-26; 2025-06-19 | HF API | No. delayed-streams-modeling last commit 2026-01-26. |
| mlx | 0.32.5; main `f2a32fd` (version bumped to 0.33.0 on main) | 2026-11-25 (in window); commit 2026-12-01 | PyPI; clone | **Watch.** "Remove macOS 14 build (#5000)" (2026-11-29). 0.32.5 still has `macosx_14_0_arm64` wheels; 0.33.0 may not (inference). Matters only if the Mac is on macOS 14. Many Metal kernel changes, including "Use the split SDPA kernel from 9 rows before M3". |
| mlx-audio | 0.6.9; repo `03b461e` | 2026-11-30 (in window; 0.6.6–0.6.9 all in window) | PyPI; clone | **Yes.** Kokoro: "use gelu_new in PL-BERT like the reference" (2026-11-20, in 0.6.8); "Report the real sample count for Kokoro segments"; "Split long unpunctuated sentences instead of truncating them" (0.6.9); `join_timestamps` speed-up. The parity check was on 0.6.9, so it stands. **Requires `mlx>=0.32.4`** (0.6.0+; ≥0.31.1 since 0.4.3; 0.4.2 was the last with ≥0.25.2). Conflicts with moshi-mlx. |
| misaki | 0.9.4; repo `fba1236` | 2025-04-05; 2025-08-10 | PyPI; clone | No (dormant). |
| kokoro | 0.9.4; repo `dfb907a`; HF `hexgrad/Kokoro-82M` `f3ff357179`; `mlx-community/Kokoro-82M-bf16` `a71e4d38b2` | 2025-04-05; 2025-08-06; 2025-04-10; 2025-12-02 | PyPI; clone; HF API | No (dormant). hexgrad has no new model on HF. |
| gaussian-splat-renderer-for-lam (npm) | 0.0.9-alpha.2; LAM_WebRender `12174e9` | 2026-04-02; 2025-12-25 | npm registry; clone | No. |
| aigc3d/LAM | `3395736` | 2026-06-10 | clone | No. No successor on HF `3DAIGC` (newest: LHMPP, 2026-03). |
| aigc3d/LAM_Audio2Expression | `02a703c`; HF `3DAIGC/LAM_audio2exp` `0fe5f4dbb2` | 2025-10-24; 2025-04-17 | clone; HF API | No. |
| myned-ai/wav2arkit_cpu | HF `48b7d27a14` (no public GitHub repo: clone asked for credentials) | 2026-02-22 | HF API commits | No. |
| onnxruntime | 1.32.0 | 2026-11-13 | PyPI (GitHub clone refused through the proxy) | Release notes not read (unverified). checks.md already used 1.32.0. |
| Spark (@sparkjsdev/spark) | 2.4.0; main `f94964a` | 2026-10-20; commit 2026-11-19 | npm; clone | No. Commits since 10-01 contain nothing on skinning, morphs or blendshapes (SOG chunked decode, LoD fixes). Still no blendshapes. |
| pipecat-ai | 1.17.0; repo `1e9aed1` | 2026-11-22 (in window); commit 2026-11-30 | PyPI; CHANGELOG.md; clone | Not for the runtime verdict (B8). 1.17 adds cloud-STT turn hooks (Deepgram Flux `vad_force_turn_endpoint`), interruption rules, user-idle events. Within 60 days: 1.15.0 Tone reader/tagger (emotion classifier, **principle conflict**), `UserBackchannelFrame`. New BSD-2 models on HF (part 2). `smart-turn` repo `4e12f2b` 2026-11-09, still **v3.2**. |
| Ming-3.0-tts (HF inclusionAI) | HF `ffd36ab576`; repo `c88c023`; mlx-community 8-bit `d0d1da6f62` | 2026-11-19 (in window); 2026-11-19; 2026-10-22 | HF API commits; clone | Licence file only: HF commit "Upload LICENSE" is MIT, matching the card. Repo adds vLLM-Omni docs. mlx-audio 0.6.9 fixes Ming Tiny clone-reference resampling, which bears on the cloning failures in checks.md (effect untested). |
| montreal-forced-aligner | 3.4.5; repo `247aef6` | 2026-11-25 (in window); 2026-11-24 | PyPI; clone | Minor. "Ensure monophone training includes surrounding silences (#986)" is a training path. The project aligns with the pretrained `english_us_arpa`. checks.md used 3.4.5. |
| UniLS | repo `9cad596`; HF `xg-chu/UniLS` `708f3e8b2a` | 2026-09-16; 2026-03-30 | clone; HF API | No. |
| REACT 2025/2026 repos | `baseline_react2025` `4d26fc1`; `baseline_react2026` `84584d9` | 2025-06-23; 2026-07-10 | clone | No. |
| py-feat | 2.1.5; repo `4ebb4ec`; HF `face_multitask_v2` `d710b6f48e` | 2026-10-08 | PyPI; clone; HF API | No. |

## Part 2: new releases since 2026-10-01

### (a) Causal audio → ARKit/FLAME face animation

### callable-lipsync
- **What it does:** a tiny streaming speech → face model. It takes 16 kHz audio in any chunk size and outputs 25 fps frames of 118 numbers: FLAME 2023 Open expression (100), jaw, neck, eyes, chest and body sway. A converter in both packages gives 51 ARKit weights. `jawOpen` and the eight `eyeLook*` come from rotations; the rest are solved from the shape. `tongueOut` is not among the 51 (inferred from "51"). Two sizes: `tiny` (17.1M parameters, 0–0.64 s lookahead, blinks, gaze, head) and `nano` (2.4M, fixed 0.16 s). Lips need 0.16 s of lookahead; head timing needs 0.64 s.
- **Link:** https://github.com/callabledev/callable-lipsync ; PyPI `callable-lipsync`; npm `callable-lipsync`; demo https://research.callable.com.ai/lipsync/
- **Licence:** code and weights Apache-2.0 (README table and LICENSE). Training data: "Callable's proprietary dataset". The demo uses FLAME 2023 Open (CC BY 4.0).
- **Status:** PyPI 0.1.0 2026-11-28, 0.2.0 2026-11-29, 0.3.0 and 0.3.1 2026-11-30; latest commit 2026-12-01. Brand new and moving fast, so pin it. Usable tool (packages, tests), but 4 days old.
- **Hardware:** CPU only, no PyTorch (onnxruntime ≥1.17). Per frame of 40 ms: 1.1 ms (tiny) / 0.4 ms (nano) on one thread in Python, and 5.9 / 2.2 ms in WebAssembly. Measured on a Ryzen 7 9700X; no M1 figure.
- **Benchmarks (vendor's own; all models run with public weights):** on Multiface (not in any model's training set), tiny scores best overall (0.67) with 0 ms timing offset. p/b/m lip closure: tiny 93 %, nano 91 % (real speakers 92 %). For comparison, LAM-A2E scores 18 %, timing −80 ms; NVIDIA A2F-3D v2.3 scores 98 %. It is weaker at lip reading than SelfTalk, UniTalker and ARTalk. ARKit models were scored through one ARKit rig on FLAME, "which may cost them some lip closures". Not independently checked.
- **Could replace or serve in this project:** B5's learned path. It fits the project's two findings on wav2arkit: weak closures (0.10) and a ~67 ms lead. It runs per sentence before playback in Python like wav2arkit, or as a WebAudio node on the playback signal in the page. It also gives head and gaze motion. The ARKit mapping is to FLAME 2023 Open, not to LAM's ARKit-on-FLAME convention, so a rig check is needed. The demo shows it as a listener too (the voice of one speaker, listening to the other).
- **Verdict:** adapt. Benchmark it next to wav2arkit_cpu in adopt-audio-face.md's blend before choosing.
- **Would change README item:** B5 (candidate swap or addition). It also touches the open item "wav2arkit under ONNX Runtime with the CoreML provider".

### EchoAvatar (code update)
- **What it does:** a real-time audio-stream → full-body and face motion model (SIGGRAPH 2026). Face motion is trained on LiveLinkFace CSVs (ARKit-52 recordings), and body on motion tokens.
- **Link:** https://github.com/RobinWitch/EchoAvatar ; paper https://arxiv.org/abs/2605.28272 ; weights https://huggingface.co/robinwitch/EchoAvatar
- **Licence:** code MIT (added 2026-10-04). The HF weights repo has no licence tag (unverified). The face training assets are a Google Drive tarball (36 WAV/LiveLinkFace recordings).
- **Status:** "Add face motion generator training" 2026-11-20 (in window). Real-time deployment code released; BEATv2 evaluation and the body generator training are still unreleased. Research code.
- **Hardware:** Linux inference server with an NVIDIA GPU (vLLM; "dual RTX 3090 or better" for face plus body; one GPU for face only). The client is Windows + Unity. Not a Mac path.
- **Could replace or serve in this project:** no, not on the M1 within 12 GB. Its face training recipe (paired audio and ARKit CSV) is a reference.
- **Verdict:** skip for the live loop; watch.
- **Would change README item:** none (live-stack.md's "watch" on EchoAvatar can note that code exists now but is GPU/Unity-bound).

### audio2face-mojo
- **What it does:** a 0.28M-parameter conv + GRU student distilled from NVIDIA Audio2Face-3D outputs. Outputs ARKit-52 at 50 fps, with 92.5 ms lookahead, running in Mojo with a streaming mode.
- **Link:** https://github.com/lee101/audio2face-mojo
- **Licence:** code Apache-2.0. Since it is distilled from NVIDIA A2F-3D outputs, the terms that carry over from A2F are unverified.
- **Status:** first and latest commit 2026-11-28. One-person research code.
- **Hardware:** CPU, Mojo 1.2 runtime.
- **Could replace or serve in this project:** weakly, as another B5 comparison point.
- **Verdict:** skip (provenance unclear, new runtime).
- **Would change README item:** none.

### StreamingTalker (licence change, just outside the window)
- **What it does:** streaming autoregressive-diffusion 3D face animation that outputs FLAME-topology vertices (VOCASET/BIWI).
- **Link:** https://github.com/zju3dv/StreamingTalker ; weights on ModelScope `youtopia/StreamingTalker`
- **Licence:** "Project Registration License (PRL) v1.0" (2026-09-15). Free for research and personal use; "Project Use" by an organisation requires registration.
- **Status:** latest commit 2026-09-15. Research code.
- **Hardware:** CUDA 12.1, GPU with 12 GB or more.
- **Could replace or serve in this project:** no. It outputs vertices, not ARKit, and needs CUDA.
- **Verdict:** skip.
- **Would change README item:** none.

### Kyutai AURA (noted for completeness)
- **What it does:** streaming portrait + speech → talking-head video (diffusion, Wan-based).
- **Link:** https://huggingface.co/kyutai/AURA-1.3B ; https://github.com/kyutai-labs/aura ; https://arxiv.org/abs/2611.26540
- **Licence:** 1.3B CC BY-NC 4.0; 5B Snap Inc. non-commercial; dataset `kyutai/AURA-Dataset` CC BY-NC 4.0.
- **Status:** HF 2026-11-18; code 2026-11-20/23.
- **Hardware:** 20.7 fps (1.3B, 576p) on one H100 (card).
- **Verdict:** skip (pixel video on a datacentre GPU; not the project's Gaussian avatar).
- **Would change README item:** none.

### (b) Small open full-duplex / turn-taking / backchannel models

### pipecat-ai/backchannel-detector
- **What it does:** while the bot talks, decides every 40 ms whether the user is backchannelling ("mm-hmm") or taking the floor ("wait", "no"), ahead of the transcript. Input: a 640-sample chunk of 16 kHz user mic "after echo cancellation", plus an 8-value `bot_state` per frame (bot speaking, seconds since bot onset, since its last pause and since it stopped, filler playing). Outputs per 20 ms: `intent` (continuer, assessment, negative, floor_take, non_speech), `vad`, and `vap` (user and bot activity 0–2 s ahead, after VAP). Causal conv encoder → GRU, 734k parameters, ~0.3 ms CPU per chunk.
- **Results (card):** 81–83 % of interruptions caught within 700 ms, 2.6–4.1 % lost as backchannels, and the bot talks through 75–87 % of backchannels. Median catch 280–300 ms. English only; trained on human-human conversation, not human-bot. Its "echo" is the partner channel mixed back, not real AEC residue.
- **Link:** https://huggingface.co/pipecat-ai/backchannel-detector (fp32 and int8 ONNX, safetensors). The stated code repo `pipecat-ai/pipecat-vap` was not reachable (clone asked for credentials; private or not yet published, **unverified**).
- **Licence:** weights BSD-2-Clause. Training data: Open Yap 1K full corpus (DUA v1: training and commercial models allowed, no ownership claimed in models), Open Yap sample (CC BY 4.0), otoSpeech-full-duplex-280h (CC BY 4.0). Labels came from Deepgram Nova-3 words and Silero VAD 6.2.3.
- **Status:** uploaded 2026-10-28; not yet wired into a pipecat release (CHANGELOG has `UserBackchannelFrame` but no model). Research-grade release.
- **Hardware:** CPU, ONNX Runtime; trivially within the M1 budget.
- **Could replace or serve in this project:** B4's gate. It is designed for exactly the double-talk case the checks found weak, and it consumes the same AEC3 output. It could also take the place of MaAI `bc_det` (whose `bc_det_en` states no licence). Unlike Kyutai words, it does not wait for a transcript. It is a learned model, which satisfies the project rule.
- **Verdict:** adapt. Run it on the checks.md AEC3 barge-in and backchannel clips next to the Kyutai-word gate.
- **Would change README item:** B4 (a second gate candidate), B2 (the `bc_det` role and its licence note).

### MaAI updates (Oct–Nov 2026)
- **What it does:** `MaaiTri` three-party VAP (experimental, "API, model and file names may change"), with `maai-kyoto/vap_3party_jp` (MIT, Japanese, Mimi 12.5 Hz, 2026-10-20). `MaaiBatch` offline inference (2026-11-09). Bleed-cancellation pipeline (2026-10-14). Unified mono/mc selection, with `vap_mc`/`vap_mono` modes deprecated (2026-10-01).
- **Link:** https://github.com/MaAI-Kyoto/MaAI ; https://huggingface.co/maai-kyoto/vap_3party_jp
- **Licence:** code MIT; `vap_3party_jp` MIT.
- **Status:** active (last commit 2026-11-28).
- **Hardware:** CPU/GPU, as before.
- **Could replace or serve in this project:** `MaaiBatch` may label Seamless or own recordings offline for A2 evaluation (untested). The mode deprecation affects how B2 code selects the 2-channel model.
- **Verdict:** adopt the updates, no ranking change.
- **Would change README item:** B2 (mode names), A2 (offline batch evaluation).

### Text-only barge-in / backchannel classifiers
- **HashNuke/barge-in-detector** (MIT, multilingual-e5-small, 2026-11-15): classifies caller text over an agent turn as backchannel or barge-in. It could sit on Kyutai words in B4's gate. Experimental, with uncalibrated probabilities. https://huggingface.co/HashNuke/barge-in-detector
- **KoljaB/backchannel-cue-32m** (MIT, 2026-11-01): from the words of the user's turn, predicts whether and how a listener would respond. It also outputs `mood`, an affect label of the kind the project's principles exclude. Text, not audio. https://huggingface.co/KoljaB/backchannel-cue-32m
- **Trelis/barge-in-detector** (2026-10-26): gated, licence "other". Card not readable without login (unverified).
- **pipecat-ai/sidechat** (BSD-2, 2026-11-19): multi-party addressee detection, not relevant to a dyad.
- **Verdict:** skip, except HashNuke as a possible text check on B4's Kyutai-word gate. The project rule wants learned full-duplex behaviour from audio.
- **Would change README item:** none (B4 at most a footnote).
- **Smart Turn v4:** not found. The smart-turn README and HF still show v3.2.

### (c) Open learned AEC / echo-robust VAD for CPU/Mac
- Nothing new with weights in the window. LocalVQE (already in live-stack.md) last committed 2026-10-19, a README attribution only. HF has new third-party ONNX re-uploads of DTLN-aec (`ChatPanel/dtln-aec-128`, 2026-11-12; `Dmitriy-yiu/dtln-aec-128-onnx`, 2026-11-28), which are 2020 models with unread cards. The pipecat backchannel detector above is the only new echo-aware turn model, and it assumes AEC before it.
- **Would change README item:** none (B1 stands).

### (d) Seamless Interaction updates
- No update found. The repo's last commit is 2025-12-13, the HF dataset was last modified 2025-07-14, there is no PyPI package, and no Imitator code or extractors are released (web search and repo).
- GLARE's code is now public (https://github.com/lzk901372/GLARE, last commit 2026-09-30, before the window). It does 2D listening-head video (FLOAT motion autoencoder) on Seamless + RealTalk, has no LICENSE file in the repo root, and loads a speech-emotion-recognition checkpoint (principle conflict). Reference only.
- **Would change README item:** none (A3 stands).

### (e) New dyadic datasets / dyadic models on Seamless with code

### Open Yap 1K (+ otoSpeech-full-duplex-280h)
- **What it does:** Open Yap 1K is 1,000 h of dual-channel English conversation at 48 kHz between people who know each other, with per-track metadata and Deepgram word timings. otoSpeech-full-duplex-280h is 280 h of full-duplex conversational speech. Both are audio only, with no video.
- **Link:** https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k (sample, 8.92 h); full corpus on request at https://theagenticdatacompany.com/open-yap-1k ; DUA https://github.com/The-Agentic-Data-Co/open-yap-1k ; https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h (gated)
- **Licence:** Open Yap sample CC BY 4.0. Full corpus under the Open Yap 1K DUA v1: "commercial and research use", training models allowed, no ownership claimed in models; no redistribution of the data; no single-speaker voice cloning. otoSpeech CC BY 4.0 (HF tag).
- **Status:** Open Yap HF created 2026-09-02, updated 2026-11-19 (released before the window, but not in the survey). otoSpeech created 2025-12-30, updated 2026-11-23.
- **Hardware:** n/a (training data, cloud).
- **Could replace or serve in this project:** A2. These corpora can fine-tune or evaluate the MaAI 2-channel timing model with no NC licence and no overlap with Seamless test data. That removes the `vap_en` problem the README names. They have no faces, so they do not serve A1.
- **Verdict:** adopt as a second A2 corpus (or the held-out test set).
- **Would change README item:** A2 (data source and licence paragraph).

- No new dyadic listener/speaker model trained on Seamless with code was found in the window. DyaPlex (arXiv 2606.03874, FLAME via SPECTRE on Seamless) is from June, and its code status is unverified.

### (f) Browser Gaussian avatar renderers with blendshapes; LAM successors

### @myned-ai/gsplat-flame-avatar-renderer (not new, missing from the survey)
- **What it does:** a Gaussian-splat renderer for FLAME / LAM head avatars in the browser, with 52 ARKit blendshapes, FLAME 5-bone LBS, an idle/listening/thinking/responding state machine and iris-occlusion fix. WebGL (Three.js) with WebAssembly sorting.
- **Link:** https://github.com/myned-ai/gsplat-flame-avatar-renderer ; npm `@myned-ai/gsplat-flame-avatar-renderer`
- **Licence:** MIT. Its credits say it is built on GaussianSplats3D (MIT) and on `gaussian-splat-renderer-for-lam` (MIT) "for FLAME model integration, animation state machine, FlameAnimator, FlameTextureManager, GPU skinning shaders".
- **Status:** npm created 2025-12-16, 1.4.0 2026-07-10; last commit 2026-07-10. Slow. Usable library.
- **Hardware:** browser WebGL.
- **Could replace or serve in this project:** B6's fallback, and a readable source for the same code path as LAM_WebRender. B6 says the source map "is the only place the library source exists", which this contradicts. It is a much closer fallback than Spark (which has no blendshapes). Whether it accepts the project's LAM avatar zip unchanged is untested.
- **Verdict:** adapt as the B6 fallback and source reference. Keep the pinned LAM_WebRender as the primary.
- **Would change README item:** B6 (fallback and "only source" statement).

### gagavatar-web
- **What it does:** renders GAGAvatar avatars on WebGPU. Gaussians are splatted at per-frame FLAME head vertices into a feature image, then a refiner network runs on ONNX Runtime Web.
- **Link:** https://github.com/whitphx/gagavatar-web (npm `@whitphx/gagavatar-web`, PyPI `gagavatar-web` exporter)
- **Licence:** code MIT. It ships no weights; you export from upstream GAGAvatar "under their licences" (GAGAvatar's licence not checked here).
- **Status:** first commit 2026-11-22, last 2026-11-23 (in window). Early.
- **Hardware:** WebGPU browser.
- **Could replace or serve in this project:** not directly. It is driven by FLAME vertices, not ARKit weights, and it is a different avatar model from LAM. It is the first WebGPU Gaussian head renderer with code found.
- **Verdict:** skip; watch.
- **Would change README item:** none.

- **ath92/realtime-avatar** (MIT, 2026-10-28/30): a WebGL2 Gaussian head demo with a blendshape rig, driven by ElevenLabs/cloud LLM by default. A hobby demo. Skip.
- **LAM successor:** none found (aigc3d GitHub and HF `3DAIGC`; newest is LHMPP, 2026-03, full-body).

### (g) Streaming TTS with phoneme timings or non-verbal tags on Apple Silicon
- Nothing new combines timings with tags. mlx-audio added these TTS models in the window: Fish Audio Drama 3 (2026-10-14), Ming 3.0 (10-19), Gradium Phonon (10-20), Maya-2 Native (10-27), Audio8-TTS-Realistic 0.6B (Apache-2.0, 10-29), ZONOS3-Mini (11-09), Reverb TTS (297M; weights CC BY-NC 4.0, code Apache-2.0; 11-19), the Haru-4B full-duplex STS (Apache-2.0, 11-13) and LFM3-Audio (licence "other"). Drama, Phonon, Maya, ZONOS, Haru, OmniVoice and Ming are already in the survey files. For Audio8 and LFM3 no timing or tag support was read (unverified); the Reverb card mentions neither.
- pipecat-ai/tone-models (BSD-2, 2026-10-27): a "tone tagger" that writes TTS expression tags (`<<apologetic>>`, `[[light breath]]`) from an LLM reply, and a "tone reader" emotion classifier. These are label-driven emotion controls, of the kind the project rules out. Skip.
- **Would change README item:** none. The voice note stands: no tag-capable model returns phoneme timings.

## Cross-cutting finding (B3 × B4): MLX version conflict
- moshi-mlx 0.3.0 (PyPI requires_dist): `mlx<0.27,>=0.26.0`. Project uv.lock: mlx 0.26.5, moshi-mlx 0.3.0.
- mlx-audio requires_dist: 0.4.2 (2026-03-30) `mlx>=0.25.2`; 0.4.3 (2026-04-28) onwards `mlx>=0.31.1`; 0.6.0 `mlx==0.32.4`; 0.6.5–0.6.9 `mlx>=0.32.4`.
- adopt-voice-path.md puts `mlx-audio==0.6.9` in the mac extras of the same pyproject. uv cannot resolve that next to moshi-mlx 0.3.0. Options, none tested: run TTS in its own process or venv; pin mlx-audio 0.4.2 (Kokoro parity unchecked); or move Kyutai STT off moshi-mlx (mlx-audio's README lists no Kyutai STT model).
- **Would change README item:** B3 (install step), and B4/B7 (the STT runtime pin).

## Sources
- PyPI JSON: https://pypi.org/pypi/{mediapipe,maai,nemo_toolkit,whisperx,silero-vad,swift-f0,pyworld,livekit,pywebrtc-audio,moshi,moshi-mlx,mlx,mlx-audio,misaki,kokoro,onnxruntime,pipecat-ai,montreal-forced-aligner,py-feat,parakeet-mlx,mlx-whisper,callable-lipsync,pipecat-backchannel}/json ; https://pypi.org/pypi/seamless_interaction/json (404); version-specific https://pypi.org/pypi/mlx-audio/{0.4.0,0.4.2,0.4.3,…,0.6.9}/json, https://pypi.org/pypi/moshi-mlx/0.3.0/json, https://pypi.org/pypi/pyworld/0.3.6/json
- npm: https://registry.npmjs.org/gaussian-splat-renderer-for-lam ; https://registry.npmjs.org/@sparkjsdev%2fspark ; https://registry.npmjs.org/@mediapipe%2ftasks-vision ; https://registry.npmjs.org/callable-lipsync ; https://registry.npmjs.org/@myned-ai%2fgsplat-flame-avatar-renderer
- HF API / cards: https://huggingface.co/api/models/{kyutai/stt-1b-en_fr-mlx, kyutai/stt-1b-en_fr-candle, kyutai/stt-1b-en_fr, kyutai/stt-2.6b-en, kyutai/stt-2.6b-en-mlx, nvidia/parakeet-tdt-0.6b-v3, nvidia/parakeet-tdt-0.6b-v2, inclusionAI/Ming-3.0-tts-0.5B, mlx-community/Ming-3.0-tts-0.5B-8bit, hexgrad/Kokoro-82M, mlx-community/Kokoro-82M-bf16, 3DAIGC/LAM_audio2exp, myned-ai/wav2arkit_cpu, xg-chu/UniLS, pipecat-ai/smart-turn-v3, maai-kyoto/vap_en_kyoto, maai-kyoto/vap_mc_en, maai-kyoto/vap_3party_jp, py-feat/face_multitask_v2, litert-community/MediaPipe-FaceLandmarker, kyutai/AURA-1.3B, kyutai/AURA-5B, pipecat-ai/backchannel-detector, pipecat-ai/sidechat, pipecat-ai/tone-models, robinwitch/EchoAvatar, software-mansion/Reverb-TTS, nativ-community/Audio8-TTS-Realistic-0.6b-bf16, LiquidAI/LFM3-Audio-2B-MLX-8bit, higurashi-ai/Haru-4B, HashNuke/barge-in-detector, KoljaB/backchannel-cue-32m, Trelis/barge-in-detector, myned-ai/facepoints, myned-ai/nemotron-3.5-asr-streaming-0.6b-onnx} ; https://huggingface.co/api/models/<id>/commits/main for parakeet v2, Ming, wav2arkit_cpu, vap_en_kyoto, stt-1b-en_fr ; https://huggingface.co/api/datasets/{facebook/seamless-interaction, TheAgenticDataCompany/open-yap-1k, otoearth/otoSpeech-full-duplex-280h, kyutai/AURA-Dataset} ; https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B/raw/main/LICENSE ; https://huggingface.co/pipecat-ai/backchannel-detector/raw/main/model.json ; author listings https://huggingface.co/api/models?author={maai-kyoto,kyutai,pipecat-ai,3DAIGC,myned-ai,inclusionAI,facebook,nvidia,hexgrad,software-mansion,robinwitch} and search listings for aec, barge-in, backchannel, full-duplex.
- Raw files: https://raw.githubusercontent.com/callabledev/callable-lipsync/main/{README.md,LICENSE,NOTICE} ; https://raw.githubusercontent.com/RobinWitch/EchoAvatar/main/{readme.md,LICENSE} ; https://raw.githubusercontent.com/zju3dv/StreamingTalker/main/{README.md,LICENSE} ; https://raw.githubusercontent.com/lzk901372/GLARE/main/README.md ; https://raw.githubusercontent.com/lee101/audio2face-mojo/main/{README.md,LICENSE} ; https://raw.githubusercontent.com/myned-ai/gsplat-flame-avatar-renderer/main/{README.md,package.json} ; https://raw.githubusercontent.com/whitphx/gagavatar-web/main/{README.md,LICENSE} ; https://raw.githubusercontent.com/ath92/realtime-avatar/main/README.md ; https://raw.githubusercontent.com/MaAI-Kyoto/MaAI/main/README.md ; https://raw.githubusercontent.com/pipecat-ai/smart-turn/main/README.md ; https://raw.githubusercontent.com/pipecat-ai/pipecat/main/CHANGELOG.md ; https://raw.githubusercontent.com/snakers4/silero-vad/master/{README.md,LICENSE} ; https://raw.githubusercontent.com/Blaizzy/mlx-audio/main/README.md ; https://raw.githubusercontent.com/inclusionAI/Ming-3.0-tts/main/LICENSE ; https://raw.githubusercontent.com/The-Agentic-Data-Co/open-yap-1k/main/docs/data-use-agreement.txt
- Shallow clones (`git log`, deleted after use): MaAI-Kyoto/MaAI, facebookresearch/seamless_interaction, NVIDIA/NeMo, m-bain/whisperX, snakers4/silero-vad, lars76/swift-f0, JeremyCCHsu/Python-Wrapper-for-World-Vocoder, livekit/python-sdks, strands-labs/pywebrtc-audio, kyutai-labs/moshi, kyutai-labs/delayed-streams-modeling, ml-explore/mlx, Blaizzy/mlx-audio, hexgrad/misaki, hexgrad/kokoro, aigc3d/LAM, aigc3d/LAM_Audio2Expression, aigc3d/LAM_WebRender, sparkjsdev/spark, pipecat-ai/pipecat, pipecat-ai/smart-turn, inclusionAI/Ming-3.0-tts, MontrealCorpusTools/Montreal-Forced-Aligner, xg-chu/UniLS, reactmultimodalchallenge/baseline_react2025, reactmultimodalchallenge/baseline_react2026, cosanlab/py-feat, google-ai-edge/mediapipe, senstella/parakeet-mlx, kyutai-labs/aura, kyutai-labs/unmute, callabledev/callable-lipsync, lee101/audio2face-mojo, kimtaesu24/MBG_duplex, Ruiqi-Yan/Awesome-Full-Duplex-SDM, localai-org/LocalVQE, myned-ai/gsplat-flame-avatar-renderer, ath92/realtime-avatar, whitphx/gagavatar-web, zju3dv/StreamingTalker, RobinWitch/EchoAvatar, lzk901372/GLARE. Not cloneable through the proxy: microsoft/onnxruntime, myned-ai/wav2arkit_cpu, pipecat-ai/pipecat-vap.
- Web search (leads only, each confirmed above from a primary source or marked unverified): queries on streaming audio → ARKit, full-duplex/backchannel weights, Seamless updates, Smart Turn v4, neural AEC, WebGPU Gaussian avatars, EchoAvatar, dyadic datasets, streaming TTS on MLX, LAM successors. Search result pages cited: https://github.com/callabledev/callable-lipsync , https://arxiv.org/pdf/2605.28272 , https://arxiv.org/abs/2511.14223 , https://arxiv.org/pdf/2606.03874 , https://github.com/localai-org/LocalVQE , https://github.com/myned-ai/gsplat-flame-avatar-renderer , https://github.com/whitphx/gagavatar-web
- Project files read (read-only): /home/user/affect/research/pipelines/README.md, checks.md, live-stack.md, adopt-voice-path.md (grep), /home/user/affect/uv.lock (grep), /home/user/affect/engine/config/models.lock (grep)

---

## Second sweep, 2026-12-01 14:59Z (registries only, the tools now being adopted)

Read from PyPI JSON, the npm registry and the Hugging Face API. **No change since the morning sweep and today's checks.** Each is the version tested in checks.md or pinned by the build session.

| Tool | Latest | Uploaded / last modified |
|---|---|---|
| callable-lipsync (PyPI, npm) | 0.3.1 | 2026-11-30 |
| mlx-audio | 0.6.9 | 2026-11-30 |
| livekit | 1.3.0 | 2026-11-16 |
| maai | 0.2.28 | 2026-11-28 |
| mediapipe | 1.2.3 | 2026-11-11 |
| moshi-mlx | 0.3.0 | 2025-08-04 (no release since) |
| moshi (PyTorch) | 0.2.13 | 2026-02-12 |
| kokoro / misaki | 0.9.4 / 0.9.4 | 2025-04-05 |
| onnxruntime | 1.32.0 | 2026-11-13 |
| swift-f0 | 0.3.0 | 2026-09-25 |
| silero-vad | 6.3 | 2026-11-23 |
| mlx | 0.32.5 | 2026-11-25 |
| gaussian-splat-renderer-for-lam (npm) | 0.0.9-alpha.2, the pin stays at alpha.1 | 2026-04-02 |
| pipecat-ai/backchannel-detector (HF) | revision 4896f477, as locked by the build | 2026-10-28 |
| inclusionAI/Ming-3.0-tts-0.5B (HF) | ffd36ab5 | 2026-11-19 |
| kyutai/stt-1b-en_fr-mlx (HF) | 2b995724 | 2025-06-19 |
| maai-kyoto/vap_en_kyoto (HF) | 8450d1d8, as locked by the build | 2026-10-01 |
