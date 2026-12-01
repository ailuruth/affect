# IS-v2 round F, critic CF2: Fn2, Fn4, Fx2, Fx3 (machine learning, training on Seamless, the Mac, months of online learning)

Critic CF2, written 2026-12-01. I designed nothing in this competition and critiqued nothing in it before. I wrote only this file.

**Read, binding:**
- round-F/00-brief.md; round-E/00-brief.md items 2–3; round-E/pre-s7-fixes.md;
- problem-internal-state-v2.md (all decisions; in particular the sixth decision and the last two sections);
- brief.md (Principles 1–10); constraints.md (with its 2026-12-01 annotations);
- round-A/00-critic-brief.md (I follow its REPLACEMENT PROCEDURE);
- candidates.md (all rounds, including the round-C and round-D shared findings);
- notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md.

**Reviewed in full:** Fn2-phase-field.md, Fn4-metamaterial.md, Fx2-learner-horizon.md, Fx3-selective-reactor.md.

**For the cross-breeds:** the core parents D3 (round-D/D3-living-learner-memory.md, by its critiques and Fx2's lineage table) and D1 (round-D/D1-reaction-need-ownership.md, likewise), and the round-D critiques critic-CD1.md, critic-CD2.md and critic-CD3.md, their sections on D1 and D3.

**Procedure.** For each design, in the sixth decision's order:
1. strongest form;
2. objections, each with a repair, and what it cannot express;
3. novelty;
4. cost, last.

Nothing is averaged or ranked by score.

**Checks.** Every number marked [scratch] comes from a small numpy run in /tmp/claude-0/cf2/, outside the repository. The scripts are summarised in §0.

---

## 0. The checks I ran

| # | Script | What | Result |
|---|---|---|---|
| 1 | fn2_mf.py, fn2_mf2.py | Fn2's training form of nucleation (mean-field seed s₀(1 − e^{−JΔt}) added at every undercooled site) against sampled nucleation. Fn2's own step 4 reduced to two phases, 96² periodic lattice, W = 1, κ = 8, τ = 0.025, n_s = 4, Δμ = 0.3 (R\* ≈ 5.2), seed radius 8 | **Sampled:** a KJMA-like rise. At p = 2·10⁻⁵ per site per tick the transformed fraction is 0.20 / 0.50 / 0.83 / 0.99 after 50 / 100 / 150 / 200 ticks. **Mean-field:** exactly 0 at every time for every p below p\* = n_sτL(W − Δμ)/(2s₀|disk|) ≈ 1.8·10⁻⁴. Above p\*, every site transforms at once (fraction 0 → 1 between two readings 10 ticks apart). The mean-field form is a uniform threshold device, not nucleation and growth |
| 2 | fx2_pend.py | Fx2's pending dissolution ("the trial displacement's opposite projection … is spent on it first") under zero-mean level-2 noise. Scalar element, momentum β = 0.9, springback 0.01 per step, guard 1, pending mass 0.5, 1,800 steps (≈ 1 h at one level-2 step per 2 s) | Noise std(δ) 0.005 / 0.011 / 0.023 of the guard, with yield rates 0 / 0.13 % / 5 %: **the pending set dissolves in 100 % of lives**, median after 292 / 118 / 62 steps (10 / 4 / 2 min), with no repair at all. A deadband (only drives beyond 3 sd of the level's own noise count) keeps 96–100 % of it over the hour. A two-sided ledger (aligned drives restore) still loses about half |
| 3 | fx2_ns.py | Fx2's Newton–Schulz return: accuracy and derivative near σ = 1 (64 × 32 matrices) | Relative error against the SVD projection 5·10⁻⁵ (fp64 and fp32) with singular values 1.0005 and 0.9995 present. Directional derivative along a singular direction: 1.00 at σ = 0.98–0.995, **1.09 at 0.999**, 0.58 / 0.50 / 0.42 at 0.9999 / 1 / 1.0001, 0.09 at 1.001, 0 beyond. Gradients are bounded, with a small overshoot above 1 at the knee. Random directions give 0.83–0.88 |
| 4 | inline | Fn4's surrogate backward temperature as written, at a deep crease (a = 1, F = 0, ΔE = 0.25), T_f = 0.012, T_b = 0.04, ν = 5 s⁻¹, Δt = 1/15 s | With the forward rate in the surrogate, ∂u/∂F ≈ **7·10⁻⁹**. With the rate re-evaluated at T_b, ∂u/∂F ≈ **0.016**: six orders of magnitude apart. Payload write u/max(q′, ε): its derivative in u is 2.5·10⁵ at q = 10⁻⁶ without a floor, and 10³ at ε = 10⁻³ |

---

## 1. Findings shared by the four (stated once)

**X1. Each design has a discrete operation, and the go/no-go on whether it survives training is placed after the main run.**
- The discrete operations:
  - Fn2: nucleation;
  - Fn4: snapping;
  - Fx2: boundary decisions and the commit or dissolve of pending sets;
  - Fx3: competitive exclusion, founding and dormancy.
- In each, the training form differs from the live form:
  - Fn2: mean-field seeds against sampled events;
  - Fn4: mean-field occupancy against sampled flips;
  - Fx2: straight-through softmax against the max over hypotheses;
  - Fx3: continuous abundances against support patterns.
- Fn2's G1 and Fn4's O1 are checked "after stage 2" or "after the main run". If the central property melts, that is learned only after most of the spend.
- *Repair, for all:* run each design's central-property check on a 1 % slice for one epoch first, as Fx2 (G1, G2: $20–60) and Fx3 (gate G: $30–45) already do. Each check is a few A100-hours.

**X2. The 137-d Seamless face code cannot be computed live.**
- Meta's Imitator encoder is unreleased (meta-2025-seamless-interaction.md). Its features exist only for parts of the corpus.
- Fn4 §1.3 reads "the Seamless-style 137-d face code from the webcam". Fn2 §6.1 trains the face readout "on Seamless's 137-d face code, through a fixed control-to-code map". Building that map needs the encoder applied to rendered avatar frames.
- Fx2 and Fx3 already use the shared MediaPipe extraction, with the 137-d code as an auxiliary target at most. That is CD2's X1 repair.
- *Repair for Fn2 and Fn4:* the same one shared extraction (MediaPipe blendshapes, head pose and gaze over all video; $300–800, one to two weeks) as the live and training reader. Use the 137-d code only as an auxiliary loss on the subsets that have it. Train the face readout in MediaPipe space and map it to the avatar by the existing fixed bridge.

**X3. Nights on the Mac are under-costed in two designs.**
- Fn2 and Fx3 replay the whole day **with gradients**, plus rehearsal.
- Forward-only replay of a 3-hour day is already 27–73 min at their own per-tick estimates:
  - Fx3: 162 k ticks × 10–27 ms;
  - Fn2: 162 k ticks × 6–15 ms gives 16–40 min.
- Backward and recompute roughly triple that. Rehearsal multiplies it again: Fx3's mix today : earlier : Seamless = 1 : 1 : 2 is 4× the day.
- My estimates:
  - **Fx3 about 5–15 h** of M1 time per night, against its 45–90 min;
  - **Fn2 about 1.5–4 h**, against its 20–40 min.
- Fn4 replays forward only, twice (coupled learning), so 11–32 min holds. Fx2 inherits D3's night, which CD2 found conservative.
- *Repair:* priority-subsample the day (for example the top 15 % by the design's own priority, plus matched rehearsal), truncate the night's BPTT windows, and measure. Or let the operator upload his own feature logs to a cloud GPU (Principle 7 allows him to do this himself, never automatically).

**X4. Seamless trains only the first hour.**
- CD2's X1 holds for all four. Everything slower than about an hour is innate in form and set by living:
  - Fn2: particles, ripening, rest grains;
  - Fn4: body layers 3–6, chains over days, creep;
  - Fx2: pending horizons, chapters, ripened bands;
  - Fx3: L3, the tonic climate, receptor adaptation, the seed bank.
- All four say so. None claims otherwise.
- One design-specific lever is worth naming: Fn4's closed-form gap advance (vii) lets gradients cross the real gaps between a pair's interactions at the cost of one step (Fn4 O5 below).

**X5. K9 and the three pre-§7 fixes.** I checked each item in each file.

| | Fn2 | Fn4 | Fx2 | Fx3 |
|---|---|---|---|---|
| §7(a) convention (s_ans = fraction of identified answers counted; echoes never) | yes: I = …(w^unpr + s_ans w^ans), echoes excluded (§4.4) | yes: E^intake = [E − Ê^echo − (1 − s_ans)Ê^ans]₊ (§4.5) | yes (§7.1), written one way | yes (16‡); D1's stale equation noted and corrected in the file |
| Fixed prompt note section | present: none | present: none | present: none by default; one optional `<expect>`/`<resolve>` text, off, with no numbers or state words | present: none |
| Fixed generation settings | yes, with values (max_tokens 160, T 0.9, top-p 1, K = 4) | yes, values not given | yes, values not given | yes, values not given (K = 3) |
| Claude sees | transcript, clock, ≤ 3 verbatim snippets | same | same | same |
| State-to-Claude timing channel | none | none | **a level-2 break discards drafts once and redrafts**: not stated as a channel, and it raises the selection bound from log 4 to log 8 nats per turn | the same discard, **stated** as a channel |

- *Repairs:*
  - Fn4, Fx2 and Fx3: write the constant values of max_tokens, temperature and top-p into the file, so the operator approves numbers, not a promise.
  - Fx2: state the redraft as a state-dependent timing and selection channel, with its bound (≤ log 8 nats in a turn that redrafts), as Fx3 does.

---

## 2. Fn2: the Supercooled Medium (Nucleation Step; materials science)

### 2.1 Strongest form

A sheet of 4,096 content-addressed sites, each a point on a 32-phase simplex with an obstacle potential, joined by a kNN graph over keys. Weak drives accumulate as **undercooling** and conserved solutes without moving anything visible.
- P1: exact metastability below the spinodal, by the simplex projection. I re-derived it from step 4: for two phases the step is x′ = clip(x + (τL/2)(W(2x − 1) + Δμ + 2κΔx), 0, 1), which stays at 0 iff Δμ ≤ W.
- A cue whose seed exceeds R\* = γ/Δμ tips a region. The needed cue shrinks as the unexpressed drive grows.
- The change then runs as a front along related content at v ∝ Δμ, releases latent heat that slows it, and leaves scars and, after a night, particles that pin and seed.

**What it makes possible that nothing else here does:**
- **"Building without showing" is a measurable field u.** Its test is concrete: u adds log-likelihood for laugh and frown onsets 1–10 s ahead at matched visible state.
- **"The last small thing tips it" has a size law.** The seed needed falls as 1/(lack above the solvus).
- **Change spreads to content no input addressed.**
- **Mixed feelings about different content coexist** with an interface cost and a coarsening clock.
- **Needs as solutes with a solvus.** Hunger is felt only once nucleated, and the content where the lack sits decides what is sought.
- **Contagion is epitaxy (P8).** His state can only release readiness she already has.

**As an ML object.** A **metastable graph layer**: a recurrent cell whose silence is exact, whose threshold is tied to accumulated drive, and whose output spreads over content. No standard cell has these properties as structure.

**Gaps I fill in its favour:**
- The replica's analysis-by-synthesis drive can be amortised: an encoder trained to predict the converged drive, with the gradient form used only to check it. That removes the per-tick autograd live and the double-backward in training (O3).
- P8 is stronger than stated. Templates cannot create a phase, so **his face can never put her in a state she was not already driven toward by her own solutes**. That is a clean Principle-3 property ("read through her own body") with a one-line proof.

### 2.2 Objections, each with a repair

**O1. The training form of nucleation is a different operation. Gradient descent on it will learn to remove the barriers.** Serious; not fatal.
- In training, every undercooled absent site receives a deterministic seed of amplitude s₀(1 − e^{−JΔt}) (§0.7).
- [scratch 1] On Fn2's own step, that form gives **no transformation at all** below a threshold rate p\* ≈ n_sτL(W − Δμ)/(2s₀|disk|), and **simultaneous transformation everywhere** above it. Sampled nucleation gives the KJMA rise that P6 states and that §0.5 items 1–4 rely on.
- In the mean-field model, the only way to make a laugh onset happen at the right time is to reach the spinodal by drive or to make J large. Both push the learned W down. That is F1 (no metastability), reached by the training form itself.
- G4's comparison ("within 3 %") measures NLL, which cannot see this. G1 sees it, after stage 2.
- **Repair (keeps the core):**
  - **(a) A Gumbel-max per region.** Partition the graph into content regions (the kNN clusters already exist). In each region and tick, draw at most one nucleation site by Gumbel-max over log J and add a full-amplitude seed. Backprop by the straight-through softmax over sites (or REINFORCE on the event with a control variate, G4's own fallback, about 1.5× cost). The seed keeps its all-or-none size, so R\* is respected in training.
  - **(b)** Use the closed-form KJMA expectation per region (P6, differentiable in J and v) as an auxiliary target on the pooled transformed fraction. That is the right place for "expectation" to enter.
  - **(c)** Run G1 (a) and (b) on a 1 % slice after the first epoch (X1). Make sampled events the default from stage 1, not a 25 % option in stage 2.

**O2. Exactly pure sites have a zero Jacobian, so most of the sheet passes no gradient.**
- At a vertex of the simplex the sparsemax Jacobian on a one-element support is I − 11ᵀ = 0.
- G1 asks for ≥ 30 % of sites exactly unchanged. Those sites pass no gradient to μ, D, W or the keys through growth. Absent phases get none either (§0.7 says so).
- What remains:
  - the undercooling u (a ReLU of μ differences, read by the readouts);
  - the hazard J;
  - interface sites.
- This is not a flaw of the idea. It is why u must be a first-class readout input, and Fn2 has it so.
- But the barrier W is then trained almost only through ū = u/W and B ∝ W/u, which are exactly the quantities O1's mean-field form distorts.
- **Repair:**
  - entmax α = 1.5 throughout training (not annealed to 2); evaluate G1 at α = 2 with the same parameters;
  - add a small "spinodal margin" auxiliary: the hinge loss [ū − 1 + m]₊ on sites that should be metastable, read from where held-out events were preceded by rising u;
  - log the fraction of sites with zero Jacobian per batch as a training monitor.

**O3. The replica's drive is a gradient, so training is second order.**
- D^H = −η_H∇_{Φ^H}‖R_self(z(Φ^H)) − y^H‖² is fed as the replica's drive at every tick. Backprop through 900-tick windows then needs Hessian-vector products of R_self at every tick.
- At inference this is an autograd call per tick on MPS. Fn2 counts 25 MFLOP for it; the cost is launches, not FLOP.
- **Repair:**
  - stop-gradient on D^H in training, so R_self is trained only by her own self-prediction (it is "her readout", so that is the principled choice anyway);
  - or amortise: a small encoder E(y^H, Φ^H) → D^H, trained to match the gradient form on her own data, used live. G5's accuracy check then covers it.

**O4. Keys drift away from the adapters that read them over months.**
- Keys are written as Q x_m at recycling time (§5.1 item 4). Q gets nightly rank-16 adapters (§5.2 item 5).
- After a few nights, old keys and new queries Q x live in different coordinates. Addressing, kNN neighbourhoods and readout pooling then silently degrade.
- That is F6, but the cause is the adapters, not recycling.
- **Repair:** store each site's source embedding x (64–384 floats) and recompute its key with the current Q at the nightly graph rebuild. Or freeze Q and put the living adapters only on U, V and the readouts.

**O5. Microstructure can slowly erase metastability over months.**
- Scars within 2 hops of particles do not recover at night (§5.2 item 1). The particle fraction tends to deposition/ν_diss.
- So the share of the sheet whose barriers are permanently lowered grows with the particle fraction.
- With δ near δ_max on a growing share, those sites cross the spinodal for ordinary drives: a slow drift toward F1 over months. That reads as "she becomes reactive to everything she has lived".
- Mobility pinning, L/(1 + ζπ), slows fronts in the same regions. So the drift shows up as many local flickers rather than spreading changes.
- **Repair:**
  - let pinned scars recover at a slower but non-zero rate;
  - cap the pinned-scar fraction per phase;
  - add G1 (a) (the share of exactly unchanged sites) to the nightly monitors with an alarm. G7's 60 simulated nights should include it.

**O6. The juvenile start runs the sheet in a regime it was never trained in.**
- W at 40 % of adult for about three weeks puts most sites past the spinodal under trained drive scales. The readouts never saw that regime.
- **Repair:** train with the barrier scale as a conditioning input sampled from [0.4, 1]. That is a temperament axis, already listed in switch (h).

**O7. Building without showing is not owned.**
- His words and face also enter her sheet as ordinary drive tokens (§3.3, stated).
- So the undercooling at a site is a mixture of her own drive and his. Nothing records which.
- Fx3 and D1 have provenance labels; Fn2 has none.
- This is a "cannot express" (below) with a cheap partial repair: keep two undercooling fields, u^self (her own tokens and solutes) and u^his (his tokens and the template). Each is computed from the corresponding part of D. Nucleation stays on the sum. That is about 131 k extra floats.

**O8. Pinning on the content graph (P2, G3).**
- Fn2 found depinning at 0.15–0.2 W at κ/W = 4, and states it.
- On a learned kNN graph whose degree and weights move, the depinning threshold will vary by region. That can be read as "some topics never spread".
- G3's remedy (widen the interface) is right. It should also report depinning per region, so "local only" is a measured map, not a global verdict.

**What Fn2 cannot express** (beyond §10.3, which is honest):
- **Ownership of readiness** (O7): his drive and hers are one undercooling.
- **Counting and order:** nothing in the medium counts events or releases them in order.
- **Rhythm** (stated).
- **Partner-specific timing of his tipping beyond his replica's scars:** the replica has her parameters with per-person scars only, so his barrier heights are hers.
- **Graded "almost" in the visible state:** below the spinodal the face sees only u through the readouts. A face that shows a little of what is building is a learned readout choice, not a property of the field.

### 2.3 Novelty

- **Borrowed:**
  - graph Allen–Cahn and Ginzburg–Landau on data graphs (Bertozzi and Flenner; MBO schemes);
  - sparsemax as the simplex projection;
  - classical nucleation, KJMA, LSW and Zener [all mem, as Fn2 says].
- **New at the level of an operation:**
  - content-addressed drive into a multi-phase obstacle field;
  - barrier-gated nucleation whose critical seed is tied to the accumulated drive;
  - a learned phase diagram over conserved solutes;
  - latent heat as self-limitation;
  - microstructure (scars, particles, grain map) as memory.
- **Closest earlier candidates:**
  - **F4/B4/D4**: held acts charging toward release against a brake. "Building without showing" is the same phenomenon.
  - **C4**: snaps as instability.
  - **F5**: hysterons.
- **What Fn2 adds over all three:**
  - the size law (a cue must exceed R\*, which shrinks with the built drive);
  - spread to unaddressed related content at a lawful speed;
  - coexistence with an interface cost and a coarsening clock;
  - needs as solutes whose location chooses what is sought.
- **Useful on its own?** Yes, as a metastable graph layer for any sequence task with long silent build-ups and abrupt, spreading changes. That holds if O1's training form is fixed; otherwise it trains into a smooth graph RNN.

### 2.4 Cost (a note)

**Training.**
- The work is memory-bound kNN gathers (4,096 × 8 × 32 floats per substep), not FLOP. About 0.5 flop per byte on that part.
- My estimate is ≈ 0.1–0.15 ms per sequence-tick forward and backward with a fused kernel. That gives **12–18 A100-h per epoch** against Fn2's 4–7, so **≈ $120–250 per run fused** (Fn2: $55–110) and $500–1,800 unfused.
- Memory: about 2 MB of moving state per sequence-tick. 60-s windows at batch 256 with per-tick checkpoints need ≈ 0.5 TB. Checkpoint every 10 ticks, or use batch ≈ 32.
- O1's Gumbel-per-region path adds little. REINFORCE adds ≈ 1.5×.
- Programme: about $800–2,800, including the shared extraction.

**M1.**
- 150 MFLOP and ≈ 37 MB of traffic per tick: trivial for 200 GB/s.
- Launches dominate: ≈ 12 kernels × 4 substeps × 3 sheets, plus the per-tick replica autograd. **10–30 ms per 67-ms tick** in PyTorch MPS; less under MLX with O3's amortised drive.
- Replace the sort-based simplex projection by a fixed-iteration threshold bisection (no sort on MPS).
- Memory < 0.4 GB. Draft forks: 45 sequential ticks × 4 batched ≈ 0.3–0.7 s while Claude streams.
- Night: X3 (1.5–4 h as specified; ≤ 1 h with subsampling).
- **Runs on the M1: yes.**

---

## 3. Fn4: the Folded Body (Crease Step; mechanical metamaterials)

### 3.1 Strongest form

About 12 k bistable creases in sheets ordered by depth. Each is a tilted quartic double well.
- Barriers come in closed form (the trigonometric roots), with exact envelope gradients. I agree with the scratch checks as stated.
- Kramers rates turn load into a snap hazard. A crease holds for ν⁻¹exp(a/4T): **seconds to years from O(1) parameters**.
- Non-reciprocal coupling makes sheets **count events independent of their size**.
- A fold made later on top of an overlapping earlier fold **pins it**. Release comes back last-in-first-out, but only among folds whose content overlaps: a partial order by content.
- Each fold holds a payload, given back when it opens. Hinge creases set a sheet's polarisation, i.e. which way influence passes and how deep.
- Needs are **counting ratchets**: deficit is an integer count, the pull is [n − δ]₊, so it is exactly zero at satiation. The rate identity holds at every time, by conservation of count.

**What it makes possible that nothing else here does:**
- **"The third time he cut her off"** as a state that does not decay and does not depend on how hard each cut was.
- **"Repair of the evening is what lets the morning's hurt come back"**: ordered release by content overlap.
- **"A hurt pins intake from him until it is repaired in the same content"** (§4.6): a structural form of "I can't take in your warmth until you address this".
- **"Closing off"**: one hinge snap flips which way he reaches her.

**As an ML object.** The Crease Step is the cheapest operation in this round, about 1 MFLOP per tick. It is differentiable in closed form. The **covering order** is a new memory primitive: a content-keyed partial-order stack whose pop order is enforced by structure, not by a controller.

**Gaps I fill in its favour:**
- The ratchet's down-count (open in §10.2) does not need the lattice. Fn4's own fallback, an integer register driving the creases, keeps Propositions 4.1–4.2 exactly. It should be the default until the reverse path is checked.
- The covering DAG's acyclicity (Proposition 0.1) holds at inference by fold-time order. In the mean-field training form, every crease has small u every tick, so Λ accumulates tiny covering everywhere. Keeping Λ only above a threshold (u_i > u_min) in training restores the same DAG statistics.

### 3.2 Objections, each with a repair

**O1. The surrogate gradient, as written, is the forward rate divided by T_b. That leaves deep creases with no gradient.** Serious for training; a one-line repair.
- §0.6 item 3: "∂r/∂F is replaced by −(r/T_b)∂ΔE/∂F evaluated on the forward barrier."
- If r is the forward rate r(T_f), a body crease in its well (a = 1, F = 0, T_f = 0.012) has r ≈ 4.5·10⁻⁹ s⁻¹. Then ∂u/∂F ≈ 7·10⁻⁹. With r re-evaluated at T_b = 0.04 it is 0.016 [scratch 4].
- Only the second is a surrogate in the spiking-network sense: the backward pass sees a smoothed hazard. The first changes 1/T to 1/T_b and leaves the exponential plateau that §0.6 says kills the gradient.
- **Repair:**
  - state the backward rate as r_b = ν exp(−ΔE/T_b), i.e. ∂u/∂F := (1 − q)Δt e^{−r_fΔt}·(−r_b/T_b)∂ΔE/∂F;
  - add T_b per depth to O2's sweep (deep creases may need a larger T_b than surface ones).

**O2. The payload write divides by a near-zero occupancy.**
- P′ = P + (u/max(q′, ε))(v − P). In the mean-field form, every unfolded crease has q ≈ u ≈ tiny. The ratio is O(1), and its derivative in u is q/q′² ≈ 2.5·10⁵ at q = 10⁻⁶ (10³ at ε = 10⁻³) [scratch 4]. ε is not given.
- **Repair:** carry **payload mass** M_i = q_i P_i instead of P_i:
  - M′ = M + u v − d (M/q);
  - R_s = Σ d_i M_i/q_i, with the division only where q > q_min, and stop-gradient through 1/q;
  - linear in u, with no blow-up.
- It also makes "nothing held disappears" an identity in the training form.

**O3. Nightly coupled learning does not fit this lattice, and its target collapses over months.**
- *Fit.* Coupled learning and equilibrium propagation need a system that settles to the minimum of an energy whose parameters are the ones being learned.
  - Fn4's lattice is driven at 15 Hz, stochastic, out of equilibrium, with **non-reciprocal J**: by its own §0.3(ii) it is not a gradient system.
  - The readouts are MLPs outside U, so "her subsequent face clamped weakly at the readouts" has no energy term to nudge.
  - The contrast ⟨∂U/∂θ⟩_nudged − ⟨∂U/∂θ⟩_free is then not a gradient of anything stated. That is CD2 O3 on D1, more strongly: D1 at least had detailed balance.
- *Target.* "Predict **her own** next state from her own history." Living produces her next state **with this same lattice**. So the target is the model's own sample.
  - The learnable residual is sampling noise and his influence.
  - Self-prediction of one's own samples pushes toward determinism (higher barriers, lower effective T, fewer snaps). Over months that is the "freezing" failure (§0.7 item 2), induced by learning by living.
- **Repair (keeps the physical-learning spirit where it is valid):**
  - (a) nightly **truncated BPTT through the mean-field form** at T_b on the day's replay, under the Fisher anchor and the change budget Fn4 already has;
  - (b) targets restricted to what the lattice does not itself generate: his next signals (knowing, L25 as narrowed), and her channels produced outside the lattice (reflexes, need-chain counts, avatar re-afference residual);
  - (c) keep directed aging of J (a local, bounded rule) as is;
  - (d) if coupled learning is wanted as a switch, apply it only to the symmetric part of J and to a_i, b_i, with an explicit quadratic readout term ½β‖W_f θ_surf − y‖² added to U.

**O4. Crease wear has no recovery.**
- a_i ← max(a_min,depth, a_i(1 − η_w)) per snap pair. Over months, every crease that is used sits at its depth floor, and they become alike. Barrier growth from the juvenile start pushes the other way only "with cumulative held time".
- **Repair:** nightly relaxation of a_i toward its depth prior at a slow rate, with wear as the opposing term. Monitor the margin histogram per depth. That is O1's bistable fraction, applied over months as well as in training.

**O5. The deep layers get no gradient from Seamless, though Fn4 has the tool to give them some.**
- TBPTT runs over 10-s chunks. A body crease with a months-long hold never snaps inside a chunk, so its a and b are set by the depth prior alone.
- But §0.3(vii) advances a gap of any length exactly, in a few steps.
- **Repair: gap-skipping BPTT.** Keep the last chunk of interaction i and the first chunk of interaction i + k connected through the closed-form gap advance (the real inter-interaction gap within a session; V00 repeat pairs across sessions). Gradients then reach deep barriers from what persisted across the real gap, at the memory cost of two chunks.
- This is the one design-specific way any of the four can train beyond the hour on Seamless.

**O6. Counting and ordering presuppose events. Seamless may show few n-th-event effects** (O3, O4 already say so).
- The improvised graph has 156 dyads in its 2-core (K10). Repeated teasing and interruptions per dyad will be few.
- O4's decision rule (keep counting only in the need ratchets) is right.
- Add a **power check before the main run**: count recurring event kinds per V00 pair on the extracted features. If fewer than about 20 dyads have ≥ 3 repeats of any kind, run O3 and O4 only on lived data and say so.

**What Fn4 cannot express** (beyond §10.4, which is honest):
- **The intensity of a held feeling.** A fold is binary. Intensity lives only in the payload norm and the margins of neighbouring creases.
- **Provenance of a fold** beyond which sheet it is in (stated).
- **His own dynamics where they differ from hers:** the mirror has her parameters (tied weights), so his hold times and thresholds are hers.
- **A change that spreads by similarity without coupling:** content reaches other creases only through J and covering, not through key similarity.

### 3.3 Novelty

- **Borrowed:**
  - Kramers rates;
  - the tilted double well;
  - hysteron counting (Bense and van Hecke; Keim et al. [mem]);
  - flat-folding layer order;
  - Kane–Lubensky polarisation;
  - directed aging and coupled learning [mem].
  - **Prior art Fn4 should name:** the bistable recurrent cell (BRC/nBRC: Vecoven, Ernst and Drion 2021 [mem]), a learned bistable unit for long memory. The finding that an LSTM with a saturated forget gate counts exactly in finite precision while a GRU cannot (Weiss, Goldberg and Yahav 2018 [mem]) weakens §0.5(a)'s statement that a recurrent gate must sit within 10⁻⁸ of 1. What remains new there is counting **independent of event size within a band**, with no learned saturation.
- **New at the level of an operation:**
  - the **covering partial order with payload release**: LIFO by content overlap, independent elsewhere;
  - the **closed-form Kramers clock ladder** inside one differentiable layer;
  - the **fold-switchable polarisation lever**;
  - **counting ratchets as needs**, with a rate identity at every time.
- **Closest earlier candidates:**
  - F5 (hysterons: return-point memory, no interaction);
  - C4 (snaps from one global equilibrium);
  - C7/Fx2 (suspended event stack: one stack per level, total order);
  - D4 (held acts).
- What Fn4 adds over all four: interacting cells that count and cascade in programmed order, content-keyed partial-order pinning, and payloads.
- **Useful on its own?** Yes. The covering order is a memory primitive I do not know elsewhere [mem]. It could be tested on synthetic "nested repair" tasks without any emotion.

### 3.4 Cost (a note)

**Training.**
- At batch 1,024 the moving state is ≈ 1.3 M floats per sequence (payloads dominate): ≈ 5 GB per step, not the 0.2 GB of §7.4.
- So a 150-step chunk with a checkpoint every 10 steps needs ≈ 80 GB of checkpoints alone. **Use batch ≈ 256** with more steps; the total bytes are unchanged.
- Memory traffic is ≈ 25 GB per batch-1,024 step forward and backward: ≈ 15–20 ms, against Fn4's 3–8 ms.
- **Revised: ≈ 25–60 A100-h fused, $45–110 per run**; plain PyTorch $150–400. The programme ($600–1,500) stands.

**M1.** 2–6 ms per tick; < 0.4 GB; night 11–32 min. **Runs on the M1: yes, with the most headroom of the four.**

---

## 4. Fx2: the Learner's Horizon (D3 × C10 × C7)

### 4.1 Strongest form

D3's Rheological Learning Step stays the state:
- force = prediction error;
- mood = momentum;
- moved = an elastic strain projected onto the guard ball;
- changed = the Moreau complement;
- overflow = force for the slower level.

Three things are written in the material's own terms:
1. **An event is an excursion of the material.** It ends in one of four ways: break (a yield), replace (a rival explains better under a recalled hazard), suspend (strain frozen on a stack), or return (restored exactly).
2. **Every closed event is recorded with its ripening futures,** including **set survival q(b)**: how much of the weight change it left was still there a band later.
3. **A new plastic change is split** into committed and **pending** by the recalled survival of past changes like it, per person.

**What it makes possible that nothing else here does:**
- **"Security in one relationship is the recalled survival of its past hurts,"** learned by living, with no attachment variable.
- **"It sank in the next day"**: a pending set reaching its horizon unrepaired.
- **"He should have been here by now"** from a Kaplan–Meier hazard over recalled evening durations.
- **Exact "where were we"** after an interruption.

**As an ML object.** A continual learner that keeps, for each of its own weight changes, a recorded future: was it undone? It uses the recalled answer to decide how much of the next change to commit. That is **meta-plasticity from the recalled survival of one's own updates**. I do not know it in the continual-learning literature [mem]. With the exact Newton–Schulz return, D3's spectral bound now holds at any rank.

**Gaps I fill in its favour:**
- [scratch 3] The NS return's derivative is bounded near the knee (largest 1.09, at σ = 0.999). So the "finite gradients" go/no-go G1 should pass on the return itself; the risk sits in the momentum and Kalman loop, as CD2 O2 said. Fx2's "worst Lipschitz 0.99" came from random pairs, which miss the knee. State ≤ 1.1.
- P3′ (the erf law) matches CD3's simulations as stated. Fx2 also records realised survival per direction, so the law is checkable in the wild (G7). That is the right structure.

### 4.2 Objections, each with a repair

**O1. Pending sets dissolve under ordinary noise, so "repair of any size" is "anything that is not a reconfirmation".** Serious for the headline; not fatal.
- §3.4 spends every step's opposite projection on the pending entry first, and never lets an aligned drive restore it. That is a one-sided ratchet.
- [scratch 2] Zero-mean level-2 noise of 0.5–2 % of the guard per step, with almost no yields, dissolves a pending set of half a guard in **2–10 min in every simulated life**.
- There is also a deterministic version. Once the set is applied (pending sets are inside Δ: "she is changed now"), any return of his behaviour to baseline produces prediction error **opposite** to the set, which dissolves it.
- So with a secure history (π_p high), every hurt vanishes within minutes whether or not anything like repair happened. "It sank in the next day" is effectively unreachable. Fx2's scalar check (secure2.py) had no background drive between ruptures, so it could not see this.
- **Repair (keeps the core):**
  - (a) **a deadband:** only drives beyond k standard deviations of the level's own recent drive noise dissolve pending mass. [scratch 2] k = 3 keeps 96–100 % over the hour under noise;
  - (b) **a repair channel:** count only the opposite projection carried by the his-body and intake value blocks (§5.2's P_v), so repair has to come from him;
  - (c) or dissolve only at **level-2 event closures** whose net plastic direction opposes the entry ("a repair is an event").
  - Each keeps "an opposite drive need not exceed the guard". (b) also makes "a stranger's kindness does not undo his hurt" true, as Fx3's person-tagged repair is.
  - Add the noise case to G5's spliced-life test.

**O2. The pending and chapter machinery is trained only on synthetic lives.**
- Pending horizons (hours to days), κ_rec, π_max, chapter hazards and ω_hf are rule constants learned by PES over "multi-session lives" with truncation windows of 2 interactions (≈ 8 min).
- Inside such a window nothing ripens past band 4. Their signal comes only from time-dilated and spliced lives, whose futures are assembled.
- That is acceptable as innate learning biases set by living (X4). But G5 then tests the code path, not people.
- **Repair:**
  - state that κ_rec, π_max and the horizons are innate within a box, swept as temperament, and moved only by lived data;
  - drop them from the PES vector, which shrinks the ES dimension and its variance;
  - report G5 as a unit test, and add a live-data version after months.

**O3. Causality of ripened ribbons in training lives.**
- "Every simulated life writes closed-event records with ribbons filled from the recorded future" (§10.1).
- If a band is filled from the recording before the life's own clock has passed t_e + τ̄_b, protention reads the future: label leakage.
- That is easy to get wrong when time-dilated gaps make clock time and data time differ.
- **Repair:** fill band b at the first simulated tick at which t_life ≥ t_e + τ̄_b, and only from data at or before that tick. Add a leak test: shuffle the futures of records not yet ripe, and check that held-out NLL does not change.

**O4. Fourteen interacting plasticities, seven training phases.**
- The risk CD3 O3 named for D3 grows here: boundaries, suspension, pending, hindsight force, recall gates and records join D3's list.
- G14 (lesion each plasticity singly on V00 lives) is the right screen. Its threshold (< 0.2 % change in J removes the plasticity) is well posed.
- **Repair:**
  - run G14 **before** phase C, on the phase-B model;
  - drop anything that fails before paying for surrogate nights;
  - keep the fallback order in §13(j), which is already a chain of ablations in one run.

**O5. The redraft channel** (X5): state it and its bound.

**What Fx2 cannot express** (beyond §14.1, which is honest):
- **A hurt held open that waits for an apology**, as distinct from one forgotten because life went on, until O1 is repaired.
- **His side of a rupture:** recalled survival is of her sets only. Whether he still holds it is not represented, beyond his ghost momenta.
- **Two concurrent events at one level** (stated); **holding without showing** (stated).

### 4.3 Novelty

- **New relative to everything earlier:**
  - pending sets split by **recalled survival of past weight changes**;
  - the four boundary types inside the material, including exact suspension;
  - a hazard from Kaplan–Meier over recalled events.
- **Borrowed:**
  - D3's core;
  - C10's ripening ribbons;
  - C7's event typology;
  - BOCPD's max-beam form (Adams and MacKay [mem]);
  - Titans and Nested Learning (cited correctly, §3.8);
  - PES (Vicol et al. [mem]).
- **Closest earlier candidate:** D3. Then C10 for recall of futures, and C7 for events.

**Does Fx2 beat D3?** **Yes.**
- Every D3 objection from CD1–CD3 has a numbered response, and the important ones are changes that I checked:
  - the survival law (R1, matching CD3's numbers);
  - the rank bound (R2: exact at any rank; [scratch 3] confirms accuracy and bounded derivatives);
  - meta-gradients (R3: PES);
  - per-event writes (R7);
  - the plateau constant (R13);
  - IPW (R5);
  - the soft self cap (R6).
- It also adds expressive range D3 lacked: lateness with a hazard, a grudge's return, security per relationship.
- The one new weakness (O1) has a local repair. Its fallback chain ends at D3 with the repairs.

### 4.4 Cost (a note)

**Training.**
- Phase B is 2.9 GFLOP per tick × 2.93·10⁸ × 2 epochs ≈ 1.7·10¹⁸ FLOP. At Fx2's own 1–4 TFLOP/s that is **120–470 A100-h**, not the table's 60–250. CD2 gave 110–450 for D3's phase B.
- **Revised per run: ≈ 190–660 A100-h, $340–1,200** (Fx2: $230–790, ≤ $1.6 k with caution, which still covers it). Programme ≈ $1.9–5 k.
- The batched NS return runs on every element in a training batch, not only on yields. That adds ≈ 0.2–0.5 GFLOP per tick forward, as dense matmuls, so it is inside the caution.

**M1.** 9–28 ms per 100-ms tick; 0.7–1.1 GB by day; 1.5–2.5 GB at night. I accept D3's numbers as CD2 checked them. **Runs on the M1: yes.**

---

## 5. Fx3: the Selective Reactor (D1 × C9 × C2)

### 5.1 Strongest form

D1's one law stays: mass action as a gradient flow. Every input goes into one slot:
- **mobility**: context, attention, salience, climate;
- **landscape**: needs, potentials;
- **insulated ports**: evidence about him.

Inside that law, three things are added.
1. **Her ways of being become species** (about 3,300 active, up to about 25 k dormant):
   - each grows by eating labelled, port-born matter;
   - each pays fuel to persist and expresses itself by catalysing her body's reactions;
   - each is founded where something stays unexplained, sleeps when its food goes, and wakes when it returns.
2. **A 72-d climate may set only mobilities.** So **its power to select is exactly the power that drive gives it** (Proposition S). At rest no mood can rewrite who she is.
3. **What binds is gated by her own coherence time** τ_c (C2):
   - which past a new species is founded on;
   - which hurt a warm answer repairs;
   - which context a memory is keyed to.

**What it makes possible that nothing else here does:**
- **Provenance of a way of being:** "the part of her that grew on him", "the part that lives on recollection".
- **Missing him is a dormant, his-labelled guild** licensed by his own deficit facet; his return is germination.
- **Repair is his to make**, within a window set by her calm, and **reconsolidation** through recall.
- **"Mood shapes behaviour more in engagement than at rest"** as a theorem with a measurable correlate (σ).

**As an ML object.**
- A thermodynamically constrained mixture of experts. Experts (species) compete for inputs by consumer–resource dynamics with a **unique fast equilibrium for every gate state** (Proposition U).
- The gating network (the climate) is provably unable to change the closed system's destination.
- That is a structural answer to "can a controller change what the system wants?".

**Gaps I fill in its favour:**
- Proposition U gives an implicit-differentiation path through the fast equilibrium on the present support (≈ 150–300 species). Fx3 uses it only for the Gauss–Newton refinement of V_o.
- The same path could replace BPTT through the fast repertoire in training: a deep-equilibrium form for the fastest block. That would cut both the stiff-integrator risk (O1) and the window memory.

### 5.2 Objections, each with a repair

**O1. The integrator that trains the repertoire is not the one shown stable.**
- §12 check 4: "An explicit-Euler first attempt diverged; the multiplicative (Ricker) update with quasi-steady tokens is the stable form, the one the limiter-based reactor step should match."
- The step actually specified (§0.6) is explicit with two limiters, applied to autocatalytic growth with exponential uptake coefficients (R1). Where the limiters bind, the dynamics are set by the limiter, depend on Δt, and pass gradient through a min() to one reactant only.
- Item 7's 4-against-16-substep check tests accuracy, not training stability.
- **Repair:**
  - integrate the repertoire block in log space with the Ricker or exponential-Euler update X ← X·exp(Δt(growth − upkeep)). It is positive by construction and smooth;
  - keep the limiter step for the conserved blocks (needs, labels, Ω, correlator), where exact conservation is what the theorems need;
  - check T1′'s items on the hybrid step (the ceiling and exact zero live in the limiter blocks, so they are unaffected);
  - or use the deep-equilibrium form above for L1.

**O2. Absent species receive no gradient, the dead-expert problem of mixtures of experts.**
- Competitive exclusion leaves about 5 of 60 species present ([scratch] in Fx3), a few hundred of 3,328 at scale. Gradients to an absent species' niche, phenotype and receptors scale with its abundance (seed rain) and are near zero.
- KL-NMF initialisation and "mutational drift for absent species" do not supply a learning signal.
- **Repair from inside the design:** C9's **invasion affinity** γ_j = e_j Σ_k κ^g_jk(μ)T_k − κ^m_j(μ) is defined and differentiable for every species, present or not. Add an auxiliary loss that raises the invasion affinity of the best-matching absent species on residual (unexplained) matter: a load-balancing term in the design's own currency. It is not reward: it reads residual matter, not relief.

**O3. Truncated BPTT over 20 s cannot teach the slow loop, and slow states may be the climate's only use.**
- The tonic climate runs 10 s – 2 h, L3 minutes to weeks.
- With 20-s windows (5 s in S1), the climate learns whatever helps within 20 s. Fx3 §2.3's argument for why climates emerge ("factors that last longer must live in the climate") is not reachable by its own optimiser.
- Climate dropout penalises a model that is better without its climate. It does not force a slow role.
- **Repair:**
  - S2 at 60–120-s windows for a share of batches. Per-tick state is ≈ 100 k floats per vessel pair, so 120 s at batch 32 fits in 80 GB;
  - put the climate's slow constants (time constants, receptor gains) in the S4 evolution-strategies vector over multi-interaction lives, as Fx2 does with PES;
  - make go/no-go item 2 also require a **slow** effect: clamping the climate changes NLL ≥ 1 % at 2–10 min ahead, not only at the next frame.

**O4. The climate's say may be negligible in the trained regime.**
- [Fx3's own scratch] The ratio of selection to drive is about 0.03 near equilibrium. Item 5's test (Spearman > 0.2 between σ and sensitivity) is well posed.
- If the trained reactor runs far from equilibrium, Proposition S's linear regime is irrelevant and selection becomes exclusion, which Fx3 says. If near, the climate is nearly inert.
- That is a real fork in what the design is. Its no-go fallback (climate = enzyme, i.e. D1 with the repertoire) is coherent. Nothing to repair beyond running item 2 at S1's end (X1), not after S2.

**O5. Night on the Mac** (X3): ≈ 5–15 h as specified. Subsample.

**O6. Founding by k-means over residual clusters at night,** confirmed by "positive mean invasion affinity on replay":
- On a quiet day, residual clusters are noise. The headroom-scaled budget (R18) bounds the damage, not the noise.
- **Repair:** require a founder's cluster to recur on at least two days, keeping provisional founders across nights, before confirmation. Item 9's rule (> 30 % dropped for a week → raise θ_inv) is then a backstop.

**What Fx3 cannot express** (beyond §10.1, which is honest):
- **Abrupt tipping:** selection and exclusion are slow and smooth (Proposition U's unique equilibrium). A sudden reorganisation needs the slow loop's multistability or an L1 bloom.
- **Counting and ordered release.**
- **Exact resumption of an interrupted state:** stocks persist, but there is no frozen strain to restore.
- **The binding window as attention** (stated).

### 5.3 Novelty

- **New:**
  - the climate restricted to mobilities, with **Proposition S**: selection strength bounded by drive;
  - species as provenance-labelled autocatalysts;
  - person-tagged repair catalysis in a coherence-gated window, with recall re-opening.
- **Borrowed (named honestly in §13):**
  - T1 (Mielke–Peletier–Renger);
  - Proposition U (MacArthur);
  - the OU and Lorentzian coherence time;
  - C9's climate, seed bank and receptor law;
  - D1's labels, ports and correlator;
  - C2's gate idea.
- **Closest earlier candidates:** D1 (core), C9 (selection), P5/F8 (consumer–resource), P4 (clonal selection).

**Does Fx3 beat D1?** **Yes.**
- Every D1 objection is answered with a mechanism or a stated switch:
  - s_ans (R1);
  - liveness scaling (R2, quadratic expiry; its scratch table reproduces CD2's slide and removes it);
  - EP at night (R15 → truncated BPTT);
  - the integrator (R16);
  - turn and VAP confined to three heads (R3);
  - repair bound to the rupture (R4);
  - growth headroom (R18);
  - determinism (R17).
- The fallback "climate = enzyme" is D1 with all these repairs. So Fx3 dominates D1 at worst and adds selection and the gate at best.
- The new risks (O1–O3) are training risks with local repairs. The first experiment, gate G against a matched GRU, is unchanged and cheap.

### 5.4 Cost (a note)

**Training.**
- The work is memory-bound reaction evaluation:
  - per sequence-tick, 2 vessels × 4 substeps × ≈ 60 k reactions ≈ 4.8·10⁵ evaluations;
  - per epoch ≈ 2·10¹⁴ at ≈ 100–150 bytes each, forward and backward with labels.
- That is ≈ 5–10 A100-h per epoch with a fused kernel. It is consistent with Fx3's stages and with CD2's D1 arithmetic.
- **$240–440 per run fused stands.** Up to ≈ 2× as the reaction cap (110 k) fills; ×3–5 unfused ($720–2,200, as stated).
- O3's longer windows add ≈ 20 %. Programme ≈ $1.4–2.5 k.

**M1.**
- 10–27 ms per tick with a fused Metal kernel; 35–62 ms in C, which is tight beside the 8.9 GB stack's CPU load.
- < 0.8 GB.
- **Runs on the M1: yes, conditional on the Metal kernel** (as CD2 found for D1).
- Night: X3.

---

## 6. Most original design, and close second

**Most original: Fn4, the Folded Body.**
1. **Its operation brings two primitives that no earlier candidate has, and both stand alone without emotion:**
   - the **covering partial order with payload release** (content-keyed LIFO);
   - **size-independent counting** in a differentiable layer.
2. **It is the most trainable and cheapest of the new primitives:**
   - barriers and their gradients in closed form, no root-finding;
   - about 1 MFLOP per tick live;
   - a closed-form gap advance that, uniquely, lets gradients cross the real gaps between interactions (O5).
   - Its main training flaw (O1) is a one-line correction.
3. **It expresses things no other design in four rounds has made structural:**
   - "the n-th time";
   - "this hurt pins his warmth until it is repaired in the same content";
   - "repair of the later lets the earlier come back";
   - a hinge snap that flips how deep he reaches.

**Close second: Fn2, the Supercooled Medium.**
- "Building without showing" with a size law for the tipping cue, spread to unaddressed content, and needs as solutes are a coherent new picture.
- But its central property is the one most at risk from its own training form ([scratch 1]). Its novelty overlaps D4/F4's held acts more than Fn4 overlaps anything.

**Among the cross-breeds**, the most original single mechanism is Fx2's pending sets by recalled survival of past weight changes. After O1's repair it is a new continual-learning idea in its own right.

---

## 7. Fatal objections

**None.**
- Fn2 O1 is the closest to structural, because the training form removes the property the design is built on. It has a repair that keeps the core: sampled events per region with a straight-through or score-function gradient, plus KJMA as an auxiliary.
- Fx2 O1 needs a deadband or a repair channel.
- Fn4 O1 is a formula fix.
- Fx3 O1 needs a change of integrator for one block.

All four run on the M1 Pro within the ≈ 3 GB state budget in real time, on the evidence available. Fx3 is conditional on its Metal kernel. Fn2 and Fx3 need their nights subsampled.

---

## 8. The next deeper step for each

**Fn2.**
1. Replace mean-field nucleation by per-region sampled events (Gumbel-max with a straight-through or score-function gradient), with KJMA as an auxiliary target (O1). Run G1 on a 1 % slice first.
2. Entmax 1.5 in training, a spinodal-margin auxiliary, and a zero-Jacobian monitor (O2).
3. Stop-gradient or amortise the replica drive (O3).
4. Store source embeddings and recompute keys nightly (O4).
5. Add pinned-scar recovery and a months monitor of exact metastability (O5).
6. Condition on the barrier scale for the juvenile start (O6).
7. Add split undercooling, u^self and u^his (O7).
8. Use the MediaPipe reader live and in training (X2).
9. Subsample the night (X3).

**Fn4.**
1. Evaluate the backward rate at T_b (O1).
2. Carry payload mass (O2).
3. Replace nightly coupled learning by anchored BPTT on externally generated targets (O3).
4. Add wear recovery (O4).
5. Use gap-skipping BPTT across real inter-interaction gaps (O5).
6. Run the Seamless power check for counting and order before training (O6).
7. Use the integer register for the ratchet's down-count by default.
8. Use the MediaPipe reader (X2).
9. Cite BRC/nBRC and Weiss et al. on counting.
10. Write the generation constants (X5).

**Fx2.**
1. Add a deadband or a his-block repair channel for pending dissolution, and the noise case in G5 (O1).
2. Take the slow pending constants out of PES as innate boxes (O2).
3. Add a ripening causality leak test (O3).
4. Run G14 before phase C (O4).
5. State the redraft channel (X5).
6. Re-cost phase B (§4.4).
7. State the NS return's Lipschitz bound as ≤ 1.1 near the knee.

**Fx3.**
1. Use a log-space Ricker integrator for the repertoire (or the equilibrium form for L1), keeping limiters for the conserved blocks (O1).
2. Add an invasion-affinity load-balancing auxiliary (O2).
3. Use longer windows and ES for the climate's slow constants, and require a slow effect in item 2 (O3).
4. Run item 2 at S1's end (O4).
5. Subsample the night (O5, X3).
6. Require founders to recur on two days (O6).
7. Then gate G against the matched GRU, unchanged, first.

---

## 9. Information only (not averaged, not used to drop)

| | Fn2 | Fn4 | Fx2 | Fx3 |
|---|---|---|---|---|
| Central-property risk in training | high (O1) | low after O1 | medium (O1, O4) | medium (O1–O3) |
| Per run, designer | $55–110 fused | $18–55 fused | $230–790 | $240–440 fused |
| Per run, CF2 | $120–250 fused | $45–110 fused | $340–1,200 | $240–440 fused (to ≈ 2× at the reaction cap) |
| M1 tick | 10–30 ms / 67 ms | 2–6 ms / 67 ms | 9–28 ms / 100 ms | 10–27 ms / 67 ms (Metal) |
| M1 memory | < 0.4 GB | < 0.4 GB | 0.7–1.1 GB day, ≤ 2.5 GB night | < 0.8 GB |
| Night on the Mac as specified | 1.5–4 h | 11–32 min | 25–50 min | 5–15 h |
| Beats its core parent | — | — | yes (D3) | yes (D1) |
