# Critic CCC1 on round CC: mathematics and internal consistency (CC1–CC6)

Critic CCC1, round CC, 2026-12-14. Angle (00-brief.md): shapes, well-definedness, the claimed derivations and special cases re-derived, stability, and what is learned versus set.

I am bound by:
- problem-core-operation.md (the operator's decision of 2026-12-13);
- 00-brief.md of this round;
- critic-CCB1.md (its form);
- brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3.

I read all six designs and the designers' checks in /tmp/claude-0/cc1/ … /tmp/claude-0/cc6/. I did not edit them. I worked independently of CCC2 and CCC3 and did not read their files.

My computations are 24 identity checks and counterexamples, E1–E24, in /tmp/claude-0/cccc1/checks.py (§10). None simulates behaviour; each checks one equation. Every objection carries a repair. Nothing was simulated, gated or benchmarked.

---

## 1. Summary verdicts

| | Fatal | Serious | Minor | Holds as claimed (re-derived) |
|---|---|---|---|---|
| **CC1** evidential variational filter | 0 | **3**: (S1) volatility learning throws away almost all within-session information (E2); (S2) the interaction inside the transition breaks the claimed stationary law and can make a covariance negative (E3, E4); (S3) "certainty is only earned" fails through the learned, content-dependent ν_0 (E6) | 5 | the natural-parameter step (one state, one step; the cone); Prop. 1; Prop. 2(iii); Prop. 3's rates; Prop. 5 and its diagnosis of the VB bias; the IG Laplace transform and its stretched exponential (E7 reproduces the illustration); Mesa, Longhorn, DeltaNet |
| **CC2** factorial evidential act | 0 | **2**: (S1) the many-tuple write (A2) is neither ADF nor VB and is overconfident exactly under assignment ambiguity (E8); (S2) "one layer cannot, two can" holds only for aspects identified from content, not from cues | 3 | (A1); the Potts field (S1); the beam bound; the hull bound; Frisch–Waugh–Lovell for the upper item; the variance gauge (rank 3, gauge 2); the g calibration gradient; the multi-head attention prior read |
| **CC3** unbalanced transport state | 0 | **2**: (S1) one Δt does three jobs (step length, present mass, gap), so a long gap ends in the first post-gap tick's argmin (E11); (S2) the entropic bias: the inner step and the outer loss are two functions, and the steady mass is not the present mass (E10) | 4 | the first variation and Danskin force; the HK cone and the πδ boundary; the implicit Hellinger step; the birth threshold 2δ²/Δt; the √m leaky integral at ε → 0; the act as Sinkhorn-biased attention |
| **CC4** spectral conditioning | 0 | **2**: (S1) the outer objective can be gamed by overlapping Hankel windows (E13) and by scale collapse against the fixed prior floor (E14); (S2) the "canonical spectrum" that indexes forgetting is not the canonical correlations of her data once the input modulates the operator, and G is uncentred (E17) | 4 | s_k ∈ [0,1]; the VAMP-2 identity; constant q = exponential forgetting; Λ⁻ ⪰ Λ_0; the log clock's power law; Schur = Kalman; the resolvent pullback |
| **CC5** lived-connection transport | 0 | **2**: (S1) retrace does not cancel writes once dissipation acts between write and unwrite (E18); (S2) the reversible part is a shear, not an isometry, so the contraction and unitary-credit claims fail on the Hom block (E20) | 5 | 𝔯 closed under bracket; DeltaNet's transition as dissipation; holonomy to leading order; the right-perturbation gradient and credit formula; scan validity |
| **CC6** driven landscape | 0 | **2**: (S1) κ = 1 is a memoryless posterior, not Bayes filtering; the Kalman–Bucy limit is wrong (E21); (S2) the fine/coarse switch is a hidden time constant that erases within-well memory (E24) | 4 | κ = 1 tracks π_t exactly; the lag identity; dissipation = KL; the H-theorem with Q; the trap-model exponent; the static FDT form; the Kramers prefactor. §3.6 holds, and I give it an exact form (E22) |

No design names a situation or behaviour in its mechanism (CCC3's angle; I checked only that no term does).

**Picks (from my angle).**
- **Most original: CC6.** The per-channel κ is an exact interpolation between reweighting and transport. With it comes an exact lag identity: memory is the work that was not absorbed. The landscape's depth rule has a metastable negative phase in closed form. Each identity I re-derived holds.
- **Boldest: CC5.** The connection itself, a Lie-algebra-valued 1-form, is the fast memory written by surprise. That is second-order memory, and it carries order, holonomy and curvature natively.

**Strongest operation: CC1 joined with CC2**, the factorial evidential filter. Its propositions mostly hold, and its three serious defects have closed-form repairs that keep the core. The two new fields that add most to it are CC4 (spectral reads, operator-valued latents) and CC6 (order between causes, metastable time scales). §8 gives the joins and §9 the slots.

---

## 2. CC1: the evidential variational filter (EVF)

### 2.1 Strongest form

Her state is a set of items, each a conjugate posterior (Normal–Gamma per raw coordinate, Gaussian latent, Gamma hazards on two clocks, IG volatilities on two clocks). One tick has three parts:
- a learned transition. Every learned departure from Bayes lives here, and each can only lose information;
- an exact Bayes update in natural parameters;
- an exact moment projection of the clocks.

Prediction, completion and the act are the same posterior predictive queried at ω = 0. The modern linear-time layers are this filter with the Fisher information discarded (Longhorn, DeltaNet), never solved (GLA), frozen at its steady state (S4) or replaced by a fixed gain (Mamba). This answers CCB1 S1 and S2 cleanly.

### 2.2 Re-derivation audit

- **One state, one step (§4.1): holds.** I checked the Normal–Gamma algebra by hand: κ' = κ + w, κ'μ' = κμ + wo, 2a' = 2a + w, and κ'μ'² + 2b' = κμ² + 2b + wo². So η += w(1, o, o², 1) is exact, and the admissible set is a convex cone (b ≥ 0 is η₃ − η₂²/η₁ ≥ 0). CCB1's D1 cannot occur.
  - One gap: s̄² = b/(a − 1) needs a > 1 (minor m4).
- **Prop. 1 (per-tick descent): holds.** VB coordinate steps; I12 is a fair check.
- **Prop. 2(ii) (bounded prediction increase): fails as written** when the learned return rate R_θ > 0.
  - The tangent bound drops the +log N̄ term of 𝒢. That is valid only while masses fall.
  - Return raises the mass of dormant items. E1: two items, the second dormant and poorly fitting. Return raises 𝒢 from 0.095 to 0.470, while the stated bound gives −2·10⁻⁷ (m1).
- **Prop. 2(iii): holds.** f(δ) = (Z + δL̃_j)/(N̄ + δ) is monotone, with the sign of L̃_j − Z/N̄. So A* > φ iff L̃_j > L̄, and the first-order change of 𝒢 is ≤ 0.
- **Prop. 3: the rates hold.**
  - The EM target is (1 − k)v̂.
  - The decrement is ½k³v̂/(a + ½k²) with k ∝ v̂, so v̂ ~ t^{−1/3} and κ* ~ t^{1/6}.
- **Prop. 4 (every stable LTI SSM is a steady-state filter of this family).**
  - As inverse Kalman–Bucy it holds: K = 𝐁, G − KA = 𝐀, and the Riccati residual reduces to the Lyapunov equation.
  - "Of this family" does not hold with the designer's own instance. The model generator G = 𝐀 + 𝐁𝐁ᵀP⁻¹/Π satisfies GP + PGᵀ = 𝐁𝐁ᵀ/Π − Q₀. For HiPPO-LegS (N = 8) with Q₀ = 0.2I (I9), G has max Re λ = 8.0 (E5). An anti-stable generator has no stationary law, so it is not a (T-L) transition.
  - It holds once Q₀ ≻ 𝐁𝐁ᵀ/Π (E5: Q₀ = 60I gives max Re λ = −0.77). The (T-L) parameters then follow: Σ_∞ from the Lyapunov equation, J = GΣ_∞ + ½Q₀, which is skew. (m2)
- **Prop. 5 (power law kept under uninformative tests): holds,** including the ended-branch moment with the full φ. The diagnosis is right: mean-field VB on (s, κ) gives CB2's T3.
- **(P2) and the stretched exponential.**
  - The IG Laplace transform and its asymptote hold. E7 reproduces 0.997, 0.93, 0.64 and 0.21.
  - The added term λ̄(ρ₂ − ρ₁²)(μ̄ − m⁰)² is not ∝ 1/λ. Keeping the Normal–Gamma family is therefore a moment projection, not "exact" (m3).
- **(P3) and the interaction: fails** (S2).
- **The modern-layer table: holds**, with two notes:
  - for GLA, a per-coordinate gate diag(α_t) is not (P4)'s scalar α_j (m5);
  - for Mamba, the approximation is stated.

### 2.3 Objections and repairs

**S1 (serious). Volatility learning discards almost all within-session information.**
- (V) weights each innovation by (k^x)², with k = q/T the gain of the current tick's drift alone. It treats each tick's drift as independent of the filter's state, so a densely observed drift is invisible.
- The exact Fisher information about v from a random walk observed in noise is computed from the spectrum of the differenced observations, q + 2s²(1 − cos ω) (Whittle). Per tick it is far larger than (V)'s accrual. E2, at s² = 1 and Δ = 0.1 s:

  | v | exact Fisher per tick | (V) accrual per tick | ratio |
  |---|---|---|---|
  | 0.01 | 39.5 | 0.0047 | 8423 |
  | 0.1 | 1.25 | 0.0041 | 306 |

  Over 30 minutes that is 7·10⁵ against 84.
- So "certainty about drift grows only with gap-bearing evidence" is an artefact of filtered (not smoothed) per-tick EM. Its consequence is serious: v cannot be learned from the offline data, which are within-session.
- **Repair** (closed form, keeps the core). Use two-slice smoothed statistics E[δ_t² | y_{t−L:t+L}] from a fixed-lag RTS smoother (the Shumway–Stoffer EM for process noise). Or, equivalently at the steady state, weight by the total sensitivity ½(∂ log T/∂v)²v², with ∂P/∂v taken from the Riccati fixed point. Gaps then remain the strongest single tests, but not the only ones.

**S2 (serious). The interaction inside the transition contradicts the claimed stationary law and can make a covariance negative.**
- (a) §2 item 5 says the innate field is the Gibbs prior ∝ exp(−E_0 − F^int). But (T-L) and (P3) apply J only to Λ_∞(z − m⁰) and −½Q to ∇F^int. Ma–Chen–Fox requires −(½Q − J)∇H with H = E_0 + F^int.
  - The missing −J∇F^int term breaks stationarity, because ∇·(e^{−H}J∇F) = −e^{−H}∇E_0·J∇F ≠ 0.
  - E4, linear case: the stationary covariance misses (Λ + H_F)⁻¹ by 0.11. With the J∇F term the miss is 10⁻¹⁶.
- (b) (P3) puts the linearised Hessian of F^int, which is an attention energy and nonconvex, inside the Cayley generator. The covariance step Σ⁻ = Σ_∞ + F(Σ − Σ_∞)Fᵀ is PSD only if F contracts in the Σ_∞ metric. At a saddle of F^int it need not. E3, scalar: F = 1.2 gives Q_d = −0.44 and Σ⁻ = −0.30.
- I8 checked only the case without F^int.
- **Repair.**
  - Drift (J − ½Q)(Λ_∞(z − m⁰) + ∇F^int).
  - Keep the stationarity-preserving covariance step on the linear part only, and apply F^int as a mean-only proximal step on the latent, as (P5) already does on content. Or use the exact process noise ∫₀^Δ e^{Gs}Qe^{Gᵀs}ds, which is PSD for every G, and drop the stationarity claim where F^int is nonconvex.

**S3 (serious). "Doubt is learned, certainty is only earned" fails through ν_0,θ(μ̄).**
- §4.1 removes S < 1 on this principle, and Prop. 6(b) states it. But (P2) gives 1/κ⁻ = ρ₂/κ + (1 − ρ₂)/ν_0. Whenever ν_0 > κ, predict *raises* precision (E6: κ = 2 → 3.2), and (P4) does the same toward η_0.
- ν_0,θ(μ̄) is a learned function of the item's content. So a learned map can grant certainty that was never earned: exactly what S < 1 did.
- Prop. 6(b) survives only by counting a content-dependent learned map as "innate prior".
- **Repair.** Either:
  - make the precision step one-sided: 1/κ⁻ = ρ₂/κ + (1 − ρ₂)·max(1/κ, 1/ν_0), so reversion moves the mean but never sharpens it; or
  - keep exact OU semantics but make ν_0 innate (a population constant, or a function of the key/context only, frozen after offline training), and say that the innate prior can sharpen a vague item.

  Either way, state which.

**Minor objections:**
- **m1. Prop. 2(ii):** add the return term. The increase over a tick is ≤ h·Σ_j[r_jβ_j + R_θ(1 − φ_j)m_j/N̄] + O(h²) (E1).
- **m2. Prop. 4:** add "with Q₀ ≻ 𝐁𝐁ᵀ/Π, so that the model is stationary" (E5). Keep apart the two readings of LegS:
  - as the *model's* drift (the HiPPO low-rank term as process noise);
  - as the *filter's* closed loop.
- **m3. (P2) is a moment-projected OU map** (ADF onto Normal–Gamma), not an exact one. Say so in §9.3's list.
- **m4.** Require a_0 > 1 (or read λ̄ = a/b where s̄² is used). Write v̄ = b/(a − 1) and v̂ = b/a apart consistently: both appear.
- **m5. GLA** needs a per-coordinate power discount, not (P4)'s scalar per item. It is still an approximation of the right kind.

### 2.4 Learned versus set

The classification is honest, and no time constant is set. Two items need restating:
- ν_0,θ(μ̄) is a learned map that sets precision (S3);
- the innate clock priors are learned only within the window and carry everything beyond it (stated, §4.5).

---

## 3. CC2: the factorial evidential posterior

### 3.1 Strongest form

One normalised density, a gated sum of persistent evidential contributions plus a shared noise floor, serves every use:
- its key-only predictive mean is exactly multi-head attention;
- its posterior over joint assignments is a Potts field whose coupling is minus the contribution Gram matrix, which is explaining away;
- its write is a residual information share whose fixed point is backfitting;
- the act descends it over tuples, and the need adds pairwise inhibition (no double relief).

Depth stores interaction residuals.

### 3.2 Re-derivation audit

- **(A1): holds.** The exact conditional for θ_h given o and J is an observation of the residual y_{J,h} at noise W_{J,h} = V_J − P_h.
- **(S1), the Potts field: holds** at P = τ = 0, by expanding the square.
- **The beam bound: holds.** The ELBO over q supported on B is maximised at softmax on B, with gap −log p(B | o).
- **Prop. 1 (hull): holds.** Mixture and diagonal PoE means are per-coordinate convex combinations.
- **X8: holds.** The general formula ½(α_a + β_b + E[α] + E[β]) does not apply to X8's own design, where A and B are dependent in the met cells: it gives 2.67 against X8's 2 (E9; m1).
- **Prop. 3: holds** (trivial).
- **Prop. 4: holds.** The 2×2 saturated model: the conjunction coefficient is the interaction contrast for any frequencies.
- **The variance gauge: holds.** Cell variances on a 2×2 design give rank 3, so two gauge directions remain, the head shifts.
- **The g calibration gradient: holds.** ∂S/∂g_k = E_post[d_k] − E_{r^a}[d_k], since ∂ log r^a_J/∂g_k = −d_{J,k} + E_{r^a}[d_k].
- **The act's T_y = 1 stationary density, and the fixed point: hold.**
- **(S2), the need coupling: holds** (sign included).

### 3.3 Objections and repairs

**S1 (serious). The many-tuple write (A2) is neither ADF nor VB.**
- §2.2 calls it "ADF onto a product form, preserving the marginals (Boyen–Koller)". That holds for one tuple.
- Under a non-degenerate q(J), summing q-weighted natural-parameter increments is not the moment match of the mixture marginal. E8: one item; two tuples with residuals ±2, equally likely; prior variance 1.
  - (A2) gives variance 0.50.
  - The exact marginal, the ADF target, has variance 1.50, which is *larger* than the prior.
- So the write is overconfident exactly when the assignment is ambiguous, which is when explaining away is active.
- It is not the VB step either. VB would use precision 1/(σ² + Στ²_J) per tuple, and the other items' P would enter only as an expected-square constant. As a result no per-tick descent statement covers the write, and CC1's Prop. 1 does not carry over through CC1 §9.4's interface as claimed.
- **Repair.** Pick one and state it:
  - (a) **the VB coordinate step** (exclusive KL). Per tuple use ΔΛ = q/(σ² + Στ²_J) and the residual against the other items' means. Its descent then follows exactly as CC1's Prop. 1, and the join is one free energy. This is my recommendation.
  - (b) **true ADF** by matching the mixture marginal's moments in mean coordinates. Its precision can fall, so it needs a floor at the prior.
  - (c) **keep (A2)** as an "expected information" heuristic, and state its overconfidence.

**S2 (serious). "What one layer cannot do and two can" holds only for content-identified aspects.**
- Prop. 3 is about items in different heads. But layer-1 gates are deep functions of the context c.
- A single head with items {null, +1} and a gate that computes XOR(c₁, c₂) represents the XOR table of *cue* features at one layer. A third head gated on a cue conjunction can likewise store an interaction residual with its own clock, as Prop. 4's upper item does.
- The genuine separation is the one §5.2's last paragraph states: a conjunction of causes that are identified only through the posterior (from the presented content), not from the cues. §5.1's XOR consequence and Prop. 5's universality (a table, which is trivial) overstate it.
- **Repair.** Restate Prop. 3's consequence with the condition "when the aspects are not separable by c". Give the separating example as two causes indistinguishable by context and distinguishable only by content. Move "universal" to "universal for tables over inferred lower assignments".

**Minor objections:**
- **m1. The X8 formula** needs A ⊥ B in the met distribution (E9).
- **m2. The predictive beam** renormalised by π(B^π | c) is a proper density of a truncated, top-k gated model, not a bound on the model's own NLL. Items outside every beam receive no gradient (the top-k MoE load problem). Say both. A small exploration temperature on the proposal is a standard repair.
- **m3. Prop. 2's "information counted H times"** is true only if the heads' densities are multiplied. Under a mixture combination it is not. Say which comparison is meant.

---

## 4. CC3: transport, reweigh, create

### 4.1 Strongest form

Her state is a finite measure moved by one HK (WFR) proximal step of a learned free energy whose main term is typed entropic unbalanced OT against the present. In that one argmin:
- transport is a Sinkhorn write;
- reweighing is a multiplicative √-mass integral;
- birth is the cone threshold.

Unexplained present mass and unmatched held mass are two separate marginal defects. Absence of evidence (no channel) and evidence of absence (channel on, content missing) differ by construction.

### 4.2 Re-derivation audit

- **The first variation: holds.** ρ(1 − s) + ε(ν(U) − s), from the two KL terms. So do Danskin and the probe formula s = S^{ε/(ρ+ε)}.
- **The HK gradient flow: holds.** Minimising ∫(∇Ψ·v + Ψr + ½|v|² + ½δ²r²) gives v = −∇Ψ, r = −Ψ/δ².
- **The cone formula: holds.** With q = √m the action is 4δ²(q̇² + q²θ̇²), θ = |x|/(2δ), and going through the apex beats going round once Δθ > π/2. So mass is never transported farther than πδ.
- **The implicit Hellinger step and the birth threshold: hold.** √m = √m⁻·2δ²/(2δ² + ΔtΨ); birth at Ψ < −2δ²/Δt.
- **The √m leaky integral at ε → 0, c = 0: holds,** with p = √(mw).
- **The mass bound** can be upgraded to a proof. η₀κM² dominates any π(X) that grows at most linearly in M (m4).
- **Per-tick descent** holds for the exact argmin. It is lost to the 1–3 sweeps (m2) and to W₂ quantisation on overflow (m3).

### 4.3 Objections and repairs

**S1 (serious). One Δt does three jobs.**
- The elapsed time since the last tick is:
  - the JKO step length;
  - the present's mass, w_a = Δt·ω_τ;
  - the length of any gap.
- (a) After a gap of a day, the first tick's atoms carry a day's worth of mass, although each lasts one tick.
- (b) The gap is relaxed under the *post-gap* present F_t. As Δt → ∞ the state becomes argmin F_t of that one tick. Held mass unmatched in an available channel is destroyed by the factor 2δ²/(2δ² + ΔtΨ) (E11: about 10⁻³ after an hour, 5·10⁻⁵ after a day).
- So the design's own distinction between absence of evidence and evidence of absence (§2.1, §13) is lost across every gap. The gap is charged at the rate of the channels that came back, not of the channels that were present during it.
- **Repair.** Split every step in two:
  - a gap step of length Δt^gap with F^gap, built from the channels actually available during the gap (usually only W, V and the body);
  - then an arrival step of one tick with present mass d_a·ω_τ (the item's own duration).

  Equivalently, write ν as a rate and F per unit time. The large-Δt limit is then argmin F^gap, which is the design's own §5.5.

**S2 (serious). The entropic bias: two functions, and the steady mass is not the present mass.**
- The inner step uses raw entropic U_τ. Its product reference μ⊗ν contributes the rent εν(U), which is linear in input mass, and U is not minimised at μ = ν. The outer loss uses the debiased S_τ. So "one function has two uses" is not what is written.
- §5.1's "at steady state m = w" holds only at ε → 0 or w = 1. With ρ = 1 and ε = 0.3 the single-particle steady state is m = 0.086, 1.0 and 1.50 for w = 0.1, 1 and 10 (E10).
- With w = Δt·ω, the state's mass then depends nonlinearly on tick length, and the predicted mass that the outer loss scores is systematically off.
- **Repair.** Use the debiased unbalanced Sinkhorn divergence S_τ in the inner F as well. Its −½U_τ(μ, μ) term is an entropic self-interaction, which can absorb part of W. Or score U_τ in the outer loss and state its bias. Re-derive §5.1 for ε > 0.

**Minor objections:**
- **m1. Births at the tick rate are tiny.** For one atom, η* = w/(1 + 2δ²/(ρΔt))², which goes as Δt³ when w ∝ Δt. Novelty is then created as a seed and grown at 2δ²/ρ. That is fine, but say it. After the S1 repair, state the threshold per unit time.
- **m2. "Stable for any Δt"** holds for the exact argmin. The 1–3 fixed-point sweeps of implicit Euler diverge once Δt·Lip(∇Ψ) > 1 (E12: z = −5.0 against 0.333). Solve the proximal problem by backtracked descent or Newton, or substep.
- **m3. W₂ quantisation on overflow can raise F.** Say that descent holds between projections.
- **m4. Make the mass bound a proof.** π(X) ≤ min(ν-side bound, M·max s) gives linear growth at most, and the quadratic crowding term wins.

---

## 5. CC4: spectral conditioning on a learned transfer operator

### 5.1 Strongest form

One primitive, spectral predict followed by Schur conditioning, applied at two levels:
- on the operator (an MNIW posterior over a bilinear Koopman operator, written by RLS);
- on the fast belief (filter, any-horizon reads through the functional calculus, attribution through tied lifts, and a satiable act).

Forgetting is a learned function of the operator's own canonical spectrum. The outer loss is the whitened residual, whose batch limit is the VAMP-2 score.

### 5.2 Re-derivation audit

- **s_k ∈ [0,1]: holds.** ǨǨᵀ = Ĉ^{−1/2}K̄GK̄ᵀĈ^{−1/2} ⪯ I, since R̂ ⪰ 0.
- **The VAMP-2 identity: holds.** tr(C₁₁⁻¹R) = d − ‖C₁₁^{−1/2}C₁₀C₀₀^{−1/2}‖²_F.
- **Constant q: holds.** D = (1 + q)^{−1/2}I gives ρ(Λ − Λ_0) + Λ_0.
- **Λ⁻ ⪰ Λ_0: holds** (congruence).
- **The log clock: holds.** c = a log(1 + Δ/τ) gives (1 + Δ/τ)^{a log|λ|}.
- **The resolvent and the Schur step: hold.**

### 5.3 Objections and repairs

**S1 (serious). The outer objective can be gamed in two ways.**
- (a) **Overlapping windows.** The lift is a Hankel window over z_{t−w:t}, and the next lift's window shares w − 1 samples with it. Shift features are perfectly predictable whatever the content. E13: the VAMP-2 score of a delay-embedded lift of pure white noise (w = 8) is 7.0, the maximum available to the shift features. A learned φ̃ can earn most of the score while saying nothing about the future.
- (b) **Scale collapse.** The online loss whitens by Ĉ = K̄GK̄ᵀ + R̂, and R̂ carries the fixed prior floor Ψ_0/(n − d − 1). Shrinking the deep lift by α drives the loss to 0 (E14: 3.33, 0.22 and 0.0023 at α = 1, 0.1 and 0.01). "No collapse" holds for the batch VAMP-2 score, not for the online loss as written. The raw body block anchors only its own rows.
- **Repair.**
  - Targets that share no samples with the input window: score the lift of z_{t+1} alone through a non-windowed target map, or use lag ≥ w.
  - A scale-equivariant prior (Ψ_0 ∝ the running diagonal of the lift's second moment), or whitening by the empirical next-lift covariance.
  - Then (a) and (b) both close, and the batch limit is the VAMP-2 score.

**S2 (serious). The spectrum that indexes forgetting is not the canonical correlation spectrum of her data.**
- s_k are computed from K̄ = K(ψ̄) and Ĉ = K̄GK̄ᵀ + R̂. With an input-modulated operator, E[K(a)mmᵀK(a)ᵀ] ≠ K̄GK̄ᵀ, so the variance due to varying inputs is missing from Ĉ. The s_k belong to a hypothetical habitual process, not to her lived one.
- G is an uncentred second moment that includes the constant coordinate. One mode therefore sits at s ≈ 1 trivially, and q_θ(1) governs the mean.
- The same uncentred G is used in the attribution read (§2.4) *with* mean subtraction. That gives the wrong slope (E17: 1.70 against the true 0.50).
- N1, the design's headline, therefore needs this repaired.
- **Repair.**
  - Compute the canonical correlations from centred moments of the actual regression: C₀₀ = Cov(x) with x = ψ(a) ⊗ m, C₁₁ = Cov(y), C₁₀ = KC₀₀.
  - Exclude the constant singular pair from q_θ.
  - In §2.4, use the centred covariance with mean subtraction, or the uncentred moment with the constant as a regressor.

**Minor objections:**
- **m1. Gated DeltaNet is not the constant-q case.** Gated DeltaNet decays the *state* (the mean). RLS forgetting discounts *information* and keeps the mean (E15). The constant-q case is exponentially weighted RLS, which is the Mesa layer with forgetting and online DMD.
- **m2. Fractional powers.** K̄^c is real only if no eigenvalue lies on the negative real axis (E16 gives a complex square root). Use a real-Schur rule, |λ|^c with phase c·arg λ paired across conjugates, or integer c on negative eigenvalues.
- **m3. The gap noise.** Σ_{k<⌈c⌉}K̄^kR̂K̄^{kᵀ} does not match a fractional K̄^c. Use the stationarity-preserving Q_c = Σ_stat − K̄^cΣ_statK̄^{cᵀ}, as CC1's (P3) does.
- **m4. The act.**
  - Write it in information form, a = â + (Σ_a⁻¹ + JᵀΩJ)⁻¹JᵀΩ(b* − β(â)), so that Ω = 0 is exact rather than a limit.
  - β is affine in a only without ψ̃. With ψ̃ it is a linearisation (F8).

---

## 6. CC5: lived-connection transport

### 6.1 Strongest form

Her state is an element of a learned block-lower-triangular monoid, and each stretch of experience acts on it by right multiplication by its transport. The transport splits into two parts:
- a signed part, a 1-form with Lévy areas into the reversible subalgebra (so ⊕ so) ⋉ Hom;
- an unsigned part, a Finsler length into the dissipative cone.

The connection has a slow half and a lived half, written online by surprise and keyed by place and direction. Order, interaction, holonomy and solvable or non-solvable state tracking come with the algebra. The lived half is a second-order memory.

### 6.2 Re-derivation audit

- **𝔯 is closed: holds.** [Hom, Hom] = 0 and [so, Hom] ⊂ Hom.
- **DeltaNet's transition as dissipation: holds** for unit k and β ∈ (0, 1): log(I − βkkᵀ) = log(1 − β)kkᵀ.
- **The linear-attention corner commutes: holds.**
- **Holonomy as exp(area·[a_i, a_j]) to leading order, and Magnus depth 2: hold.**
- **The credit formula: holds.** G_t = G_s exp(δ)T_{s→t} gives G_sᵀ(∂ℓ/∂G_t)T_{s→t}ᵀ.

### 6.3 Objections and repairs

**S1 (serious). Retrace does not cancel writes once dissipation acts between write and unwrite.**
- Out and back over the same stretch gives E(ξ, D)E(−ξ, D) = e^{−D/2}e^{ξ}e^{−D}e^{−ξ}e^{−D/2}. Since e^{ξ}e^{−D}e^{−ξ} = exp(−Ad_{e^ξ}D) ≠ e^{−D} whenever [ξ, D] ≠ 0, a Hom write C followed by key dissipation leaves the block C(e^{−D_k} − I) ≠ 0.
- In words: the return trip un-writes the full content, while only a decayed copy is left. The result is an anti-write.
- E18: the Hom block after out-and-back is 0.70, where pure forgetting would leave 0.
- Since D ∝ length on every moving stretch, this is the generic case. C4 checked only D = 0.
- "Retrace cancels writes but not forgetting" (S2, §3.5, §4.3) is the design's main structural argument, and as written it fails.
- **Repair.** Two options, each keeping the core.
  - (a) Put dissipation on the left: G ← e^{−D^L}G e^{ξ}. Left and right products commute, so retrace cancels exactly and forgetting persists, and the two-sided scan remains associative. The cost: DeltaNet's key-addressed erasure is a right factor, so it is no longer contained exactly.
  - (b) Keep the right factor, and state the property to first order: the residual is O(‖C‖·‖D‖), by BCH. Restrict the claim to stretches short against 1/‖D‖.

**S2 (serious). The reversible part is a shear, not an isometry.**
- exp(𝔯) is orthogonal on the diagonal blocks only. The Hom block makes it a shear: E20 gives ‖exp(ξ)‖ = 7.0, and its transpose is not its inverse.
- Hence:
  - "every factor is a contraction" (§4.4) holds only for the diagonal blocks;
  - ‖G‖ is bounded only through key dissipation (F2);
  - the unitary-RNN credit argument (§5.2) applies only to so ⊕ so. Through accumulated writes, backward credit is multiplied by the shear and can grow.
- **Repair.** Say this. Make the key-dissipation floor (F2's repair) structural rather than optional. Bound credit by ‖B‖, or normalise the write rank per tick. If an isometric reversible part is wanted, use the group's left-invariant metric in which exp(𝔯) acts isometrically, and state the credit argument in that metric.

**Minor objections:**
- **m1. The DeltaNet constant changes under the split step.** The symmetric split (2.4) turns the write into β√(1 − β)vkᵀ (E19). Containment is exact with C = β(1 − β)^{−1/2}vkᵀ.
- **m2. Narrow "every input-driven linear recurrence".** Read it as those whose step is e^{−D/2}e^{Ω}e^{−D/2}: contractions with positive determinant. That excludes reflections (DeltaNet with β > 1) except as π-rotations of pairs, and singular steps.
- **m3. The lived half has no area term.** a^M enters (2.2) without brackets, so lived corrections carry no within-tick order. Add [a^θ, a^M] terms, or state the limit.
- **m4. The F1 warp should be structural.** Without it, the time component over long gaps aliases, and any bound on it acts as a hand-set clock.
- **m5. The lived write has no evidence weighting.** It is a fixed-η first-order step (F4). The natural repair is an RLS/Kalman step for Γ in 𝔯, with an invariant-EKF covariance. That is where CC5 joins CC4's Level A (§8).

---

## 7. CC6: the driven landscape

### 7.1 Strongest form

Experience is a protocol, not a write. Each input change does work on a particle cloud. A learned fraction κ_c of that work is absorbed by selection (Feynman–Kac reweighting), and the rest by Langevin transport with circulation and a non-reciprocal drive. The work not absorbed is stored as lag, and the lag is erased at the landscape's relaxation spectrum: seconds in a well, Kramers times across barriers. The landscape is fitted online to her lived occupation, with a negative phase taken in closed form from its own metastable chain. Long gaps run on the exact low-noise limit of the same generator.

### 7.2 Re-derivation audit

- **κ = 1 tracks π_t: holds** (F^nc = 0, any constant skew Q).
- **The lag identity: holds.** π_{t−1}e^{−κΔE} = π_t e^{(1−κ)ΔE}·const.
- **⟨W⟩ − ΔF = KL(π_{t−1} ‖ π_t): holds.**
- **The H-theorem: holds.** ∂ρ = ∇·(ρ(D + Q)∇log(ρ/π)) because ∇·(Q∇ρ) = 0, and the Q quadratic form vanishes.
- **The trap model: holds.** Pareto shares give exponential depths with b_0 = 1/a, and ψ(τ) ~ τ^{−1−a}.
- **The static FDT form: holds** (up to the sign, m3).
- **The 1-D Kramers prefactor: holds.**
- **§3.6 (the Q-form is reversible between basins at leading order): holds, and it has an exact form.**
  - The stationary current is J = Q∇π = ∇·(πQ), which is divergence-free.
  - By Stokes, the net coarse current across an A|B interface equals a term at the interface's boundary, the junction set where three basins meet. In 2-D it is exactly q·π(junction). E22: the flux across a ray from the triple junction is 5.646·10⁻³ against qπ(junction) = 5.645·10⁻³.
  - So the claim holds exactly when the junction lies above the saddles; the cycle current is then exponentially subleading. It fails when a learned landscape puts a low junction among its wells (m1).

### 7.3 Objections and repairs

**S1 (serious). κ = 1 is a memoryless posterior, not Bayes filtering, and the Kalman–Bucy limit is wrong.**
- Under the held-input protocol, selection uses ΔE = ℓ(x_t) − ℓ(x_{t−1}). It removes the old likelihood as it adds the new one. At κ = 1 the cloud is therefore exactly π_t ∝ e^{−E_t}: a posterior given the current input and the landscape only, independent of the input history.
- E21 (one quadratic well, the same observation each tick): κ = 1 keeps variance 0.5 for ever, while a filter goes 0.5, 0.17, 0.05.
- §8.2's "κ = 1, N → ∞ is the Kalman–Bucy filter" is false, and §6's FIVO reading is loose. The weights are not the SMC weights of any stated model, so J is a proper predictive score but not FIVO's bound.
- The design's own §3.2 already says the right thing: the fast state's memory is lag (κ < 1) plus the landscape.
- **Repair.** Two options.
  - (a) Restate: κ = 1 means "she is where the present and her landscape put her", memoryless given M. Drop the Kalman–Bucy and FIVO claims.
  - (b) If a filter limit is wanted, change the protocol so that evidence accumulates. Select by −κ_cℓ_c(x_t | z), not by ΔE, and transport under E without the coupling. κ = 1 is then a bootstrap particle filter with Langevin transitions, κ = 0 is prior dynamics, and the lag identity is re-derived for it.

  I recommend (a), since lag-as-memory is the design's point.

**S2 (serious). A hidden time constant erases within-well memory.**
- The fine part runs at most n_max steps of size h. Any longer interval goes to the coarse step, which resamples *every* particle from its well's local equilibrium, whatever the well's own relaxation time 1/(Dλ_m) (E24).
- A shallow well with Dλ = 0.05/s should keep 95% of its lag over one second. The coarse step keeps 0. With n_max·h near one tick, jitter in tick length decides whether within-well memory survives.
- That contradicts "there is no per-channel decay constant anywhere": n_max·h is one, set by numerics.
- Also, the fine part relaxes under the *held* last input, while the coarse part uses E^free. The protocol does not say when the couplings switch off.
- **Repair.**
  - Switch to the coarse chain per well, only when Δt exceeds a few multiples of 1/(Dλ_m), which is derived from the landscape.
  - Inside the coarse step, move each particle by its well's exact OU map, mean e^{−DH_mτ} toward c*_m and covariance relaxing to H_m⁻¹, instead of redrawing it.
  - Make the gap protocol explicit: masks are 0 over the interval, so the fine and coarse parts use the same energy.

**Minor objections:**
- **m1. §3.6:** replace the Laplace argument by the Stokes identity (E22), and add its condition: the junction energy is above the saddles. A low junction lets Q carry inter-basin order without F^nc.
- **m2. W^nc** should be ∫F^nc·dγ. The mobility D converts force to drift for ∇E and F^nc alike and cancels from the barrier. With anisotropic D the stated lowering is mis-scaled.
- **m3. FDT sign.** ℓ(x + δ) − ℓ(x) = δᵀe_c, so ΔE = +δᵀe_c and ∂⟨A⟩/∂δ = −Cov(A, e_c) (E23).
- **m4. The relaxation rate.** "ψ → 1 at the reversible spectral gap" is not right with Q ≠ 0. The non-reversible generator's L²(π) decay rate is at least the reversible one's, which is the design's own "faster mixing". It does not matter at metastable scales.

---

## 8. Joins and special cases (concrete maps)

1. **CC1 is CC2's per-item filter. CC2 with H = 1, L = 1, τ = 0 and no null item is CC1's item mixture.** (A1) reduces to CC1's (U) +1 count. The interfaces match (CC1 §9.4, CC2 §1.4). For CC1's Prop. 1 to carry over, CC2's (A2) must become the VB step (CC2 S1(a)).
2. **CC4 is CC1 with one item whose matrix-valued latent is vec(K).**
   - The observation is A_t = I ⊗ (ψ(a_{t−1}) ⊗ m_{t−1})ᵀ, with target m_t.
   - CC1's update (U) is then CC4's Level A RLS, and CC1's scalar gate (P4) is generalised to CC4's spectral congruence D_t (a matrix-valued stabilised forgetting).
   - CC4's Level B is CC1's latent filter with K as transition. CC1's Prop. 4 is CC4's Level B at a frozen K.
3. **CC4's log gap clock is CC1's Gamma-mixed survival.**
   - |λ|^{a log(1+Δ/τ)} = (1 + Δ/τ)^{−α} with α = −a·log|λ| and β = τ. That is exactly the Laplace transform of a Gamma(α, τ) rate.
   - So a mode's log-modulus plays the role of the hazard posterior's shape. The two designs' power laws are one law, read either per item (evidence about rates) or per mode (spectrum).
4. **CC4's Level A is a lived time-component connection in CC5's sense.**
   - K(a) = Σ_jψ_j(a)K^{(j)} is a 0-form a_0 evaluated at the input point. CC4 writes it by RLS from prediction error; CC5 writes Γ by a fixed-η gradient step.
   - So CC5's lived half with an RLS/Kalman write is CC4 lifted from observables to group elements. That supplies CC5's missing precision (F4).
   - CC5's Ω − D is CB1's and CC1's J − R.
5. **CC6 and CC3 are two WFR-type flows on measures.**
   - CC6's (O) is balanced Fisher–Rao impulses (selection at arrivals) plus Wasserstein–Langevin transport of ∫ρE + ∫ρlogρ, with a non-gradient drift.
   - CC3 is the unbalanced HK JKO of a UOT functional without noise.
   - The reweigh/transport split is set per channel by κ_c in CC6, and by the HK length δ (rate δ⁻²) in CC3.
   - CC3's self-sustained clusters (W = κ − k) are a landscape written instantly by the state's own mass. CC6's wells are the same thing integrated slowly by occupation. With τ_n → 0 and V_M := −∫k dρ, CC6's landscape becomes CC3's W term.
6. **CC6 and CC1.**
   - Both use the Ma–Chen–Fox complete recipe. CC1's transition is OU at the innate law, one quadratic well per item. CC6's is a multi-well landscape.
   - CC6's (P2) is CC1's count step (online EM at 1/n).
   - CC6's κ = 1 arrival is CC1's update restricted to the present tick, and κ = 0 is CC1's predict.
   - CC6 has what CC1 lacks: **order between causes** (F^nc, P3). CC1's items have survival and return but no item-to-item transitions.
7. **CC4 and CC6.** PCCA+ on CC4's near-1 eigenfunctions gives CC6's wells. CC6's K_θ is the coarse Koopman operator on well indicators (a Markov state model). (P3) estimates it by Poisson likelihood, and CC4 would estimate it by RLS.

---

## 9. Strongest line, picks and slots for round CD

**Strongest operation: the factorial evidential filter (CC1 ⊕ CC2).** Per tick it is a learned transition followed by an exact or projected Bayes step, over additive, content-addressed items with clocks. Every one of its serious defects has a closed-form repair. It contains the modern linear-time layers as stated approximations and multi-head attention as its prior read.

**Two new fields add structure it lacks:**
- **CC4:** any-horizon reads by functional calculus, and spectral forgetting;
- **CC6:** order between causes through broken detailed balance, and metastable time scales.

**Picks:** most original **CC6**; boldest **CC5** (reasons in §1).

**Proposed slots for round CD (deepening):**

| Slot | Kind | Content | Must derive |
|---|---|---|---|
| CD1 | deepen (join) | **The factorial evidential filter as one operation.** CC1 with CC2's composition, depth and act, with the repairs: the VB tuple write; smoothed or Fisher-correct volatility (CC1 S1); the Gibbs-consistent interaction (CC1 S2); the one-sided or innate ν_0 (CC1 S3); Prop. 2 with return (m1) | per-tick descent of one free energy over items and tuples; what the joint filter can do that neither part can |
| CD2 | deepen (join) | **Operator-valued items.** Each EVF item carries an MNIW posterior over its own transition operator on a shared lift (CC4's Level A per item, Join 2), with spectral forgetting as the item's gate, horizon reads f(F_j) per item, and existence and clocks from CC1. This is a content-addressed mixture of Koopman operators (CC4 F7, CC4 L1). The CC4 S1 repairs apply | what a mixture of operators can represent that one operator cannot (episodic dynamics; the averaging limit L1); Prop. 4 per item; the unified power law (Join 3) |
| CD3 | deepen (join) | **Order between causes.** CC6's non-reciprocal coarse chain as the EVF's transition between items: item-to-item rates fitted by the Poisson likelihood of lived transitions, with an optional Kramers form, generalising CC1's scalar return rate R_θ. CC6's κ becomes the tempering between update and predict | that order needs broken detailed balance at the coarse level (the Stokes junction identity, CC6 m1); how depth (P1) relates to CC1's hazard posteriors; anticipation as the fixed point |
| CD4 | deepen (single) | **The lived connection with evidence.** CC5 with its write as an RLS/Kalman (invariant-EKF) step in 𝔯 (Join 4), the corrected composition (left dissipation or a first-order statement, CC5 S1), and the shear-aware stability and credit (CC5 S2) | what a second-order (law-writing) memory can do that a first-order one cannot, now with precision; the exact containment set |
| CD5 | deepen (single) | **The driven landscape, repaired and composed.** CC6 with κ restated (S1), per-well coarse switching with exact OU maps (S2), and a product of landscapes over learned subspaces for factorial composition (its §4 gap) | the lag identity for the product form; the time-scale spectrum (Kramers plus trap model) under composition |

I propose no slot for CC3 alone. Its useful contributions (the cone threshold for allocation, and the two separate marginal defects) are best tested as the existence and allocation geometry of CD1's items, once CC3 S1 and S2 are repaired. CD1 may take them up.

**Operator questions.** None that is genuinely new. Every design leaves behaviour over hours to days to extrapolation from minute-scale training:
- CC1's innate clock priors;
- CC4's c_θ;
- CC5's time component;
- CC6's Kramers inheritance.

Each design names that as the place where `own.time`, `ache.ages` and `mourn.drains` act. That is already the operator's question. I decide nothing.

---

## 10. Checks (/tmp/claude-0/cccc1/checks.py)

| Check | What | Result |
|---|---|---|
| E1 | CC1 Prop. 2(ii) with a return rate | 𝒢: 0.095 → 0.470; the bound gives −2·10⁻⁷ |
| E2 | CC1 (V) against the exact (Whittle) Fisher information about v | ratios 8423 (v = 0.01) and 306 (v = 0.1) |
| E3 | CC1 Cayley covariance step with a nonconvex Hessian | Q_d = −0.44, Σ⁻ = −0.30 |
| E4 | CC1 drift without J∇F^int: stationary covariance against the Gibbs one | 0.11 off; 10⁻¹⁶ with the term |
| E5 | CC1 Prop. 4 model generator for LegS | max Re λ = 8.0 (Q₀ = 0.2I); −0.77 (Q₀ = 60I) |
| E6 | CC1 predict with ν_0 > κ | κ: 2 → 3.2 |
| E7 | CC1 stretched-exponential illustration | 0.997, 0.93, 0.64, 0.21 (reproduced) |
| E8 | CC2 (A2) against the exact marginal under ambiguity | variance 0.50 against 1.50 |
| E9 | CC2 half-shrinkage formula on X8's design | 2.67 against 2 |
| E10 | CC3 single-particle steady mass, ε = 0.3 | m = 0.086, 1.0, 1.50 for w = 0.1, 1, 10 |
| E11 | CC3 unmatched mass kept after one JKO step of length Δt | 0.98, 1·10⁻³, 5·10⁻⁵ (0.1 s, 1 h, 1 d) |
| E12 | CC3 fixed-point sweeps for implicit transport | Δt·Lip = 2: −5.0 against 0.333 |
| E13 | CC4 VAMP-2 of a white-noise Hankel lift (w = 8) | 7.0 |
| E14 | CC4 online whitened residual under lift scaling | 3.33, 0.22, 0.0023 |
| E15 | CC4 RLS forgetting against Gated DeltaNet | mean kept, against mean decayed |
| E16 | CC4 fractional power with a negative eigenvalue | complex |
| E17 | CC4 slope from an uncentred G with mean subtraction | 1.70 against 0.50 |
| E18 | CC5 out-and-back Hom residual with dissipation | 0.70 (should be 0) |
| E19 | CC5 split-step DeltaNet write | √(1 − β) factor |
| E20 | CC5 norm of exp(ξ) with a Hom block | 7.0; transpose ≠ inverse |
| E21 | CC6 κ = 1 against a filter | variance 0.5 constant, against falling to 0.05 |
| E22 | CC6 Q-current flux across a junction ray | 5.646·10⁻³ against qπ(junction) = 5.645·10⁻³ |
| E23 | CC6 FDT sign | dℓ/dx = +e_c |
| E24 | CC6 coarse step against exact within-well relaxation | 0 against 0.95 kept |

**Sources.** All are as cited by the designers. Whittle's likelihood, the Shumway–Stoffer EM for process noise, and the comparison of non-reversible and reversible spectral gaps (Hwang, Hwang-Ma and Sheu) are from prior reading, not confirmed by search this round. My angle needed no new primary sources.
