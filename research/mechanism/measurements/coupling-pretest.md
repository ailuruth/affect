# Measurement M5: what simple couplings can and cannot do to the frozen MiniCPM-o layer (version 1, draft, 2026-11-30)

**Status:** draft. It goes to critique with coupling round 2 (candidates/coupling-round-2.md §2) before hand-off.

**What it is.** A measurement of a **model**, not of people. It gives reading B's condition 1 for the coupling problem: a number showing where the existing ways of driving a frozen duplex layer from outside fail. It runs before any new mechanism is built.

## 1. Questions

1. Can a state-conditioned **logit bias** on `<|listen|>`/`<|speak|>` move the layer's unit-level speaking rate and turn latency across the human range, without content or voice cost?
2. Can **additive per-layer steering** (D158's write) move:
   - (i) the speaking decision;
   - (ii) the layer's own prosody (pitch, energy, rate of its speech);
   - (iii) the form of what it says (short responsive turns against long ones)?

   At what dose, at which layers, and at what cost to content and voice?
3. Is the layer's behaviour sensitive to **warped rotary phases** (round 2's mechanism β), without degradation?

## 2. Set-up

**The layer.** MiniCPM-o 4.5:
- in bf16 on the training cloud, for the Jacobians and the dose–response;
- and in Q4_K_M on the Mac only for a spot check of the same doses, once M6 says it can run.

**Inputs.**
- **Ideal source:** Seamless train interactions, with the partner's audio streamed in as the user. This needs the operator's amendment for raw audio on the cloud (problem-minicpm-coupling.md §7).
- **Until then:** Full-Duplex-Bench v1's public samples (synthetic pauses, backchannels, turn-taking, interruptions), run as published. ICC and Candor require the operator's decision.
- **Video:** none (vision encoder off).

**Couplings:**
- **(a) Logit bias** b·σ on `<|speak|>` minus `<|listen|>`, b ∈ {−4, −2, −1, 0, 1, 2, 4}.
- **(b) Steering.** For each behaviour direction (speak vs listen at the decision position; short vs long turn; high vs low own pitch and energy), a CAA vector is formed per layer from contrastive train units. It is applied with a coefficient m at layer sets {early, middle, late, all}, with m swept until degradation.
- **(c) Phase warp.** A uniform rate r ∈ {0.8, 0.9, 1.1, 1.25} on token positions, and per-band offsets on planes j = 12–29 (periods about 1–35 s) at |β_j| ≤ ω_j D for D ∈ {100, 400, 1600} tokens. Sinks, BOS, prompt and voice-reference tokens are excluded. This needs the rope change: on the cloud in PyTorch only.

**Readouts, per dose:**
- the share of units with `<|speak|>`;
- turn-onset latency after a user pause;
- the backchannel-like share: speak turns of ≤ 2 words, by word count only, with no lexicon;
- own-speech pitch, energy and rate, measured from the layer's output audio with the engine's own voice-feature functions (§1.2.4);
- **content cost:**
  - the perplexity of its text under a fixed reference LM;
  - ASR word error rate of its own speech against its own text;
  - on Full-Duplex-Bench, its own GPT-4o content score as published, if keys are available;
- **voice cost:** speaker-embedding cosine to the reference voice.

**Fitted test (on Seamless train/val, if raw audio is allowed).** Fit each coupling's coefficient map from a stand-in state (the engine run on the listener's inputs) on train people. Report held-out (val) per-unit listen/speak log-likelihood and onset-position likelihood, against the uncoupled layer.

## 3. Sealed predictions (to be registered as `M.couple_pre.<id>.v1` before any run)

| Id | Readout | Pass | Otherwise |
|---|---|---|---|
| **P1** | (a) moves the speaking share over ≥ the human inter-person range (from Seamless, counted first) with content and voice cost under the noise floor | yes | (a) is limited |
| **P2** | (b) moves the speaking share or own prosody over the same range before the content cost exceeds its noise floor plus 2 SE | yes | **"steering costs content"**: the bottleneck OMC (round 2 α) is aimed at |
| **P3** | (b) changes the short/long turn form before degradation | yes | form is not reachable by additive steering |
| **P4** | (c) changes the speaking share or latency before degradation | yes | phases are not a usable route; mechanism β is dropped |

**The cloud session's predicted values:**
- P1 passes. A logit bias moves the speaking share, and the content cost is small because text follows the decision.
- P2 fails for prosody (steering moves pitch only with voice drift) and partly passes for the decision.
- P3 fails.
- P4 fails: timing moves only through degradation.

## 4. Rules

- This measures a model. Its numbers are not a criterion for ranking cores.
- **Labels:** none. The contrastive steering sets are built from timing and word counts only, never from emotion fields.
- **Data:**
  - Seamless raw audio only on the training cloud, and only after the operator's amendment, with the A13 denylist enforced by the cloud loader.
  - On the Mac, only the Q4 spot check.
  - No data or weights in git.
- **Budget:**
  - cloud: one 80 GB GPU; forward passes only, about 10⁴ units per dose. Its time is stated after a timing run;
  - Mac: within D155's limits, after M6.

## 5. Where to write the result

research/mechanism/results/coupling-pretest.md

## Note added after reading the in-domain work (2026-11-30; notes/steerduplex-2026.md, notes/moshi-emotion-steering-2026.md)

To be folded into version 2 together with the round-2 critique's fixes 7–9:
- **Controls:** random vectors of matched norm. In Moshi these cost nothing, while emotion vectors cost 8–47 WER points.
- **A separability check before generation:** each direction must agree with itself more than with the others. In Moshi a shared arousal component made directions collapse together.
- **Ceilings:** pass real speech through MiniCPM-o's own speech path, to get its achievable prosody range.
- **Further readouts:**
  - completeness (empty or truncated turns);
  - continuing after the partner's backchannel;
  - turn length as a side effect.
- **Event-timed pulses (Chang et al.)** as a coupling arm beside sustained steering: a vector applied for a few frames at an event, then decayed.
- **Predicted values revised:**
  - sustained steering fails P2 for prosody and costs content;
  - pulses may pass for the decision;
  - P3 fails.
