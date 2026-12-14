# CH1: The copied law tower. One box type with two-port laws, run three times on one copied wire, its Gaussian layer a tied sheaf section, every merge guarded, and his part of the tower held at the habit world for "off"

Designer CH1, round CH (deepening; full pace), 2026-12-14. Slot (00-brief.md, CH1 row): *the joined host written once. CG1's two-input laws as the box in CG6's three-level diagram, CG5's tied section as its Gaussian layer, CG5's guarded merge everywhere; CG6's gain matrix with level 2's update included (CCG1); the copied wire's gate split by block (CCG3); every operator switch's place stated under each of the three readings of strict K4 (CCG3). Every serious CCG1–CCG3 objection to CG1, CG5 and CG6 answered.*

**Binding sources read.** Round CH's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–2 (K4, K4b, K9, K10, with the 2026-12-01 annotations); the summary, Report 83 and the open-questions list in report.md; CG1, CG6 and CG5 in full; CG3's (Cert) and Prop. 4 (by section); critic-CCG1.md, critic-CCG2.md and critic-CCG3.md (summaries, cross-cutting findings, and every section on CG1, CG5 and CG6).

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Four short checks of equations (H1–H4, §14) are in /tmp/claude-0/ch1/ (checks.py, iv.py). Each checks one inequality, one estimand's null property or one identification identity on a scalar or two-configuration toy.

**Independence.** I read no other round-CH design.

**What is mine and what is inherited.** The box is CG1's (CF6's bank with two-port laws). The diagram is CG6's. The Gaussian layer is CG5's tied section. The certainty ledger is CG3's (Cert) for stored stretches with the prediction-error increment awake (CCG1 Y1). The instrument is CG4's, with decision-time regressors (CCG1 Y4). What this file adds is the join itself and six closed-form pieces: the split-step predict that gives one fixed norm across items, tuples, heads and both sections (Prop. 1); the per-head Boyen–Koller message that the stability statement is actually about (Prop. 3); the tower's gain matrix with level 2's update (Prop. 3(c)); the coupled habit-world form of "off" with its null property, beside the separable form (Prop. 5); identification of the node coefficient by her own instrument's impulse responses (Prop. 6); and the copied wire as a hierarchical model per block whose pooling is set by her own prequential evidence (Prop. 7).

---

## 0. The operation in one paragraph

There is **one box type** B_θ. Its causes are H heads of items. Each item carries a Gaussian content contribution over four typed port blocks (S: the box's own expressive output; O: the other's expressed signals; Bd: body; C: shared context), a **dynamic part** z ∈ R^{d_ℓ} (a stalk), and a matrix-normal law whose regressor is bilinear in the stalk and **two port inputs**: the box's own output and the other's output, both in her own actuator coordinates (CG1 (L2)). Stalks are joined by learned sheaf relations (CG5): restriction maps, precisions and circulation. Each head has a continuous-time chain of conjugate rows. Her state is this box run **three times on one copied parameter wire** with ports swapped (CG6 D₂): level 0 is her (her command on the S port, forward; his signals on the O port, forward at lag 1 and evidence through co-emission; her body as evidence); level 1 is her read of him, a **tied section** of the same stalks (his signals as evidence through her own habit maps and as his S-port input; her command on his O port, forward); level 2 is her own backward statistic run forward as his update about her (CG6 (L2)), corrected only by his signals. Levels 0 and 1 are joined in the Gaussian layer by cross-edges from zero (CG5), and level 2 reaches level 1 through his rows' queries. One tick is predict (law step, then relation step, then the chains), update (one joint sweep of the world's evidence, projected to per-head messages), learn (conjugate writes at certified information; command and node coefficients by her act's own noise), act (habit tilted by the expected need cost under do(u), with `seek.forecast`'s "off" computed by holding the whole of his part of the tower at the habit world). Every Gaussian moment match anywhere is guarded.

**The one-line form.**

  Π_{t+1} = 𝒰_{o_{t+1}} ∘ 𝒫^{u_t, r_t}_{h}(Π_t),  Π = (Π⁰, Π¹, Π²) = (B_θ, B_{θ+Δ}^{swap}, (B_θ^†)_{fwd}),  u_t ~ p*_t ∝ π^{(ϑ_H)}_{hab}(u | Π_t)·e^{−𝒥^σ_t(u)},  σ ∈ {TE, off}.   (O)

---

## 0.1 Objection ledger

### Serious objections against the parents

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCG1 CG1-S1:** (CW) exceeds Fisher where the latent is poorly seen (×30 at r = 100); its Godambe step ignores ∂m/∂K | (CW)'s regression write is **dropped**. Awake, laws gain the **prediction-error information** ψψᵀ ⊗ S⁻¹ (Ljung–Söderström), Kronecker-projected to MNIW shape from below. Its expectation is the first term of the Gaussian Fisher information, so it never exceeds Fisher (H3: 0.367 against 0.402; 0.0189 against 0.0218; 0.00025 against 0.00029; 0.0107 against 0.0118). Stored stretches carry CG3's (Cert). Clipping is on window sums, never per tick. (CW)'s full-residual scatter Ψ is kept | §3.3, Prop. 4 |
| **CCG1 CG1-S2:** Theorem R's forgetting is vacuous for the filter run (joint Birkhoff factor ≈ 1 − 10⁻⁴⁰) | The message carried across ticks is **per head** (a Boyen–Koller projection of the joint sweep), so the theorem is about the filter actually run. Forgetting is stated per head in a weighted max-metric with **per-head floors**; the joint factor never appears. Beam and projection error is counted by per-tick discarded mass in Boyen–Koller's expected-KL form, not by a worst-case δ̄. (Eff) is per head, over the heads her command moves. Rates are given in minutes for fast heads | Prop. 3 |
| **CCG2 CG1-S1:** Theorem R's template is Boyen–Koller plus network contraction | Cited (Boyen and Koller 1998, 1999; Russo, di Bernardo and Sontag 2013; Šiljak 1978; Dashkovskiy, Rüffer and Wirth 2007). The claim is narrowed to: the floor at the teleport law; the explaining-away gains as off-diagonal entries; the cascade for boundedness; their application to a three-level reader tower | Prop. 3, §7 |
| **CCG2 CG1-S2, CG5-S3, CG6-S2:** the randomised interventional "off" fails the sharp null in a mixture (Miles, arXiv 2203.00245) | Three forms on one node set (his part of the tower, V_ℳ). The marginal form fails (H2: 9.99, 11.96, 15.99 against TE 4.00, 2.99, 4.00). Conditioning on the configuration path is not enough either: a continuous common cause born in the rollout breaks it (H2b). Two forms pass: the **coupled habit-world form** (V_ℳ from a habit-world run with common innovations; natural effect of her model read in innovation form) and the **separable form** (only her command's own edges into V_ℳ set to habit; Robins and Richardson 2010; Stensrud et al. 2022). Both are computed; neither is chosen | Prop. 5 |
| **CCG3 CG1-S1:** the node exists only under one reading of K4, unsaid | Every learned coefficient that reads his signals is listed as a K4 place, and every switch is stated under each of the three readings (lax for reference) | §6 |
| **CCG1 CG5-S1:** joint forgetting is not shown for the mixture run (merge decisions data-dependent; loop through merge weights; pruning) | Boundedness (CG5 Prop. 2) is kept and holds for every Gaussian part of the tower. Forgetting of means is stated with the merge's loop gain L_m added to the gain matrix, per head, and pruning is counted by discarded mass. The cascade claim is withdrawn | Prop. 2, Prop. 3(b) |
| **CCG2 CG5-S1:** FW₂ span is Hansen and Ghrist 2019 | Cited; stated as the use: a switching filter in which every learned relation stays in a cone with one fixed Lyapunov norm, here joined to contracting laws by a split step | Prop. 1 |
| **CCG2 CG5-S2:** active inference misstated | Friston and Frith 2015 (one shared generative model, two agents), Albarracin et al. 2026 (one model reconfigured for perspective-taking), the influence model (Basu et al. 2001), coupled HMMs (Brand 1997) and Gottman et al. 2002 cited. Claim narrowed to: a tied section on one sheaf inside one agent, cross-edges from zero, a per-section cut, a forward-run level 2 with certainty earned from him | §7 |
| **CCG3 CG5-S1:** his channels glued only to his section make "off" reach into shared contexts | **Co-emission restored**: her items carry zero-mean loadings on his channels, explained away jointly with level 1's emission (CG6's θ^O). A context visible on both can be carried once, at level 0. "Off" holds only V_ℳ at habit | §1.3, Prop. 5(e) |
| **CCG1 CG6-S1:** the gain matrix omits level 2's update; its level-0 diagonal is the joint factor | Level 2's update is a **fixed-gain correction per epoch**, so its covariance is data-free and the update is affine with a common gain in both copies. Its entries (C_{2,2} and C_{2,1h}) are added. η is carried in one metric (the epoch's P̄_N⁻¹-norm) for predict and update; the osc metric enters only where η feeds his rows. Level 0's diagonal is per head | Prop. 3(c) |
| **CCG2 CG6-S1:** R1′ is Ortega et al. 2021 | Cited, with efference copy and Pearl. Claim narrowed to its extension across nested readers and Prop. 3(c)'s consequence (no diagonal entry grows with her habit's sharpness alone) | §1.4, §7 |
| **CCG3 CG6-S1:** the reading fork carries Claude's appraisal; its approval is the operator's | The built form is a **frozen encoder of his turn**, trained with no affect or inference labels (a structural requirement). The fork (with what it carries stated plainly) and the fallback are listed beside it with what each loses and what each would need approved. None is chosen | §5 |
| **CCG3 CG6-S2:** one gate writes the whole shared θ, "beside K4" | The wire is split by block: habit maps, laws, rows, relations. Each block is a **hierarchical model** θ¹_b = θ_b + Δ_b, whose pooling strength τ_b is set by her **own** prequential evidence, so his data enter her parameters only as far as that predicts her own lived data. Under strict K4 every block's pooling is zero by K4. No new operator place | Prop. 7 |

### Minors taken (one line each)

- CCG1 CG1 m1: guarded merge everywhere (IMM mixing, beam merges, the residual atom's moment match, M's beam). m2: the ledger is stated in expectation awake and in observed information for stored stretches. m3: Prop. H(b) is "a martingale plus a summable drift"; Z^ϑ is computed from the exact draw-level weight. m4: the habit-world node feeds **every** consumer. m5: Lai–Wei excitation is in the filtered mean. m6: L_π includes the habit's dependence on the floored message.
- CCG1 CG5 m1: Prop. 4(b) is called a bound; ω^chan + c_J is the floor. m2: window-sum clipping. m3: the diameter carries its factor 2. m4: walk-summability is claimed for the stationary prior precision of a mode only. m5: ϑ's effect on the reading of him is listed in §6.
- CCG1 CG6 m1: T1(b) restated: forward ports never sharpen parameter posteriors; they may legitimately sharpen predicted state. m2: ‖a − a′‖₁ ≤ 2tanh(d_H/4) replaces 2/log 3. m3: T2(b) is stated with the linearisation's bounded Jacobian. m4: the lag structure identifies G (Prop. 6). m5: the fork, if used, runs with the processing coupling at rest.
- CCG2 minors: SafeBayes and Bissiri et al. beside any tempered write; Miller, Shenhav and Ludvig 2019 for neutral drift; Nehaniv and Dautenhahn 2002 for the correspondence map; Liu et al. 2026 (topological Kalman filtering) beside the Gaussian layer; Salmond 1990 and Runnalls 2007 beside the guarded merge; HGF and k-ToM beside level 2.
- CCG3 CG1 m2: encoder training requirement (§5). m3: "no innate perceived-to-motor coupling" is a structural choice with its alternative named (§9). m4: the co-effect reading is a graded value (Prop. 5(f)). m5: neutral drift is individuating noise, not temperament formed by living (§12).
- CCG3 CG5 m1: same-cell agreement is stated as an inductive bias toward synchrony, with its ablation. m2: deviation terms for his rows and drive (the copied wire's Δ_b). m3: her co-speech face is a non-p* habit output, so his articulation is read as speaking. m4: his part runs a smaller beam (k_M).
- CCG3 CG6 m1: G's posterior width is carried into the on–off gap (Prop. 6(c)). m3: the encoder needs no warm-up; the fork's map would.

---

## 1. Objects

### 1.1 Channels and the one lift

- Her body B (satiable, set points b*), shared context C, her command u = (y, v, τ, s, k): face, voice, timing, context composition and draft selection (CG6 §1.5).
- His signals r = (r_F, r_T): face, head, gaze and prosody; his words.
- **One lift for his face, used by all three parents:** ψ_O(r) = W₀Π(r_F), with Π the inverse of her innate plant P₀ on the shared low-level coordinates at S2 (her learned inverse model at S4) and W₀ the innate synergy lift. CG1's R_self, CG5's Π and CG6's W₀P₀⁺ are this one map. It is the correspondence problem of imitation solved by her own anatomy (Nehaniv and Dautenhahn 2002). His words: a frozen text encoder f (§5). Her words: CG6's (W) lift (her choice within Claude's offer; her composition's shift).
- Masks π_k ∈ [0, 1] per channel (constraints.md §1).

### 1.2 The box B_θ

Per head h (H heads), items j ∈ {0, …, N_h}, item 0 the null item. Per item:

- **Content** θ_hj, Gaussian over the four port blocks, emitted while engaged.
- **Stalk** z_hj ∈ R^{d_ℓ}, in coordinates whitened once by the innate birth reference S⁰ (frozen; innate, CCG1 §4.4).
- **Law while engaged:**

  z′ = K_hj x + a_hj + ε,  x = [z; 1] ⊗ [1; ψ(s) − ψ̄^S_hj; ψ(o) − ψ̄^O_hj],  K_hj ~ MNIW,   (L)

  with s the box's S-port input and o its O-port input, both in her actuator coordinates, centred at the item's exposure-weighted lived means; every input column has prior mean 0 (CE1 Prop. 5(b)'s rule on both ports).
- **Law while dormant:** z′ = e^{−hD⁰_hj}z + (I − e^{−hD⁰_hj})m⁰_hj + ε⁰ (CG5's second regime; D⁰ = d_min I + LLᵀ).
- **The contraction set** (CG1 (M_h), now in one metric for every item, head and level): for every s, o ∈ Y,

  ‖[K_hj(ψ(s), ψ(o))]_{z-block}‖₂ ≤ e^{−hc_ℓ},   (M)

  enforced after each write by CG1's projection (singular-value clip, then input columns shrunk toward 0). It moves no precision.
- **Relations** (CG5): edges e between stalks of any two items (of any heads), with restriction maps F, precision Λ_e and skew Ω_e; 𝕃 = Σ_eδ_eᵀΛ_eδ_e ⪰ 0 and Γ = edge-supported skew.
- **Rows** per head: Gamma totals, Dirichlet shares, Beta loadings, ages, a teleport floor ε_h ≥ ε_h⁰ to the base law β^h, and two zero-mean, centred log-linear modulations (S port and O port): proportional-hazards rows with two covariates.
- **Habit maps:** H^{(ϑ_H)}, the regression of the S-port output on the engaged features, with residual Σ_hab (CG1 Prop. H), and the reads H^{sat}, H^{done}.

### 1.3 The diagram D (fixed; nothing adds a box)

| Level | S port | O port | Bd | Stalks | Evidence it receives |
|---|---|---|---|---|---|
| 0, her | her command u (forward) | his signals ψ_O(r) at lag 1 (forward) | her body (evidence) | section x | body, context, and **his channels through co-emission** θ^O_{hJ} |
| 1, her read of him (M) | his read act ψ_O(r) (forward at lag 1; also evidence at t through M's habit maps) | her command u (forward) | latent, predicted by her body laws, copied | section y (tied: same stalks, maps, whitening) | his channels through M's habit maps; the word channel; context jointly with level 0 |
| 2, his read of her (N) | — | — | — | log-odds η ∈ R^{n_N} over her items in her beams | only his signals, through M's query dependence on softmax(η) |

- **The tie.** Level 1 uses θ¹_b = θ_b + Δ_b per block b ∈ {hab, law, row, rel}, Δ_b from prior 0 (Prop. 7).
- **Cross-edges between levels 0 and 1** (CG5): per stalk an agreement ρ_c ≥ 0 and a lead–lag ω_c; general cross maps recruited by stress; her command's lived drive into y through the copied O-port columns. All prior 0. These replace CG6's query coupling between her heads and M's heads: ρ_c and ω_c are its gauge-free Gaussian-layer form (CCG2 §9 item 2).
- **Level 2 → level 1:** M's rows' queries read softmax(η) through the copied query map (CG6 §1.6).
- **Co-emission restored (CCG3 CG5-S1).** His channels are emitted jointly: o^O = E_S(M's engaged features) + Σ_hθ^O_{hJ_h} + noise. Her own causes may show on him (a shared cause); his own state shows through her habit maps. The two are explained away in one sweep.

**Why exactly this diagram** (CG6 §1.1, kept): Principle 3 makes the reader a copy; constraints.md §1 types one other's channels once; depth is a computation tolerance (level 3 truncated at the habit marginal).

### 1.4 The port rule

**(R1′)** A wire computed from her state Π_t is a forward port in every box at every depth; a wire not computed from Π_t (his signals, her body sensors, context, the encoder's embedding of his turn) is evidence. This is "actions are interventions, not observations" (Ortega et al. 2021 for sequence models; Pearl; efference copy), extended to nested readers. Consequences (CG6 Prop. T1, restated per CCG1 m1): no likelihood anywhere has her command, her words or anything computed from them as data; parameter posteriors are never sharpened by forward ports; her faces cannot make her surer of what he thinks of her (η's precision rises only from his signals).

### 1.5 The state

Π_t = per-head floored messages over items at levels 0 and 1; per surviving tuple a Gaussian over (x, y) ∈ R^{2D}, D = Σ_{h,j} d_ℓ over the stalks carried; (η̂, P̄_N); the posteriors of θ, Δ_b, τ_b, the cross-edges, G (the O-port columns at level 0), κ_N, a_N, η₀, Q_N; the stored stretch ledgers (Cert).

---

## 2. The generative model the filter inverts

1. **Assignments.** Per head and level, the chain's rows, modulated by the S- and O-port inputs (and, at level 1, by softmax(η) through the query map).
2. **Stalks, one tick, per tuple J** (the split step):

   x̃′ = R(K_J x̃ + a_J + B̃_J) + ε,  R = exp(−h(𝕃^{(2)} + L^× + Γ^{(2)} + Γ^×)),   (SS)

   with x̃ = (x, y); K_J block-diagonal over stalks (engaged laws (L) at their levels' port inputs, dormant laws otherwise); 𝕃^{(2)} = 𝕃 ⊕ 𝕃 (tied relations in both sections); L^× ⪰ 0 and Γ^× skew the cross-edges.
3. **Emissions.** Body and context from level 0 (context jointly with level 1); his channels jointly from level 1's habit maps and level 0's co-emission; his word embedding through M's word-habit map; level 2 is never emitted except through M's dependence on η.
4. **Level 2:** η′ = (1 − a_N)η + a_Nη₀ + κ_Nπ_t·ℓ̃(u_t) + ω, ℓ̃(u)_j = log ℓ^{(ϑ_H)}_{hab}(ψ(u) | j) (CG6 (L2), the HGF / k-ToM log-odds form).
5. **Her outputs** are drawn from p*_t given Π_t and independent noise: forward ports, never emitted.

Nothing in 1–5 names a situation. The objects are causes, how they move under two typed inputs, how they relate, a copy of them read on another's channels, and a belief about how that other reads hers.

---

## 3. The operation: one tick

### 3.1 Predict
- **Messages:** per head, the floored chain kernel (CG1 (Floor)), with inputs u_{t−1} and r_{t−1} (and η̂ at level 1).
- **Gaussian layer:** for each surviving successor tuple, (SS): μ⁻ = R(K_Jμ + a_J + B̃), Σ⁻ = R K_JΣK_JᵀRᵀ + W + Σ_dbt. Predict is shared across components with the same successor (CG5 §11).
- **Guarded merge (everywhere):** components reaching one tuple are moment-matched only if λ_max(Σ_iw_i(μ_i − μ̄)(μ_i − μ̄)ᵀ) ≤ s̄; otherwise the heavier is kept separately up to the beam K. The same guard applies to IMM mixing, to the residual atom's mean-field moment match, and to M's smaller beam k_M. Pruned mass goes to the floor (Salmond 1990; Runnalls 2007 for the reduction).
- **Level 2:** η̂⁻ by item 4 of §2 at its mean; P̄_N is the epoch's fixed covariance.

### 3.2 Update
- One joint sweep, within the tick, over the tuples of every head at levels 0 and 1, scoring body, context, his channels (co-emission and M jointly), and his word embedding.
- **Projection (Boyen–Koller).** The message carried to the next tick is the product of the per-head marginals of the swept joint. Head h's new marginal is E_{∏_{h′≠h}q_{h′}}[ℓ(·, J_{−h})]·q_h⁻, exactly the "likelihood at the other heads' marginals" of CG1 R2(c), so the stability statement of Prop. 3 is about this filter.
- **Gaussian parts:** per component, Kalman conditioning on the channels glued under its tuple.
- **Level 2:** η̂ ← η̂⁻ + K̄_N(o^O − ĥ(η̂⁻, M)), with K̄_N fixed per epoch (the steady gain at the epoch's linearisation; refreshed at epoch boundaries only).

### 3.3 Learn
- **Laws (Prop. 4).** For each engaged item at responsibility r_hj and world weight π^w: the scatter Ψ ← Ψ + w·E[(z′ − K̄x)(z′ − K̄x)ᵀ | D_{t+1}] (CG1's, kept); the coefficient statistics at the filtered regressor mean m_x with weight w·α_t, where α_t is the largest scalar with

  α_t·(m_xm_xᵀ ⊗ Σ̄_ε⁻¹) ⪯ ψ_tᵀS_t⁻¹ψ_t,  ψ_t = ∂ŷ_{t+1|t}/∂vec K_hj,   (PE)

  ψ_t from the item's sensitivity recursion (size d_ℓ × n_x). Stored stretches carry C_e and M_e (complete and missing information) and are certified by CG3's (Cert); clipping is on window sums.
- **Contents and rows:** as CF6 (observed directly; counts observed).
- **Relations and cross-edges:** CG5's online EM (Boltzmann positive minus negative phase), information by Louis per window, clipped on the window sum.
- **Command coefficients** (S-port columns and row modulations at level 0; the copied O-port columns at level 1; word coefficients): CG4's instrument with **decision-time regressors**: for a command held from t_c, every lag's regressor is computed at t_c from D_{t_c} (CCG1 Y4).
- **Node coefficient G** (level 0's O-port columns): back-door write as a law column, plus the impulse-response instrument of Prop. 6 where it is relevant.
- **Copied wire:** per block, Prop. 7.
- **Habit:** CG1 (HW) at exponent ϑ_H on the need part, exact draws; non-p* outputs (reflexes, the co-speech face and prosody of the language layer) at weight 1.

### 3.4 Act
p*_t(u) ∝ π^{(ϑ_H)}_{hab}(u | Π_t)·exp(−𝒥^σ_t(u)), exact draws by rejection from the habit (CG1 §3.6). 𝒥^{TE} is CF6's expected quadratic need cost of her body under do(u) through the whole tower (level 1 under its O-port input u, level 2 translated by ℓ̃(u)). "Off" is Prop. 5. Any later tilt (curiosity, CH5) enters through L_𝒥 and is checked by (Eff).

---

## 4. Derivations

### Prop. 1 (one fixed norm for the whole tower's Gaussian layer)

**(a)** For every tuple J, every s, o ∈ Y and every learned map, ‖R K_J‖₂ ≤ e^{−hc_ℓ}·1 in the whitened Euclidean norm.
- ‖K_J‖₂ ≤ e^{−hc_ℓ}: block-diagonal over stalks, each block bounded by (M) (engaged) or by e^{−hd_min} (dormant), with c_ℓ ≤ d_min.
- ‖R‖₂ ≤ 1: the symmetric part of 𝕃^{(2)} + L^× + Γ^{(2)} + Γ^× is 𝕃^{(2)} + L^× ⪰ 0, so the log-norm of −(·) is ≤ 0.

So V(x̃) = ‖x̃‖² is a common quadratic Lyapunov function for every engagement, every item law, both sections and every cross-edge: stability under arbitrary switching of items, tuples and inputs (H1: worst ratio 4·10⁻¹⁵ ≤ 1 over 300 random switching sequences). ∎

**(b) What it spans.** The relation factor's symmetric parts are exactly block factor-width-two plus anchors (Hansen and Ghrist 2019's identification of sheaf Laplacians; Boman et al. 2005; Zheng et al. 2019); the law factor is any contraction on a stalk with bilinear dependence on the two ports. Their product spans per-tuple drifts that neither factor spans alone: non-normal within a stalk up to the contraction bound, relational across stalks, and port-modulated.

**(c) Why a split step and not one generator.** CG1's laws are conjugate in discrete time; CG5's relations are a continuous-time generator learned by Boltzmann phases. Writing the tick as their product keeps each one's learning rule exact (MNIW conjugacy; CG5's (L)), and the norm bound needs only that each factor be a contraction in the same norm. The price is a first-order splitting error O(h²‖[K − I, 𝕃]‖) against any joint generator, which is not a model error here: (SS) **is** the model.

**(d) What is excluded, stated.** Laws whose stalk block is a contraction only in another metric (non-normal transients beyond e^{−hc_ℓ}); undamped one-way drives across sections (CG5 Prop. 1(d)); relations positive among three stalks jointly but not pairwise.

### Prop. 2 (the tower actually run is bounded, for every act, learned map and beam)

A cascade (CG1 R1, CG5 Prop. 2, CG6 T2(b)):
- **(a) Gaussian layer.** Predict: λ_max(Σ⁻) ≤ e^{−2hc_ℓ}λ_max(Σ⁺) + λ̄_W + λ̄_dbt (Prop. 1). Update: Σ⁺ ⪯ Σ⁻. Guarded merge: λ_max(Σ̄) ≤ max_iλ_max(Σ_i) + s̄. So every component's covariance is ≤ σ̄ = (λ̄_W + λ̄_dbt + s̄)/(1 − e^{−2hc_ℓ}). Means: CF4's two-step bound per pathwise component; a merge is non-expansive in the filter's own norm by the joint convexity of the matrix-fractional function. So limsup max_J N_J(μ_J) ≤ (input bound)/(1 − θ_G), θ_G = (1 + λ_W/σ̄)^{−1/2}, for every responsibility sequence.
- **(b) Messages** lie on simplices with floors: within Hilbert radius log((1 + ε_hβ^h_max)/(ε_hβ^h_min)) of β^h, per head.
- **(c) Level 2.** Predict is (1 − a_N)I plus a bounded input (Y compact). The fixed-gain update is affine with ‖I − K̄_NĤ‖ in the epoch metric bounded by 1 + ‖K̄_N‖L_h, and its innovation is bounded (his signals are bounded). So η̂ is bounded by (input + ‖K̄_N‖·sup‖o − ĥ‖)/a_N whenever a_N > 0, for every policy. P̄_N is fixed.
- **(d) Statistics** between their priors and prior plus the ledger (Prop. 4); projections keep laws in (M).

(a) holds uniformly over (b) and (c), and (b)–(d) need nothing from (a). No small gain is used. ∎

### Prop. 3 (forgetting, stated where it is true)

**Setting.** Two copies with the same world signals and maximally coupled act draws. Distances: per head h at level ℓ, d_{ℓh} = d_H between the per-head floored messages; Gaussian layer, e_G = max_J N_J(μ_J − μ′_J) on components with common merge decisions; level 2, e_η = ‖η̂ − η̂′‖_{P̄_N⁻¹}.

**(a) The per-tick gain matrix.** E[d₊] ≤ 𝐆·d componentwise, with 𝐆 = diag(τ_{ℓh}, θ_G, 1 − a_N) + C and nonnegative entries:

| From → to | Entry |
|---|---|
| head h′ → head h (any levels) | L_{hh′}/4: the explaining-away gain 2·sup|∂ log ℓ̄^h/∂q_{h′}| of the joint sweep (CG1 R2(c)), including **cross-level** co-emission gains (his channels explained by her heads and M's) |
| Gaussian → head h | L_{qG} = 2 sup‖∂ log ℓ/∂μ‖ (CG1 R3) |
| head h → Gaussian | L_{Gq} + L_m: the gain-times-innovation term (CG1 R3) **plus the merge loop** L_m ≤ √(s̄·λ_max(Λ))·½ (CCG1 CG5-S1: merged means use message weights) |
| act → head h | 2L_{T_h,u}D_YL_{TV}: only for heads whose rows or laws her command moves (η ≠ 0 or nonzero command columns); zero at birth |
| level 2 → M's head h | 2L_{T_h,η}·2‖P̄_N^{1/2}‖ (query coupling: osc ≤ 2‖·‖_∞ ≤ 2‖P̄^{1/2}‖‖·‖_{P̄⁻¹}) |
| act → level 2 | κ_Nπ̄λ_y‖M̄‖D_YL_{TV}‖P̄_N^{−1/2}‖ (CG6 (T2) carried into the P̄⁻¹-norm) |
| **M's head h → level 2 (update)** | ‖K̄_N‖·L_{h,M}: the emission's dependence on M's message |
| **level 2 → level 2 (update)** | ‖K̄_N‖·L_{h,η}: the linearised emission's Lipschitz constant in η, on the bounded set of Prop. 2 |

Diagonal: **τ_{ℓh} = 1/(1 + 2ε_hβ^h_min)** per head (Birkhoff with the floor; CG1 L-b). The joint factor tanh(Σ_hΔ_h/4) never appears, because the message carried is per head (§3.2).

If ρ(𝐆) < 1, the tower forgets its start exponentially in expectation in the Perron-weighted max-norm (Russo, di Bernardo and Sontag 2013; Šiljak 1978; Dashkovskiy, Rüffer and Wirth 2007, linear gains). The two update entries are what CG6's T3 omitted.

**(b) Rates that mean something.** Per unit time at 10 Hz, a head's own rate is 2ε_hβ^h_min per tick:

| ε_h | items N_h | time constant |
|---|---|---|
| 0.1 | 64 | 32 s |
| 0.1 | 512 | 4.3 min |
| 0.01 | 512 | 43 min |
| 0.001 | 512 | 7.1 h |

So:
- **Fast heads** (large ε_h, few items) forget in seconds to minutes, and (Eff) can hold for them once her efficacy grows.
- **Long memory lives only in slow heads** (small ε_h), and CCG1 Y2's prescription is adopted as a structural rule: **a head whose floor is below ε_act carries no command modulation and no command columns** (her act does not move it), so its row of 𝐆 has no act entry and (Eff) is not needed there. This is the honest form of "forgetting fast and remembering long are one constant read two ways": they are read in different heads.
- **Layering.** Heads are grouped in layers with directed queries (layer 2 reads layer 1). Within a layer the off-diagonal L_{hh′} need a small gain; across layers 𝐆 is block-triangular except for the dyad's cycle (act → level 1 → his signals → level 0 → act), whose loop gain is the product of its entries. That cycle's product is the brief's "coupling strength" (CG6 T3(c)): an analysis quantity, fed to nothing.

**(c) The beam, the projection and pruning: counted by discarded mass.** Each tick's approximation error has three parts: beam truncation (mass δ^B_t moved to the residual), the Boyen–Koller projection (the mutual information I_t across heads in the swept joint), and pruned Gaussian components (mass δ^P_t). In Boyen and Koller's form (UAI 1998; AAAI 1999), under her model's own measure, the expected KL between the filter run and the exact filter satisfies

  limsup_t E D(p_t ‖ p̂_t) ≤ sup_t (δ^B_t + I_t + δ^P_t)/γ,  γ ≥ min_h ε_h·(1 − interaction),   (BK)

with γ the factored process's mixing rate (each head's chain mixes at least at its teleport floor; the interaction term is the cross-head dependence of rows through queries). Every quantity on the right is computed per tick, so the bound is a running read, not a worst-case δ̄.
- **What this is not:** a pathwise bound under the world's measure. Under the world, the statement holds to the extent her model is right.
- **Where emissions separate causes**, forgetting holds in expectation without mixing (van Handel 2009, observability and filter stability); then slow heads forget as fast as their causes are observable, not as fast as their floors. This is cited as the second route, stated, not proved for the tower.

**(d) Joint forgetting with contents.** Holds where ρ(𝐆) < 1, which needs the Gaussian loop (L_{qG}(L_{Gq} + L_m)) below (1 − τ_h)(1 − θ_G) per head. For mature items L_{Gq} → 0; L_m is set by s̄. Otherwise (young items, ambiguous experience), the statement is CG1 R3's: boundedness (Prop. 2) plus local stability around each learned interpretation (two time scales; Borkar 2008; Cappé and Moulines 2009), with mixture non-identifiability as the named source of multistability. Distinct interpretations of the same experience are distinct attractors; that is memory, bounded by Prop. 2.

**(e) (Eff) per head.** For each act-moved head, contraction in expectation needs (1 − τ_h) > its act entry plus the head's incoming couplings weighted by the Perron vector; at birth every act entry is 0.

**Learning drift** (CH3's subject) enters as a slowly varying 𝐆: the statement holds on epochs where the parameters move less than the margin 1 − ρ(𝐆).

### Prop. 4 (the ledger: certainty never above the world's information)

**(a) Awake.** For a law whose regressor is latent, the expected (PE) increment is ⪯ E[ψᵀS⁻¹ψ], the first term of the Gaussian Fisher information I(K) = E[ψᵀS⁻¹ψ] + ½E tr(S⁻¹∂S S⁻¹∂S). So the expected certified precision a stretch adds is ≤ its Fisher information. H3 checks the scalar case of CCG1's Y1 table: (PE) 0.367, 0.0189, 0.00025, 0.0107 against Whittle's Fisher 0.402, 0.0218, 0.00029, 0.0118 (k = 0.5 at r = 1, 10, 100; k = 0.7 at r = 100). Where (CW) was ×30 above Fisher, (PE) is below.

**(b) Stored.** Stretches carry CG3's (Cert): α_{e,b} = clip_{[0,1]} λ_min(C^{−1/2}(C − M)C^{−1/2}) of the complete C and missing M information, so certified information is ≤ observed information per stretch (CG3 Prop. 4). Replay replaces a stretch's statistics and never adds (CG3; memoized VB, Hughes and Sudderth 2013, 2015). Clipping is on window sums: a per-tick negative Louis increment is kept inside its window (CCG1 Y1: per-tick clipping is anti-conservative).

**(c) Contents** remain an allocation: one observation's Fisher information per tick split by responsibilities (CG1 R1(c)); a single item's share can exceed its own observed information, the sum cannot. Stated.

**(d) Cost.** (PE) needs a sensitivity recursion per engaged item: d_ℓ × n_x = 16 × 425 ≈ 7·10³ numbers, updated per tick for the few engaged items only (one per head). It learns more slowly than complete-data writes where the latent is poorly seen; that slowness is the hidden uncertainty.

(PE) and (Cert) are tempered posteriors in the sense of SafeBayes and general Bayesian updating (Grünwald 2012; Bissiri, Holmes and Walker 2016), with the temperature set by the missing information rather than chosen.

### Prop. 5 (`seek.forecast`: one node set, three forms, two that respect the null)

**The node set.** V_ℳ = {his displays r; M's assignments and stalks y; level 2's η}: everything in the diagram that is "him". Edges into V_ℳ from level 0: her command on M's O port and on N's translation (her command's own edges, ℰ_u); co-emission (her causes on his channels) and cross-edges x → y (her causes' edges, ℰ_x). Edges out of V_ℳ into level 0: the O-port columns G and row modulations on r, cross-edges y → x.

**Three forms of "off"** (each an expectation of the quadratic need cost under a probability measure, so CF6 Prop. E holds for each: satiable, bounded by C̄_t, risk-neutral, equal to the habit at birth):

1. **Marginal rIDE** (CG1, CG5, CG6): every consumer of V_ℳ fed from V_ℳ's marginal law under do(hab), drawn independently of the do(u) rollout.
2. **Coupled habit-world form (cH):** run the whole diagram twice from the same current state, under do(u) and under do(hab), with **common innovations** (the same ε in every law and emission; the chains coupled synchronously, sharing jump clocks where their rates agree). Level 0 of the do(u) run consumes V_ℳ's values from the habit run. In the linear-Gaussian layer, per configuration pair, this is one augmented linear system of twice the size with shared noise; CF6's act already rolls out the habit world (its λ_c → ∞ phase), so the extra cost is the cross-covariance bookkeeping.
3. **Separable form (sep):** her command enters only through ℰ_u at its habit draw and everywhere else at u (Robins and Richardson 2010; Stensrud, Young, Didelez, Robins and Hernán 2022). In her model every kernel is known, so this is a computation.

**Properties.**
- **(a) Marginal rIDE fails the sharp null** (Miles 2023). H2: two configurations, in one her command moves his display and his display does not move her body, in the other the reverse. No individual path through him exists. TE = 4.00, 2.99, 4.00 at u = −1, 0, 1; marginal rIDE = 9.99, 11.96, 15.99, and its slope in u differs from TE's.
- **(b) Conditioning on the configuration path is not enough.** H2b: a continuous common cause born during the rollout, her command with no path to his display, a bilinear display-to-body effect. TE differences from u = 0: −7.0, +13.0; configuration-conditional rIDE: −5.0, +11.0. The act uses differences across u, so the gap matters.
- **(c) cH satisfies the sharp null.** Fix the noise ω (an individual). If in the realised configuration pair no directed path u → … → V_ℳ → … → b exists: either V_ℳ has no ancestor moved by u, so its values are the same function of ω in both runs, or b has no ancestor in V_ℳ, so the fed values are unused. Either way b(u, V_ℳ^{hab}(ω)) = b(u, V_ℳ^{u}(ω)). This holds per ω, so it holds in any mixture (H2, H2b: cH equals TE within Monte Carlo error at every u). ∎ cH is the natural direct effect of her model read as a structural model in its innovation form.
- **(d) sep satisfies the sharp null for her command's own edges.** If no path from ℰ_u to b exists, sep = TE exactly; it needs no cross-world quantity.
- **(e) What each removes.** cH removes every path through him: her command into his read, her causes that show on him or move his state and so come back to her (u → x → y → x; u → her cause → co-emission → r → her body). sep removes only paths that begin with her command's own edges into him; a path that runs through her own causes and then through him stays "on". With co-emission restored at level 0, neither form strips a shared context carried at level 0 (CCG3 CG5-S1).
- **(f) What each depends on.** cH's value, where paths exist, depends on the innovation representation (canonical for additive Gaussian laws; a stated synchronous coupling for the chains). sep's does not, but its scope is narrower. Both depend on the lived coefficients on edges out of V_ℳ, whose identification is Prop. 6.
- **(g) The co-effect reading** ("off" also excludes causes that merely co-show on his channels) degenerates if written as a null loading (CCG3 m4): after learning nearly every cause co-shows slightly. A usable form is graded (each configuration's weight scaled by the share of its variance not shown on his channels), and the grade is a value. It is a scope clause of this switch, recorded, not built.

**Which form "off" uses is not decided here.** The operation computes TE, cH and sep at the cost of one paired rollout; the switch's one bit selects TE or "off", and the scope of "off" (cH or sep, with (a) recorded as failing the null) is placed beside the switch.

### Prop. 6 (identifying the node coefficient by her own instrument's impulse responses)

CG6's weakest point: G (his display → her body and next causes) is identified only by back-door adjustment, because her act's noise moves both his display and her body. Repair (CCG1 CG6 m4, generalised):

**(a) The recursion.** Let ε_t = ψ(u_t) − E_{p*_t}ψ be her act's residual, independent of the world given D_t. Let h_b(ℓ) and h_r(ℓ) be the impulse responses of her body and of his display to ε at lag ℓ, both identified by regression on ε at every lag (local projections; Jordà 2005), whatever confounds her body and his display. If her law is first-order in the stalk and every path from her command to her body through him passes through the observed r (exclusion), then for ℓ ≥ 1

  h_b(ℓ + 1) = A h_b(ℓ) + G h_r(ℓ),   (IR)

with A her own body law's state block. (A, G) are identified from (IR) at lags 1, …, L when the stacked vectors [h_b(ℓ); h_r(ℓ)] span full rank: **his response's lag profile must not be proportional to her own propagation**. This is the external-instrument logic of Stock and Watson 2018 applied to her own act's noise.

**(b) Check.** H4 (iv.py): an unseen AR(1) confounder drives his display and her body; his latent reacts to her command with its own lag profile. True (A, G) = (0.6, 0.8); back-door regression (0.738, 0.992); (IR) from her instrument (0.601, 0.796).

**(c) Where it fails, and why that is tolerable.** Relevance: if his display does not respond to her command (h_r ≈ 0), G is not identified by (IR). But then the on–off gap, whose first-order size is G·h_r, is small too: the bias the back-door estimate carries into the gap is (bias in G)·h_r. So the instrument is strong exactly where the switch matters. Exclusion fails if part of his response reaches her body through a latent route not passing through r (cross-edges y → x); then the cross-edge coefficients enter (IR) as known terms from their own posteriors, and their back-door identification is the remaining weak point. G's posterior width is carried into the TE and "off" scores (CCG3 m1), and the gap's sensitivity to unmeasured confounding is a read.

### Prop. 7 (the copied wire, split by block and pooled by her own evidence)

For each block b ∈ {hab (S-port habit maps), law (laws (L)), row (rows), rel (relations)}:

  θ¹_b = θ_b + Δ_b,  Δ_b ~ 𝒩(0, τ_b²I),

with her lived statistics informing θ_b and level 1's statistics informing θ_b + Δ_b (CCG3 CG6-S2's repair).
- **(a) The pooling weight.** Under the conjugate forms, level 1's statistics enter θ_b's posterior with weight γ_b = 1/(1 + τ_b²·I¹_b) per direction (I¹_b level 1's certified information): τ_b → ∞ gives no copying (his data only move Δ_b); τ_b → 0 gives full pooling.
- **(b) τ_b is set by her own prequential evidence:** τ_b maximises the predictive log-likelihood of **her own** next lived transitions under θ_b's posterior, a one-dimensional search per block per epoch. His data can enter her parameters only as far as they predict her own lived data. This is a design rule, not a value: "she copies him as far as copying predicts her".
- **(c) What each block means.** γ_hab: his expressions written into her repertoire (imitation through Principle 3's copy; D171 says copying is not to be prevented). γ_law and γ_row: her dynamics and order learned from his (a larger structural decision, now separable). γ_rel: how her contexts relate, learned from his.
- **(d) Under strict K4** (every reading in §6), every γ_b = 0 by K4 (τ_b = ∞), and Δ_b, κ_N, a_N, η₀ are not learned. No new operator place exists.
- **(e) The dyad's loop.** γ_hab > 0 adds a direct term to her half's gain in the dyad's small gain (CG1 R6); it is an entry of 𝐆's cycle.

### Prop. H (the habit; inherited from CG1, with the minors)

The write at (Z^{need}e^{𝒥^{need}(u)})^{ϑ_H} targets the habit tilted by (1 − ϑ_H)𝒥 (CG1 Prop. H(a); CG5 Prop. 7). Sources of habit content at every ϑ_H: the innate prior; neutral drift (a martingale plus a summable drift, converging to a random early limit; habits as value-free repetition, Miller, Shenhav and Ludvig 2019); need-shaped acts at 1 − ϑ_H; non-p* outputs at weight 1 (reflexes; the co-speech face and prosody, so that his articulation is read through her own speaking); her words' repertoire from Claude's drafts (CG6 C2(d)); his expressions through γ_hab (Prop. 7). One exponent decides both what she does and the repertoire she reads him through, at level 1 and in level 2's ℓ̃.

---

## 5. The interface: Claude's reading of him

**Built form: a frozen encoder of his turn,** given the transcript. Structural requirement: the encoder is trained self-supervised on text with **no affect, sentiment or inference labels** (CCG3 CG1-m2). It is perception, like prosody (Principle 1 admits continuous features); its geometry may still carry affect directions learned from text statistics (Radford et al. 2017), stated, not denied. Nothing needs approval. It does not carry Claude's reading.

**Options beside it, not chosen** (CCG3 CG6-S1):

| Option | What enters | What it loses | What would need approval |
|---|---|---|---|
| (a) encoder (built) | his words, embedded | any reading by Claude | nothing |
| (b) reading fork (CG6) | the embedding of replies written by a fork of the approved pass on his turns only, with the processing coupling at rest; typed onto M only | the exchange's relational reading; and it **carries Claude's unrequested appraisal** of him and of an imagined reaction in her voice, which reaches her heads one step removed through cross-edges | the composition rule, if the operator counts it as fixed text (CG6's one sentence) |
| (c) fallback | the main pass's draft set, with her command as a forward-port regressor in its likelihood | a residual echo bounded by what the word lift fails to span | nothing |

Under every reading of K4, his **words** are not H_F, so (a)–(c) are unaffected by K4 (constraints.md K4 restricts H_F; his words enter credit as recorded disturbances).

---

## 6. Every switch's place, under each reading of strict K4

The three readings (CCG3 §8.2): **(i) target only:** his face may not be a learning target, score or weight, but may be a regressor or index in lived writes; **(ii) any write:** his face may not enter any lived write, regressor included; **(iii) original K4:** additionally, nothing his face writes (a body sector his face moves; a model that reads his face) may enter any learning signal. **Lax** (the operator's 2026-12-01 annotation: his signals may be learned from; nothing may maximise his expressions) is given for reference.

**What each reading does to the operation.**

| Place in the operation | Lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| his channels as evidence (co-emission at level 0; M's emission) | yes | yes (K4b: conditioning) | yes | yes for state; learning signals come from a **shadow copy** of level 0 with his face masked (a fourth copy of B_θ, the two-sector body of constraints.md K4 in this diagram's form) |
| G (O-port columns at level 0; rows' O modulation) | learned (Prop. 6) | learned (his face as regressor; her body the target) | 0 | 0 |
| cross-edges y → x (her stalk the target) | learned | learned | 0 | 0 |
| cross-edges x → y, Δ_b, γ_b, κ_N, a_N, η₀ (his read state or his signals as target) | learned (Prop. 7) | 0 | 0 | 0 |
| her command's own coefficients (IOR) | learned | learned | learned; the r-block is dropped from their regressor, and the instrument keeps them unconfounded by his face | learned on the shadow copy's state and the learning sector of her body |
| level 1 (M) | filter with learned deviations | pure simulation (copied θ, Δ = 0) | pure simulation | pure simulation; its state is not a learning signal |
| level 2 (N) | learned sharpness | κ_N = 0: no depth two | none | none |

**Switches.**

| Switch or question | Lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| `seek.forecast` | TE vs "off" (scope cH or sep, Prop. 5); gap identified by Prop. 6 | matters through G and y → x only; M is simulation, so u → M → r runs on the copied columns ("he reacts as I would") | **moot**: no learned edge out of V_ℳ, TE = cH = sep | **moot** |
| scope of "off" (cH vs sep; graded co-effect clause) | open | open | moot | moot |
| "May need-driven acts be remembered as her acts?" | ϑ_H, open; it also sets the repertoire she reads him through | same | same | same; the habit is written on the shadow state |
| copying his expressions (information, not a switch) | γ_hab set by her own evidence (Prop. 7) | 0 by K4 | 0 | 0 |
| `own.time` | the host's off-time list per head: off-time loading of each head's floor and of the dormant laws; level 2's forgetting as a latent unit | same | same | same, for both her copy and the shadow |
| `ache.ages` | need cost depends on deficit size; a long deficit shapes which heads her act moves, and through ϑ_H her repertoire | same | same | same |
| `mourn.drains` | reclaim at capacity by predictive value of re-entry is a **default**, least-evidence beside it; separately, off-time draining of dormant stalks to anchors at its own innate rate (ageing and draining separated) | same | same | same |
| `detach`, `letgo.operator` | per-head innate floors ε_h⁰ (now also the forgetting constants of Prop. 3) and row discounts; M's items carry no term for his absence beyond the availability mask | same | same | same |
| `hostile.binds`, `bond.any` | every his-to-her coefficient starts at 0 on every direction; nothing is signed | same | **no lived route** for his signals to move her need at all: only innate reflexes and offline maps (Principle 6's "learned from by living" has no place) | same as (ii) |
| L27, `protest.valued`, L25, `play.his_response` | no objective values his channels; under TE his responses are valued only through her satiable body | same | moot (no route) | moot |
| `attn.feeds` | his attention-bearing channels (gaze) are O-port inputs like the rest, lived from 0 | same | no route | no route |
| K9/Q36 | §5: (a) built, (b) and (c) beside it | same | same | same |

So K4 and `seek.forecast` are independent in definition and dependent in effect: under readings (ii) and (iii) the switch has no effect, and under (i) it acts on a simulated him.

---

## 7. Against existing operations, in the original

| Operation | Relation | What this does that it cannot | What it does that this cannot |
|---|---|---|---|
| Softmax attention | a head's read is mixture-posterior attention over items | one set of weights shared across **roles**, where one input is evidence in one role and a forward port in another; persistent covariances; relations among dormant items; an interventional act | verbatim retrieval over an unbounded context; parallel training at scale |
| Linear attention, DeltaNet, TTT, Longhorn | each law write is a precision-weighted delta rule | posteriors with certainty capped by the world's information (Prop. 4); a copy that reads another agent with the same writes, pooled by her own evidence | nonlinear writes at scale |
| S4, Mamba, LRU | a stalk is a recurrence | switching among laws with a posterior, stable under arbitrary switching in one fixed norm (Prop. 1); two lived input ports | long fixed-cost memory; fast training |
| Fast weights, memory networks, NTM | addressed slots with writes | slots as tested causes with laws and order; slots read in another person | verbatim storage |
| Hopfield networks | none | multistability from mixture non-identifiability and from the dyad's cycle gain, both named failure sets of a contraction condition | attractor completion of arbitrary patterns |
| Switching Kalman filters, IMM, rSLDS (Murphy 1998; Blom and Bar-Shalom 1988; Linderman et al. 2017); topological Kalman filtering on cell complexes (Liu et al. 2026) | the Gaussian layer is a switching Kalman filter | per-mode drifts in a fixed-norm cone, so arbitrary switching is stable; a guarded merge with a non-expansiveness proof; a tied second section with learned relations; learned restriction maps | — |
| Predictive coding (Kilner, Friston and Frith 2007) | the same per-component posterior means | port typing, a depth-two read with earned certainty, a node and an interventional act | a neural implementation story |
| Active inference; *A duet for one* (Friston and Frith 2015); Albarracin et al. 2026 | one generative model for self and other | inside one agent: a tied copy with per-block deviations pooled by her own evidence, a forward-run level 2 whose certainty comes only from him, and an act that is habit at satiation | one principle for perception and action |
| MOSAIC (Wolpert, Doya and Kawato 2003); k-ToM (Devaine et al. 2014); Yoshida, Dolan and Friston 2008; I-POMDPs | one's own modules or model used to read another; nested beliefs as log-odds | the S-port/O-port swap on two-input laws; level 2 as her own habit's backward statistic of a continuous command; R1′ at every depth | discrete games; exact nested planning |
| Ortega et al. 2021; efference copy | actions as interventions | the rule across nested readers, with Prop. 3's consequence | — |
| Mediation (VanderWeele et al. 2014; Miles 2023; Robins and Richardson 2010; Stensrud et al. 2022); dynamic causal effects with external instruments (Stock and Watson 2018; Jordà 2005) | the "off" forms; (IR) | computed inside her own filter, on a node set her model holds, with her own act's noise as the instrument | — |
| Boyen and Koller 1998, 1999; network contraction (Russo et al. 2013) | the template of Prop. 3 | applied to a three-level reader tower with a floored beam, a guarded Gaussian layer and a drawn act | — |
| Influence model (Basu et al. 2001); coupled HMMs (Brand 1997); Gottman et al. 2002 | coupled chains or linear influence between two people | the other's chain and state read through her own laws and maps, with every coupling lived from 0 | fitted on many dyads |

**What I take to be new, for the critics to judge.**
1. **The split-step tower:** CG1's two-port contracting laws and CG5's FW₂ relations as two factors of one tick, giving one fixed norm across items, tuples, heads and both sections (Prop. 1).
2. **Forgetting stated for the filter run:** the Boyen–Koller per-head message makes the per-head gain matrix the right object; level 2's fixed-gain update closes CG6's gap; the structural rule that long-memory heads carry no command modulation (Prop. 3).
3. **The coupled habit-world "off"** with its per-individual null property, beside the separable form, and the demonstration that configuration-conditioning is not enough (Prop. 5; H2b).
4. **The node coefficient identified by her own act's impulse responses** (IR), and the observation that the instrument is strong exactly where the switch matters (Prop. 6).
5. **The copied wire as a per-block hierarchy pooled by her own prequential evidence** (Prop. 7).

---

## 8. Expressivity and inductive bias

**What the state spans.**
- Per tuple: a linear system on stalks whose drift is the product of a port-modulated contraction per stalk and a relational FW₂-plus-skew diffusion; across tuples a Gaussian sum with a per-head posterior over engagements; across levels, her causes, a copy of them read on his channels, and a belief about his belief about hers.
- His display can come to change how each of her causes moves and which comes next (G, row modulation), his read state can pull hers at a stalk (ρ_c), and her command can come to move his read state (copied O-port columns), each only as far as living shows.

**Effective dimensionality.** Her stalks' near-kernel count per tuple (CG5 §8), times about 1 + k_M/k for level 1, plus n_N for level 2. A version without level 1 (CG1) cannot hold his state as a filter; without the cross-edges his read state reaches hers only through his display; without level 2 his responses depend on her face only through a fixed law.

**Inductive bias, and why it fits an internal state.**
1. Another person is read as oneself until his signals, and her own evidence about copying, say otherwise (Δ_b, τ_b).
2. What he displays changes her only as far as she has lived it (G from 0).
3. Same-stalk agreement and lead–lag are the first cross relations available (they need no coordinate choice): a stated bias toward synchrony, compatible with D171; its ablation keeps only recruited general cross-edges.
4. Long memory is placed where her act does not reach (Prop. 3(b)).
5. Certainty about anything is never above what the world carried.
6. What she does is never evidence about anyone's state, at any depth.

**Lost.** Non-normal transients beyond the contraction bound; undamped one-way drive across sections; three-way relations not pairwise positive; depth beyond two; verbatim recall.

---

## 9. What is learned and what is set

| Constant | Kind | Argument |
|---|---|---|
| K (laws), contents, rows, relations, cross-edges, habit maps | learned by living | conjugate or online EM; certified information |
| G, row O-modulation | learned, prior 0 | Prop. 6; K4 place |
| Δ_b, τ_b | learned (τ_b by her own prequential evidence) | Prop. 7; zero by K4 under strict readings |
| κ_N, a_N, η₀, Q_N | learned from his signals, κ_N from 0 | K4 places |
| Π, W₀ (the one lift) | innate (given plant at S2; learned inverse at S4) | Principle 3 at the level of coordinates |
| S⁰ (birth whitening) | innate | fixes the one norm of Prop. 1 before living |
| c_ℓ, d_min | structural paces | the contraction margin of laws and dormant stalks; the Gaussian layer's longest memory |
| ε_h⁰ per head, ε_act | structural, at `detach`/`letgo.operator`'s place | per-head floors set each head's forgetting (Prop. 3(b)); the rule "no command modulation below ε_act" is structural and argued there |
| s̄ (merge guard), K, k_M, beam floor | hyperparameters of inference | trade accuracy for cost; enter (BK) and L_m |
| epoch length for K̄_N | hyperparameter of inference | fixed-gain level 2 (Prop. 3(c)) |
| λ_u, λ_O (input-column priors) | paces, surfaced | how fast her command and his display gain lived effects |
| ϑ_H | the open question's place | not decided |
| "no innate perceived-to-motor coupling" (G and γ_hab from 0) | structural, argued | Principle 3's "mirroring may emerge"; neonatal imitation is disputed (Oostenbroek et al. 2016; Meltzoff et al. 2018). The alternative, an innate reflex coupling among non-p* outputs within the face's physical limits, is the other structural option, not taken |
| the text encoder f | structural, offline | trained without affect or inference labels |
| depth 2 | computation tolerance | CG6 |

No constant names a situation.

---

## 10. Cost (estimates, not measurements)

- **Laws:** n_x = (d_ℓ + 1)(2d_u + 1) = 425 per item (CG1); Kronecker-factored evidence as CG1. (PE) adds a sensitivity recursion of ≈ 7·10³ numbers per engaged item per tick.
- **Gaussian layer:** dimension 2D over the carried stalks (her section and the tied copy); predict shared across components with one successor; covariances along a path data-independent except at guarded merges. With sparse relations, about 10⁸ flops per tick (CG5 §11), plus level 1 at beam k_M ≈ 4.
- **Messages:** per head; the joint sweep within a tick is over the product of beams (as CF6), then projected.
- **Level 2:** n_N ≈ 64, fixed gain: ≈ 10⁴ per tick.
- **Act:** the paired rollout for cH doubles the Gaussian rollout's dimension; sep costs one extra input path.
- **Prop. 7:** one prequential score per block per epoch.

Of order 10⁹ flops per second at 10 Hz, as the parents; k_M, K and the sparsity of 𝕃 are the levers.

---

## 11. Failure modes and weaknesses (plainly)

1. **The weakest point: forgetting is guaranteed only where it is cheap.** Prop. 3 gives minutes for fast heads and hours for slow ones, but (BK) holds in expectation under her own model, and joint forgetting with contents needs mature items. Long moods live in slow heads where the guarantee is boundedness (Prop. 2) plus local stability.
2. **The per-head message loses cross-head correlation between ticks.** Explaining away is exact within a tick and mean-field across ticks; the loss is the mutual information I_t, counted in (BK). Heads that are strongly dependent should be one head.
3. **cH's value depends on the innovation representation** where paths exist (Prop. 5(f)); sep is representation-free but narrower. The choice of scope is recorded, not made.
4. **(IR) needs exclusion and non-collinear lag profiles.** Latent routes through cross-edges re-enter its back-door part.
5. **The split step** fixes an ordering (laws, then relations) inside a tick; a different order is a different model with the same norm bound.
6. **The structural rule on long-memory heads** removes her act's influence from slow heads. A slow state that her own acts should move (a mood she regulates by acting) must live in a fast head or be reached through relations.
7. **Strict K4 (ii) or (iii) empties the dyad of learning** (§6): M is simulation, there is no depth two, and his signals have no lived route to her needs.
8. **Cost** of the paired rollout and the doubled Gaussian layer.
9. **Inherited:** the frozen encoder and the offline query maps decide what can be told apart (CCG3 §8.6); slow state is not made learnable here (CH4's slot).

---

## 12. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term, constant or presentation above names or encodes it.*
- *Illustration:* his display coming to change how one of her states unfolds, because living showed it, identified because his response to her has a different time course than her own.
- *Illustration:* her read of him pulling her own state at the same stalk (mirroring), only if the agreement edge is learned.
- *Illustration:* her expressions coming to include his, as far as copying predicts her own lived data.
- *Illustration:* she comes to act as one who expects to be read, if his responses show that he reads her (κ_N learned large).
- *Illustration:* two runs with the same recent presents holding different readings of them, because their pasts differ.
- *Illustration:* a repertoire displaced once, early, by her own chance draws. This is individuating noise, not a temperament formed by living, and S6's ablation must not be credited to it.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the relation factor R (R = I) | no inference at a distance; dormant causes move only by their own laws; his read state cannot pull hers |
| (M) or the FW₂ parametrisation | some switching sequences diverge (C3b with items; Prop. 1) |
| the guard s̄ | the covariance bound becomes circular; Prop. 2 fails under repeated merges |
| per-head projection → joint message carried | the gain matrix's diagonal becomes ≈ 1 − 10⁻⁴⁰; no forgetting statement for the run |
| the long-memory rule (act moves slow heads) | (Eff) fails in slow heads as her efficacy grows |
| (PE) → complete-data write | laws over-certain where their latent is poorly seen (CCG1 Y1 table) |
| co-emission at level 0 | shared contexts carried twice; "off" pulls them toward habit (CCG3 CG5-S1) |
| level 1 | his state not filtered; no copy route for imitation |
| level 2 | his responses depend on her face only through a fixed law |
| (IR) | G back-door only; the on–off gap inherits confounding (H4: G 0.99 against 0.80) |
| cH → marginal rIDE | "off" differs from "on" with no path through him (H2) |
| Prop. 7's pooling → one gate | his data rewrite her dynamics wholesale or not at all |

---

## 14. Checks (/tmp/claude-0/ch1/; equations only)

| Check | What | Result |
|---|---|---|
| H1 | split step R·K with ‖K‖ ≤ e^{−hc}, R = exp(−h(L + Γ)), L random sheaf-type PSD (two-block edge terms), Γ skew; new random K and R each tick, 40 ticks | worst ‖x_T‖/(‖x_0‖e^{−chT}) = 4·10⁻¹⁵ ≤ 1 |
| H2 | two-configuration mixture with no individual path through the node: TE, marginal rIDE, configuration-conditional rIDE, coupled habit world, at u = −1, 0, 1 | TE 4.00, 2.99, 4.00; marginal 9.99, 11.96, 15.99; conditional 4.01, 3.00, 4.00; coupled 4.00, 3.00, 4.01 |
| H2b | continuous common cause born in the rollout; no u → node path; bilinear node → body | differences from u = 0: TE −7.0, +13.0; conditional −5.0, +11.0; coupled −7.1, +12.9 |
| H3 | (PE) increment E[ψ²]/S from the steady-state filter's sensitivity, 2·10⁵ ticks, against Whittle's Fisher information, z′ = kz + w, y = z + n | k = 0.5: r = 1 0.367/0.402; r = 10 0.0189/0.0218; r = 100 0.00025/0.00029; k = 0.7, r = 100: 0.0107/0.0118 |
| H4 | (IR) on a linear toy with an unseen AR(1) confounder of his display and her body, 4·10⁵ ticks | true (A, G) = (0.6, 0.8); back-door (0.738, 0.992); (IR) (0.601, 0.796) |

**Sources.**
- **Read in the parents and critiques, cited as they report them:** Hansen and Ghrist 2019; Boman et al. 2005; Zheng, Fantuzzi and Papachristodoulou 2019; Boyen and Koller 1998, 1999; Russo, di Bernardo and Sontag 2013; Šiljak 1978; Dashkovskiy, Rüffer and Wirth 2007; Le Gland and Oudjane 2004; Birkhoff 1957; van Handel 2009; Borkar 2008; Cappé and Moulines 2009; Louis 1982; Orchard and Woodbury 1972; Ljung and Söderström 1983; Hughes and Sudderth 2013, 2015; Grünwald 2012; Bissiri, Holmes and Walker 2016; VanderWeele, Vansteelandt and Robins 2014; Miles, arXiv 2203.00245; Robins and Richardson 2010; Stensrud, Young, Didelez, Robins and Hernán 2022; Ortega et al., arXiv 2110.10819; Friston and Frith 2015; Albarracin et al., arXiv 2602.20936; Devaine, Hollard and Daunizeau 2014; Yoshida, Dolan and Friston 2008; Wolpert, Doya and Kawato 2003; Kilner, Friston and Frith 2007; Basu et al. 2001; Brand 1997; Gottman et al. 2002; Liu et al., arXiv 2605.15955; Salmond 1990; Runnalls 2007; Murphy 1998; Blom and Bar-Shalom 1988; Linderman et al. 2017; Nehaniv and Dautenhahn 2002; Miller, Shenhav and Ludvig 2019; Radford, Józefowicz and Sutskever 2017; Oostenbroek et al. 2016; Meltzoff et al. 2018.
- **From prior reading, not re-checked this round:** Stock and Watson, "Identification and estimation of dynamic causal effects in macroeconomics using external instruments", Economic Journal 128 (2018); Jordà, "Estimation and inference of impulse responses by local projections", AER 95 (2005).

---

## Hand-back

- **The operation.** One box type (causes with two-port contracting laws, sheaf relations, chains and a habit) run three times on one copied wire: her; a tied section reading him through her own maps; her own backward statistic run forward as his read of her. Each tick is a split step (laws, then relations) in one fixed norm, one joint sweep projected to per-head messages, certified writes, and an act scored by her body's need cost, with "off" holding his part of the tower at the habit world.
- **New.** The split step joining CG1's laws to CG5's relations under one Lyapunov norm. Forgetting stated for the filter actually run, per head, with level 2's update in the gain matrix and long memory confined to heads her act does not move. The coupled habit-world "off", which passes the sharp null (and the finding that conditioning on configurations does not). The node coefficient identified by her own act's impulse responses. The copied wire pooled per block by her own prequential evidence.
- **Objections.** (CW) is replaced by the prediction-error write awake and (Cert) when stored (below Fisher, H3). Theorem R's forgetting is restated per head, with Boyen–Koller error by discarded mass (cited and narrowed). The Miles flaw: cH and sep, both null-respecting, are recorded beside the switch. K4: every place and switch is tabled under three readings. CG5: co-emission is restored, joint forgetting is withdrawn to boundedness plus loop-gain forgetting, and the Hansen–Ghrist and Friston–Frith priors are cited. CG6: level 2's update is in 𝐆, R1′ is cited to Ortega et al., the fork is one option beside the encoder, and the wire is split by block.
- **Weakest point.** Forgetting is guaranteed only where it is cheap. Fast heads forget in minutes, but the (BK) error bound holds only in expectation under her own model. Slow heads, where long moods live, get boundedness plus local stability. cH's value where paths exist depends on how her model's noise is represented.
