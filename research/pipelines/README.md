# Pipelines: what to adopt instead of building

A survey of released, maintained tooling for the project's plumbing. The core mechanism is out of scope.

## Adoption status (D181–D183, operator; updated 15:08Z)

The operator adopted these recommendations on 2026-12-01 (DECISIONS.md D181). The build session follows the adoption notes' file-level steps and verifies each on the Mac before the next.

| D181 step | Survey items | Status | Record |
|---|---|---|---|
| 1. The live audio chain | B1, B2, B4 ([adopt-live-audio-chain.md](adopt-live-audio-chain.md)) | **done** (closed by the operator; double-talk run skipped). Built: Chrome's AEC measured; engine AEC3 with her PCM as reference, paused with her (`engine/boundary/aec.py`); MaAI en_kyoto 2-channel live after AEC3; barge-in gate with pause/resume (`engine/boundary/bargein.py`, backchannel detector first, Kyutai word to confirm); silent phase: 0 false barge-ins | D181 step 1 |
| 2. The renderer pin | B6 ([adopt-renderer-aec.md](adopt-renderer-aec.md)) | **done:** hashes verified equal to the survey's; open fallback recorded, not installed | D181 step 2 |
| 3. The learned mouth | B5 ([adopt-audio-face.md](adopt-audio-face.md)) | **built** (`engine/output/lipsync.py`, `AFFECT_MOUTH=blend` default; patches for the voice and Ailurini sessions in research/build/patches/d181-learned-mouth/). Measured: adds lip channels, keeps jaw and closures, no smile or brow; ~0.4–0.5 s per sentence. **Pending:** a Ming reply through the patched path, and the operator's comparison on the rendered head | D181 step 3 |
| 4. The MaAI fine-tune job | A2 ([adopt-maai-timing.md](adopt-maai-timing.md)) | **not run, by decision** (D183): turn timing uses the published models as they are (vap en_kyoto, the backchannel detector). The package is kept | D183 |
| — | Memory | The whole live stack with Ming and D181's additions is **~11.7 GB of 12** (physical footprint, composed: the voice session's 11.46 GB + 0.09 AEC3/detector + 0.14 learned mouth). Anything added must be measured against the 0.3 GB margin | correction of 15:08Z |

## Final ranked recommendations (17:36Z, end of session)

Ranked by what they change for the project now: the face is the Mac's work (D177), her voice is Ming (V1), and the operator adopted the live-stack items (D181–D183). Each row gives the state the item ended the day in.

**Area B, live stack:**

| # | Recommendation | State | Evidence | Note |
|---|---|---|---|---|
| 1 | **Learned mouth, required by Ming:** callable-lipsync (Apache-2.0), mouth and jaw channels only, blended with the viseme track for Kokoro lines; index it by `SpeechOut.position(rid)` | built (`engine/output/lipsync.py`); patches waiting in the voice and Ailurini sessions | closes on 79 % of p/b/m (wav2arkit 14 %); opens during Ming's laughs and sighs; `lay_words` misplaces words by 104 ms | [adopt-audio-face.md](adopt-audio-face.md), [snippets/mouth_from_audio.py](snippets/mouth_from_audio.py) |
| 2 | **One echo canceller, not two:** Chrome's AEC if it suffices at conversation volume, else server AEC3 (livekit) with the page's AEC off; the reference continuous on the sample clock and paused with her | built and live (`engine/boundary/aec.py`) | 29–31 dB on synthetic echo; two stages cost the user ~6 dB more; a running reference over a pause cut the user by 30.8 dB | [adopt-live-audio-chain.md](adopt-live-audio-chain.md), [snippets/live_aec.py](snippets/live_aec.py) |
| 3 | **Barge-in gate:** backchannel detector (BSD-2) pauses her; a Kyutai word on the AEC output stops her; otherwise resume after 2 s | built and live (`engine/boundary/bargein.py`) | no false trigger on synthetic or silent-Mac runs; barge-in stopped ~0.7 s after onset (synthetic) | [snippets/barge_in_gate.py](snippets/barge_in_gate.py) |
| 4 | **Turn timing:** MaAI `vap_en_kyoto` (MIT) 2-channel after AEC3, as published (D183) | live | after AEC3, misreads of her voice fell from 9.5 % to 0.7–2.9 % of frames on the Mac | [adopt-maai-timing.md](adopt-maai-timing.md) (fine-tune not run, by decision) |
| 5 | **Voice path:** Ming in its own process (mlx-audio's mlx ≥ 0.32 vs moshi-mlx's mlx < 0.27), streamed by sentence | built by the voice session | stack ~11.7 GB of 12 (physical footprint, composed) | [adopt-voice-path.md](adopt-voice-path.md) (backend part superseded) |
| 6 | **Renderer:** keep LAM_WebRender at the pinned alpha.1 with its source map; fallback `@myned-ai/gsplat-flame-avatar-renderer` (MIT, same FLAME-mode hook) | pinned | hashes verified on the Mac | [adopt-renderer-aec.md](adopt-renderer-aec.md) |
| 7 | **Keep the own server;** Pipecat as the pattern source only | — | no framework covers the stack | [live-stack.md](live-stack.md) |

**Area A, training data** (serves the next engine; the data session built most of it in `training/data/`):

| # | Recommendation | State | Evidence | Note |
|---|---|---|---|---|
| 1 | **MediaPipe (live `.task`) on a face crop for Seamless,** one feature space for training, live input and avatar | built by the data session | whole frames fail on Seamless; the crop tracks 99.3–100 %; FAUValue's FUN and LPR are constant | [adopt-mediapipe-seamless.md](adopt-mediapipe-seamless.md) |
| 2 | **One restartable shard job,** timeouts and retries on every download, Parquet + zstd | built by the data session | prototype 1.8× real time per CPU process, ~18 MB per participant-hour | [adopt-extraction-job.md](adopt-extraction-job.md) |
| 3 | **Lip-sync QC with SyncNet** (MIT) per file | recommended | recovered a planted 200 ms shift exactly | checks.md |
| 4 | **Never mix Seamless movement v1 and v4;** v4 re-extracts every feature | recommended | all v4 fields differ from v1 on the file checked | checks.md |
| 5 | **Non-NC dyadic audio** (Open Yap 1K, otoSpeech) and MIT MaAI weights, if timing is ever fine-tuned | held (D183) | `vap_en_kyoto` AUC 0.85 on an Open Yap conversation | [snippets/seamless_to_maai.py](snippets/seamless_to_maai.py) |


Files:

- [training-data.md](training-data.md): training-data pipelines for dyadic face-to-face interaction (area A). Covers Seamless tooling, dyadic generation pipelines, full-duplex training, audio and face extraction at scale, and sharded storage and jobs.
- [live-stack.md](live-stack.md): real-time conversational avatar pipelines that run locally (area B). Covers open stacks, echo cancellation and barge-in, streaming TTS, audio → face, browser Gaussian renderers, and Apple Silicon runtimes.
- [checks.md](checks.md): every tool actually run in this session's container, with set-up and results.
- [adopt-maai-timing.md](adopt-maai-timing.md): adoption note, MaAI `train/` for the timing model on Seamless.
- [adopt-mediapipe-seamless.md](adopt-mediapipe-seamless.md): adoption note, re-extracting Seamless faces with MediaPipe into the live channel space.
- [adopt-renderer-aec.md](adopt-renderer-aec.md): adoption notes, LAM_WebRender pinning, browser echo cancellation, server-side AEC3.
- [adopt-live-audio-chain.md](adopt-live-audio-chain.md): adoption note joining B1, B2 and B4: AEC3 → Kyutai words as the barge-in gate → MaAI, with the files to change.
- [adopt-voice-path.md](adopt-voice-path.md): adoption note for B3, Kokoro through mlx-audio with per-sentence output.
- [adopt-audio-face.md](adopt-audio-face.md): adoption note for B5, a learned audio → ARKit mouth blended with the viseme track in `integration/ailurini/serve.py`.
- [adopt-extraction-job.md](adopt-extraction-job.md): adoption note for A4–A6, one restartable cloud job for Seamless words, VAD, pitch and face into Parquet shards, prototyped on two files.
- [releases.md](releases.md): release watch, current versions of every adopted tool and new releases since 2026-10-01.
- [voice-expressive-tts.md](voice-expressive-tts.md): for the voice session. Expressive local TTS with non-verbal tags, quality evidence, Mac paths, aligners for timings, WORLD conflicts, evaluation tools.

Rules used throughout:
- Facts come from primary sources (README, LICENSE, paper, model card, PyPI/npm, the repository's latest commit). Anything unconfirmed is marked **(unverified)**.
- Speed numbers are each source's own, rarely on an M1 Pro.
- "Adopt" means use as released. "Adapt" means use with changes or as a reference. "Skip" means no.

## Project context these recommendations sit in

- **V1 / V2 (voice session, 13:02Z):** her voice is Ming-3.0-tts-0.5B (mlx-audio, 8-bit, af_bella clone), with Kokoro as the fallback. The live path streams by sentence, passes Claude's tags through unchanged, and never lets a sigh or breath tag open a line. The measurement harness moved to research/voice/harness/. This makes B5 (an audio-driven mouth) a requirement, not an option, and settles B3's backend. (DECISIONS.md, read 09:43Z)

- **D177:** the engine as built is stopped, and the Mac's work is the face.
  - Area A's recommendations therefore serve the next engine (the mechanism search's design), not the stopped one.
  - In area B, items B5 (audio → face) and B6 (renderer) bear on the current face work. The audio chain (B1–B4) applies when the live loop resumes.
- **D173/D174:** her avatar is trained with FATE on a rented GPU, tracked with INSTA's MICA + metrical-tracker. training/face_fate/ already holds that package, so this survey does not revisit it.
- **D180 (12:10Z):** her face starts over from a new 54 s reference video. The FATE package for RunPod is rebuilt and self-contained, and the old face is obsolete. The new avatar renders in the page's FLAME mode: ARKit RenderFrames mapped to FLAME by `tools/face/arkit_to_flame.py`, in a patched copy of the LAM renderer.
  - For B5, keep the learned mouth in ARKit (adopt-audio-face.md).
  - For B6, the fallback renderer must support that FLAME drive too. The open `@myned-ai/gsplat-flame-avatar-renderer` (1.4.0) has the same FLAME-mode structure: `Viewer.useFlame`, `loadFlameModel`, a per-frame `flameParams` replay (rotation, expr, neck_pose, jaw_pose, eyes_pose) and `updateFlameBones()`, read from its `index.d.ts` and bundle (12:10Z). `web/face_lam.js` overrides exactly that method with the engine's frame, so its FLAME-mode patch should carry over. Not run.
- **D178:** the live turn-taking model is MaAI (runtime/timing). The voice session is benchmarking a "breeze" candidate. Breeze TTS 2's weights are research/non-commercial per voice-expressive-tts.md.

- **Mac disk (D179 addendum, 11:16Z):** the build session's tools stop at a 26 GB free-disk floor, and the Mac is at it; the voice session's candidate weights take ~15 GB. Disk cost of what this survey recommends adding to the Mac:
  - callable-lipsync `tiny`: 17.7 MB, so prefer it over wav2arkit_cpu (0.4 GB) on this ground too;
  - the Kyutai `-candle` checkpoint, only if the end-of-turn head is wanted: about 2.4 GB, as a second copy beside the pinned `-mlx`;
  - `livekit` (AEC3), `pipecat-ai/backchannel-detector` (3.9 MB fp32 ONNX) and MaAI: small.

## Release watch (09:59Z; full table in releases.md)

These change a verdict:
- **B5:** callable-lipsync (2026-11-28, Apache-2.0) is now the first learned mouth to try, tested here (checks.md).
- **B3:** mlx-audio and moshi-mlx cannot share an environment. mlx-audio 0.4.2 (2026-03-30) is the last that accepts mlx 0.26, and its Kokoro parity is unchecked.
- **B4/B2:** `pipecat-ai/backchannel-detector`.
  - 734k parameters; ONNX weights under BSD-2, released 2026-10-28.
  - Input: 40 ms chunks of the AEC'd mic plus the bot's state. Output: backchannel vs floor-take, VAD and VAP.
  - Trained on data that is not non-commercial (Open Yap 1K, otoSpeech).
  - It is a permissively licensed candidate for the `bc_det` role, where MaAI's English weights are NC-ND. Its code repository was not reachable (unverified).
  - **Tested here (checks.md):** without AEC it took the agent's echo for a floor-take (0.91). After AEC3 it caught the barge-in about 440 ms after speech began, before Kyutai's first word. But its false floor-take peaked at 0.72, just over its 0.7 threshold, and it leaned to floor on a "mm-hmm". Use it as a fast first signal confirmed by Kyutai words, not alone.
- **B6:** an open-source fallback renderer exists (above). This corrects "the source map is the only source" in adopt-renderer-aec.md: that holds for the LAM renderer's own package only.
- **A2:** two dyadic audio corpora without NC terms, for the timing model:
  - Open Yap 1K: 1,000 h of dual-channel audio; its DUA allows training and commercial models.
  - otoSpeech-full-duplex-280h: CC BY 4.0.
  - **Tested here (checks.md):** one 23-minute Open Yap sample conversation, with this session's simplified shift/hold protocol. MaAI's MIT `vap_en_kyoto` scored AUC 0.85, against 0.91 for the NC-ND `vap_en`. The sample works as a public non-NC evaluation set for the timing model, and the MIT weights as a fine-tuning start.

Watch, no verdict change:
- Silero VAD 6.3 has new weights.
- MaAI deprecated its `vap_mc` / `vap_mono` modes.
- mlx main dropped its macOS 14 build.
- parakeet-mlx 0.8.0 changed its mel features.

No change: Seamless (no update since 2025-12-13), Kyutai STT, LAM / LAM_Audio2Expression / LAM_WebRender, Spark, Ming-3.0-tts, MediaPipe (the hosted `.task` still matches the pin), UniLS, REACT, Py-Feat. No Smart Turn v4, no new learned echo canceller, no LAM successor.

## Version log

- **v57 (2026-12-01, 17:36Z):** final ranked recommendations, by the operator's stop decision. The morning's ranking was replaced by the end-of-day state of each item.
- **v56 (2026-12-01, 17:29Z):** final pass: open items rewritten to what is settled and what remains at the end of this session.
- **v55 (2026-12-01, 15:41Z):** D184 path move checked (research/data-prep/); one stale line about research/data/seamless corrected.
- **v54 (2026-12-01, 15:08Z):** adoption status rewritten.
  - Step 1 done (closed by the operator).
  - Step 3 built, with patches pending in the other sessions.
  - Step 4 not run by decision (D183: published turn models as they are).
  - Memory ~11.7 GB of 12.
- **v53 (2026-12-01, 15:05Z):** D182 recorded: step 4 (MaAI job) held until the mechanism is chosen; the old Seamless features removed for disk.
- **v52 (2026-12-01, 15:02Z):** memory re-measured as physical footprint (engine 4.66 GB). Flagged: the composed 8.4 GB omits the Ming worker. With Ming the stack was 11.46 GB, so ~11.5 GB with D181.
- **v51 (2026-12-01, 14:59Z):** second release sweep (releases.md): no change. Every adopted tool is at the version tested or pinned today.
- **v50 (2026-12-01, 14:56Z):** the memory correction was accepted by the build session; the figure is to be re-measured with the physical footprint.
- **v49 (2026-12-01, 14:50Z):** D181 step 1: MaAI live. The memory figure was flagged: `ps` RSS misses MLX GPU buffers (D111), so use the physical footprint.
- **v48 (2026-12-01, 14:47Z):** D181 step 1: the live chain runs on the Mac with the gate. The AEC reference pauses with her. The silent phase shows no false barge-in; the operator's phases remain.
- **v47 (2026-12-01, 14:44Z):** wiring notes for the gate's pause: the mouth follows `SpeechOut.position(rid)`; `LiveAEC.pause`/`resume` are driven per pending reply from `SpeechOut`'s global holds.
- **v46 (2026-12-01, 14:38Z):** the gate's pause tested against AEC3. A reference running on over the pause cuts the user's first 0.5 s by 30.8 dB. `LiveAEC` gains pause/resume, unit-checked.
- **v45 (2026-12-01, 14:26Z):** D181 step 1: the detector measured on the Mac's live chain (no false floor-takes at 13 % volume).
- **v44 (2026-12-01, 14:20Z):** a tested barge-in gate reference (snippets/barge_in_gate.py): no false triggers on the synthetic dialogue, "mm-hmm" ignored, barge-in stopped at Kyutai's first word. MaAI-after-AEC3 Mac result recorded.
- **v43 (2026-12-01, 14:06Z):** D181 step 1: server AEC3 measured on the Mac (14.6 dB median at 13 % volume, floor-limited; Chrome's AEC alone did better at this volume). Status table updated.
- **v42 (2026-12-01, 14:03Z):** two AEC3 stages in series tested. No echo gain, a 6 dB barge-in loss, and Kyutai mishears the first words. Use Chrome's AEC or the server's, not both.
- **v41 (2026-12-01, 13:58Z):** D181 step 1's first Mac result recorded: Chrome's AEC already removes the echo at 13 % volume.
- **v40 (2026-12-01, 13:54Z):** for D181 step 1, a tested `LiveAEC` reference (snippets/live_aec.py): 29–31 dB under jitter and start errors. The trap found: the reference must stay continuous on the sample clock.
- **v39 (2026-12-01, 13:50Z):** for D181 step 4, a tested Seamless → MaAI adapter (snippets/seamless_to_maai.py). MaAI's own loader read its output, and the VAD matched MaAI's subset function in 18 of 18 windows.
- **v38 (2026-12-01, 13:47Z):** for D181 step 3, a tested reference for the learned mouth (snippets/mouth_from_audio.py), shaped like `visemes.track`.
- **v37 (2026-12-01, 13:44Z):** adoption status table added: the operator adopted the recommendations (D181); step 2 is done, step 1 has started.
- **v36 (2026-12-01, 13:21Z):** the live Ming path's proportional word layout measured against Kokoro's own timings: mean 104 ms off, 25 % within a frame. The mouth for Ming lines should come from the audio (B5).
- **v35 (2026-12-01, 13:02Z):** V1 recorded: Ming-3.0 chosen.
  - B5 is now required, since Ming gives no phoneme timings.
  - B3 is settled; Ming runs in its own process because of the mlx version split.
  - adopt-voice-path.md and adopt-audio-face.md updated.
- **v34 (2026-12-01, 12:47Z):** replies to the voice session's report (research/voice/report.md). A learned mouth was tested on Ming's laughs and sighs: it opens during them, so a tag-driven voice needs B5.
- **v33 (2026-12-01, 12:31Z):** Q59 (disk below floor): noted `uv cache prune/clean` and `hf cache prune/rm`, the tools' own cache managers, checked here.
- **v32 (2026-12-01, 12:10Z):** B6 fallback renderer read for FLAME mode. It has the same `updateFlameBones` hook that the page's patch overrides.
- **v31 (2026-12-01, 12:10Z):** D180 noted (new reference video, FATE in the page's FLAME mode). B5 keeps the mouth in ARKit: callable's FLAME 2023 Open output vs FATE's FLAME 2020 is unverified. B6's fallback must also take the FLAME drive.
- **v30 (2026-12-01, 11:16Z):** D179's first Mac lag result added (not yet parity). The Mac disk floor noted, with the disk cost of each recommended addition.
- **v29 (2026-12-01, 10:40Z):** A4 updated for D179 (Q51's lag tool on the Mac). Its numbers and the data session's PyTorch lags form the M8 parity check. The tool's WAV reader was checked: it handles Seamless's float32 WAVs.
- **v28 (2026-12-01, 10:25Z):** A2 checked on non-NC data: the Open Yap sample conversation, MIT vs NC-ND MaAI weights (AUC 0.85 vs 0.91, simplified protocol).
- **v27 (2026-12-01, 10:08Z):** B6 fallback's API read. It has an official head-pose hook (`getNeckPose`); its gaze hook must stay unset; it needs `three` pinned. Switching is about a day (adopt-renderer-aec.md).
- **v26 (2026-12-01, 10:01Z):** callable-lipsync's JavaScript build matches its Python build (max difference 4.3e-6) at 3.9× real time in WebAssembly, so B5 can also run in the page (adopt-audio-face.md).
- **v25 (2026-12-01, 10:00Z):** the BSD backchannel detector tested on the synthetic dialogue: fast after AEC, but near-threshold false floor-takes. It becomes a first signal for B4, confirmed by Kyutai words.
- **v24 (2026-12-01, 09:59Z):** release watch (releases.md). Changed:
  - B5: callable-lipsync first, tested.
  - B3: mlx dependency conflict.
  - B6: open fallback renderer.
  - B4/B2: a BSD backchannel detector.
  - A2: non-NC corpora.
- **v23 (2026-12-01, 09:56Z):** A1 and A4–A6 marked implemented by the data session (training/data/). Their adoption notes now point there.
- **v22 (2026-12-01, 09:56Z):** replies to the data session's open items (research/data-prep/README.md): SyncNet lip-sync check run, Kyutai's stated batch throughput, the `is_occluded` correction.
- **v21 (2026-12-01, 09:51Z):** an "In one minute" summary table at the top. No change in ranking.
- **v20 (2026-12-01, 09:51Z):** new adopt-extraction-job.md (A4–A6) with a two-file prototype run. Every top pick in both areas now has an adoption note.
- **v19 (2026-12-01, 09:47Z):** A4 corrected: Q51 is moot (research/questions.md), so the Kyutai cloud pass is justified by the timing model's inputs only.
- **v18 (2026-12-01, 09:46Z):** new adopt-audio-face.md (B5). Every top pick in area B now has an adoption note.
- **v17 (2026-12-01, 09:46Z):** new adopt-voice-path.md (B3). Found: `Speech.speak` returns only after the whole reply is rendered, so per-sentence yielding is the main latency step, independent of the backend.
- **v16 (2026-12-01, 09:45Z):** B5 checked against the project's own viseme code. They complement each other (different channels, closures vs lip shapes; wav2arkit leads the sound by ~67 ms). B5 stays "adapt", now as a blend.
- **v15 (2026-12-01, 09:43Z):** project context from D173–D178 added at the top: the engine is stopped and the face is the Mac's work. A6 gains the timeout-and-retry requirement after the M6 hang.
- **v14 (2026-12-01, 09:43Z):** voice tests (checks.md):
  - Ming-3.0-tts tags render as measurable events, but voice cloning failed often on CPU.
  - Recommended aligner changed from Qwen3-ForcedAligner to MFA, or to wav2vec2 with a −58 ms offset, for mouth timing.
- **v13 (2026-12-01, 09:40Z):** new adopt-live-audio-chain.md, which joins B1, B2 and B4 into one chain with file-level changes. Found: the pinned Kyutai `-mlx` checkpoint lacks the end-of-turn heads (they are in `-candle`).
- **v12 (2026-12-01, 09:36Z):** B3 parity checked: mlx-audio's Kokoro gives the same word timings as `kokoro` pip. No change in ranking.
- **v11 (2026-12-01, 09:30Z):** data-session findings from five Seamless files (checks.md):
  - `AU_MAP`'s FUN and LPR map to FAU columns that are constant in the release.
  - Six FAU channels agree with MediaPipe across people; five do not.
  - The occlusion flag from hand keypoints works on one file.
  - A1 gains weight: re-extraction is the only source for the dead channels.
- **v10 (2026-12-01, 09:22Z):** data-session note on what `gaze_encodings` measure (checks.md). No change in ranking.
- **v9 (2026-12-01, 09:19Z):** B4 now names a tested gate. Kyutai STT words on the AEC3 output caught the full barge-in where MaAI's `vad` and Silero did not; without AEC, Kyutai transcribed the agent's own speech (checks.md).
- **v8 (2026-12-01, 09:15Z):** new voice-expressive-tts.md for the voice session (non-verbal tags and quality first, speed not a filter). The "Notes for the other sessions" voice entry is rewritten from it.
- **v7 (2026-12-01, 09:14Z):**
  - **B1 rewritten** with the renderer/AEC note (adopt-renderer-aec.md) and a composite check:
    - Chromium source says Chrome-wide AEC on macOS cancels WebAudio playback, which supersedes the older bug reports.
    - livekit AEC3 restored MaAI's `vad` to clean-mic levels on a reverberant echo.
    - Barge-in under double-talk is now the identified weak spot (B4).
  - **B6 confirmed:** keep the pinned renderer. The Spark fallback is downgraded (no blendshapes).
  - **A1 tempered** by five more Seamless files: the crop is always required, and the data gain depends on how often `is_valid` is low.
- **v6 (2026-12-01, 09:08Z):** A1 checked on a real Seamless video, with a new adoption note (adopt-mediapipe-seamless.md).
  - A keypoint crop is required.
  - Re-extraction may triple the usable frames.
  - `alignment_head_rotation` units and signs confirmed.
  - A1 stays first, now with evidence.
- **v5 (2026-12-01, 09:03Z):** A2 deepened. New adoption note adopt-maai-timing.md; MaAI's trainer runs end to end on CPU in the container, after six fixes listed under A2. No change in ranking.
- **v4 (2026-12-01, 08:56Z):**
  - **A3 rewritten.** The engine already fetches Seamless per feature (v1). The open question is `movement_v4`, which re-extracts every feature (checks.md), not an added mask.
  - Ailurini's `design/avatar.md` is not readable from this session (no Ailurini repository is attached), so the live-stack notes rely on `integration/ailurini/` only.
- **v3 (2026-12-01, 08:55Z):** more container checks (checks.md):
  - MediaPipe 1.2.3 in Python (A1): same model file as the live page, 12.5 ms per frame per CPU process, head pose tracks; it needs EGL libraries on headless Linux.
  - SwiftF0 (A5): 114× real time on one thread, F0 close to pyworld's.
  - Silero VAD (A5): fires on the agent's echo, like MaAI; the project's pinned pyworld 0.3.5 needs `setuptools` to import.
  - No change in ranking.
- **v2 (2026-12-01, 08:52Z):** three container checks (checks.md) changed area B:
  - **B2 is narrowed.** In the check, MaAI's 2-channel `vad` read the agent's leaked voice as user speech (0.83 vs 0.0002 on a clean mic), so the TTS channel does not replace echo cancellation. AEC (B1) must come before MaAI.
  - **MaAI's own `maai.bleed` canceller is noted:** about 30 dB on pure delays, but only 2–8 dB once the echo path is reverberant and 40 ms or more.
  - **B5 is upgraded:** `wav2arkit_cpu` ran at ~25× real time on CPU on Kokoro sentences, and the mouth moves inside word spans.
- **v1 (2026-12-01, 08:46Z):** first pass of both areas. One container check (Kokoro word timestamps).

## Top recommendations, area A (training data), ranked

1. **Re-extract Seamless faces with MediaPipe FaceLandmarker, the same `.task` file the browser runs.** *Adopt.*
   - **Why:** Meta's extractors behind FAUValue and the head and gaze encodings are internal and unreleased. As things stand, the engine learns from one extractor (Meta's) and lives on another (MediaPipe). This step puts training data, live input and the avatar's own ARKit-52 output in one space.
   - **Adoption note: [adopt-mediapipe-seamless.md](adopt-mediapipe-seamless.md).**
   - **Checked on a real Seamless video (checks.md, one file, one person):**
     - Seamless videos are full-body portrait 1080×1920, and on full frames MediaPipe found **no** face. A crop from Seamless's own face keypoints gives 99.3 % detection at 3× real time per CPU process.
     - The output goes through `face_map.p0` unchanged.
     - In the first file, MediaPipe tracked 65 % of the frames that Seamless's `is_valid` rejects, and 10 of 11 sampled rejected frames show a clear face. It needs its own occlusion flag: a hand over the mouth still yields a "face".
     - **Five more files:** the crop works on all of them (99.5–100 %, whole frame 0/10 each). `is_valid` is 96–99 % in four of six files, and 34 % and 7 % in two. Re-extraction recovers data mainly in such low-validity files, so the overall gain is unknown.
     - `alignment_head_rotation` is [pitch, yaw, roll] in radians, with the project's signs (r 0.90–0.99).
     - FAUValue agrees with the blendshapes on brows, eyes, smile and jaw (r 0.62–0.89), but not on cheek raise, pucker or corner depressor (r ≈ 0).
   - **Checked here, earlier:**
     - `mediapipe` 1.2.3 runs the same `face_landmarker.task` the project pins (identical SHA-256).
     - Speed: 12.5 ms per frame per CPU process.
     - Head roll from its 4×4 matrix tracks the applied roll (r = 0.999).
     - A headless Linux job needs the EGL libraries.
     - Its 52 categories include `_neutral` and lack `tongueOut`. `engine/boundary/face_map.py` already maps that, and the job should import it.
   - **What changes:**
     - `engine/dyads/reduce.py` gains an ARKit-52 + head-pose + eyeLook stream alongside, or instead of, the 17 mapped FAUValue columns.
     - The cloud job must download video, not only the feature `.npy` files. The full set is ~27 TB; a subset is the realistic start.
     - The work is a CPU-heavy pass: MediaPipe has no batch API and its Python GPU path is Ubuntu-only.
     - GLARE's `visual_reaction_annotation` is a worked example on Seamless (it has no licence file, so use it as a reference).
     - The operator's own recordings go through the same script on the Mac.
   - **Alternative if video is too costly:** learn a FAUValue → ARKit map on a subset processed both ways.
2. **Train the timing model with MaAI's `train/` folder (MIT, last commit 2026-11-28), through a Seamless → MaAI CSV adapter.** *Adopt.*
   - **Why:** it is the only maintained public VAP trainer, and its input (16 kHz per-speaker channels, VAD segments, 20 s windows) is what Seamless already ships.
   - **What changes:**
     - research/build/timing-model.md moves from measuring released weights to fine-tuning.
     - training/ gains a timing job.
     - Start from the MIT `*_kyoto` weights. `vap_en` is CC BY-NC-ND and was partly trained on Seamless, so it is neither shareable when fine-tuned nor clean against Seamless test data.
   - **Not released, so it is project work:** the Mimi-encoder branch, and the backchannel and nod heads. MaAI's inference-side model files serve as the architecture reference.
   - **Adoption note: [adopt-maai-timing.md](adopt-maai-timing.md).** It holds the field-by-field Seamless → MaAI CSV spec, the steps, the risks and an effort estimate.
   - **Checked in the container:** the full pipeline ran on CPU (train → evaluate → export → stream in `maai` 0.2.28 with `local_model=`). The MIT `vap_en_kyoto` weights load into the trainer with 0 missing keys.
   - **Fixes the trainer needs:**
     - `pandas` is missing from its requirements.
     - `evaluation.py` ignores the frame rate, so it fails at 10 Hz (a one-line fix).
     - A val or test split smaller than one batch aborts the run.
     - Checkpoints must be exported to a plain state dict, because torch ≥ 2.6 refuses the Lightning file.
     - It has no option to start from existing weights.
     - Trainer and runtime need separate environments (torch 2.3 vs ≥ 2.6).
   - **Seamless facts that shape the adapter:**
     - The two participants of an interaction pair on `V…_S…_I…`.
     - 20,533 file ids end in a letter (e.g. `P0844A`) and are dropped by the dataset's own regex.
     - The WAV headers read were float32 mono 48 kHz, not the 16-bit the README says.
   - **Licences and leakage:**
     - Per MaAI's README, `vap_mc` en did not use Seamless, but `vap_en`, the 1-channel `en` models and `vad_en` did. This corrects timing-model.md's finding 3.
     - Every non-`kyoto` VAP/VAD/bc_det weight except `bc_det_en` now carries an NC tag on HF.
   - **Effort (the agent's estimate, unverified):**
     - About 4–5 working days for the 2-channel CPC track.
     - About 3–8 GPU-hours per 200 dyad-hours.
     - About 1.4 GB of download per dyad-hour.
3. **Choose between Seamless `movement/` (v1) and `movement_v4/`, and never mix them.** *Decision for the data-preparation session.*
   - **What the project already does:** `engine/dyads/loader.py` fetches per feature from `movement/` (v1). A1's "fetch per feature" advice is already in the repository.
   - **What is new (container check, one file):** `movement_v4/` re-extracts every movement feature. FAUValue, `is_valid`, `alignment_head_rotation`, `gaze_encodings` and `head_encodings` all differ from v1, and valid frames drop from 34 % to 25 %. v4 adds `is_occluded`. Its rollout is gradual (dataset README).
   - **What changes:** moving to v4 means recomputing the project's ceilings and calibrations, and recording the version in the manifest.
   - **Other details for `training/prepare_manifest.py` and the job:**
     - Filter on `has_imitator_movement==1`. Only 33% of file ids have movement features.
     - Apply `is_valid`, plus `is_occluded` if v4 is chosen. `reduce.py`'s `valid10` reads `is_valid` only, since v1 has no occlusion mask.
   - **Known bug:** the package's own WebDataset dataloader example passes an argument its download function does not take. This was read from the code, not run.
4. **Word timings: Seamless's WhisperX transcripts as released, plus Kyutai STT run on the cloud over the same audio.** *Adopt.*
   - **Why:** the Kyutai pass records when words arrive in the live stack, which the timing model's training inputs should match. Update (10:40Z): D177 answered Q51 (a) and D179 built `tools/kyutai_seamless_lag.py`, which runs the live MLX recogniser on the Mac in gaps. The data session's `training/data/stt.py` runs the same model in PyTorch on the cloud and already reports emission after the released word end at p10/p50/p90 = 0.46/0.57/0.75 s (10 files; research/data-prep/README.md). The two measurements together are the MLX-vs-PyTorch parity check the data spec lists as mismatch M8: compare them on the same files. First Mac result (D179 addendum, 11:16Z): one file, 189/193 words matched, median lag 0.64 s, against the PyTorch p50 of 0.57 s on 10 *other* files. That is not yet parity: run both on the same files.
   - **Own recordings:** Parakeet-TDT-0.6b (CC BY 4.0, native word timestamps) or WhisperX.
5. **Prosody and VAD for own recordings: Silero VAD (MIT) and SwiftF0 (MIT, ONNX), next to pyworld.** *Adopt.*
   - SwiftF0 can run identically offline and live on the M1.
   - The agent's own VAD comes from Kokoro's timings.
   - **Warning:** openSMILE's licence is audEERING's non-commercial research licence, despite PyPI saying MIT. Use it for analysis only.
6. **Job and storage pattern: a plain idempotent shard script, with Parquet + zstd feature shards.** *Adopt.*
   - The script writes a temporary file, renames it on completion, and skips finished shards using `done.json`. This makes it restartable on any rented GPU. SkyPilot or Modal around it is optional.
   - **What changes:** the cloud job's output format. The Mac-side per-file `.npz` under research/data/seamless was removed in D182 (15:41Z update): the stopped engine was its only reader.
   - **Prototyped (checks.md):** two Seamless files through the adopted pieces (requests + Retry, PyAV, MediaPipe, `face_map`, SwiftF0, pyarrow).
     - Speed: 1.8× real time per CPU process.
     - Output: ~18 MB of Parquet per participant-hour; read-back in 0.06 s.
     - A rerun skipped the finished shard.
   - **Adoption note: [adopt-extraction-job.md](adopt-extraction-job.md).**
   - **Skip:** Ray, NeMo Curator, datatrove, MDS, LitData and Lance. They are more than one operator on one machine needs.
   - **Downloads need timeouts and retries.** D174 records the M6 extraction hanging for hours on a dropped connection, because `urllib.request.urlretrieve` has no timeout; a 120 s socket timeout was added afterwards.
     - Use a client with explicit timeouts and retry with backoff, e.g. `requests` with `urllib3.util.Retry`, or `huggingface_hub`'s downloader for the HF shards.
     - Write to a temporary name and rename, so a killed shard restarts cleanly.
7. **Evaluation and reference pipelines.** *Adapt.*
   - **REACT 2025/2026 metric code (MIT)** for appropriateness, diversity and synchrony of listener behaviour.
   - **UniLS** (Seamless-trained dual-audio → FLAME; its loader `sitalk_data.py` is the best template for paired Seamless windows) as a reference.
   - **UniLS-Talk** FLAME tracks (657.5 h paired Seamless) only if a FLAME-space target appears.

**Licence boundary for the operator:** everything Seamless-derived is CC BY-NC or carries no licence. Py-Feat v2, UniGaze, FLAME (except FLAME 2023 Open) and LAM weights are non-commercial. MediaPipe is the only clean face extractor.

**Principle check:** Py-Feat's emotion and valence/arousal heads, and Seamless's `emotion_*` fields (the A13 denylist), must stay out. Principle 1 forbids emotion classifiers. If Py-Feat is used at all, take only its AU and pose outputs.

## Top recommendations, area B (live stack), ranked

1. **Measure the echo that reaches the server through Chrome on the Mac. If it leaks, add WebRTC AEC3 from `livekit` 1.3.0 at `/audio` ingress, fed with the exact Kokoro PCM and with the reference never late.** *Adopt.*
   - **Adoption note: [adopt-renderer-aec.md](adopt-renderer-aec.md)**, notes 2 and 3.
   - **Why AEC is needed (container checks, synthetic echo):**
     - Neither MaAI's 2-channel `vad` nor Silero rejects the agent's own voice.
     - AEC3 removed 29–31 dB of a reverberant 40 ms echo, and after it MaAI's `vad` on agent-only speech fell from 0.83 to 0.002, the clean-mic level.
     - `maai.bleed` managed only 2–8 dB on that path.
   - **Chrome may already do it (Chromium source):**
     - In Chromium main (161), plain `echoCancellation: true` on macOS uses Chrome-wide echo cancellation, which cancels all Chrome playback to that output device, WebAudio included. That would cover web/speech.js.
     - `"remote-only"` covers WebRTC peers only, so it is wrong for this page.
     - `"all"` (Chrome 141+) uses system loopback on macOS 14.2+ and delays the mic by ~170 ms.
     - That the operator's stable Chrome matches main is unverified. This supersedes the older user reports (Chromium bug 687574) cited in live-stack.md.
     - **Safari:** by WebKit source, Safari probably does not cancel WebAudio output (inferred, not tested).
   - **Server AEC choice (synthetic test in the note):**
     - `livekit` 1.3.0 removed 37–42 dB, `pywebrtc-audio` 0.2.0 (a 2020 extraction) 22–23 dB.
     - Neither needs a delay hint for 60–300 ms.
     - Both collapse (~5–6 dB) if the reference arrives 40 ms after its echo.
     - Both add 8 ms.
   - **What changes:**
     - The page reports playback timestamps (`t_start` / `lag_ms` already exist).
     - The server aligns the speech PCM from the speech output on that timeline, slightly early, and passes the mic through the APM before Kyutai, MaAI and the VAD.
     - Hugging Face speech-to-speech's `echo_canceller.py` is a worked example.
   - **Effort (note's estimate):** 2–3 days, including the Mac measurement.
   - **Known limit:** during double-talk AEC3 attenuates the user's voice by about 14–16 dB (both checks). See item 4.
2. **Run MaAI live with two channels, after AEC: the cleaned mic, and the TTS signal as the second channel.** *Adopt (research licence).*
   - **Condition (container checks):**
     - MaAI does not reject echo on its own. After AEC3, its `vad` and `vap` returned to clean-mic values on agent-only speech.
     - Its built-in `maai.bleed` canceller handles clean delays (~30 dB) but not a reverberant 40 ms+ path (2–8 dB), so it is not the AEC.
   - **Models:**
     - `vap` for hold or shift;
     - `vad` for who is talking (on AEC output; see the condition above);
     - `bc_det` so the user's "mm-hm" does not count as barge-in;
     - `bc` and `nod` for listener behaviour.
   - **What changes:** the timing model's input becomes stereo, with the agent's own voice as channel 2.
   - **Licences:** English VAP/VAD weights are CC BY-NC-ND. `bc_det_en` states no licence.
3. **Keep Kokoro-82M, synthesised sentence by sentence through mlx-audio's `KokoroPipeline` (MIT, active), reading word timings from its tokens.** *Adopt.*
   - **Verified here (checks.md):** `kokoro` 0.9.4 yields per-word `start_ts`/`end_ts`.
   - **Parity verified (checks.md):** mlx-audio 0.6.9's `KokoroPipeline` returns identical word timings and segment lengths on the same text. It needs `misaki[en]` installed separately (not a dependency of mlx-audio). Its speed on Apple Silicon is still to be measured.
   - **What changes in `engine/output/tts.py`:**
     - `Speech.speak` already synthesises sentence by sentence, but returns only when the whole reply is rendered. Making it yield per sentence is most of the latency gain, with either backend.
     - Then the backend swap.
     - The viseme code keeps using the per-word phonemes and times.
   - **Adoption note: [adopt-voice-path.md](adopt-voice-path.md).**
   - **Keep `kokoro` pip as the parity reference.** It has had no commits since 2025-08.
   - **Install trap:** its first run installs spaCy `en_core_web_sm` from GitHub, so an offline Mac needs it supplied in advance.
4. **Copy proven barge-in mechanics into the own loop.** *Adapt.*
   - **Why this matters more after the checks:** after AEC3, the user's barge-in reaches MaAI's `vad` at 0.44 (0.74 on a clean mic), and Silero sees only fragments, because AEC3 attenuates the user during double-talk. Barge-in therefore needs a gate built for it, not only a VAD threshold.
   - **The gate the checks support:** Kyutai STT words on the AEC3 output.
     - After AEC3, Kyutai STT (`stt-1b-en_fr-candle`, the checkpoint with VAD heads) transcribed the barge-in word for word, at the clean-mic times, with no agent words.
     - Its end-of-turn head read 0.25 during and 0.85 after, as on clean audio.
     - Without AEC it transcribed the agent's own speech as the user.
     - So the project's live recogniser, after AEC, is the barge-in detector. MaAI supplies the hold/shift and backchannel predictions around it.
   - **Checkpoint detail:** the pinned `kyutai/stt-1b-en_fr-mlx` weights (models.lock `7c21d5ad…`) have **no** end-of-turn heads. Kyutai's MLX script loads `kyutai/stt-1b-en_fr-candle` for `--vad`. Words alone need no change; using the end-of-turn head means re-pinning.
   - **Adoption note: [adopt-live-audio-chain.md](adopt-live-audio-chain.md).**
   - **From Unmute:** an interrupt gate on Kyutai STT's semantic-VAD heads (exposed in moshi-mlx), and VAD interrupts ignored for the first ~3 s while AEC converges.
   - **From LiveKit:** a false-interruption resume (pause, then resume if no words follow within 2 s), and 1 s windows at the start and end of each bot turn where backchannels are ignored.
   - **What changes:** the server's speech-output control. No new dependency.
5. **Evaluate LAM_Audio2Expression (Apache-2.0) against the own phoneme → viseme code.** *Adapt.*
   - **Why:** it outputs ARKit-52 in LAM's own convention.
   - **Checked here (checks.md):**
     - `wav2arkit_cpu` (Apache-2.0; base model `3DAIGC/LAM_audio2exp`, Apache-2.0) runs under ONNX Runtime on CPU.
     - Speed: ~25× real time per Kokoro sentence on 4 x86 threads.
     - Output: [batch, ceil(30·samples/16000), 52].
     - Mean `jawOpen` is 0.05 inside words, against 0.02 outside.
     - Size: 0.4 GB of weights (not the 1.8 MB the card states).
     - Amplitude is modest and may need a gain.
   - **Against the project's own viseme track (checks.md, same Kokoro speech):** they are different mouths.
     - The viseme code moves 7 channels, strongly: `mouthClose` max 0.60, `jawOpen` 0.45, jaw in phase with loudness.
     - wav2arkit moves lip channels the viseme code leaves at 0 (`mouthLowerDown` up to 0.49, `mouthUpperUp` 0.35, `mouthShrugUpper` 0.27), but closes weakly (0.10) and leads the sound by ~67 ms.
     - This supports the blend: wav2arkit for the extra lip channels, the viseme code for closures and jaw.
   - **Steps:**
     - Start with the CPU ONNX export `wav2arkit_cpu` under ONNX Runtime.
     - Run it per synthesised sentence before playback, so its ~2 s context adds no delay.
   - **What changes:** `engine/output/visemes.py` gains an optional learned path, kept deterministic as the fallback, or blended (learned co-articulation, phoneme closures for p/b/m).
   - **Reference wiring:** OpenAvatarChat's LAM handler.
   - **Adoption note: [adopt-audio-face.md](adopt-audio-face.md).** The blend goes in `integration/ailurini/serve.py` `say()`. `rig.render_frame`'s per-blendshape maximum already merges tracks. Under D177 this is the item closest to current work.
6. **Keep LAM_WebRender at the pinned `0.0.9-alpha.1`, and archive its source map. Benchmark it on the M1 Pro.** *Adopt.*
   - **Adoption note: [adopt-renderer-aec.md](adopt-renderer-aec.md)**, note 1.
   - **Version check:**
     - The module's sha256 matches `engine/config/models.lock`.
     - Record the tarball sha1 `f88099fb…` and its sha512 integrity.
     - 0.0.9-alpha.2 (2026-04-02) only comments out the orbit controls and initial look-at, which `web/face_lam.js` already handles. There is no reason to move.
   - **The tarball ships a full source map** with readable `render.ts`, `Viewer.js` and `SplatMesh.js`. It is the only place the library source exists. It confirms `face_lam.js`'s assumptions:
     - `getExpressionData()` is polled once per animation frame;
     - head pose goes through the bones;
     - gaze and blink go through the `eyeLook*` / `eyeBlink*` weights.
   - **Fallback downgraded:**
     - GaussianSplats3D upstream is no longer developed and recommends Spark.
     - Spark 2.4.0 (MIT, 2026-10-20) moves splats with bones but has **no blendshapes**, so switching means rewriting the expression path.
     - OpenAvatarChat's audio/ARKit sync (1 s slices, wall-clock frame pick) is cruder than the page's `t_start` / `lag_ms`, so there is nothing to adopt from it.
   - **Still open:** the fps and latency benchmark in Safari and Chrome on the M1 Pro.
7. **Benchmark parakeet-mlx (streaming, word timestamps, CC BY 4.0 weights) against mlx-whisper small for the final transcript.** *Adapt.*
   - **Why:** mlx-whisper and moshi-mlx have had no PyPI release since 2025-08. Pin both.
8. **Keep the own websocket server; do not migrate to a framework.** *Skip the frameworks as runtimes.*
   - **Pipecat (BSD-2):** fully local on Apple Silicon, with external-turn hooks for a learned model. It is the pattern source, and the migration target only if the server becomes the problem.
   - **Ruled out as runtimes:**
     - LiveKit Agents: its interruption model runs in the cloud, and its turn-detector weights are licensed only inside LiveKit.
     - OpenAvatarChat: CUDA and DashScope by default.
     - Unmute: CUDA only.
     - TEN: its licence bars hosting on end-user devices.

## Notes for the other sessions

- **Data preparation: replies to research/data-prep/README.md (09:56Z).** That session built training/data/ (commit 4275221) and adopted most of area A: MediaPipe with the live `.task`, offline Kyutai STT, SwiftF0, Parquet + zstd, the plain idempotent job. These points answer its open items:
  - **Lip sync (its §2 "not done", question 6):** `joonson/syncnet_python` (MIT, commit 2026-04-17) ran on CPU on a keypoint-cropped Seamless clip. It gave offset 0 frames and recovered a planted 200 ms delay exactly (checks.md). It is a ready per-file QC column; its file P0116 (JawDrop mismatch) is the first case to test. LatentSync's SyncNet (Apache-2.0) is an alternative.
  - **GPU throughput of the STT pass (its §3 "unverified"):** Kyutai's README states that an H100 processes 400 streams in real time, and that its Rust `moshi-server` on an L40S runs batch 64 at 3× real time. The job needs ≥ 20× per pod. An RTX 3090 is slower than either, and the PyTorch path is not the Rust server, so the pilot still decides. This is the source's own bound, not an estimate.
  - **`movement_v4/is_occluded` is not a pickled array.** For dev file P0799 it loaded with `allow_pickle=False` as a plain (5280, 1) float64 array (checks.md). The pickled object array in the survey was `pred_vertices`. The decision not to use it still stands on other grounds: it flagged none of the hand-over-mouth frames in that file.
  - **Occlusion:** the hand-keypoint rule (checks.md) needs `boxes_and_keypoints`, which the spec marks partial and does not fetch. Where present it caught hand-over-mouth frames that `face.py` would keep.
  - **Released FAUs:** FAUValue LipFunneler, LipTightener and LipPressor are constant in all files checked (checks.md). That matters only where FAUValue is used as a reference.
- **Data preparation (training/data/; documents now in research/data-prep/, D184):**
  - A1 items 1–3 and A2 items 4–5 are the parts of the job that should not be hand-built.
  - **Answers to `engine/dyads/loader.py`'s open notes (six dev files):** `alignment_head_rotation` is [pitch, yaw, roll] in radians, with the same signs as `face_map.euler_deg` (yaw and roll r ≥ 0.93 in every file; pitch 0.77–0.97). `is_valid` drops whole 2 s blocks, often with a clear face, and ranges from 7 % to 99 % per file.
  - **Two mapped channels are dead in Seamless (checks.md):** FAUValue columns LipFunneler, LipTightener and LipPressor have std ≤ 0.001 in all five files checked. `AU_MAP`'s **FUN and LPR are therefore constant** on Seamless (v1 and v4). Only re-extraction (MediaPipe `mouthFunnel`, `mouthPress`) gives them content.
  - **FAU ↔ MediaPipe across five people:** eyes closed, both brow raisers, smile, jaw and brow lowerer agree (r ≥ 0.46 in every file, mostly 0.75–0.96). Cheek raise, pucker, stretch, dimple and nose wrinkle do not.
  - **`gaze_encodings` (three files):** column 1 is vertical gaze (eye up plus head pitch, R² 0.55–0.62 against MediaPipe channels). Column 0 is probably horizontal, opposite in sign to HG and YAW, but unexplained in one file. Both mix eye and head, so they are not the live VG/HG.
  - Seamless's `head_encodings` and `gaze_encodings` come from Meta's Imitator models. The agent observed a `head_encodings` range of about −45…+31, which looks like degrees, while the paper's units suggest radians **(unverified)**.
  - In one sampled file, FAUValue columns 16–18 had zero variance; check across files.
- **Voice: reply to the live Ming path (commit dba230f, engine/voice/, 13:21Z).** Its mouth timing lays Kokoro's G2P words over the voiced time in proportion to phoneme counts (`lay_words`).
  - **Measured on Kokoro audio against Kokoro's own timings (checks.md):** word starts are off by 104 ms on average (max 535 ms), only 25 % within one 30 Hz frame. MFA had 74 % within a frame on similar audio.
  - **Recommended swap:** for the mouth on Ming lines, use the audio-driven mouth (callable-lipsync, mouth and jaw only; adopt-audio-face.md). It needs no layout, streams per sentence at 13× real time, and moves during laughs and sighs.
  - Keep `lay_words` only for `words` (OwnHeard's word ends), where ~0.1 s errors matter less, or replace it there with MFA if its live speed allows.
- **Voice: replies to research/voice/report.md (12:47Z).** The voice session ranks Ming-3.0-tts-0.5B first: it fits the 12 GB cap at 10.7 GB in the stack, with all four non-verbal tags. It also explains this survey's CPU cloning failures: mlx-audio's port lacks the CAM++ embedding, and a tag at line start stops the model. What this survey adds for that choice:
  - **The mouth for a tag-driven voice.** None of the candidates returns phoneme timings, and a laugh or sigh has no phonemes, so the viseme track cannot follow it.
    - The audio-driven mouth (B5, callable-lipsync) opened during Ming's laughs and sighs (checks.md), and followed the sighs' loudness (r 0.66–0.76).
    - So choosing a tag voice means taking B5 with it. callable-lipsync is 17.7 MB and runs 13× real time on one CPU thread.
  - **Word timings, if wanted for the transcript or for OwnHeard:** MFA (+23 ms mean against Kokoro's own timings), not Qwen3-ForcedAligner (80 ms grid) (checks.md).
  - **First audio:** the report's sentence-level streaming for Ming is the same change as `Speech.speak` yielding per sentence (adopt-voice-path.md), which applies to any backend.
  - **The label lint:** the report's point that tags must come from Claude's reply text, not the engine, also covers the learned mouth. Its brows, blinks, gaze and smiles must be masked (adopt-audio-face.md).
- **Voice, from voice-expressive-tts.md (written before research/voice/ existed):**
  - **Try first:** Ming-3.0-tts-0.5B (MIT, released 2026-10).
    - **Container test:**
      - `[Laughter]` gave ~0.6 s of aspiration plus voiced "ha" pulses at ~6 Hz.
      - `[Sigh]` gave a 0.16–0.32 s falling voiced exhale.
      - `[Breathing]` gave 0.2–0.4 s of noise ~30 dB below speech.
      - Whisper and Silero do not mark these events.
      - Cloning the af_bella clip failed 11 of 16 times on CPU (silence). The built-in voice was fine.
      - CPU needs a workaround for its CUDA autocast. RTF ~3, peak 3.6 GB.
    - 14 inline event tags (`[Laughter]`, `[Sigh]`, `[Breathing]`, `[Uhm]` …) plus emotion, pitch and speed controls.
    - Artificial Analysis arena Elo 1179, the best permissively licensed model listed.
    - It runs in mlx-audio (8-bit: RTF 0.39, 2.2 GB on an M4 Pro, per its port).
  - **Higher arena rank, non-commercial weights:** Breeze TTS 2 (Elo 1231) and Fish Audio S2 Pro (Elo 1105).
  - **Richest tag set:** Higgs Audio v3 (NC).
  - **No tag-capable model returns phoneme timings,** so an aligner or audio → face (B5) must supply them.
  - **Aligners, container test against Kokoro's own timings (47 words):**
    - MFA is best as it stands: +23 ms mean, 74 % of word starts within one 30 Hz frame. MFA is MIT and its english_us_arpa model is CC-BY-4.0.
    - wav2vec2-espeak and MMS_FA are ~58–60 ms late; corrected, they reach 15–16 ms.
    - Qwen3-ForcedAligner is quantised to 80 ms (27.5 ms after correction), so it is **not** the pick for mouth timing, despite its card's figures.
  - **Kokoro** (no tags, Elo 1061, native timings) stays the timing-safe baseline.
  - **Project-rule flag:** emotion and style tags are label-driven controls of the kind `chatterbox.md` and `cosyvoice2-2024.md` judged inadmissible. Event tags (laugh, breath) are a separate decision for the voice session.
  - **WORLD:** re-rendering pitch over laughs and breaths is untested (inference only).

- **Disk (Q59, 12:31Z): the caches have their own managers.** The voice folder's `uv-cache` and `~/.cache/huggingface` are tool caches. The tools free them safely, which is better than deleting folders by hand:
  - **`uv cache prune`** removes only dangling entries and cached environments; **`uv cache clean <pkg>`** clears specific packages; **`uv cache size`** reports usage. Checked on uv 0.11.32. Pass **`--cache-dir`** for a cache outside the default.
  - **`hf cache ls`** lists cached repositories. **`hf cache prune`** removes detached revisions and incomplete downloads. **`hf cache rm <repo>`** removes one repository. **`hf cache verify <repo>`** checks checksums. Checked on huggingface_hub 2.5.0. Older releases name these `huggingface-cli scan-cache` / `delete-cache`.
  - Pinned models outside these caches (models.lock) are unaffected.
- **Live stack (integration/ailurini/):** items B1–B6 apply unchanged. The view page plays her voice through `web/speech.js`, so B1's playback-timestamp change lands there too.

## Open items at the end of this session (17:29Z)

**Settled on the Mac today** (DECISIONS.md D181–D185):
- Chrome's AEC cancels the page's WebAudio speech at 13 % volume.
- Server AEC3, MaAI after AEC3, the backchannel detector and the barge-in gate are live, with no false barge-in in the silent phase.
- The renderer is pinned.
- The learned mouth is built.
- Memory is about 11.7 GB of 12, as physical footprint.

**Still open, for the Mac or the operator:**
- **Combined memory run:** one run of the whole stack with Ming, the page and D181's parts, replacing the 11.7 GB sum. The margin is only ~0.3 GB.
- **Learned mouth:** a Ming reply through the learned-mouth patch, and the operator's comparison on the rendered (FATE) head. The voice and Ailurini sessions also apply the patch and index the mouth by `SpeechOut.position(rid)`.
- **Renderer:** LAM_WebRender fps and latency in Safari and Chrome on the M1 Pro. No source publishes them.
- **Echo at conversation volume:** whether Chrome's AEC alone suffices, which decides whether the server AEC3 stays on. Use one canceller, not both (checks.md).
- **Transcript recogniser:** parakeet-mlx against mlx-whisper, low priority.
- **Not needed any more:** Kokoro through mlx-audio, since Ming is the voice (V1).

**Watch:**
- moshi-mlx (no release since 2025-08) pins mlx < 0.27, which keeps Ming and Kyutai in separate environments.
- callable-lipsync is days old; re-check its releases.
- The pipecat VAP training code (`pipecat-ai/pipecat-vap`) was not public as of today.
