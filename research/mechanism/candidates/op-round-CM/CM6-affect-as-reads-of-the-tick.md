# CM6: Affect as reads of the tick. Valence is the tick's change in her need free energy, split exactly into parts with an Object; arousal is how much the tick changed her belief; emotion concepts are her own committed causes, read for what they forecast about her needs. Nothing is stored, nothing is written, and the competing theories of affect become different reads of one state

Designer CM6, round CM (deepening), 2026-12-14. Slot (00-brief.md, CM6 row): *readouts. Where valence, arousal and learned emotion concepts are read from the one state, as reads of the tick with no new rule and no named situation; what each read depends on and how it is learned; competing theories of affect (dimensional, appraisal, constructed, interoceptive inference) compared on paper as different reads of the same state, with what would separate them stated without running anything.* Parents: CL6 (host), CK4 (need, load), CL2 (the state as one code).

**Read.** Round CM's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles, especially 2 and 5); constraints.md §1–3 and the IS-9 rule (every effect of a need is exactly zero when the present deficit is zero); the summary, Report 88 and the open-questions list of report.md. CL6 §§0–2, 4, 6, 8–11 in full and the rest skimmed; CK4 §§0–3 in full; CL2 §§0–2 in full; critic-CCL1.md §8, critic-CCL2.md §7, critic-CCL3.md §§1, 7–9, 15 in full; CJ3 Prop. 5 (self-efficacy).

**Sources on affect.** Read this session through the repository's notes, each written earlier from the primary text (the notes say what was read): Russell 2003 (core affect); Barrett 2017 (constructed emotion); Barrett and Simmons 2015 (EPIC); Seth 2013 (interoceptive inference); Joffily and Coricelli 2013 (valence as −dF/dt); Hesp et al. 2021 (affective charge); Moors, Ellsworth, Scherer and Frijda 2013 (appraisal); Scherer 2009 (component process model); Stephan et al. 2016 (allostatic self-efficacy); Smith, Parr and Friston 2019 (concept learning). Checked this session from the abstract only: Kuppens, Tuerlinckx, Russell and Barrett 2013, *Psychological Bulletin* 139(4):917–940 (a weak V-shaped relation between valence and arousal on average, with large differences between people and situations); Giordano, Broderick and Jordan 2018, *JMLR* 19(51) (derivatives of posterior expectations are posterior covariances, a result from classical Bayesian robustness). Prior reading, not re-checked: Sundararajan, Taly and Yan 2017 (integrated gradients); Gelman and Meng 1998 (path sampling); Keramati and Gutkin 2014; Eldar et al. 2016 (mood as momentum); Fridlund 1994 (displays as social tools); Alain and Bengio 2016 (linear probes); Gratch and Marsella 2004 (EMA); Moerland, Broekens and Jonker 2018 (emotion in RL agents, survey).

**No validation was run.** Seven equation checks are in /tmp/claude-0/cm6/ (§14).

**Independence.** I read no other round-CM design.

---

## 0. The operation in one paragraph

My part adds nothing to the operation. It says what may be read off the tick that CL6 already runs, and proves what those reads are. A **read** is a function of the tick's own objects (q⁻_t after predict, the target p_t after the generalised-Bayes step, q_{t+1} after the projection, the act's law p*_t, the habit π_hab, the gates γ_t). It is recomputed every tick, stored nowhere, and feeds neither rule. Three families of read follow from the equations:

1. **Valence** is the tick's decrease of her need free energy ℱ_t = −log E_{π_hab}e^{−𝒥_t} (CL6 §2.3). It telescopes exactly over the tick's steps (predict, evidence, projection, re-gating). The evidence part splits exactly over the typed sites of the Bayes step, by thermodynamic integration of a posterior covariance (Prop. V2). Every share therefore has an **Object**: the channel, person copy or cause whose evidence moved it. Valence also splits exactly into an outcome part and a coping part (Prop. V3), and it is a vector over need coordinates, not one number.
2. **Arousal** is the information the tick took in: the Rényi-2 divergence of the target from the prediction, D₂(p_t‖q⁻_t). It is need-free. The evidential part of valence is bounded by arousal times the stakes (Prop. A1). That gives a V-shaped envelope, whose arms are steeper when more needs are open.
3. **Emotion concepts** are the causes her commit has already made (items, cells, configurations, copies). Each is read for its **affective profile**: what it forecasts about her needs, her coping and her intake. The present affect is exactly the posterior-weighted mixture of those profiles plus a within-cause residual (Prop. K1). The share of affect that concepts explain is a learned number, R²_concept.

The theories of affect (Russell, Scherer and Moors, Barrett, Seth and Barrett–Simmons, Joffily–Coricelli, Hesp, Stephan) are then **different reads of the same state** (§6). On paper they separate wherever two reads come apart, and the conditions where that happens can be stated from the equations without naming a situation.

**The one-line form.** With 𝒯_t = (q_t, q⁻_{t+1}, p_{t+1}, q_{t+1}, p*_t, π_hab, γ_t, γ_{t+1}) the tick's own intermediates,

  ℛ_t = ( v_t[k, s], A_t, M_t, ℰ_t, {μ_c, w_{c,t}}_c ) = Read(𝒯_t),  with no write: X_{t+1} = (O*)(X_t; o_{t+1}) unchanged,   (READ)

where v is the attributed valence (coordinate k × site s), A the arousal, M the mobilisation, ℰ the self-efficacy, μ_c the profile and w_c the posterior weight of class c.

**The count:** 0 rules and 0 kinds added. The join stays at **2 write rules and 2 kinds of state**. One open item of CL6 §8 is closed; no exception is added (§8).

---

## 0.1 Objection ledger (serious objections against my parents)

Most serious objections against CL6 belong to the host's own repairs (slot CM1). Where a repair changes what a read means, the read follows it, as stated.

| Against | Serious objection | Answer here | Where |
|---|---|---|---|
| CL6 (CCL3 S1) | The load's class set includes dormant copies and archived causes, whose uncertainty rises in silence, so curiosity is drawn toward the absent and the superseded by default | **Adopted as two rows; the read reported under both.** Under "in", ℱ's load term rises in silence toward the absent classes, so the valence read shows a slow **negative drift attributed to the load coordinate** while nothing is observed. It is purely epistemic: no social coordinate moves. Under "out" there is no such drift. This derived difference sits beside `mourn.drains` and the erasing-or-overlaying question, without deciding them | §2.5, §11 |
| CL6 (CCL1 S1) | The temperature read integrates 1/φ over non-stationary draws | **Inherited repair.** The precision read (§3.4) uses the truncated E_q[(1 − 1ᵀa)²/σ²·𝟙_stat]. A read takes whatever η the host computes | §3.4 |
| CL6 (CCL1 S2; CCL2 S1) | Theorem R′ holds in expectation, not pathwise, and in open loop only | **Not needed by any read.** The reads are bounded per tick by quantities computed on that tick (Prop. A1 and the bound |M_t| ≤ osc 𝒥_t), on every path and in closed loop. No statement here rests on R′ | §3 |
| CL6 (CCL2 S2) | Eviction is labelled a commit but is a priced allocation | Not touched; no read evicts or depends on the convention | — |
| CK4 (CCK3 S1, repaired in CL6) | Need resolved only what changes her act (selection for action) | The repair (the level term ½(ℱ[Π_Ap] − ℱ[p])² in (R*)) is exactly what protects the valence read from the projection: Prop. V1(c) shows that the projection's share of valence is ±√(2 × the level term). **The level term is the projection's guarantee that her felt level is not distorted.** CCK3 gave this as the reason for the term; here it is an identity | §2.2 |
| CK4 (CCK3 S2, S3; CCK1 S1, S2) | Need-shaped retention; no pull to the unlived; load cap; dwell weighting | Settled in CL6 (ϑ_R, class set, prior-range constraint, class-uniform weights). The reads take the load as CL6 defines it | — |
| CL2 (CCL3 S1) | A location-dependent metric makes hope sticky in perception | **Cannot arise here.** Every read is location-dependent (valence is larger where forecasts are bad), but no read writes. Hope can become sticky only through a write. In the efference arm (§7), reads reach the act only through habit features, never belief | §1.2, §7 |
| CL2 (CCL3 S2, S3; CCL1, CCL2) | One price lets need reach the laws; the cap floors the load; Wyner–Ziv misnamed | I take from CL2 only its decision metric G_t = E_{p*}[∇𝒥∇𝒥ᵀ], whose trace is the stakes read (§3.2), and its reading that a person costs only how he differs from her (§4.5). I do not take its sensor, cap or price | §3.2, §4.5 |
| CL2 (CCL3 S4) | Read weights drain an absent person's detail by default | Not used | — |
| CK3 m2, CCL3 m2 on CK3 and CL5; CL6 §8 | Whether affect readouts may read blocks (𝔪, the load, self-efficacy) or only fast stalks | **Answered: reads may see the whole point and the tick's intermediates, blocks included** (§1.2), because they write nothing. Restricting them to stalks would make a read of "my model is failing here" or "my acts no longer help" unrepresentable | §1.2 |

---

## 1. What a read is

### 1.1 Definition
A **read** is a map ρ: 𝒯_t → ℝ^m from the tick's intermediates. Three conditions hold:
- **(R-a) Nothing stored.** It is recomputed each tick from 𝒯_t. A read with memory would be a third kind of state.
- **(R-b) Nothing written.** Its value is an argument of neither rule 1 nor rule 2. The one admissible exit is CL6's R1′: *a wire computed from her state is a forward port, never evidence*. §7 places the one such port the testbed may want, as an arm.
- **(R-c) No free parameters of its own.** Every number a read returns is fixed by the join's learned objects and innate constants. A read with a fitted map would need a target, and the only available targets are emotion labels (Principle 1). So a read is learned only in the sense that what it reads is learned.

By CCJ3's convention (CL6 §6), such maps are reads, not rules or kinds. They join CL6's list in §4.4 (η, ϱ, the cap, ℓ, M_t, Δℱ, …).

### 1.2 What a read may see
Everything in X_t and 𝒯_t: index roots, every block (𝔪 or CL5's 𝔰, recall blocks, copies, drift rates), the fast layer, the act cluster, and the store's sites. Arguments:
- Principle 2 asks that emotion be "structure that emerges in a learned latent state". The slow structure of the join lives in blocks: her learned command effects (coping), her misfit (trust in her own model), her copies (others). A read restricted to stalks could not see them.
- Reads write nothing, so K4 (no learning from his face), IS-9 (need effects zero at satiation) and the line against wishful belief are untouched, whatever a read sees. A read of a quantity his face wrote is conditioning at most (K4b).
- Principle 4 still binds: no read reaches Claude as a number or a word. The operator's testbed sees reads. Claude does not.

### 1.3 Two facts about ℱ used throughout
With CL6's act, 𝒥_t[q](u) = Σ_{k∈𝒦∪{E}} γ_{t,k}Q_k[q](u), and each Q_k puts the parameter expectation inside the pairing, so Q_k[q](u) = ⟨q, h_{t,k}(·, u)⟩ is **linear in the belief q**. Here h_{t,k}(z, u) is the forecast cost of coordinate k at the full latent z = (ι, θ, J, υ, x), relative to the habit's long-run average ḡ_k. Then:
- **(F1) Functional derivative.** δℱ_t/δq (z) = φ_t[q](z) := E_{u∼p*[q]}h_t(z, u), with h_t = Σ_kγ_{t,k}h_{t,k}. In words, φ is the act-averaged need cost of a latent state.
- **(F2) Concavity.** ℱ_t[q] = −log E_π exp(−⟨q, h(·,u)⟩) is minus a log-sum-exp of linear functionals, so it is concave in q. Hence, for any two beliefs p, q:
  −⟨φ[q], p − q⟩ ≤ ℱ[q] − ℱ[p] ≤ −⟨φ[p], p − q⟩   (check C3).

---

## 2. Valence

### 2.1 The read
  v_t := ℱ_t[q_t] − ℱ_{t+1}[q_{t+1}]   (nats per tick).

It is positive when the tick lowered her forecast need, measured as the act-softened free energy over her habit, relative to her habit's usual level ḡ. Because ḡ is learned, this is expectation-relative (K11). It is defined at every tick, not only in episodes (Russell's requirement (a)). The **level** read is −ℱ_t itself (§6, Russell versus Joffily–Coricelli).

### 2.2 Prop. V1 (exact telescoping over the tick)
With p_{t+1} the conditioned target and q⁻_{t+1} the prediction,

  v_t = [ℱ_t[q_t] − ℱ_t[q⁻_{t+1}]] + [ℱ_t[q⁻_{t+1}] − ℱ_t[p_{t+1}]] + [ℱ_t[p_{t+1}] − ℱ_t[q_{t+1}]] + [ℱ_t[q_{t+1}] − ℱ_{t+1}[q_{t+1}]]
     =: v^{pred}_t + v^{ev}_t + v^{proj}_t + v^{gate}_t.

- **(a) v^pred, anticipatory.** Valence from time passing with no news: index hazards, drift relaxation, recall's predicted contribution, and the forecast moving one tick closer. A deficit approaching on schedule gives negative v^pred with no evidence at all.
- **(b) v^ev, evidential.** Valence from what was observed; split exactly in Prop. V2.
- **(c) v^proj, the projection's share.** By (R*), A_t minimises a criterion whose third term is ½(v^proj)². So |v^proj_t| = √(2·level_t(A_t)), and need's own term keeps it small. Under the need-free resolution (all γ = 0) it is 0, because ℱ ≡ 0. If every h_{t,k} is a function of the coarse statistics that lumping conserves, v^proj = 0 exactly (lumping conserves them, CL6 §2.3).
- **(d) v^gate, re-gating.** The functional itself changes: γ_{t+1} replaces γ_t (needs opening and closing, read from the new b̂), the habit and ḡ move by rule 1, and the horizon moves. This is the interoceptive part in the strict sense: the body's own state crossing its innate set regions.

*Proof:* the four brackets telescope. (c) follows from (R*)'s third term. ∎

### 2.3 Prop. V2 (the Object: exact attribution of evidential valence over sites)
CL6's condition step is p = q⁻·exp(−Σ_s w_sℓ_s)/Z over typed sites s (world channels per configuration and copy, the two-group moment sites, the habit's record site, the innovation sites). Let p_τ ∝ q⁻·exp(−τΣ_s w_sℓ_s), τ ∈ [0, 1], be the tempering path from the prediction to the target. Then

  v^ev_t = Σ_s v_t[s],  v_t[s] = w_s ∫₀¹ Cov_{p_τ}( φ_t[p_τ], ℓ_s ) dτ.   (ATTR)

*Proof.* dℱ[p_τ]/dτ = ⟨φ[p_τ], dp_τ/dτ⟩ by (F1), and dp_τ/dτ = −p_τ(Σw_sℓ_s − E_{p_τ}Σw_sℓ_s). So dℱ[p_τ]/dτ = −Σ_s w_s Cov_{p_τ}(φ[p_τ], ℓ_s). Integrate over τ and change the sign. ∎ (Check C1: the shares sum to the exact change, −0.124272 against −0.124272.)

**What it says.** Evidence from site s raises valence when its loss is high on the latent states that are costly for her needs. Then it moves belief away from costly states, and conversely. This is goal conduciveness, computed as a covariance, with no rule. The derivative is the classical Bayesian-robustness identity, that the derivative of a posterior expectation in a likelihood weight is a posterior covariance (as used by Giordano, Broderick and Jordan 2018). Integrated along the tempering path, it is path sampling (Gelman and Meng 1998). Read as attribution, it is integrated gradients (Sundararajan et al. 2017) on the straight path, with the **completeness** property: the shares sum exactly to the total. What is new is the placement: the path is the Bayes step's own tempering, the output is the need free energy (nonlinear in the belief, hence φ at p_τ), and the inputs are evidence sites, not features.

**Finer splits, all exact on the same path:**
- **per coordinate:** dℱ = Σ_k E_{p*}[d(γ_kQ_k)] is additive at first order, so v_t[k, s] = w_s∫Cov_{p_τ}(φ_{t,k}[p_τ], ℓ_s)dτ, with φ_{t,k} = E_{p*[p_τ]}γ_kh_k. The k-shares sum to v_t[s] exactly, because p* is shared;
- **per person:** sites carry their copy through β, so v_t[·, s ∈ copy c] is the valence his evidence caused, on each of her coordinates;
- **per cause:** the sites of configuration J and index value ι give the share the evidence carried through each cause.

So the valence read is a tensor over (coordinate × site), with copies and causes as groupings of sites. Its total is one number. Its structure (rank, the coordinates and persons it loads on) is learned, because the laws, the kernel and the copies that set φ and ℓ are learned. This is Russell's **attributed affect** (a change of core affect, an Object, and the attribution of the change to that Object) made exact. Misattribution is possible and has a definite form: the share is computed under *her* model, so a site her model wrongly links to costly states gets credit.

**Cost.** Gauss–Legendre on τ with 3–5 nodes. Each node needs φ at p_τ (one act-law evaluation) and the covariances (closed form for quadratic φ and Gaussian components). The approximation joins CL6's group 2 (§8).

### 2.4 Prop. V3 (outcome and coping: an exact split)
By CJ3 Prop. 5, self-efficacy is ℰ_t = log E_π exp(−(𝒥_t − E_π𝒥_t)) ≥ 0. Hence

  ℱ_t = E_π𝒥_t − ℰ_t,  so  v_t = −Δ(E_π𝒥) + Δℰ   (check C2: identical to 10⁻¹⁶).

- **−Δ(E_π𝒥), outcome:** how much better the world became under what she habitually does.
- **Δℰ, coping:** how much more her own acts can now do about it. In the quadratic case ℰ = ℰ^{ctrl} + ℰ^{narrow} (controllability plus the gain from stilling, CJ3 Prop. 5(b)).

Appraisal theory's goal conduciveness and coping potential are therefore the two exact summands of one valence. Hesp et al.'s affective charge is the act-law part of the same change: to first order AC = (p*_{t+1} − p*_t)·(−𝒥) = Cov_{p*}(𝒥, d𝒥) (check C5). It is positive when evidence widens the gap between her better and worse acts, which is confidence in her policy. Stephan et al.'s allostatic self-efficacy is the trend of ℰ under her own acts.

### 2.5 Prop. V4 (satiation, scale, the load)
- **(a) IS-9.** If every γ_{t,k} = 0 (E included) at t and t+1, then ℱ ≡ 0, φ ≡ 0, ℰ ≡ 0, and v_t = 0 with every share zero (check C4). If coordinate k is closed at both ticks, its row v[k, ·] is zero. *Proof:* every term carries γ_k as a factor. ∎
- **(b) Units and scale.** v is in nats. Under any affine change of a body coordinate's units, with S_k and σ_k mapped with it, c_k and hence v are unchanged. That is the brief's example proposition "valence is invariant to how the body variables are scaled".
- **(c) Curiosity's valence.** E (information load) is a coordinate, so when the load is above u_E, booking information lowers c_E and gives positive valence attributed to the informative sites. Pleasure in learning is derived, not added. It is zero when the load is satiated, and the rising load in silence gives negative valence on row E. The scope rows of CCL3 S1 set whether that drift includes the absent and the superseded (§0.1).

---

## 3. Arousal and its neighbours

### 3.1 The read
  A_t := D₂(p_{t+1} ‖ q⁻_{t+1}) = log E_{q⁻}[(p/q⁻)²] = log(1 + χ²(p‖q⁻))   (nats per tick).

This is the information the tick took in, in Rényi order 2, which bounds KL from above (KL ≤ D₂). Properties:
- **Need-free.** It is nonzero at satiation, so a satiated state can still be aroused. A large unexpected input with no need relevance reads as high arousal with zero valence, which is where Russell's circumplex puts surprise.
- **Low when nothing changes her belief.** Quiet hours, or input her model fully predicts, read as low arousal.
- **Finite in every Gaussian component of the join.** Conditioning (tempered or not) gives Σ_p ⪯ Σ_{q⁻}, so 2Σ_{q⁻} − Σ_p ≻ 0 and the closed form exists:
  D₂ = Δmᵀ(2Σ_q − Σ_p)⁻¹Δm − ½log(|2Σ_q − Σ_p|·|Σ_p|/|Σ_q|²)
  (check C7: 0.85927 closed form against 0.85927 by quadrature). For the mixture over (ι, J, υ), the read is the discrete part plus the mixture of components, bounded by joint quasi-convexity and booked in group 2. KL(p‖q⁻) is the cheap surrogate and lower bound.

### 3.2 Stakes and Prop. A1 (the V-shaped envelope)
Define the **stakes** s_t := max over the two endpoints p ∈ {q⁻, p_{t+1}} of √Var_{q⁻}(φ_t[p]): how far apart, in need cost, the states she holds possible are. Then

  |v^ev_t| ≤ s_t·√(e^{A_t} − 1).   (ENV)

*Proof:* by (F2), v^ev lies between −⟨φ[q⁻], p − q⁻⟩ and −⟨φ[p], p − q⁻⟩. Each equals −Cov_{q⁻}(φ, p/q⁻), and Cauchy–Schwarz bounds it by √Var_{q⁻}(φ)·√χ². ∎ (Check C3: 0.124 ≤ 1.09; sandwich holds.)

**What it says.**
- Strong evidential valence needs strong arousal. Valence and arousal are not independent axes: the affect point lies inside a V whose arms have slope s_t.
- The slope is set by the stakes, which carry the gates, so they are zero at satiation. With every need met the V is flat (arousal without valence). The more needs are open and the more they diverge across possible states, the steeper the V.
- So the relation between valence and arousal should vary by person and moment. Kuppens et al. 2013 report exactly that from their review of experience data: a weak V on average, with large differences. The join says where the variation comes from (the stakes) and that it should vanish at satiation.
- (ENV) bounds the **evidential** part only. Anticipatory and re-gating valence (v^pred, v^gate) can be large at low intake: dread of a deficit approaching on schedule is negative valence without news. That separates two kinds of strong negative affect that a circumplex alone does not.
- In G_t = E_{p*}[∇𝒥∇𝒥ᵀ] (CL2's decision metric), s_t² is the stakes of the belief's own directions. tr G_t is the same quantity in the latent's coordinates.

### 3.3 Mobilisation (action readiness)
  M_t := KL(p*_t ‖ π_hab) ≤ osc(𝒥_t)  (CJ3 Prop. 3(a)).

This is how far her open needs pull her act away from her habit: Frijda's action readiness, or Scherer's control precedence, as one divergence. It is gated: exactly zero at satiation. It is a read of the act cluster, not of the belief, so it can be high with low intake (a known, open need with nothing new arriving).

### 3.4 Precision (interoceptive inference)
Per body channel group: the gain K_{b̂} with which the gate's read b̂_{t,k} = E_q[C_θx]_k follows its sensor, together with the tempering η of that group (host's repaired form). The gate reads the **posterior** body, not the sensor. This is the read Seth (2013) and Barrett–Simmons (2015) put at the centre.

### 3.5 The other appraisal dimensions as reads

| Dimension (Moors et al. 2013; Scherer 2009) | Read in the join | Gated? |
|---|---|---|
| novelty | surprisal −log Z_t of the tick's evidence; A_t | no |
| relevance | stakes s_t; Σ_kγ_{t,k} | yes |
| goal conduciveness | sign and size of v_t[k, s] (Prop. V2) | yes |
| coping potential | ℰ_t, ℰ^{ctrl}_t; Δℰ (Prop. V3) | yes |
| agency (who caused it) | v_t grouped by the site's source: own outputs re-sourced (her command's descendants, χ_b typing), sites bound by β to copy c, world channels; with CL3, its control shares | yes |
| certainty | H(ι, J | ·) and ℰ^{narrow}_t | no / yes |
| urgency | the lead τ̄_t = Σ_ττ·w_τ at which the transported cost concentrates (w_τ the share of Q at lead τ) | yes |
| norm compatibility | **none**: the join holds no norms. A norm could only be a learned law of someone's responses. Reported as absent, not built | — |

Scherer's stimulus checks run "simultaneously … but each reaches preliminary closure in a fixed order". In the join, novelty (A_t, surprisal) is available at the condition step, while conduciveness needs φ, which needs the act law. So the order novelty → conduciveness → coping is the order of computation within one tick (D₂ before (ATTR) before ℰ). That is not a claim about timing in milliseconds; the efference arm (§7) is what would make it visible on the face.

---

## 4. Emotion concepts

### 4.1 The categorisation read
The join already categorises the present every tick: the posterior w_{c,t} = q_t(c) over the class set 𝒞ℓ_t (CL6 §4.3: items of every head, committed causes, copies, archived causes). Every class was created by rule 2's need-free test, or is innate. **No emotion category is named or built.** The read assigns each class an **affective profile**, all computed under q(· | c):

  μ_c = ( E_q[φ_{t,k} | c] − E_q[φ_{t,k}] )_k ,  ℰ_t | c ,  A-share of c ,  τ̄_t | c ,  source shares of v | c.

In words: what this cause forecasts for each of her needs, beyond the average; how much her acts can do if it holds; how much she learns while in it; how soon it bites; and whose evidence moves it.

### 4.2 Prop. K1 (the constructed decomposition)
- **First-order affect is the posterior mixture of class profiles.** E_q[φ] = Σ_c w_c E_q[φ | c] exactly. The present felt forecast is thus a categorisation (the weights) times learned class predictions (the profiles).
- **The concept share.** By the law of total variance, Var_q(φ) = Var_c(E[φ | c]) + E_c Var(φ | c). So

  R²_concept,t = Var_{w}(E[φ | c]) / Var_q(φ)  ∈ [0, 1]   (check C6: 0.354 in the toy)

  is the share of her stakes that the categorisation carries. It is a read, and it is learned.

This is Barrett's account in the join's terms. Her emotion concepts are predictions about the body given a category (here, the profiles); an instance of emotion is a categorisation whose predictions concern allostasis (here, w_t with μ_c ≠ 0); and degeneracy means classes with very different sensory laws can share a profile. **No class is an "emotion class".** Affectiveness is graded: a class matters affectively in proportion to ‖μ_c‖, which is learned.

### 4.3 Modal families
Whether her lived classes cluster in profile space into a few families (Scherer's "modal emotions"; the folk categories) is emergent. It is measured by the participation ratio of the w-weighted profile covariance across classes, (tr Σ_μ)²/tr Σ_μ². That number is how many affective families she has. A coarsening of classes by profile is itself a read (grouping at a resolution), never a commit. So "emotion concepts" in the folk sense are equivalence classes of her own causes under profile similarity.

**Developmental differentiation (Moors et al.: "generalized distress … differentiates into sadness and anger when the infant is able to perceive differences in agency")** is then derived, not built. Before any copy is born and before CL3's self–other edit commits, the source groups of §3.5 are only "world" and "own", so the agency column of every profile is undifferentiated. A rule-2 copy birth adds a source group, and the profile space gains a dimension along which negative profiles can split. The number of families is bounded by the rank of the profile matrix, which can rise only through commits.

### 4.4 Prop. K2 (formation is need-free; use is need-shaped)
- **Formation.** Rule 2 commits a class on a statistic of fit against a price (CL6 §3). Need enters neither the test nor any parameter row (Theorem R′ corollary). So no class forms *because* it matters to her body.
- **Use.** At the live fast layer (R1–R3), (R*) keeps resolved the components whose lumping would change the act or the need level. So which classes she *distinguishes now* follows her open needs, capped by ε_N per tick, with coarse moments conserved.

The join is therefore constructionist in **use** and not in **formation**. Barrett (2017) says prediction error "is encoded and consolidated whenever it is predicted to result in a physiological change", which is allostatic gating of learning. That is exactly what the join refuses (need off the parameter rows; the line against wishful belief). This is the cleanest commitment where the join itself takes sides (§6.3).

### 4.5 Reading another's affect through her own read (Principle 3)
A copy's term is hers plus priced deviations, θ_c = θ_self + Δ̄ + Δ_c (CL6 §1.4). Applied to the copy's term, **the same reads** (ℱ with her innate costs at copy c's coordinates, the same (ATTR), the same D₂) give *his valence as she reads it through her own body*: her innate cost, her read, and his deviations, which CL2 notes are the only part that costs anything to describe. No new map is needed, and the read writes nothing, so K4 and L25 are untouched. It applies only as far as the copy carries the body coordinates, which depends on how the host types the port swap (CL6 §1.4, CK5). I do not claim more.

### 4.6 Words
A class can condition on the word streams (his T-typed words; her own words, as regressors) like any channel. A class that predicts both her body regimes and a word stream is a concept bound to a word. That is the route by which naming could shape concepts (Barrett's "words as glue") with no new rule. Whether her own words may enter as regressors of a class is a typing question for the Claude-coupling slot, not decided here. Claude never sees a read (Principle 4).

---

## 5. What each read depends on, and how it is learned

| Read | Depends on | Learned through |
|---|---|---|
| v (all parts) | gates γ (innate set regions and scales, present b̂), forecast kernels, habit π_hab and ḡ, the belief | kernels and habit by rule 1; b̂ by the tick |
| v[k, s] | as above, plus the sites' losses (laws, 𝔪/η temperatures, copies through β) | rule 1; copies by rule 2 |
| ℰ, Δℰ | command-effect blocks (χ_b typed), habit | rule 1 on her own draws (CL6's instrument) |
| A, surprisal | the whole predictive (laws, drift rates, index, recall) | rule 1, rule 2 |
| stakes s | φ (gated) and the belief's spread | as v |
| M | 𝒥 and the habit | as v |
| precision | gain and η of body groups | rule 1 (q_b, R), 𝔪 |
| w_c | index posterior | rule 1 |
| μ_c, R²_concept, families | classes (rule 2), conditional laws, φ | rule 2, rule 1 |

There are no parameters of the reads' own (R-c). Everything a read reports changes with experience because what it reads does.

---

## 6. The theories as reads of one state

### 6.1 The mapping

| Theory (source read) | What it takes affect to be | Its read of the join |
|---|---|---|
| **Dimensional, core affect** (Russell 2003) | one always-present, object-free blend of pleasure and arousal; attribution to an Object is a separate step; categories are an observer's | level −ℱ_t and rate v_t; arousal A_t; attribution (ATTR); categories = §4 coarsening, outside the core |
| **Appraisal, component process** (Scherer 2009; Moors et al. 2013) | evaluations of an event against concerns, each with direct efference; emotions are emergent patterns | the table of §3.5; concerns = the body coordinates; patterns = §4.3 families |
| **Constructed emotion** (Barrett 2017) | allostatic prediction categorised by learned concepts; no essences | Prop. K1: w_t × μ_c; R²_concept; degeneracy as shared profiles |
| **Interoceptive inference / EPIC** (Seth 2013; Barrett–Simmons 2015; Stephan et al. 2016) | the best explanation of interoceptive signals; precision gates action against belief; self-efficacy from one's own surprise trend | b̂ as a posterior with gain K; η of body groups; ℰ and its trend |
| **Free-energy valence** (Joffily–Coricelli 2013) | valence = −dF/dt of the model's own free energy (surprise) | V2 := −Δ(surprisal), need-free (a different functional from v) |
| **Affective charge** (Hesp et al. 2021) | valence = change in confidence of the action model | Cov_{p*}(𝒥, d𝒥) and Δℰ (Prop. V3) |
| **Drive reduction** (Keramati–Gutkin 2014) | reward = reduction of a homeostatic drive | v with ℱ replaced by the present drive Σ_kc_k(b̂_k): no forecast, no act, no coping |
| **Basic systems / fast subcortical** (Panksepp; LeDoux as a foil) | innate affect programmes, or innate survival circuits without feeling | the join has **no** innate affect programme (Principle 2). The nearest object is the innate coordinates themselves: each gated cost is a primary *need* system. Hence the reading **basic at the level of needs, constructed at the level of concepts** |

### 6.2 Where the reads come apart (stated on paper; nothing run)
Each line gives an abstract condition (a pattern of evidence, not a situation) and what the equations say each read does there. A theory is separated from another wherever its read and the other's differ, and the test is which read her outputs (or an observer's ratings of her) track. In the readout-only arm (§7) her face shifts from its habit by E_{p*}ψ − E_πψ ≈ −Cov_π(ψ, 𝒥). It therefore tracks the 𝒥 family (v, ℰ, M), never the need-free reads (A, V2), except through the habit's features.

1. **Level against rate (Russell against Joffily–Coricelli).** Under a steady forecast better than her habit's usual level, with no news, the rate read v → 0 at once. The level read −ℱ stays positive and decays only as ḡ is relearned by rule 1. So hedonic adaptation is derived, at the habit's learning rate. Separation: the decay time of the level read equals the time constant of ḡ; a pure-rate theory predicts no level at all.
2. **Need valence against model valence (v against V2).** For evidence that is very surprising but need-irrelevant, V2 is large and v = 0. For evidence that is need-relevant and well predicted, v ≠ 0 and V2 ≈ 0. Her face follows v, not V2 (above).
3. **Outcome against coping (drive reduction, Hesp, Stephan).** Evidence that changes only what her acts can do (her command blocks) gives v = Δℰ, invisible to drive reduction. Evidence that changes only outcomes under her habit gives Δℰ = 0 and AC ≈ 0, invisible to Hesp.
4. **The circumplex envelope (Russell's free plane against (ENV)).** The join forbids strong evidential valence at low intake, and it makes the V flat at satiation and steeper as stakes rise. A free bipolar plane forbids neither.
5. **Concepts removed (Barrett against Russell; "fast against conceptual" in the Long-term goal).** Collapse the index roots to one cell, with no classes. By Prop. K1, the variance of the felt forecast falls by exactly R²_concept. A_t loses the index's information I(ι; o). Act differentiation is lost exactly where classes changed the ranking of acts by ∇_u𝒥. Russell predicts that core affect survives; Barrett predicts that affect itself is impoverished. **The join predicts a number between the two, R²_concept, which she learns.** So on this point the join does not take a side: it turns the disagreement into a measurable quantity.
6. **Predicted against sensed body (EPIC, Seth).** After a body perturbation her model did not forecast, the gate reads b̂, which moves by the gain K. So valence lags the sensor with a time constant of about 1/K ticks; it neither follows the sensor (a reactive core) nor ignores it. With precision held high (η, K → 1), the reads follow the sensor. With precision held low, b̂ follows the prior, the gates stop tracking the body, and every gated read goes flat and decoupled from the body. That is the depersonalisation analogue in Seth's Box 3, derived.
7. **Synchronisation (Scherer against Russell's dissociation).** With one open coordinate k, the act's shift is −γ_kCov_π(ψ, Q_k): every output channel moves along one vector, which is maximal coherence. With many open coordinates of similar weight, the shift is a sum of different vectors, so coherence falls. Coherence across channels is thus predicted to rise with the concentration of the gates, measured by the participation ratio (Σγ_k‖g_k‖)²/Σγ_k²‖g_k‖², g_k = Cov_π(ψ, Q_k). Russell's 10–15% shared variance and Scherer's synchronisation are then two ends of one derived curve.
8. **Differentiation by agency (Moors).** §4.3: profiles split by source only after a copy or the self–other edit is committed.

### 6.3 Where the join itself takes sides (falsifiable commitments, not neutral reads)
- **No mood-congruent belief or recall by sign.** Need reaches resolution only through squared or variance terms (the level term ½(Δℱ)², the act's regret, ϑ_R's sign-blind priority). So what she resolves and recalls depends on the size of what is at stake, not on whether it is good or bad. Bower-style mood-congruent memory and Eldar et al.'s mood-as-momentum (which biases the valuation of later outcomes) predict a bias by sign. The join predicts none in belief. It allows a bias by sign only in the act, through 𝒥.
- **Mood is a read of slow state, not a stored average.** mood_t := −ℱ_t[q^{slow}_t], with the fast layer replaced by its stationary predictive under the current blocks and index (a Lyapunov solve in linear-Gaussian stalks). It persists because blocks, command effects (ℰ) and slow body coordinates persist. A running mean of past valence would be a third kind of state, and is refused.
- **No valence-driven learning rate.** Joffily–Coricelli's Eq. 4 makes good news slow learning and bad news speed it. In the join learning rates come from 𝔪 (misfit) and the drift rates, both need-free. With equal information, relief and worsening are learned at the same rate.
- **Formation of concepts is need-free** (Prop. K2).

These four follow from the round-CK and CL settlements (wishful belief, need off the parameter rows). They are where the join is itself a theory, and could be wrong.

---

## 7. The efference place (a testbed arm, not an operator switch)

Principle 5 asks that every component change behaviour. Reads, by (R-b), change nothing. Either that is accepted, and the reads are the testbed's measurement model, or some reads reach the act. The one admissible route is R1′ (CL6 §1.1): a forward port into the habit's features f_t, where innate reflexes live (as the habit's innate prior) and where learning by living shapes the habit.

- **Arm 0, readout-only (the default the equations give).** f_t excludes reads. Her face departs from habit only by the act's need tilt: displays are instrumental (Fridlund) plus habit and innate reflexes on body coordinates. The reads are measurements.
- **Arm 1, efference.** f_t includes the per-coordinate evidential and anticipatory valence rows, A_t and M_t, computed at the **pre-projection** target p_{t+1}. That keeps the habit factor independent of A, as CL6 §2.3 requires. Innate reflexes may then key on them, and the habit learns to express them: Scherer's direct efference. IS-9 holds in both arms, because every need read carries its γ (A_t is not a need effect). Under K4 reading (iii), habit features are shadow features (CL6 §1.3), so the reads in f are computed on the shadow.

Separating ablation: cut every forecast kernel from her face commands. In Arm 0 her face then carries nothing of her need state beyond the habit. In Arm 1 it still does. Arm 1 adds 0 rules and 0 kinds (f is recomputed each tick; the habit is a block written by rule 1). It is listed as a theory arm of the testbed and decides no operator switch. I flag one cost of Arm 1: it puts a quantity *named* valence into an innate prior, which comes close to K13 (no named emotion variables). Arm 0 does not.

---

## 8. Unity: the count

- **Rules added: 0.** Reads write nothing (R-b). Arm 1's port is R1′, already in CL6.
- **Kinds added: 0.** Reads are stored nowhere (R-a). Mood is a read of slow state, not a variable.
- **Exceptions.**
  - *Added: none as new items.* The path quadrature of (ATTR), the mixture bound for D₂ and the Lyapunov solve for mood_t are approximations inside reads. They join CL6's exception 2 (one approximation budget), where they could equally be listed as approximations of reads.
  - *Removed from CL6's "what it cannot represent" list:* "whether affect readouts may read blocks or only stalks" (§1.2).
  - *Grouping (CCL3 m2):* the reads touch only the group "approximations"; they add nothing to the groups "conditions of theorems", "typing and operator facts", "regress stops", or the unmet goals (perception offline; tails).
- **Join with this part in place: 2 write rules, 2 kinds of state;** CL6's exception count unchanged.

---

## 9. Against existing operations and prior work

| Prior | What it does | Difference |
|---|---|---|
| **Linear probes** (Alain and Bengio 2016); concept bottlenecks | a fitted map from hidden state to a labelled target | needs labels (Principle 1 forbids). Here every read is a fixed functional of a probabilistic state, with units (nats) and theorems (V1–V4, A1, K1) |
| **Attention weights read as salience** | softmax weights as explanations, contested (Jain and Wallace 2019, prior reading) | in the join the corresponding read is w_t (Bayes posterior over classes), and attribution is (ATTR), which has completeness; attention weights do not sum to an effect on any output |
| **Integrated gradients; Bayesian local sensitivity; path sampling** | completeness along a path; d E[φ]/dw = −Cov(φ, ℓ); thermodynamic integration | (ATTR) is their composition, placed on the Bayes step's own tempering path with the need free energy as the output. Placement, not a new identity |
| **SSMs, fast-weight and delta memories, Hopfield, memory networks** | no notion of a read with units of evidence or need | their states can be probed only by fitted maps |
| **Predictive coding / active inference** | valence as −dF/dt (Joffily–Coricelli), as affective charge (Hesp), concepts as hand-named hidden states (Smith–Parr–Friston) | here F is split into the model's surprise (V2) and need's free energy (v), shown to be different reads; Hesp's AC is one summand of v (Prop. V3); concepts are committed causes, not named states |
| **Homeostatic RL** (Keramati–Gutkin) | reward = −Δdrive | v adds the forecast, the act softening and the coping summand, all gated |
| **TD error as emotion** (surveyed by Moerland, Broekens and Jonker 2018) | joy and distress as the sign of a value prediction error | v is a TD-like change of a soft value (−ℱ), but it is attributed exactly to sites and coordinates, with arousal and stakes bounding it |
| **EMA and rule-based appraisal** (Gratch and Marsella 2004) | appraisal variables computed by rules over plans | every appraisal here is a read of one operation's equations (§3.5); no rule per variable |

**What the join's reads can do that these cannot:** give, at every tick and with no labels, a signed affect with an exact Object (which channel, person and cause), an exact split into outcome and coping, an arousal that bounds evidential valence, and concepts whose affective meaning is learned. **What they cannot do:** report a feeling. The claim is functional (brief, Long-term goal).

---

## 10. Expressivity, inductive bias, cost, failure modes

**Expressivity.** The valence tensor has |𝒦| + 1 coordinates × sites (channels × copies × causes). The scalar valence of the circumplex is one contraction of it. Its effective rank over lived time, and the number of modal families, are emergent and measurable. A low-dimensional ablation (one coordinate, no classes, no copies) collapses it to Keramati–Gutkin drive reduction, which cannot attribute affect to a person or a cause and cannot separate outcome from coping (ablations below).

**Inductive bias.** Affect is about her needs (concern-relative). It is expectation-relative (through ḡ). It has an Object only as far as her model can attribute. It is aroused by information, not by need. It is categorical only through causes formed for prediction.

**Cost.** v and its parts need ℱ at four beliefs: the act computes ℱ already, and the projection evaluates it at two. (ATTR) costs 3–5 extra act-law evaluations per tick. D₂ is closed form per component. Profiles cost one conditional mean of φ per class in 𝒞ℓ. Everything can run below the tick's rate, because nothing depends on it.

**Failure modes, weakest first.**
1. **No tonic affect at full satiation.** Every need read is exactly zero when every gate is closed (Prop. V4(a)). Russell's "a person always has core affect" and the positivity offset in Kuppens et al.'s asymmetric V models have no place, except through arousal and the habit. An ungated level read (the forecast cost without γ, Barrett's predicted body budget) would supply it. It is computable only for coordinates the act already forecasts, and it would be a read that IS-9 does not govern, but it would no longer be a read of what moves her. I report it as the comparison and do not adopt it.
2. **The re-gating term is signed by the adaptation level.** Closing a coordinate whose forecast was *better* than its usual level raises ℱ toward 0, so it reads as a small negative transient. This is derived, and it may be an artefact of measuring cost relative to ḡ. CM1's join should look at it.
3. **The mapping of theories to reads is my reading.** A proponent may reject the functional I give their theory. Each mapping is stated with its source so that it can be contested.
4. **Attribution is under her own model.** Misspecification gives misattribution. That is a prediction (Russell's misattribution), but the size of the error is bounded only by CL5's and 𝔪's account of misfit.
5. **Arm 1 is close to K13** (§7).

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the reads touch it |
|---|---|
| IS-9 | every need read exact zero at satiation (V4); arousal and surprisal are not need effects |
| `mourn.drains`, the erasing-or-overlaying question, `detach` | through the load's class-set rows (CCL3 S1): under "in", valence on row E drifts negative in silence toward absent and superseded classes; under "out" it does not. Both rows reported |
| `seek.forecast`, L27 | v's evidential shares through his sites are reads, never scores. Under "on", 𝒥 includes forecasts through his responses, so the face's tilt (§6.2) tracks them; under "off" it does not |
| K4 readings | reads may read anything (§1.2). Under (iii), Arm 1's reads in f are shadow features |
| `ache.ages` | enters the reads only through the innate cost's dependence on deficit history (CL6 §9) |
| Round AK (may recalling him slow the bond's leak?) | whether recalled components enter b̂ decides whether recall can move v^gate; both rows give different gate reads |
| L25, `play.his_response`, `hostile.binds`, `protest.valued`, `attn.feeds`, `own.time`, `letgo.operator`, `bond.any` | no read touches them |

**Candidate operator questions: none new.**

---

## 12. Constants

| Constant | Class | Note |
|---|---|---|
| the choice of functionals (ℱ for valence, D₂ for arousal, KL(p*‖π) for mobilisation, profiles under q(·\|c)) | structural, argued (§§2–4) | ℱ: the act's own objective, gated, in nats. D₂: bounds KL and makes (ENV) exact |
| the tempering path (straight in τ) | structural | the Bayes step's own path; any monotone path gives completeness, and the shares are path-dependent only through the interaction between sites |
| quadrature nodes for (ATTR); the mixture bound for D₂ | computation | booked in exception 2 |
| Arm 0 / Arm 1 | testbed arm | not an operator switch; Arm 0 is the default |
| everything a read reads | learned or innate per CL6 §10 | — |

No constant names a situation or an emotion.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change in the reads (and, where stated, in behaviour) |
|---|---|
| the gates γ (read ungated costs) | valence at satiation becomes nonzero; IS-9 fails for the read; the V no longer flattens at satiation |
| the coping summand (drive-reduction read only) | evidence that changes only her command blocks reads as neutral |
| the index roots / classes | felt-forecast variance falls by R²_concept; A loses I(ι; o); act differentiation lost where classes changed ∇_u𝒥's ranking |
| copies (one pooled other) | evidential valence has no per-person split; profiles lose their agency column; families cannot split by agency |
| the posterior b̂ (gates on raw sensors) | valence follows the sensor with no lag; the EPIC lag of §6.2(6) disappears |
| body precision held high / low | reads track the sensor / go flat and decoupled from the body |
| the level term in (R*) | |v^proj| is no longer controlled; the felt level can be distorted by the projection |
| the load coordinate E | no positive valence from learning; no negative drift in silence on row E |
| Arm 1 (in a build with it) | the face stops carrying need reads where her face has no forecast effect |

---

## 14. Checks run (/tmp/claude-0/cm6/checks.py, c7.py; equations only)
- **C1** (ATTR) completeness on a discrete toy (12 states, 5 acts, 3 sites; 4000-node midpoint rule): the shares sum to −0.1242717775 against the exact change −0.1242717753.
- **C2** ℱ = E_π𝒥 − ℰ: −0.4831205521 both sides; ℰ ≥ 0.
- **C3** the (F2) concavity sandwich holds; (ENV) 0.124 ≤ 1.090.
- **C4** h ≡ 0 (all gates closed) ⇒ ℱ = 0 to 2·10⁻¹⁶.
- **C5** Hesp's AC equals Cov_{p*}(𝒥, d𝒥) to first order: 1.47356·10⁻⁶ against 1.47356·10⁻⁶.
- **C6** the R²_concept decomposition is computed (0.354 for three arbitrary classes).
- **C7** the Gaussian D₂ closed form against quadrature: 0.8592700682 against 0.8592700682; KL 0.718 ≤ D₂.

---

## 15. Sources
- Repository notes, each from the primary text: russell-2003-core-affect.md; barrett-constructed-emotion.md; barrett-simmons-2015-epic-interoceptive-predictions.md; seth-2013-interoceptive-inference.md; joffily-coricelli-2013-valence-free-energy.md; hesp-2021-deeply-felt-affect.md; moors-2013-appraisal-theories.md; scherer-2009-component-process-emergence.md; stephan-2016-allostatic-self-efficacy.md; smith-parr-friston-2019-simulating-emotions.md.
- Checked from abstracts this session: Kuppens, Tuerlinckx, Russell and Barrett 2013, *Psychol. Bull.* 139(4):917–940 (fac.ppw.kuleuven.be/okp/_pdf/Kuppens2013TRBVA.pdf; record only); Giordano, Broderick and Jordan 2018, *JMLR* 19(51):1–49 (jmlr.org/papers/v19/17-670.html; abstract).
- Prior reading, not re-checked: Sundararajan, Taly and Yan 2017 (integrated gradients, ICML); Gelman and Meng 1998 (path sampling, *Stat. Sci.*); Keramati and Gutkin 2014 (*eLife*); Eldar, Rutledge, Dolan and Niv 2016 (*TICS*, mood as momentum); Fridlund 1994 (*Human Facial Expression*); Alain and Bengio 2016 (linear probes); Jain and Wallace 2019 (attention is not explanation); Gratch and Marsella 2004 (EMA); Moerland, Broekens and Jonker 2018 (*Machine Learning*, survey); van Erven et al. 2014 (Rényi divergence, *IEEE Trans. IT*) for D₂ ≥ KL and quasi-convexity.
- Host and parents: CL6, CK4, CL2; CJ3 Prop. 5; critic-CCL1.md, critic-CCL2.md, critic-CCL3.md.

---

## Hand-back
- **The operation in one sentence:** valence, arousal and emotion concepts are reads of CL6's tick: the tick's change in her need free energy, split exactly over sites, coordinates, persons and causes and into outcome plus coping; the Rényi-2 information the tick took in; and her own committed causes read for their need profiles. Nothing is stored or written.
- **What is new:** the exact attribution (ATTR) of valence to its Object by thermodynamic integration of a posterior covariance; the exact outcome/coping split ℱ = E_π𝒥 − ℰ; the envelope |v^ev| ≤ stakes·√(e^A − 1), which gives a V-shaped relation that flattens at satiation; the constructed decomposition with R²_concept; and the finding that the join is constructionist in use but not in formation.
- **Competing theories:** each is a different read of the one state (§6.1); eight separating conditions are stated from the equations (§6.2); four places where the join itself takes sides are named (§6.3).
- **Unity:** 0 rules, 0 kinds; the join stays at 2 write rules and 2 kinds of state; no new exception (the approximations go into exception 2); one open item of CL6 is closed.
- **Weakest point:** with every need met, every need read is exactly zero, so there is no tonic core affect. Close second: the re-gating term reads the end of a relief that was going better than usual as a small negative transient.
