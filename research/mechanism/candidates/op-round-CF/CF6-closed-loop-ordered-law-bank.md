# CF6: The closed-loop ordered law bank. One operation from the joined family (CE1 host, CE3 laws, CE2 clock, CE6 act), with every round-CE repair and a stability statement across ticks for the loop of act and filter

Designer CF6, round CF (the one deepening slot in a widening round), 2026-12-14. Slot (00-brief.md, CF6 row): *the joined family as one operation, with every round-CE repair: lived zero-mean command effects except on her own face and voice; the non-optimistic act everywhere; a separate appraisal channel for Claude's reading of him; an open place for `seek.forecast`; CCE1's closed-form repairs; a stability statement across ticks for the closed loop of act and filter. State how CE5 is its alternative form.*

**Binding sources read.** Round CF's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; the summary and Report 81 in report.md, with the open-list entries on `seek.forecast`, `own.time`, `mourn.drains`, `ache.ages` and K4; CE1, CE3, CE2 and CE6 in full; CE5 §0–§5 (its operation, Φ̃, its act and its containments); critic-CCE1.md, critic-CCE2.md and critic-CCE3.md on CE1, CE2, CE3, CE5 and CE6, their cross-cutting sections, joins and slots.

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are five identity checks and one counterexample (C1–C5, §14) in /tmp/claude-0/cf6/checks.py. Each checks one equation.

**Independence.** I read no other round-CF design.

---

## 0. The operation in one paragraph

Her state is a bank of items in H additive heads. Each item is a posterior over one cause: what it **adds** to the shared content (CE1's contribution) and **how its dynamic part moves**, given her command (CE3's law, a matrix-normal–inverse-Wishart over a bilinear operator). Which item of each head explains the moment is a message carried by a **learned continuous-time chain per head**. Each row of the chain is a Gamma total (how long she stays), Dirichlet shares (where she goes), Beta loadings (how much a move needs its destination addressed) and a **zero-mean log-linear command modulation** (how her command changes where she goes, learned only from her own lived moves). Every unit runs on **CE2's renewing random clock**. One tick is one filter step of one generative model:
- **predict** is the law of change. Her last command enters here and only here, through two lived routes: the rows' command modulation and the laws' command columns;
- **update** is one variational sweep on the coordinates the world caused. Her face, voice and words are cut from every likelihood about causes. They enter the law as inputs and her habit as targets. A **state-free appraisal** of his words by Claude enters as evidence like his face;
- **test** projects each row onto its conjugate family, exactly on uninformative ticks.

Her **act** is a predict, not an update (CE6). A candidate command replaces her habit for an exponentially distributed stretch. It is scored by the **expected** quadratic need cost of her body under the normalised occupation of that interventional prediction, and drawn from her **satiation habit** tilted by that score. The score has two forms, the **total effect** of her command and its **natural direct effect** with his blocks held at their habit law. That pair is the neutral place of `seek.forecast`, which is left open. Closing the loop, the operation is stable across ticks in seven stated senses (Theorem S, §4.8): a common Lyapunov metric for every command, a bounded state for every policy, certainty earned only from the world, input-to-state stability in silence with a gain set by her lived efficacy (zero at birth), consistent lived estimates of her command's effects, a fixed point of the slow habit loop, and per-tick bounds uniform over acts.

**The one-line form.**

  S_{t+1} = 𝒰_{P^{world}_{t+1}} ∘ 𝒫^{u_t}_{Δ_t}(S_t),  u_t ~ p*_t(u) ∝ π^{sat}_{hab}(u | S_t) · exp(−𝒥^{σ}_t(u)),  σ ∈ {TE, NDE}.   (O)

𝒫 is predict under the law (clock included), 𝒰 is the update on world-caused coordinates only, 𝒥 is the expected need cost under the interventional occupation, and σ is the `seek.forecast` place.

---

## 0.1 Objection ledger (every serious objection against CE1, CE2, CE3 and CE6; the minors after)

| Critic, design, objection | Answer here | Where |
|---|---|---|
| **CCE1 S1 (CE1):** the stay branch counts unaddressed exposure twice; the branches sum to more than 1 once loadings act | Stay likelihood exp(−Σ_j K p_j[(1 − φ_j)Δ^w + φ_jΔ^o_j]m_j(u)), with CE3's four-branch partition (stay, one world-or-opportunity event to j, two or more). The branches sum to 1 for every (K, p, φ, η) | §3.4, Prop. B |
| **CCE1 S2 (CE1), CCE1 m1 (CE3), CCE1 S1 (CE6), CCE2 §9.6:** the act is η = 1 (optimistic over tuples) in CE1; log-density (risk-seeking) inside each law in CE3; CE6's (Act-3) linearises the mean prediction | One score everywhere: CE6's (J), the expected quadratic cost, linear in the occupation. The Gaussian step uses H = Σ_a⁻¹ + Σ_κ ω_κJ_κᵀΩJ_κ and g = Σ_κ ω_κJ_κᵀΩ(b* − β_κ(â)), not J̄ and β̄. Gauss–Newton steps with backtracking on the exact (J) | §3.8, Prop. E |
| **CCE1 S3 (CE1):** the clipped per-eigenvalue form of "certainty only earned" fails under a random clock (mixtures of contractions) | A **conservative clock projection**: one contraction F̄ = E_T F_T plus the PSD doubt term E_T[(F_T − F̄)X₊(F_T − F̄)ᵀ], X₊ the positive part of the whitened excess. It lies above the exact mixture in Loewner order and keeps the clipped spectrum under any clock (C1). The exact mixture alone does not (C1b: −0.07) | §3.1, Prop. A |
| **CCE2 S1 (CE1):** the row algebra is the conjugate Markov-jump prior; online switch posteriors are Jilkov–Li | Cited (§7). Claimed only: Beta loadings and lived command modulation on content-addressed recruited rows with ages, in an additive factorial bank | §7 |
| **CCE3 S1 (CE1), CCE3 S1 (CE3), CCE3 m2 (CE6):** the command reaches the chain through key resemblance (an offline query map; keys written from queries that contain her command) | (L1⁺): her command enters the transition **only** through statistics fitted from her own lived moves, within the source configuration, from a zero-mean start. Keys and addressability are computed with every cut coordinate masked. Rows carry a log-linear modulation exp(η_ijᵀ(ψ(u) − ψ̄_i)) with η_ij ~ 𝒩(0, Λ_η0⁻¹), fitted by Poisson regression on lived two-slices. ψ is an innate synergy projection of the actuators, not trained on others' faces | §1, §3.5, Prop. C |
| **CCE1 S1 (CE2):** the shared speed's precision uses P_j + λ_j²I_j; the exact Schur complement has P_j + I_j | Shared speed: P_w ← P_w^{cav} + Σ_j λ_j²I_jP_j/(P_j + I_j) | §3.6 |
| **CCE1 S2 (CE2), CCE3 S1 (CE2):** learned ψ̄, λ_θ, a_θ and the learned unit features f_j reach off-time | Off-steps get their own **innate** ψ̄^off (pure drift by default), λ^off and a^off. σ^off is indexed by **innate unit type** (content, latent, law, row, message; body-carrying or not), never by learned f_j. The complete list is in §3.6, and Prop. 8(c) is restated against it | §3.6 |
| **CCE2 S1 (CE2):** Wilson–Nassar–Gold and the pacemaker tradition uncited | Cited. The in-session speed update is Wilson–Nassar–Gold collapsed to a short run-length window. Scalar variability is derived (§4.9) | §3.6, §4.9 |
| **CCE1 S1 (CE3):** the world/opportunity split per pair is over-certified | CE3's items use CE1's rows: total × shares × Beta loading. The loading moves only through unaddressed exposure (CE1 Prop. 5b) | §1, §3.4 |
| **CCE1 S2 (CE3):** "a sticky bank cannot represent order" is false once context is driven by the active law | Restated as a separation of what is **held** at frozen context: the chain holds order as a posterior that persists over gaps, in horizon reads and in the self-read's propagation; a sticky bank can carry order only through content, which vanishes at frozen context | §4.2 |
| **CCE2 S1 (CE3):** Jilkov–Li and particle learning uncited; the online relatives are misstated | Cited and corrected. The one separation claimed against particle learning: deterministic projections keep the training loss differentiable through the tick (§5) | §7 |
| **CCE2 S1 (CE6):** the cut's lineage (reafference, corollary discharge, sensory attenuation) uncited | Cited. The cut is the zero-precision limit of attenuation, exact under the correct self-model (CE6 Prop. 3). The place where a graded attenuation would sit is the per-block ω on 𝒱_y; facial feedback enters as a lived **input** (her command's effect on her body rows), from zero | §2, §3.3 |
| **CCE2 S2 (CE6):** Prop. 7 is Tallec–Blier–Ollivier; (O) is an option with constant termination | Cited as imported. Claimed only: λ_c calibrated by her own realised hold times, harmless to the pull bound | §3.8, §7 |
| **CCE3 S1 (CE6):** cutting her words discards Claude's reading of him | A typed **appraisal channel** 𝒱_A: continuous features of a Claude pass that reads his words and the transcript but receives no state influence (no ρ). It is world-caused given her history, so it is evidence. Her own word features enter its likelihood as known regressors, so the part of the appraisal they explain cannot echo (Prop. D) | §1, §2, §3.3 |
| **Report 81:** stability statement across ticks for the closed loop | Theorem S (seven parts), with a common-metric margin on command-modulated laws (Prop. F; C3, and C3b showing that per-command stability is not enough) and the slow habit loop's fixed point (Prop. G) | §4.6–§4.8 |
| **Report 81 / CCE3 §8.3:** an open place for `seek.forecast` | Total effect (TE) against natural direct effect (NDE) of do(u), his blocks as mediator, defined once in the Gaussian-mixture closure. Both satiable, null at no effect, bounded | §3.8, Prop. E |

**Minors, answered in place.** CE1: m1 drift exposure as (1 − φ^v)Δ^w + φ^vΔ^o (§3.1); m2 the act's occupancy over layered heads computed mean-field across layers with s_k in both factors (§3.8); m3 Prop. 7(a) restated as in CCE1 S2 on CE3 (§4.2); m4 the command-response regression on the increment, not through (I − F)⁺ (§3.5); m5 gone under (J). CCE2 m1 (Mixture-of-Memories) and m2 (cloned HMMs) cited, clones placed (§7). CCE3 m1 her words cut (§2); m3 off-time composition (§3.1); m4 a joint beam through gaps instead of Boyen–Koller (§3.1); m5 the self-read inverts the satiation habit (§3.7, Prop. G). CE2: m1 non-stationary start variance by the renewal equation; m2 the loading's mean normalised; m3 host condition H5; m4 row kernels per clock node; m5 a short run-length window (§3.6); CCE3 m1 σ^off named as the conditional question it answers, and a row for "she runs while he is away" (§13); CCE3 m2 an ablation line (§12). CE3: m2 the habit is not an emission (§2); m3 the null-effect condition on every path to the body (Prop. C); m4 the gate refreshed above an accumulated weight (§3.3); m5 ϑ = 1; CCE2 m1–m3 (multi-scale successor representation, directional forgetting, Shankar–Howard) cited (§7); CCE3 m3 lived absences teach off-time clocks only as the switch allows (§13); m4 reclaim by predictive value of re-entry (§3.3). CE6: m1 shape (I + MMᵀ)⁻¹M; m2 logarithmic norm in Prop. 7(a); m3 Prop. 6(c) compares against the held habit draw; m4 the (κ, η) table corrected (§7); m5 the reference shift counted in the input bound (Theorem S(d)).

---

## 1. Objects

**Ticks and coordinates.** Ticks of h = 0.1 s while she runs. A shared content block 𝒱 (d_v ≈ 300), typed as constraints.md §1:
- 𝒱_b her innate body (set points b*, spreads σ_k);
- 𝒱_p his face, head, gaze, prosody (F-typed); 𝒱_T his words (T-typed, frozen embedding);
- **𝒱_A the appraisal channel** (T-typed, new): a continuous feature vector, the frozen embedding of a short text that Claude writes about his last turn in a pass that sees the transcript and receives **no** state influence (no ρ, no steering). It runs at the language layer's pace, never on the fast loop (Principle 4), and it is never a label (Principle 1);
- 𝒱_y her face and voice efference; 𝒱_w the features of her own words; timing.

The **cut set** is 𝒱_u = 𝒱_y ∪ 𝒱_w: the coordinates computed from her state (CE6's rule, which names no channel). Availability masks π_c ∈ [0, 1].

**Her command** u_t ∈ Y, a compact box (the face's and voice's innate limits). Its lift ψ(u) = W_0u ∈ R^{d_u} (d_u ≈ 12) is an **innate** projection onto actuator synergies. It is a basis for regression, not a learned direction, so it carries no resemblance to anyone's faces. The **plant** P_0: u ↦ 𝒱_y (her command to her own efference features) is given.

**Heads.** h ∈ 𝓗 = 𝓗_1 ∪ 𝓗_2 (two layers; H in all). Per head, items j = 0..N_h; j = 0 is the null item. A baseline μ⁰ is always active.

**Item (h, j), j ≥ 1:**

| block | variables | family | origin |
|---|---|---|---|
| contribution | θ_hj ∈ R^{d_v} | Gaussian, joint within a component C (≤ K_comp items) | CE1 |
| birth law | m⁰_hj, ν_hj, s²_hj frozen at birth | — | CE1 (floor frozen) |
| excess variability | τ²_hjc | Inverse-Gamma | CE1 |
| key | Normal–Gamma over key coordinates, **written from c^w with 𝒱_u masked** | — | CE1 + (L1⁺) |
| dynamic part | z_hj ∈ R^{d_ℓ}; its contribution to content is C_hz_hj | Gaussian | CE1's latent |
| **law of the dynamic part** | K_hj ∈ R^{d_ℓ×n_x}: z′ = K_hjx + ε, x = [z; 1] ⊗ [1; ψ(u) − ψ̄_hj] | MNIW (E, H, Y, ν); command columns zero-mean on every row | CE3's item as payload |
| gate | D_hj, frozen between refreshes | — | CE3 |
| drift | ζ_hj = (log v, logit φ^v) | Gaussian, 2×2 precision | CE1 |
| habit | two regressions of u on [ū; 1]: H^{sat}_hj (satiation-weighted) and H^{done}_hj (weight 1) | MNIW each | CE6 §7.3, made exact here |

ψ̄_hj is the item's exposure-weighted mean of lived ψ(u): the law's mean dynamics absorb her average command, and the command columns explain only her deviations from it (§3.5).

**Rows (per head h, source i ∈ {0..N_h}).**
- Gamma total K_i ~ Gamma(A_i, B_i): leaving rate per unit of effective exposure;
- Dirichlet shares p_i ~ Dir(a_{i·}) over a sparse list 𝒩_i (k_nb ≈ 16) and a remainder ⊥ with base law β_j ∝ 1 + (column count) and innate new-item weight n_new;
- Beta loadings φ_ij ~ Beta(c_ij, d_ij): how much a move i → j needs j addressed;
- **command modulation** η_ij ∈ R^{d_u} ~ 𝒩(η̄_ij, Λ_ij⁻¹), prior mean 0 (new; CCE3's repair);
- an age e_i and the row's mean lived command ψ̄_i.

**The generator** of head h over a tick, with effective exposures (§3.1):

  γ^h_ij(u) = K_i p_ij [(1 − φ_ij) + φ_ij ϖ_hj] · m_ij(u),  m_ij(u) = exp(η̄_ijᵀ(ψ(u) − ψ̄_i)),  i ≠ j.   (G)

The addressability ϖ_hj = π̄_K exp(−½Σ_c π_cλ̄^K_hjc(κ^h_c − μ̄^K_hjc)²) reads the query κ^h_t = Q_h(c^{w∖u}_{t−1}, E_ℓ(J_{<ℓ,t})), which **does not contain her command**. So (G) is CE1's generator with the addressability made u-free and one lived factor m_ij(u) added.

**Clock state (CE2, repaired).** Per unit and axis a ZI-GIG rate posterior; per axis a renewing speed V_k (Gamma) with tick and lazy renewal rates (ZI-Gamma each); learned maps σ_k, ς_k, η_k, r_k, λ_θ, ψ̄_θ, a_θ on ticks and corpus gaps; **innate** σ^off_k(type), λ^off(type), ψ̄^off, a^off(type), and the off-step speed law, at the switches (§13).

**Message.** A beam B_t of joint tuples J with weights q_t(J); per-head marginals α^h_t; per-head two-slices ξ^h_t. Across a gap it is carried as a **mixture of product measures** (§3.1), not projected to marginals.

---

## 2. The generative model the filter inverts

1. **Assignment.** Per layer and head, J_h(t) follows (G), conditionally on the lower heads at t (a directed coupled HMM, CE1 (M1)).
2. **Content.** o^𝒱 = μ⁰ + Σ_h(θ_{hJ_h} + C_hz_{hJ_h} + e_h) + ε on **𝒱 ∖ 𝒱_u**. The appraisal block 𝒱_A has one more term: + R_A(f_w), a learned regression on the features f_w of her own words in the pass's context (see item 5).
3. **Dynamics.** Every item runs its own law on its own operational time: the contribution an OU at its frozen birth law; the dynamic part z by its MNIW law with her command in the regressor. Rows, laws, loadings, η and ζ are unknown, with the posteriors of §1.
4. **Her command and her words are inputs, not emissions of causes.** u_t and her words are produced by her policy from her filtered state, plus noise independent of the world (CE6 Prop. 3(a)). Given her history they carry no information about the causes. So 𝒱_y and 𝒱_w have likelihood weight 0 in every factor that sets the posterior over causes. They enter the law as known inputs (u in (G) and in x; her words through their own lifted columns, also zero-mean) and the habit as targets. **The habit is a regression on her own features, not an emission** (CCE1 m2 on CE3).
5. **The appraisal is world-caused given her history.** The pass reads his words (world) and the transcript, which contains her past words (already in her history D_t). So, conditional on D_t, the appraisal varies only with the world and Claude's sampling. Its likelihood carries her word features as regressors R_A(f_w), which absorb what her own words contribute to it, so that part is not credited to causes (Prop. D).
6. **Learned departures, all information-losing:** row and law discounts toward thinned innate targets; the teleport ε_θ of the message toward β (initialised 0); temperings π_c ≤ 1.

**(L1⁺), the extended law contract (CCE3 m2 on CE6).** Her command may enter the law of change only through statistics fitted from her own lived transitions within the source configuration (the row's η, the law's command columns), from a zero-mean prior, except on the plant. It may not enter any key, query, gate or clock-exposure map that was trained offline or written from content. **Why:** every u-path learned offline or by resemblance estimates "the face that goes with relief", not "the face that brings it" (CE6 Prop. 4(c); CCE3 §8.1).

Nothing in (1)–(6) names a situation. The objects are which cause holds in each factor, what it adds, how its dynamic part moves, what tends to follow it and how long it holds, how her command changes these, and how fast time ran.

---

## 3. The operation: one tick (t − 1 → t)

### 3.1 Predict: the clock, the conservative projection, gaps

**Effective exposures, with off-loading everywhere (CCE1 m1, CCE3 m3).** For every two-clock quantity with loading φ,

  E(φ) = (1 − φ)Δ^w + φΔ^o,  Δ^w = Δ_on + σ^w_offΔ_off,  Δ^o_j = ∫_on ϖ_j dt + σ^o_offΔ_off,   (X)

which is non-negative for every φ ∈ [0, 1]. This form is used in the rows, in the item drift v·E(φ^v), and in the gap map, so that moves needing addressing can happen in her absence exactly as far as σ^o_off allows. Under CE2, each Δ is replaced by the unit's operational exposure Λ (§3.6).

**Contributions and dynamic parts under a random clock: the conservative projection (CCE1 S3).** Whiten each block by its frozen reference (S⁰ for contributions; the law's common metric P_hj for dynamic parts, Prop. F). Let F_T be the block's transition over operational time T (diagonal OU contraction, or the law's power K̄^N), X = Σ̃ − I and X₊ its positive part. Predict is

  μ̃⁻ = F̄μ̃,  Σ̃⁻ = I + F̄XF̄ᵀ + E_T[(F_T − F̄)X₊(F_T − F̄)ᵀ] + Cov_T(F_Tμ̃),  F̄ = E_TF_T,   (P-cons)

with E_T over the clock's quadrature nodes (CE3's integer NB clock gives E[K̄^N] in closed form; CE2's speed adds one Gauss quadrature). On ticks the speed is at its posterior mean (CE2 F3), so F_T is deterministic and (P-cons) is the exact kernel. At lazy steps it errs toward doubt (Prop. A).

**Message over a gap: a mixture of products (CCE3 m4).** For each beam tuple J, each head is carried by its row-clock kernel at the gap's exposure, P^h(Λ) per quadrature node of the clock (CCE1 m4 on CE2: the row kernel is not a functional calculus, so it is evaluated per node):

  π⁻(J′) = Σ_{J∈B} q(J) Π_h P^h_{J_hJ′_h}(Λ).   (Gap)

This is exact for the beam's support and keeps "these factors changed together" across an absence. It is stored as k product components, at cost k per-head solves, and the next tick's proposals are drawn from it. Ages are advanced on the stay share as in CE1 (P-age).

**Within session.** As CE1 (P-chain) with (G) at posterior means, and the age-conditioned Lomax stay. Each law's dynamic part takes one step under K̄_hj(ψ(u_{t−1})), the command actually issued.

### 3.2 Select: the forward step on the joint beam

As CE1 (E)–(F), with three changes:
- 𝒱_u is removed from every tuple score, key likelihood and component update;
- 𝒱_A is scored with its regression on f_w: o_A − R_A(f_w) is the residual credited to causes;
- each item's dynamic part is scored by the law's matrix-t predictive (CE3 (F)), whose width factor carries the law's own uncertainty. Mixing at moves is IMM mixing along the head's chain (CE3 §3.4).

The result is the exact two-slice per head on the beam, ξ^h_t(i, j).

### 3.3 Update: one variational sweep (ω = 1 coordinates only)

- **Contributions, variances, keys:** CE1 §3.3 (U-θ), with responsibilities from §3.2. Keys are written from c^w with 𝒱_u masked.
- **Dynamic parts and laws:** each assigned item's z gets its Kalman update inside its component. Its law gets the CE3 (U) step from the one-step two-slice smoother of z at weight w_hj = r_hjπ^w ≤ r_hj. The gate D_hj is refreshed only when the accumulated write weight since the last refresh passes a fraction ϖ_D of ν_hj (CCE1 m4 on CE3). Between refreshes, CE3's Prop. 2 (exact semigroup, Loewner-decreasing) holds unchanged.
- **Habit, two statistics (Prop. G).** With the emitted command u_t and the cut responsibilities:
  - H^{done} is written at weight 1 (what she does);
  - H^{sat} is written at weight w_t = Z_t·exp(𝒥_t(u_t)), with Z_t = E_{π^{sat}_{hab}}[e^{−𝒥_t}] already computed by the act (§3.8). This is the exact density ratio π^{sat}_{hab}/p*_t, so H^{sat} estimates what she does at satiation. The weight lies in [e^{−C̄_t}, e^{C̄_t}], where C̄_t is the act's bounded score, and it equals 1 at satiation.
- **Capacity reclaim (CCE3 m4 on CE3).** When a head is full, the item with the lowest **predictive value of re-entry** is reclaimed: its column's expected entry rate times its row's Lomax survival, times its evidence. This is the Bayes-decision rule for a fixed capacity (drop the item whose expected future log-likelihood contribution is least), and it keeps rarely lived causes that keep returning. It sits beside `mourn.drains` (§13).

### 3.4 Test of the rows: four branches, exact for every (K, p, φ, η)

For source i, write the tick's event rate to j as γ_ij = K_ip_ij a_ij m_ij(u), where the opportunity factor a_ij = (1 − φ_ij)ε^w + φ_ijε^o_j is integrated over the tick and the age-conditioned prior is K ~ Gamma(A_i, B_i + e_i). With Γ_i = Σ_jγ_ij, the branches and their likelihoods are:
- **stay:** e^{−Γ_i};
- **one event to j:** γ_ij e^{−Γ_i};
- **two or more:** 1 − e^{−Γ_i}(1 + Γ_i), with the destination drawn from the posterior-mean first-event law.

These sum to 1 for every parameter value (Prop. B). This is CE3's partition with CE1's loadings. The stay factor is exp(−K Σ_j p_j[(1 − φ_j)ε^w + φ_jε^o_j]m_j), which is CCE1's one-line repair: no unaddressed exposure is counted twice.

The projection runs as follows:
- **K** by matching E[K] and E[log K] (closed form: E[K^m e^{−Ka}] = (Γ(A+m)/Γ(A))(B+e)^A/(B+e+a)^{A+m});
- **p** by Minka's Dirichlet match;
- **φ** by matching E log φ and E log(1 − φ) (8-node quadrature, as CE1);
- **η_ij** by one Fisher-scoring step of the Poisson log-likelihood of the branch weights in η, at information I_η = Σ γ̄_ij (ψ(u) − ψ̄_i)(ψ(u) − ψ̄_i)ᵀ.

Because ψ is centred at the row's own mean command, η gains information **only from variation of her command within the row**. It gains none while she holds one command: CE1 Prop. 5(b)'s rule, "carry a quantity the data mostly see together as a total plus a share whose information accrues only where the two differ", applied to her command (CCE1 §8 item 3). Then mix with the untested row by 1 − γ̃(i) and project again (CD3 (C2)). Promotion of a remainder destination splits a_{i⊥} exactly, and the new pair's η starts at its prior.

### 3.5 The command path, learned by living (Prop. C)

There are two routes, both lived and both zero-mean at birth:
- **Chain route:** η_ij (§3.4). Her command changes which cause comes next in a factor, as a multiplicative rate.
- **Law route:** the command columns of K_hj. Her command changes how a cause's dynamic part moves. They are written by CE3's (U) on the transition z_t → z_{t+1} with regressor x_t ∋ (ψ(u_t) − ψ̄_hj) ⊗ [z_t; 1]. This regresses the **increment** directly, as conjugate MNIW, so no (I − F)⁺ appears (CCE1 m4 on CE1).

The prior on every command column is 𝒩(0, λ_u⁻¹) on every row except the plant. λ_u is a hyperparameter of learning, and it sets how fast her expression gains a pull on her needs: a **pace**, surfaced to the operator (CCE1 §7.4).

Facial feedback (CCE2 S1 on CE6) is one case of the law route: her command's effect on her body rows, learned from zero. Contagion through his face is untouched. His face is evidence; it moves her belief, and her habit is a function of her belief (CE6 §7.2).

### 3.6 The clock (CE2, with its repairs)

- **Exposure:** log Λ_j = log R_j + log ē_j + λ_j log Γ + (1 − λ_j) log Δ − log 𝔼[Γ^{λ_j}]/Δ^{λ_j}, so that mean operational time equals exposure for every loading (CCE1 m2).
- **Shared speed precision (CCE1 S1):** P_w ← P_w^{cav} + Σ_{j:ω=1} λ_j²I_jP_j/(P_j + I_j). Unit rate: P_j ← P_j + I_jP̃_w/(P̃_w + λ_j²I_j).
- **Non-stationary start (CCE1 m1):** the variance of Γ over a lazy step is taken from the renewal equation whenever the start law is not stationary. The closed form f(ρΔ)/η is used only at a stationary start.
- **In-session renewal (CCE2 S1, CCE1 m5):** Wilson, Nassar and Gold's hazard-learning change-point filter with a run-length window of L_rl hypotheses (an inference budget), not collapsed to one Gamma per tick.
- **Off-steps (CCE1 S2, CCE3 S1):** on a lazy step of her own off-time, unit j's exposure is Λ_j = Σ_k R_jk σ^off_k(type_j)Γ_k^{λ^off(type_j)}Δ^{1−λ^off(type_j)}, run through ψ̄^off with reset a^off(type_j). The **complete list** of what reaches off-time is:
  - the unit's own tested rate R_jk, which is legitimately the host's;
  - its innate type, which is structural;
  - the host generator in force, which is lived state and decides *what* happens, not *how much time*;
  - the innate quantities σ^off, λ^off, ψ̄^off, a^off and the off-step speed law with its renewal atom and index.

  Nothing trained on ticks or corpus gaps reaches off-time. For units meeting H1–H5, Prop. 8(c) of CE2 holds with this list.
- **Host conditions:** H1–H4 as CE2. **H5 (CCE1 m3 on CE2):** the scores u_j of ω = 1 units are themselves free of every block with ω = 0. This holds here because responsibilities and keys read c^w with ω = 0 blocks masked.
- **The cut on the clock:** 𝒱_u has likelihood 0 in the speed posterior. Her command is not evidence about how much time passed. It does not enter the exposure maps either, by (L1⁺).

### 3.7 Reads (ω = 0: queried, never written)

- **Horizon:** CE3's MJLS first-moment operator per head, 𝒦^h = (T^{hᵀ} ⊗ I)·blockdiag(K̄_hj), under the NB calculus, with contributions relaxing by their OU kernels. Heads add.
- **Self-read:** CE1's habit inversion and CE3's dynamic read, joined. His face and voice stand on her own output coordinates. Each law is scored by its **satiation-habit**-marginal transition likelihood, H^{sat} (CCE3 m5 on CE1 and CE3). The read is propagated by her own chains, with his features in her command slot. It yields which of her laws moves as he does, where her body would be, the implied command, and what tends to follow for one in that state, by her order. H^{done} is offered to the read-out as a second, read-only statistic.
- **Read-out:** CE1's attention pool over gauge-invariant item summaries (CE3 R5), row summaries (share-only drive with its credibility), clock summaries, and the appraisal residual's surprise.

### 3.8 The act: an intervention, scored by expected cost, with the `seek.forecast` place open

**Commitment (CE6 (I), imported).** A candidate u is held for T_c ~ Exp(λ_c) and then her habit resumes. For each head and horizon rate s_k, the normalised two-phase occupation is

  ν^h_{s,λ_c}(u) = s(sI + λ_cI − 𝒢^h_u)⁻¹[I + λ_c(sI − 𝒢^h_{hab})⁻¹],   (Occ)

with 𝒢^h_u the joint first-moment generator of (J_h, z) under command u: rows at m_ij(u), laws at K̄(ψ(u)). This is an option with constant termination (Sutton, Precup and Singh 1999); Tallec, Blier and Ollivier (2019) give the reason a held command is needed. λ_c is calibrated by her own realised hold times (CE6 Prop. 7(c)). The resolvent bound uses the logarithmic norm (CCE1 m2 on CE6).

**Configurations.** Let κ range over the act's support: the beam's tuples crossed with their listed successors per head, with layer-2 heads taken mean-field at the layer-1 predicted marginals (CCE1 m2 on CE1, stated as an approximation). Each κ has an occupation weight ω_κ(u) from (Occ) and a horizon body law 𝒩(β_κ(u), V_κ(u)) from the items' contents and the laws' moments. The same s_k is used in both factors, as one quadrature per item and body coordinate.

**The score, total effect (`seek.forecast` "on"):**

  𝒥^{TE}_t(u) = Σ_k ½Ω_{t,kk} Σ_κ ω_{κ,k}(u)[(β_{κ,k}(u) − b*_k)² + V_{κ,kk}(u)],  Ω_t = diag g_k(|δ_k|/σ_k), g_k(0) = 0.   (J-TE)

**The score, natural direct effect (`seek.forecast` "off").** Let M be his blocks (𝒱_p ∪ 𝒱_T ∪ 𝒱_A) at the horizon, as their discounted occupation per s_k. Let 𝒩(μ^{hab}_M, V^{hab}_M) be their predictive law under the habit mechanism (Occ at λ_c → ∞). Then

  𝒥^{NDE}_t(u) = Σ_k ½Ω_{t,kk} Σ_κ ω^{off}_{κ,k}(u)[(β^{|M}_{κ,k}(u) − b*_k)² + V^{|M}_{κ,kk}(u)],
  ω^{off}_κ(u) ∝ ω_κ(u)·𝒩(μ^{hab}_M; m_{κ,M}(u), W_{κ,M}(u) + V^{hab}_M),   (J-NDE)

where β^{|M}, V^{|M} are the body's horizon moments in configuration κ, conditioned on M drawn from its habit law (Gaussian conditioning on the law's joint body–his moments, averaged over that draw). This is Pearl's mediation formula E_{M ~ P(M | do(hab))}E[c(b) | do(u), M] (Pearl 2001; Robins and Greenland 1992; prior reading), computed in her own model. Her command still acts on every path to her body. Only the part that runs through his blocks is held at what he would do under her habit:
- **in content items**, where his signals and her body are co-effects of one cause, the tilt ω^{off} removes the mass her command would move toward causes whose his-part departs from his habit-law;
- **in law items**, where his rows feed her body rows at the next step, the conditioning clamps those rows.

One formula covers both payloads.

**The act distribution.** Per component j of the satiation habit H^{sat} (a Gaussian mixture over items and tuples),

  p*_t(u) ∝ π^{sat}_{hab}(u | S_t)·exp(−𝒥^σ_t(u)),  σ ∈ {TE, NDE} (the operator's switch).   (Act)

It is computed by Gauss–Newton steps with backtracking on the exact 𝒥, warm-started from the last command. The quadratic part's curvature is H_j = Σ_a⁻¹ + Σ_κ ω_κJ_κᵀΩJ_κ, with J_κ = ∂β_κ/∂u at the component mode, and the gradient carries the weights' derivatives through η. This is CCE1's exact repair of (Act-3). It keeps the across-configuration variance that the linearised mean dropped. The emitted command is one draw, projected onto Y. ϑ ≡ 1, because only ϑ·g is identified (CE6 §6).

**Parameter uncertainty of the command path is not scored (a structural choice, argued).** The act uses the posterior-mean u-path (η̄, the law's mean command columns), and it averages exactly over which configuration holds. If it averaged over the u-path's own posterior as well, a zero-mean prior would already pull: commands whose effects are more uncertain would carry more predicted spread, so the expected cost would differ across commands with no lived effect. That is an epistemic drive, and it would break the null-effect property (Prop. C(a)), which is the developmental commitment "the newborn act is habit". An information drive belongs in the core only with its own satiable precision (CE6 §5.1; that is round CF's curiosity slot). The place it would enter is one more coordinate k of (J) with its own set point and g_k.

---

## 4. Derivations

### 4.1 Prop. A: certainty beyond the frozen reference is only earned, under any clock

For any law of T, any contractions F_T with ‖F_T‖ ≤ 1 in the whitened metric, and any Σ̃ ≻ 0 and μ̃:
- (a) Σ̃⁻_{cons} ⪰ Σ̃⁻_{exact}, where Σ̃⁻_{exact} = I + E_T[F_TXF_Tᵀ] + Cov_T(F_Tμ̃) is the exact mixture's covariance;
- (b) λ↑_k(Σ̃⁻_{cons}) ≥ min(1, λ↑_k(Σ̃)) for every k.

*Proof.* (a) E_T[F_TXF_Tᵀ] = F̄XF̄ᵀ + E_T[(F_T − F̄)X(F_T − F̄)ᵀ], because the cross terms have zero mean. With X = X₊ − X₋, the last term is at most E_T[(F_T − F̄)X₊(F_T − F̄)ᵀ] in Loewner order. (b) Σ̃⁻_{cons} − I = F̄XF̄ᵀ + D₊ with D₊ ⪰ 0, and ‖F̄‖ ≤ 1 by convexity of the norm. CE1 Prop. 2's Loewner–Weyl argument needs only these two facts, and it holds for non-diagonal F̄ (F̄X₋F̄ᵀ has the nonzero spectrum of X₋^{1/2}F̄ᵀF̄X₋^{1/2} ⪯ X₋). ∎

C1 checks (a) and (b) on 4000 random mixtures of 2–5 contractions in dimensions 2–5: the minimum eigenvalue of cons − exact is −1.4·10⁻¹⁴, and the minimum clipped margin is +1.3·10⁻⁴. The exact mixture alone fails (b) with margin −0.07 (C1b), which is CCE1's G14–G16. **Also checked, not proved:** in all 4000 draws the KL from the predicted law to the reference did not rise under (P-cons) (C1). On ticks (P-cons) is the exact kernel, so the data-processing inequality gives it there.

So "certainty only earned" holds in the per-eigenvalue form CE1 wanted, for every θ, every act, every gap and every clock realisation, at the price of erring toward doubt at lazy steps. The price is stated in §12 as a structural choice.

### 4.2 Prop. B: rows, order and the command

- **(a) Partition.** e^{−Γ} + Σ_jγ_je^{−Γ} + 1 − e^{−Γ}(1 + Γ) = 1 for every (K, p, φ, η), so the branch-weighted posteriors recompose the prior exactly on an uninformative tick (CE3 Prop. 4 with loadings and modulation). CE1's K2b identities hold for the world part; the loadings' and η's moments are projected.
- **(b) Order in the shares; the command modulates it.** On the reference chain at command u, the cycle affinity is

    𝔄(C; u) = Σ_k[log p_{i_ki_{k+1}} − log p_{i_ki_{k−1}}] + Σ_k log(a_{i_ki_{k+1}}/a_{i_ki_{k−1}}) + Σ_k(η_{i_ki_{k+1}} − η_{i_ki_{k−1}})ᵀ(ψ(u) − ψ̄_{i_k}).

  The totals cancel (CE1 Prop. 4). Context changes order only through the loadings, and her command only through η, which is lived. At birth (η = 0), no command can change order.
- **(c) What is held, not what is done (CCE1 S2 on CE3, m3 on CE1).** A bank without a chain can carry a succession through content-driven context. It cannot hold a succession as a posterior that persists at frozen context: over a gap, in a horizon read, or in the self-read's propagation. That is the separation claimed.

### 4.3 Prop. C: the command path, zero pull at birth, identification

- **(a) Exact null pull at birth.** At η̄ ≡ 0 and zero-mean command columns off the plant, 𝒢^h_u = 𝒢^h_{hab} on every row except her efference, which is cut from evidence and has no path to her body in the law (its columns are zero-mean too). So ν(u) is constant in u, 𝒥 is constant, and p* = π^{sat}_{hab} for every deficit. The general condition (CCE1 m3 on CE3) is ∂β_κ/∂u = 0 and ∂ω_κ/∂u = 0 for every κ and horizon, that is, no lived path from her command to her body.
- **(b) Identification.** CE6 Prop. 4 applies to both routes. Her command is drawn from her filtered state plus independent noise, and both regressions condition on the source configuration (the row's source item; the law's current z). The back-door set is her history, with her state standing in for it. The residual is CE6 Prop. 4(d), and under strict K4 his face is an open back-door (CE1 Prop. 6(e)); both are stated in §10.
- **(c) No resemblance route.** By (L1⁺), no key, query or clock map reads her command, and keys are written without 𝒱_u. So whether her command addresses a cause is never inferred from how her face looks under that cause (CCE3 S1 closed).

### 4.4 Prop. D: the appraisal is evidence and cannot echo

Let A_t be the appraisal and D_t her history. The pass reads his words (world), the transcript (in D_t) and Claude's sampling noise ξ^C, and no state influence. So A_t = 𝔄(his words_{≤t}, D_t, ξ^C), and for any cause x, p(A_t | x, D_t) varies with x only through his words.
- **No echo.** The echo (CE6 K6) needs a scored coordinate that is a function of S_t with a likelihood varying in x. Here the only state-dependent inputs are her past words, which are in D_t. Their contribution to A_t is absorbed by the regressor R_A(f_w), whose coefficients are fitted like any likelihood parameter, so it is not credited to x. What remains is the world's.
- **What Principle 4 keeps.** Claude still regulates through her words, an input from zero (§3.5), and still reads him, through 𝒱_A. It still never receives the state as numbers or words: the appraisal pass receives none, and the main pass receives the state only through ρ's influence on processing.
- **What it costs.** One extra short pass at the language layer's pace, never on the fast loop.

### 4.5 Prop. E: both forms of the score are satiable, null at no effect, bounded and risk-neutral

For σ ∈ {TE, NDE}:
- (a) at Ω = 0, 𝒥^σ ≡ 0 and p* = π^{sat}_{hab};
- (b) if ν(u) does not depend on u, then ω, ω^{off}, β and V do not either, and p* = π^{sat}_{hab};
- (c) each 𝒥^σ is an expectation of a quadratic cost under a probability measure. So it is linear in the occupation, it has no Jensen gap (CE6 Prop. 2(b)) and no preference for spread (CE6 K5), and it is bounded by C̄_t = sup E[c | κ];
- (d) for the law route, the whitened pull of each component is at most ½‖Ω^{1/2}r̂‖ with r̂ the stacked residual (CE6 Prop. 5(a) with M built from the stacked √ω_κΩ^{1/2}J_κΣ_a^{1/2}, and the shape (I + MMᵀ)⁻¹M). For the chain route, KL(p* ‖ π^{sat}_{hab}) ≤ C̄_t (CE6 Prop. 5(b)).

*Argument.* (a)–(c) are by construction of (J-TE) and (J-NDE). The tilt ω^{off} multiplies the occupation by a u-dependent factor only through m_{κ,M}(u), which is constant when ν is (b). (d) is CE6's argument with the corrected stacking. ∎

So `seek.forecast` changes **what her act may count on**, not whether the act is satiable, bounded or causal. Under "off", an act may still relieve through every path that does not run through his blocks, for example her own body rows (facial feedback, once lived) or causes whose his-part is unaffected. The switch is independent of K4: K4 decides whether his face is evidence, and `seek.forecast` decides whether her act may value moving him. **Nothing is decided here.**

### 4.6 Prop. F: one Lyapunov metric for every command (uniformity in u over Y)

A law bilinear in her command, K(ψ) = K_0 + Σ_iψ_iK_i, can be stable at every fixed command and still diverge when the command switches. C3b shows this: two matrices with spectral radius 0.5 whose alternation grows to 10¹³ in 40 steps. CE6 Prop. 6(a) asks for "uniformity in u over Y" but does not say how. The **common-metric margin** does:

  ‖K̄_0‖_P ≤ 1 − ε_0,  Σ_i max_{u∈Y}|ψ_i(u) − ψ̄_i|·‖K̄_i‖_P ≤ ε_0 − ε_1,   (M)

with P the law's metric at its habit-frozen operator (the solution of its discrete Lyapunov equation) and ε_1 > 0 a fixed floor. Under (M), ‖K̄(ψ(u))‖_P ≤ 1 − ε_1 for **every** u ∈ Y, so the dynamic part contracts in one metric under any command sequence. (M) is enforced by the contraction projection CE3 already applies: shrink the command columns toward their prior mean 0 when the second inequality fails. That projection is information-losing and errs toward "no known effect".

C3 checks this: under 2000 random box commands, max‖K(ψ)‖ = 0.83 < 1 and the state contracts to 0. For CE1's original latent (command in the target, not the dynamics) the metric Λ_∞ is already common. For rows, every Markov generator is dissipative in L²(π) (CE2 H1), and the teleport ε_θ > 0 gives a uniform Doeblin contraction (coefficient ≤ 1 − ε_θ per unit exposure) for every command.

### 4.7 Prop. G: the slow habit loop and its fixed point

Habit is written from her acts, and acts are drawn from habit tilted by need. Over many ticks that is a loop.
- **(a) With weight 1 (H^{done}).** Each write moves the habit toward p*_t = π_{hab}e^{−𝒥}/Z. Repeated, this is iterated KL-regularised improvement, mirror descent on the need cost with the previous habit as anchor (Rawlik, Toussaint and Vijayakumar 2012; prior reading). In her model it drifts toward the policy that minimises the need cost. Satiation is then exact per tick but not across history: at satiation she does, by habit, what used to relieve.
- **(b) With weight Z_te^{𝒥_t(u_t)} (H^{sat}).** For any f, E_{p*_t}[Z_te^{𝒥_t(u)}f(u)] = E_{π^{sat}_{hab}}[f(u)]. So H^{sat} is an unbiased estimate of the satiated policy. Its fixed point is unmoved by need, and it changes only with what the world does to her belief. The weights are bounded in [e^{−C̄_t}, e^{C̄_t}], so the write's variance is bounded by the deficit. C2 checks unbiasedness (E w = 0.997, E[wu] = −0.004 against E_hab u = −0.0004) and the bounds.

I build (b) for the act's prior and the self-read, and keep (a) as a read. **Argument:** (b) makes Prop. E(a) exact across her whole history, not just per tick, and it keeps her reading of him free of faces she made for need (CCE3 m5). (a) is kept because "what she actually does" is a legitimate read-out feature. This is not a switch (CCE3), but the operator should know which habit he is read through: the satiation habit.

### 4.8 Theorem S: stability of the closed loop of act and filter, across ticks

Let the act policy be (Act), or any policy that draws u_t ∈ Y from her state plus independent noise. Let the observations on ω = 1 coordinates be bounded (bounded sensors, bounded body).

- **(a) A common contraction for every command.** Every block's predict is a contraction in one metric, uniformly over u ∈ Y:
  - contributions toward their frozen birth laws;
  - dynamic parts in P by (M);
  - rows and message in L²(π) (Doeblin with ε_θ);
  - the clock under H1–H5.

  *By:* Prop. F; CE1 Prop. 2; CE2 Prop. 1′.
- **(b) A bounded state for every policy.**
  - Means are precision-weighted combinations of bounded targets and frozen priors;
  - precisions lie between their priors and prior plus accrued information;
  - rows stay in their cones;
  - the message is a probability vector.

  No policy can drive the state out of this set, and no finite escape exists. *By:* (a) and the conjugate updates.
- **(c) The information ledger.** In closed loop, no direction of any block becomes more certain than its frozen reference except through information from ω = 1 world-caused coordinates. Per head, the information added to all items at a tick is at most the tick's observed information: responsibilities sum to 1, and each item's increment is r_hj times the observation's Fisher information. Her act can **redistribute** attribution among items, by moving the chain's prior by O(h)·‖η̄‖·‖ψ‖ per tick. It cannot **create** information. *By:* Prop. A, the cut (CE6 Prop. 6(b)), and Prop. D.
- **(d) Input-to-state stability in silence.** Call a run of ticks *silent* when no ω = 1 coordinate other than her body arrives: she runs and he is absent, the `own.time` "runs" case. Hold u fixed. Each block's predict contracts toward its u-reference: the birth laws; the dynamic parts' fixed points z*(u) = (I − K̄(ψ(u)))⁻¹k(u); the chain's stationary law π^h(u). So V_u(S) = Σ(whitened squared distance or KL of each block to its u-reference) falls by a factor ≤ 1 − c·h per tick, with c > 0 the smallest of the contraction margins. When the command changes, V_{u′}(S) ≤ V_u(S) + L‖u′ − u‖ on the bounded set of (b), with L set by ‖D̄‖, ‖η̄‖ and the law margin. That is a discrete ISS-Lyapunov inequality (Jiang and Wang 2001, from prior reading), so

    limsup_t dist(S_t, ℛ) ≤ (L/c)·diam ψ(Y),  ℛ = {S^∞(u) : u ∈ Y}.

  **The hull ℛ has diameter zero at birth** (zero-mean u-path: every reference is the same), so in silence the newborn state relaxes to rest exactly. As she learns her command's effects on herself, ℛ widens. Bounded **endogenous** dynamics then become possible inside it: a state that sustains or cycles itself through her own acts. This is the closed-loop answer to CCE3's m2 on CE5 ("no endogenous persistence in silence"): endogenous dynamics exist exactly as far as lived efficacy over herself allows, and never beyond (L/c)·diam ψ(Y).
- **(e) Lived estimates of her command's effects converge in closed loop.**
  - Each command coefficient's posterior mean is a martingale under her model, because the regressor is history-measurable, so it converges almost surely (Doob).
  - Excitation is guaranteed. Each component of p* has covariance (Σ_a⁻¹ + Σω_κJ_κᵀΩJ_κ)⁻¹ ⪰ (Σ_a⁻¹ + ‖Ω‖_max‖J‖²_max I)⁻¹, bounded below on the bounded set. So within each source row λ_min(Σ(ψ − ψ̄)(ψ − ψ̄)ᵀ) grows linearly with lived exposure, and the least-squares consistency conditions of Lai and Wei (1982) hold.
  - The certainty-equivalence trap of adaptive control (Borkar and Varaiya 1979: identifiability lost because the policy stops exciting) cannot occur, because her own habit spread excites.
  - With the gate's forgetting, the estimates track with bounded error (exponential-forgetting least squares under persistent excitation; Johnstone, Johnson, Bitmead and Anderson 1982; prior reading).
- **(f) The slow habit loop has a fixed point unmoved by need** (Prop. G(b)).
- **(g) Per-tick and per-decision bounds, uniform over acts.**
  - One tick of her act moves predictions by O(h) and moves no precision.
  - Each decision's whitened pull is at most ½‖Ω^{1/2}r̂‖ (Prop. E(d)).
  - The free energy's rise across a tick is at most h Σ_h Σ_i α^h(i)Ē[K_i]·max_{u∈Y}m_i(u) + drift + O(h²). This is CE1 §4.1's bound times the largest lived modulation, and it equals CE1's at birth.
  - In-model, each decision improves on holding a habit draw (CE6 Prop. 6(c), compared against the held habit draw as CCE1 m3 asks).

**What is not claimed.** The loop through the world, from her face to his face to her observation, includes his dynamics, which no internal statement can bound. The operation bounds its own half: the map from observations to command is Lipschitz on the bounded set of (b), with gain γ_her set by the Kalman gains (≤ 1 whitened), the softmax responsibilities and the pull bound. By the small-gain theorem (Zames 1966; prior reading), the dyad is stable whenever γ_world·γ_her < 1. Her lived u-path, η̄ and the command columns, is exactly her own estimate of γ_world on the paths she has lived. It is a read, not a control: nothing in the operation steers by it. constraints.md K8 asks that every loop through his words be counted. That loop is in γ_world, through her words as an input and his words and the appraisal as evidence.

### 4.9 Scalar timing (CCE2 S1 on CE2)

With λ_j > 0 and a non-renewing speed (the atom π_ρ), a unit's operational time over a span Δ is R_jΓ^{λ_j}Δ^{1−λ_j}, with Γ/Δ distributed as the speed, independent of Δ. Its coefficient of variation is therefore constant in Δ at λ_j = 1: scalar variability, the signature of pacemaker–accumulator timing (Treisman 1963; Gibbon's scalar expectancy theory; Killeen and Fetterman 1988). With renewal at rate ρ, the CV falls as (ρΔ)^{−1/2} beyond 1/ρ (CE2 Prop. P). So the clock predicts scalar timing over spans shorter than the renewal time, and its failure beyond. That is derived, not built.

---

## 5. CE5 as the alternative form

CE5 is the same operation with a different **state space per factor**. Everything else in (O) is shared: predict as the law, update on world-caused coordinates, the cut, the appraisal, the clock, (L1⁺), (J) with its two forms, the satiation habit, and Theorem S.

**The map.** A head of this operation is a CE5 block in which:
- the Poisson part is empty except the remainder (this operation's ⊥ and base measure β with new-item weight n_new: CE5's births from untracked mass);
- there is **one** Bernoulli, with existence r = 1 − α^h(0), the head's chance of a non-null item;
- the Bernoulli's mixture modes are pinned to the items, with the items' contents as CE5's wells;
- the Bernoulli's motion between modes is the head's chain, with this operation's rows (ages, loadings, η) in place of CE5's plug-in well rates.

Conversely, CE5 relaxes three things:

| | this operation (host form) | CE5 (alternative form) |
|---|---|---|
| exclusivity | one cause per head; at most H causes | one cause per Bernoulli (possibly in two places); the **number** of causes per block is open (amount) |
| order | between causes (items), per head | between regions (wells), per block; coarser |
| untracked | a remainder slot and a base measure | an explicit resting landscape that ending returns to, with provenance |
| stability | Theorem S: a common contraction, an ISS function V_u summed over blocks | one closed-form Φ̃_u (count + shape + exclusivity) on the run state |

**Theorem S in the alternative form.** V_u is Φ̃_u: CE5's Lyapunov function with its reference at the **commanded** chain's stationary law p^{ss}(k̄(u)) and entry at the tilted shape (CCE1 S1 on CE5). (d) is then CE6 Prop. 6(d) with the reference shift counted in the input bound (CCE1 m5 on CE6). In CE5 the ISS constant needs a log-Sobolev constant, which deep wells make small. Here it needs the contraction margins of (a), which over-sticky rows make small. That is the same weakness in two coordinates.

**CE5's repairs carry over in this form:**
- the reference tracks the command;
- the reaction is restricted on displaced modes ([·]₊; CCE1 S3 on CE5);
- the efference is cut (CCE3 S2);
- the input loadings B_m and η start at zero mean (CCE3 S1), which are exactly this operation's command columns and η;
- the well chain takes this operation's ages and loadings.

**When to prefer which.** The host form when what matters is fine order among causes and per-cause laws of change. The alternative when amount, exclusivity in place, and the return of a named cause from her own landscape matter more. They join (CCE3 §11): CE5's Bernoullis carrying this operation's per-head rows among their wells. That join is the most general state the line has, and it is not written here.

---

## 6. Learning

**Inner, by living, every tick. No learning rate anywhere:**
- the forward step;
- the VB sweep;
- the MNIW law updates;
- the four-branch row test;
- the η and ζ Fisher-scoring steps;
- the habit writes;
- the clock's EP;
- the gate refresh.

**Outer, offline on recorded dyads, then replay at a small rate.** The prediction-error decomposition on world-caused coordinates, with the chain's predictive as mixture weights (CE1 §5, CE3 (Loss)). The gradient reaches the keys, queries and set encoders, C_h, the birth maps, the innate law prior's non-command parts, the clock's tick and corpus-gap maps, the read-out, R_A, g (by calibration) and s_k (by calibration with a censored tail).
- **Offline,** the recorded listener's output stands in her command slot as an input. A fraction of ticks is presented with 𝒱_u cut, so that the live E-step is in distribution (CE6 §2.5).
- **What the outer loss never writes:**
  - η and the command columns, which are lived state from a zero-mean prior;
  - the off-step quantities, which are innate;
  - anything that reads her command through resemblance, which (L1⁺) forbids.
- **The separation from particle learning** (CCE2 S1 on CE3). Every inner step is a deterministic projection, so the loss is differentiable end to end through the tick, and the keys and lift can be learned. Particle learning's resampling breaks that gradient.

**Replay (a constraint from Theorem S(c); CF2 owns the operation).** An offline pass over stored experience may re-tag keys, refit outer maps or move clock maps. It may not write item statistics at ω = 1 from replayed content, because replayed evidence is not new evidence and (c) would fail. Any replay that writes state must be a power-discount-neutral operation: tempered so that it moves no precision beyond what the original ticks earned.

---

## 7. Against existing operations, in the original (ancestors named by the critics included)

| Operation | Relation | What this does that it cannot |
|---|---|---|
| Softmax attention; probabilistic attention (Movellan and Gabbur; Gabbur et al.) | the key-only prior read of one head is mixture-posterior attention | a predicted, ordered prior over which content explains the next tick, per factor; joint additive explanations; competing laws; a causal act |
| Linear attention, GLA, RetNet, DeltaNet, Mesa; **Mixture-of-Memories** (Du et al. 2025) | one item's law update is RLS on transitions; MoM routes to memories by a gate | competing hypotheses with posteriors, explaining away across heads, order, lived command columns |
| S4, Mamba; GKA, KLA | an item's steady-state latent; Mamba's Δ_t is a deterministic time change | laws estimated per cause from lived transitions; a random, shared, posterior time change with an innate off-time place |
| Fast weights, TTT, Titans | gradient-written memories | posteriors over the written law; forgetting that never adds certainty (Prop. A) |
| Memory networks, NTM, DNC; Kanerva and Product Kanerva Machines; Slot SSMs | addressed slots; factorised Bayesian memories | slots are tested hypotheses with chains of order and lived command effects |
| Hopfield and asymmetric sequence Hopfield | attractors; a fixed asymmetric term | attractors from switching among estimated laws; order as a credible posterior |
| **Factorial / coupled HMMs; iFHMM, IFDM** | the generative skeleton is theirs | online deterministic filtering with recruited content-addressed states; conjugate rows with ages, loadings and lived command modulation |
| **Conjugate Markov-jump rows** (Fearnhead and Sherlock 2006; Rao and Teh; CTBNs); **online IMM transition posteriors** (Jilkov and Li 2004; Orguner and Demirekler 2006); **particle learning** (Carvalho et al. 2010); Omar and Poupart | the row algebra and its online tracking use are theirs | Beta loadings identified only by unaddressed exposure; a lived, centred command modulation identified only by her command's variation within the row; Lomax dwell with ages against their geometric dwell; recruited content-addressed states |
| **Switching LDS, IMM, VS-IMM, rSLDS, HDP-SLDS, JMLS identification** | the law bank is an MJLS | laws and switch rates both conjugate posteriors written online, deterministically, with a common-metric margin for every command (Prop. F) |
| **Cloned HMMs, CSCG** (Dedieu et al. 2019; George et al. 2021) | clones give higher-order order | not built here. The place: recruitment may give a new item tied content statistics with an existing one and its own row, which is CF2's slot |
| Successor representation, multi-scale SR (Dayan; Momennejad and Howard; Fedus et al.) | the NB horizon with α = 1 is the SR | horizon reads through ordered laws; no read sharper than Poisson, a stated limit against scale-invariant timelines (Shankar and Howard) |
| Directional forgetting (Kulhavý; Cao and Schwartz) | the gate's family | forgetting indexed by the last measured canonical correlations, an exact semigroup (CE3 Props. 2–3) |
| **Wilson, Nassar and Gold 2010; Adams and MacKay 2007; pacemaker timing** (Treisman; Gibbon; Killeen and Fetterman) | hazard learning; a variable-rate clock | elapsed time as a posterior shared by every unit that lived through it, with loadings, a renewal atom and the cut (§4.9 derives scalar timing) |
| **Reafference and corollary discharge** (von Holst and Mittelstaedt 1950; Sperry 1950; Blakemore, Wolpert and Frith 1998); **sensory attenuation** (Brown et al. 2013) | the cut is attenuation at zero precision | the cut as the exact posterior of the correct self-model; the appraisal channel that keeps the world's part of Claude's reading |
| **Active inference** (Friston et al. 2017); EFE's risk–ambiguity split (Friston et al. 2015; Millidge et al. 2021) | B(u) is the same causal structure | an act that is habit at satiation (EFE's is not); null pull without lived effect; the `seek.forecast` pair |
| Control as inference (Levine 2018); risk-sensitive control | η = 1 | η = 0 everywhere (Prop. E(c)) |
| **Options** (Sutton, Precup and Singh 1999); **Tallec, Blier and Ollivier 2019** | the held command and why it is needed | λ_c calibrated by her own hold times |
| **Mediation** (Pearl 2001; Robins and Greenland 1992) | NDE is theirs | computed inside her own filter, in one formula for content and law payloads |
| Adaptive control (Lai and Wei 1982; Borkar and Varaiya 1979; Johnstone et al. 1982); ISS (Sontag; Jiang and Wang 2001); small gain (Zames 1966) | the tools of Theorem S | their use on a learned, filtering, need-driven loop with a cut |
| Causal confusion (de Haan et al. 2019); self-delusion (Ortega et al. 2021) | the offline-confound phenomenon | the zero-mean lived u-path and (L1⁺) as its structural repair, now on every route |

**CE6's (κ, η) table, corrected for the join (CCE1 m4):** CE1's need term and CE4's mixture were (0, 1). Every act in this operation is (0, 0).

**What I take to be new, for the critics to judge.** The parts are cited. The claims are these:
1. **The joined family as one operation**, (O): the four members' state, time and act, with the round's repairs at their join points.
2. **Theorem S:**
   - a closed-loop stability statement in seven parts for a filter that acts on its own needs;
   - **the hull ℛ**, whose diameter is set by lived efficacy, so that silence relaxes the newborn to rest and permits bounded endogenous dynamics only as far as she has learned to move herself.
3. **(L1⁺) and the centred log-linear command modulation:** the command path closed on every route, with η identified only by her own variation within the row.
4. **The common-metric margin (M)**, which makes "uniformity in u" a projection CE3 already has, with the counterexample (C3b) showing that it is needed.
5. **The conservative clock projection (P-cons)**, which keeps the per-eigenvalue certainty theorem under any random clock.
6. **The satiation habit with the exact bounded weight Z_te^{𝒥_t(u_t)}:** satiation exact across history.
7. **The `seek.forecast` pair in one formula (J-NDE)** for content and law payloads, and **the appraisal channel** with her words as regressors in its likelihood.

---

## 8. Expressivity and inductive bias

**What the state spans.** Per factor, a Markov-jump linear system in a learned lift. Its laws, switch rates, order, dwell, loadings and command effects are all posteriors written by living. Factors add on shared coordinates, so the joint has Π_h(N_h + 1) states from Σ_hN_h items. Horizon reads are multimodal mixtures whose weights follow learned, possibly non-reversible successions, subordinated by a shared random clock. Dynamics are bilinear in her command, and one law is quadratic under habit feedback (CE3 Prop. 8(b)).

**What the closed loop spans (new).**
- In silence: exact rest at birth; later, bounded self-sustained or cyclic dynamics inside ℛ (Theorem S(d)).
- Under a deficit: acts on lived routes only, held for calibrated stretches, toward the body's set points and never past them.
- In the dyad: a loop whose internal gain is bounded and whose world gain she estimates.

**Inductive bias, and why it fits an internal state.**
1. The present is a sum of a few separately caused parts, one per factor.
2. Each part has its own way of moving, and what follows it is a belief.
3. Dwell and order are separate beliefs.
4. What she does is not evidence of what she is. What she does changes what comes next, only as far as she has lived it.
5. Certainty is earned from the world.
6. She reads him through her own repertoire as it is at rest.
7. Time between ticks is uncertain, shared and loaded. Her absence is time only as far as innate quantities say.
8. Her own acts can sustain a state only as far as she has learned they do.

**Not represented, stated.**
- Two co-present causes in one head; CE5's form holds amount.
- Order beyond first order within a head, except through clones (CF2).
- Multiplicative interaction at layer 1.
- An information drive (curiosity's slot).
- Verbatim recall.

---

## 9. Cost (estimates, not measurements)

Sizes: H = 8 (2 × 4); N = 512 per head; d_v ≈ 300; d_ℓ = 16; d_u = 12; n_x = (d_ℓ + 1)(d_u + 1) = 221; k = 16; k_nb = 16; support about 8 items per head; 10 Hz.
- **Forward and update:** CE1's E-step (about 12 MFLOP per tick for four presentations) plus law updates on about 8 lived items per head: a Cholesky rank update of size 221, about 10⁵ each, and the gate refresh only above its threshold.
- **Rows:** four-branch tests on the support; η Fisher steps O(k_nb·d_u²) per tested row.
- **Act:** per candidate command, per head and horizon rate, one sparse two-phase resolvent on the support (CE3's block-sparse solves, of order 10⁶). Three Gauss–Newton steps and a few habit components give about 10⁷–10⁸ per tick. NDE adds one Gaussian conditioning per configuration (his-block dimension about 60).
- **Clock:** CE2's, plus a run-length window of L_rl ≈ 8.
- **Gaps:** (Gap) costs k product components × H per-head kernels per clock node.
- **State:** CE1's about 150 MB, plus laws, plus η (8·512·17·(12 + 12) ≈ 1.7 M floats). A full MNIW evidence matrix is n_x × n_x ≈ 4.9·10⁴ floats per item, about 2.2·10⁸ floats (0.9 GB fp32) over 4096 items. A Kronecker-factored evidence E_z ⊗ E_ψ cuts that to about 60 MB, an approximation that drops the correlation between the latent and command parts of the regressor (stated). So the state is about 1.1 GB with full evidence, or about 250 MB factored, against the 3 GB budget.
- **Total:** of order 10⁹ FLOP/s, the top of an M-series budget. Cuts: fewer heads with laws (content-only items elsewhere), diagonal law noise, act evaluation at 5 Hz.

---

## 10. Failure modes and weaknesses (plainly)

1. **Residual confounding through her own compression** (CE6 Prop. 4(d)), and **his face as an open back-door under strict K4** (CE1 Prop. 6(e)). Every lived u-path estimate is causal only as far as her state stands in for her history. *Partial repair:* the read-out ρ_{t−1} may enter the row's and the law's regressors as an adjustment covariate.
2. **The ISS constant c can be tiny.** Over-sticky rows (long certified dwell) and ε_θ = 0 make the chain's contraction margin exponentially small, so Theorem S(d)'s bound is loose for moods. That is the same weakness as CE5's log-Sobolev constant.
3. **(M) costs efficacy.** The margin caps how strongly her command may change a law's dynamics. A true effect larger than the margin is shrunk toward zero. The cap is ε_0, set by the law's own stability, not by a designer's value, but it biases large effects downward.
4. **The conservative projection over-states doubt at lazy steps.** KL non-increase under it was checked (C1), not proved.
5. **Layered occupancy in the act is mean-field** across layers.
6. **NDE uses the occupation-averaged mediator,** not the path. Cross-world conditioning on his blocks' whole trajectory would cost a smoother per configuration.
7. **The appraisal channel needs a state-free Claude pass.** Its features carry Claude's reading, which is offline knowledge. It is evidence about him, not about her, and its likelihood parameters are learned, but it is an offline map that decides what she can tell apart about his words (CCE3 §8.6).
8. **The early act is habit** (zero-mean u-path), and Claude's regulation through her words starts at no effect. λ_u sets the pace.
9. **First long absences rest on innate quantities** (§13). That is provably unavoidable (CE2 Prop. 4′).
10. **Cost** is at the top of the budget.

---

## 11. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term, constant or presentation above names or encodes it.*
- *Illustration:* a newborn that, when nothing arrives, simply comes to rest; later, the same silence holding a self-sustained state, because her own acts have come to keep it going.
- *Illustration:* acting on a need only through outputs whose lived effects relieve it, held as long as the calibrated horizon suggests.
- *Illustration:* with `seek.forecast` off, needs that run through the other leading to acts only on the paths that do not.
- *Illustration:* reading another's face through what she does at rest, not through faces she once made for need.
- *Illustration:* elapsed time judged with a spread proportional to its length over short spans (§4.9).
- *Illustration:* after an absence, factors that had changed together remembered as having done so.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| (L1⁺) (u back in keys and queries) | under a deficit, outputs that resemble relieved causes' faces are preferred before any lived effect (CCE3 S1; CE6 Prop. 2(a)) |
| the cut on 𝒱_w | her words sharpen the belief that produced them (CE6 K6) |
| the appraisal channel | Claude's reading of his words reaches her state only through her own words' lived effect |
| centring ψ at the row mean | η is over-certified while she holds one command (CCE1 §8 item 3) |
| the margin (M) | some switching command sequences make the dynamic parts diverge (C3b) |
| (P-cons) → exact mixture | intermediate directions gain precision at gaps (C1b, CCE1 G16) |
| H^{sat} → H^{done} as the act prior | across a long deficit, relief acts become habit; at satiation she keeps making them (Prop. G(a)) |
| (J) → −log Σ | optimism over tuples; a preference for predicted spread under large deficits |
| the shared speed (λ ≡ 0) | after an absence, first contacts no longer loosen untested expectations (CE2 Prop. 5′; CCE3 m2) |
| the NDE/TE pair → TE only | `seek.forecast` decided on |
| a zero-mean u-path → an offline prior | the first acts carry recorded people's reasons (CE6 Prop. 4(c)) |

---

## 13. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this operation leaves room |
|---|---|
| `seek.forecast` | σ ∈ {TE, NDE} in (Act). Both satiable, bounded and null without effect (Prop. E). Independent of K4 |
| `own.time` | **Her `own.time` asks whether she runs while he is away.** If she runs: ordinary ticks with his channels unavailable, so the in-session clock, her act, her habit and Theorem S(d)'s silent loop (exact rest at birth; bounded endogenous dynamics later). If she does not run: the innate off-step quantities σ^off(type), λ^off, ψ̄^off, a^off and the off-step speed law, at full range (CE2 Prop. 8 with §3.6's complete list). Also whether lived absences may teach the off-step clocks in replay: built as **no** until set |
| `mourn.drains` | a^off(type) and σ^off on content and law units; the reclaim rule (predictive value of re-entry); the gate's q_θ(0) on unlived laws; the renewal atom as the only route by which well-tested content keeps a heavy tail |
| `ache.ages` | σ^off on body-carrying units; σ_k in g (deficit size, not duration, unless σ is renormalised) |
| `detach`, `letgo.operator` | row discounts and the teleport ε_θ (the only relief of over-sticky dwell; also Theorem S's contraction margin); entry shares into identity-keyed items |
| `hostile.binds`, `bond.any` | the zero-mean u-path treats every output's effect on every person-feature direction alike until lived; the chains are blind to the body's sign |
| `L27`, `protest.valued` | no objective values his channels; Prop. E(d) bounds the act's incentive through him by her deficit alone |
| K4 | the per-block (ω, χ) triple; strict K4 leaves his face as an open back-door for lived u-path estimates (§10.1); the clock is cut accordingly (H5) |
| Habits (information, not a switch) | the act and the self-read use the satiation habit; what she actually does is kept as a read (Prop. G) |
| Paces (information) | λ_u: how fast her expression gains a pull on her needs; the off-step renewal atom: whether a long absence carries a shared "how much happened" |

---

## 14. Checks run (/tmp/claude-0/cf6/checks.py; identities and one counterexample)

| Check | What | Result |
|---|---|---|
| C1 | (P-cons): cons − exact ⪰ 0; clipped spectrum; KL to reference (4000 random mixtures, dims 2–5) | min eig −1.4·10⁻¹⁴; clipped margin +1.3·10⁻⁴; KL rose in 0/4000 |
| C1b | exact mixture without the conservative term | clipped margin −0.071 (fails, as CCE1 G14–G16); KL rose in 0/4000 |
| C2 | satiation-habit weight Z e^{𝒥}: unbiased for the habit; bounds | E w = 0.997; E[wu] = −0.0038 against E_hab u = −0.0004 (MC); w ∈ [0.34, 62.3] inside [e^{−C̄}, e^{C̄}] = [0.005, 198] |
| C3 | (M): K(ψ) = K_0 + Σψ_iK_i under 2000 random box commands | max ‖K(ψ)‖ = 0.83; state → 0 |
| C3b | per-command stability without a common metric | radii 0.5 and 0.5; alternating product's norm 1.3·10¹³ after 40 steps |

**Re-read, not re-run:** CE1 K1–K6, CE2 K1–K5, CE3 K1–K8, CE6 K1–K7, and CCE1 G1–G16.

**Sources.** Read in this round's parents and critiques and cited as they report them: Jilkov and Li 2004; Orguner and Demirekler 2006; Rao and Teh (arXiv 1208.4818); Carvalho, Johannes, Lopes and Polson 2010; Wilson, Nassar and Gold 2010; Killeen and Fetterman 1988; Brown, Adams, Parees, Edwards and Friston 2013; Tallec, Blier and Ollivier 2019; Dedieu et al. 2019; George et al. 2021; Du et al. (MoM, arXiv 2502.13685). From prior reading, not re-checked: Pearl 2001 and Robins and Greenland 1992 (mediation); Lai and Wei 1982 (strong consistency of least squares in stochastic regression); Borkar and Varaiya 1979 (closed-loop identifiability); Johnstone, Johnson, Bitmead and Anderson 1982 (exponential forgetting); Jiang and Wang 2001 and Sontag 1989 (ISS); Zames 1966 (small gain); Rawlik, Toussaint and Vijayakumar 2012; Sutton, Precup and Singh 1999; von Holst and Mittelstaedt 1950; Sperry 1950; Blakemore, Wolpert and Frith 1998; Treisman 1963; Gibbon; Doob; Fearnhead and Sherlock 2006. No new web search was needed for this slot.

---

## Hand-back

**The operation.** The joined bank as one filter, S_{t+1} = 𝒰 ∘ 𝒫^{u_t}(S_t):
- additive factorial heads of causes, each a content contribution plus an MNIW law of its dynamic part;
- per-head chains with Gamma × Dirichlet × Beta rows and a lived, zero-mean, centred command modulation;
- CE2's renewing clock with an innate off-step list;
- an update on world-caused coordinates only, with her face, voice and words cut and a state-free appraisal of his words admitted;
- an act drawn from her satiation habit, tilted by the expected need cost under the interventional occupation, in a total-effect and a natural-direct-effect form, `seek.forecast` left open.

**New.**
- Theorem S, with the efficacy hull ℛ (rest at birth, bounded endogenous dynamics later);
- (L1⁺) with the centred log-linear command modulation;
- the common-metric margin (M);
- the conservative clock projection;
- the satiation habit with weight Z e^{𝒥};
- (J-NDE) in one formula;
- the appraisal channel with her words as regressors.

**Every serious objection** against CE1, CE2, CE3 and CE6 is repaired in its closed form or cited and narrowed (§0.1).

**Weakest point.** Theorem S(d)'s contraction margin can be exponentially small under over-sticky dwell, so silent stability is loose exactly where long moods live. The loop through him is bounded only on her side.
