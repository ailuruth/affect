# Critique of the coupling frame (coupling-round-2.md §1, §7, §8) (2026-11-30)

An independent critic (a subagent that did not write the frame) reviewed it. This file records the critique faithfully, condensed.

## Verdict

**The frame is sound after the fixes below, provided the operator approves both masks.** If he declines either mask, route R carries his face and voice unbounded into the words, the voice, the timing, Claude's transcript and B_T. The frame then fails K1, K4 and K8.

## Findings

**Consistency**
- **π is an uncounted third route H, into timing.** It reads the H-biased decision probability. A steep π can turn a tiny KL into a large timing shift.
- **The per-unit budget is not split across positions.** `<|turn_eos|>`/`<|chunk_eos|>` biases act at up to 20 positions per speaking unit, so the per-turn bound grows with turn length.
- **The reason given for banning the delegate's private text applies to everything.** The layer's words, decisions and prosody carry route R as much as that text does.
- **The agent's own acts are H-caused** (face, laughs, π offsets, turn ends). So "no quantity his face writes enters the residual" is false after one unit, and the "no cache term" claim fails for H effects outside the token stream.
- **F8's no-overlap constraint is a hand-written rule**, and the case of a laugh running into a speak onset is undefined.

**Principles**
- **K4 is violated.** The build core's T-typed parts (L_d, q̂, g, g_o, Λ_V(own), B_T through own acts) read the agent's own words. Those were T because Claude wrote them from the transcript. Now a layer that receives H (and R) writes them. Shadow equality (rule 10) also breaks.
- **K1/Q18 gap.** Biases on `<|chunk_eos|>`/`<|turn_eos|>` change speaking rate, pauses and turn timing, which have counterparts in his speech. A KL bound is not a slope ceiling.
- **K6/K9 gap.** Memory-snippet retrieval may be keyed on B_F.
- **Principle 4 and Q29 gap.** Claude's regulation path (closing g, g_o) and naming are not mapped onto the frame.
- **Principle 10 gap.**
  - The layer's KV cache is a second latent.
  - π, the delegate head and the TTS readout are not derived from the core.
  - Maps from parts no recorded input drives have no innate setting, so the body's drives get no voice in timing or tone.
- **Requirement 3 gap.** Fallback F5(ii), dropping vision, needs the operator's consent.
- **Labels.** Forbid `<|emotion_start|>`/`<|emotion_end|>` and CosyVoice's label path explicitly.
- **Evidence, never reward.** Any online adaptation must read only masked or partner-free signals.

**Is the route-H bound a bound?**
- **The chain rule is correct**, with three conditions:
  - P writes depend only on the shared history;
  - a worst-case per-position accountant clips the biases;
  - his inputs are exogenous only within a turn (K8).
- **KL is computable** if truncation runs over text tokens only.
- **The runtime is not the spec's.** The smooth sampler must be written against C++ `sample_with_hidden_and_token`, including the listen→tts_bos remap, the forced chunk_eos and the length penalty. That is plumbing outside D158.
- **The smooth sampler changes the base layer.** M5 and FDB must be re-baselined on it.
- **The TTS-shift comparison is unsound.**
  - Between input and output lie a 20-layer sampled TTS with a persistent cache, and Token2wav.
  - It mixes a size bound with K2's slope bound.
  - It misses R, because h_last carries his raw prosody.

**What the frame leaves the agent unable to do (not stated)**
- **His face cannot reach the agent's words at all,** though K4b allows conditioning (comforting him because he looks sad).
- **Turn-taking loses its main cues.** Pitch fall and gaze are masked out.
- **Verbal backchannels are late:** onset ≥ cue + U(0, 1 s) + L.

**Rules in disguise**
- **F8's laugh constraint** is a situational rule. It also forbids speaker laughter and speech-laughs.
- **F7** is a typing and plumbing guard, which is allowed.
- **The delegate cost** is allowed only as the operator's budget. RL ordering is a training device, not a motive.

## Required fixes (11)

1. π reads the pre-bias decision probability, or π is counted in the route-H sum.
2. A per-position accountant: Σ per-position KL ≤ ε per unit and per turn. State ε and the timing range it allows.
3. Re-type the agent's own acts as H-influenced (and R-influenced if unmasked). Exclude them from B_T targets and weights and from P-write inputs, using shadow acts where they exist. Or put it to the operator as a bounded K4 relaxation (L27).
4. Put the voice-timing channels caused by the biases (rate, pauses) under the per-expression ceilings, using expected effects.
5. Restate the TTS-shift ledger: a learned output-prosody surrogate validated offline by real second passes; handling of the TTS cache; slope bounds; attenuation before synthesis.
6. A smooth-sampler spec against the C++ sampler, named as plumbing. Re-baseline M5 and FDB on it.
7. Make the frame conditional on both masks. Note that WORLD flattening leaves rate, rhythm, voice quality and laughter in R.
8. Replace F8 with a learned joint laugh/speech onset policy over one vocal channel. Any no-overlap limit is a body or rendering limit, recorded in the audit table.
9. Key snippet retrieval on partner-free state. Map Claude's regulation and naming. Hand the Principle 4/10 residue to the operator.
10. State the costs:
    - no face-conditioned content;
    - lost turn-taking cues;
    - backchannel latency, checked against Seamless onsets;
    - fallback (ii) breaks requirement 3;
    - the drives have no trained voice.
11. Online adaptation reads only masked or partner-free signals. Forbid the emotion tokens and CosyVoice labels.
