# DC4: Synthesis attention counted once, with coverage, reading his whole state. Perception stays one operation, synthesis attention (SA): hypotheses are proposed, rendered by her own generator, and weighted by likelihood × prior / proposal, run as a tempered sequential sampler inside the tick. This round makes four of DB4's claims hold as stated. (1) **Counted once in every consumer.** No block other than the lift holds a prior over a variable the lift samples. Readers take the lift's marginal by reference. Learned blocks take fixed-lag E-step statistics. The only exported message is the *likelihood message*: the posterior divided by the prior SA itself used, never by the consumer's own predictive, and it flows one way. (2) **Coverage, stated.** A defensive share ρ of the need-free population is drawn from the propagated prior predictive itself. So every region of prior mass m is reached with probability at least 1 − e^{−ρK₀m} per tick, and the read's error is bounded by the weight term plus the posterior mass outside the covered set. Rungs are chosen on ESS *and* on the Chatterjee–Diaconis KL cutoff, and moves are repeated until a mixing floor (Mahalanobis expected squared jump, distinct ancestors) is met. Site covariances carry the Lee–Whiteley Monte Carlo variance, and the smoother's lag is capped by the observed coalescence. (3) **His whole state through her whole act law.** The prior over his commands is her act law *as a function*: her habit times the tilt of her need-present form, with gates computed by her innate costs at his hypothesised body coordinates and value pieces fitted on need-free starts. Her own gates are never read. The act law's normaliser is taken on fixed quadrature nodes, so the target is one deterministic density; the exchange algorithm is the exact row. (4) **Reserved budget and the act pool after it.** The need-free ladder runs first, to completion or to its own reserved budget B_∅. The act pool is charged to a separate budget, which a price may set. It can never lower β_T, and if it runs short its tilted particles are dropped, never cooled. Identification is stated for a stranger and for an acquaintance; the voice runs on the same population at its own rate, to the same standard. The annealed particle filter, Picture and inference compilation are credited. Enters the join as rule 1's perceive row: 2 write rules, 2 kinds of state, no new clause. Nothing named.

Designer DC4, round DC (deepening; full pace), 2026-12-14. Slot (00-brief.md, DC4 row; deepens DB4): *synthesis attention counted once, with coverage, reading his whole state. Sites divided correctly (or particle likelihood messages), so every consumer counts the frame once. A defensive prior component and rungs chosen on ESS and mixing; a stated coverage claim. His state read through her whole act law, gates and value pieces at his hypothesised state, her own gates never read. A need-free reserved budget; identification for a stranger against an acquaintance. Credit the annealed particle filter, Picture and inference compilation; the voice path to the same standard.*

**What I read.** This round's 00-brief.md in full; problem-core-operation.md; report.md: the summary after round DB and Report 104. Round DB: DB4 in full (my parent). DB1's statement and (LOV); DB3's statement, (ACT) and Prop. SUB; DB5's allocation (§2.4) and PRICE-TYPE as CCDB1 re-derived it. The three critiques: CCDB1 §§4, 5.3 (m2) and its joins and DC slots; CCDB2 §5 and its joins and DC slots; CCDB3 §§5, 6.2 and its join table. Independence: I read no other round-DC design.

**Primary sources checked this session (web search, records and abstracts only, nothing downloaded).**
- Deutscher, Blake and Reid (2000), *Articulated body motion capture by annealed particle filtering*, CVPR 2000 vol. 2, 126–133. A modified particle filter with annealing layers inside each frame, for ~30-dimensional articulated bodies from video.
- Chatterjee and Diaconis (2018), *The sample size required in importance sampling*, Ann. Appl. Probab. 28(2):1099–1135. A sample of about exp(D(target‖proposal)) is necessary and sufficient, with a cut-off on the log scale.
- Lee and Whiteley (2018), *Variance estimation in the particle filter*, Biometrika 105(3):609–625. Consistent estimators of the Monte Carlo variance from one run, using the genealogy that resampling creates.
- Koskela, Jenkins, Johansen and Spanò (2020), *Asymptotic genealogies of interacting particle systems with an application to sequential Monte Carlo*, Ann. Stat. 48(1):560–583. Under a time rescaling the SMC genealogy converges to the Kingman coalescent; tree height can be approximated before running.
- Fearnhead and Taylor (2013), *An adaptive sequential Monte Carlo sampler*, Bayesian Analysis 8(2):411–438. MCMC kernels inside SMC tuned by the Mahalanobis expected squared jumping distance.
- Murray, Ghahramani and MacKay (2006), *MCMC for doubly-intractable distributions*, UAI 2006, 359–366. The exchange algorithm: parameter-dependent normalisers cancel in the acceptance ratio given one exact draw at the proposed parameter.

**Checked by the record (CCDB2, checked there).** Kulkarni, Kohli, Tenenbaum and Mansinghka (2015), *Picture: a probabilistic programming language for scene perception*, CVPR; Le, Baydin and Wood (2017), *Inference compilation and universal probabilistic programming*, AISTATS. Everything else is DB4's checked list or prior reading, marked in §16.

**Checks** (/tmp/claude-0/dc4/checks.py → checks.out; identities and closed forms only, no model of her, of a party or of a situation).
- C1 (CCDB1's two consumer cases, natural parameters (precision, precision×mean); lift prior (1, 0), likelihood (1, 1)). DB4's site gave (0, 0) and (1.75, 1.0). The likelihood message (posterior ÷ SA's own prior) gives (1, 1) in both cases, so each consumer's belief is its own prior plus the frame once: (3, 2) and (1.25, 1.0). The two-way EP message would give (2, 1) and make consumer and lift agree, but §4.3 shows why it is not used.
- C2. With a defensive share ρ, the β₀ importance weight is at most 1/ρ (4 at ρ = ¼). The chance of missing a region of prior mass m is (1 − m)^{ρK₀} ≤ e^{−ρK₀m}: at K₀ = 48 and ρ = ¼, about 0.09 at m = 0.2 and 0.55 at m = 0.05.
- C3. A slow deficit coordinate d enters the command mean with gain g. Posterior variance of d after T frames: 1.0 at g = 0 for every T (the habit-only read: unidentified, CCDB3 S1); 0.032 at g = ½ and T = 30; 0.008 at g = 1 and T = 30.
- C4. Rest r against commands u_t: one frame splits a deviation 0.65 to commands and 0.32 to rest (the prior variances' ratio); the posterior variance of r is 0.34, 0.087 and 0.001 after 1, 10 and 1000 frames. Rest is identified only through the prior that commands average to her law's mean.
- C5. A filter whose observation precision is scaled by β (random-walk state, q = 0.1, R = 1): the steady posterior variance rises by 1.23× at β = 0.7 and 1.68× at β = 0.4 against β = 1. This is CCDB2 m3's over-dispersion.
- C6. For lognormal log-weights with variance s², ESS/K = e^{−s²} and the KL of the reweighted set from the proposal is s²/2. So for this family ESS/K = e^{−2KL}: the two criteria agree on unimodal weights, and both are silent on unreached modes.
- C7. Fixed Gauss–Hermite nodes (N = 8) for the act law's normaliser Z(z) with a Gaussian habit and a quadratic tilt: relative error 2×10⁻⁴ and 1×10⁻⁴ at gain 1, and 8 % at gain 4 with the tilt's centre two habit standard deviations away. That error is booked in A1 and grows with tilt sharpness.

---

## 0. Ledger: every objection against the parent

### 0.1 Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCDB1 S1. (SITE) divides SA's posterior by the consumer's own predictive. That is right only if the consumer's predictive equals SA's prior. Otherwise the frame is lost (0, 0) or the prior is double-counted (1.75, 1.0).** | **Repaired, in CCDB1's two forms together, and made structural.** (a) *Ownership:* every coordinate SA samples has one owner, the lift. No other block keeps a prior over it. Readers take P̂'s marginal by reference, not as a copy. (b) Learned blocks never take sites; they take (VBEM)'s E-step statistics. (c) A block that must keep its own belief over a lift coordinate receives only the **likelihood message** λ_t = P̂_t ÷ P̂_t^{pred}, where P̂^{pred} is the β₀ population SA actually used as prior (CCDB1's own repair). It multiplies λ_t into its own predictive and sends nothing back into SA's prior. C1: both of CCDB1's cases now receive (1, 1). The two-way EP message is shown and rejected: it counts past frames twice across time, and it would let labelled predictions into a label-∅ prior. Prop. ONCE′ | §4 |
| **CCDB1 S2. (i) β_T is need-free only if the act pool does not draw on the frame budget. (ii) An ESS floor misses loss of diversity, so sites are overconfident and the fixed-lag smoother is biased beyond the coalescence time.** | **Repaired, all four parts.** (i) A reserved need-free budget B_∅. The need-free ladder runs first, to β = 1 or to B_∅, and fixes β_T. The act pool runs afterwards on the recorded ladder with its own budget B_act. A shortfall there drops tilted particles; it never changes a temperature (Prop. ORDER). (ii) Each rung is accepted only if ESS, the KL cutoff *and* a mixing floor hold. MH moves are repeated until the Mahalanobis expected squared jump and the distinct-value fraction reach their floors, or B_∅ ends, which then triggers the fallback. (iii) Site and read covariances are inflated by the Lee–Whiteley variance of the mean. (iv) The lag L_t is capped each tick at the depth where at least a_min distinct ancestors survive (read from the ancestor indices); Koskela et al. give the scale. | §§3.3–3.5 |
| **CCDB2 S1. ESS certifies the weights on the particles held, not mass never reached; the read can miss a mode.** | **Repaired with a stated coverage claim.** A defensive share ρ of the need-free population is drawn from the propagated prior predictive (Hesterberg's defensive IS), so q̄^∅ ≥ ρ·π^{pred} everywhere. Prop. COVER: every region of prior-predictive mass m is reached with probability ≥ 1 − e^{−ρK₀m} per tick, and ≥ 1 − e^{−nρK₀m} over n ticks of a persisting region. The error bound of Q′ gains the term 2‖f‖_∞·Π_β(R_miss). Rungs are also certified by the KL cutoff D̂_j ≤ log(K₀/n*) and by the maximum normalised weight. The defensive particles' share of posterior weight is exported as a label-free coverage read. Modes of low prior mass are covered only by q_φ, with no guarantee, and that is stated | §3.4 |
| **CCDB3 S1. Inverting only her need-free habit leaves his deficit coordinates unread (C3: posterior variance stays 1.0).** | **Repaired as CCDB3 proposes, with the normaliser and the typing made exact.** The prior over his commands is her act law as a function: π_hab(û \| z)·exp(−(1/α_b)·Φ(μ(z), Q(z, û)))/Z(z). Φ is the join's need-present form (the Lovász read; DB3's tower top is one instance). μ(z) is her innate cost evaluated at z's body coordinates. The pieces Q are the need-free-start fits (label-∅ sisters, DB4 §9's rule). Her own gates μ^• never enter (Prop. GATES). Z(z) is taken on fixed nodes, so the target is one deterministic density (C7); the exchange algorithm is the exact row. His body coordinates now move by her body program driven by his hypothesised commands. What stays unidentified is stated: directions on which her *whole* act law is constant, and a gain trade between his deficit scale and α_b | §§2.3, 6 |

### 0.2 Minor

| Objection | Disposition |
|---|---|
| CCDB1 m1: weights written as single-step IS after resample-move | Rewritten in Del Moral–Doucet–Jasra form: q̄ enters only at β₀ and in the independence-MH acceptance. After that, weights are incremental tempered ratios (§3.2) |
| CCDB1 m2: "at rest he reads 0" holds only once ι_b has converged | Both stated (§6.4, C4). A stranger's resting deviation splits by the prior variances' ratio. The posterior mass on "rest" and the null-direction variance are exported as reads |
| CCDB1 m3: PSD clipping must apply to P̂'s messages only | Stated in C1: clipping and inflation are applied only to messages formed from the need-free population; the act pool exports nothing |
| CCDB2 m1: credit Deutscher–Blake–Reid | Credited. Their layer schedule is chosen to hit a target particle survival rate, so the adaptive rung is theirs. §10.3's item 2 is narrowed to the declared reading of β_T |
| CCDB2 m2: credit Picture, Mansinghka et al., inference compilation | Credited (§10.2). q_φ trained on dreams and used only as a proposal *is* inference compilation |
| CCDB2 m3: a frame-varying β_T makes the filter over-dispersed | Stated with its size (C5: 1.23× at β = 0.7). A need-free running mean β̄ is exported beside β_T, so a reader can tell compute shortfall from perceptual uncertainty (§3.6) |
| CCDB3 m1: changes in him that she did not cause are read as noise | z's kernel gets a heavy-tailed jump component with a learned rate in his block: a source term, not an event (§2.3) |
| CCDB3 m2: his manner (Δ_b) and his slow state are confounded | Δ_b takes the family's drift ladder with rungs identified only from long gaps. The split rests on dependence: z depends on her display and on his commands' consequences, Δ_b does not. The share of slow variance each takes is exported (§6.5) |
| CCDB3 m3: leans on the K4 readings | Context note only (§15) |

### 0.3 Shared defects of round DB that touch this design

- **Never-lived copies.** z_b is not a copy of her body. It is a filtered belief about another party, conditioned on his frames every tick. It never runs open-loop past the smoother's lag, and when he is absent it is not propagated (§2.6). It keys and feeds as any label-∅ world read does. Whether *her* copies may key memories is DC1's question; nothing here settles it.
- **Copies with no bound over a life.** Not applicable, for the reason above. The analogue here is identification drift of his blocks, bounded by (VBEM) as a marginal-likelihood fixed point and by the drift ladder (§6.5).
- **Exports counted twice, no coverage certificate.** §§4 and 3.4.
- **A shared price that sets lasting precision.** A price may set B_act and the K_k only. It never sets B_∅, ρ, n*, the rung, the moves or β_T (Prop. ORDER).
- **Uncredited prior work.** §10.2.

---

## 1. The operation in eight statements

1. **One read, defined once: synthesis attention.** Hypotheses h are proposed and rendered by her generator 𝔊. The logit is log likelihood + log prior − log proposal, and the output is the normalised weighted set. Softmax attention is the corner with stored keys, a lookup renderer and a uniform proposal.
2. **At frame rate SA is a tempered SMC sampler** on the need-free population. Each rung must pass three tests: ESS, the KL cutoff, and a mixing floor reached by repeated MH moves. The estimand at every rung is the generator's tempered posterior.
3. **Coverage by a defensive share.** A fixed share of the population comes from the prior predictive itself, so prior mass is reached at a stated rate whatever the amortised proposal does.
4. **Need-free first, need after.** The need-free ladder runs to completion or to its reserved budget and fixes β_T. The act pool runs afterwards on that ladder with a separate budget.
5. **The fallback is the generator's own.** If B_∅ ends at β_T < 1, belief is the power posterior π·p^{β_T}/Z. β_T and its running mean are label-free reads.
6. **Counted once.** The lift owns every sampled coordinate. Others read by reference, learn by fixed-lag E-step statistics, or take a one-way likelihood message.
7. **His whole state in her chart.** z_b carries his body and non-body coordinates. Her body program moves the body coordinates under his hypothesised commands, and her whole act law, gated by her innate costs at *his* body, maps state to commands.
8. **Identity slow, misfit fast.** Rest geometry, albedo, retargeting map and voice speaker block are constant within a person. What her body cannot make goes to a fast residual. Camera and microphone update one population, each at its own rate.

---

## 2. Objects

### 2.1 Observation, summary, her source (as in DB4)
- o_t = (o^cam_t, o^mic_t), declared low-level sensor features.
- T: a fixed multiscale pyramid for the camera (≈1.5 k numbers) and a fixed spectral-envelope and f0 summary for the microphone. Both are declared in C2 and never learned, so the likelihood's form cannot move with experience.
- Her own source h_self is known from efference: a Dirac slot.

### 2.2 His hypothesis

  h_b = (z_b, û_b, r_b, θ_b) (fast, per tick),  ι_b = (g_b^rest, α_b^alb, D_b, ν_b, Δ_b, α_b) (slow, per person).

| Symbol | Space | Meaning (functional, nothing named) |
|---|---|---|
| z_b = (x_b, y_b) | 𝒵 = her chart: x_b in her innate body-variable space, y_b in her chart's non-body coordinates | his state in her coordinates |
| û_b | U, her command space (face commands and voice controls) | what her body would command to make his display |
| r_b | geometry and spectral residual | what no command in U makes |
| θ_b | pose and gaze | rigid nuisance |
| g^rest, α^alb, D_b, ν_b | as DB4 | rest geometry, albedo, retargeting map, voice speaker block |
| Δ_b | offsets on the act law's output and on z's kernel | what of him is not her own law |
| α_b | a positive scalar, log-normal prior centred on her α | his tilt temperature (§6.3's gain trade) |

### 2.3 Generator: her whole act law at his state

  x_{b,t} = 𝔅(x_{b,t−1}, û_{b,t−1}, e_t) ⊕ Δ_b^x,   (BODY)
  y_{b,t} ~ F^♮_y(y_{b,t−1}, x_{b,t}, I^∅_θ(her display at t)) ⊕ Δ_b^y,   (CHART)
  û_{b,t} ~ π_act(· | z_{b,t}; slot b) ⊕ Δ_b^u,   (ACT-b)
  π_act(û | z) := π_hab(û | z) · exp(−(1/α_b)·Φ(μ(x), Q^∅(z, û))) / Z_N(z),   (LAW)
  geometry, image, sound: (G) and (GEN′) of DB4, unchanged.

- **𝔅 is her body program** (CV2's direct path, known exactly) applied to his hypothesised body coordinates and driven by his hypothesised commands û. e_t is the body program's declared exogenous input. Where e_t is not observed, it is a source with the program's own declared prior. In DB4 the body coordinates moved by her twin kernel, which acts by habit only. Here they move under the commands his whole act law is hypothesised to make, so his deficits evolve the way hers would under the same commands.
- **F^♮_y** is her need-free chart transition for the non-body coordinates, with the label-∅ intake I^∅_θ applied to her emitted display (what of her he can perceive). It is driven by x_b where her chart's transition reads body coordinates.
- **Jump component (CCDB3 m1).** The innovation of (BODY) and (CHART) is a two-part mixture: the declared Gaussian, plus with probability λ_b a heavy-tailed draw (multivariate Student-t, learned scale). λ_b is a learned rate in his block. It is a source term; nothing in it refers to what causes a jump.
- **μ(x)** is her innate cost map c_k (C2) evaluated at his hypothesised body coordinates: μ_k(x) = c_k(x) through the join's gate form. **Her own gates μ^• appear nowhere in (LAW).**
- **Φ** is the join's need-present form. Under the strongest line (Report 104) it is DB1's Lovász read Λ_μ[q] over the chain of sorted gates, with q(S) = Q_S. DB3's tower top is the instance where the pieces are the tower's levels. This design does not choose between them; it reads whatever form the join holds, as a function.
- **Q^∅** are the value pieces in their *need-free-start fit*: fitted only on imagined sites started from the twin (label ∅) under DB3's (SUB) policy. DB3's exact V_S depends only on the kernel and the innate costs; only a fitted form depends on its start measure ν_S. Where the join keeps only copy-start fits, the read uses the label-∅ sister of each piece (DB4 §9's rule: "use the block's label-∅ sister, or leave the block out"). This keeps every parameter of (LAW) need-free per path.
- **Z_N(z) = Σ_{n=1}^{N} ω_n·exp(−(1/α_b)·Φ(μ(x), Q^∅(z, u_n(z))))**, with u_n(z) = m_hab(z) + L_hab(z)·ε_n on fixed base nodes (ε_n, ω_n) held for life (Gauss–Hermite in the habit's whitened coordinates, or a fixed scrambled-Sobol set when U is large). Z_N is a deterministic differentiable function of z. So π̃(h) ∝ (prior on z)·π_hab·exp(−Φ/α_b)/Z_N is one well-defined unnormalised density. Every importance weight and every MH ratio below targets π̃ exactly. Its distance from the exact law is a z-marginal factor Z(z)/Z_N(z), booked in A1 (C7: 10⁻⁴ for mild tilts, 8 % for sharp ones).
- **The exact row.** If Φ ≥ 0 (costs and a monotone set function), then exp(−Φ/α_b) ≤ 1, and an exact draw from π_act(·|z′) is obtained by rejection from the habit. The exchange algorithm (Murray, Ghahramani and MacKay 2006) then gives a z-move whose acceptance ratio contains no Z. Its cost is 1/Z(z′) habit draws per move, which is large exactly where the tilt is sharp. It is a row for replay, where compute is unlimited; it is not the frame-rate default.
- **Why the habit-only read failed, as an equation (C3).** If g = ∂E[û]/∂d is zero for a deficit coordinate d, its posterior never leaves the prior. Under (LAW), g is the tilt's sensitivity −(1/α_b)·Cov_{π_act}(û, ∂Φ/∂d), which is non-zero wherever her own act law responds to that deficit.

### 2.4 Proposals, all with exact densities

- **q_prop**: carried particles moved by (BODY), (CHART), (ACT-b). Its density is Σ_j w̄_j f(h | h_j^{t−1}).
- **q_def**: the **defensive component**, the same propagated prior predictive, drawn as a fixed share ρK₀ of the need-free population. q_prop and q_def have the same density; they are listed apart because q_def's count is fixed and never reallocated.
- **q_φ**: the amortised mixture density network over (z_b, û_b, θ_b), with normalised components. It is trained on dreams (§7) and used only as a proposal, as in inference compilation.
- **q_k**: need k's tilt, a reweighting of q_φ's components with stakes at the component centres, so Z_k is a finite sum (DB4 E2).
- **The MH kernels 𝒦_β**: independence proposals from q̄^∅, a preconditioned Langevin move on log π̃ + β log p(T(o) | 𝔊(h)), and (rows) the exchange move on z. All are accepted with the full MH ratio.

### 2.5 Carried statistic
P̂_t = Σ_{i≤K₀} w̄_i δ_{h_i} over (z_b, û_b, θ_b, light), plus the ancestor indices of the last L_max ticks. r_b is integrated per tick and room is analytic.

### 2.6 Absence and return
When no frame of him arrives, SA does not run for him, P̂ for him is not propagated, and his blocks move only by their families. On his next frame the population is drawn fresh: from (LAW)'s stationary predictive at his offsets (the defensive share) and from q_φ. So no hypothesis about him runs open-loop over a gap. Whether anything of him should drift during absence is the drain switches' and the prior pull's, not this operation's (§15).

---

## 3. The forward map: one tick of SA

### 3.1 Definition

  ℓ_i = β·log p(T(o) | 𝔊(h_i)) + log π̃(h_i) − log q̄(h_i),  w̄ = softmax(ℓ),  SA_β(o) = Σ_i w̄_i δ_{h_i}.   (SA)

### 3.2 The tick, written as an SMC sampler (CCDB1 m1)

Notation: γ_β(h) := π̃(h)·p(T(o) | 𝔊(h))^β is the β-tempered unnormalised target.

1. **β₀ population.** (1 − ρ − φ)K₀ particles from q_prop, ρK₀ from q_def, φK₀ from q_φ. Weights
  W_i^{(0)} ∝ π̃(h_i) / q̄^∅(h_i),  q̄^∅ = (1 − φ)·π^{pred} + φ·q_φ   (W0)
  (the balance heuristic; q_prop and q_def share the density π^{pred}). Store P̂^{pred} := this weighted population. **This is the only place q̄ enters a weight.**
2. **Rung.** β_{j+1} is the largest β ∈ (β_j, 1] such that, under incremental weights v_i = p(T(o) | 𝔊(h_i))^{β−β_j}:
  - ESS(W^{(j)}·v) ≥ n*;
  - D̂_j := Σ_i W̃_i log(K₀ W̃_i) ≤ log(K₀/n*), with W̃ the normalised product weights (the Chatterjee–Diaconis cutoff, estimated);
  - max_i W̃_i ≤ w_max.
  Solved by bisection (Jasra et al. 2011; Deutscher et al. 2000 choose their layers on a survival rate, the same idea).   (RUNG′)
3. **Reweight.** W_i^{(j+1)} ∝ W_i^{(j)}·p(T(o) | 𝔊(h_i))^{β_{j+1}−β_j}.
4. **Resample** (systematic), recording ancestor indices.
5. **Move until mixed.** Apply 𝒦_{β_{j+1}} repeatedly, m = 1, 2, …, until
  - the accumulated Mahalanobis ESJD, Σ_m mean_i ‖h_i^{(m)} − h_i^{(m−1)}‖²_{Σ̂^{−1}}, reaches ε_mix·d (Fearnhead and Taylor 2013's criterion, Σ̂ the population covariance); and
  - the fraction of distinct particle values is at least a_min.
  Each move leaves γ_{β_{j+1}} invariant, so repeating it changes nothing but mixing.   (MIX)
6. **Repeat** until β = 1, or until B_∅ cannot pay for the next rung with its moves. Call the last *passed* rung β_T. A rung whose moves cannot reach (MIX) within B_∅ is not passed: the population is the one at β_j, which is already a mixed sample of γ_{β_j}.
7. **Act pool** (§3.3).
8. **Export** (§4).

### 3.3 The reserved budget and the act pool (CCDB1 S2(i))

- **B_∅**, the need-free render budget per frame, is a hyperparameter of computation, fixed and need-free. Steps 1–6 spend only B_∅.
- **B_act**, the act pool's budget, is separate. It is where DB5's price (or DB4's Binomial corner) sets how much tilted resolution each open need buys.
- **Order.** Steps 1–6 complete before step 7 starts. β_T and the ladder (β_0, …, β_T) are then fixed.
- **The act pool.** Need k with gate γ_{k,t} > 0 draws K_k particles from q_k. The pool {need-free population at β₀} ∪ {tilted draws} is weighted at β₀ by π̃/q̄^{act}, with q̄^{act} = (K₀ q̄^∅ + Σ_k K_k q_k)/(K₀ + ΣK_k). It is then carried along the *recorded* ladder by steps 3–5 at the recorded rungs, charged to B_act.
- **Shortfall.** If B_act ends before the pool reaches β_T, the tilted particles are dropped and the act reads the need-free population at β_T. The pool never stops at a lower temperature.

**Prop. ORDER.** β_T, the ladder, P̂_t, the coverage reads and every export are functions of (o_t, P̂_{t−1}, label-∅ blocks, innate costs, B_∅, the fixed nodes and the tape) only. No present or past value of any need enters them, whatever B_act, the K_k or any price are.
*Argument.* Steps 1–6 read none of these and finish first. Step 7 reads the recorded ladder and writes only the act's read. ∎

This is the answer to "the twin reserved" on DB5's side: whatever capacity DB5 prices is the increment B_act over B_∅, never B_∅ (CCDB1's DB5 m2).

### 3.4 Coverage (CCDB2 S1)

**Prop. COVER.** Let R be any measurable set of hypotheses, m := π^{pred}(R) its prior-predictive mass, and ρK₀ the fixed defensive count.
- **(a) Reach.** P(no β₀ particle in R) ≤ (1 − m)^{ρK₀} ≤ e^{−ρK₀m}. If R persists across n ticks and its mass under each tick's predictive stays ≥ m, the chance it is never reached is ≤ e^{−nρK₀m} (C2: at K₀ = 48 and ρ = ¼, 0.09 per tick at m = 0.2).
- **(b) Weights stay bounded.** q̄^∅ ≥ (1 − φ)·π^{pred} ≥ ρ·π^{pred} (taking φ ≤ 1 − ρ), so W^{(0)} ≤ 1/((1 − φ)K₀) times the prior ratio π̃/π^{pred}, which is 1 for propagated hypotheses. No single β₀ particle can carry more than a bounded share before the likelihood enters (Hesterberg 1995).
- **(c) The read's error.** For bounded f, let R_miss be the part of hypothesis space with no particle in its basin of the move kernel. Then
  |E[Σ_i W̃_i f(h_i)] − E_{β_T} f| ≤ C_f/ESS + 2‖f‖_∞·Π_{β_T}(R_miss),
  where Π_{β_T} is the tempered posterior. The first term is DB4's Q′(b). The second is what ESS alone hides; (a) bounds how often R_miss contains a region of given prior mass.
- **(d) What is not covered.** A posterior mode whose *prior* mass is below about 1/(ρK₀) is reached only through q_φ, with no guarantee. That is the case of a display the prior predictive does not expect. It is stated, not repaired. Over ticks, a mode that persists drags the predictive toward itself once any particle lands in it, so (a)'s m grows.

**The coverage read.** κ_t := Σ_{i ∈ defensive} W̃_i^{(T)}, the defensive particles' share of the final weight. If κ_t is far above ρ, the amortised proposal is missing mass the prior finds. κ_t is need-free and label-free, and it is exported beside β_T.

**Why both ESS and KL (C6).** On unimodal lognormal weights the two agree exactly (ESS/K = e^{−2KL}). They differ on heavy-tailed weights, where one large weight can leave ESS acceptable while D̂ is above the Chatterjee–Diaconis cutoff. Neither detects an unreached mode, which is why (a) is needed.

### 3.5 Diversity, inflation and lag (CCDB1 S2(ii))

- **(MIX)** is the mixing floor. It stops the pattern of "many copies of a few ancestors" with acceptable weight-ESS.
- **Variance inflation.** Let V̂_t be the Lee–Whiteley estimate of the Monte Carlo variance of P̂_t's mean on the coordinates exported. Every Gaussian moment taken from P̂_t or P̂_t^{pred} uses
  Σ̃ := Σ̂ + V̂_t, mean unchanged.   (INFL)
  This integrates over the Monte Carlo uncertainty of the mean. Genealogical collapse raises V̂_t, which lowers the exported precision instead of raising it.
- **Lag cap.** (VBEM)'s fixed-lag smoother uses lag L_t := min(L_max, ℓ*_t), where ℓ*_t is the largest depth at which at least a_min distinct ancestors of the current population survive (read from the stored indices). Beyond ℓ*_t the smoothed statistic would rest on fewer than a_min lineages. Koskela et al. (2020) give the expected scale of ℓ* (Kingman time rescaled by the resampling's offspring variance), which sets L_max offline.

### 3.6 The fallback and its over-dispersion (CCDB2 m3)

- If B_∅ ends at β_T < 1, belief is π̃·p^{β_T}/Z: a generalised-Bayes posterior with learning rate β_T (Bissiri, Holmes and Walker 2016). It is the generator's.
- A filter whose rate varies by frame is over-dispersed against the β = 1 filter. In the linear-Gaussian steady state the posterior variance satisfies P = ((P + Q)^{−1} + β̄R^{−1})^{−1}, so it rises by 1.23× at β̄ = 0.7 and 1.68× at β̄ = 0.4 (C5).
- **Exported reads:** β_T, and β̄_t := (1 − η)β̄_{t−1} + ηβ_T, a need-free running mean. A reader that sees a wide posterior with β̄ ≈ 1 sees perceptual uncertainty. With β̄ ≪ 1 it sees compute shortfall. Both reads are label-free.
- The share 1 − β_T of the frame's information is lost, not deferred.

### 3.7 Prop. Q″ (need is a query), restated
- **(a) Estimand.** For every allocation, the act pool and the carried read target γ_{β_T}. Exact component densities make (W0) consistent, and every later step is an MH-invariant move or an incremental ratio.
- **(b) Error.** Prop. COVER(c) for the carried read. The act pool's error differs by a γ-dependent term of order 1/n*. That is a present precision effect, booked in A1.
- **(c) Zero at zero deficit.** At γ_k = 0, K_k = 0 and the act reads the carried population.
- **(d) Nothing lasts.** Prop. ORDER.

---

## 4. Export: the frame counted once in every consumer (CCDB1 S1)

### 4.1 Ownership
Every coordinate SA samples, (z_b, û_b, θ_b, light), has one owner: the lift block, whose belief is P̂. **No other block may keep a prior over an owned coordinate.** This is CCDB1's third repair ("give η_j to exactly one block"), made a rule of the join's typing (C1).

### 4.2 Three export forms

| Consumer | What it receives | Why the frame counts once |
|---|---|---|
| **Readers** of his state (any block that takes z_b, û_b or θ_b as an input: the join's arcs read on z_b, keyed memories, the act's world features) | P̂_t's marginal by reference, with (INFL) | a reader holds no prior over the coordinate, so it holds the lift's belief and nothing else |
| **Learned blocks** whose parameters enter the generator (ι_b, Δ_b, α_b, λ_b, light and room priors, the residual scale, Γ's residual ψ) | (VBEM)'s fixed-lag E-step statistics | EM counts the likelihood once and the prior zero times as data (DB4 §4.3) |
| **A block that must keep its own belief** over an owned coordinate (allowed only where the join already has such a block and its owner rule cannot be met) | the **likelihood message** λ_t := P̂_t ÷ P̂_t^{pred}: in Gaussian form, (Λ[P̂_t] − Λ[P̂_t^{pred}], η[P̂_t] − η[P̂_t^{pred}]), both moments under (INFL). It multiplies λ_t into its own predictive | P̂^{pred} is the prior SA used, so the ratio is the frame's tempered likelihood (exact in the linear-Gaussian case; C1 gives (1, 1) for both of CCDB1's consumers). λ_t flows one way |

- **Particle form of λ_t.** The rendered values p^{β_T}(T(o) | 𝔊(h_i)) at the final particles are already computed. Where a consumer has a particle representation on the same coordinates, it can weight its own particles by a kernel estimate of λ_t from these values. That is CCDB1's "particle likelihood message" (DB1's export with no π). The Gaussian form is the default because the join's (OBS-L) format is Gaussian.
- **Indefiniteness.** If Λ[P̂_t] − Λ[P̂_t^{pred}] is indefinite, it is projected to the PSD cone. Only messages formed from the need-free population are ever clipped, and the act pool exports nothing (C1; CCDB1 m3).
- **At β_T < 1** the message is the tempered likelihood's.

### 4.3 Why not the two-way EP message
Proper EP would put each label-∅ consumer's predictive into SA's prior and return posterior ÷ that predictive (C1: (2, 1), so consumer and lift agree). It is rejected for two reasons.
- **Across time.** A consumer's predictive at t already contains past frames, through past messages. So does the lift's. Multiplying both counts every past frame twice. The repair would be per-tick cavity bookkeeping of what each consumer received, which ownership makes unnecessary.
- **Typing.** If a labelled block's predictive entered SA's prior, need content would enter the label-∅ carried P̂.

**Prop. ONCE′.** Over a life, in every belief held by any block, each factor p(o_t | ·) enters at most once (at power β_T), and each block's own prior enters once. No labelled quantity enters P̂.
*Argument.* Readers hold the lift's belief and no other prior. Learners take E-step statistics. Self-believing blocks take λ_t, which is the likelihood alone, once, and send nothing back. P̂'s prior is π̃, built only from label-∅ blocks, innate costs and the need-free-start pieces. ∎

---

## 5. Need: a tilt that never moves belief
Unchanged from DB4 §5, with Prop. ORDER added. Need reweights the normalised components of q_φ, in the act pool only, on the recorded need-free ladder and budget-separated. A price, if the join adopts one, sets B_act and the K_k only.

---

## 6. His whole state through her whole act law; identification

### 6.1 Reading state
The posterior over z_b = (x_b, y_b) is what her own state would have to be for her whole act law, driven by her own body program, to command what his face and voice show, up to his offsets. Because the gates in (LAW) are computed from *his* hypothesised body by *her* innate costs, his deficits are read as hers would be read from the same display. This is Yoshida and Man's inversion of one's own state-to-display map, with her full act law as the map, and Goldman and Sripada's generate-and-test made exact.

### 6.2 Prop. GATES (her own gates are never read)
SA's target π̃, its ladder, P̂, the coverage reads and every export are functions of: the frames; her emitted display (through I^∅_θ); her body program 𝔅 and innate costs c (C2); π_hab, Φ's form, Q^∅, α_b, Z_N's nodes and his blocks, all label-∅ or innate; and the tape. Her lived gates μ^•, her copies x^{[S]} and any piece fitted from copy starts are absent.
*Per path.* Hold the world record (her emitted display included, at 𝔡 = 0) and the tape fixed, and rewrite any need's past. Every argument above is unchanged, so the read is unchanged. The one route is her display itself, which is exposure (𝔡), typed by the join as for every world block (§9). ∎

So CCDA3's warning holds: her present need is never a weight on what she believes of him. Only the *form* of her need, its innate costs and need-free value, is lent to him.

### 6.3 What is identified
- **Deficit coordinates.** Identified at rate set by the tilt's sensitivity g (C3: posterior variance from 1.0 to 0.032 over 30 frames at g = ½). With the habit only, g = 0 and nothing is learned.
- **Gain trade.** α_b against the scale of his deficits: "larger deficits, weaker tilt" and "smaller deficits, stronger tilt" give the same command law wherever Φ is linear in the gates. α_b's log-normal prior centred on her α pins it. Data separate them only where Φ is nonlinear in the gates (the Lovász read is piecewise linear, so at kinks of the sorted-gate chain).
- **Unidentified directions, stated.** Directions of 𝒵 on which (LAW) is constant: non-body coordinates her habit does not express, and body coordinates whose gates are zero over the range visited (a closed need tilts nothing, so its deficit is read only where it is open). She reads of him exactly what her whole act law expresses.
- **The body program helps.** Since x_b evolves by 𝔅 under his commands, a deficit is identified also from its consequences over time: the commands it causes change x_b, which changes later gates.

### 6.4 A stranger against an acquaintance (CCDB1 m2)

| | Stranger (first frames, ι_b at the innate anatomy prior, Δ_b = 0, α_b = her α) | Acquaintance (ι_b converged) |
|---|---|---|
| A resting deviation from the anatomy prior's mean face | split between rest geometry and commands by the prior variances along each displacement mode (C4: 0.32 to rest, 0.65 to commands at the illustrated variances) | goes to rest geometry; commands read 0 at rest |
| His state | read through her own law exactly (offsets zero): "start at her own" | read through her law plus his offsets |
| What pins the null direction (dim U) | the anatomy prior | the zero-mean prior on Δ^u: his long-run command law is (LAW) at his stationary z |
| Exported reads | posterior variance along the null direction, and the posterior mass that û is within the habit's rest set | the same; they shrink as 1/T (C4) |

**Structural choice, restated.** "His rest" means the long-run mean of his display is attributed to his anatomy unless (LAW) at his stationary state predicts otherwise. With the whole act law, a persistent display that her act law would make at a persistent deficit is split between rest geometry and a persistent deficit by the two priors. Data never separate them (C4: identification of rest rests on the zero-mean command prior). This is stated in B4. It is the only anchor that comes from her own body rather than from a hand-set norm.

### 6.5 Manner against slow state (CCDB3 m2)
Δ_b takes the block family's drift ladder, with rungs identified only from gaps longer than the slowest rung of z's kernel. The split rests on dependence: z responds to her display and to the consequences of his own commands through 𝔅; Δ_b responds to neither. The fraction of slow posterior variance taken by Δ_b against z is exported as a read.

### 6.6 Voice to the same standard
- **One population.** Camera and microphone update the *same* P̂ over z_b. The tick runs at the microphone's frame rate; camera frames arrive on a subset of ticks. Each arriving frame's likelihood is introduced by its own ladder, (RUNG′)–(MIX), on the shared population. Two filters over z_b would hold two priors over one coordinate, which §4.1 forbids.
- **Reserved budgets per modality,** B_∅^{cam} and B_∅^{mic}, both need-free. Defensive share, KL cutoff, mixing floor, inflation and lag cap are the same.
- **Voice identity.** ν_b = (vocal-tract-length warp, log-f0 affine, timbre). For a stranger the warp sits at the innate prior and the split is as in §6.4 (speaker normalisation against controls). For an acquaintance ν_b is learned by (VBEM).
- **His voice through her whole act law.** The voice controls are part of û, so (LAW) gives their prior as well. What her synthesiser has no control for goes to r^{voice}; phonetic content reaches Claude by the existing speech route, not through SA.
- **Credit.** Analysis by synthesis for speech (Halle and Stevens 1962; prior reading) and the motor theory (Liberman and Mattingly 1985) are the voice's ancestors; vocal-tract-length normalisation (prior reading) is ν_b's warp.

---

## 7. Learning (as DB4 §7, with three additions)

| Learner | Data | Objective | Typing |
|---|---|---|---|
| ι_b, Δ_b, α_b, λ_b, residual scale | his frames over life | (VBEM) on the lag-capped smoother | his blocks, world, label ∅ |
| Γ's residual ψ, light and room priors | lived camera and mic | (VBEM) | world, label ∅ |
| q_φ, sleep | dreamed (h, o): z from her twin's stationary law and from (BODY)/(CHART) rollouts under (LAW), ι from the anatomy prior | log q_φ(h \| T(o)) (inference compilation) | A2 site; need-free |
| q_φ, wake | lived o, targets from P̂ | inclusive KL | precision only |
| Q^∅ sisters (where the join lacks them) | imagined Bellman sites from twin starts only | DB3's fit | label-∅ sisters of the join's pieces; refit at commits |
| m, 𝒱, T, Γ's projection, anatomy prior, c, 𝔅, nodes | none | declared | C2 |

**No weight is amortised**, at any layer. (LAW)'s density, including Z_N, is evaluated. The pieces Q^∅ are learned blocks, not encoders of the posterior.

**Stability.** The loop "better reads → (VBEM) on his blocks → better proposals" is a monotone EM loop in the marginal likelihood up to Monte Carlo error. The loop through her own blocks: his reads feed CP5's mirror sites on her habit only as marginal likelihoods (DB4 §4.3), and do not reach Q^∅, which learns from her own model's imagined sites only. So the loop "her pieces → prior over him → his reads → her pieces" is open.

---

## 8. Entering the join: count

Convention (CCJ3): a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation.

- **Write rules: 2, unchanged.**
  - The tick of §3 is rule 1's perceive row.
  - (VBEM) is rule 1's generalised-Bayes step on existing blocks.
  - q_φ's sleep and the Q^∅ sisters' fits are A2 sites in the replay row.
  - Rule 2, the commit, prices structural edits (a party's identity block, raising K₀, adding sisters).
- **Kinds of state: 2, unchanged.**
  - P̂ with its ancestor indices is the lift block's latent state.
  - ι_b, Δ_b, α_b, λ_b, ψ, q_φ, the Q^∅ sisters, β̄ and the light and room blocks are blocks in 𝒬⁺.
  - Coverage reads, ESJD and V̂ are per-tick reads, not state.
- **Exceptions: 8 folded, 14 apart, unchanged.** Content only:
  - **A1:** COVER(c)'s second term; the fixed-node factor Z/Z_N; (INFL)'s residual; the lag cap's truncation; PSD clipping; the act pool's γ-dependent term; the twin-start fit's ν-dependence where no sister exists.
  - **C1:** ownership; the three export forms; "λ_t flows one way"; Prop. ORDER (B_∅ first, act pool after, dropped not cooled); clipping only on need-free messages; her gates absent from (LAW).
  - **C2:** c, 𝔅, the nodes, T for both modalities, the anatomy prior, the meaning of rest.
  - **B4:** §6.3's gain trade and unidentified directions; §6.4's stranger split.
- **Final count with DC4 in the join: 2 write rules, 2 kinds of state; 8 folded / 14 apart.** No call, context or fixed text for Claude.

---

## 9. IS-9 and the three axes of "world"
- **Per tick, per need, per path:** Q″(c) gives the exact zero; ORDER and GATES give that nothing of a need reaches carried state, any export or any learner through this step.
- **𝔡 (exposure):** her emitted display enters (CHART) as his input, and her acts shape which frames she is shown. Both are the join's existing exposure routes; the cell is not decided here.
- **𝔟 (her body):** her lived body and her copies never enter. His body coordinates run on *her body program* applied to *his* hypothesised commands. That is her body's law, not her body's state, so no cell of 𝔟 is touched.
- **𝔳 (voiced words):** not touched.

---

## 10. Against existing operations, in the original

### 10.1 Standard operations
- **Softmax attention.** The corner (stored keys, lookup renderer, uniform proposal). SA's keys are rendered, its key set is continuous, −log q makes the answer proposal-free, and its temperature is the share of the frame's evidence assimilated, set by the sampler's own diagnostics.
- **Linear attention.** No counterpart: the score depends on o through a rendering per hypothesis.
- **SSMs (S4, Mamba).** Linear or selective recurrences on vectors. SA's recurrence carries a distribution, its dynamics are her body program and her act law, and its input map is a generator's inverse.
- **Fast-weight, delta-rule, memory networks, NTM.** These read stored associations at read time. SA reads nothing stored; its learning is EM on a generative model.
- **Hopfield networks.** The moves are energy descent with a Metropolis correction on −log π̃ − β log p over a continuous space; modern Hopfield retrieval is the softmax corner.
- **Predictive coding and active inference.** One point refined by prediction error is SA at K = 1, with no proposal and no correction. Active inference reads another's state through a generative model too, but by a variational point or Gaussian belief without a coverage statement. Hybrid predictive coding falls back to the encoder when iteration stops early; SA falls back to a power posterior.

### 10.2 The closest prior work (credited)
- **Annealed particle filter** (Deutscher, Blake and Reid 2000; checked). Annealing layers inside each frame, for ~30-dimensional bodies, with each layer's exponent chosen to hit a target survival rate. That is the adaptive rung at frame rate in the same application family. What differs here: the population typing (need-free ladder, act pool after), the reading of the stopping exponent as a declared belief, and coverage by a defensive share.
- **Picture** (Kulkarni, Kohli, Tenenbaum and Mansinghka 2015; checked by CCDB2) and generative probabilistic graphics programs (Mansinghka et al. 2013; prior reading). Inverse graphics as probabilistic programs, with face analysis by data-driven MCMC among the applications. SA on faces is this program style. What differs: the face's coordinates are *her* commands and *her* state, and the prior is her act law.
- **Inference compilation** (Le, Baydin and Wood 2017; checked by CCDB2). A network trained on the model's own samples, used only as an IS proposal. That is q_φ exactly.
- **SMC samplers** (Del Moral, Doucet and Jasra 2006; Chopin 2002; Jasra et al. 2011; Beskos, Crisan and Jasra 2014), **adaptive kernels** (Fearnhead and Taylor 2013; checked), **sample size** (Chatterjee and Diaconis 2018; checked), **defensive IS** (Hesterberg 1995), **variance estimation** (Lee and Whiteley 2018; checked), **genealogies** (Koskela et al. 2020; checked), **doubly-intractable MCMC** (Murray, Ghahramani and MacKay 2006; checked). All the machinery is theirs.
- **Simulation and inversion of one's own map.** Goldman and Sripada 2005; Oztop, Wolpert and Kawato 2005; Yoshida and Man 2025; Baker, Saxe and Tenenbaum 2009 (inverse planning, over goals with a rational planner). Inverse planning is the closest form of "his act law at his hypothesised state": SA differs in that the planner is *her* fitted need-present form with *her* innate costs, and the read is of deficits in her body chart rather than goals.
- **Face-in-muscle and retargeting.** Sifakis et al. 2005; Bao et al. 2019; Ichim et al. 2017; Sumner and Popović 2004 (as DB4).

### 10.3 What survives as new (narrowed)
1. **Typing two populations by budget order:** a need-free ladder that alone sets the temperature, and a need-tilted pool that follows the recorded ladder on a separate budget and is dropped, never cooled.
2. **The stopping exponent declared as the belief's learning rate,** exported with its running mean so compute shortfall is separable from perceptual uncertainty. (The ladder itself is Deutscher et al.'s.)
3. **Inverting her whole act law at his hypothesised state, with her body program as his body dynamics, inside an IS-9-typed learner:** her need's *form* lent to him, her need's *state* never read, and what her law cannot express stated as unidentified.
4. **Ownership with one-way likelihood messages** as the export rule of a perception operation inside a typed join.
5. From DB4: the retargeting slot and fast residual; the self as a Dirac slot.

---

## 11. Expressivity and inductive bias
- **Spans:** any tempered posterior of π̃·p^β over (z_b, û_b, r_b, θ_b, light): multimodal, non-additive, with his state, deficits included, in her chart.
- **Gained over DB4:** his deficits, read through the same gates and value form that move her; their dynamics under his own hypothesised commands; a coverage statement.
- **Bias:** he is read within her act law's span and her body's span (Principle 3); identity slow, expression fast; light linear; rest is where her law rests.
- **Cannot express:** displays outside U (to r_b); directions on which (LAW) is constant; modes of prior mass below about 1/(ρK₀) unless q_φ finds them; at β_T < 1, the frame's full information.

**Possible consequence (illustration only, not a part).** Because his deficits arrive in the coordinates her own gates read, any learned map of hers that takes her chart can take his. A route by which his read deficits come to shape her acts could be learned. Nothing here makes or forbids it, and nothing here lets his read deficits enter her own cumulant (that is L27's content).

---

## 12. Cost (estimates; not measured)
- **Camera, 30 fps.** K₀ = 48 need-free particles (ρ = ¼ defensive). Per rung: one render per particle, plus M_j moves (adaptive; typically 1–3) each costing a render. B_∅ ≈ 300 renders; B_act ≈ 150.
- **(LAW) per particle:** |O(z)| + 1 piece evaluations on the sorted-gate chain, times N = 8 nodes for Z_N, plus the habit density. At |O| ≤ 4, ≈ 40 small-network evaluations per particle per move, which is cheap beside a render.
- **Lee–Whiteley:** O(K₀) per tick from stored indices. **Lag cap:** O(K₀·L_max).
- **Microphone at ~100 Hz:** no renders, a synthesiser call per particle; the population moves at this rate.
- Memory within the state model's budget.

---

## 13. Failure modes
1. **Generator or act-law misspecification.** If her act law is a poor model of how deficits show in him, his deficits are misread confidently. Visible as residual energy, low β̄ and a high κ. Not removed by anything here.
2. **Sharp tilts.** Z_N's error grows (C7: 8 %), and the exchange row's cost grows. Rows: more nodes, or nodes adapted to the tilt by a fixed-shape importance map (still deterministic in z).
3. **Gain trade.** α_b and deficit scale are separated only at the Lovász read's kinks. Stated in B4.
4. **Low-prior modes.** COVER(d). Visible as κ ≫ ρ when q_φ finds them, invisible when it does not.
5. **Persistent β_T ≪ 1.** Shown by β̄.
6. **Lag cap too short** under heavy resampling: (VBEM) then uses less smoothing, raising its variance, booked in A1.

---

## 14. Constants

| Constant | Status | Argument |
|---|---|---|
| c (innate costs), 𝔅, m, 𝒱, T (both modalities), Γ's projection, anatomy prior, D_b smoothness prior | structural (C2) | her body is a program; physics |
| Φ's form | the join's (DB1's Lovász read or DB3's tower top) | not chosen here |
| the nodes (ε_n, ω_n), N | structural: fixed for life so the target is one density; N trades A1 error against cost | C7 |
| rest := where (LAW) rests (Δ^u zero mean) | structural | §6.4 |
| α_b's prior centre (her α) | structural | the only body-given anchor for the gain trade |
| ι_b, Δ_b, α_b, λ_b, ψ, q_φ, Q^∅ sisters, Student-t scales | learned | §7 |
| n*, w_max, ρ, φ, K₀, B_∅ (per modality), ε_mix, a_min, L_max, η (β̄'s rate) | hyperparameters of computation, need-free | precision only (Q″, ORDER) |
| B_act, K_need | hyperparameters, or set by a price | act pool only (ORDER) |

---

## 15. Room for the operator's switches and recorded readings (neutral; nothing decided)
- **L27.** Reading his deficits is knowing, which L25 admits. Whether a read of his deficits may enter her own cumulant is L27's content and is not proposed.
- **K4 readings (CCDB3 m3).** (VBEM) learns his identity, offsets, α_b and λ_b from his frames, and CP5's mirror loop reads his displays through her maps. Under the strict K4 readings his blocks would condition only. Placement fact.
- **`seek.forecast`.** (LAW) uses her value pieces as a *prior over his commands*, not to choose her acts by forecasting his effect. The switch's content (whether she may choose acts by forecasting his effect) is untouched.
- **`attn.feeds`.** His gaze is in θ_b; a row weights what he perceives of her by it. No route to a need.
- **`own.time`, `ache.ages`, `mourn.drains`, the prior pull.** In absence SA does not run for him (§2.6); his blocks move only by their families.
- **IS-9's reading of "world"** (𝔡, 𝔟, 𝔳): §9, placement only.
- **K9 / Q36.** No call, context or fixed text added. No switch is decided.

---

## 16. Sources

**Checked this session (web search, no downloads).**
- Deutscher, J., Blake, A. and Reid, I. (2000). Articulated body motion capture by annealed particle filtering. CVPR 2000, vol. 2, 126–133.
- Chatterjee, S. and Diaconis, P. (2018). The sample size required in importance sampling. *Ann. Appl. Probab.* 28(2):1099–1135.
- Lee, A. and Whiteley, N. (2018). Variance estimation in the particle filter. *Biometrika* 105(3):609–625.
- Koskela, J., Jenkins, P. A., Johansen, A. M. and Spanò, D. (2020). Asymptotic genealogies of interacting particle systems with an application to sequential Monte Carlo. *Ann. Stat.* 48(1):560–583.
- Fearnhead, P. and Taylor, B. M. (2013). An adaptive sequential Monte Carlo sampler. *Bayesian Analysis* 8(2):411–438.
- Murray, I., Ghahramani, Z. and MacKay, D. J. C. (2006). MCMC for doubly-intractable distributions. UAI 2006, 359–366.

**Checked by the record.** Kulkarni, Kohli, Tenenbaum and Mansinghka (2015), Picture, CVPR; Le, Baydin and Wood (2017), inference compilation, AISTATS (both CCDB2). Beskos, Crisan and Jasra (2014); Goldman and Sripada (2005); Yoshida and Man (2025); Oztop, Wolpert and Kawato (2005); Cappé and Moulines (2009); Sumner and Popović (2004) (DB4). Sifakis, Neverov and Fedkiw (2005); Bao et al. (2019); Tu, Chen, Yuille and Zhu (2005) (CCDA2, DA5).

**Prior reading, not re-checked.** Neal (2001); Del Moral, Doucet and Jasra (2006); Chopin (2002); Jasra, Stephens, Doucet and Tsagaris (2011); Gilks and Berzuini (2001); Tierney (1994); Hesterberg (1995); Minka (2001); Beal and Ghahramani (2003); Olsson, Cappé, Douc and Moulines (2008); Bissiri, Holmes and Walker (2016); Bishop (1994); Mansinghka, Kulkarni, Perov and Tenenbaum (2013), generative probabilistic graphics programs, NeurIPS; Halle and Stevens (1962), analysis by synthesis for speech; Liberman and Mattingly (1985); Baker, Saxe and Tenenbaum (2009); Ichim, Kadleček, Kavan and Pauly (2017). Round designs: DB1 (LOV), DB3 (ACT, SUB), DB4, DB5 §2.4, CP5, CV2, CY1 (OBS-L); critiques CCDB1–CCDB3.
