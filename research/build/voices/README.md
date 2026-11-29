# Kokoro voice samples for Q1

Rendered 2026-11-29T16:15:11Z on the operator's Mac by `tools/voices/render_samples.py`, with Kokoro-82M (Apache-2.0, commit
f3ff357) and each of its 28 English voices. Every file holds the same four sentences of `sentences.txt`, 15–22 s,
24 kHz. The WAV files are on this Mac only (git-ignored); run the script again to regenerate them.

Kokoro's voice names start with the accent (a = American, b = British) and its own label of the voice
(f = female, m = male). Its name list is kept as is.

| American female | American male | British female | British male |
|---|---|---|---|
| af_alloy, af_aoede, af_bella, af_heart, af_jessica, af_kore, af_nicole, af_nova, af_river, af_sarah, af_sky | am_adam, am_echo, am_eric, am_fenrir, am_liam, am_michael, am_onyx, am_puck, am_santa | bf_alice, bf_emma, bf_isabella, bf_lily | bm_daniel, bm_fable, bm_george, bm_lewis |

What these are:
- Kokoro's raw output, before the engine's re-rendering (WORLD sets pitch level and range, loudness, rate and
  pauses per phrase within their limits). The voice identity, the thing Q1 chooses, is what you hear here.
- Checked: Whisper-small transcribes af_heart and bm_george word for word.

Licences:
- Kokoro and its voices: Apache-2.0.
- Its English front end (misaki) falls back to espeak-ng (GPL-3.0) for words not in its dictionary.
  - That is fine for use on this Mac.
  - It matters only if the engine were ever distributed.
