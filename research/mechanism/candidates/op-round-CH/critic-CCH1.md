# Critic CCH1 on round CH: mathematics and internal consistency (CH1–CH6)

Critic CCH1, round CH (deepening), 2026-12-14. Angle (00-brief.md, Critique): shapes, well-definedness, claimed derivations and theorems re-derived, stability of the filter actually run, every information count, what is learned versus set.

**Read:** 00-brief.md; problem-core-operation.md; brief.md (Goal, Principles); the summary and Report 83 of report.md; CH1–CH6 in full; critic-CCG1.md (to check that the round-CG serious objections were repaired).

**Checks run** (equations only, no behaviour, no partners, no benchmarks), in /tmp/claude-0/cch1/:
- e1.py: CH3's (E1) on a two-state sticky chain, with exact backward-conditioned kernels;
- lem0.py: the scope of CH3's Lemma 0;
- pe_alpha.py: CH1's per-tick (PE) scalar;
- ir.py: CH1's (IR) under a need-driven feedback policy;
- restart.py: CH2's tangent restart against Whittle's Fisher information;
- k2.py: CH2's per-stretch observed information.

Results are in §11.

---

## 1. Summary

| Design | Fatal | Serious | Minor | What re-derives |
|---|---|---|---|---|
| **CH1** copied law tower | 0 | **3**: (S1) Prop. 3's diagonal is still the floor rate, which Lemma 0 of CH3 shows cannot see evidence, so ρ(𝐆) < 1 needs every coupling below 2ε_hβ_min; the ε_act rule removes one coupling and buys no theorem. (S2) The per-tick (PE) scalar α_t is zero whenever the sensitivity ∂m/∂K is non-zero or d_o < d_ℓ, so laws on latent stalks earn no awake credit. (S3) (IR) leaves out the feedback of her own later commands, and needs her state observed | 6 | Prop. 1 (one norm; log-norm of R ≤ 0); Prop. 2 (cascade, level 2 bounded by input/a_N); Prop. 5(a)–(e) (cH and sep both pass the sharp null; H2, H2b agree with CH6); Prop. 7(a) (the pooling weight) |
| **CH2** run-information ledger | 0 | **1**: (S1) Prop. 7's "credited = valued" fails once the projection Π_b, the deflation (1 − δ_𝒞) and the world check ρ_b act. Valued information is raw (PE) inside a plug-in ΔΣ, and credited information is deflated. The median K4 deflation alone is ×2 | 6 | Prop. 1 (Cauchy–Schwarz: correct for any predictive law); Prop. 2; Prop. 3(b); Prop. 4(b, c); Prop. 5 (Schur bound); the window-sum finding against CG3 (re-checked: 28 %, 43 %, 39 % of stretches negative; over-credit ×1.3, ×4.1, ×3.2); Prop. 9, which agrees exactly with CH5's Theorem H(d) |
| **CH3** evidence-paced forgetting | 0 | **1**: (S1) the joint row of §0 and §8, Π_t(1 − Π_h(1 − δ^h_t)), is a product of per-head **gaps**. It is again ≈ 1 − 10⁻⁸ per tick at eight heads with κ = 0.1. The right joint bound is Σ_h Π_tδ^h_t | 6 | **Lemma 0** (outer diagonal scalings cancel in the cross-ratio); **(E1)**, attained (e1.py: exact δ equals 1/(1 + p*Λ) to four digits); (E0); (E-prod) one-step; **(G1)**, exact; (G2); Theorem P's telescoping and the expected amplification identity; **(Drift)** (the learning rate cancels: I − M is an M-matrix iff (1 − δ) > L₁L₂) |
| **CH4** renormalised instrumented hierarchy | 0 | 0 | 6 | **Lemma D**; **Theorem I′** (M_k = bΣa^i: 0.700, 1.260, 1.708, 2.066); Prop. H (a = M₂/M₁ − 1); (T-tied) (the negative-binomial pgf of a matrix); Prop. T1(a, b); T2(b); S″(b) (triangular cascade); the event counts |
| **CH5** decision-time dual act | 0 | **1**: (S1) Prop. C ("valued ≤ credited") is false in the matrix case for non-command units. (Cert)'s λ_min deflation, or CH2's projection, credits less than the (Φ-PE) it values in every well-seen direction | 5 | Prop. A(a–c) (first variation; centring on μ_p; the O(‖A‖²) feedback of the moving centre); Prop. B (N3: 2.98 summed against 2.00 stacked, re-derived in closed form); **Prop. N** (½κ₃[A]; half-normal κ₃ = 0.218s³); Prop. R(a, b, d); Theorem H(d), (H*) |
| **CH6** split-command node | 0 | **1**: (S1) Prop. I(b) is exact for an **observed** state. In the host the state is latent, and the joint input–output method then needs as many independent references as inputs (d_ψ ≥ d_u + d_r), which her act's residual cannot supply. (e) is asserted as "standard", not shown | 5 | Lemma D (typing); **Prop. S(a)–(h)**, including 𝒩_r ⇒ 𝒩_♮ (so (s) meets Miles's null), (d)'s cross term, and (f) (the input version is 𝒥^s); Prop. I(b) **with** the BΨ^u term (which CH1's (IR) lacks); §7.1 (softmax Jacobian ≤ ½; row 2 complete) |

**Fatal: none.** Every serious objection has a repair that keeps its design's core (§§4–9).

**Picks** (reasons in §10):
- **Most original: CH6.** The separable effect becomes a typing fact of her model by splitting her command at R1′'s forward wires. That effect is identified from her own life through a Markov exclusion, and the disagreement between its two identification routes is learned as a test of her own adjustment.
- **Boldest: CH4.** It ties day-scale dynamics to minute-scale dynamics by one random-clock subordination with a learned law in scale.
- **Strongest operation: CH3's account** (Lemma 0, (E1), Theorem P, (Drift)), with CH2's ledger as the certainty state of the same host.

---

## 2. Were the round-CG serious objections repaired?

| CG objection (critic-CCG1.md) | Where answered in CH | Verdict |
|---|---|---|
| CG1 S1: (CW) exceeds Fisher where the latent is poorly seen | CH1 Prop. 4 (PE per tick); CH2 Prop. 1–2 (PE in window sums, (PE2), (OI) at close); CH5 (Φ-PE) | **CH2: repaired**. I re-derived the Cauchy–Schwarz step: it holds for any predictive law. **CH1: over-repaired.** Its per-tick Kronecker scalar is generically 0 (CH1 S2). CH5: correct as a valued quantity |
| CG1 S2: forgetting vacuous for the run | CH3 Theorems E, G, P, J; CH1 Prop. 3 | **CH3: repaired per head**, with the joint row still lossy (CH3 S1). **CH1: not repaired.** Its diagonal is the floor rate Lemma 0 condemns (CH1 S1) |
| CG2 S1: curiosity never spent | CH2 Prop. 9; CH5 Σ^V, Prop. D, Theorem H | **Repaired, as a stated consequence.** Both designs carry two open exponents. CH2 Prop. 9 and CH5 H(d) give the same ratchet speed: Δs² = η(1 − ϑ_V)c𝔊n_c(1 − γ)²/κ′ per write |
| CG2 S2: newborn result needs a symmetric range | CH5 Prop. N; CH2 §5.2 | **Repaired** (re-derived, §8.2) |
| CG3 S1: replay re-credits the habit to hindsight | CH5 Prop. R; CH2 §5.1; CH4 §10 | **CH5: repaired exactly.** CH5's Prop. R(d) also shows that the softer repair I proposed last round (re-placing draws by decision-time responsibilities under replayed parameters) still leaks at O(1/N_eff). **I withdraw that repair.** CH2 §5.1 adopts it and should drop it (CH2 m6) |
| CG3 S2: 3.6 h is per head | CH3 §3.5; CH2 §10 | **Repaired** (3.6 h is the silent per-head time) |
| CG4 S1: instrument fails after the first tick of a hold | CH4 Lemma D, Theorem I′; CH5 (Φ-IOR); CH6 Prop. I(a) | **Repaired** (counterexample re-derived) |
| CG4 S2: S′(a) needs causes to agree to 10⁻⁵ | CH4 Theorem S″; CH3 §7.2 | **Repaired** (blocks given the bank's path; the bank's forgetting by evidence) |
| CG5 S1: Prop. 3 is not for the mixture run | CH3 §4.3 and Theorem P (run against the exact filter); CH1 Prop. 3 (adds L_m) | **CH3: repaired.** CH1: the merge loop is added, but its condition inherits CH1 S1 |
| CG6 S1: the gain matrix omits level 2's update | CH1 Prop. 3(a); CH3 §7.1; CH6 §7.1 | **Repaired three times, consistently** (fixed gain per epoch, one Kalman metric, softmax Jacobian ≤ ½) |

---

## 3. Cross-cutting findings

**Z1. Evidence-paced forgetting, sharpened.** CH3's (E1) is correct and attained. In a long dwell, though, the smoothed odds **saturate**.
- In a two-state floored sticky chain with per-tick likelihood ratio e^κ, the exact backward-conditioned kernels give p*Λ_t → e^κ − 1 (e1.py: 0.648, 0.0513, 0.0101 at κ = 0.5, 0.05, 0.01; e^κ − 1 = 0.649, 0.0513, 0.0101). So δ(R_t) ≥ e^{−κ}.
- Forgetting therefore runs in two parts:
  - a **delay** of about log(1/εβ)/κ ticks, which is CH3's number and correct as a delay;
  - then contraction at e^{−κ} per tick, i.e. **one e-fold every 1/κ ticks**.
- CH3's sentence "δ(R_t) ≤ ½ as soon as log Λ_t ≥ log(1/εβ)" can never be met when κ < log 2: Λ cannot reach that size.
- The exact product of δ's equalled the true TV at every n (0.841, 2.4·10⁻⁴ at κ = 0.5; 0.39 at κ = 0.05, n = 100; 7.8·10⁻⁴ at κ = 0.01, n = 1000).
- **Forgetting time ≈ (log(1/εβ) + log(1/tolerance))/κ ticks.**

**Z2. Per-head products, not products of per-head gaps.**
- When the conditioned chain is a product (no explaining away), couple each head separately from an optimal coupling of the two starts. Then

  TV(joint at n) ≤ Σ_h Π_t δ(R^h_t),

  which is H times the slowest head's rate.
- Iterating the one-step joint coefficient 1 − Π_h(1 − δ^h_t) instead gives a rate set by the **product** of the heads' gaps Π_h κ_h: 10⁻⁸ at H = 8, κ = 0.1. That is Report 83's vacuity in a new form (CH3 S1).
- CH3's own (E-vec) per-head vector form is the right object, and so are CH1's per-head distances. Only the iterated scalar joint coefficient is lossy.

**Z3. Lemma 0 is true for one kernel, not for multi-step blocks.**
- Outer diagonal scalings cancel in Birkhoff's cross-ratio, so a predict step's coefficient never sees evidence (lem0.py: 1 − τ unchanged at every outer scaling).
- But an evidence scaling **between** two predict steps changes the block's coefficient. For a three-state floored chain with ε = 10⁻³, 1 − τ(PDP) rises from 0.0013 to 0.18 as one likelihood goes from 1 to 10⁶.
- So Birkhoff on evidence-sandwiched blocks can credit evidence (the route of Atar–Zeitouni-type high-signal-to-noise results). Lemma 0 condemns per-step Birkhoff bounds, not the Hilbert metric (CH3 m2). The repair is one word: "per step".

**Z4. A Kronecker scalar per tick is the wrong shape for latent regressors.**
- CH1's α_t is the largest α with α(m mᵀ ⊗ Σ̄⁻¹) ⪯ ψᵀS⁻¹ψ. The right side has rank ≤ d_o, and its range is spanned by m ⊗ Hᵀe_i **plus** the sensitivity terms HK∂m/∂K. The left side's range is {m ⊗ w}.
- Generically the two ranges meet only at 0, so α_t = 0 (pe_alpha.py: d_ℓ = 2; α ≈ 10⁻¹⁰–10⁻¹² for any non-zero sensitivity, at d_o = 1, 2, 3; α > 0 only when the sensitivity is exactly 0 and d_o ≥ d_ℓ).
- CH2 avoids this by summing (PE) over the window **before** projecting (its Π_b). That is the right order, and the same lesson as window-sum clipping: **sum first, then project or clip.**

**Z5. One identity for impulse responses.** With her policy in the loop, her own later commands respond to her residual (Ψ^u_k ≠ 0 for k ≥ 1). Any recursion for impulse responses must carry BΨ^u_k:
- CH6's Prop. I(b) does;
- CH1's (IR) does not. In ir.py, with a need-driven policy u = −0.7b + ε, (IR) as written gives A = 0.25 against a true 0.60. Adding BΨ^u gives (A, G, B) = (0.55, 0.80, 0.43) against (0.6, 0.8, 0.5).

Both designs need the state the recursion is written on to be observed. In the host it is a latent stalk (CH6 S1).

**Z6. "Value = expected credit" must pass through the same map as credit.** CH2 (Prop. 7) and CH5 (Prop. C) both state it. Credit, however, passes through a projection (Kronecker family), a deflation (δ_𝒞 or (Cert)'s λ_min) and a world check (ρ_b), and value does not. The repair is common to both: value the expected **post-map** credit,

  Φ^val_b(u) := Π_b∘(1 − δ_𝒞)ρ_b(T_b + E_{do(u)}Σ𝕀) − Π_b∘(1 − δ_𝒞)ρ_b(T_b),

with δ_𝒞 and ρ_b frozen at decision time. Take the expectation of ΔΣ, not ΔΣ of the expectation (operator convexity of X ↦ (A + X)⁻¹ makes the plug-in an over-valuation). CH5's (Φ-IOR) for command units already does this correctly, because its credit has no deflation.

---

## 4. CH1: the copied law tower

### 4.1 Strongest form
One box type (two-port contracting laws, sheaf relations, chains, habit) run three times on one copied wire, with a **split step** R·K per tuple. The step gives one Euclidean Lyapunov norm for every item, tuple, head, section and cross-edge:
- ‖K_J‖ ≤ e^{−hc_ℓ} by (M) or the dormant law;
- ‖R‖ ≤ 1 because sym(𝕃^{(2)} + L^×) ⪰ 0.

The tower is bounded for every act and map by a cascade with no small gain. Level 2 is closed with a fixed epoch gain. "Off" is given in three forms on one node set, with two that pass the sharp null:
- **cH**, a common-innovation habit world: the natural effect of her model in innovation form;
- **sep**, the separable form.

The copied wire is pooled per block by her own prequential evidence.

### 4.2 Audit
- **Prop. 1: holds.** The splitting error is not a model error, because (SS) is the model.
- **Prop. 2: holds.** For (c) the bound (input + ‖K̄‖ sup‖o − ĥ‖)/a_N follows from the predict's factor (1 − a_N) alone; the factor ‖I − K̄Ĥ‖ is unused.
- **Prop. 3(a): the matrix is correctly built**, now including level 2's entries; its condition is the problem (S1).
- **Prop. 3(b)'s table: arithmetic holds** (2εβ_min per tick at 10 Hz: 32 s, 4.3 min, 43 min, 7.1 h). These are **silent** times.
- **Prop. 5(c): holds.** For each ω, either V_ℳ is unmoved or b ignores it, so the coupled value equals the do(u) value. H2's and H2b's numbers agree with CH6's Prop. S(c, d).
- **Prop. 7(a): holds.** With Δ ~ 𝒩(0, τ²), level 1's information about θ is (I¹⁻¹ + τ²)⁻¹, so the weight is 1/(1 + τ²I¹).

### 4.3 Objections and repairs

**S1 (serious). Prop. 3's diagonal cannot carry the forgetting it is asked to carry; the ε_act rule buys nothing.**
- The diagonal τ_{ℓh} = 1/(1 + 2ε_hβ_min) is a per-step Birkhoff factor. By CH3's Lemma 0 it is blind to evidence.
- ρ(𝐆) < 1 then needs every off-diagonal entry in head h's row (explaining away L_{hh′}/4, the Gaussian loop L_{qG}(L_{Gq} + L_m), the query couplings) below 2ε_hβ_min. That is 3·10⁻³ for the fastest head in the table and 4·10⁻⁶ for the slow ones.
- L_m = ½√(s̄λ_max(Λ)) does not shrink as items mature, so (d)'s condition fails for every slow head whatever the act does.
- The structural rule "no command modulation below ε_act" removes only the act's entry from those rows, and those rows still do not contract. The rule costs expressivity (CH1's own failure mode 6: a mood she regulates by acting cannot live in a slow head) and delivers no theorem.
- **Repair (keeps the per-head projected filter):** each head's update in CH1's Boyen–Koller filter is the exact filter of a head-h HMM whose likelihood is ℓ̄^h_t at the other heads' marginals. So CH3's backward-conditioned kernel applies per head:
  - replace τ_{ℓh} by δ(R^h_t) ≤ 1/(1 + ε_hβ_{j*}Λ^h_t), and the d_H distances by TV (via 2tanh(d_H/4));
  - keep the off-diagonals as the dependence of ℓ̄^h on q_{h′}.
  - The condition then reads against 1 − δ^h_t, which is O(κ_h) wherever evidence separates the head's items (Z1).
  - Drop the ε_act rule, or keep it only as a stated inductive bias with its cost.

**S2 (serious). The awake law write is degenerate: α_t = 0 generically (Z4).**
- §3.3 writes the coefficient statistics at the filtered mean with weight w·α_t, α_t from (PE) per tick.
- For a d_ℓ = 16 stalk the left side has rank 16 and the right side rank ≤ d_o. Even when d_o ≥ 16, the sensitivity term misaligns the ranges, so α_t ≈ 0. Laws on latent stalks then learn only at stretch close, through (Cert).
- H3 checks the scalar case, where no misalignment can occur.
- **Repair:** adopt CH2's order. Accumulate ψᵀS⁻¹ψ over the open stretch (T_b), and project once onto the MNIW family with CH2's Π_b (α_b from the window sum, the SDP when needed). The awake credit then comes from the window, not the tick.

**S3 (serious). (IR) omits the feedback of her own commands and assumes an observed state (Z5).**
- Her act is need-driven, so h_u(ℓ) ≠ 0 for ℓ ≥ 1. The term B h_u(ℓ) is missing from (IR), and A absorbs it: 0.25 against 0.60 in ir.py. G was not biased in my two settings, but nothing in (IR) protects it in general.
- "Her law first-order in the stalk" also needs the stalk observed, and only her body is.
- H4 had no policy feedback and an observed state, so it could not show either issue.
- **Repair:** use CH6's Prop. I(b) recursion, h_b(ℓ + 1) = Ah_b(ℓ) + Bh_u(ℓ) + Gh_r(ℓ), with B from IOR′ (CH4) as a known term. For the latent case, apply CH6 S1's repair: hold A and B at their lived posteriors and identify only G.

**Minor.**
- **m1.** Prop. 4(b) says "clipping is on window sums", but writes CG3's per-stretch α_e = clip λ_min(…), which CH2 shows over-credits ×1.4–×6 (re-checked: ×1.3–×4.1). Use CH2's window-sum projection.
- **m2. (BK) mixes units.** Boyen–Koller's ε is a per-step **KL**. Discarded mass δ^B is a TV quantity, and its KL against a β-proportional residual is about δ^B·log(1/(ε_bβ_min)). Also, BK's rate with interacting clusters is (γ/r)^q (their Theorem 5), not min_hε_h(1 − interaction). State both, or use CH3's Theorem P in TV.
- **m3.** (M) must be enforced on θ + Δ_law at level 1 as well as on θ. Say that the projection runs on both.
- **m4.** With a fixed P̄_N per epoch, level 2's precision does not rise within an epoch. "Its certainty is earned only from him" now holds per epoch, at the epoch refresh. State how P̄_N is computed (the steady Riccati at the epoch's point, with his channel noise only) so that R1′'s ledger remains true.
- **m5.** cH's value where paths exist depends on the chains' coupling ("sharing jump clocks where rates agree"), which is not unique (Prop. 5(f) says so). Name one canonical coupling (the maximal synchronous one), or report cH as an interval over couplings.
- **m6.** Prop. 3(b)'s time constants are silent-world times. Label them so, beside CH3's evidence-paced times.

### 4.4 Learned versus set
Clean, with the additions in S1: the ε_act rule is structural and its only stated purpose fails. ε_h⁰ is no longer "the forgetting constant" once S1's repair holds; it is a dwell prior (CH3 §3.5).

---

## 5. CH2: the run-information ledger

### 5.1 Strongest form
- One certainty state per learned block, defined against the information the **filter she actually runs** carries.
- Awake, the optimal linear estimating function in her prediction errors, Ψ̄S̄⁻¹Ψ̄ᵀ. By Cauchy–Schwarz on the score and any zero-mean moment, it is below the conditional Fisher information for **any** predictive law, mixtures and beams included.
- Second-order moments recover the Fisher information exactly for a Gaussian predictive.
- Stored observed information per stretch, replaced in replay (memoized), clipped only as a window sum.
- A valid Schur deflation across co-supported blocks, and a one-sided sandwich world check.
- One formula intended for both credit and curiosity.

This is the correct certainty object for the line.

### 5.2 Audit
- **Prop. 1: holds.** Cov(g, e) = ∇ŷ̄ by differentiating E_θ[e] = 0, and Var(g) ⪰ Cov(g, h)Var(h)⁻¹Cov(h, g). For a Gaussian predictive, (PE2) = J, because (e, vech(eeᵀ)) are its sufficient statistics.
- **Prop. 2, 3(b), 4(b, c): hold.**
- **Prop. 5: holds.**
- **(W): holds.** V̂ ⪯ λ_maxĤ implies ĤV̂⁻¹Ĥ ⪰ Ĥ/λ_max.
- **Prop. 9: holds** and agrees exactly with CH5 Theorem H(d): with v = ½c𝔊Σ*²n_cκ′x² and Σ* = (1 − γ)/(κ′s²), both give Δs² = β(1 − ϑ_V)c𝔊n_c(1 − γ)²/κ′ per write.
- **The window-sum finding against CG3: holds.** k2.py, 300 stretches of 200 ticks, at the true k: negative in 28 %, 43 %, 39 % of stretches; over-credit of per-stretch clipping ×1.32, ×4.11, ×3.18 at (0.5, 10), (0.5, 100), (0.7, 100). CH2 reports 27/44/36 % and ×1.38/6.1/2.5; the ratios are noisy, and the sign and size agree. I passed (Cert) last round; that was wrong in this regime.
- **Tangent restart at tags:** in the scalar cases I checked it lowers credit (restart.py: (0.9, 1, 100): 0.861 at L = 200 against 0.887 unrestarted and Fisher 0.931; (0.98, 1, 1000): 8.78 against 10.12 and 10.23). It is conservative there; see m3.

### 5.3 Objections and repairs

**S1 (serious). Prop. 7(a) "credited = valued" is not an identity for the ledger as defined (Z6).**
- Credit is ℐ^cert_b = ρ_bΠ_b((1 − δ_𝒞)T_bb). Value is ΔΣ_b(u) = Σ_b − (Σ_b⁻¹ + Φ_b(u))⁻¹ with Φ_b the **raw** expected (PE) sum.
- So value exceeds credit by:
  - the deflation (1 − δ_𝒞): median ×2 in K4's own instances;
  - ρ_b;
  - the Kronecker projection's α_b ≤ 1;
  - the plug-in of E[Σ𝕀] inside a convex map. E(A + X)⁻¹ ⪰ (A + EX)⁻¹, so the plug-in reduction is the larger.
- Curiosity therefore values information the ledger will not credit, which is exactly what Prop. 7 and §0 say never happens.
- **Repair:** define Φ^val as in Z6 (the post-map increment, δ_𝒞 and ρ_b frozen at decision time), and take E[ΔΣ] over the predicted increments, not ΔΣ of their mean. With the (V-PE) augmented rollout this is one more moment per candidate. (a) then holds as stated; (b) and (c) are unchanged.

**Minor.**
- **m1.** Prop. 6 is stated at θ̄_t, while stored I_e are computed at the means of their close or last replay. State the theorem at the stored means, or recompute.
- **m2.** θ̄ are the free energy's means (of the ideal model), not a mode of the run model's cut likelihood. Prop. 4(a)'s positivity therefore need never hold, and §2.4's hold could last indefinitely in some directions. **Repair:** where T_b is indefinite, certify the window's (PE2) compensator sum Σ J (always PSD and below Fisher) in place of its (OI).
- **m3.** Restarting tangents changes the reference to the tag-conditioned likelihood. It was conservative in every scalar case I ran. No general inequality between the cut likelihood's information and the uncut one is given; say so.
- **m4.** §0's "never credited with information she could not have valued" contradicts Prop. 3(b) (the close upgrade credits more than (PE) valued). Delete the half-sentence or value the close upgrade.
- **m5.** (W)'s λ_max of a noisy ratio is biased above 1 under a correct model by about √(p_b/n). Say that this is the cost of one-sidedness.
- **m6.** §5.1 adopts my round-CG softer repair (re-placing draws by decision-time responsibilities under new parameters). CH5's Prop. R(d) shows that it leaks at O(1/N_eff). Adopt CH5's exact rule.

### 5.4 Learned versus set
Clean. The moment set ((PE) versus (PE2)), the tag cut and the low-rank storage are argued, and every approximation errs low. ϑ_N and ϑ_V are open.

---

## 6. CH3: evidence-paced forgetting

### 6.1 Strongest form
A diagnosis and a replacement.
- **Diagnosis (Lemma 0):** every rate in round CG was a per-step Birkhoff factor, and those are invariant under Bayes's diagonal scalings. So they could only report floors.
- **Replacement:**
  - the backward-conditioned kernels R_t, independent of the start law, with Dobrushin coefficient ≤ 1/(1 + p*Λ_t). The floor enters as prior odds that evidence must beat;
  - per-head TV rates on the **joint** beam;
  - (G1): the Kalman update contracts the filter's own error energy by (I + S)⁻¹, so contents forget at their observability;
  - Theorem P: the run is compared with the exact filter, with discarded mass weighted by the future's support. Under her own predictive the expected weight is ≤ 2;
  - (Drift): learning destabilises the run iff (1 − δ) ≤ L₁L₂, **independently of the learning rate**, which sets only how fast learned content forgets its start.

Narrowed honestly against Boyen–Koller (read in full), Rebeschini–van Handel, Del Moral–Guionnet and van Handel.

### 6.2 Audit
- **Lemma 0: holds** for a single kernel and outer scalings (see m2 for scope).
- **(E1): holds and is attained.** I re-derived the proof (R(x, j*) ≥ p_xw*/(p_xw* + (1 − p_x)w₂)). e1.py: the exact δ equals 1/(1 + p*Λ) to four digits whenever one competitor binds.
- **(E0): holds.** The product of exact δ's equalled the true TV in every case I ran.
- **(E-prod) one step: holds** (CH3's E6).
- **(G1): holds**, re-derived. With a shared covariance, e⁺ = (I − KH)e⁻ = P⁺(P⁻)⁻¹e⁻, so e⁺ᵀ(P⁺)⁻¹e⁺ = e⁻ᵀ(P⁻)⁻¹P⁺(P⁻)⁻¹e⁻ = zᵀ(I + S)⁻¹z. 1/(1 + s) ≤ 1 − s/(1 + s̄) gives the inequality.
- **(G2) predict step: holds:** Aᵀ(APAᵀ + Q)⁻¹A ⪯ (1 + λ_W/σ̄)⁻¹P⁻¹ for ‖A‖ ≤ 1.
- **Theorem P: holds**, including E_y[‖(μ − ν)β‖₁/μ(β)] = ‖μ − ν‖₁ under μ's predictive.
- **(Drift): holds.** For a nonnegative 2×2 matrix, ρ < 1 iff I − M is a nonsingular M-matrix, i.e. (1 − δ)η > L₁ηL₂.

### 6.3 Objections and repairs

**S1 (serious). The joint statement in §0 and §8 is a product of per-head gaps (Z2).**
- §0 ("across heads the joint coefficient is at most 1 − Π_h(1 − δ_h) ≤ Σ_hδ_h") and §8's second row iterate a one-step joint coefficient.
- With saturated per-head coefficients δ_h ≈ e^{−κ_h} (Z1), 1 − Π_h(1 − δ_h) ≈ 1 − Π_hκ_h: 1 − 10⁻⁸ at eight heads with κ = 0.1.
- Σ_hδ_h ≥ 1 as soon as two heads have δ ≥ ½, which is the usual case.
- So the headline joint row repeats the round-CG vacuity with evidence gaps in place of floors.
- **Repair (one line, already implied by CH3's own (E-prod) proof):** with product conditioned kernels, TV_joint(n) ≤ Σ_hΠ_tδ(R^h_t)·TV_h(start), by independent per-head maximal couplings from an optimal coupling of the starts. With explaining away, state the joint result through (E-vec)'s per-head vector in the Perron max-norm, as §3.4 already does, and drop the scalar row.

**Minor.**
- **m1. Saturation (Z1).** Restate §3.5:
  - the forgetting time is a delay log(1/εβ)/κ plus one e-fold per 1/κ ticks;
  - "δ ≤ ½ after 13.1 nats" is reachable only when κ ≥ log 2.
  - The ablation predictions ("raising ε tenfold shortens evidence-rich forgetting by log 10/κ") stand.
- **m2. Lemma 0's scope (Z3).** "No Birkhoff-based rate can ever credit evidence" is true per step, false for multi-step blocks with evidence inside (lem0.py: 1 − τ(PDP) from 0.0013 to 0.18). Say "per step".
- **m3. A_s's worst case.** The floor's residual spreads ε_b by the **joint** base law, so β_min is a product over heads (≈ 512⁻⁸ at eight heads). The pathwise worst case 2/(ε_bβ_min) is then ~10²²; only the expectation (≤ 2) is informative. State it so.
- **m4.** The order ≺ is "fixed at birth", but heads and items are born during life (CG3's splits, CF6's births). Say where a newborn head enters ≺ (last, by default) and that the triangular claim holds for that rule.
- **m5. (Drift) at λ_d = 0.** η_t ~ 1/n, so Π(1 − η_t(1 − L₁L₂/(1 − δ))) decays polynomially, not exponentially. "Never forgets its start" is too strong; "forgets it polynomially" is right.
- **m6. (E-vec) beyond c^prev = 0** is a sketch, as stated. Keep only the triangular case in §8.

### 6.4 Learned versus set
Clean and improved. ε_h⁰ is now argued as a dwell prior; λ_d and λ_d⁰ are surfaced as paces at `mourn.drains`; ≺ is structural and argued; the reads (m_t, g_t, A_s, δ, Λ) feed nothing.

---

## 7. CH4: the renormalised instrumented hierarchy

### 7.1 Strongest form
- **Lemma D:** any decision-time regressor is a valid instrument, and any decision-time baseline is a control variate. So the k-step **held-step response** is identified at every lag, under any misspecification and confounding.
- **Prop. H:** the lags give confounder-free Markov parameters (Ho–Kalman), i.e. the world's own propagation along the directions her command excites.
- **Coarse windows:** a reduced form that is always exact, and 2SLS with a Sargan-testable exclusion.
- **Scale blocks:** one certified fine transport run on per-scale negative-binomial clocks, 𝒢_b = P_b(I + (m_b/a_b)(I − P_b))^{−a_b}. The clock, gain and amplitudes follow a learned law in scale with exchangeable departures. This gives:
  - one cone certificate for all scales;
  - an exact self-similar fixed point and a Markov limit;
  - a posterior for unseen scales whose width is carried.
- **K4:** the cost under each reading, through a shadow filter that keeps identification and loses only efficiency.

### 7.2 Audit
- **Lemma D and Theorem I′(a–c): hold.** Re-derived: M_k = bΣ_{i<k}a^i = 0.700, 1.260, 1.708, 2.066 at a = 0.8.
- **Prop. H: holds** (a = M₂/M₁ − 1 = 0.80).
- **(T-tied): holds.** E[z^{N′}] = (1 + (m/a)(1 − z))^{−a}, a power series with nonnegative coefficients convergent on the spectrum of a σ-stochastic P, so 𝒢_b is a convex combination of positive maps.
- **T1(a, b): hold.** A sum of maps into 𝒦_α maps into 𝒦_α, which also covers the collapsed Ā^b.
- **T2(b): holds** under its hypotheses. **T2(c) holds** as b → ∞.
- **S″(b): holds** (a lower-triangular cascade with polynomial prefactor).
- **Event counts: re-derived** (b = 20: 2¹⁹ ticks = 14.6 h; 25 lived events a year at 1 h a day; offline windows stop at b = 12 because 2¹² > 2400).
- **The shadow:** σ(D^sh) ⊂ σ(D), so Lemma D holds with shadow regressors.

### 7.3 Objections and repairs
No serious objection. Minor:
- **m1. (c3)'s bound is loosely stated.** Per hold the information about a command block is (GᵀS⁻¹G) ⊗ εεᵀ: **rank one in the input direction**, whatever the number of lags. State it that way ("each hold teaches one input direction"), which is sharper than "d_ψ independent draws".
- **m2.** The cross-lag residual covariance is called Toeplitz in lag pairs. The baseline error grows with lag, so it is not stationary. Use an unstructured MNIW over K_max lags, or a banded one; validity is unaffected (sandwich).
- **m3. Exogenous T_c.** Lemma D's selection argument needs T_c independent of outcomes. Any state-dependent interruption of a hold, or any reflex or co-speech output that moves her face inside a hold in response to outcomes ε moved, puts the closed loop inside "held". State that M_k is then the response with those loops, and that G^{(k)}'s rollout must include them for (b)'s "equals the truth when propagation is right".
- **m4. "Evidence counted once by invertibility"** (inherited from CG4).
  - Invertibility makes the product of per-scale predictives a valid density of the stream. It does not make it the right one: it is a model of cross-scale independence of the coefficient processes given their own pasts.
  - Where scales are dependent, the bank's Bayes step over-sharpens.
  - **Repair:** state it as a model assumption, and let CH2's world check (W) deflate the bank's certified information; or condition each scale's block on the next-coarser block's state (tree-structured, as in wavelet HMTs).
- **m5.** G^{(k)}'s backward vector is written f̄ᵀσᵀĀ^i, which is not a well-formed product. It should be Σ_kμ_kσᵀ𝒪_kĀ^i (the predictive mean's row form). The normalisation term vanishes because σᵀĀ = σᵀ; say so.
- **m6.** §0's "the day-scale blocks are learned by living" should carry Prop. L's and T2(d)'s qualification.
  - Until δ_b and the rank-one adapter learn (b = 19–20: years), a day-scale block can only express **fine dynamics on a slower clock**.
  - Under a contracting fine transport and γ near 1, coarse blocks then carry only their rest.
  - So the slow state learned early is the self-similar extrapolation, and the family restriction is a second structural assumption beside Prop. L(c)'s.

### 7.4 Learned versus set
Clean: β, τ² and δ_b are lived; the Haar transform, the subordination form and the law class are structural and argued; ḡ is a certified cap; the off-time rule for self coordinates is placed at `own.time`.

---

## 8. CH5: the decision-time dual act

### 8.1 Strongest form
The act is the minimiser of one free energy over **distributions** on her real range:
- expected need cost plus caution, minus probing, plus KL to the habit;
- probing valued as the instrument's information (GᵀS⁻¹G) ⊗ (ψ − μ_p)(ψ − μ_p)ᵀ, stacked over the hold's lags.

Its first variation gives the tilt centred on the act's own mean, with a computable linear correction. Curiosity is valued against a covariance that regrows only by learned drift, with a rate identity. Theorem H bounds the habit's log-widening by spent curiosity and gives a stationarity condition (H*). The newborn's pull on an asymmetric range is ½κ₃[A_𝒱 − A_𝒞]. Act credit (habit and instrument) is measurable at decision time and outside replay.

### 8.2 Audit
- **Prop. A(a–c): hold.**
  - The variation of E_p[v(u; μ_p)] in p is v + g_pᵀ(ψ − μ_p).
  - With v quadratic in ψ − μ_p, g = −E_p[A(ψ − μ_p)] = 0 exactly.
  - Centring v on μ_{p*} rather than μ_π feeds back only at O(‖A‖²): the expansion gives a linear tilt (μ* − μ_π)ᵀA(ψ − μ_π) of second order.
- **Prop. B: holds.** S = [[1, a], [a, 1 + a²]] and G = (1, 1 + a) give GᵀS⁻¹G = 2 exactly; the per-lag sum is 1 + (1 + a)²/(1 + a²) = 2.976.
- **Prop. N: holds.** The first-order shift under e^{½ψ̃ᵀAψ̃} is Cov(ψ, ½ψ̃ᵀAψ̃) = ½κ₃[A], and κ₃(half-normal) = s³√(2/π)(4/π − 1) = 0.218s³. The signs are right (A_𝒞 enters with a minus because 𝒞 is a cost).
- **Prop. R(a, b, d): hold.** (d) is a correct correction of my round-CG repair (§2).
- **Theorem H(d) and (H*): hold** under the discount rule S ← (1 − r_h)S + r_hS₀. They agree with CH2 Prop. 9 (§5.2).

### 8.3 Objections and repairs

**S1 (serious). Prop. C ("valued ≤ credited") fails for non-command units in the matrix case (Z6).**
- (Φ-PE) values the per-direction prediction-error information. The credit it is compared with is CG3's (Cert) α_eC_e, with α_e = λ_min of the observed-to-complete ratio over the **whole block**. In every direction better seen than the worst, credit is below (PE), and so below value.
- Under CH2's ledger (the design's own fallback) value exceeds credit by (1 − δ_𝒞)ρ_bα_b (CH2 S1).
- The "∎" is attached to an inequality that holds only in the scalar cases checked last round. The text admits no general proof.
- **Repair:** value the post-map credit, as in Z6. For command units (Φ-IOR) is already exact, because IOR's credit has no deflation. Keep Prop. C only for that half.

**Minor.**
- **m1. Theorem H(b)'s "≤" has a remainder of the wrong sign.**
  - For a quadratic tilt the target's log-det change is −log det(I − cAS) ≥ c·tr(AS); and log det(S + η(T − S)) − log det S ≤ η·tr(S⁻¹T − I).
  - So the exact bound is Δlog det S ≤ η_w Σ_i x_i/(1 − x_i), with x_i the eigenvalues of (1 − ϑ_V)AS. This gives the clean form η_w(1 − ϑ_V)tr(AS)/(1 − (1 − ϑ_V)λ_max(AS)).
  - Use it. The scalar N2 evidence is then not needed for the quadratic case.
- **m2. Prop. A(d)'s value of 𝔽.** At the fixed point, KL(p‖π) = E_p[−𝒥 − 𝒞 + v + gᵀψ] − log Z, so 𝔽 = −log Z + g_pᵀμ_p (since 𝒱 = E_p[v]). The printed form carries a zero term E_p[v] − 𝒱(p) and the wrong sign on g.
- **m3. Prop. D(c)'s rate identity** is a balance of all credited information against regrowth: the habit's spread, watching and replay spend V too. "Realised probing" there should read "realised credited information".
- **m4. A consequence to state.** In a still learned world Σ^V → 0 while caution keeps the filter's Σ (with floors). Under any deficit A = A_𝒱 − A_𝒞 → −A_𝒞 ≺ 0: the cautious turn-off becomes permanent, and the act narrows exactly where IOR and CH6's Prop. I need excitation. Not a defect of the derivation; list it beside ϑ_N and at `ache.ages`.
- **m5.** The survival-weighted stacking puts E_T inside a concave ΔΣ, which over-values relative to realised hold lengths. It is small, and it errs the wrong way for "valued ≤ credited". Take E_T outside.

### 8.4 Learned versus set
Clean. ϑ_N and ϑ_V are open; r_h and η_w are paces; the drift bank's levels are hyperparameters of learning; ψ̄ is argued as a design centre. The floors versus learned drift split depends on what the host calls learned (CH3's λ_d⁰ versus λ_d). Say that Σ^V = Σ when λ_d⁰ = 0 and rows' ε_h are learned.

---

## 9. CH6: the other's node with a split command

### 9.1 Strongest form
His kernels form one typed subgraph whose boundary defines the node (r, a^M). Her command's forward wire into it is copied, so the **separable effect** is well defined by typing, with no decomposition assumption about the world (Lemma D). Three "off" estimands are written on one object, with their nulls under mixtures:
- (s) meets the sharp null at the reaction, which contains Miles's null at the node;
- (c) needs the deciding configuration to be pre-treatment;
- (m) fails even with pre-treatment heterogeneity, through the quadratic cost's u × r cross term.

"Given the situation" taken as input is (s), and taken as condition it is evidential. The node's edge is identified by the Markov exclusion with her act's residual as reference, exactly where his reaction makes (s) differ from TE. The two routes' disagreement becomes a learned inflation on what only adjustment reaches.

### 9.2 Audit
- **Lemma D (typing): holds** as a statement about her model.
- **Prop. S: holds.**
  - (b) is per unit. 𝒩_r ⇒ 𝒩_♮ because u^{◁him} reaches her body only through the node.
  - (d)'s mechanism is the same as CH1's H2.
  - (c)'s condition explains CH1's H2b: a cause born in the rollout is post-treatment.
- **Prop. I(b): holds for an observed state.** The recursion carries BΨ^u, which CH1 lacks; noise terms vanish by independence. C-3's table is consistent with that.
- **§7.1: holds.** The softmax Jacobian norm is ≤ ½ and the remainder is bounded by L₂R_N. The (1 − a_N) factor can multiply both terms of C₂₂; the printed form is conservative.

### 9.3 Objections and repairs

**S1 (serious). Prop. I is shown for an observed state; the host's state is latent, and (e) is not "standard" here.**
- (α) is stated on z, her stalks, which the host infers but does not observe. The impulse responses of her filtered state follow the filter's dynamics, not (L)'s.
- With b observed and z latent, (e) appeals to Ho–Kalman. But here both inputs of her body's subsystem, u and r, respond to the **one** reference ε. Forssell and Ljung's joint input–output formula G = G_yrG_ur⁻¹ needs G_ur square and invertible, i.e. **as many independent references as inputs**: d_ψ ≥ d_u + d_r, which fails.
- Identification then rests wholly on (β), a known finite order, with a persistent-excitation rank on the lagged (Ψ^u, Ψ^r) sequences that is neither stated nor checked. C-3 and C-4 use an observed z ∈ R².
- **Repair (keeps the core):**
  - (i) Use her lived posteriors for her own A and B (B from CH4's IOR′, A from her laws) as known terms. Identify only G from the observed-body recursion Ψ^b_{k+1} − CA(…) − CBΨ^u_k = CGΨ^r_k (+ the latent propagation from her model). The rank condition is then on Ψ^r alone, and G's error inherits A's posterior width, carried into the act.
  - (ii) Or state (e) as a theorem with its condition: the block-Toeplitz matrix of [Ψ^u; Ψ^r] over K lags must have full column rank for an order-n realization. Report the minimum K.

  C-3's numbers stand as the observed-state case.

**Minor.**
- **m1.** "Only 𝒥^s is equal to the total effect … whenever …" (§0): CH1's coupled habit-world form cH also meets the sharp null per individual, at the price of a cross-world coupling. Add it as a fourth form in the table (natural effect in innovation form; coupling-dependent), or restrict "only" to single-world forms.
- **m2.** (s) evaluates his kernels at (u, ũ) pairs she has never lived. With bilinear laws that is extrapolation in input space. Say that (s)'s gap is identified only on the input range her habit has covered (positivity in the model's own data).
- **m3.** §4.4's split G = G_∥ + G_⊥ is per law item and per decision-time configuration. With command-modulated rows the span moves with state. State that ∥ is a running intersection of spans (or a precision-weighted union) and how it is stored.
- **m4.** "Lemma D" is also CH4's name for a different lemma. Rename one before the join.
- **m5.** τ̂² inflates G_⊥ by the excess dispersion of D on ∥. That is valid only if the back-door's bias on ∥ is representative of its bias on ⊥ (co-emission directions, where the bias may differ in kind). Say so, and keep τ̂² as an inflation, never a correction.

### 9.4 Learned versus set
Clean. The boundary of 𝔐 and the split are structural and argued; 𝔐's order is copied; G, H, Θ, Δ_M, τ̂² and s² are lived; σ and the co-effect share are operator places.

---

## 10. Picks, joins, the strongest operation

**Most original: CH6.** Turning the separable effect's decomposition and full isolation into typing facts of her own model, by splitting one forward wire, has no precedent I know; Stensrud et al. must assume them about the world. Its Prop. S(f) also cleanly separates feeding a situation as input from conditioning on it as evidence. And the disagreement statistic gives the agent a lived test of its own conditioning assumption.

**Boldest: CH4.** It claims the slow state can be learned from fast data through a learned scale law. That is a real claim about the world's scaling (affine logscale, exchangeable departures), testable over a life, with its extrapolation width carried. If the world is not near-self-similar, the coarse blocks carry only their rest, and CH4 says so.

**Strongest operation(s):** CH3's stability account (Lemma 0, (E1), Theorem P, (Drift)) and CH2's ledger, on the CH1 host. Together they answer the two unsolved items of Report 83: forgetting at a rate that means something (per head, evidence-paced), and one certainty state.

**Joins and special cases.**
- **CH1 is the host.** CH3 is its stability section; its Prop. 3 should be replaced by Theorem E per head (CH1 S1). CH1's per-head BK message and CH3's joint beam are two runs: Theorem P covers the BK projection as one more logged projection (its I_t is a discarded divergence).
- **CH2 is the ledger** for CH1 (replacing Prop. 4; CH1 S2), CH5 (replacing (Φ-PE)), CH6 (G_⊥'s write) and CH4 (item deltas).
- **CH2 Prop. 9 and CH5 Theorem H(d) are the same result** (the same ratchet rate, re-derived).
- **CH2 Prop. 7 and CH5's (Φ-IOR) state one principle,** "value is expected credit". CH5's half is exact; CH2's needs Z6.
- **CH4's Lemma D and Theorem I′ are the instrument** that CH5's (Φ-IOR) values and that CH6's Prop. I differentiates (Ψ's at every lag).
- **CH6's Prop. I(b) is the corrected form of CH1's (IR).**
- **CH1's sep = CH6's (s).** CH4's "given the cause path" = CH6's (c), which fails when her act moves the configuration (CH6 S(c); CH1 H2b). CH1's cH is a fourth, cross-world form.
- **CH5's Σ^V reduces to Σ** when CH3's forgetting is entirely learned (λ_d⁰ = 0, rows' ε_h learned).

---

## 11. Checks

| Id | What | Result |
|---|---|---|
| e1.py | two-state floored sticky chain, ε = 10⁻³, β = ½, per-tick likelihood ratio e^κ; exact backward-conditioned kernels, Dobrushin δ, p*Λ, and TV of two exact filters | p*Λ saturates at e^κ − 1 (0.648, 0.0513, 0.0101 at κ = 0.5, 0.05, 0.01); exact Πδ = TV wherever not at float floor; (E1) attained to four digits |
| lem0.py | Birkhoff 1 − τ of P, PP, PDP and D₁PD₂ for a three-state floored chain (ε = 10⁻³), likelihood scale s = 1…10⁶ | outer scalings: 6.67·10⁻⁴ at every s; inner: PDP from 1.33·10⁻³ to 0.183 |
| pe_alpha.py | CH1's per-tick α with α(m mᵀ ⊗ Σ⁻¹) ⪯ ψᵀS⁻¹ψ, d_ℓ = 2, sensitivity scale 0–1, d_o = 1–3, 50 draws each | α > 0 only at sensitivity 0 and d_o ≥ 2 (median 0.21, 0.54); otherwise median ≤ 1.2·10⁻⁶, typically 10⁻¹⁰–10⁻¹² |
| ir.py | CH1's (IR) with policy u = −0.7b + ε, AR(1) confounder, 4·10⁵ ticks, two response profiles | as written: A = 0.25 (true 0.60), G = 0.80; with BΨ^u: (0.55–0.56, 0.80, 0.43–0.45) against (0.6, 0.8, 0.5) |
| restart.py | CH2's (PE) per tick with exact scalar tangents (gain derivative included), unrestarted versus restarted every L ticks, against Whittle's Fisher | (0.5, 0.5, 100): F 2.92·10⁻⁴, 2.53/2.52·10⁻⁴; (0.9, 1, 100): F 0.931, 0.887/0.861; (0.98, 1, 100): F 21.9, 21.6/20.4; (0.98, 1, 1000): F 10.2, 10.1/8.78 (L = 200) |
| k2.py | exact per-stretch observed information (finite differences of the Kalman log-likelihood at the true k), 300 stretches of 200 ticks | negative 28 %, 43 %, 39 %; per-stretch clip over sum ×1.32, ×4.11, ×3.18 at (0.5, 0.5, 10), (0.5, 0.5, 100), (0.7, 1, 100) |
| by hand | CH4 M_k; CH5 N3 (closed form 2 and 2.976); κ₃ of the half-normal; CH2 Prop. 9 against CH5 H(d); CH3 (G1); CH6 S(b) via 𝒩_r ⇒ 𝒩_♮; CH1 Prop. 3(b) time constants; CH4 event counts | all as stated in §§4–9 |

---

## 12. Proposed slots for round CI (a widening round)

At least half start from fields not yet used. Five of six do; one deepens the strongest line.

1. **CI1, sequential analysis and quickest change detection (new field).** CH3's forgetting time log(1/εβ)/κ is Lorden's detection delay with the floor as the false-alarm budget. Write the operation's discrete part as a change detector:
   - CUSUM or Shiryaev–Roberts statistics per head;
   - Adams–MacKay run-length posteriors;
   - Lai's lower bounds.

   This gives **online** forgetting guarantees (CH3's rates are in hindsight), and a floor chosen by a false-alarm rate rather than set.
2. **CI2, information geometry (new field).** One metric for credit, value and forgetting:
   - the ledger as a Fisher–Rao metric on the block manifold;
   - Boyen–Koller's projection as an m-projection, with its Pythagorean error;
   - learning as natural-gradient flow;
   - "value = expected credit" proved through the same projection (Z6);
   - (Drift) restated in the dually flat geometry of the conjugate blocks.
3. **CI3, econometrics of social interactions (new field).** The node's identification is Manski's reflection problem in a dyad. Bring in:
   - Manski 1993; Brock and Durlauf; dynamic peer-effect identification with latent states;
   - the reference-dimension count of CH6 S1;
   - what a single dyad's life can identify of "his effect on her" under each reading of K4.
4. **CI4, renormalisation group and multiplicative cascades (new field).** Deepen CH4's tying with real RG: decimation maps on the predictive cone, fixed points and their stability exponents, and multifractal cascades (Mandelbrot; Bacry–Muzy) in place of an affine logscale law. That makes "learnable slow state" a statement about which RG fixed point her world sits near.
5. **CI5, interoception and allostasis (new viewpoint).** The need cost is still a fixed quadratic around innate set points. Write the act's cost from allostatic prediction:
   - Sterling's allostasis; Barrett and Simmons's interoceptive predictions; Stephan et al. 2016 on allostatic self-efficacy;
   - set points as learned predictions of need, with satiation kept (Principle 6), and curiosity's spend (CH5) tied to self-efficacy.
6. **CI6, deepening: the joined host written once, with the round-CH repairs:**
   - CH1's box with CH3's evidence-paced per-head diagonal;
   - CH2's ledger with value equal to post-map credit;
   - CH4's frozen instrument;
   - CH5's act under the decision-time rule;
   - CH6's (s) and Prop. I in the latent case.

   Every serious objection here answered, nothing new added.

---

## 13. Sources

All as cited by the designers. From prior reading, not re-checked this round:
- Birkhoff 1957; Seneta, *Non-negative Matrices and Markov Chains* (Birkhoff and Dobrushin coefficients);
- Cappé, Moulines and Rydén 2005 (backward-conditioned kernels);
- Atar and Zeitouni 1997;
- Forssell and Ljung 1999 (joint input–output method; its square-reference requirement);
- Lorden 1971 and Lai 1998 (detection delay), for CI1;
- Manski 1993 (the reflection problem), for CI3.

No web search was needed for this critique.
