# CL2: The state as one code. Her whole state, both the carried point and the store, is one lossy description of her lived record. Her own later decisions decode it, with her laws as side information. Its distortion is the regret of those decisions, gated by need, and its rate is the information the state holds beyond what her laws already supply. One price per nat, set by an innate budget, decides by reverse water-filling in the decision metric what she perceives sharply, what she keeps, what she coarsens with age, what she merges and what she drops

Designer CL2, round CL (widening), 2026-12-14. Slot (00-brief.md, CL2 row): *start from rate–distortion theory and source coding with side information. The state's budget, the store, eviction and recall as one code priced in nats, with the distortion set by her own decisions and the side information by what she already holds. Need-conditioned salience is the code's allocation, with satiation kept. Say what this implies about how much she can hold and what she drops.* Main thread: unity.

**Binding sources read.** Round CL's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10, and the expressive-structure paragraph: "what the agent needs and expects selects what it perceives, remembers and does"); constraints.md §1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md's IS-9 table ("at satiation, the need's effect on behaviour vanishes"); the summary, Report 87 and the open-questions list of report.md. Round CK: CK1 §§0–4 (the host, K3's concentration relaxation, K6, the count); CK4 in full through §7 (the load, the resolution rule (R), Props S1–S6); CK5 §§0, 2–4, 12 (the read, (Sep), R4, erasure by commit); CK2 §0 and the κ_er paragraphs; critic-CCK1.md (X6, S1 on CK1, §6 on CK4, §7 on CK5, the CL slot table), critic-CCK2.md (finding 1, the CL slot table), critic-CCK3.md (§§5, 6, 9, the CL slot table).

**Primary sources, read this round (what I read, not just cited).**
- **Tanaka, Kim, Parrilo and Mitter, "Semidefinite programming approach to Gaussian sequential rate–distortion trade-offs", IEEE TAC 62(4), 2017** (arXiv 1411.7632, read in ar5iv HTML, the formulation and Theorem 1). Gauss–Markov source x_{t+1} = A_t x_t + w_t. The problem is min I(x^T → z^T) = Σ_t I(x^t; z_t | z^{t−1}), Massey's directed information, s.t. E‖x_t − z_t‖²_{Θ_t} ≤ D_t. The **sensor–estimator separation principle**: an optimal policy is a linear Gaussian sensor y_t = C_t x_t + v_t followed by a Kalman filter z_t = E(x_t | y^t). The sensor is characterised by SNR_t = C_tᵀV_t⁻¹C_t, and its optimal dimension is rank SNR_t. Theorem 1 is a log-det program in (P_{t|t}, Π_t) with P_{t+1|t+1} ⪯ A_tP_{t|t}A_tᵀ + W_t and Tr(Θ_tP_{t|t}) ≤ D_t. The SNR is recovered as SNR_t = P_{t|t}⁻¹ − (A P_{t−1|t−1}Aᵀ + W)⁻¹.
- **Nagy, Török and Orbán, "Optimal forgetting: semantic compression of episodic memories", PLoS Comput. Biol. 16(10):e1008367, 2020** (PMC full text, the first 100k characters). Memory as lossy compression with the Lagrangian L = D_Q + βR_Q. The compression uses a learned generative model: the reconstruction term is the distortion, the KL to the prior is the rate, and the decoder fills missing detail from the model's statistics, which predicts schema-consistent errors. Forgetting is "moving along the line of optimal encodings" toward lower rate, modelled with separate β-VAEs at growing β. The authors name as open: a single model across rates, hierarchical models that drop low-level latents first, and task relevance entering through the distortion ("left for future work").
- **Tishby, Pereira and Bialek, "The information bottleneck method", 1999** (arXiv physics/0004057, abstract page only): a short code for X that keeps the most information about Y, "a generalization of rate distortion theory" whose distortion "emerges from the joint statistics"; self-consistent equations solved by a generalised Blahut–Arimoto iteration.
- **Wyner and Ziv 1976**, through two secondary texts read this round: the TU Berlin information-theory notes, ch. 6.5, and Rebollo-Monedero and Girod's DCC 2005 summary. For jointly Gaussian source and side information under squared error there is no rate loss when only the decoder has the side information. For X = Y + Z, with Z Gaussian and independent and Y arbitrary, R_WZ(D) = ½log⁺(σ_Z²/D). For other sources the loss is below ½ bit per sample (Zamir).
- **Matějka and McKay, "Rational inattention to discrete choices: a new foundation for the multinomial logit model", AER 105(1), 2015**, from the abstract and working-paper excerpts only. Under Shannon information costs, choice probabilities are a generalised logit whose weights are the unconditional choice probabilities (the prior's role). The standard logit holds when actions are exchangeable in the prior.
- **Lai and Gershman 2021 (policy compression)**, from secondary excerpts only: π*(a | s) ∝ exp(βQ(s, a) + log P*(a)), with P* the policy's marginal. Policy complexity is I(S; A), and under heavy compression the marginal dominates (perseveration).

**From prior reading, not re-checked this round (bibliographic only):**
- Shannon 1959 (fidelity criterion); Berger 1971 (*Rate Distortion Theory*, reverse water-filling for Gaussian vectors); Cover and Thomas ch. 10 (Lagrangian slope, Blahut–Arimoto); Blahut 1972; Arimoto 1972.
- Equitz and Cover 1991 (successive refinement; Gaussian under squared error is successively refinable); Slepian and Wolf 1973.
- Dobrushin and Tsybakov 1962, Witsenhausen 1980 (indirect or remote rate–distortion); Stratonovich 1965 (value of information).
- Sims 2003 (rational inattention, J. Monetary Econ.); Sims 2010.
- Chou, Lookabaugh and Gray 1989 (entropy-constrained vector quantisation); Rose 1998 (deterministic annealing, Proc. IEEE); Gersho and Gray 1992 (Lloyd's conditions).
- Zamir and Feder 1992/1996 (dithered quantisation).
- Tatikonda 2000 (sequential rate–distortion); Tishby and Polani 2011, Rubin, Shamir and Tishby 2012 (information-to-go); Genewein et al. 2015 (bounded rationality as rate–distortion).
- Anderson and Schooler 1991 (rational analysis of memory, need probability); Sims, Jakobs and Knill 2012 and Jakob and Gershman 2023 (working memory as rate–distortion); Bates and Jacobs 2020; Barlow 1961, Laughlin 1981 (efficient coding).
- Achille and Soatto 2018 (information in the weights); Alemi et al. 2018 (rate–distortion reading of VAEs); Grünwald 2007 (MDL).
- Mattar and Daw 2018, Lacoste-Julien et al. 2011 (as read by CK4).

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Eight equation checks (C1–C8, §12) are in /tmp/claude-0/cl2/ (checks.py, c5.py). Each evaluates an identity or a closed form.

**Independence.** I read no other round-CL design.

---

## 0. The operation in one paragraph

Rate–distortion theory asks what the least description of a source is that still lets a decoder do its job to a stated fidelity. Read her state that way:
- **The source** is her lived record (everything observed, done and inferred).
- **The description** is her state X_t = (q_t, 𝒮_t), the carried point and the store.
- **The decoders** are her own future ticks: every forecast, act and recall that will read X_t.
- **The side information** is what each decoder already has:
  - (a) her laws and innate priors, known at both ends when she encodes, so the content worth describing is only what they do not predict (conditional coding);
  - (b) the present at the moment of decoding (a recall cue, a fresh observation), known only at the decoder (Wyner–Ziv).
- **The distortion** is the regret of those decisions against an agent who had kept the whole record: forecast log loss, the act's free energy, and the level of the gated need. It is in nats per tick and is need-gated, so it is need-free at satiation.
- **The rate** of a piece of state is the information it holds about the record beyond the side information, in nats.
- **The budget** is an innate stock C (nats), with an innate intake capacity κ_in (nats per tick). Its dual variable, μ_t, is **one price**: regret-nats per tick that one nat of state must earn to be kept.

**One tick** is the join's Bayes step followed by **one Lagrangian re-encoding** 𝔈_μ: among the descriptions reachable from the exact one-step target by dropping or coarsening refinement layers, it keeps the one that minimises distortion + μ_t·rate. On Gaussian atoms this is reverse water-filling in the decision metric. A direction of content is kept at distortion min(v, θ_t) and rate ½log⁺(v/θ_t), where v is its decision-weighted residual variance and θ_t = μ_t/2 is the water level.

The same water level, applied to different atoms, gives:
- **perception:** the living fast state is the Kalman posterior through a rate-limited sensor whose per-direction signal-to-noise is set by the water level (Tanaka et al.'s separation; Sims's inattention);
- **retention and graded forgetting** of stored stretches: each direction of each stretch keeps detail until its use-weighted variance falls below the water level;
- **values coded as innovations** given the laws, with the noise floor dropped; **keys** held no finer than the cue that will read them;
- **merges of stored positions** (an entropy-constrained quantiser's codebook reduction, with Lloyd's centroid as the prototype);
- **records of superseded content** (the erase-or-overlay lever as a distortion weight);
- **a precision cap on every learned block** (a block holds at most about 1/μ_t ticks of evidence). This is a need-free floor on learning, derived from the budget. It restores the uniform contraction of the run's errors that CCK1 found missing once CK1 removed the stored floor.

The act and the habit are already a code. The act is a Gibbs tilt of the habit, and learning the habit as the act's marginal is Blahut–Arimoto's second step (Matějka–McKay; policy compression).

**The one-line form.**

  X_{t+1} = 𝔈_{μ_t}(⟦tick⟧(X_t ; o_{t+1})),  𝔈_μ(p, 𝒮) = argmin_{X′ ∈ 𝒞(p, 𝒮)} [ 𝔇_t(X′) + μ·ℛ(X′ | 𝔰_t) ],  μ_t = inf{μ ≥ 0 : ℛ(𝔈_μ) ≤ C},   (CODE)

- 𝒞(p, 𝒮) is the set of descriptions obtained from the exact target and the current store by dropping or coarsening refinement layers.
- 𝔇_t is the decision-regret distortion (§1.4).
- ℛ(· | 𝔰_t) is the rate given the side information 𝔰_t (§1.5).
- The intake constraint (perception) has its own multiplier μ^in_t against κ_in (§2.2).

**The count** (§5): **2 write rules** (the tick, whose projection is now (CODE); the priced commit, now confined to the structure of her laws) and **2 kinds of state** (a point of the carried family; the store). Every way content leaves the store is one allocation inside rule 1, priced by μ_t. That settles X6 the other way from CCK1's proposal, and the argument is given.

---

## 0.1 What I take from the join, and what I answer

| From | Taken as | Answered here |
|---|---|---|
| CK1 host | the Bayes step, the carried family 𝒬⁺, concentration relaxation (K3), the act at the predictable centre | K3's lost third job (CCK1 S1): restored by the rate cap (Prop. C4), need-free |
| CK4 | the regret criterion (R), lumping with coarse moments conserved, the load ℓ | (R) becomes the constrained form of (CODE). CK4's two budgets B, B_𝒮 become one priced stock. CCK3 S1's level term is in 𝔇. The CCK3 S2 lever ϑ_R is kept and placed |
| CK5 | the read, keys, values as innovations, stored positions | CCK1 m1 (the value's noise floor): dropped by water-filling (Prop. C5). CCK1 S1 (capacity): restated from the stored set and the key rate (Prop. C8). CK5 §4's erasure by commit moves into rule 1 (X6) |
| CK2 | rule 2, the test (U), κ_er | κ_er's trigger leaves rule 2. The lever becomes one weight ω_er in 𝔇 that reaches every retention path (CCK3 S3 / CCK2 m2) |
| CCK1 X6 | "one place where content leaves the store, priced in nats" | one place: rule 1's allocation at price μ_t (§5.2) |

---

## 1. Objects

### 1.1 The source
Z_t is her lived record: the observation stream (typed by port, as CK1 §1.1), her records (commands, tapes, accepted indices), and the exact one-step targets p_s for s ≤ t. Nothing in Z_t is named. It is the information an agent with unbounded memory would have.

### 1.2 The description and its atoms
X_t = (q_t, 𝒮_t) as in CK1 §1.2–1.3. For coding, X_t is a set of **atoms**, each with a base layer and refinement layers:

| Atom | Base layer (always kept; CK4's 𝒬_0) | Refinement layers (allocated by (CODE)) |
|---|---|---|
| fast state (per head) | per-head configuration marginals, stalk mean and within-item covariance (in the living copy, at the intake rate of §2.2) | resolved mixture components (R1), off-block covariance (R3), index-conditioning (R4) |
| learned block b | its marginal moments in its own family, with concentration ν_b capped by Prop. C4 | conditional versions on index values (R4) |
| stored stretch e | its sites (information form: what the laws have already booked from it) | its value directions (innovation given the laws), its key precision, its verbatim feature directions |
| stored position set (CK5's ℰ_h) | one prototype per merged group | individual positions (codebook entries) |
| record of superseded content | none | the superseded block version, cause or stretch (κ_er's objects) |
| copy c (CK5's persons) | the tie θ_c = θ_self + Δ̄ + Δ_c at its prior (CCK3 S5's rooted form) | Δ̄ and Δ_c directions |

**Successive refinement is the structural reason for layers.** A Gaussian source under squared error is successively refinable (Equitz and Cover 1991): the optimal descriptions at two fidelities form a Markov chain, so coding coarse-then-fine loses nothing against coding at the fine fidelity directly. Dropping a refinement layer therefore moves an atom down its own rate–distortion curve without re-encoding the base. Lumping (CK4) is exactly this for mixtures: the base layer's moments are the coarse statistics, and the components are the refinement.

### 1.3 The decoders
Every future read of an atom: the tick's forecast (each tick), the act (each decision), the recall gate and its value (each recall), replay (each refinement). Each read has a **read weight** ρ_a(τ), the expected number of reads of atom a at lead τ, forecast by her own model:
- **fast state and blocks:** read every tick (ρ = 1).
- **stored stretch e:** its predicted recall and replay rate. This is the gate's predicted mass on e under her model's predicted occupancy of situations, frozen at the decision. That occupancy is the mixture of lived and model-predicted occupancy in CCK3's CK4-S3 repair, uniform over lived classes per CCK1's CK4-S2 repair.
- **superseded records:** as stretches, times the lever ω_er (§2.6).

ρ is learned (a read of the store's sites and her rows). Its shape over age is not set. Anderson and Schooler's power-law need probability is one form it may take after learning, and it is used in Prop. C6 only as a worked case.

### 1.4 The distortion: decision regret, gated
For a description X′ of the exact target p, the per-tick distortion at a decoder is the sum of three regrets, all in nats:

  d_t(X′) = KL(p ‖ p_{X′})  +  KL(p*[X′] ‖ p*[p])  +  ½(ℱ_t[p] − ℱ_t[X′])².   (D)

- The first term is the forecast's regret under log loss (CK4 S1(b)).
- The second is the act's regret in its own free energy (CK4 S1(a), Lacoste-Julien et al.'s d_L).
- The third is the **level** regret, CCK3 S1's repair: need-relevant content she cannot act on still matters, because her felt forecast reads ℱ.
- 𝔇_t(X′) = Σ_{a,τ} ρ_a(τ)·d^{(a)}_{t+τ}, the read-weighted sum over decoders, as a rate per tick.

**Second-order form.** For a perturbation δ of an atom's content (its mean, or a component's offset from its lump), (D) is

  d ≈ ½δᵀ[F_t + G_t]δ,  F_t = forecast Fisher (need-free),  G_t = E_{u∼p*}[∇𝒥_t(u)∇𝒥_t(u)ᵀ].

G_t is the uncentred second moment that CCK3 S1 proposes in place of CK4's Var. Its centred part is the act's regret (CK4 S3), and its mean outer product is the level term. Since 𝒥_t = Σ_k γ_{t,k}Q_k, **G_t carries a factor γ_{t,k}γ_{t,k′} in every entry.**

**The decision metric** of atom a is W_a = Σ_τ ρ_a(τ)·(F + G)_{t+τ}, estimated at the present (the forward sweep of CJ3 supplies G's lead dependence).

**Structural restriction (need off parameter rows).** For learned blocks, W_b = Σ_τ ρ F only: the need term G is set to zero on parameter coordinates. This is CCK1 S1 repair (a), adopted as a structural choice. Argument: a law that is believed more or less precisely because of what she now needs is the route by which need would enter belief over a life, and it would accumulate where errors contract slowest.

### 1.5 The rate: information beyond the side information
The rate of an atom is the information its description holds about the record, beyond what the side information supplies, computed under her own model:
- **Gaussian atom with content covariance Σ_c given side information, carried at residual covariance Σ′:** ℛ = ½log det(Σ_cΣ′⁻¹).
- **Learned block:** ℛ_b = ½log det(Λ_bΛ_b⁰⁻¹), the information in the weights beyond the prior, which is also the MDL parameter cost (≈ (d/2)log(1 + n) for n ticks of unit-Fisher evidence). It is the same currency as CK2's price F for a false merge.
- **Mixture refinement:** the entropy of the kept component labels given the lump, plus the components' Gaussian terms.
- **Stored stretch:** the code length of its kept directions given the laws (conditional coding, side information (a)), plus its key's rate given the cue's resolution (side information (b), Prop. C5).
- **Base layers** cost a rate R_0(X), which (CODE) does not reduce. Only rule 2 can, by merging causes (§5.3).

Units: ℛ is in nats (a stock). 𝔇 is in nats per tick. μ_t is in (nats per tick) per nat, i.e. 1/tick.

### 1.6 The budgets (innate, structural)
- **The stock C** (nats): the state's capacity. It is bounded by memory (problem-internal-state-v2.md's ≈3 GB inference budget for the state model), but the operative quantity is the code's rate, not bytes. It is an innate structural constant of the Principle 2 kind.
- **The intake κ_in** (nats per tick): the information per tick the living fast state may take in from the sensors, κ_in ≤ C_o (CK4's sensor capacity). This is Sims's capacity: a processing limit, innate like the sensors' noise floors.

Each has a dual variable, μ_t and μ^in_t. Both are **reads**: water levels computed by bisection from the current allocation, never stored (§5).

---

## 2. The operation

### 2.1 The re-encoding on Gaussian atoms: reverse water-filling in the decision metric
For an atom with content covariance Σ_c (given side information) and decision metric W, let {v_i, e_i} be the generalized eigenpairs of (W^{1/2}Σ_cW^{1/2}), so that v_i is the decision-weighted residual variance in direction i. Then (CODE) restricted to this atom, with the others held, is

  d_i = min(v_i, θ_t),  r_i = ½log⁺(v_i/θ_t),  θ_t = μ_t/2,   (WF)

and the slope of the atom's operational rate–distortion curve is dD/dR = −2θ_t = −μ_t, the same for every atom (checks C1, C1b). **One water level for the whole state.** A direction whose decision-weighted residual variance is below θ_t is not described beyond its base layer.

**What "kept at distortion θ" means operationally, per atom type** (the only place where atom types differ):
- **fast state, living copy:** a sensor of SNR chosen by (WF), then the Kalman step (§2.2);
- **blocks:** a cap on concentration (§2.3);
- **mixtures and positions:** whether a refinement component is kept or lumped (§2.4);
- **stretches:** which directions of the value and key survive (§2.5).

### 2.2 Perception: the living fast state through a rate-limited sensor
The living copy conditions not on o_{t+1} directly but on y_{t+1} = C_t o_{t+1} + v_t, v_t ∼ 𝒩(0, V_t). The sensor is chosen by (WF) against the intake constraint:

  SNR_t = C_tᵀV_t⁻¹C_t = P_post⁻¹ − P_pred⁻¹,  with P_post's eigenvalues in the decision metric set by d_i = min(v_i, θ^in_t),  Σ_i r_i ≤ κ_in.

This is Tanaka et al.'s sensor–estimator separation for one step: an optimal rate-limited description of a Gauss–Markov state is a linear Gaussian sensor followed by the Kalman filter. Their Theorem 1's log-det program gives the multi-step form; I take the one-step greedy form (§10, weakness 2).

- **The noise v_t is drawn from her own random tape,** the one exogenous source CK1 K5 already has. It is typed ⊥ like the tape, so CK1's release statement is unchanged.
- **The resulting living posterior is an exact Bayes posterior given y.** It is calibrated: its stated covariance is the error covariance of its mean. It is coarser than the posterior given o in directions of low decision weight. Its mean shrinks toward the predictive there.
- **Learning copies are untouched.** They condition on o (or on the shadow, under K4 (iii)) as in CK1 §2.1. So need sets what she perceives sharply, while what her laws learn from is need-free (§3, Prop. C3).

### 2.3 Learned blocks: a need-free precision cap
For block b with prior precision Λ⁰ and forecast metric W_b = Σρ F_b (no G), (CODE) gives, per direction in the prior-whitened eigenbasis,

  Λ′_b = min(Λ_b, max(Λ⁰_b, W_b/μ_t)),  mean held,   (CAP)

that is, Σ′ = clip(μ_t W_b⁻¹, Σ_b, Σ⁰_b) (check C2). In Diaconis–Ylvisaker form it is the same as CK1's K3 operation, ν′ = min(ν, max(ν⁰, φ_b/μ_t)) with χ′ = ν′χ/ν, where φ_b is the block's forecast Fisher per unit concentration. So (CAP) is a **second, state-dependent instance of CK1's concentration relaxation**, applied in the projection, and it inherits K3's properties: means held, proper limits, a valid predict. It composes with the learned relaxation by taking the lower concentration of the two.

### 2.4 Mixtures and stored positions: lumping and merging as a codebook
- **Fast mixture components and index conditionals:** CK4's lumping, now decided by (CODE). Component j is kept iff its decision-weighted offset from the lump earns more than μ_t per nat of label-and-component rate. Coarse moments are conserved (CK4 S2).
- **Stored positions (CK5's ℰ_h):** a set of keys with Pólya weights π is an **entropy-constrained vector quantiser** codebook. Its codeword lengths are −log π, and its encoder rule, argmin_ι [½‖x − k_ι‖²_{Σ⁻¹} − log π_ι], is the argmax of CK5's gate (check C6).
  - Replacing entries i, j by their centroid (Lloyd's condition, which is CK5's moment-matched prototype) costs distortion (w_iw_j/(w_i + w_j))‖k_i − k_j‖²_W in the metric of their read weights w (check C7) and saves rate ℛ_i + ℛ_j − ℛ_{ij}.
  - **Merge iff that distortion is less than μ_t times the rate saved.** This is the codebook reduction of Chou, Lookabaugh and Gray, at the state's one price.
- **A caution kept from the field.** In deterministic annealing (Rose 1998) the soft-assignment temperature *is* the Lagrange slope. In the join, the gate's sharpness is a posterior (its temperature is predictive noise, Σ_h + R̄), not a price. (CODE) acts on **which entries exist and at what precision**, never on the gate's temperature. So the gate stays Bayes's rule (CK5 R1), and attention's softmax arises in the join as a posterior limit (CK5 R2), not as a code.

### 2.5 Stored stretches: Wyner–Ziv values, cue-resolution keys, graded ageing
A stored stretch e has a value d_e (CK5's innovation) and a key k_e.
- **Values are coded given the laws (side information (a)).** Whitened by the law's residual covariance R_θ, d̃_e = R_θ^{−1/2}d_e. Its residual variance per direction is what the laws do not predict. (WF) keeps direction i of d̃_e iff its read-weighted variance ρ_e(τ)·w_i·s_{e,i} exceeds θ_t.
- **Keys are coded given the cue (side information (b)).** The decoder will hold her belief at recall time, with uncertainty R_J and the gate's learned tolerance Σ_h. Key precision finer than Σ_h + R_J changes no gate score by more than O(R̄/(Σ_h + R_J)). So the key's distortion saturates there, and (WF) never spends rate beyond the cue's resolution (Prop. C5(c)).
- **Ageing.** ρ_e(τ) falls with the stretch's age as her model forecasts fewer reads, so its directions cross θ_t one by one. The stretch keeps less detail as it ages, in order of decision weight. Its last refinement layer leaves when none is above θ_t, and only its sites (its booked contribution to the laws) remain. **Eviction is the rate → 0 endpoint of a continuous allocation, not an event.**

### 2.6 Superseded content: the erase-or-overlay lever as a distortion weight
When rule 2 revises a block, merges causes, or re-engages a parent over a child, the superseded objects (CCK3's four retention paths: block versions, merged causes, superseded children, stored windows whose provenance is the superseded cause) become atoms whose read weight is ω_er·ρ(τ):
- **ω_er = 0:** superseded content has no decoder. Its rate goes to zero on the next re-encoding, so it is erased everywhere.
- **ω_er = 1:** it is priced like any content, by the reads her model forecasts for it.
- **ω_er = ∞:** it is never coarsened. That is overlay everywhere, kept verbatim, within the budget, so everything else pays for it.

One lever reaches every retention path because there is only one allocation. It replaces κ_er's threshold-and-record trigger in rule 2. No setting is chosen.

### 2.7 The act and the habit: the policy channel is already a code
The act p*(u) ∝ π_hab(u | f_t)·exp(−𝒥_t(u) + v^dec_t(u)) (CK4 (A)) minimises E_ρ[𝒥 − v] + KL(ρ‖π_hab).
- When π_hab is the marginal of the act over situations sharing the habit features f, the expected KL is the conditional mutual information I(situation; u | f), the policy's rate. The act is then the rate-limited policy of Matějka–McKay and of policy compression, at price 1.
- **Learning π_hab as the marginal of her own acts** (CK1's and CJ5's moment losses on the habit) is Blahut–Arimoto's second step. Check C5: alternating the two steps converges to a habit equal to the act's marginal, and every perturbed habit raises the objective.
- **So no new part is needed for the act.** The point is a reading: the join's act and habit already form an online Blahut–Arimoto code, with the habit's features f setting what the policy may be compressed against.
- The price of a policy nat is fixed at 1 in the units of 𝒥 (CK4 §9's argued structural choice), not μ_t. A decision's information is a flow per decision, not a stock.

### 2.8 Persons: another coded relative to her own laws
With CCK3 S5's rooted tie θ_c = θ_self + Δ̄ + Δ_c, a copy's rate is ℛ(Δ̄) + ℛ(Δ_c): **a person costs only how he differs from her.** Under (CODE) the directions of Δ_c whose decision-weighted variance is below θ_t are held at the prior (zero deviation). So the tighter the budget, the more of every other is read through her own laws. That is Principle 3 as the cheapest code, not only as a typing rule. Identity blocks are atoms like any other, so CCK3's guests'-templates question has its place at their read weight (§9).

### 2.9 The commit (rule 2), unchanged in its test, with one added read
Rule 2 keeps CK2's test (U) and its validity. One read is added to its condition. When the budget binds (μ_t > 0), a structural edit that adds a block of rate r commits only if, in addition to log E_t ≥ log A, its forecast regret-rate gain per tick exceeds μ_t·r. This only raises the bar, so the e-process's error guarantee is kept. At μ_t = 0 the commit is CK2's exactly.

---

## 3. Propositions

**Prop. C1 (one water level; the constrained form is CK4's rule).**
- (a) On Gaussian atoms, (CODE) is (WF) with one θ_t = μ_t/2 for every atom and direction (checks C1, C1b).
- (b) For any budget, the solution of (CODE) at its μ_t solves CK4's constrained problem argmin 𝒟 s.t. cost ≤ B with B := C − R_0. Conversely, CK4's argmin at the binding budget is (CODE) at that budget's dual. So CK4's (R) is the constrained form, and μ_t is its Lagrange multiplier, which CK4 never needed to name because its two budgets were never traded.
- (c) The trade CK4 lacked: one nat moved from fast-state resolution (R1–R3) to store retention (R6) changes 𝔇 by the difference of their marginal regret rates, and at the optimum all marginal rates equal μ_t.

*Derivation.* (a) Per direction, min_d d + μ·½log⁺(v/d) gives d = min(v, μ/2), and the curve's slope is −μ (Berger 1971; Cover and Thomas ch. 10). (b) Lagrangian duality for a convex separable problem: the per-direction terms are convex in log d, and lumping decisions are discrete but monotone in θ. Where the discrete choices make the curve non-convex, (CODE) attains its lower convex hull, and the constrained problem may do strictly better between hull points. This is named in §10 (weakness 4). ∎

**Prop. C2 (exact satiation; sign-blindness).**
- (a) If γ_{t,k} = 0 for every k, then G_t ≡ 0 and the level and act terms of (D) vanish. Every W reduces to the forecast's, and (CODE) is need-free: perception's sensor, retention, merging, ageing and records are all evidence-and-forecast only. Per coordinate, a coordinate with γ_k = 0 contributes nothing to any W. This is IS-9 exact for the allocation at every tick.
- (b) Every need term in W is a second moment (E[∇𝒥∇𝒥ᵀ]). It is invariant under 𝒥 → −𝒥, so content that her act would relieve and content that it would worsen are allocated alike.
- (c) **What outlives satiation**, honestly stated:
  - Allocation at each tick reads only present weights. So detail that need kept, and that is still held, is re-priced need-free at satiation and coarsened like everything else.
  - **Detail dropped while a need was open is gone** (data processing: no re-encoding restores it).
  - So the trace of past need in memory is in what is *missing*, not in what is kept. This narrows CCK3 S2's concern: need-shaped retention does not persist after satiation, need-shaped *loss* does. The lever ϑ_R (an exponent on G's contribution to the **store's** weights, with perception untouched) stays open (§9).

*Proof.* G carries γγ′ factors; F does not read γ; (D)'s second and third terms are zero when 𝒥 ≡ 0 (CK4 A1). (b) by inspection. (c) by the definition of (CODE). ∎

**Prop. C3 (need may sharpen perception, and may not tilt belief).**
- (a) **Learning is need-free.** Learning copies condition on o (or the shadow), not on y. Parameter-row metrics exclude G (§1.4). So the laws' targets and the caps on their precision are functions of evidence and forecast only.
- (b) **Living perception is calibrated.** The living posterior is p(x | y^{t+1}) for a sensor whose law the decoder knows. So it is exact Bayes for its own data, and E[mean_post | past] = mean_pred: no drift in expectation in any direction.
- (c) **The only systematic effect of need on the living belief is a shrink toward the need-free predictive** along directions of low decision weight. That is inattentional conservatism, sign-blind by C2(b), and zero at satiation by C2(a).
- (d) **What this changes against CK4.** CK4 kept the living target exact and let need choose only fine structure. Here need also sets the living coarse belief's *precision*, and hence how far its mean moves on one observation. The line between attention and wishful belief moves from "the target is untouched" to "the target is exact Bayes for a sign-blindly chosen channel". I judge the second line to be the one Sims's agents and the brief's motivational salience both satisfy. It is the field's claim, and CCL3 should judge it.

*Derivation.* (a) by construction (§2.2, §1.4). (b) martingale property of Bayes posteriors under a known channel; Tanaka et al.'s separation for the form. (c) the Kalman gain in direction i is K_i = SNR_i/(SNR_i + P_pred,i⁻¹), which is monotone in the chosen SNR_i and does not depend on the sign of the innovation. ∎

**Prop. C4 (the rate cap is the stored floor, derived and need-free; uniform contraction restored).** Let block b receive forecast Fisher I_b per tick of lived evidence, and let its decision metric be W_b = Σρ F_b. When the budget binds (μ_t ≥ μ > 0):
- (a) its effective evidence count is capped, n_b ≤ n_max := W_b/(μ_t I_b). When the block is read where it is learned (W_b = I_b per tick), **n_max = 1/μ_t ticks**;
- (b) the parameter row of the run's error recursion (CK6 Theorem R; CCK1 S1) contracts at least by the factor n_max/(n_max + 1) = 1/(1 + μ_t) per tick of evidence, uniformly over a still world (check C2b);
- (c) the floor is a function of the budget and the forecast metric only, with no γ, so it injects no need into parameter rows. Its stationary concentration is ν⁰ + I/(hq) or φ/μ, whichever is lower.

*Proof.* (a) From (CAP) with Λ = nI and Λ_max = W/μ. (b) The Kalman factor on a parameter direction with precision Λ ≤ Λ_max and information I is Λ/(Λ + I) ≤ Λ_max/(Λ_max + I). (c) by §1.4's restriction. ∎

*Reading.* CJ1's stored floor q⁰ was a hand-set constant; CK1 removed it and lost contraction in a still world (CCK1 S1). Here the floor returns as 1/μ_t, the price of a nat of state. It exists exactly when memory is scarce, and its size follows from how much the rest of her state is worth per nat. **The cost:** in a truly still world a law's precision stops growing at n_max, so its variance floor is ≈ 1/(n_max I). That is the rate–distortion price of holding the law, and it is visible: it appears in ℓ (CK4's load), which then has a positive floor. So curiosity can satiate only if u_E exceeds that floor (§10, weakness 3).

**Prop. C5 (the store as a Wyner–Ziv code).**
- (a) **Values are the Wyner–Ziv residual.** For a stretch x = f_θ(x_prev) + z with Gaussian z independent of the laws' prediction, Wyner–Ziv gives R(D) = ½log⁺(σ_z²/D) with no rate loss for the decoder-only side information (checked C4: 0.80 against 1.78 nats without side information; the saving is I(X; Y) = 0.97 nats). So CK5's choice of the innovation as the value is the rate-optimal one, and it is the only part of a stretch the code pays for.
- (b) **The noise floor (CCK1 m1, repaired).** Once the laws predict a stretch, its whitened innovation is ≈ 𝒩(0, I): the realisation of the process noise. Its decision weight is ρ_e × (forecast gain if re-enacted), and its directions are kept only while ρ_e·w_i·1 > θ_t. So a fully consolidated stretch's verbatim noise is kept only while her model forecasts it will be re-enacted often enough to pay for it. Erasure is then priced by the regret it costs, μ_t·(rate freed) against the posterior predictive's loss (CCK1's repair), not "at zero price".
- (c) **Keys at cue resolution.** The distortion of a key is the change in gate scores. With tolerance Σ_h and present uncertainty R_J, a key width R̄ changes the whitened score distance by the factor (Σ_h + R_J)/(Σ_h + R_J + R̄). So beyond R̄ ≈ Σ_h + R_J the distortion saturates and (WF) spends nothing. In Wyner–Ziv's words: **store nothing that the decoder's side information supplies, and nothing finer than that side information can use.**
- (d) **Consolidation is a falling rate.** As replay teaches the laws, s_{e,i} falls in every direction they learn, and the stretch's rate ½log⁺(ρws/θ) falls with it. CK5 R4's complementary-learning pattern is the rate of a conditional code whose side information improves. Nagy et al.'s semantic compression is the same statement for a learned generative model with a fixed decoder. Here the decoder is her own laws, and they keep learning.

**Prop. C6 (how much she can hold: the horizon law).** Take a stationary flow of new content per tick whose decision-weighted residual variances are {v_i}, and a read weight that falls with age a as w(a) (learned; two worked forms). Every direction of content of age a is kept iff w(a)v_i > θ, with rate ½log(w(a)v_i/θ).
- (a) **Power-law reads, w(a) = a^{−d}.** Direction i keeps detail up to the horizon A_i = (v_i/θ)^{1/d}, and the stock used is ℛ = (d/2)Σ_i A_i (check C3: 12.4807 both ways). With stock C,

  θ = [(d/(2C))·Σ_j v_j^{1/d}]^d,  A_i = (2C/d)·v_i^{1/d}/Σ_j v_j^{1/d}.

  **The horizons sum to 2C/d:** a fixed total of remembered ticks over all directions, independent of how long she has lived once the stock is full. The distortion of a kept direction grows with age as θa^d (power-law fidelity loss), and the information kept falls as ½log(A_i/a)^d (logarithmic).
- (b) **Exponential reads, w(a) = e^{−qa}.** A_i = log(v_i/θ)/q and ℛ = Σ_i qA_i²/4 (check C3b). Horizons are logarithmic in weight, and the stock grows quadratically in them.
- (c) **Need is zero-sum on memory.** An open need raises v_i on need-relevant directions through G. By (a), at fixed C every other direction's horizon shrinks by the factor Σ_j v_j^{1/d}/Σ_j v′_j^{1/d}. What she remembers longer under need, she remembers more briefly elsewhere. At satiation the factor returns to 1 for new content (C2).
- (d) **Who is never stored.** Directions with v_i < θ at age 0 are never described beyond the base layer: nothing is perceived or kept there beyond the coarse statistics.
- (e) **The price over a life.** Before the stock fills, μ_t = 0: there is no cap, no ageing, and C4's floor is absent. After it fills (at about t_fill = C/r_in ticks, with r_in the intake per tick), μ_t settles where intake balances the rate shed by ageing. Under (a), μ_∞ = 2θ ∝ C^{−d}.

**Prop. C7 (merging stored positions; the codebook's size).** Entries i, j merge iff (w_iw_j/(w_i + w_j))‖k_i − k_j‖²_W < μ_t·ΔR_{ij} (check C7). Two consequences:
- near-duplicate lived stretches (small key distance at low read weight) merge first;
- frequently read entries (large w) resist merging, so the codebook is finest where she reads most. That is the entropy-constrained quantiser's known behaviour: codewords are dense where the source density is high, here weighted by reads.

**Prop. C8 (recall reliability from the stored set; the ceiling stated separately).**
- (a) **Realised reliability.** With keys at widths R̄_ι set by (CODE), CCK1's high-probability form of CK5's (Sep) holds with D²_{ij}(L) computed in the metric (Σ_h + R_J + R̄)⁻¹: with probability ≥ 1 − δ, 1 − w_i ≤ Σ_{j≠i}(π_j/π_i)exp(−½D²_{ij} + D_{ij}√(2log(N/δ))). Recall of i is reliable once D²_{i,nn}(L) ≳ 8log(N/δ), where nn is i's nearest stored neighbour.
- (b) **The code's role.** Coarsening a key lowers D², and merging removes pairs with D² below the merge line. So the store the code leaves has its nearest-neighbour distances bounded below by the merge criterion C7: entries closer than √(μ_tΔR(w_i + w_j)/(w_iw_j)) do not coexist. That turns C7's line into a guaranteed minimum separation, and with (a) into a cue length L* at which every surviving entry is reliably recalled.
- (c) **The ceiling** (not achieved by lived stretches, cited as a bound only). By Slepian–Wolf, the cue length L at which N entries become distinguishable from key rate R_k and per-tick cue information I_1 satisfies log N ≤ R_k + L·I_1. Random binning achieves it, and lived stores will not.

**Prop. C9 (the policy code).** With π_hab learned as the marginal of p* over situations sharing f, the pair (act, habit learning) is Blahut–Arimoto for min E[𝒥 − v] + I(situation; u | f). Its fixed point is the rate-limited policy, and the habit at it is the act's marginal (check C5: marginal − habit = 9·10⁻¹⁵; eight perturbed habits all raise the objective). So the habit is the optimal default of a capacity-limited policy, derived rather than assumed. And the act's tilt from it is priced in policy nats.

---

## 4. Why the field's choices fit an internal state (inductive bias)

- **Scarcity is the premise, and she lives with one person a few hours a day (K10).** A finite state that keeps accumulating experience must drop something. Rate–distortion is the theory of what an optimal loser of information keeps. The bias it carries: keep what later decisions will regret losing, per nat. That is the brief's "what the agent needs and expects selects what it perceives, remembers and does", stated as an optimisation with one price.
- **Side information makes the laws the compressor.** What is surprising given her laws costs; what is expected is free. So memory is innovation-heavy and schema-light, as CK5's values and Nagy et al.'s semantic compression both have it. As the laws learn, memory consolidates by falling rate, with no schedule.
- **One price makes perception, memory and learning commensurable.** How precisely she sees now, how long she remembers, and how much evidence her laws hold are traded at one exchange rate. The join had three budgets (beam, store, none for blocks) with no exchange rate.
- **Graded rather than binary forgetting.** Content loses its least decision-relevant directions first and keeps a gist (the base layer and its sites), so fidelity falls continuously with age. Under (WF) this is the only shape optimal forgetting can have for Gaussian content.

---

## 5. Unity: does it enter the join without a rule or a kind?

### 5.1 The count
| What this design does | Rule added | Kind added | Why |
|---|---|---|---|
| (CODE) as the tick's projection | 0 | 0 | It is the projection's argmin (CK4's place), in Lagrangian form. Every 𝒞-member is a point of 𝒬⁺ plus a store |
| μ_t, μ^in_t, θ_t | 0 | 0 | water levels computed from the current allocation by bisection: reads |
| Living sensor (§2.2) | 0 | 0 | a likelihood choice inside the tick's condition (the living copy's temperature family, now per direction). Its dither is drawn from the existing tape |
| Precision cap (CAP) | 0 | 0 | a second instance of K3's concentration operation in the projection, at a read-determined level |
| Store allocation: ageing, coarsening, eviction, merges of positions, records | 0 | 0 | the projection applied to the store (CK4's counting), now the **only** place content leaves it |
| ρ (read weights), W | 0 | 0 | reads of the store's sites and the forward sweep |
| Commit's added read μ_t·r | 0 | 0 | a read in rule 2's condition; it only raises the bar |
| Act and habit as a code | 0 | 0 | a reading of CK1/CK4's act and CJ5's habit loss |

**2 write rules and 2 kinds of state.** The rules are (1) the tick: Bayes step, then (CODE); (2) the commit, now confined to the structure of the laws. The kinds are a point of 𝒬⁺ and the store.

**Removed or merged relative to the join:**
- CK4's two budgets (B, B_𝒮) become one stock C and one intake κ_in, traded at μ_t.
- CK5 §4's erasure by commit and CK2's record-on-erase trigger leave rule 2. With them, rule 2 no longer writes the store.
- κ_er's threshold becomes the distortion weight ω_er.
- CJ1's hand-set floor q⁰ (removed by CK1) returns derived, as 1/μ_t.

### 5.2 X6: why every exit from the store belongs in rule 1, not in the commit
CCK1 proposed the commit (R2) as the one place, so that "R1 never deletes". I place it in R1, for three reasons.
- **(i) Deletion is not a hypothesis.** The commit is a sequential test with an error rate against a null. A budgeted coarsening has no null to falsify and no false-commit error to control. Putting it in R2 would give it a test that tests nothing.
- **(ii) Deletion is graded here.** A stretch's rate falls continuously as its directions cross θ_t. Total removal is the endpoint of a continuous map, which is what the projection is.
- **(iii) The currency is already one.** R2's price F (the MDL cost of a block, (d/2)log(1 + n)) and R1's rate ℛ_b are the same nats (§1.5). So CCK1's aim, "every deletion priced in one currency", holds with deletion in R1.

The cost of this placement: R1 now writes the store's contents, not only its sites. CK4 already counted it so, and CCK3 accepted that counting (§8 of critic-CCK3.md).

### 5.3 Exceptions, named
1. **Base layers are not reduced by (CODE).** If committed causes keep accumulating, R_0 can approach C. Only rule 2's merges of causes relieve it, and C's binding then raises the commit's bar (§2.9) without forcing a merge. A full life with constant novelty needs R2 to merge causes under budget pressure, and its test has no budget term.
2. **One-step greedy encoding.** (CODE) is solved per tick from present weights, not over the life (Tanaka et al.'s multi-step program is the exact form for Gauss–Markov sources). Irreversible drops make greedy allocation suboptimal when future weights differ from present forecasts.
3. **The lower convex hull** (Prop. C1(b)): discrete lumping and merging choices make the curve non-convex, and (CODE) attains only its hull.
4. **The intake dual μ^in_t** is a second price, on a flow. A stock and a flow cannot share one price without a holding-time conversion. I keep two duals, both reads. A tighter design would price intake at μ_t times its expected holding time (Prop. C6's horizons), which removes κ_in at the cost of making perception free while the stock is empty.
5. **K4.** Under readings (ii) and (iii), every learning-side allocation uses the shadow G: store retention and refinement order (parameter rows have no G). Perception (living) may use the live G. No reading is chosen.

---

## 6. What it can do that the join cannot, and the reverse

**What the code can do that the join (CK1–CK6) cannot:**
1. **Trade perception, memory and laws at one exchange rate.** The join allocates its beam and its store separately and leaves blocks unbudgeted. Here a nat of sharp perception, a nat of an old stretch and a nat of a law's precision are compared directly.
2. **Forget gradually and by direction.** The join keeps or evicts a raw stretch whole (CK4 R6) or erases an entry by commit (CK5). Here each stretch loses its least decision-relevant directions first, keeps a gist, and follows a derived forgetting law (Prop. C6): power-law distortion with logarithmic information, and horizons that sum to a constant under power-law reads.
3. **Say how much she can hold** as a function of the innate stock: horizons, water level and price as closed forms in C (C6). The join has no capacity law for its state (CCK2's CL3 request).
4. **Restore uniform contraction on learned blocks without a hand-set floor** (C4). The join lost it (CCK1 S1).
5. **Perceive by need, not only resolve by need.** Under (§2.2), the precision with which she takes in each direction of the present follows the gated decision metric, the same direction in which hunger makes food cues salient (brief's example; an illustration, not a part). CK4's projection could only change fine structure after exact perception.
6. **Store values without their noise floor, keys only at cue resolution, and merges by a stated line** (C5, C7). This answers CCK1 m1 and gives CK5's capacity a guaranteed minimum separation from the stored set (C8(b)), not from random codebooks.
7. **Hold another as a deviation from herself,** with the size of that deviation set by the budget (§2.8).
8. **Keep the erase-or-overlay question open across every retention path with one weight** (§2.6).

**What the join can do that the code cannot:**
1. **Belief.** The code does not produce beliefs. Bayes's step, the tempered learning copies, the misfit block and the run's error bound (CK6) are the join's. (CODE) only decides what of an exact target is kept.
2. **Structure with error control.** The commit's validity (e-process under a learning null) is not a rate–distortion property. MDL comparison of codes is close in form but carries no anytime-valid error rate. The code needs rule 2 and does not replace it.
3. **Exact coarse moments in the living copy.** CK4 keeps every coarse moment of the living target exactly. The code's perception shrinks living means toward the predictive in low-weight directions (C3(d)). If that is judged to cross the attention/wishful-belief line, the code can fall back to CK4's form (sensor = identity, allocation on refinement layers only). It then loses item 5 above and keeps everything else.
4. **Early life.** Before the stock binds, μ_t = 0 and the code does nothing to the store or the laws (C6(e)). The join's allocation by fixed budgets B, B_𝒮 acts from the first tick.
5. **Rate–distortion optimality is asymptotic** (block coding over long sequences). One life's single descriptions get the operational Lagrangian, not the R(D) bound, except on Gaussian atoms where (WF) is exact per tick.

**Does it enter the join without adding a rule or a kind?** Yes (§5.1). It **replaces** four things:
- CK4's constrained (R), by its Lagrangian form with one dual;
- CK5's erasure by commit and CK2's record-on-erase trigger, by rule-1 allocation;
- κ_er's threshold, by the weight ω_er;
- the missing floor, by (CAP).

It changes one thing that critics should judge: the living copy's condition reads a need-chosen sensor (C3(d)).

---

## 7. Against existing operations, in the original

| Operation | Relation | What (CODE) does that it does not | What it does that (CODE) does not |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Softmax is Blahut–Arimoto's encoder p(c\|x) ∝ π(c)e^{−d(x,c)/T} with a uniform marginal and fixed temperature; deterministic annealing (Rose 1998) makes T the Lagrange slope | decides which keys and values exist and at what precision, by their read-weighted regret per nat; gives values as residuals with the noise floor dropped; prices memory by one budget | parallel learned projections at scale; no budget at all (KV cache grows with T) |
| **Linear attention, DeltaNet, fast weights** | a fixed-size state written by outer products: a fixed-rate code with a hand-set write rule | allocates the fixed state's rate by decision regret; a direction is overwritten exactly when its weighted variance falls below θ (a delta rule's decay is a crude, decision-blind water-filling) | O(1) parallel training; learned key and value maps |
| **S4, Mamba** | a state of fixed dimension; selective Δ_t gates what enters | intake is chosen by decision weight with a calibrated posterior (Tanaka's sensor + Kalman), not by a learned gate on the input; the state's information is priced | learned, input-dependent selection at scale; no probabilistic semantics needed |
| **Memory networks, NTM, DNC** | content-addressed memory with learned writes; DNC's usage-based freeing | freeing is graded and priced (rate per direction), merges by Lloyd's condition, keys at cue resolution | differentiable end-to-end learning of read and write maps |
| **Modern Hopfield networks** (Ramsauer et al. 2021) | storage of patterns with exponential capacity for random patterns | a stored set with a guaranteed minimum separation (C8(b)) and capacity tied to the stock C; patterns are residuals | one-step retrieval with a closed-form energy |
| **Predictive coding; attention as precision** (Feldman and Friston 2010) | attention raises the precision of prediction errors | the precision increase is a rate–distortion sensor choice: exact Bayes for its own channel, sign-blind, gated to zero at satiation, and kept out of learning | a single neural message-passing scheme |
| **Active inference** | epistemic value; precision as attention | information is priced by a budget, not valued unboundedly; the act's KL to habit is read as a policy rate (C9) | one free-energy objective for perception and action |
| **Information bottleneck** (Tishby et al. 1999) | min I(X;T) − βI(T;Y) | decoder side information (laws, cue), a decision distortion rather than I(T;Y), a sequential stock, and gating by need | a distortion that emerges from p(x, y) with no model of the decision |
| **β-VAE semantic compression** (Nagy et al. 2020) | memory as L = D + βR under a generative model; forgetting by rising β | one model across rates (successive refinement), task relevance in the distortion (their open item), β as the dual of an innate stock, a decoder that keeps learning | trained latent spaces on real data |
| **Rational inattention** (Sims 2003; Matějka–McKay 2015) | capacity on I(state; signal); logit with marginal weights | memory and laws in the same code; need-gated distortion with exact satiation; the habit as the RI default | closed-form equilibria; economic data |
| **Sequential rate–distortion / minimum-information LQG** (Tatikonda; Tanaka et al. 2017) | sensor + Kalman filter is optimal; a log-det SDP | non-Gaussian atoms (mixtures, stores, structure) priced in the same nats; need-gated weights; a store | exact multi-step optimality on Gauss–Markov sources |
| **ECVQ** (Chou, Lookabaugh and Gray 1989) | assignment by d + λ·(−log π); codebook pruning | the codebook is lived stretches with recall semantics; the gate stays a posterior | — |
| **CK4** | its (R) is (CODE)'s constrained form (C1(b)) | one price; store, perception and laws in one trade; graded forgetting; floor derived | exact living coarse moments (§6, reverse 3) |

**What I believe is new.**
- One Lagrangian code over a learning agent's whole state (fast belief, laws, episodic store, superseded records, models of others), with the agent's own decision regrets as distortion, gated exactly to zero by satiation, and its own laws as decoder side information.
- The rate cap on learned blocks as a derived, need-free learning-rate floor (C4).
- The horizon law under a fixed stock (C6).
- The guaranteed minimum separation of a priced store (C8(b)).
- Precedents for each ingredient are cited above. I know of none that joins them with need gating and satiation.

---

## 8. Expressivity, learning, cost

- **What it can represent.** Nothing new in kind is held: the atoms are the join's. What changes is **which** of the join's representable states she occupies: a state whose resolution is a function of her decision geometry and her history of needs. Two runs with the same life and different needs hold different memories (different directions kept, different horizons) and perceive differently, with the same laws. That is a large space of emergent differences in memory and salience, none named.
- **Effective dimensionality.** At water level θ the state's dimension is the count of directions with v_i > θ. It is set by the budget and the decision geometry, not by a parameter count. A low-capacity ablation (small C) holds few directions and short horizons (C6). That is the brief's "behaviour a low-dimensional version cannot produce", stated as a derived prediction (§11).
- **Learning.** Nothing in (CODE) is learned by gradient: θ, μ and the allocations are solved per tick. What is learned elsewhere and read here: the laws (W's forecast part), the read weights ρ (the gate's blocks and the rows), and the habit. The learning signal for ρ is the join's (recall evidence), so the code's weights improve as she lives.
- **Stability.** C4 gives the parameter rows uniform contraction once the stock binds. Ageing is monotone per atom. μ_t is monotone in the stock's fill. The greedy encoding cannot oscillate because rate only falls per atom until new content arrives.
- **Cost.** Per tick: the eigen-decomposition of W^{1/2}Σ_cW^{1/2} per atom touched (the fast state's items: O(d_h³); blocks: done by K3 anyway), a bisection for θ (O(log(1/ε)) evaluations of Σ r_i), and for the store an incremental update. Only atoms whose ρ changed or that crossed θ need re-encoding, so stored stretches are revisited at the rate their read weights change. The merge test is local to nearest neighbours in key space (CK5's index).

---

## 9. Room for the operator's switches (neutral reading; none decided)

- **Erasing or overlaying:** ω_er ∈ [0, ∞] (§2.6). It reaches block versions, merged causes, superseded children and stored windows alike. The operation's default line (ω_er = 1, priced by forecast reads) is derived, not chosen.
- **May need-driven content be remembered (the memory form of "may need-driven acts be remembered as her acts?"):** ϑ_R, an exponent on G in the store's weights only. Perception is unaffected. C2(c) states what outlives satiation at each setting.
- **`mourn.drains`, per copy:** whether a copy's content's read weight ρ includes her model's forecast of his presence. If it does, his content ages like any content she forecasts reading less. If it is held, it does not. The place is the read weight; form and rate stay at the switch.
- **Guests' templates (CCK3 CK5-S1):** whether unenrolled instances' identity atoms get a read weight at all. Weight 0 means company without a seat, and no template is stored.
- **L25, `play.his_response`, `seek.forecast` (information clause):** whether his response blocks and his observed channels enter G and the load ℓ. With his channels in G, need sharpens perception of his face where her decisions depend on it. That is conditioning (K4b), not scoring. The place is G's scope.
- **K4 readings:** §5.3 item 5.
- **`ache.ages`, `detach`, `letgo.operator`, `hostile.binds`, `bond.any`:** untouched; their places are CK1's and CK4's.

---

## 10. Failure modes and weaknesses (weakest first)

1. **Weakest: the read weights are forecasts, and drops are irreversible.** What is kept depends on ρ_a(τ), her model's forecast of when content will be read. A wrong forecast drops content for good, and a well-learned ρ needs the very content it may have dropped. The horizon law (C6) depends on ρ's shape with age, which is learned, not set. If her early ρ is badly wrong, early memory is shaped by a bad forecast. *Partial guard:* sites (booked information) are never dropped, so the laws keep what they learned. Only re-refinement and recall of the dropped directions are lost.
2. **One-step greedy encoding** (§5.3 item 2). Tanaka et al.'s exact multi-step program is not used. The greedy code can drop in one tick what it would have wanted at the next.
3. **The cap's cost to curiosity.** Under (CAP) a law's precision stops growing, so CK4's load ℓ has a floor ℓ_min(μ). If u_E < ℓ_min, curiosity never satiates while the stock binds. *Repair (structural):* compute ℓ on the uncapped evidence count (the information her lived occupancy could give), or require u_E ≥ ℓ_min(μ_∞), stated as an innate relation between the two budgets. I prefer the first, because the load should measure what living could still teach, not what the budget lets her keep.
4. **Non-convexity** (§5.3 item 3) and non-Gaussian atoms. (WF) is exact only on Gaussian atoms. For Dirichlet, Gamma and mixture refinement it is the second-order form.
5. **The living copy's moments move** (C3(d)). Sign-blind and calibrated, but a change against CK4's exact conservation. Fallback stated in §6.
6. **Base-layer growth** needs rule 2's merges, which have no budget term (§5.3 item 1).
7. **The intake price is a second dual** (§5.3 item 4).

---

## 11. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change (from the equations) |
|---|---|
| Set G ≡ 0 everywhere (need out of the code) | perception's sensor and memory horizons become need-free. With an open need, need-relevant directions are perceived and kept no better than others (C2, C6(c)). Satiated behaviour is unchanged |
| Halve C | water level rises by 2^d under power-law reads (C6(a)), every horizon halves, and the parameter floor 1/μ rises. Laws hold less evidence, so they adapt faster and are noisier |
| Remove side information (code stretches raw, not as innovations) | rate per stretch rises by I(X; laws' prediction) (C5(a)). At fixed C, horizons shorten by that factor. Consolidation by learning disappears |
| Keys at full precision | no change in recall (C5(c)) and shorter value horizons (the rate moves to keys). This is a falsifiable no-effect prediction for the recall side |
| Remove (CAP) | in a still world the parameter rows stop contracting (CCK1 S1), and the run's error bound fails on learned blocks |
| ω_er = 0 versus ∞ | erase versus overlay on all four retention paths at once (§2.6) |
| Identity sensor (CK4's form) | need no longer sharpens perception (§6 item 5). Memory and laws are unchanged |

---

## 12. Checks run (/tmp/claude-0/cl2/checks.py, c5.py; equations only)

| Check | What | Result |
|---|---|---|
| C1 | slope of the reverse water-filling curve | dD/dR = −1.0000 at θ = 0.5 (−2θ) |
| C1b | per-direction Lagrangian minimiser | d* = min(v, μ/2) for five v (numerical argmin agrees to 4 decimals) |
| C2 | precision cap Σ* = clip(μ/W, Σ_exact, Σ⁰) | 0.2000 numerical = 0.2000 predicted |
| C2b | contraction factor with n_max | 0.87719 = 1 − 1/(n + 1) |
| C3 | power-law horizon stock ℛ = (d/2)ΣA_i | 12.48067 numerical = 12.48067 closed form |
| C3b | exponential-read stock Σ qA²/4 | 42.5775 = 42.5775 |
| C4 | Wyner–Ziv Gaussian rate and saving | 0.805 vs 1.778 nats; saving 0.973 = I(X; Y) |
| C5 | Blahut–Arimoto policy: habit = marginal at the fixed point | ‖marginal − habit‖ = 9·10⁻¹⁵; eight perturbed habits raise the objective by 0.0003–0.0046 |
| C6 | entropy-constrained quantiser encoder = gate argmax | equal |
| C7 | Lloyd merge distortion w_iw_j/(w_i + w_j)‖Δ‖² | 0.9375 = 0.9375 |

---

## 13. Sources

Read this round:
- Tanaka, Kim, Parrilo and Mitter 2017, IEEE TAC 62(4) (arXiv 1411.7632; formulation, Theorem 1).
- Nagy, Török and Orbán 2020, PLoS Comput. Biol. 16(10):e1008367 (PMC7591090; first 100k characters).
- Tishby, Pereira and Bialek 1999 (arXiv physics/0004057; abstract).
- Wyner and Ziv 1976, via TU Berlin's information-theory notes, ch. 6.5, and Rebollo-Monedero and Girod 2005.
- Matějka and McKay 2015, AER 105(1) (abstract and working-paper excerpts).
- Lai and Gershman 2021 and Lai and Gershman 2024 (secondary excerpts).

From prior reading: as listed in the header.

Repository: round CK's six designs and three critiques as listed in the header; report.md (summary, Report 87, open questions); brief.md; constraints.md; problem-core-operation.md; problem-internal-state-v2.md.
