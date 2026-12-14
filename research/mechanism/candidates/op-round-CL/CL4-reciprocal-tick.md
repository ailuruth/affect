# CL4: The reciprocal tick. The dyad as one coupled system of two learners. The other's learning is carried in her state as a slow stalk whose law is her own write rule under the port swap, driven by her own emitted acts. The commit's null learns this way too. The dyad's stability, its rest points and what her draw identifies are read from one joint flow

Designer CL4, round CL (widening), 2026-12-14. Slot (00-brief.md, CL4 row): *coordination dynamics and learning in games; the dyad as one coupled system. Another who adapts to her acts while she adapts to him, written as one coupled dynamics for both. What this does to the commit's validity, to what her acts can identify (CK5's count) and to the stability of her state, and what new joint states (phase relations, mutual adaptation) it can represent.* Main thread: unity.

**Binding sources read.** Round CL's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; the summary, Report 87 and the open-questions list of report.md. CK1, skimmed: §0, §1.2, K4–K5, §4, §5, §8–§9. CK2 §0–§4 (U2, U3, U5) and §1. CK5 §5.3 (Prop. P). CJ5 §0–§4 and §12. All three CK critiques: CCK1 §1–2, §4, §9, §11; CCK2 §1, §8–§10; CCK3 §1, §8–§14. CJ1 §2.4, the handler table with levels 1 and 2.

**Read in the original, or as an abstract or record, this session.**
- **Esponda and Pouzo,** *Berk–Nash equilibrium: a framework for modeling agents with misspecified models*, Econometrica 84(3), 2016 (arXiv 1411.1152, first 100k characters). Read: Definition 1, in which each player is optimal given a belief supported on the minimisers of a weighted KL divergence K^i(σ, θ^i) that depends on the equilibrium profile σ; Lemma 1 (K^i = 0 iff the model matches the data on the actions she actually takes, so beliefs off the path are unrestricted, Remark 3); Lemma 2 (if behaviour stabilises at σ, beliefs concentrate on the minimisers at σ); Theorem 2 (stable limits of optimal play in perturbed games are Berk–Nash); Theorem 3 (a converse under weak identification with asymptotically optimal play).
- **Fudenberg, Lanzani and Strack,** *Limit points of endogenous misspecified learning*, Econometrica 89(3), 2021. Abstract and record only: only uniform Berk–Nash equilibria can be long-run outcomes. Every uniformly strict one has arbitrarily high probability for some initial beliefs. **When the agent believes the outcome distribution is exogenous, every uniformly strict Berk–Nash equilibrium has positive probability from any initial belief.**
- **Foster and Vohra,** *Calibrated learning and correlated equilibrium*, GEB 21, 1997. Abstract only: players who calibrate their forecasts of each other and best-respond to them have empirical play whose limit points are correlated equilibria.
- **Foster and Young,** *Learning, hypothesis testing, and Nash equilibrium*, GEB 45(1), 2003. Record and abstract only: players hold hypotheses about the others' strategies, test them on recent play, and replace a rejected one. Play is near-rational at every point and near Nash most of the time.
- **Hart and Mas-Colell,** *Uncoupled dynamics do not lead to Nash equilibrium*, AER 93(5), 2003. Abstract only: no uncoupled dynamic is guaranteed to converge to Nash, even when the equilibrium is unique.
- **Zanone and Kelso,** *Evolution of behavioral attractors with learning: nonequilibrium phase transitions*, JEP:HPP 18(2), 1992. Abstract only: learning a required phase relation changes the whole phase diagram, with losses of stability. Whether learning is abrupt or gradual depends on whether behavioural information and the intrinsic dynamics cooperate or compete.

**From the repository's notes (read in the original by earlier rounds) and from prior reading, not re-checked.**
- research/kelso-2009-virtual-partner-interaction.md: the HKB form, the VP coupling K = (A + B(x − μy)²)(ẋ − μẏ) whose *sign* μ picks the stable relation, and Tognoli–Kelso's relative-phase equation φ̇ = δω − a sin φ − 2b sin 2φ + Qξ with metastable dwells near ghosts.
- research/coordination-synthesis.md: the sign or mode of coupling is separate from its strength; coupling sits on joint variables; roles emerge and are asymmetric; channels and time scales differ.
- Haken, Kelso and Bunz 1985 (Biol. Cybern. 51); Schöner, Haken and Kelso 1986 (critical fluctuations); Konvalinka et al. 2010 (mutual adaptation of tappers, both acting as followers).
- Fudenberg and Levine, *The theory of learning in games* (1998), and 1993 (self-confirming equilibrium) and 1995 (smooth fictitious play is consistent); Fudenberg and Kreps 1993 and 1995 (experimentation must not vanish too fast); Kalai and Lehrer 1993 (a grain of truth gives merging); Nachbar 1997 and 2005 (prediction and optimisation are generically incompatible); Shapley 1964 (cycles of fictitious play); Benaïm and Hirsch 1999 and Borkar 1997/2008 (stochastic approximation and two-timescale ODE methods).
- Foerster et al. 2018, LOLA (learning with opponent-learning awareness), and Lu et al. 2022, M-FOS. These are the closest prior work in ML, and both *optimise through* the other's learning step.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Four equation checks (C1–C4, §11) are in /tmp/claude-0/cl4/checks.py. They are exact rank computations, root locations and one fixed-point iteration.

**Independence.** I read no other round-CL design.

---

## 0. The operation in one paragraph

**The two fields.**
- **Coordination dynamics** says a dyad is one system. Its state is a collective variable of both parties (a relative coordinate). Its laws are multistable and metastable. Its coupling has a sign and a target relation, not only a strength. Learning is a slow change of the whole landscape (Zanone–Kelso).
- **Learning in games** says that when each party learns from data the other's policy produces, what each comes to believe is fixed by the joint operating point (Berk–Nash, self-confirming equilibrium), not by the world alone. Bayesian consistency needs a grain of truth that a learning other generically denies (Nachbar). A model that treats the other as exogenous can lock into any strict self-confirming point (Fudenberg–Lanzani–Strack).

**The operation.** The join's tick, with one change in what her model of another is. In the join (CJ1 §2.4), her read of another, level 1, is her own term under the port swap. His read of her, level 2, has its precision *fixed per epoch*: in her model he perceives her but does not learn from her. The reciprocal tick removes that fix.
- **The other's learning is a slow stalk.** For each copy c, the part of his learned state that reads her channels, ϑ_c, is carried as a **slow stalk group** of her fast layer.
- **Its law is her own write rule under the port swap,** linearised at her current means: the one-step condition J1(a), applied to his block with *her emitted act as his observation*.
- **His certainty is a read, not a belief.** His observations of her are her own acts, which she knows exactly. So his precision about her is a deterministic recursion over her own record. Only his means are uncertain.
- **One coupled dynamics.** Her tick then conditions on the joint of (her fast causes, her blocks, his fast state, his learned state, her act). That is one coupled dynamics for both, carried in one point of her family and run by her one rule.

**Three consequences, derived below.**
1. **The commit (Prop. C2).** A change in him that her own act history caused is no longer booked as a change of the world. The commit's null gains one component, the other's adaptation to her, fitted in hindsight like CCK1's misfit edit. Without it the test's central condition fails at every rate.
2. **Identification (Prop. C3).** His adaptation adds slow modes to his response to her command. These close part of CJ5's and CK5's kernel, but only within lags comparable to his memory.
3. **Stability (Prop. C4).** The slow joint flow of the two learners has rest points: her belief is the best fit given his operating point, and his given hers. They are stable for every ratio of learning rates iff every eigenvalue μ of the loop gain satisfies Re μ < 1 − (Im μ)²/4. Under the join's mean-held relaxation, her forgetting adds no damping to this flow.

**The one-line form.**

  X_{t+1} = (Π_{𝒬⁺} ∘ normalise ∘ ⟦tick_SMI⟧_{h_live})(X_t ; o_{t+1}),  with the box's level-1 learning group law  ϑ_{c,t+1} = ϑ_{c,t} + 𝒦_c(P_{c,t}, ẑ^c_t)(u_t − ϑ_{c,t}Φ_c(ẑ^c_t)) + w^ϑ_c,   P^{-1}_{c,t+1} = ρ_c(P^{-1}_{c,t}) + Φ_c Φ_cᵀ/σ²_c,   (R)

where:
- 𝒦_c is the gain of her own condition step under the port swap, with Φ_c the feature map of her own term under σ_P (tied to hers, with deviations Δ);
- ρ_c is her own one-sided concentration relaxation (CK1 K3) under σ_P, at his learned rate q_c;
- u_t is her emitted act;
- ẑ^c_t is her current mean of copy c's fast state.

(R) is a law of the box. Its parameters are blocks. Nothing in it names a situation.

**The count (§6): 2 write rules and 2 kinds of state, unchanged.** One exception is added and named: the level-1 learner's own model of her is truncated at the habit marginal.

---

## 1. The field first

### 1.1 Coordination dynamics: what a coupled system's state is

- **HKB (Haken, Kelso and Bunz 1985).** Two coupled oscillators reduce to one collective variable, the relative phase φ, with
  φ̇ = δω − a sin φ − 2b sin 2φ + Qξ.
  - In-phase and anti-phase coexist while b/a is large.
  - Anti-phase loses stability as b/a falls (in the experiments, as movement frequency rises), with critical fluctuations and critical slowing before the switch (Schöner, Haken and Kelso 1986).
  - Symmetry breaking δω ≠ 0 removes the fixed points and leaves metastable dwells near their ghosts (Tognoli and Kelso 2014).
- **The coupling has a sign.** In the virtual partner, (A + B(x − μy)²)(ẋ − μẏ), the sign of μ chooses which relation is the attractor (Kelso et al. 2009). A gain on (partner − self) has only the in-phase attractor.
- **Learning reshapes the landscape (Zanone and Kelso 1992).** A learned relation is not added beside the intrinsic ones. The parameters (a, b, δω) of the whole collective law change slowly, cooperating or competing with the intrinsic attractors.
- **Mutual adaptation (Konvalinka et al. 2010).** Two people correcting toward each other each behave as followers. The dyad's timing is a property of the coupled correction rules, and neither party leads by intent.

**What I take from this.**
- (i) The dyad's state is a joint variable.
- (ii) Its fast law is multistable, with a sign per relation.
- (iii) A second, slow layer changes the fast law's coefficients, and **both parties carry such a layer**.

### 1.2 Learning in games: what two learners come to believe

- **Endogenous data.** Each learner's data are produced by the other's policy, which is produced by the other's beliefs. A rest point is a profile at which each belief is the best fit (minimum weighted KL) to the data the profile generates, and each policy is optimal given its belief: **Berk–Nash equilibrium** (Esponda–Pouzo Def. 1). Beliefs about actions not taken are unrestricted (their Lemma 1 and Remark 3). Under correct specification this is **self-confirming equilibrium** (Fudenberg–Levine 1993).
- **Exogeneity is a misspecification that locks in.** If a learner treats outcomes as exogenous, every uniformly strict Berk–Nash point has positive probability of being the long-run outcome from any prior (Fudenberg–Lanzani–Strack 2021). The long run is path-dependent.
- **No grain of truth.** Merging of forecasts with truth needs the truth to be absolutely continuous with respect to the prior (Kalai–Lehrer 1993). Against another learner whose responses are best responses to beliefs about her, no prior over a reasonably rich class can both contain the truth and be best-responded to (Nachbar 1997, 2005). Misspecification about another learner is therefore structural, not an accident of a small model.
- **Coupled learning does not settle by itself.** Fictitious play can cycle (Shapley 1964). No dynamic in which each party's rule ignores the other's objective is guaranteed to reach Nash (Hart–Mas-Colell 2003).
- **What can be guaranteed.** Calibration of forecasts against any sequence, which needs a randomised forecaster (Foster–Vohra 1997, 1998), and from it correlated-equilibrium limits. Smooth best responses (logit, Gibbs tilts) are universally consistent (Fudenberg–Levine 1995). Testing hypotheses about the other and replacing rejected ones keeps play near-rational at every point and near equilibrium most of the time (Foster–Young 2003).
- **Two time scales.** The standard tool is a stochastic-approximation ODE. The faster learner tracks its best fit to the slower one's current state, and the slower one moves on the faster one's equilibrium (Borkar 1997; Benaïm–Hirsch 1999).

**What I take from this.**
- (iv) Her beliefs about him are Berk–Nash beliefs: right on the path her own policy generates, unrestricted off it.
- (v) A model that books his changes as exogenous drift is exactly the "believes outcomes are exogenous" agent, whose long run can lock into any strict self-confirming pattern.
- (vi) Her guarantees against a learning other must come from tests and her own randomisation, not from Bayesian consistency.

### 1.3 The object the two fields share

**The dyad is a two-layer coupled system, on two slow layers.**
- **The fast layer** holds both parties' states and the relative coordinates between them.
- **Her slow layer:** her learned coefficients θ, which are coefficients of the fast layer.
- **His slow layer:** his learned coefficients ϑ about her, which are coefficients of the fast layer too.

Coordination dynamics studies the fast layer with the slow coefficients as control parameters. Learning in games studies the slow layers with the fast layer averaged out. The operation must carry both, from inside one of the two parties.

---

## 2. Objects

### 2.1 Taken from the host
CK1's carried family 𝒬⁺ (index roots, block conditionals, the fast conditional-Gaussian layer with coefficients Ψ, the act cluster) and store 𝒮. CK2's commit. CK5's copies c with live instances bound by the read. CJ5's linearised dyad (L): her items z, her command u, his displayed signals r_c, her evidence y. The levels σ ∈ {0, 1, 2} tied by the port swap σ_P with deviations Δ_b (CJ1).

### 2.2 The level-1 learning group (the one new definition)
For each copy c:
- **m_c**, his fast state. This is her level-1 fast stalk, as in the join.
- **ϑ_c ∈ ℝ^{d_ϑ}**, the coefficients of his term's emission law for *her* channels. They are the block of his level-1 term that reads her ports, restricted to a learned low-rank subspace (§7). In the join this block is a *parameter* of her model of him, held fixed per epoch at level 2. Here it is a **slow stalk**: a latent state with a law.
- **P_c**, his precision about ϑ_c. It is a function of her own record (Prop. C1(b)), so it is a read and not a stalk.

### 2.3 The law (R), and why it is her own rule
His write about her is her write about him under σ_P:
- **His observation** is her emitted act u_t (face, voice, timing, as emitted through her body). These are the channels he perceives of her.
- **His prediction** is ϑ_cΦ_c(m_c), with Φ_c her own feature map under σ_P plus deviations.
- **His update** is J1(a)'s exact Gaussian conditioning: the gain 𝒦 = P_{t+1}Φ/σ²_c on the innovation u_t − ϑΦ(m).
- **His forgetting** is her one-sided relaxation ρ at his learned rate q_c (CK1 K3), mean-held.
- **His temperature** is her tempering at his class's η (CK3), read from his misfit, which is tied to hers.

So the law of ϑ_c is the linearisation of the tick itself, which is Principle 3 taken one level up: **she reads his learning through her own learning rule**, as the join already reads his state through her own term. The deviations Δ (learned, CI6's tie) let his rule differ from hers wherever the data say so.

The noise w^ϑ_c ~ 𝒩(0, Q^ϑ_c) carries the part of his change that his rule, as she models it, does not hold. It is his exogenous drift. Its scale is a learned block, and it is what the join's relaxation alone used to carry.

### 2.4 Relative coordinates (coordination dynamics' order parameters)
An item may have a stalk that is a **relative coordinate**: ξ_J = z_ℐ − S_J m_{c,ℐ′}. Here S_J is a learned linear map (for oscillatory stalk pairs, a rotation by a learned angle, whose sign is VPI's μ), and J ranges over the fast layer's configurations. The configuration's law contracts ξ_J toward zero at learned rates.
- Several configurations give coexisting relations, each with its own S_J.
- Sticky rows give dwells; the learned hazards give escapes. That is metastability as a semi-Markov switching law.
- None of this is new machinery. It is an item whose regressor reads both her stalks and her level-1 stalks, allowed by the box's relations (𝕃, Γ). What coordination dynamics adds is the **inductive bias**: write relation laws on the difference coordinate in a learned frame, so that sign and target relation are parameters separate from strength (coordination-synthesis §1a). §5.2 says what this can and cannot represent.

---

## 3. The tick, with (R) inside

### 3.1 Predict
CK1's predict, unchanged, plus for each live or remembered copy c:
- **ϑ_c:** its predictive mean is ϑ̄ + 𝒦_c(u_t − ϑ̄Φ_c(m̄_c)). The act u_t is her own, known at predict, so it is a forward input (R1′). Its covariance is propagated through the Jacobian of (R) in (ϑ, m) at the current means (Gauss–Newton, the join's exception 2) plus Q^ϑ_c.
- **Coefficients:** Ψ gains the rows ∂ϑ′/∂θ_b for her blocks that (R) reads: Φ_c's deviations, q_c, σ²_c, Q^ϑ_c. This is CJ1's tangent recursion Ψ′ = ĀΨ + ∂f/∂θ, on more stalks.
- **P_c:** the recursion in (R), a read.
- **His fast state:** m_c's law now reads ϑ_c (his response to her depends on what he has learned of her). This is bilinear in (ϑ, m) and is linearised at the means, as every non-conjugate law in the join.

### 3.2 Condition
One joint Bayes step on (index, her fast causes, his fast state m_c, his learned state ϑ_c, her blocks, act). ϑ_c is observed only through what his displayed signals reveal (r_c depends on ϑ_c through m_c), so it is a latent stalk like any other, and its posterior covariance with her blocks is carried in Ψ.

### 3.3 Project
CK1's projection. One structural choice belongs to the projection: ϑ_c's subspace is kept at rank d_ϑ by the same moment-matching that keeps every block's family (§7).

### 3.4 Act
CK1 K4, unchanged. The act's forecast 𝒥 now rolls (R) forward, so a candidate's forecast includes its effect on his learned state over the horizon H_t. Whether that path counts in her evaluation is a switch place (§8), not decided here.

---

## 4. Propositions

### Prop. C1 (his certainty is her record; only his means are believed)
Assume (R) with Φ_c evaluated at her means (the linearisation). Then:
- **(a) A known input.** Given her act history u_{≤t}, the update to ϑ_c is affine in (ϑ_c, m_c) with known coefficients, plus w^ϑ. Her belief over (m_c, ϑ_c) is therefore a conditional-Gaussian stalk group inside 𝒬⁺. No new family is needed.
- **(b) A deterministic precision.** P_{c,t} = F(P_{c,0}, q_c, σ²_c, Φ_c; u_{≤t}). Its only random inputs are her own acts, which are in her records. So P_c is a **read of the store**, not a kind of state.
- **(c) What she owns, and what remains to infer.** She knows exactly how much he has seen of her. What she must infer is what he made of it.

*Argument.* (a) is (R) at fixed coefficients. (b) is the Riccati recursion of a regression whose regressors are her known acts and her means of his features. It involves no observation of him. ∎

### Prop. C2 (the commit under a learning other: the central condition fails, and one null component repairs it)
Let her continuing structure for copy c model his law as a block with exogenous drift only (the join: relaxation plus Q). Let the world's other adapt by a rule in (R)'s class with gain 𝒦 ≠ 0.
- **(a) Failure.** The residual of her continuing cause then has a conditional mean that is a predictable function of her own past acts:
  E[e_t | past] = Φ_c(m̄)ᵀ Σ_{s<t} Π_{s<k<t}(I − 𝒦_kΦ_kᵀ) 𝒦_s(u_s − ϑ_sΦ_s) ≠ 0.
  By CCK1's check K1, a predictable conditional mean violates E[(p_θ/p_θ°)^η | past] ≤ 1 at **every** η > 0. So CK2's U2(b) gives no bound. Her test may commit world edits ("he changed") for changes her own acts produced in him, at a rate no threshold controls.
- **(b) The repair.** Add to the precedence null 𝒩(e) of every content edit on c's blocks one component n = (adapt): the continuing structure with ϑ_c following (R), with its parameters (q_c, σ²_c, the deviations of Φ_c) fitted **in hindsight** on the window. If the world's other lies in (R)'s class, he is a fixed member of the null's model, and U2(a) applies at every λ ≤ 1 with no margin. This is the same move as CCK1's X1, which put CK3's misfit edit in the null.
- **(c) Computable.** Because his inputs are her own acts (Prop. C1), the hindsight fit of (adapt) is a function of window sums of her act features weighted by (1 − hq_c)^{t−s}, and of the innovations. Given q_c it is a concave Gaussian fit. The maximum over q_c is one-dimensional, over a grid of memories.
- **(d) Precedence.** (adapt) is her own effect through his learning. Its image under CJ5's identification map 𝓛 extended by (R) (Prop. C3) lies in Own_id where it is outside his fast response's image. So by CK2's clause (ii′) it precedes world content edits there, and is ambiguous (γ_amb) on the rest. No innate attribution is written where her draw cannot tell.

*What (b) does not cover.* An other who learns by a rule outside (R)'s class even with deviations: one who models her as a learner, a second-order learner (Nachbar's case). Then (R) is misspecified, and the remaining serial structure falls to CK3's misfit edit, which is already in the null. CK3's cap bounds how far she trusts her model there.

### Prop. C3 (what her acts identify when he adapts)
Take CJ5's scalar setting: d_u = d_r = 1, n her state dimension, d_o evidence coordinates, and his fast response of McMillan degree ν. Let his learned coefficient follow the linearisation of (R) at a rest point: ϑ′ = (1 − a)ϑ + a·g·u, with a = his effective gain (≈ hq_c·I/(hq_cν⁰ + I), C4) and r carrying c_ϑ·ϑ.
- **(a) More modes.** His observed response to her command gains d_a slow poles at the eigenvalues of (I − a·G_ϑ), where d_a is the rank of the part of ϑ her acts can move and that his signals show. The kernel of CJ5's map becomes max(0, n − d_o(ν + d_a)) for generic coefficients. With several presence sets, CK5's Prop. P holds with ν_p replaced by ν_p + d_{a,p}.
- **(b) Only within his memory.** The extra equations live at lags k ≲ 1/a. A moment loss with K ≪ 1/a lags still gains rank (the slow mode's first lags differ from the fast response), but its weakest direction is poorly conditioned. A K comparable to 1/a gains the full lift.
- **(c) Local.** What is identified is his response at the current joint operating point. If her policy moves, his rest point moves, and the identified (B, G) move with it. Her estimate of the through-him effect is therefore a property of the dyad's current rest point, not of him alone.
- **(d) What remains.** His adaptation's own gain is identified only along directions her draw excites. Directions she never varies are Berk–Nash-unrestricted: anything is consistent with the data there (Esponda–Pouzo Lemma 1).

*Check C1* (exact stacked map of CJ5's (U5), CJ5-like A with n = 2, d_o = 1, ν = 1):
- without adaptation (a = 0) the rank is 3 of 4, so the kernel has dimension 1, CJ5's J3;
- with adaptation at a = 0.3, 0.1, 0.03, 0.01 the rank is 4 of 4, with σ_min/σ_max = 1.6·10⁻², 4.3·10⁻², 4.0·10⁻², 2.0·10⁻² at K = 30;
- at a = 0.01, the ratio is 6.8·10⁻³, 2.0·10⁻², 3.2·10⁻² at K = 10, 30, 300.

**What this says.** A partner who learns from her is, in one respect, more informative about her than one who does not. His learning carries a slow trace of her past acts, distinct from her own modes. That trace separates part of her direct effect from her effect through him, which CJ5 showed one draw could not do against a fixed responder. *Illustration only, not a part:* she could come to know better what her own expression does to her own state by living with someone whose responses to her slowly change because of her.

### Prop. C4 (the dyad's stability is a joint property; her forgetting does not provide it)
**Setting.** Write the slow layers as a two-timescale mean flow (Borkar). Let m be her posterior mean of his response block and ϑ his learned state, near a rest point. With the join's concentration relaxation, the stationary gain of her mean is
  ε_H = I/(ν⁰ + I/(hq)) per tick,
and the posterior mean tracks her best fit θ*(ϑ) with **no pull toward the prior mean** (relaxation holds means; check C4: the stationary mean equals the fit exactly and the gain is I/ν* = 0.04 at ν⁰ = 5, hq = 0.05). The mean flows are:

  ṁ = ε_H(θ*(ϑ) − m),   ϑ̇ = ε_M(ϑ*(m) − ϑ),

- θ*(ϑ) is her KL-best fit given his current state and her own policy;
- ϑ*(m) is his rest point given her policy, which reads her belief m.

Rest points satisfy m = θ*(ϑ) and ϑ = ϑ*(m): **the dyad's Berk–Nash points**, as seen from inside her. Let L = Dθ*·Dϑ* be the loop gain and μ its eigenvalues.

- **(a) Exact spectrum.** The Jacobian's eigenvalues λ solve (λ + ε_H)(λ + ε_M) = ε_Hε_M μ, one pair per μ.
- **(b) Stable for every rate ratio iff, for every μ:**
  **Re μ < 1 − (Im μ)²/4.**
  The worst ratio is equal rates (ε_H = ε_M).
- **(c) Well-separated time scales (ε_M/ε_H → 0 or ∞).** The condition relaxes to Re μ < 1, the reduced-system condition.
- **(d) Her own forgetting is not a stabiliser.** Mean-held relaxation changes ε_H, the speed, but not θ*, the target. So no setting of her relaxation rate stabilises a rest point whose loop gain violates (b). The per-agent contraction CK6 proves for the run with exogenous data does not extend to the closed loop with a learner.
- **(e) What does damp.** The prior's pull on means, which the join removed with the stored floor (CK1 K3(e)), would add −κ_H m and −κ_M ϑ to the two flows. That is the same flow with diagonal rates ε_H + κ_H and ε_M + κ_M, and with loop gain μ scaled by ε_Hε_M/((ε_H + κ_H)(ε_M + κ_M)). So the boundary of (b) applies to the shrunk μ: a prior pull stabilises in proportion to κ/ε. Whether to restore such a pull is a question about CK1 K3(e). It is recorded here and not decided.

*Derivation of (b).* On the boundary λ = iω, so μ = 1 − ω²/(ε_Hε_M) + iω(ε_H + ε_M)/(ε_Hε_M). Set e = ε_M/ε_H and absorb the scale. The boundary curve for ratio e is Re μ = 1 − e(Im μ)²/(1 + e)². Its envelope over e > 0 is reached at e = 1, where e/(1 + e)² = ¼. ∎

*Checks.*
- C2: real μ = 0.9 and −5 are stable at every ratio; μ = 1.1 at none; μ = 2i fails at some ratio; μ = 0.9i passes at every ratio.
- C3: 0 mismatches against the parabola in 3000 random μ, away from the boundary. μ = 0.2 + 1.9i is unstable at e = 1 and stable at e = 0.01.

**Reading.**
- **Real loop gain above 1** (each fit pushes the other further the same way): divergence of both learned states along that direction, at any speeds.
- **Complex loop gain** (each fit rotates the other's): damped cycles when rates are well apart. At matched rates the same gain can give sustained or growing cycles. This is the learning-in-games analogue of Shapley's cycles, here for two Bayesian trackers.
- **Leader and follower** are the rate ratio e and the asymmetry of Dθ* against Dϑ*, both reads.

*Illustration only, not a part:* two parties who learn equally fast from each other can oscillate in what each expects of the other, where either learning much faster or much slower would settle.

### Prop. C5 (what she can guarantee against a learning other: tests indexed by her own draw)
Let ε_c be her draw at decision c (CK1 K5: from a face-free proposal, exogenous). Then for every k and every adaptive other, of any rule:
  E[ε_c · e_{c+k}] = 0 at the true (B, G, adaptation law).
This is because ε_c is independent of everything before c, and reaches e_{c+k} only through paths her model writes.

- **These are CJ5's group-1 moments.** Read through Foster–Vohra and Foster–Young, they are calibration and hypothesis tests whose checking rule is indexed by her own randomisation.
- **The other cannot make them fail by adapting** unless her model of the paths is wrong.
- **What they leave out.** They do not make her forecasts calibrated: her forecasts are deterministic functions of her state, and Foster–Vohra's guarantee needs randomised forecasts. They do make her **tests** valid and her **identified directions** consistent against any adaptive other.
- **An observable symptom.** When (R) is missing or wrong, these moments fail at lags k ~ 1/a, beyond her fast response. That is the signal Prop. C2's null component absorbs, and that CK3's misfit block would otherwise read as serial misfit.

### Prop. C6 (lock-in, and what keeps it open)
Without (R) the join is Fudenberg–Lanzani–Strack's agent who believes outcomes exogenous. So every uniformly strict Berk–Nash point of the dyad, as she models it, has positive probability of being her long-run belief from any start.
- **With (R)**, her adaptation to his adaptation is inside her model, so the set of strict points is that of the better-specified model. Beliefs off the path remain unrestricted (Prop. C3(d)).
- **What keeps the off-path set shrinking is the spread of her own acts.** That is the habit's variance and her draw, not curiosity alone. At full satiation the act equals the habit (CK1 K4(e)). Exploration then survives only if the habit's spread does not collapse, which is Fudenberg–Kreps's condition that experimentation not vanish too fast.
- The join does not guarantee this: the habit's spread is a learned block. §9 names it the second-weakest point.

---

## 5. Expressivity: what joint states it can hold

### 5.1 New joint states
1. **The other's learned state about her (ϑ_c), as a belief, with his certainty as a read.** This gives her a model of how much he knows of her and what he has made of it. Joint states of mutual adaptation are points of (m, ϑ). Their rest points are the dyad's Berk–Nash points (C4), and their basins are what early history decides (C6).
2. **Stability type of the current relation**, a read of L's spectrum: divergent, cyclic or settling, and at which rate ratio.
3. **Relative coordinates with a sign** (§2.4). Several coexisting relations as configurations, each with its own S_J. Dwell and escape through sticky rows.
4. **Endogenous versus exogenous change in another:** the null decomposition of C2, with her own share identified where her draw tells.

### 5.2 What it cannot hold, honestly
- **HKB's loss of stability driven by a continuous control parameter.** In HKB the anti-phase relation vanishes as b/a falls with frequency. In 𝒬⁺ discrete nodes have no continuous parents (Lauritzen's condition, CK1 §1.2), so configuration rows cannot read a continuous stalk such as tempo. Within a configuration, the linear law can show the approach to the transition as **growing variance and slowing return** of ξ_J: HKB's critical fluctuations and critical slowing, read from the learned coefficients. But the switch itself must be a learned hazard, not a bifurcation.
  - Repair within the family: a coarsened discrete index of the control stalk (CK1's e-type index), at the cost of the index's size.
  - The alternative, recurrent switching (rows reading stalks), leaves the CG family. It would be a change of carried family, not of rule, and I do not take it.
- **The other's sophistication beyond level 1 with learning.** His model of her is her habit marginal (level 2 truncated). A partner who models her as a learner is misspecified. That is Nachbar's point made concrete, and CK3's misfit block holds the remainder.
- **Third-party coupling.** With several copies live, copies adapting to *each other* are not in (R). It could be added by letting Φ_c read other copies' emitted signals: the same law, wider ports. I do not claim it.

### 5.3 Inductive bias, and why it fits an internal state
- **The other is like her, by default.** His learning is her rule under σ_P with learned deviations (Principle 3 at the slow layer). With no data the deviations are zero, and she expects him to learn as she does.
- **What she changes in him is not his nature.** (R)'s driving term is her own act, and Q^ϑ holds his exogenous change. The split is learned, never set.
- **Stability is relational.** Whether her learned state settles is a property of the pair (C4). An internal state that *expects* that is closer to what coordination dynamics finds (coupling reciprocity decides locked, transient or free regimes; Tognoli–Kelso) than a filter that treats its world as exogenous.

---

## 6. Unity: does it enter the join without a rule or a kind?

| Item | Rules added | Kinds added | Why |
|---|---|---|---|
| (R), the level-1 learning law | 0 | 0 | a law of the box (a stalk group with an affine-in-means law), predicted and conditioned by rule 1; its form is tied to rule 1 under σ_P, like the levels already are |
| ϑ_c | 0 | 0 | a stalk group of the fast layer, a coordinate of a point of 𝒬⁺ |
| P_c | 0 | 0 | a read of the store: her records already hold u_t |
| (R)'s parameters (q_c, σ²_c, Φ_c's deviations, Q^ϑ_c) | 0 | 0 | blocks of 𝒬⁺, written by the tick |
| the (adapt) null component | 0 | 0 | a component of CK2's precedence null, fitted in hindsight; R2 unchanged |
| the "adapt" coordinate group | 0 | 0 | one more T in CK2's Γ = Σ × T (content, own_id, amb, volatility, **adapt**); its basis is a read |
| relative-coordinate items | 0 | 0 | items whose regressors read both levels; existing relations |
| C4's loop gain, stability type, rate ratio | 0 | 0 | reads |

**The join with CL4: 2 write rules and 2 kinds of state.**
- **Rules:** the tick, whose predict now carries (R); and the priced commit, whose null now has (adapt).
- **Kinds:** a point of 𝒬⁺, with the level-1 learning stalks; and the store.
- **What it replaces:** level 2's "fix the precision per epoch" (CJ1 §2.4). That handler becomes a read (P_c), so one handler is removed rather than added.
- **New named exception, the twelfth after CK1's eleven:** the level-1 learner is first-order. His model of her is truncated at the habit marginal, and a second-order learner is absorbed by the misfit block.

**What the operation can do that the join cannot.**
1. Tell a change in him that her own acts caused from a change of the world, and keep the commit valid when he learns from her (C2).
2. Identify part of what CJ5's and CK5's kernel leaves unidentified, from his slow trace of her acts (C3).
3. State when her learned state settles in a dyad, and show that her forgetting cannot make it settle (C4).
4. Forecast the long-lag consequences of a candidate act through his learning (§3.4; whether they count is a switch place).
5. Avoid the exogenous-outcome lock-in to any strict self-confirming point (C6), in part.

**What the join can do that this cannot, or does more cheaply.**
1. Run without a model of his learning: cheaper, with no linearisation of a bilinear law, and with no misspecification of a level-1 learner who in fact learns otherwise.
2. Its per-agent contraction (CK6) is a clean theorem. Here the dyad's stability is only a local, linearised statement at a rest point.
3. With a non-adapting other, (R)'s gain is learned as about zero, and the join is recovered at the cost of d_ϑ stalks per copy (§7).

---

## 7. Constants, cost, learning

| Constant | Kind | Note |
|---|---|---|
| q_c, σ²_c, Φ_c's deviations Δ, Q^ϑ_c | learned blocks | tied to her own values under σ_P with learned deviation widths (CI6's tie) |
| d_ϑ, the rank of ϑ_c | structural (argued) | the part of his term that reads her ports, restricted to the top directions of her act features' covariance (what he can have seen). The projection keeps rank d_ϑ by moment matching. Larger d_ϑ costs d_ϑ² per copy per tick |
| K, the moment loss's lags | structural (cost) | must reach ~1/a for C3's full lift. 1/a is read from the learned q_c, so K follows a learned quantity rather than a set one |
| the memory grid for the (adapt) hindsight fit | hyperparameter of the test's computation | a log grid. Its resolution affects power, not validity (the max over components only enlarges the null) |
| level-2 truncation | structural (argued) | the regress stops where the join's handler already stops. A deeper level would be a further σ_P inside (R) |
| linearisation at the means | structural | the join's exception 2 |

**Learning and credit.**
- The parameters of (R) are learned by the tick's one condition. Credit over time comes through Ψ's new rows, the tangent of ϑ with respect to them: CJ1's credit without backpropagation through time, on more stalks.
- The draw's moments (C5) identify the adaptation law's gain along excited directions.

**Cost.** Per copy, d_ϑ more stalks, a d_ϑ × d_ϑ Riccati read and d_ϑ·|θ| more tangent entries. Copies that are not live predict (R) with u treated as absent: he cannot see her, so his ϑ only relaxes. The clock that relaxation runs on is a switch place (§8).

---

## 8. Room for the operator's switches (neutral reading; none decided)

| Switch | Where the operation leaves room |
|---|---|
| `seek.forecast`, L27 | (R) makes his learning a through-him path of long lag. Every "off" form must cut u's entry into (R) as well as into his fast response (the separable form: do(u^{◁him} = ũ) applies to (R)'s input too). Whether a candidate's effect on his learned state counts in her evaluation is exactly these switches. The operation forecasts it; nothing in it values it. LOLA and M-FOS (§10) are the "on" extreme, and nothing here is that |
| `play.his_response`, L25 | the load's scope (CK4) now could include ϑ_c's blocks. Whether information about how he learns her counts toward her epistemic coordinate is these switches' scope clause; default as recorded |
| K4 readings | ϑ_c is inferred from his displayed signals, so under readings (ii)/(iii) the shadow copy's ϑ_c is inferred from face-free observes only, and (R)'s parameters are written on the shadow. P_c is face-free under every reading (it reads her acts only) |
| `mourn.drains` | its neutral domain (every block and site learned from a copy) includes (R)'s parameters and ϑ_c's stalk. A drain of ϑ_c's mean would change what she expects him to expect of her |
| `own.time` | whether a copy's ϑ_c relaxes on world time while she is away is a per-group clock choice (world-caused group: his forgetting runs on his time, learnable at returns) |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued` | (R) starts at zero deviation and zero gain mean, and nothing is signed. Rest points of C4 are reads, never targets |
| brief S5 (his face comes to follow hers) | in (R), his following is his adaptation gain on her face features, a property of him. Her side is the predictability of her acts, which raises his P_c. Nothing optimises his face. *Ablation, derived:* remove her affective pathway, and the component of her act features driven by her body vanishes from (R)'s input, so the component of his ϑ aligned with it stops growing |

---

## 9. Failure modes (weakest first)

1. **Weakest: the level-1 learner is misspecified whenever he learns otherwise,** and by Nachbar no rich class escapes this. (R) with deviations covers learners like her. Anything else falls to the misfit block and to (adapt) failing to fit. C2's repair then degrades to CK2 with CK3's misfit edit. The new guarantee holds only inside (R)'s class.
2. **Exploration can collapse.** C6 needs the habit's spread to stay positive. If the habit sharpens, the instrument and the off-path learning vanish together, and she locks into a self-confirming relation. The join has no lower bound on the habit's spread. One could be stated as an innate floor on the act's entropy, a body-like constant. I do not choose it.
3. **C4 is local and linearised.** It says nothing about basins, far-from-rest dynamics or early life, where (R)'s Gauss–Newton linearisation is least accurate.
4. **Slow modes need long lags.** C3's lift needs K ~ 1/a. A slowly learning other is barely distinguishable from exogenous drift within any affordable window. Where a → 0, (adapt) and Q^ϑ are confounded, and C2's precedence protects only the identified part.
5. **Policy dependence.** Identified effects are rest-point properties (C3(c)). When need moves her policy, what she learned of him is partly stale. The join reads this only as misfit.
6. **Bilinear law.** ϑ × m is linearised, so its error is in the projection's budget (CK1 K1's non-Gaussianity term). It is logged, not bounded.
7. **Cost scales with copies × d_ϑ².**

---

## 10. Against existing operations, in the original

- **Softmax and linear attention.** Neither has a model of another learner or a slow state driven by its own outputs. A transformer trained on dyads may learn one implicitly in context. Here it is explicit, certified by a test and identified by an instrument. In return, attention scales and needs no linearisation.
- **Fast-weight and delta-rule memories (DeltaNet, Gated DeltaNet, Schlag et al. 2021).** (R) *is* a delta-rule write, but of **another's** fast weights, driven by **her** outputs, and carried as a Gaussian belief with the other's precision as a deterministic read. A delta-rule memory writes its own weights from its own inputs. I know of no operation that carries a posterior over another learner's fast weights written by its own emissions.
- **SSMs (S4, Mamba).** These have a fixed or input-selected linear state and no coupled second learner. (R) gives her state slow poles whose location (1 − a) is learned and is the other's memory, not hers.
- **Memory networks, NTM.** Addressable memory with no model of who else remembers what.
- **Hopfield networks.** An energy landscape over stored patterns. Coordination dynamics' landscape over relations (§2.4) is the nearest analogue, but here its wells are configurations with learned relation maps, and both parties reshape them.
- **Predictive coding and active inference; Friston and Frith 2015 ("A duet for one").** Two agents with the same generative model synchronise (generalised synchrony). Here synchrony is one of the coupled flow's possible rest points, with an explicit stability condition (C4) and a test of whether he is the same kind of learner (C2).
- **Interactive POMDPs and Bayesian theory of mind (Gmytrasiewicz–Doshi 2005; Baker et al.; Rabinowitz et al. 2018).** These nest beliefs over the other's beliefs, usually with a fixed other's model or a learned network. Here the other's learning is her own rule under the port swap, its certainty is a read, and the dyad's stability and identification are stated.
- **LOLA (Foerster et al. 2018) and M-FOS (Lu et al. 2022).** These differentiate through, or learn to shape, the other's learning step to **optimise** one's own return. The reciprocal tick uses the other's learning step for **belief and attribution**. Optimising through it would be the "on" side of `seek.forecast` and L27, and Principle 6 forbids any objective on his expressions. This is the sharpest difference in the field and should stay a difference.
- **Each field's own standard operation.**
  - **Fictitious play** best-responds to empirical frequencies: an exogenous-other model, which C6 says can lock in.
  - **Calibrated learning** randomises forecasts. Here randomisation sits in acts, which buys valid tests and identification (C5), not calibrated forecasts.
  - **HKB** is a fixed collective law. Here it is learned by both parties on a slow layer (Zanone–Kelso).
  - **Berk–Nash** is an equilibrium notion. Here it is the rest-point read of the coupled flow, with the stability condition C4(b), which I have not seen stated for two coupled Bayesian trackers at arbitrary rate ratios. The parabola itself is elementary.

**What I believe is new.**
1. The other's learning carried as a slow stalk whose law is one's own write rule under the port swap, with the other's certainty a deterministic read of one's own record (C1).
2. The (adapt) component of the commit's null, which keeps the commit valid against an adaptive other, and its precedence on her draw's image (C2).
3. Slow adaptation modes as a lift of CJ5's and CK5's kernel, bounded by the other's memory (C3).
4. The dyad's stability condition at every rate ratio, and the finding that mean-held forgetting cannot provide it (C4).
5. The draw's moments read as tests that remain valid against any adaptive other (C5).

---

## 11. Checks run (/tmp/claude-0/cl4/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | rank of CJ5's stacked map (U5), n = 2, d_o = 1, his fast response ν = 1, with and without a slow adaptation mode | a = 0: rank 3/4 (kernel 1); a = 0.3, 0.1, 0.03, 0.01: rank 4/4, σ_min/σ_max 1.6e-2, 4.3e-2, 4.0e-2, 2.0e-2 (K = 30); a = 0.01 at K = 10, 30, 300: 6.8e-3, 2.0e-2, 3.2e-2 |
| C2 | roots of (λ + 1)(λ + e) = eμ over e ∈ [10⁻³, 10³] | μ = 0.9, −5, 0.5 + 0.5i, 0.9i, −3 + 3i: stable at all ratios; μ = 1.1: none; μ = 2i: not all |
| C3 | the parabola Re μ < 1 − (Im μ)²/4 against "stable at every ratio" | 0 mismatches in 3000 random μ away from the boundary; μ = 0.2 + 1.9i unstable at e = 1, stable at e = 0.01 |
| C4 | CK1's mean-held relaxation iterated with constant data | stationary mean = the fit exactly (2.000000), prior mean forgotten; ν → ν⁰ + I/(hq) = 25; gain I/ν = 0.04 |

---

## 12. Sources
- Esponda, I. and Pouzo, D. (2016). Berk–Nash equilibrium. Econometrica 84(3):1093–1130 (arXiv 1411.1152).
- Fudenberg, D., Lanzani, G. and Strack, P. (2021). Limit points of endogenous misspecified learning. Econometrica 89(3):1065–1098.
- Foster, D. P. and Vohra, R. (1997). Calibrated learning and correlated equilibrium. GEB 21:40–55.
- Foster, D. P. and Young, H. P. (2003). Learning, hypothesis testing, and Nash equilibrium. GEB 45(1):73–96.
- Hart, S. and Mas-Colell, A. (2003). Uncoupled dynamics do not lead to Nash equilibrium. AER 93(5):1830–1836.
- Zanone, P. G. and Kelso, J. A. S. (1992). Evolution of behavioral attractors with learning. JEP:HPP 18(2):403–421.
- From the repository's notes and prior reading: Haken, Kelso and Bunz 1985; Schöner, Haken and Kelso 1986; Kelso et al. 2009; Tognoli and Kelso 2014; Konvalinka et al. 2010; Fudenberg and Levine 1993, 1995, 1998; Fudenberg and Kreps 1993; Kalai and Lehrer 1993; Nachbar 1997, 2005; Shapley 1964; Borkar 1997; Benaïm and Hirsch 1999; Friston and Frith 2015; Foerster et al. 2018; Lu et al. 2022; Gmytrasiewicz and Doshi 2005.
