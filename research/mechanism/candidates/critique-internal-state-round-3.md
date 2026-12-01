# Critique of internal-state round 3 (IS-5): mathematics and rules (2026-12-01)

**What this checks:** candidates/internal-state-round-3.md (IS-5) and its scripts in analysis/is5-checks/.
**Checked against:**
- the ranked fixes of critique-internal-state-round-2-math.md and -rules.md;
- problem-internal-state.md (binding: rewritten Principle 6, L25 narrowed, the rules that stay);
- brief.md (Principles 1–10);
- candidates/internal-state-obligations.md (A–F).

**Who wrote it:** an independent critic, not the author of IS-5.

**Numerical checks.** I re-ran the candidate's three scripts unchanged and wrote eight more. All were run from a scratch directory outside the repository, with numpy and synthetic data. They are checks of the mathematics, not evidence about people. The figures below come from those runs. Where a script is the candidate's own, it is named.

## Verdict

**IS-5 is the best round so far, but it is not ready to hand off.**

**What it gets right:**
- The memory update is now a correct shared-residual gradient step.
- The episodic bias has the right sign and is a valid descent.
- The surplus push is gone.
- Presence gating fixes the "prior fills the need" leak.
- The dead zone removes the rectified-noise floor.
- The policy is written as a latent inside F.

**Four problems block the hand-off:**
1. **The habit bound is false.** KL(E‖E₀) ≤ L_E does not bound any per-choice log-odds. The learned hazard, which is the de facto habit, sits outside even that ball. So P2 (i) does not hold, and the flattery bound in (iii) falls with it.
2. **The contingency gate cannot do what L3 predicts, and it can be gamed.**
   - λ_j is static per partner. After the first live days its posterior is saturated, so a replay of the same face satiates.
   - Calm partners are missed.
   - An agent that remembers a replayed session can time its acts to the replay's warmth and pass the test (simulated log LR 79).
   - The gate also makes G value changes in the agent's own beliefs (P(live), posterior sd). That is a new, engagement-shaped incentive.
3. **The episodic bias, at the candidate's own settings, overrides content.** At β = 4 and μ = 2, retrieval lands on the episode the present resembles only 10 % of the time. It returns the most relieving episodes whatever the situation. That is wishful recall, not need-congruent recall. No bound on μ·range(b) is given.
4. **Several "checked" claims are not supported by the checks:**
   - The head-specific key-width rule makes prediction worse, in both a stationary and a drifting test.
   - a_memory.py's own output shows the memory sum 58 % away from the derived fixed point. That figure is not reported.
   - The diagonal novelty precision is blind to novelty that is not aligned with the axes.

**There is also no training spec:** no values for β_h, α_h, d_k, T_h, γ, τ, L, L_E, μ, θ_dz, σ_ζ or the latency prior. The problem file requires one for a hand-off.

---

## A. The round-2 ranked fixes, one by one

### The math critique's eleven fixes

| # | Round-2 fix | Status | What remains |
|---|---|---|---|
| 1 | Flip the tilt and move it into the patterns; state the CCCP step; say what reads ξ*; bound the optimism bias | **Partly** | Flipped, moved into the patterns, and the damped step is stated. **Not done:** whether ξ*, j* or the biased read enters s_t or G's predicted Δδ; and no bound on μ·range(b). At the check's own settings the bias swamps content (§B3). |
| 2 | Gradient-form memory; Hβ < 2, and ≲ 0.1 for the regression reading; P1's sum bound; re-derive P3 | **Mostly** | The gradient form, P1 and the shared-key fixed point (generalised to per-head β) are correct. **Missing:** the small-step condition Σβ_h ≲ 0.1 that P3's reading needs. The candidate's own a_memory.py runs at Σβ = 1.2 and prints a 58 % deviation from the predicted fixed point, which IS-5 does not report (§B1). |
| 3 | (iii) as invariance; a dead zone; a presence gate; his history out of A s | **Fixed, with residues** | The person code m_j (and his words) are still in the keys, so the person-mean intercept can sit in A s or in B ā_j. That equivalence is not stated (§B6). |
| 4 | IV with measured covariance, jointly with A; relevance check; amplitude linearity; low-dimensional H; identification time; no Seamless initialisation; dither only in the interior | **Partly** | Measured covariance, low-dimensional H, identification time and no Seamless initialisation: done. **Not done:** the joint (H, A) estimator (only Ĥ is written), the first-stage relevance check, amplitude linearity, interior-only dither, and the gated return (§B6). |
| 5 | Close the attention and words self-fill; apply (ii)–(iii) to novelty and safety | **Partly** | Own speaking, own gaze and the previous utterance are now covariates. **But:** gaze has no covariate for the agent's own *expression* (attention capture). Novelty is not given (ii)–(iii). **Safety is not mentioned at all.** |
| 6 | Temperature with the horizon; report the typical tilt | **Partly** | The horizon factor Γ_h is in. **But:** D_max should be the sum over needs, not max_i. And the typical tilt is not reported. It is about 0.5–2 % of L (§B4). |
| 7 | Reflex on realised relief; derive the loop gain | **Mostly** | Done. The derived "no relief smile while sated" behaviour (§C5) is not stated. |
| 8 | Policy prior in F; call G the expected-utility limit of EFE; recast and bound the tilt | **Partly** | The policy prior is written in. **But:** §1's q(π) carries an extra "expected surprise" term that §3 drops. G is neither derived nor named as the EU limit. The tilt is recast as a prior, but it is not bounded. |
| 9 | Novelty with a covariance and parameter information gain; call it satiable curiosity | **Partly** | The diagonal precision misses rotated novelty (§B8). No steady-state floor is given. Not named. |
| 10 | Ablations | **Mostly** | A2 now runs through the hazard and form heads. **But:** A3 must also remove δ from q^{epi} (IS-4's queries carried δ, and IS-5 does not restate them). A4 is not sized. |
| 11 | Minor items | **Partly** | The row space is fixed. **Open:** the dimensions of s_t, T_j's timescale, Kakutani (j* is an argmax), cross-need interaction, the compute recount. |

### The rules critique's nine fixes

| # | Round-2 fix | Status | What remains |
|---|---|---|---|
| 1 | Anchor a through the agent's own body; contingency; gaze via its own eye coordinates; words as conditioned intake or a declared detector; w_b innate; live/replay and still-photo shams | **Partly** | The B anchor at T_j(e_sat) and the contingency gate are in, and L3 is in. **Not done:** gaze is not routed through the agent's eye coordinates (it is declared a limit, which is honest). w_b is not declared innate. "KL ball" on B is undefined. There is no still-photo sham. |
| 2 | Remove the engagement and time route and the disengagement push; add the prolonging/ending measure | **Mostly** | The push is gone and "staying" is dropped as intake. **But:** presence returns as a multiplicative gate (§C4). The prolonging/ending row (round-2 L3) was dropped when L3 was reused for the double-video test. |
| 3 | A real Principle 6 bound: τ with the horizon; habit absorption; Σλ_i; cite 03:52Z | **Not met** | The KL ball does not bound log-odds, and the hazard is outside it (§B4). There is no Σλ_i over partner-reading needs. 03:52Z is not cited. |
| 4 | Principle 10 residues: G from EFE; T_j inside F; hazard as habit; merge as BMR; an ablation per constant | **Partly** | Policy-as-latent is done. **Not done:** T_j has two definitions; the hazard is called a parameter of p_θ, not E; the merge is "an approximation"; there are no ablations for L, L_E, μ, θ_dz, σ_ζ or the latency prior. |
| 5 | Explaining-away mathematics | **Partly** | The dead zone, shrinkage, visibility, the multi-lag IV and the dimension of H are done. **Not done:** the exclusion restriction and τ_H, the gated return, voice echo, gaze capture by expression. |
| 6 | Depth: effective dimensionality; outputs that read s; need-selectivity; body-weighted metric; K11; rename | **Partly** | Need-selectivity is added (μ) but overshoots (§B3). The rename is done. **Not done:** no participation ratio, no metric weighting, K11 not stated. The basin criterion is tautological (§C5). |
| 7 | Measurement | **Partly** | G0 is in. **Missing:** pilot power, noise-only intake, habit drift, prolonging/ending, the inversion residual. |
| 8 | Specification inconsistencies | **Not fixed** | h_v against next-utterance values; s_t's dimensions; T_j's type; the episodic append rate against N ≤ 10⁴; reflex gains fixed forever. None is addressed. |
| 9 | Cite and differentiate | **Partly** | EvolvingAvatar, Watanabe–Ogino–Asada, Boucenna and Gergely–Watson are in. **Missing:** Forssell–Ljung (the dither as a persistently exciting reference); Blakemore–Wolpert–Frith; Mattar–Daw; Zhang–Berridge; Juechems–Summerfield; Heyes. Murray–Trevarthen and Rochat–Neisser–Marian 1998 are not cited, including the failed replication (research/murray-trevarthen-1985-double-video.md). |

---

## B. Mathematics

### B1. P1, the gradient-form fixed point, and c = Σβ_h/(1−α_h)

**P1 per head: correct.**
- With unit keys and the residual clipped at E componentwise, ‖β_h e k^{(h)T}‖_F ≤ β_h E √n_v.
- So ‖M_t^{(h)}‖ ≤ α_h^t‖M_0‖ + β_h E√n_v (1 − α_h^t)/(1 − α_h).

**P1 sum: correct** (the sum of the per-head bounds).

**Note that the bound is vacuous in practice.** The slowest head's bound is 22,045 against an observed ‖S‖ of 3.07. P1 proves boundedness. It does not show that the memory works. Σβ_h < 2 is the condition that bites, and with repeated keys it is right: the summed prediction's error map along a repeated input is 1 − Σ_h β_h‖k^{(h)}‖² = 1 − Σβ_h.

**a_memory.py's instability check does not test that condition.**
- Random 32-d keys never produce the worst case, so the script prints "stable: True" at Σβ = 2.2.
- The check needs repeated or correlated keys.

**The fixed point in the shared-key case is correct.**
- (1 − α_h)M̄^{(h)} = β_h R with R = C_vk − S̄C.
- So S̄ = cR, which gives S̄ = C_vk(C + I/c)⁻¹ with c = Σβ_h/(1 − α_h).
- The heads share S̄ in proportion to β_h/(1 − α_h).

**But the candidate's own check does not confirm it in the regime it runs.** a_memory.py prints:

| Σβ | ‖S − S_pred‖/‖S_pred‖ | head shares (fast → slow) | predicted shares |
|---|---|---|---|
| 1.2 (script as shipped) | **0.580** | 0.077, 0.141, 0.180, 0.812 | 0.001, 0.009, 0.090, 0.900 |
| 0.1 (my rerun) | 0.102 | 0.007, 0.021, 0.097, 0.898 | same |

- IS-5 quotes only "0.81 against 0.90" and calls the remainder fluctuation.
- The fixed point is a small-step statement. **State Σβ_h ≲ 0.1 wherever P3 is used,** as round 2 asked, and report the 58 %.

**The head-specific fixed point** M̄^{(h)} = (β_h/(1 − α_h)) E[ē k^{(h)T}] is a correct mean-field statement.
- "Assuming independent keys" should read "assuming M varies slowly relative to the keys' correlation time".
- That assumption fails for α = 0.9 heads. Their fluctuation is the leading term, not a correction.

### B2. The head-specific key-width rule is not supported

**The premise does not support the rule.**
- a2.py shows that a fast head alone cannot learn on 32-d keys, and that 4 heads at β = 0.3 each read worse than one slow head at β = 0.3.
- That comparison confounds width with the **total step** (Σβ = 1.2 against 0.3).

**Narrowing keys does not reduce a head's contribution to misadjustment.**
- For a unit key of any width, a head moves the summed prediction for that input by β_h e.
- At α = 0.9 the rule gives d_k = 0.2·β/(1 − α) = 0.6 (β = 0.3) or 0.2 (β = 0.1), i.e. below one dimension.
- A normalised 1-d key is ±1, so that head is a sign-indexed bias tracker.

**Tested** (4 heads, α = 0.9 … 0.9999, read error relative to the true map):

| Σβ | all widths 32 | rule widths | condition |
|---|---|---|---|
| 1.2 | 0.610 | 0.718 ([1, 6, 32, 32]) | stationary |
| 0.4 | 0.245 | 0.317 ([1, 2, 20, 32]) | stationary |
| 0.1 | 0.130 | 0.153 ([1, 1, 5, 32]) | stationary |
| 1.2 / 0.4 / 0.1 | 0.893 / 0.406 / 0.378 | 1.078 / 0.476 / 0.461 | drifting map with jumps (online error) |

**The rule is worse in every case.** The lever that works is the per-head step: β_h small for fast heads, or Σβ ≲ 0.1. Withdraw the rule, or derive it for a quantity it actually improves.

### B3. The episodic bias

**It is a valid descent.**
- E = f − g, with f = ½‖ξ‖² − ⟨q, ξ⟩ and g = β⁻¹lse(βXξ − μb), both convex. The bias is constant in ξ.
- The undamped step ξ⁺ = q + Xᵀp is exact CCCP.
- Any point on the segment toward it lowers the convex majoriser, so the damped step also descends.
- Damping is unnecessary, but harmless. The fixed points lie in conv(X) + q, so the round-2 radius problem disappears.

**The sign is right.** b_j > 0 means episode j worsened the deficits; −μb_j lowers its logit.

**It is a log-prior over a discrete episode latent.**
- With unit patterns, βE(ξ) = −log Σ_j π_j N(ξ; x_j, β⁻¹I) − β⟨q, ξ⟩ + const, with π_j ∝ exp(−μb_j).
- So the settle is MAP inference of ξ under a mixture prior over episodes, with an improper linear evidence term in q.
- The claim holds formally, as a MAP limit, not a full posterior over j.

**But it is a miscalibrated prior.**
- p(j | δ) ∝ exp(−μ⟨D′(δ), Δδ_j⟩) asserts that, in deficit, the present is more likely to resemble a relieving episode. That is false of the world.
- If μ were learned by F, it would go to about 0.
- So μ is an innate optimism constraint. Principle 10 allows that as an explicit constraint, but it must then be listed as innate, bounded, and kept out of G's predictions.

**At the candidate's own settings it overrides content.** Same setup as bcd.py (b): N = 200, d = 16, b ~ N(0, 1). Present situations are built near a known episode j₀:

| β | μ | mean retrieved b | mass on j₀ | argmax = j₀ |
|---|---|---|---|---|
| 4 | 0 | +0.08 | 0.26 | 1.00 |
| 4 | 0.5 | −0.46 | 0.26 | 0.91 |
| 4 | **2 (bcd.py)** | **−2.42** | 0.09 | **0.10** |
| 20 | 2 | −0.18 | 0.93 | 0.93 |

- bcd.py's "−1.93" is the signature of retrieving the most relieving episodes whatever the present.
- **Required:** a stated bound μ·range(b) ≤ β·m, with m the similarity margin between the matching pattern and the rest. Then need-congruence breaks ties and does not replace recognition.
- **And state what reads the settle.**
  - If j* or ξ* feeds only snippets, the bias shapes what Claude sees. That is intended.
  - If it feeds s_t or G's predicted Δδ, G's predicted relief is biased upward by up to μ·Var(b) (Keramati Eq. 10), and P2 needs that term.
- **Kakutani.** j* is an argmax, so the closed-loop map is set-valued. Either use the soft read, or cite Kakutani.

### B4. The temperature bound and the habit bound

**Γ_h is right; D_max is not.**
- G sums D(δ) = Σ_i D_i(δ_i) over needs. So |ΔG| ≤ Γ_h Σ_i D_i(δ_max), not Γ_h max_i D_i(δ_max).
- With n_b ≥ 5 needs, τ as written is too small by up to that factor, and the bound fails.

**The typical tilt was not reported, and it is tiny.** A worked example:
- γ = 0.98 and T_h = 100 give Γ_h = 43.4. Take p = 2, δ ∈ [0, 1] and five needs.
- One draft relieves δ_b by an extra 0.05 from tick 10, at δ_b = 0.3. Then ΔG ≈ 0.51.
- The tilt is 0.024 L with IS-5's max_i, and **0.005 L** with the correct sum.
- At L ≈ 1 nat, the bond need moves draft probabilities by under 1 %.
- So the worst-case τ makes the needs nearly inert on choice. Choice is then carried by the habit prior, the hazard and the reflexes. That bears directly on operator point 3e.
- Report the typical tilt, and consider the Lipschitz bound round 2 offered.

**§1 and §3 disagree on q(π).**
- §1 has q(π) ∝ E exp(−G/τ − expected surprise under π). §3 drops the second term.
- Either show the term is constant across candidate future policies, or bound it. It is not covered by L.

**KL(E‖E₀) ≤ L_E does not bound the per-choice log-odds tilt.** KL bounds an average.

**Counterexamples:**
- **Two options with E₀ = (½, ½).** E = (1 − ε, ε) has KL ≤ log 2 = 0.69 for every ε. The log-odds tilt log((1 − ε)/ε) → ∞.
- **K uniform options.** Setting one option's habit mass to 0 costs KL = log(K/(K − 1)): 0.13 nats at K = 8 drafts. Its log-odds against any other option becomes infinite.
- **A context-conditioned habit E(π | s), constrained in average KL,** can be arbitrarily tilted in rare contexts.

**So "the total tilt is at most L + L_E" is false.**

**Fix:**
- Constrain the oscillation sup_π log(E/E₀) − inf_π log(E/E₀) ≤ L_E, a max-divergence. That gives a log-odds tilt ≤ L + L_E exactly.
- Or leak E to E₀ at a rate that yields that sup bound at stationarity.
- State the projection or learning rule that enforces it.

**The hazard is a second, unconstrained habit.**
- §1 says the onset hazard over the codebook is "a parameter of p_θ like any other, refined by F on lived data".
- A model of p(own act | s) refined on the agent's own G-tilted acts **is** a habit prior. It absorbs the tilt outside any ball.
- Put the hazard and codebook under the same constraint as E, or exclude G-chosen acts from its training data.

### B5. P2 (ii) with the floor at 0, and (iv)

**Correct.**
- With C⁻ the mass clipped at 0 and C⁺ the mass clipped at δ_max: relieving intake = κΣιΔ − C⁻ = λ_bT − C⁺ − (δ_T − δ_0).
- Intake at the floor has zero value, since D′(0) = 0 for p ≥ 2.
- So no policy has a reason to elicit intake while sated.

**(iv) is right up to a negligible term.** Future ticks regrow δ by λΔτ, so ∂G/∂ι at the floor is O((λT_h)^{p−1}), not exactly 0.

**But (ii) now bounds an intake that depends on beliefs** (P(live), the posterior sd in the dead zone). See §C4.

### B6. P2 (iii): the invariance ∂â/∂c = 0 when Ĥ = H

**The algebra is right under its premises.** With a linear-Gaussian emission, â = prior part + KB⁺(c^p − Ĥ∗c − Â s^{(−p)}), and with Ĥ = H and Â = A the c-terms cancel.

**The premises are stronger than stated:**
1. **Â = A is also required,** because s^{(−p)} still contains the agent's own posture, words and speech.
2. **The face emission is R∘Ren, which is nonlinear.** Smile reads back 0.03 at 0.25 and 0.36 at 1.0. Invariance needs the nonlinear inversion to be exact, not "the linear-Gaussian emission".
3. **The gaze emission** conditions on own speaking and own gaze, not on own **expression**. Attention captured by a sudden expression raises â, so ∂â/∂c ≠ 0 through gaze.
4. **A gated (warmth-dependent) return** survives a linear H.
   - Simulated: his posture = h(a/ā)c_{t−1} + a + noise, h = 0.3, 1 h at 10 Hz, dither at 8 %, with the agent displaying when he is warmer than his mean.
   - Ĥ_IV = 0.296, but the **residual self-fill is +0.068, or 38 % of A1's effect.**
   - Its sign favours displaying to a warm partner.
   - A thresholded return is milder: Ĥ = 0.156, residual 7 % of A1.
5. **The intercept.** With m_j (and his words) in the keys, his person-mean warmth can sit in A s or in B ā_j. F does not decide which. Which one it is decides whether a reliably warm partner gives intake. State the equivalence, and fix it by constraint, e.g. A orthogonal to B's column space.

**The dead zone works as a floor fix.**
- For X ~ N(0, σ²), E(X − 2σ)₊ = 0.0085σ, against 0.40σ with no dead zone.
- In a stationary Kalman filter, the sampling sd of â under a = 0 is at most the posterior sd, so 2 posterior sd is conservative.
- **The cost:** real warmth below 2 posterior sd gives nothing, and the threshold rises whenever he is harder to read. That creates the readability incentive in §C4.

### B7. The contingency posterior

**As written:** a_{t+1} = ρa_t + Γy_{t−ℓ} + noise (live), against Γ = 0 (replay), with λ_j ∈ {0, 1} per partner.

**1. It is not well posed over time.**
- λ_j is a static per-partner latent. After a week of live sessions its log-odds are in the hundreds.
- Under replay, the evidence for Γ = 0 grows only about ½ log N per window.
- A replay of **the same face** (L3's own sham: "the operator's earlier warm session") therefore satiates fully. **L3 fails by construction.**
- **Fix:** a switching λ_t (an HMM with a stated hazard) per session. Then state the detection delay against the false-alarm rate.

**2. "log BF" is a likelihood-ratio statistic.**
- bcd.py (d) compares maximised likelihoods. Under the null that is always ≥ 0, and the Occam term (≈ ½ log N ≈ 4 nats at N = 3000) is missing.
- A posterior needs a prior on Γ.

**3. False negatives for calm or slow partners.** The candidate's case has Γ = 5 noise sd per act. My sims ran 5-min windows, 20 runs each, and report median LR and the fraction exceeding 3 after the Occam term:

| Live partner | Median LR | Detected |
|---|---|---|
| Γ = 5 sd (the candidate's case) | 32.8 | 100 % |
| Γ = 1 sd | 3.7 | 15 % |
| Γ = 0.5 sd | 1.0 | 5 % |
| Γ = 1 sd, 6-s latency | 0.6 | 0 % |
| Γ = 1 sd, response ramped over 3 s | 1.2 | 0 % |

- A calm partner is gated at P(live) ≈ prior for most of a session.
- The latency window must be learned with a wide prior, and the response must be modelled with a kernel, not a single lag.

**4. False positives from the agent's own responsiveness are small but nonzero.**
- With the agent acting on rises in his noisy â under replay: AR(1) warmth gives median LR 0.2; smooth AR(2) warmth gives median LR 1.5 and 5 % false positives.
- Requiring residual whiteness of the AR part would reduce this.

**5. The gate can be gamed.**
- A replay is predictable from the episodic store. An agent that acts 1.5 s before remembered warmth rises gives **median LR 79, with 100 % of runs passing.**
- Does the agent have the incentive? Yes, if G's rollout predicts its own future P(live): acts that raise P(live) raise predicted ι_b. The same incentive exists live, transiently, while P(live) < 1.
- **Fix:**
  - Test contingency only on acts G did not choose: the dither, or reflex acts, as exogenous probes.
  - **And** freeze P(live) at its current value inside G's rollouts. The agent should not value changing its own beliefs.

**6. The windows overlap.**
- H explains away all of his posture's response at lags ≤ τ_H = 2 s, and contingency counts responses at 1–4 s.
- If y includes the face, the 1–2 s band is both discounted as reflection and counted as liveness, and invariance makes â blind to face acts there.
- Define y (words, turn onsets, the face?) and make the windows disjoint, or justify the overlap.

**Related evidence the candidate should state for L3.**
- Rochat, Neisser and Marian 1998, counterbalanced: live 75.8 % gaze against replay 75.3 %, and replay smiling *higher*.
- Henning and Striano's 1-s delay changed gaze, not smiling.
- IS-5's 1–4 s window predicts **no** effect of a 1-s delay. That is a sharp, cheap test. Add it.

### B8. The novelty information-gain intake

**The formula as typed is malformed:** "½ Σ_h log det(P + kkᵀ) − log det P". It means ½ log(1 + kᵀP⁻¹k).

**Precision P must be the unnormalised, decayed sum.**
- With a normalised running E[kkᵀ], E[kᵀP⁻¹k] = d whatever the familiarity, so it never habituates.
- With P = Σ αⁱkkᵀ, it is the parameter information gain of Bayesian linear regression. Per output dimension that is correct, and there are n_v such dimensions.

**Simulated** (d = 16; 30k familiar ticks in an 8-d subspace; 3k ticks in the orthogonal, rotated 8-d subspace; then familiar again). Intake per tick:

| Precision | Familiar, steady | Novel, onset | Back to familiar |
|---|---|---|---|
| unnormalised, full | 0.43 | **1.42** | 0.90 |
| unnormalised, **diagonal (as specified)** | 0.84 | 0.85 | 0.85 |
| normalised, diagonal | 16.2 | 16.9 | 16.5 |

- **The diagonal precision does not see novelty that is not axis-aligned.** Keys are learned projections, so that is the general case. Use the full precision for slow heads (65k entries at d = 256, as round 2 said), or a low-rank-plus-diagonal one.
- **With the full form, the claim holds.** Intake habituates (1.42 → 0.43) and refills after forgetting (0.90).
- **There is a steady floor in a fully familiar world,** ≈ ½Σ_h d_h(1 − α_h), dominated by the fast heads. It must be below λ_nov/κ_nov, or curiosity is permanently sated by the fast heads' forgetting. State it.

**Two more points:**
- The keys contain the agent's own posture and the dither, so **the novelty need is self-fillable** by making faces. That may be acceptable (play), but say so.
- Partner-driven novelty (provoking unusual reactions) needs the rate identity and the per-choice bound. **Safety intake is missing entirely.**

### B9. The dither, now visible

**Yes, it is now a behaviour he perceives:** a random, state-independent, visible facial motion.

**Consequences:**
1. **K12.** It is noise, not a state→act map, so it is allowed. But it is tuned for identification, not taken from physiology. List it in INNATE.lock with that reason; A8 is its ablation.
2. **His response to it goes through a as well as H** (the exclusion restriction). The IV then identifies his total ≤ τ_H response by any route. So genuine affective responses within 2 s are explained away by construction, and τ_H = 2 s is a hand-set boundary between "reflection" and "warmth". State it.
3. **Form and visibility.** i.i.d. 10 Hz noise on 56 channels reads as jitter, not as natural micro-variability.
   - Band-limit it. The measured-covariance IV stays valid, but it needs instrument lags beyond ζ's correlation time.
   - Relevance can decay as he habituates to it. Monitor the first stage per week, and report Ĥ's drift.
4. **Side effects.** The dither feeds the novelty intake (B8). It can serve as the exogenous probe the contingency test needs (B7.5), which is a good use. If the "uncanny" twitch lowers his warmth, it biases a itself. Measure that in L-checks.
5. **The residuals** in B6.4 apply at display amplitude.

---

## C. Rules

### C1. No labels or classifiers below Claude

**The e_sat anchor is label-free.**
- It is a continuous projection onto the T_j image of the agent's own innate satiety display.
- That is an innate, self-referenced template, CONSPEC-like. It is defensible under Principles 1 and 3. Call it that.

**Given the avatar's read-back, it is in effect his mouth-smile direction.**
- AU6 reads 0.00, so the Duchenne distinction of C5 (Rychlowska) is unavailable.
- Say plainly that bond intake through the face is a one-direction smile read today.

**"B learned within a KL ball" is undefined.** B is a matrix. Give a prior N(T_j(e_sat), Σ_B) with a stated radius, or a cosine constraint, and the drift it allows.

**The contingency gate is label-free.** It is model comparison between two latent hypotheses with an innate latency prior. The presence latent is label-free if its emissions are sensor facts (K7). Say what they are.

**w_b is still not declared innate.** It must be, or the agent can learn to read intake into anything.

### C2. Hand-coded behaviour rules

- Reflexes, the dither, the dead zone's "2", the latency prior, μ, L and L_E are innate constants and forms. They are allowed if listed with reasons and ablations.
- **Missing ablations:** L, L_E, μ, θ_dz, the latency prior, σ_ζ's amplitude. A8 is σ_ζ = 0 only.
- Reflex gains are still fixed forever (round-2 rules fix 8).

### C3. Principle 10

**What is now inside F:**
- the policy, as a latent with prior E·exp(−G/τ);
- retrieval, as MAP over an episode mixture;
- the contingency and presence latents.

That is real progress.

**What remains outside, and whether it is acceptable:**

| Residue | Acceptable? |
|---|---|
| Need form, reflexes, dither, the dead-zone constant, latency prior | **Yes**, as explicit innate constraints |
| The nightly merge "as an approximation" | **Acceptable** if stated as such, but BMR would derive it |
| Day-1 population heads as a prior | **Yes** |
| G's form (expected discounted drive, γ, T_h) | **Asserted, not derived.** Call it the expected-utility limit of EFE (risk only, no entropy or ambiguity, plus discounting), or derive it. |
| μ | **An innate miscalibrated prior.** Allowed as a constraint, but list it as innate and bound it (B3) |
| T_j | **Not resolved:** a running statistic or the F gradient? |
| The novelty precision P | **A side statistic.** The memory is SGD, not Bayesian, so ι_nov is not a function of q. Either make the memory RLS/Kalman (then ι_nov is exact) or declare P an innate statistic |
| The KL balls on B and E | Allowed as constraints, but E's is the wrong divergence (B4) |
| The hazard | **Not acceptable as is.** It is the habit prior under another name, outside the constraint |
| The §1/§3 inconsistency in q(π) | **Must be resolved** |

### C4. Rewritten Principle 6

**The surplus push is gone, and the amount is bounded by the rate identity.** Three new routes give G a stake in his presence, engagement or readability. Each passes through the gates of ι_b, which are partly beliefs.

**1. Presence.** ι_b = π^p·P(live)·(⟨w_b, â⟩ − θ)₊, so in deficit, acts predicted to keep him present have value. Quantified with the rate identity and C5's κι_typ/λ_b ≈ 120:
- **Long-run demand.** Relieving intake is λ_b per unit time, so the agent "needs" warm, live presence for a fraction f* ≈ 1/120 of time: about **12 min per day**. Presence beyond that is worthless.
- **At departure.** The most it can value is the time to clear δ_b: δ_b/(κι − λ) ≤ δ_max/(119λ_b), about **1 h after a 5-day plateau**, typically minutes after a daily session.
- **Per choice,** it can value this only within G's horizon (seconds) and only up to L nats. Absence beyond T_h is invisible to G.
- **Verdict:** a deficit-gated, horizon-limited presence quota, not maximisation. It is within narrowed L25. Say so, and keep the round-2 prolonging/ending measure (question rate and hooks near session end, selected against rejected drafts), which IS-5 dropped.

**2. Liveness (P(live)).**
- While P(live) < 1, G values acts that raise it, i.e. acts that elicit responses in his affiliation. That is a transient objective on his responsiveness.
- With a static λ_j it vanishes after day 1. With the needed switching λ_t (B7.1) it recurs every session.
- And B7.5 shows it can be gamed by timing.
- **Fix:** freeze P(live) in rollouts, and test it on exogenous probes.

**3. Readability.**
- θ_dz = 2 posterior sd, so ∂ι_b/∂(posterior sd) = −2·P(live) above threshold.
- G therefore values acts that make him more observable: facing the camera, speaking. That is engagement-shaped.
- Likewise, own silence makes his gaze count.
- **Fix:** evaluate G with the dead-zone threshold and the gates held at their current values. G should predict a and presence, not the agent's own future confidence.

**4. Habit.** Each of these tilts is absorbed by E and by the hazard without a per-choice bound (B4). So P2 (i) does not hold, and the "flattery bounded by (i) and (ii)" residual of (iii) is bounded only in amount, not in tilt.

**Missing in this section:**
- Σλ_i over partner-reading needs (novelty is one, and safety is unstated);
- the 03:52Z L25 citation.

### C5. Operator point 3: depth, emotion emerging, the narrowed basin claim

**Depth.**
- The substrate is deep: four delta heads plus the Hopfield store, with 130-d values.
- But choice reads only predicted δ, and with the worst-case τ the needs barely move choice (B4).
- So the behaviour that depth reaches comes through the hazard and form heads. Those are imitation-initialised, need-free consumers of s_t.
- **State this,** and give the participation ratio of s_t, which is still missing.
- s_t is not even redefined in IS-5. Its dimensions (130 + 386 into 64–128) are still unresolved.

**Emotion emerging.**
- ν = −dD/dt with the floor and fast satiation gives this derived trajectory in a warm session:
  - ν > 0 for minutes while δ_b clears, with the relief smile firing;
  - then **δ_b sits at 0, ν = 0, and the relief reflex is silent while he stays warm.**
- That is a strong, testable prediction about the agent's face. It bears on the long-term goal of two-way contagion. State it.

**The narrowed basin claim is tautological as tested.**
- With b_j = ⟨D′(δ), Δδ_j⟩ in the patterns, basin occupancy depends on δ **by construction**.
- So "only δ-dependent basins count" is guaranteed for μ > 0, and A3 only confirms the construction.
- **A non-tautological criterion would be one of:**
  - δ-dependence beyond what the bias alone predicts (a null that replays the bias over shuffled episodes);
  - or basins that predict face or voice beyond δ itself;
  - or the body-weighted metric round 2 asked for.
- Also state K11's position on hysteresis.

---

## D. Is IS-5 ready to hand off?

**No.** The derivation has two false steps:
- the KL habit bound;
- the static contingency latent against L3.

It has three unsupported "checked" claims: the key-width rule, the fixed point at the shipped step size, and the diagonal novelty precision.

There is no training spec. The measurement spec lacks pilot power and four sealed rows.

None of this needs a new design. The fixes are local.

## Ranked fixes

1. **Replace the habit bound.**
   - Use a max-divergence (oscillation) constraint on log(E/E₀), with the rule that enforces it. Then the total log-odds tilt ≤ L + L_E holds.
   - Put the hazard and codebook under the same constraint, or train them only on acts G did not choose.
   - Fix D_max = Σ_i D_i(δ_max).
   - Report the typical tilt (≈ 0.5–2 % of L in the worked example) and decide with the operator whether needs this inert meet point 3e.
   - Resolve the §1/§3 q(π) term.
2. **Rebuild the contingency gate.**
   - A switching λ_t per session, with a stated hazard.
   - A proper Bayes factor with a prior on Γ.
   - A learned latency kernel with a wide prior; state the detection time against Γ/σ (5-min miss rate 85 % at Γ = 1 sd).
   - Test it on exogenous acts (the dither, reflexes).
   - Define y, and make its window disjoint from τ_H.
   - Freeze P(live) and the dead-zone threshold inside G's rollouts (no value from changing its own beliefs).
   - Add the 1-s delay probe and the Rochat 1998 replication record to L3.
3. **Bound the episodic bias.**
   - μ·range(b) ≤ β·(similarity margin).
   - State what reads j* and ξ*. If anything feeding G does, add the optimism term to P2.
   - Remove δ from q^{epi} in A3, or predict the residual.
   - Replace the tautological basin criterion with a shuffled-bias null or the body-weighted metric.
4. **Correct the memory section.**
   - State Σβ_h ≲ 0.1 for P3, and report a_memory.py's 58 % at Σβ = 1.2.
   - Withdraw the key-width rule (worse in every test) in favour of per-head steps.
   - Test the stability condition with repeated keys.
5. **Restrict (iii) to its premises.**
   - Linear, ungated return; Â = A; exact inversion of R∘Ren.
   - State the gated-return residual (38 % of A1 in simulation), gaze capture by expression, and the A s / B ā_j intercept equivalence.
   - Add the first-stage relevance check, amplitude linearity, interior-only and band-limited dither, and τ_H as the stated reflection/warmth boundary.
6. **Novelty and safety.**
   - Full, unnormalised precision (the diagonal form misses rotated novelty).
   - The steady floor against λ_nov/κ_nov.
   - Self-fillability stated.
   - Apply (ii) and the per-choice bound to novelty, and specify safety.
   - Give Σλ_i over partner-reading needs.
7. **The anchor and the rules.**
   - Define the KL ball on B.
   - Declare w_b innate.
   - Say the face channel is a mouth-smile read today, so L1 (sad and engaged) is likely to fail by construction. Put that knife edge to the operator.
   - Give one definition of T_j, and its timescale.
   - Ablations for L, L_E, μ, θ_dz, the latency prior and σ_ζ.
8. **The hand-off spec.**
   - **Training spec:** every constant's value and source (β_h, α_h, d_k, T_h, γ, τ, L, L_E, μ, β, θ_dz, σ_ζ and its band, the latency prior, ρ).
   - **Definitions:** s_t and its dimensions; h_v against next-utterance values; the append rate against N ≤ 10⁴; compute.
   - **Measurement:**
     - MT-1 pilot power;
     - noise-only intake (empty chair);
     - habit and hazard drift;
     - prolonging/ending near session end;
     - the human-domain inversion residual;
     - the derived "silent relief reflex while sated" prediction.
9. **Citations:**
   - Forssell–Ljung; Blakemore–Wolpert–Frith;
   - Mattar–Daw; Zhang–Berridge; Juechems–Summerfield; Heyes;
   - Murray–Trevarthen with Rochat–Neisser–Marian and Henning–Striano;
   - the 03:52Z L25 correction.
