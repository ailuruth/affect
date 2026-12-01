# D181 step 3: the learned mouth, as patches for the voice and Ailurini sessions

The operator adopted the learned mouth (research/pipelines/adopt-audio-face.md, B5): callable-lipsync's mouth and jaw
channels, blended with the viseme track. The module is the build's own: `engine/output/lipsync.py`, with
`tests/test_lipsync.py`. The two files that call it belong to other sessions, so the change to each is a patch here.
Neither patch changes anything else in its file.

| Patch | For | What it changes |
|---|---|---|
| `voice-live.patch` | the voice session (`engine/voice/live.py`) | `StreamingVoice.say` builds each sentence's mouth with `lipsync.mouth` instead of `visemes.track`, before the sentence is sent. Ming lines have no phonemes, so they get the learned mouth; Kokoro fallback lines get the blend. |
| `ailurini-serve.patch` | the Ailurini session (`integration/ailurini/serve.py`) | `Voice.say` builds the reply's mouth with `lipsync.mouth` (the blend, Kokoro). The docstring names the new module. |

**Also in both patches (added 2026-12-01, with the barge-in gate):** the mouth loop indexes her mouth by
`SpeechOut.position(rid)`, which gives seconds into her audio with pauses taken out, instead of wall time since her
start. When the gate pauses her playback, her mouth then holds still and picks up where her voice resumes.
- **Verified:** both patched paths ran from a clean checkout with a 1-s pause. The mouth frames changed by 0.0 during
  the pause, against up to 0.33 per frame while she spoke.
- **Needs:** engine/output/speech_out.py as of D181 step 1 (`position`, `pause`, `resume`), already on main.

Apply from the repository root, after pulling:

```
git apply research/build/patches/d181-learned-mouth/voice-live.patch
git apply research/build/patches/d181-learned-mouth/ailurini-serve.patch
```

Both were made against origin/main of 2026-12-01 (the live path of commit dba230f; serve.py of 5e09ad8) and apply
cleanly to it.

## The switch

`AFFECT_MOUTH` in the environment of the process that speaks:
- `blend` (default): per blendshape, the larger of the viseme track and the learned mouth, the rule `rig.render_frame`
  already uses;
- `viseme`: today's mouth, unchanged;
- `learned`: the learned mouth alone.

The operator compares the three on the rendered head (the note's step 3).

## Verified on this Mac (2026-12-01)

Both patched files were run from a clean checkout of origin/main plus the module. A stand-in page reported each
reply's start at once and its end after the audio's length. Kokoro said one sentence of 3.1 s, giving 89–91 frames.

| Path | `AFFECT_MOUTH` | jawOpen | mouthClose | mouthLowerDownLeft | mouthUpperUpLeft | mouthSmileLeft, browInnerUp |
|---|---|---|---|---|---|---|
| serve.py | viseme | 0.44 | 0.57 | 0 | 0 | 0, 0 |
| serve.py | blend | 0.44 | 0.57 | 0.13 | 0.17 | 0, 0 |
| live.py (Kokoro) | viseme | 0.44 | 0.57 | 0 | 0 | 0, 0 |
| live.py (Kokoro) | blend | 0.44 | 0.57 | 0.14 | 0.17 | 0, 0 |

The values are each channel's maximum over the frames.

- **The cost:** the learned mouth runs before each sentence is sent: about 0.5 s for a 3.1-s sentence on one thread
  (6× real time, measured while the voice session was also running). On the live path, `say` took 4.7 s against
  4.3 s with `viseme`. In the streaming Ming path, this delays only the first sentence: later sentences are prepared
  while the one before plays.
- **Not measured:** the Ming path itself. Loading Ming would have disturbed the voice session's measurements, so
  live.py ran with Kokoro.
- **Memory:** the package and its weights are 19 MB, and onnxruntime 1.32.0 joins the engine environment.

## What to send each session

- **The voice session:** "D181 step 3: please apply research/build/patches/d181-learned-mouth/voice-live.patch to
  engine/voice/live.py. Ming lines then get callable-lipsync's mouth and jaw from engine/output/lipsync.py
  (AFFECT_MOUTH=viseme restores today's mouth), and the mouth holds still while the barge-in gate pauses her. It was
  checked with Kokoro only; please check one Ming reply."
- **The Ailurini session:** "D181 step 3: please apply research/build/patches/d181-learned-mouth/ailurini-serve.patch
  to integration/ailurini/serve.py. Her mouth in the window becomes the viseme track blended with the learned mouth
  (AFFECT_MOUTH=viseme restores today's), and it holds still while her playback is paused."
