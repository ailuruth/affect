# CP3: The identified lived chart. Perception is one learned bijection per channel group, a block of the carried point, conditioned by one change-of-variables site under the tick's own predictive. A declared sensor floor makes that site a bounded density on every channel, manifold channels included. The chart is identified in three steps that use the tick's own law, not a borrowed theorem: the Gaussian predictive with varying means makes any two equally good charts affine to each other on the tracked block and separates the residual; the lag structure identifies the white innovation; and the committed precision splits across configurations reduce the affine map to signed permutations and scalings within profile classes, which the gauge fixes. Graph and chart are learned together: every structural hypothesis is tested against the whole credible set of charts and can be removed at the same price. Only another party's productions are chart sites. 2 write rules, 2 kinds of state

Designer CP3, round CP (deepening), 2026-12-14. Slot (00-brief.md, CP3 row): *the lived chart made well posed and identified; deepens CO3. A declared noise floor on manifold channels; the identification argument re-derived for the tick's own (non-diagonal) predictive; the residual block's gauge; chart and graph learned jointly so that the sparsity argument is not circular; only other parties' words as sites of the words chart; what each K4 reading costs after the repairs; credit to LEAP, TDRL, NCTRL and BISCUIT.*

**What I read.**
- Binding: round CP's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9's carried constraint); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K7, K9, K13).
- report.md: the summary, Report 91 and the open-questions list.
- Round CO: CO3 in full (the parent); CO6 §§0–6 (the host: grammar, carried filters, gates, the sensor, the condition step, the source clause, the count); CO4 §§0–1 (where the tail operation acts; its narrowing of CL5 §3.3); critic-CCO1.md (§2 Z1–Z8, §5, §§9–11), critic-CCO2.md (§1, §4, §8, §10), critic-CCO3.md (§4, §§8–10, §13).
- Round CM: CM5 (the cut read, δ^pop, Prop. D5, its K4 table), as far as the K4 costs touch it.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Five equation checks (C1–C5, §12) are in /tmp/claude-0/cp3/checks.py, with output in checks.out. Each checks one closed form; none is a model of her.

**Independence.** I read no other round-CP design.

---

## 0. The operation in one paragraph

Each channel group c (face features, voice prosody, the frozen text encoder's output, the innate body read, scene features: whatever the box's sensors deliver) reaches the tick as o_{c,t} in a bounded box 𝒪_c ⊂ ℝ^{m_c}. The **chart** is a learned C¹ bijection

  z_{c,t} = g_{φ_c}(o_{c,t}) = (z^{tr}_{c,t}, z^{res}_{c,t}) ∈ ℝ^{d_c} × ℝ^{m_c − d_c},  φ_c a block of the carried point q_t.

It is conditioned by rule 1's one generalised-Bayes step through one site, the **chart site**. The site is the negative log density of the sensed feature under the tick's own switching predictive, pulled back through the chart, with a **declared sensor floor** Σ^{fl}_c pushed through the chart's Jacobian:

  ℓ^χ_{c,t}(φ) = − log Σ_J w⁻_{J,t} 𝒩( g_φ(o_{c,t}) ; (ẑ_{c,J,t}, 0) , C_{c,J,t}(φ) ) − log |det G_φ(o_{c,t})|,
  C_{c,J,t}(φ) = blockdiag( S_{c,J,t}, I_{m_c−d_c} ) + G_φ Σ^{fl}_c G_φᵀ,  G_φ = ∂_o g_φ(o_{c,t}),
  ẑ_{c,J,t} = H_{c,J} m⁻_{J,t} + Σ_{ℓ≥1} B_{c,J,ℓ} ψ(u_{t−ℓ}),  S_{c,J,t} = H_{c,J} P⁻_{J,t} H_{c,J}ᵀ + R_{c,J},  R_{c,J} diagonal.   (CH′)

It enters (GB) as a learning-copy world site with the join's one predictable weight, and only where the producer of o_{c,t} admits it:

  p_t ∝ q⁻_t · exp( − Σ_{typed sites} w_site·loss_site − a_{c,t} η_χ m̂²_t ℓ^χ_{c,t}(φ) ),  a_{c,t} = 1[ no Claude-sourced value is a source of o_{c,t} ].   (GB^χ)

**In words.** She perceives in the coordinates in which her own state's law is least wrong. The fit is a density on the raw features, so the chart cannot win by shrinking the world, and with the floor it cannot win by stretching a direction the data never fill. Only what another party produced, or what her own plant produced from her own draws, can teach the chart.

**What changed from CO3, in one line each.**
1. **Well posed (§3.1).** The floor makes the site bounded below on every channel, so the chart's posterior is proper and its mode exists, including on her self-view under today's noiseless render. The floor is the box's sensor resolution under every plant row, so it agrees with CO6's source clause (CCO1 S1, Z5).
2. **Identified by the tick's own law (§3.2).** A three-step argument replaces the iVAE citation whose premise the tick does not meet (CCO1 S2): affine from the Gaussian predictive with any covariance; the white innovation identified from lags; signed permutation and scale from committed precision splits. Where the splits do not separate two coordinates, they form a **profile class** with a rotation group of its own, typed as such (CCO2 S2's point, generalised).
3. **The residual is typed unidentified (§2.4).** Nothing is stored in residual coordinates. A promotion enters already identified, or into a typed class (CCO2 S2).
4. **Graph and chart jointly (§2.6, §3.4).** Every structural hypothesis is tested against the chart's credible set (a composite null inside the commit's existing nuisance infimum), and every committed edit carries a removal hypothesis at the same price. Sparsity is no longer an identification source by assumption; it enters only through a stated, non-circular edit (CCO1 S3, CCO2 S3).
5. **Provenance of sites (§2.3).** The words chart reads only another party's words. Her echo is a site only where its plant input carries no Claude-sourced value (CCO3 S1, extended).
6. **Placement with the tail operation (§2.7).** Chart, then the tail operation on the exact copies' innovation in chart coordinates, then condition. The chart's influence per observation is bounded (CCO2 §8.1(3), CCO3 m2).

**The one-line form** (inside the join's tick, CO6 (O⁴)):

  X_{t+1} = ( C_t ∘ Rel_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧^{m̂}_h ∘ 𝒯_t ∘ 𝒴_t[γ_t] ∘ 𝒳_{φ̄_t} )(X_t ; o_{t+1}),  𝒳_φ(o) := g_φ(o),   (O^χ′)

with φ̄_t the chart's predictable posterior mean (read before the step, like every lagged read of the join), 𝒯_t the tail operation of the exact copies (CO4, as round CP repairs it) acting on innovations in chart coordinates, and (CH′) inside (GB^χ).

**Count (§6): 2 write rules, 2 kinds of state.** Exceptions: 8 with the identifiability conditions folded into B1; 9 with them apart (B4); 10 if the CL5 §3.3 narrowing, shared with the tail operation, is also counted apart.

---

## 0.1 Objection ledger: every serious objection the three CO critics raised against CO3

| Critic | Objection | Answer or repair | Where |
|---|---|---|---|
| CCO1 S1 | Under the noiseless render the self-view lies on a manifold; the flow's likelihood is unbounded (Q6), so "every maximiser" does not exist | **Repaired.** A declared floor Σ^fl_c in o-space, pushed through the chart's Jacobian into the site's covariance. The site is bounded below by ½ log det Σ^fl + const for every φ (Prop. W; check C1: the unbounded −2316 → +6895 becomes bounded near 4154). The posterior is proper and its mode exists. The floor is the sensor's resolution, the same box constant under every plant row, so it meets CO6's "habit spread only" row (Z5) | §2.2, §3.1 |
| CCO1 S2 | C4 assumes a diagonal conditional innovation; the tick's predictive covariance S = HP⁻Hᵀ + R is not diagonal | **Re-derived without iVAE.** Step I1: two charts with equal o-likelihood are affine on the tracked block for any S, if the predicted means span the tracked space (the difference of two log predictives is affine in the other chart's coordinate only if the map is affine; check C3). Step I2: R_J is identified as the white, state-independent part from lag covariances (check C5). Step I3: diagonal R_J with committed splits gives signed permutation × diagonal within profile classes (check C2) | §3.2 |
| CCO1 S3; CCO2 S3 | C5 is circular: "no false edge" holds in the current chart, not the identifying one; artefact edges then lock the chart | **Repaired in two parts, and C5 narrowed.** (a) The chart's credible set is one more nuisance coordinate of the commit's infimum, so an edge commits only if present in every chart the evidence allows. (b) Every committed edit has a removal hypothesis at the same price. Identification no longer rests on sparsity (§3.2 uses likelihood and draws); within an unidentified profile class only class-level edges exist, so sparsity cannot act there by assumption. Lachapelle's route is kept as one explicit, non-circular edit (class rotation with support), whose evidence grows like ½Δk·log n | §2.6, §3.4 |
| CCO2 S1 | LEAP, TDRL, NCTRL and BISCUIT uncited; C4 placed against the wrong neighbours | **Credited and placed.** NCTRL is the identification of a nonlinear mixture under unknown regimes inferred as a Markov process: exactly the hidden-index premise of I1. TDRL and LEAP: time-delayed latent processes with nonstationary noise and sparse transitions. BISCUIT: identification from an agent's interactions, the source of the draw route (Prop. D) even without switching. Novelty is narrowed to §7's list | §3.2, §3.3, §7 |
| CCO2 S2 | Prop. C6(b)'s finite group fails on the residual block: its static Gaussian law is invariant under an infinite-dimensional group | **Repaired and generalised.** The residual is typed unidentified: nothing is stored or keyed in residual coordinates; it carries a density only. I1 shows that the residual group acts fibrewise on the residual alone and can never mix with tracked coordinates (check C4). A promotion enters the tracked block only together with an edge that raises the rank of mean variation, and with its own split or into a typed profile class. The same typing applies to tracked coordinates whose precision profiles coincide: a profile class with its own rotation group O(k), handled by class-level edges and a horizontal gauge | §2.4, §2.5, §3.5 |
| CCO3 S1 | The words chart learns from her own words heard back, Claude's drafts, which the return typing forbids | **Repaired by a provenance indicator** a_{c,t} on the site. Her words are the chart's argument when they are read, and forward inputs of laws, never its observation. Extended to the echo: her voice heard back has Claude's words among its sources, so it is a site only where its plant input carries no Claude-sourced value; a second row, scoping the return typing to admit it as a plant site with the words as a forward regressor, is recorded and not adopted | §2.3 |

**Minor objections.**
- **CCO1 m1 (the gauge moves with configuration weights):** the scale gauge now reads no weights: the geometric mean over committed configurations of R_{J,ii} is 1 (§2.5).
- **CCO1 m2 (which variance):** the gauge is on R_J, the identified object (I2), not on S_J.
- **CCO1 m3 (blocks under a chart change):** the blocks are the projected cache of the store's sites (CO6 §1.4), so a chart change co-transports them by rebuilding from transported sites; the first-order co-transform is the cache update and its remainder is in A1 (§2.8).
- **CCO1 m4 (C3(c) needs the design's support):** stated: identification of the anchored block holds on the support of her emitted commands, which the floor's clip leaves the command range up to Y (Prop. D).
- **CCO2 m1 (JEPA framing):** the comparison is kept (Prop. X(b)); the novelty wording is dropped. That flows give exact likelihoods and so cannot collapse is standard.
- **CCO2 m2:** the distal teacher (Jordan and Rumelhart 1992) is credited for the anchored block (Prop. D).
- **CCO3 m1 (CL5 §3.3):** narrowed once, beside the tail operation's narrowing, with its reason: a bijection changes coordinates, not information (Prop. C1 of CO3, kept). Counted on the same line (§6).
- **CCO3 m2 (tails and opening):** order fixed; the chart owns the bulk and the tail operation owns the excess (Prop. T).
- **CCO3 m3 (the placeholder render's narrow image):** a coverage read, computed from the residual block, reported beside Principle 8 (§4.2).
- **CCO3 m4 (cross-modal coordinates):** cross-group innovation edges (committed off-diagonal entries of R between channel groups) instead of merged charts; identification within groups is untouched because the charts stay per group (§2.6).

---

## 1. Objects

| Object | Space / shape | Kind | Note |
|---|---|---|---|
| o_{c,t} | 𝒪_c = Π_i [r^lo_{c,i}, r^hi_{c,i}] | input | box sensors, ranges and floors (K7) |
| σ_c | 𝒪_c → ℝ^{m_c}, per-coordinate logit with censoring at floors | box | a coordinate at its bound contributes its mass, not its density |
| Σ^{fl}_c | m_c × m_c diagonal, positive | box constant | the sensor's resolution (§2.2); not learned, not population material |
| g_φ = h_φ ∘ σ_c | bijection ℝ^{m_c} → ℝ^{m_c} | φ a block of q (kind i) | h_φ: L coupling layers with bounded scale outputs and closed-form log-determinant |
| z = (z^{tr}, z^{res}) | ℝ^{d_c} × ℝ^{m_c−d_c} | read | d_c and the split are rule-2 decisions |
| H_{c,J}, B_{c,J,ℓ}, A_J | as in the join | blocks | supports committed by rule 2; now also tested against the chart's credible set |
| R_{c,J} | d_c × d_c diagonal; plus committed cross-group entries | block | diagonal within a group is structural (§2.5); cross-group entries are hypotheses |
| profile classes 𝒦_c | a partition of the tracked coordinates | read of the committed split pattern | singletons are identified; a class of size k carries O(k) (§3.2, I3) |
| q(φ_c) | Gaussian, Kronecker-factored Gauss–Newton precision | inside q | its width enters perception (§2.2) and the commit's nuisance (§2.6) |
| v_s | an integer per stored site | store entry field | the chart version of the write (§2.8) |

**Why a bijection, why per group.** A bijection loses nothing (CO3's Prop. C1, kept: conditioning on z is conditioning on o; every KL between laws of o is chart-invariant). Per-group charts keep every chart change block-diagonal across groups, so identification is a per-group question (§3.2), and her self-view's anchor cannot be mixed with another group's coordinates.

---

## 2. The operation

### 2.1 The chart family and its prior
- h_φ = L_K ∘ ⋯ ∘ L_1, affine or monotone-spline coupling layers over a fixed alternating partition (Dinh, Sohl-Dickstein and Bengio 2017; Durkan et al. 2019). Scale outputs pass through a bounded squashing, so log|det ∂h| and ∂_φ log|det ∂h| are bounded on the box.
- Prior p₀(φ): Gaussian at the identity map on σ_c's coordinates, width σ_φ. At birth she perceives in her sensors' own standardised coordinates. No population material enters it (CO6's source clause).
- Residual density: standard Gaussian. A flexible chart can bring any residual marginal to it, so this is a choice of coordinates, not a restriction of the model (structural, §10).

### 2.2 The floor
**Statement.** The model of the sensed feature is o = g_φ⁻¹(z) + n, with n ~ 𝒩(0, Σ^fl_c) independent of everything, declared. (CH′) is its local-linear form: the floor enters chart coordinates as G_φΣ^flG_φᵀ. The same form already carries the chart's own parameter uncertainty on the living copy:

  C^{eff}_{c,J,t} = C_{c,J,t}(φ̄_t) + J^φ_t Σ_{φ,t} J^{φᵀ}_t,  J^φ_t = ∂_φ g_φ(o_t) at φ̄_t.   (U^χ′)

So every uncertainty about where a sensed feature sits, whether from the sensor or from her not yet knowing her chart, reaches perception as one Jacobian-pushed covariance. Where either is wide, what she perceives counts for less.

**What the floor is.** The sensor's resolution: the spread of the extractor's output over repeated renders of one held command on her own render, floored below by the numerical precision at which feature streams are kept (Principle 7). It is measured on the box, with no partner, no population and no label. It exists under every plant row:
- **noiseless rendered plant, no noise stage declared** (CO6's "habit spread only" row): the floor is the only source of spread on the self-view, and it suffices (Prop. W);
- **declared noise stage** (Σ^pop_𝔓, its draw on the tape): the draw is known, so the self-view is still deterministic given the tape; the floor is still what makes the site bounded;
- **plant with its own noise** (S4's muscle model): the learned noise block Σ_𝔓(u) adds to the floor in the self-view's law.

This answers Z5: the self-view's floor never comes from population material.

### 2.3 Which observations are sites (provenance)
a_{c,t} = 1 exactly when no Claude-sourced value is among the direct sources of o_{c,t}. In the join's grammar (CO6 §1.2):
- another party's face, voice and words: produced by that party; sites (subject to the K4 reading, §4);
- her self-view: the plant's output under her tape draws; a site (an interventional site, as the grammar already admits);
- her body read, the scene: sites;
- **her own words heard back**: Claude's drafts under her composition and draft choice; **never a site**. When they are read, they pass through the words chart as its argument and enter laws as forward inputs (R1′), as before;
- **her voice heard back (the echo)**: the plant renders her voice command and Claude's words, so the echo has a Claude-sourced value among its sources. **Reference row:** a site only on frames whose plant input carries no Claude-sourced value. **Recorded row, not adopted:** a scoping sentence in the return typing admitting a plant output whose Claude-sourced part enters only as a forward regressor of the plant's law. The reference row may leave the prosody chart with no admissible self-side sites; the cost is stated in §4.

So the words chart is learned from other parties' words only, under every reading where those are admissible. Claude never shapes the coordinates of the layer below it as data (Principle 4's one-way clause).

### 2.4 The residual, typed
- Residual coordinates carry the standard density and nothing else. **No site, key, value or read of the store is written in residual coordinates.** Within retention, replay recomputes them from the held feature stream; after retention they are not kept.
- The group that leaves the residual's law invariant acts fibrewise, z^res ↦ ψ_{z^tr}(z^res), and never changes z^tr (§3.2, I1(c)). Its drift is therefore invisible to everything the join stores or reads.
- **Promotion** of a direction from the residual into the tracked block is one composite rule-2 hypothesis: the new coordinate, at least one edge into it (A or B) that raises the rank of the tracked block's mean variation (condition (M) of I1), and either its own split of R across configurations or membership of a stated profile class. A promoted coordinate therefore enters identified up to I3's group. The null (static residual) is invariant on the residual orbit, so the null is simple there and needs no infimum.
- **Demotion**: a tracked coordinate with no committed edge leaves (M) and is demoted at the same price.

### 2.5 The gauge
After I1–I3 the identified class on the tracked block is: signed permutations × positive scalings on singleton profile classes, and O(k) × scaling on a class of size k. The gauge fixes the continuous part:
- **anchored coordinates** (what her draws move on her self-view): the coordinate is the command coordinate, T = I (Prop. D);
- **scale:** for every other tracked coordinate, Π_{J∈𝒥_com} R_{J,ii}^{1/|𝒥_com|} = 1, the geometric mean over the committed configurations. It reads no configuration weight and no need (CCO1 m1, m2);
- **offset:** emission and residual intercepts are structurally zero, so an offset in the chart is not absorbed by any block and is identified by the data. Where a unit-root mode of the fast layer reaches the channel, its level is fixed by that mode's prior mean, which is the join's existing initial condition;
- **within a class of size k:** horizontal updates. The chart's Gauss–Newton step is projected off the tangent of the class's rotations, Δφ ← Δφ − Π_{so(k)}Δφ, with the projection taken in the Fisher metric of the chart's posterior. Along an exactly flat orbit the likelihood gradient is exactly zero, so this projection removes only the learner's numerical leakage and keeps the class at the rotation nearest the prior (a Procrustes choice to the identity). This is a convention, stated as one; it is fixed by the prior and cannot drift (Prop. S).

Signs and permutations are discrete relabellings and cannot drift continuously. **No coordinate is named or read by meaning** (K13).

### 2.6 What rule 2 decides about the chart, and how graph and chart are learned together
**Hypotheses** (each a rule-2 edit c, tested by bets on local-proper-score differences against the fixed price F_c/ρ_c, CO6 §3):
1. an edge of B_{c,J,ℓ} or A_J between **singleton** coordinates;
2. a **class edge**: a draw direction, or a state coordinate, reaching a profile class as a whole (its block of B or A restricted to the class, full rank or zero). Within a class of size k ≥ 2 no single-coordinate edge exists: any one coordinate's edge can be rotated away inside the class, so it is not a fact about her life;
3. a **split**: R_{J,ii} differs across configurations;
4. a **promotion** or **demotion** (§2.4);
5. a **cross-group innovation edge**: a committed off-diagonal entry of R_J between two channel groups (CCO3 m4). Because charts are per group, a chart change is block-diagonal across groups, so these entries never enter I3, and identification within each group is untouched. Shared instantaneous news across groups is represented here, not by merging charts;
6. **removal** of any committed edit of kinds 1–5, at the same price;
7. **class rotation with support** (the sparsity route, optional; §3.4).

**The composite null over charts.** The chart enters every test of kinds 1–6 as one more nuisance coordinate of the commit's existing infimum:

  E_t(c) = inf_{n∈𝒩(c)} inf_{φ∈𝒞^φ_t} inf_{θ∈C^n_a} Π_s (1 + λ_s X_s(n, φ, θ; c)),   (E^χ)

with X_s the difference of the local proper score in chart φ's coordinates and 𝒞^φ_t the chart's credible set: in practice φ̄_t and K_φ draws from q(φ_c), read before the window. Each chart in the set is predictable, so CO3's Prop. C2(b) (a proper score composed with a predictable bijection stays proper) applies to each member. An edit commits only if it wins under every chart the evidence allows.

**Order of learning in one window.** Rule 1 updates φ at window close by Gauss–Newton on (CH′), with the committed supports of the blocks; rule 2 then tests edits under (E^χ). The chart is identified by likelihood and draws (§3.2–3.3), not by the graph; the graph is then tested against the chart's remaining uncertainty. Nothing in the loop needs the graph to be right before the chart can move, or the chart to be right before a committed edge is valid.

### 2.7 Placement with the tail operation
- **Order:** chart, then the tail operation on the exact copies' whitened innovation in chart coordinates, then condition. A new regime that an old chart compresses still raises exceedances in chart coordinates, so the calibration level opens and the change registers.
- **The chart's site is a learning-copy site** and carries the join's m̂ (redescending, read on the whitened tracked innovation in chart coordinates). It is not transported by the tail operation, which acts on exact copies only. So the division is: **the chart owns the bulk, the tail operation owns the excess.** One extreme moves φ by a bounded amount (Prop. T), and the chart cannot learn a heavy tail away until the join's misfit tilt has committed it.

### 2.8 The store under a moving chart
- Sites and keys are Gaussian statistics on tracked coordinates in the chart of their write, tagged v_s.
- Within retention, replay re-expresses the held feature stream in the current chart: exact.
- After retention, a consolidated site is transported lazily on read:

  (μ, Σ) ↦ (G_v μ + b_v, G_v Σ G_vᵀ),  G_v = ∂_{z^{tr}}( g^{tr}_{φ̄_t} ∘ g⁻¹_{φ̄_v} )|_{μ},   (Tr)

  exact for affine chart changes, which after identification is all of the change apart from convergence error (Prop. S).
- **Co-transport of blocks (CCO1 m3).** H, B and R are written in chart coordinates. The parameter half of q is a projected cache of the store's sites (CO6 §1.4), so a chart change rebuilds the cache from transported sites; to first order this is H ↦ G H, B ↦ G B, R ↦ Π_diag(G R Gᵀ) on each group, with uncommitted entries projected to zero. The projection is inside rule 1; its remainder is in A1. A committed edit keeps its labels; after identification, G is a signed permutation times a diagonal on singletons, which preserves supports.

### 2.9 Reading the other through her own chart (Principle 3)
Her self-view and another's face pass through one sensor and so through one chart g_{φ_face}; the same holds for voice where an echo site exists. On her self-view the chart is anchored by her draws (Prop. D). Another's face is read as z^F = g_{φ̄}(o^F), then by CM5's cut read in those coordinates, with M_T = I on the anchored block. Under the strict K4 readings φ_face is learned from her self-view only, typed {U, ⊥}; the read is a lift and keeps type D (§4).

### 2.10 Iteration over time and replay
Per tick: (O^χ′). The chart's sites accumulate in the window; at window close Gauss–Newton updates q(φ), with gradients through the differentiable Kalman recursion within the window and truncated at its boundary (A1). Then rule 2 under (E^χ). Replay is the tick on stored data under the replay handler, re-expressed or transported per §2.8.

---

## 3. Propositions

### 3.1 Prop. W (the site is a bounded density; the chart's posterior is proper)
For every φ and every o in the box, with C = blockdiag(S, I) + GΣ^flGᵀ ⪰ GΣ^flGᵀ:

  ℓ^χ(φ) ≥ ½ log det C − log|det G| + (m/2) log 2π ≥ ½ log det(GΣ^flGᵀ) − log|det G| + const = ½ log det Σ^fl + (m/2) log 2π.

(The mixture over J is bounded the same way, termwise.) So the site is bounded below by a constant that depends only on the floor.
- **(a)** With the Gaussian prior p₀(φ), the chart's posterior is proper, and since the site is continuous in φ and the prior coercive, its mode exists. CCO1's "every maximiser" now refers to an existing object.
- **(b) On a manifold channel** (her self-view under a noiseless render), a direction normal to the render's image can be stretched by 1/ε, but the floor term grows with it: the per-observation loss along that direction is ½ log(ε² + σ²_fl) + const, which tends to the finite value log σ_fl as ε → 0. The supremum is finite and approached by charts that flatten the normal direction; the prior keeps the mode at finite ε. Check C1: without the floor the log-likelihood is −1838, +7373, +16583 at 1/ε = 1, 10², 10⁴; with a floor of 0.05 it is −1840, +4114, +4154, bounded by 2000·(−½ log 2π − log 0.05) ≈ 4154.
- **(c) What the floor costs.** Identification on a manifold channel holds up to O(σ_fl) (Prop. D), and the linearisation of the convolution model in (CH′) is booked in A1. The exact model o = g⁻¹(z) + n is a proper density bounded above by 𝒩(0; 0, Σ^fl).

*Derivation.* ½ log det(GΣ^flGᵀ) = log|det G| + ½ log det Σ^fl for square G; the quadratic term is nonnegative. ∎ This is the standard cure for manifold overfitting (Loaiza-Ganem et al. 2022 name the failure and prove degenerate optima without it); here the noise is declared from the box, so the cure adds no fitted constant.

### 3.2 Prop. I (identification by the tick's own law)
**Setting.** Two charts g, g′ of one channel group, each with its own blocks, give the same o-likelihood for every history. Write h = g′ ∘ g⁻¹ (z ↦ w). The floor is declared, so by deconvolution (Gaussian noise of known law has a nowhere-vanishing characteristic function; the first step of Khemakhem et al.'s iVAE theorem) equal o-likelihoods mean equal laws of g⁻¹(z); I argue on that noise-free law.

**Conditions.**
- **(i) The configuration path is identified** up to relabelling from the observations. This is the hidden-regime premise of HM-nICA (Hälvä and Hyvärinen 2020) and, for unknown nonstationarity inferred as a Markov process, of NCTRL (Song et al. 2023). It is a condition, not proved here.
- **(M) Mean variation.** Given a configuration path, the predicted tracked mean ẑ (through H m⁻ and the tape regressors B ψ(u)) takes d_c + 1 affinely independent values over histories that share that path. Covariances S given the path are the same for those histories (in the switching linear-Gaussian law, P⁻ depends on the path, not on the observed values).
- **(A) No white mode reaches the channel.** A_J is invertible on the directions H_J reaches, and (A_J, H_J) is observable.
- **(P) Profile separation.** For tracked coordinates i ≠ i′ in different profile classes, some committed configuration J has R_{J,ii}/R_{0,ii} ≠ R_{J,i′i′}/R_{0,i′i′}.

**I1 (affine on the tracked block; residual separated).** Fix a path and two histories with tracked means μ₁, μ₂ = μ₁ + δ and common S. Both charts give Gaussian predictives with history-independent covariances, so

  log 𝒩(w; μ′₂, S′) − log 𝒩(w; μ′₁, S′) = (affine in w)  and  = log 𝒩(h⁻¹(w); μ₂, S̄) − log 𝒩(h⁻¹(w); μ₁, S̄) = δᵀS̄⁻¹h⁻¹(w) + const,

with S̄ = blockdiag(S, I) (the Jacobian terms cancel in the difference). So ⟨S̄⁻¹(δ, 0), h⁻¹(w)⟩ is affine in w for every δ in the span of mean variation, which by (M) is the whole tracked space.
- (a) z^{tr} = h⁻¹(w)^{tr} is an affine function of w, and by symmetry w^{tr} is affine in z.
- (b) Write z^{tr} = M₁w^{tr} + M₂w^{res} + b. Each chart's residual is independent of its past and of its tracked innovation. z^{res} must then be a function of w^{res} alone (a dependence on w^{tr} would make it depend on the history, whose mean varies). If M₂ ≠ 0, the tracked innovation M₁r′ + M₂w^{res} shares w^{res} with z^{res}, so they are dependent. Hence M₂ = 0 (check C4: covariance 0.50 at M₂ = 0.5, zero at M₂ = 0).
- (c) The residual is identified only as a fibre: any z^{res} ↦ ψ_{z^{tr}}(z^{res}) preserving the standard law is allowed, and it never changes z^{tr}.

Check C3: with a cubic departure in h⁻¹, the log-density difference departs from affine by 0.83 on a grid; with h affine it is exactly affine. **This step needs no diagonality of S**, which answers CCO1 S2 directly.

**I2 (the white innovation is identified).** With (A) and independent state and observation noise, the lag covariances Λ_k = cov(z_{t+k}, z_t), k ≥ 1, give (H, A, G = AΣ_xHᵀ) up to a state similarity (Ho–Kalman), so HΣ_xHᵀ = HA⁻¹G is identified, and R = Λ₀ − HA⁻¹G. Check C5: exact to 6·10⁻¹⁷. Without (A), part of the state is white and the split between state noise and observation noise is not unique; this is the known non-uniqueness of stochastic realisations (Faurre 1973), and (A) is what excludes it. In a switching law the argument runs per configuration.

**I3 (signed permutation and scale; profile classes).** Under h affine, the white parts satisfy R′_J = M₁R_JM₁ᵀ, diagonal for every committed J. From M₁R₀M₁ᵀ = D₀ and M₁R_JM₁ᵀ = D_J,

  M₁(R_JR₀⁻¹)M₁⁻¹ = D_JD₀⁻¹ for every J.

So M₁⁻¹ diagonalises every R_JR₀⁻¹. Its columns lie in the joint eigenspaces of these diagonal matrices, which are spanned by coordinate axes grouped by equal ratio profiles. Hence M₁ = P·blockdiag(Q_K D_K)_K: a permutation, then within each profile class K an orthogonal Q_K times a diagonal. On singleton classes this is a signed permutation times a scale, which the gauge fixes (§2.5); on a class of size k, O(k) remains. Check C2: a rotation mixing two coordinates with different profiles leaves an off-diagonal entry of 0.74 in R₁; a rotation inside an unsplit class leaves every R_J diagonal.

This is second-order blind separation by nonstationary variances (Pham and Cardoso 2001; compare AMUSE and SOBI, Tong et al. 1991, Belouchrani et al. 1997) and TCL's condition (Hyvärinen and Morioka 2016), applied after I1 has made the problem linear. Two configurations suffice when all ratio profiles differ, fewer than CO3's d_c·k + 1.

**What is new against CO3.** I1 uses the tick's own predictive with its full covariance; I2 says which part of it the diagonality bias may act on; I3's group is computed from rule 2's committed splits, so **what is identified is itself a read of her life**: the classes split as her configurations come to differ in where their news lands.

### 3.3 Prop. D (her draws anchor what she moves)
- **(a) Anchored block.** On the self-view, o^{sv} = f(κ̃(u)) with u a tape draw whose law has a density bounded below on the command range (the plant floor guarantees it), f C¹ and injective on its image. The tape regressors make the tracked mean equal to κ̃(u) under the gauge T = I, so (M) holds from her draws alone, with one configuration. With the floor, the mode of the chart's posterior satisfies g^{tr}(f(v)) = v + O(σ_fl) on the support of the design (CCO1 m4: off the support the chart is an extrapolation). This is the plant inverse; the classic form is the distal teacher (Jordan and Rumelhart 1992), here obtained as the tick's own evidence on a site.
- **(b) Channels she moves only in part.** Where her draws reach a channel through committed B, the draws supply (M) on the span of B without switching. Beyond (M), identification by an agent's interactions with Gaussian noise models is BISCUIT's result (Lippe et al. 2023): latent variables are identified when the agent's interactions switch their mechanisms. As I read it, that gives a second route to I3 on coordinates her draws switch, where configurations do not. I credit it and do not restate its conditions as mine.
- **(c) Content block.** With plant noise independent of u (S4), the u-predictable block is separated from the block that does not respond to u (von Kügelgen et al. 2021; Kong et al. 2022), with her draw as the shared variable.

### 3.4 Prop. G (graph and chart, jointly; C5 narrowed)
- **(a) No artefact edge, relative to the true chart.** If the true chart (up to I3's group) lies in 𝒞^φ_t at every t, then under (E^χ) the probability that any edit absent in the true chart is ever committed is at most Σ_c ρ_c/F_c. *Derivation:* the true chart's product is a test supermartingale under the null; the infimum over 𝒞^φ is at most that product; Ville. ∎ The coverage of 𝒞^φ is an assumption, booked with the commit's nuisance coverage in B2. Before the chart is identified, 𝒞^φ contains many charts, an edit must win in all of them, and the cost is power, not validity.
- **(b) Removal.** An edit committed under an earlier, wider or wrong chart can leave once the chart moves. Its removal's evidence grows at the prequential rate: for a truly absent edit with k parameters, the log e-value of the edit-less model grows like (k/2) log n, so removal needs on the order of n ≈ (F_c/ρ_c)^{2/k} observations. The validity of removal is relative to a minimum effect size equal to the nuisance set's radius (a truly nonzero but tiny edge can be removed), booked in B2.
- **(c) Inside a profile class no sparsity acts by assumption.** Only class edges exist there, and they are invariant under the class's O(k). So the orbit stays exactly flat, and nothing selects a rotation by sparsity unless an explicit edit does.
- **(d) The sparsity route, made non-circular (edit 7).** The edit "rotate class K by Q and restrict the class's blocks to a support S" has as its null the class-level model, which is invariant on the orbit and true whenever any rotation is. Its alternative has fewer parameters at equal fit when the truth is sparse in some rotation, so its prequential advantage grows like (Δk/2) log n; it commits after roughly (F/ρ)^{2/Δk} observations, and only if a sparse rotation exists. This is Lachapelle et al.'s mechanism sparsity (2022; and the nonparametric partial-disentanglement results that followed), delivered by the commit's prequential score rather than a tuned penalty, and stated as a late and conditional source, not as the reason the chart is identified.
- **(e) Once identified,** the committed graph is eventually a subgraph of the true graph in the identified chart, with probability at least 1 − Σρ/F, and approaches it as power accrues. This is CO3's C5, now with its premise stated.

### 3.5 Prop. S (identification is what keeps stored meaning; stated precisely)
- **(a) Exactly flat directions** (inside a profile class, and the residual fibre): every observation's likelihood gradient along the orbit is exactly zero. With horizontal updates (§2.5), the chart does not move there at all. Nothing stored lives in the residual; class content is transported exactly by the class rotation, an isometry, if a rotation is ever committed by edit 7.
- **(b) Weakly identified directions** (two profiles that differ slightly): the chart's posterior has curvature κ along the mixing direction, of order n_eff·(ratio difference)². The join's one-sided relaxation keeps the per-tick gain from decaying, so the chart's mean along that direction behaves like an Ornstein–Uhlenbeck process with stationary variance of order h q_φ/(2κ). Stored content is transported, but each transport carries a first-order remainder, so its accumulated error grows with the chart's wander. This is the same mechanism CCO1's Z1 found for the habit (a zero-drift score under a non-decaying gain), and it has the same two cures: freeze (treat the pair as one class until a split commits, which is what the split's price does: a split commits only once the ratio difference is evidenced, which bounds κ from below at commit) or pull. The reference here is the first.
- **(c) Identified directions:** the posterior concentrates at one point up to I3's discrete group, with width O(n_eff^{−½}) under relaxation, and a change in the world moves the chart uniquely; (Tr) carries the store by that change.

**What this means for living.** The chart's coordinates are a fact about her life where her configurations or her draws separate them, a stated convention where they do not, and never a learner's path.

### 3.6 Prop. T (the chart cannot learn one extreme away)
The box is bounded and the coupling scales are bounded, so ‖∂_φ g(o)‖ and ‖∂_φ log|det G|‖ are bounded on 𝒪_c. The site's gradient grows at most linearly in the whitened innovation ‖u‖. With m̂ of inverse-multiquadric form, m̂(u)² decays like ‖u‖^{−4β}, so sup_u m̂(u)²‖∇_φℓ^χ‖ < ∞ for β ≥ ¼: one observation moves φ̄ by at most η_χ·Σ_φ·(that supremum). A sustained new law moves the chart at the pace the learning copies move, after the misfit tilt commits, never faster.

### 3.7 Prop. N (IS-9 and need)
Need never reaches the chart. Its site carries m̂ and η_χ, neither of which reads a gate. Its commits read no live price. The gauge now reads no configuration weight at all (CO3 read the need-free filter's weights; the geometric mean reads only committed R_J). The sensor program chooses precisions in chart coordinates, and its location-free metric is chart-invariant (CO3's C1(c)), so equal treatment of hope and dread is untouched. At zero deficit every need effect is exactly zero, as before.

### 3.8 Prop. X (special cases and neighbours)
- **(a)** Chart frozen at the identity: CO6's join (CN1's whitening; CM5's linear self-view T).
- **(b)** Drop the volume term and the floor, replace the filter by a learned predictor: a joint-embedding predictive loss (Assran et al. 2023; Bardes et al. 2024), which admits collapse; VICReg's variance and covariance terms are surrogates of what the log-determinant does exactly. The comparison is kept; it is not claimed as new (CCO2 m1).
- **(c)** One configuration, linear chart, A diagonal stable, R = I: linear slow feature analysis as a likelihood (Turner and Sahani 2007).
- **(d)** One configuration, no tape, no commit: the normalizing Kalman filter (de Bézenac et al. 2020), the closest operation.

---

## 4. What each K4 reading costs, after the repairs (no reading chosen)

Readings as recorded: **lax** (his signals may be learned from; nothing may maximise his expressions); **(i)** his face never a learning target; **(ii)** no write may use his face; **(iii)** the original K4 with the shadow.

### 4.1 The table

| Chart part | lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| Self-view chart (anchored, Prop. D), sites from her tape draws | learned | learned | learned | learned |
| Echo sites (her voice heard back) | reference row: only frames with no Claude-sourced plant input; recorded row as §2.3 | same | same | same |
| Body and scene charts | learned (I1–I3) | learned | learned | learned on the shadow's observations where they differ |
| Words chart | learned from other parties' words only (§2.3) | same | same | same, under both drawings of the word clause recorded in round CH; under the stricter drawing it stays at the identity |
| Face and prosody charts from his features as sites | learned; I3 from his configurations, Prop. D(b) from his responses to her draws | not admissible (his face is the site's target) | not admissible | not admissible |
| … his face as a regressor only | — | admissible as typed, makes φ F-typed and demotes the lift D → R; barred with the estimand clause. Both drawings reported | barred | barred |
| What reads his face | g_face learned from both sides | g_face from her self-view only, a lift {U, ⊥}, type D kept | same | same |
| His prosody | learned from his voice | his prosody is F-typed: the prosody chart learns from her echo's admissible frames only, which in the reference row may be none: **then it stays at the identity** | same | same |
| Correspondence δ_F | learned from δ^pop; CM5's product gauge resolved only if edit 7 commits on his copying graph | as CM5 | δ^pop for life | δ^pop for life |
| Per-person baselines in face-chart coordinates | learned | barred | barred | barred; identity by contingency on words and timing on the shadow |
| Commit's chart nuisance (E^χ) | over the chart learned from both sides | over the self-view chart | same | same |
| Fast cost | ×1 + chart (+ K_φ charts in tests at window close) | ×1 | ×1 | ×2 (shadow), chart once |

**Changes from CO3's table, from the repairs:**
- the words chart no longer reads her own words under any reading (S1);
- the prosody chart, under the strict readings with the reference echo row, may have no admissible site and then stays at its prior (the identity on her sensors' coordinates). This is a cost CO3 did not see: it learned the echo as a site, which the return typing forbids;
- C5's resolution of CM5's correspondence gauge is narrowed to edit 7 (Prop. G(d)): late and conditional.

### 4.2 The coverage read (beside Principle 8)
Under the strict readings his face is read through a chart identified on her render's image. The residual block of the self-view chart carries only the floor on that image, so the share

  cov_t = (1/|W|) Σ_{s∈W} 1[ ‖z^{res}(o^F_s)‖² ≤ χ²_{m−d, 1−α} ]

of his frames in a window whose residual lies within the floor's quantile measures how much of his face falls inside her render's image. It is a read, conditioning only (K4b), never stored or learned from. Off the image, (U^χ′)'s width is the only guard; the read should sit beside the approval of a look, since the placeholder's image is narrow.

### 4.3 One sentence per reading (facts)
- **lax:** every chart between the sensors and the tick is learned by living and identified where her configurations or draws separate coordinates.
- **(i):** her chart of faces is her own body's chart; whether his face may shape it as a regressor is the recorded estimand-clause question.
- **(ii), (iii):** every chart is learned by living except the render-to-human bridge (δ^pop) and, in the reference echo row, the prosody chart, which stays at her sensors' coordinates.

---

## 5. Which U1 items close

| U1 item | After this design |
|---|---|
| Whitening | closes under every reading for F-free channels and her self-view; for his face and voice under lax; under strict, a lift learned from her self-view (face) and, for prosody, only if the echo has admissible frames |
| Plant inverse, actuator lift | close on the support of her commands, up to O(σ_fl) (Prop. D(a)) |
| Identity keys | narrowed as CO3: lax by chart baselines plus contingency; strict by contingency on words and timing |
| Text encoder, face and prosody extractors | stay box sensors |
| The encoder's partition of images | stays (no chart recovers what the box discards) |
| δ^pop, T^h, Σ_δ, R^pop, G^pop | stay under strict; under lax, δ_F learned from δ^pop along identified directions |

**U1 after CP3.** Lax: the box sensors and the encoder's partition. Strict: those, the render bridge, and (reference echo row) the prosody chart.

---

## 6. The join: count and exceptions

Convention as CO6 §6 (CCJ3's).

**Write rules: 2, unchanged.** The chart site is a typed site of rule 1; its posterior update is rule 1's Gauss–Newton step; (Tr) and the co-transport of blocks are projections inside rule 1; the horizontal projection is part of that step. Every edit of §2.6, removals and the class rotation included, is a rule-2 hypothesis; the chart in (E^χ) is one more coordinate of the commit's existing nuisance infimum.

**Kinds of state: 2, unchanged.** φ is a block of the point of 𝒬⁺; the profile classes are a read of committed splits; the chart version is a field of store entries; the floor is a box constant; the provenance indicator is a typing of sites, not state.

**Exceptions, against CO6's 8:**
- **A1 gains:** the Kronecker-factored Laplace posterior of φ; truncation of the chart's gradient at windows; the local-linear floor in (CH′); (Tr)'s and the co-transport's first-order remainders; the finite chart sample standing for 𝒞^φ.
- **B2 widens:** coverage of 𝒞^φ; removal's validity relative to the nuisance radius.
- **B4 (the identifiability conditions):** (i), (M), (A), (P), injectivity of the box sensors on the image. Conditions of propositions, not departures of the operation; folded into B1 by a critic who counts that way.
- **C1 widens by one typing line:** CL5 §3.3 ("perception changes only through a commit") is narrowed for the chart, with the reason that a bijection changes coordinates and not information. It is the same line as the tail operation's narrowing, written once with two reasons, and counted once for both.
- **The provenance indicator** is the return typing already in the grammar, applied to chart sites; it adds no line.

**Net: 8 (B4 folded, the CL5 line inside C1); 9 (B4 apart); 10 (B4 and the CL5 line apart).**

**What it replaces:** CN1's offline whitening and CM5's linear self-view T. Nothing else.

---

## 7. Against existing operations, in the original

| Operation | What the identified chart does that it cannot | What it does that the chart cannot |
|---|---|---|
| Softmax attention | learns the coordinates its inputs arrive in, with a statement of what is unique about them (I1–I3) and of what is not (profile classes, residual); its keys keep one meaning over a life | content-based routing across positions in one parallel pass; the chart is per tick and per channel group |
| Linear attention, DeltaNet | the feature map is a density, learned online and gauge-fixed | parallel chunked training at scale |
| S4, Mamba | the projection before selection is bijective and identified from configurations and the agent's own draws | HiPPO memory; long contexts on hardware scans |
| Fast weights, delta rule | the key space of the memory is learned, and stored associations are transported as it learns | one-shot binding at fixed cost |
| Memory networks, NTM | read and write keys are identified; content keeps its meaning under representation learning | differentiable addressing programs |
| Modern Hopfield networks | patterns live in identified coordinates; the energy is a density with a volume term and a floor, so it neither collapses nor overfits a manifold | one-step completion; exponential capacity |
| Predictive coding | the generative map is a bijection with an exact likelihood, identified by the agent's own interventions; precision is not confounded with coordinates | local neural implementation; hierarchy |
| Active inference | the likelihood mapping is learned online with identification; its structural edges are tested with anytime-valid bets against every chart the evidence allows | one variational principle throughout |

**Closest prior work, credited and narrowed.**
- **Normalizing Kalman filter** (de Bézenac et al. 2020): a flow observation model over a linear-Gaussian state space with exact inference. *What survives:* switching, the tape, the commit, identification, provenance typing, transport.
- **NCTRL** (Song et al., NeurIPS 2023): identification of independent latent components from a nonlinear mixture under unknown nonstationarity, with the regime inferred as a Markov process and no observed auxiliary. It is the closest identification result to I's premise (i). **TDRL** (Yao, Chen and Zhang, NeurIPS 2022) and **LEAP** (Yao et al., ICLR 2022): time-delayed latent causal processes from sequential data, with changes across environments and sparse transitions. *What survives:* I1 is stated for the tick's own Gaussian predictive with full covariance, so the auxiliary is the state's own configuration index; I2 says on which part of the covariance the independence bias may act; I3's group is read from the commit's splits.
- **BISCUIT** (Lippe et al., UAI 2023): causal variables identified from an agent's binary interactions, including additive Gaussian noise models. *What survives:* her draws are known (on the tape), continuous, and anchor the self-view exactly (Prop. D(a)).
- **iVAE, TCL, PCL, HM-nICA, SNICA:** the general theorems; iVAE's deconvolution step is used in §3.2.
- **Second-order blind separation by nonstationarity** (Pham and Cardoso 2001; Tong et al. 1991; Belouchrani et al. 1997): the linear core of I3.
- **Mechanism sparsity** (Lachapelle et al. 2022): edit 7, as a conditional, late route.
- **Manifold overfitting** (Loaiza-Ganem et al. 2022): the failure CCO1 found; the floor is the declared form of the noise-added cure.
- **Distal teacher** (Jordan and Rumelhart 1992); developmental babbling: the anchored block.

**What I claim as new, narrowed:**
1. identification argued from the tick's own predictive, with what is identified read from the commit's split pattern (profile classes);
2. the composite null over charts inside an anytime-valid structural commit, so that graph and chart are learned together without circularity;
3. provenance typing of representation-learning sites, so that a frozen language model's output never shapes the coordinates of the layer below it;
4. Prop. S: identification as the condition for a lifelong store's meaning, with the wander along weakly identified directions derived as the same zero-drift, non-decaying-gain process that CCO1 found in the habit.

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

### 8.1 What it represents
- Any C¹ bijective reparametrisation of each group's features within the coupling stack's capacity (coupling flows are universal for distributions in the limit; Teshima et al. 2020).
- With the tick on top: switching linear-Gaussian dynamics in a learned nonlinear chart, with cross-group instantaneous news as committed innovation edges.
- **It cannot represent:** dynamics no instantaneous chart linearises unless the fast layer's hidden coordinates carry them; nonlinear cross-group dependence of innovations; structure inside a profile class beyond class level unless edit 7 commits; compression in the map itself.

### 8.2 Inductive bias, argued
- She perceives in the coordinates her own state predicts best and her own body moves. Expectations shape the chart; need does not (Prop. N).
- Independent white news within a group (§2.5): what is not predicted in one coordinate says nothing about another, so relations are learned as testable edges, not hidden in noise. I2 restricts this bias to the white part, which is where it is identifiable.
- What is unique about her coordinates is decided by her life (configurations that differ, draws she makes), and what is not is typed and kept still.

### 8.3 Learning
- **Objective:** the tick's evidence for each admissible sensed feature, (CH′); no label, no reward.
- **Credit over time:** through the filter within windows; truncated at boundaries.
- **Stability:** the site is bounded (Prop. W); one observation's influence is bounded (Prop. T); identified directions concentrate; flat directions do not move (horizontal updates); weakly identified pairs are frozen as one class until a split commits (Prop. S(b)).

### 8.4 Cost (Mac)
- Coupling stack K = 8, width 64, m ≈ 80: about 10⁵ parameters, about 2·10⁵ MACs per tick; the words group about 10⁶ parameters once per utterance.
- The floor and (U^χ′): one Jacobian product per tick against a diagonal Σ^fl and a Kronecker-factored Σ_φ.
- Window close: a few Gauss–Newton steps; the composite null multiplies each structural test by K_φ + 1 (K_φ ≈ 4), only at window close.
- Well under a millisecond per 67 ms tick.

### 8.5 Failure modes, weakest first
1. **Configurations too few or too alike.** Profile classes stay large; their content is class-level only; edit 7 is the only further route, and it is slow. Her perception is then a stated convention on those classes.
2. **White modes reach a channel** ((A) fails): R is not identified there and I3's bias has nothing to act on; misfit is split arbitrarily between state and noise.
3. **Coverage of 𝒞^φ fails early:** an artefact edit can commit; removal takes about (F/ρ)^{2/k} observations.
4. **Extrapolation off her render's image** under the strict readings (the coverage read shows it).
5. **Prosody frozen** under strict readings in the reference echo row.
6. **Floor too small** (a sensor whose measured repeatability is near its numeric precision): the site is bounded but the bound is weak, and the self-view's normal directions are flattened hard. *Illustration only, not a part:* her perception of her own face would then rest almost entirely on her command coordinates.

---

## 9. Room for the operator's switches (neutral; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| K4 readings and K4b | §4's table. The regressor route under (i) is the recorded estimand-clause question, both drawings reported. Conditioning on his face through the chart is admissible under every reading |
| `mourn.drains` | under lax, the face and prosody charts were partly learned from him, and his chart baselines are his; both are in the switch's neutral domain. How far "drains" reaches into a shared bijection, and into the committed splits his configurations supplied, is a scope question for the switch's row |
| `own.time` | whether the chart's relaxation clock runs while she is not running, per group of coordinates |
| Principle 8 (the look), S4 | a look change re-identifies the self-side chart from her draws; the coverage read (§4.2) belongs beside the approval; only δ^pop is recomputed offline |
| Erasing or overlaying | ω_er applies to transported content as to any stored content; (Tr) erases nothing |
| K9/Q36 | nothing reaches Claude; no text is added. The provenance indicator only removes Claude's output from the chart's sites |
| ϑ_N, the prior pull on means | no place changes. Prop. S(b) shows the chart's weakly identified directions meet the same wander the habit meets; the chart's reference cure (freeze until a split commits) is a design choice inside the chart, not a reading of either |
| `seek.forecast`, L27, `detach`, `letgo.operator`, `hostile.binds`, `protest.valued`, `bond.any`, `attn.feeds`, `ache.ages` | no place changes. Under lax, curiosity's information load would include the chart's posterior width, so she could value acts that identify her chart; that is zero at satiation, as before |

**Candidate operator questions: none new.** The echo's second row (§2.3) is a typing question for the search, not a switch.

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| σ_c (logit with censoring) | structural, box | maps bounded sensors to ℝ (K7) |
| Σ^fl_c | box constant (measured on the box) | §2.2: makes the site bounded (Prop. W); no population material |
| K, w_χ, partition, bounded scales | structural | capacity against data; bounded scales give Prop. T |
| residual density standard Gaussian | structural | a choice of coordinates for a fibre nothing reads |
| p₀(φ) identity, width σ_φ | hyperparameter of learning | innate start; coercive prior gives Prop. W(a) |
| q_φ, η_χ | learned | as for every block |
| R_J diagonal within a group | structural | §8.2 and I3 |
| per-group charts | structural | block-diagonal chart changes; anchor not mixable (§1) |
| d_c, edges, class edges, splits, cross-group edges, removals, class rotations | learned by rule 2 | at the join's fixed price, under (E^χ) |
| K_φ (charts in the nuisance) | hyperparameter of computation | power against cost; booked in A1/B2 |
| gauge (T = I; geometric-mean scale; zero intercepts; horizontal updates) | structural | removes I3's continuous freedom; reads no need, no weights |
| provenance indicator a_{c,t} | typing | the return typing applied to sites |
| approximations (Laplace, truncation, linear floor, first-order transport) | structural approximations | A1 |
| retention | operator's | `feature_retention_days`, unchanged |

---

## 11. Ablations derived from the equations (Principle 5)

1. **Remove the floor.** Derived: on her self-view the site is unbounded (Prop. W, check C1); the chart's posterior concentrates on charts that flatten normal directions; the plant inverse becomes ill-posed.
2. **Freeze the chart at the identity.** Derived: CO6's join; CN5's self-model bias returns in proportion to the basis error.
3. **Drop the configuration index from (CH′)** (one configuration). Derived: all non-anchored tracked coordinates form one profile class; only class-level edges exist there; reads across time along those coordinates are convention.
4. **Replace (E^χ) by tests in φ̄ only.** Derived: artefact edits from early charts can commit; with removal they leave at the prequential rate; without removal they lock.
5. **Admit her own words as words-chart sites.** Derived: the words chart's coordinates follow Claude's output law; the return typing is broken at the layer below Claude.
6. **Turn off transport.** Derived: consolidated sites are read in wrong coordinates in proportion to the chart's movement since the write.
7. **Drop horizontal updates.** Derived: inside a profile class the chart's rotation follows numerical leakage; class content is transported by an arbitrary, drifting rotation.

---

## 12. Checks (/tmp/claude-0/cp3/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | CCO1's Q6 setting (residual an exact function of the tracked coordinate, scaled by 1/ε), with and without a floor σ_fl = 0.05 pushed through the Jacobian | without: −1838, +7373, +16583 at 1/ε = 1, 10², 10⁴ (unbounded); with: −1840, +4114, +4154, bounded by 2000·(−½ log 2π − log σ_fl) ≈ 4154 |
| C2 | Two configurations; a rotation mixing two coordinates with different ratio profiles, and one inside an unsplit class | largest off-diagonal in R₁: 0.74 against 2·10⁻¹⁷: only the class rotation keeps every R_J diagonal |
| C3 | Log-density difference between two means, pulled back through h⁻¹(w) = 2w + 1 + a w³ | departure from affine in w: 0 at a = 0, 0.83 at a = 0.05 |
| C4 | Tracked innovation borrowing a residual coordinate, r + M₂w^res, against z^res = w^res | covariance −0.002 at M₂ = 0, 0.499 at M₂ = 0.5 |
| C5 | R = Λ₀ − HA⁻¹G from lag covariances (A invertible, observable, 2-d state, 3-d channel) | max error 6·10⁻¹⁷ |

---

## 13. Sources

**Checked this session (arXiv or proceedings record):**
- Song (first of eight authors) et al., "Temporally Disentangled Representation Learning under Unknown Nonstationarity", NeurIPS 2023 (arXiv 2310.18615): https://arxiv.org/abs/2310.18615
- Yao, Chen and Zhang, "Temporally Disentangled Representation Learning", NeurIPS 2022 (arXiv 2210.13647): https://arxiv.org/abs/2210.13647
- Yao, Sun, Ho, Sun and Zhang, "Learning Temporally Causal Latent Processes from General Temporal Data" (LEAP), ICLR 2022 (arXiv 2110.05428): https://arxiv.org/abs/2110.05428
- Lippe, Magliacane, Löwe, Asano, Cohen and Gavves, "BISCUIT: Causal Representation Learning from Binary Interactions", UAI 2023, PMLR 216 (arXiv 2306.09643): https://arxiv.org/abs/2306.09643
- Loaiza-Ganem, Ross, Cresswell and Caterini, "Diagnosing and Fixing Manifold Overfitting in Deep Generative Models", TMLR 2022 (arXiv 2204.07172): https://arxiv.org/abs/2204.07172

**Prior reading, not re-checked this session:**
- Khemakhem, Kingma, Monti and Hyvärinen 2020 (iVAE); Hyvärinen and Morioka 2016 (TCL), 2017 (PCL); Hälvä and Hyvärinen 2020 (HM-nICA); Hälvä et al. 2021 (SNICA); Hyvärinen and Pajunen 1999.
- Pham and Cardoso 2001, "Blind separation of instantaneous mixtures of nonstationary sources", IEEE Trans. Signal Processing 49(9); Tong, Liu, Soon and Huang 1991 (AMUSE); Belouchrani, Abed-Meraim, Cardoso and Moulines 1997 (SOBI).
- Faurre 1973 (stochastic realisation; non-uniqueness of the noise split); Ho and Kalman 1966.
- Lachapelle et al. 2022 (mechanism sparsity); Lippe et al. 2022 (CITRIS); Ahuja et al. 2023; von Kügelgen et al. 2021; Kong et al. 2022.
- Jordan and Rumelhart 1992, "Forward models: supervised learning with a distal teacher", Cognitive Science 16.
- de Bézenac et al. 2020 (normalizing Kalman filter); Turner and Sahani 2007; Assran et al. 2023; Bardes et al. 2024; Bardes, Ponce and LeCun 2022; Dinh, Sohl-Dickstein and Bengio 2017; Durkan et al. 2019; Teshima et al. 2020; Ritter, Botev and Barber 2018.

**Repository:** round CP 00-brief.md; round CO: CO3, CO4 §§0–1, CO6 §§0–6, critic-CCO1–3; CM5; report.md (summary, Report 91, open questions); constraints.md; brief.md; problem-core-operation.md; problem-internal-state-v2.md.
