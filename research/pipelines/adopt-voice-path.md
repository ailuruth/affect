# Adoption note: Kokoro through mlx-audio, one sentence at a time

> **Status (13:02Z): the backend part of this note is superseded by V1** (research/voice/decisions.md). Her voice is Ming-3.0-tts-0.5B via mlx-audio 0.6.9, with Kokoro as the fallback.
> - **Still applies:**
>   - per-sentence output, which V1 also requires;
>   - the mlx version split: Ming's mlx-audio cannot share an environment with moshi-mlx 0.3.0, so the live voice runs in its own process, as the voice session measured it;
>   - the offline install of spaCy and misaki.
> - **No longer applies:** `phones` from Kokoro tokens for Ming lines. The mouth then comes from audio (adopt-audio-face.md).

> **Update (09:59Z, release watch):**
> - **mlx-audio cannot join the current environment.**
>   - mlx-audio 0.6.9 requires `mlx>=0.32.4`.
>   - moshi-mlx 0.3.0 (the live Kyutai STT runtime) requires `mlx<0.27,>=0.26.0`, and uv.lock pins mlx 0.26.5. All three were read from PyPI metadata and uv.lock.
>   - mlx-audio 0.4.2 (2026-03-30) is the last release that accepts mlx 0.26 (`mlx>=0.25.2`), and its Kokoro timing parity is unchecked.
> - **Options:**
>   - (a) mlx-audio in a separate TTS process with its own environment;
>   - (b) pin mlx-audio 0.4.2 and re-check parity;
>   - (c) keep `kokoro` (PyTorch MPS) and do only the per-sentence change, which needs no new dependency.
> - **(c) is the low-risk first step.**

Live-stack recommendation B3 of README.md. Written 2026-12-01 (09:45Z) from `engine/output/tts.py` (read-only) and two container checks (checks.md: the `kokoro` 0.9.4 entry and the mlx-audio parity entry). Effort figures are estimates and say so. This note does not choose the voice: that is the voice session's (voice-expressive-tts.md).

## What the code does today

- `Speech.__init__` loads Kokoro-82M from `~/affect-models/kokoro_82m` (`kokoro-v1_0.pth`, `config.json`, `voices/af_bella.pt`), checks each against models.lock (A17) with the hub offline, and builds `kokoro.KPipeline` (PyTorch, MPS).
- `Speech._raw(sentence)` returns the sentence's audio and tokens `(text, start_s, end_s, phonemes)`.
- `Speech.speak(text)` splits the (≤ 2 sentences, ≤ 60 words, S50) reply into sentences. For each one it trims Kokoro's own pauses, renders it with WORLD, puts the innate pauses back, and collects words and phones.
  - It **returns only after every sentence is done.** So the first audio waits for the whole reply's synthesis and WORLD rendering.

## What changes

| Where | Change | Why |
|---|---|---|
| `Speech.speak` | Becomes a generator (or gains a callback) that yields each sentence's `{"audio", "words", "phones", "template"}` as soon as it is rendered, with `clock` carried across sentences. `SpeechOut.say` sends each part as it comes; `/speech` already streams 100 ms chunks. | Speech starts after the first sentence. |
| `Speech.__init__` / `_raw` | Backend switch: `mlx_audio.tts.models.kokoro.pipeline.KokoroPipeline(lang_code='a', model=load_model(<local dir>), repo_id=…)`. `_raw` stays as it is: same `r.audio`, same `r.tokens[*].start_ts/end_ts/phonemes`. | MLX runs on the M1's GPU next to the other MLX models (Kyutai, Whisper), not on PyTorch MPS. **Container check:** word timings and segment lengths are identical to `kokoro` 0.9.4 on the same text. |
| `engine/config/models.lock`, model download | New files from `mlx-community/Kokoro-82M-bf16` (Apache-2.0, last modified 2025-12-02): `config.json`, `kokoro-v1_0.safetensors`, `voices/af_bella.safetensors` (a `.pt` is also there). Pin them by SHA-256 like the current files. | The MLX loader reads safetensors. |
| `pyproject.toml` (mac extras) | `mlx-audio==0.6.9` (MIT, 2026-11-30) and **`misaki[en]==0.9.4`**. mlx-audio does not install misaki, and the pipeline raises `ImportError` without it (checked). Supply spaCy `en_core_web_sm==3.8.0` as a pinned wheel: both pipelines otherwise download it from GitHub on first run (checked). That breaks the offline rule. | Offline install. |
| `engine/output/visemes.py`, `prosody.py`, `speech_out.py` | No change. | Same phones, same audio format. |

## Steps

1. On the Mac, add mlx-audio beside the current backend behind the existing `tts_engine` operator switch (today only `"kokoro"` is accepted; add e.g. `"kokoro_mlx"`).
2. Parity on the Mac: same text, both backends; compare token times (the container check found them identical) and audio (expect small numeric differences, bf16).
3. Measure on the M1 Pro, beside the running stack:
   - time to first audio for a one-sentence and a two-sentence reply;
   - real-time factor;
   - peak memory.
   No source states these for Python Kokoro on an M1. One third-party Swift port, kokoro-coreml, reports 3 s of audio in 95 ms on an M1 Mini and 375 MB peak, against 801 MB for mlx-audio (live-stack.md). That is not this path.
4. Make `speak` incremental, with `SpeechOut` sending per sentence. Keep `heard_at_playback` working on the concatenated words.

## Risks

- **Speed on the M1 unknown.** The container's MLX CPU build is no guide (160 s for 6 s of audio on x86). If mlx-audio is not faster than PyTorch MPS here, keep the backend and do only step 4, which gives most of the latency gain on its own.
- **Upstream activity.** `kokoro` pip has had no commits since 2025-08. mlx-audio is active (release 2026-11-30), and that cuts both ways: pin it.
- **espeak-ng fallback.** misaki falls back to espeak-ng (GPL-3.0) for words not in its dictionary. This is fine on this Mac; it matters only if the engine is ever distributed (research/build/voices/README.md already notes it).
- **Voice choice pending.** If the voice session picks a tag-capable model (e.g. Ming-3.0-tts), this note's backend part is moot. Step 4 and the aligner route (MFA; voice-expressive-tts.md) apply instead.

## Effort (estimate)

- About half a day for steps 1–2.
- Half a day for step 3 (the operator's Mac).
- About 1 day for step 4, with its tests.
