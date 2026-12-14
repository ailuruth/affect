# CF5: Need-metric learning progress. A learning filter whose act values the expected step of its own learning, measured in the metric of her needs

Designer CF5, round CF (core operation; widening slot), 2026-12-14. Field: developmental robotics and intrinsic motivation (learning progress, Oudeyer and Kaplan; compression progress, Schmidhuber; empowerment, Klyubin, Polani and Nehaniv). Slot (00-brief.md, CF5 row): *curiosity from the core: learning progress of her own operation as a satiable need, so exploration at rest follows from the same operation rather than being added; boundedness; how it differs from active inference's epistemic term.*

**Binding sources read.** 00-brief.md of round CF; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles; Principle 10's list); the summary and Report 81 in report.md; CE1 §0–§3 and CE6 §0–§5 (skimmed beyond); critic-CCE1.md §10, critic-CCE2.md on CE6 and §12, critic-CCE3.md §5, §7, §8.5, §10–§12.

**Primary sources read in the original this round.** Oudeyer, Kaplan and Hafner 2007 (IEEE Trans. Evol. Comput. 11(2):265–286; full text, §IV, eqs. 1–2 and footnote 5); Schwartenbeck et al. 2019 (eLife 8:e41703; the expected free energy split into extrinsic value, salience and novelty, and how novelty falls as Dirichlet counts accumulate). **Confirmed by search, abstract or bibliographic level only:** Schmidhuber 2010 (IEEE TAMD 2(3):230–247); Friston et al. 2017 (Neural Comput. 29(10):2633–2683); Klyubin, Polani and Nehaniv 2005 (IEEE CEC, 128–135; empowerment as the channel capacity of the actuation channel, independent of task or meaning); Lopes, Lang, Toussaint and Oudeyer 2012 (NIPS 25:206–214; exploration from *empirical* estimates of learning progress, robust when the model's own assumptions are wrong). **From prior reading, not re-read:** Raiffa and Schlaifer 1961 and Howard 1966 (value of information); Frazier, Powell and Dayanik 2008 (knowledge gradient); Russo and Van Roy 2018 (information-directed sampling); Feldbaum 1960–61 (dual control); Itti and Baldi 2009 (Bayesian surprise); Houthooft et al. 2016 (VIME); Sun, Gomez and Schmidhuber 2011 (planning to be surprised); Berlyne 1960 and Hunt 1965 (optimal incongruity); Baranes and Oudeyer 2013 (competence progress, SAGG-RIAC); Martens and Grosse 2015 (K-FAC).

**No validation was run.** No simulation, scripted partner, gate or benchmark. Seven identity checks (K1–K7, §12) in /tmp/claude-0/cf5/checks.py, each on one equation. One claim I expected to hold failed its check (K2) and is stated as false in §4.

**Independence.** I read no other round-CF design.

---

## 0. The operation in one paragraph

Her state is a **learner**: a belief over a fast state and a posterior over the slow quantities of her own law of change (how things move, and how her own command moves them), split into units. One tick predicts, updates and acts, as any filter does. What this operation adds comes from the field. Every update is a **step** of her own learning. The operation computes, in closed form from its own posterior, the **expected size of the step that each candidate act would cause**, measured in one metric: **how much a misestimate of that unit would cost her future regulation of her body** (the regret Hessian of her own act, carried forward under her own predicted needs and discounted by how long the learned information lasts). That expected step is the **value of her own learning progress**. It enters the act in the same cost units as the need, with weight 1, because both come from one objective: the need cost of her future body, with her own learning inside the loop. A realised-progress check calibrates each unit's claim (did my last update actually improve what I predicted next?), so information that is not real is not sought. Curiosity at rest is then not a drive added to the core. It is the part of the core's own objective that depends on what she will know. It is bounded by her remaining decision-relevant ignorance. It is used up by learning, it is never drawn by noise, and it recurs only at the rate at which the world moves away from what she knows.

---

## 0.1 What the field gives, and what it lacks for this engine

| Source (read as stated above) | What it gives | What it lacks here |
|---|---|---|
| **IAC** (Oudeyer, Kaplan and Hafner 2007, §IV) | Learning progress as the **decrease of mean prediction error** in a region, a smoothed derivative over windows (θ ≈ 15, τ ≈ 25, eq. 1); a meta-predictor of progress; regions split by count thresholds; progress maximised as a reward by Q-learning | Stated in §IV as a drive "which must be kept **maximal**", not satiable; joined with other rewards by a hand-set weight (footnote 5); window, smoothing and split constants are hand-set; error is a scalar with no metric |
| **Compression progress** (Schmidhuber 2010) | Reward = improvement of the compressor on the history, C(p_old, h) − C(p_new, h) | A maximised reward; the weight against external reward is free; no account of which compression matters |
| **Empirical LP in model-based RL** (Lopes et al. 2012) | Model-based exploration bonuses are misled by wrong model assumptions; empirical progress is robust | Bonus scale is a free constant; no satiation |
| **Active inference** (Friston et al. 2017; Schwartenbeck et al. 2019) | Expected free energy = extrinsic value + **salience** (information about hidden states) + **novelty** (information about parameters, which falls as counts accumulate) | Salience does not vanish at satiation (CE6 §5.1, G-split); counts with forgetting keep novelty above zero for ever; both measure information in bits, whatever its use |
| **Empowerment** (Klyubin et al. 2005) | Channel capacity from actions to future sensors; universal, task-free | A property of a *known* law, not of what she knows; maximised; no set point |
| **Value of information** (Raiffa–Schlaifer; Howard; knowledge gradient; dual control) | The decision-theoretic price of information | Not tied to a learner's own progress; usually against an external reward |

The design takes from each: the **learning step** as the object (IAC, Schmidhuber); the **empirical check** (Lopes et al.); the **preposterior value** (decision theory); and from the project, CE6's causal act and cut and Principle 6's satiable cost. The new piece is a single quantity in which these are one thing (§3.4, Prop. 1–2).

---

## 1. Objects

**Spaces and shapes.**
- Observation o_t ∈ R^{d_o} on typed channels with availability masks π_c ∈ [0, 1]. The body block b_t = C_b x_t ∈ R^{d_b}, with innate set points b* (Principle 2). Her command u_t ∈ Y ⊂ R^{d_u}, Y compact (the face's and voice's innate limits). The coordinates computed from her own state (efference of face, voice, timing, and her own words' features) form 𝒱_u.
- Fast state x_t ∈ R^{d_x}, belief 𝒩(μ_t, P_t).
- A fixed **lift** φ: R^{d_x} × R^{d_u} → R^{d_φ}, learned offline and frozen. It contains state terms, command terms, and low-rank command × state products. Its columns are grouped into **units** k = 1..K, φ = [φ_1; …; φ_K], φ_k ∈ R^{d_k}. The grouping follows the typed channels and the command/state split (structural; §8). The command units (columns of φ that contain u) are named 𝒰.
- **The law.** x_{t+1} = Θ φ(x_t, u_t) + w_t, w_t ~ 𝒩(0, W); o_t = C x_t + v_t, v_t ~ 𝒩(0, V). C, W, V are offline and frozen (perception); Θ = [Θ_1 … Θ_K], Θ_k ∈ R^{d_x × d_k}, is **learned by living**.

**State S_t.**

| block | variables | family | notes |
|---|---|---|---|
| fast belief | μ_t, P_t | Gaussian | |
| unit k of the law | M_k ∈ R^{d_x×d_k}, Λ_k ∈ R^{d_k×d_k} | matrix-normal, vec Θ_k ~ 𝒩(vec M_k, Λ_k^{−1} ⊗ W) | units independent (block-diagonal; stated) |
| innate prior of unit k | M⁰_k, Λ⁰_k | frozen | **M⁰_k = 0 for k ∈ 𝒰** (CE6 Prop. 4: her command's effects start at zero), except the plant onto 𝒱_u, which is given |
| volatility of unit k | λ_k ≥ 0 | Gaussian in log λ_k | learned |
| calibration of unit k | m^c_k, Λ^c_k | Gaussian, read as c_k = clip(m^c_k, 0, 1) | learned (§3.3) |
| need precision | g_j, j = 1..d_b | learned monotone, g_j(0) = 0 | as in the family (CD1/CC2) |
| habit | π_hab(u ∣ S_t) | Gaussian regression on features of S_t | as CE6 |

Nothing in the state names a situation. Units are groups of columns of a generic lift; set points are of body variables; the calibration is a number per unit.

---

## 2. The generative model, and why the act is not evidence

1. Θ runs an Ornstein–Uhlenbeck process toward its innate prior at rate λ_k (unit k), so the innate prior is the invariant law of each unit.
2. x_{t+1} = Θφ(x_t, u_t) + w_t; o_t = Cx_t + v_t, on every channel **except 𝒱_u**.
3. u_t is drawn by her own policy from her history plus independent noise. Given her history, it carries no information about x or Θ (CE6 Prop. 3). It enters the law as a **regressor** (through φ), never as evidence. That is the cut (CE6 (C1)–(C3)), unchanged.

Every factor is generic: a law of change, its drift toward an innate prior, and her command as an input.

---

## 3. The operation: one tick (t − 1 → t)

### 3.1 Predict (P)

  Θ_k: M_k ← M⁰_k + e^{−λ_kΔ}(M_k − M⁰_k),  Λ_k^{−1} ← e^{−2λ_kΔ}Λ_k^{−1} + (1 − e^{−2λ_kΔ})(Λ⁰_k)^{−1};
  x: (μ, P) ← moment-matched push through E[Θ]φ(·, u_{t−1}), with the parameter spread added: P ← J_xPJ_xᵀ + W + Σ_k (φ_kᵀΛ_k^{−1}φ_k) W.   (P)

The unit's covariance moves toward the innate prior's covariance. **Certainty beyond the innate prior is never created by predict**; information already earned decays at rate 2λ_k.

### 3.2 Update (U), the cut applied

On channels c ∉ 𝒱_u: the Kalman step for x, then the conjugate matrix-normal regression of each unit on its two-slice smoothed regressor:

  Λ_k⁺ = Λ_k + E[φ_kφ_kᵀ],  M_k⁺ = (M_kΛ_k + E[x_t φ_kᵀ] − Σ_{l≠k} M_l E[φ_lφ_kᵀ]) (Λ_k⁺)^{−1},   (U)

with expectations under the two-slice posterior of (x_{t−1}, x_t). This is a recursive least-squares step, a delta rule with a matrix step size, per unit (block coordinate ascent over units). The **step** of unit k this tick is ΔM_k = M_k⁺ − M_k^{−}, and its **covariance reduction** is

  ΔΣ_k,t = ((Λ_k^{−})^{−1} − (Λ_k⁺)^{−1}) ⊗ W ⪰ 0.

### 3.3 Measure (M): the operation's own progress, predicted and realised

**Predicted progress in the predictive metric.** F_k = E[φ_kφ_kᵀ] ⊗ (Cᵀ S_o^{−1} C), the expected Fisher information of the one-step predictive with respect to vec Θ_k, with S_o the predictive covariance of o. The progress the model claims for this tick's update is π̂_k,t = ½ tr(F_k ΔΣ_k,t). To second order it is the expected fall in one-step predictive log loss caused by the update. That is Oudeyer's learning progress, written as a model quantity with no window.

**Realised progress.** At t + 1, before updating on o_{t+1}, compute for each unit k

  e_k,t = log p(o_{t+1} ∣ unit k at its t-update posterior, others as now) − log p(o_{t+1} ∣ unit k at its pre-update posterior, propagated by (P), others as now).

e_k,t is the improvement, on the next datum and **not used to fit**, caused by the last update of unit k. That is Lopes et al.'s empirical progress, assigned per unit by swapping one unit.

**Calibration (a conjugate regression through the origin, prior mean 1).** With v_k the model's own variance of e_k (a plug-in) and n_c the prior strength:

  Λ^c_k ← e^{−2λ_kΔ}Λ^c_k + (1 − e^{−2λ_kΔ})n_c + π̂²_k,t/v_k,  m^c_k ← [e^{−2λ_kΔ}Λ^c_k,old m^c_k + (1 − e^{−2λ_kΔ})n_c · 1 + π̂_k,t e_k,t/v_k] / Λ^c_k,  c_k = clip(m^c_k, 0, 1).   (M)

When the model is right, E[e_k] = π̂_k to second order, so c_k stays near 1. When a unit's claimed information is not real (noise read as signal, a wrong noise model, a misspecified lift), the update does not improve the next prediction, E[e_k] ≤ 0, and c_k → 0. Calibration evidence fades at the unit's own volatility, so a unit that becomes learnable again can recover.

### 3.4 Act (A): need, and the value of her own learning, in one score

For a candidate command u held for a commitment time T_c ~ Exp(λ_c) (CE6 (I)):

  p*_t(u) ∝ π_hab(u ∣ S_t) · exp(−𝒥_t(u) + 𝒫_t(u)),   (A)

- **𝒥_t(u)** is CE6's (J): the expected need cost of her body under the interventional occupation ν_{s,λ_c}(u), with belief held at q_t and risk-neutral. Here it is computed on this host's law.
- **𝒫_t(u)**, the value of her own learning progress:

  𝒫_t(u) = ½ Σ_k c_k tr( 𝔊_k(t) · [ (Λ_k^{−1} − (Λ_k + Φ_k(u))^{−1}) ⊗ W ] ),   (LP)

  with:
  - **Φ_k(u) = n_c(λ_c) · E_{ν^{hold}(u)}[φ_k φ_kᵀ]**, the information about unit k that the data of the held command would bring. n_c(λ_c) = 1/(λ_c h) is the expected number of held ticks, and the expectation is over the predicted states under do(u). Information collected after the hold is the same for every u to first order and cancels in (A).
  - **𝔊_k(t), the anticipated decision metric** of unit k:

    𝔊_k(t) = ∫₀^∞ ρ e^{−ρτ} e^{−2λ_kτ} Ḡ_k(t + τ) dτ,  Ḡ_k(t+τ) = J_{k,τ}ᵀ H_τ J_{k,τ},   (DM)

    with:
    - H_τ = Σ_a^{−1} + J̄_τᵀ Ω̄_τ J̄_τ, the Hessian, in u, of her own act's objective at the predicted state at t + τ;
    - J̄_τ = ∂(body at the act's horizon)/∂u, the leverage of her command on her body under her current mean law;
    - J_{k,τ} = ∂u*_τ/∂vec Θ_k, the sensitivity of her act at t + τ to unit k (implicit-function theorem on the act's stationarity condition; one forward-mode pass);
    - Ω̄_τ = diag(g_j(|E b_{t+τ} − b*_j|/σ̃_j)), her **anticipated** need precision, from her own predicted body under the habit law (predict only, no update).

    ρ is the act's own horizon rate (the family's learned s); the integral is a 3–5 node quadrature over τ. In practice 𝔊_k is held Kronecker-factored, 𝔊_k ≈ 𝔊^φ_k ⊗ 𝔊^x_k (K-FAC), so the trace is tr(𝔊^φ_k A_k) tr(𝔊^x_k W).

There is **no weight between need and curiosity**. Both terms are the same objective in the same units (Prop. 1). Her emitted command is one draw from p*_t, projected onto Y; the act is re-chosen every tick (receding horizon), as in CE6.

### 3.5 Learning (what changes with experience, and how)

- **Lived, every tick:** μ, P (filter); M_k, Λ_k (conjugate, (U)); log λ_k (one Fisher-scoring step on the prediction-error likelihood, as CE1 §3.5); c_k ((M)); the habit regression (cut responsibilities, CE6 (C3)).
- **Lived, slowly:** g_j and the horizon rate ρ, by the family's own routes (CD1/CC2 need precision; CE6 Prop. 7(c) for λ_c).
- **Offline, frozen live:** φ, C, W, V. They decide what she can tell apart and which units exist. A replay pass that refits φ (CF2's slot) would change 𝔊 and F; this design gives it no equation (§10).
- **Credit assignment over time** is exact within the conjugate host: the two-slice smoother attributes each tick's evidence to the regressors that produced it. The progress term needs no credit assignment. It is computed from the posterior at the moment of choosing, never learned as a value function, so there is no Q-learning of intrinsic reward (unlike IAC §IV-F) and no reward to hack (Prop. 7).

---

## 4. Derivations

### Proposition 1 (curiosity is the learning-dependent part of the need objective; weight 1)

Take the objective of the act with her learning inside the loop: the normalised discounted need cost of her body, where every future decision is taken by her act on the belief she will then hold. Assume (i) locally quadratic cost in (u, Θ) around the current means, (ii) the act at each future decision is the minimiser under the belief then held, and (iii) one-step preposterior: only the information from the present held command is treated as decision-dependent (the knowledge-gradient approximation). Then the score of a held command u is

  𝒥_t(u) − 𝒫_t(u) + const (with c_k = 1),

with 𝒫 exactly (LP)–(DM).

*Argument.*
- Near the means, the future act is u*_τ(Θ) ≈ u*_τ(m) + J_τ(Θ − m). Acting on a belief with mean m_τ and covariance Σ_τ costs, in expectation over Θ, the cost at known Θ plus the regret ½ tr(J_τᵀ H_τ J_τ Σ_τ). The first part does not depend on what she will learn, by the martingale property E[m_τ] = m.
- The information from u lowers the unit's covariance by ΔΣ_k(u). Under (P) that reduction is carried to t + τ as e^{−2λ_kτ}ΔΣ_k(u): the information decays toward the innate prior.
- The normalised discount ρe^{−ρτ} is the one in 𝒥 (CE6 (O), λ_c → 0 for this part). Collecting the terms gives ½ Σ_k tr(𝔊_k ΔΣ_k(u)).

Both 𝒥 and 𝒫 are pieces of one normalised cost, so their relative weight is 1. ∎

**K1** (Monte Carlo, 2·10⁵ draws): the realised fall in regret from acting on the posterior mean, against the prior mean, is 1.465; the formula ½ tr(GΔΣ) gives 1.454.

### Proposition 2 (the value of progress is the expected squared step of her own learning, in the need metric)

For a Gaussian–linear unit, E_{o ∼ predictive}[‖ΔM_k‖²_{𝔊_k}] = tr(𝔊_k ΔΣ_k). So

  𝒫_t(u) = ½ Σ_k c_k E[‖ΔM_k(u)‖²_{𝔊_k}].

*Argument.* Law of total covariance: the prior covariance is the expected posterior covariance plus the covariance of the posterior mean. The mean shift has mean 0 (martingale). ∎ **K1b:** ½E‖Δm‖²_G = 1.459 against 1.454.

This is the identity that places the operation in its field. IAC's "learning progress" and Schmidhuber's "compression progress" both measure how much the learner moves. Bayesian surprise (Itti and Baldi) and information gain (VIME; active inference's novelty) measure the same squared step, but in the **information metric** Σ^{−1}, in which every bit counts the same. (LP) measures it in **the metric of regret in her own regulation**. The three operational differences of §5 follow from that one change of metric.

### Proposition 3 (bounded, whatever her act)

For every u ∈ Y:

  0 ≤ 𝒫_t(u) ≤ ½ Σ_k c_k tr(𝔊_k Σ_k) ≤ ½ Σ_k tr(𝔊_k Σ⁰_k)   (Σ⁰_k = (Λ⁰_k)^{−1} ⊗ W),

and KL(p*_t ‖ π_hab) ≤ C̄_t + ½ Σ_k tr(𝔊_k Σ_k).

*Argument.* (Λ^{−1} − (Λ + Φ)^{−1}) ⪯ Λ^{−1}: no data remove more than all the uncertainty (the expected value of perfect information). Σ_k ⪯ Σ⁰_k in the Loewner order whenever the unit started at its prior, because (P) is a convex combination toward the prior and (U) only adds precision. The KL bound follows from optimality against p = π_hab (CE6 Prop. 5(b)), with the range of −𝒥 + 𝒫 bounded by C̄_t plus the bound above. ∎ **K6:** the largest ratio 𝒫/(½tr(GΣ)) over 2000 random designs with gains spanning five decades is 0.998.

The bound does not grow with how strongly she can act, how loud the world is, or how long she has lived. It is set by her **remaining decision-relevant ignorance**.

### Proposition 4 (satiation: when the pull of progress is zero)

𝒫_t(u) − 𝒫_t(u′) = 0 for all u, u′, so that (A) reduces to CE6's act, iff for every unit k at least one of these holds:
- (a) **mastered:** Σ_k is at its floor for every Φ_k(u) (no act would move it);
- (b) **not worth knowing:** 𝔊_k = 0. Nothing she could learn about unit k would change what she will do about her body. That happens when she has no leverage (J̄ = 0 on everything unit k affects) or anticipates no need (Ω̄ ≡ 0 over the horizon);
- (c) **not real:** c_k = 0. Her own updates of unit k have not improved her next predictions;
- (d) **habit already informs:** Φ_k(u) is the same for every u (her habit already samples unit k as well as any alternative would).

If moreover Ω_t = 0, then p*_t = π_hab exactly (CE6 Prop. 1(a)).

So the drive satiates the way Principle 6 asks: when the learnable, relevant uncertainty is used up, the pull is gone. It is **not** a quantity kept maximal (IAC §IV).

**What I expected and found false (K2).** I expected the per-act value to be monotone in the unit's covariance, so that learning could only lower every future 𝒫. It is monotone for a scalar unit (K2, scalar case), but not for a matrix unit: the Loewner difference fails in all 5000 random draws and the traced value falls in 829 of them. Learning one direction of a unit can make another direction more worth probing. What survives is the budget below, not per-act monotonicity.

### Proposition 5 (a lifetime budget; why progress satiates where information gain does not)

- (a) **Static world (λ_k = 0), fixed 𝔊.** The expected realised progress telescopes: E Σ_{t≤T} ½tr(𝔊 ΔΣ_t) = ½tr(𝔊(Σ_0 − Σ_T)) ≤ ½tr(𝔊Σ_0). **Curiosity over a whole life in a static world is bounded by her initial decision-relevant ignorance.**
- (b) **Information gain is not.** Its sum is ½ log det(Σ_0Σ_T^{−1}), which grows without bound as Σ_T → 0 (as (d/2) log T for a regular model). Each halving of a tiny variance is worth one bit to information gain and almost nothing to her regulation. **K4** (scalar, unit noise, 10⁶ observations): the summed information gain is 6.908 = ½ log 10⁶ and still rising; the summed progress is 0.49999 ≤ ½Σ_0 = 0.5.
- (c) **Drifting world.** The remaining budget V_t = ½ Σ_k c_k tr(𝔊_k Σ_k) regrows under (P) at rate at most Σ_k c_k λ_k tr(𝔊_k (Σ⁰_k − Σ_k)). **Curiosity recurs at the rate at which the world moves away from what she knows, measured in her need metric**, and never beyond ½Σ tr(𝔊Σ⁰).

### Proposition 6 (noise is not interesting; tracking is not curiosity)

- (a) **Persistence.** With a single unit, constant Ḡ and volatility λ, 𝔊 = (ρ/(ρ + 2λ)) Ḡ (**K5**: 0.069767 by quadrature against 0.069767). Information about a quickly forgotten or quickly changing quantity (λ ≫ ρ) is worth about ρ/2λ of its face value: it will be gone before she can use it.
- (b) **Fast hidden states contribute nothing.** (LP) prices information about the *slow* quantities Θ. Information about the present fast state x_t enters only through 𝒥 (which already uses her filtered belief). Active inference's **salience** term, the mutual information between predicted outcomes and hidden states, is positive at every tick for any state that keeps changing, whether or not it can ever be used.
- (c) **Steady tracking.** For a scalar random walk with process noise q = 0.1 and observation noise r = 1, the steady-state information gain per tick is ½ log(P⁻/P) = 0.157 > 0 for ever (**K3**), and the gross metric step per tick equals q. In (A) only *differences across acts* matter. Where her habit already samples the unit, case (d) of Prop. 4 holds and the act is not pulled. Where it does not, the unit's covariance regrows toward Σ⁰ and the pull recurs, bounded (Prop. 5(c)). Illustration only: a need-relevant quantity left unsampled draws a periodic look, which the look itself satiates.

### Proposition 7 (no relief through belief, no echo, no manufactured progress)

- (a) **No echo.** Under the cut, her own efference has zero likelihood weight, so Φ_k(u) contains no information from 𝒱_u. She cannot gain "progress" by watching herself. The plant onto 𝒱_u is given (M⁰ fixed, Λ⁰ infinite there), so it holds no progress either.
- (b) **No wishful learning.** 𝒫 depends on u only through Φ_k(u), the expected regressors under her current law. By Prop. 2 it is the expected *squared* step, and the expected step itself is zero (martingale). She can choose to learn more, never to learn in a chosen direction. CE6 Prop. 5(d) (the act cannot lower its score by changing what she believes) holds for 𝒥 unchanged. 𝒫 changes the score only through data the world returns.
- (c) **No incentive to make the world unpredictable.** (LP) is one-step in information. An act that raised future volatility would raise future 𝒫 but not present 𝒫, so it is not rewarded. Under the full objective of Prop. 1 it would be penalised, because more uncertainty means more future regret. This is the reverse of Schmidhuber's agent, which is rewarded for creating learnable novelty. Here that never pays in itself.
- (d) **Noise she makes.** If her command produces only noise in some channel, Φ_k(u) adds information that the unit's effect is zero. That information is finite, Σ_k shrinks, and Prop. 5(a) exhausts it.

### Proposition 8 (a developmental order that the equations imply; illustration, not a part)

At the start of life, M⁰_k = 0 on every command unit (CE6 Prop. 4), so her leverage J̄ = 0 at the mean. Then:
- for every **non-command** unit k ∉ 𝒰: J_{k,τ} = −H^{−1}J̄ᵀΩ̄ ∂r̂/∂Θ_k = 0, so 𝔊_k = 0. Knowing how the world moves is worth nothing while she believes she cannot affect any of it;
- for every **command** unit k ∈ 𝒰: J_{k,τ} = −Σ_a (∂J̄/∂Θ_k)ᵀ Ω̄_τ r̂_τ ≠ 0 whenever she anticipates a deficit r̂ ≠ 0. So 𝔊_k ∝ quadratic in anticipated deficit and precision.

Her first curiosity is therefore about **what her own outputs do**, in proportion to the needs she expects to have. As the command units gain non-zero means (leverage is learned), J̄ ≠ 0 and the non-command units gain 𝔊 > 0: curiosity about the world's laws grows with the leverage she has learned over them. *Illustration only:* a newborn engine that varies its own expressions at rest and watches what follows, then turns its interest to whatever its expressions turn out to move. Nothing in the operation names either phase. They follow from the zero-mean command prior, the regret metric and Prop. 4(b). This matches the developmental sequences IAC reports emerging (§I, §V of Oudeyer et al. 2007) without IAC's region constants.

### Proposition 9 (stability across ticks, for the closed loop of act and learner)

- (a) **Invariants hold in closed loop.** (P) never creates certainty beyond the innate prior, and (U) is exact conjugate Bayes, for every input sequence in Y^ℕ. The act only chooses that input from her history (CE6 Prop. 6(a)).
- (b) **A supermartingale for curiosity.** With 𝔊 and c held fixed over a window and λ_k = 0, V_t = ½Σ_k c_k tr(𝔊_k Σ_k) satisfies E[V_{t+1} ∣ S_t] = V_t − ½Σ_k c_k tr(𝔊_k ΔΣ_k,t) ≤ V_t. With drift, V_t ≤ ½Σ tr(𝔊_kΣ⁰_k) for all t.
- (c) **Input-to-state bound.** The act's added drive relative to CE6 is bounded by Prop. 3, so CE6 Prop. 6(d)'s argument holds with the box a replaced by a + sup 𝒫. The bound is loose without a log-Sobolev constant, as there.
- (d) **What is not claimed.** 𝔊 moves as the means move (Prop. 8), so V_t is not monotone over a lifetime: learning leverage *raises* the worth of other knowledge. The statement is per window of fixed metric, plus the uniform bound.

### Proposition 10 (calibration: the check on her own claims)

- (a) If the unit is correctly specified, E[e_k,t] = π̂_k,t + O(‖ΔΣ‖²), so m^c_k → 1 (the regression of e on π̂ through the origin has slope 1).
- (b) If the unit's update does not improve held-out prediction, E[e_k,t] ≤ 0 and m^c_k → ≤ 0, so c_k → 0 and the unit drops out of 𝒫. That covers the cases where a model-based bonus is fooled by its own assumptions (Lopes et al. 2012): an under-modelled noise channel, a lift that cannot express the regularity, a unit whose apparent structure was chance.
- (c) Clipping at 1 is a structural choice. Her curiosity never values learning more than her own model says is available. If her model is overconfident, that is repaired in the filter (volatility learning raises Σ), not in the act.

---

## 5. Against active inference's epistemic terms, exactly

Using CE6 §5.1's G-split with a Gaussian preference, and Schwartenbeck et al. 2019's three-way reading:

  G(π) = E_Q[c] − (salience: I(o; s ∣ π)) − (novelty: I(Θ; o ∣ π)) + const.

| | Salience | Novelty | (LP) |
|---|---|---|---|
| Object | fast hidden states | parameters | slow quantities (laws, command effects) |
| Metric | bits (Σ^{−1}) | bits (Σ^{−1}) | regret in her own regulation, 𝔊 |
| At present satiation, Ω_t = 0 | unchanged (does not vanish) | unchanged | present only if she anticipates need (Ω̄ > 0) and has, or may have, leverage |
| Static, learnable world | positive for ever if states move | falls as counts grow (each tick ~1/n); lifetime sum diverges (Prop. 5(b)) | lifetime sum ≤ ½tr(𝔊Σ_0) |
| Forgetting or drift | — | stays > 0 per tick (K3 analogue) | recurs at drift rate in the need metric, and only where habit does not already sample |
| Unlearnable noise | positive if modelled as states | → 0 if modelled as noise; positive if mis-modelled | → 0 by calibration, whatever the model believes |
| Weight against extrinsic value | 1 (by construction of G) | 1 | 1, by Prop. 1 |
| Can the act be swayed by its own output? | in predictive-processing forms, yes if output is an outcome of states (CE6 §5.1 item 5) | — | no: cut (Prop. 7(a)) |

**When (LP) and the novelty term coincide.** Only if 𝔊_k ∝ the Fisher information of unit k (every bit equally useful to her regulation), the unit does not drift, and the model is correctly specified. In the log-versus-linear sense they then still differ (Prop. 5(b)): novelty is ½ log det(I + ΣΦ), and (LP) is its first-order, trace form in the regret metric.

**Why not simply gate active inference's epistemic term by a learned precision** (CE6's suggestion, CCE3 m3)? A gated information term still prices bits, not use. Under drift it never satiates, and the gate's constant is a new hand-set weight. Prop. 1 removes both: the weight is 1, and the gate is 𝔊 itself, computed from her anticipated needs and her leverage.

---

## 6. Against the field and against existing operations, in the original

- **IAC / R-IAC** (Oudeyer et al. 2007). Same object, the progress of one's own predictor, per region. Differences: (i) progress here is a closed-form read of the posterior (no meta-predictor, no windows θ, τ, no split thresholds); regions are replaced by units of a lift; (ii) it is valued in the need metric, not as raw error decrease; (iii) it satiates (Prop. 4–5); IAC keeps it maximal; (iv) its weight against need is derived (Prop. 1); IAC's footnote 5 leaves it to a parameter; (v) no Q-learning of intrinsic reward, hence no non-stationary reward to chase. What IAC has that this lacks: it creates regions as it goes; here the units are fixed by the offline lift.
- **Compression progress** (Schmidhuber 2010). Same quantity up to metric (Prop. 2). Schmidhuber's agent is rewarded for *making* learnable novelty; this one is not (Prop. 7(c)). His also counts offline re-compression of the history; an exact conjugate learner has none, because the posterior is already sufficient. Offline progress would appear only with an amortised or limited learner (§10).
- **Empirical LP in RL** (Lopes et al. 2012): the ancestor of the calibration (M). New here: the empirical estimate multiplies a model-based value rather than replacing it, per unit, as a conjugate regression with no window.
- **Empowerment** (Klyubin et al. 2005): capacity of the actuation channel, a property of a known law, maximised. (LP) is a property of her *knowledge* of the law. Leverage enters only as a multiplier (J̄ in H and J), so she values learning about what she can move. She is not driven to be where she can move more. Keeping options open for unknown future needs is not represented (§10).
- **Value of information, knowledge gradient, dual control.** (LP) is a one-step expected value of sample information (Raiffa–Schlaifer; Frazier et al.'s knowledge gradient) in local quadratic form, against a homeostatic cost rather than a reward. Full dual control (Feldbaum; CE4's option) would value information exactly over the horizon; this design takes the one-step version, which is what makes it bounded and closed-form. Information-directed sampling (Russo and Van Roy) trades squared regret against information gain as a ratio; (LP) has no ratio and no information-gain term.
- **Optimal incongruity** (Berlyne; Hunt). The psychological claim that curiosity is regulated, not maximised. Prop. 4–5 give it a mechanism without a set point on "incongruity": the satiation comes from exhausting decision-relevant learnable uncertainty.

**Against the standard sequence operations.**
- **Fast-weight and delta-rule memories.** (U) *is* a delta rule with a matrix step (RLS). Its precision Λ_k is the memory's own record of what it has been written with. (LP) turns that record into a value for *what to write next*: a fast-weight memory that chooses its own next writes by the regret-weighted expected size of the write. No delta-rule memory, DeltaNet included, chooses its inputs.
- **Attention.** Read (LP) as a score over units: the query is her anticipated need and leverage (𝔊), the key is each unit's remaining uncertainty and the information an act would bring (Λ_k, Φ_k(u)). It is **need-conditioned attention over her own ignorance**, which is the brief's motivational-salience direction applied to *what to learn* rather than to what to read. Softmax attention selects among stored values by similarity. It has no notion of what it does not know, so it cannot represent this score.
- **State-space models (S4, Mamba).** Their state has no posterior, so no uncertainty for an act to reduce. A selective SSM's input-dependent gates decide what to keep, not what to seek.
- **Memory networks, NTM, Hopfield.** Content-addressed reads and writes. Hopfield energies give retrieval, not a value of new evidence; an NTM writes what arrives and never selects what arrives.
- **Predictive coding.** Updates on prediction error. Here the prediction error of the *next* datum on the *last* update is the calibration signal, a second-order use of prediction error that predictive coding does not make.
- **The strongest line** (CE1 + CE3 + CE2 + CE6): §7.

---

## 7. Against the strongest line, both ways

**What this operation can do that the strongest line cannot.**
1. **Act at rest.** In CE6, at Ω_t = 0 the act is the habit exactly, and with zero-mean command priors it stays the habit until habit noise alone teaches her what her outputs do (CE6 Prop. 4(iii) needs only positivity). Here she varies her command at rest, in the directions whose effects are uncertain and would matter to her future needs (Prop. 8). The variation is a function of her history, so the lived effect estimates stay unconfounded (CE6 Prop. 4(a) holds unchanged).
2. **Choose what to perceive by what she does not yet know.** Commands that change what she observes (orienting, timing) gain value by Φ_k(u), not by 𝒥. In the family they have value only if the observation itself moves her body.
3. **Check her own learning.** c_k is a read of whether her updates pay off, per unit. No member holds a quantity that tests its own epistemic claims against held-out data.
4. **A lifetime budget and a recurrence law for curiosity** (Prop. 5), and a supermartingale across ticks for the curiosity part (Prop. 9(b)), a partial answer to the family's open "stability across ticks".
5. **One equation for curiosity in Principle 10's sense**, with no added drive, no added weight, and EFE's non-satiation removed (§5).

**What the strongest line can do that this operation cannot.**
1. **Composition and switching.** The host is one law with factorised units. It has no item bank, no heads, no chain of order, no births or endings of causes, no random clock. It cannot hold several causes at once or what follows what. Its expressivity is that of a conditionally linear model in a frozen lift.
2. **Reading him through her body.** It has no self-read. (A self-read could be added only by joining.)
3. **Pure habit early in life.** The family's strong developmental commitment, "the newborn's act is pure habit until living earns its effects", is relaxed here by design. Whether early variation at rest is wanted is a design question the critics may weigh; I argue it is what "learning by living" needs.
4. **Cheaper acts.** (LP) needs J_{k,τ} at a few horizons per candidate. The family's act needs only the occupation.

**The join (where it belongs).** (LP) is defined on any posterior over slow quantities. On the strongest line it applies unit by unit: CE1's act-response blocks D_hj (matrix-normal, exact as written here); CE3's MNIW laws (exact; matrix-normal in M with W replaced by the law's own noise); CE1's rows (Gamma total, Dirichlet shares, Beta loadings, in log/logit coordinates under Laplace, with F_k their Fisher information); item contents (Gaussian); CE2's hazards. The decision metric comes from the derivative of CE6's occupation ν(u) with respect to each slow quantity (CE6 Prop. 7(a) gives ∂ν/∂u; the same resolvent gives ∂ν/∂θ). The join adds one term to (Act) and one conjugate regression per unit. It changes no member's update.

---

## 8. Constants by class

| Constant | Class | Argument |
|---|---|---|
| M_k, Λ_k, λ_k, c_k, habit | learned (lived) | §3.5 |
| g_j, ρ, λ_c | learned (family routes) | CD1/CC2; CE6 Prop. 7(c) |
| φ, C, W, V | learned offline, frozen live | perception and lift; their confounding is not on the command path because the command units' *coefficients* are lived from zero |
| M⁰_k = 0 on command units; plant given | structural | CE6 Prop. 4: no unconfounded estimate exists before living |
| Λ⁰_k | hyperparameter of learning | sets how much there is to learn; it bounds lifetime curiosity (Prop. 3, 5) |
| n_c (calibration prior strength), prior mean 1 | hyperparameter of learning; structural | trust the model until held-out data disagree (Prop. 10(a)) |
| clip of c to [0, 1] | structural | Prop. 10(c) |
| unit grouping of φ's columns | structural | by typed channel and the command/state split. A finer grouping gives the act more choice of what to learn and costs more; units never name a situation |
| block-diagonal units; Kronecker factoring of 𝔊 | structural (cost) | stated approximations; cross-unit information is dropped |
| one-step preposterior; local quadratic | structural | gives Prop. 3's bound and closed form; costs non-local VOI (§10) |
| weight of 𝒫 against 𝒥 | **none: 1, derived** | Prop. 1 |
| quadrature nodes for (DM) | computational | |

No windows, split thresholds or curiosity weight (all hand-set in IAC).

---

## 9. Room for the operator's switches (neutral reading; none decided)

- **`seek.forecast`.** Φ_k(u) contains information that arrives through his responses to her command. "On": count it (the total effect of do(u) on what she will observe). "Off": compute Φ_k(u) with his blocks held at their law under habit (the natural direct effect), so she still learns about him by watching but does not choose acts for how informative his response would be. The same place as CCE3's split for 𝒥.
- **`play.his_response`** (noted in round AM, not on the open list). (LP) is the "soft form" CAM1 described, learning his mind as a bounded, satiable, need-weighted term. Whether it is admitted is `seek.forecast`'s question.
- **K4.** Under strict K4, his face is never evidence, so his blocks give no progress about any unit. Curiosity about him then has no route; a fact for the switch.
- **`own.time`.** The operation does not run off-time. Over an absence (P) regrows Σ_k at the units' rates, so on return the budget V is larger by Prop. 5(c). *Illustration only:* after a long absence she is drawn to whatever has had time to change and matters to her. Whether off-time counts toward that regrowth is σ_off's question (CE1 (X)).
- **L27.** Nothing in (LP) values his channels except as information that changes her own future regulation; it is bounded by Prop. 3.
- **`ache.ages`, `mourn.drains`.** Untouched: (LP) values knowledge, not loss.

---

## 10. Failure modes and weaknesses (plainly)

1. **Curiosity is strictly instrumental to her anticipated regulation.** Whatever she can neither affect nor use to affect her body is uninteresting (Prop. 4(b), Prop. 8). That is the price of satiation without a hand-set weight. Whether it is too narrow for what developmental psychology calls curiosity is the weakest point I know of. In a rich learned law almost every slow quantity bears on some need through her leverage, but early in life the range is narrow by construction (Prop. 8).
2. **Local and myopic.** The quadratic form misses information that would switch her act between distant modes (habit mixtures). Per-component evaluation helps but is not exact. One-step information undervalues sequences of probes.
3. **Anticipated need from her own model.** Ω̄ comes from her predicted body under habit. If her model of her body's drift is wrong early in life, so is the metric. The innate prior on body dynamics therefore shapes early curiosity.
4. **The host is weak** (§7). As a standalone operation it does not meet the brief's expressivity demands. Its claim is the term and the measurement, made portable.
5. **Calibration is slow and noisy.** e_k has high variance. n_c trades early trust in the model against robustness to misspecification.
6. **Per-act monotonicity fails** (K2). Learning can raise the value of probing elsewhere. Only the budget and the window supermartingale hold.
7. **Replay has no equation here.** An exact conjugate learner gains nothing offline. If the lift is refitted offline (CF2's slot), the units, F and 𝔊 change, and the budget can rise.
8. **Option value is absent.** Being where she *could* act on more needs (empowerment-like) is not valued.

---

## 11. Ablations derived from the equations (Principle 5)

1. **Remove 𝒫** (the family): at Ω_t = 0 the act is habit. Command-unit precision grows only as Σ û ûᵀ under habit, with no bias toward directions that matter.
2. **Replace 𝔊 by the Fisher metric** (information gain; active inference's novelty): curiosity at rest no longer satiates under drift (Prop. 6(c)). Its lifetime sum diverges (Prop. 5(b)). Units with no bearing on her needs attract her.
3. **Remove the persistence factor** e^{−2λτ}: fast-changing units attract as much as stable ones.
4. **Remove calibration** (c ≡ 1): under a mis-modelled noise channel the pull persists, bounded but never exhausted.
5. **Replace Ω̄ by present Ω_t**: no curiosity at rest. The family's behaviour returns.
6. **Give the command units a non-zero innate mean**: Prop. 8's order is lost. Curiosity about world laws is present from the start, and the act's lived effect estimates carry the offline confounding CE6 Prop. 4(c) names.

---

## 12. Checks run (/tmp/claude-0/cf5/checks.py; identities only)

| | What | Result |
|---|---|---|
| K1 | VOI of a covariance reduction for quadratic regret, Monte Carlo against ½tr(GΔΣ) | 1.465 vs 1.454 |
| K1b | ½E‖Δm‖²_G against ½tr(GΔΣ) (Prop. 2) | 1.459 vs 1.454 |
| K2 | monotonicity of Σ − (Σ^{−1} + B)^{−1} in Σ | **fails** in the matrix case (Loewner 5000/5000, traced 829/5000); holds for scalars |
| K3 | steady-state information gain per tick for a tracked random walk (q = 0.1, r = 1) | 0.157 > 0 |
| K4 | lifetime sums, scalar static unit, 10⁶ observations | IG 6.908 (= ½ log 10⁶); progress 0.49999 ≤ 0.5 |
| K5 | ρ∫e^{−(ρ+2λ)τ}dτ = ρ/(ρ+2λ) | 0.0697674 both |
| K6 | 𝒫 ≤ ½tr(GΣ) over 2000 designs, gains 10⁻² to 10³ | max ratio 0.998 |

---

## Hand-back

- **The operation in one sentence:** a learning filter whose act scores each command by her body's expected need cost minus the expected squared step of her own learning in the metric of regret in her future regulation (anticipated need × leverage, discounted by how long the information lasts, calibrated by realised held-out progress), with weight 1, because both are one need objective with her learning inside the loop.
- **What is new:** curiosity derived, not added. Learning progress (IAC, Schmidhuber) and information gain (active inference's novelty, VIME, Bayesian surprise) are the same expected squared belief step in different metrics (Prop. 2). In the regret metric it has a derived weight, a per-act bound, a lifetime budget, a recurrence law under drift, zero value for noise, and a per-unit empirical calibration. A developmental order follows: first her own outputs' effects, then the laws her learned leverage reaches.
- **Can do, strongest line cannot:** act at rest and vary her outputs to learn their effects without confounding; choose what to observe by what she does not know; check her own learning; bound curiosity over a lifetime and across ticks.
- **Strongest line can do, this cannot:** composition, order, births and endings, the random clock, and the self-read. The host is a single conditionally linear law. The fix is the join (§7): one term in CE6's act and one regression per unit.
- **Weakest point:** curiosity is strictly instrumental to anticipated regulation. What she cannot affect, or cannot use to affect her body, never interests her, and early in life that range is narrow by construction.
