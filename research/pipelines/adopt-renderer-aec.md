# Adoption notes: face renderer (LAM_WebRender), browser echo cancellation, server-side AEC

> **Update (09:59Z, release watch):** `@myned-ai/gsplat-flame-avatar-renderer` (MIT, npm 1.4.0, 2026-07-10, open repository github.com/myned-ai/gsplat-flame-avatar-renderer) is an open-source renderer derived from `gaussian-splat-renderer-for-lam`, with ARKit-52 and LAM avatar support.
> - Where this note says the source map is the only place the library's source exists, that holds for the LAM package itself. A maintained open derivative also exists.
> - It is the better fallback than Spark, which has no blendshapes.
> - **Its API (read from the npm 1.4.0 package README and `index.d.ts`, 10:08Z):**
>   - **Same core as the LAM package:** `GaussianSplatRenderer.create(container, zip, {getExpressionData, getChatState, …})`, with the same 52 ARKit names (including `tongueOut`) and the same LAM avatar zip layout (`offset.ply`, `animation.glb`, `skin.glb`, `vertex_order.json`).
>   - **`getNeckPose()`:** per-frame bone rotation deltas (Euler YXZ, radians) by bone name. It is an official route for the head pose that `web/face_lam.js` now applies by reaching into `renderer.viewer.skinModel`'s bones (HEAD_SPLIT).
>   - **`getGazeOffset()`:** **must stay unset.** It solves the eyeLook blendshapes itself to keep the eyes on the camera, which would override the engine's own gaze channels.
>   - **`getChatState`:** its `'Responding'` state cross-fades canned speak clips (indices 1–6 of `animation.glb`), and Idle/Listening/Thinking share clip 0. As with the LAM package, the canned clips must stay off. Whether clip 0 moves the head needs checking per avatar.
>   - **Dependencies:** `three` ≥ 0.150 is a peer dependency, plus `jszip`. The LAM package bundles three.js. So a switch means pinning three in `web/` and in models.lock.
>   - **Optional `iris_occlusion.json`:** fades the iris during blinks.
>   - **Effort to switch (estimate):** about a day. Swap the import, move the head pose to `getNeckPose`, pin `three`, then re-run the own-face tracking check on the canvas.

Checked 2026-12-01 from npm tarballs, shallow clones, Chromium and WebKit source, and a synthetic AEC run in this container (Linux x86-64, 4 CPU threads). Container work is under `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d2/`.

**Summary**
- **Renderer: keep `gaussian-splat-renderer-for-lam@0.0.9-alpha.1`.** The repo already pins it (models.lock sha256 `7eb00f12…`). A newer `0.0.9-alpha.2` (2026-04-02) exists. Its only source change is turning off the renderer's own orbit controls and its initial look-at. web/face_lam.js already handles both, so there is nothing to gain and the patch would need re-checking.
- **The tarball ships a full source map (`.module.js.map`, sources included).** It holds 120 files, including `src/render.ts`, `Viewer.js` and `SplatMesh.js`. It confirms what face_lam.js assumes:
  - one `getExpressionData()` poll per animation frame, with no arguments and no timestamp;
  - the motion-config scaling is applied in place on the returned object;
  - there is no head-pose or gaze parameter.
- **Upstream GaussianSplats3D is no longer developed;** its README points users to Spark. **Spark 2.4.0** (MIT, 2026-10-20) has bone skinning (`SplatSkinning`, dual-quaternion, plus experimental linear-blend skinning) but no blendshapes or morph targets. Replacing LAM's renderer with Spark would mean writing the per-Gaussian ARKit blendshape path yourself, so skip for now.
- **OpenAvatarChat (Apache-2.0) syncs face and audio by bundling them.** Each ~1 s TTS slice goes out with its 30 Hz ARKit frames in one binary message. The browser plays it through WebAudio and picks the face frame by wall-clock time since playback started. The repo's own "start / lag_ms" scheme already covers output latency, which OAC's does not. Nothing to adopt beyond the idea.
- **Chrome:** `echoCancellation: "all" | "remote-only"` shipped in **Chrome 141** (stable 2025-09-30).
  - In Chromium source, plain `true` on Mac, Windows and Linux uses **Chrome-wide AEC**. It cancels all Chrome playback to that output device, which includes WebAudio, so web/speech.js's playback is in the reference.
  - `"remote-only"` cancels only RTCPeerConnection audio, so it is the wrong choice here.
  - `"all"` uses system loopback (macOS ≥ 14.2) and delays capture by a default 170 ms. Not worth the latency.
- **Safari (WebKit source):** only MediaStreamTrack renderers go through the VoiceProcessingIO unit's speaker path. The WebAudio destination does not, so WebAudio playback is probably **not** cancelled (**unverified** behaviour, inferred from source).
- **Server AEC3 works on synthetic speech-like signals:**
  - single-talk ERLE is 22–23 dB with `pywebrtc-audio` 0.2.0 and 37–42 dB with `livekit` 1.3.0's `AudioProcessingModule`;
  - both handle 60–300 ms bulk delay with no hint;
  - both **fail (ERLE ≈ 5–6 dB) when the reference reaches the AEC 40 ms after the echo does**;
  - both add 128 samples (8 ms) of output delay at 16 kHz;
  - double-talk: a near-end talker louder than the echo loses 1–5 dB, while one 9–12 dB below the echo loses 3–16 dB.
- **Main gap:** nobody has measured real loudspeaker-to-mic echo on the M1 Pro through Chrome's AEC. That one-afternoon measurement decides whether the server AEC is needed at all.

---

## 1. Face renderer

### gaussian-splat-renderer-for-lam (LAM_WebRender)
- **What it does:** a three.js WebGL Gaussian-splat renderer for LAM avatar zips. It is a fork of mkkellogg/GaussianSplats3D, per the package README. ARKit blendshapes drive it through a per-frame callback, and the canned clips are picked by a chat-state callback.
- **Link:** https://www.npmjs.com/package/gaussian-splat-renderer-for-lam ; https://github.com/aigc3d/LAM_WebRender
- **Licence:** code MIT (package.json `license`; the repo's LICENSE file carries the GaussianSplats3D text, "Copyright (c) 2023 Mark Kellogg"). The bundle includes three@0.173.0 (MIT), axios@1.13.2, jszip@3.10.1, nprogress@0.2.0 and url-parse@1.5.10, per the source map. The sample avatars come from LAM (see the LAM entry elsewhere).
- **Status:**
  - npm latest is `0.0.9-alpha.2`, 2026-04-02 (registry `time`). The repo's latest commit is `12174e94` of 2025-12-25, "add alpha interface", whose demo depends on `0.0.9-alpha.1`. The npm build is newer than the repo, and the library source is **not** in the repo: the repo holds only a Vite demo, src/gaussianAvatar.ts.
  - Slow; research-grade.
- **Versions (registry.npmjs.org):**

| version | published (UTC) | tarball sha1 (`dist.shasum`) | module.js sha256 (computed) |
|---|---|---|---|
| 0.0.1–0.0.7 | 2025-04-10 … 2025-04-16 | — | — |
| 0.0.8 | 2025-06-13 | e4af020305cb6f694fd16765081091b4a231759b | c2999d0f8e1e3f4e83fbd68b15468ded4f2eba48e381a27f7bc25704335a2e48 |
| **0.0.9-alpha.1** (the repo's) | 2025-12-25 | f88099fb2cf7ee4284418af3332f5ae33b47c03f | **7eb00f12081a82a9ff5f5fe6112309667e47a744a41ba594701198154f1c49fb** (= models.lock) |
| 0.0.9-alpha.2 (latest) | 2026-04-02 | d8e1558432bf8363f6a6855eedfbb22e6fa4bfa6 | 4800485f5d588c876a427e4fc9a57727c90f8a68e6ea910fc5140a73803ae983 |

  - 0.0.9-alpha.1 integrity: `sha512-xRmZjt9WkBUb8tLTtdkRV6UjAgg6Jh5utRSQDyLNvSxF/IJgtIsiOiMPfENtR4o3BCnWDukNq2YbDKqXPW2LRA==`.
  - 0.0.9-alpha.1 source map sha256: `5d4024950904db8f1298b836272a1d043f763cf34d0177e09f5c2cfcdefc6791` (8,476,675 bytes).
  - `package.json` `main` names `build/…umd.cjs`, but that file is not in any tarball: only the ES module and its map ship. There are no `.d.ts` types. The types live only inside the map, in `src/interface.ts` and `src/render.ts`.
- **Version differences (from the maps' sources):**
  - **0.0.8 → alpha.1:**
    - adds the `alpha` option (clear-colour alpha);
    - opens up the orbit-control limits;
    - **removes the `Math.min(…, uploadedSplatCount)` clamp** on the sort worker's render and sort counts.
  - **alpha.1 → alpha.2:** only two lines change. `this.setupControls()` and `initialCameraLookAt` are commented out.
- **API, as read from `src/render.ts` in the map:**
  - **Entry point:** `GaussianSplatRenderer.getInstance(container, zipUrl, {getChatState?, getExpressionData?, loadProgress?, downloadProgress?, backgroundColor?: "0xRRGGBB", alpha?})`.
  - **No singleton in practice:** `instance` is never assigned, so a second call builds a second renderer on the same static `_canvas`.
  - **The zip:** fetched with axios. `skin.glb`, `animation.glb` and `vertex_order.json` are unpacked into `blob:` URLs, then `offset.ply` is added as a splat scene.
  - **Frame loop:** `render()` runs its own `requestAnimationFrame` loop. Each rAF it:
    1. calls `getChatState()` if given;
    2. calls `getExpressionData()` if given, with no arguments, and keeps the returned object itself (`updateBS` returns `actionData`, not a copy);
    3. in ARKit mode, runs `mixer.update(clock.getDelta())`;
    4. applies the bundled `motionConfig.json` in place (`value*scale+offset`), which is the compounding bug the repo already fixed by returning a fresh object;
    5. sets `splatMesh.bsWeight = expressionData` and the skin mesh's `morphTargetInfluences`, clamped to [0, 1].
  - **Frame timing:** the callback runs at display rate. There is no timestamp, no interpolation and no frame-index callback. The 30 Hz `this.viewer.frame` counter only drives the FLAME-mode `flame_params.json` replay.
  - **Head pose:** no parameter. Only the skeleton's bones, which are read when the renderer recomputes the bone texture (`runMorphUpdate` → `skinModel.skeleton.update()`).
  - **Eye gaze and blink:** only as ARKit blendshapes (`eyeLook*`, `eyeBlink*`) through the same weights object. There is no eye-bone API.
  - **Default name list:** `updateBS`'s list uses `mouthCheekPuff`, while the demo JSON uses ARKit's `cheekPuff`. The renderer maps by morph-target name, so the avatar's glb decides which name works (**unverified** for the repo's avatars).
  - **Canned motion:** with `getChatState` omitted, `AnimationManager.update` is never called. Its actions are created with weight 0 and never played, so no canned motion appears. `mixer.update` still runs each frame.
  - **FLAME mode:** `charactorConfig.useFlame` is bundled JSON hard-set to "false". The repo's patched copy exposes it, as recorded in face-avatar.md.
- **Hardware:** WebGL2. The repo measured 60 fps drawn and 1.3–2.3 GB for Chrome's process tree on the M1 Pro (research/build/face-avatar.md).
- **Could replace or serve in this project:** it is already the renderer. Nothing in the newer release changes how web/face_lam.js drives it.
- **Verdict:** **adopt (keep, pinned at 0.0.9-alpha.1)**. Vendor its source map with it.

### GaussianSplats3D (upstream of the LAM renderer)
- **What it does:** a three.js 3DGS viewer.
- **Link:** https://github.com/mkkellogg/GaussianSplats3D ; npm `@mkkellogg/gaussian-splats-3d`
- **Licence:** MIT.
- **Status:** latest commit `eb2fc459` of 2025-10-19, "Update README"; npm 0.4.7 of 2025-01-25. The README says: "this repo is no longer in active development … I recommend checking out Spark as an alternative." **Dormant.**
- **Could replace or serve:** no. LAM's fork has diverged (skinning and blendshape textures in `SplatMesh`), so upstream fixes would not flow into it anyway.
- **Verdict:** skip. Note that the renderer's base is unmaintained.

### OpenAvatarChat: LAM client and handler (how ARKit frames and audio travel together)
- **What it does:** a modular voice-chat pipeline. Its `LAM_Driver` handler (`src/handlers/avatar/lam/avatar_handler_lam_audio2expression.py`) runs LAM_Audio2Expression on TTS audio. `WsLamClientHandler` (`src/handlers/client/ws_lam_client/`) streams the results to a browser that renders with `gaussian-splat-renderer-for-lam`.
- **Link:** https://github.com/HumanAIGC-Engineering/OpenAvatarChat ; web client https://github.com/HumanAIGC-Engineering/OpenAvatarChat-WebUI
- **Licence:** code Apache-2.0 (both repos). Submodules carry their own licences (LAM_Audio2Expression, CosyVoice, MuseTalk and others).
- **Status:** OpenAvatarChat latest commit `8b7b3b45` of 2026-07-31; WebUI `1b23c265` of 2026-06-09. Slow; usable tool.
- **Sync method (read from the source):**
  1. **Slicing:** the handler cuts the TTS audio (24 kHz) into **1.0 s slices** and runs Audio2Expression on each.
  2. **Bundling:** it builds one bundle per slice, holding `arkit_face` (framed entry, **30 Hz**, 52 channel names) and `avatar_audio` (the same slice).
  3. **Serialising:** `MotionDataSerializer` writes each bundle as one binary message: `JBIN` magic, then JSON-descriptor and binary sizes, then a JSON descriptor (sample rates, shapes, offsets, channel names, batch id, start and end of batch), then the int16 audio and float32 ARKit blocks.
  4. **Sending:** the message goes over `/ws/session/{id}`.
- **In the browser** (`helpers/processor.ts`, `helpers/player.ts`):
  - **Playback:** `AudioBufferSourceNode.start(startTime)` on a WebAudio `AudioContext`, recording `_firstStartAbsoluteTime = Date.now()` at the first scheduled start.
  - **Face lookup:** `getExpressionData` takes `Date.now() − _firstStartAbsoluteTime`, finds the slice whose scheduled start precedes it, and indexes that slice's ARKit array at `floor(subOffset × 30)`.
  - So the face follows a wall-clock estimate of the audio schedule. It ignores `outputLatency` and does not read `AudioContext.currentTime` at render time.
  - In `upstream_mode: rtc` the audio goes over WebRTC instead, and the motion player can be muted.
- **WebUI package pin:** `gaussian-splat-renderer-for-lam: ^0.0.8`. For a 0.0.x caret range that means 0.0.8 only.
- **Could replace or serve in this project:** no runtime use: CUDA-oriented, LLM in the loop, canned chat-state clips. Bundling face frames with the audio chunk they belong to is the one transferable idea (see the adoption note).
- **Verdict:** **skip the runtime; note the bundling pattern.** The repo's start/`lag_ms` scheme (web/speech.js → engine/output/speech_out.py) is already more precise about when the first sample is heard.

### Spark (World Labs)
- **What it does:** a three.js 3DGS renderer: LoD streaming, `.rad` format, a dyno shader-graph for per-splat modifiers.
  - **Skinned splats:** `SplatSkinning` (B bones, 4 bone indices and weights per splat). Dual-quaternion since 0.1; experimental linear-blend skinning in 2.0 (`docs/docs/new-features-2.0.md`).
  - **Blendshapes:** no blendshape or morph-target API in the docs or types. Per-splat expression offsets would have to be written as a custom `objectModifiers` dyno (**unverified** effort).
- **Link:** https://sparkjs.dev ; https://github.com/sparkjsdev/spark ; npm `@sparkjsdev/spark`
- **Licence:** MIT ("Copyright © 2025 World Labs Technologies, Inc.").
- **Status:** npm **2.4.0** of 2026-10-20; latest commit `f94964a7` of 2026-11-19. Active; usable tool.
  - 2.4.0 integrity: `sha512-aUjgBfhwDRcF3nUwiAD6Nh7IwvxEmW9liz2qrAXIm2BlPYBmn81QbXIpGFLBSr/o0TKGvEXbNIsKujgPGV/7QQ==`; tarball sha1 `465990d1aa43c0222c56eb6ed235494019ec8382`.
  - Peer dependency `three >=0.180.0`, while the LAM renderer bundles 0.173.
- **Hardware:** WebGL2.
- **Could replace or serve in this project:** a future replacement for the LAM renderer's skinning and sorting core, only if the ARKit blendshape path is rebuilt on dyno. That is new code against an unmeasured renderer, and every live measurement the repo has made (fps, latency, read-back) would have to be redone.
- **Verdict:** **skip now.** Re-check if Spark adds morph targets or someone publishes a LAM/FLAME loader for it.

### Adoption note 1: renderer
**What changes in the repo:**
- **engine/config/models.lock:** no change to the pinned module (`lam_webrender_0.0.9a1/gaussian-splat-renderer-for-lam.module.js` sha256 `7eb00f12…`). Add three records:
  - the tarball's sha1 `f88099fb…` and integrity `sha512-xRmZ…`;
  - the source map `gaussian-splat-renderer-for-lam.module.js.map` sha256 `5d402495…`;
  - "0.0.9-alpha.2 checked 2026-12-01, not adopted" with its sha256 `4800485f…`.
- **~/affect-models/runtime/face/webrender:** vendor the `.map` next to the module. DevTools then shows `render.ts`, `Viewer.js` and `SplatMesh.js` when tracing.
- **web/face_lam.js:** no change. The source confirms its assumptions: fresh object per poll, head pose only through bones, gaze only through `eyeLook*`, and `getChatState` omitted keeps canned clips off.
- **Optional, tools/face/patch_lam_renderer.py:** it does exact string replacements on the minified bundle. The map's `sourcesContent` is the readable source of the same build, so patches could be written and reviewed against `src/render.ts` and `SplatMesh.js`. They would still be applied to the bundle; rebuilding from the map would need the original rollup config, which is not shipped (**unverified** that a rebuild matches byte for byte).

**Steps:**
1. `curl -O https://registry.npmjs.org/gaussian-splat-renderer-for-lam/-/gaussian-splat-renderer-for-lam-0.0.9-alpha.1.tgz`, check sha1 `f88099fb…`, extract `build/*.map` into the runtime folder.
2. Add the three models.lock records.
3. Optional: a test that fails if a newer npm version appears, as a reminder to diff it.

**Risks:**
- **No open library source:** the library source is not in the GitHub repo, and the npm build is newer than the repo, so the map is the only source.
- **Unmaintained base:** upstream GaussianSplats3D is no longer developed.
- **Weak release discipline:** alpha releases come with no changelog.
- **Removed clamp:** alpha.1 removed the sort-count clamp that 0.0.8 had. The repo traced its "too many errors" to warnings, not errors, so no defect is known from this.

**Effort (my estimate):** 1 h for the pins and map; 0.5–1 day if the patch script is re-expressed against the readable source.

**Container results:** downloaded and hashed three tarballs; extracted 120 source files from each map; diffed 0.0.8 → alpha.1 → alpha.2 (listed above).

**Optional, face–speech sync:** OAC-style bundling would put the viseme frames inside each `/speech` chunk and have the page index them by `AudioContext.currentTime − t0`. The repo's engine-driven RenderFrames plus `lag_ms` already put speech start on the engine clock (speech_out.py), and both clocks run on the same Mac. Skip unless lip-sync drift is measured.

---

## 2. Browser echo cancellation (late 2026)

### Chrome / Chromium
- **Shipped:** `echoCancellation: "all" | "remote-only"` (the "echoCancellationMode" feature) **shipped in Chrome 141**.
  - Release notes: "now additionally accepts the values "all" and "remote-only" … controlling how much of the user system playout (all, or only audio received from PeerConnections) is removed". Stable release date 2025-09-30.
  - The blink-dev Intent to Ship lists desktop, Android and WebView 141.
  - Chromium `runtime_enabled_features.json5` (main): `GetUserMediaEchoCancellationModes` status `stable`.
- **What each value does in Chromium source** (main, chrome/VERSION 161.0.8196.0, fetched 2026-12-01; stable is older, and that the same defaults hold there is **unverified**):
  - **`true`** → `kBrowserDecides` → `GetPreferredAec()`. On Mac, Windows and Linux that is **`kChromeWide`**, unless platform AEC is enforced (`kEnforceSystemEchoCancellation`, DISABLED_BY_DEFAULT) or loopback is forced on (param `forced_on`, default false).
    - `kChromeWideEchoCancellation` is **FEATURE_ENABLED_BY_DEFAULT**: "If echo cancellation for a mic signal is requested, mix and cancel all audio playback going to a specific output device in the audio service."
    - The build flag exists on Windows, Mac and Linux (`media_options.gni`).
    - **Consequence:** an AudioContext's playback (web/speech.js) on the same output device is in the AEC reference. This is the answer to "is WebAudio playback cancelled?" for current Chrome desktop, from source.
    - A Chromium bug report dates the Chrome-wide default to about M106.
  - **`"remote-only"`** → `kPeerConnection`: only RTCPeerConnection audio. WebAudio is not cancelled.
  - **`"all"`** → `GetSystemWideAec()`. That is `kLoopbackBased` when `kSystemLoopbackAsAecReference` (ENABLED_BY_DEFAULT) is available: on macOS it needs **≥ 14.2** (CATap). The reference is the system loopback (all processes).
    - The same feature has **`added_delay_ms` = 170**: "we delay the capture signal with `added_delay_ms` so that the reference signal arrives before the capture signal". So `"all"` costs about 170 ms of mic latency by default.
    - Whether it raises a macOS system-audio-capture permission prompt: **unverified**.
  - **Neural residual echo:** `kWebRtcAudioNeuralResidualEchoEstimation` is ENABLED_BY_DEFAULT in main. webrtcHacks (2026-10-06) reports an ML residual-echo estimator default-on in Chrome desktop. It runs only with the audio-service (Chrome-wide) path (`IsAudioProcessMlModelUsageEnabled`).
- **Older counter-evidence:** webrtc/samples#1243 ("does not support echo cancellation of any non-webrtc audio") predates Chrome-wide AEC becoming the default and describes the renderer-side APM.

### Safari / WebKit
- **What the source shows** (WebKit main `ffbb3b9a`, 2026-12-01):
  - Capture with echo cancellation uses `kAudioUnitSubType_VoiceProcessingIO` (`CoreAudioCaptureUnit.cpp`).
  - Audio rendered *through* that unit comes from a registered `CoreAudioSpeakerSamplesProducer`. In the GPU process only `RemoteAudioMediaStreamTrackRendererInternalUnitManager` registers one, i.e. MediaStreamTrack renderers such as remote WebRTC tracks or a MediaStream in an audio element.
  - `RemoteAudioDestinationManager`, the WebAudio output, does not.
  - The unit also sets `kAUVoiceIOProperty_OtherAudioDuckingConfiguration`.
- **Inference (unverified behaviour):** WebAudio playback in Safari is probably not in the VPIO echo reference, and may be ducked rather than cancelled.
  - A third-party PR reports Safari's VPIO silencing AudioBufferSource output that shares an AudioContext with capture.
  - A possible workaround: route the TTS through `createMediaStreamDestination()` into an `<audio>` element's `srcObject`, so it renders as a MediaStreamTrack. **Untested.**
- **Firefox:** not researched.

### Adoption note 2: browser AEC
**What changes in the repo:**
- **web/app.js (`getUserMedia` at line ~229):** keep `echoCancellation: true`. On Chrome desktop that is already Chrome-wide AEC, which includes WebAudio playback. Do **not** use `"remote-only"`. Do not use `"all"` unless other apps' audio must be removed, since it adds ~170 ms capture delay by default.
- **Log the mode in use:** read `track.getSettings().echoCancellation` and `track.getCapabilities().echoCancellation` (which lists the string modes where supported) and send them with the audio stats. The engine then knows which canceller ran.
- **web/worklet_audio.js:** its comment ("The browser's echo canceller has already removed the agent's own playback") holds for Chrome desktop by source. Mark it Chrome-specific.
- **Supported browser:** state it in the docs: Chrome on macOS. Safari would need the MediaStream-destination routing above, untested.

**Steps:**
1. Add the settings and capabilities log.
2. **Measure on the Mac:**
   - play Kokoro through web/speech.js at desk volume with nobody talking;
   - record the post-AEC 16 kHz stream the engine receives;
   - compute ERLE against the TTS reference, aligned by cross-correlation;
   - run Kyutai STT on it and count false words;
   - repeat with the user talking over the agent.
3. If false words appear in single-talk, go to note 3.

**Risks:**
- Chrome-wide AEC covers playback to *the same output device* only. Headphones avoid echo anyway.
- The defaults above are Chromium main, not necessarily the user's stable build.
- Convergence on Mac "takes a while to kick in" (Kyutai Unmute's code comment; see B1).

**Effort (my estimate):** 2 h of code; half a day to measure.

**Container results:** none; this needs the Mac's speaker and mic.

---

## 3. Server-side AEC (WebRTC AEC3 in Python)

### pywebrtc-audio
- **What it does:** pybind11 bindings to WebRTC audio processing: AEC3, NS, AGC2, RNN VAD and a high-pass filter.
  - Classes: `AudioProcessor(sample_rate, num_channels, echo_cancellation, noise_suppression, high_pass_filter, auto_gain_control, ns_level, agc_gain_db, agc_max_gain_db, stream_delay_ms)` with `.process(near, far)`; `EchoCanceller(sample_rate, num_channels, stream_delay_ms)`; `.speech_probability`; `.reset()`.
  - Takes int16 or float32 arrays of any length, split internally into 10 ms frames, with `far` the same length as `near`.
  - The bindings call `AnalyzeRender(far)` → `AnalyzeCapture(near)` → HPF → `SetAudioBufferDelay(stream_delay_ms)` → `ProcessCapture`.
- **Link:** https://github.com/strands-labs/pywebrtc-audio ; https://pypi.org/project/pywebrtc-audio/
- **Licence:** Apache-2.0 (bindings). The vendored WebRTC is BSD-style, with PATENTS in the vendor folder.
- **Status:** PyPI 0.2.0 of 2026-09-03; latest commit `1bc860a2` of 2026-09-03, "prepare v0.2.0 release". Slow; usable tool.
- **Vendored AEC3 is old:** it comes from **ewan-xu/AEC3** (`vendor/webrtc_audio/MODIFICATIONS.md`), a standalone extraction whose latest commit `1e1793fd` is from **2020-07-10**. NS and AGC2 were added later from upstream.
- **Hardware:** CPU. Wheels for macOS arm64, Python 3.10–3.14; cp312 macOS arm64 wheel is 367,960 bytes, sha256 `46134bf1a6d8d1fcdf90674e2787ec93435533a0f290f67b530040f8eabdb793`.
- **Verdict:** **adapt as the fallback** (tiny, simple API). Its AEC3 is the weaker of the two here (results below).

### livekit (python-sdks) `rtc.AudioProcessingModule`
- **What it does:** `AudioProcessingModule(echo_cancellation=, noise_suppression=, high_pass_filter=, auto_gain_control=)` with three methods:
  - `process_reverse_stream(AudioFrame)` takes the far end;
  - `process_stream(AudioFrame)` takes the near end and modifies it in place;
  - `set_stream_delay_ms(int)`.
  - "Audio frames must be exactly 10 ms."
  - The APM runs in LiveKit's Rust FFI library (`liblivekit_ffi`). No room or server is needed to use it.
- **Link:** https://github.com/livekit/python-sdks ; https://pypi.org/project/livekit/
- **Licence:** Apache-2.0.
- **Status:** PyPI **1.3.0** of 2026-11-16 (1.2.0–1.3.0 within the last 5 weeks); active; production-grade SDK.
  - livekit/rust-sdks main (2026-11-30) builds `webrtc-sdk/webrtc@m150_release`. Whether wheel 1.3.0 was built from that: **unverified**.
- **Hardware:** CPU. macOS arm64 wheel `livekit-1.3.0-py3-none-macosx_11_0_arm64.whl`, 9,067,076 bytes, sha256 `2028e2c93537142e1aaf19bdce4ee3bf699fc629227ab88375818695a202c7c2`. Requires protobuf ≥ 5, types-protobuf, aiofiles and numpy ≥ 1.26. The repo's uv.lock has no protobuf today.
- **Verdict:** **adopt** for server AEC: clearly higher ERLE in the test below.

### HF speech-to-speech `echo_canceller.py` (reference design)
- **What it does:** `src/speech_to_speech/api/openai_realtime/echo_canceller.py` is used by the packaged mic/speaker client's `--echo-cancellation`.
  - `render(audio, playback_time_s)` queues speaker PCM by the playback time of its first sample. Timestamps within one 10 ms frame of the expected continuation are snapped to it, keeping sample spacing continuous.
  - `capture(audio, capture_time_s)`:
    1. builds, for each run of whole 10 ms capture frames, a reference array by placing each queued render chunk at `round((playback_time − capture_start) × rate)`;
    2. calls `pywebrtc_audio.AudioProcessor(sample_rate, echo_cancellation=True, stream_delay_ms=0).process(near, reference)` once per batch, so the GIL is not taken between frames.
  - Failures fall back to raw mic for the session.
  - The docs state the limits: send and receive rates must match (16 or 24 kHz); no clock-drift correction; "the canceller can turn the user's voice down along with the echo". NS and AGC stay off.
- **Link:** https://github.com/huggingface/speech-to-speech (`docs/echo-cancellation.md`)
- **Licence:** Apache-2.0.
- **Status:** latest commit `db453086` of 2026-12-01; active.
- **Verdict:** **adapt its alignment pattern.** Place the reference on the capture clock using playback times, and let AEC3 estimate only the acoustic remainder.

### Container test (synthetic)
**Script and results:** `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d2/aec_scripts/aec_test.py`, with results in `/tmp/claude-0/-home-user-affect/3443ee08-43ea-5e80-ad29-ac6991ffc234/scratchpad/d2/aec/results.jsonl`.

**Environment:** venv on Python 3.12; numpy 2.5.5, scipy 1.18.1, `pywebrtc-audio==0.2.0`, `livekit==1.3.0`.

**Signals:**
- **Far end ("agent"):** speech-like synthesis. A jittered-f0 glottal pulse train (≈210 Hz) through per-syllable 3-formant filters, with 25% unvoiced syllables, syllabic envelope, phrase pauses and pre-emphasis. −12 dBFS RMS when active; 20 s.
- **Echo:** far end delayed by D ms, convolved with a synthetic room response (RT60 0.25 s, dominant direct path, one-pole colouration), then scaled by the echo gain (−6 dB default). Optional `tanh` loudspeaker saturation.
- **Near end ("user"):** an independent talker (≈120 Hz, other seed) at −20 dBFS, active 4–7 s and 12–14 s (double-talk) and 17–19.5 s, with the agent silent in that last stretch. Mic noise −65 dBFS.

**Settings:**
- 16 kHz mono int16; `echo_cancellation=True`; NS, AGC and VAD off. The HPF is applied automatically with AEC (pywebrtc).
- pywebrtc fed in **20 ms chunks** (320 samples, as web/worklet_audio.js sends). 10, 20 ms and whole-file feeding gave identical ERLE.
- livekit fed in **10 ms frames** (`process_reverse_stream`, then `set_stream_delay_ms`, then `process_stream`).
- `stream_delay_ms` hint as listed.

**Metrics:**
- ERLE = echo energy / output energy over far-active samples after 3 s of convergence.
- In double-talk: a per-segment joint least-squares FIR fit (48 taps) of the output on the near talker and the echo, which yields:
  - "near retained" = near component in the output vs near at input;
  - "SDR" = near component vs everything else left (residual echo plus processing distortion);
  - "echo reduction" = linear echo component removed.
- **Calibration** (AEC on, far silent): near retained 0.0 / −0.4 dB, SDR 25–32 dB, so the metric floor is far below the effects reported.
- **Output delay:** both AECs output the near signal **128 samples (8.0 ms) late** at 16 kHz, measured with a noise burst; the HPF alone adds 0. Metrics are aligned for it.

**Single-talk (agent speaking, nobody else), ERLE dB, pywebrtc / livekit:**

| case | ERLE after 3 s | ERLE 0.5–3 s | real-time factor (container CPU) |
|---|---|---|---|
| delay 60 ms, hint 60 | 23.3 / 40.0 | 32.0 / 27.1 | 0.016 / 0.009 |
| delay 60 ms, hint 0 | 23.2 / 39.1 | 30.9 / 27.7 | 0.017 / 0.007 |
| delay 150 ms, hint 0 | 21.6 / 39.5 | 29.1 / 36.7 | 0.017 / 0.007 |
| delay 150 ms, hint 150 | 22.8 / 39.5 | 28.9 / 36.3 | 0.016 / 0.007 |
| delay 300 ms, hint 0 | 21.8 / 37.5 | 26.3 / 40.1 | 0.016 / 0.007 |
| delay 60, echo 0 dB, speaker saturation | 21.6 / 41.8 | 21.9 / 23.6 | 0.016 / 0.007 |
| **reference 40 ms *later* than the echo** | **6.3 / 5.4** | 5.8 / 5.5 | 0.016 / 0.009 |

**Double-talk, pywebrtc / livekit** (input SER = near over echo energy in the segment):

| case, segment | input SER dB | near retained dB | SDR near dB | linear echo removed dB |
|---|---|---|---|---|
| delay 60, hint 60; 4–7 s | 9.4 | −1.7 / −1.7 | 8.2 / 9.9 | 28.0 / 32.0 |
| same; 12–14 s | 5.6 | −2.5 / −5.2 | 5.6 / 3.1 | 14.3 / 31.9 |
| same; 17–19.5 s (agent silent) | 29.3 | −0.1 / −0.5 | 19.3 / 19.1 | — |
| delay 150, hint 0; 4–7 s | 9.4 | −2.6 / −3.1 | 5.6 / 5.1 | 23.7 / 30.1 |
| delay 150, hint 0; 12–14 s | 5.7 | −1.6 / −2.3 | 7.7 / 7.7 | 17.9 / 28.1 |
| saturation, delay 60; 4–7 s | 11.2 | −0.9 / −2.1 | 10.9 / 7.7 | 24.1 / 24.6 |
| **quiet user (−32 dBFS) under loud echo (0 dB)**; 4–7 s | −8.6 | −3.2 / −3.9 | 3.5 / 4.9 | 33.8 / 46.9 |
| same; 12–14 s | −12.4 | **−14.9 / −16.4** | −4.7 / −5.4 | 54.3 / 59.4 |
| same; 17–19.5 s (agent silent) | 11.3 | −0.7 / −0.6 | 12.0 / 16.8 | — |

ERLE over the far-only parts of the double-talk runs: 19–25 dB with pywebrtc, 33–40 dB with livekit.

**Reading:**
- **Quality:** livekit's AEC3 removes about 15–17 dB more echo in single-talk than pywebrtc's 2020-era extraction, at lower CPU (in-container; the Mac is unmeasured).
- **Delay:** neither needs a delay hint for 60–300 ms bulk delay. **Both collapse when the reference arrives after its echo**, so the alignment must err on the early side.
- **Double-talk:** with the user louder than the echo, the user's voice survives with 1–5 dB loss. With the user 9–12 dB under the echo, AEC3's suppressor removes much of the user's voice (−15 dB), so barge-in by a quiet user over a loud agent stays hard.
- **Caveat:** synthetic signals, linear room response plus mild saturation, no clock drift, no browser AEC in front. Real echo will differ.

### Adoption note 3: server AEC
**What changes in the repo:**
- **engine/boundary/server.py (`/audio` handler, line ~186) or the `voice` process input:** insert one AEC stage on the 16 kHz mic stream before every consumer: STT, voice features (engine/boundary/voice.py), the turn model. The reference comes from the speech hub.
- **engine/output/speech_out.py (`SpeechHub`):**
  - keep a ring buffer of the exact int16 PCM sent per reply, resampled 24 → 16 kHz;
  - from the page's `start` event it already knows `t_start` on the engine clock (`sent_at + lag_ms`), which is when the first sample reaches the speaker;
  - on `stop`/`end`, mark the reference silent from `t0 + played_s`.
- **Alignment (the HF pattern, on the engine clock):**
  - sample *k* of a reply plays at `t_start + k/24000`;
  - a mic frame arriving at `t_arr` was captured at about `t_arr − L_in`, where `L_in` (capture plus worklet plus websocket) is unknown but roughly constant;
  - build each 10 ms reference frame from the playback timeline at `t_arr − L_in_guess`, with `L_in_guess` deliberately **small (0–20 ms)**. The reference then leads the echo by the remaining input latency, a positive delay AEC3 estimates; the test handled up to 300 ms.
  - A reference that lags the echo destroys cancellation (ERLE ≈ 5 dB). Error on the early side.
  - Log AEC3's ERLE-like output energy ratio per reply.
- **Alternative alignment with no clock mapping:**
  - change web/app.js and web/speech.js so speech plays in the **same AudioContext** as capture;
  - feed the speech node into a second input of the capture worklet (web/worklet_audio.js), so it posts [mic, reference] pairs from the same render quantum;
  - the reference is then sample-locked to capture, which also covers clock drift.
  - This changes three web files and the `/audio` frame format, and the reference becomes "what the page played", not "what the engine sent". **Untested here.**
- **Dependencies:** add `livekit==1.3.0` (hash above) to pyproject.toml and uv.lock. Fallback: `pywebrtc-audio==0.2.0`.
- **Browser AEC:** keep it on (note 2). Then measure both ways on the Mac:
  - browser AEC on plus server AEC: two cancellers in series, whose interaction on double-talk is **unverified**;
  - browser AEC off (`echoCancellation: false`) with server AEC only.
  - Pick by false STT words and near-end retention.
- **Recorded features:** the replay store keeps only features, so AEC must run before feature extraction. State this in the data-rule docs.

**Steps:**
1. Add the dependency and an `engine/boundary/aec.py` wrapper: 10 ms framing, the 24 → 16 kHz reference resample, the playback-timeline buffer, reset on reply start.
2. Wire it into `/audio` ingress, behind a switch.
3. Run aec_test.py's metrics on recorded Mac sessions (reference plus raw mic) with browser AEC on and off.
4. Pick the configuration and record versions and settings in the lock file.

**Risks:**
- **Alignment error** (reference late), from websocket jitter or a wrong `L_in_guess`. This is the dominant failure mode in the test.
- **Clock drift** between the 24 kHz playback context and the 16 kHz capture context over long replies: same machine, unmeasured.
- **Double-talk suppression of a quiet user,** which matters for barge-in and backchannel detection: the turn model sees the user's voice reduced while the agent speaks.
- **Added latency:** about 8 ms.
- **Dependency footprint:** livekit's FFI library is ~9 MB, plus protobuf.
- **Old AEC3 in pywebrtc:** 2020 code.

**Effort (my estimate):**
- 1.5–2 days for the wrapper, wiring and alignment;
- 0.5–1 day to measure on the Mac;
- +1 day for the single-AudioContext alternative.

**Container results:** above. livekit 1.3.0 is the better AEC3 on these signals. Both tolerate an unknown 60–300 ms delay but not a late reference.

---

## Sources
- https://registry.npmjs.org/gaussian-splat-renderer-for-lam (metadata; tarballs 0.0.8, 0.0.9-alpha.1, 0.0.9-alpha.2: README, package.json, module.js, module.js.map)
- https://github.com/aigc3d/LAM_WebRender (shallow clone @ 12174e94: README.md, package.json, src/gaussianAvatar.ts, LICENSE)
- https://github.com/mkkellogg/GaussianSplats3D (shallow clone @ eb2fc459: README.md); https://registry.npmjs.org/@mkkellogg/gaussian-splats-3d
- https://github.com/HumanAIGC-Engineering/OpenAvatarChat (clone @ 8b7b3b45: ws_lam_client_handler.py, ws_lam_session_delegate.py, motion_data.py, avatar_handler_lam_audio2expression.py, config/chat_with_lam.yaml, docs/en/reference/handlers/client/lam-client.md, .gitmodules, LICENSE)
- https://github.com/HumanAIGC-Engineering/OpenAvatarChat-WebUI (clone @ 1b23c265: avatarRenderers/lam.ts, helpers/processor.ts, helpers/player.ts, docs/extending-avatar-renderer.md, package.json, LICENSE)
- https://github.com/sparkjsdev/spark (clone @ f94964a7: dist/types/SplatSkinning.d.ts, docs/docs/new-features-2.0.md, splat-mesh.md, system-design.md, LICENSE); https://registry.npmjs.org/@sparkjsdev/spark
- https://developer.chrome.com/release-notes/141
- https://www.mail-archive.com/blink-dev@chromium.org/msg14462.html (Intent to Ship: echoCancellationMode)
- https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation
- https://raw.githubusercontent.com/chromium/chromium/main/media/base/media_switches.cc ; …/media/media_options.gni ; …/media/base/audio_processing.h ; …/third_party/blink/renderer/modules/mediastream/media_stream_constraints_util_audio.cc ; …/third_party/blink/renderer/platform/mediastream/media_stream_audio_processor_options.cc ; …/third_party/blink/renderer/platform/runtime_enabled_features.json5 ; …/chrome/VERSION
- https://webrtchacks.com/chrome-neural-echo-cancellation/
- https://issues.chromium.org/issues/40226380 (search-result summary only: Chrome-wide AEC default since ~M106)
- https://github.com/webrtc/samples/issues/1243 (via B1 and search)
- https://github.com/WebKit/WebKit (clone @ ffbb3b9a: Source/WebCore/platform/mediastream/cocoa/CoreAudioCaptureUnit.cpp, CoreAudioCaptureSource.cpp, Source/WebKit/GPUProcess/webrtc/RemoteAudioMediaStreamTrackRendererInternalUnitManager.cpp, Source/WebKit/GPUProcess/media/RemoteAudioDestinationManager.cpp)
- https://github.com/kirin7002/app_personal_agent/pull/23 (search-result summary only; third-party Safari VPIO report)
- https://pypi.org/pypi/pywebrtc-audio/json ; https://github.com/strands-labs/pywebrtc-audio (clone @ 1bc860a2: README, bindings/webrtc_audio_bindings.cpp, vendor/webrtc_audio/MODIFICATIONS.md); https://github.com/ewan-xu/AEC3 (clone @ 1e1793fd)
- https://pypi.org/pypi/livekit/json ; installed livekit 1.3.0 `livekit/rtc/apm.py`; https://github.com/livekit/rust-sdks (clone: webrtc-sys/libwebrtc/.gclient, webrtc-sys/build/src/lib.rs)
- https://github.com/huggingface/speech-to-speech (clone @ db453086: docs/echo-cancellation.md, src/speech_to_speech/api/openai_realtime/echo_canceller.py, LICENSE)
