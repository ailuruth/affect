# Her live voice (engine/voice)

Ming-3.0-tts-0.5B with the af_bella clone (research/voice/decisions.md V1). Kokoro (engine/output/tts.py) is the fallback.

## For a window that speaks: `StreamingVoice`

A drop-in for `Voice` in integration/ailurini/serve.py. It has the same constructor and the same two calls:

```python
from engine.voice.live import StreamingVoice as Voice   # instead of the Voice class in serve.py

voice = Voice(hub, speech)    # engine.boundary.server RenderHub and SpeechHub, as before
await voice.say(text)         # Claude's reply, tags as written; returns when it has played or was hushed
voice.hush()                  # cuts the reply short: the sentence playing and every one still to come
```

**What changes for the window:**
- **Sentences stream.** The first sentence plays while the next is synthesised. Each sentence goes to the page as its own reply id over `/speech`, in the existing protocol (engine/output/speech_out.py), so web/speech.js needs no change. It queues them back to back, and a late sentence becomes a short pause, never overlap.
- **The mouth moves to each sentence.** The mouth timing comes from the page's own start report for that sentence, through the same `track` (engine/output/visemes.py) and `render_frame` (engine/output/rig.py) as before.
- **OwnHeard arrives per sentence,** one report per sentence played.
- **Tags pass through.** Claude may write Ming's inline tags in its reply, such as `[Laughter]`, `[Sigh]`, `[Breathing]`, `[Uhm]` or `[Cough]`. Ming's [cookbook](https://github.com/inclusionAI/Ming-3.0-tts/blob/main/cookbooks/instruction_en.md#paralinguistic-tags-new) has the full list of 14, for Claude's prompt. Tags are case-sensitive and keep their brackets. Nothing in the engine names the others; any bracketed tag passes through unchanged, and no other text is changed except by the rules below.
- **Memory.** Ming loads on the first reply, in its own process (about 2.3 GB typical, 3.2 GB peak with the engine-side G2P). It ends when the window's process ends.
- **Fallback.** If the Ming worker cannot start, Kokoro speaks the whole reply as before, and the reason goes to stderr.

**Not carried over from the Kokoro path:**
- **WORLD prosody targets.** Ming speaks with its own prosody, so `targets` are not taken.
- **R11 (dropping filler and laughter words).** Ming's tags are how she laughs and hesitates now.
- **The reply limit S50 still applies:** up to the second sentence end or 60 spoken words.

## Rules applied to Claude's text (engine/voice/text.py)

- **The reply is split into sentences.** Each is synthesised as its own line.
- **A `[Sigh]` or `[Breathing]` never opens a line.** A cloned Ming line that opens with one stops after 0.3 s. These tags move after the first word when that word ends in punctuation ("Well, [Sigh] ..."), otherwise after the second word. A sentence of two words or fewer that opens with one is joined to the next sentence.
- **The worker's guards** (engine/voice/ming_worker.py):
  - **Stall.** A tagged line that still comes back at Ming's minimum length is synthesised again with the next seed, up to three times, then once without its tags.
  - **Runaway.** Each line is capped at 1.5 s + 0.6 s per word + 2 s per tag.

## Measured (research/voice/report.md, "The live path")

**Twelve Claude-style tagged replies,** with tools/voice/live_check.py:
- first audio: median 1.42 s, maximum 3.48 s (a line that stalled three times);
- one line in 23 needed retries, and none lost its tags;
- three replies had a pause of up to 0.97 s between sentences;
- every sentence had mouth timing.

**The whole live stack with this path and the face page:** 11.46 GB peak and 10.0 GB median, under the 12 GB cap (tools/voice/stack_mem.py).

**Against a simulated page** (tools/voice/window_check.py):
- no overlaps;
- the mouth moves in 72 % of frames inside sentences;
- one OwnHeard per sentence;
- hush leaves nothing pending;
- the Kokoro fallback works.

## Files

| file | what |
|---|---|
| live.py | `StreamingVoice`, the window's voice |
| ming.py | `MingSpeech`: sentences to audio, word and phoneme times; `speak()` is a drop-in for `Speech.speak` |
| text.py | sentence split, S50, the tag-opening rule |
| ming_worker.py | the Ming process (MLX environment); stall and runaway guards |

**Needs on this Mac, all under ~/affect-models/voice:**
- the MLX environment `envs/mlx`, with mlx-audio 0.6.9;
- the weights `ming-3.0-tts-0.5b-8bit`, revision in `REVISION`;
- the reference `ref/af_bella_ref.wav`, `ref/af_bella_ref.txt` and `ref/af_bella_campplus.npy`, the last made by tools/voice/ming_spkemb.py.

`AFFECT_VOICE_DIR` and `AFFECT_VOICE_PYTHON` override the paths.
