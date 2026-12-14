# CH5: The decision-time dual act. Her act as one free energy over distributions of commands. Its curiosity is valued through the instrument, centred on the act's own mean, and spent against the drift she has learned, not against the filter's floors. Habit and instrument are credited only with what was known when she chose, so replay cannot re-credit them

Designer CH5, round CH (deepening), 2026-12-14. Slot (00-brief.md, CH5 row): *habit, act and replay. CG2's dual act on the host, with two open exponents on the habit write (need and curiosity; CCG3); curiosity that is spent under the line's own forgetting (CCG1); the newborn derived on her real, asymmetric command range; information valued from the instrument; CG3's replay kept from re-crediting her habit to hindsight (CCG1); probing cited to decision-theoretic design and to Klenske & Hennig 2016.*

**Binding sources read.** Round CH's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the IS-9 constraints, in particular "at satiation, the need's effect on behaviour vanishes"); the summary, Report 83 and the open-questions list in report.md, including the information-only open question "may need-driven acts be remembered as her own habits?"; CG2 and CG3 in full; critic-CCG1.md (§1, §2, Y1–Y5, §5 on CG2, §6 on CG3, §10), critic-CCG2.md (§1, §3 on CG2, §4 on CG3, §8, §9, §11) and critic-CCG3.md (§1, §3 on CG2, §4 on CG3, §8). I also read CG4's IOR and Theorem I (§7), because my slot values information "from the instrument", and CCG1's repair of it (decision-time regressors).

**Primary sources checked this round** (bibliographic record and abstract):
- Klenske and Hennig, *Dual control for approximate Bayesian reinforcement learning*, JMLR 17(127):1–30, 2016. Non-episodic, finite-horizon control with uncertain dynamics; the old dual-control approximation revisited and adapted to generalised linear regression, with examples on approximate GP regression and feed-forward networks.
- Silvey, Titterington and Torsney, *An algorithm for optimal designs on a design space*, Comm. Statist. Theory Methods 7(14):1379–1389, 1978. A multiplicative weight update of a design measure by a power of each point's sensitivity (directional derivative); monotone convergence for a general class shown by Yu, Ann. Statist. 2010.

**From prior reading, not re-checked:**
- Experimental design and value of information: Raiffa and Schlaifer 1961 (preposterior analysis, expected value of sample information); Chaloner and Verdinelli 1995 (Bayesian linear-loss criterion tr(AΣ)); Kiefer and Wolfowitz 1960 (equivalence theorem); Frazier, Powell and Dayanik 2008 (knowledge gradient); Ryzhov, Powell and Frazier 2012 (online knowledge gradient); Frazier and Powell 2010 (KG(*), the failure of one-step VOI when value is non-concave in the number of samples); Russo and Van Roy 2014 (information-directed sampling).
- Adaptive and dual control: Tse and Bar-Shalom 1973; Bar-Shalom and Tse 1976; Åström and Wittenmark, *Adaptive Control*; Åström and Helmersson 1986 (cautious turn-off).
- Forgetting and drift: Kulhavý and Zarrop 1993 (forgetting as a Bayesian operation with a chosen target); Särkkä and Nummenmaa 2009 (variational adaptive Kalman filtering).
- Estimation: Louis 1982; Ljung and Söderström 1983 (prediction-error increments); Chernozhukov et al. 2018 (cross-fitting); Robinson 1988 and Nie and Wager 2021 (R-learner); Stoker 1986.
- Habit and replay: Oh et al. 2018 (self-imitation learning); Miller, Shenhav and Ludvig 2019 (habits as value-free repetition); Peters and Schaal 2007 (reward-weighted regression); Mattar and Daw 2018; Hughes and Sudderth 2013, and Hughes, Stephenson and Sudderth 2015 (memoized VB).

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Four equation checks (N1–N4, §14) are in /tmp/claude-0/ch5/. Each is a scalar evaluation of one derived identity or bound.

**Independence.** I read no other round-CH design.

---

## 0. The operation in one paragraph

The state and the filter are the joined host's: the line's bank of causes with its laws, rows, the observed node r (his displayed signals as a lagged regressor; CG1/CG6), the certainty ledger, replay, and the instrument on every command route (CG4's IOR, repaired to decision-time regressors). The operation defined here is **the decision cycle**: how a held command is chosen, and what that choice writes. It has four parts.

1. **The act is the minimiser of one free energy over distributions p on her real command range Y:** expected need cost plus caution, minus the value of what the act will teach, plus KL to her habit. Probing is valued from the instrument. The information her act yields about what her commands do is the IOR precision, G ⊗ (ψ(u) − μ_p)(ψ(u) − μ_p)ᵀ, stacked over the lags of the hold, with the residual taken about **the act's own mean μ_p**. Probing is therefore a functional of p, not a score of u. Its first variation gives the tilt, and the centre of the probing tilt is derived, not chosen.
2. **Curiosity is valued against the drift she has learned** (a covariance Σ^V per unit that regrows only by the learned part of the host's forgetting), not against the filter's stability floors. In a world she has learned to be still, curiosity is spent. In a world she has learned drifts, it settles at a rate set by that drift (a rate identity, like the bond's).
3. **The habit write carries two open exponents,** ϑ_N on the need tilt (need cost and caution) and ϑ_V on the curiosity tilt. Theorem H bounds the habit's log-widening by the curiosity actually spent, and gives the condition under which the habit's spread is stationary and interior when she believes the world drifts.
4. **The decision-time rule.** Every quantity that credits an act (the habit's features and weight, the instrument's regressors, nuisance prediction and residual, the act's density ratio) is measurable at the moment she chose. It is stored with the draw and never recomputed by replay. Replay keeps re-smoothing everything that belongs to the world model, re-enters the present, and spends curiosity by sharpening certified information. It cannot teach her habit what her acts caused.

On her real command range, whose rest sits at the lower physical limit of most facial coordinates, the newborn's act has a derived first-order directional pull, ½κ₃[A_𝒱 − A_𝒞]: the habit's third cumulant contracted with the net curvature of curiosity against caution. That pull points into the range at rest and toward the limit under a present deficit with unknown effects. It is a result, not a defect, and it vanishes exactly where the habit is symmetric on Y.

**The one-line form.**

  p*_t = argmin_{p ∈ 𝒫(Y)} 𝔽_t(p),  𝔽_t(p) = E_p[𝒥^σ_t + 𝒞^σ_t] − 𝒱^σ_t(p) + KL(p ‖ π_hab(· | f_t)),  u_t ~ p*_t,
  record_t = (f_t, u_t, ε_t = ψ(u_t) − μ_{p*_t}, G_{t}^{(1:L)}, ĉ_t^{(1:L)}, w_t, log p*_t(u_t)),  written once,
  S_{t+1} = Host(S_t, o_{t+1}, u_t),  and in replay S ← Φ_replay(S) with record_t held fixed.   (O-CH5)

---

## 0.1 Objection ledger

### Serious objections against CG2

| Critic and objection | Answer here | Where |
|---|---|---|
| **CCG1 S1:** under the line's forgetting, curiosity is never spent; 𝒱 stays positive and increasing in |ψ̃|, so the habit's spread ratchets toward the box | Three repairs, all kept. (i) **The second exponent ϑ_V** (CCG1's repair (i)), left open. (ii) **Theorem H** (CCG1's repair (ii)): the log-widening of the habit is at most 2η_w(1 − ϑ_V) × (curiosity spent), and with learned drift the spread is stationary and interior iff the habit's own discount r_h exceeds 2η_w(1 − ϑ_V)R̄_V; otherwise it fills Y in the drifting directions, and that is stated. (iii) **Curiosity is valued against learned drift only** (Σ^V, §2.4). The floors that CCG1's setting relies on regrow the filter's Σ but not Σ^V, so in a world with no learned drift the budget is finite and the habit converges (N2). | §2.4, Theorem H, Prop. D |
| **CCG1 S2:** the newborn's null directional pull needs Y symmetric about rest; the face rests at a face of the box | **Prop. N** on the real range: the first-order pull is ½κ₃[A_𝒱 − A_𝒞], with sign and size (N1: half-normal κ₃ = 0.218s³; first order exact to 4% at small tilts). It points into the range at rest and toward the limit under deficit, and it is zero exactly where the truncated habit is symmetric. I do not reshape Y: Principle 3 lets only innate physical limits bound output | Prop. N |
| **CCG2 S1:** the probing formula and the dual split are pre-empted (Raiffa–Schlaifer, Chaloner–Verdinelli, knowledge gradient, Klenske–Hennig 2016) | Cited, and the novelty is narrowed (§5). What is claimed here is new against those sources: the act as a regularised **design measure** whose information is the instrument's, centred on its own mean (Prop. A); valuation against learned drift with a rate identity (Prop. D); the habit loop's bound by spent curiosity (Theorem H); the newborn on an asymmetric range (Prop. N); and the decision-time rule under replay (Prop. R) | §5 |
| **CCG3 S1:** keeping the probing tilt in the habit decides part of the open question | **Two open exponents** in the write: w = (Z_N e^{𝒥+𝒞})^{ϑ_N}·(Z_V e^{−v})^{ϑ_V}. CG2's argument that curiosity writes are self-limiting is kept only as **information** beside ϑ_V, and Theorem H says exactly when it is true (static learned world) and when it is not (learned drift with r_h too small). Neither exponent is set | §3.3, Theorem H, §13 |

### Serious objection against CG3 in my slot

| Critic and objection | Answer here | Where |
|---|---|---|
| **CCG1 S1 (Y3):** replay re-credits the habit to hindsight features, which attenuates its state-dependence and lets it learn from its own consequences at every ϑ | **The decision-time rule** (Prop. R). The habit is not a term of the free energy replay descends: (F) conditions on u. So its statistics are not replay's to replace. They are written once, from the stored decision-time record, and never recomputed. The same holds for the instrument's statistics, whose regressors, nuisance and residual are decision-time by CCG1 Y4. I also show why the softer repair, re-placing a draw by causal features recomputed under replayed parameters, still leaks (O(1/N_eff), not vanishing under forgetting), and why it is not adopted. Replay keeps its world-model role, its re-entry, and a new role: spending curiosity (Prop. R(c)) | §3.4, Prop. R |

### Minors

| Objection | Answer | Where |
|---|---|---|
| CCG1 m1 on CG2: (FI)'s Loewner proof ignores ∂x̂/∂K | (FI) is retired. Command units take the instrument's exact information (Prop. B). Latent-regressor units take the prediction-error increment ψψᵀ/S, which is the first term of the Gaussian Fisher information and so never exceeds it (Ljung–Söderström; CCG1 Q3), as the **valued** information. Their **credited** information is the host ledger's (CG3's (Cert); CH2). Prop. C: valued ≤ credited in expectation, so curiosity never values what the update will not credit | §2.3, Props. B, C |
| CCG1 m2: the exact row predictive is even, so the plug-in was not needed | Adopted: the act uses the exact Bayes predictive E[e^{ηᵀψ̃}] = e^{η̄ᵀψ̃ + ½ψ̃ᵀΛ⁻¹ψ̃} for rows (the same E[m] CG3's augmentation uses). Caution now has a chain part. Evenness is kept (Prop. N) | §2.2 |
| CCG1 m3: Pinsker is Hölder-½ | The oscillation bound TV ≤ tanh(osc/4) is used | Prop. A(d) |
| CCG1 m4: the budget ignores metric growth | Prop. E adds a metric-growth term bounded through 𝔊's saturation in leverage (CG2 Prop. 4(c)) | Prop. E |
| CCG1 m5: ϱ by running ratio | ϱ is used only where the host's ledger uses it; the per-tick Var(ξ)/Var(e) clips it from above | §2.3 |
| CCG2 m1: cite the cautious turn-off | Cited at Prop. N | Prop. N |
| CCG2 m2: power-law persistence is a Gamma Laplace transform | Stated so | §2.5 |
| CCG2 m3: cite self-imitation | Cited at Theorem H | Theorem H |
| CCG2 m4: rIDE inherits Miles's flaw | The act takes CH6's three estimands as the world W_σ for all three terms, and probing under each is defined | §2.6 |
| CCG3 m1: curiosity selects what she does, not what she perceives | It reaches perception exactly through the orienting coordinates the innate plant has in Y. Where the plant has none, perceptual selection is the bank's keys (offline) and curiosity does not reach it. Stated, not chosen | §6 |
| CCG3 m2: an innate constant sets early curiosity | The innate body process noise is listed as a pace with its consequence | §8 |
| CCG3 m3: plug-in rows chosen to get Prop. 6(a) | Withdrawn with CCG1 m2. The centring ψ̄ of the laws and rows is argued on its own ground (orthogonal design at birth). The probing centre is derived (Prop. A) | §2.2, Prop. A |
| CCG3 m4: strict K4 needs a learning sector the host lacks | The **shadow belief** S^sh is defined: the host's fast message run with his face and voice treated as missing, slow blocks shared. Its use under each reading of K4 is stated | §2.7 |
| CCG3 S1 on CG3 (node from an offline map) | The host's node is the observed r (CG1/CG6), which CCG3 itself proposed. Nothing in this design splits a latent coordinate | §1 |
| CCG1 m6 on CG3: "at any ϑ … zero drift" | Restated in Theorem H(a): zero drift only at ϑ_N = ϑ_V = 1 and only under the decision-time rule | Theorem H |

---

## 1. Objects

**The host (read, not redefined).** Ticks of h = 0.1 s. Her command u ∈ Y ⊂ ℝ^{d_u} is the innate actuator box, and the innate synergy lift is ψ = W₀u ∈ ℝ^{d_ψ}. The joined host provides:
- the beam over configurations κ;
- slow units k (law blocks, contributions, rows' rates, shares, loadings, modulations, clock units), each with a certified covariance Σ_k from the ledger (CG3's (Cert); CH2);
- the observed node r_t (his displayed signals on her actuator coordinates) as a lagged regressor of laws and rows;
- the instrument (IOR) on every command route, with the hold T_c ~ Exp(λ_c) exogenous;
- the habit π_hab(u | f) (a matrix-normal regression of u on belief features f);
- replay (CG3), re-entry, and the interface to the language layer.

I write the act against these interfaces only, so it sits on CH1's host whichever way CH1 joins the parts.

**Added state.**

| Object | Shape | Family | Class |
|---|---|---|---|
| valued covariance Σ^V_k per slow unit | as Σ_k | Gaussian (or trigamma in log coordinates for count units) | lived |
| learned drift Q^L_k (fallback form if the host has none) | a posterior over a small bank of discount levels per unit | discrete | lived |
| decision record (f_t, u_t, ε_t, G^{(1:L)}_t, ĉ^{(1:L)}_t, w_t, log p*_t(u_t)) | per decision (5 Hz) | stored | written once |
| habit discount r_h | scalar | — | pace (hyperparameter of learning) |
| exponents ϑ_N, ϑ_V | scalars in [0, 1] | — | **open** |
| calibration c_k | per unit | Gaussian | lived (CG2 §3.6) |

Nothing added names a situation. The new objects are a second covariance per unit, a stored record per decision, a discount and two exponents.

---

## 2. The act

### 2.1 The free energy over command distributions

With the host's quantities at decision time t (written t below):

  𝔽(p) = E_{u∼p}[𝒥(u) + 𝒞(u)] − 𝒱(p) + KL(p ‖ π_hab(· | f_t)),  p ∈ 𝒫(Y).   (F-act)

- **𝒥 (deterministic need cost)** is CF6/CG2's (J). It is the horizon body law under do(u) at the laws' posterior means, weighted by the **present** precision Ω_t = diag g_k(|δ_k|/σ_k). Present weighting is IS-9's binding property: at satiation (Ω_t = 0), 𝒥 ≡ 0.
- **𝒞 (caution)** is the same expectation's parameter-uncertainty part, also weighted by Ω_t (§2.2).
- **𝒱 (probing)** is the anticipated regret reduction of her future decisions, valued against Σ^V (§2.3–2.5).

The weight of each term is 1. That comes from the wide-sense dual expansion of one cost (Tse and Bar-Shalom 1973; CG2 Prop. 1, re-derived by CCG1), and it is cited as theirs, not claimed.

**Why a functional of p, not a score of u.** CG2 scored each u by the information a hold at u would bring. Under the instrument, the information a hold brings is carried by the **known residual** ε = ψ(u) − E_p ψ, the deviation from the act's own conditional mean (CG4 Theorem I). The mean belongs to the act, not to u. So the information of a draw depends on p through μ_p, and probing is a functional of the design measure p. That is the setting of Kiefer's approximate designs, where the information matrix M(ξ) = ∫ f fᵀ dξ is linear in the design measure and the equivalence theorem works with its directional derivative. Here the design measure is regularised by KL to the habit and the criterion is a regret-weighted (L-optimal) one.

### 2.2 Caution, with the exact row predictive

  𝒞(u) = Σ_k ½Ω_{t,kk} Σ_κ ω_{κ,k}(u)·V^{par}_{κ,kk}(u),   (C)

where V^{par} is the body variance at the horizon coming from (i) the laws' matrix-t coefficient uncertainty (CG2 (C)) and (ii) the rows' modulation uncertainty. Part (ii) enters through the exact predictive E[m_ij(u)] = exp(η̄ᵀψ̃_i + ½ψ̃_iᵀΛ_ij⁻¹ψ̃_i) in the occupation ω_κ(u), with ψ̃_i = ψ(u) − ψ̄_i. That is the same E[m] that CG3's augmented free energy uses, so the act and replay share one predictive (CCG1 m2).

**The centring ψ̄ (argued on its own ground, CCG3 m3).** The laws' and rows' command regressors are centred at ψ̄ = E_{π⁰}[ψ], the mean of the innate habit **on Y** (truncated), not at the rest posture. *Argument:* centring a regressor at the mean of the design distribution makes the prior intercept and slope uncorrelated under that design, which is standard practice in regression design. At birth the design distribution is the habit truncated to Y. The centring is fixed after birth (a change of centre would reparametrise every law and row), and it is a structural choice. That the caution term is even about ψ̄ at birth then follows: under centred, symmetric and uncorrelated priors on command columns and η, the predictive is invariant under (ψ̃, K_u, η) → (−ψ̃, −K_u, −η) (CCG1's symmetry argument), and the exact row predictive keeps this.

### 2.3 Probing information, valued from the instrument and from the ledger

Units split into two kinds.

**(a) Command units** (command columns of laws, η of rows, node edges on which her command acts, her influence on the language layer): their information comes **only** from the instrument. For a hold drawn at decision time t with residual ε = ψ(u) − μ_p, and with lag ℓ = 1..L inside the hold, the decision-time ℓ-step sensitivity of each admitted outcome block to unit k is G^{(ℓ)}_{k,t}, a function of (D_t, θ_t) (CCG1 Y4's repair). Stacked over lags, with survival weights s_ℓ = P(T_c ≥ ℓh) = e^{−λ_cℓh}:

  Φ_k(u; μ) = (𝐆_kᵀ 𝐒_k⁻¹ 𝐆_k) ⊗ (ψ(u) − μ)(ψ(u) − μ)ᵀ,  𝐆_k = [s_ℓ^{1/2}G^{(ℓ)}_{k,t}]_ℓ,  𝐒_k = the k-step forecast-error covariance across lags.   (Φ-IOR)

𝐒_k is the model's own multi-step predictive covariance, scaled by the instrument's learned residual factor. The stacking matters: the k-step errors of one hold share innovations, so summing per-lag information over-counts (N3: 2.98 summed against 2.00 stacked for a two-lag AR(1) hold). (Φ-IOR) is exact: ε is known, 𝐆 is decision-time measurable, and the moment is the one Theorem I (repaired) credits. So **probing values precisely what the instrument will credit** (CCG1 §10.1 item 6).

**(b) Non-command units** (contributions, non-command law columns, rates, shares, loadings, clock units): their information arrives through which configurations her act makes her occupy and how well the data there resolve them. The value uses a certificate that cannot exceed the Fisher information:

  Φ_k(u) = n_c Σ_κ ω_κ(u) 1[k ∈ κ] · E_κ[ψ^{PE}_k ψ^{PEᵀ}_k] · S_{o,κ}⁻¹-form,   (Φ-PE)

where ψ^{PE}_k = ∂ŷ/∂ϑ_k is the prediction-error sensitivity of the one-step prediction (with the filtered regressor's own derivative included; CCG1 Y1). Its expected outer product over the innovation covariance is the first term of the Gaussian Fisher information, so (Φ-PE) ⪯ Fisher (Ljung–Söderström; CCG1 Q3: 0.0106 against 0.0118). For latent indicators, the resolved-variance fraction ϱ = Var(ξ)/Var(e) of CG2 is kept, clipped by its per-tick value (CCG1 m5). For count units, CG2's exact negative-binomial preposteriors are kept (its C2).

**Prop. C (valued ≤ credited).** In expectation, the information valued by (Φ-IOR) equals the instrument's credited increment, and the information valued by (Φ-PE) is at most the ledger's credited increment (CG3's (Cert) is observed information up to its conservative λ_min deflation, and ψψᵀ/S is a lower bound on it in the scalar cases CCG1 checked). *Consequence:* curiosity may under-value persistent, poorly seen laws (CCG1 m1's ×0.01 case). It never values information the update will not credit. If CH2's single ledger gives a predictive form, it replaces (Φ-PE) unchanged in role. ∎ (as an inequality between the two closed forms; a general proof of (Cert) ⪰ ψψᵀ/S is not given, see §10 item 5)

### 2.4 Valued covariance: curiosity against learned drift, not floors

The host forgets for two reasons:
1. **learned drift Q^L_k:** what she has evidence the world does. In CH3's design this is forgetting tied to what she can observe;
2. **stability floors Q^{fl}_k:** teleport floors, minimum discounts and residual floors that keep the filter's forgetting finite and its covariances bounded. These are margins, not beliefs.

The filter's covariance Σ_k regrows by both. **Curiosity is valued against**

  Σ^V_k:  predict  Σ^V_k ← F_kΣ^V_kF_kᵀ + Q^L_k;  update  Σ^V_k ← (Σ^{V −1}_k + ΔI^{cred}_k)⁻¹,   (V-cov)

with the same credited increments ΔI^{cred} as Σ_k, so Σ^V_k ⪯ Σ_k. For conjugate count units the same split applies to the discount: γ_k = γ^L_kγ^{fl}_k, and the valued shapes discount by γ^L_k only. Over an off-time gap, Q^L uses the off-clock's learned drift. Below the data's horizon that drift is innate (CH4's statement), which places this at `own.time` and `ache.ages` (§13).

*Why value against Σ^V.* The regret of a future decision is the squared error between the law she will use and the true law, weighted by Ḡ (CG2 Prop. 1, Step 1). Its expectation is taken under her **belief about the world**, and the floors are not part of that belief: they would regrow her doubt even in a world she knew to be still. Caution keeps the filter's predictive (with floors), which errs safe. Probing does not pay her to chase a margin. If the host's forgetting is entirely learned (CH3's aim), Σ^V = Σ and this rule is the identity.

**Fallback learned drift (only if the host supplies none).** For each unit, a bank of three discount levels γ^L ∈ {1, γ₁, γ₂}. Their posterior weights are updated by the one-step predictive likelihood of the unit's own observations under each level, as Kulhavý–Zarrop forgetting with a chosen target, and the prior puts most mass on 1 (no drift). The bank's levels are hyperparameters of learning. The weights are lived. Q^L_k is the posterior-weighted regrowth.

### 2.5 The decision metric and the probing functional

The decision metric 𝔊_k(t) is CG2's (DM-E). It is the regret metric Ḡ_k(b) = B_kᵀH⁻¹B_k of the future Gibbs-tilt decision, averaged over her predicted body law q^{hab}_{t+τ} (Prop. M: the Jensen correction of the nominal-trajectory weighting, kept from CG2 and credited to it). It is discounted at rate ρ and by the unit's persistence on the shared clock. For a Gamma speed of shape a, the persistence E[e^{−2λΛ(τ)}] = (1 + 2λRτ/a)^{−a} is the Laplace transform of a Gamma variable evaluated at 2λ (CCG2 m2).

The probing functional is

  𝒱(p) = ½Σ_k c_k E_{u∼p}[tr(𝔊_k ΔΣ^V_k(Φ_k(u; μ_p)))],  ΔΣ^V_k(Φ) = Σ^V_k − (Σ^{V −1}_k + Φ)⁻¹.   (V)

The calibration c_k ∈ [0, 1] is CG2's: realised progress regressed on claimed progress, per unit, with prior mean 1.

### 2.6 `seek.forecast`: one world W_σ for all three terms

All three terms (𝒥, 𝒞, and 𝒱 with Φ and 𝔊) are computed in one world W_σ, which CH6's estimands define:
- **TE:** do(u) as is;
- **off, marginal (rIDE):** r's inputs to her laws drawn from the habit rollout's marginal, untilted configuration weights;
- **off, given the situation:** r drawn from its habit law **given the configuration path**, with κ propagated under do(u). This repairs Miles's flaw;
- **off, separable (edge):** her command split into the component that enters his kernels and the component that enters hers, and only the first set to the habit draw (Stensrud et al. 2022).

In (Φ-IOR) under any "off" form, the sensitivities 𝐆 are computed in W_σ, so the via-r parts of each route are evaluated with r from the "off" world. **No command is valued for how informative his response to it would be.** She still learns about him by watching, through (Φ-PE) on the units r feeds. Which form the switch's "off" means is CH6's and the operator's. This design runs under each.

### 2.7 The shadow belief (strict K4)

S^sh_t is the host's fast message (beam over κ, items' dynamic parts) run with his face and voice blocks treated as missing (χ = 0), sharing all slow units. It costs one more fast message, about ×2 on predict and select, and nothing on the slow units, since under strict K4 those never learned from his face. Under each reading of strict K4 (CCG3 §8.2):
- **(i) target only:** 𝒱, Φ and 𝔊 use the full belief. Outcomes of (Φ-IOR) exclude his channels.
- **(ii) no write uses his face:** 𝐆, ĉ (instrument regressors and nuisance) and the habit's features f are computed from S^sh. 𝒱 may use the full belief, because it is not a write.
- **(iii) original K4:** additionally 𝒱, Φ and 𝔊 are computed from S^sh, because "curiosity term" is named in K4's text.

The act itself (𝒥 and 𝒞) always reads the full belief: K4 restricts learning signals, not acting.

---

## 3. The decision cycle

### 3.1 Solving (F-act)

**Prop. A (first variation, existence, centring).**
- **(a) Existence.** 𝒫(Y) is weakly compact (Y is compact). KL(· ‖ π) is weakly lower semicontinuous. E_p[𝒥 + 𝒞] is weakly continuous (bounded continuous integrands). 𝒱 is bounded (0 ≤ 𝒱 ≤ ½Σ_kc_k tr(𝔊_kΣ^V_k)) and weakly continuous, through μ_p and the bounded continuous integrand. So a minimiser exists.
- **(b) Stationarity.** Write v(u; μ) for the integrand of (V). The first variation is

    δ𝔽/δp(u) = 𝒥(u) + 𝒞(u) − v(u; μ_p) − g_pᵀ(ψ(u) − μ_p) + log(p(u)/π(u)) + const,  g_p = E_{u′∼p}[∇_μ v(u′; μ)]_{μ=μ_p},

  so every minimiser satisfies the fixed point

    p*(u) ∝ π_hab(u | f_t) · exp(−𝒥(u) − 𝒞(u) + v(u; μ_{p*}) + g_{p*}ᵀψ(u)) on Y.   (A)

- **(c) Centring, derived.** v(·; μ) is even about μ, because (Φ-IOR) is quadratic in ψ − μ. The probing tilt is therefore centred **on the act's own mean**, not on a structural ψ̄. The linear correction g is −E_p[∇_ψv]. It vanishes when the act's residual law is symmetric (always, for quadratic v with μ = μ_p) and is second order otherwise (skewed by truncation and saturation).
- **(d) Computation and continuity.** The fixed point is in (μ, g) ∈ ℝ^{2d_ψ}. A damped iteration μ ← E_{p(μ,g)}ψ, g ← E_{p(μ,g)}∇_μv uses the same importance moments as the draw. When several fixed points exist (𝒱 is not concave in p through μ_p), the one with the lowest 𝔽 is kept: 𝔽(p) = −log Z + E_p[v] − 𝒱(p) − g_pᵀμ_p up to a constant, which is computable. Uniqueness is not claimed. Belief-continuity of the drawn act: the tilt's log-ratio between two beliefs has oscillation Δ, and TV ≤ tanh(Δ/4) (CCG1 m3).
- **(e) Exact draws.** CG2's nested rejection, with the bounded tilt e^{v − 𝒱̄ + gᵀ(ψ − ψ_max)} and then e^{−(𝒥+𝒞) + inf}. The proposal is the habit truncated to Y, which gives the truncated (not projected) draws Stein's lemma needs at the interior (CCG1 m2 on CG4). The fallback for low acceptance is CG2's.

**Relation to the multiplicative algorithm.** Silvey–Titterington–Torsney update a design measure by a power of its sensitivity function. (A) is the exponential (mirror-descent, KL-regularised) analogue with the habit as anchor. Its sensitivity is the regret-weighted information derivative, and the habit's own anchor replaces the uniform measure.

### 3.2 What is written at decision time

The record_t of (O-CH5): the features f_t (from S or S^sh, by the K4 reading), u_t, ε_t = ψ(u_t) − μ_{p*_t}, the decision-time sensitivities and nuisance predictions for lags 1..L, the act's log density, and the habit weight

  w_t = (Z_N e^{(𝒥+𝒞)(u_t)})^{ϑ_N} · (Z_V e^{−v(u_t; μ_t) − g_tᵀψ(u_t)})^{ϑ_V},   (W2)

with Z_N, Z_V the normalisers of the two tilts in the nested rejection. ϑ_N = ϑ_V = 1 undoes both tilts (the expected write is the habit). ϑ_N = ϑ_V = 0 keeps both (the expected write is p*). Each exponent is the place of one part of the open question. Neither is set.

### 3.3 The habit write and the instrument write

- **Habit:** a weighted moment update of the matrix-normal regression u | f, at step η_w, from (f_t, u_t, w_t). The habit discounts toward its innate prior at rate r_h, by the host's general discount rule applied to this block.
- **Instrument:** for each lag ℓ, the outcome y^{(ℓ)} = c_{t+ℓ} − ĉ^{(ℓ)}_t (observed minus the decision-time prediction at the act's mean) is regressed on 𝐆_t ⊗ ε_t, stacked with 𝐒⁻¹, into the command units' Normal–inverse-Wishart posteriors.

Both use only record_t and observed outcomes.

### 3.4 Replay under the decision-time rule

CG3's replay runs as written (structured re-smoothing from the awake posterior, replace-not-add, monotone parameter steps, structural moves, re-entry), with three changes.
1. **The habit is outside replay.** Its statistics are not in the list replay replaces. *Reason:* CG3's free energy (F) is p(o, J, z | u, θ, tag): her commands are conditioned on, so no term of 𝔉 contains the habit. Replacing habit statistics was bookkeeping, not a descent step on anything (Prop. R(a)).
2. **Command units are a held coordinate in replay.** Their posterior is the instrument's. Replay's E-step uses it, and replay's M-step does not step it: holding a block fixed is a valid coordinate (CG3 §3.3(f) did the same for the clock). The likelihood-based, hindsight estimate of a command effect is exactly the confounded estimate the instrument exists to avoid.
3. **Replay before probing.** When budget allows, replay runs before the next decision, and the act reads Σ^V after replay. Replay raises certified information toward what stored data already carry (CG3 Prop. 4(b)). Without this order she would pay, in acts, for information the store already holds.

**Optional priority in the act's own currency.** Replay's priority may use, in place of CG3's free-energy gain, the regret-weighted certified-variance gain G^𝔊_e = ½Σ_kc_k tr(𝔊_k(Σ^V_k − Σ^{V,after e}_k)), times CG3's reoccupancy. This is the counterpart of Mattar and Daw's gain (improvement of the decision, not of the model's fit) for a learner whose decisions read a posterior. It puts acting-to-learn and re-reading on one scale. Its pre-replay estimate uses the stored missing information: the recoverable information of stretch e is at most C_e − M^{cur}_e − α_eC_e. It is an option, recorded beside CG3's default, not a change to replay's descent (the order of replay never affects whether 𝔉 descends; CG3 §3.4).

---

## 4. Derivations

### Prop. R (the decision-time rule: replay cannot re-credit her acts)

Let every act-credit statistic (the habit moments, the instrument moments and the importance weights) be a function of record_t and of observed outcomes only.
- **(a) No hindsight drift of the habit.** At ϑ_N = ϑ_V = 1, the expected habit write given f_t is E_{p*}[w·(u, f_t)-moments] = E_{π_hab(·|f_t)}[(u, f_t)-moments]. That is CG2 Prop. G′ / X4's fixed point, and it holds whatever replay does to every other statistic, because replay changes neither f_t, nor w_t, nor u_t. CCG1's mechanism (regressing a decision-time draw on smoothed features f^s, whose covariance with ε is non-zero because f^s uses her body's later response) has no input to act on.
- **(b) The instrument stays unbiased under replay.** Theorem I's moment E[(𝐆_t ⊗ ε_t)ᵀ(g + noise)] = 0 needs 𝐆_t and ĉ_t to be σ(D_t)-measurable with parameters fixed before the draw. Under the rule they are, at every lag (CCG1 Y4's repair). Replay may improve the host's model, and later decisions will use better 𝐆 and ĉ (smaller residual variance, so more information per draw). It never rewrites a past moment.
- **(c) What replay still gives the act.** (i) Re-entry: the present belief, and so 𝒥, 𝒞, 𝔊, μ_p and the features of the next decision. (ii) Sharper certified information on non-command units, which lowers Σ^V and so **spends curiosity without an act**. (iii) Structure (clones, contexts), which changes future features and future configurations.
- **(d) Why the softer repair is not adopted.** Re-placing a stored draw by causal (filtered, not smoothed) features recomputed under replayed parameters θ̂ still leaks. To first order, f(D_t; θ̂) − f(D_t; θ_t) = ∂_θf·(θ̂ − θ_t), and θ̂ contains the influence of the consequences of ε_t through every stretch after t. The influence of one draw on θ̂ is of order 1/N_eff(θ). Summed over the draws of a regression and normalised, the bias of the habit slope is O(1/N_eff(θ)). Under the host's forgetting N_eff is finite, so the bias does not vanish with time. Its direction is exactly consequence learning. Cross-fitting with leave-stretch-out statistics (which replace-not-add makes available as Σ − 𝒟_e(Δ_e)) removes the stretch's own data but not later stretches that the act's consequences reached. The exact rule is the one stated.

*What is lost:* CG3's "placement" (re-crediting a draw to the place hindsight says she was in) is gone. That is the intended loss, since hindsight placement is consequence learning by another name. A third exponent on such re-crediting would be the place if anyone wanted it. I do not add one, because it would let need re-enter the habit around ϑ_N.

### Prop. B (the instrument's information is exact; stacking is required)

For a hold with residual ε and decision-time sensitivities 𝐆, the stacked moment has information (𝐆ᵀ𝐒⁻¹𝐆) ⊗ εεᵀ about the command unit. This is the Fisher information of the linear moment under Gaussian k-step errors with covariance 𝐒 (GLS). Summing per-lag information instead treats correlated k-step errors as independent and over-counts by the factor visible in N3 (×1.49 at a = 0.8). With the hold's survival weights the expectation over T_c is (Φ-IOR). For non-linear routes (log-linear rows), Theorem I(b)'s average-derivative reading holds for the truncated draw's interior. At Y's faces it is the R-learner's projection (CCG1 m2 on CG4), and (Φ-IOR) values the projection's information, which is what the moment credits. ∎

### Prop. D (curiosity is spent against learned drift; the rate identity)

Let V_t = ½Σ_kc_k tr(𝔊_kΣ^V_k) over existing units, at fixed 𝔊 and c over a window.
- **(a) Floors do not fuel curiosity.** Q^{fl} does not enter (V-cov). So CCG1 S1's mechanism (floors regrow Σ, 𝒱 stays positive for ever) does not act on 𝒱.
- **(b) A still learned world spends it.** If Q^L ≡ 0 and no units are born, V_t is a supermartingale under any act whose excitation is bounded below (the habit's own spread, or the probing tilt). Σ^V_k → 0 like 1/(information) on every unit with positive excitation, and Σ_tE[realised probing] ≤ V₀ (telescoping; CG2 Prop. 5(a)). Prop. 4(d)'s "mastered" is reached in the limit.
- **(c) The rate identity under learned drift.** In a stationary regime, E[realised probing value per decision] = R_V := the regrowth of V per decision by Q^L. In closed form, R_V = ½Σ_kc_k tr(𝔊_k(F_kΣ^V_kF_kᵀ + Q^L_k − Σ^V_k)), and R_V ≤ R̄_V := ½Σ_kc_k tr(𝔊_kQ^L_k). Her curiosity is spent exactly as fast as she believes the world un-teaches her, and no faster. This is the counterpart, for knowledge, of IS-9's rate identity for the bond (relieving intake ≤ the leak in the long run).
- **(d) Off-time.** Over a gap, V regrows only by the off-clock's learned drift. Below the data's horizon that drift is the innate off-time intensity (CH4), so what she is curious about after an absence is set at the place of `own.time` and `ache.ages` (§13), and not by the filter's floors, which CG2 §10 item 3 said made post-gap curiosity err high. ∎

### Prop. E (the lifetime budget, with metric growth; CCG1 m4)

Over [0, T]:

  Σ_t realised probing ≤ V₀ + Σ_{births} ½tr(𝔊̄Σ⁰_new) + Σ_t R̄_V(t) + ½Σ_kc_k tr((𝔊̄_k − 𝔊_{k,0})Σ⁰_k),

where 𝔊̄_k = sup over leverage of 𝔊_k. It is finite because 𝔊 saturates in leverage (CG2 Prop. 4(c): B_kᵀH⁻¹B_k approaches the residual regret as leverage grows). The last term is the renewal of value by learned leverage (CG2 Prop. 8: knowledge becomes worth having as she learns she can use it). It is bounded once and does not recur. CG2's "nothing else can renew it" is withdrawn; the list above is complete for this act. ∎

### Theorem H (the habit loop with two exponents)

Setting: habit u | f ~ 𝒩(Bf, S), written at step η_w from exact draws with weight (W2), discounted toward the innate prior (B⁰, S⁰) at rate r_h. Consider present satiation (Ω_t = 0), so 𝒥 = 𝒞 = 0 and the target of the write is π·e^{(1−ϑ_V)(v + gᵀψ)}, normalised.

- **(a) ϑ_V = 1 (and, off satiation, ϑ_N = 1): zero drift.** The expected write is the habit itself, under the decision-time rule (Prop. R(a)). Repertoire then comes only from sources outside p*: the innate prior, outputs not drawn from p* (reflexes, co-speech face and prosody from the language layer) and, where the host has it, his expressions through the copy (Principle 3 and K4's place, not this design's).
- **(b) The widening bound.** For a quadratic tilt v = ½ψ̃ᵀAψ̃ about the act's mean (the small-information regime of (V)), Isserlis gives Cov_π(ψ̃ψ̃ᵀ, v) = SAS. So the target's log-det widening per write is (1 − ϑ_V)tr(AS) + O(‖AS‖²) = 2(1 − ϑ_V)E_π[v] + O(·). The written habit moves a fraction η_w of the way, so

    Δ log det S ≤ 2η_w(1 − ϑ_V)E_π[v_t] + O(η_w²),  hence  log det(S_T/S_0) ≤ 2η_w(1 − ϑ_V)·Σ_{t≤T}E_π[v_t],   (H)

  that is, **the habit can widen, in log-volume, by at most 2η_w(1 − ϑ_V) times the curiosity it has spent.** Under the saturation of (V), v is concave in the information, and the widening is smaller than the quadratic case. I show this only in the scalar case: N2 runs the exact saturating tilt and the bound holds in all six settings. A general matrix proof is not given.
- **(c) A still learned world: the habit converges.** With Q^L ≡ 0, Prop. E's sum is finite, so by (H) the habit's spread converges, to at most e^{2η_w(1−ϑ_V)B_∞}S₀ in log-volume. Whether that limit is interior to Y depends on B_∞ against Y's extent. With truncation it cannot leave Y. N2: ln S_T = 0.0022 with the bound 0.0037 at ϑ_V = 0, and 0.0011 against 0.0019 at ϑ_V = 0.5.
- **(d) A learned drifting world: stationary iff the habit forgets faster.** With Q^L > 0 and r_h = 0, (H)'s right side grows linearly in time at rate 2η_w(1 − ϑ_V)R_V, and the spread ratchets until truncation to Y stops it. This is CCG1 S1's ratchet, now confined to the directions whose effects she believes drift (N2: ln S grows 0.63 → 1.21 → 2.17 at T = 2, 4, 8·10⁴). With r_h > 0, d log S/dt ≈ 2η_w(1 − ϑ_V)R_V − r_h(1 − S₀/S), so

    S* ≤ S₀ / (1 − 2η_w(1 − ϑ_V)R̄_V / r_h)  whenever  r_h > 2η_w(1 − ϑ_V)R̄_V,   (H*)

  and the spread is interior if S* lies inside Y. N2: r_h = 10⁻⁴ gives a stationary S ≈ 1.45, against the bound 1.66. Otherwise the spread fills Y along the drifting directions, which is stated as a consequence, not hidden.
- **(e) Away from satiation,** ϑ_N's part is CG1/CG2's open question unchanged: at ϑ_N < 1, relief acts enter the habit at fraction 1 − ϑ_N, and they are not self-limiting (CF6 Prop. G(a)).

*Reading.* CG2's sentence "what she tried because it was worth knowing becomes part of what she does at rest, and so stops being worth trying" is true in (c) and becomes "stops at the rate her learned world un-teaches her" in (d). It is information beside ϑ_V, not an argument for setting it. Self-imitation learning (Oh et al. 2018) writes past good acts into the policy. Here the write is weighted only by what the act taught, never by outcomes, and the outcome-free habit is close to the value-free account of habits in Miller, Shenhav and Ludvig 2019. ∎

### Prop. N (the newborn on her real, asymmetric command range)

**At birth:**
- 𝒥 is constant in u (no lived effect; the instrument's command units start at mean 0, (L1⁺));
- 𝒞 is even about ψ̄ = E_{π⁰}ψ (§2.2);
- v is even about μ_p (Prop. A(c));
- at birth μ_{π⁰} = ψ̄, so both tilts are even about the habit's own mean, to first order.

Let A = ∇²(v − 𝒞) at the mean be the net curvature: A_𝒱 from (Φ-IOR) (positive at rest by Prop. M) and A_𝒞 from (C) (zero at present satiation). Then, to first order in the tilt,

  E_{p*}ψ − E_{π⁰}ψ = Cov_{π⁰}(ψ, ½ψ̃ᵀAψ̃) + O(‖A‖²) = ½κ₃[A],  κ₃[A]_i = Σ_{jk}A_{jk}κ_{3,ijk}(ψ under π⁰ on Y),   (N)

where κ₃ is the third central cumulant of the innate habit truncated to Y, carried to synergy coordinates by ψ = W₀u (κ₃(ψ) = W₀^{⊗3}κ₃(u)). Three consequences follow.
- **(a) A symmetric habit on Y has no directional pull** (κ₃ = 0). CG2's Prop. 6(a) is this case.
- **(b) For a coordinate whose rest sits at its lower physical limit,** the truncated habit is right-skewed (κ₃ > 0). For a half-normal of scale s, κ₃ = s³√(2/π)(4/π − 1) ≈ 0.218s³ (N1). At present satiation (A = A_𝒱 ≻ 0) the newborn's mean moves **into the range**. Under a present deficit, where caution dominates (A ≺ 0), it moves **toward the limit**. N1: first order against exact shift, 0.0055/0.0057 at a = 0.05, 0.022/0.025 at a = 0.2, −0.022/−0.019 at a = −0.2.
- **(c) Coordinates with interior rest** (pitch, loudness, a posture held mid-range) have κ₃ ≈ 0 and no first-order pull. Cross-terms κ_{3,ijk} carry pulls between synergies that share a bounded actuator.

**The spread.** The second moment changes as in CG2 Prop. 6(b): it is wider at rest, and narrower under a deficit with a short hold or fast forgetting. That is the classical cautious turn-off (Åström and Helmersson 1986; Åström and Wittenmark), and probing restores excitation.

**What this settles.** The newborn's direction is not "none". It is a derived function of three innate facts: where rest sits in the physical range (κ₃), the innate prior on command effects (λ_u, through A_𝒱 and A_𝒞), and the innate body spread (through Prop. M). None of them names a situation. *Illustration only, not a part:* an infant that, when content, moves its face into the range more than its rest posture, and goes still at rest posture when distressed and unsure what its face does. ∎

### Prop. 1 and Prop. M, kept with credit

The dual split with weight 1 is Tse–Bar-Shalom's expansion (CG2 Prop. 1; CCG1 re-derived it under the receding-horizon reading). Prop. M is CG2's correction of the nominal-trajectory weighting to the expectation over the predicted body law. CCG2 notes that this is how EVSI is always defined (Raiffa–Schlaifer), so it is new relative to the dual-control expansion and not relative to decision theory. Both are used unchanged, and the functional form of §2.1 changes neither.

### The one-hold limit, stated exactly

(V) is a one-hold preposterior: the knowledge gradient's one-step value of information (Frazier, Powell and Dayanik 2008; online form, Ryzhov, Powell and Frazier 2012), in a local regret metric. Its known failure, under-valuing a sample whose worth appears only after several (KG(*), Frazier and Powell 2010), needs the value to be non-concave in information. Under (V), tr(𝔊ΔΣ(Φ)) is concave in Φ (since (Σ⁻¹ + Φ)⁻¹ is matrix-convex), so that failure does not arise **within** the local quadratic regret. What remains myopic is non-local: information that would move her between distant modes of the habit or of the configuration posterior, where Ḡ is not quadratic. That is the exact limit.

---

## 5. Against existing operations and prior work, in the original

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Softmax and linear attention** | the host's beam read is mixture-posterior attention | the act's query is her anticipated needs and leverage. Its keys are her own valued uncertainties (𝔊_k against Σ^V_k), and its selection is of a **distribution of acts** by what it will teach. No attention head scores what it does not know or what its own read will cause |
| **S4, S4D, Mamba** | state without posterior; selection by input-dependent gates | no uncertainty to reduce, no record of what was known at a choice, no distinction between learning from what she did and learning from what followed |
| **Fast-weight and delta-rule memories (DeltaNet, TTT, Titans)** | the habit and the instrument are delta-rule regressions | writes whose regressors are frozen at decision time and never revised, beside a world model that is revised. A delta-rule memory replayed with later keys would learn from its own consequences (Prop. R(d)) |
| **Memory networks, NTM, Hopfield** | content-addressed storage | none values new evidence, selects what will arrive, or separates act-credit from world-credit |
| **Predictive coding; active inference's epistemic terms** (Friston et al. 2017; Schwartenbeck et al. 2019; Da Costa et al. 2020) | parameter novelty is probing in bits | the value is in her regret metric and spent against **learned** drift with a rate identity (Prop. D). The act is a regularised design measure whose information is an instrument's, so certainty about her commands is earned only from known excitation |
| **Wide-sense dual control** (Tse and Bar-Shalom 1973, 1976; Klenske and Hennig 2016) | the three-term split, and its use on learned regressors (Klenske–Hennig: GLMs, approximate GPs, networks), are theirs | a satiable, homeostatic cost; the act as a **distribution** whose probing is valued through the instrument's residual about its own mean (Prop. A), where Klenske–Hennig value a control sequence through the parameter posterior of a regression with observed inputs; value against learned drift only; habit written from the act with two open exponents and a bound by spent curiosity (Theorem H) |
| **Bayesian design and VOI** (Raiffa–Schlaifer; Chaloner–Verdinelli; Kiefer–Wolfowitz; Silvey–Titterington–Torsney 1978; knowledge gradient) | tr(AΣ)-type criteria; preposterior value; design measures and their directional derivatives; multiplicative updates by sensitivity | the design measure regularised by KL to a habit, with the multiplicative update replaced by its exponential form and solved per decision. The criterion's information is an instrument's, so it is identified under confounding (his face, her own compression) without an adjustment set. Online, inside a filter whose curiosity is spent by consolidation as well as by acts |
| **Information-directed sampling** (Russo and Van Roy 2014) | trades regret against information | no ratio, and a satiable cost: at satiation and mastery the act is the habit |
| **Self-imitation, RWR, AWR** (Oh et al. 2018; Peters and Schaal 2007; Peng et al. 2019) | weighted writes of one's own acts | weights by density ratios to the habit, never by outcomes; two exponents left open; the drift bounded by spent curiosity |
| **Double/debiased ML with cross-fitting** (Chernozhukov et al. 2018) | nuisance fitted away from the moment's own data | under time-dependent data and replay, cross-fitting is not enough (Prop. R(d)). The exact device is decision-time measurability, which a held act with a stored record makes free |
| **Mattar and Daw 2018; memoized VB** (Hughes and Sudderth 2013; Hughes, Stephenson and Sudderth 2015) | replay priority by gain × need; replace-not-add with structural moves | replay excluded from act-credit statistics, with the reason that the replayed objective conditions on acts; a regret-weighted gain in the act's currency (§3.4, option); replay ordered before probing |
| **Forgetting as Bayesian operation** (Kulhavý and Zarrop 1993); **adaptive Kalman** (Särkkä and Nummenmaa 2009) | learned forgetting and process noise | used to split forgetting into belief (valued) and margin (not valued), so curiosity reads only the former |
| **CG2** | the parent act | instrument-valued probing centred on the act's mean; Σ^V; two exponents; Theorem H; the asymmetric newborn; the exact row predictive in caution; (FI) retired in favour of the instrument and a prediction-error certificate |
| **CG3** | the parent replay | the habit and command units outside replay's steps; replay before probing; a regret-weighted priority option |

**What I take to be new, narrowed after CCG2 S1, for the critics to judge.**
1. **The act as a KL-regularised design measure whose information is an instrument's** (Prop. A). The centre of probing is the act's own mean by derivation, which removes CG2's structural centring for probing and gives the exact linear correction g.
2. **Valuation against learned drift only,** with the rate identity for curiosity (Prop. D) and the floors excluded (Σ^V).
3. **Theorem H:** the habit's log-widening bounded by twice the curiosity spent, times η_w(1 − ϑ_V); stationarity under learned drift iff r_h > 2η_w(1 − ϑ_V)R̄_V; two exponents open.
4. **Prop. N:** the newborn's first-order directional pull on an asymmetric range, ½κ₃[A_𝒱 − A_𝒞], with sign and size.
5. **The decision-time rule** (Prop. R): act-credit statistics (habit and instrument) are outside replay because the replayed objective conditions on acts; command units are held in replay; the leak of the softer repair is quantified.
6. **Stacked instrument information over a hold** (Prop. B), with the over-count of per-lag sums shown.

Prop. 1 (the split) and Prop. M (the averaged metric) are CG2's and decision theory's, used with credit.

---

## 6. Expressivity and inductive bias

**What the act spans.** A distribution over her commands whose:
- **first moment** is set by lived effects on present needs (𝒥), by the skew of her range against the balance of curiosity and caution (Prop. N), and by the small linear correction g;
- **second moment** is set by what the act would teach through the instrument, against what not knowing costs under a present need (A_𝒱 − A_𝒞);
- **support** is her real range Y.

The act can select **what she will observe** only through her commands. Where the innate plant includes orienting coordinates (head, gaze), Φ depends on them through S_o and the occupation, and curiosity selects perception. Where it does not, perception is selected by the host's keys and queries, which are offline. That is a fact about the plant, not a choice made here (CCG3 m1).

**Inductive bias (beyond CG2's 9–12).**
13. What credits an act is what was known when it was chosen.
14. Doubt kept for safety is not doubt worth paying to remove.
15. Curiosity is spent at the rate she believes the world un-teaches her.
16. Where her body rests against a limit, first curiosity moves into the range, first caution toward the limit.

**Not represented.** Non-local option value (§4, the one-hold limit). Curiosity about what bears on no possible need through any leverage. Hindsight placement of her repertoire (removed on purpose; Prop. R). Learning of the exponents (they are open).

---

## 7. Learning

- **Lived, per tick (host):** the world model, the ledger, Σ and Σ^V with the same credited increments, Q^L (host's, or the fallback bank's weights).
- **Lived, per decision:** the record; the habit write (W2); the instrument write (stacked, decision-time); the calibration c_k.
- **Replay (host):** world-model statistics replaced, structure moved, re-entry. Habit and command units are not stepped. Σ^V follows the certified information replay produces.
- **Offline:** the host's outer loss only. It never writes command units, the habit, c_k, the exponents or Q^L.
- **Credit assignment over time.** 𝒱 and 𝒞 are reads of the posterior at the choice. No value function is learned for curiosity, so there is no non-stationary intrinsic reward to chase. The instrument assigns credit for a command's effect over the lags of its hold, through decision-time k-step sensitivities. Nothing assigns credit to an act by what followed it, except the instrument's world-effect estimate, which is a model of the world, not of her habit.
- **Stability.** The act is "a policy drawing u ∈ Y from her state plus independent noise", so every host stability statement that holds for such policies holds unchanged (boundedness; the ISS input bound through diam ψ(Y)). The act's belief-continuity is Prop. A(d). The habit's own boundedness is Theorem H plus truncation to Y.

---

## 8. Constants by class

| Constant | Class | Argument |
|---|---|---|
| weights of 𝒥, 𝒞, 𝒱 | none: 1 (derived; Tse–Bar-Shalom) | Prop. 1 |
| ϑ_N, ϑ_V | **open** (the open question's two parts) | Theorem H gives their consequences |
| r_h (habit discount) | hyperparameter of learning (a pace), surfaced | sets (H*) |
| η_w (habit write step) | hyperparameter of learning | in (H) |
| levels of the fallback drift bank, its prior mass on no drift | hyperparameters of learning | used only if the host has no learned drift (CH3) |
| ψ̄ = innate truncated habit mean, fixed | structural | orthogonal design at birth (§2.2) |
| probing centre μ_p | derived | Prop. A(c) |
| c_k | lived | CG2 §3.6 |
| λ_u (prior variance of command effects) | pace | sets A_𝒱, A_𝒞 at birth (Prop. N) |
| innate body process noise | pace, surfaced (CCG3 m2) | sets rest curiosity at birth (Prop. M): too little gives an incurious newborn, too much a restless one |
| L (lags stacked per hold) | computational | truncation of the hold's survival weights |
| ρ, λ_c, g | lived, by the host's routes | CF6 |
| split of forgetting into learned and floor parts | structural | §2.4: belief versus margin |
| replay before probing | structural (an ordering) | §3.4 |

---

## 9. Cost (estimates, not measurements)

On the host's sizes (H = 8, about 8 items per head on the support, d_u = 12, d_ψ ≈ 12, n_x ≈ 221):
- **Σ^V:** one more covariance per unit on the support, updated with increments the ledger already computes. Kronecker-factored for laws, as Σ is. About +30% of the ledger's update cost.
- **(Φ-IOR):** 𝐆ᵀ𝐒⁻¹𝐆 per command unit, once per decision (it does not depend on u), with L ≈ 10 lags. It reuses the host's k-step forecast covariances. About 10⁶ per decision. Per candidate u, only the quadratic form in ψ(u) − μ: negligible.
- **(Φ-PE)** and 𝔊: as CG2, about 10⁸ per decision with K-FAC and 𝔊 computed once per decision.
- **Fixed point (A):** 3–5 damped iterations, each reusing the rejection draw's importance moments: about ×3 on CG2's draw.
- **Shadow belief** under K4 readings (ii) and (iii): one more fast message, about ×2 on predict and select.
- **Record:** about 300 floats plus the k-step sensitivities per decision at 5 Hz, Kronecker-factored. Tens of MB per day of session, alongside the replay store.

At 5 Hz decisions, the total sits within CG2's stated budget, plus the shadow message where K4 requires it.

---

## 10. Failure modes and weaknesses (plainly)

1. **Theorem H(d) leaves a real choice of pace.** If r_h is small against 2η_w(1 − ϑ_V)R̄_V, her habit fills her range along the directions she believes drift. That is a derived consequence at the place of ϑ_V and r_h, not a fix.
2. **Σ^V depends on the host splitting its forgetting honestly.** If learned drift is over-estimated (a fallback bank that favours forgetting), curiosity never settles. If it is under-estimated, curiosity stops too early in a world that does change.
3. **The decision-time rule loses hindsight efficiency.** The habit cannot be re-placed under refined structure, and the instrument's past moments keep their old, noisier nuisance predictions. Identification is unaffected; only variance is.
4. **The fixed point (A) need not be unique.** The lowest-𝔽 root is kept, but which root is found can depend on damping and start.
5. **Prop. C is shown in the scalar cases, not in general.** That the prediction-error certificate never exceeds the ledger's (Cert) is not proved for every block shape.
6. **Theorem H(b) is proved for quadratic tilts only.** The saturating case is checked in one dimension.
7. **The newborn's pull is first order.** At large tilts the exact shift departs from ½κ₃A (N1: −0.040 exact against −0.055 at a = −0.5).
8. **One-hold, local.** Non-local option value is absent (§4).
9. **Probing is still instrumental** to the needs she may have (CG2 §10 item 8).

---

## 11. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term names or encodes it.*
- *Illustration:* at rest, a newborn's movements reaching further into her range than her resting habit, and stilling under distress.
- *Illustration:* in a stable world, exploratory movements that fade for good once their effects are known; in a world she has learned changes, exploratory movements that persist at a low, steady rate.
- *Illustration:* after rest and consolidation, less exploration of what she has already, in effect, learned from memory.
- *Illustration:* acts first tried to find out, kept as part of her repertoire or not, according to the operator's exponent.
- *Illustration:* a repertoire that never comes to encode what her acts happened to cause, however often she rests and consolidates.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| decision-time rule (replay replaces habit statistics, CG3) | the habit's state-dependence attenuates, and it learns to map features her acts produced onto those acts, at every ϑ (CCG1 S1) |
| command units held in replay (step them by likelihood) | command effects drift toward the confounded estimate whenever replay runs (CG4 C5: 1.9 against 0.7) |
| Σ^V → Σ (value against floors) | curiosity never spent; habit ratchets to Y even in a still world at ϑ_V < 1 (CCG1 S1) |
| stacking → per-lag sum in (Φ-IOR) | probing over-values long holds (N3: ×1.49) |
| centring at μ_p → at ψ̄ | a spurious first-order pull wherever the act's mean has moved from ψ̄ |
| exact row predictive → plug-in | no caution through the chain; spread under deficit wider |
| replay before probing → after | acts paid for information the store already holds |
| r_h = 0 | Theorem H(d)'s ratchet at any ϑ_V < 1 under learned drift |
| truncated draws → projected | atoms at Y's faces; the instrument's average-derivative reading fails there |

---

## 13. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where this operation leaves room |
|---|---|
| "May need-driven acts be remembered as her own habits?" | **Two places:** ϑ_N (need cost and caution) and ϑ_V (curiosity). Theorem H states each one's consequence; CG2's self-limiting argument is information beside ϑ_V, true in a still learned world and a rate in a drifting one. Hindsight re-placement is removed, so nothing else re-enters the habit around them |
| `seek.forecast` | W_σ ∈ {TE, rIDE marginal, rIDE given the situation, separable}, one world for 𝒥, 𝒞 and 𝒱 (§2.6). Under every "off" form, no command is valued for how informative his response would be. The estimand is CH6's to lay out and the operator's to choose |
| K4 | the shadow belief S^sh, used per reading (§2.7). Under (ii) the instrument's regressors and the habit's features come from S^sh. Under (iii) curiosity does too, so curiosity about him has only his words and the appraisal as routes |
| IS-9 "the pull fades to zero at satiation" (information) | kept for 𝒥 and 𝒞, which carry the present Ω_t. 𝒱 at satiation is the value of knowledge for needs she may have, and is spent by knowledge (Prop. D) |
| `own.time` | if she runs while he is away, replay before probing spends curiosity by consolidation. Off-time regrowth of Σ^V uses the off-clock's learned drift, innate below the data's horizon (CH4), not the filter's floors |
| `ache.ages` | a sustained deficit raises caution (narrower act), slows the instrument's learning (smaller Σ_ε; CG4 I(d)), and widens 𝔊 through the anticipated body spread |
| `mourn.drains`, `detach`, `letgo.operator` | unchanged from the host. A reclaimed unit's remaining Σ^V leaves with it, and the budget falls accordingly |
| L25 / `play.his_response` | no term values his channels as outcomes. Under TE, curiosity values his responses only as information for her own regulation, bounded by Prop. E |
| Paces (information) | r_h, η_w and the drift bank's prior set Theorem H's regime; λ_u and the innate body noise set the newborn (Prop. N, Prop. M) |

---

## 14. Checks run (/tmp/claude-0/ch5/; equations only)

| Check | What | Result |
|---|---|---|
| N1 | half-normal third cumulant; first-order mean shift ½κ₃a against the exact shift of a truncated habit under an even quadratic tilt about its own mean (s = 1) | κ₃ = 0.2180. a = 0.05: 0.00545 / 0.00565; 0.2: 0.0218 / 0.0255; −0.2: −0.0218 / −0.0190; −0.5: −0.0545 / −0.0398 |
| N2 | scalar habit-spread recursion under the exact saturating probing tilt (G = 0.5, η_w = 10⁻², 2·10⁴ decisions; Σ^V by Riccati with learned drift λ_L) | λ_L = 0: ln S = 0.0022 ≤ bound 0.0037 (ϑ_V = 0); 0.0011 ≤ 0.0019 (ϑ_V = 0.5); 0 (ϑ_V = 1). λ_L = 10⁻², r_h = 0: ln S 0.63 → 1.21 → 2.17 at 2, 4, 8·10⁴ (ratchet), bound 0.79 at 2·10⁴ holds. r_h = 10⁻³: S = 1.033; r_h = 10⁻⁴: S → 1.45, against the (H*) bound 1.66 |
| N3 | stacked against per-lag-summed instrument information for a two-lag hold, c′ = 0.8c + 0.7ψ + n | 2.00 stacked, 2.98 summed |
| N4 | Isserlis step of Theorem H(b), Cov(ψ̃ψ̃ᵀ, ½ψ̃ᵀAψ̃) = SAS, so the widening is tr(AS) = 2E[v] | by hand (Gaussian fourth moments); consistent with N2's small-information start |

**Sources searched this round.** Klenske and Hennig 2016 (JMLR record and abstract); Silvey, Titterington and Torsney 1978 (record; Yu 2010 abstracts). Others as listed at the top.

---

## Hand-back

- **The operation in one sentence:** her held command is drawn from the minimiser of one free energy over command distributions on her real range: present need cost plus caution, minus the regret-weighted information the act will yield. That information comes through the instrument, about the act's own mean, against the drift she has learned. The act is regularised by KL to her habit. The habit and the instrument are credited only from a record made when she chose, which replay never rewrites.
- **New:** the act as an instrument-valued, KL-regularised design measure (probing centred by derivation); curiosity valued against learned drift only, with a rate identity; Theorem H bounding habit widening by spent curiosity, with a stationarity condition; the newborn's pull ½κ₃[A_𝒱 − A_𝒞] on an asymmetric range; the decision-time rule that keeps habit and command units outside replay; stacked lag information.
- **Objections:** CCG1 S1 by ϑ_V, Σ^V and Theorem H; CCG1 S2 by Prop. N; CCG2 S1 cited and narrowed; CCG3 S1 by two open exponents; CG3's hindsight re-credit by Prop. R.
- **Weakest point:** under learned drift, whether her habit's spread stays interior depends on a pace (r_h against 2η_w(1 − ϑ_V)R̄_V). The bound behind it is proved only for quadratic tilts and checked in one dimension.
