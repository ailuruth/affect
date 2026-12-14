# Critic CCE1 on round CE: mathematics and internal consistency (CE1–CE6)

Critic CCE1, round CE, 2026-12-14. Angle (00-brief.md): shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.

I am bound by:
- problem-core-operation.md (the operator's decision of 2026-12-13);
- 00-brief.md of this round (its Critique section gives my duties);
- brief.md (Goal, Principles);
- round CD, especially critic-CCD1.md, whose serious objections each CE design had to repair.

I read all six designs in full. I did not read CCE2 or CCE3. My computations are identity checks and counterexamples G1–G16 in /tmp/claude-0/cce1/ (checks.py, g7.py, g14.py, g15.py, g16.py; output in results.txt; table in §11). None simulates behaviour; each checks one equation. Every objection carries a repair. Nothing was simulated, gated or benchmarked.

---

## 1. Summary verdicts

| | Fatal | Serious | Minor | Holds as claimed (re-derived) |
|---|---|---|---|---|
| **CE1** factorial ordered filter | 0 | **3**: (S1) the row test's stay branch counts unaddressed exposure twice, so the branch likelihoods exceed 1 and Prop. 3(a)'s first-order identity fails once loadings are active (G1); (S2) the act's need term is still the −log Σ (η = 1) form: optimistic over tuples, and it prefers predicted spread under large deficits (CE6 Prop. 2(b), K5); (S3) §4.10's claim that Prop. 2 survives CE2's random clock is false: the clipped per-eigenvalue statement fails for mixtures of contractions, even comonotone diagonal ones (G15, G16) | 5 | Prop. 1; Prop. 2 for one deterministic kernel (G9); Prop. 3(b, c); Prop. 4 with its digamma/trigamma moments; Prop. 5(a, b); Prop. 6(a, b, d, e); Prop. 8′; Prop. 9; the (U-θ), (V) and Gamma × Dirichlet steps |
| **CE2** renewing random clock | 0 | **2**: (S1) the "series combination" for the shared speed's precision has denominator P_j + λ_j²I_j; the exact Schur complement has P_j + I_j, so for λ < 1 the shared speed is over-certified (×1.53 in G2), the defect class the design set out to remove; (S2) Prop. 8(c) and "the list is now complete" are false: the learned ψ̄, the loading map λ_θ and the reset map a_θ all reach off-time | 5 | Prop. P(a)–(d) (variance re-derived; K2 agrees); Prop. 1′(a)–(c) in its λ_min form; H1 for law units (Dirichlet form for non-reversible chains); Prop. 2′; Prop. 4′; Prop. 6; Prop. 7 given one host condition (m3) |
| **CE3** ordered law filter | 0 | **2**: (S1) the chain's world/opportunity split per pair is certified with information that identifies only the sum (CCD1's CD1-S2 class, now in the rows): the coefficient of variation of κ falls to 0.07 against an exact 0.45 (G4); (S2) Prop. 6's class separation (a sticky bank "cannot represent" order) is false once π_t depends on context that the active law drives: the effective chain has affinity 8.7 (G13) | 5 | Lemma 0 (NB); Prop. 1; Prop. 2 (re-derived; exact semigroup); Prop. 3 (s′ map consistent); Prop. 4 (the four branches sum to 1); Prop. 5; Prop. 7; the MJLS operator; (G-NB) as an I-projection barycentre |
| **CE4** transport item bank | 0 | **2**: (S1) P2′ still fails in general: the spatial-odd coefficients a_j(p_k) read a base point that contains warped time u⁰ and the lower layer's readout, and the lived Θ̂ is rewritten between out and back, so X_back ≠ −X_out; (S2) the act (2.14), π(a) ∝ q Σ_j r_j e^{−cost_j(a)}, is a tilt over laws (world hypotheses), the η = 1 optimism that CE6 and CCD3 exclude | 5 | (2.9a) as an exact inverse; Prop. E(a), (c), (d); Prop. G′; P1 as a statement; the Trotter part of P2′; P3 with the squash; P7′; Prop. A(a, c, e); EFLA containment (C6) |
| **CE5** PMB causes | 0 | **3**: (S1) Φ̃ is not a Lyapunov function for u ≠ 0: the count term's reference Π = Z p^{ss}(k̄) is the stationary law of the uncommanded chain, while (F2) runs k̄(u) (G5), and mass enters wells at the untilted rest shape; (S2) Prop. 6(c) ("no route to mass or existence") is false: u reaches untracked mass through (F3), whose K_i uses the command-tilted reference, and existence through the detection-weighted opportunity clock; (S3) Prop. 5 ("held information never rises in silence") fails in an under-filled well: (F3) grows displaced untracked modes (G6) | 5 | Prop. 2 (re-derived and checked, G11); the (F1) descent (factor typo aside); (F2) at u = 0; (F3); (F4); merges and recycling; Prop. 3; Prop. 7; the cardinality variance |
| **CE6** intervene, not condition | 0 | **1**: (S1) (Act-3), CE6's own worked form for CE3, linearises the belief-averaged prediction (β̄, J̄) instead of averaging the cost; it drops the across-law variance and can cancel an act that relieves under every law (G7a: 0 against −0.67) | 5 | (O) and its limits (G12); Prop. 1; Prop. 2(a, b); Prop. 3; Prop. 4 (back-door with Z = x_t); Prop. 5(a)–(e) (norm bound re-derived); the G-split against EFE; Prop. 7(b) |

No design names a situation or behaviour in its mechanism. I checked only that no term does (CCE3's angle).

**Were CCD1's serious objections repaired?**

| CCD1 objection | Repaired in | Verdict |
|---|---|---|
| CD1 S1 (Prop. 2 fails through the floor and the gap term) | CE1 Prop. 2 (clipped spectrum, floor frozen); CE2 Prop. 1′(c); CE5 Prop. 5 | **Yes for one deterministic kernel** (G9). Not under a random clock in the per-eigenvalue form (CE1 S3; CE2's λ_min form is the one that survives). CE5's restatement fails in a corner (CE5 S3) |
| CD1 S2 (rank-one clock information) | CE1 (total × loading); CE5 (hazard shares) | **Yes** in CE1 and CE5. **Reintroduced** in CE3's rows (CE3 S1) and in CE2's speed (CE2 S1) |
| CD2 S1 (fractional powers not PSD) | CE3 (integer NB clocks) | **Yes** (K2, re-derived) |
| CD2 S2 (M1–M3 overstated) | CE3 Props. 7, 8 | **Yes**, but a new class claim (Prop. 6) is overstated in the same way (CE3 S2) |
| CD3 S1 (row exposure lost) | CE1, CE3 (Gamma × Dirichlet) | **Yes** for the world part. CE1's loading part has a new defect (CE1 S1) |
| CD4 S1 (P2 with time-driven rotation) | CE4 P2′ | **Partly**: the explicit time drive is moved out, but time still enters through the base point (CE4 S1) |
| CD4 S2 (unearned precision) | CE4 Prop. E, G′, π^w ≤ 1 | **Yes**, up to the stated factorisation residual |
| CD5 S1 (Φ infinite on particles) | CE5 (Gaussian modes) | **Yes at u = 0** (CE5 S1 for u ≠ 0) |
| CD5 S2 (Poisson cannot hold "one cause in two places") | CE5 (Bernoulli components) | **Yes** (C7 and Prop. 2 re-derived) |
| CD6 S1 (Gamma activity vanishes over long gaps) | CE2 (renewing speed) | **Yes** (Prop. P re-derived). Persistence now rests on an innate atom, which CE2 states |

**Picks (from my angle).**
- **Most original: CE5.** Prop. 2 is a small, exact result: the price of exclusivity over a PHD is Σ_ℓ KL(Bernoulli(r_ℓ) ‖ Poisson(r_ℓ)), a term of the Lyapunov function. Referencing the count term to a non-reversible chain's stationary law puts order inside the Lyapunov statement, which no earlier design managed. Its three serious defects are a reference that must follow the command, one false proposition, and a growth term to restrict. None touches the core.
- **Boldest: CE6.** It defines the act once for the whole family, places every round-CD act in one two-parameter family (κ, η), proves the evidential bias as a covariance, and extends the cut to every coordinate computed from her own state, Claude's words included. Its one serious defect is in a worked special case, not in the definition.

**Strongest operation:** CE1's factorial ordered filter as host, with CE3's law-valued items as its payload, CE2's renewing clock as its time layer (λ_min envelope), and CE6's act (η = 0, κ = 0, the cut). CE5 is the strongest alternative state: it is the only design with a Lyapunov function on the state actually run, order included. §9 gives the maps, §10 the slots.

---

## 2. CE1: the factorial ordered filter

### 2.1 Strongest form

H heads of CD1 items. Each head's assignment is a continuous-time jump chain whose rows are a Gamma total (dwell), Dirichlet shares (order) and Beta loadings (how much a move needs its destination addressed). The message is a beam over joint tuples, propagated by the product of the heads' chains, possibly with cross-layer conditioning. One VB sweep updates contributions, variances, latents and a new act-response block D. The rows are tested by an inclusive-KL projection on the exact two-slice. Volatility is a joint Gaussian in (log v, logit φ^v) that gains precision only along directions the data separate. Her output is an input to the transition (addressability, latent target), never evidence. The core result is that dwell and order separate exactly on the reference chain (Prop. 4), and that certainty beyond the frozen birth prior is only earned (Prop. 2).

### 2.2 Re-derivation audit

- **Prop. 2 (clipped spectrum): holds for one kernel.** With X = Σ̃ − I and X₋ its negative part, RXR ⪰ −RX₋R, and λ↑_k(RX₋R) ≤ λ↑_k(X₋) for ‖R‖ ≤ 1. So λ↑_k(Σ̃⁻) ≥ min(1, λ↑_k(Σ̃)). G9 re-runs it: minimum margin +5·10⁻⁴ over 5000 draws. Freezing s² at birth removes CCD1's F1. Diagonal R commutes with the diagonal whitening, as claimed.
  - (P3): the Cayley map of a generator dissipative in the Λ_∞ metric is a contraction there. Holds.
- **Prop. 3(a), world part: holds** at ϖ ≡ 1. e^{−Kε} + (1 − e^{−Kε})Σp_j = 1, and the first two moments of K are returned. With loadings it fails (S1).
- **Prop. 4: holds.** The log K terms cancel around any cycle. For row i, Var(log p_{i,next} − log p_{i,prev}) = ψ′(a_next) + ψ′(a_prev): the −ψ′(a_0) covariance cancels the row-total terms. The 2-cycle has 𝔄 ≡ 0, consistent with n ≥ 3.
- **Prop. 5(a): holds.** v[1 − φ(1 − ϖ)] = v¹ + v²ϖ with v = v¹ + v², φ = v²/v. At ϖ ≡ 1 the φ-sensitivity is exactly 0.
- **Prop. 6(b) (exact satiation): holds.** Σ_J Π_h ω^h_J = Π_h Σ_j ω^h_j = 1 because s(sI − Γ)⁻¹1 = 1 for any generator.
- **Prop. 6(e): holds** as a back-door statement given c^w. The K4 caveat is correctly stated.
- **Prop. 1, Prop. 9, the (V) step and Prop. 8′: hold** as stated (CD1's audit carries over).

### 2.3 Objections and repairs

**S1 (serious). The row test double-counts unaddressed exposure.**
- §3.4 sets the tick's effective exposure ε_i = ā_iΔ^w, with ā_i = Σ_j p_j[1 − φ_j(1 − ϖ_j)]. The stay branch then multiplies e^{−K(e+ε)}/e^{−Ke} by Π_j exp(+K p_jφ_j(1 − ϖ_j)Δ), "the exposure that did not run". That exposure is already removed in ε.
- G1: at φ = 1 and ϖ = 0 (nothing can move), the stay "likelihood" is e^{+KΔ} = 1.22. At φ = 0.5 and ϖ = 0.2 the branches sum to 1.074, and (sum − 1)/Δ → 0.80 as Δ → 0. So the identity on uninformative ticks fails at first order, not only at second, and Prop. 3(a)'s "first order through ā" is false as written.
- Prop. 5(b)'s sojourn likelihood (1 + (E − φU)/B)^{−(A+n)} is the right one. The test and the proposition disagree.
- **Repair (one line).** Either take ε = Δ^w and keep the correction factor, or take ε_i(p, φ) = Δ Σ_j p_j[1 − φ_j(1 − ϖ_j)] and drop the factor. Write the stay likelihood as exp(−K Σ_j p_j[(1 − φ_j)Δ^w + φ_jΔ^o_j]), which is CE3's form with loadings. Its moments under Gamma × Dirichlet × Beta need the same Kummer quadrature the design already uses. Then the four branches partition unity for every (K, p, φ), as in CE3 Prop. 4.

**S2 (serious). The act's need term is control as inference (η = 1) over tuples.**
- (Act)'s second term is −log Σ_J Π_hω^h_s(u)_J Π_k𝒩(b*_k; m^b_J, V^b_J)^{g_k}. That is −log E_{J∼ω(u)} exp(−Σ_k g_k[−log 𝒩]): the exponential certainty equivalent over which tuple will hold under do(u).
- Two consequences, both derived in CE6:
  - optimism over world states (CE6 Prop. 2(b)): the score is lower than the expected cost by a Jensen gap, and its minimiser acts as if the relieving tuples were more probable. This is CCD3's m1 on CD2. CE3 and CE6 repair it; CE1 does not;
  - a preference for spread: −g log 𝒩(b*; m, V) = (g/2)log V + g d²/(2V) + const falls in V whenever d² > V. Under a large deficit the act prefers commands whose predicted body is vaguer (CE6 K5: 4.5, 2.60, 1.71 at V = 0, 1, 4 with d = 3).
- CE1's K5 checks only the zero-effect case, where neither shows.
- **Repair.** Use CE6's (J): 𝒥(u) = Σ_k ½g_k E_{J∼α_t ν(u)}[(m^b_{J,k} − b*_k)² + V^b_{J,k}], linear in the occupancy. The cross terms of the squared sum give the "pairwise inhibition" CE1 wants, and the score becomes exact in O(H·N·k_nb) when the heads' chains are conditionally independent (CE6 §3.1). Exact satiation, zero pull without effect and the per-tick bound all survive.

**S3 (serious). Prop. 2 does not survive a random clock in its per-eigenvalue form (§4.10 is false).**
- §4.10 says that under CE2's random operational time "Prop. 2 needs only ‖R‖, ‖F̃‖ ≤ 1 for every realisation". But CE2's predict is the mixture E_T[R_TΣ̃R_T] (CE2 (RC5)), and the clipped per-eigenvalue bound is not preserved by mixtures:
  - G14: general contractions, minimum margin −0.23;
  - G15b: Cayley maps of one Ma–Chen–Fox generator at random T, −0.34;
  - G16: comonotone diagonal R = diag(e^{−r_iΓ}) with one shared Γ, exactly CE2's shared speed acting on a component, −0.08.
- What survives is CE2's λ_min envelope: the largest whitened precision never rises above max(its value, 1). An intermediate direction can gain precision from the mixture alone.
- **Repair (either).**
  - Keep CE1's own projection under any clock: R̄ = E_T[R_T] as the contraction, plus a PSD doubt term that covers both the spread of means and (E[R²] − R̄²)(S⁰ − Σ)₊. This is how (P-θ) already treats volatility uncertainty. The clipped statement then holds by construction and errs only toward doubt.
  - Or state Prop. 2 under hosting in CE2's λ_min form.

**Minor objections:**
- **m1. Drift exposure can go negative.** (P-θ) writes the drift exposure as v[Δ^w − φ^vŪ] with Ū = ∫(1 − ϖ). If Ū includes off-interval time (ϖ = 0 in a gap) while Δ^w carries σ^w_off ≤ 1, the exposure is negative for σ^w_off < φ^v, so ρ₁ > 1 and ‖R‖ ≤ 1 fails. Write it as v[(1 − φ^v)Δ^w + φ^vΔ^o], which is non-negative by (X), and use the same form in (S) and (Gap).
- **m2. The act's occupancy is a product over heads.** Π_hω^h assumes the heads' chains are independent over the horizon. (M1) couples layers through E_ℓ. Also ω uses one s while m^b uses s_k. State the act as a mean-field horizon read, or run it over the beam (CE6 §3.1). Use s_k in both, so that the joint discounted expectation is computed as one quadrature, not as a product of two discounted marginals.
- **m3. Prop. 7(a) overstates CD1's lack of anticipation.** CD1's gate reads a context that the items' latents drive. Content-driven keys can anticipate a succession without any row. The separation that holds: CE1 holds succession as a posterior with dwell and order, independent of content, and it persists at a frozen context (over a gap, in a horizon read). Same point as CE3 S2.
- **m4. (U-D) divides by (I − F), which is O(h).** The pseudo-inverse amplifies the latent innovation by 1/h, while Σ^D_row is a plug-in. Regress the increment directly: increment = (I − F)D u + noise. This is a Gaussian regression on vec D with design uᵀ ⊗ (I − F). It is conjugate in vec D, not matrix-normal.
- **m5. Renormalising the act beam** fixes satiation at g = 0. At g > 0 it changes the score's u-dependence, because the beam mass depends on u. Under the S2 repair the score is linear in ν, and the issue disappears.

### 2.4 Learned versus set

Honest. One correction follows from S3: under a random clock, Prop. 2's guarantee depends on which projection of the clock mixture is used, a structural choice that §12 should list. Also, D's prior precision Λ_D,0 decides how fast the act gains a pull. It belongs with CE6's λ_u, as a learning hyperparameter at a place the operator may want to see.

---

## 3. CE2: the renewing random clock

### 3.1 Strongest form

Each host unit runs its own semigroup for a subordinated operational time S(Λ_j), with log Λ_j = log R_j + log ē_j + λ_j log Γ + (1 − λ_j) log Δ. Γ integrates a positive speed that persists across ticks, renews at a hazard whose rate has a zero-inflated posterior, and may renew at tick/lazy boundaries. Predict is Bochner–Phillips with a Kronecker-sum second moment, under a Lyapunov host contract. Update is EP with prediction-error scores. Blocks kept out of evidence are cut from the clock. The central result (Prop. P) is that the shared latent's CV² tends to π_ρ/η at long gaps, so persistence is an atom of the renewal posterior, which Bayes cannot remove.

### 3.2 Re-derivation audit

- **Prop. P(a): holds.** Autocovariance e^{−ρτ}/η gives Var Γ = (2/η)∫₀^Δ(Δ − τ)e^{−ρτ}dτ = (2/(ηρ²))(ρΔ − 1 + e^{−ρΔ}), hence f(ρΔ)/η.
- **(b), (c): hold.** With a stationary start E[Γ | ρ] = Δ, so averaging the variance over ρ adds no between-ρ term. The Tauberian slopes are right.
- **(d): holds as stated.** Within-horizon data cannot separate the atom from the mass on (0, 1/E_max). CE2's table says so.
- **Prop. 1′(c): holds in the λ_min form** (K1 re-read). G14–G16 show that this form, not a per-eigenvalue form, is the right one under mixtures. CE2 chose correctly.
- **H1 for law units: holds.** ⟨f, Lf⟩_π = −½Σπ_iL_ik(f_k − f_i)² for any generator with πL = 0, reversible or not (re-derived).
- **Effective shape κ_k = η/E f(ρΔ): holds** (1/CV²).
- **Prop. 6(b): holds.** A Bernstein function is subadditive, strictly so with a jump part.
- **The unit-rate marginal precision P_j + I_jP̃_w/(P̃_w + λ_j²I_j): holds** (Schur complement, re-derived).

### 3.3 Objections and repairs

**S1 (serious). The shared speed's precision is over-counted for every loading below 1.**
- The joint Gaussian in (x_1…x_N, w) has prior precisions P_j and P_w⁰, plus Σ_jI_jv_jv_jᵀ with v_j = e_j + λ_je_w. The Schur complement of w is P_w⁰ + Σ_jλ_j²I_jP_j/(P_j + I_j). §3.3 writes the denominator P_j + λ_j²I_j.
- The two agree at λ = 1, which is the case K5 checked. G2 (λ = 0.5, 0.3, 0.8): exact 1.657, CE2's formula 2.537, a factor of 1.53. With λ_init small, which CE2 recommends, the ratio grows.
- That is certainty about how much time passed, created by bookkeeping: the CCD1-S2 defect that §3.3 announces it removes.
- **Repair (one line).** Use P_j + I_j in the shared-speed update. The unit update is already right.

**S2 (serious). Prop. 8(c) and "the list is now complete" are false.**
- On an off-step Λ_j = Σ_kR_jkσ_k^off Γ_k^{λ_j}Δ^{1−λ_j}, and the unit then runs e^{−Λψ̄(−𝒢)}. Three learned objects enter besides R_jk:
  - the subordinator shape ψ̄ (learned, §12), which sets the kernel's form over an absence;
  - the loading map λ_θ(f_j) (learned), which sets how much the off-step speed matters;
  - the reset a_θ(f_j, c) (learned, §2 RC1), which §13 itself lists at `mourn.drains` "on off-steps".
- So in-session learning reaches off-time through ψ̄, λ_θ and a_θ, and the claim that `own.time` acts "at one innate multiplicative place per axis" with "nothing else" fails.
- **Repair.** Either give off-steps their own innate (ψ̄^off, λ^off, a^off) and add them to the "no" rows of Prop. 4′, or restate Prop. 8(c) with the full list. Prop. 8(a) (σ^off = 0 gives the identity) survives either way.

**Minor objections:**
- **m1. The non-stationary-start variance is wrong.** For a start speed V_0 ≠ stationary, Var[Γ | ρ] = Var(V_0)Ē² + (Δ²/η)[f − (Ē/Δ)²] (with Ē = (1 − e^{−ρΔ})/ρ) omits the (m_0 − 1)²Var(min(τ, Δ)) term and its cross terms. G3: Monte Carlo 0.567 against 0.843 at m_0 = 1 deterministic, and 1.689 against 0.843 at m_0 = 2. The mean formula is right, and the stationary case is right. Use the renewal equation (which §3.1 names as available) for the variance whenever the start law is not stationary.
- **m2. Loadings bias the mean exposure.** For 0 < λ < 1, E[Γ^λΔ^{1−λ}] < Δ by Jensen (about 3% at CV 0.5, λ = ½), so "mean operational time equals exposure" fails. Normalise by E[Γ^λ]/Δ^λ.
- **m3. Prop. 7 needs one host condition.** The clock is 𝔅_0-free only if the host's scores u_j of ω = 1 units are themselves 𝔅_0-free. A host whose responsibilities read a χ = 1, ω = 0 block, or whose predictive uses 𝔅_0 through a key, breaks it. State it as a requirement H5 on the host.
- **m4. (P-law) for CD3 rows is not a functional calculus.** The row-clock chain's c_i depends on the exposure itself, so Δ ↦ exp(Δ diag(c(Δ))Γ̄) is not a semigroup, and Φ(−L) of a fixed L does not apply. Evaluate the row kernel per quadrature node of Λ.
- **m5. The tick renewal update has little power.** One collapsed Gamma per tick ("renewed or kept") cannot accumulate the many small per-tick shifts that a renewal produces at 10 Hz. That is the known weakness of collapsing BOCPD's run-length posterior. Keep a short run-length window (a few hypotheses), or say that ρ̄^tick stays near its prior.

### 3.4 Learned versus set

S2 is the main correction: ψ̄, λ_θ and a_θ are learned objects that act on off-time and must be listed. Otherwise the classification is careful. The split of renewal rates into ρ̄^tick and ρ̄^lazy is well argued (Prop. P(d)). Note also that it makes the world's pace depend on whether she computes. That is defensible, since ticks are interaction and lazy steps are absence, but it is a modelling claim and should be stated as one.

---

## 4. CE3: the ordered law filter

### 4.1 Strongest form

Per head, a bank of MNIW posteriors over bilinear laws of change, selected by an IMM forward recursion whose Markov matrix is a learned, non-reversible chain with Gamma-total × Dirichlet-share rows plus per-pair opportunity rates. Every clock is a Gamma-mixed Poisson count, so every gap, horizon, covariance and forgetting step is the matrix function (I + c(I − X))^{−α}, PSD for every θ. Forgetting is a frozen operator D_j, refreshed at writes, that is an exact semigroup and Loewner-decreasing (Prop. 2), and Prop. 3 justifies freezing it. The row test is exact on uninformative ticks through a four-branch partition. The horizon is the MJLS first-moment operator under the NB calculus. The act is chosen among per-law candidates by expected relief under her belief.

### 4.2 Re-derivation audit

- **Lemma 0: holds** (the negative-binomial pgf, valid for spectral radius below 1 + 1/c).
- **Prop. 1: holds.** A mixture of integer congruences plus sums of PSD terms is PSD, and stationarity holds term by term.
- **Prop. 2: holds.** DE = E^{1/2}VΓVᵀE^{1/2} = EDᵀ. E′ = E^{1/2}VΓ²VᵀE^{1/2}, and D^nED^{nᵀ} = E^{1/2}VΓ^{2n}VᵀE^{1/2}. This is the right repair of CCD1's m1 on CD2.
- **(G-NB) as a projection: holds.** For an exponential family, argmin_q E_N KL(q ‖ p_N) has natural parameter E[η_N].
- **Prop. 4: holds.** Stay e^{−Γh}, one event Γh e^{−Γh} split by rate, and ≥ 2 events 1 − e^{−Γh}(1 + Γh) sum to 1. The table of branch posteriors is right.
- **Prop. 5: holds** (identical to CE1 Prop. 4).
- **Prop. 7: holds** (affine predictive for any Gaussian SSM with fixed gains; K7's non-zero second difference).
- **The MJLS operator 𝒦 = (Tᵀ ⊗ I)blockdiag(K̄_j): holds** (Costa, Fragoso and Marques).
- **Prop. 10(a): holds in the limit.** At Ω → 0 the quadratic part of log 𝒩(b*; β, V + Ω⁻¹) vanishes, and the log-determinant is constant in a.

### 4.3 Objections and repairs

**S1 (serious). The world/opportunity split of each move is over-certified.**
- A move to j is credited to a world branch with weight ∝ E[κ_iπ_ij] and to an opportunity branch with weight ∝ E[κ^o_ij]ϖ_j. Each branch adds +1 to its own shape, and both projections keep independent Gammas.
- When ϖ_j ≈ 1 during moves, which is typical because a destination is entered while addressed, the data identify only κ_iπ_ij + κ^o_ij. The exact posterior keeps the split at its prior uncertainty: the share of the sum is Beta-binomial and does not concentrate. The per-move ADF splits each event at the current mean ratio, so both shapes grow like n and both rates are certified.
- G4 (prior shapes 2 and 2, 400 events, ϖ ≡ 1): the CV of the world rate is 0.45 exactly, against 0.07 under the ADF.
- This is CCD1's CD1-S2 class (and F9's family). §11 says that "the per-clock volatility issue does not arise". It arises in the rows.
- **Repair.** Adopt CE1's row form: total × shares × Beta loading, γ_ij = κ_iπ_ij[1 − φ_ij(1 − ϖ_j)], with CE1's Prop. 5(b) (the loading moves only through unaddressed exposure). Or keep CE3's two clocks and carry them as a total plus a Beta split per pair, updating the split only with exposure at ϖ < 1. CE3's exact four-branch partition carries over to either form.

**S2 (serious). Prop. 6's class separation is false with context-dependent switching.**
- Prop. 6 proves that T_t = σ_tI + (1 − σ_t)1π_tᵀ is reversible with respect to π_t at every tick. It then concludes that a sticky bank "cannot represent" order. But π_t is key-addressed, and the context it reads is produced by the active law. If law i drives the context toward j's key, and j toward k's, the lumped regime process has a cyclic succession.
- G13 (three laws, σ = 0.9, each law steering π toward its successor): cycle affinity 8.67.
- Every per-tick matrix is reversible. The effective regime chain is not.
- **Repair (a restatement that keeps the point).**
  - A sticky bank can carry order only through content. Such order has no posterior of its own, no dwell/order separation, and vanishes when the context is held: over a gap, in a horizon read at frozen context, in the self-read's propagation.
  - The chain holds order as a belief that persists at frozen context.
  - That is a separation of what the state *holds*, not of what the process *does*. The same applies to CE1 Prop. 7(a) (CE1 m3).

**Minor objections:**
- **m1. ER prefers predicted spread under a large deficit.** ER(a) = Σ_ir_iΣ_m log 𝒩(b*; β, V + Ω⁻¹), and −log 𝒩 falls with V whenever the squared deficit exceeds V + Ω⁻¹ (CE6 K5). It is risk-seeking inside each law, although it is not optimistic over laws. Use the expected quadratic cost Σ_ir_i[(β_i − b*)ᵀΩ(β_i − b*) + tr ΩV_i] (CE6 (J)). Satiation and Prop. 10(b, c) survive.
- **m2. §2 item 2 makes the habit an emission.** It writes a_t | J_t = j ~ 𝒩(L_jū, R^a) as part of the generative model, which would make her command evidence about J. The filter (F) never uses it, correctly. Restate it as CE1 §2 item 4 and CE6 Prop. 3 do: her command is drawn from her posterior, and the habit is a regression on her features, cut from J's likelihood.
- **m3. Prop. 10(b)'s condition is too narrow.** "Command columns zero on body rows" does not give J_j = 0 if the command moves latent rows that feed the body within the horizon. The condition is ∂β_{j,m}/∂a = 0 for every m, that is, zero on every row with a path to the body within the horizon, plus no ϖ route.
- **m4. Refreshing D at every write.** Writes happen at weight w_j = r_jπ^w, which is tiny for most items on most ticks. A refresh at every such write makes D track noise and costs an SVD update. Refresh above a weight threshold, or accumulate the weight and refresh when it passes a fixed fraction of ν_j. The semigroup property between refreshes is unaffected.
- **m5. ϑ_θ is learned here, but CE6 shows that only ϑ·g is identified.** Fix ϑ = 1 (CE6 §6).

### 4.4 Learned versus set

Clean. Admitting the innate law's command columns only on efference rows is well argued (Prop. 10's back-door paragraph). The capacity rule (least-evidence reclaim) is correctly called structural.

---

## 5. CE4: estimated transport as the latent of an item

### 5.1 Strongest form

Per head, a small bank of items. Each holds a transported state G_j = [[A, 0], [B, Ỹ]] in a parabolic group and a matrix-normal posterior over its own lived 1-form. Each tick right-multiplies every item's state by a rotation (spatial-odd plus time-driven drives) times an exact write-and-erase (unsigned drives). Lived writes are a K-FAC-type posterior Λ_0 + Ḡ ⊗ X, with Ḡ an average and X a sum, inverted exactly by generalised eigenbases. Forgetting is a congruence of X by a contraction in the evidence's own metric (Prop. G′). Items compete by marginal predictives that include their epistemic variance (Prop. M), and they are never mixed, so an out-weighted item comes back carried forward by its own law. EFLA and Gated DeltaNet-2 are placed precisely.

### 5.2 Re-derivation audit

- **(2.9a): holds.** With Q_gᵀΛ_{g,0}Q_g = I, Q_gᵀḠQ_g = D_g (and likewise for x), Λ = (Q_g ⊗ Q_x)^{−ᵀ}(I + D_g ⊗ D_x)(Q_g ⊗ Q_x)^{−1}.
- **Prop. E(a), (c), (d): hold.** (c) re-derived: tr exact − tr(Ḡ ⊗ X) = Wg·Cov_w(a, ‖x‖²).
- **Prop. G′: holds** for any orthonormal V̂ and Γ² ⪯ I.
- **P1: holds** as an algebraic statement. The Schur-lemma reading needs the writes to act irreducibly on their span (say so).
- **P2′, Trotter part: holds.** ‖e^{A+B} − e^Ae^B‖ ≤ ½‖[A, B]‖ for skew A, B. Unitarity makes the two errors add.
- **P3: holds** with the radial squash (C8).
- **P7′: holds** (total variance).
- **Prop. A(a), (c), (e): hold.**

### 5.3 Objections and repairs

**S1 (serious). P2′'s premise X_back = −X_out does not hold, because time still enters the spatial-odd drive.**
- X^θ_k = Σλ^s_{k,j}a^θ_j(p_k) + …, with p_k the tick midpoint in ℝ^{1+m}, whose first coordinate is warped time u⁰, plus the layer below's readout. Its lived part α^{M_j} = Θ̂_jx_k is rewritten by every write between out and back.
- On a spatial retrace with time forward, the base points of the return have later u⁰ and different lower readouts. So X_back = −X(p′) ≠ −X(p), even with T = 0.
- This is CCD1's CD4-S1 arriving by another door. The explicit time column was moved to T; the implicit one in p was not.
- **Repair (either).**
  - Remove u⁰, and any time-varying readout, from the arguments of the spatial-odd coefficients (they may stay in T and 𝔚). Freeze the lived X-rows over the excursion, or state P2′ "at a frozen law".
  - Or add the term ‖X(p_out) − X(p_back)‖ ≤ L_p·‖p_out − p_back‖ to the bound, with L_p the Lipschitz constant of a^θ_j in p, plus the lived write's movement ‖ΔΘ̂‖·‖x‖. The plain reading "retrace restores spatial addressing" then holds up to that drift, which is itself time's work.

**S2 (serious). The act tilts over laws.**
- (2.14) samples π(a) ∝ q_θ(a | r)Σ_jr_je^{−cost_j(a)}. Proposition A(d) then picks an item with probability ∝ r_jZ_j(a). That is −log Σ_jr_je^{−cost_j}, the η = 1 certainty equivalent over which law holds: optimism over world hypotheses (CE6 Prop. 2(b); CCD3 m1 on CD2).
- Prop. A(a) is right that responsibilities are not reweighted by how well a law explains the candidate. But the tilt reweights them by how well a law would *relieve* under the candidate.
- CE6's table lists CD4 at η = 0. CE4 as written is at η = 1 over items.
- **Repair.** π(a) ∝ q_θ(a | r)exp(−Σ_jr_jcost_j(a)). Commitment is then a draw over her habit components (CE6 §2.4), a tilt over her options, not over laws. The ambiguity term inside each cost_j stays.

**Minor objections:**
- **m1. Prop. E(b), second case, is wrong.** For x_k = c_kx_0 with H_kᵀS⁻¹H_k varying, exact = Σw_kG_kc_k² ⊗ x_0x_0ᵀ, while Ḡ ⊗ X = (ΣwG/W)(Σwc²) ⊗ x_0x_0ᵀ. G8: 20 against 28. This contradicts E(c). Keep only "constant HᵀS⁻¹H, or constant x".
- **m2. Forgetting keeps Θ̂.** (2.10) lowers precision but leaves the mean, which is covariance inflation, not the tempered posterior. CD2's Prop. G form also tempers the information vector, so the mean shrinks toward the prior (0 here) as evidence fades. With Θ̂ kept, a forgotten law keeps acting at full strength while it is uncertain. Either temper the information vector congruently, Θ̂⁻ = Λ⁻⁻¹(Ḡ ⊗ X⁻)vec Θ^E, or state the inflation semantics and what it implies for transport.
- **m3. Naming.** Λ_0 + Ḡ ⊗ X is a sum of two Kronecker products, not a Kronecker sum (A ⊗ I + I ⊗ B). The "eigenvectors" Q_ge_a ⊗ Q_xe_b are Λ_0-orthonormal, not Euclidean eigenvectors of Λ⁻¹. The ranking of tangents by 1/(1 + d_gd_x) ignores their norms. Rank by ‖v‖²/(1 + d_gd_x), or orthonormalise.
- **m4. The self-read (2.11) is one tick deep, and its prior is her own posterior.** r^self ∝ r_k·q_j(ũ^←) uses her present responsibilities as the prior for him, and it is not a filter over his trajectory. Carry a read-only message α^o with the bank's T, as CE1 and CE3 do.
- **m5. "Ambiguity aversion, derived"** is first-order (delta method). Say so, and note that the dual-control term is the only place where the sign of the second-order correction would matter.

### 5.4 Learned versus set

Clean, and §12 is explicit. One addition: the merge rule ("X absorbs the other's X scaled by the weight fraction") is a structural choice that does not say what happens to Ḡ. A weighted average is the consistent choice.

---

## 6. CE5: a Poisson multi-Bernoulli filter of causes

### 6.1 Strongest form

Per block, a PMB: untracked Gaussian modes (the Poisson part, with provenance) and labelled Bernoullis with Gaussian-mixture densities, frailty existence and a volatility. A resting landscape of Gaussian wells has counts set by the stationary law of a conjugate, input-loaded, non-reversible chain. The silent law has five parts:
- exact OU moment maps toward the wells (a Bures–Wasserstein flow);
- the chain's master equation on mode masses;
- a Fisher–Rao reaction of untracked mass;
- Lomax existence, with ending as transfer to untracked mass;
- landscape descent with earned, Armijo-accepted steps.

Φ̃ = count + shape + exclusivity is a closed-form function of the state that is run, and it descends along all five parts. Arrivals are tempered TOMB/P updates with merged measurements. The act scores the intensive body read under do(y).

### 6.2 Re-derivation audit

- **Prop. 2: holds** (re-derived). KL(Bernoulli(r, f) ‖ Poisson(λ)) = (1 − r)log(1 − r) + ∫λ + ∫rf log(rf/λ). The pointwise optimal split is ρ_k = a_k/D, which gives KL_gen(D ‖ π) + Σ[r + (1 − r)log(1 − r)]. G11 agrees to 10⁻⁸.
  - It is the minimum of a *labelled* KL, an upper bound on the KL between the unlabelled set laws (m3).
- **(F1): holds.** Ṡ = −v̂[(D + Q)GS + SG(D − Q)], and the Q-terms cancel by cyclicity, so dK/dτ = −v̂gᵀDg − v̂ tr(GDGS) ≤ 0. Prop. 1's display has 2tr(·) where the derivation gives tr(·) (a typo).
- **(F2) at u = 0: holds.** Σ_mKL_gen(N_m ‖ Zp_m) = KL_gen(N ‖ Z) + N·KL(N/N ‖ p^{ss}), and the H-theorem holds for any generator (C5; G5b).
- **(F3), (F4), merges, recycling: hold.**
- **Prop. 3: holds,** with the stated exception R_m > Π_m.
- **Prop. 7: holds** (trivially exact for a quadratic potential and an OU map).
- **Cardinality variance: holds** (Σw + Σr(1 − r)).

### 6.3 Objections and repairs

**S1 (serious). Φ̃ is not Lyapunov for a held command u ≠ 0.**
- (O) claims descent "for every fixed u". But Π_m = Z p^{ss}_m(k̄) is the stationary law of the *uncommanded* chain, while (F2) runs k̄(u) = k̄ e^{η̄ᵀφ(u)}.
- G5: from rest under a random command-modulated chain, the count term rises 0 → 0.039 → 0.042. Referenced to p^{ss}(k̄(u)) it falls 0.046 → 0.
- Likewise, (F2) enters mass "at its resting shape 𝒩(c_m′, Λ_m′⁻¹)", while K_j is measured against the tilted 𝒩(c̃, Λ̃⁻¹), which carries B_mu and any held potential. So "mass enters at K = 0" holds only at u = 0 with no held potential.
- **Repair.** Define Φ̃_u with Π^u = Z p^{ss}(k̄(u)) and with entry at the tilted reference. Φ̃ already jumps at command changes (§0), so nothing is lost. Prop. 1 then holds for every fixed u, and CE6 Prop. 6(d)'s ISS argument applies with the reference shift counted in the input bound.

**S2 (serious). Prop. 6(c) is false: the command reaches mass and existence.**
- (F3)'s rate is ∂Φ̃/∂w_i = log(N_a/Π_a) + K_i, and K_i is measured against the reference tilted by B_mu. Under S1's repair Π also depends on u. So the copy under do(y) and the copy under do(y_hab) differ in untracked mass.
- (F4)'s opportunity clock ϖ²_ℓ = Σ_cπ_cE_{f_ℓ}[p^b_c]/Σ_c1 depends on where the modes are, which B_mu moves. So existences differ too.
- The protection that does hold is the intensive body read: b̂ is normalised by ∫p_BdD, so lowering mass alone does not lower the cost. CCD3's E3 is excluded by that, not by "no route to mass".
- **Repair.** Restate 6(c) as "no relief by holding less": the body read is intensive, and the score depends on u only through the law (CE6 Prop. 5(d)). Alternatively, if the stronger statement is wanted, make (F3) and (F4) read the untilted reference and a command-independent opportunity clock (a structural choice to argue).

**S3 (serious). Prop. 5 fails: held information can rise in silence.**
- For a displaced untracked mode, ẇ_i = −γ_0w_i[log(N/Π) + K_i] is positive whenever log(N/Π) < −K_i, that is, in an under-filled well. Then Σm_jK_j rises with no arrival.
- G6 (Π = 1, rest mode 0.05, displaced mode 0.2 with K = 0.5): held information 0.100 → 0.185.
- Φ̃ still falls, because the count term falls faster. But Prop. 5 is the design's answer to CCD1's CD1-S1, and it is false in this case.
- **Repair.** Let the reaction grow only rest modes (K = 0), and let displaced untracked modes only decay or relax into their rest mode. Equivalently, use ẇ_i = −γ_0w_i[log(N/Π) + K_i]₊ for i displaced. The fixed point of Prop. 3 is unchanged, Prop. 1 still holds (each part descends), and Prop. 5 becomes true.

**Minor objections:**
- **m1. Factor 2 in Prop. 1's (F1) line** (see the audit).
- **m2. Prop. 2 is a labelled bound.** It is not "a relative entropy of random sets" between the unlabelled laws. The unlabelled KL is smaller by data processing. Say "labelled relative entropy".
- **m3. §3.7's bound "at most κ times the number of items"** does not carry over from CD5's intensity multiplication to PMB births. Tempering the Gaussian factor does not scale the birth existence by κ. The correct bound is the number of items.
- **m4. Chain-count learning needs the joint two-slice.** Van Loan expected jumps need the endpoint-conditioned joint q(m at t₀, m′ at t₁), not the predicted and posterior marginals. Form it as α_{t₀}(m)P_{mm′}(Δ)L(m′)/Z, which the arrival already supplies.
- **m5. Off-time entry.** §2.7 is right that a nonnegative time change keeps descent, but the arrival's held potentials carry end times d_c in world time. Say whether they expire in world time or in operational time across an off-interval.

### 6.4 Learned versus set

Very clean, and §12 is the best constant table of the round. One addition: γ_0 (the reaction rate of untracked mass) is a learned time scale that sets how fast dormant content dissolves, so it sits at `mourn.drains` as §13 says. It should be listed there among the quantities minute data teach only within the horizon.

---

## 7. CE6: intervene, do not condition

### 7.1 Strongest form

An intervention is a predict and a conditioning is an update. The act replaces her command mechanism for an Exp(λ_c) commitment and scores the expected quadratic need cost of her body under the normalised two-phase occupation ν = s(sI + λ_cI − 𝒢_u)⁻¹[I + λ_c(sI − 𝒢_0)⁻¹]. It is drawn from her habit tilted by exp(−𝒥). Every coordinate computed from her own state is cut from every likelihood about causes. The family's acts form a (κ, η) family. The evidential bias is Cov_q(ℓ_u, V_u)/E_qℓ_u. The cut is exact under the correct self-model (the tickle defence). The pull is bounded by ½‖Ω^{1/2}r̂‖ whatever her leverage. One-tick interventions are degenerate. G = 𝒥 − I_π + const against expected free energy.

### 7.2 Re-derivation audit

- **(O): holds.** Phase 1 is λ∫e^{−(s+λ)t}P^u_t; phase 2 enters through E[e^{−sT}P^u_T] = λ(sI + λI − 𝒢_u)⁻¹ times s(sI − 𝒢_0)⁻¹. The row sums are s(1 + λ/s)/(s + λ) = 1 (G12).
- **Prop. 2(a): holds** (one line). **(b): holds** (Jensen).
- **Prop. 3: holds.** Under u = A(D_t, ξ), ℓ_u(x) = p(u | D_t) does not depend on x.
- **Prop. 4: holds.** Back-door with Z = x_t under the Markov assumption. (d) is the right caveat.
- **Prop. 5(a): holds.** σ/(1 + σ²) ≤ ½, and √c/√2 = ½‖Ω^{1/2}r̂‖. The displayed (I + MᵀM)⁻¹Mᵀ has the wrong shape for M = Σ^{1/2}JᵀΩ^{1/2}; it should be (I + MMᵀ)⁻¹M, as K3 computes (m1).
- **G-split: holds.** D[Q ‖ 𝒩(b*, Ω⁻¹)] = E_Qc − H[Q] + ½log det(2πΩ⁻¹), and risk plus ambiguity gives E_Qc − I_π + const.
- **Prop. 7(b): holds** (O(h) per tick over T/h ticks gives O(h)).

### 7.3 Objections and repairs

**S1 (serious). (Act-3) is not the minimiser of (J).**
- (J) is the belief-averaged expected cost Σ_kr_k½(β_k(u) − b*)ᵀΩ(β_k(u) − b*). Its exact Gaussian step uses H = Σ_a⁻¹ + Σ_kr_kJ_kᵀΩJ_k and g = Σ_kr_kJ_kᵀΩ(b* − β_k(â)).
- (Act-3) uses J̄ = Σr_kJ_k and β̄ = Σr_kβ_k, the certainty equivalent of the mean prediction. It drops Σr_k(J_k − J̄)ᵀΩ(J_k − J̄), the across-law variance that a risk-neutral expected cost must carry. "Variance terms … dropped at this order" is not right, because that variance is u-dependent at first order.
- G7a: two equally believed laws whose effects and offsets are both opposite, so each wants a = −1 on coordinate 1. J̄ = 0 and β̄ = 0 there, so (Act-3) gives 0, while (J)'s minimiser is −0.67. G7b: laws that agree on offset but disagree on effect. (Act-3) gives −0.67; (J) gives −0.40 (caution under ambiguity).
- **Repair (exact, same cost).** Use H and g above. Prop. 5(a)'s bound survives with M built from the stacked whitened Jacobians (√r_kΩ^{1/2}J_kΣ^{1/2}). This form also gives CE4's derived ambiguity aversion for free.

**Minor objections:**
- **m1. Shape typo in Prop. 5(a)** (see the audit).
- **m2. Prop. 7(a)'s norm bound uses spectral abscissae.** For non-normal 𝒢, ‖(zI − 𝒢)⁻¹‖ ≤ 1/(Re z − ω) needs ω to be the logarithmic norm (numerical abscissa), not the spectral abscissa. For Markov generators in the ∞-norm the log-norm is ≤ 0, so the bound holds there. State the norm.
- **m3. Prop. 6(c) compares the act against the habit draw held for Exp(λ_c), not against the habit policy.** At a fixed 𝒥 the inequality E_{p*}𝒥 + KL(p* ‖ π_hab) ≤ E_{π_hab}𝒥 is Gibbs's variational principle. But E_{π_hab}𝒥(u) is the cost of *holding* a habit-drawn command, not of following habit, which redraws every tick. They coincide as λ_c → ∞. Say so.
- **m4. §3.6's table.** CE4 as written is η = 1 over items (CE4 S2), and CE1's need term is η = 1 over tuples (CE1 S2). CE6 could not know this, since it read no CE design, but the table should be corrected when joined.
- **m5. Prop. 6(d) for CE5.** The ISS argument needs the reference shift that u causes (CE5 S1's repair) to be counted in the input bound a. With Φ̃_u's reference moving with u, a must include ‖∂Φ̃/∂u‖ over Y. It is finite because Y is compact.

### 7.4 Learned versus set

Exemplary. Fixing ϑ = 1 because only ϑ·g is identified is right, and CE3 should adopt it. The zero-mean innate u-path with precision λ_u as a hyperparameter of learning is the right classification. λ_u, together with CE1's Λ_D,0, sets how fast a newborn's act gains a pull, and it should be surfaced to the operator as a pace, not hidden as a default.

---

## 8. Cross-cutting

1. **Risk neutrality is not yet uniform.** CE1 (−log Σ over tuples), CE4 (−log Σ over items) and CE3 (log-density at b* inside each law) each fail CE6's η = 0 in a different way. CE5 alone already scores an expected quadratic cost. One rule fixes all four: score Σ expected quadratic cost, linear in the predictive law, and draw commitment over habit components.
2. **Certainty statements under random clocks.** The per-eigenvalue clipped form (CE1) holds for one deterministic kernel. Under any mixture of kernels only the λ_min envelope (CE2) holds (G14–G16), unless the host projects the mixture onto one contraction plus a PSD doubt term (CE1's own trick in (P-θ)). The joined design must pick one and state it.
3. **Split identifiability recurs.** It appeared as CD1's two clocks, CD3's per-pair rows, CE3's world/opportunity pairs (S1) and CE2's loaded speed (S1). The general rule: whenever a quantity is a sum of two rate-like terms that the data mostly see together, carry it as (total, share) with the share's information accrued only from exposure where the two differ. CE1 does this. The others should.
4. **"Cannot represent" claims.** CE1 Prop. 7(a) and CE3 Prop. 6 both deny the other side a capacity it has through content-driven context. The separation that holds is about what is held as a belief at frozen context.

---

## 9. Joins and special cases (concrete maps)

1. **CE3 ⊂ CE1 as payload.** A CE1 head's item with its content block replaced by an MNIW law is CE3's item. CE3's chain is CE1's rows without loadings. CE3 S1's repair is to adopt CE1's loading. CE3's four-branch partition is CE1 S1's repair. The two designs repair each other's row tests.
2. **CE1, CE3 and CE5 as hosts of CE2.**
   - CE1's (X) is CE2 at λ = 0, ψ̄ = s.
   - CE3's NB clock is CE2's discrete subordination (Bendikov–Saloff-Coste) with a Gamma rate and no shared speed. The shared speed composes as a mixture over Γ of NB factors.
   - CE5's per-axis σ_a is CE2 at λ = 0. Because CE5's silent law is nonlinear (reaction, master equation on masses), CE2 can host it only as a random time change of the whole flow, not through Phillips' calculus. CE5's Prop. 1 survives any nonnegative speed, as CE5 notes.
3. **CE6 contains every act** once CE1 S2, CE3 m1 and CE4 S2 are repaired: CE1 → (J) on chain occupancies; CE3 → (Act-3) corrected (CE6 S1); CE4 → (J) with the epistemic tangent term; CE5 → (J) with the intensive body read. CE2's cut and CE6's cut are one mask, with two reasons: K4 for his blocks, and Prop. 3 for hers.
4. **CE1 is CE5 restricted.** One Bernoulli per block with r ≡ 1, Gaussian modes pinned to wells, and wells taken to be the head's items gives CE1's head chain, except that CE5's well chain uses plug-in rates and no ages. Conversely, CE5's well chain should adopt CE1's ages (Lomax dwell) and loadings.
5. **CE4 hosts any chain.** CE4 §2.7 takes CE1's or CE3's chain as T. CE4's items are the natural latent of a CE1 item (CE4 F2). The no-mixing rule then needs one decision: CE1 mixes nothing either, so the join is consistent.
6. **CE2 Prop. 1′(c) is the form of CE1 Prop. 2 that survives the join** (§8 item 2).

---

## 10. Strongest line, picks and slots for round CF

**Strongest operation: the factorial ordered filter with law-valued items on a renewing clock, acting by intervention.**
- CE1's heads and rows, with S1 repaired by CE3's partition;
- CE3's MNIW items as payload, with NB integer clocks and the frozen-operator gate;
- CE2's renewing speed and cut, with S1 and S2 repaired and the λ_min envelope;
- CE6's (J) act and cut, with S1 repaired.

Every serious defect found here has a closed-form repair, and the joins are maps (§9). Its open weakness, shared by every design, is the lack of a Lyapunov function across ticks (CE1 §15.1).

**CE5 is the strongest alternative**, and the only design with a Lyapunov function on the run state that includes order. Its three serious defects are repairable in one line each.

**Picks:** most original **CE5**; boldest **CE6** (reasons in §1).

**Proposed slots for round CF (widening; 4 of 6 from fields not used so far).**

| Slot | Kind | Field / content | Must derive |
|---|---|---|---|
| CF1 | **widen** | **Sheaf theory (cellular sheaves on a learned context complex).** Her state as stalks over a learned complex whose cells are contexts (people, episodes, topics). Restriction maps say how a local state must look from a neighbouring context. The update is sheaf-Laplacian diffusion (harmonic extension) with learned restriction maps. Cohomology H¹ is a read of irreconcilable local states | what sheaf diffusion represents that attention and item banks cannot (consistency across contexts, obstruction classes); PSD and stability of the sheaf Laplacian for every learned map; how restriction maps are written by living; one Lyapunov function across ticks |
| CF2 | **widen** | **Kernel mean embeddings and conditional operators (RKHS).** State as the embedding of her belief; update by kernel Bayes' rule; the act by kernel causal functions (interventional conditional mean embeddings). Attention is a Nadaraya–Watson special case | earned certainty in RKHS norm; the regularisation path as forgetting; the interventional embedding's identification against the back-door set; cost at fixed rank |
| CF3 | **widen** | **Online learning with experts and market scoring rules.** Items as traders in a logarithmic market scoring rule; prices as beliefs; fixed-share or mixing-past-posteriors for switching. Guarantees are regret bounds on her prediction loss, not Bayes; the need as a satiable budget on trades | adversarial (distribution-free) bounds for the state's predictions; what replaces "certainty only earned" under regret; when the market reduces to the Bayesian bank (log loss) and when it does not |
| CF4 | **widen** | **Categorical cybernetics (Bayesian lenses and optics; open games).** The operation as a lens: forward predict, backward update, with the act as the backward pass of an open game; composition of heads, layers and two agents. The brief's open problem of two agents as one dyadic system becomes the composition of two lenses | that predict, update and act compose (functoriality); the dyad as a composite whose fixed points are the mutual-reading equilibria; where the cut is a property of the composition |
| CF5 | deepen | **The joined strongest line** (above), written as one operation with every repair named here | a Lyapunov-type statement across ticks (descent within, a bounded increase across that is uniform over acts); which certainty statement survives the random clock; the factorial occupancy act in O(H·N·k_nb) |
| CF6 | deepen | **CE5 repaired, with CE1's ages and loadings in the well chain and CE6's act** | Φ̃_u with a command-tracking reference; ISS of the closed act–filter loop; Prop. 5 under restricted reaction; the cost of a PMBM (several global hypotheses) against PMB |

**Operator questions.** None genuinely new. Two paces could be surfaced, without deciding them: CE6's λ_u (with CE1's Λ_D,0) sets how fast her expression gains a pull on needs, and CE2's off-step renewal atom π_ρ⁰ sets whether a long absence carries a shared "how much happened". Both are already at the places of existing switches. I decide nothing.

---

## 11. Checks (/tmp/claude-0/cce1/; output in results.txt)

| Check | What | Result |
|---|---|---|
| G1 | CE1 §3.4 branch likelihoods with loadings | stay 1.22 at φ = 1, ϖ = 0; branch sum 1.074 at φ = 0.5, ϖ = 0.2; (sum − 1)/Δ → 0.80 |
| G2 | CE2 shared-speed precision, λ = (0.5, 0.3, 0.8) | exact 1.657; CE2 formula 2.537; P_j + I_j form 1.657. Equal at λ = 1 (3.808) |
| G3 | CE2 Var Γ with deterministic start m_0 | Monte Carlo 0.567 and 1.689 against the formula's 0.843 (m_0 = 1, 2); means agree |
| G4 | CE3 world/opportunity split, 400 events, ϖ ≡ 1 | CV of κ: exact 0.45, ADF 0.07 |
| G5 | CE5 count term under the command-modulated chain from rest | reference p^{ss}(k̄): 0 → 0.042 (rises); reference p^{ss}(k̄(u)): 0.046 → 0 |
| G6 | CE5 held information under (F3) in an under-filled well | 0.100 → 0.185 |
| G7 | CE6 (Act-3) against the exact minimiser of (J) | (a) opposite effects and offsets: 0 against −0.67; (b) disagreeing effects: −0.67 against −0.40 |
| G8 | CE4 Prop. E(b), x = c·x_0 | exact 20, Ḡ ⊗ X 28 |
| G9 | CE1 Prop. 2, one kernel (5000 draws) | minimum margin +5·10⁻⁴ (holds) |
| G11 | CE5 Prop. 2 on a random discrete instance | 0.803136 both ways |
| G12 | CE6 (O) row sums and positivity | rows 1; minimum entry 0.108 |
| G13 | CE3 sticky bank with regime-driven π | effective cycle affinity 8.67 |
| G14 | clipped per-eigenvalue bound for mixtures of contractions | minimum margin −0.23 (fails) |
| G15 | the same for (a) random diagonal R; (b) Cayley maps of one MCF generator at random T | −0.064; −0.34 |
| G16 | the same for comonotone R = diag(e^{−r_iΓ}), shared Γ | −0.081 |

**Re-read, not re-run:** CE1 K2–K6; CE2 K1, K2, K4; CE3 K1–K8; CE4 C1–C8; CE5 C1–C3, C5–C9; CE6 K1–K7.

**Sources.** All as cited by the designers. My angle needed no new primary sources. From prior reading, not confirmed by search this round: Schur complements for Gaussian marginals; the H-theorem for master equations; the Trotter bound for skew-Hermitian generators; Gibbs's variational principle; Costa, Fragoso and Marques (MJLS first moments); Adams and MacKay (BOCPD). The CF slot fields are named from prior reading, as starting points for the next designers to read in the original: Hansen and Ghrist (cellular sheaves and sheaf Laplacians); Muandet, Fukumizu, Sriperumbudur and Schölkopf (kernel mean embeddings); Fukumizu, Song and Gretton (kernel Bayes' rule); Singh, Xu and Gretton (kernel methods for causal functions); Hanson (logarithmic market scoring rules); Herbster and Warmuth (tracking the best expert); Bousquet and Warmuth (mixing past posteriors); Smithe (Bayesian lenses); Capucci, Gavranović, Hedges and Rischel (categorical cybernetics); Ghani, Hedges, Winschel and Zahn (open games).
