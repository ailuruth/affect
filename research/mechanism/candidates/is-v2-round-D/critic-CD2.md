# IS-v2 round D, critic CD2: D3, D4, D5, D1 (machine learning, training on Seamless, the Mac, months of online learning)

Critic CD2, written 2026-12-01. I designed nothing in this competition and critiqued nothing in it before. I wrote only this file.

**Read, binding:**
- round-D/00-brief.md;
- problem-internal-state-v2.md (all decisions, in particular the sixth and the decision on report 24);
- brief.md (Principles 1–10);
- constraints.md (with the 2026-12-01 annotations);
- round-A/00-critic-brief.md (its REPLACEMENT PROCEDURE, which I follow);
- round-B/00-brief.md §3 item 3 (the converged repairs);
- candidates.md, "IS-v2 round B" and "IS-v2 round C" with the round-C shared findings;
- round-B/comparison-for-operator.md (report 24 as offered), §2.4–2.5, §3.4–3.5, §5.4–5.5, §7 (a)–(k);
- notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md.

**Reviewed in full:**
- D3-living-learner-memory.md, D4-held-acts-ledgers.md, D5-resonant-core.md, D1-reaction-need-ownership.md.
- Their B parents: B3, B4, B5, B1. I read the parents' core sections and checked each D's "what changed" table against them.
- The parents' round-B critiques, the sections on each: critic-CB2 (B3, B4, B5), critic-CB1 (B1, B3), critic-CB3 (B1, B4, B5).

**Also read:** notes/behrouz-2025-titans.md and notes/behrouz-2025-nested-learning-hope.md, for D3's prior art.

**Tags.**
- [scratch]: a small numpy check I ran under /tmp/claude-0/cd2/ (scripts d1_corr.py, d1_corr2.py, d3_rls.py, d4_live.py, d5.py). The numbers are quoted where used.
- [mem]: from memory, not checked in the repository.
- [note]: read in a repository note.

**Procedure.** For each design, in the sixth decision's order:
1. strongest form;
2. objections, each with a repair, and what the design cannot express;
3. novelty;
4. cost, as a note.

Then the round-D question for that design: does it beat its B parent as critiqued in round B, and did each graft earn its place? I also check K9, Principle 6, no labels below Claude, the exact zero, the bond-intake repairs, and whether report 24 §7 (a)–(k) are honest switches. No scores are averaged. At the end I name one most original design and a close second, list fatal objections (there are none), and give the next deeper step for each design.

---

## Findings shared by all four (stated once)

**X1. What Seamless can and cannot train, the same for every design.**
- **Sessions are short.**
  - 5,098 sessions of about an hour, cut into 2–10 min interactions.
  - About 2.4 sessions per person on average: 10,196 person-sessions over 4,284 people [derived from the GPU note's table].
  - The only long "lives" are V00's 195 repeat actor pairs and V02's familiar sequences.
  - Every mechanism slower than about an hour is innate in form and set by living. That holds for D3's levels 3–4, D4's days-long ledger and bond refill, D5's drones beyond 1 h and its keys, and D1's slow facets and potentials.
  - All four say so. None claims otherwise, and I count that in their favour.
- **Meta's face encoder is unreleased**, and the released face features cover only part of the hours.
  - All four re-run the live reader (MediaPipe blendshapes, head pose, gaze) over all video. That is the right call: it gives sensor parity between training and living.
  - The cost is set by **decoding 4K video**, not by the tracker. All frames are decoded at 30 fps, even when sampling at 15–20 fps. That is about 8.8 × 10⁸ decoded frames per pass [derived: 8,130 stream-hours × 3,600 × 30].
  - The designers' extraction figures differ by 5×: D5 ≈ $240, D4 $200–600, D3 $300–600, D1 $400–900.
  - My estimate is about 2,500–4,000 CPU-h, or a few hundred NVDEC GPU-hours, plus moving about 27 TB [mem: CPU 4K H.264 decode ≈ 60–100 fps per core]. That is **≈ $300–800 and one to two weeks of wall clock**, dominated by data movement.
  - *Repair, for all:* one shared extraction, run once on a VM near the Hugging Face host, used by whichever design is chosen. D1 already says "shared by every design that adopts it".
- **Partner-specific effects cannot be separated from listener consistency on the naturalistic graph** (K10; constraints.md).
  - Every design's per-person machinery is identified only on the improvised graph or by living: K_j, the per-person bond components, ΔS_him, D5's shadow offsets, and D1's person kernels.
  - Each design's population priors for these should be fitted on the improvised 2-core, then shrunk. None says which graph it fits K₀ or K_pop on.
  - *Repair:* state it, and report K₀ fitted on both graphs.

**X2. Costs against the GPU note.**
- The note's plan for a 50 M-parameter SSM with a fused scan is ≈ $7–22 per full run (4–12 A100-h at 30 Hz, 5 epochs).
- All four designs cost 10–50× that. In each case the reason is a **sequential custom operation that does not run as a parallel scan**:
  - D3: meta-gradients through about 1,100 inner updates per interaction;
  - D4: a slot recurrence with top-k recruitment, transports and analysis-by-synthesis;
  - D5: 766 sequential rotation rounds per course step ([scratch], below);
  - D1: stiff mass action with gather and scatter.
- The third decision allows more "for the main model if justified", so none of this is a reason to drop. But each design's per-run figure assumes a fused kernel that does not yet exist, and several assume throughput I think optimistic (per design, §4).

**X3. Randomised-instrument estimation: use the propensities you log.**
- All four log the propensity of every randomised act: onset and backchannel jitter, draft draws, release lotteries. Given the logged propensity, **every** event is a randomised comparison.
- So inverse-propensity or doubly-robust estimators over all events are unbiased and far more efficient than restricting to a window [mem: standard IPW].
- D4 already uses the centred treatment d̃ = R − p, which is the right form. D3's "near-threshold" restriction (R15) throws away almost all events.
- **Liveness tests also need context-conditional base rates.** A replay is hard to tell from a partner exactly in the contexts where the agent's probes are made (pauses, his monologue). Two of the four designs' liveness numbers are optimistic for that reason ([scratch], D4 and D1 below).

**X4. Exact claims in floating point.**
- Several properties are claimed "exactly", and their unit tests are written that way:
  - D4: the nightly ledger audit must be 0 "to float precision";
  - D5: Markov invisibility is "bit-identical in float64";
  - D3 and D1: re-deriving consolidated state after a deletion (switch k) by re-running nights.
- Each needs deterministic numerics. Float scatter-adds with atomics, as on GPUs and Metal, are order-dependent.
- *Repair:*
  - keep conserved masses in fp64, or in integer fixed-point units, with compensated summation of exits;
  - use segmented, order-fixed reductions in any code path that must re-run bit-identically;
  - keep a fixed random seed per night, which D3 already does.

**X5. Prior art the designs should name.** D3's "mood is the momentum of test-time learning" sits next to two papers the repository has read:
- Titans' momentum of surprise, S_t = η_t S_{t−1} − θ_t ∇ℓ [note: behrouz-2025-titans];
- Nested Learning's levels updated at different frequencies, with a slow momentum [note: behrouz-2025-nested-learning-hope].

D3 does not cite either. What D3 adds beyond them is real (below), but the comparison belongs in the file.

---

## D3, the Rheological Learner (parent B3; core A4 × F5 × F3; grafts from C10, C7, C11, C5, C1, B1)

### 1. Strongest form

**What it makes possible that nothing else here does.** It is a continual learner whose weights obey one material law at every time scale. Every update splits exactly into two parts that sum to it:
- **being moved**: the projection of the trial strain onto the guard's spectral ball;
- **being changed**: the singular-value soft-threshold of the same strain.

Together they are a Moreau pair. What a level cannot hold is delivered as force into the next slower level's momentum, with a conservation factor. The consequences, all from one operation:
1. **A slow mood is made of the fast breaks that fed it, and keeps their content.** The flux U carries its direction. Test H6 checks this.
2. **Persistence depends on how large a change was, not on its age.** P3 gives survival (1 − q(m))^N, a function of size and of the count of later opposing drives, not of time.
3. **Duration counts only when it leans hard.** Norton creep, with exponent n = 6: a load at 0.8 of the guard held for 30 nights sets 360 times more than a load at 0.3.
4. **A fight and a larger reconciliation leave nothing behind.** This is the return-point property of the nested elements.
5. **Every fast level's deviation is exactly bounded** by its transfer surface.

Two further parts:
- Ripening hindsight recall, with censored targets, gives expectation over days that is **recalled from her own lived futures** with provenance. The same entries become the snippets Claude sees.
- Liveness, per-person facets and load sharing complete the bond.

**As an ML object**, RLS is a **continual-learning optimiser step** that could be used outside emotion:
- a fast-weight update whose irreversible part is the proximal map of the nuclear norm;
- each element's elastic strain bounded by its guard, and each level's whole deviation bounded by its transfer surface;
- forgetting by size rather than by exponential decay.

No optimiser or TTT layer I know has that split [mem].

**Gaps I fill in its favour:**
- (a) The block return (16 situation blocks, radial Frobenius) is already the same Moreau decomposition for a block-diagonal ball. So if the spectral return never trains, the core survives at block resolution. D3 says this; it should be the headline fallback.
- (b) The censored-hindsight target is not only bias-safe. It is the classical **Monte-Carlo-with-bootstrap-on-the-input** estimator, so no fixed point of the model's own predictions can form. That is the correct fix to CB2 O4, stronger than the continuity prior CB2 asked for.

### 2. Objections, each with a repair

**O1. The top-r spectral return does not keep P1's bound when more than r singular values exceed the guard.** Serious for the claim; not fatal.
- Step 4 takes "the top-r (r ≤ 8) singular triplets" and shrinks only those. If the whitened trial strain has more than 8 singular values above 1, the residual elastic strain still has norm above 1.
- [scratch] With 16 singular values above 1 (top 3.0, linearly down to 1.5), the top-8 return leaves ‖Z̃*‖₂ = 2.20. With 40 above 1 it leaves 2.69. P1 asserts ≤ 1 + τ.
- **When it happens:** a broad, many-direction surprise. Examples are a person change, the session start after a gap, or a calibration jump. The momentum S, a full 198 × 128 matrix, then delivers a high-rank push.
- The transfer surface (step 7) has the same truncation, so P1's "no fast level can be further from the slower one than its transfer surface, ever" fails in the same case.
- *Repair (any):*
  - after the top-r return, run one more power iteration on the residual. If σ̃_{r+1} > 1, either raise r adaptively (bounded by a cap), or scale the residual radially (Z̃* ← Z̃*/max(1, σ̃_{r+1})), which keeps the bound and is still 1-Lipschitz;
  - or make the block return the default everywhere it can be: it is exact for its ball at any rank.

  The repair keeps the core. Only the "exact" wording needs care until it is in.

**O2. Meta-gradients through about 1,100 inner updates per interaction are high-variance, whatever the return map does.**
- P2 is right that projection and soft-threshold are firmly nonexpansive for a fixed guard. It is not the main risk.
- The inner loop also contains:
  - the momentum (expansive up to 1/(1 − β));
  - the Kalman gain;
  - guard hardening that depends on the input (P2 covers fixed Γ only);
  - FADE's springback trace.
- Learned-optimiser and long-horizon meta-learning work reports chaotic, exploding meta-gradients at horizons of hundreds to thousands of inner steps, even when each step is well behaved [mem: Metz et al. 2019, "Understanding and correcting pathologies in the training of learned optimizers"].
- [scratch] Firm nonexpansiveness held numerically with a fixed guard (ratio 0.20). With a guard hardened along the yield direction it also stayed contractive in my one test (0.26). That is one case, not a proof.
- *Repair:*
  - meta-learn the rule's gate constants by **truncated or persistent evolution strategies** [mem: Vicol, Metz and Sohl-Dickstein 2021, PES], as D3 already does for the night gates;
  - keep backprop only for the trunk, keys and readouts (phase A) and for the short-horizon gates;
  - clip meta-gradient norms per interaction.

  The go/no-go D3 states (finite gradients over 1,000 phase-B′ steps) is well posed and cheap. It should be run first on a 1 % slice, for the block return as well as the spectral one.

**O3. The slow tiers are honest but almost untrained, so they will predict continuity for months.**
- At the relationship scales (26 min to 1.2 days), a Seamless life gives lived share φ = 1 − e^{−sU} ≈ 0.25 at U = 1 h for 1/s = 3.5 h. The censored target is then mostly the measured retention F̂_{t+U}(s), which is close to an **input** of the keys.
- The slow tier therefore learns "the future at this scale resembles the recent past at this scale" and little else. That is unbiased, but it is only continuity until months of living ripen the bands. D3 states this limit (§16.2 items 4, 8).
- *Repair:* weight the L^cens loss by φ (the lived share), so unlived tails teach nothing rather than "continuity". Report the developmental clock A_t from the first week, so the operator can see when slow expectation starts to come from her own life rather than from W⁰.

**O4. R15's "near-threshold randomised events" estimator wastes the instrument.** Minor; easy.
- Every timing tick's action is randomised given its logged hazard h. So the counterfactual Δι̂(o) can be estimated by inverse-propensity weighting over all ticks (X3).
- Restricting to |u − h| < ε_rd keeps only a fraction 2ε of ticks. The "200 randomised events per option" threshold will then take weeks for rare options (laugh, gaze-away).
- *Repair:* IPW or doubly-robust estimation with the logged h, clipped propensities (h ∈ [0.02, 0.98]) and per-option effective sample size reported. The causal claim stays exactly as it is.

**O5. Ossification at the top over months.**
- The self level's transfer surface is the innate cap Π_max, and the excess is "discarded and logged, never stored". Once Π⁴ sits at the cap along some direction, further change in that direction is lost, while the opposite direction still moves it.
- Over years, a self that has been pushed hard in a few directions becomes asymmetrically fixed.
- Guard hardening plus shakedown (S6) can also stop plastic flow at level 3 for a long relationship's recurring material, leaving only creep.
- *Repair:*
  - shrink the nightly budget R_self as ‖Π⁴‖ approaches Π_max (a soft cap), so the approach slows instead of clipping;
  - ship a very slow level-4 Armstrong–Frederick recovery (months to years) as a switch beside b₃;
  - monitor the per-boundary yield frequency (D3 lists it) with an alarm when level 3 stops yielding for a month while its error stays high.

**O6. The 𝒳 store fills in about three months.**
- Writes happen at the 98th percentile of a per-tick score, plus every level-2 → 3 crossing, plus every 10 min of presence. At 10 Hz that is up to about 720 entries per hour of presence; 3 h a day reaches 200 k hot entries in roughly 90 days.
- Demotion by wiping-out and an ANN index are named. Ripening at night grows linearly with the store.
- *Repair:* write by event (per yield, not per tick above a percentile); cap the hot store per person; measure night duration at 200 k entries before deployment (D3's item 6 already asks this).

**O7. Prior art not named (X5).**
- Titans has momentum of surprise with input-dependent η_t, θ_t and forgetting α_t. Nested Learning has multi-frequency levels with slow momentum, and warns that plain momentum forgets the old gradient subspace within about 43 steps [note].
- *Repair:* cite both, and state D3's additions against them:
  - the Moreau moved/changed split;
  - persistence by size with guards that harden and recover;
  - flux into the next level's momentum with conservation;
  - censored hindsight for the slow tiers.

  These are real additions. The momentum itself is not new.

**O8. The cost is optimistic by about 2–5× (see §4).**

**What D3 cannot express** (beyond its §16.1, which is honest):
- **Holding without showing.** There is no restraint variable and no "held back" composure with a price. D4 has it; D3 has only moved-but-not-changed.
- **Quantities that belong to the pair.** The ghost is her model of him, not a joint state.
- **Rhythm and entrainment as state.** Timing is a hazard readout, not an oscillator that locks.
- **A mood that flips and holds without input** (stated).
- **On today's avatar, her own body in live mood** is thin (stated; R8).

### 3. Novelty

- **New at the level of an operation:** the Moreau split of a fast-weight update into a projection (moved) and a nuclear-norm proximal step (changed), with guards that harden and recover, creep, and an upward flux into the slower level's momentum with a conservation factor. "Slow moods made of fast breaks, carrying their direction" is the new consequence.
- **Borrowed:**
  - computational plasticity: return mapping, consistent tangent, Iwan and Preisach elements, Norton creep, Melan–Koiter shakedown [mem: Simo and Hughes];
  - SVT as the nuclear-norm prox [mem: Cai, Candès and Shen 2010];
  - Titans' momentum and Nested Learning's levels [note];
  - Laplace time cells (F3);
  - C10's ripening recall.
- **Closest earlier candidate:** B3. D3 adds:
  - the closed loop between momentum and yield (B3 added flux to the slower level's displacement);
  - the Moreau statement;
  - creep in place of fatigue and spin;
  - censored targets.

  F5 (hysteron memory) is the next closest.
- **Useful on its own?** Yes. It is a candidate continual-learning optimiser that could be tested on standard continual-learning streams without any emotion. That is the sense in which it is "attention-level".

### 4. Cost (a note)

**Training.**
- D3 plans phase B (2.8 GFLOP per tick × 2.93 × 10⁸ ticks × 2 epochs ≈ 1.6 × 10¹⁸ FLOP) at 2–5 % of the A100's **bf16** peak, 6–16 TFLOP/s. That gives 30–75 h, and its arithmetic is consistent [derived].
- But the work is partly fp32 power and subspace iterations on 198 × 128 matrices, Kalman writes and per-element guard algebra, with batches of about 16 lives per GPU (CB2's memory figure).
- A realistic effective rate is 1–4 TFLOP/s. The A100's fp32 CUDA-core peak is 19.5 TFLOP/s, and TF32 tensor cores help only the larger products [mem].
- So phase B is more like 110–450 A100-h, and **a full run more like $400–1,500** than $150–340. That is within CB2's earlier range for B3 and well under any limit that matters.
- The ES for night gates (24 antithetic pairs × 6 generations of full nights over multi-session lives) is forward-only and cheap, as stated.

**M1.**
- 0.22 GFLOP per tick ≈ 2.2 GFLOP/s, dominated by about 200 small kernel launches. 8–25 ms per 100 ms tick is plausible.
- 0.7–1.0 GB by day and 1.5–2.5 GB at night, against the 3 GB allowance and the 12 GB stack.
- The night is 60–150 TFLOP. The M1 Pro's GPU fp32 peak is about 4.5–5.2 TFLOP/s [mem], so at 20–30 % efficiency the arithmetic takes about 1–2 min. D3's 25–45 min total is conservative.
- **Runs on the M1: yes.**

### 5. Round D question: does D3 beat B3 as critiqued in round B?

**Yes, clearly.** Every objection from CB1 and CB2 has a numbered response, and most are changes.

| B-critique objection | D3 response | Verdict |
|---|---|---|
| CB2 O1, live mask train/live mismatch | R8: mask in meta-training (own efference always, avatar mask in half of lives), π ≈ 0.05 own-efference term, narrowing stated | answered |
| CB2 O2, degenerate guards and gradients at init | R9: low-rank closed-form guards, power-iteration yield test, consistent tangent, block return first, yield-rate prior floor | answered (my O1 is a new issue in the repaired form) |
| CB2 O3, the night is not differentiable | R10: ES for night gates, surrogate night with A-GEM and straight-through | answered |
| CB2 O4, slow tiers bootstrap on themselves | R11: censored hindsight targets, no bootstrap, slow constants hand-set and swept on V00 | answered, better than the repair asked (my O3 narrows what it buys) |
| CB2 O5, exact zero vs need history | R12: exact zero per route; f0/f1 switch; test per setting | answered |
| CB2 O6, artifacts made permanent | R13: low-confidence chunks elastic only; two-night quarantine with retelling; snapshot; second face suspends | answered |
| CB2 O7, too many plasticities, two unbounded | R14: spin and fatigue removed; FADE clipped; Kalman on new tokens; no distillation into Φ³; signed hardening ships off | answered |
| CB2 O8, timing pull reads correlation | R15: randomised events | answered; my O4 makes it efficient |
| CB2 O9, weak instrument | R16: perceptible acts; F < 10 falls back | answered |
| CB2 cost | R17: recomputed, $150–340 | partly (my §4) |
| CB1 O1, replays feed the bond | R1: sequential liveness, switch b0/b1/b2 | answered |
| CB1 O2, slow accumulation underweighted | R2: creep; H5 | answered, with a material law rather than an accumulator |
| CB1 O3, stranger contagion zero | R3: ω_floor ≤ 0.1, switch d | answered |
| CB1 O4, the pull may go quiet | R4: echo/answer split, s_ans | answered |
| CB1 O5, one broad smile fills | R5: per-channel saturation, facets | answered |
| CB1 O6, bistable mood | R6: narrowed, kept as a limit | partly (stated) |
| CB1 O7, relationship → self | R7: switch c, age guard, water-filling budget, undo | answered |

**Grafts: did each earn its place?**

| Graft | Earned? | Why |
|---|---|---|
| B1's liveness, sequential | yes | closes the one serious affective gap in B3; a few hundred floats |
| C10's ripening recall + censored targets | yes | removes the slow-tier bootstrap at its root; gives clock-keyed anticipation without Claude's tags; provenance for snippets. It costs about 280 MB and nightly ripening (O6) |
| C7's event structure (events as yields, cascade depth, retelling) | yes | maps one-to-one onto level-1 yields at almost no cost. Retelling is the most useful artifact guard in the file |
| C11's water-filling budget | yes | shown to be the same return with a raised threshold; gives §7(c) a dial for the cost of a sort of 8 numbers |
| per-person facets | yes | channel-specific satiation and grief distinct from loneliness |
| load sharing | yes | one bounded leak factor |
| C5's strain aging | neutral | ships off; harmless bulk; a reasonable switch |
| C1's flow-gated recall depth | marginal | one logit term; plausible, untested; keep as an ablation |
| C10's need-free reading | yes | removes a channel by which deficit could bend reading |
| C9's germination as a test | yes (test only) | no bulk |

**Checks.**
- **K9:** met.
  - Claude gets the transcript, the clock and ≤ 3 verbatim snippets; drafts are chosen by her own-words likelihood.
  - The `<expect>` and `<resolve>` tags are new fixed prompt text and are correctly listed as an operator-approval item (Q36). D3 runs without them.
- **Principle 6:**
  - the pull is restricted to timing and gaze, linear in D̃ and zero when events are closed;
  - drafts never score his reaction;
  - the rate identity holds per facet, and under e1 is stated as raised.
- **No labels below Claude:** met, with one small point.
  - The resting anchor is estimated "while he listens to neutral content (her non-affective turns, by her own word channel's neutrality)". If "neutrality" is a judgement of affect from words, that is a small affect classifier.
  - *Repair:* choose anchor frames by listening, low head motion and no laughter, as D1 does.
- **Exact zero:** met per route by the relay hysteron; f1 is a stated exception.
- **Bond-intake repairs:** all present:
  - his warmth read through her synergies;
  - per-channel saturation;
  - presence × liveness;
  - computed before the need moves the state, need-free;
  - echo masked;
  - zero at his resting anchor, scaled by his range;
  - echo always excluded, answers at s_ans.
- **§7 (a)–(k):** all are switches. Each setting's effect is stated. (e)'s "leak" is honestly said to raise the ceiling. Meta-training randomises the switches, so none needs retraining; that is a good ML choice.

---

## D4, Held mass (parent B4; core F4 × A6 × P2; grafts from C4, C5, C1, C7, C11, C9, C8)

### 1. Strongest form

**What it makes possible that nothing else here does.** One conserved, provenance-resolved quantity, held mass, moves between about 64 half-started acts (fast) and a keyed ledger of pending business (minutes to weeks). It leaves only through four booked exits: shown, answered, let go, spilled. So:
- **What was held is found again by content days later**, and is discharged by the nearest act that would complete it ("the smile after the sentence"; "saying the unsaid thing").
- **Holding has a price and a signature without any new variable.** Held stress is the triangle defect of opposing pushes on an effector, ½(Σ‖φ‖ − ‖Σφ‖) ≥ 0. It never appears in the shown output, and it sets stiffness, tremor and how far he can move her.
- **Release from a healed hold is all-or-none**, and re-release follows a power law, (1 + t/θ₀)^{−b_h/ε_r}. Its productivity is the pending mass ("the more she still holds, the longer the giggles").
- **Rumination is a bounded loop with gain below one**, with a stationary pending mass in closed form (D2), longer under deficit and shorter with a trusted partner.
- **The release lottery is at once a decision and a logged randomised experiment on him**, and the floor test makes liveness visible: a replay does not stop talking when she starts.

**As an ML object**, HOLD is a structured memory with an exact conservation law and exact provenance. Every unit of slow state can be traced to whether it was hers, his, the pair's, Claude's, or her bond need's. That gives Principle 5 ablations an exact accounting.

**Gaps I fill in its favour:**
- (a) **The floor-yield liveness test is the most perceptible instrument in the round.** A barge-in onset during his speech is something any live partner answers, through even a mouth-only avatar.
- (b) **Two of its central predictions can be checked on Seamless features before any model is trained:**
  - D3's hold-time scaling and Omori re-entry: listener laugh and smile onset amplitude against the log of the preceding stillness, and the decay of re-releases;
  - escrow: smiles displaced by speech appearing at phrase ends more than chance.

  These are cheap, well-posed go/no-go checks, and they bear on the core law itself.

### 2. Objections, each with a repair

**O1. D7's liveness numbers assume a base rate that onsets in pauses will not have.** Serious for the live claim; not fatal.
- D7 assumes p_live = 0.8 and p_ind = 0.2 for "he yields within 1.5 s of her onset", and concludes a replay is rejected after about 3 onsets from a known-partner prior.
- But her onset lottery fires **within a pause**. In a pause, a replay is often silent too: it "yields" by default. The base rate p_ind for an independent source in pauses is plausibly 0.5–0.7, not 0.2.
- And Λ decays toward 0 with a 10-minute half-life, which caps the evidence a replay can accumulate.
- [scratch] At about 3 onsets per minute, with the 10-minute decay, from prior +4:

| p_live / p_ind | Median onsets until a replay reads as not live (L < 0.5) | Mean L for a replay after 30 min |
|---|---|---|
| 0.8 / 0.2 | 3 | 0.00 |
| 0.8 / 0.5 | 17 (about 6 min) | 0.12 |
| 0.8 / 0.6 | 39 (about 13 min); 16 % never within 30 min | 0.53 |
| 0.7 / 0.6 | 99 % never within 30 min | 0.93 |

  A live partner almost never drops below 0.5 in any case. The failure is on the replay side: under "presumed-live", a replay of a known partner feeds for minutes to indefinitely, not about one minute.
- *Repair, keeping the core:*
  - (a) Fit p_live and p_ind **per context** (her onset during his speech, at a pause after his turn end, during her own turn) on Seamless onsets with the causal pseudo-instrument. Weight the evidence by context.
  - (b) Probe where the test has power: a small, logged share of onsets as early starts **during his speech near a turn end**. That is natural overlap, and a replay will not stop for it.
  - (c) Decay Λ toward 0 only in no-probe periods, as D3's ℓ_t does. Do not decay it between informative events.
  - (d) Write D7's numbers as the calibration targets, not as results.

  D4 already lists p_live and p_ind as to be measured (§12 item 2). The repair makes D7 a check rather than a claim.

**O2. The exact zero has a ring-down that D4's "bit for bit" claim misses.** Not fatal.
- D4 states that at P = 0, "behaviour equals the need-free system's, bit for bit, given the same draws". The equations gate bond-provenance **inflow** (J^{bg}, J^{bp} × P), **recharge** (Γ^b = P), **bid opening** (spent bond charge × π), and the tonus readout (× P).
- But bond-provenance **charge already in the slots** when P reaches 0 is still part of c_k. It still enters the release propensity (H2), the pushes (H3) and held stress (H4) until it leaks, releases or retires.
- So for some seconds after satiation, bond-loaded acts can still be released. D5 states this residue honestly ("Markov invisibility"); D4 does not.
- *Repair (either):*
  - multiply the bond-provenance share of c_k by P in H1–H4, so the mass is kept but inert (the same pattern as the tonus gating);
  - or state the claim as "given the present state of the non-bond provenances, the future is that of the need-free system", and measure the ring-down.

**O3. Training the HOLD layer is a long sequential recurrence with discrete parts; the memory plan is not stated.** Not fatal.
- Per stream, the state is about 50 k (slots 9 k, ledger 35 k, mirror, tonus). With 512 streams per batch and an interaction of 2,280 frames at 10 Hz, full BPTT would hold about 5.8 × 10¹⁰ floats of state alone [derived], before activations.
- Stage 3 trains "inside the prior's filtering loop" with a bidirectional 60 s summary, so the horizon is presumably 60 s windows. That is not written down.
- The healing clocks (θ up to 10 min), the ledger and the bond ledgers need longer credit than 60 s. The forward-mode traces of stage 5 cover only the diagonal tonus.
- Gumbel top-k recruitment, the release Bernoulli (pinned in training, so its log-likelihood carries the gradient), the min/clip of spill and the transports' shrink pass are all fine. CB2 said so in round B.
- *Repair:*
  - state TBPTT windows (60 s) with state carried across windows and per-tick checkpointing;
  - since the ledger, healing and let-go constants are innate (D4 §3.3), do not seek gradients through them over hours. Fit what is learned (N̂, the transports' costs, the decoder) within windows, and calibrate the innate constants by D2's closed-loop recipe.

  That is coherent with the design. It should be said.

**O4. Exact conservation in fp32 over months.** Minor (X4).
- The nightly audit "Σ sources − Σ exits − Δ𝓜 per provenance must be 0 to float precision" will drift over 10⁶–10⁷ ticks in fp32 if exits are summed naively.
- *Repair:* fp64 masses and exit ledgers (they are tiny), or integer fixed-point, with the audit tolerance stated.

**O5. A Claude channel that needs new fixed prompt text, not flagged.** Not fatal; a K9 procedure point.
- Claude may write "candor and per-effector hold" that reach β (§10.2). For Claude to emit per-effector values, its fixed instruction must name the effectors and the meaning of "hold".
- That is new constant text (K9; Q36) and needs the operator's approval. D3 flags its `<expect>` tag this way; D4 does not.
- *Repair:* list it as an approval item, and make the inner note and candor optional channels that default to off.

**O6. An affect-word filter below Claude.** Minor; a Principle 1 point.
- The resting anchor uses frames in which "the transcript is neutral (no laughter tokens, no affect words; a fixed lexical filter used only to choose frames)". A fixed list of affect words is a small hand-written affect classifier, even if it is used only to choose frames.
- *Repair:* select anchor frames by his listening, low head and landmark motion and no laughter events (D1's rule). No word list is needed.

**O7. Months: the lexicon stops growing, and merged atoms blur.** Not fatal.
- The lexicon is append-only up to 16,384 codes. After that, his new mannerisms have nowhere to go: the repertoire **ossifies**.
- Ledger merges (same kind, within r_merge) move keys to mass-weighted centroids. Over months, old pending business can end up keyed at averages that no act discharges well, and it is then let go rather than completed.
- *Repair:*
  - retire the least-used codes nightly (with the decoder LoRA refit), keeping the cap;
  - merge only within a kind **and** a provenance, and never across person j;
  - log mean key drift per atom, with an alarm.

**O8. (f) is fixed, not a switch.**
- D4 has no predicted-deficit channel, says so, and does not call anticipation impossible. That is honest. But the brief asks that where a design depends on a §7 item it be a switch, and D4 has only f0.
- *Repair:* an expected-presence demand atom, fed by a clock-keyed presence predictor (D1's X pools, or D3's recall). It would be inert at P = 0 under f0 and allowed to recharge bid acts under f1. That adds one atom kind, no new law.

**What D4 cannot express** (beyond its §14.1, which is honest):
- **Anticipation over hours or days.** Pending business looks back.
- **Slow mood that is not pending business.** The tonus reaches 30 min; days-long colouring exists only as ledger mass and bond deficit, and there is no learned slow prediction.
- **Calm states without movement**, except as composition (stated).
- **Learned structure from his face at long lags** beyond the 8 s kernel (stated).
- **Interoception beyond the motor body** (stated).

### 3. Novelty

- **New at the level of an operation:**
  - HOLD, one exactly conserved, provenance-resolved quantity transported between a fast population of half-started acts and a slow keyed store, with booked exits;
  - held stress as the triangle defect of opposing pushes: output-silent and gain-setting;
  - log-time healing inside the effective hold, giving power-law re-entry from the same law.

  The triangle-defect quantity is simple and I have not seen it used as a state variable [mem].
- **Borrowed:**
  - F4's held acts; P2's ledgered transport; A6's randomised instrument;
  - C4's prestress; C5's rate-and-state healing;
  - Atkinson and Birch's dynamics of action, which D4 itself cites [mem].
- **Closest earlier candidate:** B4. D4 adds:
  - exact conservation (B4 created mass at bids and recharges);
  - loop gain below one;
  - held stress;
  - healing;
  - provenance carried into the slow state as bookkeeping, replacing A6's nightly eigenproblem (a simplification as well as an addition).
- **Is it useful on its own?** As a memory with exact conservation and provenance, yes, for agents with obligations or pending tasks. As an attention-level primitive it is narrower than D5's or D3's: its generality is in the bookkeeping, not in a new way to mix content.

### 4. Cost (a note)

**Training.**
- 4.5 GFLOP per frame (forward + backward + recompute) × 2.93 × 10⁸ ≈ 1.3 × 10¹⁸ FLOP per epoch.
- At 15–40 TFLOP/s effective on one H100 (CB2's figure, adopted): 9–24 h per epoch. 512 streams × 72 tokens × d 256 per step is a reasonable batch for dense work. The overhead is in top-k, transports and the AbS Jacobian.
- **$300–1,150 per main run is plausible.** If release pinning fails (D4's own caveat), budget to the upper end.

**M1.**
- About 1.0 GFLOP per frame at 10 Hz, 8–20 ms, under 0.4 GB.
- The batched draft rollout (about 100 ms) or the distilled readiness head (< 5 ms) answers CB2's latency objection.
- **Runs on the M1: yes, with the largest margin of the four in memory.**

### 5. Round D question: does D4 beat B4 as critiqued in round B?

**Yes.** Every CB2 and CB3 objection is answered, most by a change, and the core is simplified as well as deepened.

| B-critique objection | D4 response | Verdict |
|---|---|---|
| CB2 O1, held branch learns tracker noise | R1: noise floors, landmark mesh, hindsight teacher, go/no-go before stage 4 | answered |
| CB2 O2, pseudo-instrument leaks the outcome | R2: causal ARX innovation, onset residuals, interruptions; bidirectional summary for the ELBO only | answered |
| CB2 O3, weak instrument starves the bond | R3: perceptible treatments only, floor test, per-person prior, shadow mode the first week | answered in form; my O1 shows the numbers need calibration |
| CB2 O4, ledgers saturate | R4: no mass created; let-go on all ages, state-dependent; D2 formula; alarm | answered |
| CB2 O5, Adam, rotating basis, OOD lexicon | R5: Stream-X steps; no eigenbasis; typical-set codes; (d) open | answered |
| CB2 O6, draft latency | R6: batched rollout, readiness head | answered |
| CB2 O7, training gradients | R7: diagonal tonus with forward traces | answered (my O3 asks for the window plan) |
| CB2 cost | R8: adopted | answered |
| CB3 O1, bids at satiation | R9: bids from bond charge × π; recharge × P; tonus × P | mostly; my O2 (slot charge ring-down) |
| CB3 O2, answer share not need-free | R10: z^him has no need input | answered |
| CB3 O3, self-caused answers as strategy | R11: s_ans switch; echo excluded by default; N̂ scope limited to anchors | answered as a switch |
| CB3 O4, "nothing disappears" overstated | R12: conservation law with named exits | answered |
| CB3 O5, rejection raises the cap | R13: e0/e1/e2, stated honestly | answered |
| CB3 O6, two ownership apparatuses | R14: provenance streams, eigenproblem dropped | answered |

**Grafts: did each earn its place?**

| Graft | Earned? | Why |
|---|---|---|
| C4's held stress | yes, conditionally | makes holding computed and gives composure a price. Its reading **of him** depends on whether co-contraction is visible above tracker noise (test 3; open 4). Its role in her own dynamics needs no data |
| C5's log-time healing | yes | gives power-law re-entry and hold-time scaling from the law, testable on Seamless now |
| C1's tracers | yes, and it removes bulk | the eigenproblem, the shadow tonus and the basis rotation are gone |
| C11's escrow | yes | small; the smile after the sentence |
| C9's state-dependent let-go | yes | turns CB2's saturation risk into a bounded, state-dependent rumination |
| C8's hindsight teacher | yes | trains ĥ from what Seamless knows (the future) |
| C7's resumable atoms | marginal | adds up to 36 k floats of snapshots and an interruption detector whose precision is unmeasured (open 9). Keep it behind a switch until that detector is shown to work |

**Checks.**
- **K9:** transcript, clock, ≤ 3 snippets chosen by what she holds; drafts by her release likelihood; ≤ log 3 nats. The candor and hold channel needs an approval item (O5).
- **Principle 6:**
  - long-run intake ≤ refill (D5), in every s_ans setting;
  - N̂ is restricted by default to acts near innate anchors;
  - with every need sated, draft choice equals the need-free choice (subject to O2's ring-down).
- **No labels below Claude:** O6's word list.
- **Exact zero:** O2.
- **Bond-intake repairs:**
  - supply on the need-free path (D6);
  - presence-gated;
  - echo excluded by default;
  - zero at the frozen resting anchor, in his units;
  - warmth as closeness to her own affiliative acts in her decoder's metric.

  The live risk is the liveness calibration (O1).
- **§7 switches:**
  - (a), (b), (c), (d), (e), (g), (h), (k) are switches with each setting's effect stated;
  - (e) honestly notes that refill = leak here;
  - (f) is fixed (O8);
  - (i) and (j) are stated.

---

## D5, the Resonant Core (parent B5; core P7 × F6; grafts from C3, C5, C2, C4, C8, C10, C6, C9, C11, C1)

### 1. Strongest form

**What it makes possible that nothing else here does.** One complex number per pair of modes, the coherence of two damped resonators under a common drive,

  c = 2√(γγ′)/(γ + γ′ − i(ω − ω′)),

is used twice:
- it sets the angle of the exact unitary 2×2 rotation that moves content between the two modes **in each step**;
- its real part, summed and weighted by loudness, is the energy whose descent moves the modes' poles.

So routing and the landscape that moves routing are literally one matrix. From that one object come:
- content exchange whose per-step selectivity is the line width (P1);
- **slow, non-oscillating modes that mix in proportion to how alike their half-lives are** (P2; [scratch] half-life ratios 2, 10, 100 and 360 give |c| = 0.94, 0.58, 0.20 and 0.105, as D5 states). So a one-minute mood and a six-hour mood barely exchange, and persistence itself is moved by the energy;
- an arousal threshold for losing fine attunement, which exists only above a sharpness ηQ > 2 (P4);
- a capture range for entrainment that widens with the partner's loudness (P5);
- an exact input-to-state bound on all content, whatever the tunings do (P3).

**Needs are blocks of the same energy whose coupling mass is their deficit.** At satiation a need is not merely silent but **invisible**: every rotation touching it is the identity.

There is no MLP in the core. Reading him is the transpose of her own bridge, through a Kalman inverse of her own body with her echo inside.

**As an ML object**, SyC-2 is a sequence-mixing layer whose mixing weights come from the **participants' own dynamical properties (their poles)**, not from a query–key similarity, and whose poles are state that the same weights descend. Two contrasts:
- diagonal SSMs (S4, LRU, Mamba) never mix modes within a layer;
- unitary RNNs mix by a learned, state-independent unitary [mem].

It could be tested as a layer on any long-sequence task without emotion.

**Gaps I fill in its favour:**
- (a) Test 1's decision rule is well posed and already includes the repair: if resonance alone falls short, small MLP transducers outside the operation keep the state's law.
- (b) The bimodality monitor of P1 is a cheap, well-posed check that the comb survives training: detunings either coincident or ≥ 3 line widths apart.

### 2. Objections, each with a repair

**O1. Per-step selectivity is real but modest, so routing rests on the flow keeping the comb sharp.** Not fatal; a measurement.
- [scratch] At Q = 32, a pair 5 % off coincidence has |c| = 0.53 and a pair 2 % off has 0.84 (D5's own 1 : 0.51 is the 3:2-versus-near-miss case).
- So per step, consonant and nearly-consonant partners exchange within a factor of about two. The ≥ 3× separation depends on the flow pushing near-misses past three line widths, which is P1's predicted bimodality.
- If training settles at low Q (the "flat comb" failure mode D5 names), every course becomes a damped-mode mixer.
- *Repair:*
  - a Q curriculum that ends above Q ≈ 32 on R1 and R2;
  - the bimodality monitor as a stop rule in stage 2 (if detunings are not bimodal after 1 epoch, raise the roughness weight γ_R);
  - reporting the trained Q distribution per course.

  D5 lists all three ingredients. Making them a stop rule is the step.

**O2. The fixed round-robin chain has a sequential depth of 766 per course step.** Not fatal; it sets both the training cost and the M1 latency.
- [scratch] With P = 384 partials and about 16 active neighbours each (frequency-nearest), there are about 3,400 active pairs. **All 383 rounds contain active pairs, with about 9 each.** Strang doubles that to 766 rounds per course step, each needing a barrier.
- **Training.** A fused per-course kernel keeps the course in shared memory, as D5 plans. The work per round is about 9 rotations × 32 channels, so most threads idle. Reaching 10 TFLOP/s needs a few hundred course instances in flight across the GPU's SMs, which the batch can supply. D5's ×3 risk is the right width.
- **M1.** At about 1 µs per threadgroup barrier [mem], one course step is about 0.8 ms. With about 70 course steps per 100 ms frame (R1 sub-steps, R2, R3, needs, shadow, cross-sympathy) spread over 14–16 GPU cores, I expect **5–15 ms per frame**, not 3–6. Still real time.
- *Repair (optional):* edge-colour the **active** pair graph (at most d + 1 ≈ 17 colours by Vizing's theorem [mem]) and recompute the colouring every N steps. Pairs whose order changes are already at small angles, and D5 shows order effects are O(g³). That cuts the sequential depth about 45×.

  The cost is a small, bounded loss of C¹ smoothness at recolouring times. Keep the fixed tournament as the exactly smooth reference, and measure the difference.

**O3. Test 1's matching is underspecified.** Minor; important because it decides the slot's question.
- "Four arms at matched state size": a Mamba-3 or GRU with about 1 M reals of state has many more parameters than D5's 2.3 M. Matched parameters would leave the neural arm with a tiny state.
- *Repair:* run the neural arms at both matched state and matched parameters, and report FLOPs. State the rule on the stronger of the two.
- The test costs $650–900 and is placed after the choice, as the fourth decision requires. Its result also decides the deployed form (A, B or SyC as one layer inside a neural state). So it should be **the first experiment after the choice**, before any long run.

**O4. Slow strings and keys are identified by nothing in Seamless, and the make is frozen, so learning by living is narrow.** Not fatal; stated in part.
- Drones above about 1 h are an innate log-spaced extension (R4, stated).
- Keys and progressions, attachment, the clock bells and the sp switches are filled only by living.
- The make (U, M_ℓ, transducers) is frozen on purpose. What living changes is tunings, offsets, low-rank adapters, bells, baselines and (juvenile only) Q.
- That gives the best **stability** story of the four: coordinates cannot rotate, content is input-to-state stable, and nothing can catastrophically forget. But it carries the largest **under-learning** risk: after months she may predict him not much better than on day one.
- *Repair:*
  - make next-session prediction gain on V00 chains (FWT on the plastic set alone) a pre-registered acceptance number;
  - if it is small, widen the plastic set with a rank-4 adapter on the bridge M (elastic-anchored, nightly), which still keeps coordinates stable.

**O5. Liveness and the identity sensor carry more than the design says.** Not fatal.
- (b2) needs his contingency with jittered onsets, the draft draw and the vibrato. CB2 already showed the vibrato is not answered. The ±200 ms onset jitter (D5 open 11) must stay unremarkable to him and still identify answers. Those two goals pull against each other.
- The per-person bond components need the identity sensor (outside the core), and misidentification feeds the wrong person (open 15).
- *Repair:*
  - the same context-conditional calibration as D4 O1 (barge-in probes during his speech near turn ends);
  - an identity sensor with an "unsure" output that routes intake to the general component only.

**O6. The belief/motive tag copy doubles part of the state and compute.**
- A = A^f + A^n is exact by linearity. It costs about 0.11 M extra complex numbers and the matching compute in R2 and R3.
- That is worth it only if projection (switch p1) or the wanting vector is used.
- *Repair:* compute A^n only on R2 and R3 (as written) and only while some need mass is nonzero. It is exactly zero otherwise, so it can be skipped.

**What D5 cannot express** (beyond §14.1, which is honest):
- **What the conversation is about**, beyond a linear pluck of a frozen embedding (stated).
- **Content with no rhythm, pitch, envelope or characteristic persistence** (stated).
- **Compositional, deep features of faces and voices** unless test 1 shows resonance carries them.
- **New needs, and changes of her own make** (stated).
- **Recursion about him** (no model of his model of her).

### 3. Novelty

- **New at the level of an operation, and the most attention-like of the four:**
  - per-step exchange weighted by the coherence of the two modes' own poles, applied as exact unitary rotations;
  - with the same coherences as the energy that moves the poles;
  - and timescale-selective mixing of non-oscillating modes by the same formula.

  "Routing equals landscape, per step" is new as far as I know [mem].
- **Borrowed:**
  - Plomp–Levelt roughness;
  - Cayley and Givens rotations; Strang splitting;
  - unitary RNNs;
  - oscillator networks (Large's gradient-frequency networks, Kuramoto, AKOrN) [mem];
  - the common-drive coherence formula, which is standard. D5 verifies it numerically and I confirm its closed form.
- **Closest earlier candidate:** B5, and before it P7 and F6. D5 adds:
  - the per-step identity (B5 had it only on average, CB3 O2);
  - drone selectivity;
  - massless needs (C3);
  - pore-pressure salience (C5);
  - the input-to-state bound;
  - the Kalman inverse.

### 4. Cost (a note)

**Training.**
- 0.53 GFLOP per frame forward, about 2.1 with backward and recompute; 6.5 × 10¹⁷ FLOP per epoch.
- At 10 TFLOP/s, about 18 H100-h per epoch. The main run is about 115 H100-h, **$570–700**.
- With O2's occupancy and CB2's ×3: **$600–2,000 per run.**
- Preprocessing at $240 is the low end of X1. Test 1's arms add $650–900.
- **Programme $2–4 k.**

**M1.**
- 5.3 GFLOP/s, 0.36 GB.
- **5–15 ms per frame by my count (O2)**, against D5's 3–6. Real time either way.
- **Runs on the M1: yes.**

### 5. Round D question: does D5 beat B5 as critiqued in round B?

**Yes, and the central objection is answered by construction.**

| B-critique objection | D5 response | Verdict |
|---|---|---|
| CB2 O1, banded Cayley solve, jumps at re-sort | R1–R2: fixed-order Strang chain of closed-form rotations, C¹ taper | answered (my O2: sequential depth) |
| CB2 O2, frequency learning ill-conditioned | R3: phase-invariant losses first, harmonic-grid init, tunings as state, rest points at low rate | answered |
| CB2 O3, slow register starved by 60 s windows | R4: forward eligibility traces over chained sessions; tied drones; non-identifiability above 1 h stated | answered as far as data allow |
| CB2 O4, draft score phase-dependent | R5: phase-invariant score | answered |
| CB2 O5, per-interaction table as a session code | R6: removed; prior over observables | answered |
| CB2 O6, force read amplifies noise | R7: Kalman/RTS input smoother through her body | answered |
| CB2 O7, weak vibrato instrument | R8: perceptible jitter and draft draw; echo path shrunk below F = 10; switch b | answered in form (my O5) |
| CB2 O8, depth | R9/R15: kept, with test 1 and VAP as a sensor switch | answered as a test |
| CB2 O9, ring-down, aliasing, phase | R10–R12: Markov invisibility, 50 Hz courses, phase wrap | answered |
| CB3 O1, "no attention" and the §0.3 identity | R16–R17: no softmax in keys; common-drive identity | answered |
| CB3 O2, per-step selectivity | R18: exchange weight = coherence | answered (my O1: modest per step) |
| CB3 O3, need-string mobility | R19: μ = 0; descend only their block | answered |
| CB3 O4, "through her body" thin | R20: Π = MM⁺, his tension, G_text, Kalman | answered |
| CB3 O5, replays feed at half rate | R21: switch b with strict b2 | answered |
| CB3 O6, 30-min key | R22: resting anchor and range | answered |
| CB3 O7, needs not descents | R23: Huber fork, linear leak, barrier | answered |
| CB3 O8, depth | R24 = test 1 | answered as a test |

**Grafts: did each earn its place?**

| Graft | Earned? | Why |
|---|---|---|
| C3's massless coupling | yes, essential | a silent need string in a unitary exchange would still absorb content; mass = deficit makes the exact zero structural |
| C5's pore pressure | yes | salience without injection |
| C8's echo inside the Kalman reading | yes | replaces a noisy outside subtraction with a confound-aware posterior |
| C8's privileged teacher | yes | trains the shadow's slow parts from his own run |
| C10's belief/motive split | yes, at a cost | exact by linearity; O6 halves its cost |
| C10's clock strings | yes | anticipation over days with no new mechanism; pinned sources fit the instrument natively |
| C6's G_text | yes | the word channel works from day one |
| C9's release noise as instrument at longer lags | yes | needed for switch (a) |
| C4's tension read from dynamics | yes as a hypothesis | literal for strings; unproven for 4 s of blendshapes (test 12) |
| C2's coherence-gated bells | marginal, cheap | a testable prediction (test 13), little machinery |
| C11's max_tokens; C1's inertia test | yes | no bulk |

**Checks.**
- **K9:**
  - transcript, clock, ≤ 3 snippets from ringing bells;
  - draft draw by phase-invariant ringing (≤ log K nats);
  - max_tokens as an API parameter;
  - the optional unspoken aside needs fixed instruction text, so it is an approval item like D3's tags. D5 should say so.
- **Principle 6:**
  - no loss contains intake or any function of his expressions;
  - the meter is frozen in conversation;
  - C3's ceiling is per component, stated as raised under "leak".
- **No labels below Claude:** met. Seamless arousal and valence are used only as post-hoc probes.
- **Exact zero:** met as Markov invisibility, with the ring-down stated. This is the most carefully worded exact-zero claim of the four.
- **Bond-intake repairs:** all present:
  - cosine to her relief display in the subspace she can radiate;
  - 2σ confidence;
  - per-channel forks;
  - presence and liveness gating;
  - rest anchor and range;
  - echo inside the reading;
  - answers at s_ans.
- **§7 (a)–(k):** all are switches with effects stated. (e) is honest that "leak" raises the ceiling. (g) is left open by construction, as it should be.

---

## D1, the labelled reactor, deeper (parent B1; core P3 × A2 × A6 × F1 × F8/P5; grafts from C11, C1, C8, C10, C5, C7, C9)

### 1. Strongest form

**What it makes possible that nothing else here does.** Her state is a two-vessel mass-action chemistry: her own vessel, and her chemistry clamped to what he shows. Its one law is stated as a theorem (T1): mass action with detailed balance is the cosh-type generalised gradient flow ẋ = N ∂_ξΨ*(x; −Nᵀ∂G/∂x) [mem: Mielke, Peletier and Renger 2014]. Every input enters exactly one slot:
- **mobility (Ψ\*)**: context, attention, fatigue, salience, ownership, a trusted partner's presence;
- **landscape (G)**: needs, potentials, conserved totals;
- **insulated ports**: evidence about him.

So:
- **A context input provably cannot move where the closed state settles.**
- **A need redistributes matter within moieties and cannot create it.** The wanting vector is a closed-form projector, Π = I − Λᵀ(ΛX̄Λᵀ)⁻¹ΛX̄. I checked the algebra.
- **Fatigue lowers the driven level reached in contact but not the ceiling** (T4).
- **Ownership is felt.** Chiral sites route his-handed and mine-handed distress differently while every destination stays label-blind, because one coefficient serves both directions of each reaction (T2).
- **Liveness is chemistry.** A mass-action coincidence correlator computes the covariance of her randomised probes with his innovations. A Goldbeter–Koshland zero-order switch integrates matched-minus-unmatched flux. For any source independent of her acts the drift is strictly negative, whatever the source's distribution.
- **Exact provenance and mean age of slow state** ("this mood is partly his, from yesterday") are conserved tracers.

**As an ML object**, Rx† is a differentiable chemical reaction network with a theorem about where inputs can act: an architecture whose inductive bias is **thermodynamic**. It is the only design here in which "context cannot change the destination" is a property of the operation for every parameter value.

**Gaps I fill in its favour:**
- (a) The learnability go/no-go: after S1, held-out next-frame NLL must be within 10 % of a parameter-matched GRU, with flux entropy above the floor. It is well posed and costs about $45–80 (25–45 A100-h). It is the right first experiment after a choice.
- (b) The liveness calibration is a grid over five constants on synthetic sources, not gradient training. It is cheap.

### 2. Objections, each with a repair

**O1. Switch (a) is written with two opposite conventions.** Serious for the brief's "switches honestly described"; not fatal (a text repair).
- **The equations use s_ans as a discount:**
  - eq. 16′ reads intake from A^h + (1 − s_ans)A^a + (1 − s_echo)A^e, with s_echo = 1 meaning echo excluded;
  - the intake labels use (1 − s_ans)A^a;
  - §11's table says "s_ans = 1 (answers excluded) is B1 … s_ans = 0 feeds answers fully, like B4".
- **The prose uses the opposite convention** (s_ans as the share counted):
  - §A R1: "with s_ans = 0 … her bids are never fed; with s_ans > 0 her bids that are answered feed her";
  - §4.4 (vi): "With s_ans = 0 the B1 guarantee is recovered exactly";
  - §4.5's table: "preference | 0 | … her bids are never fed" and "> 0 | … answered bids feed";
  - §9.5 ablation 1: "with 0, satiation in lively, mutually amused conversation is slower".
- The same symbol in the same file means opposite things. The operator choosing setting (a) from §11 and reading §4.5 would get contradictory effects.
- The other three designs use s_ans as the share counted.
- *Repair:* adopt the share-counted convention, as D3, D4 and D5 do. Write eq. 16′ as A^h + s_ans A^a + (1 − s_echo)A^e, and change the labels and §11 to match. Leave §A R1, §4.4 (vi), §4.5 and §9.5 as they are, since they are already in that convention.

**O2. The correlator's live threshold scales inversely with probe amplitude, and D1 shrinks the probes as it learns him.** Serious; not fatal.
- At quasi-steady state, D1's own derivation gives liveness rising iff k_c⟨Kζ · K*ζ⟩ > k_u⟨|Kζ|⟩ + …. The left side is **quadratic** in the probe and the expiry penalty is **linear**.
- So for probes of typical amplitude A, a partner answering with gain g passes only if g > (k_u/k_c)/A. The "fraction f_ℒ = k_u/k_c of the expected answer" holds at one probe amplitude only.
- [scratch] With k_u/k_c = 0.3 and a 5-minute run, mean ℒ was:

| Probe amplitude A | Replay (g = 0) | g = 0.6 | g = 1.0 (answers fully) | Analytic threshold g* = 0.3/A |
|---|---|---|---|---|
| 1 | 0.01 | 0.80 | 0.96 | 0.30 |
| 0.5 | 0.01 | 0.03 | 0.60 | 0.60 |
| 0.25 | 0.01 | 0.02 | 0.15 | 1.20 |

  At A = 0.25, even a perfectly answering partner drifts toward "not live".
- D1 sets "amplitude per group rises with the kernel's posterior uncertainty" (§3.2). As she learns him, the probes shrink, and **the better she knows him, the less live he looks**. That is the s = 1 objection in liveness form.
- Under "known-partner prior" the start is 0.9, so the failure is a slow slide during long sessions, not an immediate cut.
- *Repair, keeping the chemistry:*
  - make the expiry penalty quadratic in the probe. For example, feed a reference species R at rate k_P(Kζ)² and let it drive U, so both sides scale as A² and the threshold is a true fraction;
  - or normalise the probe feed by its running RMS, a slow enzyme level tracking ⟨|Kζ|⟩, so P has a fixed effective amplitude whatever the kernel's certainty;
  - then add a calibration target to S4: "a partner answering at the population gain keeps ℒ ≥ 0.8 at the smallest probe amplitude used".

**O3. Nightly equilibrium propagation on a driven reactor is biased.** Not fatal.
- EP's gradient formula is exact for systems that settle to a minimiser of an energy [mem: Scellier and Bengio 2017; the repository has a note, scellier-bengio-2017-equilibrium-propagation, which I did not open].
- D1's lived data sit in the **driven** regime (fuel, ports, leaks, NESS), where T1 itself says the flow has a non-gradient part. The nudged relaxation of a NESS is not a descent of G, and EP's estimate is then biased by the non-gradient part [mem: the extensions of EP to vector-field dynamics are approximate].
- *Repair (either):*
  - run EP only on the closed (undriven) relaxation, for the potentials of species whose reference NESS is close to equilibrium;
  - or use the same truncated BPTT that D1 already uses at night for readouts and site keys, with the trust region on the reference NESS. The trust region is the real safeguard either way.

**O4. Training a stiff mass-action network of about 100 k reactions by BPTT has little precedent.** Not fatal; D1's own go/no-go is the test.
- Log-propensities exponentiate learned potentials. ln x for depleted species sends gradients large.
- The "modified Patankar–Euler" integrator is unconditionally positive and conservative, but in its standard form it solves a linear system per step. Its explicit, diagonal variants are positive but not exactly conservative [mem].
- Which variant D1 uses decides whether P0 (conservation), the ceiling b ≤ b^eq and the rate identity hold **in the discrete code**. D1 does not say.
- *Repair:*
  - use a per-reaction flux limiter: scale each J_r so that no reactant goes negative within the substep. That is explicit, exactly conservative and positive, and differentiable almost everywhere;
  - state that the theorems hold for that discretisation;
  - floor log-concentrations at a small ε in the gradient path (D1 already floors labels and ages);
  - clip per-reaction gradient norms.

**O5. Determinism for re-derivation, and kernel availability.** Minor.
- Switch (k)'s "re-derive" replays nights. The fused Triton and Metal kernels with label and age scatter are not written (open 15). GPU scatter-add with atomics is order-dependent (X4).
- *Repair:* CSR-style segmented sums per species (the reaction-to-species incidence is fixed between nights), which are deterministic and usually as fast.

**O6. Growth over months can run into the reaction cap.** Not fatal.
- Up to 32 founders and 32 isomer splits per night, dormancy after 14 days, pruning after a year, a cap of 98,304 reactions.
- An active life can hit the cap within months. Then growth silently stops (ossification), or founders proliferate on noise (D1's open 8).
- *Repair:*
  - make the per-night founder budget proportional to the remaining headroom;
  - prune dormant species at 90 days rather than a year;
  - report species count and flux entropy nightly.

**What D1 cannot express** (beyond §10.1, which is honest):
- **Specific episodic recall inside the chemistry** (stated).
- **Fast temperament change** (stated).
- **Elicitation beyond 32 s** except at the turn level (stated).
- **Ownership of fast feelings** (stated).
- **Rhythm and entrainment as state.** Timing is a learned logit added to VAP.
- **Expected-presence anticipation from words** (stated).

### 3. Novelty

- **New at the level of an operation:**
  - the assignment of every input class to one slot of the gradient structure of mass action (mobility, landscape, port) as a design discipline with a theorem;
  - chiral catalytic sites (origin-selective rates with origin-blind destinations);
  - labelled need pools that record how much fullness came from being answered;
  - a liveness test computed by mass action.
- **Borrowed:**
  - GENERIC and cosh gradient flows (Grmela; Mielke et al.) [mem];
  - Goldbeter–Koshland ultrasensitivity [mem];
  - molecular covariance or correlator circuits, which exist in synthetic-biology and DNA-computing work [mem];
  - Benna–Fusi chains; P3's catalysed reaction step; A2's need energy; A6's instrument.
- **Closest earlier candidate:** B1. D1 adds:
  - the theorem form of the law;
  - chiral sites (CB3's suggested repair, now a mechanism);
  - the correlator;
  - hurt and anticipation;
  - the inducible titrant.

  Against P3, it adds most of B1's provenance machinery plus these.

### 4. Cost (a note)

**Training.**
- The FLOPs are small. The work is memory-bound gather and scatter: about 3.5 × 10¹⁴ reaction evaluations per epoch at 15 Hz with 4 substeps, reading and writing about 100 bytes each including the backward pass.
- That is roughly 8–16 A100-h per epoch with labels [derived], consistent with D1's 50–95 A100-h for S2's 3 epochs.
- **$190–360 per run with the fused kernel; ×3–5 without (D1's own caveat). Programme $1.3–2.0 k.**
- BPTT over 20 s windows needs per-tick checkpointing. Without it, the per-reaction fluxes alone would be about 10² GB per batch.

**M1.**
- 8–24 ms per 15 Hz tick with a Metal kernel. 25–55 ms with multithreaded C, which is tight against 66.7 ms.
- Under 0.7 GB.
- The night is 40–80 min, unmeasured.
- **Runs on the M1: yes, conditional on the fused Metal kernel.** The C fallback leaves little headroom beside the 8.9 GB stack's CPU load.

### 5. Round D question: does D1 beat B1 as critiqued in round B?

**Yes on substance, with one text repair required.** D1 answers more of its critics' objections with mechanism than any other D: liveness inside the chemistry, felt ownership, hurt and anticipation, the titrant, and the aligned horizons. But O1 leaves its most important switch contradictory, and O2 shows the new liveness mechanism partly reintroduces the s = 1 problem in another form.

| B-critique objection | D1 response | Verdict |
|---|---|---|
| CB1 O1 / CB3 O1, s = 1 starves the bond; inert or leaky at 8–30 s | R1: echo/answer/his split; s_ans switch; lag bins to 32 s; relief horizon inside the window; echo.kernel population | answered in mechanism; **contradictory in text (O1)** |
| CB1 O2, LCB liveness cuts intake during his monologue | R2: correlator + zero-order switch holds at low probe power | answered for low power; **O2: slides at low probe amplitude** |
| CB1 O3 / CB3 O2, ownership not felt; labels carry no guarantee | R3: chiral sites; labelled pools; a table of which guarantee comes from where | answered, and honestly reassigned |
| CB1 O4, no hurt, no anticipation | R4: rebuff and cold sensors; expected-presence pools; lateness | answered |
| CB1 O5, need and satiety one pool | R5: inducible titrant | answered |
| CB1 O7, echo mask erases laughing together | R7: AEC, double talk, face-confirmed laugh | answered |
| CB3 O3, the law covers the chemistry, not the identification | R9: liveness moved in; port layer with a stated bound as a constraint on inputs | partly: the IV kernel, R and the ICNNs remain outside, as named |
| CB3 O4, salience into intake | R10 | answered |
| CB3 O5, shared fuel | R11 | answered |
| report 24 cost | R14: about B1's, with fused kernels | answered, conditional on the kernel |

**Grafts: did each earn its place?**

| Graft | Earned? | Why |
|---|---|---|
| G4, a fixed echo kernel (C8) | yes, important | without it, rapport grows into "echo" and starves the bond as the relationship deepens |
| G7, sensor parity (own reader over all video) | yes, essential | train and live sensor match |
| G2, load sharing as catalysis | yes | obeys T1: speeds only |
| G6, need.route switch (C5) | yes | makes the instrumental-strength axis an explicit operator choice |
| G5, belief/motive in closed form (C10) | yes, analysis only | no runtime cost |
| G1, the fill/contest price level (C11) | yes, analysis only | separates fatigue from deficit as a coordinate |
| G3, the recalled label (C1) | modest | a sixth label adds about 20 % to label cost and makes rumination measurable. Keep it if the chiral sites survive their go/no-go; else it is analysis-only bulk |
| G8, max_tokens and break-discard | yes | no state text |
| G9, per-person NMF bases (C11) | marginal | the six shared channels × person slots already give "his laugh, not his gaze". An online NMF beside them is bulk until shown to add held-out intake prediction |

**Checks.**
- **K9:**
  - transcript, clock, ≤ 3 snippets;
  - draft scoring by her own InfoNCE likelihood;
  - max_tokens per fork.

  No new fixed text is needed. Met.
- **Principle 6:** §4.4 (x) and the §4.5 table (under one convention, O1): no value function, no policy optimiser, and the ceiling and rate identity hold in every setting.
- **No labels below Claude:** met. The resting anchor uses listening, silence, low motion and no laughter.
- **Exact zero:** met by titration plus a flat-bottomed V, under every switch except f = forecast, which is stated.
- **Bond-intake repairs:**
  - relief bases in her own soma;
  - insulated sensors;
  - presence × liveness;
  - echo excluded;
  - resting anchor and range;
  - answers at s_ans (O1).

  All present.
- **§7 (a)–(k):** all are switches, and (e) is honest. **(a) is not honestly described until O1 is fixed**, because the file gives both effects for the same setting.

---

## Single most original design among the four: **D5, the Resonant Core**

**Reasons:**
1. **It is the only one whose core is a new content-mixing operation that could stand beside attention.** Mixing weights come from the participants' own poles. The same numbers are the per-step exchange and the energy that moves the poles. Non-oscillating modes mix by how alike their persistences are. Neither attention nor any SSM or unitary RNN I know does this [mem].
2. **Its round-B weakness, per-step selectivity, was answered by construction rather than by addition.** The answer brings testable consequences with it: bimodal detunings, the flooding threshold, the capture range, persistence contagion.
3. **Its exact properties survive the ML scrutiny.** Unitarity of the chain ([scratch]: norm preserved to 10⁻¹²), the input-to-state bound, and Markov invisibility of sated needs. Its risks (depth, sequential latency, under-learning) are measurable, with a stated decision rule.

**Close second: D3.** RLS is a genuinely new learning-rule primitive. Its novelty is narrower than D5's once Titans' momentum and Nested Learning's levels are counted. What remains new is the Moreau moved/changed split, persistence by size, creep, and the conserving flux into slow momentum. Of the four, it is the strongest on learning by living and on stability over months.

D4 remains, as CB3 said of B4, the most original **account of emotion** (what is held, owed and let go), but its operation is less general. D1 has the strongest theorem about where inputs act, but its liveness and its main switch need the repairs above before its strongest form is secure.

## Fatal objections

**None.** Each objection above has a repair that keeps the core idea:
- the closest to structural are D1's O2 (correlator scaling) and D3's O1 (top-r return); both have small, local repairs;
- D4's O1 and D5's O2 are calibration and kernel matters.

All four run on the M1 Pro within the ≈ 3 GB state budget in real time on the evidence available, D1 conditionally on its Metal kernel.

## What remains to do, per design (the next deeper step)

**D3.**
1. Fix the top-r return so P1 holds at any rank: an adaptive r or a radial residual scale (O1).
2. Move the rule constants from long-horizon meta-gradients to PES or ES, and run the finite-gradient go/no-go on a 1 % slice for both returns (O2).
3. Weight L^cens by the lived share (O3).
4. Replace near-threshold estimation by IPW (O4).
5. Add a soft self cap and a level-4 recovery switch (O5).
6. Write events to 𝒳 per yield (O6).
7. Cite Titans and Nested Learning and state the difference (O7).
8. Re-cost at a realistic fp32 rate (§4).

**D4.**
1. Calibrate liveness per context on Seamless onsets. Add barge-in probes during his speech, and stop decaying Λ between informative events (O1).
2. Gate bond-provenance slot charge by P, or restate the exact zero as Markov invisibility (O2).
3. Write the TBPTT plan (O3).
4. Keep conserved masses in fp64 (O4).
5. List the candor and hold channel as a K9 approval item (O5).
6. Drop the affect-word filter (O6).
7. Add code retirement and safer merges (O7).
8. Make (f) a switch with expected-presence atoms (O8).
9. **First, run the two Seamless-only checks** (hold-time scaling and Omori re-entry; escrow at phrase ends) on the extracted features, before any training.

**D5.**
1. Make the bimodality monitor a stage-2 stop rule with a Q floor (O1).
2. Prototype the active-graph colouring and measure its O(g³) difference against the fixed tournament. Measure M1 latency with the full stack (O2).
3. Define test 1's matching on both state and parameters, and run it first after a choice (O3).
4. Pre-register a next-session prediction gain for the plastic set, with a rank-4 bridge adapter as the fallback (O4).
5. Calibrate liveness per context, and give the identity sensor an "unsure" output (O5).
6. Skip the tag copy when all masses are zero (O6).
7. List the optional aside as an approval item.

**D1.**
1. **Fix the s_ans convention throughout (O1).** This is required before the design can be put to the operator.
2. Make the correlator amplitude-invariant, and add the "smallest probe amplitude" calibration target (O2).
3. Replace or restrict EP at night (O3).
4. Specify a conservative, positive, explicit integrator, and state that the theorems hold for it (O4).
5. Use deterministic segmented reductions (O5).
6. Add a headroom-scaled growth budget and earlier pruning (O6).
7. **Run the S1 learnability go/no-go against a matched GRU first ($45–80).** It decides whether the reactor trains at this size at all.

## One line per design

- **D3:** beats B3 widely. It is the best learner for months. The new operation is a Moreau-split fast-weight step. Fix the top-r return and the meta-gradient horizon. Run cost is about 2–5× its estimate. Runs on the M1.
- **D4:** beats B4. Conservation is now exact and the floor test is the best liveness probe in the round, but its numbers assume a base rate pauses will not give. Gate slot charge for the exact zero. Two predictions can be tested on Seamless now. Runs on the M1 with the most margin.
- **D5:** beats B5. Routing equals landscape per step, by construction. The per-step selectivity is modest, so the comb must be kept sharp. Its sequential depth is 766 per course step. Test 1 decides depth and should run first. **Most original.**
- **D1:** beats B1 in mechanism. The s_ans sign is contradictory in the text and must be fixed. The correlator's threshold scales as 1/probe amplitude. EP on a driven reactor is biased. The S1 go/no-go is cheap and decisive. Runs on the M1 with a Metal kernel.
