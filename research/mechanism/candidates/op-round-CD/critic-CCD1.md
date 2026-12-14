# Critic CCD1 on round CD: mathematics and internal consistency (CD1–CD6)

Critic CCD1, round CD, 2026-12-14. Angle (00-brief.md): shapes, well-definedness, the claimed derivations and special cases re-derived, stability, and what is learned versus set.

I am bound by:
- problem-core-operation.md (the operator's decision of 2026-12-13);
- 00-brief.md of this round;
- critic-CCC1.md (its form), and the serious objections of critic-CCC1/2/3.md that each design had to answer;
- brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3.

I read all six designs and the designers' checks in /tmp/claude-0/cd1/ … /tmp/claude-0/cd6/. I did not edit them. I worked independently of CCD2 and CCD3 and did not read their files.

My computations are identity checks and counterexamples F1–F17 in /tmp/claude-0/ccd1/checks.py (output in results.txt; table in §10). None simulates behaviour; each checks one equation. Every objection carries a repair. Nothing was simulated, gated or benchmarked.

---

## 1. Summary verdicts

| | Fatal | Serious | Minor | Holds as claimed (re-derived) |
|---|---|---|---|---|
| **CD1** factorial evidential filter | 0 | **2**: (S1) Prop. 2 ("predict never raises whitened precision") fails twice: through the learned shared floor σ̌², and through (P2)'s own mean-uncertainty term, which breaks the invariant Σ̃ ⪯ I so that the lazy predictive sharpens as a gap lengthens (F1, F2); (S2) per-clock volatilities accrue the diagonal of a rank-one Fisher matrix, so each clock is certified with information that only identifies the sum (F3) | 6 | Prop. 1 (VB descent, with m5); Prop. 3(a,b); the forward-sensitivity information (Whittle-exact, C9 re-read); Prop. 6(a,c); Prop. 7(d)'s sign; Prop. 8 (with m4); Prop. 9; Prop. 10; the Lomax Laplace transform; Props. 11–12 (with one channel named); C4, C5 |
| **CD2** switching operator filter | 0 | **2**: (S1) the latent covariance step over fractional operational time is not PSD: a fractional power of a contraction need not contract (F5); (S2) of the separations M1–M3, M2 and M3 are dimension counts that a block-diagonal Gaussian filter meets (F6), and M1 is false for the generative model's own closed loop (F7b) | 5 | Prop. G (congruence; I agree); (Λ-Γ) per mode; (Loss)'s immunity to overlap and scale, and its CCA limit; Prop. A (a)–(d); Prop. U within the tick; the centring by Schur complement |
| **CD3** ordered evidential filter | 0 | **1**: (S1) the per-pair moment match (C1) does not preserve the row-shared world exposure b^w_i that (S), Prop. 1(b) and §4.1(b) rely on (F9) | 5 | the Hodge decomposition and its reversibility criterion; the age projection (exact without entrants); Prop. 1(b,c); the gap map's first-exit law; the Whittle closed form (W); the MLE-occupation identity; the prediction-increase bound; Prop. 2 as a citation |
| **CD4** estimated transport | 0 | **2**: (S1) P2's "frames return exactly" fails whenever the odd part is driven by warped time (a_0, the lived time column, time–space areas), which is the generic case because time never reverses (F10); (S2) the lived posterior's precision is not earned: (2.8) accumulates both Kronecker factors (overcount ×7.5 after 1000 ticks, F11), (2.10) is a similarity, not a congruence, and can raise information (F12), and the salience w ≥ 1 inflates evidence | 4 | P1; P3 (conditional on ‖C_k‖ ≤ c̄); P4; P6; P7 to first order; P8; P9; K1, K3 (as a limit), K4 |
| **CD5** driven intensity filter | 0 | **2**: (S1) Φ, and with it Prop. L, is defined on an absolutely continuous intensity; on the particle state ∫μ log μ = +∞, so the Lyapunov statement is about the mean-field law, not the state that is run; (S2) under the design's own Poisson (PHD) semantics, two bumps of mass ½ are not "one cause in one of two places" (F13) | 6 | δΦ/δμ; the reaction as Mielke's log-mean gradient flow; ∂Φ/∂b_m = Π^free_m − P_m; Prop. L for the intensity; the lag–evidence identity (exponent 2κ − 1 exact, the rest linear response); the PHD and Kalman limits (C5); the mass bound; the OU stationary covariance; the Kronecker-sum spectrum; Prop. W |
| **CD6** random clock | 0 | **1**: (S1) a stationary-increment Gamma activity has coefficient of variation (ζΔ)^{−1/2}: fitted to minute gaps it is nearly deterministic over a day and wildly bursty over a tick (F15), so the shared latent that is the design's reason for a clock (Props. 2b, 5) vanishes exactly over long absences | 4 | Prop. 1(a); (RC5) and Phillips' rule; Prop. 3 (Karamata) and its corollaries; Prop. 4; the barrier-posterior exponent (C8, re-derived); the CC1 reduction (ρ₁, ρ₂); the log-clock equivalence (C10); the discrete-subordination reads (C2); the ZI-GIG and Gamma EP projections |

No design names a situation or behaviour in its mechanism (CCD3's angle; I checked only that no term does).

**Picks (from my angle).**
- **Most original: CD6.** Prop. 4 is a real theorem-shaped statement: it locates exactly what minute-scale data cannot teach (an index and an atom per axis), and Prop. 3 makes "power law from inference" exact for any prior regularly varying at zero. Its one serious defect is a choice of activity law, repairable in one line.
- **Boldest: CD4.** It writes the law of change itself, as a posterior over a Lie-algebra-valued 1-form, and carries the law's uncertainty with the state (epistemic tangents) and through loops (holonomy variance). Its two serious defects are statements and an accumulation rule, not its core.

**Strongest operation: CD1 joined with CD3 and CD6**: a factorial filter of content-addressed items whose assignment is a non-reversible jump chain with conjugate rate posteriors, all of whose clocks are one subordination layer. CD2 joins it as operator-valued latents once its gap step uses an integer clock (CD6's discrete subordination). §8 gives the maps, §9 the slots.

---

## 2. CD1: the factorial evidential filter

### 2.1 Strongest form

One density, F(P) = −log Σ_J π(J | c) 𝒩(o; μ⁰ + Σ_h θ_{hJ_h}, W_J), serves prediction, self-read and act. One tick is:
- a predict made only of Markov kernels whose stationary laws are the items' birth priors (tilted by a frozen interaction gradient);
- one VB coordinate sweep over joint assignments on a beam and over contributions with exact rank-one cross-precision among co-selected items;
- an ADF test of the frailty clocks against the item's in-mixture likelihood ratio, and a volatility step that accrues the exact observed information of the item's own innovations by forward sensitivities.

It contains multi-head attention as its key-only prior read, the Mesa step on each latent, and backfitting as the write's fixed point. Its claim, re-centred, is a content-addressed mixture of competing Gaussian filters that also add across heads, with existence and certainty only earned.

### 2.2 Re-derivation audit

- **Prop. 1 (descent within the tick): holds, with m5.** Merges enlarge the family, so feasibility is kept. The beam step maximises the ELBO on B. The variance blocks are conjugate.
- **(U-θ) for one tuple equals CC2's (A1): holds.** The rank-one Hessian 11ᵀ/W is exact, and the marginals are the Schur complement (C5 re-read).
- **Prop. 2: fails as stated** (S1).
  - The spectral argument itself is right: for D̃ ⪰ 0 and ‖R‖ ≤ 1, the sorted eigenvalues of RD̃R are dominated by those of D̃ (it is (D̃^{1/2}R)ᵀ(D̃^{1/2}R), whose spectrum is that of D̃^{1/2}R²D̃^{1/2} ⪯ D̃).
  - What fails is the invariant it assumes and the units it whitens in.
- **Prop. 3: (a) and (b) hold.** GΛ_∞⁻¹ + Λ_∞⁻¹Gᵀ + Q = J + Jᵀ = 0. Q_d ⪰ 0 because F^int's Hessian never enters G.
  - (c) holds as a statement about fixed points. It is not reached over a gap (m1, F4).
- **The volatility step (V): holds as Fisher scoring.**
  - I re-read C9: it computes ½(T′/T)² + ε′²/T with derivatives of the Riccati recursion. That is the prediction-error-decomposition information (Harvey's form), so 40.27 against Whittle's 39.53 is sampling error.
  - In log-v units IG(a, b) has curvature a at its mode, so a += I and b += v̂(I + s) is one Newton step with accumulated information. Correct.
  - Units, stated: 39.5 per tick is information about v. What a counts is information about log v, (v̂)²·39.5 ≈ 0.004 per tick at v = 0.01, about 71 in 30 minutes. That is still ample. §4.6's "7·10⁵" is in v units.
- **Prop. 6(a) (k² is the single-slice missing-information share): holds.** (c) (smoothed slices undercount the information but give the score by Fisher's identity) holds, and it is a useful correction of CCC1's own wording.
- **Prop. 7(d): holds.** Conditioning on an ending conditions on a collider of the clock rates, so the ended branch has negative cross-covariance. The sign is right.
- **Prop. 8: holds, with m4.**
- **The Lomax Laplace transform: holds.** u = 1 + t/β gives sβe^{sβ}E_α(sβ).
- **The horizon read ψ_hj(s): the content part holds.** s∫e^{−(s+Γ)t}φ dt = (s/(s + Γ))L^φ(s + Γ). The latent part does not carry the survival (m2).
- **Prop. 10: holds** (Picard is exact after at most T sweeps for a causal map).
- **Props. 11–12: hold, with one channel to state.** The write reads only (predicted state, P^s, c^w). But at χ = 1 the self-read's pooled read-out enters c^w, which sets the write keys and the upper write gates. So "only where real evidence is filed" is right, provided the key-likelihood clock ϖ² is also computed from c^w. Otherwise a ω = 0 read moves opportunity exposure and hence the frailty test. State which context ϖ² reads.

### 2.3 Objections and repairs

**S1 (serious). Prop. 2 fails twice: through the learned floor, and through (P2)'s own mean-uncertainty term.**
- (a) **The floor.** (P2)'s stationary variance is σ̌²_c/ν_hj, in units of the shared floor (§12, "drift in units of the shared floor"). σ̌²_c is a VB posterior that keeps moving with evidence from every item.
  - An item born at precision equal to its prior and never touched again sharpens when the floor estimate falls. F1: born at σ̌² = 1, the floor falls to 0.5, and one predict with ρ₁² = ½ takes the variance from 1 to 0.75 (precision 1 → 1.33).
  - That is certainty about θ_hj from evidence about other items' noise. It is exactly the class of failure CCC1 S3 named (a learned quantity re-evaluated after birth).
- (b) **The mean-uncertainty term.** The invariant "Σ̃ ⪯ I is kept by every step" is false: (P2) adds diag(ρ₂ − ρ₁²)(μ − m*)², which is positive and can exceed 1 − ρ₁².
  - Because predict is lazy, computed once from the last update, the whitened predictive variance as a function of the gap is RΣ̃R + (1 − R²) + (ρ₂ − ρ₁²)d². This rises above 1 and then falls back to 1.
  - F2 (IG(3, 0.6), d² = 9): 1.03, 1.18, 1.33, 1.30, 1.06, 1.00 at gaps 0.5, 2, 5, 10, 30, 100. Between gaps 5 and 100 the item's precision rises with no evidence.
  - This is honest Bayes: the spread due to unknown reversion speed is first created and then resolved as every speed reaches m*. KL(q⁻ ‖ p_0) still falls. But the eigenvalue statement of Prop. 2 and the invariant are wrong.
- **Repair** (both keep the core):
  - freeze the floor into the item's prior at birth, s²_hj := σ̌²_c(birth)/ν_hj, exactly as ν was frozen. Or use max(σ̌²_now, σ̌²_birth)/ν, so that a falling floor can only widen;
  - restate Prop. 2 in the form that holds: "predict never increases KL(q ‖ p_0) beyond the information already present". Or, if the eigenvalue form is wanted, carry the mean-uncertainty term as max over the elapsed interval (a running maximum of the lazy predictive variance since the last update). That is monotone by construction, and it errs only toward doubt.

**S2 (serious). Clock volatilities are certified separately with information that identifies only their sum.**
- The drift rate is Γ dt = Σ_k(½ν v^k + λ^k) dΔ^k. During the ticks on which an item is updated it is selected because its key matches, so ϖ² ≈ 1 and dΔ¹ = dΔ².
- The forward sensitivities ∂/∂v¹ and ∂/∂v² are then equal. The Fisher matrix is I₀11ᵀ, of rank one.
- (V) accrues a^{v,1} += I₀ and a^{v,2} += I₀. Both clocks are certified, and the score moves both, so the Newton step on the sum is doubled.
- F3 (v¹ = v² = 0.005): per-tick Fisher matrix [[39.67, 39.67], [39.67, 39.67]], determinant 0. The information along (1, −1) is 0.
- "Certainty about drift is earned at the rate the data supply it, no faster" (§3.6) fails for the split between clocks. The split is identified only by the rare stretches where ϖ² departs from 1 (contact with the key absent, or gaps). §11's "world vs opportunity" readings then rest on unearned certainty.
- CD3 states the same diagonal drop as a limit (§3.5). CD1 does not.
- **Repair.** Accrue the K_c × K_c observed information matrix I_t (the same sensitivities give its off-diagonal entries). Carry a joint posterior on u = log v: either a Gaussian in log v with full precision Σ_t I_t, which is the Laplace form of the same IG, or the IG product updated only along I_t's eigen-directions. The cheapest alternative: split the tick's information between clocks by their drift shares w_k = v̂^kΔ^k/Σ_l v̂^lΔ^l, so that Σ_k Δa^k = I₀. That is conservative, and the scores then give a Gauss–Seidel step on the sum.

**Minor objections:**
- **m1. Prop. 3(c) is not reached over a gap.** The gradient is frozen at the start of the tick, and a gap is one lazy step. With R → 0 the mean jumps to m⁰ − Λ⁻¹∇F^int(μ_old), one fixed-point iterate. It diverges when ‖Λ⁻¹H_F‖ > 1, even for convex F^int. F4 (Λ = 1, H_F = 1.5): 1, −0.5, 1.75, −1.63, 3.44, … against the critical point 0.4.
  - Repair: put the interaction in m* by a proximal step, m* = argmin ½‖m − m⁰‖²_Λ + F^int(m) (a few inner iterations, or one Newton step on the convexified part). It is stable for any gap and still uses no Hessian in the covariance.
- **m2. The horizon act.** The latent term A_b s(sI − G)⁻¹(ẑ − m*_z) omits the survival φ(t) that the content term carries. An ended item's latent still pulls the act.
  - Use s∫e^{−st}φ(t)e^{Gt}dt (a quadrature per mode, the same one used for K_c > 1), and give V^b_{J,k}(s).
  - s_k is calibrated on discounted futures truncated at the 600-tick window. Horizons longer than about a minute cannot be calibrated, so Prop. 13(d)'s "minutes" needs a censored likelihood for the truncated tail.
- **m3. ϖ with masks.** ϖ² = exp(−½Σπ_cλ̄(k − μ̄)²) equals 1 when π_c = 0. So if key channels can be masked, a fully silent stretch makes every item maximally "testable", the opposite of CC1's stated intent ("ϖ ≈ 0 in a gap"). State that key coordinates are never masked (keys come from context), or use ϖ = π̄_K·exp(…).
- **m4. Prop. 8(b) compares under unequal access.** The mixture uses o_A in its responsibilities, while the Gaussian layer's maps are forbidden to read o_A. A selective Gaussian layer whose gain reads o_A (Mamba-type) is not affine in o_A. The separation that survives: at equal access, the mixture's completion is a softmax-gated sum of affine experts, while a single Gaussian conditioning is one affine map.
- **m5. Prop. 1's θ-step is the collapsed step.** It uses W_J = σ̌² + Στ̌², which integrates e out given plug-in precisions. Under the stated factorisation q(θ)q(e, ε | J) the coordinate step would use the residual o − E[e | J] at noise σ̌². Both have the same fixed point, but the per-step descent is that of the collapsed bound (the KL-corrected bound). State it so.
- **m6.** The IG plug-in harmonic means, the (P2) projection and the split are all correctly named as projections. No change needed beyond S1.

### 2.4 Learned versus set

The classification is honest, with two corrections:
- σ̌² is state that sets the items' stationary variance, so it acts as a learned prior after birth (S1);
- ϖ² depends on which context computes the key (m3; §2.2).

K_comp, k, m and the sweeps are inference budgets, correctly not time constants. T_prop is a learning hyperparameter that changes which items get gradient; that is stated.

---

## 3. CD2: the switching operator filter

### 3.1 Strongest form

Each item is an MNIW posterior over its own bilinear operator on a shared lift, with a key, frailty existence, a Gamma operational clock and a conditional latent. One tick is:
- a gate that tempers each item's evidence along the item's own centred, command-modulated canonical directions. It is Loewner-decreasing and bounded by an innate prior;
- IMM mixing and responsibilities scored by the matrix-t transition likelihood;
- CC1's existence test;
- a VB (RLS) step on the assigned law.

Horizon reads are Gamma-subordinated functions of each law, the act is information-form planning inside each law with commitment across laws, and the loss is the prediction-error decomposition on raw targets.

### 3.2 Re-derivation audit

- **Prop. G: holds.** E^c⁻ = (E^c)^{1/2}VΓ²Vᵀ(E^c)^{1/2} is a congruence of VΓ²Vᵀ ⪯ I by the matrix's own square root, so E^c⁻ ⪯ E^c. T_j preserves the order, and Λ_0 is added to both sides. The null space of E stays at the prior.
  - This is the right form of canonical forgetting. CD4's (2.10) is not (§5, S2).
- **(Λ-Γ): holds.** E e^{−ρz} = (1 + z/β)^{−α} for Re z ≥ 0, with z = Δ(s − iω).
  - The tail exponent is α for every mode. The onset is β/|s − iω|, not β/s (trivial).
- **(Loss): holds.** The raw targets z_{t+1} share no sample with the input window. The scale of P_h is absorbed by C. The Gaussian single-item gain is −½Σlog(1 − s²), Bach and Jordan's probabilistic-CCA mutual information (J5).
  - One gap: if μ_m puts mass near τ = 0, z̄^μ contains z_t (m4).
- **Prop. A: holds** (satiation, information form, commitment as a draw, gauge invariance for the posterior mean).
- **Prop. U: holds within the tick** at fixed r and latents. The IMM mixing step is a moment merge, not a coordinate step; that is stated.
- **The latent covariance step (L): fails for fractional operational time** (S1).
- **M1–M3: overstated** (S2).
- **"Exactness of laziness" for (G): fails** (m1).

### 3.3 Objections and repairs

**S1 (serious). The latent covariance step over fractional operational time is not PSD.**
- (L) uses K̄^τ with τ = τ^lived + ρΔ^un, continuous. The claim is "PSD because κ(K̄) is a contraction in the stationary metric".
- That holds for integer τ, since Σ* − K̄^nΣ*K̄^{nᵀ} = Σ_{k<n}K̄^kR̂K̄^{kᵀ}. It fails for fractional τ: a fractional power of a non-normal contraction need not contract.
- F5: K̃ = [[0.1, 0.9], [0, 0.1]] has ‖K̃‖ = 0.91, and Σ* = I is stationary (R = I − K̃K̃ᵀ ⪰ 0). Yet:
  - ‖K̃^{1/2}‖ = 1.49, and I − K̃^{1/2}K̃^{1/2ᵀ} has eigenvalue −1.22;
  - at τ = 0.05 the eigenvalue is still −0.24;
  - averaged over a Gamma clock (α = β = 2, Δ = 0.3), I − E[K̃^τK̃^{τᵀ}] has eigenvalue −0.89.
- So a precise conditional latent gets a negative covariance after a short unlived stretch. The generator log K̃ has an indefinite symmetric part: it is "stable" in spectrum but not dissipative in the stationary metric. This is CCC1's E3 failure (CC1 S2(b)) arriving by another door, and the design's answer to it ("cannot occur") does not hold.
- **Repair (keeps the core, and is closed form).** Make the operational clock integer-valued: N ~ Poisson(ρΔ^un/h) with ρ ~ Gamma, i.e. a Gamma-mixed Poisson (negative-binomial) clock, which is CD6's discrete subordination.
  - Then E[K̄^N] = (I + (ρ̄-scale)(I − K̄))^{−α}: a matrix function of I − K̄ alone, with no logarithm and no fractional power. The second moment E[K̄^N X K̄^{Nᵀ}] is a mixture of integer-power congruences, hence PSD and stationarity-preserving for every θ.
  - F5 checks it: min eigenvalue +0.44 for the same K̃.
  - The power law survives: the tail is still (Δ)^{−α}, from the Gamma.
  - The same move fixes the horizon reads' branch problems, which CD2 handles by the real-part rule.

**S2 (serious). Of the separations M1–M3, only M1 is a class separation, and M1 is false for the model's own closed loop.**
- **M2 (non-semigroup two-step).** Σ_j r_jK_j²u ≠ (Σ_j r_jK_j)²u is true, but a single linear-Gaussian model with a block-diagonal latent x = (x₁, …, x_N), A = diag(K_j), observation C = [r₁I … r_NI] and x₀ = (u, …, u) predicts exactly Σ_j r_jK_j²u. F6: (0.502, 0.239) both ways.
  - The semigroup property of one Gaussian filter holds in its latent, not in observed coordinates. So M2 is a statement about state dimension (d_s against N·d_s), not about class.
  - The separation that survives is that the mixture updates r multiplicatively by the next observation. Its conditional E[u_{t+2} | u_t, u_{t+1}] is a softmax-gated, non-affine function of u_{t+1}, while any Gaussian filter's is affine. That is CD1's Prop. 8(b), and it should be stated that way.
- **M3 (content-local spectra)** is likewise "not the spectrum of any single d_s-dimensional law". An N·d_s-dimensional law has it. The class part is again the multiplicative, history-dependent weighting.
- **M1 (a single law cannot carry two isolated attractors)** holds for the open-loop law at a fixed command. But the generative model couples the law to its habit, a = Lū, and x = ψ(a) ⊗ ū is then quadratic in ū.
  - A quadratic map can be bistable. F7b: the discrete competitive Lotka–Volterra map, which is of exactly this form (two command coordinates, ℓ_i = e_i), converges to (1, 0) or (0, 1) from (0.6, 0.4) or (0.4, 0.6).
  - The operation's horizon reads do linearise the habit (the frozen-habit K̄_{j,t}), so M1 holds for what the operation computes, not for its model.
- **Repair.** Restate:
  - M1: "for the operation's linearised reads and for each law at fixed command";
  - M2 and M3: "at equal state dimension; the class separation is the multiplicative, observation-dependent reweighting of laws";
  - and add, as a positive capacity, that each law with feedback is already quadratic, so one item can hold bistability that the frozen-habit read cannot show. That is a reason to compute horizon reads by a short closed-loop rollout when feedback is strong (§9 F4).

**Minor objections:**
- **m1. (G) is not a semigroup, so laziness is not exact.** After tempering, the canonical directions V change, both because (E^c⁻/ν⁻)^{1/2} is not a congruence of (E^c/ν)^{1/2} and because the posterior K moves toward M_0.
  - So two half-steps differ from one full step. F8: max difference 0.56 in E for q(s) = 3s².
  - The result therefore depends on the refresh period k and on how often an item is touched: a hidden numerical time constant, the CCC1 CC6-S2 pattern.
  - Repair: either define the gate as the continuous flow dE/dτ = −v·sym(E^{1/2}Vq(S)VᵀE^{1/2}) and integrate it lazily (a matrix ODE, cheap for d_x ≈ 150), or freeze V at the last update and say that laziness is exact for the frozen-basis gate.
- **m2. (V) for v.** The information about log v of a d_y-dimensional innovation with common scaling is ½d_yκ², not ½κ². The step is consistent (the Newton ratio is unchanged), but certainty is undercounted by d_y. That is the safe direction, and stated.
  - Note also that (G) is not a Markov kernel, so "v's posterior" is a quasi-likelihood on a steady-state assumption. Say so.
- **m3. Ψ_0 = ψ_0·diag(running second moment of y)** is state-dependent. "The innate prior is a population constant" (§4.1) holds for M_0 and Λ_0, not for Ψ_0. This does not affect Prop. G, which is about Λ.
- **m4.** The horizon target z̄^μ = Σ_τ μ(τ)z_{t+τ} must exclude τ = 0, or it scores a copy of an input. Use τ ≥ 1.
- **m5.** The per-mode formula in Schur form needs the Schur–Parlett divided differences for (near-)defective blocks, like F5's Jordan block. Stated in §3.7 for the reads, but not for (L).

---

## 4. CD3: the ordered evidential filter

### 4.1 Strongest form

CC1's item filters, whose assignment is a continuous-time jump chain among items. Each ordered pair carries Gamma posteriors on a world-clock rate and on a destination-opportunity rate. The forward message is the HMM forward recursion on content-addressed states. Each row is tested by an inclusive-KL projection on the two-slice posterior of the move the tick made her take, and it is the identity on uninformative ticks. Ages make the dwell telescope to the Lomax law. Order is a posterior over cycle affinities, and the log-rates decompose uniquely into barrier, depth and drive, which is CC6's landscape read at the chain level.

### 4.2 Re-derivation audit

- **The Hodge decomposition: holds.**
  - The antisymmetric part of ℓ is ½(E_i − E_j) + w_ij, with w divergence-free (the curl plus harmonic part of the graph Hodge split). E is fixed up to one constant per connected component of the bidirectional graph (say so).
  - Then B = ½(E_i + E_j) − ½(ℓ_ij + ℓ_ji).
  - Kolmogorov's criterion gives: reversible iff the antisymmetric part is a gradient iff w = 0.
  - In the reversible case π_iγ_ij = π_jγ_ji gives π_i ∝ e^{−E_i}, with depth −E_i.
- **The age projection (P-age): holds.** It matches the next tick's mean hazard A/(b + e′) as a harmonic mixture, and with no entrants e′ = e + h, so the Lomax ratios telescope exactly (J1 re-read).
- **Prop. 1(a): holds to first order in h.** The branch weights use T_ij = (1 − S_i)p_ij with posterior-mean shares. The branch posteriors use the likelihood κ_ij h e^{−Σκh}. The law of total probability then holds up to O(h²) (m1).
- **Prop. 1(b), (c): hold** (telescoping; Gamma–Poisson for a jump process).
- **§4.1(b) (CC1's hazard as the lumped chain's Gamma): holds only while the row's world rates share one rate parameter b^w_i.** The test does not preserve that (S1).
- **The gap map: holds as a first-exit law.** exp(−Δc_iγ̄_i) = (1 + Δ/(b + e))^{−A}, and diag(c)Γ̄ is a valid generator.
- **(W): holds.** ∫dω/(A − B cos ω)² = 2πA/(A² − B²)^{3/2}, with A = q + 2s², B = 2s², gives the stated form (J5 at 39.53).
- **§4.5 (the MLE generator's stationary law is the occupation, up to 1/T): holds** (flux balance).
- **§4.7 (the bound): holds.** −hΣα_iγ_ij(L̃_j − L̃_i)/ΣαL̃, with the L̃_j terms dropped.
- **Weiss 1975 and the ARMA time-reversibility argument: hold.**

### 4.3 Objections and repairs

**S1 (serious). The per-pair moment match does not preserve the row-shared exposure.**
- The row stores one world exposure b^w_i shared by all destinations (§1: "the exposure b^w_i is the source's"), and three things depend on it:
  - (S)'s stay factor uses the single shape A^w_i + a^⊥_i at rate b^w_i;
  - Prop. 1(b) telescopes with it;
  - §4.1(b)'s "sum of Gammas with a common rate parameter, hence Gamma exactly" needs it.
- But (C1) projects each pair separately. For the pair credited with probability w, every branch has the same rate B, and the mixture (1 − w)Gamma(a, B) + w·Gamma(a + 1, B) projects to rate parameter B(a + w)/(a + 2w − w²) ≠ B. F9: 4.58 against the row's 5.0 at a = 2, w = 0.3. Uncredited pairs keep B.
- So after one partial test the row has several rate parameters, and the bookkeeping "b ← b_new, e ← …" has no single b to write. Each of the three statements above then becomes an approximation of unknown sign.
- **Repair (exact, and cheaper).** Parametrise each row's world part by the Gamma–Dirichlet decomposition that §4.1(b) already names:
  - the total exit rate κ^w_{i·} ~ Gamma(A_i, B_i);
  - the destination shares ~ Dirichlet(a_{i·}), independent under the prior.
  - The two-slice branches are then "stayed": (A, B + e + h), shares unchanged; and "moved to j": (A + 1, B + e + h), shares a + e_j.
  - Project the total by matching two moments (one shared B kept by construction), and the shares by Minka's Dirichlet moment match.
  - Independence of total and shares is preserved, (S) and §4.1(b) become exact again, and the opportunity pairs (own b^o_ij) stay per-pair as now.

**Minor objections:**
- **m1.** Prop. 1(a): write "to first order in h". Or compute T from the same per-tick likelihood used in the branch posteriors, κ_ij h e^{−Σκh} integrated against the Gamma, which makes it exact.
- **m2. Order as a posterior: which chain?**
  - The affinity is computed from E[log γ] = ψ(a) − log b. The predictive chain uses log E[γ] = log a − log b. They differ by ψ(a) − log a, which depends on the counts, so the posterior-mean affinity can vanish while the chain that predicts is non-reversible, and vice versa.
  - With two clocks, γ = κ^w + κ^oϖ_j(t) is time-varying, and E[log γ] of a sum of Gammas is not closed form.
  - Repair: define order on the world-clock generator (or at a stated reference ϖ = 1); report both the posterior of 𝔄 (by quadrature over the two Gammas) and the affinity of the predictive chain; and, with the S1 repair, use the Dirichlet shares for the affinity's destination part.
- **m3. Ages after a gap.** (Gap) moves the message but does not update e_i. Mass that stayed through the gap must enter the next tick with age e + Δ, or the post-gap stay probability forgets that surviving the gap was evidence (the J1 defect, inside the gap). Apply (P-age) with h = Δ on the stay share.
- **m4. ϖ ≈ 0 in a gap** depends on the key coordinates not being masked (as CD1 m3). Also, the two-clock volatility cross-information is dropped (stated). CD1 S2's repair applies.
- **m5. Hodge on sparse lists.** Only pairs listed both ways enter ℓ. One-way pairs and remainder moves (κ^⊥β_j) are outside the decomposition, so "reversible iff w = 0" is about the listed subgraph. State it, or include remainder rates as edges.

---

## 5. CD4: estimated transport

### 5.1 Strongest form

The state G = [[A, 0], [B, Ỹ]] is acted on by right products of transports. The connection's drive is split by parity under path reversal:
- odd drives rotate the key and value frames in SO(n_k) × SO(n_v);
- unsigned drives (warped time, Finsler length) perform an exactly integrated write-and-erase on the content.

The lived half of the connection is a matrix-normal posterior over a 1-form keyed by place ⊗ stretch, written by a Kronecker Kalman step and forgotten along its own regression's canonical spectrum. Its uncertainty is carried with the state by epistemic tangents. P1 explains why content must be unsigned, P3 gives an invariant ball for every tick length, and P7 gives a variance for lived holonomy.

### 5.2 Re-derivation audit

- **P1: holds** (one line). It is correctly framed as a no-go for exact cancellation of signed content under causal forgetting, and the left-dissipation consequence is right.
- **P2: holds only without time-driven rotation** (S1). R J₁ R⁻¹ = [[R^k e^{−M₁}R^{k−1}, 0], [R^vC₁φ(M₁)R^{k−1}, I]] is correct algebra (K4).
- **P3: holds, conditional on ‖C_k‖ ≤ c̄.**
  - ‖CP⁻¹(I − e^{−sP})‖ ≤ ‖C‖ max_{p≥δ}(1 − e^{−sp})/p = ‖C‖(1 − e^{−sδ})/δ, because (1 − e^{−sp})/p decreases in p. The rest is the geometric bound.
  - The lived δC is not bounded by structure (m1).
- **P4: holds** (orthogonal times contraction; the geometric sum for the frame credit).
- **P5: holds, with labels (m2).** DeltaNet: P = −log(1 − β)kkᵀ, P⁺ = kkᵀ/(−log(1 − β)), so CP⁺(βkkᵀ) = βvkᵀ, with no √(1 − β). But this needs δ_min → 0, outside P3.
- **P6 and P7 (first order, linear in Θ): hold.**
- **P8: holds.** The Kalman gain with prior covariance ηI is ηHᵀ(ηHHᵀ + S)⁻¹, which is −η∇ℓ for small η.
- **P9: holds.** Odd features flip sign (K8, with c = 0). The kernel dual is right.
- **(2.8)–(2.9): not the stated filter** (S2).

### 5.3 Objections and repairs

**S1 (serious). P2's "frames return exactly" fails whenever the odd part is driven by warped time, and time never reverses.**
- The odd generator is ξ_k = c_ka^θ_0(p) + Σλ^{(1)}_ja^θ_j(p) + areas + a^M_k. The lived odd features are σ^odd = (c, Π_σλ^{(1)}): time is in the odd part's drive by design ("it is also driven by the warped time increment c, which is never reversed").
- On a spatial retrace, time still runs forward. So ξ_back = c a_0 − Σλa_j + (time–space areas that do not flip) ≠ −ξ_out, and R_back R_out ≠ I.
- F10 (so(3), c = λ = 1): ‖R_outR_back − I‖ = 0.99 with a_0 ≠ 0, and 2·10⁻¹⁶ with a_0 = 0. K8 checked the sign flip with the time column absent.
- Since a_0(p) is what gives "clocks that depend on content" (§3), this is the generic case. P2, the design's answer to CCC1 S1 and CCC3 S2, holds only for the spatial part.
- **Repair (a statement, plus one structural option).**
  - State P2 as: "the frames return up to the rotation that the elapsed time drove, exp(2c ā_0 + O(cλ)) by BCH". Retrace restores spatial addressing, while time's own rotation is kept, like the erasure. That is arguably the right semantics.
  - If exact spatial return is wanted, factor the time-driven rotation as a separate left factor that commutes with nothing it should not touch. Or restrict a_0 and the lived time column to the centraliser of the spatial generators, which is costly in expressivity. I recommend the statement.
  - Either way, remove the time–space Lévy areas from "odd" in the parity table: they are odd only under joint reversal of time and space.

**S2 (serious). The lived posterior's precision is not earned. Three separate defects.**
- (a) **Double accumulation.** (2.8) updates both Kronecker factors, Λ_x += xxᵀ and Λ_g += (w/n̄_x)HᵀS⁻¹H. The precision of vec Θ is then Λ_g ⊗ Λ_x, which grows like (Σ1/n̄_k)·k ≈ k log k instead of k.
  - F11 (scalar, H = S = x = 1): ratios to the exact precision of 1.50, 3.02, 5.20 and 7.49 at k = 1, 10, 100 and 1000.
  - The mean step (2.9) carries Λ_g⁻¹, so the gain shrinks like 1/(k log k). The law hardens faster than the evidence, which contradicts P10.
  - K9 checked RLS with Λ_g fixed, which is the exact case. It did not check (2.8).
  - Repair: exactness for a fixed H requires Λ_g fixed at HᵀS⁻¹H. With varying H use K-FAC's averaging: Λ_g := Λ_{g,0} + mean_k(HᵀS⁻¹H) (a running average, not a sum), Λ_x := Λ_{x,0} + Σxxᵀ. Then the product grows like k.
- (b) **Forgetting can raise information.** (2.10) applies T⁻ᵀ(·)T⁻¹ with T⁻¹ = S_xx^{−1/2}VD VᵀS_xx^{1/2}, D ⪯ I. That is a similarity of a contraction, and it is a congruence of Λ_x − Λ_0 by a contraction only if S_xx ∝ Λ_x − Λ_{x,0}.
  - The running centred, exponentially weighted S_xx is not the uncentred accumulated information (restricted, besides, to the SIFt span).
  - F12: over 2000 random draws, λ_min((Λ − Λ_0) − forgotten) reaches −19.5. "Forgetting" then creates certainty in some directions.
  - Repair: CD2's Prop. G form. Take the canonical directions in the metric of the information itself: (Λ_x − Λ_0)^{1/2}VΓ²Vᵀ(Λ_x − Λ_0)^{1/2}, with V from the canonical correlations computed in that whitening. That is Loewner-decreasing for every θ.
- (c) **Salience inflates evidence.** w_k = 1 + h_θ ≥ 1 multiplies the likelihood precision, so under a deficit one observation counts as several. CD2 (§3.8) states exactly why this breaks earned certainty and uses w ≤ 1.
  - (2.7) makes it a model assumption ("observations under deficit are more precise"), which is not true of the world.
  - Repair: salience as tempering of what is not need-relevant, w ∈ (0, 1], equal to 1 at satiation. The "needs select what is remembered" effect is kept as relative weighting.

**Minor objections:**
- **m1. P3 needs ‖C_k‖ ≤ c̄ for the lived δC_k = Σz_cv_cw_cᵀ**, where z = Θ̂x is unbounded. Squash the lived content correction (c̄·tanh of its norm, per unit s), or bound it through Λ_{g,0}. Then P3 holds for every θ and every experience.
- **m2. P5's labels.** DeltaNet is contained as δ_min → 0, outside P3's regime (consistent with K6, but "exact" in the table should read "limit").
  - SLiCE with skew plus a contraction is contained only if SLiCE's step is the Lie–Trotter product exp(ξ)exp(𝔚), not exp(ξ + 𝔚).
  - Chevyrev–Lyons' characterisation uses unitary developments of all dimensions, so a fixed n_k does not characterise.
- **m3.** The hierarchical contraction for L ≥ 2 needs the base of layer ℓ (which reads r^{ℓ−1}) to be Lipschitz in the lower state, with a constant inside the margin e^{−sδ_min}. State that condition.
- **m4.** The gap is one tick with exact J. But the lived write after a gap uses the one-step Jacobian H_k of a day-long transport, which is a linearisation far from its range. Temper the gap's lived write by the epistemic variance, or skip it (a switch's place, `own.time`, which §13 already names).

---

## 6. CD5: the driven intensity filter

### 6.1 Strongest form

An unnormalised intensity of causes on a latent space moves on a plastic, factorial, metastable landscape with circulation, a non-reciprocal drive and log-mean birth–death reaction. Arrivals apply a PHD intensity factor, split by a per-channel share κ into accumulated selection and a held potential that must be traversed during the item's validity. One functional Φ(μ, M) is descended by transport, reaction and landscape plasticity alike. At κ = 1 the operation is a PHD filter with the landscape as motion model and birth prior, and with one cause it is Kalman.

### 6.2 Re-derivation audit

- **δΦ/δμ = log(μ/π_W): holds.**
- **The reaction as a gradient flow: holds.** −γΛ_log(μ, π_W)·log(μ/π_W) = γ(π_W − μ), and dΦ/dt = ∫γ(log μ − log π_W)(π_W − μ) ≤ 0 (C2).
- **∂Φ/∂b_m = Π^free_m − P_m: holds.** ∂V/∂b_m = −r̃_m. The negative phase comes from λ∫e^{−E}.
- **Prop. L: holds for the intensity** (transport with the Q form vanishing; symmetric W; a PD preconditioner for plasticity). On the particle state it does not hold (S1).
- **The lag–evidence identity: holds.** μ × Γ^κ and π_W × Γ^{1−κ} give ψ × Γ^{2κ−1} exactly at an arrival. (So at κ = ½ an arrival leaves ψ unchanged and all of it is displacement of the equilibrium: a nice reading.) The decomposition into absorbed and unabsorbed parts is linear response, and it is labelled "≈".
- **κ = 1 as PHD, and one cause as Kalman: hold** (C5: 0.25, 0.167, 0.125 = 0.5/(1 + n)). The PHD claim needs one caveat: with W ≠ 0 the predict is McKean–Vlasov, which leaves the Poisson closure (m5).
- **The mass bound: holds.** x^κ ≤ 1 + κ(x − 1) gives a gain of at most κ(A − ∫pμ).
- **The OU stationary covariance: holds.** (D + Q)HH⁻¹ + H⁻¹H(D + Q)ᵀ = 2D.
- **§3.4 (Kronecker sum, exponents add): holds**, with W = 0 added to its conditions (m3).
- **Prop. W: holds** (u, v and the gain vanish at δ = 0; the unsigned gain is symmetric under relief and aggravation).

### 6.3 Objections and repairs

**S1 (serious). Φ is not defined on the state that is run, so the joint Lyapunov function is about the mean-field law.**
- The state is μ = Σ_i m_iδ_{z_i} with Langevin noise on each particle. For an atomic measure ∫μ log μ = +∞, so Φ(μ, M) is infinite. Along the particle dynamics nothing descends deterministically: the noise moves particles up the energy.
- Prop. L's proof uses the PDE (G), which is the law of an infinite particle system. The plasticity statistics P_m = ∫r̃ dμ used in (P1)–(P2) are particle estimates, so the plasticity step is a stochastic approximation to the gradient, not the gradient.
- So §0's "a joint Lyapunov function of the particle–landscape state" is not true as written. What holds is Lyapunov for the intensity–landscape pair in the mean-field limit. The brief's request was for the joint particle–landscape state.
- **Repair (each keeps the core).** Either:
  - state Prop. L for the McKean–Vlasov intensity, and for N particles use the N-particle free energy of the joint particle law (the standard Lyapunov function for an interacting Langevin system with symmetric W), whose dissipation is the same expression in expectation; or
  - replace the Langevin noise by a deterministic blob or kernel regularisation of the entropy (Φ_ε with μ ∗ K_ε inside the logarithm; Carrillo, Craig and Patacchini's blob method for diffusion, from prior reading). Then Φ_ε is defined on particles and decreases exactly along the deterministic particle ODE plus the deterministic mass reaction, and plasticity reads the same smoothed P_m. That gives a true Lyapunov function of the state that is run.

**S2 (serious). The Poisson semantics cannot represent one cause in one of two places.**
- §5 claims "Two bumps of mass ½ are one cause in one of two places" (hypotheses), as against two bumps of mass 1 (parts). But the design's semantics is the Poisson process with intensity μ (§3.1, the PHD closure).
- Under it two bumps of ½ are two independent Poisson(½) counts. F13: P(both occupied) = 0.155, P(none) = 0.368. An exclusive single cause has 0 and 0.
- So the intensity holds an expected count, not an exclusive hypothesis. "Parts and hypotheses at once", the first expressivity claim, does not hold. F1 in §9 names the general loss, but the claim is still made.
- **Repair.** Labelled multi-Bernoulli (or Bernoulli-mixture) components for clusters: each component has an existence probability r_ℓ and a spatial density (its particles). Then "one cause in one of two places" is one Bernoulli component with a bimodal density, and "two causes" is two components. The PHD of the LMB is still μ, so Φ can be written on the components' densities (Φ is linear in components only through ∫μ log μ, which becomes Σ_ℓ ∫ r_ℓ p_ℓ log(r_ℓ p_ℓ) plus the Bernoulli entropy). The κ = 1 filter becomes the LMB filter, whose PHD limit is the present design.
- Alternatively, keep the PHD and drop the hypothesis reading.

**Minor objections:**
- **m1. Births and plasticity remove each other.** The birth source ϖ_m = [Π^free_m − P_m]_+ is the positive part of −∂Φ/∂b_m, which plasticity drives to 0. So at plasticity's fixed point there are no well births, and the "reawakening" illustration holds only while a lived but now-empty well has not yet been flattened.
  - Also, with P_m = 0 the count n_m decays at k^out and the step Δt/n_m grows exponentially. Descent holds in continuous time, but the discrete step needs a cap (e.g. Δt/max(n_m, n_min) with n_min learned, or a backtracked step).
  - State the tension, and decide whether plasticity runs when a well is unoccupied (a switch's place: `mourn.drains`).
- **m2. The scale of v.** v = (−𝓛_0^†)⁻¹u is the need cost integrated over the remaining life, and in a deep well life is a Kramers time, exponential in the barrier. The act's relief term then weighs deep-well mass by e^{B}, so the habit–need balance is set by barrier heights learned for other reasons.
  - Use a cost rate (v divided by the expected lifetime), or the resolvent at a calibrated rate as CD1 does, and say which.
- **m3. §3.4's conditions** must include W = 0 (or W block-separable), since W∗μ couples blocks.
- **m4. §2.9 overstates.** "The switch between (a) and (b) changes only discretisation error" is not right: (b) replaces (G) by its harmonic-basin plus Kramers approximation, a model change, which §4 itself says ("inside the Laplace approximation"). Say that the switch is a protocol fact and the approximation is stated.
- **m5.** With W ≠ 0 or the reaction's π_W[μ], the predict is not the first moment of a Poisson process, so κ = 1 is PHD only for W = 0. State it.
- **m6.** (P2)'s centre rule drops ∫π^free r̃(z − c) by Laplace ("zero for a well whose minimum is its centre"). With U_0 and the other wells that is not exact, so the rule is a gradient only approximately. Keep the term, or state descent up to the Laplace error.

---

## 7. CD6: the random clock

### 7.1 Strongest form

One operation on any stretch of world time. Each unit of a host's state (an item's existence, a content mode, a spectral mode, a landscape mode) runs its own semigroup for a random operational time T = S(Λ). S is a complete-Bernstein subordinator with a learned shape, and Λ = Σ_k R_jk A_jk is the unit's posterior rates times a shared Gamma activity per stretch.
- Predict is the Laplace transform of the posterior law of Λ at ψ̄ of the generator's spectrum: Phillips' functional calculus, with a stationarity-preserving second moment through the Kronecker sum.
- Update is conjugate ZI-GIG and EP with one shared latent per open stretch.

Long-gap tails are fixed by the posterior's mass near zero rate (Karamata). Minute-scale data reach that mass only through an integer count and one weight (Prop. 4).

### 7.2 Re-derivation audit

- **Prop. 1(a): holds.** Re ψ̄(z) ≥ 0 on the right half-plane for Bernstein ψ̄, so |Φ| ≤ 1, and ψ̄(0) = 0 leaves the stationary mode untouched. "Each spectral component is a contraction" is eigenvalue-wise. For non-normal 𝒢 it needs 𝒢 dissipative in the Σ^∞ metric (m1).
- **(RC5): holds.** Total covariance; E[e^{T𝒢}Xe^{T𝒢ᵀ}] = unvec E[e^{T(𝒢⊕𝒢)}]vec X; Phillips per conditional Λ.
- **Prop. 1(b): holds when the host satisfies 𝒢Σ^∞ + Σ^∞𝒢ᵀ ⪯ 0** (m1).
- **Prop. 2(a), (b): hold.** Var Γ(g) = Δ/ζ. The shared-frailty identification argument is right as a model statement, but its size vanishes with Δ (S1).
- **Prop. 3: holds.**
  - Karamata: ∫e^{−xr}q(r)dr ~ Γ(α)x^{−α}ℓ(1/x) for q ~ ℓ(r)r^{α−1} at 0, with x = ψ̄(s)Δ.
  - Events add one to the index, and exposure does not change it.
  - An atom gives a plateau. A GIG with γ > 0 has no mass near 0, and gives 𝓜(x) ~ exp(−2√(γx)), a stretched exponential.
- **Prop. 4: holds.** For r ≪ 1/E the likelihood is r^n h(0)(1 + O(rE)), so below 1/E the shape is the prior's times r^n, plus one weight. Beyond Δ ≫ 1/ε the tail is fixed by q on [0, ε]. This is the cleanest result of the round.
- **The barrier-posterior exponent: holds.** With k = ν′e^{−B′} and B′ ~ Gamma(a_B, θ), p_k(k) ∝ k^{1/θ−1}(log 1/k)^{a_B−1}, which is regularly varying with index 1/θ. Hence Δ^{−1/θ}(log Δ)^{a_B−1} (C8).
- **The CC1 reduction: holds.** With ψ̄ = s, ρ₁ = 𝓛_IG(½ν₀Δ), and the Kronecker sum at ν₀ gives ρ₂. That is CD1's (P2) term for term.
- **C10 (Lomax = log clock with τ = β/s, a = α/s): holds. C2 (geometric clock → normalised resolvent): holds.**
- **The ZI-GIG and Gamma EP projections: hold** (each family's sufficient statistics).

### 7.3 Objections and repairs

**S1 (serious). A stationary-increment Gamma activity is nearly deterministic over long gaps and wildly bursty over ticks.**
- Γ_k(g) ~ Gamma(ζ_kΔ, ζ_k) has coefficient of variation (ζ_kΔ)^{−1/2}, with one ζ_k per axis for ticks and gaps alike (§12: "stationary increments of activity").
- Fit ζ so that the shared activity has CV 0.5 over a 60 s corpus gap, which is what Prop. 2(b)'s correlated surprises would need to be visible. Then ζ = 0.067/s, and F15 gives:
  - CV 12.2 over a tick, with Γ(tick) < 10⁻³ of its mean with probability 0.93: operational time within a session runs in rare bursts;
  - CV 0.065 over an hour, and 0.013 over a day: the shared latent is deterministic to about 1%.
- Conversely, if ζ is set by smooth within-session ticks, the shared activity is deterministic at every gap length the design cares about.
- So "one latent per stretch of time, shared by everything that lived through it" (new claim 2), "explaining by time" (Prop. 5) and "two absences of the same length do different amounts" (§11) all vanish like Δ^{−1/2} exactly over the long absences they are for. This is the law of large numbers of a Lévy process, not a defect of the parameters.
- **Repair (keeps every proposition).** Give each stretch a random speed in addition to, or instead of, Lévy activity:
  - Γ_k(g) = V_g·∫_g du, with V_g ~ Gamma(η_k, η_k) per maximal stretch (a Cox clock), whose CV η_k^{−1/2} does not shrink with Δ. Or the hierarchical Gamma–Gamma activity Γ_k | V_g ~ Gamma(ζV_gΔ, ζ), which keeps the Lévy part for ticks and adds a per-stretch speed for gaps.
  - The conjugacy is unchanged (V_g is Gamma, and EP matches E V and E log V). Props. 2(b) and 5 then hold at any Δ, and the tick-level burstiness ζ and the gap-level speed spread η are separately identifiable (ticks against corpus gaps).
  - A context-dependent η_k(c_g) (on against off) also gives `own.time` a cleaner place: the off-interval speed law.

**Minor objections:**
- **m1. The host contract needs a Lyapunov condition.** Prop. 1(b) (M⁻ ⪰ 0, used to answer CCC1 S2(b)) needs Σ^∞ − e^{T𝒢}Σ^∞e^{T𝒢ᵀ} ⪰ 0 for all T, that is 𝒢Σ^∞ + Σ^∞𝒢ᵀ ⪯ 0. The contract gives the spectrum only.
  - F17: 𝒢 = [[−1, 5], [0, −1]] with Σ^∞ = I gives min eigenvalue −0.16 at T = 0.05.
  - CD6 also requires Σ^∞ to be innate and frozen. For hosts whose generator is state (CD2's or CC4's K̄), the frozen Σ^∞ will in general violate the condition as K̄ moves.
  - Repair: the contract is "𝒢 in Ma–Chen–Fox form (J − ½Q)Λ_∞ with Σ^∞ = Λ_∞⁻¹", or "Σ^∞ is the host's own stationary covariance of its current 𝒢". For Poissonised hosts 𝒢 = (K − I)/h with Σ^∞ from K's discrete Lyapunov equation the condition holds automatically, since K is a contraction in that metric, so (K + Kᵀ)/2 ⪯ I. Say that the innate freeze applies only to hosts whose generator is innate.
- **m2. The tick likelihood.** "ℓ_j = log p(o_{t−L:t} | Λ_{t−L})" combined over ticks into one rate posterior counts each observation in up to L windows. CD1's C2 shows the slice-wise smoothed route does not give the Whittle information.
  - Use the prediction-error decomposition p(o_t | o_{<t}, R) with forward sensitivities (CD1's (V), exact to Whittle), or Fisher's identity for the score only.
- **m3. Prop. 4's table, row 1.** "ψ̄'s shape learned from co-decay of host modes" is not the identifying route. By Bochner, a subordinated semigroup is itself a semigroup with generator −ψ̄(−𝒢) (F16: valid generator, semigroup property holds). So when the host's generator is learned on the same clocked data, first moments see only the composite ψ̄(−𝒢).
  - ψ̄ is identified through the second-moment rule (ψ̄(s_a + s_b) against ψ̄(s_a) + ψ̄(s_b)), through non-Gaussian increments (the jump part), or by hosts whose spectra are pinned independently (CC1's innate ν₀). Say so. The "yes" survives, by another reason.
- **m4. Prop. 5's "spread widens"** holds only for units more precise than their stationary law. A vague unit narrows toward Σ^∞ as Γ grows. The mean statement holds as written.

---

## 8. Joins and special cases (concrete maps)

1. **CD1 contains CD3's order-free limit, and CD3 contains CD1's existence block.**
   - CD3 §4.1(a): rows with remainder only and κ^⊥ ≫ 1/h give α⁻ = β ∝ column counts. That is CD1's gate for one head, n̄ by key, without the frailty.
   - Conversely, CD1's per-item alive/ended/return chain is CD3's chain lumped to {i, not i}. Its exit rate is Gamma(A + a^⊥, B) exactly once CD3's rows are in Gamma–Dirichlet form (CD3 S1's repair). Its return rate R_θ is the column of entry rates.
   - So CD3's chain, placed per head over CD1's items, is the join. CD1's additive heads then give a product of chains: a factorial (or, with cross-head conditioning, coupled) HMM over content-addressed items.
2. **CD1's (P2) is CD6's (RC5) for one scalar OU unit** with ψ̄ = s, ζ → ∞ and an IG rate (CD6 §5.1, re-derived). CD1's frailty clocks are CD6's existence units. CD1's two-clock rewind is CD6 §4.7, where CD6 keeps the branch indicator that CD1's ADF drops.
3. **CD2's operational clock is CD6 with a Gamma rate, ψ̄ = s and continuous time.** It must become CD6's discrete subordination (CD2 S1): E[K̄^N] with N Gamma-mixed Poisson is (I + (Δ/β)(I − K̄))^{−α}. CD2's horizon family f_μ, with resolvent (α = 1) and powers (α → ∞), is CD6's bank of clock laws (geometric and negative-binomial) on the discrete side.
4. **CD4's lived half restricted to a 0-form on GL with H = I is one CD2 item's law** (CD4 §9 states the CC4 case). CD2's Prop. G is the correct form of CD4's forgetting (CD4 S2b). CD4's F5 ("no mixture") is closed by making CD4 states the latents of CD2 items: content-addressed laws of composition.
5. **CD5's coarse chain is CD3's chain with point estimates.** CD5's (P3) (Poisson Fisher scoring of α) is the first-order version of CD3's conjugate (C1)–(C2). CD5's (depth, barrier, drive) is CD3's Hodge split of the posterior log-rates. CD5's κ_c is CD3's tempering π_c (CD3 §4.10).
6. **CD5 at κ = 1 with Gaussian components (GM-PHD) is an item mixture.**
   - Component weights are CD1's masses n̄. PHD's per-item softmax with a birth null key is CD1's gate with a null item. CD5's missed detection 1 − p is CD1's in-mixture test with Λ ≠ 1.
   - CD5's product landscapes (Σ_bK_b wells, Π_bK_b joint basins) are CD1's additive heads (Σ_hN_h items, Π_h(N_h + 1) tuples) at the regime level, both with the "conjunction forgotten faster" structure (CD5: λ_j + λ_k; CD1: each head's own clock).
7. **CD6 under CD3 and CD5.** CD3's age-telescoped Lomax stay is CD6's existence unit per row. CD5's Kramers rates with a posterior on the barrier are CD6 §5.3, which CD5 §3.7 leaves "as room". The two give generated, not transmitted, trap exponents.

---

## 9. Strongest line, picks and slots for round CE

**Strongest operation: the factorial ordered filter on a random clock (CD1 ⊕ CD3 ⊕ CD6).**
- Per tick: a learned transition built only of Markov kernels (item kernels, a jump chain among items, and one subordination layer for every clock), then VB/conjugate updates and inclusive-KL tests.
- Every serious defect found here in the three parents has a closed-form repair, and the joins are maps, not analogies (§8 items 1, 2, 7).
- CD2 adds operator-valued latents once its gap is an integer clock. CD4 adds law-writing for each item's latent. CD5 is the strongest alternative line, measure-valued, with a real joint Lyapunov function once S1 and S2 are repaired.

**Picks:** most original **CD6**, boldest **CD4** (reasons in §1).

**Proposed slots for round CE (deepening):**

| Slot | Kind | Content | Must derive |
|---|---|---|---|
| CE1 | deepen (join) | **The factorial ordered filter.** CD3's chain per head over CD1's items; rows in Gamma–Dirichlet form (CD3 S1); existence as the lumped chain; additive heads → coupled chains with cross-head conditioning learned. With CD1 S1 (floor frozen at birth; Prop. 2 in KL or running-max form) and S2 (joint volatility information) | per-tick descent of one free energy over items, tuples and the message; the order affinity as a posterior on the predictive chain (CD3 m2); what a coupled chain over additive items represents that either alone cannot |
| CE2 | deepen (layer) | **The random clock as the time layer of CE1.** CD6 hosted on CE1's items, rows and latents, with a per-stretch random speed (CD6 S1), the Lyapunov host contract (m1), and prediction-error tick likelihoods (m2) | Props. 3–5 for the hosted units; the identifiability of ψ̄ through second moments (m3); exactly which innate quantities remain per axis after the join |
| CE3 | deepen (single) | **Operator-valued items on integer clocks.** CD2 with discrete subordination for gaps and horizons (S1), M1–M3 restated with the class separation derived (S2), and the gate as a lazily integrable flow (m1) | PSD and stationarity for every θ; the closed-loop (feedback) horizon read and when one law is already bistable; the join of CD2 items into CE1 (latent = law) |
| CE4 | deepen (single) | **Estimated transport, repaired and placed.** CD4 with K-FAC-averaged accumulation, congruence forgetting (CD2's Prop. G), salience ≤ 1, a bounded lived write (P3 for every θ), and P2 restated with the time-driven rotation; as the latent of a CE1 or CE3 item (its F5) | what a law-writing memory with a correct posterior can do that a first-order one cannot; the lived holonomy variance on a mixture |
| CE5 | deepen (single) | **The driven intensity filter as labelled multi-Bernoulli.** CD5 with LMB components (S2), a Lyapunov function on the state that is run (blob entropy or the N-particle law, S1), the birth–plasticity tension stated (m1), CD3's conjugate rates replacing (P3), and CD6's barrier posteriors | the joint Φ on LMB components; the lag–evidence identity beyond linear response; the cost of exclusivity against PHD |

I propose no sixth slot. A widening slot belongs to round CF.

**Operator questions.** None that is genuinely new. CD6's Prop. 4 sharpens the existing one: before the first long absences, behaviour over hours to days rests on, per clock axis, an index α₀ and an atom π₀ of the rate prior below 1/E_max, and on the off-interval exposure σ_k(c_off). With CD6 S1's repair, an off-interval speed law η_k(c_off) joins them. These are exactly the places of `own.time`, `ache.ages` and `mourn.drains` that every design names. I decide nothing.

---

## 10. Checks (/tmp/claude-0/ccd1/checks.py; output in results.txt)

| Check | What | Result |
|---|---|---|
| F1 | CD1 (P2) after the shared floor falls (untouched item) | variance 1 → 0.75 (precision 1 → 1.33) |
| F2 | CD1 lazy whitened predictive variance against gap length, with the mean-uncertainty term (IG(3, 0.6), d² = 9) | 1.03, 1.18, 1.33, 1.30, 1.06, 1.00: rises above 1, then precision rises with no evidence |
| F3 | CD1 per-tick Fisher matrix of two clock volatilities with ϖ² ≡ 1 | [[39.67, 39.67], [39.67, 39.67]], determinant 0; diagonal accrual counts it twice |
| F4 | CD1 frozen-gradient tilt over a long gap (Λ = 1, H_F = 1.5) | 1, −0.5, 1.75, −1.63, 3.44, … against 0.4 |
| F5 | CD2 fractional powers of a contraction (‖K̃‖ = 0.91, Σ* = I) | ‖K̃^{1/2}‖ = 1.49; covariance eigenvalue −1.22 (τ = ½), −0.24 (τ = 0.05), −0.89 (Gamma-averaged); integer clock +0.44 |
| F6 | CD2 M2 by a block-diagonal Gaussian model | (0.502, 0.239) both ways |
| F7b | CD2 one bilinear law under linear habit feedback (competitive Lotka–Volterra) | bistable: (1, 0) and (0, 1) |
| F8 | CD2 gate (G): two half-steps against one full step | max difference 0.56 |
| F9 | CD3 per-pair projection of a row with shared rate B = 5, credit w = 0.3 | 4.58 ≠ 5 |
| F10 | CD4 retrace with time-driven rotation (so(3)) | ‖R_outR_back − I‖ = 0.99; 2·10⁻¹⁶ without a_0 |
| F11 | CD4 (2.8) precision against the exact precision | ×1.50, 3.02, 5.20, 7.49 at k = 1, 10, 100, 1000 |
| F12 | CD4 (2.10) similarity forgetting, 2000 random draws | min eigenvalue of the information loss −19.5 (information raised) |
| F13 | CD5 Poisson intensity with two bumps of ½ | P(both) = 0.155, P(none) = 0.368 against 0 and 0 for one exclusive cause |
| F15 | CD6 Gamma activity, ζ fitted to CV 0.5 at 60 s | CV 12.2 (tick), 0.5 (1 min), 0.065 (1 h), 0.013 (1 d); P(tick activity < 10⁻³ mean) = 0.93 |
| F16 | CD6 Bochner: −ψ̄(−𝒢) of a 3-state chain | valid generator; semigroup property holds |
| F17 | CD6 host without the Lyapunov condition | min eigenvalue −0.16 (T = 0.05), −0.76 (T = 0.2) |

(F7, a one-dimensional quadratic with one stable point, was superseded by F7b.)

**Re-read, not re-run:** CD1 C3, C4, C5, C9 (the information formula is the prediction-error-decomposition form); CD2 J1, J5, J8; CD3 J1, J3, J5; CD4 K4, K8 (time column absent), K9 (Λ_g fixed); CD5 C1, C2, C5; CD6 C2, C3, C5, C8, C10.

**Sources.** All are as cited by the designers. From prior reading, not confirmed by search this round: Karamata's theorem (Feller vol. II); Bochner subordination of semigroups; the K-FAC averaging convention (Martens and Grosse 2015); Minka's Dirichlet moment matching; labelled multi-Bernoulli filters (Reuter, Vo, Vo and Dietmayer 2014); the blob method for diffusion (Carrillo, Craig and Patacchini 2019); Harvey's prediction-error form of the Fisher information. My angle needed no new primary sources.
