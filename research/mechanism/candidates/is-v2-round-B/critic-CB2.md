# IS-v2 round B, critic CB2: B3, B4, B5 (machine learning, training and the Mac)

Critic CB2, written 2026-12-01. I designed nothing and critiqued nothing before this file. I did not open any other round-B critic file.

**Binding procedure:** round-B/00-brief.md §3–4 (row CB2), and the REPLACEMENT PROCEDURE of round-A/00-critic-brief.md, which overrides the scoring and ranking at its top. Also binding: the decisions in problem-internal-state-v2.md (second to eighth). For each design, in order:
1. strongest form;
2. objections with repairs, marked FATAL only if no repair keeps the core;
3. novelty;
4. cost last;
5. does the cross-breed beat its core parent as critiqued in round A?

**My angle, on top of the procedure:**
- Will it train on Seamless? That covers the data it actually has, the losses, identifiability, gradient flow through the novel operation, stiffness and kernel needs.
- Is the GPU-hour and dollar estimate credible?
- Does it run live on the M1 Pro within about 3 GB, in real time, next to the rest of the stack (8.9 GB measured)?
- Do online learning and the nightly consolidation stay stable over months (forgetting, loss of plasticity, drift)?

**References checked:**
- notes/gpu-cost-and-mac-inference-2026.md ("gpu-cost note"): prices, throughput planning rules, Seamless size, M1 Pro bandwidth;
- notes/sweep-2026-12/SYNTHESIS.md ("SYNTHESIS");
- the parents and their round-A critiques: A4 with critic-C7, critic-C11, critic-1, critic-2; F4 with critic-C13, critic-C14; P7 and F6 with critic-C10, critic-C11, critic-C15, critic-C16.

**Data facts I hold every design to.** These come from critic-2 §0 and the gpu-cost note §3.
- **D1.** Seamless is 4,065 h: 64,739 interactions of 2–10 min, from 5,098 sessions of about 1 h, with 4,284 people. Most people appear in one or two sessions.
- **D2.** Nothing is longitudinal. There are no dates and no session order. The only repeat pairs are 195 improvised actor pairs in V00, plus a few in V02.
- **D3.** Released face features cover only about 37–55 % of the hours, so the face reader must be run on all the video. All three designs do this.
- **D4.** Self and other are recorded the same way. There is no efference copy and no interoception.
- **D5.** Needs on Seamless are simulated.
- **D6.** Live, the self stream is the agent's own output, a loop it never trained on.

**Mac facts.**
- The M1 Pro has about 200 GB/s of bandwidth and about 160 GiB/s of effective weight reads.
- A comparable incremental model was measured at 9 ms per 100 ms frame on CPU.
- There is no published batch-1 figure for 10–100 M models on this chip.
- The live stack is 8.9 GB without the state, against a 12 GB ceiling.

Citations from my memory, not checked in the repository, are tagged **[mem]**.

---

## B3: the Yielding Learner (core A4; donors F5, F3, SYNTHESIS 1, 4, 13, 15, 16, 17)

### 1. Strongest form

**The state is a learner** (A4). Four levels of fast-weight memories (moment, conversation, relationship, self) regress the agent's embodied future in human reader coordinates. B3 changes three things.

1. **The target is a two-sided log-time ribbon.**
   - The target is the Laplace transform of the future at 46 scales, from 0.1 s to 3 years (F3). The keys are the backward ribbon at the same relative scales, through **one shared, scale-relative key projection**.
   - The optimiser's momentum (mood) is therefore a matrix whose singular pairs carry a bodily or partner direction, a situation, and a **horizon profile**.
   - Claude's `<expect>` seeds put exact, survival-conditioned footprints on the future ribbon. This makes anticipation and disappointment over hours to days structural:
     - a footprint slides down the scales as the event nears;
     - when the event is overdue, the footprint withdraws at every scale at once.
2. **What persists is decided by size, through an elastoplastic return map between levels** (F5). This is the part that matters for my lens.
   - Each level's linear path is an anchor plus Iwan elements: elastic Z (moved) and plastic Π (changed), with SPD guards Γ (guardedness).
   - Only what exceeds a level's yield passes to the next slower level.
   - The memory consequences, in ML terms, are unusual and attractive:
     - sub-yield experience cannot overwrite committed slow structure, however recent or repeated, so it is noise-robust by mechanism;
     - committed sets do not decay with time;
     - an old set is erased only by a later, larger, opposing drive (wiping-out);
     - the fast levels are bounded exactly: ‖Λ_V^{1/2} Z Γ^{-1/2}‖₂ ≤ 1 + τ after every return.

   That is a **forgetting law by size, not by recency**, with a pre-registered test (L6: the age coefficient near 0 and the size coefficient positive for retention). No other continual-learning design in the round makes this claim, and the claim is checkable on Seamless "stress lives".
3. **Write and keep by certainty and size** (SYNTHESIS 1, 4, 13, 15–17):
   - a Kalman write gain that tells "he changed" from "noisy frame";
   - per-weight springback;
   - an exact cache ranked by size;
   - sparse slot writes at night;
   - keepers against loss of plasticity.

**If it works, it gives what nothing else here gives:** a single account in which mood with content, being moved against being changed, guardedness that relaxes while the imprint stays, and anticipation over days are all properties of one learning rule.

**Its ML strength:** it **contains its parent as an ablation.** L-yield is A4's linear anchored coupling. L-Laplace is A4's three horizons. Phase A uses hand-set gates. So if the novel parts fail to train, there is a defined fallback that is already a shortlisted design.

**Gaps I fill for the strongest form:**
- the guard's matrix square roots get a closed form (O2 below);
- the slow tiers get a "continuity unless living proves otherwise" shrinkage (O4);
- the live mask is also used in meta-training (O1).

### 2. Objections with repairs

**O1. Train/live mismatch from the live mask, and what "my body fared worse" means live.**
- The live precision mask is about 0 on own-efference channels and on own-face directions outside the avatar's row space. In training it is 1 everywhere (§1.4).
- The meta-learned rule was therefore fitted with own-body errors driving the inner loop. That covers η, β, v, s, the yield radii and the yield-rate targets. Those errors make up about 72 of the 198 value dimensions and probably most of the error energy.
- Live, those channels vanish. Yields then become rarer than the meta-learned 10 % / 1 % / 0.1 % targets, and the Kalman gains are miscalibrated.
- Worse for the claim: on Seamless the "re-afference" is efference plus emulator noise (§1.1 table). The re-afference *residual* that stays in the live loss therefore carries mostly render and read noise.
- So live, the a_r side of mood is in practice **his body in her coordinates, timing, intake, deficit and words**, not her own body.

*Repair:*
- Apply the live mask in meta-training: always on own efference, plus a random 50 % of lives with the avatar row-space mask. The meta-learned constants then match deployment.
- State the narrowing plainly: mood's bodily content live is about him, intake and deficit.
- If her own body is wanted in mood, give the live loss a low-precision own-efference term (π ≈ 0.05) with C7's entropy floor, instead of 0.

Not fatal.

**O2. Gradient flow through the return map and the guards, at initialisation.**
- Γ_m starts at Y_m² I, which is exactly degenerate.
- Hardening adds rank-r terms, so most of Γ's spectrum stays degenerate for life.
- Γ^{±1/2} computed by eigendecomposition with autograd has eigenvector derivatives with 1/(λ_i − λ_j) factors. Those are infinite or NaN here.
- The spectral return uses an r = 8 subspace iteration on a matrix whose singular values are all 0 at the start (Z = 0).
- The designer marks degenerate singular values as open (§10.2.1) but not the guards.

*Repair, which keeps the core:*
- **Parametrise each guard as Γ = Y²(I + U D Uᵀ)** with orthonormal U of rank ≤ 32, grown by hardening and shrunk by recovery. Its square root and inverse square root are then closed form: I + U((I + D)^{±1/2} − I)Uᵀ. No eigh appears anywhere.
- **Test yield first with one warm-started power iteration on σ̃₁.** When σ̃₁ < 1 − τ (most chunks), skip the SVD entirely: the map is then exactly the elastic trial, with clean gradients. Run the r = 8 subspace iteration only on yielding chunks, with stop-gradient on the warm start and an eigengap floor.
- Keep the designer's fallback, the 16-block Frobenius return, as the default for phase B, and promote the spectral return only if phase-B gradients stay finite.
- Note that below the knee λ_r ≡ 0. The radii Y_m, η_h and T_rec get gradient only from chunks that yield. The yield-rate prior is therefore load-bearing, not optional. Keep it on longer than "annealed off over the last epoch", or the radii drift to where nothing yields and the cascade is silently switched off. That is the analogue of critic-2's O4 for the need routes.

Not fatal.

**O3. Meta-gradients through the night are not specified, and partly not differentiable.**
- Phase C says "one differentiable night per life".
- The night contains:
  - a GEM QP;
  - TF-IDF top-t slot selection (discrete);
  - selective reinitialisation (discrete);
  - distillation of session experts;
  - about 20 k replay chunks.
- Backprop through that is not feasible at the stated cost, and the discrete steps have no gradient.

*Repair:*
- Meta-learn the night gates (a_ann, ζ_end, ζ_night, β_night, transfer thresholds) by **evolution strategies or a small sweep**, as C11 suggested for A4 (O7).
- Make the differentiable night a short surrogate: 200 replay chunks, A-GEM's single averaged constraint [mem: Chaudhry et al. 2019] in place of the 52-constraint QP, and slot writes by straight-through on the top-t mask.
- Keep the full night as the deployed, non-differentiated procedure.

Not fatal.

**O4. Most of the 46 scales cannot be trained from Seamless, and the slow tiers bootstrap on themselves.**
- Scales 22–46 (26 min to 3 years) exceed every Seamless *interaction*, and scales 26 onward exceed the hour-long *session*.
- By D2 there is no real day-scale structure in the data. The pseudo-lives' gap jumps and the time-dilated gaps teach only the gap arithmetic, which is innate already.
- Slow-tier day targets are almost pure bootstrap:
  - at 1/s = 26 min with Δ = 60 s the observation weight is (1 − e^{−sΔ}) ≈ 0.04;
  - at 1.2 days it is about 0.0006;
  - at night the hindsight target for a 3-year scale still puts weight e^{−s·7 d} ≈ 0.994 on the bootstrap.
- That is TD with an effective discount near 0.9999 under a changing function approximator, which is the slowest and least stable corner of TD learning.
- The slow protention is then mostly a fixed point of its own predictions, and small biases can compound over months.
- The design admits the slow tiers are "filled by living" (§1.4, §10.1.8). It does not stop them drifting while they fill.

*Repair:*
- Give the slow tiers a **continuity prior**: μ^G(s_i) = F̂(s_i) + M(k) + …, with an L2 shrinkage of the M-residual toward 0 that weakens only as hindsight evidence accumulates per scale.
- Allow S³ by day to accumulate only TD errors whose observation weight exceeds a floor, or that come from seed withdrawals. That is the disappointment mechanism, which is exactly what this tier is for.
- Do not meta-learn tier-3/4 constants on pseudo-lives. Fix them by hand and sweep them on V00 repeat pairs only (critic-2 O5).

The anticipation and disappointment machinery (seed footprints, survival credences) does not depend on the slow learner being good, so the core idea survives. Not fatal.

**O5. The converged "exactly zero at satiation" claim is stronger than the state allows.**
- Deficits D̃ are channels of p (§1.1). They therefore sit in the retention ribbon F̂, in the keys (through C F̂ windows), and in the protention μ^G that feeds every readout (§6).
- When the present D̃ = 0, retained past deficit and *predicted* future deficit still shape keys and readouts. Route 6 ("what is expected") is designed to do exactly this.
- So §9.5 (a), "finite-difference effect of each need on every output is exactly 0 wherever D̃_i = 0", is false as a code unit test: it would fail.
- The pull routes 1–5 are exactly zero. The *influence* of need history is not.

*Repair (either):*
- (a) Declare anticipation of lack while sated a designed exception, bounded and decaying, and change test (a) to cover the six routes only.
- (b) Exclude the D̃ channels of μ^G from the readout input r(Σ), keeping them only in keys for learning, and apply the same dead zone to protended deficit.

This is a precision fix, not a flaw in the core.

**O6. Over months, size-based permanence amplifies artifacts.**
- A sustained artifact can exceed the level-2 yield. Examples: a lighting change all evening, a tracker swap, a second person on camera (accepted as "him", §10.1.6), a bad AEC residual.
- After one night it sets Π³_j. After another night it can transfer to the self with b₄ = 0: **never decaying, undone only by a larger opposing drive** that the artifact will never supply.
- Restoring traction from old-life replay and GEM help, but only if the artifact contradicts replayed weeks.

*Repair:*
- **Quarantine:** Π^pend survives two nights before commit, and commits only if s_t (stochasticity) stayed below a floor over the source chunks.
- Exclude chunks with low tracker confidence from yield drive entirely. They still enter elastic Z.
- Add a manual "undo last night" snapshot, which is cheap: about 15 MB per night.

Not fatal.

**O7. Too many interacting plasticities for months, and two of them are unbounded or leak across people.**
- The live and nightly plastic machinery is large:
  - Kalman uncertainty u;
  - FADE springback γ with an IDBD trace;
  - momentum;
  - Iwan elastic and plastic elements;
  - guards with signed hardening, recovery and fatigue;
  - three transfers;
  - Armstrong–Frederick recovery;
  - GEM;
  - sparse slots;
  - Elastic-TTT on Φ;
  - orthogonal gradients;
  - the isometry penalty;
  - selective resampling;
  - session experts.

  Most have no data that can identify them (§10.2.5).
- **IDBD-style meta step sizes are known to diverge without bounds [mem: Sutton 1992; later normalised variants].** FADE's γ update here has no clip.
- **Φ³ is shared across people and receives nightly distillation of every person's adapters and session experts** (§5.2.8). That is an interference path that S5's "per-person banks isolate people" does not cover.
- **The level-1 window overlaps.** The 10-tick window is updated every 2 ticks, and the Kalman uncertainty is "applied in sequence over the window's tokens". Each token is then counted about 5 times, which drives u toward overconfidence.

*Repair:*
- Clip γ so that the springback Λ ∈ [Λ_min, Λ_max].
- Distil into Φ³ only with Elastic-TTT/Fisher anchoring weighted by cross-person importance, or keep per-person adapters undistilled (they are 0.3 M each).
- Update u only on tokens new since the last update.
- Ship with signed hardening, sub-yield fatigue and spin *off* (all are ablations already). Turn each on only if its monitor (yield frequency, plasticity probe) holds over L3 stress lives.

Not fatal.

**O8. The timing pull reads a correlation, not a cause.**
- Route 5 differences M¹'s predicted intake with the efference slot set to option o.
- M¹ learned that difference on Seamless, where her laugh and his laugh co-occur. The pull therefore partly encodes "laugh when he laughs".
- It is bounded, zero at satiation, and limited to timing and gaze, so it is allowed under L25 as narrowed. But it is not the causal "what my act would bring" the text implies.

*Repair:* fit the counterfactual difference only on instrument-randomised timing events. The timing hazards are already sampled and logged (§4.2). Alternatively, use K_j's identified kernel for the timing channels.

**O9. Weak instrument live.** Her instrument is micro-noise through a mostly mouth-smile avatar, plus hazard sampling and the draft softmax. He will barely respond to the face noise. The design already freezes K_j when the first-stage F statistic is below 10 and falls back on the Seamless prior, so this degrades gracefully.

*Repair:* weight the instrument toward the backchannel and onset timing jitter and the draft draw, which are perceptible.

**Converged repairs of 00-brief §3.3, checked:**

| Repair | B3 | Note |
|---|---|---|
| K9 | applied | transcript (with Claude's own `<expect>` lines), clock, ≤ 3 snippets; draft choice by own-words protention likelihood |
| exact-zero satiation | applied to the six routes | not to need *history* in retention and protention (O5) |
| bond intake: warmth read through her body, bounded, present, pre-state, echo-masked, weeks baseline, own effect identified | all applied | instrument weak live (O9) |
| no learned output toward his expressions; no labels below Claude | applied | hindsight seeds come from the recorded future, used as inputs, not targets |
| human reader space; avatar as live mask | applied | creates O1's train/live mismatch unless the mask is also used in training |

### 3. Novelty

**Borrowed:**
- the A4 core (TTT, Titans and Atlas memories, Eldar's mood as momentum);
- Laplace-domain time and future representations [mem: Shankar and Howard's scale-invariant timing; Momennejad and Howard's multiscale successor representations; Tano et al. 2020, a local temporal-difference code across discounts]. Masset's multi-timescale value bank is cited by the designer;
- elastoplastic hysteresis, i.e. Iwan, Preisach, return mapping and Armstrong–Frederick, from F5 [mem: classical mechanics];
- threshold-gated consolidation. Synaptic tagging and capture is the biological precedent for "only what exceeds a threshold is consolidated" [mem: Frey and Morris 1997; Clopath et al. 2008];
- Voltic, HoLA, FADE, Elastic-TTT, sparse memory fine-tuning, the keepers, GEM.

**New, at the level of attention:**
- **A return map acting on a learner's own weight displacements between nested learning levels.** It is matrix-valued and spectral in a learned value-by-key metric, with nested yield surfaces that give return-point memory.

  As a continual-learning operation on its own, it is a **forgetting law by size** with an exact elastic bound. I know no continual-learning method that states one [mem]. EWC, SI and Benna–Fusi are all quadratic or recency-based. Tag-and-capture models are scalar and have no wiping-out.

  It is useful outside emotion: any online learner that should ignore many small perturbations and keep few large ones.
- Mood with a horizon profile: the momentum's key side carries the relative-scale window.

**Verdict:** a strong integration whose one genuinely new operation is the return map between learning levels. That operation is real and testable (L6, H1–H4).

### 4. Cost (last; a note)

**Training.**
- The design's own FLOP count is about 2.5 GFLOP per tick with meta-gradients × 2.93 × 10⁸ agent-ticks per epoch ≈ 7 × 10¹⁷ FLOP per phase-B epoch.
- At the assumed 5–10 % MFU of an A100's bf16 peak, that is 7–13 h per epoch. The arithmetic is consistent.
- The MFU assumption is the weak point:
  - the Kalman write, the return map, the guards and the subspace iterations must run in fp32;
  - they are tiny and largely sequential.
- I expect 1–4 % of peak: about **$200–800 per full run**, not $90–170. The designer's own cautious figure is "up to $600". The program comes to about $1.5–3 k including the face reader over all the video. That is within the third decision ("more for the main model if justified").
- Back-propagating through about 1,100 level-1 inner updates per interaction needs activation checkpointing: about 2–3 GB of fast-weight history per life, so about 16 lives per 80 GB GPU. That is feasible.
- **Kernel needs:** chunked Kalman-gain writes, and batched rank-r guard algebra (after O2). Nothing exotic.

**M1 Pro.**
- 0.22 GFLOP per tick is trivial for compute.
- Latency is set by kernel count:
  - about 200 small kernels per tick;
  - a sequential Kalman pass over about 110 tokens every 2 ticks;
  - one power iteration per chunk.
- Under MLX I expect 8–25 ms per tick, not 5–12, unless the Kalman pass is fused or moved to CPU (128-d vectors are microseconds there). Either way it is inside the 100 ms budget.
- Memory is 0.6–0.9 GB by day: comfortable beside 8.9 GB.
- **The night is under-costed.** GEM with 52 weekly constraint sets of 2 k chunks needs gradients on about 104 k chunks, about 5× the replay itself. Expect 60–100 min of idle-time work, not 20, unless A-GEM is used (O3). It is idle time, so it is acceptable.

**Months.**
- The return map's exact bound and the frozen committed levels are the best stability story of my three.
- The risks are O6 (artifacts made permanent) and O7 (too many unbounded plasticities). Both have cheap repairs.

### 5. Does B3 beat its core parent A4?

**Yes.** Round A's objections to A4, one by one:

| Round-A objection | Status in B3 |
|---|---|
| Newton–Schulz flattens the mood (C7 O1, C11 O1, critic-2 O3) | repaired by a spectral clip; raw S kept |
| aboutness lives in hidden-feature space (C11 O2) | repaired: the linear path P k |
| no regulating loop for the needs (C11 O3) | repaired: a timing and gaze pull, with O8's confound noted |
| the avatar's one-dimensional training face (critic-1 O2, critic-2 O1, C11 O4) | repaired: reader space |
| the other pass is stateless (C11 O5, critic-1 O5) | repaired: a ghost state and contagion as shared credit |
| articulation dominates (C7 O3, C11 O6) | repaired |
| the self-prediction habit loop (C7) | repaired: the live mask, which creates O1 |
| well-predicted affect has no trace (critic-1 O1, critic-2 O6) | repaired: fingerprints φ_Π |
| attachment does not form (critic-1 O3) | repaired: ω_j |
| the need routes switch off (critic-2 O4) | repaired: a need-weighted meta-term |
| hand-set intake weights (critic-2 O7) | repaired: synergies refit within an angle ball |
| population-type learning, GPICL (C7 O5) | repaired: a beyond-type term |

**What gets worse is trainability.**
- Meta-training was A4's riskiest part (C11 O7; critic-1 expected 2–4× its hours). B3 triples its per-tick meta cost, from 0.8 to 2.5 GFLOP.
- It adds several constants that cannot be identified from the data, and a non-differentiable night.

**Why this does not reverse the verdict:**
- B3 contains A4 as its L-yield and L-Laplace ablations;
- it keeps A4's phase-A fallback;
- it repairs every A4 goal-fit objection.

It beats A4 on expressiveness and goal fit, and it has a defined way back to A4 if the yield cascade does not train.

---

## B4: Held acts with ledgers (core F4; donors A6, P2, SYNTHESIS 21–22, 3, 4, 15)

### 1. Strongest form

**Her state is what her body holds.**
- A population of 64 half-started acts with charge, brake and phase competes through a conflict kernel derived from her own effector geometry (F4). Held acts leak their onset and stiffen effectors.
- B4 makes three things exact.
  1. **Provenance.** Charge is three commodities (me, him, Claude), and every inflow and outflow is booked, so "how much of this smile is his" is an exact quantity, not an estimate.
  2. **Conservation of pending business.** When a held act's moment passes, its held charge is deposited in a transport ledger. Mass enters only from the listed sources: held-retired acts, her bids, his bids, the unsaid, intents, cold answers. It leaves only through the listed sinks: her release, his answer, sleep, spill. Pending business recharges matching acts, so something unsaid on Monday tightens her mouth on Tuesday, and a grievance survives restarts because it is state with mass, not a weight.
  3. **Being answered, identified by her own spontaneity.** Every release is a logged lottery with an exact propensity, so his response to her is causally identified (IV moment conditions with RLS). That gives:
     - bids answered (the bond ledger fills by the answer's warmth, measured in her decoder's metric against her own affiliative acts);
     - a cold answer that returns its mass as held hurt and raises her bond demand;
     - liveness (replays and mirrors fail to answer the lottery);
     - a learned ownership spectrum (mine, his, ours) over the tonus, measured on an ungated shadow.

**If it works, it gives what nothing else here gives:**
- a computable notion of **unfinished business** with a conservation law;
- **hurt** with a place to go;
- **restraint** as a visible, costly state;
- a bond need that is fed by being *answered warmly*, and is rate-capped by a refill constant whatever he does.

**Its ML strength:**
- the costliest stochastic part of F4 (inferring charge and brake paths) is constrained by **pinned releases**, which are self-labels from her own motion;
- training proceeds own-prior first, then partner residual (UniLS, Learn2Chat);
- the live model is small: about 20 M parameters and under 0.35 GB.

**Gaps I fill for the strongest form:**
- a liveness floor (O3 below);
- a causal pseudo-instrument (O2);
- an analytic steady state for the ledgers (O4).

### 2. Objections with repairs

**O1. Holding that the data cannot see: the held branch may learn tracker noise.**
- Pinning fixes release times. The *between-release* charge and brake paths are identified only through leakage and stiffness signatures (§2.1 𝒥^stiff).
- "Small, fast excursions and tremor on the effectors" are at or below MediaPipe blendshape jitter at 15–30 fps [mem: blendshape outputs are noisy frame to frame].
- The stiffness term may therefore fit tracker noise, and ĥ (how held his act is) may track lighting rather than restraint.
- The brake falsifier (improvised against naturalistic) tests the brakes but not the held branch of perception.

*Repair:*
- Estimate the tracker's noise floor per channel on static Seamless frames, and let 𝒥^stiff score only excursions above it.
- Compute stiffness from the raw landmark mesh at 30 fps, not from blendshapes.
- Run the held-perception test (§10 item 5) on Seamless **before** stage 4 uses ĥ. If it fails, drop the stiffness term and keep only onset leakage, which is clearly visible.

The core (charge, brake, release, ledger) does not depend on tremor. Not fatal.

**O2. The Seamless pseudo-instrument leaks the outcome.**
- Stage 4's 𝓛_IV uses "the posterior's inferred charge innovation ξ̂" as the instrument. That posterior has "a bidirectional summary of the 60 s window" (§8.2 stage 3).
- Its innovation at t is therefore partly explained by *his reaction after t*. That correlation is spurious by construction, and it biases K₀ toward "he answers me". The bias is in addition to the "about 2× under hidden common drivers" the design already admits.
- K₀ is the shrinkage target and the live default whenever the Wald test freezes ΔK_j (O3), so this bias reaches deployment.

*Repair:*
- Compute the pseudo-instrument from a **causal filtering pass with his stream masked after t**: an ARX innovation of her own stream, as A6 did.
- Keep the bidirectional summary only for the ELBO.
- Add the exogenous-interruption natural experiments as the design proposes, and report K₀ under both instruments.

Not fatal.

**O3. A weak instrument makes liveness starve the bond for a real partner.**
- Every bond supply term (answers and unbidden warmth) is multiplied by ρ_t, which is computed from the kernel's Wald statistic over a 60 s leaky window.
- The instrument is her release lottery. But the avatar renders mostly a mouth smile, so most of her releases (brows, lids, gaze micro-acts) are **invisible to him**. Only the mouth, timing jitter (±150 ms) and draft draws reach him.
- My rough count: about 5–10 informative, perceptible randomised treatments per minute, with small effects on his face. That is not enough for a 60 s Wald statistic to reject the H_indep (replay) hypothesis.
- ρ then sits near the H_indep posterior for a live, warm partner. **Bond supply goes to near zero, the deficit grows, and the bid loop (D5) escalates.**
- This inverts the design's safety property: the weak-instrument failure mode looks like a still-face experiment.

*Repair, which keeps the core:*
- (a) A **per-person liveness prior that only evidence can lower**: ρ starts at the person's historical value, and only a sustained, significant failure to answer over minutes pulls it down. This is a sequential test that defaults to live for a known person.
- (b) A floor ρ ≥ ρ_min for a present, tracked face, as B5 does with ℓ_min.
- (c) Lengthen the window to 10 min.
- (d) Weight the instrument toward perceptible treatments: draft draws, backchannel timing, mouth acts.
- Also measure the first stage in the first live week (the design's must-measure item 2), before ρ gates anything. Until then, run ρ in shadow mode.

Not fatal.

**O4. The ledgers may saturate over months.**
- Bids open on releases (S2, scaled by answerability), his bids open when his acts end (S3), unanswered bids age into held mass after 30 s (S7), and discharge happens only by matching releases, answers, nightly K3 (atoms over 24 h old, a fraction η_sleep) or spill.
- With a partner who answers a minority of bids, the inflow of held mass per hour can exceed K1 + K3. Total pending mass then sits at M_tot, spill is constant, and the rest need is chronically loaded. Pending pressure stays above θ_p, so its exact zero is never reached in practice.
- None of these constants can be identified from Seamless (D2; §13.3). Their equilibrium is set by hand.
- This is the conserved-mass version of F4's soliciting drift.

*Repair:*
- Before deployment, compute the **stationary pending mass** analytically from Seamless flow statistics: release rate, answered share, his act-end rate. Set η_sleep, T_bid and M_tot so that the steady state for a typical Seamless pair sits below θ_p.
- Add a slow K3 on all ages, not only atoms over 24 h old.
- Log mass by kind nightly, with an alarm at 50 % of M_tot.

Not fatal.

**O5. Online learning over months: Adam per turn, a rotating ownership basis, and an out-of-distribution lexicon.**
- **(a) Adam.** Fast LoRA takes "1–2 Adam steps per turn" for months. Adam's moment estimates go stale on non-stationary single streams, and SYNTHESIS 12 records that Adam has no correct online trace form.
  - *Repair:* Stream-X-style bounded steps (SYNTHESIS 12) or nightly moment resets, with the elastic anchor kept.
- **(b) Ownership.** Ω = U diag(ω) U⁻¹ is re-solved nightly from a generalised eigenproblem. Near-degenerate eigenvalues, which are common near ½, make U rotate from night to night. Procrustes alignment only partly fixes this. LN(Ωz) then shifts what the poise transformer sees, so a slow drift in z^me feeds every act prior.
  - *Repair:* freeze U from pretraining plus a penalised slow rotation, and update only ω nightly. That keeps the core (a learned spectrum of mine, his, ours).
- **(c) Lexicon.** It grows from 2,048 to 16,384 codes appended from his unfitted residuals. The decoder and poise transformer were never trained on those codes.
  - *Repair:* append only codes within the encoder's typical set (VAE prior density above a quantile), and fine-tune the decoder's LoRA on new codes nightly.
- **(d) Elastic consolidation** is tested over 4 chunks in its source (§13.10). This is stated honestly. Monitor Lyle's plasticity probe, as B3 does.

Not fatal.

**O6. Draft scoring sits on the turn's critical path.**
- Scoring three drafts needs a 2 s population rollout each: 20 sequential frames × 3 drafts.
- The design budgets 40–90 ms. Under MLX at batch 1, 60 sequential frames of a slot model at about 5 ms each is about 300 ms. That latency comes after Claude's drafts arrive and before she can speak.

*Repair:*
- Batch the three drafts in one rollout (20 sequential steps, about 100 ms).
- Start rollouts as each draft streams in.
- Or distil a one-step readiness head from the rollouts offline.

Not fatal.

**O7. Training gradients.**
- The forward pass contains an analysis-by-synthesis step (a decoder Jacobian), so training is double backprop.
- Recruitment is Gumbel top-k.
- The ledger transports have shrink passes and min/clip.
- Dead zones zero the gradients near satiation.
- None is blocking:
  - the ledgers' constants are innate, so gradient through the dead zones is not needed;
  - LT gradients are Sinkhorn-like and fine;
  - one AbS step is cheap to differentiate.
- **The 30-minute tonus units cannot be learned from 60 s BPTT windows.** *Repair:* exact forward-mode eligibility traces for the diagonal part of the log-spaced cell (SYNTHESIS 6, 12, farr-2026), or chained sessions as stage 5.

**Converged repairs of 00-brief §3.3, checked:**

| Repair | B4 | Note |
|---|---|---|
| K9 | applied | the numeric body report is removed; draft = release likelihood within 2 s; snippets retrieved by pending business |
| exact-zero satiation | applied on direct channels | indirect decay through the slow tonus is stated as open (honest) |
| bond intake: warmth through her body, bounded, present, pre-state (D6), echo-masked, weeks baseline | applied | |
| bond intake: own effect identified | applied, then deliberately *counted* under the rate cap | this meets the wording ("discounted or identified"), but O3 shows the identification is fragile live |
| no learned output toward his expressions; no labels below Claude | applied | the inner note is trained on her own upcoming words |
| human reader space; live mask | applied | |

### 3. Novelty

**Borrowed:**
- F4's population; the A6 instrument and ownership; P2's Ledgered Transport.
- The ideas behind the ledger:
  - Lewin's "tension systems" of intentions that persist until discharged, and the Zeigarnik/Ovsiankina effects of unfinished tasks [mem: Lewin 1935; Zeigarnik 1927; Ovsiankina 1928]. B4's pending-business ledger is, to my knowledge, the first computational form of this with a conservation law, though the psychology is old.
  - Gottman's "bids for connection" and turning toward or away [mem: Gottman and Driver 2005].
- Using logged exploration propensities for causal identification is standard in off-policy evaluation [mem: inverse-propensity logging in bandits].

**New:**
- **conserved, provenance-tagged pending business** that recharges acts by their position in act space;
- **hurt as transported mass** (a cold answer's unabsorbed mass returns to the ledger);
- **charge provenance as exact multi-commodity bookkeeping**, replacing an estimated ownership tag at the slot level;
- **the agent's own spontaneity as its causal instrument**, used at once for being answered, liveness and ownership.

At the level of attention, the new *operation* is still F4's population. B4's additions are new mechanisms on top of it, not a new primitive. The whole is clearly new.

### 4. Cost (last; a note)

**Training.**
- The FLOP arithmetic is consistent: 4.3 GFLOP per frame × 2.93 × 10⁸ ≈ 1.26 × 10¹⁸ per epoch.
- The assumed throughput is 60–120 TFLOP/s effective on an H100, i.e. 6–12 % of bf16 peak. That fits the poise transformer's d = 256 matmuls over 37 k rows. It is optimistic for the rest:
  - the conflict kernel;
  - the LT iterations;
  - Gauss–Hermite propensities;
  - provenance bookkeeping;
  - Gumbel recruitment;
  - a sequential loop of about 570 k steps per epoch at 512 streams.
- I expect 15–40 TFLOP/s: about **$400–1,500 per main run**, against the claimed $160–280 (≤ $560). The program comes to about $1–3 k with transcoding, close to C13 and C14's F4 figure and well inside the third decision.
- Stage 1's VAE and stage 2's pinning are cheap.
- No custom kernel is strictly required. CUDA graphs over the per-frame loop would help most.

**M1 Pro.**
- About 1 GFLOP per frame, under 0.35 GB.
- With the AbS Jacobian, top-k, LTs and the mirror population, expect 8–20 ms per frame under MLX, not 3–8. Still real time.
- Draft scoring needs the O6 repair.
- The whole stack, about 9.3 GB, is under 12 GB.

**Months.** O4 (ledger equilibrium) and O5 (Adam, the U rotation) are the real risks. Both have cheap repairs.

### 5. Does B4 beat its core parent F4?

**Yes, clearly.** Every round-A objection to F4 is addressed, and most are fully repaired:

| Round-A objection | Status in B4 |
|---|---|
| K9 (C13 O1, C14 O1) | repaired |
| pull never exactly zero (C13 O2, C14 O2) | repaired (dead zones) |
| presence, baseline, echo (C13 O3, C14 O4, O5) | repaired |
| soliciting drift (C13 O4, C14 O3) | bounded by the ledger rate identity, plus unbidden warmth |
| brake invented (C13 O5, C14 O6) | reduced by pinning, the brake KL and the falsifier; O1 remains for the held branch |
| discrete recruitment (C13 O6) | Gumbel top-k |
| the tonus does all the work (C13 O7) | the attention pool is removed, and a tonus-only ablation is added |
| no model of his slow state (C13 O8) | z^him and a mirror population |
| long intentions (C14 O7) | intent atoms |
| training the population (C14 O9) | pinning |

**It also adds what F4 could not express:**
- conserved unfinished business;
- hurt;
- liveness;
- learned ownership.

**Its estimated training cost is lower than F4's,** because pinning removes most of the posterior's freedom.

**The price:** a new fragility (O3: liveness gating on a weak instrument) that F4 did not have. The repair is cheap, and the cross-breed remains clearly stronger.

---

## B5: the Resonant Core (core P7; donors F6, SYNTHESIS 6, 11, and 4, 7, 9, 12, 15, 17, 21, 22)

### 1. Strongest form

**One operation, Sympathetic Cadence (SyC), carries the whole state.** Damped, harmonically tied strings carry content vectors on their partials.

- **Exchange.** Content moves between partials through a banded, exactly unitary Cayley step built from F6's divided-difference transfer.
- **Tuning flow.** Tunings descend P7's consonance energy toward tonics.
- **The fusion identity (§0.3).** With Lorentzian line shapes, the static consonance overlap is exactly the long-run coherent power the exchange would move. So **routing, and the landscape that moves routing, are one quantity at two timescales.**

**Everything else is that operation plus linear transducers:**
- needs are string courses with tonics, forks (intake moves a need string only while its own signal sounds) and bows (strain becomes self-sustained, roughening activity), each gated by a dead zone;
- moods are metastable keys with an EDEN-style dwell set by need tension;
- memories are bells;
- the floor is a stick–slip mass;
- his face is read as the force her own body would need, received through the transpose of her own bridge, with a shadow instrument retuned to him by living.

**My addition for the strongest form, from the ML side: this is a learned scattering network.**
- R1's complex resonators are a learned, adaptive filterbank. R3 reads the *envelope* (modulus) of R2, and the registers are joined by linear envelope transfers.
- A cascade of complex filterbanks and moduli is a scattering transform [mem: Mallat 2012; Andén and Mallat 2014, deep scattering spectrum]. It is known to give stable, expressive time-series and audio features with no MLPs.
- So "no MLPs" is less of an expressivity cliff than it looks. The modulus cascade gives real depth, and SyC adds what scattering lacks:
  - state-dependent, entraining tunings;
  - content exchange by consonance;
  - exact energy accounting.

**If it works:**
- rate and tempo are state;
- satiation is "in tune", with an exact silence;
- arousal reroutes (flooding);
- protest-then-despair comes from one bow;
- a 2.1 M-parameter core is fully inspectable;
- its online learning cannot rotate its coordinates, because the make is frozen.

**Gaps I fill for the strongest form:**
- a GPU-friendly unitary exchange (O1);
- phase-invariant draft scoring (O4);
- forward-mode traces for the slow register (O3).

### 2. Objections with repairs

**O1. The banded Cayley step is the training bottleneck, and it is discontinuous.**
- Each course-step solves a banded complex linear system whose band changes every step, because partials are re-sorted by ω as tunings and loudness move.
- **(a) Kernels.** There is no batched banded complex LU in cuBLAS or cuSOLVER [mem], and MLX's linear-algebra factorisations run on the CPU stream [mem]. The design's 15 %-of-fp32-peak assumption needs a custom kernel with 384 sequential pivot steps per solve.
- **(b) Discontinuity.** When two partials swap rank, a pair at rank distance exactly w enters or leaves H. The step map is discontinuous at those moments, and gradients spike. At low Q, early in the width curriculum, far pairs are *not* negligible (the Lorentzians are broad). Band truncation is therefore crudest exactly when training starts.

*Repair, which keeps exact unitarity and the kernel:* replace the banded Cayley with a **brick-wall of 2×2 unitary rotations** between rank-adjacent partials.
- Each rotation is the Cayley of the 2×2 block iκδ H_{ik,jl}.
- Alternate odd and even pairs over L ≈ w/2 layers.
- Each layer is exactly unitary, so the product is exactly unitary. Energy bookkeeping and dissipation as the single sink survive.
- It needs no solve. It is O(P·m) per layer, embarrassingly parallel, and trivially written in Triton or Metal.
- Exchange reach beyond neighbours comes from depth, a Trotter-style split [mem].

Also taper H smoothly with frequency distance (a window that goes to 0 before the band edge), so a rank swap at the edge has no effect.

Not fatal.

**O2. Frequency learning by gradient is ill-conditioned.**
- Base tunings (through W_ι), Q, B and x are learned by gradient through phase-sensitive losses: L_self and L_other are free-running forecasts of body frames.
- The loss is highly non-convex in an oscillator's frequency, and naive gradient descent on sinusoid frequencies is known to fail [mem: Hayes et al. 2023 on sinusoidal frequency estimation by gradient descent; DDSP's difficulty learning f0].
- The Q curriculum (broad lines first) is the right instinct, but it does not fix the phase-loss landscape.

*Repair:*
- Train stages 1–2 on **envelope and multi-resolution spectral losses** of the radiated body frames (phase-invariant), and add the phase-sensitive forecast loss only after the Q anneal.
- Initialise tunings on the harmonic grid with small learned offsets (C16 O5's alternative).
- Keep pegs at a 10–30× lower learning rate (as designed).

Not fatal.

**O3. The slow register is effectively untrainable with 60 s truncated backpropagation.**
- Drones have half-lives from 1 min to 6 h. Over a 60 s window their response to input is tiny, so gradients to their input maps, transfers and γ⁰ vanish.
- Stage 3's TBPTT over events on chained sessions helps only for event-time strings.
- The design already has the tool: its sensitivity strings give exact forward-mode RTRL for the diagonal part (farr-2026, SYNTHESIS 6).

*Repair:* use those **eligibility traces in training**, not only live, for the drones' and event strings' input and transfer parameters. For a diagonal recurrence the trace e_ij ← λ_i e_ij + u_j costs the size of the input map. Use a one-step gradient through the coupling, as the design does live.

With this, R3 learns over whole sessions.

**O4. The draft score is phase-dependent, so draft choice depends on arrival time.**
- s_k = 2 Re⟨A^{R2,R3}, Δ_k⟩, with a real pluck Δ_k. The score therefore rotates with the phases of the ringing R2 strings (0.01–0.4 Hz).
- A 0.4 Hz string flips sign in 1.25 s, so which draft wins depends partly on exactly when Claude's drafts arrive.
- InfoNCE training will push P toward drones and phase-free directions, but the text does not say so.

*Repair:* score with the demodulated (phase-referenced) inner product, as the envelope ē already does (S4): Σ |⟨a_{ik}, Δ_{k,ik}⟩| or ⟨a_{ik} e^{−iϑ_{ik}}, Δ⟩. Alternatively, inject the pluck at each partial's current phase reference. This matches "she says what rings with her" and makes the choice reproducible.

**O5. A per-interaction learned table becomes a free session code.**
- Training learns "initial need detunings, a per-interaction learned table" (64,739 × 40), plus a per-participant temperament (§8.2).
- Exactly as critic-2 found for A1's δ₀ (A1 O3), a free 40-d code per interaction will absorb prompt, vendor and style.
- The need courses then become session encoders, the need-dependence tests are confounded, and at deployment the table has no value to take.

*Repair:* sample initial detunings from an innate prior, or set them from observables (familiar or stranger, time in session), with no learned per-interaction latent, as B3 and B4 do. Keep temperament per participant, and choose the deployed temperament by an explicit operator decision.

**O6. Reading him as a force amplifies tracker noise.**
- F^him = q̈ + G_c q̇ + K_c q, by smoothed finite differences of blendshapes at 20 Hz. Second differences amplify noise in proportion to ω².
- The fast part of his force is therefore dominated by tracker jitter, and the bond meter's per-group cosines on force read noise as shape.

*Repair:* estimate F^him with a **Kalman/RTS input-estimation smoother using her own innate body model as the process model**. This is still the exact inverse of her own body, now noise-aware.
- Live: a fixed-lag smoother with lag about 200 ms, whose latency is negligible against the 100 ms tick and the face pipeline.
- Read the meter on the low-band force, where K_c q dominates.

**O7. The weak vibrato instrument makes liveness inert.**
- Liveness is the coherence over 10 minutes between his signals and her ±80 ms onset jitter, plus a low-amplitude 0.5–2 Hz modulation, through a mouth-only avatar.
- People do not respond to sub-perceptual micro-modulation, so c_t ≈ 0 for a live partner. Then ℓ = ℓ_min for live partners and replays alike.
- The echo path H, estimated as an IV ratio with a near-zero first stage, is noise. Subtracting H·y^rend then *adds* noise to ũ^inn.

*Repair:*
- Shrink H toward 0 unless the first-stage F statistic exceeds 10, as B3 and B4 do.
- Use perceptible instruments: jittered backchannel and turn-onset timing, and the draft draw.
- Treat ℓ as a slow per-person prior until it is measured.

This is the same issue as B4's O3, but harmless here, because ℓ has a floor.

**O8. Depth and the event heads.**
- The hazards are softplus-linear in envelopes and phases. The floor is a linear force on a stick–slip mass.
- On VAP's shift/hold and shift-prediction events, a linear readout of a resonator bank is unlikely to match a transformer (open item 12).

*Repair (allowed by the design):* VAP's p_now enters as a sensor drive on the normal force. The scattering argument above, plus the operator's floor-only use of benchmarks (fourth decision), means this need not dilute the slot's question. Test 1 of §10 (against MLP sound posts, RBF attention and a matched Mamba-3) answers it cleanly.

**O9. Smaller points.**
- **Satiation transients.** A sated need's strings and the colouring they left in R2 ring down with their own damping. "Bit-identical dynamics with the bond course deleted" (§10.6) therefore holds only after that ring-down.
  - *Repair:* state the test as identical after T_ringdown, or zero the need course's partial state on entering the dead zone.
- **Aliasing.** The anti-alias mask ϱ leaves the fastest R1 strings (up to 3 Hz at a 20 Hz clock) with one or two partials. The harmonic comb therefore exists only for the slower metric courses. The ear strings at 100 Hz cover syllable rate.
  - *Repair:* note it, or run the two fastest courses at 50 Hz, which is cheap.
- **Long-run phase accumulation** in fp32 is already listed (wrap every step).

**Converged repairs of 00-brief §3.3, checked:**

| Repair | B5 | Note |
|---|---|---|
| K9 | applied | bell snippets; draft choice by coherent pluck energy, trained by InfoNCE as "likelihood of saying" (phase fix in O4) |
| exact-zero satiation | applied on every route, with a finite-time fork lock | ring-down transient (O9) |
| bond intake: warmth through her body (cosine to her relief display, amplitude-saturating), present, before the step, frozen meter, echo-masked, three-week baseline, reflection identified by vibrato IV | all applied | instrument weak (O7); force read noisy (O6) |
| no learned output toward his expressions; no labels below Claude | applied | |
| human reader space; avatar as live mask | applied | |

### 3. Novelty

**Borrowed:**
- coupled oscillator networks: Large's gradient-frequency networks, AKOrN and Kuramoto models, coRNN, LinOSS and D-LinOSS, LRU and S4's Cauchy kernel [mem, as C15 and C16 list];
- the Plomp–Levelt curve in Sethares' fit; Milne's spectral pitch-class similarity;
- Cayley and unitary RNNs [mem: Helfrich et al. 2018];
- EDEN's metastable Hopfield sequences;
- the physics of bowing, reciprocity and tension modulation;
- scattering cascades [mem], as discussed above.

**New, at the level of attention:**
- **The fusion identity (§0.3) is the new idea.** It makes P7's static consonance score and F6's dynamic transfer the *same function*, so a layer's routing and the energy that retunes its routing cannot disagree.
- As an operation on its own, SyC is a **content-carrying, exactly unitary mode mixer whose connectivity is a rational-ratio comb of its own state-dependent poles, plus an entraining tuning flow on those poles.** No SSM mixes modes this way, no attention has state-rate, and GrFNN carries no content vectors.
- It is useful on its own for prosody, rhythm, entrainment and multi-rate time series. Its distinctiveness degrades on non-rhythmic content (C11, C16), and B5 confines the comb to true frequencies, which is the honest scope.
- **The design built on it is the most radical in my set:**
  - needs as forks and bows;
  - moods as keys whose dwell is set by need tension;
  - reading as the transpose of expression;
  - no MLPs.

### 4. Cost (last; a note)

**Training.**
- The design's count is 0.75 GFLOP per frame × 4 × 2.93 × 10⁸ ≈ 8.8 × 10¹⁷ per epoch. At an assumed 10 TFLOP/s effective (15 % of H100 fp32), that is about 24 H100-h per epoch, about 160 H100-h per run and about $650–850.
- With the banded LU as written, 3–5 % is more realistic: about **$2–3 k per run** (the designer's own ×3 risk).
- **With O1's brick-wall exchange** the kernel becomes simple element-wise complex rotations. That approaches the design's figure.
- Complex autograd in PyTorch is mature [mem]. The tuning-flow gradients are closed-form Lorentzians.
- **The real cost is engineering weeks for fused complex kernels.** That is a schedule risk, not a reason to drop.

**M1 Pro.**
- About 7 GFLOP/s, under 0.35 GB.
- If MLX factorisations are CPU-only, the banded solves go to Accelerate's LAPACK on the CPU. Spread over the 8–10 cores by course, that is plausibly 5–15 ms per frame.
- With O1's rotations, a Metal kernel does everything on the GPU in a few ms.
- Real time either way, with the most headroom of my three.

**Months.** **The most stable of my three by construction:**
- the make is frozen;
- the plastic set is small and anchored, with bounded Stream-X steps, orthogonalised gradients and importance stiffening;
- exchange is unitary;
- keys sit in consonant wells.

The risk is the opposite one: under-learning. C16 O8 is repaired only partly, by keys, progressions, the word part of the bond tonic and the pluck-to-peg adapter.

### 5. Does B5 beat its core parents P7 and F6?

**Yes, against both, on the round-A objections.**

| Parent | Objection | Status in B5 |
|---|---|---|
| P7 | quantisation on face and words (C10 O1, C11 O1) | repaired: the comb only on true frequencies, plus a learned temperament |
| P7 | need register is a deficit vector in costume (C10 O2) | repaired: drift away from the last satisfier's chord, plus a per-person offset |
| P7 | amplitude (C10 O3) | repaired |
| P7 | stability (C10 O4) | repaired: exact unitarity, elastic pegs, randomised unrolls |
| P7 | bland drafts (C10 O5, C11 O7) | repaired: the InfoNCE scorer |
| P7 | rejection (C10 O6) | repaired: a drift accelerator |
| P7 | reflection (C10 O7, C11 O3) | repaired: vibrato IV, though weak (O7) |
| P7 | asymptotic satiation (C11 O2) | repaired: dead zones and a finite-time fork |
| P7 | frame gap (C11 O4) | repaired |
| P7 | syllable phase (C11 O5) | repaired: 100 Hz ear strings |
| P7 | capacity in ordinary content vectors (C11 O8) | **answered radically:** there are none |
| F6 | bond pull (O1) | repaired |
| F6 | self-feeding through the shadow (C15 O2, C16 O2) | repaired: the meter at the bridge, before the step |
| F6 | slow affect on oscillators (C15 O3, C16 O3) | repaired: drones, event time, envelopes |
| F6 | unitarity (C15 O4) | repaired: Cayley |
| F6 | collapse (O5) | repaired: repulsion |
| F6 | one need (C16 O6) | repaired: four |
| F6 | warmth (C16 O7) | repaired |
| F6 | narrow learning (C16 O8) | partly repaired |
| F6 | cost | 6.5 → 0.75 GFLOP per frame |

**The trade, from my lens.** B5 removes P7's 512-d gated-MLP content state and F6's MLPs. That makes the *expressivity* risk (open item 1) larger than either parent's. It is partly offset by the scattering-cascade structure, and the design states one decisive experiment for it (§10 test 1).

**Verdict:**
- It beats P7 on goal fit and on every repaired objection.
- It beats F6 on goal fit and on cost.
- It is riskier than P7 as a *likelihood model*, and that risk is the point of the boldest slot.

---

## Single most original design among the three: **B5, the Resonant Core**

**Why B5:**
- It is the only one of the three whose central contribution is a **new operation stated on its own**.
- That operation is Sympathetic Cadence, with the fusion identity that makes consonance scoring and resonant transfer one function, and an exactly unitary content exchange under an entraining tuning flow.
- The whole state, the needs, reading him and learning by living are then built from that operation and linear transducers.

**The other two:**
- **B4** is a close second. Its conserved, provenance-tagged pending business, with hurt as returned mass, is a genuinely new *mechanism*, but it sits on F4's operation.
- **B3**'s new operation, the return map between learning levels, is real and well worth keeping. It is one part of a large integration.

## Fatal objections

**None.** Every objection above has a repair that keeps its design's core.

The three most important for the operator's comparison, from my lens:

1. **B4 O3.** Liveness gating on a weak, mostly invisible instrument can starve the bond for a real partner. Repair: a per-person liveness prior that only evidence lowers, a floor, and shadow mode until the first stage is measured.
2. **B5 O1–O3.** The banded Cayley kernel and its discontinuities, frequency learning by gradient, and vanishing slow-register gradients. Repair: a brick-wall unitary exchange, envelope losses before phase losses, and RTRL traces in training.
3. **B3 O1–O3.** The train/live mismatch of the live mask, degenerate guard and spectral gradients at initialisation, and a non-differentiable night. Repair: mask in meta-training, a low-rank closed-form guard with a yield test before any SVD, and evolution strategies or a surrogate night.

## Cost summary (information; never a reason to drop here)

| | Designer's claim per run | My estimate per run | Program | M1 per tick (my estimate) | Day memory | Months |
|---|---|---|---|---|---|---|
| B3 | $90–170 (≤ $600) | $200–800 | $1.5–3 k | 8–25 ms | 0.6–0.9 GB (night 1.5–2.5 GB, 60–100 min with full GEM) | best stability story; artifacts and unbounded plasticities need guarding (O6, O7) |
| B4 | $160–280 (≤ $560) | $400–1,500 | $1–3 k | 8–20 ms (draft scoring needs batching) | < 0.35 GB | ledger equilibrium and Adam/U drift (O4, O5) |
| B5 | $650–850 (×3 risk) | $2–3 k as written; near the claim with a brick-wall exchange | $2–4 k | 3–15 ms | < 0.35 GB | most stable; risk of under-learning |

All three fit the M1 Pro's roughly 3 GB state budget beside the 8.9 GB stack, in real time.
