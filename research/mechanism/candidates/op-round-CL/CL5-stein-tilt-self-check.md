# CL5: Her model checks itself by its own score. Misfit is a learned log-tilt of her running predictive, written by score matching against her model's score (one conjugate block, no normaliser), read as the learning weight, the temperatures and the misfit's shape; the structural test bets on bounded Stein-score differences, so it is valid with no tail condition

Designer CL5, round CL (widening), 2026-12-14. Slot (00-brief.md, CL5 row): *new field: Stein's method and kernel Stein discrepancies (Stein 1972; Gorham & Mackey 2015; Liu, Lee & Jordan 2016; Chwialkowski et al. 2016; Matsubara et al. on robust generalized Bayes with Stein discrepancies). Misfit beyond the Gaussian family. Her model's misfit, the test's rates and the temperatures measured by a Stein discrepancy against her own model's score, valid for heavy tails and skew; whether it replaces or reads CK3's spectrum; what she can learn about her own model's errors without a normalising constant.*

**Binding sources read.** Round CL's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 87 and the open-questions list of report.md; CK1 §0–§2, §4 (the host, the tick, the count, the exceptions); CK3 in full; CK2 §0–§1, §4 (U0–U3) and §14; critic-CCK1.md §1, §2 (X1–X8), §5, §11; critic-CCK2.md §4; critic-CCK3.md §4.

**Read in the original this round (abstract or text, as stated).**
- Duran-Martin, Altamirano, Shestopaloff, Sánchez-Betancourt, Knoblauch, Jones, Briol and Murphy, *Outlier-robust Kalman filtering through generalised Bayes*, ICML 2024 (arXiv 2405.05646v2, HTML text, first half). These are read off the text: the loss ℓ_t(θ) = −W²(y_t, ŷ_t) log q(y_t | θ); the update Σ_t⁻¹ = Σ_{t|t−1}⁻¹ + w_t²HᵀR⁻¹H (their Prop. 3.1: R⁻¹ replaced by W²R⁻¹); the IMQ weight W = (1 + ‖y − ŷ‖²/c²)^{−1/2}; and Theorem 3.2 with the following statement: the (E)KF posterior has an unbounded posterior influence function, while the weighted posterior's is bounded whenever sup W < ∞ and sup W²‖y‖ < ∞.
- Matsubara, Knoblauch, Briol and Oates, *Robust generalised Bayesian inference for intractable likelihoods*, JRSS B 2022 (arXiv 2104.07359, abstract). It uses a Stein discrepancy as the loss of a generalised posterior, so that the normalising constant is never evaluated. Its posteriors are closed form or reachable by standard MCMC, and it proves consistency, asymptotic normality and bias-robustness.
- Altamirano, Briol and Knoblauch, *Robust and scalable Bayesian online changepoint detection*, ICML 2023 (arXiv 2302.04759, abstract): generalised Bayes with diffusion score matching gives conjugate posteriors in an online changepoint detector.
- Wenliang and Kanagawa, *Blindness of score-based methods to isolated components and mixing proportions* (arXiv 2008.10087; NeurIPS 2021 workshop), as summarised from its text: the Fisher divergence tends to zero as components separate, whatever the mixing proportions.
- Liu, Duncan and Gandy, *Using perturbation to improve goodness-of-fit tests based on kernelized Stein discrepancy*, ICML 2023 (arXiv 2304.14762, abstract): KSD tests have low power when the alternative has the same well-separated modes with other mixing proportions. A repair perturbs the sample by a Markov kernel that leaves the target invariant.

**From prior reading, not re-read this round:**
- Stein's method: Stein 1972 (Berkeley Symposium, the characterising equation of the normal law); Barbour 1988 and 1990 (the generator approach); Gorham and Mackey 2015 (*Measuring sample quality with Stein's method*, NeurIPS: Stein discrepancies as optimisation over a Stein set); Gorham and Mackey 2017 (*Measuring sample quality with kernels*, ICML: KSD with IMQ kernels controls weak convergence, while Gaussian and Matérn kernels fail for d ≥ 3); Gorham, Duncan, Vollmer and Mackey 2019 (diffusion Stein operators).
- Kernel Stein discrepancies: Liu, Lee and Jordan 2016 (*A kernelized Stein discrepancy for goodness-of-fit tests*, ICML: the closed form KSD² = E k_p(x, x′)); Chwialkowski, Strathmann and Gretton 2016 (*A kernel test of goodness of fit*, ICML: the same statistic with a wild bootstrap for dependent, τ-mixing data); Jitkrittum et al. 2017 (the finite-set Stein discrepancy); Huggins and Mackey 2018 (random-feature Stein discrepancies); Jitkrittum, Kanagawa and Schölkopf 2020 (the kernel conditional Stein discrepancy for conditional models).
- Score matching: Hyvärinen 2005 and 2007; Lyu 2009 (generalised score matching); Barp, Briol, Duncan, Girolami and Mackey 2019 (*Minimum Stein discrepancy estimators*: diffusion score matching as a Stein discrepancy); Dawid and Musio 2015 (local proper scoring rules); Shao, Jacob, Ding and Tarokh 2019 (the prequential Hyvärinen score for state-space models, JASA); Jewson and Rossell 2022 (the H-score for choosing among general-Bayes losses, JRSS B).
- Robustness, generalised Bayes and testing: Altamirano, Briol and Knoblauch 2024 (robust conjugate GP regression); Oates, Girolami and Chopin 2017 (control functionals); Huber 1964; Bissiri, Holmes and Walker 2016; Lyddon, Holmes and Walker 2019; Shafer 2021 and Waudby-Smith and Ramdas 2024 (testing and estimation by betting); Ville 1939.

**No validation was run.** No simulation of her, no scripted partner, no gate and no benchmark. There are seven short checks of equations (C1–C7, §14) in /tmp/claude-0/cl5/.

**Independence.** I read no other round-CL design. Where this design touches CL6's join, I state the interface and leave the decision open.

---

## 0. The operation in one paragraph

Stein's method starts from one fact. A density p is characterised by an operator built from its **score** s_p = ∇log p alone: for every smooth test field f,

  E_p[(𝒜_p f)(o)] = 0,  (𝒜_p f)(o) = f(o)ᵀs_p(o) + ∇·f(o).

The score does not change when p is multiplied by a constant, so **no normalising constant is ever needed**. Feed the world's observations through her own model's Stein operator. Whatever is nonzero on average is her model's misfit, measured in her model's own coordinates.

This design makes that the one way she checks herself.
- **Stein innovations.** At every tick, her run predictive p_t (CK1's conditional-Gaussian mixture, with parameter uncertainty integrated) has a computable score s_t. A fixed dictionary of test fields, passed through a **weighted** Stein operator, gives a bounded vector of **Stein innovations** b_t. Under her model, b_t is a martingale difference for *every* field, including when her predictive is a mixture (Prop. S1).
- **The misfit block 𝔰.** One block of CK1's carried family 𝒬⁺ holds a Gaussian posterior over the coefficients β of a **log-tilt** h_β, the correction that would turn her predictive into the world's: p̃_t ∝ p_t·exp(h_β). Integration by parts makes the Fisher-divergence loss of this tilt **quadratic in β**, with Hessian G_t and gradient b_t. So the tick writes 𝔰 by one conjugate site (Λ += η_𝔰G_t, h −= η_𝔰b_t). This is score matching of a correction to her own model, written as a generalised-Bayes site of the one step.
- **The dictionary.** It holds CK3's continuous part as one sub-family: a mean shift on lagged context (serial structure) and a quadratic (dispersion). It adds what lies beyond the Gaussian family: tail fields (log(1 + u²/c)) and odd fields (skew).
- **Reads.** Everything misfit used to set is now a read of 𝔰:
  - **(a)** the learning copies' write becomes diffusion score matching, whose weight is the ratio of the world's learned score to her model's score. In a Gaussian world it is 1, and the write is exactly CK1's (Prop. S5). Under heavy tails it bounds every observation's influence.
  - **(b)** every block's temperature is the information-matching ratio of that weighted score, which stays finite and positive whatever the tails (Prop. S7).
  - **(c)** the structural test bets on **bounded differences of a proper local scoring rule** (the weighted Hyvärinen score). Its false-commit bound needs no tail condition and no certified rate (Prop. S4). The Gaussian log-loss test of the join has **no** valid positive rate once the world's tails are polynomial (Prop. S3).
  - **(d)** the misfit's shape: dispersion, serial mean, tail index, skew.
  - **CK3's atom** (persistent bias, learnable only from her own acts) is kept unchanged. Stein's method cannot see it (Prop. S6(c)).

**The one-line form** (the tick is CK1's (O⁺); what is new is which block holds misfit, how it is written and what reads it):

  b_t = 𝒜^{m_t}_{p_t}[∇φ](o_t),  G_t = m_t(o_t)²·∇φ(o_t)S_t∇φ(o_t)ᵀ;  𝔰: Λ_β += η_𝔰G_t,  h_β += −η_𝔰b_t;
  m_{t+1}(u)² = clip_[m²_min, 1]( 1 − ∂_r h_{β̄_t}(u)/r ),  r = ‖u‖;  η_b = 1 ∧ 1/λ_max(H_b^{−½}J_b^m H_b^{−½});
  test: E_t(c) = inf_{n, θ∈C^n_a} Π_{s=a}^{t} (1 + λ_s[S^{m̂_s}(p_{n,θ,s}; o_s) − S^{m̂_s}(p_{c,θ̄_{s−1},s}; o_s)]),  λ_s·B_s ≤ ½.

The count stays **2 write rules and 2 kinds of state**. The rest of this document says why.

---

## 1. The field, first (what Stein's method gives, independent of the line)

1. **A characterisation by the score.** Stein (1972): Z ~ 𝒩(0, 1) if and only if E[f′(Z) − Zf(Z)] = 0 for all suitable f. The general (Langevin) form 𝒜_p f = fᵀ∇log p + ∇·f follows from one integration by parts, and Barbour's generator approach reads 𝒜_p as the generator of a diffusion with invariant law p. The operator uses p only through its score.
2. **A discrepancy.** Gorham and Mackey (2015): S(Q, p; ℱ) = sup_{f∈ℱ} |E_Q[𝒜_p f]|. It is zero iff Q = p, for a rich enough ℱ. Because E_Q[𝒜_p f] = E_Q[fᵀ(s_p − s_Q)] (integration by parts under Q), **the discrepancy is a projection of the score difference s_p − s_Q onto the test set**.
3. **A closed form.** For ℱ the unit ball of a vector RKHS, the supremum is attained by a witness. The squared discrepancy is E_{Q⊗Q}k_p(x, x′), with the Stein kernel k_p(x, x′) = s(x)ᵀk(x, x′)s(x′) + s(x)ᵀ∇_{x′}k + ∇_xkᵀs(x′) + tr∇_x∇_{x′}k (Liu, Lee and Jordan 2016; Chwialkowski, Strathmann and Gretton 2016, who add a wild bootstrap for dependent data). With IMQ kernels it controls convergence (Gorham and Mackey 2017). Finite feature sets give the FSSD and random-feature versions (Jitkrittum et al. 2017; Huggins and Mackey 2018).
4. **Estimation.** Taking ℱ = gradients of a parametric log-tilt gives the **Fisher divergence**, minimised by score matching (Hyvärinen 2005). Its diffusion-weighted form is a Stein discrepancy (Barp et al. 2019). For exponential families the loss is quadratic in the natural parameters. That is why generalised Bayes with these losses is conjugate (Altamirano et al. 2023) and closed form (Matsubara et al. 2022).
5. **Robustness.** A weight that decays like the inverse of the score's growth bounds the influence of any one observation (Matsubara et al. 2022; Duran-Martin et al. 2024, Theorem 3.2 in WoLF's form).
6. **Known blindness.** The Fisher divergence and KSD see only local shape. They are nearly blind to **mixing proportions between well-separated components** (Wenliang and Kanagawa; Liu, Duncan and Gandy 2023).

The design below uses items 1, 2, 4 and 5 as the operation and keeps item 6 as its stated limit.

---

## 2. Objects

### 2.1 Her run predictive and its score
Fix a channel group c, with observation o ∈ ℝ^{d_c} at tick t. Her run predictive (CK1's tick, before this tick's condition) is the mixture

  p_t(o) = Σ_{(J,ι)} w_{J,ι} 𝒩(o ; ŷ_{J,ι}, S_{J,ι} + Z_{J,ι}Σ_{θ|ι}Z_{J,ι}ᵀ),

and its score is s_t(o) = Σ r_{J,ι}(o)·(−S̄_{J,ι}⁻¹(o − ŷ_{J,ι})), with posterior responsibilities r. It is exact and costs one pass over the beam. Let (ŷ_t, S_t) be the predictive's mean and covariance, and u = S_t^{−½}(o − ŷ_t) its whitened coordinate. The coordinate is only a chart. **Nothing below assumes u is Gaussian under her model.** That is the first difference from CK3, whose M1 and test margin take her model's law of the whitened innovation to be 𝒩(0, I), which is false whenever the beam holds more than one component.

### 2.2 The weighted Stein operator
For a scalar weight m(o) > 0 that is **predictable** (fixed before o_t arrives) and the diffusion matrix M(o) = m(o)S_t^{½}:

  (𝒜^m_t f)(o) = f(o)ᵀ M Mᵀ s_t(o) + ∇·(M Mᵀ f)(o) = m²·fᵀS_t s_t + m²∇·(S_t f) + 2m(∇m)ᵀS_t f.

This is the diffusion Stein operator (Gorham et al. 2019; Barp et al. 2019) with a scalar weight. **Prop. S1**: E_{p_t}[𝒜^m_t f] = 0 for every f with m²S_t f p_t → 0 at infinity.

### 2.3 The dictionary (structural, argued in §10)
Test fields are gradients of scalar features φ_j(u; z_t), where z_t is a predictable context vector. Per coordinate i of a channel group:

| Family | Feature φ | What its coefficient measures | Contains |
|---|---|---|---|
| mean, serial | u_i·z_{t,ℓ}, with z_{t,ℓ} ∈ {1, ũ_{t−1,i}, …, ũ_{t−L,i}}; ũ := m(u)u, a bounded lagged innovation | a predictable shift of the world's conditional mean, a constant bias included | CK3's AR coefficients a_c |
| dispersion | u_i², u_iu_{i′} | a wrong scale or correlation | CK3's σ²_c |
| tails | −log(1 + u_i²/c_k), c_k ∈ {1, 4, 16} | polynomial tails, in a three-point Student-t basis | new |
| skew | ψ_s(u_i) = u_i·|u_i|/(1 + |u_i|) | asymmetry, with at most linear growth of its gradient | new |
| radial (when d_c > 1) | −log(1 + ‖u‖²/c_k) | jointly heavy tails (multivariate t) | new |

Let M be the number of features, a few per coordinate plus L lags. The tilt is h_β(u; z) = Σ_j β_jφ_j(u; z). A tilted predictive p_t e^{h_β} is normalisable iff the u² coefficient satisfies β_{disp} < ½ (whitened units), or β_{disp} = ½ and the tail coefficients sum below −½. The admissible set 𝔅 is convex. The posterior over β is read at its posterior mean projected onto 𝔅.

### 2.4 Stein innovations and their Gram
For features φ_j, put f_j = S_t^{−½}∇_uφ_j, the gradient in o-coordinates. Then

  b_{t,j} := (𝒜^{m_t}_t f_j)(o_t),  G_{t,jj′} := m_t(o_t)²·(∇_uφ_j)ᵀ(∇_uφ_{j′}) evaluated at (u_t, z_t).

b_t ∈ ℝ^M is the vector of **Stein innovations** and G_t ⪰ 0 its Gram. For the constant-mean feature φ = u_i with m ≡ 1, b_{t,i} = (S_t^{½}s_t(o_t))_i, the whitened model score. That is CK3's whitened innovation when the predictive is a single Gaussian. Every other feature is a new check her model can make on itself.

### 2.5 The block 𝔰 (one block of 𝒬⁺)
Per channel group c: a Gaussian posterior 𝒩(β̄_c, Λ_c⁻¹) over the tilt coefficients, read projected onto 𝔅. It holds in one object:
- the **shape of her model's error** on that stream;
- the **weight** her learning gives each observation;
- the **temperatures**;
- the **bet scale** of the test.

CK3's atom block (τ², δ_b; one per pooling class) stays a separate factor of the same misfit node, written as CK3 writes it (§4.5).

---

## 3. The write: one conjugate site of the tick

### 3.1 Derivation
Let Q_t be the world's conditional law of o_t given the past, and p̃ = p_t e^{h_β}. The weighted Fisher divergence from the world to the tilted model is

  𝔉^m(Q_t ‖ p̃) = ½E_{Q_t}‖Mᵀ(s_t + ∇h_β − s_{Q_t})‖².

Expand it and integrate the cross term with s_Q by parts under Q (Hyvärinen's step, with boundary terms vanishing):

  𝔉^m = E_{Q_t}[ ½(∇h_β)ᵀMMᵀ∇h_β + (𝒜^m_{p_t}∇h_β)(o) ] + E_{Q_t}[ ½‖Mᵀs_t‖² + ∇·(MMᵀs_t) ] + const(Q).

The second bracket does not involve β, and ∇h_β = Σ_jβ_jf_j is linear in β. So the per-observation loss is

  ℓ^𝔰_t(β) = ½βᵀG_tβ + βᵀb_t,   (S)

**a quadratic in β whose only data are her model's score at the observation and the dictionary's derivatives.** No normaliser of p_t, of p̃ or of Q enters.

### 3.2 The site
Generalised Bayes with loss (S) and the Gaussian prior of 𝔰 is conjugate:

  Λ_c ← Λ_c + η_𝔰G_t,  h_c ← h_c − η_𝔰b_t,  β̄_c = Λ_c⁻¹h_c.

This is the form of every Gaussian block's condition in CK1's tick: precision += a Gram, score += a residual. It is the generalised-Bayes loss CCK1 asks the join to admit as "a loss of the one step" (CCK1 §1, condition (b)). Altamirano et al. (2023) write the same kind of conjugate site for a fixed exponential family. Here the family is **the tilts of her own running predictive**, so its base measure moves every tick.

### 3.3 Typing (constraints on the run, no rule added)
- **Prequential.** b_t is computed against p_t *before* this tick's condition. Under her model it is a martingale difference whatever her parameters are (S1). 𝔰's sites are prequential records: written live and never recomputed in replay. This is CK3's §2.3 typing, which I keep.
- **Untempered perception.** As in CK1 and CK3, 𝔰 never weights the living copy. Perception changes only through a commit (§4.6).
- **Ageing.** 𝔰 relaxes concentration toward its prior with its mean held, by CK1's one-sided form ν′ = ν − hq(ν − ν⁰)₊ (CCK1 X2). Its prior is centred at β = 0 ("her model is right").

### 3.4 Its own temperature, and where the regress stops
(S) is not a likelihood, so its scale is arbitrary and η_𝔰 must be set. I take the information-matching read on 𝔰's own sites: η_𝔰 = 1 ∧ 1/λ_max(Ḡ^{−½}V̂_bḠ^{−½}), with Ḡ the running mean of G and V̂_b the running second moment of b_t + G_tβ̄ (the per-tick gradient of (S) at the current fit). Every feature's weighted gradient is bounded once m is (§3.5), so **V̂_b exists under every world law**. There is no tail regress to stop: CK3's §2.5 had to declare its own conjugate likelihood untempered "by argument"; here the self-read is bounded by construction. One level is enough.

### 3.5 The weight, as a read of 𝔰
The weight is the ratio of the world's learned radial score to her model's:

  m_{t+1}(u)² = clip_{[m²_min, 1]}( 1 − ∂_r h_{β̄_t}(u)/r ),  r = ‖u‖, h restricted to its radial (even) features.

- **Gaussian world** (tilt zero): m ≡ 1.
- **Student-t world with ν degrees of freedom**: the tilt is ½r² − ((ν + 1)/2)log(1 + r²/ν) (C4 recovers exactly these coefficients). Then m² = (ν + 1)/(ν + r²) ∝ (1 + r²/ν)⁻¹. That is the **IMQ weight** with c = ν, i.e. WoLF's weight with its threshold learned rather than set, and the efficient M-estimator weight for that tail.
- **Lighter tails than her model claims**: the ratio exceeds 1, and the clip keeps m ≤ 1. The weight therefore only ever discounts, as WoLF's does.

The floor m²_min > 0 keeps m positive. It is a hyperparameter of learning and keeps the influence bounded below as well as above.

For the **test**, boundedness is needed whatever the tilt says (§4.3). The test therefore uses m̂ = min(m, m_IMQ(c_max)), with c_max a large hyperparameter of learning.

---

## 4. The reads: weight, temperatures, test, shape, atom, structure

Every read is of 𝔰 as it stood before the step that uses it (predictable). None is stored, and none is a rule.

### 4.1 The learning copies' write: weighted score matching
CK1's learning copies condition each world-type block on its log-likelihood at temperature η. In this design, the **one loss** of a world-type block's learning copy is the diffusion score-matching loss with M = m_tS^{½}. For a location block (o = a + Zθ + noise; CK1's affine stalks) it is

  ℓ_t(θ) = ½m_t²(o − μ_θ)ᵀS⁻¹(o − μ_θ) − 2m_t(∇_om_t)ᵀ(o − μ_θ) + const,

whose site is precision += η_b m_t²ZᵀS⁻¹Z and score += η_b[m_t²ZᵀS⁻¹(o − ŷ) − 2m_t Zᵀ∇_om_t].
- **At m ≡ 1 this is exactly CK1's Gaussian site** (Prop. S5; C5).
- With the IMQ weight, the leading term is WoLF's update with R⁻¹ → m²R⁻¹ (Duran-Martin et al., Prop. 3.1). The second term is the integration-by-parts correction that makes the loss a proper divergence (Fisher, not a weighted likelihood), so the estimator is consistent for the world's score projection rather than biased by the down-weighting.
- **Scale and shape blocks** (noise R, clocks) are written by the same loss, with their own score in their own parameter. For a Gaussian scale this differs from the likelihood but stays consistent.
- **Command-type blocks** keep CJ5/CK3's two-group loss (M*), with group 2's model score replaced by this weighted score (§4.5).

So "misfit changes how she learns" now means: **an observation counts in proportion to how far the world's learned score agrees with her model's at that point**, and a world with heavier tails than she thinks cannot drag a block by one extreme observation.

### 4.2 Temperatures
With the weighted estimating function ψ_b (the θ_b-gradient of ℓ_t), let H_b be its expected Hessian (the m²-weighted information) and J_b its long-run variance. The temperature is the information-matching read (Lyddon, Holmes and Walker 2019), in CK3's form:

  η_b = 1 ∧ 1/λ_max(H_b^{−½}J_bH_b^{−½}),  J_b = Σ_c φ^m_c H_{b,c}.

- φ^m_c is the long-run variance ratio of the **weighted** whitened innovations of group c. It is read from 𝔰's mean-serial coefficients as CK3's AR read: φ^m = σ̃²/(1 − Σ_ℓβ̄_{serial,ℓ})². It is evaluated at the posterior mean projected into the stationary region, which is CCK1's repair of CK3-S1 (the posterior expectation is infinite).
- σ̃² is the weighted variance ratio E[m⁴u²]/E[m²]²·(model-relative). It is finite under every law, because m²u is bounded (Prop. S7).
- **In a Gaussian world with no serial misfit, η_b = 1.** Under a heavy-tailed world, CK3's η = 1/φ collapses toward 0 (the variance of a Gaussian score is infinite for ν ≤ 2, and very large near it; C7: 2259 at ν = 1.5 under truncation). The weighted η stays near its Gaussian value (C7: 0.037–0.042 in the weighted score's own units across ν = 1.5–3).

### 4.3 The structural test: betting on bounded Stein-score differences
The **weighted Hyvärinen score** of a predictive density p at o, with predictable weight m̂, is

  S^{m̂}(p; o) = ½‖M̂ᵀ∇log p(o)‖² + ∇·(M̂M̂ᵀ∇log p)(o).

It is a **proper local scoring rule**: E_Q[S^{m̂}(p; o)] − E_Q[S^{m̂}(Q; o)] = 𝔉^{m̂}(Q ‖ p) ≥ 0 (Hyvärinen 2005; Dawid and Musio 2015; diffusion form, Barp et al.). It needs no normaliser of p.

For CK2's objects (head h, lineage i from window start a, edit cell c = (e, k), precedence null 𝒩(e), and the certified region C^n_a), with m̂_s centred at the continuing cell's predictive mean at s − 1:

  X_s(n, θ; c) := S^{m̂_s}(p_{n,θ,s}; o_s) − S^{m̂_s}(p^{plug}_{c,s}; o_s),  p^{plug}_{c,s} := the cell's predictive at its posterior mean θ̄_{s−1} (the continuing cell's for s < k),

  E_t(c) = inf_{n∈𝒩(e)} inf_{θ∈C^n_a} Π_{s=a}^{t} (1 + λ_sX_s(n, θ; c)),  commit c ⇔ E_t(c) ≥ A_{e,k} = F_{e,k}/ρ_{e,k}.   (T)

- **The bet λ_s** is predictable, in [0, 1/(2B_s)], where B_s := sup_{o, n, θ∈C}|X_s| is computed before o_s from the two predictives and m̂_s. B_s is finite because m̂ ≤ m_IMQ(c_max) (C3: B = 0.71, 1.59, 6.96 for whitened shifts 0.5, 1, 3 at c = 4; without the weight the difference reaches 10⁴ on |o| ≤ 10⁴).
- **Within that range λ_s is chosen for growth, not for validity.** The approximate Kelly fraction λ*_s ≈ 𝔼̂[X]/𝔼̂[X²] is read from 𝔰 and the cell's predictive (the expected advantage is the difference of two weighted Fisher divergences, each estimated by the tilt: §4.4), then clipped to the range. CK2's engagement weight w_s multiplies λ_s, which is harmless (any predictable λ in range is valid).
- **The null.** H^S_0(e, k): some component n ∈ 𝒩(e) with θ° ∈ C^n_a is, at every tick s ≥ k, **no farther from the world in weighted Fisher divergence** than the cell's plug-in predictive: 𝔉^{m̂_s}(Q_s ‖ p_{n,θ°,s}) ≤ 𝔉^{m̂_s}(Q_s ‖ p^{plug}_{c,s}). Prop. S4 gives P(false commit) ≤ ρ_{e,k}/F_{e,k} + α_C with no tail, central or sub-Gaussian condition.
- **What is kept from CK2:** the precedence null, the confidence-set nuisance (Berger–Boos), the precedence restricted to what her draw identifies, the lever κ_er, the price F in nats and the hazard ρ. **What changes:** the increment (a bounded proper-score difference in place of a tempered log-likelihood ratio), the numerator (a plug-in, as in Dey–Martin–Williams's online form, in place of the η-mix), and the meaning of "the continuing structure is the risk minimiser" (weighted Fisher in place of KL-central). CK3's D̄, the per-cell freeze and the factor ½ were already retired by CCK1's X1. Here no rate needs certifying at all.

### 4.4 The misfit's shape (reads for the act, for the operator's view, and for the test's bet)
- **Magnitude:** 𝔇_c = ½β̄ᵀḠβ̄. This is the estimated weighted Fisher divergence from her predictive to the world on the dictionary's span: a preconditioned **feature Stein discrepancy** (Huggins and Mackey 2018; FSSD, Jitkrittum et al. 2017). The plain FSD² is ‖𝔼̂b‖²/M; 𝔇 is its Ḡ⁻¹-weighted form, ½𝔼̂bᵀḠ⁻¹𝔼̂b, at the score-matching optimum.
- **Coordinates:** a serial mean (β_serial), a dispersion (β_disp), a tail index (ν̂ from the tail coefficients, ∞ when they are credibly 0) and a skew (β_skew). Each comes with its posterior width.
- **What the act reads:** CK1's caution term (parameter variance in the expected need) is unchanged in form. Because the learning weight bounds influence, the posterior width now reflects tails correctly, so caution grows where her world is heavy-tailed rather than being misled by an over-tight Gaussian posterior. No new term in the act.

### 4.5 The atom: kept, unseen by Stein
CK3's persistent bias δ_b and its atom τ² are kept exactly. The only change is that (M*)'s group 2 is the weighted score ψ_b, so the bias prior's metric is H_b (the weighted information) instead of the Gaussian Fisher metric. Prop. S6(c) says why 𝔰 cannot replace it.

### 4.6 From misfit to structure: a tilt as content
A tilt that persists is a candidate for structure. CK3's **misfit edit** (i, {𝔪}) becomes the **tilt edit** (i, {𝔰}): a child cause whose emission on group c carries the tilt e^{h_β}, with β free.
- It is tested by (T) like any edit. (T) needs no normaliser, so **an unnormalised (energy-based) predictive is a legal edit.** CK2's log-loss test could not evaluate it without integrating the tilt.
- Once committed, perception (the living copy) uses the tilted emission. If the tilt is a function of the residual o − Hx only, its normaliser does not depend on the state x, so the state posterior needs no normaliser either. The non-Gaussian condition is projected back onto 𝒬⁺ by CK1's existing moment-matching projection (exception 2, Gauss–Newton or one weighted update in WoLF's form). Scale and shape parameters of a committed tilt keep learning by score matching, which also needs no normaliser.
- By CJ2's clause (i) (fewer and lower-order groups first), the tilt edit precedes content edits, as CK3's misfit edit did. CCK1's X1 places it in the precedence null, fitted in hindsight.

---

## 5. Derivations

### Prop. S1 (Stein innovations are martingale differences under her model, mixtures included)
Let p_t be any density on ℝ^d with a C¹ score (any finite Gaussian mixture), m a predictable C¹ weight and f a C¹ field with m²S_t f p_t → 0 at infinity. Then E_{p_t}[(𝒜^m_t f)(o)] = 0. Hence, if the world's conditional law is p_t, then E[b_t | 𝓕_{t−1}] = 0 for every feature.

*Derivation.* (𝒜^m f)p = ∇·(m²S f p), by the product rule with ∇p = p s. Integrate and apply the divergence theorem. ∎ *Check C1:* for a two-component mixture predictive with IMQ weight centred at the mixture mean, E_p[𝒜^m f] = 0 to 10⁻¹⁰ for constant, linear and cubic f.

**Reading.** CK3's statement "her model claims g is a unit-variance martingale difference" is a second-order claim, and its Gaussian reading of g is wrong for a mixture. S1 is the exact claim her model makes, for every test field at once.

### Prop. S2 (the tilt is score matching; what it estimates)
The population minimiser of E_Q[ℓ^𝔰(β)] is β* = −Ḡ⁻¹E_Q[b], the weighted-L²(Q) projection of the score difference s_Q − s_p onto span{∇φ_j}. If the world is a tilt in the dictionary, Q ∝ p e^{h_{β°}}, then β* = β°.

*Derivation.* By §3.1, E_Q[ℓ^𝔰(β)] = 𝔉^m(Q ‖ p e^{h_β}) + const, a convex quadratic in β. Its stationary point is β*. At β = β° the divergence is 0. ∎ *Check C4:* with an 𝒩(0, 1) base, features {u², log(1 + u²/ν)} and the world t_ν, β* = (½, −(ν + 1)/2) exactly, for ν = 3, 5, 10.

### Prop. S3 (the join's log-loss test has no valid positive rate under polynomial tails)
Take the Gaussian location class p_θ = 𝒩(θ, s²) and a world whose residual z has a polynomial tail (P(|z| > x) ~ x^{−ν}). Then for every λ > 0 and every θ ≠ θ°, E_Q[(p_θ/p_{θ°})^λ] = +∞. So CK2's (central) condition fails at every rate, and so does its Prop. U2(b), whether or not CK3's Gaussian misfit edit is in the null.

*Derivation.* (p_θ/p_{θ°})^λ = exp(λ[δz/s² − δ²/(2s²)]) with δ = θ − θ°, and E[e^{az}] = ∞ for every a ≠ 0 under a polynomial tail. The η-mix numerator integrates this over a posterior that gives mass to δ ≠ 0. ∎ *Check C2:* for z ~ t₃, the truncated E[e^{0.05z}] is 1.0039, 1.0055, 2.60 and 4.2·10⁷ at truncation 100, 200, 400 and 800. It diverges.

**Reading.** This is the weakest point CK2 (§14.1) and CK3 (§12.1) share, and CCK1 X1 left it open. It is not a matter of reading a smaller rate. No rate exists for a Gaussian log-loss increment. The repair must change the increment, which is what (T) does.

### Prop. S4 (validity of the Stein-score test, with no tail condition)
Fix c = (e, k). For every law Q in H^S_0(e, k) with θ° ∈ C^n_a, and every stopping time,

  P_Q(sup_t E_t(c) ≥ A_{e,k}) ≤ 1/A_{e,k} = ρ_{e,k}/F_{e,k}.

With the nuisance, P_Q(c commits from k) ≤ ρ_{e,k}/F_{e,k} + P_Q(θ° ∉ C_a).

*Derivation.*
1. E_t(c) ≤ K_t := Π_s(1 + λ_sX_s(n, θ°; c)), because the infimum is at most the value at the true (n, θ°).
2. |λ_sX_s| ≤ ½, so every factor is positive.
3. Under H^S_0, E_Q[X_s | 𝓕_{s−1}] = 𝔉^{m̂_s}(Q_s ‖ p_{n,θ°,s}) − 𝔉^{m̂_s}(Q_s ‖ p^{plug}_{c,s}) ≤ 0, by propriety: the Q-only terms cancel because m̂_s and the plug-in are predictable. With λ_s ≥ 0 predictable, K is a nonnegative supermartingale from 1.
4. Ville. The nuisance step is CK2's U2 step 4 unchanged.

No moment of Q beyond the existence of the two divergences is used. Boundedness is supplied by the weight, not assumed of the world. ∎

**Well-specified case.** If Q_s = p_{n,θ°,s} (the truth is a fixed member of a preceding structure), then 𝔉(Q ‖ null) = 0 and the null holds for every alternative, whatever the tails of p_{n,θ°} itself. This is CK2's U2(a), which here also holds for heavy-tailed models and for tilt edits that are never normalised.

### Prop. S5 (reduction to the host)
For a location block with Gaussian noise S, take M = S^{½} (m ≡ 1). Then:
- **(a)** the diffusion score-matching loss equals the negative log-likelihood up to a θ-free constant, so §4.1's site is CK1's site;
- **(b)** X_s = log p^{plug}_{c,s}(o_s) − log p_{n,θ,s}(o_s) for location-only edits, so (T)'s increment is CK2's log-likelihood ratio (unbounded, hence not a betting increment);
- **(c)** 𝔰's mean-serial and dispersion features at m ≡ 1, with a single Gaussian predictive, write exactly CK3's continuous-part sufficient statistics (lagged products and squares of the whitened innovation).

*Derivation.* (a): ½‖Mᵀs_θ‖² + ∇·(MMᵀs_θ) = ½(o − μ_θ)ᵀS⁻¹(o − μ_θ) − d. (b) follows from (a). (c): with φ = u_iz_ℓ, b_t = z_ℓ·(score), which is CK3's regressor–innovation product, and G_t = z_ℓ², which is its xxᵀ. ∎ *Check C5:* loss differences equal to 10⁻¹⁵ for a random 3-dimensional S and two θ.

**Reading.** The design is the host where the world is Gaussian, and departs from it only through the learned weight. "Replace or read CK3's spectrum": **𝔰 replaces CK3's continuous part and contains it at m ≡ 1. It reads nothing of CK3's continuous part, and it keeps CK3's atom as is.**

### Prop. S6 (what she can and cannot learn about her errors without a normaliser)
- **(a) Identified:** the gradient ∇(log Q − log p_t), projected onto the dictionary, on any connected region where Q has mass. That is the shape of her error: where her predictive is too thin or too thick, its tails, its skew, and a predictable mean she misses.
- **(b) Not identified:** any tilt that is locally constant on the support, h = Σ_r κ_r1_{R_r}, with Q-mass between the regions R_r negligible. In particular, **mixing proportions between well-separated components of her predictive are invisible.** (Wenliang and Kanagawa's Proposition 1 shows the same for the Fisher divergence; Liu, Duncan and Gandy show it for KSD tests.)
- **(c) Not identified:** a persistent bias absorbed by her parameters (CK3's M6(b)). Any functional of her own predictive, Stein's included, is unchanged when the pseudo-true value moves with the bias. Only her own act's exogenous draw separates it. CK3's atom stays.

*Derivation.* (a), (b): the loss depends on h only through ∇h on supp Q. (c): as CK3 M6(b). ∎ *Check C6:* for mixtures 0.2/0.8 against 0.8/0.2 with components at ±μ (unit variance), the Fisher divergence is 0.27, 0.018 and 5·10⁻⁸ at μ = 1, 3, 6, while the KL divergence is 0.44, 0.83 and 0.83.

**Reading for her.** Without a normaliser she can learn the **shape** of her own error, everywhere her world goes, live. She cannot learn **how much weight** her world gives to one of several separate regimes relative to another, from shape alone, nor a persistent bias her own model absorbs. The first is learned in the join by the index weights (rows, hazards: log-likelihood objects of the tick, unaffected here). The second is learned only by acting. In her internal state this division is sharp: the **shape** of misfit is learned by perceiving; the **proportions** of regimes are learned by remembering their sequence; the **bias** is learned by acting.

### Prop. S7 (finite, positive temperatures under any tails)
If sup_u m(u)²‖u‖ < ∞ and sup_u m(u)‖∇m(u)‖ < ∞ (true for the clipped learned weight whenever the tilt has any tail feature active, and for m̂ always), then ψ_b is bounded. So J_b < ∞ under every world law with summable autocovariances of ψ_b (e.g. α-mixing), and η_b > 0.

*Derivation.* ψ_b is a bounded function of (u, z) times bounded tangent rows. ∎ *Check C7:* for t_ν at ν = 1.5, 2.5, 3, the second moment of the unweighted location score (truncated at 10⁶) is 2259.5, 4.99 and 3.00 (the first diverges as truncation grows). The IMQ-weighted score's (c = 4) is 0.037, 0.041 and 0.042.

---

## 6. Unity: the count

| | The join after CK (CK1 + CK2 + CK3, with CCK1 X1) | With CL5 |
|---|---|---|
| Write rules | tick (O⁺); priced commit | **tick; commit: 2** |
| Kinds of state | point of 𝒬⁺; store | **point of 𝒬⁺ (now holding 𝔰 in place of 𝔪's continuous part); store (𝔰's prequential sites): 2** |
| Misfit objects | 𝔪: AR density per channel group (φ, σ²), atom τ², persistent δ_b | 𝔰: tilt coefficients per channel group; atom τ² and δ_b kept |
| Test increment | tempered log-likelihood ratio, η-mix numerator, rate certified by 𝔪's one-step read | bounded weighted-Hyvärinen difference, plug-in numerator, bet clipped by a predictable bound; no rate to certify |
| Learning-copy loss | tempered log-likelihood | weighted diffusion score matching (equal to the former at m ≡ 1) |

- **No rule added.** 𝔰 is written by the tick's condition as a conjugate generalised-Bayes site, (S). The learning copies' loss changes, but CK1 already counts its world, command and habit estimating functions as "three losses of this one step under one typing sentence". This changes one of the three losses and adds none. The test is R2 with a different increment. The tilt edit is R2 on one more coordinate group.
- **No kind added.** 𝔰 is a Gaussian block of the DAG family, truncated to 𝔅. Its sites are store records typed prequential.
- **Removed:** CK3's AR-on-innovations factor (contained as a sub-dictionary); the Gaussian reading of whitened mixture innovations; the need for a test rate certificate (CK2's U3, CK3's one-step σ²⁺ read) and with it the shared weakest point; CK3's regress-stop exception (§3.4).
- **Exceptions added:** one, a **currency seam** (§7.2 item 1). The test increment is in weighted-Fisher units, while the projection's error budget (K1) and the index weights stay in nats. The commit's threshold, its price F and κ_er stay in nats of e-value, so the commit is still priced in one currency. What differs is the sense in which "the continuing structure is closer to the world".

**Answer to the brief's question.** It enters the join **without adding a write rule or a kind of state**. It **replaces** part of the join: CK3's continuous part, the learning copies' loss and the test's increment. It **keeps** CK3's atom and every other part.

---

## 7. Against the join

### 7.1 What this operation can do that the join cannot
1. **Measure misfit beyond the second moment:** tails, skew and a joint tail, per stream, learned live, from her model's own score. 𝔪 holds a mean and a variance.
2. **Be exact for her actual predictive,** a mixture over configurations and cells. Every Stein innovation is a martingale difference under her model (S1). 𝔪's Gaussian reading of a whitened mixture innovation reports her own mixture's non-Gaussianity as misfit.
3. **Keep a valid structural test under heavy tails.** The join has no valid positive rate there (S3). (T) needs no tail condition (S4).
4. **Learn with bounded influence:** one extreme observation cannot move a block arbitrarily (WoLF's Theorem 3.2 in form), and temperatures stay finite (S7). The join's η = 1/φ goes to 0 or becomes undefined.
5. **Hold and test unnormalised structure.** A tilt edit (an energy-based emission correction) is testable and learnable without ever computing a normaliser (§4.6). The join's grammar can only propose families whose predictive it can normalise.
6. **Separate three things she learns about her own model by three routes** (S6): shape by perceiving, proportions by remembering, bias by acting.

### 7.2 What the join can do that this cannot
1. **One currency.** The join prices fit, approximation error (K1) and evidence in nats, and its test is growth-optimal against a simple alternative in the log-loss sense. The Hyvärinen score is not in nats. (T)'s e-value is valid, but its growth rate is a weighted-Fisher gap, not a KL gap, so its delay is not first-order optimal in Lai's sense.
2. **Mixing proportions.** Log-loss sees a change in the relative weight of well-separated regimes (C6: KL 0.83). (T) is nearly blind to it (5·10⁻⁸). Edits that change only proportions between separated configurations lose power under (T). The join's index weights still learn them, but the commit tests them weakly.
3. **Power in a Gaussian world.** Bounded bets cost power where tails are truly Gaussian: m̂ ≤ m_IMQ(c_max) always discounts large residuals. The cost shrinks as c_max grows, at the price of smaller admissible bets (B_s grows).
4. **Discrete channels.** The Langevin operator needs a continuous observation space. Discrete channels need a discrete Stein operator (difference operators; Yang et al. 2018; Matsubara et al. on discrete Fisher divergences), which is stated, not written here.
5. **Persistent bias.** The same as the join (CK3's atom). Nothing gained.

### 7.3 A neutral way to have both (not decided here)
Prop. S5 shows the two increments coincide for Gaussian location edits at m ≡ 1. A join could keep the log-likelihood test for edits of the **index** (proportions, hazards, rows: categorical blocks whose log-loss increments are bounded whenever their probabilities are bounded away from 0), and use (T) for edits of continuous emission blocks and tilts. That would be two increments inside one R2 and one threshold. Whether this split is worth a typed exception is CL6's or the critics' call.

---

## 8. Against existing operations and prior work

| Prior work | What it has | What is used differently or added |
|---|---|---|
| **KSD goodness-of-fit tests** (Liu, Lee and Jordan 2016; Chwialkowski, Strathmann and Gretton 2016; FSSD; KCSD) | a batch U- or V-statistic of a fixed model against an i.i.d. (or τ-mixing, with wild bootstrap) sample; a p-value | a **running, self-applied** check of a model that keeps changing: the base measure is her predictive at each tick. Stein innovations are martingale differences by construction, so no bootstrap is needed. The discrepancy is not tested once but **learned as a block** that sets how she learns and commits |
| **Score matching, minimum Stein discrepancy estimators** (Hyvärinen 2005; Lyu 2009; Barp et al. 2019) | fitting an unnormalised model by the Fisher divergence | fitting only the **correction** to her own model (a tilt with her running predictive as base), conjugately and online, so that the misfit's estimate is in the coordinates of her own score |
| **KSD-Bayes, DSM-Bayes** (Matsubara et al. 2022; Altamirano et al. 2023, 2024) | generalised posteriors with Stein losses: robust, closed form or conjugate; β or weights set by heuristics | the loss's **weight is learned** as the ratio of the world's learned score to her model's (§3.5), so the robust posterior reduces exactly to Bayes in a Gaussian world (S5) and becomes the IMQ form under Student-t tails |
| **WoLF** (Duran-Martin et al. 2024) | a weighted-likelihood Kalman update with an IMQ weight and a set threshold c; a bounded posterior influence | the same leading term, plus the divergence correction (a proper Fisher loss, not a weighted likelihood), with c learned; and the same weight reaching the temperatures and the structural test |
| **Prequential H-score** (Shao et al. 2019; Dawid and Musio 2015; Jewson and Rossell 2022) | model comparison for state-space models and among loss functions without normalisers; consistency | a **sequential e-process** on bounded weighted H-score differences, inside a precedence-ordered structural grammar, valid at any stopping time (S4) |
| **Testing by betting** (Shafer 2021; Waudby-Smith and Ramdas 2024) | nonnegative supermartingales from bounded increments with predictable bets | the increments are proper-score differences, so the null is "the preceding structure is closer to the world" and needs no tail condition |
| **Generalized universal inference** (Dey, Martin and Williams) | online e-values from a learning-rate-scaled risk with a plug-in estimator, valid under a strong central condition | here the central condition is not needed: boundedness plus propriety replace it (S4). Their online plug-in form is kept |
| **Model discrepancy** (Kennedy–O'Hagan; CK3) | a persistent discrepancy confounded with parameters | kept (atom). The tilt adds a shape discrepancy, which is identified from her own observations (S6(a)) |
| **Blindness and its repairs** (Wenliang and Kanagawa; Liu, Duncan and Gandy 2023; Zhang et al. 2022) | score-based methods miss mixing proportions; perturbation by a target-invariant Markov kernel restores power | the same limit, located: in her, proportions are learned by the index weights, not by 𝔰. A perturbed variant (her own predict kernel as the invariant kernel) is a possible repair, not shown |

**Against the standard operations.**
- **Softmax and linear attention; DeltaNet, MesaNet.** Their writes weigh each input by a learned or fixed metric. None measures its own model's misfit, and none down-weights an input by how far the world's score departs from its own at that input. DeltaNet's write is the m ≡ 1, Gaussian, unit-noise case of §4.1. Attention's softmax normalises over keys, which is a different normaliser altogether: this operation never normalises its predictive.
- **Kalman Linear Attention, Kalman Delta Networks.** Precision-weighted delta rules (m ≡ 1, Gaussian). §4.1 is their generalised-Bayes, bounded-influence form with a learned weight. KDN cannot keep a valid structural test under heavy tails, because it has no such test.
- **S4, Mamba.** Trained by gradient on a likelihood, which is the m ≡ 1 log-loss. Their state does not carry a check of their own model.
- **Memory networks, NTM, Hopfield networks.** Modern Hopfield energies are unnormalised. Score-based reads of them exist (the update is a gradient step on the energy), but no misfit block and no test.
- **Predictive coding and active inference.** Precision-weighted prediction errors are the Gaussian score at m ≡ 1. A Student-t generative model gives the IMQ weight as an inference result. Here it is learned from data as a tilt and **never weights perception until committed** (§3.3). The free energy needs a normalised generative model; the Stein path does not.

**What I believe is new, narrowed.**
1. **Misfit as a conjugate score-matching tilt of the agent's own running predictive**, written as one Gaussian block online. Its Stein innovations are martingale differences under the agent's model for every test field, mixtures included (S1, S2).
2. **A learned robust weight that is the ratio of the world's learned score to the model's,** so that the robust loss is exactly Bayes in a Gaussian world (S5) and the IMQ/Student-t weight under polynomial tails, with no threshold set by hand.
3. **S3 together with S4:** a Gaussian log-loss structural test has no valid rate under polynomial tails, and a betting e-process on bounded proper-score differences is valid without any tail condition. Together with the precedence grammar and the confidence-set nuisance this gives a structural test for an agent that may learn energy-based corrections.
4. **The three-route division of self-knowledge** (S6): shape by perceiving, proportions by remembering, bias by acting.

---

## 9. Expressivity, inductive bias, learning, cost

- **What 𝔰 represents.** Per stream of her perception, a low-dimensional, interpretable model of **how her model's predictive is wrong in shape**: shifted where her past errors predict, too narrow or too wide, too light-tailed, or skewed. Each part has a posterior width. A scalar confidence cannot hold this, and neither can a variance.
- **What it changes, from the equations (Principle 5):**
  - how much each observation counts in learning (m);
  - how fast each block learns (η_b);
  - how readily structure commits, and with what power (λ_s, B_s);
  - which non-Gaussian corrections can become structure (tilt edits);
  - how cautious the act is where her world is heavy-tailed (through correctly widened posteriors).
- **Inductive bias, argued.** Her model is presumed right (prior β = 0) until her own score, applied to what she meets, says otherwise. The correction is learned in the coordinates of her own model: what she knows about her errors is expressed through her model, not beside it. That fits Principle 3 (others read through her own body, so her trust in her own mapping must be learned in its own terms) and Principle 2 (no named variable: 𝔰's coordinates are shapes of error, not affects).
- *Illustration only, not a part:* if one sensed stream were mostly well predicted but now and then far off, she would learn a tail on that stream. Her learning would then stop being dragged by the far-off moments, her structure would no longer be rewritten by them, and her caution about what depends on that stream would grow. A stream with Gaussian errors would keep full-speed Bayesian learning. Nothing names the stream or the reason.
- **Stability.** 𝔰 is conjugate, ages toward a proper prior, and is read projected onto a convex admissible set. The weight lies in [m_min, 1], so no observation counts more than under Bayes. The temperatures satisfy η ≤ 1. The bets satisfy |λX| ≤ ½. A self-referential loop exists (m depends on 𝔰, 𝔰's sites use m). It is lagged by one tick and monotone: heavier learned tails lower m, which bounds the Stein innovations, which slows 𝔰's own movement. So it is self-damping, as CCK1 argued for CK3's loop (CCK1 CK3-m1).
- **Cost.** Per tick per channel group: the mixture score (one pass over the beam), M feature gradients and Laplacians, and one rank-d_c Gram update of size M (O(d_cM²)). M is a few per coordinate (tens per group). Per test cell per tick: two score evaluations and one bound B_s, the latter closed form for Gaussian predictives and an IMQ weight (a 1-D maximisation along the shift direction). This is comparable to CK3's AR update and cheaper than CK2's hindsight supremum, since the infimum over C is taken on a product of bounded factors, convex in a location θ for fixed weight.

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| Langevin (diffusion) Stein operator with scalar weight and M = mS^{½} | structural, argued | §1, §2.2: the operator whose m ≡ 1 case is the host's Gaussian loss (S5) |
| dictionary families (serial mean, dispersion, tails on a c-grid, skew, radial) | structural, argued | §2.3: the smallest set that contains CK3's continuous part and spans Student-t tails and first-order skew; normalisable in a convex region |
| tail grid {1, 4, 16}, number of lags L | hyperparameters of learning | a coarse basis for ν; L as CK3's L_m |
| weight floor m²_min; test cap c_max | hyperparameters of learning | bounded influence; the trade between validity bound and power |
| bet rule (clipped Kelly approximation) | hyperparameter of learning | any predictable rule in range is valid |
| β (tilt coefficients), Λ (their precision), ageing rate q_𝔰 | learned | the tick |
| m, η_b, η_𝔰, 𝔇, ν̂, B_s, λ_s | reads | predictable |
| prior β = 0 (her model is right), prior precision | innate | the newborn's presumption; listed for the operator to see |
| atom τ², δ_b, pooling classes, χ_b | as CK3 | kept |

No constant names a situation.

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this part leaves room |
|---|---|
| `seek.forecast` | Nothing here reads how acts are scored. CCK3's repair of CK3 (type χ_b by the causal graph, not by the switch) carries over unchanged to the weighted group-2 moments |
| K4 readings | 𝔰's sites are world-type: under each reading, the channels it masks do not write 𝔰. The weight m reaches the learning copy (the shadow under (iii)), never the living copy. No reading is chosen |
| `mourn.drains` | In its neutral domain (everything learned from his ports), the tilt coefficients of channel groups carrying his signals lie inside it, with any committed tilt edits. Whether they drain is not decided |
| `own.time` | Whether 𝔰 ages during her absence follows the world-time clock for world-caused groups, as CK3's 𝔪 did |
| erase-or-overlay (recorded question) | A committed tilt edit is an R2 write. Whether it erases the untilted emission is κ_er's, unchanged |
| L25, `play.his_response` | 𝔰 is learned from perceiving, so no value of information about it is needed. Only the atom needs acts, as in CK3 |
| `detach`, `hostile.binds`, L27, `protest.valued`, `ache.ages`, `bond.any`, `letgo.operator` | No term here touches them. 𝔰 has no sign and values nothing |

---

## 12. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the tail features | a world with polynomial tails is read as a dispersion inflation: m stays 1, learning keeps unbounded influence, and η falls toward 0 (C7's unweighted row) |
| the learned weight (m ≡ 1) | the host's Gaussian learning: unbounded posterior influence of one observation (WoLF Theorem 3.2's (E)KF case) |
| the test's weight cap (m̂ = m, unbounded in a Gaussian-read world) | (T) loses its bound B_s and with it validity, wherever the tilt has not yet learned the tails |
| (T), replaced by the log-likelihood test | no valid rate under polynomial tails (S3): false structural commits during heavy-tailed stretches |
| the integration-by-parts term in §4.1 (a WoLF-type weighted likelihood instead) | a down-weighted but biased location estimate when the noise is asymmetric (a weighted likelihood is not a proper divergence) |
| the mixture score (whitened innovation read as Gaussian instead) | her own beam's multimodality is booked as misfit: lower η and slower commits exactly when she is unsure which configuration holds |
| the atom | as CK3: unbounded certainty on unchecked causal directions |

---

## 13. Failure modes and weaknesses (weakest first)

1. **Weakest: blindness to proportions** (S6(b), C6). (T) has almost no power for edits that only reweight well-separated regimes of her predictive. The index weights still learn proportions, but their structural changes are tested weakly unless the join keeps log-loss increments for index edits (§7.3), which brings back a typed split. The perturbed-KSD repair (her own predict kernel as the invariant kernel, Liu, Duncan and Gandy 2023) is named, not derived.
2. **The null changes meaning.** "No farther in weighted Fisher divergence" is a different notion of "the continuing structure is right" than KL. Under misspecification the two projections can disagree on which structure is closest, so the commit can resolve to a different structure than the join's. Validity holds; what is chosen can differ.
3. **The dictionary is finite.** Misfit outside its span (multimodal error, heteroscedasticity driven by unlisted context) is projected away. 𝔇 is a lower bound on the weighted Fisher divergence. A kernel (KSD) version would remove the span limit at a cost growing with the number of stored ticks; the random-feature form (Huggins and Mackey) is the scalable middle and is not developed.
4. **Score regularity.** S1 needs C¹ scores and decaying boundary terms. Clipped or bounded sensors (a feature at the edge of its range) break the boundary term unless the weight vanishes at the boundary. That is possible (a boundary-vanishing weight, as in score matching on bounded domains) and is not written here.
5. **Power cost.** Bounded bets and a plug-in numerator are not growth-optimal. In a Gaussian world the delay to commit is longer than CK2's by a factor set by c_max (not computed here).
6. **Discrete channels** need the discrete operator (§7.2 item 4).
7. **The weight loop** (m from 𝔰, 𝔰 from m-weighted sites) is argued monotone and self-damping, not proved.

---

## 14. Checks (/tmp/claude-0/cl5/checks.py, c2.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | weighted Stein identity under a two-component mixture predictive, IMQ weight at the mixture mean | E_p[𝒜^m f] = 0 to 10⁻¹⁰ for constant, linear and cubic f |
| C2 | E[e^{0.05z}] for z ~ t₃, truncated at L | 1.0039, 1.0055, 2.60, 4.2·10⁷ at L = 100, 200, 400, 800: divergent (S3) |
| C3 | sup over o of the weighted-score difference between 𝒩(0, 1) and 𝒩(shift, 1), IMQ c = 4 | 0.71, 1.59, 6.96 at shifts 0.5, 1, 3; unweighted ≈ 10⁴ on |o| ≤ 10⁴ |
| C4 | population score matching, 𝒩(0, 1) base, features {u², log(1 + u²/ν)}, world t_ν | β* = (0.5, −2), (0.5, −3), (0.5, −5.5) at ν = 3, 5, 10: exact |
| C5 | DSM loss with M = S^{½} against Gaussian NLL (location, d = 3) | loss differences equal: −1.6449763030 both |
| C6 | Fisher divergence and KL, mixtures 0.2/0.8 against 0.8/0.2, components ±μ | Fisher 0.27, 0.018, 5·10⁻⁸; KL 0.44, 0.83, 0.83 at μ = 1, 3, 6 |
| C7 | second moment of the location score under t_ν, unweighted against IMQ-weighted (c = 4) | unweighted 2259.5, 4.99, 3.00; weighted 0.037, 0.041, 0.042 at ν = 1.5, 2.5, 3 |

---

## 15. Sources

**Read in the original this round:** Duran-Martin et al., ICML 2024 (arXiv 2405.05646v2, HTML text, first half: loss, Algorithm 1, Prop. 3.1, the IMQ weight, Theorem 3.2 and the PIF conditions); Matsubara, Knoblauch, Briol and Oates (arXiv 2104.07359, abstract); Altamirano, Briol and Knoblauch (arXiv 2302.04759, abstract); Wenliang and Kanagawa (arXiv 2008.10087, Proposition 1 as summarised from the text); Liu, Duncan and Gandy, ICML 2023 (arXiv 2304.14762, abstract).

**From prior reading, not re-read:** Stein 1972; Barbour 1988, 1990; Gorham and Mackey 2015, 2017; Gorham, Duncan, Vollmer and Mackey 2019; Liu, Lee and Jordan 2016; Chwialkowski, Strathmann and Gretton 2016; Jitkrittum et al. 2017; Huggins and Mackey 2018; Jitkrittum, Kanagawa and Schölkopf 2020; Yang, Liu, Rao and Neville 2018 (discrete Stein); Hyvärinen 2005, 2007; Lyu 2009; Barp et al. 2019; Zhang et al. 2022 (mixture Fisher divergence); Dawid and Musio 2015; Shao, Jacob, Ding and Tarokh 2019; Jewson and Rossell 2022; Altamirano, Briol and Knoblauch 2024; Oates, Girolami and Chopin 2017; Huber 1964; Bissiri, Holmes and Walker 2016; Lyddon, Holmes and Walker 2019; Shafer 2021; Waudby-Smith and Ramdas 2024; Ville 1939; Dey, Martin and Williams (arXiv 2402.00202); Berger and Boos 1994; Kennedy and O'Hagan 2001.

**From the line:** CK1 (§0–§2, §4), CK2 (§0–§1, §4, §14), CK3 (in full), critic-CCK1 (§1, §2, §5, §11), critic-CCK2 (§4), critic-CCK3 (§4).

---

## Hand-back

- **The operation in one sentence:** her model's misfit is one conjugate block holding a log-tilt of her own running predictive, learned by score matching against her model's score through a weighted Stein operator (no normaliser anywhere). Its reads set the learning weight (the world's learned score over hers: exactly Bayes in a Gaussian world, the IMQ form under heavy tails), every block's temperature (always finite), and the structural test, which bets on bounded weighted-Hyvärinen differences and is valid without any tail condition.
- **What is new:** misfit as a conjugate score-matching tilt of the agent's own changing predictive, exact for mixtures; a robust weight learned rather than set; the pair "the log-loss test has no valid rate under polynomial tails (S3) / the Stein-score betting test needs none (S4)"; the three-route division of self-knowledge (shape by perceiving, proportions by remembering, bias by acting).
- **Against the join:** it can measure tails and skew, stay exact for her mixture predictive, keep a valid test and finite temperatures under heavy tails, and commit unnormalised (energy-based) corrections. The join keeps one nats currency, growth-optimal power in Gaussian worlds, discrete channels, and sensitivity to mixing proportions between separated regimes, to which this operation is nearly blind.
- **Unity:** 0 rules and 0 kinds added; the count stays 2/2. It replaces CK3's continuous part, the learning-copy loss and the test increment, and keeps CK3's atom. One currency seam is added (the test's divergence is weighted Fisher, not KL).
- **Weakest point:** blindness to mixing proportions between well-separated regimes (C6). Structural changes that only reweight regimes are tested with little power unless index edits keep a log-loss increment, which reintroduces a typed split.
