# Adoption note: the live audio chain. Echo cancellation, then Kyutai words as the barge-in gate, then MaAI

> **Pause (14:38Z):** with D181's pause/resume gate, the AEC3 reference must pause with her. Running on over the silence, it made AEC3 cut the user's first 0.5 s of barge-in by 30.8 dB (checks.md). `snippets/live_aec.py` now has `pause(rid, t)` / `resume(rid, t)`. Wiring (14:44Z): `SpeechOut.pause()` / `resume()` hold every reply at once (its `holds`), so call `LiveAEC.pause(rid, t)` / `resume(rid, t)` for each reply in `SpeechOut.pending` at the same engine times.

> **Gate reference (14:20Z):** [snippets/barge_in_gate.py](snippets/barge_in_gate.py) runs the detector-duck / Kyutai-stop / 2 s-resume logic. On the synthetic dialogue after AEC3 it made no false duck or stop and ignored the user's "mm-hmm". It ducked ~0.55 s and stopped ~0.7 s after the barge-in began (checks.md).

> **Update (14:03Z): do not stack two echo cancellers.** The Mac's first measurement (D181 step 1) found Chrome's AEC already clears the echo at 13 % volume.
> - In the container, a second AEC3 stage after a first added only 0.3 dB of echo removal, but cut the user's voice during barge-in by another ~6 dB. Kyutai then misheard the first two barge-in words, though it still detected the barge-in (checks.md).
> - **So:** keep Chrome's AEC if it suffices at conversation volume, with the server stage off. Or use the server stage with the page's AEC off (`?aec=0`). Not both.

> **Reference implementation (13:54Z):** [snippets/live_aec.py](snippets/live_aec.py), `LiveAEC` for `session.on_audio` and `SpeechOut`.
> - Tested with a modelled page (checks.md): 29–31 dB of echo removed under arrival jitter up to 20 ms, capture latency 30–60 ms and `t_start` errors of ±50–100 ms.
> - **The one trap:** keep the reference one continuous signal, advanced on the sample clock per mic frame. Cutting it at each frame's wall-clock arrival time dropped echo removal to 0–14 dB.

> **Update (10:01Z, release watch and container check):** `pipecat-ai/backchannel-detector` (BSD-2-Clause, 734k parameters, 2026-10-28) takes the AEC'd mic plus the bot's state in 40 ms chunks and outputs backchannel vs floor-take.
> - On the synthetic dialogue after AEC3 (checks.md), it flagged the barge-in about 440 ms after speech began, ahead of Kyutai's first word.
> - But its false floor-take peaked at 0.72, just over its 0.7 threshold, and it leaned to floor on a "mm-hmm".
> - It fits the chain as an optional **first signal**: duck or pause on it, then confirm with Kyutai words before `SpeechOut.stop`.
> - Its licence makes it the permissive alternative to MaAI's NC-ND `bc_det_en` weights.

Live-stack recommendations B1, B2 and B4 of README.md, joined into one chain. Written 2026-12-01 (09:39Z) from this session's container checks (checks.md: the MaAI, AEC3 and Kyutai entries) and from the renderer/AEC note (adopt-renderer-aec.md). Effort figures are estimates and say so. The echo used in every check is synthetic; the real MacBook echo path is unmeasured.

## The chain, and why each link

```
page mic (AudioWorklet, 16 kHz, browser AEC on)
  → /audio → server: AEC3 (livekit APM), reference = the agent's own PCM on the playback timeline
      → Kyutai STT (LiveWords): words while the agent speaks = barge-in → SpeechOut.stop(rid)
      → MaAI 2-channel (cleaned mic, agent PCM): hold/shift, backchannel, nod timing
      → Silero / feature extraction (as today, now on the cleaned signal)
```

**Container checks behind each link (synthetic 40 ms reverberant echo):**

| Link | Without AEC3 | With AEC3 |
|---|---|---|
| Echo left in the mic | all of it; `maai.bleed` removed only 1–8 dB | 29–31 dB removed |
| MaAI `vad` on the agent's own voice | 0.83 (reads it as the user) | 0.002 (clean-mic level 0.0002) |
| Kyutai STT words | the agent's whole speech transcribed as the user's | exactly the user's words, at clean-mic times, the barge-in included |
| MaAI `vad` during a barge-in | — | 0.44 (clean 0.74): AEC3 attenuates the user ~14 dB in double-talk |
| Silero during a barge-in | — | fragments only |

So the barge-in detector is Kyutai's words on the AEC3 output, not a VAD. MaAI keeps the timing role it is trained for: hold/shift, backchannels and nods.

## What changes in the repository

| Where | Change |
|---|---|
| step 0, on the Mac | **Measure first.** Record the post-browser-AEC mic during Kokoro speech (features only, Principle 7), and count Kyutai words and VAD triggers while only the agent speaks. Chromium's source says Chrome-wide AEC on macOS cancels WebAudio playback, which would make steps 1–2 unnecessary (adopt-renderer-aec.md). That this holds in the operator's stable Chrome is unverified. |
| `engine/boundary/server.py`, `/audio` → `on_audio` | Unchanged transport. |
| `engine/boundary/session.py`, `on_audio` | Before anything reads the 20 ms frames, pass them through `livekit.rtc.AudioProcessingModule(echo_cancellation=True)` in 10 ms frames: `process_reverse_stream(reference)` then `process_stream(mic)`. AEC3 adds 8 ms. |
| `engine/output/speech_out.py` (`SpeechOut`) | Already knows each reply's start on the engine clock (send stamp + the page's `lag_ms`). Add a reference buffer: the reply's 24 kHz PCM resampled to 16 kHz and placed on the engine clock at `start`, minus a small margin, so the reference is **never late**. AEC3 collapsed to ~5–6 dB when the reference trailed its echo by 40 ms, and tolerated 60–300 ms early without a hint. Truncate it at `stop`. |
| `engine/boundary/asr/live.py` (`LiveWords`) | Feed it the AEC3 output instead of the raw frames. A word emitted while a reply is playing is the barge-in event, and the server calls `SpeechOut.stop(rid)`. Copy two rules from Unmute and LiveKit (live-stack.md): ignore the first ~3 s after start while AEC converges, and pause, then resume if no further words follow within ~2 s. |
| `engine/config/models.lock` (optional) | **Only for the end-of-turn head.** The pinned Kyutai checkpoint is `kyutai/stt-1b-en_fr-mlx` (`model.safetensors` 7c21d5ad…, matching models.lock), whose config has **no extra heads**. Kyutai's own MLX microphone script switches to `kyutai/stt-1b-en_fr-candle` (`model.safetensors` b9e97c53…, 1.98 GB, config `extra_heads_num_heads: 4`) for `--vad`, loading it with `load_pytorch_weights`. In the container check that head read 0.25 during speech and 0.85 just after on AEC3 output. Swapping the pin costs a re-download of the same size. |
| timing model (research/build/timing-model.md) | MaAI gets channel 1 = AEC3 output and channel 2 = the agent's PCM, on the same timeline as the reference. Fine-tuning per adopt-maai-timing.md is separate. |
| `pyproject.toml` (mac extras) | Add `livekit==1.3.0`. Its macOS arm64 wheel sha256 `2028e2c9…` is recorded in adopt-renderer-aec.md. It is Apache-2.0. |

## Steps

1. Step 0 above: measure on the Mac.
2. Reference buffer in `SpeechOut` and AEC3 in `on_audio`, behind a switch. Log ERLE (mic energy against output energy while only the agent speaks) as a live statistic.
3. `LiveWords` on the AEC3 output, then the barge-in rule, then the two copied rules.
4. MaAI on (AEC3 output, agent PCM).
5. Optional: the `-candle` checkpoint for the end-of-turn head.
6. Re-run the memory and latency budget (≤ 12 GB). The APM ran 34 s of audio in 0.24 s on one container CPU; the Mac figure is unmeasured.

## Risks

- **Synthetic evidence.** Every number above is from synthetic echo: Kokoro voices, one room response. The real path includes the MacBook's speaker processing and the browser's own AEC in front. If the browser already cancels, AEC3 on an already-cancelled signal should do little harm, but that is untested.
- **Double-talk attenuation.** AEC3 cuts a user speaking under a loud agent by ~14–16 dB. In the check, Kyutai's words survived this. A quieter user, or real noise, may not.
- **Clock alignment.** The reference must lead its echo. The page's `lag_ms` includes `outputLatency`, but Bluetooth or other output devices can add latency the page does not report (unverified for this setup).
- **Licences.** livekit is Apache-2.0. Kyutai STT weights are CC-BY-4.0. MaAI's English VAP/VAD weights are CC BY-NC-ND (research only).

## Effort (estimate)

- About 2–3 days for steps 1–3, including the Mac measurement (matches the estimate in adopt-renderer-aec.md).
- About 1 day for step 4.
- Step 5 is a download and a loader change.
