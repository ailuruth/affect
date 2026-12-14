# CI1: The dual-affine step. Her whole state is one point in a product of exponential families, and one tick is one natural-gradient step of one proximal free energy: a move that is affine in expectation coordinates (predict) followed by a move that is affine in natural coordinates (condition, write and act alike), with every approximation an m-projection and credit, value and forgetting counted in the one currency the geometry has, nats of KL

Designer CI1, round CI (widening; full pace), 2026-12-14. Slot (00-brief.md, CI1 row): *one write rule for every part. Every learned block of the host written as one natural-parameter step of one rule, with the certainty ledger as its temperature; one Fisher–Rao metric in which credit, value and forgetting are measured, so credit equals value by construction (CCH1's failure in CH2); the Boyen–Koller projection as an m-projection.* Field: information geometry and natural-gradient Bayesian learning.

**Binding sources read.** Round CI's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 (headings and K4/K4b); problem-internal-state-v2.md (structure); the summary and Report 84 in report.md; CH1 §0–§4 (the host) in full, CH2 §0–§1 in full; critic-CCH1.md §1–§3, §5, §10, §12; critic-CCH2.md §8–§11; critic-CCH3.md §8 and §12.

**Primary sources of the field, read for this design** (record, abstract or full text; §15 says which): Amari 1998 (natural gradient); Amari and Nagaoka 2000 (dual connections, e/m-projections, the Pythagorean theorem); Khan and Rue 2023 (the Bayesian learning rule, BLR); Ollivier 2018 (online natural gradient is an extended Kalman filter on the parameter; for state-space models, the joint filter is natural gradient on top of real-time recurrent learning) and Ollivier 2019 (the EKF is natural gradient in trajectory space); Jones, Chang and Murphy 2024 (BONG: one natural-gradient step from the prior predictive, exact for conjugate models); Brigo, Hanzon and Le Gland 1999 (projection filters on exponential manifolds; equal to assumed-density filtering there); Boyen and Koller 1998; Clark, Ocone and Coumarbatch 1999 (relative entropy of a wrongly started filter is a supermartingale); Kulhavý and Zarrop 1993 and Kulhavý and Kraus 1996 (linear versus exponential forgetting); Nickl, Xu, Tailor, Möllenhoff and Khan 2023 (memory-perturbation equation).

**No validation was run.** No simulation of her, no scripted partner, gate or benchmark. Five checks of single identities (C1–C5, §14) are in /tmp/claude-0/ci1/checks.py.

**Independence.** I read no other round-CI design.

---

## 0. The operation in one paragraph

Every quantity the host holds, fast or slow (which cause is engaged, the stalks, the other's read of her, the laws, the rows, the relations, the habit, the next act), is a coordinate of **one state q**, a point of a product 𝒬 = ∏_c 𝓔_c of exponential families ("clusters" c), each with sufficient statistic T_c, natural parameter λ_c and expectation parameter μ_c = ∇A_c(λ_c). The two coordinate systems are dual (Amari): straight lines in λ are e-geodesics, straight lines in μ are m-geodesics, and KL is the canonical divergence of that pair, locally half the squared Fisher–Rao length. **One tick is the solution of one proximal problem**,

  q_{t+1} = argmin_{q ∈ 𝒬} { E_q[ℓ_t] + KL(q ‖ q⁻_{t+1}) },  q⁻_{t+1} = Π_m(𝒦_t ♯ q_t),   (T)

computed by **one Bayesian-learning-rule step at unit step size from the predicted point**. It splits into two half-steps of opposite flatness:
- **predict** (the proximal centre): push q_t through the generative kernel 𝒦_t (the learned laws for fast clusters; "stay, or teleport to the innate reference at rate ε_c" for slow clusters; the habit for the act cluster), then m-project back onto 𝒬. This move is **affine in μ**;
- **condition** (the proximal step): λ_c ← λ⁻_c − η_c ∇_{μ_c} E_{q⁻}[ℓ_t]. This move is **affine in λ**. With ℓ_t the tempered negative log of the predictive she actually runs, it is Bayes on the fast clusters, learning on the slow clusters, and replay on a stored stretch; with ℓ_t the need cost minus the value of information, on the act cluster, it is the act.

Every approximation anywhere (Boyen–Koller's product of marginals, the guarded merge, the beam, the cross-block deflation of certainty) is an **m-projection** with a Pythagorean error in nats, never an e-projection. The certainty ledger is not a second book: it is the precision coordinates of λ, and its temperature η_c is the only per-cluster scalar the rule carries, learned from her own residuals. **Credit** is the KL of the condition step actually taken, **value** is its expectation under her predictive with the step map frozen at decision time, and **forgetting** is the KL the predict step removes relative to the innate reference. All three are KL of the same geometry, so value equals expected credit as an identity, the information a cluster can hold is bounded by its inflow over its floor, and joint forgetting across clusters adds instead of multiplying.

**The one-line form.**

  μ⁻ = Π_m(𝒦_t^{*} μ_t),  λ_{t+1} = λ(μ⁻) + η_t ⊙ g_t(μ⁻),  g_t = −∇_μ E_q[ℓ_t],  u_t ∼ q^{act}_{t+1}.   (O)

𝒦^{*} is the kernel's adjoint on moments, which is linear; λ(·) and μ(·) are the Legendre maps; ⊙ is a per-cluster scalar. That is the whole operation. Everything else in this file is what it is when 𝒦 and ℓ are the host's.

---

## 1. What the field gives, in the original

1. **Dually flat structure** (Amari and Nagaoka 2000, ch. 3). An exponential family has two affine coordinate systems, λ and μ = ∇A(λ). KL(q_λ ‖ q_λ′) = A(λ′) − A(λ) − ⟨λ′ − λ, μ⟩ is the Bregman divergence of A. **m-projection** of p onto an e-flat submanifold M (argmin_{q∈M} KL(p‖q)) is unique and satisfies the Pythagorean identity KL(p‖r) = KL(p‖q*) + KL(q*‖r) for every r ∈ M. For an exponential family, the m-projection is moment matching.
2. **Natural gradient** (Amari 1998): steepest descent in the Fisher metric, F(λ)⁻¹∇_λ. For an exponential family F(λ) = ∂μ/∂λ, so the natural gradient in λ is the ordinary gradient in μ (Raskutti and Mukherjee 2015 give the mirror-descent reading).
3. **The Bayesian learning rule** (Khan and Rue 2023). Minimise E_q[ℓ̄] − H(q) over an exponential family by λ ← (1 − ρ)λ − ρ∇_μE_q[ℓ̄]. With conjugate losses and ρ = 1 one step is the exact posterior. With a Gaussian q and non-conjugate losses it is an online Newton method whose precision accumulates E_q[∇²ℓ]. Kalman filtering, ridge regression, Newton, RMSprop and dropout are instances.
4. **BONG** (Jones, Chang and Murphy 2024): for online learning, drop the KL to the prior and take one natural-gradient step at unit rate from the prior predictive. This is exact for conjugate models, and a linearised variant recovers the EKF and Lambert, Bonnabel and Bach's R-VGA. (T) solved by one step from q⁻ is this, at every tick.
5. **Ollivier 2018, 2019**: the EKF on a static parameter is online natural gradient with the Fisher matrix accumulated as ψS⁻¹ψᵀ. For a state-space model, the joint Kalman filter on state and parameter is natural gradient built on real-time recurrent learning (the sensitivity recursion), and the EKF on the state is natural gradient in trajectory space.
6. **Projection filters** (Brigo, Hanzon and Le Gland 1999): project the filtering equation in the Fisher metric onto an exponential manifold. On exponential families this is assumed-density filtering. The predict half-step of (O) is the discrete-time form.
7. **Two forgettings** (Kulhavý and Zarrop 1993; Kulhavý and Kraus 1996): *linear* forgetting (mix the posterior with a reference) and *exponential* forgetting (geometric mixture) are dual. In this geometry they are the m-geodesic and the e-geodesic to the reference.

**What the field does not have**, and this design adds:
- one operation over a typed state that holds a mind's fast and slow quantities and its act together;
- certainty, credit, value and forgetting as one accounting in KL, with the identity value = expected credit carried through tempering, windows and projections;
- the line's specific objects (two-port laws, the copied reader, "off" forms) placed as kernels and losses of that one step.

---

## 2. Objects

### 2.1 Clusters

Each cluster c is an exponential family on a stated support. Nothing in the table names a situation: rows are kinds of quantity, inherited from CH1's box.

| Cluster | Family (T_c) | Natural λ_c | Expectation μ_c | Speed |
|---|---|---|---|---|
| **Configurations and stalks** of one Boyen–Koller cluster (a head's items with their stalks, or a joint group of heads) | conditional-Gaussian (CG) family over (J, x) on a beam's support: T = (1[J], 1[J]x, 1[J]xxᵀ) (Lauritzen) | log-weights, Λ_Jm_J, −½Λ_J | P(J), P(J)E[x|J], P(J)E[xxᵀ|J] | fast |
| **Her read of how he reads her** (CH1 level 2) | Gaussian over η ∈ R^{n_N}; η is itself the natural parameter of a categorical over her items | Λη̂, −½Λ | η̂, E[ηηᵀ] | fast |
| **Laws** (two-port MNIW per item; dormant drift) | matrix-normal inverse-Wishart, support restricted to the contraction set (M) | MNIW natural parameters | its moments | slow |
| **Rows** (totals, shares, loadings, port modulations) | Gamma, Dirichlet, Beta, Gaussian | conjugate | conjugate | slow |
| **Relations and cross-edges** (CG5's Λ_e, Ω_e, ρ_c, ω_c) | Wishart on Λ_e; Gaussian on skew and lead–lag coordinates | conjugate | conjugate | slow |
| **Copied-wire deviations and pooling** (Δ_b, τ_b) | Gaussian Δ_b, Gamma τ_b | conjugate | conjugate | slow |
| **Command and node columns** | Gaussian | Λm, −½Λ | m, E[θθᵀ] | slow |
| **Habit** (regression of her own draws on decision-time features) | MNIW | conjugate | conjugate | slow |
| **Act** u_t | the one-parameter tilt family {π_hab(u)e^{β·s_t(u)}}, s_t = V_t − 𝒥_t | β | E[s_t(u)] | per tick |

**Why one product of exponential families, and why CG for the fast part** (structural choice, argued). Every state kind the line now has is already an exponential family or a natural parameter of one. CH1's simplex messages are categorical. Its per-tuple Gaussians on a beam are one CG distribution. Level 2's log-odds η are the natural coordinates of a categorical, so a belief about η is a Gaussian on natural coordinates. CH2's ledgers are precision coordinates. The rows and laws are conjugate families. CCH3 counted five kinds of state; in this geometry they are one kind. CH4's Lorentz-cone blocks are the exception: they are cones of predictive moments, so they are expectation coordinates of a Gaussian family with a support constraint, and they enter as μ-coordinates of the clusters run on subordinated clocks (§5, row "scale blocks").

**The support constraint (M)** is part of the law family: an exponential family restricted to a set is still an exponential family (same T, restricted base measure). The m-projection onto it is moment matching under truncation. CH1's singular-value clip is its cheap surrogate, kept and named as an approximation (§13, F4).

### 2.2 The kernel 𝒦_t

One Markov kernel on the whole state, block-structured. It is the generative model, not a second rule.
- **Fast clusters:** CH1's model. Floored chains (rate ε_h to the base law β^h), two-port laws (L) on the stalks with her command and his lagged signals as forward ports (R1′), sheaf relations, cross-edges, level 2's log-odds dynamics. All of it is evaluated under the slow clusters' current q (a Bayesian predictive, so parameter uncertainty enters the predicted spread).
- **Slow clusters:** θ′ = θ with probability 1 − ε_c, θ′ ∼ p⁰_c (the innate reference) with probability ε_c. CH1's teleport floor is the same kernel on the discrete chains. ε_c is itself carried as a Beta cluster with an innate lower bound ε⁰_c (§11).
- **Act cluster:** u′ ∼ π_hab(· | decision-time features), the habit.
- **Clock and port symmetries** (CCH3's reduction) live here and only here. A port swap is a permutation of which channels feed which port. A subordinated clock replaces 𝒦 by E_τ[𝒦^τ], a mixture of kernels, whose action on moments is still linear.

### 2.3 The loss ℓ_t

  ℓ_t(z) = − Σ_{c ∉ act} η_{c,t}·log p̂(o_{t+1} | z_c, q_{−c}; D_t, u_t) ⊗ 𝔪_c + [c = act]·(𝒥^σ_t(u) − V_t(u)).   (ℓ)

- p̂ is the **predictive she actually runs**: CH2's (P), the beam mixture with its floor and residual. For a fast cluster, the dependence on z_c is through the emission, and the step is ordinary Bayes. For a slow cluster it is through the whole run filter: a collapsed loss whose gradient is carried by tangents (§3.3).
- η_c ∈ (0, 1] is the cluster's temperature (§3.4).
- 𝔪_c is a channel mask: which observed coordinates may write cluster c. This is where the readings of K4 sit (§12).
- 𝒥^σ_t is CF6's expected need cost of her body under do(u) through the whole model, in the "off" form σ (§3.6); V_t is the value of information (§4.3).

---

## 3. The operation: one tick

### 3.1 Predict: affine in μ, then m-project

  μ⁻ = Π_m(𝒦_t^{*}μ_t).   (P)

- **Fast clusters.** Under a linear-Gaussian law per configuration, the moments (P(J), P(J)E x, P(J)E xxᵀ) map affinely: E x′ = K_JE x + a_J, E x′x′ᵀ = K_J E xxᵀK_Jᵀ + (cross terms) + W. The chain's kernel acts linearly on P(J). Configurations reaching one successor are summed in μ. That sum is the exact predicted mixture over the successor tuple; **the m-projection onto the CG family with one Gaussian per successor is the moment-matched merge**. CH1's guard becomes: merge iff the m-projection's Pythagorean defect KL(p̃ ‖ Π_m p̃) ≤ δ̄ nats (Runnalls 2007 bounds exactly this quantity), else keep the components separately within the beam.
- **Across heads:** the carried state is the product of per-cluster marginals, i.e. the m-projection of the swept joint onto the e-flat product family. **This is Boyen–Koller.** Pythagoras (C3) gives, for every product-form r, KL(p‖r) = KL(p‖Π_m p) + KL(Π_m p‖r). So the projection never moves the filter away from any product-form reference, and its error is the multi-information I_t = KL(p ‖ ∏_c p_c) in nats, which is CH1's I_t, now an exact Pythagorean term (Prop. 5).
- **Slow clusters:** the teleport kernel gives μ⁻_c = (1 − ε_c)μ_c + ε_cμ⁰_c exactly in μ-coordinates (a mixture's moments are the mixture of moments; then the m-projection is the identity on μ). That is **linear forgetting**, the m-geodesic toward the innate reference. The parameter uncertainty that forgetting adds is the covariance this mixture carries, so CH5's second covariance Σ^V is not a second object: it is this cluster's predicted covariance once ε_c is learned (CCH1 §10).

### 3.2 Condition: affine in λ, one step at unit rate

  λ_{c,t+1} = λ_c(μ⁻) − ∇_{μ_c}E_{q⁻}[ℓ_t],   (C)

with η_c already inside ℓ_t. Read per cluster:
- **Conjugate clusters with the regressor seen** (contents, rows given responsibilities, habit on decision-time features, relations given the smoothed stalks where those are sharp): −∇_μE_q[ℓ] is the expected natural statistic times η_c, so (C) is the tempered conjugate update, exact (Khan and Rue; BONG). Kalman's update on the CG cluster is this with η = 1. The responsibilities on a categorical cluster are softmax(log q⁻(J) + log p(o|J)), which is attention's map with a prior bias (§8).
- **Gaussian clusters under the run loss** (laws on latent stalks, command and node columns, η, relation coordinates): the linearised BLR step (BONG-LIN; Ollivier 2018): precision Λ ← Λ⁻ + η Σ ψ S̄⁻¹ψᵀ, mean m ← m⁻ + Λ⁻¹ η Σ ψ S̄⁻¹ e, with ψ = ∂ŷ̄/∂θ the run filter's tangent (gain derivative included: Ljung 1979's correction, CH2's full tangent) and e the run innovation.
- **Non-Gaussian slow clusters under the run loss** (rows and loadings when assignments are poorly seen; MNIW laws): the same (C) in their own μ-coordinates, with the gradient carried by the same tangents. The precision part is accumulated in an unconstrained buffer over the window and **projected once at window close**, onto the family from below (CH2's Π_b; CCH1 Z4's "sum first, then project"). Per-tick Kronecker projection gives zero (CCH1's pe_alpha check). Window projection does not, because a sum of rank-d_o terms becomes full rank.

### 3.3 Write is (C) on slow clusters; credit over time is the tangent

There is no separate write rule. A slow cluster is conditioned by the same (C) on the same observation. Its loss is the run predictive as a function of that cluster, and credit over time flows through ψ, the forward-mode sensitivity of the filter state to θ_c, restarted at each stored tag (CH2 §1.3). Ollivier's 2018 theorem is that this joint Kalman filter on state and parameter is natural gradient on RTRL. The cost is CH2's: one d_ℓ × n_x sensitivity per engaged item.

### 3.4 The temperature is the ledger

The precision coordinates of λ_c *are* the certainty ledger. What CH2 kept in a second book (certified information beside the free energy's means) is here the only book: means and certainty move in the same step, and certainty is whatever precision that step accumulated. Two places carry a temperature in the strict sense:
- **η_c, the world check** (CH2's ρ_b; generalised-Bayes tempering, Bissiri, Holmes and Walker 2016; SafeBayes, Grünwald 2012; Godambe-calibrated posteriors, Syring and Martin 2019). It is set per window from her own residuals: η_c = min{1, 1/λ_max(Ĥ_c^{−1/2}V̂_cĤ_c^{−1/2})}, with Ĥ_c the window's summed curvature and V̂_c the empirical variance of the window's scores. It is learned, not chosen, and it is ≤ 1 by construction.
- **The implicit temperature against the complete-data write.** Where CH1 wrote complete-data statistics C_c, (C) under the run loss accumulates the run model's information I_c ⪯ C_c instead. Relative to the complete-data step, (C) is a matrix temperature C_c^{−1/2}I_cC_c^{−1/2}: CH2's (Cert) ratio, now arising from the loss and not applied as a correction. This is the sense in which "the ledger is the BLR's temperature" (CCH3 §8.1 item 2).

### 3.5 Replay is (C) on a stored stretch

A stored stretch e carries its contribution g_e to λ, at its tag. Replay recomputes it under the current parameters and applies λ ← λ − d_e g_e^{old} + d_e g_e^{new}: an affine move in λ (memoized VB, Hughes and Sudderth 2013; Nickl et al. 2023's memory-perturbation equation is the same subtraction, used to measure sensitivity). d_e is the stretch's accumulated forgetting factor. Under exponential forgetting d_e is exactly ∏(1 − ε); under the linear forgetting chosen in §3.1 it is exact to first order in ε (§13, F5). Decision-time features are stored with each draw, and the habit's statistics are excluded from replacement (CH5 Prop. R): those features are D_t-measurable, so the habit cluster has no missing information to recover.

### 3.6 Act is (C) on the act cluster

With ℓ on the act cluster equal to 𝒥^σ_t − V_t and the habit as proximal centre, (T) is

  q^{act}_{t+1} = argmin_p { E_p[𝒥^σ_t − V_t] + KL(p ‖ π_hab) } ∝ π_hab(u)·exp(V_t(u) − 𝒥^σ_t(u)),   (A)

the Gibbs tilt, reached in one step at unit rate. This is CH5's KL-regularised act (Todorov; Kappen; Piray and Daw), now obtained as an instance of the one step, not as a separate solver. Draws are exact by rejection from the habit, as in CH1.

**"Off" forms are surgeries on 𝒦, not new rules.** 𝒥^σ is the same expectation, taken under a kernel in which some wires are replaced:
- **TE:** 𝒦 as is;
- **sep:** her command's own edges into his node fed her habit draw;
- **cH:** his part of the tower run from the habit world with common innovations.

CH1's and CH6's null properties carry over unchanged: they are properties of the kernel surgery, not of the step. The **K4 shadow** is the same tick with masks 𝔪 changed (§12). The operation does not choose among these.

---

## 4. Derivations

### Prop. 1 (one step, exact where the line was exact)

(T) solved by one step of (C) from q⁻ gives, with no further rule:
- **(a)** the Kalman filter on every CG cluster (η = 1, seen emission). Ollivier 2019 reads the predict–update pair as natural gradient in trajectory space;
- **(b)** conjugate count updates on rows, contents, relations given their statistics, and the habit;
- **(c)** recursive least squares with forgetting on any fast-weight cluster (§8);
- **(d)** the EKF on parameters with RTRL tangents on any cluster under the run loss (Ollivier 2018);
- **(e)** the Gibbs act (A).

*Derivation.* For conjugate ℓ, E_q[ℓ] is linear in μ with gradient −(natural statistic), so (C) adds that statistic to λ⁻: Bayes in natural parameters, exact at ρ = 1 (Khan and Rue §3; BONG Prop. 1). (d): linearise ℓ in θ around m⁻. E_q[∇²ℓ] under the Gauss–Newton approximation is ψS̄⁻¹ψᵀ, and the Gaussian BLR gives the stated mean and precision. (e): the Gibbs variational principle. ∎

### Prop. 2 (the ledger is the precision coordinates; CH2's certificate and CH2's deflation are both forced)

**(a) The awake increment is CH2's certificate.** The precision increment of (C) under the run loss is η Σ_window ψS̄⁻¹ψᵀ. That is CH2's (PE) Ψ̄S̄⁻¹Ψ̄ᵀ times η ≤ 1. CH2's Prop. 1 (Cauchy–Schwarz; re-derived by CCH1) shows it is at most the conditional Fisher information of the run predictive, so the ledger never exceeds the world's information, for any predictive law.

**(b) The cross-block deflation is the m-projection.** Suppose the slow clusters' joint Gaussian approximation (from the shared tangents) has precision Λ over blocks (b, b′). Carrying it as a product of clusters requires a factorisation:
- the **e-projection** (mean field, argmin KL(q‖p)) gives cluster precision Λ_bb, the conditional precision, which is over-confident;
- the **m-projection** (argmin KL(p‖q)) gives the marginal, whose precision is the Schur complement Λ_bb − Λ_bb′Λ_b′b′⁻¹Λ_b′b ⪯ Λ_bb (C2).

CH2's cross-block deflation (1 − δ_𝒞) is this Schur complement. The design's one factorisation rule, **m-project, never e-project**, therefore produces CH2's deflation and Boyen–Koller's product of marginals as the same operation, one on parameters and one on states.

**(c) No second book.** Means and certainty are the two halves of λ for one family. They cannot disagree, which answers CCH3's CH2 objection ("means and certainty in two books; K4 readings act on certainty only"): a mask 𝔪_c removes a channel from the loss, so it removes both the mean's movement and the precision's growth. ∎

### Prop. 3 (credit equals value, by construction; CCH1's Z6 made structural)

**Definitions.** For a tick taken with step map 𝒮 (every temperature, mask, window state and projection it uses):
- **Credit:** credit_t := Σ_{c slow} KL(q_{c,t+1} ‖ q⁻_{c,t+1}). This is the KL of the condition step on the learned clusters, in nats: Itti and Baldi's Bayesian surprise, of the step actually taken.
- **Value of an act u at t:** V_t(u) := E_{o ∼ p̂(·|D_t, do(u))}[credit_{t+1}(o; 𝒮_t)], with 𝒮 frozen at decision time (CCH1 Z6; CH5's decision-time rule). For a held act, sum over the hold.

**(a) Identity.** E[credit_{t+1} | D_t, do(u)] = V_t(u) under her predictive, by the tower property. Every map that credit passes through (η, 𝔪, the window projection, the Schur deflation) is inside 𝒮, so value passes through it too. CCH1's four gaps in CH2 (deflation, world check, Kronecker projection, plug-in inside a convex map) cannot arise: value is the expectation of the same function, not a plug-in of its argument.

**(b) Closed form for a Gaussian cluster** (scalar shown; the matrix case replaces ratios by traces and log-determinants). Prior variance P, tempered precision 1/P′ = 1/P + η/R, gain k = ηP′/R, predictive variance S = P + R:

  V = ½[P′/P + k²S/P − 1 + log(P/P′)].

At η = 1 this is ½log(1 + P/R), the mutual information (Lindley's information), because the realised mean shift's variance equals P − P′. For η < 1 it is smaller (C1: 0.284 and 0.087 at η = 0.5 and 0.2, against 0.549). She values exactly what a tempered step will teach her, no more.

**(c) What this is not.** It is equality in expectation under her model. Under the world it holds to the extent that her predictive is right, and η's world check is the part that guards it.

**(d) Satiation of curiosity.** For exact steps, V → 0 as the precision grows. With forgetting at ε_c, the cluster's predicted precision stays finite, so V has a stationary floor: CH2's Prop. 9 and CH5's Theorem H(d) ratchet, here as the stationary point of (P)–(C) on one cluster. With ε_c learned (§11), the floor is her learned drift, the repair CCH3 §8.2 asks for.

**(e) The exchange rate is 1, and nothing is chosen.** In (A), KL(p‖π_hab) is in nats and V is in nats, so they trade one for one. The need cost 𝒥 must be in nats too: it is −log of the innate preferred density of her body around its set points (CF6's quadratic, whose matrix is that density's precision). This is the expected-free-energy decomposition of active inference (Friston et al. 2015), with the habit as the policy prior. What differs from active inference is (a): their epistemic term is the expected KL of an exact (or mean-field) step, while here it is the expected KL of the tempered, masked, windowed, m-projected step the agent will actually take. Whether a unit weight between need and information is wise in early life is a known criticism of expected free energy (Millidge, Tschantz and Buckley 2021). It is recorded at the open exponent ϑ_V's place (§12), not decided. ∎

### Prop. 4 (the nats ledger: what a cluster holds, what it can hold, and what forgetting removes)

Let H_c,t := KL(q_{c,t} ‖ p⁰_c): the information cluster c holds relative to its innate reference, in nats.

**(a) Three-point identity** (Bregman; C5). For q⁻ and q_{t+1} in the family,

  H_{c,t+1} = H⁻_c + credit_{c,t} + ⟨λ⁻_c − λ⁰_c, μ_{c,t+1} − μ⁻_c⟩.

The last term, *alignment*, is positive when the new step moves her expectations further along the direction she already holds, and negative when it moves them back toward the innate reference.

**(b) Forgetting contracts held information at least at the floor rate.** With linear forgetting μ⁻ = (1 − ε)μ + εμ⁰:

  H⁻_c ≤ (1 − ε_c)H_c,t.

Proof: the mixture (1 − ε)q + εp⁰ has KL to p⁰ at most (1 − ε)KL(q‖p⁰) by convexity of KL in its first argument, and its m-projection onto a family that contains p⁰ cannot increase KL to p⁰, by Pythagoras. C4 checks the Gaussian case: worst ratio 0.99999.

So forgetting per tick is f_{c,t} := H_c,t − H⁻_c ≥ ε_cH_c,t, measured in the same nats as credit.

**(c) Capacity.** Iterating (a) and (b): H_c,t ≤ (1 − ε_c)^tH_c,0 + Σ_s(1 − ε_c)^{t−s}(credit_{c,s} + alignment_{c,s}). So the stationary held information is ≤ sup(credit + alignment)/ε_c. **A cluster can hold at most its inflow rate divided by its floor, in nats.** This states, in one quantity, what CCH3 §8.2 asked to place narrowly: "how fast learned content stops counting" is ε_c, and its effect is a capacity in nats.

**(d) Joint.** For a product of clusters, KL is additive, so H_total = Σ_cH_c and capacity is the sum. Nothing multiplies. ∎

### Prop. 5 (forgetting of the start, joint and online: an identity, not a hindsight bound)

Consider two copies of her filter, p (started right under her model) and p′ (started wrong), fed the same data, and expectations under p's predictive (Boyen and Koller's measure). For one condition step on observation o, the chain rule of KL gives

  E_o[KL(p(·|o) ‖ p′(·|o))] = KL(p ‖ p′) − KL(p_o ‖ p′_o),   (E)

so **each observation removes exactly the KL between the two copies' predictives of it**. This is evidence-paced forgetting as an identity, and it is computable online from the two predictives. Clark, Ocone and Coumarbatch 1999 prove the continuous-time statement (the relative entropy is a supermartingale). CH3's (E1) is its Birkhoff-metric shadow, and CCH1's Z1 saturation is (E)'s right-hand term becoming small once the predictives agree.

**Predict** contracts by the KL contraction coefficient of the kernel: KL(𝒦p ‖ 𝒦p′) ≤ η_KL(𝒦)·KL(p‖p′). With floor ε, η_KL ≤ 1 − ε (it is bounded by Dobrushin's coefficient).

**Joint across clusters.** For a product kernel ⊗_c𝒦_c, the contraction coefficient tensorises to max_c η_KL(𝒦_c) (Polyanskiy and Wu 2017; cited, not re-derived). So the joint rate is the slowest cluster's rate, not a product of gaps (CCH1 Z2's "product of per-head gaps" cannot arise in KL). The m-projection to the product family adds, by Pythagoras, exactly the multi-information I_t per tick, so

  E KL_{t+1} ≤ (max_c η_KL(𝒦_c))·(KL_t − E KL(p_o ‖ p′_o) + I_t + δ^{B}_t + δ^{P}_t),   (BK′)

with beam and pruning discards δ^B, δ^P in nats. This is Boyen and Koller's bound with an exact evidence term and an exact projection term, and it answers the unsolved "joint forgetting bound that is not vacuous" in KL. Where explaining away couples clusters within a tick, the product-kernel step does not apply directly. Then the joint KL's chain rule over clusters, Σ_c E[KL(p_{c|<c} ‖ p′_{c|<c})], replaces the sum, and the coupling enters as the conditional terms. This is stated, not proved for the tower (§13, F3). ∎

### Prop. 6 (the act and "off" are one step on one cluster)

(A) is (T) on the act cluster (Prop. 1(e)). For every σ, 𝒥^σ is an expectation of the need cost under a probability measure (the surgered kernel), so CF6's properties hold for each form: satiable, bounded, risk-neutral, equal to the habit at birth (𝒥 constant ⇒ p* = π_hab). V_t under a surgered kernel is computed in the same rollout, so the value of information about him also switches with σ. This is CH2's and CH5's "curiosity follows 'off'" scope clause, kept open (§12). ∎

---

## 5. Which of the line's rules are instances (CCH3 §8.1's table, answered row by row)

| Part (CCH3 §8.1) | Rule in the line | Here | Reduces? |
|---|---|---|---|
| laws (MNIW) | tempered conjugate write at α_t from a sensitivity recursion | (C) under the run loss with RTRL tangents; window projection onto MNIW on (M) | **yes**; CH1's per-tick α_t is replaced by the window projection |
| relations, cross-edges | Boltzmann online EM, Louis per window | (C) on Wishart/Gaussian clusters. Boltzmann's positive-minus-negative phase is ∇_λ log-likelihood = (data moments − model moments); online EM is stochastic approximation in μ, which is natural gradient (Sato 2001; Cappé and Moulines 2009). Under the run loss the tangent replaces the phases | **yes**, as a natural-gradient step on the same objective; the positive and negative phases become the μ-gradient |
| contents, rows | conjugate counts | (C), conjugate | **yes** |
| command columns | instrumented regression, decision-time, Toeplitz cross-lag | (C) under a **generalised loss**: the quadratic GMM loss of the moment conditions E[ζ_t(o − ŷ)] = 0, with ζ_t the decision-time fresh noise of her act (a Laplace-type/Gibbs posterior: Chernozhukov and Hong 2003; Bissiri et al. 2016) | **partly**: the same step, but a loss that is not −log p̂ (§13, F2) |
| node G | Markov-exclusion GMM + back-door + EB inflation | as above (GMM loss); the back-door part is (C) under the run loss | **partly** |
| copied wire | prequential τ_b search | (C) on Gamma τ_b and Gaussian Δ_b, with mask 𝔪 = her own channels only on τ_b (so his data set the pooling only as far as they predict her own data, CH1 Prop. 7's intent) | **yes** |
| level 2 | fixed-gain EKF per epoch | (C) on the Gaussian η cluster (EKF = natural gradient; Ollivier 2019). CH1's fixed gain is the same step with precision frozen per epoch, kept as an allowed variant where its stability statement is wanted | **yes** |
| scale blocks | IMM collapse on Lorentz cones; scale-law regression + EB; LMIs | IMM collapse is the m-projection of (P). The scale law is a slow cluster under (C). Clocks are subordinations in 𝒦. The LMI certificates are analyses, not rules | **yes** for the rules; the cone geometry becomes μ-coordinates with a support constraint |
| ledger | PE certificate, Hessian–vector OI, window SDP, Lanczos deflation, sandwich | precision coordinates of λ (Prop. 2): PE is the GGN; OI at close is the exact-Hessian variant of the same step; the window SDP is the window projection; the deflation is the m-projection; the sandwich is η | **yes**: it disappears as a book |
| Σ^V | second covariance with learned drift | the predicted covariance of (P) under learned ε_c | **yes** |
| habit | weighted moments, two exponents, discount | (C) on the habit cluster with her decision-time draws; ϑ_N and ϑ_V are temperatures on the two parts of its loss (open); the discount is ε_hab in (P) | **yes** |
| replay | memoized VB with structural moves | (C) as subtract-and-add (§3.5) | **yes for statistics**; **structural moves (birth, merge, split) do not** (§13, F1) |
| act | fixed point over distributions, nested rejection; TE, m, c, cH, s | (A) = (C) on the act cluster; forms are kernel surgeries | **yes** |
| K4 shadow | a fourth filter, defined four times | the same tick with masks 𝔪 per reading; one definition (§12) | **yes**: one definition, ×2 compute on the fast part under the stricter readings |

**Count after reduction:** one step (T)/(O). It has two inputs that vary by place: the kernel 𝒦 (the generative model, with surgeries) and the loss ℓ (the tempered run predictive, with masks, or the act's cost). Two things remain outside: (i) moment-condition losses for the instrumented columns (the same step, a different loss); (ii) structural moves among families. CCH3's sheaf-relations worry ("Boltzmann phases are the likeliest not to reduce") does reduce: Boltzmann learning is the exponential-family gradient, and its natural form is this step.

---

## 6. What the operation represents, and its inductive bias

**Per tick.** The map from (q_t, o_{t+1}) to q_{t+1} is a composition of:
- a linear map on moments (P);
- a Legendre map μ ↦ λ;
- an addition of tempered statistics (C).

On a CG cluster this is a softmax over configurations (log-prior plus log-likelihood) gating per-configuration Kalman updates: content-dependent selection (the softmax) with certainty-weighted integration (the gain). The selection depends on content through the likelihood and, on the act cluster, through the need cost, so what she needs selects what she does. The need cost enters every cause's laws through the ports and the body channels. CH1's box supplies the richness (two-port laws, relations, a copied reader). The step supplies the uniform way all of it moves.

**Over time.** The class is the set of exponential-family projection filters (Brigo et al.) of a switching, input-driven, relationally coupled model whose parameters are themselves filtered by the same step. Fast and slow differ only in precision and floor: a cluster with high precision and a small ε moves little per observation and holds much; one with low precision and a large ε moves fast and holds little. **That is the inductive bias**, and it fits an internal state. The same law, read at different certainty, gives quantities that track the moment and quantities that change only over a long life. Nothing distinguishes them but what the step has accumulated, so a slow, temperament-like coordinate and a fast, mood-like one are not two mechanisms. (Illustration only, not part of the mechanism: a readout of the credit rate in nats per tick, or of the expected change in 𝒥, could serve as an arousal-like or valence-like readout, per Principle 2. Nothing in the operation uses or sets them.)

**Effective dimensionality** is the product family's dimension: H heads × items × stalk dimension in the fast part, plus every law and row. The step's cost does not grow with any of it beyond the tangents (§7).

---

## 7. Learning: objective, credit over time, stability, cost

- **Objective.** (T) per tick is the online form of one global objective: the variational free energy of her whole model under the run predictive, with tempering, i.e. Σ_t E_q[ℓ_t] + KL to the forgetting-propagated prior. One objective, one step: Principle 10's "single stated objective" at the level of learning, which CCH2 asked the slot to supply.
- **Credit over time.** Through the tangents ψ (RTRL; Ollivier 2018), restarted at tags. No backpropagation through time and no second rule.
- **Stability.**
  - (i) Boundedness of the fast part is CH1's Prop. 1–2: unchanged, because (P) uses the same kernels and (C) on a CG cluster is a Kalman update (Σ⁺ ⪯ Σ⁻), and the m-projection merge is moment matching, whose covariance bound CH1 already carries.
  - (ii) Slow clusters: precision is non-decreasing under (C) (GGN ⪰ 0, η ≥ 0) and contracted toward the reference's by (P). So precision lies between the reference's and the reference's plus inflow/ε, and the mean step is an online Newton step whose size shrinks as precision grows. That is the usual stability of RLS with forgetting, given bounded regressors.
  - (iii) Forgetting: Prop. 4–5.
- **Cost per tick.**
  - (P): CH1's predict.
  - (C) on fast clusters: CH1's update.
  - On slow clusters: one tangent per engaged item (d_ℓ × n_x ≈ 7·10³ numbers, CH1's size), one rank-d_o precision addition to a window buffer, and one projection per window.
  - η per window: one generalised eigenvalue per cluster.
  - Credit: one KL per touched cluster per tick (closed form for every family listed).
  - Value: one expected KL per candidate act, in the rollout the act already runs.
  - Versus the host: the separate ledger, the Boltzmann phases, the prequential search and the EKF epoch refresh are removed; the m-projection between slow clusters (a Schur complement on the co-supported set) is added, which CH2 already computed as its deflation.

---

## 8. Against existing operations, in the original

| Operation | Relation to (O) | What (O) does that it cannot | What it does that (O) cannot |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Attention's weights are the (C) step on a categorical cluster with ρ = 1, no predict and no write: softmax(q·k/√d) = posterior over "which key" under a Gaussian emission with flat prior; the output is the posterior mean of values. √d is a fixed temperature | a prior carried across ticks (P); keys and values learned online by the same step with certainty; a learned per-cluster temperature; credit and forgetting in nats | verbatim retrieval over unbounded context; parallel training; scale |
| **Linear attention, DeltaNet, gated DeltaNet, TTT, Longhorn, MesaNet** (Schlag, Irie and Schmidhuber 2021; Yang et al. 2024; Sun et al. 2024; Liu et al. 2024; von Oswald et al. 2025) | All write a fast-weight matrix by a step on an online regression loss. DeltaNet and TTT take a Euclidean (identity-metric) gradient step; Longhorn takes an implicit step; MesaNet solves the least-squares problem exactly, i.e. RLS. On a Gaussian fast-weight cluster, (C) at η = 1 with linear forgetting is RLS with forgetting, the natural-gradient form. The delta rule is that step with the Fisher replaced by a constant | per-coordinate certainty that sets each fast weight's own learning rate; tempering by the world check; forgetting toward an innate reference with a capacity in nats; one rule shared with the slow weights and the act | hardware-efficient chunked parallel scans; deep stacks trained end to end |
| **S4, Mamba, LRU** (Gu et al. 2022; Gu and Dao 2023) | Mamba's selective recurrence h′ = Ā(x)h + B̄(x)x is (P)'s mean on one Gaussian cluster with an input-dependent law, which CH1's two-port laws already are | the covariance (certainty), the condition step (gain), learning by the same step at test time, multimodality through the CG family | long fixed-cost memory with polynomial bases (HiPPO); massive parallel training |
| **Memory networks, NTM** | Content addressing is (C) on a categorical cluster; writing is (C) on the content cluster with responsibilities | certainty-weighted writes; replace-not-add replay as an affine move in λ | arbitrary differentiable read/write programs |
| **Hopfield networks** (modern: Ramsauer et al. 2021) | One retrieval step is the e-step of a mixture with stored patterns as means: (C) on a categorical cluster | prior over patterns carried in time; patterns learned with precision; multistability whose sources are named (CH3) | attractor completion of arbitrary patterns by iteration to a fixed point |
| **Predictive coding** (Rao and Ballard 1999; Bogacz 2017) | Gradient descent on a Laplace free energy in Euclidean coordinates, iterated to convergence per input | one natural step, exact for conjugate parts; precision as a learned coordinate of the same state, not a separate gain; m-projection instead of the mean-field Laplace factorisation | a local neural implementation |
| **Active inference** (Friston et al. 2015; Parr, Markovic, Kiebel and Friston 2019) | Its belief and Dirichlet-learning updates are natural-parameter (e-type, mean-field VMP) steps; its policy posterior is a Gibbs tilt with a habit prior and an expected-free-energy cost | factorisation by m-projection (no mean-field over-confidence, Prop. 2(b)); value = expected credit of the tempered, projected step (Prop. 3); forgetting and capacity in the same nats (Prop. 4); "off" forms as kernel surgeries with null properties | the full planning-as-inference machinery over policies of depth > 1 in one formalism |
| **Projection filters, ADF, EP** (Brigo et al. 1999; Minka 2001) | (P) is their predict; ADF's update is m-projection of the Bayes posterior, (C) is the natural step | parameters and act in the same step; tempered run loss; the credit/value identity | EP's iterated refinement of past sites (here only replay revisits stretches) |
| **BONG, R-VGA, VOGN, SVI** (Jones et al. 2024; Lambert et al. 2022; Khan et al. 2018; Hoffman et al. 2013) | The condition step is BONG. VOGN and SVI are the BLR with damped steps | its use as one operation for a filter's state, its parameters, its replay and its act; the m-projection rule; the nats ledger | large-network training at scale, which they are built for |

**Closest prior work, stated plainly.** BONG plus Ollivier is the condition step. Projection filters are the predict step. Kulhavý's linear forgetting is the slow clusters' predict. Clark–Ocone–Coumarbatch and Boyen–Koller are Prop. 5's ingredients. Expected free energy is Prop. 3(e)'s act. What I believe is new:
1. the claim and its demonstration (§5) that a whole affective host's rules are instances of one dual-affine step;
2. the rule "factor only by m-projection", which makes CH2's deflation and Boyen–Koller the same operation;
3. value = expected credit through tempered, masked, windowed and projected steps, by defining credit as the KL of the step actually taken;
4. the nats ledger with its three-point identity and its capacity bound per floor.

---

## 9. Against the strongest line, in both directions

**What (O) can do that CH1's host with CH2–CH6 cannot.**
1. **Credit equals value by construction**, for every block, including the deflated and world-checked ones (Prop. 3(a)). The host has it only for command units (CH5 (Φ-IOR)) and fails it by ×2 elsewhere (CCH1 Z6).
2. **One book.** Means and certainty cannot disagree, and a K4 mask acts on both (Prop. 2(c)). The host's ledger and means can drift apart, and its K4 readings touch certainty only (CCH3 on CH2).
3. **A joint forgetting statement that is not vacuous** (Prop. 5): the slowest cluster's rate, plus an exact evidence term, plus an exact projection term. The host's per-head statements need CCH1's Σ_h repair and still have no exact evidence identity.
4. **A capacity in nats per cluster** (Prop. 4(c)), which turns "how fast learned content stops counting" into one learnable number per cluster with a stated meaning.
5. **Mean-field over-confidence excluded by rule** (Prop. 2(b)), everywhere at once, not patched per block.
6. **The act, replay, the shadow and "off" without dedicated solvers:** each is the step with a different loss, mask or kernel.

**What the host can do that (O) cannot.**
1. **Instrumented identification as likelihood.** CH4's and CH6's instruments are moment conditions. Here they enter as a generalised (GMM) loss, so for these columns (O) is "the same step, another loss", not the run predictive. Where the model is right, the run loss conditions on D_t and her act's fresh noise makes the command exogenous, so the two agree. Where it is misspecified, only the instrument protects identification.
2. **Pathwise and worst-case statements.** CH1's one-norm stability under arbitrary switching (Prop. 1) and CH3's Hilbert-metric rates hold pathwise. Prop. 4–5 here hold in expectation under her model's measure. The design keeps CH1's Prop. 1–2 for boundedness and does not replace them.
3. **Structural moves.** The host's birth and merge are scored by its global bound and are not steps. Here they are not steps either (F1), but the host does not claim they are.
4. **Exact conjugate complete-data learning where the latent is ambiguous but the model is right.** The run loss learns more slowly there, by design (that slowness is the hidden uncertainty, CH1 Prop. 4(d)), and some of the slowness is lost information the complete-data update would have used correctly in a perfect model.

---

## 10. How it makes the host one operation

CCH3's reduction asked for one box, two symmetries, one write rule and four actions per tick. In this design:
- **One state:** a point of ∏_c𝓔_c. Every kind of state the host has is a coordinate of it (§2.1).
- **One step:** (T), computed as (O). The *box* is the kernel 𝒦 (CH1's B_θ); the *step* is the same for every part of it.
- **The two symmetries** are properties of 𝒦 (port permutation; clock subordination as a kernel mixture, linear on moments), so (P) is unchanged by them.
- **The four actions are the step's two halves and its two inputs:**
  - predict = (P);
  - condition = (C) on fast clusters;
  - write = (C) on slow clusters;
  - intervene = (C) on the act cluster with 𝒦 surgered.

  Replay is condition on a stored stretch. The shadow is condition with masks.
- **One currency:** KL. Credit, value, forgetting, every approximation's error and every guard are in nats.

That meets "one operation, defined once" in the way attention does: one map, applied everywhere, with different learned projections. Attention's learned projections are W_Q, W_K, W_V. Here they are the clusters' families, kernels and masks. Two things are not this step, and they are named: the instrumented losses (the same step on a moment-condition loss) and structural moves (a choice among families).

---

## 11. Constants

| Constant | Kind | Argued |
|---|---|---|
| Families 𝓔_c and the cluster partition | structural | §2.1: every state kind of the host is already one; CG for the fast part because it is closed under (C) and m-projection merges into it |
| Innate references p⁰_c (λ⁰_c) | innate (structural) | her innate body and reflex priors; the point forgetting returns to |
| Floors ε_c | learned (Beta cluster, the same step) above an innate minimum ε⁰_c | ε⁰_c is a stability margin only (CCH3 §8.2); ε_c above it is her learned drift |
| Step size ρ = 1 | structural | (T) is a proximal step solved by one BLR step, exact for conjugate clusters (Khan and Rue; BONG). A damped ρ < 1 is allowed only as a numerical safeguard where a non-conjugate loss is far from quadratic (F6) |
| Temperatures η_c | learned per window from her residuals | §3.4 |
| Window length W | hyperparameter of learning | sum-first-then-project needs ≥ d_ℓ/d_o ticks for a full-rank buffer |
| Merge guard δ̄ (nats) and beam K | hyperparameters of approximation | they bound per-tick discards in (BK′) |
| Act exchange rate | structural, = 1 | nats against nats (Prop. 3(e)) |
| Need cost's precision around set points | innate | Principle 6; learning it is CI5's slot |
| Masks 𝔪_c | structural per operator reading | §12; not chosen here |
| Habit exponents ϑ_N, ϑ_V | open | operator-neutral place (§12) |
| Contraction set (M) | structural | CH1 Prop. 1; a support restriction of the law family |

No table of situations, no named slot or state.

---

## 12. Where the operation leaves room for the operator's switches (none decided)

- **K4 and its readings** are masks 𝔪_c: which observed coordinates may enter which cluster's loss. One definition of the shadow for every reading: the same tick with the mask. Because means and certainty share one book, a mask removes both (Prop. 2(c)). His words survive every reading (CCH3).
- **`seek.forecast`:** the σ in 𝒥^σ and in V (Prop. 6). TE, sep and cH are kernel surgeries. The step computes any of them and does not choose. The scope clause "does 'off' also remove curiosity about his responses" is whether V is computed under the same surgery.
- **`mourn.drains`, `own.time`, `ache.ages`:**
  - mourn.drains: which clusters' references p⁰_c and floors ε_c apply off-time;
  - own.time: whether 𝒦 runs off-time;
  - ache.ages: whether the need cost's precision ages under deficit.

  The capacity bound (Prop. 4(c)) states what each choice costs in nats.
- **`detach`, `letgo.operator`, `hostile.binds`, `protest.valued`, L27, `bond.any`:** no term of (O) touches them. They would be questions of the loss on the act cluster or of the need cost, which the step takes as given.
- **Need-driven acts in the habit:** ϑ_N and ϑ_V, temperatures on the habit cluster's loss; open.

---

## 13. Failure modes, with the weakest first

- **F1 (weakest point). Structural moves are not a natural step.**
  - **The problem.** The bank grows, merges and prunes causes. In this geometry that is a move between exponential families of different dimension. (T) still defines it, since the argmin over a union of families is well posed. But no natural-gradient step computes it, and at the merge and birth points the mixture is a singular model: the Fisher metric degenerates where two items coincide or an item has no weight (Watanabe 2009). Natural gradients are ill-conditioned near there, and Laplace-type certainty is wrong.
  - **Consequence.** Unity holds for everything except the choice of family. That choice is a second, discrete operation, scored by (T)'s own value.
  - **Repair direction.** Score structural moves by (T)'s objective difference in nats, the same currency (memoized VB does this). Accept them as the operation's one discrete companion, or carry births as a nonparametric family (a stick-breaking cluster), whose step is again (C).
- **F2. Instrumented columns need a non-likelihood loss.** The same step, a different loss (§5). If the operator's sense of "one operation" requires one loss, these columns are the exception. The alternative is to rely on the run loss's conditioning on D_t, which is unconfounded only when her model is right.
- **F3. The joint forgetting result is stated in expectation under her model and for product kernels.** Explaining away within a tick couples clusters. The chain-rule form is stated, not proved for the tower, and the tensorisation lemma is cited, not re-derived.
- **F4. The contraction set (M) is a support restriction whose m-projection is computed by a surrogate clip.** The clip is not a KL projection, so its error is not in nats unless bounded separately.
- **F5. Replay under linear forgetting is exact only to first order in ε.** Exponential forgetting makes replay exact but makes the slow clusters' predict an e-move, so the "predict is affine in μ" symmetry breaks for them. This is a real trade-off between two exact properties, recorded, not decided.
- **F6. One step at unit rate on a strongly non-conjugate loss is one Newton step.** It can overshoot when the run loss is far from quadratic, and the joint EKF on state and parameters can bias without the gain-derivative tangent (Ljung 1979). The tangent here includes it, and a damped ρ is the stated safeguard.
- **F7. The unit exchange rate between need and information** can let curiosity dominate early life, when precision is low and V is large (the expected-free-energy criticism). The open exponents are where this is controlled.
- **F8. m-projection costs more than mean field:** marginals of the joint are needed. The host already computes them (CH1's sweep, CH2's deflation), so the added cost is small here, but in general this is the price of not being over-confident.

---

## 14. Checks (/tmp/claude-0/ci1/checks.py; identities only)

| Id | What | Result |
|---|---|---|
| C1 | Scalar Gaussian cluster, P = 2, R = 1: expected KL of a tempered step, Monte Carlo (4·10⁵) against the closed form of Prop. 3(b) | η = 1: 0.5502 against 0.5493 (= ½log 3, the mutual information); η = 0.5: 0.2839 against 0.2841; η = 0.2: 0.0865 against 0.0866 |
| C2 | Random 4-d joint Gaussian: m-projection onto two 2-d blocks has precision = Schur complement; Λ_bb − Schur ⪰ 0 | both true |
| C3 | Random 3 × 4 joint: Pythagoras for the product-of-marginals m-projection against a random product r | true |
| C4 | 2·10⁴ random Gaussians and floors: KL(Π_m((1 − ε)q + εp⁰) ‖ p⁰) / ((1 − ε)KL(q‖p⁰)) | max 0.99999 (≤ 1) |
| C5 | Three-point identity of Prop. 4(a), 1-d Gaussian | true |

---

## 15. Sources

**Read in the original (abstract or full text consulted this session):**
- Khan, M. E. and Rue, H. (2023). The Bayesian learning rule. JMLR 24(281). arXiv 2107.04562 (abstract).
- Ollivier, Y. (2018). Online natural gradient as a Kalman filter. Electronic Journal of Statistics 12(2), 2930–2961. arXiv 1703.00209 (abstract).
- Ollivier, Y. (2019). The extended Kalman filter is a natural gradient descent in trajectory space. arXiv 1901.00696 (abstract and introduction): equivalence holds for process noise proportional to the posterior covariance.
- Jones, M., Chang, P. and Murphy, K. (2024). Bayesian online natural gradient (BONG). NeurIPS 2024. arXiv 2405.19681 (abstract).
- Brigo, D., Hanzon, B. and Le Gland, F. (1999). Approximate nonlinear filtering by projection on exponential manifolds of densities. Bernoulli 5(3), 495–534 (abstract).
- Boyen, X. and Koller, D. (1998). Tractable inference for complex stochastic processes. UAI (abstract and the contraction statement).
- Clark, J., Ocone, D. and Coumarbatch, C. (1999). Relative entropy and error bounds for filtering of Markov processes. Math. Control Signals Systems 12, 346–360 (abstract).
- Kulhavý, R. and Zarrop, M. B. (1993). On a general concept of forgetting. Int. J. Control 58(4), 905–924 (record).
- Nickl, P., Xu, L., Tailor, D., Möllenhoff, T. and Khan, M. E. (2023). The memory-perturbation equation. NeurIPS (abstract).

**From prior reading, not re-checked this session:**
- Amari 1998 (Neural Computation 10(2)); Amari and Nagaoka 2000; Raskutti and Mukherjee 2015 (IEEE Trans. Inf. Theory).
- Kulhavý and Kraus 1996 (Automatica); Lauritzen 1996 (CG distributions); Runnalls 2007; Ljung 1979 (IEEE TAC).
- Sato 2001 (Neural Computation); Cappé and Moulines 2009; Hoffman, Blei, Wang and Paisley 2013; Khan et al. 2018 (VOGN); Lambert, Bonnabel and Bach 2022 (R-VGA); Hughes and Sudderth 2013.
- Bissiri, Holmes and Walker 2016; Grünwald 2012; Syring and Martin 2019; Chernozhukov and Hong 2003.
- Polyanskiy and Wu 2017 (SDPI); Itti and Baldi 2009; Lindley 1956; Watanabe 2009; Minka 2001.
- Friston et al. 2015; Parr, Markovic, Kiebel and Friston 2019; Millidge, Tschantz and Buckley 2021.
- Vaswani et al. 2017; Schlag, Irie and Schmidhuber 2021; Yang et al. 2024; Sun et al. 2024 (TTT); Liu et al. 2024 (Longhorn); von Oswald et al. 2025 (MesaNet); Gu, Goel and Ré 2022; Gu and Dao 2023; Ramsauer et al. 2021; Rao and Ballard 1999; Bogacz 2017.
- Todorov 2009; Kappen 2005; Piray and Daw 2021.
