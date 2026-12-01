# Voice decisions

The voice session's decisions, numbered V1 and up. Each can be reversed; the "To change" line says how. The engine's own decisions are in DECISIONS.md, which belongs to the build loop.

## V1. Her voice is Ming-3.0-tts-0.5B with the af_bella clone; Kokoro is the fallback (operator, 2026-12-01)

**Choice:**
- Ming-3.0-tts-0.5B, through mlx-audio's port at 8-bit.
- The voice is cloned from the af_bella reference: Kokoro's own rendering, its transcript, and its CAM++ speaker embedding.
- Kokoro (af_bella) stays as the fallback.

**Why** (research/voice/report.md):
- Quality sounded similar across the candidates, so expressiveness decides.
- Ming-3.0 is the only candidate whose documentation covers all four non-verbal sounds (laughter, sigh, breath, hesitation) and that fits the 12 GB cap. The whole live stack measured 10.7 GB with it.

**Live path** (engine/voice/, operator's points):
- **Sentence-level streaming:** the first sentence plays while the rest is synthesised.
- **Tags as Claude writes them,** passed through unchanged.
- **One rule:** a sigh or breath tag never opens a line. It moves after the first word, because the model stops after 0.3 s otherwise. Measured in the port and in the reference implementation.

**As built** (engine/voice/README.md):
- **The opening rule was adjusted on measurement.** A tag after one short word still stalled in 7 of 9 runs. So the tag goes:
  - after the first word only when it ends in punctuation;
  - otherwise after the second word;
  - and a short tagged opening joins the next sentence.
- **The worker guards against the rest:**
  - a stalled tagged line is retried with new seeds, then rendered without tags;
  - each line's length is capped, after one laughter line ran 23.9 s.
- **Measured** (research/voice/report.md, "The live path"):
  - first audio: median 1.42 s;
  - whole live stack with the face page: 11.46 GB peak.
- **Confirmed** (operator, 2026-12-01): the measured rule stands; Kokoro stays as the fallback; CosyVoice is skipped.

**To change:** a new operator decision. The face window then goes back to engine/output/tts.py (Kokoro).

## V2. The measurement harness lives in research/voice/harness/; no lint allowlist (operator, 2026-12-01)

**Moved:** the candidate adapters, the test texts and the runner, from engine/voice/ to research/voice/harness/, following research/harness/.

**Why:** they evaluate outside models. Their test lines and the models' controls carry affect words, and spec §7.4 keeps those out of the engine. The label lint is not given an allowlist.

**Stays:** the measurement tools in tools/voice/, which contain no such words.

**Kept out of the engine as well:** the live path in engine/voice/ holds no affect label. It passes Claude's tags through as text and knows only the two sound tags its one rule needs.

**To change:** a new operator decision.
