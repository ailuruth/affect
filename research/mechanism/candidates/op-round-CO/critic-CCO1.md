# Critic CCO1 on round CO: mathematics and internal consistency (CO1–CO6)

Critic CCO1, round CO (widening; full pace), 2026-12-14. Angle: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CO1 slow scales as averages of the tick | 1 | 6 | no |
| CO2 two readings of every signal | 2 | 6 | no |
| CO3 the lived chart | 3 | 4 | no |
| CO4 calibrated tail transport | 1 | 5 | no |
| CO5 the race on a two-party projection | 1 | 5 | no |
| CO6 the join with CN settled | 1 | 5 | no |

**Read.** Round CO's 00-brief.md (binding, including its Critique section); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 as carried); constraints.md §1–3 (K4, K4b, K9, K13 and the 2026-12-01 annotations); report.md's summary, Report 90 and the open-questions list; critic-CCN1.md in full (to check what was repaired) and the CO slot tables of the three CN critiques; all six designs CO1–CO6 in full.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Six short equation checks (Q1–Q6, §10) are in /tmp/claude-0/cco1/checks.py with output in checks.out. Each evaluates a closed form against a series, or a two-line counterexample to a stated identity, on fixed numbers; none models her.

**Rules kept.** Each design's strongest form comes first. Every objection carries a repair. A design is fatal only if no repair keeps its core. **S** marks a serious objection (a stated claim or derivation fails as written, a guarantee does not hold as stated, or two designs that must meet contradict each other); **m** a minor one. No operator switch is decided. No situation or behaviour is named in any mechanism; illustrations in the designs are not treated as parts.

---

## 1. Summary

| Design | What re-derives | Main serious objection(s) |
|---|---|---|
| **CO1** | (A) as Khasminskii's average; P4's stationary density exp(2ℓ̄/(hq_b)) and wander variance hq_bĪ⁻¹/2; the Eyring–Kramers prefactor with the factor 2 from t′ = s/2 and Hessians Σ̄^{½}∇²UΣ̄^{½}; W = U − U(a) in the gradient case; (CT) for (K3) and the Gaussian stalks; P2 at ϑ_N = ϑ_R = 0; the habit's zero averaged drift at satiation | (S1) (GK) drops the cross-covariance between the tick's noise and the next fast state. In the join one observation drives both the block score and the fast filter, so the term is generically nonzero; Q1 gives 0.50 from (GK) against a true 1.00 |
| **CO2** | Prop. N (the L1 reading of a self-produced signal cancels); P2 (Bayes plausibility of an H_t-measurable garbling); P6 under posterior sampling (Σp², Σp³/Σp² ≥ Σp² by Cauchy–Schwarz); the urn's F′(½) = α + (1 − α)[(2σ − 1) + 4σ(1 − σ)] ≤ 1 + (1 − α)/4 at σ = ¾; P9's Gaussian channel bound | (S1) (LIT) is ill-typed for every signal in a stored entry: Lex_σ(f_σ \| z) is evaluated at the present latent, but the signal was produced by the latent of its own time, and p_t does not contain that signal's Pr-site as a factor in z_t. (S2) P6's gain holds only when the speech draws are the calibrated posterior; the speech batch is tilted by need and by the frame, and then pair agreement can lower reliability (Q2: 0.26 → 0.15) |
| **CO3** | C1; C2(a) (cross-entropy identity); C2(b) (propriety under a predictable bijection); K1–K4; C7(b) (collapse penalised by the volume term); C3(a)'s argument once a noise floor is declared | (S1) With today's deterministic render, self-view features lie on a manifold of the command's dimension; a bijective flow's likelihood is then unbounded (Q6), so C3(a)'s "every maximiser" and the chart site are not well defined. (S2) C4 invokes iVAE with "innovation conditionally 𝒩(0, diag)", but the tick's predictive covariance is S = HP⁻Hᵀ + R, not diagonal; the theorem's premise fails, though the conclusion can be re-derived another way. (S3) C5's "no false edge of the true graph is ever committed" holds in the current chart's coordinates, not the true ones; edges tested before the chart is identified can commit mixing artefacts, which then defeat Lachapelle's "no denser than the truth" |
| **CO4** | (PIT) by the posterior-sampling identity; C1's radii (cap tail 0.0045; 2.84/3.61/4.71); Prop. B (11 exceedances to open; 200 ticks to close); Prop. F's capped share α/(1 + α/γ); the radial Jacobian's eigenvalues ϱ/r and ϱ′; Lipschitz ≤ 1 also at σ < 1 (Q4); (ACI) as a linearised pinball step | (S1) Prop. D(a) ("the living mean stays a martingale under her model at every calibration state") holds per configuration only. The weight line w⁺_J ∝ w⁻_J\|S_J\|^{−½}exp(−½‖𝒯(u_J)‖²) is not a likelihood, so E_model[w⁺_J] ≠ w⁻_J (Q3: 0.50 → 0.46 in one tick), and the mixture's mean moves an expectation |
| **CO5** | Prop. 1's HJB (KL rate β log(β/α) − β + α; minimiser α e^{−ΔV}; value α(1 − e^{−ΔV})); P1's one-tick limit; P2's full-tilt rates; P3 (c ≡ 0 ⇒ V ≡ 0); P5's competing-exponential formula; P7's instrument | (S1) P6's "unique, exponentially attracting fast law for any coupling" is Perron–Frobenius for a finite, time-homogeneous generator at frozen x and V. The fast loop is the pair (z, x): z switches x's dynamics (IMM) and x modulates z's rates through exp(wᵀx). That is a Markov-jump linear system with state-dependent switching, whose stability is not implied by stability of each piece |
| **CO6** | Prop. W (m_θ convex, m′_0 < 0 iff p < β*, the θ ≤ 1 and θ ≥ 1 moment recursions, Borel–Cantelli, the perpetuity domination; θ* ≈ 189 and β* = 0.863 at CN1's constants); the prefix-rate counterexample to CCN1's repair; R4′; Prop. A″(b) nestedness with the V ≤ 0 phase; Prop. K(a) and (e); Prop. N′ | (S1) The habit's record site on the pre-floor draw makes the habit a martingale at satiation on every command coordinate (CO1 derives it); with the join's one-sided relaxation holding precision bounded, the gain stays at hq_b and the habit's means diffuse without bound over a life (Q5). The tape clause closes this only on s |

**Verdict in one line.** None is fatal. Every headline result re-derives inside its stated setting. The nine serious objections are of three kinds: a derivation that drops a term (CO1's Green–Kubo, CO4's weight line); a theorem cited outside its premise or setting (CO3's C4 and C5, CO5's P6, CO2's P6); and a well-definedness gap (CO2's stored signals, CO3's manifold likelihood, CO6's habit wander). Each has a repair that keeps the design's core.

---

## 2. Where the designs meet: consistency findings

**Z1. The habit's self-record is a random walk (CO1 against CO6, CO5, CO2).** Load-bearing for three designs.
- CO1 §3.2 derives that at satiation q_a = π_hab, so E_{π_hab}[∇log π_hab] = 0 and the habit's record site has zero averaged drift. It reads this as a neutral direction.
- With the join's one-sided relaxation (means held, precision relaxed to a bounded steady value), the per-tick gain does not decay. A zero-mean score with a non-decaying gain gives a martingale with variance growing linearly in time (Q5: 0.12, 0.31, 2.58 over windows 10⁴, 5·10⁴, 2·10⁵ at gain 0.01). Without relaxation the Bayes posterior on self-drawn data converges to a random limit (a Pólya urn); with it, there is no limit.
- CO6 keeps "the habit's record site on the pre-floor draw u_t" and closes the walk only on s. CO5's timing habit has the same record loss on her pre-tilt draws. CO2's display lexicon is "her habit's display map ... learned from her own record on pre-floor draws", so what her own face means to her drifts with it.
- **Settlement proposed.** Either (a) extend the tape clause from s to every command coordinate: where the draw is the habit's own (γ ≡ 0, or the pre-tilt part at ϑ_N = 0), the habit has no record site, and the habit moves only by its population prior and by the ϑ_N row; or (b) let the habit's relaxation be two-sided on its means toward its innate prior at its learned q_b, which makes the neutral directions an Ornstein–Uhlenbeck process with stationary variance about hq_bĪ⁻¹/(2·(mean-reversion rate)). (a) keeps CO1's "neutral" reading honest as "frozen"; (b) keeps it as bounded wander. Neither adds a rule or a kind. Which row is the reference is a design choice the next round should argue; it is not an operator switch (ϑ_N stays open).

**Z2. Theorem S with switching weights (CO6, CO4).** CO6 §5.1 states (a) "m⁰′_t − m⁰_t = Φ⁰_{t,0}e_0 exactly" for two beliefs "with equal covariances and configuration weights". In the conditional-Gaussian family the configuration weights are updated by each configuration's likelihood at the predicted mean, so two translated beliefs have different weights after one tick, and the moment-matched collapse then gives different covariances. (a) is exact per configuration, or with one configuration. CO4's Prop. E has the same gap, and adds a second: each of the two runs writes its own calibration block from its own surprises, so their thresholds differ, and the indicator err_t is discontinuous in the belief. *Repair (minor in both, because the conclusion survives):* write (a) as ‖m⁰′ − m⁰ − Φ⁰e_0‖ ≤ (weight-departure term), bound the weight departure through the Doeblin coefficient of the joint configuration–stalk kernel CO6 already assumes and the Lipschitz constant of the configuration likelihoods in the mean, and note the term is summable under Doeblin, so (c)–(d) stay finite. For CO4, state Theorem S with both runs reading the realised run's calibration block.

**Z3. Do her words move her forecasts? (CO6 against CO2).** CO6 §2.9's word key adds f(w_{t−}) to every hop's query through a learned gate A^w, so "words re-index what comes to mind and so, through recalled values, what she forecasts". CO2's P3 forbids any frame from reaching an expectation and routes words only to experiment choice and speech. Both are typed correctly in their own design (a forward regressor is not evidence; a garbling is not evidence), but they disagree on whether Principle 4's upward route may move a first moment. Note also that under CO6 the words come from need-tilted speech, so the word key is a route from present need to the next tick's forecasts. Because q* is location-free and (L★) calibrates A^w by likelihood, it is two-sided and calibrated, but it is not covered by Theorem S, and §5.9's audit table has no row for it. *Settlement proposed:* keep both as rows of one port (the word key as the forward-regressor row, CO2's frame as the garbling row), add the word key to §5.9 with "reads a forecast's location? no (P̃'s target is location-free)", and state which row is the reference. They are not the same operation and neither is a special case of the other.

**Z4. The satiated pair at the slow scale (CO1 against CO5).** CO1 P6 gives one slow rest point at satiation "with a habit that reads neither the fast state nor m". CO5 §4.3 shows a working timing habit must read the projection of him, a function of m_c. So on occupancy coordinates CO1's premise fails, and the slow loop is closed at satiation. CO1's own P6 already lists that a closed loop can make the pair multistable; the joined statement is "unique up to the habit's neutral directions on non-timing coordinates; on timing coordinates a read through Prop. C". Consistent once stated; minor on CO1.

**Z5. A noiseless render and a density chart (CO3 against CO6).** CO6's source clause says that absent naturalistic material, the plant's noise stage is not declared ("habit spread only"). That is exactly the row where CO3's self-view chart site is degenerate (§5, S1). The two designs must meet on one declared noise floor for the self-view channel.

**Z6. Heavy tails reach every gate (CO6) and CO4 bounds them.** CO6 names heavy tails through p⁰ as its weakest point. CO4 transports the innovation of p⁰ too, so each gate moves by at most ℓ_k‖C_θΣ⁰⁻C⁰ᵀS^{−½}‖ϱ_max,t per observation. This is the most direct closure of a stated failure mode in the round, once CO4's S1 is repaired (§6).

**Z7. The exact act law on occupancy coordinates (CO5 against CO6).** CO6's R4′ makes the act's law exactly the Gibbs law because the Poisson-thinning estimator is unbiased for e^{−E X}. CO5 replaces Q̂ on occupancy coordinates by V from a nonlinear HJB whose costs q̂_k come from imagination. Plugging Monte Carlo estimates of q̂ into a nonlinear backward equation biases V, so on those coordinates the act is no longer exactly the Gibbs law. Satiation is unaffected (c ≡ 0 ⇒ V ≡ 0 exactly). *Repair:* book the plug-in bias in A1 beside CO6's fallback row, or run (PT′) on path draws with V as the cost (exact, but costlier).

**Z8. Agreements checked.** CO2's frame stays out of p⁰, so CO6's Theorem S and CO4's calibration (written from p⁰) are untouched by frames. CO3's C8 (the location-free metric is chart-invariant by C1(c)) is consistent with CO6's sensor. CO4's (ACI) level relaxing in off-time and CO1's coarse tick with ι_off put `own.time` at the same kind of place. CO5's P1 is CO6's act in the h → 0 limit. CO2's Prop. N contains CO6's return typing (P3) and the rule that her own face is not evidence about her state.

---

## 3. CO1: slow scales as averages of the tick

### 3.1 Strongest form
A spectral reading of the tick: the transfer operator of the join's Markov kernel, under the model law or the record law, has gaps; above each gap the slow observables have an averaged drift, a Green–Kubo covariance, a conditional invariant lift and, where barriers exist, metastable sets with Freidlin–Wentzell exit rates. Mood and temperament are the first two gaps' outputs; nothing is stored; the only write is the predict iterated across silence. Its strongest result is P4: the temperament scale of a block is a natural-gradient Langevin law whose temperature is her own learned drift rate hq_b, so trait-likeness is a learned continuum. Its most useful finding for the join is negative: the habit is a neutral direction at satiation (Z1).

### 3.2 Audit (re-derived)
- **(A), (C).** Standard. χ = Σ_{k≥0}P^kh̃ and ∫(h̃χᵀ + χh̃ᵀ − h̃h̃ᵀ)dμ = C(0) + Σ_{k≥1}(C(k) + C(k)ᵀ). Correct as the long-run covariance of h(x_t).
- **P4.** m_{t+1} − m_t = hq_bĪ⁻¹g; slow time s = hq_b t; dm = Ī⁻¹∇ℓ̄ ds + (hq_b)^{½}Ī^{−½}dW. With A = Ī⁻¹ constant, the Fokker–Planck stationary density of dm = A∇V ds + (εA)^{½}dW is ∝ exp(2V/ε). Near a maximum with curvature −Ī, the wander variance is hq_bĪ⁻¹/2. Exit E τ ≍ exp(2Δℓ̄/(hq_b)). Correct.
- **Eyring–Kramers.** With H̄ = −½Σ̄∇U, z = Σ̄^{−½}y, t′ = s/2: dz = −∇_zU dt′ + (2ε)^{½}dW, so τ_s = 2τ_{t′}; the Hessians transform as stated; in slow time S_T for the uphill path φ̇ = ½Σ̄∇U is ΔU, so W = U − U(a). Correct.
- **(CT).** (K3)'s one-sided iterate is exact (C3); the Gaussian predict converges to the Lyapunov solution. Correct, with §3.3 m2's reading.
- **P2.** At ϑ_N = ϑ_R = 0, every need term is a present-gated average. Correct.

### 3.3 Objections and repairs

**S1. (GK) drops the cross-covariance between the tick's noise and the next fast state.** (2S) writes y_{t+1} = y_t + εH(y_t, x_t, ζ_{t+1}) and x_{t+1} ~ P_{y_t}(x_t, ·) as if the noise in H were independent of the next fast state. Writing H̃_t = h̃(x_t) + M_t with M_t := H_t − h(x_t), the sum Σh̃(x_t) is Σ[χ(x_{t+1}) − Pχ(x_t)] plus a boundary term, so the slow increment's long-run covariance is
  Σ̄ = E_μ[(M + χ(x′) − Pχ(x))(M + χ(x′) − Pχ(x))ᵀ],
which equals (GK) plus E[Mχ(x′)ᵀ] + E[χ(x′)Mᵀ]. The cross term vanishes only if the noise in H is uncorrelated with the next fast state. In the join it is not: the observation o_{t+1} drives both the block's score (H) and the fast filter's update (x_{t+1}), and her act's draw drives both the world's reply and the act-dependent scores. Q1, a two-state chain where one noise drives both: (GK) gives 0.50; the true long-run variance is 1.00. C1 checked a chain with no such coupling.
- **Why it matters.** Σ̄ sets the noise of (E), the quasi-potential and every exit rate, which are exponentially sensitive to it (CO1's own failure mode 4).
- **Repair.** Define Σ̄ by the martingale-increment form above (the standard form for Markov-noise stochastic approximation, Benveniste–Métivier–Priouret; Kushner–Yin), or put o_{t+1} and the tape into the fast fibre so that H is a function of (x_t, x_{t+1}) and apply (GK) to the pair chain. §3.2's Σ̄_b = Ī⁻¹η²ΓĪ⁻¹ with Γ the long-run covariance of the scores is already correct, so only (GK) and (𝒜)'s one-line form change.

**m1. The blockwise spectrum's O(gain) error is the same order as the slow eigenvalues.** §1.2 reads the block group's spectrum from "the relative gains and hq_b" and says the triangular coupling errs by O(gain). The slow eigenvalues are themselves 1 − O(gain), so the error is relative O(1) on them, and the coupling through the fast layer (blocks move fast laws at order 1; the fast layer feeds scores at O(gain)) contributes at leading order. For non-normal couplings the perturbation is O(gain^{1/k}). The gaps between groups survive (orders of magnitude); the slow group's own spectrum does not. *Repair:* read slow eigenvalues as 1 + ε eig(∇H̄) + o(ε), from the averaged law (which P7 already does), and keep the blockwise read only for locating gaps.

**m2. (CT) converges to the lift's barycenter, not the lift.** Predict-only iterates a point (a belief) to the model's unconditional predictive N(m̄, P∞) per configuration. μ_y is a law over beliefs. In the linear-Gaussian case the first is the moment collapse of the second (m̄ = E_μ m, P∞ = Cov_μ m + R_filter), so P1 holds with "Lift" read as that collapse. Reads "at the lift" (CM6's mood, CN3's tonic reads) then differ by Jensen from E_μ[read]. *Repair:* say which each read uses.

**m3. P3's argument.** Theorem S compares two runs from translated starting beliefs; the averaged drift H̄(y) does not depend on the fast fibre's start at all (μ_y is invariant), so the step "finite total ⇒ time average zero ⇒ asymmetry zero" proves something already true by construction and does not address the asymmetry that can exist at the slow scale: an open need tilts her acts, which changes the data her blocks see (the performative channel). *Repair:* state P3 as "no slow drift reads a forecast's location (CN4's per-tick line, averaged)", and put the performative channel under P2's gated term, where it is zero at satiation.

**m4. "Honest about its own wander."** The posterior variance hq_bĪ⁻¹ is twice the stationary wander variance; the posterior is conservative by 2, as any exponentially forgetting estimator's reported variance is. *Repair:* reword.

**m5. P5(b) omits the change of h.** An upgrade of Claude changes the act kernel and also the law of the next observation given (y, x), so h itself moves, not only μ_y. *Repair:* ‖δH̄‖ ≤ κ‖δ‖‖h‖_∞ + ‖δh‖_{L¹(μ)}.

**m6. P6's premise on timing coordinates (Z4).** *Repair:* restrict P6 to non-timing coordinates and give the timing rows as a read through CN5's Prop. C.

### 3.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions** (the reads' approximations in A1). The coarse tick is rule 1's predict iterated. CO1 is a read on any version of the join, so it joins every other CO design.

### 3.5 Learned versus set
Set: ε_cut, n_max, the lag of record-law estimates (structural, change reports only). The law 𝕎 (both reported). ι_off at `own.time`. Nothing learned of its own; it reads hq_b, ρ_h, the rows, ν⁰, Ā, Q. Complete as stated.

---

## 4. CO2: two readings of every signal

### 4.1 Strongest form
Every signal has a pragmatic reading (its producer's law, evidence) and a literal reading (the shared lexicon). For a signal she produced, the pragmatic reading is exactly null, which derives CN2's return identity and the self-face rule from one cancellation. The literal reading moves only her attention: which garbling the living sensor takes within its budget, and the speech proposal's query. P2 makes the reason Claude cannot persuade her structural: any H_t-measurable choice of experiment leaves the living belief a martingale under her model (Kamenica–Gentzkow turned inward). Four special cases (affect labelling, facial feedback, joint attention, Principle 3's inversion) are four coordinates of one learned strength λ with an atom at zero.

### 4.2 Audit (re-derived)
- **Prop. N.** Pr_σ(f_σ \| z, H_t) is a function of H_t, the tape and fixed outside kernels only; it cancels in Bayes' rule. Correct for latents that are not arguments of the producer law (see m1).
- **P2.** For y = Co + v with (C, V) chosen H_t-measurably and v on the tape, E[p_{t+1}(A) \| H_t, Σ⁺] = p⁻_{t+1}(A). Correct, given the timing of m3.
- **P6 under posterior sampling.** P(shown cause = present cause) = Σp² (Sel_B); with pair agreement Σp³/Σp²; (Σp²)² ≤ Σp·Σp³ gives the inequality. Q2 reproduces 0.365 and 0.426.
- **The urn.** With logit-shift tilt η at x = ½, s_a = σ, s_b = 1 − σ, ds/dx = σ(1 − σ)/(x(1 − x)) = 4σ(1 − σ), so F′(½) = α + (1 − α)[(2σ − 1) + 4σ(1 − σ)]; its maximum over σ ∈ [½, 1] is at σ = ¾, value 1.25. Correct, as a mean-field in which the last word is drawn with probability x (a slow-x approximation; state it).
- **P9.** I(u; u + ξ) ≤ ½log det(I + Σ_yΣ_♭⁻¹), clipping after noise is post-processing. Correct.

### 4.3 Objections and repairs

**S1. (LIT) is ill-typed for stored signals.** The signal set Σ_t is every signal whose entry carries gate mass at hop 1, closed stretches included, and the frame's "persistence without a clock" relies on old signals framing the present. But Lex_σ(f_σ \| z) is a likelihood of the utterance given the latent **at its production time**, and (LIT) evaluates it at the present latent z_t. For his past words the division by Pr_σ also fails: p_t does not contain his old site as a factor in z_t (the site entered at z_{t_σ} and was propagated), so p_t·Lex/Pr is not "his site replaced by the literal one". As written, an utterance from an hour ago is read as if it were said about now.
- **Repair (keeps the core).** For a signal in a recalled entry, evaluate the literal reading through the recall's own transport: the join's composed read already brings a stored stretch's value into the present through Γ_{r,e} (CL6 §2.1). Define p^lit_σ ∝ p_t·Lex_σ(f_σ \| T_{e→t}z)/Pr_σ(f_σ \| T_{e→t}z), with T_{e→t} the recall's linear transport and its covariance added to Lex's noise. For signals of the open window (no transport) (LIT) stands. Then the frame's fading is the transport's widening, which is still no new clock.

**S2. P6's reliability gain assumes untilted posterior sampling; the speech batch is tilted.** P6's calculation draws the shown cause from p, the calibrated posterior. The speech batch is P̃ = αP + (1 − α)Q, with Q tilted by the need term γD and the frame query b^φ. Writing p̃ for the hop-1 cause law under P̃, Sel_B's reliability is Σp̃p and pair agreement's is Σp̃²p/Σp̃². The second need not exceed the first: with p = (0.9, 0.1) and p̃ = (0.2, 0.8), Sel_B gives 0.26 and pair agreement 0.15 (Q2). Pair agreement sharpens whatever the proposal favours, including where the frame or need points away from the calibrated cause.
- **Repair.** Run the agreement test on two draws from the α-part P only (or on the class posterior r_e directly, which is the calibrated p), and send the snippet from the tilted draw only when the two calibrated draws agree on its cause. Then P6 holds as stated, and need and frames still choose which instance of the agreed cause is quoted.

**m1. Prop. N's scope.** "Exactly zero to every latent" is too broad: the self-view is a measurement of her plant, and the join learns the plant's noise block from it (CN5's calibrated self-view sites). Those parameters are arguments of the producer law. *Repair:* "zero to every latent that is not an argument of the producer law".

**m2. Where content reaches the sensor.** W^F depends on configuration weights and covariances. Within a configuration, a virtual Kalman update's covariance does not depend on f_σ's value. So in the conditional-Gaussian stalks, what a signal *says* reaches the sensor only through which configuration it makes responsible, and its *presence* shrinks covariance along Lex's directions whatever it says. In a one-configuration world, content cannot choose the experiment. That is a sharp, testable consequence and should be stated as one.

**m3. Timing.** P2 needs 𝒜^φ to be H_{t}-measurable for the sensing of o_{t+1}. (S^φ) should read 𝒜^φ computed from p_t for the next tick's program, never a signal inside the observation being garbled.

**m4. One partner and the shared lexicon.** With one partner, θ_self and Δ_c are separated by the prior on Δ_c, not by data. The literal–pragmatic gap on his words is then partly a shrinkage read set by the pooling prior's width; the echo term Γ is the identified part. *Repair:* name θ_self's source (offline population material under the source clause, or guests) and say the gap on his words is Γ plus a prior-set shrinkage.

**m5. Seam with CO6's typing clause.** CO6 allows a class 2 sample to be read unweighted only if its target is location-free. The frame's query b[p^lit] reads a location (the literal belief's mean), though not a forecast's location against a set region. *Repair:* state that the clause's "location" is a forecast's location relative to the need cost, and that b^φ carries no γ.

**m6. Z1 on the display lexicon.** Lex for her displays is the habit's display map, which drifts at satiation. *Repair:* Z1's settlement.

### 4.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions** (A1 and C1 each gain an item). λ is a block, p^lit and 𝒜^φ are reads. It contains CO6's return typing as Prop. N's words case; CO6's word key is a different row of the same port (Z3).

### 4.5 Learned versus set
Learned: λ (four coordinates) by a prequential site; the lexicon as part of existing blocks. Set: π₀ and the slab (hyperparameters of learning); the mixture form, gate mass as weight, Lex as θ_self, frames excluded from p⁰, pair agreement (structural, argued); n_Σ (computational). Open: ϑ_W at the IS-9 reading. One gap: λ is a decision parameter scored by a predictive loss, not a parameter of the observation law; its "posterior" is a generalised-Bayes Gibbs posterior, which the join admits, but it should be called that.

---

## 5. CO3: the lived chart

### 5.1 Strongest form
Perception as a learned bijection of each channel's features into the coordinates where the tick's switching linear-Gaussian law fits best, learned by one change-of-variables site whose prior is the tick's own predictive. The volume term makes the site a normalised density on o, so it cannot collapse, can be tempered and tested, and has JEPA, SFA and the normalizing Kalman filter as special or degenerate cases. Her draws anchor the plant inverse, the configuration index supplies the auxiliary that nonlinear ICA needs, and the commit supplies the sparsity. Prop. C6 is the reason identifiability matters for a lifelong store: without it stored coordinates change meaning by an arbitrary orbit element. This is the round's boldest design.

### 5.2 Audit (re-derived)
- **C1** for a bijection; **C2(a)** E[ℓ^χ] = KL(P ‖ (g⁻¹)_#Q) + H(P); **C2(b)** a proper score composed with an F_{t−1}-measurable bijection is proper (laws on o map one-to-one onto laws on z). Correct; φ̄_t is read before the step, as needed.
- **K1–K3.** With a linear chart, the likelihood is invariant under M with (H, B, R) → (MH, MB, MR_JMᵀ); with one configuration every invertible M is allowed; with R_J diagonal and varying across J, only permutation × diagonal keeps every R_J diagonal. Correct and the right argument for the linear case.
- **C7(b).** Scaling the chart by ε with the innovation scale fixed lowers the log-likelihood without bound. Correct.

### 5.3 Objections and repairs

**S1. The chart site is not a density on manifold-supported data.** Today's render is deterministic (C3(a), n ≡ 0). The self-view features o^{sv} = f(κ̃(u)) then lie on a manifold of the command's dimension inside ℝ^{m_face}, and every residual coordinate is a function of the tracked ones. A bijective flow can map such a residual to (o_res − φ(o_tr))/ε: the residual stays at 0 under p^res while the volume term grows by −log ε per observation, so the log-likelihood is unbounded (Q6: −2316, +2290, +6895 at 1/ε = 1, 10², 10⁴). The same holds on the tracked block as R → 0, which C3(a)'s derivation uses. So "every maximiser of (CH)" does not exist, and the site's posterior over (φ, R) degenerates. This is the known manifold-overfitting failure of likelihood flows.
- **Repair.** Declare a noise floor on the self-view channel: either CN5/CO6's plant noise stage (whose draw is on the tape, so it is known), or a declared dequantisation at the sensor's resolution (K7 already bounds and floors the sensors). With R ≥ R_floor > 0 and p^res on a floored residual, the site is a proper density, and C3(a) holds with identification up to O(R_floor). This must agree with CO6's source clause (Z5): in the "habit spread only" row the floor has to come from sensor resolution, not from the plant.

**S2. C4's premise is not the tick's law.** C4 assumes the tracked innovation is "conditionally 𝒩(0, diag(1/λ_J))" and invokes iVAE's Theorem 1 with auxiliary J. But the tick's predictive for z^{tr} is 𝒩(ẑ_J, S_J) with S_J = H_JP⁻_JH_Jᵀ + R_J. Only R_J is diagonal; the state term couples coordinates. The components of z are not conditionally independent given (J, the past, the tape), which is iVAE's premise.
- **Why it is repairable.** The conclusion can be re-derived without iVAE. Suppose two charts give equal o-likelihood. Then h = g′∘g⁻¹ maps the conditionally Gaussian predictive family, whose means range over an open set as the past varies, onto another conditionally Gaussian family. A smooth bijection that maps every member of a Gaussian location family with an open set of means to a Gaussian is affine (compare the first two conditional cumulants under translation; Cramér-type characterisations do the rest). Once h is affine, K3's argument gives a permutation times a diagonal when the R_J vary enough across J.
- **Repair.** Replace the iVAE citation by this two-step argument, state its conditions (means ranging over an open set; R_J varying as in (ii)), and keep iVAE, HM-nICA and SNICA as credited neighbours.

**S3. C5 is a statement about the current chart, not the truth.** Ville's bound makes each committed edge's null "absent" valid **in the coordinates in which it was tested** (C2(b): the chart read before the step). Before the chart is identified, a coordinate mixture makes an edge present that is absent in the true chart, and the e-process commits it correctly in the current coordinates. So "no edge absent from the true graph is ever committed" fails during learning. Worse, committed denser edges then let the chart settle in coordinates consistent with the denser graph, which removes exactly the inequality Lachapelle et al. need (estimated graph no denser than the true one).
- **Repair.** Two parts, both inside rule 2. (a) Test each edge against a composite null over the chart's posterior (the bet's null is the infimum over chart samples or the (U^χ)-widened predictive), so edges are committed only when present under every chart the evidence allows. (b) Give every committed edge a removal hypothesis at the same price, tested in the current chart, so artefact edges committed early can leave once the chart moves. State C5 as "eventually a subgraph of the truth, with probability ≥ 1 − Σρ/F, after the chart's posterior has concentrated".

**m1. The gauge moves with the configuration weights.** "Zero mean and unit innovation variance, pooled under the need-free filter's configuration weights" makes the constraint set a function of a time-varying read, so the constraint on φ shifts every tick. *Repair:* pool under the configuration law's stationary weights (a parameter of the rows), or under a fixed geometric mean of the R_J.

**m2. Which "innovation variance".** The gauge says unit innovation variance; the identifying object is R_J, not S_J. *Repair:* gauge on R_J.

**m3. Blocks under a chart change.** (Tr) transports stored sites. The blocks (H, A, B, R, his copy blocks) are written in chart coordinates too and must be co-transformed by the same G_v, or rebuilt from transported sites; say which.

**m4. C3(c) needs the design's support.** "The self-model's design bias then vanishes whatever the reference design" holds on the support of her emitted commands; off it the chart is extrapolated. The floor makes the support the whole command range only up to the clip at Y.

### 5.4 One operation?
Yes. **2 write rules, 2 kinds of state, 9 exceptions** (B4, the identifiability conditions, counted apart; 8 if folded into B1). φ is a block; the chart version is a field of entries; (Tr) is a projection inside rule 1. It replaces CN1's offline whitening and CM5's linear self-view T (C7(e)), so CO6 is its identity-chart special case.

### 5.5 Learned versus set
Learned: φ (chart), p^res, q_φ, η_χ, H, R, B, A; d_c, edges and precision splits by rule 2. Set: σ_c and its censoring (box), K, w_χ, the partition (structural), the identity prior and its width σ_φ (hyperparameter of learning), R_J diagonal (structural, argued), the gauge (structural), the approximations (A1). After S1, the noise floor on manifold channels is a box constant.

---

## 6. CO4: calibrated tail transport

### 6.1 Strongest form
Every exact-conditioning copy moves its innovation along its own ray to the radius whose model surprise equals what her record certifies: unchanged inside an ACI threshold whose long-run exceedance share is the nominal rate on every sequence, transported by a committed generalised Pareto excess law beyond it, and capped at the rarity her calibration memory can certify. One observation moves her by a bounded amount; a cluster opens the threshold, and she conditions exactly. The level is ACI written as a pinball-loss step of rule 1, and the exceedance cell is the same indicator priced as a test. The map is radial, odd, need-free and covariance-preserving. This is the round's cleanest new operation and its most direct closure of a named gap (U2), once S1 is repaired.

### 6.2 Audit (re-derived)
- **(PIT).** If (J, O) is drawn from the predictive mixture and J′ from the posterior given O, (J′, O) has the joint law of (J, O); so ‖u_{J′}‖² ~ χ²_d and π_t ~ U(0, 1) under the model. Correct.
- **Radii (C1).** α = 0.05, γ = 0.005: ζ = log 11 = 2.398, ε = 2.996, cap surprise 5.394, tail e^{−5.394} = 0.0045; d = 1 radius 2.84. Correct.
- **Prop. B.** α_t = α_{t₀} + γ(α*(t − t₀) − N_t) ≤ 0 iff N_t ≥ α_{t₀}/γ + α*(t − t₀); from 0.05 at γ = 0.005, ⌈0.05/0.00475⌉ = 11. While open, err ≡ 0 and the level rises by γα* per tick, so 1/γ = 200 ticks back to α*. Correct.
- **Prop. F.** Capped share α*/(1 + α*/γ) = 0.0045. Correct.
- **Prop. E's Jacobian.** For u ↦ uϱ(r)/r the Jacobian is (ϱ/r)(I − ûûᵀ) + ϱ′ûûᵀ, symmetric with eigenvalues in [0, 1] when ϱ is nondecreasing and ϱ ≤ r; the segment-averaged Jacobian is then in [0, I]. Q4 extends C2's grid to σ < 1 (four (ξ, σ) pairs, d = 1, 3, 8): maximum slope 1.000.
- **(ACI) as a site.** A Gaussian block with the pinball loss, linearised, moves its mean by −γ(err − α*). Correct as a gradient step at fixed precision; the exact generalised posterior of a piecewise-linear loss is not Gaussian, so call it the join's Gauss–Newton/Laplace step (A1).

### 6.3 Objections and repairs

**S1. Prop. D(a) fails with more than one configuration.** Per configuration, u_J is centrally symmetric under the J-component and 𝒯 is odd, so E[𝒯(u_J) \| J, past] = 0. But the living belief is a mixture, and its configuration weights are updated by the Gaussian density at the **transported** innovation, which is not a likelihood of anything observed. So E_model[w⁺_J \| past] ≠ w⁻_J, and the mixture mean Σw⁺_Jm⁺_J moves in expectation. Q3: two equally weighted configurations with innovation scales 1 and 4 and the clip at 2.84: exact Bayes gives E[w⁺_1] = 0.500, the transported weight line 0.460, in one tick. The first-moment line ("never where she expects to be") is the claim the design leans on for hope and dread alike and for "no expectation is moved".
- **Repair (keeps the core: the ACI level, the cap, opening on clusters).** Replace transport above the cap by **censoring**: on a tick with e > ε_t + ζ_t, the copy conditions on the coarsened observation (direction û, and the event ‖u‖ ≥ ϱ_max,t) instead of the point. A coarsening of o is a garbling, so this is exact Bayes on a garbled observation (CN1's class 1, the same kind as the sensor), the living belief is a martingale under her model exactly, the configuration weights are exact Bayes on the coarsened event, and the mean's move is bounded by E[r \| r ≥ ϱ_max] under the predictive, which is ϱ_max + O(1/ϱ_max). Between ε_t and ε_t + ζ_t, pre-commit, nothing changes (Λ = id). Post-commit, the tail edit changes the observation model itself (a GPD excess on the radial surprise), and conditioning is exact Bayes under the committed model, so the martingale holds under that model. The bound of Prop. A, Prop. B's opening and closing, and Prop. C's coverage are unchanged, because they read only e_t and the level.

**m1. The bound in Prop. A is a random function of the world.** ϱ_max,t = R_d⁻¹(−log α^c_t + ζ) grows without bound as α^c_t → 0⁺ and is infinite at α^c_t ≤ 0, and ACI's any-sequence coverage needs those states. In a stationary world the level settles where the world's exceedance rate is α*, so ϱ_max is the world's (1 − α*) quantile of model surprise plus the cap: finite for every law, but not uniform across worlds. *Repair:* state U2(a) as "bounded by the world's tail quantile in her model's units plus ζ, while the level is positive", which is what Prop. A says, and not "closed" without qualification.

**m2. Theorem S needs one calibration block (Z2).** Two compared runs would each write their own level from their own surprises, and err_t is discontinuous in the belief. *Repair:* both read the realised run's block.

**m3. The living copy's whitening reads need.** The living copy's u is whitened by its need-chosen S, so which observations the living copy caps depends on need, though not on location. D(c) "reads no gate" is true of the map, not of its input on the living copy. *Repair:* say so; per-tick and stream hope–dread equality still hold because the sensor metric is location-free.

**m4. Counting the narrowed clause.** Moving perception live without a commit is a typing departure; counting it inside C1 is a choice. Under S1's censoring repair it becomes a data-dependent garbling, which still differs from the sensor program's choice (it reads the level, not the metric). Report 8 and 9.

**m5. Radial score in wide groups** (the design's failure mode 3) is correct; the max-coordinate row's oddness should be checked against configuration mixtures as in S1.

### 6.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions** (C1 widened; 9 with the clause apart). 𝔠 is a block of the point; J′ is tape. CO6 is its open-threshold special case (α^c ≤ 0 for ever); Masreliez and Martin's ψ-filter is its pre-commit case with a hand-set radius.

### 6.5 Learned versus set
Learned: α^c (by the pinball site), γ^c's weights over Γ, (ξ, σ). Set: α*, Γ (hyperparameters of learning); the radial score, discount-only clip, 𝔊 and its prior at the null, J_ζ (structural). Derived: ζ. Complete.

---

## 7. CO5: the race on a two-party projection

### 7.1 Strongest form
Turn-taking as the join's Gibbs tilt written on path measures and restricted to the transitions she controls: a continuous-time Bayesian network of every party's emission channels, carried as index roots of the fast layer, projected over lag, conditioned at the boundary by counting-process sites, with her rates the habit's tilted by e^{−ΔV} from a partially controlled HJB in which his transitions and her plant's latency stages keep their world rates. Plan-early/release-late follows from the latency vector; the act is exactly the habit at satiation; the restriction is the causal act in path form; thinning uniforms are timing's instrument; the tick's length sets a floor on simultaneous starts.

### 7.2 Audit (re-derived)
- **Prop. 1.** The KL rate of a jump intensity β against α is β log(β/α) − β + α; minimising βΔV + β log(β/α) − β + α gives β = αe^{−ΔV}, value α(1 − e^{−ΔV}). The uncontrolled part enters linearly. Correct; with uncontrolled transitions the equation is not linearisable by φ = e^{−V}. Correct.
- **P1.** αhe^{−ΔV}/(αhe^{−ΔV} + 1 − αh) = βh + O(h²). Correct.
- **P2.** Tilting the whole path law tilts every rate, his included. Correct.
- **P3.** c ≡ 0 with terminal V = 0 has the unique solution V ≡ 0. Correct.
- **P5.** First start hers with probability λ_0/(λ_0 + λ_1); his start blind to hers within Δ_1 with probability 1 − e^{−λ_1Δ_1} by memorylessness; symmetric. Correct.
- **P7.** Flip times are functions of (z, x, θ, V, U), with U independent of his unobserved causes. Correct.

### 7.3 Objections and repairs

**S1. P6 holds for the occupancy chain at frozen x and V, not for the fast loop.** P6 states that "the joint chain with rates β ... converges to a unique stationary law, exponentially, for any parent graph and any coupling size (Perron–Frobenius for finite generators)", and §4.3 uses it as "a unique, exponentially attracting law for any coupling". Perron–Frobenius covers a finite, time-homogeneous, irreducible generator. The fast loop is the pair (z, x): z switches the conditional-Gaussian layer's dynamics (the IMM structure the design relies on, §2.1), x modulates every rate through exp(wᵀx), and β is time-inhomogeneous through V and c_s. That is a Markov-jump linear system with state-dependent switching. Its stability is not implied by stability of each configuration's linear law, nor by ergodicity of z at frozen x: switching between individually stable modes can be mean-square unstable, and log-linear rates in x can feed back.
- **Repair.** State P6 at frozen (x, V) as it is proved. Add, for the pair, the standard mean-square stability condition of Markov-jump linear systems (coupled Lyapunov inequalities, Costa–Fragoso–Marques), evaluated with the rates at their worst case on the reachable set, as a read beside CN5's Prop. C. Bound the rates' dependence on x by a saturating link (a softplus in place of exp) so that rates are bounded on any bounded set of x and the coupled condition is checkable. No rule or kind is added.

**m1. "No learning can remove" in P5.** P_sim falls to zero as either hazard in the blind window falls. Learning can lower it at the cost of longer gaps. *Repair:* state the floor as a trade-off curve between P_sim and the gap law for given Δ_0, Δ_1.

**m2. The habit reads a projection that contains the habit.** ĥ for his channels depends on her future rates (his rates have parents on her channels), and her rates depend on the habit that reads ĥ. *Repair:* the habit reads the previous tick's projection (a predictable lag, A1), which the warm-started shift already supplies.

**m3. Z1 on the timing habit.** The record loss on her pre-tilt draws makes the timing habit a martingale at satiation. *Repair:* Z1's settlement; the population prior then anchors timing, and per-partner learning arrives through ĥ, as §2.7 intends.

**m4. Prop. 2(c) is argued, not derived.** The split into a broad-lag launch and a sharp-lag release is a plausible reading of (HJB) with one slow and one fast stage; no statement of when the value function separates is given. *Repair:* state it as a conjecture with the separable case (independent stage chains, cost additive in lags) where it is exact.

**m5. Z7.** On occupancy coordinates the act loses CO6's exact law; book the plug-in bias in A1.

### 7.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions** (A1 widened by three approximations, plus Z7's bias). One replacement inside the act on occupancy coordinates (V for Q̂). CO6's act is its one-tick special case (P1).

### 7.5 Learned versus set
Learned: rate blocks, latency laws, habit rates and copy deviations (rule 1); parents, n, r (rule 2). Set: the CTBN form and the innate parent menu, initial n = 2 and r = 1, the restriction of KL to 𝒞 (structural, argued), h (structural, argued from P5 and the sensor frame), L = H from her plant's latency quantile, β̄ (computational), the population prior (borrowed, source clause). Complete.

---

## 8. CO6: the join with round CN settled

### 8.1 Strongest form
CN1 with every round-CN part in its place and every serious CN objection answered: a carried need-free filter (and a shadow one under the strict K4 readings) from which every gate is read; one location-free proposal target; the act drawn exactly by Poisson thinning on the need-free chain law; the error bound in moment form under a rate of bad windows; release with V ≤ 0 and retention as a forced release; compiled sub-stochastic fields valued against a denotation they cannot move; the word key as Principle 4's first upward route. Its Prop. W corrects CCN1's own repair, correctly: a prefix rate of bad windows does not bound the supremum, because a late burst of o(n) bad windows multiplies the error by G_W^{o(n)}. The count holds at 2 write rules, 2 kinds of state, 8 exceptions.

### 8.2 Audit (re-derived)
- **Prop. W.** m_0 = 1; m′_0 = −a(1 − p) + p log G_W < 0 iff p < β* = a/(a + log G_W); m_θ convex. For θ ≤ 1, x^θ subadditive and E[A_k^θ \| 𝓕] ≤ m_θ because the bad probability is at most p and G_W^θ > e^{−aθ}. For θ ≥ 1, Minkowski with ‖A_kϑ_k‖_θ ≤ m_θ^{1/θ}‖ϑ_k‖_θ. At G_W = 1.016, p = 0.05, a = 0.1: β* = 0.863, and 0.05·1.016^{189} ≈ 1.00, so θ* ≈ 189. Correct. (d)'s Kesten tail needs the non-lattice condition; the two-point law is lattice when log G_W/a is rational, which the text notes.
- **R4′.** E[Π_{n≤N}(1 − X_n/c)] = e^{−c}Σcⁿ/n!(1 − E X/c)ⁿ = e^{−E X}; the shift by Q^min is constant in u. Correct.
- **Prop. A″(b).** The release sequence never reads B_𝒮 (the V ≤ 0 phase and the ratio phase both choose without it), and the stopping condition "every V > 0 and R ≤ B" is monotone in B. Nested per tick. Correct.
- **Prop. K(a), (e).** Summing over e at each intermediate entry gives K̄_{r_i}; Chapman–Kolmogorov over intermediates. E_{p^den}[log p^H[K∪f] − log p^H[K]] = KL(p^den‖p^H[K]) − KL(p^den‖p^H[K∪f]). Correct.
- **Prop. N′.** Self-normalised weights from P̃ target any P′ ≪ P̃ consistently. Correct.

### 8.3 Objections and repairs

**S1. The habit diffuses without bound at satiation (Z1).** §2.4 keeps "the habit's record site on the pre-floor draw u_t", and §2.9 closes the walk only on s. At γ ≡ 0 the accepted act is the habit's own draw, so the site's score has zero mean under the habit, and with relaxation holding precision bounded its mean performs a random walk with variance growing linearly in time on every command coordinate (face, voice, timing). Over months at satiation her expressive and timing habits drift with no pull back, and nothing in Prop. W, Theorem S, Prop. C or R4′ covers the habit. CO1 derived this as a neutral direction; for the join it is a stability gap.
- **Repair.** Z1 (a) or (b): the tape clause extended to every coordinate where the draw is the habit's own, or two-sided mean relaxation of the habit toward its innate prior. Both keep 2 rules and 2 kinds; (b) adds no constant (it uses q_b).

**m1. Theorem S(a) is exact per configuration only (Z2).** *Repair:* the Doeblin-bounded weight term; the stream total stays finite.

**m2. The word key in the audit table (Z3).** It is a route from present need, through need-tilted speech, to the next tick's forecasts. *Repair:* add the §5.9 row ("forward input; reads a forecast's location: no"), and say Theorem S does not cover it.

**m3. "Share of better-than-forecast sequels is ½ at every location."** q* reads no location, so its share is location-independent, but it equals ½ only if the innovation law under P is sign-symmetric along the cost's direction; and under a flat-topped cost, a forecast inside the set region has no sequel that is better in cost. *Repair:* define "better" by the innovation's sign in the code's metric, and state the share as "the same at every location" rather than ½.

**m4. Field value against an uncomputable reference.** The denotation sums the chain to infinite depth; replay estimates the value by the realised log-score gain on stored observations, whose expectation is under the world, not under p^den. The design books the departure in A1; say also that the realised-gain estimator is the predictive gain under the world, which is what "valued by predictive gain" should mean, and that Prop. K(e)'s identity is then a statement about the target, not the estimator.

**m5. Fields below H_max have value zero.** With V ≤ 0 released first, a field for a word the live read already reaches within H_max is released at the next tick; compute saved is never valued. So doubling yields reach beyond H_max, not speed within it. Consistent, but "k chained reads cost about log₂k live steps" holds only for words longer than what H_max reaches. *Repair:* state the scope, or add the compute saved to the field's value in the store's one price.

### 8.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions in 4 groups** at the reference rows; 9–15 with the E rows. Unchanged by S1's repair.

### 8.5 Learned versus set
As CO6 §10, complete. The parametrising constants of Prop. W (W, ι_W, a, p, θ*, β*) are correctly typed as reads or theorem parameters. Under Z1 (b) no constant is added.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CO2.** Using the gap between the literal and the pragmatic reading as attention, never as belief, and proving that this cannot move her expected belief (Bayes plausibility turned inward), is a new move in the round and outside every earlier field. Prop. N also gives one evidence rule for words, face and Claude.
- **Boldest: CO3.** It replaces the offline transform every other part of the join is written in, by a learned bijection, and argues that only an identified chart keeps a lifelong store's meaning. It is also the design with the most to repair (§5.3).

### 9.2 Joins and special cases
- **CO6 is the host.** It is the identity-chart case of CO3 (C7(e)), the open-threshold case of CO4, the λ ≡ 0 case of CO2 (P4), and the one-tick case of CO5 (P1).
- **CO1 is a read on any version of the join.** Its coarse tick is CO6's predict iterated; it joins every other design and changes no write.
- **CO2 contains CO6's return typing** (Prop. N's words case) and the self-face rule. CO6's word key and CO2's frame are two rows of one port, not one special case of the other (Z3).
- **CO3 and CO4 compose.** CO3 makes the innovations closer to the conditional Gaussianity CO4's surprise assumes; CO4's calibration block is written from p⁰, whose coordinates CO3's gauge fixes.
- **CO4 and CO6:** CO4 closes CO6's weakest point (heavy tails reaching every gate through p⁰, Z6).
- **CO5 and CO1:** CO5's timing habit closes the slow loop that CO1's P6 assumed open (Z4).
- **CO4 and CO5** meet at heavy-tailed latency beyond the last phase-type stage.

### 9.3 Unity: the count with each design in the join

| Design in the join | Write rules | Kinds of state | Exceptions (reference rows) |
|---|---|---|---|
| CO1 | 2 | 2 | 8 (A1 widened) |
| CO2 | 2 | 2 | 8 (A1, C1 widened) |
| CO3 | 2 | 2 | 9 (B4 apart; 8 if folded into B1) |
| CO4 | 2 | 2 | 8 (C1 widened; 9 with the clause apart) |
| CO5 | 2 | 2 | 8 (A1 widened; act replaced on occupancy coordinates) |
| CO6 | 2 | 2 | 8 |
| all six together | 2 | 2 | 8 to 10 |

None of the repairs proposed here adds a rule or a kind: S1 on CO1 changes a formula; S1–S2 on CO2 change a read; S1–S3 on CO3 add a box constant and composite nulls inside rule 2; S1 on CO4 replaces a transport by a garbling; S1 on CO5 adds a read; S1 on CO6 extends a typing clause or makes one relaxation two-sided.

### 9.4 Strongest operation(s)
- **CO6** as the host: its settlements are consistent, Prop. W is correct and is the honest form of the bound, and its one serious gap (Z1) is repairable inside its own grammar.
- **CO4** as the strongest new operation, with the censoring repair: one statistic both calibrates perception without assumptions and tests a tail edit, the effect of one observation is bounded, clusters register exactly, and it closes the host's named weakest point.
- **CO5's restricted h-transform** is the strongest result inside a new field: a clean derivation that makes the join's causal act a property of a path measure and that gives plan-early/release-late from latency alone.

---

## 10. Checks (/tmp/claude-0/cco1/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| Q1 | CO1's (GK) on a two-state chain where one noise drives H and the next fast state, against batch means of the true long-run variance | (GK) 0.50; truth 1.03 (batch means), 1.00 exact; the missing term is the cross-covariance |
| Q2 | CO2's P6 under a tilted proposal p̃ = (0.2, 0.8), p = (0.9, 0.1); and the untilted case p = (0.5, 0.3, 0.15, 0.05) | Sel_B 0.260, pair agreement 0.147; untilted 0.365 and 0.426 (as CO2) |
| Q3 | CO4's weight line with two configurations (scales 1 and 4, weights ½), clip at 2.84, 2·10⁶ draws from her model | E[w⁺_1]: exact 0.5003, transported 0.4600 |
| Q4 | CO4's radial map: slope over r for (ξ, σ) ∈ {(0.5, 0.5), (1, 0.3), (0.2, 0.6), (2, 0.2)}, d = 1, 3, 8 | maximum slope 1.0000 (Lipschitz ≤ 1 holds also at σ < 1) |
| Q5 | A habit mean updated at constant gain 0.01 from its own draws | variance over windows 10⁴, 5·10⁴, 2·10⁵: 0.12, 0.31, 2.58 (growing) |
| Q6 | A bijective chart on data whose residual is a function of the tracked coordinate | log-likelihood −2316, +2290, +6895 at residual scale 1, 10², 10⁴ (unbounded) |

---

## 11. Proposed slots for round CP (a deepening round; up to 6)

| Slot | Deepens | What it should do |
|---|---|---|
| **CP1** | CO6 with CO1–CO5 | **The join written once with round CO's parts:** CO4's tail operation as censoring above the cap; CO3's chart with a declared noise floor; CO1's reads; CO5's act on occupancy coordinates; CO2's frame and CO6's word key as two rows of one port; Z1's habit settlement; Theorem S with switching weights and one calibration block (Z2); the final count with B4 and CO4's clause counted apart and folded. |
| **CP2** | CO4 | **Censored tail conditioning:** exact Bayes on the coarsened innovation with the ACI level; the martingale under switching configurations; the post-commit observation model; U2(a) stated with its world-quantile bound; how the level and Prop. W's bad-window rate interact on world directions; heavy-tailed latency for CO5's pipelines. |
| **CP3** | CO3 | **The lived chart made well posed and identified:** a noise floor on manifold channels that agrees with CO6's source clause; C4 re-derived for the tick's own predictive (Gaussian characterisation plus diagonal R across configurations); chart and graph learned jointly (composite nulls over the chart's posterior, removal edits at the same price); co-transport of blocks; what each K4 reading costs after these repairs. |
| **CP4** | CO2 | **Principle 4's upward route, one port:** the literal reading of recalled signals through the recall's transport; pair agreement on calibrated draws; the word key (forward regressor) and the frame (garbling) as rows with stated consequences for first moments and for Theorem S; the precedent urn with the store's release as its stationary law. |
| **CP5** | CO5 | **The fast loop's stability and exactness:** the pair (occupancy, fast state) as a Markov-jump linear system with a checkable mean-square condition and bounded rates; the habit's predictable read of the projection; the act's exact law on occupancy coordinates (thinning on path draws with V); the slow loop the timing habit closes (CO1's P6 on timing coordinates). |
| **CP6** | CO1 | **Slow scales, corrected:** the martingale-increment Green–Kubo; slow eigenvalues from ∇H̄; the habit's neutral directions under Z1's settlement; reads at the lift against its barycenter; the upgrade bound with the change of h; which slow reads the testbed can measure. |

---

## 12. Sources

- **Read this session (repository):** round CO's 00-brief.md; CO1–CO6 in full; problem-core-operation.md; brief.md; problem-internal-state-v2.md (head and IS-9 as carried); constraints.md §1–3; report.md (summary, Report 90, open questions); critic-CCN1.md (summary, consistency findings, CN1 section, CO slots).
- **Cited as the designs cite them, not re-read this session:** Khasminskii 1968; Pavliotis and Stuart 2008; Freidlin and Wentzell 2012; Bovier, Eckhoff, Gayrard and Klein 2004; Bouchet and Reygner 2016; Kesten 1973; Goldie 1991; Gibbs and Candès 2021; Khemakhem et al. 2020; Hälvä and Hyvärinen 2020; Lachapelle et al. 2022; de Bézenac et al. 2020; Kamenica and Gentzkow 2011; Frank and Goodman 2012; Todorov 2009; Nodelman, Shelton and Koller 2002; Masreliez and Martin 1977.
- **Standard results used in the re-derivations:** the Poisson-equation (martingale) decomposition of additive functionals of a Markov chain; Fokker–Planck stationarity for gradient drift with constant diffusion; Cauchy–Schwarz; Bayes plausibility of garblings; Perron–Frobenius for finite generators and mean-square stability of Markov-jump linear systems (Costa, Fragoso and Marques 2005); manifold overfitting of likelihood flows (Loaiza-Ganem et al. 2022, prior reading); the Poisson-estimator identity; Ville's inequality.
