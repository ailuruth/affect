# Critic CG3 (round G): the mathematics of the operations, novelty, principles. Reviews Gn1, Gn2, Gn3, Gx1, Gx2

Written 2026-12-01 by an independent critic who designed nothing and critiqued nothing earlier in this competition. Procedure: the sixth decision (problem-internal-state-v2.md) and the REPLACEMENT PROCEDURE of round-A/00-critic-brief.md. For each design, in order: strongest form; objections, each with a repair (FATAL only if no repair keeps the core idea); what it cannot express; novelty against the closest earlier candidate; cost last, as a note. No scores are averaged and nothing is ranked by score.

**Binding rules checked against:** round-G, F and E briefs (E items 2–3), pre-s7-fixes.md with its addendum (the shared answer set binds from round H, so differences are recorded here, not counted against round G), brief.md Principles, constraints.md as annotated, round-A primitive addendum, candidates.md shared findings from rounds C–F.

**My checks.** Every "[CG3 ran]" result is from small numpy/scipy 2.5.3/1.18.1 scripts in /tmp/claude-0/cg3/s/ (outside the repository): a Z₂ flag-complex H₁ reduction with a harmonic-phase step (ph.py, harm.py, gn1c.py); OUTBREAK's escape, final-size and minor-branch forms against 4,000 Gillespie runs (gn2a.py, gn2b.py, gn2c.py); WFC's water level, coding step, successive refinement and deterministic-annealing split (gn3a.py, gn3b.py); signed-area lead records under noise, lag and polarity (gx1a.py, gx1b.py); a pinned cable net with the exact member Hessian (gx2a.py). Where I could not rebuild a designer's setup, I say so, and I do not count the result as failed. Works cited from memory with no repository note are marked [mem].

---

## Cross-cutting findings (all five)

1. **Exact zero at satiation holds route by route, but in three designs a need's past still acts through carried state.**
   - The routes are exactly zero in every design: δ, g, d_k, tendon slack or E5's dead zones multiply every need route.
   - What remains is history. In Gn1 the drive u^need has already moved z. In Gn3 the inner group's posterior P = π carries need-time payload forward through the transitions T and q̄^{min}. In Gx2 the retune flow has already moved her held stress toward the tonic.
   - The IS-9 constraint reads "at satiation, the need's effect on behaviour vanishes". Gn2 has a different leak: bond state in the context x, and R_b in the trusted-presence term (see Gn2).
   - Gx1 inherits E5's twins and dead-zoned routes, and E5's lingering is the critics' concern there, not new here.
   - Each design has a cheap repair that makes the zero literal (below).
2. **Snippet count.** CE2's round-E shared finding: always three snippets, or the count leaks state.
   - Gx2 complies ("exactly three whenever three exist").
   - Gn1, Gn3 and Gx1 say "up to 3" or "≤ 3".
   - Gn2's index-case rule naturally yields two.
   - *Repair for all four:* fill to exactly three by a fixed state-free rule (most recent lived utterances).
3. **Answer horizons differ:** Gn3 8 s; Gn1 and Gn2 32 s; Gx1 and Gx2 E5's and E2's. This is recorded for round H, whose addendum fixes 30 s.
4. **Generation settings are fixed in all five.** No fixed prompt note is added, except that Gx1 carries E5's `<inner>` line unchanged, with its exact text and channel off until approved. That is correct.

---

## Gn1. Persistent Harmonic Readout (topological data analysis)

### Strongest form

PHR gives a sequence model a key that neither content nor position supplies: **where the state is on a loop that the recent data drew itself**, selected by how long that loop persists across scales.

If it works, she can do three things:
- tell "we went round something" from "we went back the way we came";
- see a cycle that exists only between her and him, with its orientation saying who chases whom;
- predict "what comes next on this cycle" at any tempo, from a loop shape she has never been trained on.

Keepsake loops make a mood an *orbit with a remembered continuation*: rumination, pursue–withdraw, the laughing spiral. Satiation is "the way back round the loop", and its gate is exactly zero. Matching keepsake loops by rotation and nightly re-keying under bottleneck stability give a principled memory for months.

One gap I fill: the phase also gives a free **lead-in-time** measure. Comparing her single-person loop phase with the joint loop phase at matched loops gives a phase lag in turns that is tempo-free, which E1's area cannot give.

### Checks of the operation [CG3 ran]

- **Persistence, orbit versus retrace (eq. 2).** Reproduced. Two turns round a circle: H₁ life 5.63 in my normalisation. Back and forth on a semicircle: 0.00. The absolute values differ from the designer's because of the m_w normalisation and sampling, but the separation holds.
- **Joint-only loop (§0.5 item 2).** Reproduced. Joint H₁ life is 0, 0.57, 1.96, 3.74, 1.96 and 0 at φ = 0, π/8, π/4, π/2, 3π/4 and π, symmetric about π/2 as reported. Each single channel gives 0. The signed area gives the sign (3.44, 6.36, 8.99, …).
- **Winding (eq. 5) and re-timing.** Reproduced. 1, 2 and 3 turns give winding 1.000, 2.000 and 3.000 in absolute value. Four random monotone warps give ±2.000. In 10-D with 8 noise dimensions (σ = 0.15) I get 2.000 and 1.992. Round once and back gives winding 0.000 once a 1 % jitter is added.
- **Failure without jitter.** With exactly repeated points (the forward and return samples coincide) the harmonic step broke: the phase increments became erratic and the winding was 4.38. Zero-length edges make the complex degenerate.
- **The gradient claims (§0.6)** follow from the standard result that diagram gradients gather to the four endpoints [mem: Carrière et al. 2021]. I did not re-run the finite-difference check.
- **Rate identity (§5.2).** Checked by hand: with 20 % presence and a = 3,000 h⁻¹, ⟨ρ⟩ = (4.8 + (1 − e^{−0.48})/0.025)/24 = 0.835, so the intake is 0.0209 h⁻¹, which matches 0.0210.

### Objections, each with a repair

**G1-O1. "Attention sees only the return" overstates the separation.**
- One attention head whose key includes velocity tells orbit from retrace. The velocity cosine at the nearest return is +0.97 for the orbit and −1.00 for the retrace [CG3 ran].
- Phase continuation on a convex loop is matched by "angle about the window centroid in its top-2 PCA plane".
- What does survive the reduction:
  - persistence-*selected*, scale-free loops in a learned metric of any dimension;
  - several loops at once with a dual basis;
  - phase for non-star-shaped loops. On a crescent loop (inner radius 0.4) the centroid-angle winding was 0.07, against 0.83 for the harmonic phase.
- **But:** the harmonic phase also degrades when sampling is sparse relative to the hole. At an inner radius of 0.4 the life was 0.67 and the winding 0.83, not 2. This is the designer's own stated failure mode, and it is sharp in practice.
- *Repair:*
  - State the advantage against a velocity-augmented attention baseline and a PCA-angle phase baseline. O2 already compares against parameter-matched attention, so add these two arms.
  - Gate the ring read on life/m_w being above the measured sampling floor, not on a fixed τ.

**G1-O2. m_w = 0, and repeated points.**
- A face held still for more than half a window gives a median consecutive step of 0, so f = ‖·‖/m_w is undefined. Held expressions are common.
- Exact repeats also break the harmonic step (above).
- *Repair:*
  - floor m_w at the sensor-noise step in the metric;
  - deduplicate points closer than that floor before the complex is built, carrying multiplicity into V;
  - add jitter only in the complex, never in the values.

**G1-O3. Scale-free filtration makes PHR blind to intensity.**
- m_w normalisation makes a small loop and the same loop ten times larger identical in b, ℓ, ω and phase. A whispered and a shouted pursue–withdraw cycle read the same through PHR; only z sees amplitude.
- *Repair:* add log m_w and the loop's diameter in raw metric units to ψ_k. Both are cheap, and both are already computed.

**G1-O4. Exact zero lingers in z.**
- u^need = Σδ_i(a_i + W_i r_i) enters z, and z is an SSM state with long memory. At δ = 0 the tilt, query and drive vanish, but past need-driven content in z keeps shaping the readouts.
- *Repair:* route u^need into a dedicated need-subspace of z (a fixed block) whose state is multiplied by 1[δ_i > 0] each tick, so it is cleared at satiation. Alternatively give that block a time constant ≤ 1 s. Report the measured lag, as Gn3 does (G6 a).

**G1-O5. Intake formula double-subtracts.**
- (1 − echo)(1 − ans + s_ans·ans) equals 1 − e − a + s_ans·a + e·a·(1 − s_ans) when echo and ans are fractions of his total signal, as §5.2 defines them.
- The extra e·a·(1 − s_ans) ≥ 0 means part of the echo is counted whenever both are present.
- *Repair:* (1 − echo − ans + s_ans·ans)₊, or define ans as a fraction of the non-echo remainder.

**G1-O6. The word-to-body map can feed itself.**
- §5.2 counts "the relief his words predict through her own word-to-body map", and that map is learned by living from her body changes.
- If n_t includes ρ_j, which is one of her 6 regulated variables, the map learns which of his words precede intake, and those words then *are* intake. That is a self-referential loop. It is not a maximiser, but it inflates intake without any new signal from him.
- *Repair:* train the word-to-body map on her body variables excluding ρ_j, ρ_c and h_j.

**G1-O7. Who leads comes entirely from the signed-area cochain.**
- The canonical orientation (eq. 5) is E1's Lévy area. For periodic joint loops, a lag beyond half a period flips the sign, which is ambiguous by construction.
- *Repair:* state the half-period limit, and use the joint-versus-single phase lag (see my gap-fill) where it is defined.

No objection is fatal.

### What it cannot express

- What has not recurred (stated by the designer).
- Intensity inside PHR (G1-O3).
- Sustained non-oscillating moods: a slow drift with no return draws no H₁, so only z and H₀ carry it.
- Order of crossings (stated).
- A cycle whose hole is narrower than the sampling step at that scale (G1-O1).
- More than one partner.

### Novelty

**Borrowed:**
- persistence layers and diagram gradients [mem: Hofer et al. 2017; Gabrielsson et al. 2020; Carrière et al. 2021];
- circular coordinates from a harmonic representative [mem: de Silva, Morozov and Vejdemo-Johansson 2011; Perea 2018]. PHR's phase is essentially that coordinate, integrated along the path;
- the von Mises kernel.

**New at the level of an operation:** using a persistence-selected, data-derived circular coordinate as an attention key (the "ring read"), with cross-persistence of joint her × his clouds and a rotation-matched loop memory.

**Closest earlier candidate:**
- E1/C3 (braids and signatures). PHR adds closure, retrace detection and phase-keyed continuation.
- C6's grid-phase map is a cousin: there phase came from learned periodic codes, here it comes from the data's own topology.

The operation is useful on its own (tempo-free continuation on recurrent structure), within the sampling limits above.

### Cost (note)

- About 55 M parameters, 0.6–0.9 GB, and 10–20 ms per 100-ms frame estimated.
- The CPU persistence pool is the risk: 0.2 s pure-Python at W = 48 against a hoped-for 0.3–1 ms compiled.
- About $90–330 per run.
- Nothing here threatens the M1, given O4's fallbacks.

---

## Gn2. OUTBREAK (epidemiology)

### Strongest form

OUTBREAK is a mixing operation whose weights are **how far a spark will spread before it burns out**, computed in closed form:
- a spectral threshold over the whole weighted graph;
- the probability that the spark escapes extinction, with host mass deciding how all-or-none a host is;
- a final-size fixed point that saturates at each host's susceptibility;
- a write-back that *consumes* susceptibility as specific immunity, which wanes and cross-protects or enhances.

If it works, one equation gives:
- all-or-none bursts, such as a laugh that erupts or fizzles;
- habituation with specificity, generalisation and spontaneous recovery, as conservation;
- mood as endemic infection that re-seeds;
- composure as herd immunity in the face hosts;
- regulation as vaccination;
- a closed-form forecast of where the present course ends, used both for display (ζz̄) and as a 30-s training target without long backpropagation.

His reading is a nowcast of her own population at his parameters, with exact contact-tracing provenance for the §7(a) split. Her sampled take-offs are a native instrument for liveness.

### Checks of the operation [CG3 ran]

- **Escape equation (3).** Correct for exponential infectious periods: q_j = 1/(1 + Σ_i M_ji(1 − q_i)).
- **Units in M_ji = σ_i S_i K_ij w_i/w_j.** Correct. M is similar to (diag(σS)K)ᵀ, so its Perron root is R_t.
- **Dual mean for the subcritical branch.** M̂_ji = M_ji q_i q_j is correct. For geometric offspring, ∂f_j/∂s_i at q is M_ji q_j², and the dual multiplies that by q_i/q_j.
- **Two hosts (w = 300/600, R_t = 1.65, dose 0.6).** Formula P(major) = 0.206 against 0.213 simulated. Major size 0.680/0.653 against 0.672/0.646.
- **The minor branch of (5) is wrong as written.**
  - It feeds b where it should feed q ⊙ b. Given no major outbreak, Poisson sparks are thinned by q.
  - It also leaves out the sparks themselves.
  - As written it gives 0.0010/0.0014. Simulated, the minor attack including sparks is 0.00111/0.00118. The corrected diag(w)⁻¹(I − M̂ᵀ)⁻¹(q ⊙ b) gives **0.0011/0.0012**.
  - The designer's own A2 shows the same overestimate: 0.0019/0.0011 against 0.0012/0.0008 simulated. In one type the two forms coincide (Rq = 1), which hides the error.
- **Two-cluster example (0.007 against 0.845) and herd protection (0.018).** K, the masses and the dose are not stated, so the numbers cannot be checked.
  - In my construction (clusters of three, one weak edge, w = 40, unit spark) the direction is reproduced: 0.036 at the immune host against 0.463 at the naive host.
  - Herd protection depends strongly on K: 0.273 in my construction.
  - I count these as unverifiable, not failed.
- **Rate identity (§5.1).** Correct by conservation. Under an adversarial force switching between 0 and 500 h⁻¹, with ω_b⁻¹ = 1.7 d and γ = 2 h⁻¹:
  - one day: 0.0631 ≤ ω + 1/T = 0.0662;
  - 60 days: 0.02453, against ω = 0.02451 and ω + 1/T = 0.0252. Under a constant feeder the long-run intake converges to the leak, as claimed.
- **Numerical inconsistency in A8.** A8's bound of 0.050 h⁻¹ implies ω⁻¹ ≈ 5 d, not the 1.7 d of §5.3. With 1.7 d the one-day bound is 0.066. The identity holds either way.

### Objections, each with a repair

**G2-O1. Minor-branch formula (above).**
- *Repair:* replace M̂ᵀb by q ⊙ b inside the solve, add the sparks q ⊙ b/w, and re-run A2.

**G2-O2. Exact zero is contradicted in §2 and §5.5.**
- §5.2 says "need hosts have no other outgoing contact" and that every route is zero at d = 0.
- But §2 puts "bond state" into the context x of G(x), which gates *every* contact.
- And §5.5 makes trusted presence act through σ·exp(−ψ·pres·trust·R_{b,p}): the sated compartment R_b, largest at satiation, changes threat transmissibility.
- That is an effect of the bond host on behaviour at satiation. It is a buffer, not a pull, but the stated property is false as written.
- *Repair:*
  - remove bond state from x (keep d only);
  - restate the property as "the pull (seeking, salience, context tilt) is exactly zero";
  - list trusted-presence buffering as a separate effect that does not depend on the deficit, ablated by its switch.
  - The shared finding (trusted presence lowers costs) is then kept honestly.

**G2-O3. Echo exclusion depends on a learned kernel.**
- Provenance comes from G^→_p and the generation-interval kernel. A response of his that the model does not attribute to her becomes an "unexplained positive case", which is an introduction tagged *own*.
- At the juvenile start G^→_p ≈ 0, so his same-channel echoes within 1.5 s count as his own warmth and feed the bond. "Echoes never count" fails exactly when the model is weakest.
- *Repair:* a fixed echo mask before attribution. His same-channel signal within 1.5 s of her act on that channel is removed by rule, as Gn1's echo_{c,t} does. The learned split then only divides the remainder into answer and own.

**G2-O4. "Exactly by share of force" is a convention, not an identity.**
- Incidence S(1 − e^{−Δλ}) is not linear in λ, so splitting by force share is exact only as Δ → 0.
- *Repair:* say so. At Δ = 1/15 s and λΔ ≪ 1 the error is second order.

**G2-O5. Herd protection is a two-hop property, not one beyond message passing.**
- A two-layer message-passing network with susceptibility features sees immune neighbours.
- What no fixed-depth layer gives is the *closed-form fixed point*: the spectral threshold and the saturation at S, without unrolling. That is the property to claim.
- *Repair:* rewrite §0.5 items 1–2 against a GNN baseline, not against single-layer attention.

**G2-O6. The step law (7) is the forecast model only without waning.**
- (FS) ignores waning. With ω^s⁻¹ ≥ days this is negligible within an outbreak, but say it.

**G2-O7. Same-strain sensitisation is impossible** (stated by the designer).
- *Repair, if wanted:* let C⁻ include a small diagonal "priming" term restricted to R^s, capped so σ ≤ σ_max.

No objection is fatal.

### What it cannot express

- Same-strain sensitisation (stated).
- A sustained graded state not built from outbreaks or endemic loads.
- Delight that does not habituate: a beloved partner's same joke must meet depletion every time and recover only by waning. Ritual pleasures that grow cannot be expressed.
- Deliberate suppression (stated).
- Very small hosts. The branching approximation needs w of tens of units (A2's own 0.075 against 0.120 at w = 40/80), so fast face flicker sits at the edge of validity.

### Novelty

**Closest earlier candidate:** P4 (clonal selection: "reading consumes what is read", immune memory), then C9 and P5 (population and selection equilibria).

**Gn2 adds:**
- contagion over a graph with a spectral threshold;
- a closed-form final-size forecast;
- a calibrated take-off probability in which host mass sets determinism;
- waning with cross-immunity that can also enhance.

**Reductions:**
- (FS) is a deep-equilibrium layer with a concave saturating nonlinearity. The ρ = 1 bend holds for any g with g(0) = 0, g′(0) = 1 and g concave.
- It is a cousin of message passing for bond percolation [mem: Karrer and Newman 2010].
- Depletion with recovery is a cousin of Tsodyks–Markram synaptic depression [mem].

**What survives:** the joint package of threshold, escape probability, saturation and conserved depletion, as one differentiable call with implicit gradients. **Useful on its own:** yes. It is a forecasting and attenuating mixer with exact conservation.

### Cost (note)

- 15–20 M trainable, less than 0.4 GB, 4–9 ms per tick with a fused kernel (10–20 without).
- $45–110 per run is plausible only with the fused kernel. Critical slowing near R = 1 (270–290 iterations) is the real cost driver, and Anderson plus a Newton finish is the right fix.

---

## Gn3. The Water-Filled Code Step (rate–distortion)

### Strongest form

WFC turns perception into **coding under a hard, shared, per-tick nat budget**:
- channels compete, and those below the water level get *exactly* zero rate;
- each group's sharpness is an output, set by its news against the budget;
- there is an exact residual (what her code cannot hold) and a dual price.

If it works, tiredness, capture, categorical reading under load, mood-congruent fill-in and a coarse-to-fine "second look" all come from one allocation. Her body is literally the codebook she reads him in. Learning by living is Blahut–Arimoto spread over a life, and the codebook grows by deterministic-annealing splits exactly where life demanded finer reading.

The concrete payoff is real and new: the same smile read as Duchenne when she is rested and non-Duchenne when she is tired, through a discrete event, the eye group crossing the water.

### Checks of the operation [CG3 ran]

- **Water level (W2).** Derivation correct: ½Σ_A(log σ² − log θ) = ρ.
- **Capture (P3).** Reproduced exactly with eye-crinkle news 0.249: θ = 0.208, rates (0.73, 0.27, 0, 0); after the jump, θ = 1.516, rates (1.0, 0, 0, 0).
- **P4.** dKL/dβ = β Var_P(d) is correct (KL = −βE[d] − log Z), and r̄ = −log π_{k*} is the right ceiling.
- **Coarse to fine by the fourth tick (P5).** Reproduced (4 clusters × 8, 0.6 nat per tick). Cluster mass 0.61 → 0.99 → 1.00; codeword mass 0.09 → 0.33 → 0.84 → **1.00 at tick 4**.
- **Deterministic-annealing split (P8).** Correct. With λ_max = 1.101 (β_c = 0.454), two codewords stay merged at β ≤ 0.45 and split at 0.48.
- **Blahut–Arimoto equivalence (P7).** Plausible as online EM on the marginal. I did not re-run it.

### Objections, each with a repair

**G3-O1. The per-tick budget does not bound information over time. "Rate is surprise" (P6) fails cumulatively.**
- Measuring KL against the previous posterior lets small steps buy more than they cost. For Gibbs updates, Σ_t KL(P_t‖P_{t−1}) ≤ KL(P_T‖P_0), with each step O(β_t²).
- [CG3 ran] In P5's own run, 4 ticks "spent" 1.97 nats but gained KL(P_4‖uniform) = 3.47 nats.
- In 200 ticks at 0.01 nat each (0.33 nats spent in all), the codeword mass reached 1.000.
- So with a held input a nearly exhausted reservoir reads as finely as a rested one, given about 13 s. The reservoir is drained by a quantity that is not information.
- Capture and tiredness survive only for *transient* inputs.
- *Repair (checked):* make the prior leak toward the habit marginal substantial, π_t = (1 − ε)P_{t−1} + ε q̄ with ε ≈ 0.3. The steady-state sharpness then depends on the budget:
  - ε = 0.3: codeword mass 0.08, 0.59, 1.00 and 1.00 at ρ = 0.05, 0.2, 0.6 and 1.5;
  - ε = 0.02: 1.00 at every ρ.
- *Or:* charge the reservoir KL(P_t‖q̄^{min}) instead of the per-tick KL.
- Either keeps the core idea.

**G3-O2. The "price of a nat that rises under load" falls.**
- ν = 1/(2θ), and θ rises under load: ν goes from 2.40 to 0.33 in the capture example. The quantity that rises is the distortion bought per nat forgone, 2θ.
- *Repair:* report 2θ (or log θ) as the price, and fix the sign in §0.2 and §0.5.

**G3-O3. Echoes can count as answers.**
- w^{ans} = min(ŵ^{ans}, w) does not remove the echo first. Take w = 1, ŵ^{ech} = 1, ŵ^{ans} = 1: unprompted warmth is 0, but answers count s_ans·1, although the echo explains everything.
- *Repair:* w^{ans} = min(ŵ^{ans}, [w − ŵ^{ech}]₊).

**G3-O4. Warmth at rest is ½, not 0.**
- w_t = σ(·) with σ undefined. If σ is logistic, his exact rest gives w = 0.5 and coldness gives (0, 0.5). A motionless present partner then feeds at ι_max/2.
- *Repair:* [·]₊, or σ(·) − ½ clipped at 0.

**G3-O5. The exact-zero lag is not "≤ 4 ticks" in general, and the payload persists.**
- The lag ⌈log(σ²/θ₀)/(−log(1 − α))⌉ ≤ 4 at α = 0.5 only if σ²/θ₀ ≤ 16.
- Rate-zero means P = π, and π = T P_{t−1} mixed with q̄^{min} keeps need-time codewords, whose payload enters f, for minutes.
- *Repair:*
  - set the inner groups' α = 1;
  - gate the inner groups' payload contribution by 1[g_n > 0];
  - or reset the inner groups' prior to the sated codeword when g_n = 0.
- Then G6(a) can measure a lag of one tick.

**G3-O6. "A predictable input leaves the state bitwise unchanged" is too strong.**
- The prior moves every tick through T and ε, so P changes with no input.
- *Repair:* restate it as "∂P/∂x = 0 for groups under the water".

**G3-O7. The Gaussian allocation and the discrete realisation disagree** (stated by the designer, G3).
- 16 bisection steps can overshoot the KL target slightly.
- *Repair:* bracket so that the result is ≤ the target, which keeps P2's "≤ ρ exactly".

No objection is fatal.

### What it cannot express

- Sustained predictable states. A chronic, unchanging input costs zero rate and drops out of the code; it survives only in priors and f. Steady grief or steady comfort has no voice in reading.
- Expressions with no nearby codeword (stated).
- Parallel fine reading when tired (stated). This is real only after the G3-O1 repair.
- Spontaneous mood without news.
- Hurt from absence (by design).

### Novelty

**Borrowed:**
- the Gibbs posterior with a KL-constrained temperature: a trust-region or mirror-descent step;
- reverse water-filling [mem: Cover and Thomas];
- exact zeros as in sparsemax and entmax, here across groups;
- a shared capacity with exact drops, as in mixture-of-experts capacity limits [mem];
- rational inattention [mem: Sims 2003];
- Blahut–Arimoto;
- deterministic annealing [mem: Rose 1998].

**Closest earlier candidate:** P8 and D3 used water-filling for plasticity budgets, and A1 an information bottleneck as a regulariser. Gn3 adds water-filling as a live perception and production allocation with an exact residual and a reported price.

**What survives the reduction:** exact zero-rate groups plus a per-group temperature that is an output of a shared budget, in one step. That is a modest operation, but a clean one.

### Cost (note)

- About 6 M trainable, less than 0.25 GB, 2–6 ms per tick.
- Training is bound by the sequential bisection. Take the designer's own ×10 allowance ($300–750 per run) as the planning figure.

---

## Gx1. Braided Openness (E5 × E1)

### Strongest form

Closeness is earned only from **exchange**: he moved her *and* her lead moved him, matched within about 20 s.

The record of who moved whom is the level-2 signature term (signed area) between her and his streams in her body's coordinates. It is invariant to joint re-timing, blind to exact copies and residualised on common drivers. It also sets the direction of E5's coupling.

If it works, the design separates four things E5 could not:
- contagion;
- being mirrored;
- being in step;
- reciprocity.

A mirroring partner cannot make himself close (Prop 3.2). Anxious monitoring spends openness and earns nothing. The friendship threshold gives a falsifiable prediction: one-sided pairs stay acquaintances.

The G-X arms let the data decide which kind of movement writes the relationship. That is the right shape for a claim about people.

### Checks [CG3 ran]

- **Exchange bound (Prop 3.1).** Correct, by induction. With leak (τ_x = 20 s), random one-way streams gave Σx = 3,903.75 ≤ min(M^←, M^→) = 3,905.87. Without leak the two are equal, as stated.
- **Re-timing.** Invariance under *joint* monotone re-timing holds by signature reparametrisation invariance. It is not invariance to the lag between the two streams.
- **"34 % against 94–100 %."** I did not rebuild E1's mirror heads. I checked the signed-area half under conditions the designer did not test:
  - **noise-free:** the sign is correct in 100 % of random geometries for lags of 0.3–2 s, as reported;
  - **lag beyond the excursion width:** the area falls like the derivative of the autocorrelation. Gaussian bumps of width 0.25 s with 5 % white noise give sign accuracy 0.65 at L = 1.2 s and 0.52 at L = 2.0 s, which is chance;
  - **the 2σ̂ floor under white 30-Hz noise:** the floor is computed from raw increments, so noise dominates Δx². At 15 % per-frame noise (amplitude 0.4–1.2, 2-s windows), credit above the floor was 0.00–0.05 at every lag, although the sign was right 95–98 % of the time. With noise smoothed over 7 frames it recovered to 0.70–0.83 at L ≤ 0.6 s, and fell to 0.13 at 1.2 s;
  - **conclusion:** the 94–100 % is a noise-free, short-lag figure.
- **Polarity.** An inverted answer (she raises, he lowers, 0.3 s later) gives area −0.631 against +0.631 for a copy. The record reads "he led".
- **Friendship threshold (A.3).** Algebra consistent. A closure, as stated.

### Objections, each with a repair

**GX1-O1. The record confounds lead with polarity, and cross-modal signs are arbitrary.**
- The signed area of (x, −y) is minus that of (x, y). So a complementary answer reads as the *other's* lead. Examples: his brow lowers when hers rises; he looks down as she looks at him.
- For cross-family pairs (a ≠ b), coordinate e of her family a is paired with coordinate e of his family b. The canonical directions' signs are arbitrary, so the lead sign of every cross-modal pair is arbitrary.
- This is the attunement route Gx1 adds through κ_×.
- *Repair:*
  - polarity-align each pair before forming the area: multiply his stream by the sign of the pair's zero-to-1-s cross-covariance, estimated on Seamless and per person;
  - or use a polarity-free lead statistic: the antisymmetric part of |cross-covariance| at ±lags, or areas of |x| against |y|.
  - Keep the area only for like pairs with the same polarity.

**GX1-O2. The independent-increment floor is noise-dominated.**
- *Repair:*
  - low-pass the lifted streams (below 3 Hz) before areas and floors;
  - set the floor from shifted-partner surrogates (60–120 s), as G-B0 already uses for testing, not from the analytic independent-increment formula.

**GX1-O3. Conversational answers are slower than excursions.**
- Responses at 0.6–2 s to excursions of 0.25–0.5 s leave little area, so lead credit concentrates on fast mimicry, which is the echo band.
- *Repair:* a multi-lag area: compute areas against his stream pre-shifted by a few candidate lags (0, 0.5, 1, 2 s), taking the lag with the largest |area| above floor. Or widen the window and smooth with a kernel matched to the lag band.
- This keeps the core idea, a lead record that pairs into exchange.

**GX1-O4. The "Shapley" attribution is not Shapley for non-commuting blocks.**
- Applying blocks sequentially in random order makes the forward dynamics a randomised Trotter split, not E5's simultaneous sub-step. So "telescopes to E5's δΩ exactly" holds for the new dynamics, not for E5's.
- The coalition value is order-dependent, so the random-order mean is a random-order value, not a Shapley value in the axiomatic sense.
- *Repair:* say so, or symmetrise with forward and reverse orders (already open item 6).

**GX1-O5. Chance credit for recordings.**
- 121 family pairs × windows × a one-sided 2σ̂ test give a nonzero false-credit rate, so a recording earns small x.
- *Repair:* Bonferroni-style per-window control across pairs, or the surrogate floor (GX1-O2).

**GX1-O6. The bond-intake rules are inherited from E5.**
- They are the twins, the warm readings from his non-engaged rest, dead-zoned routes, echoes never and answers at s_ans. Gx1 adds no route.
- Prop 3.5 is correct by data flow: no need route reads x, d, ω or K. I found no breach.

No objection is fatal. The core question, whether closeness is written by exchange, survives every repair.

### What it cannot express

- Complementary reciprocity, until GX1-O1 is repaired.
- Exchange beyond τ_x, such as the next day's apology.
- Lead in content.
- Lead on channels her avatar cannot show (stated).
- Closeness by synchrony, unless fitted.
- Triads.

### Novelty

**Closest earlier candidate:** E5. Gx1 adds a measured direction of coupling and an exchange ledger, min-matching two leaking debts, as the write weight of closeness.

**The record itself:**
- the antisymmetric area matrix as a lead–lag statistic is known [mem: Baryshnikov and Schlafly 2016, cyclicity analysis; lead–lag signature features];
- the matching ledger is simple bookkeeping.

**New:** the hypothesis-shaped law "closeness = matched exchange", with a decision rule. It is a cross that sharpens a mechanism, not a new operation at the level of attention. The donor correction (mirror heads do not carry lead) is a useful finding for E1.

### Cost (note)

- E5 plus about 3 %: $490–1,500 per run, 10–25 ms, about 0.79 GB.
- The record is CPU-cheap.

---

## Gx2. The Tuned Frame (E2 × E4)

### Strongest form

**A self-stress is a set of invisible tuning pegs.** It puts no force on any node, so the shape is unchanged at rest. But it shifts the tangent stiffness by an exact affine amount, so it retunes every mode.

Making E4's resonant strings *the frame's own normal modes* lets held tension decide:
- what of his movement rings in her;
- which of her contents exchange;
- which drafts and snippets win.

All of that happens with no visible trace until something strikes her. The retune flow is shape-silent descent on a bounded physical peg space.

If it works, "guarded", "attuned", "longing for someone absent" and "a mood as a key" become exact mechanical statements, and registers emerge from material against geometric stiffness instead of being placed by hand.

### Checks [CG3 ran]

- **Peg map (2).** The member Hessian k bbᵀ + (t/ℓ)(I − bbᵀ) is right, so ∂K_T/∂t_e = (1/ℓ_e)(I − b_e b_eᵀ) on the node difference, and G ≥ 0 elementwise. Reproduced (G ≥ 0: true).
- **Self-stress is force-free.** Residual 2 × 10⁻¹⁹.
- **Degenerate modes.** On my 10 × 10 pinned orthogonal net (144 members, 16-dimensional self-stress space), single-mode Hellmann–Feynman against finite differences erred by **65 %**: 24 of the 30 lowest eigenvalues are in degenerate groups. Cluster sums agreed to 4.6 %.
- **String law (T1).** My in-plane median slope is 0.0165, against their 0.016. The transverse slope is exactly 1 in principle, because a flat net's out-of-plane stiffness is purely geometric. My sorted-eigenvalue comparison mixed modes across crossings, so I report only that the exact statement holds by construction.
- **Absorption (5.5×).** Not re-run. The peak at β = 1 is built in: identical spectra and identical shapes. The size is consistent with Q = 20 and a 13 % mean detuning (one Lorentzian pair at about 2.6 combined linewidths gives about 8×; averaging over cross pairs lowers it).

### Objections, each with a repair

**GX2-O1. The tunable register may be empty at E2's size (Maxwell–Calladine).**
- T1's slope of 1 holds for modes that are pure mechanisms stabilised by prestress, as in a flat net's out-of-plane motion.
- E2's frame has n = 1,024, d = 6 and m = 6,400. So nd − 21 = 6,123 < 6,400, and s − μ = 277.
- A generic over-braced frame has μ = 0. Every mode then carries material stiffness, and d ln λ/d ln α ≈ q/k ≪ 1. The "slow tunable register" then does not exist, and GT3 fails.
- *Repair:*
  - build the frame deliberately under-braced, m ≈ nd − 21 − μ* with μ* ≈ 64–128 mechanisms;
  - require prestress stability (the stress matrix positive on the mechanisms) [mem: Connelly and Whiteley];
  - make GT3 a form-finding constraint, not a post-hoc test.

**GX2-O2. Hellmann–Feynman is not exact where it is needed.**
- T8 reports frequent near-crossings (26 below 0.2 spacing). There single-mode derivatives and the between-refresh update δλ = Gδσ are wrong (65 % in my degenerate check).
- *Repair:* degenerate perturbation theory on clusters. Diagonalise Uᵀ ∂K U within each near-degenerate block. Use cluster spectral sums in 𝓔 where gaps fall below the line width (E2 §0.7.3 already suggests this), and trigger a refresh when a tracked gap closes.

**GX2-O3. The need's tuning outlives satiation.**
- Slack zeroes the tendon's force, stiffness and tonic weight "in the same tick". But held stress that the retune flow moved toward the tonic *during* deficit stays, and keeps shaping what rings, the draft scores and the snippets until creep relaxes it.
- *Repair, which the design makes unusually cheap:* keep a need-tagged component of held stress, σ = σ_own + Σ_k σ_k^need, with σ̇ split by which energy term drove it. Release σ_k^need when tendon k goes slack.
- Because the release is a self-stress change, it is shape-silent, so exact zero then becomes literal with no visible jump. No other design here can do that.

**GX2-O4. "No physical unison repulsion" is acknowledged.**
- The −log det Ŝ term stays. Fine, but it is an added energy on the poles, flowing back to the pegs through G. Near degeneracy that inherits GX2-O2.

**GX2-O5. Stopped eigenvector gradients.**
- μ and the injection patterns are constants within a refresh, so the shapes never learn through the spectral route. GT1's fallback exists.
- *Repair:* first-order eigenvector correction on the tracked subspace from the start of stage 2.

**GX2-O6. Bond intake.**
- It is E2's form with echo and (1 − s_ans) of answers subtracted before the template projection, read from H stepped first and need-free, against his rest anchor. It is correct under the convention.
- The tonic pull while he is absent changes tuning, not intake: correct.

No objection is fatal. GX2-O1 is the most serious, because without mechanisms the cross's central effect is small. But form-finding can provide mechanisms, so the core idea is kept.

### What it cannot express

- States carried by the fast material register that depend on holding; by T1 holding barely touches them.
- Content richness: 128 × 64 content against E4's 0.9 M.
- One-way coupling inside her body: members are reciprocal (stated).
- Tuning when the frame is over-braced (GX2-O1).

### Novelty

**Borrowed:**
- geometric (stress) stiffening and prestress stability [mem: structural mechanics; Connelly];
- normal-mode analysis;
- Hellmann–Feynman;
- E4's overlap-score exchange.

**Closest earlier candidates:** E2 (held stress silent at rest) and E4 (tunings as free state).

**What the cross adds, which neither parent has:** a state that is *provably invisible in shape* and controls *which inputs resonate*, with the tuning flow confined to that invisible space. That is a genuinely new coupling between an equilibrium operator and a resonance operator, not a renaming.

### Cost (note)

- About 210–225 MFLOP per tick, refresh dominated.
- E2's own solve-cost concerns (CE2: 101–1,917 PCG steps) carry over.
- GT5's fallbacks make the M1 plausible.

---

## Single most original, and close second

**Most original: Gn2 (OUTBREAK).**
- It is the one new *operation* of the five that is useful on its own at the level of attention: mixing weighted by a closed-form forecast of spread, with a global spectral threshold, a calibrated escape probability whose determinism is set by host mass, saturation at susceptibility, and a write that consumes and wanes.
- Each piece has a known cousin (DEQ layers, percolation message passing, synaptic depression, P4's consuming reader). Their union, differentiated implicitly and used both as mixer and as 30-s training target, does something no one of them does.
- Its main formula error, the minor branch, has a one-line repair that I verified.

**Close second: Gx2 (Tuned Frame).**
- "Held stress as invisible tuning pegs" is an exact and surprising mechanical fact turned into a mechanism. It also makes a literal exact-zero repair possible (GX2-O3).
- It is a cross, and it depends on form-finding producing mechanisms (GX2-O1).

Gn1 is a strong third: phase-keyed reads are new as attention keys, but the phase is de Silva's circular coordinate, and the read is fragile to sampling.

## Fatal objections

**None.** Every objection above has a repair that keeps the core idea.

## Stated results that failed my checks

1. **Gn2, eq. (5), minor branch.** It omits the q-thinning of sparks (and the sparks themselves). As written: 0.0010/0.0014. Simulated: 0.00111/0.00118. Corrected: 0.0011/0.0012. This explains A2's own 0.0019/0.0011 against 0.0012/0.0008.
2. **Gn2, §5.2 "need hosts have no other outgoing contact; every route zero".** Contradicted by bond state in x (§2) and by R_b in trusted presence (§5.5).
3. **Gn2, §4.3 echo exclusion.** It depends on the learned G^→_p. With G^→_p ≈ 0 (the juvenile start), echoes count as his own.
4. **Gn2, A8.** The bound value 0.050 is inconsistent with ω_b⁻¹ = 1.7 d (it should be 0.066). The identity itself holds.
5. **Gn3, P6 and the "hard budget" as a bound on information.** 200 ticks at 0.01 nat reach full certainty (3.47 nats); P5's own run gains 3.47 nats for 1.97 spent. The P5 numbers themselves reproduce.
6. **Gn3, §0.5(iv).** The price ν = 1/(2θ) falls under load (2.40 → 0.33); it does not rise.
7. **Gn3, §4.4.** w^{ans} = min(ŵ^{ans}, w) lets echo mass count as answers. A logistic σ gives warmth ½ at his rest.
8. **Gn3, §4.3 "≤ 4 ticks".** True only for σ²/θ₀ ≤ 16. The inner group's payload persists through T and q̄^{min}.
9. **Gn1, §5.2 intake.** It overcounts e·a·(1 − s_ans). Exact zero fails through the need drive stored in z. The filtration is undefined at m_w = 0. "Attention cannot separate orbit from retrace" fails against a velocity-key head (+0.97 against −1.00). Exact duplicate points break the harmonic step. The winding, warp, joint-loop and 10-D checks reproduce.
10. **Gx1, §1.2 "94–100 %".** It holds only noise-free and at lags below about twice the excursion width. At 15 % white per-frame noise the 2σ̂ floor credits 0–5 %, and at L = 2 s the sign is at chance (0.49–0.59). An inverted answer flips the lead sign (−0.631 against +0.631). The exchange bound holds.
11. **Gx2, T2 "exact" Hellmann–Feynman.** It fails at the (frequent, per T8) near-degeneracies: 65 % single-mode error, 4.6 % for cluster sums. T1's register depends on mechanisms that E2's over-braced count (s − μ = 277, generically μ = 0) does not supply. T9's "in the same tick" excludes the need-driven held stress already in place.

**Not checkable as numbers (parameters not given):** Gn2's 0.007/0.845/0.018 (the direction is reproduced) and Gx2's 5.5×/17.6× (consistent in size, not re-run).

## Next deeper step for each

- **Gn1:**
  - run O1 with two extra baselines (velocity-key attention, PCA-angle phase);
  - add amplitude to ψ;
  - floor m_w and deduplicate;
  - clear a need-block of z at satiation and measure the lag.
- **Gn2:**
  - fix the minor branch and re-run A2;
  - add a fixed echo mask ahead of contact tracing;
  - remove bond state from x and restate the trusted-presence effect;
  - test O2 (bimodal episode sizes) on Seamless before any training.
- **Gn3:**
  - repair the budget's cumulative leak (ε ≈ 0.3 toward the habit marginal, or charge KL to q̄^{min});
  - re-run G1 with the budget test on *held* inputs;
  - fix w^{ans} and the warmth floor.
- **Gx1:**
  - polarity-align or use a polarity-free lead statistic;
  - add smoothing, a surrogate floor and multi-lag areas;
  - re-run A.1 and A.4 with webcam-level noise and 0.5–2 s lags before G-B0.
- **Gx2:**
  - make the under-braced, prestress-stable form-finding a design constraint (μ* mechanisms) and run GT3 at the E2 size first;
  - add cluster-wise spectral derivatives;
  - add need-tagged held stress released at slack.
