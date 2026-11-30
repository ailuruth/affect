# Critique of coupling round 2 (frame, OMC, M5) (2026-11-30)

**Source.** An independent critic (a subagent that did not write the design) checked every id below against the arXiv API. This file records the critique faithfully, condensed.

## Verdicts

- **α (OMC) is a recombination.** The math is correct as stated, but properties 1 (the KL bound) and 3 (content invariance) are unsound in this deployment.
- **The frame has gaps.** Route H, the claim about what reaches Claude, and the plumbing envelope are not answered.
- **M5 is not ready.** It can be after the fixes below. Most of it can run before the raw-audio amendment.

## A. Novelty: prior work the design missed

**Closed-form minimal intervention toward an output target:**
- LiSeCo (2405.15454);
- **FishBack (2605.17231):** the output Fisher metric pulled back through the Jacobian, giving the closed-form steering that reaches a target with the least non-target distortion. It was evaluated on **Qwen3-8B**. It is the closest precedent;
- SAE-TS (2411.02193).

**Null-space constraints:**
- AlphaSteer (2506.07022), NullSteer (2603.22094), Nullify (2610.10655);
- AlphaEdit (2410.02355), SonoEdit (2601.17086, for TTS);
- Representation Surgery (2402.09631);
- primal-dual constrained steering (2608.08383).

**Feedback and control:**
- PID steering (2510.04309, 2506.18831);
- RE-Control (2406.05954);
- LA-LQR (2606.04775);
- 2609.16967.

**State-adaptive vectors:** CAST (2409.05907), SADI (2410.12299), HyperSteer (2506.03292).

**The same domain:**
- **steering emotion in full-duplex Moshi (2610.08887):** only partly achievable, and the shared component cannot be projected away;
- **SteerDuplex (2609.12623).**

**Outside ML.** The formula is the weighted pseudo-inverse of robotic redundancy resolution: Whitney 1969, Khatib's operational-space control 1987, Nakamura 1987.

**What is left untaken:**
- the driver, an external two-sector affective state at a 1-s grain;
- the per-route KL accounting.

That is a new use, not a new operator: one Gauss–Newton step. With the low-rank Jacobian model it becomes a state-dependent mixture of fixed steering vectors, close to the "one linear injection" the operator excluded.

## B1. The frame against round 1's problems

- **Fixed:**
  - two latents and the copy route (D withdrawn);
  - the relation to the build core. One causal fix: when the engine is run on the listener's acts, the state at unit u may use only her acts up to u−1;
  - the feasibility gate;
  - causal timing.
- **Route H's prosody ledger** needs a partner-free voice, which a residual write cannot give without a second pass.
- **Route R** is correctly handed to the operator, but these were not stated:
  - prosody flattening removes the pitch-fall and energy turn-end cues that turn-taking relies on;
  - it leaves laughs, voice quality and rate;
  - the Jacobian net and π read h_u, which is R-typed.
- **Claude:**
  - the fragment fine-tune contradicts "frozen layer", changes the Jacobians, and has no named data source;
  - **F3's bound is false:** a decision KL does not bound word KL, route R also feeds the words, and the K8 loops were not counted.
- **Feasibility:**
  - OMC's cost is misstated: the full A is about 8.7M floats per decode, and the cvec frames are 590 KB;
  - vision-off is a train–runtime shift.
- **The envelope:**
  - the cvec persists ("last frame wins") and applies to every position at every decode site;
  - frames are untagged;
  - there is no logit bias in D158, though it is trivial to add (`listen_prob_scale` exists);
  - the M5 labels (a)–(c) are inconsistent.
- **Missing:**
  - arbitration between the engine's laugh and the layer's speech, and the timbre mismatch;
  - lesions, a definition of "engine-off", and the laugh/silence scoring.
- **α's comparison** must be content cost at matched achieved effect, not matched norm.

## B2. OMC's math

- **The formula** is correct for SPD M and full-row-rank A. But M is unspecified, and residual norms grow with depth.
- **When behaviour is entangled with content (J_y near the row space of J_c), the system is ill-conditioned and v blows up.** That is exactly the regime OMC targets, so OMC helps only where FishBack already does.
- **Content invariance is not meaningful as stated:**
  - at the decision position the next token *is* the control token;
  - the write enters all ~74 positions' K/V and persists;
  - J_c v = 0 is over-constrained for a softmax.

  The fix: centred top-20 logits at text positions only, or a Fisher constraint over the full vocabulary. Invariance then holds only while the top-k and top-p sets do not change.
- **The KL bound is not obtained:**
  - OMC controls a first-order prediction, not the true shift;
  - the decision covers more tokens (`<|turn_eos|>`, `<|tts_bos|>`, `<|chunk_eos|>`);
  - the sampler's top-p cutoff and the listen_top_k early return are discontinuous, so the KL can be infinite;
  - **the K2/K3 chain rule needs per-step conditional KL, and earlier H writes shift the KV cache.**

  **A logit bias gives the decision shift exactly, with no KV effect: it dominates OMC for route H's decision channel.**
- **The Q4 Jacobians** must be measured against bf16 (the same GGUF on CUDA, by finite differences). J must also be predicted from h_{u−1}.
- **The online RLS is unsafe:**
  - y⁰ is never observed;
  - closed-loop identification invites windup and bursting;
  - an underestimated gain overshoots the H bound;
  - its targets depend on H writes, which K4 forbids.

## B3. M5

- **Doses:**
  - σ is undefined;
  - temperature rescales the bias;
  - the speaking share is governed mostly by `<|turn_eos|>` and the length penalty;
  - the CAA coefficient m should be relative to ‖h_l‖;
  - say where the contrast sets come from.
- **Readouts:**
  - perplexity rewards bland output; use context-conditioned perplexity, distinct-n and repetition;
  - define the noise floor (dose-0 variance over seeds, n stated).
- **"≤ 2 words"** is an evaluation definition, not a rule. Count it per turn, with the partner holding the floor, at thresholds 1, 2 and 3, and identically on Seamless transcripts.
- **Human ranges:** name the quantity, role and percentiles. For prosody use **within-person** variation; the inter-person range rigs P2 to fail.
- **Baselines are too weak.** Add:
  - the best single-layer mean-difference vector;
  - FishBack or an SAE-TS-like method;
  - ReFT or LoRA;
  - a direct shift on the TTS input;
  - a logit bias including `<|turn_eos|>`.
- **Before the amendment,** Q1–Q3 can run on Full-Duplex-Bench v1 audio (synthetic voices, stated), with human ranges from local Seamless features.

## Required fixes

1. **Route H exact and residual-free:**
   - a logit bias on all control tokens, with the KL computed post-sampler (or the sampler smoothed for control tokens);
   - an additive shift on the TTS conditioning after Qwen.

   OMC is restricted to route P, and property 1 is dropped.
2. Rewrite F3: per-token word divergence by the chain rule, with routes R and K8 counted.
3. A scale-aware M per layer, a trust region, per-layer norm caps, and an ill-conditioning fallback.
4. c only at text positions, control tokens excluded, centred top-20 logits (or Fisher).
5. Remove RLS, or make it attenuate-only and excited only from P, with y⁰ estimated.
6. Tag frames by decode site and position, state the schedule, and budget CPU, memory and socket cost.
7. Add α's prerequisites to M5:
   - principal angles between the row spaces of J_y and J_c;
   - the linearity range;
   - predictability of J_{u+1} from h_u;
   - Q4 against bf16 Jacobian cosine.
8. Fix M5's doses, readouts, ranges, baselines and backchannel definition.
9. Measure the cost of video-off and of prosody flattening on turn-taking, for the operator's decisions.
10. Cite the prior work, and narrow α's claim to "a new use".
