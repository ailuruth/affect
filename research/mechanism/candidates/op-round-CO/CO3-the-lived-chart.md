# CO3: The lived chart. Perception is a learned bijection of her sensed features into the coordinates in which her own tick's law holds. Its parameters are one more block of the carried point, conditioned by rule 1 through one change-of-variables site whose conditional prior is the tick's own predictive. Her exogenous draws, the world's switching between configurations and the commit's price on edges make that chart identifiable up to a finite group and a fixed gauge. So what she perceives in is learned by living and keeps one meaning over a life. No rule and no kind of state are added

Designer CO3, round CO (widening), 2026-12-14. Slot (00-brief.md, CO3 row): *perception learned by living. Starts from a new field: causal representation learning and identifiable nonlinear ICA (Hyvärinen, Sasaki and Oja; Khemakhem et al.'s iVAE; Schölkopf et al. 2021; Lachapelle et al.), and self-supervised predictive representations (slow feature analysis, joint-embedding prediction). The task: how the features she perceives are identified from her own interventions and the world's temporal structure, online, closing the offline-perception gap (U1); what each K4 reading costs; whether the design enters the join with no new rule or kind of state.*

**What I read.**
- Binding: round CO's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3.
- report.md: the summary, Report 90 and the open-questions list.
- Round CN: CN1 §§0–2 and §§6–9 (the host; U1 as it stands); CN5 §§0–3 (the plant, the reference design, the self-view); critic-CCN1.md, critic-CCN2.md and critic-CCN3.md (summaries, cross-cutting findings, unity counts and every proposed CO slot).
- Round CM: CM5 §§0–6, the self-view, the cut read, D3–D5 and the K4 table, because my slot touches it.

**No validation was run.** No simulation of her, no scripted partner, no gate and no benchmark. Four short equation checks (K1–K4, §12) are in /tmp/claude-0/co3/checks.py, with output in checks.out. Each one evaluates one closed form on a drawn sequence; none is a model of her.

**Independence.** I read no other round-CO design.

**Field.** The design starts from identifiable representation learning, not from the family. Three facts from that field carry it:
- Nonlinear ICA is unidentifiable from i.i.d. data (Hyvärinen and Pajunen 1999).
- It becomes identifiable when the latent components are conditionally independent given an observed or inferable auxiliary variable whose values vary enough. The auxiliary can be a time segment (TCL, Hyvärinen and Morioka 2016), the past (PCL, Hyvärinen and Morioka 2017), a general auxiliary (Hyvärinen, Sasaki and Turner 2019; Khemakhem et al.'s iVAE 2020), a hidden Markov regime (Hälvä and Hyvärinen 2020), or a structured latent process under noise (SNICA, Hälvä et al. 2021).
- With actions and a sparse mechanism graph, the components are identified up to permutation and elementwise maps consistent with the graph (Lachapelle et al. 2022). Known-target interventions identify them too (Lippe et al.'s CITRIS 2022; Ahuja et al. 2023).

The join already carries every auxiliary those theorems ask for: a switching index, her own exogenous draws on the tape, and a commit that prices every structural edge. It had never used them to choose the coordinates it perceives in.

---

## 0. The operation in one paragraph

Every channel group c ∈ {face, voice prosody, words, body, scene, …} reaches the tick through the box's low-level sensors as a feature vector o_{c,t} ∈ 𝒪_c ⊂ ℝ^{m_c}. These sensors are Principle 1's "continuous low-level features" and are not changed here.

Until now the tick read o through a frozen offline transform: whitening, the plant inverse, the actuator lift, and identity keys (CN1 §6, U1). This design replaces that transform with a **chart**: a learned C¹ bijection

  g_{φ_c} : 𝒪_c → ℝ^{m_c},  z_{c,t} = g_{φ_c}(o_{c,t}) = (z^{tr}_{c,t}, z^{res}_{c,t}),

whose parameters φ_c are one more block of the carried point q_t.
- The tracked coordinates z^{tr} (d_c of them) are what the fast layer models with its switching linear-Gaussian law.
- The residual coordinates z^{res} carry a static factorised density.

The chart is conditioned by rule 1's one generalised-Bayes step through one site, the **chart site**. That site is the log density of the observation under the tick's own predictive, pulled back through the chart:

  ℓ^χ_{c,t}(φ_c) = − log Σ_J w⁻_{J,t} 𝒩( g^{tr}_{φ_c}(o_{c,t}) ; ẑ_{c,J,t}, S_{c,J,t} ) − Σ_{i∈res} log p^{res}_{c,i}( g^{res}_{φ_c,i}(o_{c,t}) ) − log |det ∂_o g_{φ_c}(o_{c,t})|,

  ẑ_{c,J,t} = H_{c,J} m⁻_{J,t} + Σ_{ℓ≥1} B_{c,J,ℓ} ψ(u_{t−ℓ}),  S_{c,J,t} = H_{c,J} P⁻_{J,t} H_{c,J}ᵀ + R_{c,J},  R_{c,J} diagonal.   (CH)

Here (w⁻_J, m⁻_J, P⁻_J) is the tick's predictive over configurations J. The B blocks are the join's contingency blocks on her emitted draws ψ(u). The last term is the volume of the chart.

**In words.** She perceives in the coordinates in which her own state's law fits best. The fit is measured as a density on the raw features, so a chart cannot win by shrinking the world to a point.

**Three things make the chart identifiable** (§3), and all three are already in the join:
1. Her own exogenous draws, on the tape, enter (CH) only as regressors. They anchor the coordinates of everything she moves, and on her self-view they anchor the plant inverse exactly (Prop. C3).
2. The switching index J gives configuration-dependent innovation precisions. That is the auxiliary of TCL, iVAE and HM-nICA, and it pins the world's coordinates up to permutation and per-coordinate affine maps (Prop. C4).
3. Rule 2's fixed price on every edge of B and of the dynamics A makes the learned mechanism graph no denser than the evidence. That is the sparsity Lachapelle et al. need for identification up to the graph's symmetries (Prop. C5).

A fixed gauge removes the per-coordinate affine freedom (§2.5), leaving only a discrete relabelling, which cannot drift.

**The one-line form** (inside the join's tick, CN1 (O‴)):

  X_{t+1} = ( C_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧^{m̂}_h ∘ 𝒴_t ∘ 𝒳_{φ̄_t} )(X_t ; o_{t+1}),  𝒳_φ(o) := g_φ(o),  φ ∈ q_t, conditioned by (CH) inside (GB),   (O^χ)

where φ̄_t is the chart's predictable posterior mean, read before the step as every other lagged read of the join is (CN1 A1).

**Why this is one operation and not a module.** The chart has no objective of its own. Its loss is the tick's evidence for the sensed feature, written in o-space. Its auxiliaries are the tick's index and the tape. Its structure is decided by the tick's commit. **Perception is the pullback of the state's own law to the sensor.** What the chart learns is exactly the set of coordinates in which the join's central approximation (conditional Gaussianity per configuration, factorial innovations, sparse mechanisms) is least wrong (Prop. C2).

**The count (§6): 2 write rules and 2 kinds of state, unchanged.** Exceptions: A1 gains three entries; group B gains one item, B4 (the identifiability conditions); U1 shrinks to the items listed in §5.

---

## 0.1 Why this field answers U1, and not only "learns an encoder"

A learner can always fit an encoder online, for example with a JEPA, CPC or VAE objective trained on the live stream. In a lifelong state that is not enough. **Everything else in the join is written in the coordinates the encoder produces:** stored sites and keys, block conditionals, the contingency blocks B, the sensor's precision program, the person copies and the reads. If the encoder can move along directions that the data do not identify, then a change in the world (a new face, a new room, a look change) can be absorbed by many encoder updates of equal evidence. Which one is taken depends on the learner's path, not on her life, and the stored content's coordinates silently change meaning by that arbitrary element (Prop. C6).

So the question for perception learned by living is not "can an encoder be learned online?" It is **"which encoder is the unique one her life determines, and up to what?"** That is exactly the question identifiable nonlinear ICA and causal representation learning answer. The answer here: up to a finite relabelling, given her draws, the world's switching and the commit's price.

---

## 1. Objects

| Object | Space / shape | Kind | Note |
|---|---|---|---|
| o_{c,t} | 𝒪_c = Π_i [r^lo_{c,i}, r^hi_{c,i}] ⊂ ℝ^{m_c} | input | box sensors with ranges and floors (K7). m_face ≈ 52–60 (blendshapes, head, gaze); m_pros ≈ 10–20; m_words = the frozen text encoder's output dimension; m_body = the innate body read |
| σ_c | 𝒪_c → ℝ^{m_c}, innate per-coordinate logit with censoring at floors | box (structural) | maps the bounded box to ℝ^{m_c}; a floored or clipped coordinate is a censored observation (§2.1) |
| g_{φ_c} = h_{φ_c} ∘ σ_c | bijection ℝ^{m_c} → ℝ^{m_c} | φ_c a block of q (kind i) | h_φ is a composition of L monotone triangular (coupling) layers, each with a closed-form log-determinant |
| z = (z^{tr}, z^{res}) | ℝ^{d_c} × ℝ^{m_c−d_c} | read | which coordinates are tracked is a commit-level index (§2.6) |
| p^{res}_{c,i} | a one-dimensional density per residual coordinate | block (kind i) | standard Gaussian after the gauge; the chart carries the shape |
| H_{c,J}, R_{c,J} | d_c × d_x; diagonal d_c × d_c | blocks (kind i) | already the join's emission and innovation; R diagonal is the structural choice of §2.3 |
| B_{c,J,ℓ} | d_c × d_ψ per lag | blocks (kind i) | the join's contingency blocks, now in chart coordinates; support by rule 2 |
| q(φ_c) | Gaussian, Kronecker-factored Gauss–Newton precision (online Laplace) | inside q | width read into the observation noise (§2.4) |
| v_s | an integer per stored site: the chart version it was written under | store entry field | lets old sites be transported (§2.7); adds a field, not a kind |

**Why a bijection, and not a compressing encoder.**
1. **The chart loses nothing** (Prop. C1). The living copy's exact conditioning on o (CN1 §2.2) is unchanged in content: only the coordinates change. CN1's sensor stays the only place where information is given up, by the intake budget, so "the sensor is a garbling of o" still holds verbatim.
2. **The volume term makes the site a normalised density on o.** Collapse is therefore impossible, and the site can be tempered, weighted by m̂, replayed and tested by the commit like any other site (Prop. C2, C7).
3. **Dimension reduction happens in the split, not in the map.** The residual coordinates are kept, with a static density, so a coordinate the fast layer ignores today is not lost. It can be promoted tomorrow by one commit edit.

---

## 2. The operation

### 2.1 The chart family
- h_φ = L_K ∘ ⋯ ∘ L_1. Each L_k is an affine-coupling or monotone-spline coupling layer (Dinh, Sohl-Dickstein and Bengio 2017; Durkan et al. 2019) over a fixed alternating partition, with conditioner networks of width w_χ.
- log|det ∂h_φ| = Σ_k Σ_i log s_{k,i}, the sum of the layers' scale outputs, so it is exact and cheap.
- **The prior** p₀(φ) is centred at the identity map on σ_c's coordinates, with width σ_φ. This is the innate start: at birth she perceives in her sensors' own coordinates, standardised by their innate ranges. No population material enters it (§8.5's source clause).
- **Censoring.** A coordinate at its floor or ceiling contributes its probability mass, Φ-type, instead of its density, and its volume term is omitted. This is CN1's b_c(o), which vanishes at a clipped sensor's bounds, written as a likelihood. K7's "only bounds hold" is respected: no invariance is claimed on floored coordinates.

### 2.2 The chart site
(CH) is a world-observation site of the learning copies. It enters CN1's (GB) with the same predictable weight m̂, read on the whitened tracked innovation u = S^{−½}(z^{tr} − ẑ), as a power on the site's likelihood:

  p_t ∝ q⁻_t · exp( −Σ_{typed sites} w_site·loss_site − η_χ m̂_t² ℓ^χ_t(φ) ).   (GB^χ)

- **The temperature η_χ** is the block's finite-sample temperature, as every block's is in the join (CN1 §4.2).
- **Credit over time.** ẑ_t depends on past chart outputs through the filter's mean m⁻_t. The chart's gradient is taken through the filter exactly within a closed window and truncated at window boundaries (truncated back-propagation through the differentiable Kalman recursion). The truncation is booked in A1.
- **On the living copy** the tick conditions exactly on z_t = g_{φ̄_t}(o_t). That is exact conditioning on o_t, by Prop. C1.

### 2.3 The conditional prior is the tick's predictive (the inductive bias, stated)
(CH)'s prior on z^{tr}_t is the join's switching predictive, with one structural requirement: **the innovation covariance R_{c,J} is diagonal in the chart's tracked coordinates, per configuration.**
- This is the independent-mechanisms bias (Schölkopf et al. 2021): once the tick's dynamics and her draws have predicted what they can, the remaining news in different coordinates is independent. Cross-coordinate structure lives in the dynamics A_J, the emission H_J and the contingency blocks B, whose supports are learned (§2.6). It does not live in the noise.
- **Why it fits an internal state.** A state that represents relations as learned, sparse, testable edges needs coordinates in which "no edge" means independence. A full noise covariance would let correlation stand in for structure that the commit should test.
- It is a structural choice, argued here, and it is also what the identifiability theorems need (§3).

### 2.4 The chart's posterior, and how its uncertainty enters perception
q(φ_c) is Gaussian, with precision updated by Gauss–Newton at window close (Kronecker-factored, as online Laplace methods do; Ritter, Botev and Barber 2018) and relaxed by CN1's one-sided concentration relaxation, ν′ = ν − hq_φ(ν − ν⁰)₊, as every block is. The relaxation rate q_φ is the block's learned drift rate.

The living copy reads z through the posterior mean φ̄_t and inflates the tracked observation noise by the chart's parameter uncertainty:

  R^{eff}_{c,J,t} = R_{c,J} + J^φ_t Σ_{φ,t} J^{φᵀ}_t,  J^φ_t = ∂_φ g^{tr}_φ(o_t) at φ̄_t.   (U^χ)

This is the chart's counterpart of CM5's 𝒰 term (her read of another's face loses gain where her self-knowledge is wide). Where the chart is still uncertain, what she perceives counts for less.

### 2.5 The gauge
By Prop. C4 the identified class is a permutation times a per-coordinate affine map. The affine part is fixed by a **gauge condition** written into the prior as a degenerate (exact) constraint on φ:
- **Command-anchored coordinates** (§2.8): the coordinate is the command coordinate itself. T = I on her self-view's controllable block. Offset and scale are fixed by her body.
- **Every other tracked coordinate:** zero mean and unit innovation variance, pooled over configurations under the need-free filter's configuration weights (CN4's carried filter, so the gauge reads no need).
- **Residual coordinates:** zero mean and unit variance under p^{res}.

The permutation is a discrete relabelling. Every block reads coordinates by label, so a relabelling is invisible unless it happens, and nothing continuous can make it happen. **Nothing reads a chart coordinate by meaning: no coordinate is named** (K13).

### 2.6 What rule 2 decides about the chart
Three kinds of structural edit, each a hypothesis c in CN1's commit, tested by bets on local-proper-score differences against the fixed price F_c/ρ_c:
1. **An edge** of B_{c,J,ℓ} (does command direction j reach chart coordinate i at lag ℓ?) and of A_J (does coordinate i's past enter coordinate i′'s prediction?).
2. **A promotion or demotion** of a coordinate between z^{tr} and z^{res}.
3. **A split** of a tracked coordinate's innovation precision by configuration: does R_{J,ii} differ across J? This is the edit that supplies Prop. C4's variability.

The score is the Hyvärinen score in the current chart's coordinates. Prop. C2(b) shows this keeps the e-processes valid. No edit changes the chart's architecture: depth, width and partition are structural (§10).

### 2.7 The store under a moving chart
Stored sites and keys are Gaussian statistics in the chart coordinates of their write, tagged with the version v_s.
- **Within retention** (Principle 7: feature streams, not raw video, and `feature_retention_days`), a window's feature stream is still held, and replay re-expresses it in the current chart: exact.
- **After retention**, only consolidated sites remain. They are transported lazily, when read or replayed, by the first-order map

  (μ, Σ) ↦ (G_v μ + b_v, G_v Σ G_vᵀ),  G_v = ∂_z(g_{φ̄_t} ∘ g⁻¹_{φ̄_{v}})|_{μ}.   (Tr)

  (Tr) is exact for the affine part of a chart change. That is the whole of the change once the chart is identified and gauge-fixed, apart from its convergence error (Prop. C6). Its remainder is booked in A1.
- (Tr) is a projection inside rule 1, not a write rule. It conserves the site's evidence to first order.
- **The chart version is internal**, unlike the plant version, which is a declaration from outside (CN1 C2). No declaration is added.

### 2.8 Reading the other through her own chart (Principle 3)
Her self-view x^{sv} = enc(render(u)) and his face pass through the same low-level sensor, so they share one chart g_{φ_face}. Her echo and his voice share g_{φ_pros}.
- On her self-view the chart is anchored by her draws (Prop. C3). The tracked block of z^{sv} is her command coordinates κ̃(u) plus a residual.
- His face is read as z^F = g_{φ̄}(o^F) and then by CM5's cut read in those coordinates, now with M_T = I on the anchored block.
- Under the strict K4 readings φ_face is learned from her self-view only, typed {U, ⊥}. The read is then a lift in CL3's sense and keeps its type D (§4).

### 2.9 Iteration over time, and replay
- Per tick: (O^χ). The chart's sites accumulate in the window. At window close, Gauss–Newton updates the chart's posterior.
- Replay is the tick on stored data under the replay handler, re-expressed per §2.7.
- The text encoder and the face and prosody extractors stay box sensors. The chart sits on their outputs.

---

## 3. Propositions

### Prop. C1 (the chart loses nothing)
Let g be a C¹ bijection. Then:
- (a) p(x | o_{1:t}) = p(x | z_{1:t}) for the fast state x;
- (b) I(x; o) = I(x; z), and every garbling of o is a garbling of z, so CN1's (S) is unchanged as a program;
- (c) every KL in the join between laws of o (the store's 𝔇^𝒮, D°, R*'s first term) is chart-invariant.

*Derivation.* (a)–(b): the density transforms by the Jacobian, which cancels in Bayes' rule. (c): KL is invariant under bijections of the sample space. ∎

**Consequence.** The chart changes only where the join's Gaussian and Laplace approximations are made: the lumping remainders, Gauss–Newton blocks, window surrogates and the sensor's Gaussian channel model. It changes no criterion.

### Prop. C2 (what the site maximises; why the commit stays valid)
- **(a)** E_{o∼P}[ℓ^χ(φ)] = KL(P ‖ (g_φ⁻¹)_# Q_tick) + H(P), where Q_tick is the law the tick's family assigns to z. So maximising (CH)'s evidence chooses **the chart in whose coordinates the tick's conditional-Gaussian, diagonal-innovation, switching family is closest in KL to the world's law of o**. *Derivation:* the change-of-variables identity log p_o = log p_z∘g + log|det ∂g|. ∎
- **(b) Propriety under a predictable bijection.** If S is a proper score on ℝ^d and g_t is F_{t−1}-measurable, then S^{g_t}(o, P) := S(g_t(o), (g_t)_#P) is proper for the law of o_t given F_{t−1}. So CN1's e-processes, built on the Hyvärinen score in the chart read before the step, keep Ville's bound. *Derivation:* a fixed bijection maps the set of laws on o one-to-one onto the set of laws on z, and expected score differences are preserved. ∎ K4 checks this.
- **(c)** The commit therefore never needs the Laplacian of log|det ∂g|. That is the expensive part of score matching through a flow, and it is avoided because every chart-preserving edit is compared on z-space. This is the reason for typing the chart site as a log score (KL side, with the projection) while the commit keeps its local proper score: D1's seam is unchanged, not widened.

### Prop. C3 (her draws anchor the chart on what she moves; the plant inverse is identified)
Take the self-view channel, with sensed features o^{sv} = f(κ̃(u), n). Here f is C¹ and injective in its first argument on the image, n is independent of u (independence holds because u's exogenous part is a tape draw: the act's draw and the floor's ξ), and the emitted law of κ̃(u) has a density bounded below on the command range (CN5 Prop. F(b); the floor guarantees it).
- **(a) Deterministic render (n ≡ 0; today's placeholder).** Suppose the tracked block is modelled as z^{tr} = Tκ̃(u) + r, with R → 0 at the self-view's misfit floor. Then every maximiser of (CH) satisfies g^{tr}(f(v)) = Tv + c for ν-almost every v, and so for every v in the command range by continuity. With the gauge T = I and c = 0, **g^{tr} = f⁻¹ on f(Y): the plant inverse, identified exactly, with no ambiguity.** Without the gauge it is identified up to an affine map.
- **(b) Plant with its own noise (S4) or world nuisance (lighting, pose).** If n is independent of u and f is jointly injective, then the u-predictable block is identified up to an invertible affine map, and it is separated from the block that does not respond to u. This is the "content block" result of von Kügelgen et al. 2021 and Kong et al. 2022, with her draw as the view-sharing variable, in the linear-mean case. The gauge then fixes the affine map.
- **(c) Consequence for CN5.** CN5's Prop. B1 bounds the self-model's bias by ‖G̃⁻¹‖·‖r̃ − 1‖·‖κρᵀ − Π_𝒢(κρᵀ)‖, where ρ is the basis error of a model linear in κ over frozen features. Under the chart, ρ → 0 on the image as the chart converges. **The self-model's design bias then vanishes whatever the reference design.** ν_ref is still needed for δ^pop's consistency (§5), but no longer for her own self-model.

*Derivation of (a).* The site is −log 𝒩(g(f(v)); Tv + c, R) − log|det ∂g|. As R → 0 the first term diverges unless g∘f − T·id − c = 0 on the support of the design. ∎ What survives is (a): the plant inverse is not an offline object.

### Prop. C4 (the world's switching identifies the chart up to permutation and per-coordinate affine maps)
Take the tracked coordinates of a channel she does not move, with innovation r_t = z^{tr}_t − ẑ_{J,t}, conditionally 𝒩(0, diag(1/λ_J)) given (J_t, the past, the tape). Suppose:
- **(i)** the configuration posterior is identified (the join's index is a hidden Markov regime; HM-nICA's assumption);
- **(ii)** there are d_c·k + 1 configurations J_0, …, J_{dk} whose natural-parameter differences λ̃(J_j) − λ̃(J_0) form an invertible dk × dk matrix. Here k = 2 for a Gaussian with configuration-dependent mean and precision, and k = 1 with precision only (TCL's condition);
- **(iii)** g⁻¹ is injective and C².

Then any two charts with equal o-likelihood under (CH) satisfy g′ = P D g + b, with P a permutation, D diagonal and b constant.
- *Derivation sketch.* This is iVAE's Theorem 1 with the auxiliary set to J, plus its Theorem 2's strengthening for k = 2 (as I read it; the Gaussian case of their ∼_P equivalence reduces to affine maps per coordinate). The hidden-regime version is HM-nICA. SNICA extends it to structured latent processes with noise of unknown law. ∎ Credited, not claimed. What is new here is placement: the auxiliary is not added for identification. It is the tick's own configuration index, so identifiability is a property of her state's law, not of a training trick.
- **(d) When (ii) fails** (too few configurations, or precisions that do not vary): one Gaussian regime leaves the full linear group GL(d_c) unidentified on the tracked block (K1b: equal likelihood under an arbitrary invertible M). Then only the prior decides the rotation (Prop. C6(a)).
- **(e) Temporal dependence alone** (PCL) identifies non-Gaussian, non-quasi-Gaussian dependence. The tick's within-configuration law is Gaussian, so the join relies on switching, and on m̂'s non-Gaussian weighting, which I do not claim as an identification source.

### Prop. C5 (the commit's price is the sparsity regulariser that mechanism-sparsity identification needs)
Lachapelle et al. 2022 show that latents with sparse action→latent and latent→latent graphs, under a sufficient-influence assumption, are identified up to permutation and elementwise maps consistent with the graph, provided the estimated graph is no denser than the true one.
- In the join, every edge of B and A is a hypothesis committed only when an anytime-valid e-process crosses F_c/ρ_c. So, with probability at least 1 − Σ_c ρ_c/F_c over all edges and all time, **no edge absent from the true graph is ever committed**. The learned graph is a subgraph of the truth at every time and approaches it as power accrues.
- That is exactly the inequality their identification uses, delivered by a test, not by an L1 or Gumbel-mask penalty whose strength must be tuned.
- **Consequence for the other (lax reading).** CM5's D5(a) gauge, where only the product (T + δ_F)G of correspondence and his copying gain is identified, is resolved up to permutation and scaling if the copying graph G is sparse and committed edge by edge. The commit chooses the sparsest correspondence the evidence allows. This is a structural bias, argued (§8), and it has no effect under the strict readings.

### Prop. C6 (identifiability is what keeps stored meaning stable)
- **(a) Without identifiability.** Let 𝒢 be the group of chart reparametrisations that leave the o-likelihood of every site invariant, with the tick's blocks co-transformed (K1: the gauge leaves the likelihood exactly equal). Under exact Bayes with prior p₀(φ), the posterior along 𝒢's orbit is the prior's restriction for life. So the coordinates she perceives in are set by the innate prior, not by her life: an unannounced hand choice. Under any approximate learner, the response to a world change is a set of equal-evidence updates along the orbit, and the one taken depends on the approximation's path. The store's z-statistics then change meaning by an arbitrary orbit element.
- **(b) With Prop. C4 or C5 and the gauge.** 𝒢 is finite (permutations). The posterior concentrates at one point up to relabelling, with width O(n_eff^{−½}) under relaxation q_φ. The change caused by a world change is unique, and (Tr) transports stored content by it.

*Derivation.* (a): a flat likelihood along an orbit leaves the posterior equal to the prior there. (b): a finite group admits no continuous path. ∎

**What this means for living.** Without identification, a learned encoder's coordinates are a convention that can move. With identification, they are a fact about her life.

### Prop. C7 (special cases and limits)
- **(a) Slow feature analysis.** One configuration, A = diag(a) with |a_i| < 1, linear g = W, R = I: maximising (CH) gives the maximum-likelihood account of linear SFA (Turner and Sahani 2007; their linear-Gaussian state-space model with an independent Markovian prior). Slow features are the chart's coordinates with a_i closest to 1. Nonlinear, multi-configuration charts are SFA's identifiable generalisation (compare Sprekeler, Zito and Wiskott 2014, who separate independent sources of different time scales).
- **(b) Joint-embedding prediction.** Drop the volume term and replace the filter by a learned predictor: (CH) becomes JEPA's latent-prediction loss (Assran et al. 2023; Bardes et al. 2024). It admits the collapsed chart g ≡ const at zero loss. With the volume term, a rank-deficient chart has log-likelihood −∞ (K2: shrinking the chart while the innovation scale stays fixed lowers the log-likelihood without bound). VICReg's variance and covariance terms (Bardes, Ponce and LeCun 2022) and JEPA's stop-gradient with a moving-average target are surrogates for what the log-determinant does exactly. **(CH) is a joint-embedding predictive objective that is a likelihood, so it can be tempered, weighted, replayed, tested and identified.**
- **(c) Normalizing Kalman filter.** One configuration, no tape, no commit: (CH) is de Bézenac et al.'s 2020 normalizing Kalman filter (a flow observation model over a linear-Gaussian state-space model, with exact Kalman inference in flow coordinates). That is the closest prior operation. They give no identification and no lifelong typing.
- **(d) KVAE and deep state-space models** (Fraccaro et al. 2017; Krishnan, Shalit and Sontag 2015; Karl et al. 2017) use a compressing encoder and an ELBO. They are not bijective, not identified, and have no intervention anchor.
- **(e) CM5's linear self-view T** is the chart frozen at the identity, with the basis error carried in R_sv.

### Prop. C8 (IS-9 and need)
Need never reaches the chart. Its site carries m̂ and η_χ, neither of which reads a gate. Its commit reads no live price. The gauge reads the need-free filter's configuration weights. The sensor program (S) now chooses precisions in chart coordinates, and by Prop. C1(c) its location-free metric D° is chart-invariant, so CN4's equal treatment of hope and dread is untouched. At zero deficit every need effect is exactly zero, as before. The chart is a law, and "need never reaches a law" (CN1 §0) covers it.

---

## 4. What each K4 reading costs (no reading chosen)

The readings, as recorded:
- **lax:** the current replaced K4: his signals may be learned from, and nothing may maximise his expressions.
- **(i):** his face is never a learning target.
- **(ii):** no write may use his face.
- **(iii):** the original K4, with the shadow.

| Chart part | lax | (i) target only | (ii) | (iii) |
|---|---|---|---|---|
| Chart on her self-view and echo (sources U), anchored by her draws (C3) | learned | learned | learned | learned |
| Chart on body, words, timing, scene channels (F-free) | learned (C4, C5) | learned | learned | learned (on the shadow's observations where they differ) |
| Chart on his face and voice prosody, from sites on his features (his face as the observed variable in (CH)) | learned: C4 on his switching, C5 on his responses to her draws | **not admissible** (his face would be the site's target) | not admissible | not admissible |
| … as a regressor only (chart gradients from F-free targets through g(o^F)) | — | as typed, admissible; it would make φ F-typed and, in the lift, demote D to R (CM5 §6). With the estimand clause, barred. **Both drawings reported** | barred | barred |
| What reads his face | g_{φ_face} learned from both sides | g_{φ_face} learned from her self-view only, typed {U, ⊥}: a lift; D kept | same | same |
| Correspondence δ_F | learned; D5(a)'s gauge resolved up to permutation and scaling by C5 | as CM5 (backward moment as typed, or δ^pop) | δ^pop for life | δ^pop for life |
| Per-person baselines in face-chart coordinates (identity) | learned | barred (an F target) | barred | barred; identity by contingency on words and timing on the shadow (CM5 D6) |
| His face off her render's image (the human-render gap) | chart learned there | chart extrapolated from the self-view image; gap borne by δ^pop | same | same |
| Fast cost | ×1 (+ chart) | ×1 | ×1 | ×2 (shadow), chart once |

**One sentence per reading** (facts, not preferences):
- **lax:** perception is learned by living on both sides of the dyad, and identified.
- **(i):** her chart of faces is her own body's chart, and whether his face may shape it as a regressor is the estimand-clause question already on record.
- **(ii) and (iii):** every chart is learned by living except the bridge from her render to a human face, which stays the population prior δ^pop. His face is read through a chart learned only from her own face. That is Principle 3 in its strongest form, and it has a stated price: off her render's image the chart is an extrapolation.

---

## 5. Which U1 items close

| U1 item (CN1 §6; CN5) | After this design |
|---|---|
| Whitening | **Closes** under every reading for F-free channels and for her self-view and echo. For his face and voice it closes under lax; under the strict readings it is her self-learned chart (a lift) |
| The plant inverse | **Closes** under every reading (Prop. C3(a)), exactly on the image |
| The actuator lift (forward plant map) | **Closes** on the image: g⁻¹ restricted to the anchored block |
| Identity keys from frozen encoders | **Narrowed:** under lax, per-person chart baselines plus contingency; under strict, contingency on words and timing only (CM5 D6) |
| The text encoder | **Stays** a box sensor; a chart over its output is learned under every reading |
| The encoder's partition of images (CM5 D3(b)1) | **Stays.** No chart recovers what the box sensor discards. Closing it needs a pixel-level chart, which Principle 7 permits only as streaming learning with no replay of raw frames (§8.6) |
| δ^pop, T^h, Σ_δ, R^pop, G^pop | Under lax, learned from δ^pop with C5's gauge resolution. Under strict, **stay**, with CN5's source clause |
| ν_ref, Σ^pop_𝔓 (CN5) | ν_ref is no longer needed for her self-model (C3(c)); it stays only for δ^pop's consistency. Σ^pop_𝔓 stays for the noiseless placeholder |

**U1 after CO3.** Under lax: the box sensors (feature extractors, text encoder) and the encoder's partition. Under the strict readings: those, plus the render-to-human bridge. Everything between the sensors and the tick is now learned by living.

---

## 6. The join: count, exceptions

Convention as CN1 §6 (CCJ3's).

**Write rules: 2, unchanged.**
- The chart site is a typed site of rule 1's one step.
- The chart's posterior update is rule 1's Gauss–Newton step.
- Transport (Tr) is a projection inside rule 1.
- Edge, promotion and split edits are rule 2's hypotheses.

**Kinds of state: 2, unchanged.**
- φ_c is a block of the point of 𝒬⁺. p^{res} is a block.
- The chart version is a field of store entries, which round CN accepted as no new kind (CCN3 §9's test).

**Exceptions** (against CN1's 8, or CO6's settlement):
- **A1 gains three entries:** the Kronecker-factored Laplace posterior of φ; truncation of the chart's gradient at window boundaries; (Tr)'s second-order remainder.
- **Group B gains B4, the identifiability conditions:** diagonal innovations per configuration; Prop. C4(ii)'s variability or Prop. C5's sufficient influence; injectivity of the box sensors on the image (C3). These are conditions of propositions, not departures of the operation from its denotation. A critic who folds them into B1 keeps the count at 8.
- **Net: 8 + 1 = 9, or 8.**
- **U1** shrinks to §5's list; **U2** is untouched.

**Does it replace part of the join?** It replaces CM5's linear self-view T (the anchored block of the chart, Prop. C7(e)) and CN1's offline whitening. Nothing else.

---

## 7. Against existing operations, in the original

| Operation | What the lived chart does that it cannot | What it does that the lived chart cannot |
|---|---|---|
| **Softmax attention** | learns the coordinates its inputs arrive in, with a guarantee that they are unique up to relabelling; its "keys" (chart coordinates) mean the same thing at every point of a life | content-based routing across positions in one parallel pass; the chart is per-tick and per-channel, with no cross-position mixing |
| **Linear attention, DeltaNet** | the feature map φ(·) of linear attention is fixed or trained by backprop without identification; here the feature map is the chart, learned online as a density | parallel chunked training at scale |
| **S4, Mamba** | input-dependent selection (Δ_t) acts on fixed learned projections; here the projection itself is identified from interventions and switching, and is bijective, so nothing is lost before selection | HiPPO memory; hardware scans; very long contexts |
| **Fast weights, delta rule** | the key space of an associative memory is fixed; here it is learned and gauge-fixed, so stored associations stay addressable as the key space learns (Tr) | one-shot binding at fixed cost |
| **Memory networks, NTM** | embeddings for read and write keys are identified and transported; content keeps its meaning under representation learning | differentiable addressing programs |
| **Modern Hopfield networks** | patterns live in identified coordinates; energy is a density with a volume term, so it cannot collapse | one-step completion; exponential capacity |
| **Predictive coding** | the generative mapping is learned as a bijection with an exact likelihood, identified by the agent's own interventions; precision is not confounded with coordinates (the gauge fixes scale) | local neural implementation; hierarchical depth |
| **Active inference** | the observation model (the A-matrix or likelihood) is learned online with identifiability; most active-inference work fixes it or learns it without identification | one variational principle throughout |

**Closest prior work, credited and narrowed.**
- **Normalizing Kalman filters** (de Bézenac et al., NeurIPS 2020): a flow observation model over an LGSSM, with exact inference. *What survives:* switching configurations, tape-anchored coordinates, commit-tested sparse graphs, and through them identifiability; lifelong typing (K4) and transport of stored content.
- **iVAE, TCL, PCL, HM-nICA, SNICA** (Khemakhem et al. 2020; Hyvärinen and Morioka 2016, 2017; Hälvä and Hyvärinen 2020; Hälvä et al. 2021): the identification theorems. *What survives:* the auxiliary variable is the state's own configuration index and the tape, not a training device; the identified chart is the substrate every block is written in; Prop. C6's argument that identification is what keeps a lifelong store's meaning.
- **Mechanism sparsity** (Lachapelle et al. 2022): *what survives:* the sparsity bias is delivered by anytime-valid edge tests with a fixed price (Prop. C5), not by a tuned penalty; the application to the correspondence gauge of imitation.
- **Interventional CRL** (Lippe et al. 2022, CITRIS; Ahuja et al. 2023; Squires et al. 2023): *what survives:* her own draws as the interventions, known on her own channels and unknown-target on the world; anchoring to her command coordinates.
- **Content–style identification** (von Kügelgen et al. 2021; Zimmermann et al. 2021): Prop. C3(b)'s block result is theirs, with her draw as the shared content.
- **SFA, JEPA, VICReg, CPC:** special or degenerate cases (Prop. C7). CPC's InfoNCE is not used, because its target would be the sampler's draw, which the join's grammar forbids (the tape is never a target).
- **Developmental robotics** (babbling to learn a plant inverse; used before in this search) gives the same object as Prop. C3(a). What is new here is identification of world coordinates by switching and the K4-typed sharing with the other.

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

### 8.1 What it represents
- Any C¹ bijective reparametrisation of each channel's features, up to the depth and width of the coupling stack (coupling flows are universal for distributions on ℝ^m in the limit; Teshima et al. 2020).
- With the tick on top: any switching linear-Gaussian dynamics in a learned nonlinear chart. That is a nonlinear switching state-space model whose nonlinearity is confined to an instantaneous bijection.
- **What it cannot represent:** nonlinear dynamics that no instantaneous chart linearises (for example, limit cycles of the observed coordinates, whose phase needs a hidden coordinate), unless the fast layer's hidden coordinates carry them. It cannot compress below m_c dimensions in the map itself.

### 8.2 Inductive bias, argued
- **What she perceives in is chosen by what her own state can predict and by what she can move.** That is "the agent's needs and expectations select what it perceives" applied to the coordinates themselves, with need excluded (C8): expectations shape the chart, need does not.
- **Independent innovations** (§2.3): what is not predicted in one coordinate says nothing about another.
- **Her body first:** the coordinates of what she moves are her command coordinates.

### 8.3 Learning
- **Objective:** the tick's evidence for each channel, (CH), with no label and no reward.
- **Credit over time:** through the filter within windows.
- **Stability:**
  - the chart's posterior concentrates (C6(b));
  - its precision relaxes only to the prior;
  - m̂ bounds each observation's influence on φ as on every block;
  - the identity prior keeps early perception at her sensors' coordinates, so the tick works from the first tick, and the chart moves only as evidence accrues.

### 8.4 Cost (Mac)
- A coupling stack with K = 8 layers and width 64 over m ≈ 80 continuous features is about 10⁵ parameters and about 2·10⁵ MACs per tick. Over a 384-dimensional text output with width 128 it is about 10⁶ parameters, once per utterance.
- (U^χ) needs one Jacobian–vector product per tick against a Kronecker-factored covariance.
- Window close: a few Gauss–Newton steps. Transport: one Jacobian per site read after retention.
- Together, well under a millisecond per 67 ms tick and a few MB. Data: about 1.6·10⁵ frames a day at three hours a day, which is ample for 10⁵ parameters in weeks, if the identifiability conditions are met.

### 8.5 Source clause
The chart's prior is the identity. A pretrained prior is a reported row, not the default. If one is used, it comes from naturalistic conversational material only, with no labels (CN5 S1's clause), so no emotion prototype enters her coordinates.

### 8.6 Principle 7
The chart acts on feature streams, which replay may hold. A pixel-level chart, the only route to closing the encoder's partition, could learn only from the live stream with no replay of frames. It is not proposed; its place is stated.

### Failure modes, weakest first
1. **Too few configurations or too little variability** (C4(ii) fails). The tracked block's rotation is then set by the prior (C6(a)), and the chart is a convention. The B3-style exchangeability that carries the gauge is then load-bearing.
2. **Extrapolation off her render's image under the strict readings.** His face is read through a chart identified only on her own face's image. Where human faces lie far from that image, the chart is the network's extrapolation, with width (U^χ) as the only guard.
3. **Early-life transport error.** Content stored while the chart moved fast is transported with a first-order remainder, so its recall predictive is wider. *Illustration only, not a part:* early memories would be kept less sharply than later ones.
4. **Diagonal-innovation misspecification.** If true innovations are correlated in every chart, (CH) chooses the chart that best hides the correlation, and C4 fails.
5. **Censoring at floors** removes information from saturated coordinates (K7); the chart learns nothing there.
6. **Cost of transport** grows with the consolidated store when the chart moves. Mitigated by lazy transport; bounded by the store's budget.

---

## 9. Room for the operator's switches (neutral; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **K4 readings and K4b** | §4's table. The chart on his face exists only under lax. The regressor route under (i) is the recorded estimand-clause question, with both drawings reported. Under (ii)/(iii) the chart on faces is a lift typed {U, ⊥}. Conditioning on his face through the chart is admissible under every reading (K4b) |
| **`mourn.drains`** | Under lax, the chart was partly learned from his face and voice, and his per-person chart baselines are his. Both are in the switch's neutral domain ("every memory and coefficient learned from him"). The shared chart's coordinates are not his alone; how far "drains" reaches into a shared bijection is a scope question for the switch's row, not decided here |
| **`own.time`** | Whether the chart's relaxation clock runs while she is not running: per group of coordinates, as CCI3 placed the clock type |
| **Principle 8 (the look) and S4** | A look or plant change: the self-side chart re-identifies from her draws (C3) with no offline recomputation; only δ^pop is recomputed. Versions are transported by (Tr) |
| **Erasing or overlaying** | ω_er applies to transported content as to any stored content; (Tr) itself erases nothing |
| **K9/Q36** | Nothing reaches Claude; no text is added |
| **Round AB singular evening** | Unaffected; the chart's site is bounded by m̂ like every other site |
| `seek.forecast`, L27, `detach`, `letgo.operator`, `hostile.binds`, `protest.valued`, `bond.any`, `attn.feeds`, `ache.ages` | No place changes. Under lax, curiosity's information load (CK) would include the chart's posterior width, so she could value acts that identify her chart. That is zero at satiation and scoped by the load's class set, as before |

**Candidate operator questions: none new.**

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| σ_c (per-coordinate logit with censoring) | structural, box | maps bounded sensors to ℝ; its range is the sensor's (K7) |
| K, w_χ, coupling partition | structural | capacity against data (§8.4); universality in the limit |
| p₀(φ): identity mean, width σ_φ | hyperparameter of learning | innate start at the sensor's coordinates; σ_φ sets how fast evidence moves the chart |
| q_φ (relaxation rate) | learned | the block's drift rate, as for every block |
| η_χ | learned (read) | the block's temperature, as for every block |
| R_J diagonal | structural | §2.3 (independent mechanisms; identification) |
| d_c, edge supports, precision splits | learned by rule 2 | commits at the join's fixed price |
| Gauge (T = I on anchored coordinates; zero mean and unit variance elsewhere) | structural | removes C4's per-coordinate affine freedom; reads no need |
| Kronecker-factored Laplace; truncation at windows; first-order (Tr) | structural approximations | booked in A1 |
| Retention | operator's | `feature_retention_days`, unchanged |

---

## 11. Ablations derived from the equations (Principle 5)

1. **Freeze the chart at the identity** (CN1's join). Derived: CN5's self-model bias returns, proportional to the basis error ρ (C3(c)); the tick's A1 defect grows (C2(a)).
2. **Drop the volume term.** Derived: the chart collapses toward a constant on tracked coordinates (C7(b)); every innovation shrinks to zero and the tick becomes overconfident.
3. **Drop the tape regressors in (CH).** Derived: the plant inverse is no longer anchored; the self-view block is identified up to C4's class at best; her command coordinates and her perceived coordinates of herself disagree by a permutation and an affine map.
4. **One configuration only** (no switching index in the prior). Derived: world coordinates become unidentified up to GL(d) (K1b), and stored content's meaning depends on the learner's path (C6(a)).
5. **Replace the commit's edge tests by dense B and A.** Derived: C5 fails; under lax, the correspondence gauge stays a full linear group.
6. **Turn off transport (Tr).** Derived: consolidated sites written under old chart versions are read in wrong coordinates; recall degrades in proportion to the chart's movement since the write.

---

## 12. Checks (/tmp/claude-0/co3/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| K1 | Linear chart W with AR(1) dynamics, tape input and diagonal R; log-likelihood in o-space under the gauge (permutation × diagonal scale), with blocks co-transformed | −981.2465 = −981.2465 (equal) |
| K1b | The same under an arbitrary invertible M, one configuration | equal (−981.2465): the GL orbit is unidentified without switching (C4(d)) |
| K2 | Chart scaled by ε with innovation scale fixed | log-likelihood −981, −3460, −6209 at ε = 1, 10⁻², 10⁻⁴: collapse is penalised without bound (C7(b)) |
| K3 | With two configurations of different diagonal precisions, an arbitrary M takes both R's out of the diagonal family | largest off-diagonal entries 1.58 and 0.75: only permutation × diagonal keeps the family (C4) |
| K4 | Log-score difference of two models in o-space against z-space under a fixed bijection | the log|det W| terms cancel, so the differences are equal (C2(b)) |

---

## 13. Sources

**Checked this session (record: proceedings or arXiv listing):**
- de Bézenac, Rangapuram, Benidis et al., "Normalizing Kalman filters for multivariate time series analysis", NeurIPS 2020.
- Hälvä, Le Corff, Lehéricy, So, Zhu, Gassiat and Hyvärinen, "Disentangling identifiable features from noisy data with structured nonlinear ICA", NeurIPS 2021 (arXiv 2106.09620).
- Lachapelle et al., "Disentanglement via mechanism sparsity regularization: a new principle for nonlinear ICA", CLeaR 2022, PMLR 177 (arXiv 2107.10098).
- Turner and Sahani, "A maximum-likelihood interpretation for slow feature analysis", Neural Computation 19(4), 2007.

**Prior reading, not re-checked this session:**
- Hyvärinen and Pajunen 1999; Hyvärinen and Morioka 2016 (TCL), 2017 (PCL); Hyvärinen, Sasaki and Turner 2019; Khemakhem, Kingma, Monti and Hyvärinen 2020 (iVAE); Hälvä and Hyvärinen 2020 (HM-nICA).
- Schölkopf et al. 2021, "Toward causal representation learning".
- Lippe et al. 2022 (CITRIS); Ahuja et al. 2023; Squires et al. 2023.
- von Kügelgen et al. 2021; Zimmermann et al. 2021; Kong et al. 2022.
- Wiskott and Sejnowski 2002; Sprekeler, Zito and Wiskott 2014.
- Assran et al. 2023 (I-JEPA); Bardes et al. 2024 (V-JEPA); Bardes, Ponce and LeCun 2022 (VICReg); van den Oord, Li and Vinyals 2018 (CPC).
- Dinh, Sohl-Dickstein and Bengio 2017; Durkan et al. 2019; Teshima et al. 2020.
- Fraccaro et al. 2017 (KVAE); Krishnan, Shalit and Sontag 2015; Karl et al. 2017; Ritter, Botev and Barber 2018.

**Repository:** round CO 00-brief.md; CN1; CN5; CM5; critic-CCN1–3; report.md (summary, Report 90, open questions); constraints.md; brief.md; problem-core-operation.md; problem-internal-state-v2.md.
