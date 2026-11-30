# Spot-check of coupling-pretest.md version 2 (2026-11-30)

An independent reviewer (a subagent that did not write the spec) checked version 2. Verdict: **not ready**.

## Why

1. **Stage-1 data cannot support the readouts as written.** Full-Duplex-Bench v1's backchannel task needs ICC, and its smooth-turn task needs Candor. Without them only the pause and interruption sets remain.
   - FDB has no video.
   - "Partner holds the floor" means nothing on fixed stimuli.
   - Per-sample shares on short synthetic clips cannot be compared with per-interaction human ranges.
   - The pause clips end 0.02–0.11 s after the last word, so latency is unreadable.
2. **The turn definition is wrong for this code.** `<|tts_bos|>` replaces `<|listen|>` inside a turn, so it marks chunks, not turn starts.
3. **Choices after the seal.**
   - The within-person prosody ranges need stage-2 audio, after the seal.
   - The "single best layer" had no sealed criterion or split.
4. **Underspecified arms and hooks.**
   - Arm F was underspecified: layers, metric M, the Fisher's distribution, prosody targets.
   - Arm P had the wrong sign for interruption (Chang's direction is listen) and an inconsistent trigger.
   - P5 depends on GPT-4o, which was not flagged.
   - The Mac plumbing contradicted D158: there is no TTS hook, and `listen_prob_scale` covers listen only.
5. **No calibration gate with known truth.**
6. **Pass rules not decidable.**
   - "Across Hr" was undefined, and the noise floor and SE were mixed.
   - P4 and P5 had no magnitudes, and P6 depended on S.
   - Predictions such as "passes partly" are not outcomes.
   - Multiplicity was any-pass over doses.

**Labels and rules: clean.**

## Version 3's answers (coupling-pretest.md §1–§12)

| Problem | Answer |
|---|---|
| 1. Stage-1 data | Two stages. Stage 1 reads TOR on the pause set and v1.5 stop and response latency, with no human-range comparisons. Stage 2 (Seamless audio) holds the human-range rows (H1, P3) and V. Video dropped |
| 2. Turn definition | Turns defined by speak-after-listen up to `<|turn_eos|>`, with truncation flagged |
| 3. Choices after the seal | Prosody thresholds in stage 1 use the layer's own dose-0 spread. The layer rule and the parity split are sealed |
| 4a. Arm F | Specified: layers 12–24, scale-aware M, centred full-vocabulary Fisher at text positions, a trust region, and a prosody probe for differentiable J_y |
| 4b. Arm P | Pulses signed by event (listen − speak at interruptions), at a stated 1-unit grain |
| 4c. P5 | GPT-4o readouts only with the operator's key |
| 4d. Mac plumbing | Control-token bias placement stated; Mac plumbing named |
| 5. Calibration | G0: B1's exact logit shift must reproduce the measured speaking share. WORLD-only control added to V |
| 6. Pass rules | One sealed dose per arm; Holm across P1–P6; a single cost test with sealed tolerances; binary predictions |
