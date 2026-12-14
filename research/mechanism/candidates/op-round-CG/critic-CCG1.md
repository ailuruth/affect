# Critic CCG1 on round CG: mathematics and internal consistency (CG1–CG6)

Critic CCG1, round CG (deepening), 2026-12-14. Angle (00-brief.md, Critique): shapes, well-definedness, claimed derivations, theorems and special cases re-derived, stability of the filter actually run, every information count, what is learned versus set.

I am bound by problem-core-operation.md, the round's 00-brief.md, brief.md (Goal, Principles) and the summary and Report 82 in report.md. For every design I checked the round-CF serious objections against critic-CCF1.md (§2). I decide no operator switch.

**No validation was run.** I ran six short checks of equations (Q1–Q6, §11) in /tmp/claude-0/ccg1/. There was no simulation of behaviour, no scripted partner and no benchmark. Each check evaluates one inequality or one estimator's expectation on a scalar linear-Gaussian process or a two-tick hold.

---

## 1. Summary verdicts

| | Fatal | Serious | Minor | Holds as claimed (re-derived) |
|---|---|---|---|---|
| **CG1** run-stable law bank | 0 | **2**: (S1) the calibrated write (CW) exceeds the Fisher information when the latent is poorly seen and weakly persistent (×1.2 at r = 1, ×30 at r = 100, ×290 at r = 1000 for k = 0.5; Q2). Prop. I(b)'s Godambe step ignores that the filtered regressor depends on the law; computed correctly, its "Godambe" bound equals the complete-data information exactly (Q1). (S2) Theorem R's forgetting parts are vacuous for the filter actually run. R2(a)'s beam term δ̄/(1 − τ_joint) is larger than the message's diameter (1 − τ_joint ≈ 4·10⁻⁴⁶ at the stated sizes). R2(c) is proved for a mean-field per-head message the line does not run. (SG), (Eff) and R5's hull inherit c_run ≈ 0 | 6 | Prop. H(a) (re-derived); Prop. H(b) (martingale limit, up to m3); (L-a)–(L-d) (Birkhoff, the tensor-diameter rule; re-derived); R1 (boundedness by cascade, given m1); (SG) as a 2×2 spectral condition; R5's corrected 1/h; Prop. J(a)–(d); the MN identity E_K[KVKᵀ] = K̄VK̄ᵀ + tr(VE⁻¹)Σ |
| **CG2** need-metric dual act | 0 | **2**: (S1) Prop. G′'s "curiosity becomes repertoire and is thereby spent" fails under the line's own forgetting. 𝒱 then stays positive and non-constant in u, so the habit's spread ratchets toward the box. (S2) Prop. 6(a)'s null directional pull at birth needs Y symmetric about rest. For the innate face (activations bounded below at rest) probing creates an inward pull, so the newborn result holds only conditionally | 5 | Prop. 1 (the dual split with weight 1; C7's KL identity); Prop. M (the Jensen correction; 3σ⁴ re-derived); Prop. 2; Prop. 3(b–d); Prop. 4(a, b, e); Prop. 6's evenness (re-derived by a stronger symmetry argument); (FI) for laws is conservative in every case I checked (Q3) |
| **CG3** replayed clone law bank | 0 | **2**: (S1) replay re-credits the habit to hindsight features. Regressing a decision-time draw on smoothed features attenuates the habit's state-dependence and lets it learn from its own consequences, so replay creates habit drift at every ϑ. (S2) Prop. 6 quotes a per-head forgetting time (3.6 h) for a joint message whose own diameter rule gives a rate below 10⁻⁴⁰ per tick, and that number is surfaced as the meaning of the pace ε_min | 6 | (Tick) (sums to 1; f convex); the augmentation (exact); Prop. 2(a–d) (conjugacy, concavity, the (M) projection as an exact constrained optimum); Prop. 3 (feasibility and descent); (Cert) as a Loewner bound; Prop. 4; Prop. 5's evidence (K4 ≈ +20 nats re-derived); Prop. 8 |
| **CG4** instrumented cone hierarchy | 0 | **2**: (S1) Theorem I(a) fails after the first tick of a hold. G_t and the nuisance g are functions of D_t, which contains outcomes that ε_c has already moved. A two-tick counterexample gives slope b(1 + a − â) instead of b (Q5: 1.050 against 0.700). (S2) Theorem S′(a)'s condition needs the bank's causes to agree on transport to within about (1 − τ_B)(1 − θ₁)/θ₁ ≈ 10⁻⁶. So "one contraction for the filter run" holds only where the bank barely matters | 6 | Prop. 1(a–c); Prop. 2(a) (S_α); (B) (re-derived step by step); the SOC margin; Lemma 4 (the cross-ratio Birkhoff, re-derived); Prop. 3(a–c); Theorem R(a–d); Theorem I at the first tick of a hold (exact, including the information count) |
| **CG5** dyadic sheaf mixture | 0 | **1**: (S1) Prop. 3's joint forgetting is not shown for the filter run. Guarded merges make covariances and merge decisions data-dependent, merge weights come from the message (a loop, not a cascade), and pruning resets means to the floor. The additive term then includes κ·diam and is vacuous at τ ≈ 1 | 5 | Prop. 1(a, b, d); Prop. 1(c) (FW₂ spans every two-block PSD edge term); **Prop. 2 (re-derived: the strongest stability theorem of the round)**, including the matrix-fractional merge step; Prop. 4(a–c); Prop. 5; Prop. 6; Prop. 7 |
| **CG6** copied reader | 0 | **1**: (S1) Prop. T3's gain matrix leaves out level 2's measurement update. That is an EKF correction whose gain and linearisation differ between copies and which is not non-expansive in the osc metric used for η. Its diagonal τ̄₀ is the floored joint Birkhoff factor (≈ 1 − 10⁻⁴⁰), so ρ(G) < 1 needs every coupling below that gap | 5 | Prop. N1(a, b); Prop. N2(a–g) (the cleanest "off" form of the round); Prop. T1(a, c); Prop. T2(a–c) ((T2) re-derived; D1 attains it); Prop. C1(a, b) as typing statements; D3 |

**Fatal: none.** Every serious objection has a repair that keeps its design's core (§§4–9).

**Picks.** Most original: **CG6**. Boldest: **CG4**. Reasons are in §10.

---

## 2. Were the round-CF serious objections repaired?

| CF objection (critic-CCF1.md) | Where answered | Verdict |
|---|---|---|
| CF6 S1: (J-NDE) evidential | CG1 Prop. J, CG2 §3.7, CG3 §5.2, CG4 §9, CG5 Prop. 6, CG6 Prop. N2 | **Repaired everywhere** (untilted weights, randomised interventional analogue). CG1 has an inconsistency in which rows take the habit draw (CG1 m4) |
| CF6 S2: satiation habit never learned | the ϑ exponent in all six; sources named | **Repaired**. Two designs add new drift sources that need checking: CG2's kept curiosity tilt (CG2 S1) and CG3's hindsight re-credit (CG3 S1) |
| CF6 S3 / X1: complete-data information for latent regressors | CG1 (CW); CG2 (FI); CG3 (Cert); CG4 (laws retired; IOR); CG5 (per-tick Louis) | **CG1 not repaired** (CG1 S1). CG2 conservative, with a proof gap (CG2 m1). **CG3 repaired correctly.** CG4 repaired for command routes at one step; item deltas carry a residual (CG4 m1). CG5's PSD clipping is anti-conservative (CG5 m2) |
| CF6 S4 / X3: stability per block, not of the run | CG1 Theorem R; CG4 Theorem S′; CG5 Props 2–3; CG6 Prop. T3 | **Boundedness repaired** (CG1 R1, CG5 Prop. 2, CG4 S′(d)). **Forgetting not delivered** in a non-vacuous form by anyone (Y2) |
| CF1 S1: "infinite gap" | CG4 Theorem R(a) | **Repaired**, stated conditionally and correctly |
| CF1 S2: cone condition not convex | CG4 Prop. 2, (B) | **Repaired** (S_α makes it linear; Hildebrand II Thm 5.6; (B) re-derived) |
| CF2 S1: descent fails for the transition used | CG3 §2.1, Props 2–3 | **Repaired** (augmentation exact; every block step is GEM) |
| CF2 S2: mean-field across modules | CG3 (joint beam) | **Repaired in structure**; the rate is misquoted (CG3 S2) |
| CF2 S3: empty `seek.forecast` place | CG3 §5.2 | **Repaired** (the z^M → z^b edge) |
| CF3 S1: act not Lipschitz | CG6 Prop. T3 (TV coupling) | **Repaired** |
| CF3 S2: beams are not positive maps | CG6 T3(d) (floor as input) | **Repaired in form**; the bound is vacuous (Y2) |
| CF4 S1: "floor of surprise" false | CG5 Prop. 4 | **Repaired** (correct, and weaker: CG5 m1) |
| CF4 S2: B^dir not a direct effect | CG5 Prop. 6 | **Repaired** |
| CF5 S1: inflated information; reward for spread | CG2 (FI), Prop. 3 | **Repaired** (conservative) |
| CF5 S2: no state stability | CG2 Prop. 9 (host margin) | **Repaired by the host** |

---

## 3. Cross-cutting findings

**Y1. Counting information for a latent regressor: one route is wrong, two hold.** Scalar test: z′ = kz + w (var q), y = z + n (var r). Fisher information per tick by Whittle's formula; the per-tick increment of each rule computed at the steady-state filter (Q1–Q4).

| k, r | Fisher | complete | CG1 (CW) | CCF1's E[x]E[x]ᵀ | CG2 (FI) | Louis per tick (one-lag) | same, clipped PSD (CG5) |
|---|---|---|---|---|---|---|---|
| 0.5, 1 | 0.402 | 1.33 | **0.496** | **0.589** | 0.185 | 0.211 | 0.277 |
| 0.5, 10 | 0.0218 | 1.33 | **0.082** | **0.107** | 0.0050 | 0.0063 | **0.031** |
| 0.5, 100 | 0.00029 | 1.33 | **0.0088** | **0.0117** | 0.00006 | 0.0001 | **0.0032** |
| 0.7, 100 | 0.0118 | 1.96 | **0.037** | **0.071** | 0.0007 | 0.0012 | 0.0094 |
| 0.9, 100 | 0.931 | 5.26 | 0.224 | — | 0.0096 | 0.0125 | 0.027 |

Rows are (k, r). q = 0.5 at k = 0.5 (CCF1's Q4 setting), q = 1 otherwise. Bold marks an increment above the Fisher information.

- **CG1's (CW) and the "conservative" E[x]E[x]ᵀ** (CCF1's own X1 repair (ii), which I proposed last round and here withdraw) **both exceed Fisher** when the signal is weak and persistence low. The reason: the filtered mean's second moment falls like the signal-to-noise ratio, but the Fisher information about k falls like its square.
- The Godambe argument fails at the sensitivity. CG1's g_t = (m′_{t+1} − K m_t)m_tᵀ equals G_t·innovation_t·m_tᵀ. Its sensitivity is −E[m ψᵀ] with ψ = ∂(K m_t)/∂K = m + K ∂m/∂K, the prediction-error sensitivity, not −E[m mᵀ]. So its true Godambe information is E[mψ]²/(S·E[m²]) ≤ E[ψ²]/S ≤ Fisher (Cauchy–Schwarz). The quantity CG1 computes, E[m²]·(P + r)/P², is **exactly** the complete-data information 1/(1 − k²) in the scalar stationary case (Q1: 1.9608 at every r).
- **What holds:** CG3's stored Louis correction (observed = complete − missing per stretch, with cross-tick score covariances inside the stretch); CG2's (FI) (conservative here by ×2–×100, so it under-credits); the prediction-error (RPEM) increment ψψᵀ/S (Ljung–Söderström), which is the first term of the Gaussian Fisher information and so never exceeds it (Q3: 0.0106 against Fisher 0.0118 at r = 100). CG4's one-step IOR is exact because ε is independent of D_t.
- **Per-tick clipping goes the wrong way.** Dropping a tick's negative Louis increment adds information, so CG5's "clipped per tick, conservative" is anti-conservative (×1.4 at r = 10, ×10 at r = 100, k = 0.5). Clip window sums, not ticks.

**Y2. A floored joint Birkhoff factor is ≈ 1 − 10⁻⁴⁰ per tick, so every joint forgetting statement built on it is vacuous.** By the tensor rule (CG1 L-d; CG3 K2), Δ(⊗P_h) = ΣΔ_h, so 1 − τ_joint ≈ 2Π_h(ε_hβ^h_min). At H = 8, ε = 10⁻³ and 512 items per head this is about 4·10⁻⁴⁶. The coefficient is exact (Birkhoff's τ = tanh(Δ/4) is attained), and correlated joint messages, which every joint update creates by explaining away, can realise it. Per-head factors (≈ 1 − 4·10⁻⁶) bound only product-form differences.
- Consequences: CG1 R2–R5, CG3 Prop. 6–7, CG4 Theorem S′, CG5 Prop. 3 and CG6 Prop. T3 each either contract at that rate or need couplings below it.
- What survives everywhere: **boundedness** (CG1 R1, CG5 Prop. 2, CG4 S′(d), CG6 T2(b)). It is real and is the round's main stability gain.
- **Repair (for the whole line):**
  1. state forgetting per head in a weighted max-metric with **per-head floors**: fast heads with large ε, and long memory only in heads with a small ε that the act does not move;
  2. use a **layered (triangular) Γ**, so that small gains are needed only within a layer;
  3. count beam error by **discarded mass** (Le Gland–Oudjane's form uses the per-step approximation error, not a worst-case δ̄);
  4. where emissions distinguish causes, use **observability-based stability** (van Handel 2009, "Observability and nonlinear filtering", PTRF; from prior reading), which gives forgetting in expectation without mixing;
  5. otherwise state boundedness plus local stability (CG1 R3's honest form).

**Y3. Policies must be learned from decision-time information.** Habit regressions are behaviour cloning of her own act. Re-crediting a draw to features smoothed with later data (CG3 replay) breaks X4's fixed point and lets an act's own consequences shape the habit (CG3 S1). The same holds for any design that would replay habit statistics.

**Y4. Instruments are exact only on pre-draw regressors.** CF1's residual instrument identifies an effect when the regressor is σ(D_{t_c})-measurable at the draw time t_c. Over a held command, regressors and nuisances built from later D_t carry ε (CG4 S1). The held option makes the repair cheap: compute every lag's sensitivity at t_c.

**Y5. The "off" forms now agree in kind.** All six compute a randomised interventional analogue with untilted weights. They differ in what the node is (table in §10). Two points apply to all:
- in her model the score is exact; the lived coefficient on the node edge is identified only under mediator–outcome ignorability (CG4 Prop. 6(c), CG6 Prop. N1(c));
- the habit-world reference makes rIDE ≠ TE even at u = habit when a cause drives both the node and her body (CG6 §4.2(f)). That is a property of the estimand, not an error, and every design should state it.

---

## 4. CG1: the run-stable law bank

### 4.1 Strongest form
CF6 run as one filter, with five closed-form replacements:
- a floored beam (supports never vanish);
- a calibrated law write;
- one law with two lived inputs in her own actuator coordinates (her command, his display), which makes his responses a node and gives an exact port swap for the self-read;
- the randomised interventional direct effect as "off";
- one exponent ϑ_H on the need part of the habit write.

Theorem R gives boundedness of the run by a cascade with no small gain (R1). That is genuine and the cleanest statement of its kind for the line: CF4's Kalman-norm argument holds for every responsibility sequence, so assignments cannot destabilise contents. R3 says honestly that ambiguous experience gives multiple attractors ("multistability is the content").

### 4.2 Audit
- **Prop. H(a): holds** (p*·w ∝ π e^{−(1−ϑ)𝒥}). **(b): holds** up to m3.
- **(L-a)–(L-d): hold.** (L-a) is attained by two-point laws σ(±d/4). (L-b) gives tanh(½log(1 + 1/εβ)) = 1/(1 + 2εβ) exactly. (L-d) holds because Birkhoff's formula max log(A_{ik}A_{jl}/A_{jk}A_{il}) factorises over a Kronecker product.
- **R1: holds**, modulo m1.
- **(SG):** ρ([[τ, L₁], [L₂, θ]]) < 1 ⇔ (1 − τ)(1 − θ) > L₁L₂: holds.
- **R5's bound (L_f/c)·sup‖ψ(u) − ψ(u₀)‖: holds** (the 1/h is fixed).
- **Prop. J(a)–(d): hold.**
- **Prop. I(a)** (unbiasedness): holds. **Prop. I(b): fails** (S1).

### 4.3 Objections and repairs

**S1 (serious). (CW) over-certifies laws where the latent is poorly seen; Prop. I(b) is mis-derived (Y1).**
- K4's table stops at r = 10 with k near 0.8, where (CW) happens to sit below Fisher. At k = 0.5 it is above Fisher from r = 1, by ×30 at r = 100 and ×290 at r = 1000 (Q2).
- The step "Godambe ⪰ m mᵀ ⊗ (Σ_ε + K₀V_xK₀ᵀ)⁻¹" uses −m mᵀ as the sensitivity, ignoring ∂m_t/∂K and ∂m′_{t+1}/∂K through the filter. With that sensitivity, the "Godambe information" equals the complete-data information (Q1). So the ledger R1(c) claims for laws, and the Lai–Wei appeal, rest on a false inequality.
- **Repair (either keeps the design):**
  - (i) CG3's (Cert): store each stretch's missing information and write α·complete, α = λ_min of the observed-to-complete ratio;
  - (ii) the prediction-error write: regressor ψ_t = ∂ŷ_{t+1|t}/∂vec K, from the filter's sensitivity recursion, with increment ψψᵀ ⊗ S⁻¹. That is rank-one per tick and provably ≤ the Gaussian Fisher information. Its cost is a sensitivity recursion of size d_ℓ × n_x per active item.

  Keep (CW)'s scatter Ψ (full residual moment), which is right.

**S2 (serious). Theorem R's forgetting parts say nothing for the filter run (Y2).**
- **R2(a):** with τ_joint ≈ 1 − 4·10⁻⁴⁶, the beam term δ̄/(1 − τ_joint) exceeds 2R_b, the diameter that R1(b) already bounds. For any inexact beam, R2(a) adds nothing to R1(b).
- **R2(c)** is proved for per-head marginals with mean-field likelihoods (CE1 (M1)). §1.5 and CF6 §3.2 run a **joint** beam. So R2(c) is about another filter.
- **(SG), (Eff) and R5's hull** all use c_run = min(c_q, c_G), and c_q is the joint message rate. (Eff) then fails once L_u·diam·L_TV exceeds ~10⁻⁴⁵ per unit time, that is, essentially at birth. R5's hull radius L_f/c_run is then unbounded relative to R1's set.
- §9 item 1 admits "minute" rates, but §0 and §14 present Theorem R as stability of the filter actually run.
- **Repair (Y2):**
  - state R2–R5 in a per-head weighted max-metric with per-head floors and the layered Γ (R2(c)'s triangular case), carrying the joint beam's correlation as an input bounded by discarded mass;
  - state (Eff) per head, only over the heads her command moves (η ≠ 0 or command columns ≠ 0);
  - keep R1 and R3's local statement as the unconditional results.

**Minor:**
- **m1. IMM mixing needs CG5's guard.** R1(a) says IMM mixing is a convex combination of P_h-contractions. That covers means, but the mixed covariance adds the spread of means, and without an absolute guard the covariance bound σ̄ is circular (CG5 §4.2, "why the guard is needed"). Adopt CG5's guarded merge (s̄) and its matrix-fractional step.
- **m2. Godambe and Fisher are expected informations.** The claim is about the realised precision a stretch adds. State it in expectation, or against observed information as CG3 does.
- **m3. Prop. H(b): not exactly a martingale.** The conjugate update divides by E + w ffᵀ with w correlated with u, so B_t has an O(1/n²) drift. It is summable, so the a.s. limit stands. Also Z^ϑ of an unbiased Z estimate is biased for 0 < ϑ < 1; use an exact draw-level weight or say so.
- **m4. Which rows take the habit draw.** (L2) puts his-output columns on every row, while §3.6 feeds the habit draw of v only to body rows and §8 cuts v-columns to body rows. With v on every row, paths u → v → z_{non-body} → b stay "on" under IDE, and E[z ⊗ v] = E[z] ⊗ E[v] fails past one step. Pick one: v-columns on body rows only, or the habit draw fed to every consumer (CG6's rule).
- **m5. Prop. I(c) "λ_min(Σm mᵀ) → ∞" needs excitation in the filtered mean,** not in z. Under poor observation the filtered mean's spread is small, which is (CW)'s cost (§4.2(d)). State it as a rate.
- **m6. R4's L_TV ≤ L_π + 2L_𝒥** holds as an oscillation bound on bounded sets. Say that L_π includes the habit's dependence on the floored message through the beam's features.

### 4.4 Learned versus set
Clean. ε_b, ε_θ⁰, c_ℓ and P_h are surfaced as structural, and ϑ_H is open. One addition: P_h frozen "at birth" means a head born before living keeps a metric fitted to nothing. Say what the birth reference is: the frozen birth law S⁰, so P_h is set by the innate prior. That is fine, but it is innate, not learned.

---

## 5. CG2: the need-metric dual act

### 5.1 Strongest form
The act's score is the full wide-sense dual-control expansion of one need objective: deterministic need cost, caution (parameter uncertainty in the body's predictive), and probing in the regret metric of her future regulation. Each has weight 1 (Prop. 1, with the Gibbs-tilt KL identity, C7). The probing metric is averaged over the bodies she may have (Prop. M): CF5's mean-body metric was a Jensen error, and the average is positive at a regulated rest. Information is credited and valued by one rule (FI). At birth, caution and probing are both even in the centred command, so they change only the act's spread. I re-derived the evenness by a stronger argument: the joint law of the predicted trajectory is invariant under (ψ̃, K_u, η) → (−ψ̃, −K_u, −η) when the priors on command columns and η are centred, symmetric and uncorrelated with the rest. So every functional of the rollout (𝒥, 𝒞, Φ, 𝔊) is even, not only the ones checked.

### 5.2 Audit
- **Prop. 1: holds** under the receding-horizon reading. Step 4's u-independence is first-order, as stated.
- **Prop. M: holds** (C5: E[b⁴] = 3σ⁴ = 0.72).
- **Prop. 2, Prop. 3(b–d), Prop. 4(a, b, e): hold.**
- **(FI) for laws:** credited ≤ Fisher in every case of Q3 (ratios 0.01–0.99). The proof is incomplete (m1).
- **C2's trigamma identity: holds** (law of total variance for ψ(A + n)).
- **Prop. 6(a):** holds under its stated hypotheses (S2).
- **Prop. 9(d):** the route is wrong; the result is repairable (m3).

### 5.3 Objections and repairs

**S1 (serious). Prop. G′: under the line's drift, curiosity is never spent, and the habit's spread ratchets.**
- At ϑ = 1 the expected write is π e^{𝒱}. Its Gaussian-projected fixed point needs Var_{π e^𝒱} = Var_π, which holds only where 𝒱 is constant on the habit's support. For command units Φ_k(u) grows with |ψ̃| until mastery, so "the habit already informs" is reached only at ΔΣ_k = 0.
- The host forgets: row discounts, gate refreshes and law discounts regrow Σ_k (Prop. 5(c)). So Σ_k has a positive stationary level, 𝒱 stays positive and increasing in |ψ̃|, and each write widens the habit until the truncation to Y stops it.
- The repertoire at rest therefore drifts toward filling the box for as long as she lives, which contradicts "self-limiting" and changes the self-read's repertoire.
- **Repair (either):**
  - (i) the second exponent CG2 names in §4: w = (Z_N e^{𝒥+𝒞})^ϑ · (Z_𝒱 e^{−𝒱})^{ϑ_V}, with ϑ_V left beside ϑ;
  - (ii) prove a stationary habit variance under drift: the write's fixed point satisfies Var_{π e^{𝒱*}} = Var_π at the stationary Σ*_k. Show it is interior to Y, or state that it is not.

**S2 (serious). Prop. 6(a) needs Y and the habit symmetric about rest; the innate face is not.**
- The proof needs "a habit symmetric about ā₀ and Y symmetric about it". CF6's Y is "the face's and voice's innate limits". Facial activations rest at or near their lower bound, so rest sits at a face of the box, not its centre.
- With the box truncation, an even tilt e^{𝒱 − 𝒞} that widens the spread shifts the mean inward, toward more activation. At rest that is a directional pull created by probing at birth, and its size is bounded by 𝒱̄.
- The settlement of the newborn conflict is therefore conditional on a coordinate fact the design does not argue.
- **Repair:**
  - state Prop. 6(a) for ψ(Y) symmetric about ψ̄ (true for signed antagonist synergy coordinates, if W₀ is built that way, which is then a structural requirement to argue);
  - otherwise state the derived inward pull, E_{p*}ψ − E_πψ = O(𝒱̄), as a consequence. It is not a defect; it is a result.

**Minor:**
- **m1. (FI)'s Loewner proof** compares with "the mean part of the observed Fisher information" at fixed x̂, ignoring ∂x̂/∂K (Y1). It is numerically conservative in every case I ran (Q3). Prove it against the prediction-error increment ψψᵀ/S, or cite Q3's kind of check as evidence, not proof. It is also very conservative (×0.01 at k = 0.9, r = 100), so probing undervalues persistent, poorly seen laws.
- **m2. §10 item 4's reason is wrong.** The exact row predictive E[e^{ηᵀψ̃}] = e^{½ψ̃ᵀΛ⁻¹ψ̃} is **even** in ψ̃, so including it keeps Prop. 6(a). It only changes the spread. The plug-in is not needed for the theorem.
- **m3. Prop. 9(d)'s route.** Pinsker gives TV ≤ √(KL/2), which is Hölder-½, not Lipschitz. Use the oscillation bound for tilts, TV ≤ tanh(osc(Δf)/4) ≤ osc(Δf)/4.
- **m4. Prop. 5's budget ignores metric growth.** 𝔊 grows with learned leverage (Prop. 8), which renews 𝒱 independently of drift and births. Bound with sup 𝔊 (Prop. 4(c) gives saturation), and drop "nothing else can renew it".
- **m5. ϱ by running ratio** (two scalars per row) is a plug-in for a per-tick predictive quantity. State the bias direction: early in a row's life it can exceed the per-tick value. Or clip it by the per-tick Var(ξ)/Var(e).

### 5.4 Learned versus set
Clean: no weights, ϑ open, λ_u surfaced as setting the newborn's spread. The kept curiosity tilt is argued, but it is a structural choice with S1's consequence, so it should be surfaced beside ϑ.

---

## 6. CG3: the replayed clone law bank

### 6.1 Strongest form
Contentless places carry order and dwell; items carry content and laws; contexts are joint in the beam. One free energy covers the transition actually used:
- three augmenting latents (event time, stream, loading component) make the command-modulated, loaded, teleporting continuous-time row exponential-family;
- the awake tick leaves a feasible member of the family;
- replay is a structured descent from it, with replacement (no double counting);
- structural moves are accepted only if 𝔉 falls;
- re-entry is a replay of the open stretch, so it is inside the descent.

Certainty is the free energy's means with information cut to the stored observed information (Louis; linear-response VB). It is the only fully correct X1 repair of the round.

### 6.2 Audit
- **(Tick): holds.** e^{−Γ} + Σγ(1 − e^{−Γ})/Γ = 1, and γe^{−Γσ} is the exact first-event density.
- **The augmentation, rate conjugacy, and the concavity of the φ and η steps (Challis–Barber): hold.**
- **(M) as a constraint: holds.** C_M is convex by the triangle inequality on ‖·‖_P, and the MN mean term is a convex quadratic, so the projection is the exact constrained optimum.
- **Prop. 3: holds.** Feasibility needs only that every lattice point has a successor conditional; the residual tuple supplies it.
- **(Cert): holds** (αC ⪯ C − M by λ_min).
- **K4: holds.** I get +20.3 nats at a = b = 1 against the stated 19.7, so the prior differs slightly.
- **Prop. 6:** holds per head; the joint rate is misquoted (S2).
- **Prop. 7:** holds, and is vacuous at τ ≈ 1.

### 6.3 Objections and repairs

**S1 (serious). Replay's hindsight re-credit of the habit creates drift (Y3).**
- §5.3 replaces habit statistics "with hindsight responsibilities". The draw was u_t ~ π(· | f_t^filt). Regress it on f_t^smooth.
- Since f^filt = E[f^smooth | D_t], E[u f^{sᵀ}] = B·E[f^f f^{fᵀ}] + E[ε f^{sᵀ}], and E[f^s f^{sᵀ}] ⪰ E[f^f f^{fᵀ}]. The new slope is B·E[f^f f^{fᵀ}]E[f^s f^{sᵀ}]⁻¹ (attenuated) plus E[ε f^{sᵀ}]E[f^s f^{sᵀ}]⁻¹. The second term is non-zero because the smoothed features use her body's later response to her own act.
- So, at every ϑ, replay shrinks the habit's state-dependence and teaches it to map "states her act produced" onto the act. §5.3's own sentence "replay redistributes ... but does not create content" fails.
- **Repair:** store the decision-time features with each draw, and exclude the habit's regression statistics from replacement. Replay may move which **place** a draw is credited to only through decision-time responsibilities (the place posterior at t given D_t, recomputed under new parameters, which is still causal).

**S2 (serious). Prop. 6's 3.6 h is the per-head rate, not the message's (Y2).**
- The proposition's own K2 rule makes the joint Δ the sum over heads and the context. With 8 heads and β_min = 1/256 that gives 1 − τ < 10⁻⁴⁰ per tick.
- 3.6 h bounds only product-form differences. Yet §6 and §13 surface ε_min as "the message's longest memory (3.6 h at 10⁻³)": the operator would read a pace off a wrong number.
- **Repair:** give the joint rate. Restate 3.6 h as the per-head rate for product-form differences. Or adopt Y2's per-head weighted metric, in which the per-head rate becomes a theorem about marginals with a stated cross-head gain.

**Minor:**
- **m1. The η majoriser (K8)** is valid only on |ηᵀx − y₀| ≤ B. Under Gaussian r(η) the support is unbounded, so the bound on E[e^{ηᵀx}] fails in the tails. Use it with point-form η, or use the Challis–Barber route alone.
- **m2. Missing information per stretch needs the smoother's cross-tick covariances.** Var(Σ_t s_t | y) has O(L²) terms, so the cost is ~L·(correlation length)·n_x²d_ℓ, not L·n_x²d_ℓ. A banded truncation is safe only if it over-states M.
- **m3. The split's Δ𝔉 (S)** omits the change in the teleport base β (one more live place) and the KL of the copied η and φ. These are small, but say so, or include them to keep "accept iff 𝔉 falls" exact.
- **m4. The residual tuple ρ** has an ad hoc emission, so (F) is the free energy of a model that contains ρ as a state. Name it as the model's background state.
- **m5. Prop. 7 is vacuous at τ ≈ 1** (δ̄/(1 − τ)). The read "size of the shift" is fine; drop the bound or make it per head.
- **m6. §5.3's "at any ϑ … zero expected drift"** contradicts its own source 3 (ϑ < 1 drifts). It should say "at ϑ = 1".

### 6.4 Learned versus set
Clean. ε_min, ε_B, κ_s and α_c are surfaced; replay's budget is a computation hyperparameter; holding the clock during replay is argued.

---

## 7. CG4: the instrumented cone hierarchy

### 7.1 Strongest form
One positive multilinear map per tick on a typed product cone:
- CF6's bank is the orthant part, holding causes with identity, Lomax dwell, and learning in state;
- per-scale Lorentz predictive blocks over an invertible causal Haar transform, so evidence is counted once and coarse blocks forget per event, giving days of memory at margin 1.5;
- the bank is the prior over transports, and the blocks are the bank's likelihoods.

The cone condition is exact and convex (S_α turns "into 𝒦_α" into Lorentz-positivity; Hildebrand II Thm 5.6). The command and cause parts are held by a norm budget (B) that needs no vertex enumeration. Every lived command effect on every route is learned by one instrumented observable regression. Theorem R states exact separations both ways: compression (conditional, exponential in d) against power-law dwell and learning-in-state, which no finite predictive state carries.

### 7.2 Audit
- **Prop. 1(a): holds** (the normalisation identity). **Prop. 1(c): holds**: the collapse defines a valid model, since ∫σᵀA_Jq = σᵀT̄q = 1 under (C-norm).
- **Prop. 2(a): holds.**
- **(B): holds**, re-derived: ‖Dx‖ ≤ √2‖D‖ on the normalised cross-section, ‖δ_{1:}‖ + |δ₀|/α ≤ (1 + 1/α)‖δ‖, and a ≥ c from the SOC margin.
- **Lemma 4: holds.** The image of 𝒦 under (f, g) has projective diameter d_{𝒦*}(f, g).
- **Prop. 3(c): holds** (3·2¹⁹ ticks ≈ 43.7 h).
- **Theorem R(b):** a Lomax survival satisfies no finite linear recurrence. **R(c):** a continuous mixing measure gives infinite Hankel rank. Both hold.
- **Theorem I(a–c) at the first tick of a hold: hold**, and the information count is then exact, because the sensitivity of the moment is exactly E[XXᵀ].

### 7.3 Objections and repairs

**S1 (serious). Theorem I fails beyond the first tick of a hold (Y4).**
- For t > t_c, D_t contains c_{t_c+1}, …, c_t, which ε_c has moved. So both G_t ∈ σ(D_t) and the nuisance g(D_t, …) depend on ε_c, and E[X_tᵀg] ≠ 0.
- The proof's sentence "no feedback path from ε_c to later regressors except through outcomes, which the moment never uses as regressors" is false: the outcomes are inside D_t, hence inside G_t and inside the prediction subtracted in y_t.
- Counterexample (Q5): c_{t+1} = a c_t + bψ + n, with the model's â ≠ a and a two-tick hold. Tick 1 gives slope b; tick 2 gives b(1 + a − â). At a = 0.8, â = 0.3, b = 0.7: 0.700 and 1.050.
- So "identified whatever else is misspecified" holds only at one step. R1 (η) and coarse scales, which use multi-tick holds and window means, are exactly where it fails.
- **Repair (it keeps the held option's advantage):** for lag k of a hold, regress y^{(k)} = c_{t_c+k} − ĉ_{t_c+k}(D_{t_c}; ψ̄*) on G^{(k)}_{t_c} ⊗ ε_c, with the k-step sensitivity computed at decision time. The hold makes the k-step prediction under do(ψ̄* + ε) a known function of D_{t_c}, so the moment is exact and the information count stays exact. For window means at scale b, use the decision-time window prediction.

**S2 (serious). Theorem S′(a)'s condition is met only where the bank barely indexes transport (Y2).**
- S′(b)'s binding inequality is (1 − τ_B)(1 − θ₁) > τ_B·tanh(δ̄¹/4)·θ₁. With the line's teleport floors, 1 − τ_B ≈ 4·10⁻⁶ per head (and far less jointly), so at α₁ = 1.5 it needs δ̄¹ ≲ 10⁻⁵.
- That is, the causes in the beam must agree on how the fast block's predictions go to five decimals. That is the opposite of what the bank is for.
- S′(c) names the failure honestly ("hysteresis"), but §12 lists S′ as "one contraction for the filter run".
- The across-heads entry uses "CF6's mean-field sweep", while the bank is a joint beam (as CG1 S2).
- **Repair:**
  - restate S′ as boundedness (S′(d)) plus contraction of the **blocks given the bank's path**, which holds at 1/α_b per event and is the useful statement;
  - add a local or observability statement for the bank (Y2);
  - optionally give the bank's fast heads larger floors and state S′ per layer.

**Minor:**
- **m1. Item-delta information** (§11): m mᵀ/(σ̂² + βᵀSβ) is the quasi-score's Godambe information only if r is the **pre-observation** responsibility. With posterior responsibilities the regressor uses y. The regressor x = q̄^b also depends on the deltas through the filter (Y1's sensitivity gap). Say which r, and bound it by the prediction-error form.
- **m2. Stein's lemma needs Gaussian ε.** The act actually sampled is Gauss–Newton components projected onto Y, which has atoms on the boundary. Theorem I(b)'s average-derivative reading then gains boundary terms. Use an interior-truncated (not projected) draw, or state the estimand as the R-learner's projection.
- **m3. IDE under strict K4** feeds E₁ from "the fixed offline law of his channels given the context". That is a different reference distribution from do(hab), so "off" changes estimand with K4. State it, or take the reference from her lived marginal of his channels (allowed: it is conditioning, not learning from his face).
- **m4. Coarse-block learning pace.** E_B has one event per 2¹⁹ ticks (~14.6 h), so IOR and the two-stage regression at the top scales see a handful of samples per week. Say what this implies (coarse transports stay near their offline start for months).
- **m5. Prop. 2(b)'s LMI size** at d = 32 has X of dimension ≈ 2.2·10⁵ per kernel. "At refresh, off the fast loop" is right; give the number of kernels per block, since this multiplies.
- **m6. The order "H before E₁"** inside a tick is argued, but it also fixes that her body cannot affect his channels within a tick. State that this is one of two possible orders, both well-typed.

### 7.4 Learned versus set
Mostly clean. α_b, α⁰_b and c_b are "learned with a floor". If they are learned by likelihood, the cap (B) (their gap) is set by whatever the likelihood prefers, which is still not a designer value; say so. The Haar transform and B are structural and argued. Σ_ρ is an injected perturbation (structural) that the interface must carry (a dependency on CG6).

---

## 8. CG5: the dyadic sheaf mixture

### 8.1 Strongest form
One learned sheaf carries two Gaussian sections: hers, and his read through her own maps, through her inverse plant and habit maps. Learned gauge-free cross-edges join them, and a chain over engagement tuples makes the state a Gaussian sum of sheaves. Every mode's drift has a symmetric part ⪰ d_min I in the block factor-width-two cone, so arbitrary switching is stable in one fixed Euclidean norm, for every learned map. The mixture filter actually run (pathwise Kalman, guarded merge, floor) is ISS uniformly over acts and learned maps. His signals are emissions of y only, so the "off" form is an exact closed-form rIDE on y.

### 8.2 Audit
- **Prop. 1(a): holds** (log-norm). **(c): holds.** Every PSD matrix on two blocks is [F_c, −F_{c′}]ᵀΛ[F_c, −F_{c′}] for a square factor, so the span is exactly block FW₂ (Boman et al.; Zheng et al.).
- **Prop. 2: holds, re-derived step by step.**
  - Predict: λ_max(AΣAᵀ) ≤ e^{−2hd}λ_max(Σ).
  - Merge: λ_max(Σ̄) ≤ max λ_max(Σ_i) + s̄, so σ̄ = (λ_W + λ_dbt + s̄)/(1 − e^{−2hd}).
  - Means: CF4's two steps per pathwise component.
  - Merge non-expansive: μ̄ᵀΣ̄⁻¹μ̄ ≤ (Σwμ)ᵀ(ΣwΣ)⁻¹(Σwμ) ≤ Σw μ_iᵀΣ_i⁻¹μ_i by Σ̄ ⪰ ΣwΣ and the joint convexity of the matrix-fractional function.

  It is the strongest stability theorem of the round, and the guard is what makes it absolute.
- **Prop. 4(a–c): hold.** **Prop. 6: holds** (C4's numbers are consistent with one augmented linear system per configuration). **Prop. 7: holds.**

### 8.3 Objections and repairs

**S1 (serious). Prop. 3 is not shown for the mixture filter run.**
- (c) "two copies share Σ" holds for the merge-free pathwise filter only. The guarded merge's decision (spread ≤ s̄) and the merged covariance (spread term) depend on the data. Two copies can sit on opposite sides of the guard and hold different numbers of components for the same tuple.
- A merged mean Σw_iμ_i uses weights from the message. So e_J(merged) gains Σ(w_i − w′_i)μ′_i, of size up to tanh(d_H/4)·2√s̄. N then depends on d_H: the "cascade" is a loop.
- Pruning resets a component to the floor Gaussian in one copy only, a mean jump not bounded by θN(e).
- So V's additive term is 2 log c + κ·(diameter of means), and with τ ≈ 1 − O(εβ_min) (joint: Y2) the limsup bound exceeds the diameter.
- **Repair:**
  - state Prop. 3 for the pathwise Gaussian-sum filter (no merge), where it holds as written;
  - for the run, add the loop gain L_m ≤ 2√s̄·(…) and require (1 − τ)(1 − θ) > L_ℓL_m per layer (Y2's per-head floors), or bound covariance differences by the Riccati map's contraction in the Riemannian metric (Bougerol 1993; from prior reading) if merging is made unconditional;
  - count pruning by discarded mass.

  Prop. 2 is unaffected.

**Minor:**
- **m1. Prop. 4(b) is correct but weak.** "Surprise ≥ obstruction − tension" can be negative. Call it a bound, not a floor, and keep ω^chan + c_J as the floor that always holds (Prop. 4(c), second form).
- **m2. Louis clipped per tick is anti-conservative (Y1; Q4):** ×1.4 at r = 10 and ×10 at r = 100 against Fisher at k = 0.5. §12 item 9 says "conservative". Clip window sums instead.
- **m3. Prop. 3(a)'s diameter** is missing a factor 2: Δ ≤ 2 log[(1 − ε + εβ_max)/(εβ_min)].
- **m4. Walk-summability (§4.1(c))** is a property of sym(𝕄), the drift. Gaussian BP runs on the filter's posterior precision Λ⁻ + HᵀR⁻¹H, which need not be walk-summable. Restate as "the prior's precision under the stationary law of a mode", or check the posterior.
- **m5. The tied maps written "from her section only by default"** make his section a pure simulation until the K4 place opens. Then G_{·O}'s inversion of his face uses her habit maps at ϑ, so the reading of him changes when ϑ does. That is stated in Prop. 7; it should also be listed in §10's K4 row.

### 8.4 Learned versus set
Clean. d_min and ε are structural per clock axis, s̄ and c are inference hyperparameters, and Π is innate at S2. Noise scale 2I as gauge fixing is right.

---

## 9. CG6: the copied reader

### 9.1 Strongest form
One box type (the line's filter) used three times on one copied parameter wire with ports swapped:
- herself;
- her read of him: a filter with its own state, whose S-port maps are her habit maps;
- her read of his read of her: level 0's backward statistic run forward as his update, a translation in log-odds scaled by a learned sharpness that starts at 0.

The causal port rule R1′ (a wire computed from her state is a forward port in every box) removes self-evidence at every depth. His read of her earns its certainty only from him. His responses are a node r in her own laws, and "off" is rIDE with r drawn whole from its habit law into every consumer. That is the cleanest "off" of the round, and D2 shows the old conditioning form reversing rankings. Claude's reading of him is a fork of the approved pass over his turns only, so it is world-caused and needs no regressor for her words. Her words become command coordinates split three ways (world / recall / choice) on one encoder.

### 9.2 Audit
- **Prop. N1(a, b): hold. (c)** is honest: the instrument fails by exclusion.
- **Prop. N2(a–g): hold.** (f) is the estimand's defining property (Y5).
- **Prop. T1(a): holds** (d-separation with R1′). **(c): holds** (the only likelihood on η is through M).
- **Prop. T2(c): holds.** Re-derived: ℓ̃(u)_j − ℓ̃(u′)_j = const + λ⟨ψ − ψ′, m_j⟩, whose oscillation over j is ≤ λ‖Δψ‖·diam(m); D1 attains it.
- **D3: holds** (the Perron-weighted max-norm).

### 9.3 Objections and repairs

**S1 (serious). Prop. T3's gain matrix is not derived for the tower as run.**
- (a) Level 2's measurement update is missing. η̂ is corrected by an EKF step through M's query dependence on softmax(η). In two copies the gains K and the linearisation points differ, and the correction (I − KH)(η̂ − η̂′) + (K − K′)(…) is non-expansive in the Kalman norm, not in the osc metric (T2) uses for η. So row 2 of G lacks the update's entries (a C₂₁ from M's messages, and a C₂₂ addition), and the metric is inconsistent between predict and update.
- (b) The diagonal τ̄₀ is the floored Birkhoff factor of her joint message, ≈ 1 − 10⁻⁴⁰ (Y2). ρ(G) < 1 then requires every coupling below that gap, and T3(d)'s beam bound ‖δ_B‖/(1 − ρ) is vacuous.
- **Repair:**
  - carry η in its own Kalman norm and bound the EKF correction's Lipschitz constant on the bounded set (softmax has bounded Jacobians), adding those entries to G. Or use a fixed-gain correction per epoch, which makes the update affine with a common gain;
  - for level 0, adopt Y2's per-head metric, so that T3's diagonal is the per-head floor and the joint correlation is an input.

  The readings (a)–(c) of T3 survive the repair.

**Minor:**
- **m1. Prop. T1(b)** says "a predict with a known input creates no precision". With bilinear laws (K(u)ΣK(u)ᵀ) and command-modulated rows, a known command can shrink predicted covariance or sharpen the predicted message. That is legitimate causal prediction, but the sentence is false. Restate the ledger for parameter posteriors (which forward ports indeed never sharpen) and for evidence-driven state precision separately.
- **m2. c_H = 2/log 3** (Atar–Zeitouni) is valid but loose. ‖a − a′‖₁ ≤ 2tanh(d_H/4) ≤ d_H/2 (CG1 L-a) is tighter by ×3.6 and attained.
- **m3. Prop. T2(b)'s ISS** uses CF4's linear-Gaussian argument for an EKF. State it with the linearisation's bounded Jacobian, plus the inflation §12 item 5 mentions, as the condition.
- **m4. Identifying G (N1(c)):** a conditional repair exists. If her command's direct effect on her body has a known lag support (lag 1 through her own laws) and his response reaches her body at lag ≥ 2, then ε_t is a valid instrument for r_{t+1} on b_{t+2} after the direct lags are partialled out with ε's own coefficients. Offer it as the place where the lag structure, not a new assumption, identifies G.
- **m5. The fork's "approved text unchanged".** If any state-dependent processing modulation of the main pass (the brief's coupling route, CG4's ρ) also applies to the fork, then ā is not state-free. State that the fork runs with the coupling at its rest value.

### 9.4 Learned versus set
Clean. Depth 2 is a computation hyperparameter tied to ρ(G)^k. The four γ-places sit at K4. G is surfaced with its pace λ_O.

---

## 10. Relations, the "off" forms, the strongest operations, and slots for round CH

### 10.1 Special cases and joins (concrete maps)
1. **CG6's node (N) is CG1's (L2) with the bilinear block dropped:** Gψ_O(r) is CG1's v-columns on the [1]-block of [z; 1]. CG1's ψ(v) with R_self equals CG6's ψ_O = W₀P₀⁺ (the same "his face in her actuator coordinates"). CG1's port-swapped self-read is CG6's level 1 with no state of its own. Join: CG6's D₂ with CG1's two-input laws as B_θ.
2. **CG5's his-section y is CG6's level 1 in sheaf form.** Tied maps play the role of the copied θ, and the cross-edges play the role of G and its swap. CG5 §6 already writes CG6's level 2 as a third tied section. CG6's T3 and CG5's Prop. 2 cover the same object in two metrics (discrete Hilbert, Gaussian Kalman norm).
3. **CG3 contains CG1 as its identity clone map** (one place per item, no replay, no contexts). CG2 is CG1 plus (𝒞, 𝒱) in the act and (FI). CG4 is CG1 with the MNIW laws replaced by Lorentz-block deltas. CG1 is CG4's orthant-only, latent-law case.
4. **Information ledger:** adopt CG3's (Cert) everywhere a regressor is latent (CG1, CG2's laws, CG5's blocks), CG2's ϱ for latent indicators, and CG4's one-step IOR for every command route, including CG6's word coordinates. Drop CG1's (CW) and CCF1's own E[x]E[x]ᵀ (Y1).
5. **Stability:** CG5's guarded merge plus Prop. 2 is the template for every Gaussian part (CG1 m1). CG1's R1 cascade is the template for joining discrete and Gaussian parts. CG4's Lemma 4 is the right tool for any bottom-up coupling between a message and a block, for example in CG1's (SG).
6. **Curiosity on the instrument:** CG2's Φ_k for command units is CG4's IOR precision Σ G ⊗ Σ_ε at decision time (after CG4 S1's repair), so probing values exactly what the instrument will credit.

### 10.2 The "off" form of `seek.forecast`, per design

| Design | Node | "Off" draws | Remark |
|---|---|---|---|
| CG1 | his display v on her actuators, a lagged input of laws and rows | v from the habit rollout into the v-columns, untilted | m4: body rows only, or every consumer; pick one |
| CG2 | his blocks inside items' dynamic parts | his-block inputs to body-feeding regressors from the habit rollout, for all three terms | probing under "off" values no information gained through his response |
| CG3 | z^M → z^b columns of law items | an edge do with a habit draw | equals TE on co-emission |
| CG4 | the H block (lax K4) or raw channels (strict K4) | H index path from an independent do(hab) rollout; offline law under strict K4 | m3: the reference changes with K4; mediator ignorability named |
| CG5 | his section y | y run under habit, fed to x through 𝕄_{xy}; closed form | no co-emission by construction |
| CG6 | r, his expressed signals, in every law | r's whole path from habit to every consumer | cleanest; (f) stated |

### 10.3 Picks
- **Most original: CG6.** Level 2 as level 0's own inversion run forward (a log-odds translation by her habit's backward statistic, with a sharpness learned from him) gives depth two from one copied box and three learned scalars. R1′ derives every cut from the closed loop, at every depth. The reading fork turns a frozen-pass prompt problem into a typing statement. I re-derived (T2), and its S1 is a gap in the gain matrix, not in the idea.
- **Boldest: CG4.** It retires the line's latent laws for per-scale cone blocks over an invertible transform, puts one instrument on every route, and proves exact separations in both directions between causes and predictions. Its convex certificate and (B) are correct. Its instrument needs one change (decision-time regressors).

### 10.4 Strongest operations
- **The host: CG1 with CG6's diagram.** That is CG1's two-input laws as B_θ in D₂, the node r with rIDE, and R1′. With CG3's (Cert) ledger and replay (habit excluded, CG3 S1), CG4's one-step IOR on every command route, and CG5's guarded merge in the Gaussian parts.
- **The strongest single theorem: CG5's Prop. 2** (ISS of the mixture actually run, uniformly over acts and learned maps). Next is CG1's R1 cascade.
- **The strongest new devices:** CG6's R1′ and its level-2 construction; CG2's Prop. M (curiosity at rest as a Jensen correction); CG3's augmentation that makes the line's transition exponential-family.

### 10.5 Proposed slots for round CH (deepening; up to six)

| Slot | Content | Must derive |
|---|---|---|
| **CH1** | **The run's stability restated where it is true (Y2):** per-head floors in a layered weighted max-metric; beam error by discarded mass; observability-based forgetting of the message where emissions separate causes; CG5's guarded merge in every Gaussian part; the drawn act in TV per head | one theorem: boundedness always, plus contraction per head at rates that are not minute for fast heads; which heads may hold long memory; (Eff) per head |
| **CH2** | **One information ledger (Y1):** CG3's stored Louis correction on CG1's laws with cross-tick covariances; the prediction-error bound as a cheap certificate; ϱ for indicators; window-sum clipping; one formula for credited (update) and valued (CG2) information | ledger ≤ Fisher, shown on the scalar cases of §11 and argued in general; cost per stretch |
| **CH3** | **The dyad as one diagram:** CG6's D₂ on CG1's two-input laws, with CG5's tied-section form as its Gaussian layer; T3 with level 2's update included; G identified by the lag structure (CG6 m4) | contraction (or boundedness plus local stability) of the tower as run; when G is identified, and when only by back-door |
| **CH4** | **The instrument fixed and the predictive layer kept:** CG4's IOR with decision-time k-step regressors on every route (laws, rows, node, words); CG4's blocks as an optional observation layer under the host; S′ restated as blocks given the bank's path | identification at every lag of a hold under any misspecification; what the cone layer adds over CG1's laws at equal cost |
| **CH5** | **The dual act on the repaired host:** CG2 with the curiosity tilt's fate in the habit settled (a second exponent or a stationary-variance proof under drift), the newborn on an asymmetric box, Φ from CH4's instrument | the habit loop's fixed point under drift; the newborn's pull with its sign and size; the lifetime budget with metric growth |
| **CH6** | **Replay on the dyadic host:** CG3's descent on CH3's diagram, consolidating M and the node; habit statistics excluded from hindsight; the joint message rate stated; re-entry bounded per head | descent for the transition used, including the node and M's laws; replay's effect on G's identification (hindsight must not re-credit acts) |

Nothing here decides a switch. Three paces are surfaced, not decided: per-head floors (CH1), CG2's curiosity exponent ϑ_V (CH5), and CG4's margin gap α⁰ − α.

---

## 11. Checks (/tmp/claude-0/ccg1/; equations only)

| Check | What | Result |
|---|---|---|
| Q1 | CG1 Prop. I(b): its computed "Godambe" information E[m²]/Var(m′ − km \| D_t) against complete-data 1/(1 − k²), scalar steady state (c2.py) | identical (1.9608 at r = 1, 10, 100; k = 0.7) |
| Q2 | Whittle Fisher information against CG1 (CW), CG2 (FI) and E[x]E[x]ᵀ per tick (c1.py, c4.py) | (CW)/Fisher at k = 0.5: 1.23 (r = 1), 3.8 (10), 30 (100), 294 (1000); at k = 0.7: 3.1 (100), 27 (1000); E[x]E[x]ᵀ above Fisher at k = 0.7, r = 100 (0.071 against 0.0118) |
| Q3 | prediction-error increment ψψᵀ/S (finite-difference sensitivity of the filter's prediction, 2·10⁵ ticks) against Fisher; CG2 (FI) ratios (c3.py, c4.py) | RPEM 1.24, 0.332, 0.0106 against Fisher 1.33, 0.366, 0.0118 (k = 0.7, r = 1, 10, 100); (FI)/Fisher between 0.003 and 0.99 in 25 settings |
| Q4 | per-tick Louis increment with the one-lag smoother, raw and clipped at 0, against Fisher (c5.py) | raw below Fisher in all 9 settings; clipped above at k = 0.5: 0.031 vs 0.022 (r = 10), 0.0032 vs 0.0003 (r = 100) |
| Q5 | CG4 Theorem I, two-tick hold, misspecified AR nuisance (c6.py, 4·10⁵ holds) | tick-1 slope 0.700 (true 0.700); tick-2 slope 1.050 = b(1 + a − â) |
| Q6 | spot re-derivations by hand: CG3 K4's split evidence (a = b = 1); CG4's 3·2¹⁹ ticks; CG2's 3σ⁴ | +20.3 nats; 43.7 h; 0.720 |

**Re-read, not re-run:** CG1 K1–K10; CG2 C1–C7; CG3 K1–K8; CG4 C1–C8; CG5 C1–C6; CG6 D1–D3.

**Sources.** All as cited by the designers. From prior reading, not re-checked this round:
- Whittle's formula for the Fisher information of a stationary Gaussian process;
- Ljung and Söderström 1983 (recursive prediction-error methods);
- Godambe 1960;
- Louis 1982;
- van Handel 2009 (observability and filter stability, PTRF);
- Bougerol 1993 (Riccati contraction in the Riemannian metric);
- Le Gland and Oudjane 2004;
- Atar and Zeitouni 1997;
- Boyd and Vandenberghe §3.1.7;
- Malioutov, Johnson and Willsky 2006.

No web search was needed for this critique.
