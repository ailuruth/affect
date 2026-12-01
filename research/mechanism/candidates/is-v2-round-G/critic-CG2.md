# Critic CG2, IS-v2 round G: Gn1, Gn3, Gx1, Gx2 (ML, training on Seamless, the Mac, months of learning)

Written 2026-12-01 by critic CG2, who designed nothing and critiqued nothing earlier in this competition.

**Read:** round-G/00-brief.md; round-F/00-brief.md; round-E/00-brief.md (items 2–3) and pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all decisions, the sixth, the last two sections); brief.md Principles; constraints.md as annotated; round-A/00-critic-brief.md (REPLACEMENT PROCEDURE); candidates.md (all rounds, with the shared findings of rounds E and F); notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md. **Reviewed in full:** Gn1, Gn3, Gx1, Gx2. **For the crosses:** E5, E2 and E4 in their core sections (law, training, M1, gates), round-E-summary.md, and the E-sections of critic-CE1, CE2 and CE3. I did not open Gn2, Gn4, Gn5 or any other round-G critique.

**Procedure** (sixth decision): for each design, strongest form, objections each with a repair (FATAL only if no repair keeps the core idea), what it cannot express, novelty, cost last. No scores, no averaging. **[ran]** marks a check I ran with numpy/scipy (and the `ripser` package in a throwaway venv) under /tmp/claude-0/cg2/, outside the repository. **[mem]** marks a citation from memory with no repository note.

---

## 0. My checks, in one table

| Design | What I checked | Result |
|---|---|---|
| Gn3 | The WFC sharpness root β(r) and its implicit gradient as a group's rate r → 0 (the moment a channel rises above the water), K = 64 codewords | **dβ/dr and dE_P[d]/dr grow as r^(−1/2)**: dβ/dr = 4.1, 12, 38, 120, 379, 1,200 at r = 10⁻¹ … 10⁻⁶; β = √(2r/Var_π d) to 3 digits. The value is continuous, the slope is infinite at the water line. Since r is linear in (σ² − θ) there, **dP/d(news) is unbounded for every group that has just crossed the water**. See Gn3 O1 |
| Gn1 | Persistent H₁ of one W = 48, r = 16 window with a compiled reduction (ripser 0.6.15, C++ core, called from Python) | **1.9–2.9 ms per window; 4.4 ms with cocycles** (which the representative cycle needs). Gn1 assumes 0.3–1 ms. 3–5× the CPU pool; still affordable (Gn1 cost) |
| Gn1 | Dead heads at initialisation: a loop in 2 of 128 latent dimensions, isotropic noise per dimension σ, seen through a random 16 × 128 metric P versus an aligned P (top H₁ life in units of the median step, 40 windows each) | σ = 0.02: random P 2.51, aligned 5.17. σ = 0.05: random 0.74, aligned 3.29. **σ = 0.10: random P 0.18 against a no-loop floor of 0.13; aligned P 1.60.** A random metric hides a real loop as soon as noise is comparable to it, so the gate σ((ℓ − τ)/s) is shut and no gradient reaches P through the loop path. See Gn1 O1 |
| Gx1 | Applying four non-commuting CPTP blocks in a random order per frame (Gx1's sampled-Shapley attribution) against one fixed order: 16-dimensional state, unitary blocks of step size g | Spread between orders ≈ g × the step's own movement: **2 %, 5 %, 11 %, 26 %** of the step at g = 0.02, 0.05, 0.1, 0.25. The random order does not only attribute; it changes E5's frame law into a random-order Trotter step. See Gx1 O3 |
| Gx1 | Share of a slow baseline's live change reached inside one Seamless pair (≈ 9 interactions ≈ 30–35 min; constraints.md K10) | 1-week baseline: **≈ 0.3 %** (≤ 1.7 % at ω_max = 5); 1-h baseline ≈ 40 %. Stage 3 can identify the write weights only through the fast baselines. See Gx1 O1 |
| Gx2 | Cost of the 1-Hz LOBPCG refresh with keel condensation (ũ_Q = −K_QQ⁻¹K_QB ũ_B), by count: 128 operator applications × 2 iterations, each needing a K_QQ solve; E2-scale frame (6,400 members, ≈ 0.3–0.9 MFLOP per member matvec); inner iterations from CE2's E2 runs (37–129 at 10⁻³ for massless static solves) | **≈ 5–30 GFLOP per refresh per sample**, against Gx2's ≈ 1.2 GFLOP, and of the gather/scatter kind, not dense GEMM. A dense batched Cholesky of the 2,688-dimensional keel block (≈ 6.5 GFLOP, once per refresh) is the cheap fix in training; a sparse factorisation on the M1. See Gx2 O1 |
| Gx2 | GT4 asks ≤ 10⁻¹⁰ relative configuration change per retune step; the retune is a projection onto self-stresses by the PCG E2 already runs | CE2's measured projection on a near-Maxwell frame: **101–355 iterations (tol 10⁻³–10⁻⁶) at ε = 10⁻³, 168–1,917 at ε = 10⁻⁶**. A 10⁻¹⁰ silence needs the far end of that, every second tick. Retuning in an explicit self-stress basis makes silence exact without any solve. See Gx2 O2 |

---

## 1. Findings shared by the four (stated once)

**S1. Always three snippets (round-E shared finding; CE2 X3).**
- Gn1 ("up to 3"), Gn3 ("≤ 3") and Gx1 (E5's "≤ 3", carried unchanged) let the snippet count vary with the state: up to 2 bits per call that carry state, not content.
- Gx2 already writes "exactly three whenever three exist, in time order".
- *Repair:* adopt Gx2's rule in Gn1, Gn3 and Gx1.

**S2. Go/no-go rules in "% relative NLL" (round-E shared finding; CE2 X2).** A continuous NLL can be negative and moves with standardisation, so a percentage of it is not a fixed bar.
- Gn1 O2 (≥ 1 % overall, ≥ 5 % flagged); Gn3 G1 (≥ 1 % relative), G5 ("within 5 %"); Gx1 G-X rule 1 (≥ 0.3 %), open 5 (0.5 %), G-B2 (1.0 %); Gx2 GT1 and GT2 (≥ 1 %).
- Already absolute: Gx2's GT0 (ΔR² ≥ 0.001) and its next-session rule (0.02 nats/frame, from E4); Gn3's G8 (top-1 ≥ 30 %); Gn1's O4 and O9 (ms; turns); Gx1's G5 (AUC).
- *Repair (all four):* write each rule in nats per frame with a person-cluster bootstrap, or as a fraction of the gap between a persistence baseline and the best arm (E4's test-1 form). Same decisions, well-posed numbers.

**S3. Slow state is trained at a small fraction of its live size (round-E shared finding; CE2 X1).** Seamless gives a pair about 30–50 minutes. Every design here reads something slower:
- **Gn1:** the session scale has W = 48 points at one per 75 s, i.e. a 60-minute window, longer than most pairs' recorded time, so session heads train on windows that are one half to two thirds empty; the life scale and the keepsake memory are untrainable from Seamless (stated); the bond reservoir (λ = 0.025 per hour) moves within a session only at high intake.
- **Gn3:** q̄^day, q̄^mon, q̄^life, q̄_j and q̄^rest_j (3-week half-life) sit near the population marginal in every training window, so the prior exponent b on q̄_j and the mood descriptor KL(q̄^day ‖ q̄^life) are fitted on inputs near zero.
- **Gx1:** K_j is the mutual information of the week baseline, which moves ≈ 0.3 % of its live change inside a pair ([ran]). r_j and o_j have a two-week half-life.
- **Gx2:** inherits E2's creep spectrum to 10⁵ s (0.06 % in a 60-s window, CE2) plus its own hours-average Φ^close, tonics, keys and nightly t̄.
- *Repair (all four):* CE2's two tools. (1) **Age-corrected or count-normalised reads**: S/(1 − λ^age), or for usage tables a Dirichlet posterior mean (n₀ q_pop + Σ P)/(n₀ + n), which has the right scale after one minute and after one year. (2) **Burn-in starts**: a fraction of windows begin from a slow state produced by a stop-gradient forward run over a synthetic life (the same participant's other interactions; otherwise matched participants). Seconds of GPU per life.

**S4. The shared answer set (pre-s7-fixes.md addendum; binding from round H on).** His identified answers are responses on any channel attributed to a specific act of hers, after the echo window (same channel, ≤ 1.5 s) and within 30 s; a cross-channel response inside 1.5 s is an answer.
- Gn1 (K_j lags 0–32 s; echo = same channel within 1.5 s): matches, apart from the horizon (32 s, not 30).
- Gn3 (answers "another family, or lag 1.5–8 s"): the horizon is 8 s.
- Gx1 (E5's kernel, 8 s, per CE3): the horizon is 8 s.
- Gx2 (E2's kernel with E4's IPW; the horizon is not restated): to be stated.
- *Repair:* use the shared set at the next revision. Each design is consistent with the §7(a) convention itself.

**S5. Meta's face encoder is unreleased; only the shared webcam reader runs live (round-F shared finding).**
- Gn1, Gx1 and Gx2 train in the shared reader's space (blendshapes, pose, gaze), so live and training inputs match.
- **Gn3's Φ is trained to reproduce "his 137-d face code"** (§3.1), which is the Imitator code, while its §7.1 uses the shared reader. Live, there is no 137-d code. *Repair:* Gn3 §3.1 should say Φ is fitted to the shared reader's output over all Seamless video. Then train with webcam-like degradations, and run the reader in image mode, unsmoothed, with an augmentation-based noise floor (CE2 X5 and E2 O6). WFC's θ₀ is literally the sensor-noise level, so this matters more for Gn3 than for any other design.

**S6. Check the central property before the main run (round-F shared finding).**
- **Gx1's G-B0 and Gx2's GT0 are model-free**, cheap and can run first on released V00 features (CE2 X6). They are the best-placed gates in this set.
- **Gn1's O1 needs "a learned metric"**, so it runs only after training. *Repair:* run O1 first in a fixed metric (slow-feature or canonical-predictability directions of the shared features, or released V00 Imitator codes), at CPU cost, against IAAFT surrogates. A fail there is informative; a pass licenses the learned-metric version.
- **Gn3's G1 and G2** need a trained model. *Repair:* G2 has a model-free form. After a large change in one of his channels, test whether her response to his *other* channels drops over the next 300 ms, beyond a phase + person + session regression with the size of each channel's change as covariate. Run it on released features before the main run.

**S7. Gradients through each special operation (summary; details in each section).**

| Design | Special operation | Gradient as written | What breaks | Repair |
|---|---|---|---|---|
| Gn1 | persistence pairing; harmonic phase; ring read | diagram gradients a.e. to four points; phase through soft triangle weights; IFT through the harmonic solve | heads dead at init ([ran]); phase gradient only through triangles near ε_k; dual basis (ZᵀH)⁻¹ ill-conditioned when two loops coincide; ring-consistency loss can collapse V | loop-seeking init, τ annealed, ridge on (ZᵀH), stop-gradient target (Gn1 O1–O3) |
| Gn3 | reverse water-filling; KL-bisection; EMA Lloyd | IFT through β and θ, closed form | **r^(−1/2) singularity at the water line ([ran])**; exactly zero gradient below it (dead channels); recurrence through T, f, ŝ, E is nonlinear and sequential | quadratic onset of the rate, ρ = ∞ episodes, chunked BPTT with checkpointing (Gn3 O1–O3) |
| Gx1 | signed-area record; exchange matching (min of two debts) | none needed (record is a fixed input); stage 3 differentiates baseline writes w.r.t. five scalars | weak identifiability of K's write weights (S3); min and clip are piecewise; eigh backward if any ledger coordinate keeps a gradient into Feat | stop-gradient on ledger inputs; fit through fast baselines and say so (Gx1 O1, O4) |
| Gx2 | eigen-decomposition of tangent stiffness; Hellmann–Feynman; projection onto self-stresses | Hellmann–Feynman for eigenvalues, eigenvector gradients stopped | near-crossings (0.006 of mean spacing, Gx2's own C8) make the tracked basis and its first-order updates jump; refresh cost; projection conditioning | dense keel Cholesky in training; retune in an explicit self-stress basis; soft-min selection through crossings (Gx2 O1–O4) |

---

## 2. Gn1, the Persistent Dyad (Persistent Harmonic Readout)

### 2.1 Strongest form

If it works, Gn1 is the only design here whose primitive reads **the shape of recurrence**, not order, closeness or resonance.
- A window of the shared trajectory is filtered by distance in a learned metric. Each long-lived hole is a loop the pair actually went round.
- Its harmonic 1-form gives every point a **phase on that loop**. PHR uses the phase as an attention key: "what came a quarter turn ahead of now on this loop".
- **Continuation by phase, not lag:** the read is invariant to tempo, so a cycle gone round slowly and then twice as fast is predicted equally well. Gn1's own check: 0.117 error against 0.61–1.70 for an induction-style read.
- **Orbit against retrace:** going round something is distinguished from going back the same way. Attention's "nearest earlier point" cannot tell them apart.
- **A loop that exists only between two people** (cross-persistence χ_k > 0) with a canonical orientation, so "who chases whom" is a property of a cycle neither draws alone.
- **Stability:** bottleneck stability makes the loop inventory robust to jitter. That is a guarantee a recurrent state does not have, and Gn1 uses it twice: in the read, and in re-keying memories after metric drift.

**Affectively**, it names pursue–withdraw cycles, rumination (a session loop gone round with no exit), rupture (a long H₀ bar) and repair (the bar dying as the path returns) as geometric objects in her own coordinates. Anticipation is the ring read ahead on a matched keepsake loop. Snippets are "what was said the last time this cycle reached the point that comes next".

**Gap I fill.** The keepsake memory is a library of loop shapes (16 phase-bin centroids each) matched up to rotation and reflection. That is a memory keyed by **dynamical motif**, not by content or time: a new partner who starts the same pursue–withdraw loop retrieves the old relationship's ring. No other design here can retrieve by shape of interaction. That should be the headline of the evaluation (Gn1's "loop recall" test), not an afterthought.

### 2.2 Objections, each with a repair

**O1. Dead heads: at initialisation, no loop is visible, so no gradient reaches the metric through the loop path.**
- [ran] A loop living in 2 of 128 latent dimensions, with per-dimension noise 0.1, gives a top H₁ life of **0.18 under a random 16 × 128 metric** against a no-loop floor of 0.13; an aligned metric gives 1.60. At noise 0.05 the random metric shows 0.74, the aligned 3.29.
- The gate σ((ℓ − τ)/s) with τ "above the floor" is then shut on nearly every window. ∂ℓ/∂x exists only on the four endpoints of pairs that exist, and the ring read is weighted by the gate. The metric can only learn to show loops it already shows.
- A backbone 768 wide, trained by prediction, has no reason to put a loop in a 16-dimensional projection on its own.
- *Repair:*
  - initialise P_h from directions where loops are likely: slow-feature or canonical-predictability directions of the point stream (CE2 X1's K7 ranking), or the top pairs of a complex-eigenvalue DMD/Koopman fit, which are rotations by construction;
  - anneal τ from 0 over the first epoch, so weak loops carry gradient early;
  - an auxiliary warm-up term: the top life on real windows minus that on IAAFT surrogates of the same window (rewards loops that the data has and noise lacks; dropped after warm-up, so nothing is told to "make loops");
  - log the share of windows with an open gate per head; a head below 5 % after warm-up is re-initialised.

**O2. The phase gradient is not dense.**
- θ is a sum of ⟨h̃_k, γ_t⟩. h̃_k depends on the points only through the soft triangle weights Ŵ_k = σ((ε_k − f_t)/s), i.e. only through triangles whose filtration value lies within a few s of ε_k. z_k (representative cycle) and γ_t (shortest paths) are combinatorial.
- So "dense: θ depends on every step edge" (§0.6) holds for the value, not for the gradient. s trades gradient reach against phase sharpness.
- The dual basis H̃ = H(ZᵀH)⁻¹ is ill-conditioned when two selected loops nearly coincide (the "pairing swap" case), and the implicit differentiation through (B₂ŴB₂ᵀ + μI)⁻¹ scales as 1/μ near rank deficiency.
- *Repair:*
  - state s as a trained temperature with a floor, and report the share of edges with nonzero phase gradient;
  - ridge on the dual basis: H(ZᵀH + νI)⁻¹;
  - clip the implicit adjoint's norm per window;
  - O3 (stop-gradient on b and d) is the right fallback, and the same test should be run on the phase path (stop-gradient through Ŵ).

**O3. The ring-consistency loss can be satisfied by collapsing the values.** "R_k(θ + Δ) predicts the values at the step where the phase reaches θ + Δ" (loss 5) is met trivially by constant V.
- *Repair:* make V the backbone's own predictive features with a stop-gradient on the target side (BYOL-style), or score the ring read only through loss 1 (does the ring read improve the 1–10 s prediction?), with no separate consistency term.

**O4. Session scale longer than the data.**
- One point per 75 s with W = 48 is 60 minutes. A Seamless pair has about 30–35 minutes (median 9 interactions) and gaps between interactions.
- *Repair:* one point per 30 s (W = 48 is then 24 minutes), or W = 24 at 75 s. Pad and mask the rest. Train the session scale on concatenated interactions with the gaps marked, so loops do not close across a gap by accident.

**O5. The life scale cannot learn by living either.** One point per 10 minutes of shared time means a few dozen windows per month. Rank-4 adapters on copies of the session heads, stepped by SGD from that, will not move.
- *Repair:* keep the life-scale heads fixed (copies of the session heads, with the session-scale metric) and use them as descriptors and for memory merge. Learn only the keepsake memory there, which is additive and needs no gradient. O8's voids stay off until a steering test passes, as written.

**O6. Online adapter steps differentiate through persistence on the Mac.** A step per minute on ΔP_j needs the diagram, the harmonic solve and its adjoint for the last minute's windows. That is affordable (a few hundred windows), but it must run in a background thread with a time cap. *Repair:* state the cap (e.g. ≤ 200 ms of CPU per minute) and skip the step when the stack is busy.

**O7. Pre-§7 and shared findings.** S1 (snippet count), S2 (O2 in relative units), S3 (O4, O5, the reservoir), S4 (horizon 32 → 30 s), S6 (O1 after training). Fixed generation settings and "no fixed prompt note": exact.

**What Gn1 cannot express** (beyond its §13.1, which is honest):
- **One-shot events and first meetings:** a loop needs a return. A single decisive exchange (an apology accepted) is an H₀ jump and a backbone state, nothing more.
- **Anything slower than the session scale learned from data** (O4, O5).
- **Who crossed whom, in what order**, and **exchange inside a loop** (E1's and Gx1's objects): orientation is one sign per loop.
- **Fast affect whose loops the 2-Hz pairing misses**: phase extension covers continuation, not birth. A laugh spiral shorter than a few seconds is born late (sampling density, §0.7).
- **Fine content on a loop**: 16 phase bins.

**FATAL?** No. Every objection has a repair that keeps PHR.

### 2.3 Novelty

- **Closest earlier candidates:** E1 (the braid signature with a signed-area lead record), Fn1 (circulation and winding of vortices), C3.
- **Borrowed:** persistence layers and their a.e. gradients (Gabrielsson et al., Carrière et al., Hofer et al. [mem]); harmonic or cohomological circular coordinates (de Silva, Morozov and Vejdemo-Johansson 2011; Perea's sparse circular coordinates [mem]); sliding-window persistence for periodicity detection (Perea and Harer, SW1PerS [mem]).
- **New at the level of attention:** using the **circular coordinate of a persistent loop as an attention key**, so a read is indexed by phase on a cycle the data drew, with the gate set by persistence. I know of no layer that reads values at "phase now plus Δ" on a data-derived loop.
- **New in this repository:** the joint her × his loop with a canonical orientation, and a memory keyed by loop shape up to rotation.
- **Is the operation useful on its own?** Yes: for any quasi-periodic signal with tempo changes (gait, speech rhythm, sensor cycles), a phase-keyed read is a real alternative to attention with positional keys.

### 2.4 Cost (a note)

- **Training.** The backbone dominates the FLOPs: ≈ 1 × 10¹⁷ per epoch is consistent with the GPU note's 100–300k frames/s on an A100. The CPU pool is 3–5× Gn1's figure ([ran] 2–4.4 ms per window, not 0.3–1 ms): ≈ 50–110 CPU-h per epoch, about one hour per epoch on 96 vCPU, ≈ $20–60 over 8 epochs. The harmonic solves on GPU are small. **My figure: ≈ $120–400 per run** (Gn1: $90–330), **programme ≈ $1.2–3 k** with extraction and a sweep.
- **Live.** Pairing at 2 Hz × 8 heads × 2–4 ms ≈ 3–6 ms per 100-ms frame on the performance cores, plus 3–6 ms for the backbone: **≈ 10–25 ms per frame, 0.6–0.9 GB.** Runs on the M1: yes, contention with STT and VAP to be measured (O4 as written).

---

## 3. Gn3, the Narrow Reader (Water-Filled Code Step)

### 3.1 Strongest form

If it works, Gn3 gives the first design in which **seeing costs something**, and in which that cost organises perception, expression, mood and growth from one equation.
- **One shared budget in nats per tick**, split across her channel groups by reverse water-filling. A group under the water gets **exactly zero rate**: its posterior equals the prior bitwise, and nothing downstream moves.
- **Capture:** a sudden change in one channel raises the water level and silences others, as a discrete event. Gn3's own check: tired, a broad mouth smile takes the whole budget, the eye crinkle goes exactly unread, and she codes the smile with her own non-Duchenne codeword. Rested, she reads a Duchenne smile. **What she feels from the same face depends on her reserve**, by a threshold crossing, not a reweighting.
- **Successive refinement:** a held face is read coarse at about 70 ms and exactly at about 270 ms, and once read it costs nothing.
- **Reading him through her body** becomes literal: he is encoded in a codebook of her own body states, and what moves her is the payload of the states that would make what he shows, through channels that won rate.
- **Mood-congruent fill-in** that scales with fatigue; **familiar ease and strange effort** (a known partner is predictable, so cheap, so company rests her); **preoccupation** (inner groups take the rate and he sinks below the water).
- **Learning by living is Blahut–Arimoto spread over time:** her habits are the RD-optimal marginal of the life she lives; codewords drift toward what they encode; the codebook **grows by splitting where life made her read finer than her code could hold**, which localises development to the channels her partner uses.
- **Production by the same operation:** a tired agent smiles with the mouth only, and the sampled codeword is a native, logged randomised instrument.
- **Cheap and exact:** about 6 M trainable parameters, under 0.25 GB live, 2–6 ms per tick, and exact zeros everywhere a principle asks for one.

**Gap I fill.** The dual price ν = 1/(2θ) is a scalar output with a meaning ("what a nat costs her now") that no other design produces. It is the natural **effort signal** for the timing hazard and for when to call Claude (timing is outside the generation-settings rule). Using it there would give "too tired to start a sentence" a carrier without any new mechanism.

### 3.2 Objections, each with a repair

**O1. The implicit gradient is singular at the water line.**
- [ran] For small rate, KL(P_β ‖ π) ≈ ½β² Var_π(d), so β = √(2r/Var_π d) and **dβ/dr = 1/(β Var_P d) ∝ r^(−1/2)**: 4.1, 12, 38, 120, 379, 1,200 at r = 10⁻¹ … 10⁻⁶. The expected distortion, the posterior and the payload inherit the same slope.
- Because r_m = ½ Σ log₊(σ²/θ) is linear in (σ² − θ) at the threshold, **∂P/∂x is unbounded for every group that has just risen above the water**. With 16 groups competing every tick, some group is always near the line. Training will see sporadic gradient spikes that clipping hides but does not fix.
- Gn3's P4 check (IFT matches finite differences) is right where it was run, away from the line.
- *Repair (keeps exact silence and the hard budget):* give the rate a **quadratic onset**: r_m = ½ Σ_i φ(log(σ²_{m,i}/θ)) with φ(u) = u²/(2δ) for 0 ≤ u ≤ δ and u − δ/2 beyond. Then √r is linear in the excess, β is Lipschitz in the news, and φ = 0 below the water exactly. Solve θ on the modified curve (still monotone; one sort plus a few Newton steps). Report δ as a trained temperature with a floor.

**O2. Below the water the gradient is exactly zero: dead channels.**
- P1 (exact silence) means a group that is usually under the water never receives gradient into Φ, λ or its payloads. In Seamless, most of a listener's face channels carry little news most of the time.
- ρ_max is sampled per sequence over the temperament box, which helps only if the box reaches budgets that do not bind.
- *Repair:* in 10–20 % of training sequences set ρ = ∞ (the soft code of G1's ablation), so every group learns its payloads, and train the shared parts on both. This also makes G1's comparison fair (O4).

**O3. Training is sequential and memory-bound, not FLOP-bound.**
- Priors depend on P_{t−1} through T, on the felt trace f, on ŝ and on E: a nonlinear recurrence that no parallel scan covers. Stage-3 sessions run TBPTT over up to 60 s (900 ticks at 15 Hz).
- Storing the posterior (16.9 k numbers) and distances for backpropagation costs ≈ 0.25 MB per tick per sample in fp32; 900 ticks × batch 256 is ≈ 60 GB before activations. Batch must be small or checkpointed, and with small batch the sequential step count per epoch is ≈ 10⁶.
- *Repair:* checkpoint every 30–60 ticks and recompute; carry only the coarse posterior (32 per group) in the stored activations and recompute the fine level in backward; fuse distance + bisection (or Newton) + payload in one kernel per group, as Gn3 plans. Price it at Gn3's ×10 overrun until measured (§3.4).

**O4. G1 compares against an untrained setting.** "Held-out NLL with ρ live against ρ = ∞": the model is trained only over the temperament box, so ρ = ∞ is out of distribution and loses for that reason alone. *Repair:* O2's mixed training, or a separate ρ = ∞ run (cheap: tens of dollars). Also S2: state the bar in nats per frame.

**O5. Reading his face assumes a code that is not available live (S5).** Φ targets "his 137-d face code". *Repair:* fit Φ by analysis by synthesis to the shared reader's output, and set θ₀ from the unsmoothed reader's augmentation-based noise, measured on the operator's own webcam before deployment.

**O6. The innate warmth tags drift with the codewords.**
- 𝒜 and 𝒱 are "tags on coarse codewords at birth", and the codewords move by Lloyd nudges and nightly consolidation and split into children that inherit tags. Over months, a codeword tagged as a Duchenne smile can drift away from one, and bond intake reads mass on tagged codewords.
- *Repair:* define membership as an innate function of the codeword's motor part (an AU12 + AU6 form in control coordinates), recomputed nightly, or pin the motor part of tagged coarse codewords. Both keep "nothing learned targets his expressions".

**O7. The archive keeps the largest residuals, and nightly Lloyd uses the archive.** Eight exemplars "with the largest residual norm" are the outliers. Nightly Lloyd on day + archive pulls codewords toward them, and the no-forgetting check measures distortion on them.
- *Repair:* keep half the archive by reservoir sampling (representative) and half by residual (surprise). Weight the archive in Lloyd by its age-decayed count, not by residual.

**O8. Usage tables at months and years (S3).** The q̄_j exponent b and the mood descriptor are fitted near zero. *Repair:* Dirichlet-mean usage tables (count-normalised; right scale at any age) plus burn-in starts.

**O9. Pre-§7 and shared findings.** S1 (≤ 3 snippets → exactly three), S2 (G1, G5), S4 (8-s answer horizon → 30 s), S6 (G2's model-free form first). Fixed settings (max_tokens 160, temperature 0.9, K = 4) and "no fixed prompt note": exact. Draft choice by her own code length: K9-clean.

**What Gn3 cannot express** (beyond §10.3):
- **Expression finer than the codebook:** her face is the sampled codeword's motor part, smoothed. A juvenile with 2.6 k codewords has a coarse face as well as coarse reading. Blends of two codewords exist only through smoothing by T.
- **Rhythm and entrainment:** no oscillator, phase or beat. Turn rhythm lives only in the hazard and in first-order transitions T.
- **Sequence memory beyond first-order transitions**, usage tables and the felt trace: no episode is replayed in order.
- **Reading two weak channels at once when tired** (by design, and a real limit).
- **A partner whose warmth is not in the innate display set**, except through words.

**FATAL?** No.

### 3.3 Novelty

- **Closest earlier candidates:** P8 and D3 (water-filling as a nightly plasticity budget), A1 (an information bottleneck as a regulariser), F7/C8 and F4 (reading him through her body by inversion).
- **Borrowed:** Blahut–Arimoto, reverse water-filling, successive refinement, deterministic annealing (Rose), EMA codebooks (VQ-VAE), rational inattention (Sims) and policy compression (Lai and Gershman, repository note) [mem where marked by Gn3].
- **New at the level of attention:** a layer whose channels **compete for one hard rate budget**, where the losers get **exactly zero**, the **sharpness is an output** set by news against budget, and an exact **residual** and **price** are returned. Sparsemax and entmax give exact zeros inside one distribution; WFC gives exact zeros across channels, with a conserved total and a reported dual price. I know of no attention or gating layer with that contract.
- **New in this repository:** perception as encoding in her own body's codebook under a tiring rate limit, and development as codebook splitting where life demanded finer reading.
- **Useful on its own?** Yes: budgeted multimodal perception for any agent whose sensing has a cost (robotics, low-power streaming) can use it unchanged.

### 3.4 Cost (a note)

- **Training.** 30 MFLOP per frame-view is credible; the time is set by the sequential recurrence and memory (O3). Gn3's $30–75 per run assumes 0.5–2 TFLOP/s effective; with small checkpointed batches I expect the low end of that or below. **My figure: ≈ $80–300 per run, up to ≈ $750 at Gn3's own ×10 overrun**; programme ≈ $0.6–2.5 k with the extraction. The cheapest main model in this set.
- **Live.** ≈ 10 MFLOP and 0.5 M exponentials per tick on CPU through Accelerate: **2–6 ms per tick at 15 Hz is plausible, < 0.25 GB.** Nights: minutes for Lloyd and splits, 15–30 min for adapter replay. Runs on the M1: yes, with the widest margin of the four.

---

## 4. Gx1, Braided Openness (core E5 × donor E1)

### 4.1 Strongest form

If it works, Gx1 turns E5's closeness into an **exchange**, with a measurement that cannot be faked by copying, tempo or a recording.
- E1's signed-area (Lévy) record, widened to all her × his channel-family pairs and computed in her own body's coordinates, measures **who led whom**. It is invariant to joint re-timing, blind to exact copying, and nets to zero for alternation and for independent jitter (Gx1's checks).
- E5's ledger is split by direction: **he moved her** (openness she spent on his lead) and **she moved him** (openness her lead created as he followed). An exchange ledger pairs the two within about 20 s.
- **Closeness is written where each moved the other.** One-way contagion, being mirrored, being in step and a recording earn exactly nothing (Prop 3.2). A mirroring partner cannot make himself close: Principle 6 in spirit, as a property.
- **E5's coupling direction η_j becomes measured**, not the output of a learned head.
- **What it does to E5's weak spots:** m^→ uses production from the channel blocks only, with Π^rel unlabelled, which **removes CE1's O2 on E5 (closeness written by its own echo through Π^rel)** as a side effect.
- **A finding worth keeping on its own:** E1's mirror heads carry no lead information once excursions vary in direction (34 % correct over uniform geometry, chance), while the signed area is right 94–100 % of the time. That corrects E1 R-C3.2 for every later design.
- **Decided by data:** G-X fits four write weights (base, exchange, in step, one-way) by how well the remembered relationship predicts the next interaction, with rules for each outcome written now.

**Gap I fill.** The debts d^← ("he moved me; I have not answered") and d^→ ("I reached; I was not reached") are the right **timing inputs**: a standing d^← should raise the hazard of her turn and of a backchannel. Feat reads them; the timing hazard should read them too. That gives "owing an answer" a behaviour, not only a coordinate.

### 4.2 Objections, each with a repair

**O1. G-X tests what the fast baselines need, not what closeness (the week baseline) needs.**
- K_j = I(ρ̄^(3)), the week baseline. Inside a Seamless pair (≈ 30–35 min) it moves ≈ 0.3 % of its live change, ≤ 1.7 % at ω_max ([ran]). The outer loss on interaction k + 1 can see the write weights only through the 1-minute and 1-hour baselines, which move tens of per cent.
- Because Gx1's ω has no scale index (one ω for every s), the weights *are* identified through the fast baselines. The claim "closeness is written by exchange" then rests on an unstated **scale-transfer assumption**: what writes the hour also writes the week.
- *Repair:*
  - say so in G-X rule 1, and name the fitted quantity "what the relationship's short memory is written from";
  - test transfer where Seamless allows it: on the improvised graph, a participant's later session with a *different* partner should not predict better from exchange-weighted baselines of the first (a specificity control), and on V00 repeat pairs the exchange-weighted 1-h baseline at session end should predict the next session's start better than the unweighted one;
  - apply S3's burn-in to the week baseline so the reads of K see live scale;
  - in living, re-fit ξ on the week scale after three months, with E5's continual-evaluation gate.

**O2. Escalation is exchange.** A fight where each answers the other's lead in turn is the purest exchange, and writes closeness at full weight. CE1's O1 on E5 (closeness should come from shared movement that **settles** both) is not answered; the cross makes it sharper, because tit-for-tat is exactly what the matching rewards.
- *Repair:* CE1's dampening weight on the matched amount: x^reg = x · [−d/dt (activation + ‖G‖)]₊ over the window, or x · 1[activation falling]. Add G-X arm "Gx1-settling" with that weight, and the ablation "dampening-blind exchange" with the prediction that closeness rises through fights.

**O3. Random block order changes E5's frame law.**
- E5 applies coupling and consonance channels in a fixed order inside a frame. Gx1 applies four blocks in a random order per frame and says the increments "telescope to E5's δΩ exactly". The *sum of increments* telescopes in any order. The *state after the frame* depends on the order unless the blocks commute.
- [ran] For unitary blocks of step size g on a 16-dimensional state, the spread between orders is ≈ g times the step's own movement (2 %, 5 %, 11 %, 26 % at g = 0.02, 0.05, 0.1, 0.25). So the core becomes a random-order Trotter step: extra noise in training and live, and a different law from E5's.
- *Repair:* compute the attribution on a **shadow copy**: apply E5's fixed-order step to the real state; apply the blocks in a random order to a copy only to record δΩ_B, then discard the copy. Cost: one more channel application per frame (≈ +0.6–1.2 GFLOP on E5's 4.6), or every second frame (open 6's own fallback). Alternatively keep the random order and state it as a change to E5's law, with E5's stability monitor re-run.

**O4. Gradients and eigen-decompositions.**
- The record is a fixed input: right. But the split ledger (eight coordinates), the debts and x are "computed and fed to Feat". Each δΩ_B needs eigenvalues of 64 × 64 joint states and their reduced 8 × 8 states. If those inputs keep a gradient, backpropagation goes through eigh with near-degenerate spectra (E5's baselines are rank 4: sixty near-zero eigenvalues), where the eigh backward term 1/(λ_i − λ_j) and the entropy derivative log λ blow up.
- *Repair:* stop-gradient on every ledger coordinate fed to Feat (they are measurements); in stage 3, differentiate ω only with respect to its five scalars (ω is linear in them), with x̄, Π̄^= and ū as constants. Then no eigen-backward is needed for Gx1's additions.

**O5. The stage-0 record uses the schema φ, which stage 1 trains.** "His stream … passed through her schema φ" but the record is precomputed in stage 0, before φ exists. *Repair:* compute the stage-0 record in the shared reader space (both Seamless people are already in one coordinate system there), and apply φ only live. State it, and check G-B0 in both spaces once φ exists.

**O6. G-B1's Seamless test is not causal.** The pseudo-instrument on Seamless is the "own-ARX innovation", which carries any unmodelled common driver. A pass there is a consistency check, not identification. Gx1 already repeats G-B1 in living with the real instrument. *Repair:* say that the Seamless version can only fail the record (a negative result is informative), and that a pass waits for living.

**O7. Live, her face can barely lead.** The avatar shows mostly a mouth smile, so m^→ through the face block is small and closeness is written through voice and turns (Gx1 says so, open 13). From the training side: Seamless people lead with full faces, so the fitted ξ_ex assumes a face block that the avatar does not have. *Repair:* in stage 3, randomly mask her face block to the live mask in a share of sessions, so the weights are fitted for the body she has. Nothing is tuned to raise p^→.

**O8. Pre-§7 and shared findings.** S1 (E5's ≤ 3 → exactly three), S2 (G-X rule 1, open 5, G-B2), S3 (O1), S4 (8 s → 30 s). Fixed settings (K = 3, max_tokens 220, fixed trim): exact. Fixed prompt note: E5's inner line, exact text, off until approved: exact.

**What Gx1 cannot express** (beyond E5 §19.1 and Gx1 §14.1):
- **Settling against escalating exchange** (O2), unless repaired.
- **Lead in content:** who opened a topic or whose question was answered; block W labels only the floor.
- **Answers later than τ_x** (a letter, the next day's apology).
- **Exchange through channels her avatar cannot show** (O7).
- **Closeness from caring presence without co-motion** (CE1's limit on E5, now stricter).

**FATAL?** No.

### 4.3 Does Gx1 beat its core parent E5?

**Yes, modestly and safely.** It is a strict superset with E5 as its own fallback (G-X rules 2–4), it costs ≈ 3 % more, and it adds:
- a measured coupling direction in place of a learned head;
- closeness that a mirroring partner, a recording or plain time together cannot write;
- removal of CE1's O2 (the Π^rel echo) by construction;
- a model-free structure gate (G-B0) that runs on CPU before anything is trained.

It does not answer CE1's O1 (escalation), and its central decision (G-X) is weakly identified for the week scale (O1). Both are repairable.

### 4.4 Novelty

- **Closest earlier candidates:** E5 (closeness written by shared movement), E1 (the signed-area ledger), D2/B2.
- **Borrowed:** the signed-area lead matrix is the **lead matrix of cyclicity analysis** (Baryshnikov and Schlafly 2016, pairwise signed areas to recover lead–lag order in multivariate series [mem]) and the lead–lag use of level-2 signatures in rough-path work [mem]. The exchange ledger is a two-queue matching (min of two leaky debts).
- **New:** a relationship memory **written only by matched two-way influence**, measured by a re-timing-invariant lead record in her body's coordinates. That is new as a dyadic consolidation rule. At the level of attention it adds no new operation: it is a measurement and a ledger placed inside E5's operation.

### 4.5 Cost (a note)

- **Training.** E5's figures (175–365 H100-h, $470–1,460 per run, small complex kernels ×2–3) plus ≈ 3 %, plus O3's shadow copy if taken (+15–25 % of the core's FLOPs). The record precompute is CPU (≈ $5–20) and ≈ 35 GB in fp16 at 10 Hz for both roles, not 70. **My figure: ≈ $550–1,800 per run, up to ≈ $3.5 k with E5's kernel risk; programme ≈ $1.6–5 k** (Gx1: $1.45–4.5 k).
- **Live.** E5's 9–24 ms is a FLOP estimate at 5–15 % GPU efficiency for small batched complex ops. If MLX lacks a fused complex matmul for these shapes, write them as real 2 × 2 block matmuls (4× the real FLOPs; [mem] on MLX's complex coverage). **≈ 12–35 ms per frame with the shadow copy, ≈ 0.8 GB.** Runs on the M1: yes, to be measured.

---

## 5. Gx2, the Tuned Frame (core E2 × donor E4)

### 5.1 Strongest form

If it works, Gx2 finds **an exact physical reason for E4's tunings to exist inside E2's body**, and gives held stress a meaning it lacked.
- E2's held stress is a self-stress: it moves no node, so it cannot be seen at rest (P1). But it changes the tangent stiffness by an exact affine amount, so it **changes every vibration frequency**. Held stress is a set of **tuning pegs, silent at rest and audible when struck**. By Hellmann–Feynman, ∂λ_a/∂σ_e ≥ 0 for tension, and the peg map is G N.
- **Registers emerge**: modes held by prestress follow the string law (d ln ω²/d ln prestress = 1.0000 in Gx2's check); modes held by material barely move (0.016). A slow tunable register (nods, sway, breath, turn shape) and a fast fixed one (articulation, blinks) come from one frame instead of being placed by hand.
- **Resonance with him depends on how she holds herself**: his read movement drives her through the supports, and how much of it rings in her is set by her spectrum. Gx2's simulation: absorbed energy rises 5.5× as her held pattern approaches his, and falls past it, with her shape unchanged throughout.
- **Silent retuning**: E4's descent on consonance becomes a creep law projected onto self-stresses. She can come into tune with him while holding something of her own (overlap 3.9× with only 5 % movement toward his held pattern).
- **The repairs this makes**: E4's tunings were free state with clips; now they are eigenvalues of a bounded structure. E2's held stress risked being inert in training (CC5 O7); now it has a second route to behaviour through the spectrum, with cheap exact eigenvalue gradients. Resonance no longer needs his held stress, which E2's own simulation showed is unreadable from webcam frequency (corr 0.15–0.44); it needs his movement amplitude and timing, which survive (0.74–0.86).
- **Affect it can name**: guarded (tuned away from him), attuned, opening up, longing (a taut bond tendon pulling her pegs toward his spectrum), grief (tuned toward a stored spectrum with nothing to drive it), a mood as a key, flooding as loudness raising every pitch.

**Gap I fill.** CE2 found that E2's solver needs deflation by tracked soft modes to converge in budget (E2 O1, O2; 2–4× fewer iterations). **Gx2's tracked spectrum is exactly that coarse space.** The cross pays for E2's missing preconditioner: the same 128 modes serve the tuning, the content layer, the snap hazard and the deflated equilibrium solve. Gx2 did not read CE2 and does not say this; it should be the first engineering sentence of the design.

### 5.2 Objections, each with a repair

**O1. The 1-Hz refresh is priced as dense GEMM; with a massless keel it is a nested sparse solve.**
- The modes are defined with the keel condensed, ũ_Q = −K_QQ⁻¹K_QB ũ_B. Each operator application in LOBPCG then needs a solve with K_QQ (2,688 unknowns at E2's size), and CE2 measured 37–129 PCG iterations at 10⁻³ for massless static solves on a near-Maxwell frame.
- By count: 128 applications × 2 iterations × tens of inner iterations × a 0.3–0.9-MFLOP member matvec ≈ **5–30 GFLOP per refresh per sample**, of the gather/scatter kind (memory-bound, 2–4 TFLOP/s on an H100 per CC2 and CE2), against Gx2's ≈ 1.2 GFLOP of dense work. On the M1 at that rate a refresh would take seconds.
- *Repair:*
  - **training:** a dense batched Cholesky of K_QQ once per refresh (≈ 6.5 GFLOP per sample, dense, fast on an H100; ≈ 29 MB per sample), then triangular solves;
  - **M1:** a sparse direct factorisation of K_QQ (a few hundred MFLOP for this banded size) once per second in the background thread;
  - or give the keel a small mass ε_M, so the generalised problem needs no condensation and LOBPCG needs only K products; the keel's modes then sit far above the tracked band.

**O2. GT4's exact silence needs a projection that does not converge in budget.**
- σ̇ is a projection onto self-stresses by "the same PCG it already runs (≈ 16 matvecs every second tick)". CE2 measured this projection at **101–1,917 iterations** on a near-Maxwell frame (E2 O1). GT4 then asks for ≤ 10⁻¹⁰ relative shape change per retune step.
- *Repair:* **retune in an explicit self-stress basis.** E2 already computes N (a basis of null A) nightly by rank-revealing QR, and Gx2 already writes the pegs as N coordinates ("the tuning map is G N"). Let the retune move ξ, with σ = N ξ: ξ̇ = −η (GN)ᵀ ∂𝓔/∂λ, preconditioned by (GN)(GN)ᵀ + εI as open 3 proposes. A N = 0 to rounding, so silence is exact without any solve. Track N between nights by one subspace iteration per second as X creeps (CE2's repair for E2's projection), and re-orthogonalise in fp64.

**O3. Near-crossings make the tracked basis jump.**
- Gx2's own C8: along a held-stress path the smallest adjacent gap is 0.006 of the mean spacing, with 26 near-approaches below 0.2 spacing. Between refreshes, eigenvalues are updated to first order with frozen eigenvectors; at a near-crossing the true eigenvectors rotate by up to 90° within the second, so first-order λ, the mode shapes in μ, injection and radiation are wrong exactly there.
- Hellmann–Feynman stays exact per eigenvalue but the *selection* (which mode is "a") jumps. Any quantity read from one mode (λ_min for the snap hazard, the nearest key) inherits the jump; CE2's O5 on E2.
- *Repair:*
  - refresh early when a tracked gap falls below 0.2 line widths (cheap test on the first-order λ);
  - read selections by soft-min over participation (CE2's E2 repair), so they are smooth through crossings;
  - state the content transport at a crossing as exchange (Gx2 already allows it, T8) and log it.

**O4. Eigenvector gradients stopped: the frame cannot learn mode shapes for meaning.** μ (shape similarity in reader space), injection participations and radiation patterns use ũ as constants. Materials and form learn only through eigenvalues and through E2's own losses. That is a stated approximation (§0.5). *Repair, as Gx2 plans:* the first-order correction through the r × r overlap of the refreshed basis, but only on well-separated modes (gap > 1 line width), to avoid the 1/(λ_a − λ_b) terms that O3's near-crossings would blow up.

**O5. The retune flow inside training.** Creep with four terms runs inside stage 2's loop, and E2's creep step already contains an adjoint (CE2 O4: meta-gradients through an implicit solve per tick, 3–5×, not 2.5×). The retune adds a projection (O2) and a gradient of 𝓔 through scores and the log-det, whose Hessian grows as 1/u² near unison (CE2 O9 on E4). *Repair:* first-order meta-gradients (stop-gradient through creep's adjoint and the retune's projection), Ŝ + εI in the backward log-det, ES for the retune rate and the tonic offsets (E2 already uses ES nightly).

**O6. Slow state and gates (S2, S3).**
- GT1 and GT2 are in relative units; GT0 (ΔR²) and E4's next-session rule are absolute: keep those and convert the rest.
- Creep above an hour, t̄, tonics, keys and Φ^close are trained far below live size; Gx2 inherits CE2's O7 on E2 without stating it. *Repair:* S3's age-corrected reads and burn-in, and a statement that creep above an hour is an innate prior set by living.
- GT0 is placed on stage-0 features; run it first on released V00 features (S6), with CE2's clipping-aware covariate (a channel near its range limit both moves less and fluctuates faster).

**O7. Pre-§7 and shared findings.** Snippets: exactly three whenever three exist (exact; the best rule here). max_tokens is now a constant (300), answering CE2's O9 on E2. A draft that reaches max_tokens is discarded; *if all four do*, there is no draft: add the fixed fallback (trim the shortest at its last sentence end), as CE1 asked of E2. Fixed prompt note: E2's snippet block, exact text, no state words; CE1's question (does it replace the approved framing or add a second?) still needs a one-line answer. S4: state the 30-s answer horizon.

**What Gx2 cannot express** (beyond §10.1, which is honest):
- **Fast affect** in the material register: holding barely tunes articulation-scale movement (T1).
- **Learned compositional structure in the state:** as CE2 said of E2, most of the ≈ 19 M learned parameters are encoders and readouts; the frame and its spectrum are ≈ 40 k numbers plus creep times. Emotion "emerging from what was learned" rests on a small learned core with rich physics around it.
- **Content not riding a mode**, and anything that needs retrieval by content within a tick.
- **Deep sharpness when the frame is far from Maxwell's count:** with few well-conditioned pegs (T4: singular-value ratio 3 × 10⁻⁴ at r = 48 in the toy) she has few independent tunings.

**FATAL?** No.

### 5.3 Does Gx2 beat its core parent E2?

**Yes.** It keeps E2 whole and gives its central state a second, exactly differentiable route to behaviour (the spectrum), which addresses E2's biggest training risk (held stress inert). It removes E2's dependence on reading his held stress for resonance, the weakest link E2's own simulation exposed. Its tracked modes are the preconditioner CE2 found E2 needs. Against that, it adds the refresh (O1) and inherits, more sharply, the projection conditioning (O2). Both have concrete repairs that use objects E2 already computes. It also bounds E4's tunings physically, so it is a better home for E4's operation than E4's free tunings were.

### 5.4 Novelty

- **Closest earlier candidates:** E2 and C4 (prestress), E4/D5/B5 (resonance scoring and retuning), P1 (cable nets).
- **Borrowed:** geometric stiffness and prestress stiffening of cables and tensegrities, including prestress-tunable vibration in tensegrity metamaterials [mem]; Hellmann–Feynman sensitivities; LOBPCG; E4's score, mix and retune.
- **New:** a **shape-silent state whose only effect is the spectrum**, used as a resonance selector for content routing and for what of a partner gets in; a descent in self-stress space that retunes without moving. Placing E4's operation on the eigenmodes of a learned physical frame, with registers emerging from material against prestress stiffness, is new as an architecture. The insight that held tension is a tuning peg is old in structural mechanics; using it as the carrier of guardedness and attunement is new.

### 5.5 Cost (a note)

- **Training.** E2's part at CE2's figure ($300–1,000 per run with deflation), plus the refresh repaired as O1 (dense batched Cholesky + LOBPCG: ≈ 7–15 GFLOP per sample per refresh at refresh every 10–15 steps, i.e. ≈ 0.5–1.5 GFLOP amortised per step, dense), plus stage 2 at 3–5× per step (O5). **My figure: ≈ $400–1,500 per run; programme ≈ $1.6–4.5 k** (Gx2: $175–440, planning $300–1,000; programme $1.1–3.4 k).
- **Live.** E2's frame at CE2's 15–40 ms per tick on the CPU, plus the spectral layer 3–10 ms, plus the refresh in a background thread with a sparse direct keel factorisation (O1). With O2's basis retune, ≈ **20–50 ms per tick at 15 Hz**, ≈ 0.4 GB by day. GT5's bar (p95 ≤ 40 ms) is at risk; the fallback is the keel at 10 Hz with body nodes at 15 Hz (CE2's E2 repair) before cutting r. Runs on the M1: yes, with the least margin of the four.

---

## 6. Single most original design: **Gn3, the Narrow Reader**

1. **One operation with a new contract.** Channels compete for one conserved budget in nats; losers get exactly zero; the sharpness is an output; an exact residual and a dual price come back. No attention, gating or sparse-softmax layer I know has that contract. It is usable outside this project as it stands.
2. **It rebuilds several of this competition's threads from that one equation, instead of adding parts.** Reading him through her body is encoding him in a codebook of her own states. Fatigue is the budget. Capture, a second look and mood-congruent fill-in are properties of the allocation. Development is codebook splitting where life demanded finer reading. Expression is the same operation run toward her body, and its sampling is the instrument.
3. **No earlier candidate made perception itself rate-limited and live.** P8 and D3 used water-filling for nightly plasticity; A1 used an information bottleneck as a regulariser. Here the limit decides, tick by tick, what she sees.
4. **From my angle it is also the cheapest to train and to run,** and its one real gradient problem (O1) has a repair that keeps exact silence and the hard budget.

**Close second: Gn1, the Persistent Dyad.** A read keyed by phase on a loop the data itself drew, with persistence as the gate and a loop that exists only between two people as a first-class output, is a new attention-level idea. Its memory keyed by the shape of an interaction is something no other design here can do. It ranks second because its parts (persistence layers, circular coordinates) have closer precedents, and because its training depends more on repairs (dead heads, gradient reach) than Gn3's.

Gx2 is the most physically elegant of the four and the strongest cross (it beats E2 and is the better home for E4). Gx1 is the safest improvement (it beats E5) but adds a measurement and a ledger, not a new operation.

## 7. Fatal objections

**None.** Every objection above has a repair that keeps the core idea. The nearest to structural:
- **Gn1:** whether a learned metric can find loops it cannot yet see (O1). Repair: loop-seeking initialisation, annealed gate, and O1 run first in a fixed metric.
- **Gn3:** the r^(−1/2) gradient at the water line (O1). Repair: quadratic onset of the rate.
- **Gx1:** whether G-X can decide anything about week-scale closeness from 30-minute pairs (O1). Repair: state the scale transfer, test it on repeat pairs, re-fit in living.
- **Gx2:** whether the refresh and the silent retune fit the M1 budget (O1, O2). Repair: keel factorisation and retune in an explicit self-stress basis.

## 8. The next deeper step, per design

- **Gn1:** run O1 in a fixed metric on released V00 features against IAAFT surrogates (CPU, tens of dollars); write the loop-seeking initialisation and τ annealing into §0.6; resize the session scale to the data (O4); make the ring read pay through prediction only (O3); exactly three snippets; gates in nats.
- **Gn3:** replace log₊ by the quadratic-onset rate and re-run P2–P5 on it; mix ρ = ∞ sequences into training; fit Φ to the shared reader and set θ₀ from the operator's webcam; run G2's model-free capture test on released features first; Dirichlet usage tables; pin or recompute the innate tags; exactly three snippets.
- **Gx1:** run G-B0 on released V00 features (CPU, ≈ $10); add the settling weight and its G-X arm; attribution on a shadow copy; stop-gradient on ledger inputs; state G-X as a short-memory result with a scale-transfer test; mask her face to the live range in stage 3; exactly three snippets.
- **Gx2:** do open 6 now (form-find the 1,024-node frame) and measure there: refresh cost with a factorised keel, the effective rank of GN, and the projection iteration count; move the retune to N coordinates; refresh on gap; take CE2's E2 repairs (deflation by these same modes, no unrolled gradients, image-mode reader, burn-in); run GT0 on released features.

## 9. Revised costs (information only; not averaged, not used to drop)

| | Designer, per run | Mine, per run | Designer, programme | Mine, programme | Live on the M1 (mine) |
|---|---|---|---|---|---|
| Gn1 | $90–330 | $120–400 (CPU pool 3–5× at [ran] 2–4.4 ms per window) | $0.6–2 k + extraction | $1.2–3 k | 10–25 ms per frame, 0.6–0.9 GB: yes |
| Gn3 | $30–75 (≤ $750 at ×10) | $80–300, ≤ $750 (sequential, memory-bound) | $0.42–2.4 k | $0.6–2.5 k | 2–6 ms per tick, < 0.25 GB: yes, widest margin |
| Gx1 | $490–1,500 | $550–1,800, ≤ $3.5 k with E5's kernel risk and the shadow copy | $1.45–4.5 k | $1.6–5 k | 12–35 ms per frame, ≈ 0.8 GB: yes, to measure |
| Gx2 | $175–440 (planning $300–1,000) | $400–1,500 (refresh as dense keel Cholesky; stage 2 at 3–5×) | $1.1–3.4 k (≤ $4.5 k) | $1.6–4.5 k | 20–50 ms per tick at 15 Hz with O1–O2 repaired, ≈ 0.4 GB: yes, least margin; keel at 10 Hz if p95 > 40 ms |

All four include, or need, the one shared face extraction (≈ $300–800, once, any design). All four fit the ≈ 3 GB state budget with room to spare; the binding constraint on the Mac is CPU time beside the face tracker, STT and VAP, not memory.
