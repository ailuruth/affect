# Adoption note: a learned audio → ARKit mouth (wav2arkit_cpu, from LAM Audio2Expression), blended with the viseme track

> **Status (13:02Z): required by V1** (research/voice/decisions.md). Ming-3.0-tts returns no phoneme timings, so for Ming lines `visemes.track` has no input.
> - The learned mouth (callable-lipsync, mouth and jaw channels only) becomes the mouth for every Ming line.
> - The viseme blend below remains for Kokoro fallback lines.
> - **Checked:** callable-lipsync opens the mouth during Ming's laughs and sighs, and follows the sighs' loudness (checks.md).
> - **Run it on the PCM that `SpeechOut` sends**, per sentence as it streams; it accepts any chunk size. Or run it in the page on the WebAudio playback, with the same frames.
> - **Where, in the live Ming path (13:21Z):** `engine/voice/live.py` builds each sentence's mouth as `track(s["phones"], len(s["audio"]) / s["fs"])`, from `lay_words`.
>   - Replace that call with the learned mouth on `s["audio"]` (24 kHz, resampled to 16 kHz), masked to mouth and jaw.
>   - The rest of the queue (`_mouth`, `render_frame`) is unchanged.
>   - Measured: `lay_words` misplaces words by 104 ms on average (checks.md).
> - **Reference implementation (13:47Z):** [snippets/mouth_from_audio.py](snippets/mouth_from_audio.py), tested against the engine's `ARKIT_52`, `visemes.track` (same shape) and `rig.render_frame` (checks.md).
>   - In `engine/voice/live.py`: `mouth = LearnedMouth(ARKIT_52)(s["audio"], s["fs"])` in place of `track(s["phones"], len(s["audio"]) / s["fs"])`.
>   - It needs `callable-lipsync` and `onnxruntime` in the engine's environment, not Ming's.
> - **With D181's pause/resume (14:44Z):** index the mouth track by `SpeechOut.position(rid)` (engine/output/speech_out.py, "what the mouth follows", pauses taken out), not by `time.monotonic() - t_start`.
>   - In `integration/ailurini/serve.py` `_move_mouth`: `k = int((time.monotonic() - t_start) * fps)` becomes `k = int(self.out.position(rid) * fps)`.
>   - Do the same in the voice session's `engine/voice/live.py` `_mouth`.
>   - Otherwise the mouth runs ahead of the sound for the length of every pause.

> **Update (09:59Z, release watch and container check):** try **callable-lipsync** first (github.com/callabledev/callable-lipsync; PyPI/npm `callable-lipsync`; Apache-2.0 code and weights; first release 2026-11-28).
> - **Same Kokoro speech (checks.md):**
>   - p/b/m closed on 79 % against wav2arkit_cpu's 14 %;
>   - jaw in phase with the sound (wav2arkit leads by 67 ms);
>   - 17.7 MB against 0.4 GB;
>   - streaming in any chunk size, 13× real time on one thread;
>   - a Web Audio node (`LipSyncNode`) that could run in the page on the WebAudio playback itself.
> - **Use only its mouth and jaw channels.** It also drives brows, blinks, gaze, smiles and head motion from speech. For this project those must come from the engine (Principle 2; the brief's critique of data-driven avatars), so mask them.
> - **Caveats:** it is 4 days old; its training data is proprietary; its benchmark is the authors' own.
> - The rest of this note applies unchanged, with callable-lipsync in place of wav2arkit_cpu in the module and the blend.
> - **D180 (12:10Z): her new face is a FATE avatar in the page's FLAME mode.**
>   - The page maps the engine's ARKit RenderFrames to FLAME (`tools/face/arkit_to_flame.py`, a fitted 52 × 109 matrix) inside a patched copy of the LAM renderer.
>   - Keep the learned mouth in ARKit, through callable's own converter, and merge it in `rig.render_frame` as above. It then reaches the FATE head through the same mapping as every other channel.
>   - callable-lipsync's native output is FLAME **2023 Open** parameters. FATE uses FLAME **2020** (training/face_fate/README.md). Whether their expression bases are interchangeable is **unverified**, so do not feed its FLAME output to the FATE head directly without checking.
> - **Two routes, both checked in the container (10:01Z, checks.md):**
>   - (1) **Server-side,** as below: Python `animate`/`LipSync`, mouth channels into `serve.py`'s blend.
>   - (2) **In the page:** `LipSyncNode` on the WebAudio graph `web/speech.js` already plays through. The face then follows what is actually heard, and the server is unchanged.
>   - Python and JavaScript gave the same frames (max difference 4.3e-6).
>   - JS WebAssembly ran 3.9× real time on one thread. Browser speed on the M1 is unmeasured.
>   - In route (2) the page must still mask everything but mouth and jaw, and merge the result with the RenderFrame's own channels by the same per-blendshape maximum `rig.py` uses.

Live-stack recommendation B5 of README.md. Written 2026-12-01 (09:46Z) from `integration/ailurini/serve.py`, `engine/output/visemes.py` and `engine/output/rig.py` (read-only), and from two container checks in checks.md (the wav2arkit entry; the viseme-against-wav2arkit entry). Under D177 the Mac's work is the face, and today her face in Ailurini's window moves only with her mouth while she speaks (integration/ailurini/README.md). So this is the item of the survey closest to current work. Effort figures are estimates and say so.

## What happens today

1. `serve.py` `say()` runs `Speech.speak(text)` on the whole reply.
2. `track(reply["phones"], duration)` builds the mouth: 52 ARKit channels at 30 Hz, from Kokoro's per-word phonemes spread evenly over each word.
3. `_move_mouth` pushes one RenderFrame per 1/30 s, indexing the track by the playback clock (`t_start` from the page's report).
4. `rig.render_frame` combines the viseme frame with the rendered channels **per blendshape by the larger value.**

## What the checks found

On three Kokoro sentences (399 frames):
- **The viseme code moves 7 channels.** It closes the mouth strongly (`mouthClose` max 0.60), and its `jawOpen` (max 0.45) follows the loudness envelope at 0 ms lag (r 0.42).
- **wav2arkit_cpu adds lip channels** the viseme code never sets. Max values: `mouthLowerDown` 0.49, `mouthUpperUp` 0.35, `mouthShrugUpper` 0.27, plus `mouthRollUpper`, `mouthPress` and `mouthSmile` at low levels. It closes weakly (0.10) and its jaw leads the sound by ~67 ms.
- **The two agree poorly on shared channels** (r 0.09–0.29). They are different mouths, not two estimates of one.
- **wav2arkit_cpu runs on CPU under ONNX Runtime** at ~25× real time per sentence (4 x86 threads), with 0.4 GB of weights. Both the export and its base model, `3DAIGC/LAM_audio2exp`, are Apache-2.0. Its output is ARKit-52 in LAM's own convention, the renderer's input.

## What changes

| Where | Change |
|---|---|
| `engine/output/` (new module, e.g. `a2e.py`) | Load `wav2arkit_cpu.onnx` with its `.onnx.data` from `~/affect-models`, each file checked against models.lock (A17). `mouth_from_audio(audio_24k) -> [n, 52]`: resample to 16 kHz, one ONNX call per sentence, reorder its 52 names into `ARKIT_52`. |
| `integration/ailurini/serve.py` `say()` | After `track(...)`, compute the learned track on the same `reply["audio"]` and blend. **Proposed blend:** take wav2arkit only on the channels the viseme code leaves at 0 (`mouthLowerDown*`, `mouthUpperUp*`, `mouthShrugUpper`, `mouthShrugLower`, `mouthRollUpper`, `mouthPress*`), times a gain. Keep the viseme code's jaw and closures. Leave `mouthSmile*` to the expression channels, so speech does not paint a smile. |
| `engine/config/models.lock` | Two files: the `.onnx` graph and its 402 MB `.onnx.data`. Pin the HF revision of `myned-ai/wav2arkit_cpu` (last modified 2026-02-22). |
| `pyproject.toml` | `onnxruntime` (1.32.0 in the check). The CoreML execution provider is optional, and its speed on the M1 is unmeasured. |
| `engine/output/rig.py` | No change. The per-blendshape maximum already merges a mouth track with the rendered channels. |

## Steps

1. Load and run the model on the Mac with CPUExecutionProvider. Measure ms per sentence and resident memory beside the stack.
2. Implement the blend behind a switch (viseme only, blend, wav2arkit only), so the operator can compare the three on the rendered LAM head.
3. The two judgements belong on the rendered face, not in a check:
   - the gain on the learned channels;
   - whether to apply wav2arkit's ~67 ms lead or align it to the viseme track.
   The own-face tracker (FaceLandmarker on the canvas, already in the page) can report how much of each channel survives rendering.
4. Once it is per-sentence (adopt-voice-path.md step 4), run the model per sentence as it is synthesised. It is fast enough to stay hidden inside synthesis time.

## Risks

- **Quality is unjudged.** No check here looked at the rendered face. The numbers show the learned mouth is broader and weaker, not that it looks better.
- **Domain.** The model was trained on human speech (LAM Audio2Expression's data), not Kokoro's. The check found movement concentrated inside word spans (mean `jawOpen` 0.05 inside words against 0.02 outside), so it responds to TTS speech. Whether its lip shapes fit the phonemes is unverified.
- **Non-verbal sounds.** If the voice session adopts a tag-capable TTS, laughs and breaths will drive this model too. The viseme code has no phonemes there. That is an argument for the learned path, untested.
- **Third-party export.** `myned-ai/wav2arkit_cpu` is a fused export by a third party, not by the LAM authors. The official checkpoint (`3DAIGC/LAM_audio2exp`, PyTorch, `.cuda()` calls) is the fallback, after a port.

## Effort (estimate)

- About 1 day for the module, the blend and the switch.
- Half a day of the operator's time to compare on the rendered head.
