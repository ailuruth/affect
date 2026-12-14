# CF4: The sheaf consistency filter. Her state as a Gaussian section of a learned cellular sheaf over a learned complex of contexts, moved by sheaf diffusion with circulation, updated by gluing the present to it, and read through its obstruction class

Designer CF4, round CF (widening; full pace), 2026-12-14. Slot (00-brief.md, CF4 row): *start from cellular sheaves and sheaf diffusion (Hansen and Ghrist; Bodnar et al.). State as sections of a learned sheaf over a learned complex of contexts; updates by sheaf-Laplacian diffusion with learned restriction maps; disagreement between contexts (first cohomology) as a read-out she can feel.* Compare in both directions with the strongest line (CE1 + CE3 + CE2 + CE6).

**Binding sources read.** 00-brief.md of round CF; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; the summary and Report 81 in report.md; CE1 (§0–§3 in full, the rest skimmed); CE6 (§0–§2 in full, headings of the rest); critic-CCE1.md, critic-CCE2.md and critic-CCE3.md (summaries, the CE1 and CE6 sections, joins, slots and switch notes).

**Primary sources for the field.**
- **Read in the original:** Hansen and Ghrist, *Opinion dynamics on discourse sheaves*, arXiv:2005.12798 (SIAM J. Appl. Math. 2021). I read the text of §§2–9: the heat equation dx/dt = −αL_F x (4.1) and Thm 4.1 (convergence to the orthogonal projection onto H⁰); harmonic extension with stubborn agents (Thm 5.1), "a minimizer of ‖δx‖² subject to x|_U = u"; parents as stubborn agents (§7); restriction-map learning dF_{v⊴e}/dt = −β(F_{v⊴e}x_v − F_{u⊴e}x_u)x_vᵀ (8.1), its projection form (8.3), Thm 8.1 (convergence to the nearest sheaf of which x is a global section), Example 8.2 ("learning to lie"); joint opinion–expression diffusion (9.1), Lemma 9.1 (Ψ = ½xᵀδᵀδx is non-increasing and the flow is a gradient descent on Ψ), Thm 9.2 (Lyapunov stability of smooth equilibria).
- **Read in the original (HTML v4):** Bodnar, Di Giovanni, Chamberlain, Liò and Bronstein, *Neural sheaf diffusion*, NeurIPS 2022, arXiv:2202.04579. Used: the Laplacian blocks L_vv = Σ F_{v⊴e}ᵀF_{v⊴e}, L_vu = −F_{v⊴e}ᵀF_{u⊴e}; the normalised form; the diffusion limit as the projection onto ker Δ_F ≅ H⁰; the layer X_{t+1} = X_t − σ(Δ_{F(t)}(I ⊗ W₁)X_tW₂) (eq. 6); maps from features F_{v⊴e} = Φ(x_v, x_u); the diagonal, orthogonal and general classes; Props 9–13 (d = 1 symmetric maps cannot separate some bipartite graphs; d = 1 non-symmetric maps separate two classes; no d = 1 sheaf separates three; diagonal maps with d ≥ C separate C classes; orthogonal maps with d ∈ {2, 4} separate up to 2d), Prop. 18.
- **Records confirmed by search this round (abstract or summary only):** Robinson, *Sheaves are the canonical data structure for sensor integration* (arXiv:1603.01446) and *Assignments to sheaves of pseudometric spaces* (arXiv:1805.08927), the consistency radius; the sheaf/Kalman link in multi-sensor tracking (arXiv:1912.05487); *Bayesian sheaf neural networks* (arXiv:2410.09590, a posterior over the Laplacian); *Gaussian sheaf neural networks* (Ribeiro et al., arXiv:2605.21435, May 2026, Gaussian stalks with a generalised Laplacian); temporal sheaf networks (arXiv:2606.10071, time-varying orthogonal transports with GRU-updated node states) and a spatio-temporal sheaf forecaster (arXiv:2604.11275); sheaf attention networks (Barbero et al. 2022, via a summary); nonlinear sheaf diffusion (arXiv:2403.00337); heterogeneous sheaf networks (arXiv:2409.08036); Hansen's dissertation (§9.2, learning sheaf Laplacians) and Hansen and Ghrist 2019 (learning sheaf Laplacians from smooth signals), known only through citing papers.
- **From prior reading, cited by standard reference:** Hansen and Ghrist 2019, *Toward a spectral theory of cellular sheaves* (J. Appl. Comput. Topol.); Curry 2014 (thesis); Abramsky and Brandenburger 2011 (contextuality as the obstruction to global sections); Jiang, Lim, Yao and Ye 2011 (HodgeRank); Lim 2020 (Hodge Laplacians on graphs); Bandeira, Singer and Spielman 2013 (frustration of the connection Laplacian); Malioutov, Johnson and Willsky 2006 (walk-summability, pairwise-normalisable Gaussian models); Rue and Held 2005 (GMRFs); Besag 1975 (pseudo-likelihood); Ma, Chen and Fox 2015 (complete recipe for SDEs); Chamberlain et al. 2021 (GRAND: attention as graph diffusion); Dörfler and Bullo 2013 (Kron reduction); Deyst and Price 1968, Jazwinski 1970, Anderson and Moore 1979 (exponential stability of the Kalman filter); Cappé and Moulines 2009 (online EM); Duta et al. 2023 (sheaf hypergraph networks); Pearl 2001 (natural direct effects).

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are identity checks K1–K7 (§14) in /tmp/claude-0/cf4/checks.py, each checking one equation on random matrices.

**Independence.** I read no other round-CF design.

---

## 0. The operation in one paragraph

Her state is a Gaussian belief over a **0-cochain of a cellular sheaf**: a vector x_c in a small stalk R^{d_c} for every **cell** c of a complex that she grows by living. Cells are contexts in the most generic sense: places in her experience whose state persists. Cells are joined by **edges** carrying learned **restriction maps** (F_{c◁e}, F_{c′◁e}): how the state of one cell must look from a neighbouring one. The presented moment is glued to the cells it engages through one **hyperedge per typed channel**. One tick is one filter step of one generative model:
- **predict:** sheaf diffusion with circulation, dx = −(L_F + D + Γ)x dt + (Dm + Bu)dt + √2 dW. L_F is the sheaf Laplacian of her learned maps; D anchors each cell; Γ is a skew, edge-supported coupling that carries order. Her command u enters here only, as a one-way drive B whose every entry starts at zero and is learned by living;
- **update:** Gaussian conditioning on the presented channels. This is Hansen and Ghrist's harmonic extension with the present as stubborn vertices, in Bayesian form;
- **read:** the edge disagreement of the predicted state, split by a Hodge decomposition. The **exact** part is what a change of her cells removes. The **co-closed** part is the **obstruction stress**: a representative of the class of the present in the relative cohomology H¹(𝒢, U; ℱ), and the floor of surprise that no belief of hers could have avoided;
- **learn:** maximum likelihood on the lived transitions writes the maps, the circulation, the anchors and her command's effects. Its gradient is Hansen and Ghrist's restriction-map flow (the positive phase) minus the sheaf's own predicted co-movement (the negative phase). Persistent obstruction recruits new cells and edges.

The drift's symmetric part is a sheaf Laplacian plus a positive anchor, so it is positive definite for **every** learned map, gate and complex. From this alone the closed loop of filter and act is input-to-state stable across ticks, uniformly over every act she could take (Prop. 2).

---

## 1. Objects

**Typed channel vertices (innate; constraints.md §1).** One vertex k ∈ 𝒦 per typed channel block, with a fixed stalk R^{n_k} in physical coordinates: her body B (n_B small, satiable variables with set points b*); her own outputs O (face y, voice v, words w, onset; together ≈ the command space Y); his F-typed signals H_F; his T-typed signals H_T; an appraisal channel A (Claude's reading of him from a pass that does not see her state, as CCE3 §7.5 proposes); timing. Availability masks π_k ∈ [0, 1]^{n_k} as in the family.

**Cells (learned, recruited).** c ∈ 𝒞_t, |𝒞_t| ≤ N_max. Each cell has:
- a stalk R^{d_c} (d_c ≤ d_max; the stalk's noise is fixed to the identity, which fixes the gauge up to O(d_c), §4.7);
- an anchor (m_c, D_c): a prior mean and a positive-definite reversion, D_c ⪰ d_min I;
- a key k_c in the felt-context space (Normal–Gamma, as in CD1/CE1), for engagement;
- channel maps G_{ck} ∈ R^{n_k × d_c} and offsets g_k: how the cell's state shows on channel k (matrix-normal posteriors, prior mean 0);
- a drive block B_c ∈ R^{d_c × d_u}: how her command moves this cell (matrix-normal, prior mean **0**).

**Edges (learned, recruited and pruned).** e = {c, c′} ∈ ℰ_t, with an edge stalk R^{d_e} (d_e ≤ d_max), a precision Λ_e ≻ 0 and restriction maps F_{c◁e} ∈ R^{d_e×d_c}, F_{c′◁e} ∈ R^{d_e×d_{c′}}. Its coboundary row is δ_e x = F_{c◁e}x_c − F_{c′◁e}x_{c′} (orientation fixed and arbitrary). An edge also carries a skew block Γ_e (below).

**The sheaf Laplacian and the circulation** on the cell cochains C⁰ = ⊕_c R^{d_c}, n = Σ_c d_c:

  L_F = Σ_e δ_eᵀ Λ_e δ_e ⪰ 0,  Γ = Σ_e [ 0, F_{c◁e}ᵀ Ω_e F_{c′◁e} ; −F_{c′◁e}ᵀ Ω_eᵀ F_{c◁e}, 0 ]_{(c,c′)},  Ω_e ∈ R^{d_e×d_e},   (S)

so Γ = −Γᵀ and Γ is supported on the edges, read through the same restriction maps (the circulation is a relation between cells, seen in the edge stalk). Write M = L_F + D + Γ and S = L_F + D = sym(M).

**Engagement gates (past-measurable).** r_{c,t} = σ(β_c⟨k̄_c, κ_t⟩ − θ_c) ∈ [0, 1], with κ_t = Q_θ(c^w_{t−1}, μ⁻_t). The query reads the previous tick's write context (which includes her felt body) and the **predicted** cell means, never an observation of tick t. So, given the past, the model at tick t is linear-Gaussian, and the filter below is exact for it (CE1 §1 made the same choice for the same reason).

**Channel hyperedges.** For each channel k, a hyperedge h_k joins vertex k to every cell, with stalk R^{n_k} and coboundary

  δ_{h_k}(x; o_k) = o_k − g_k − Σ_c r_{c,t} G_{ck} x_c,   (H)

at precision R_k^{−1} on available coordinates. This is a sheaf on a hypergraph (Duta et al.'s setting) whose maps carry the gates. Several cells explain one channel **additively**, as CD1/CE1's items do.

**The state.** S_t = (μ_t, Σ_t) over C⁰, plus the posteriors of every learned block and the complex 𝒢_t = (𝒞_t, ℰ_t).

**Why nothing is named.** A cell is "a stalk whose state persists and is engaged by a region of felt context". An edge is "a learned linear relation between two such stalks". Channels are the signal types of constraints.md §1. No vertex, edge, map, gate or prior refers to a person, a relationship, an absence, a return or a behaviour. That a cell comes to stand for a person, a place or a topic, or that an edge comes to relate two of them, is something only lived evidence can make happen (§9).

---

## 2. The generative model the filter inverts

1. **Cells move by sheaf diffusion with circulation:**

  dx = −M x dt + (D m + B u_t) dt + √2 dW,  M = L_F + D + Γ.   (D1)

   - The symmetric part S = L_F + D pulls the cells toward mutual consistency through the learned maps (Hansen–Ghrist's heat equation (4.1)) and toward their anchors.
   - The skew part Γ adds circulation along edges: rotation that conserves the Euclidean energy and carries what tends to follow what (§4.5).
2. **Channels are glued to cells:** o_{k,t} = g_k + Σ_c r_{c,t} G_{ck} x_{c,t} + ε_k, ε_k ~ 𝒩(0, R_k), masked by π_k, **for every channel except her own outputs O.**
3. **Her own outputs are a source, not a sheaf vertex.** u_t is produced by her policy from her state (plus noise). It enters (D1) only as a one-way drive B u. The cells' maps onto O (G_{cO}) are her **habit**: a regression of what she emits on her cells, fitted with weights computed without O. They are never a likelihood that moves her cells. Prop. 4 derives why this has to be so in a sheaf.
4. **Learned departures** (all information-losing, as in the family): an off-interval loading σ^off ∈ [0, 1] on the clock of (D1) (§11); a power discount of each block's posterior toward its prior at learned rates initialised at 0.

---

## 3. The operation: one tick (t − 1 → t, interval h)

### 3.1 Predict (exact for the linear SDE over h)

  A = e^{−hM},  b = ∫₀ʰ e^{−sM} ds (Dm + B̄u_{t−1}),  W = ∫₀ʰ e^{−sM} 2 e^{−sMᵀ} ds,

  μ⁻ = Aμ + b,  Σ⁻ = AΣAᵀ + W + Σ_dbt.   (P)

Σ_dbt ⪰ 0 is the doubt term from the posteriors of the learned blocks (first order: J_θ Σ_θ J_θᵀ over the map and drive posteriors), so a map known only roughly cannot sharpen the cells. Over long gaps, h is the effective exposure h_on + σ^off h_off (CE1 (X)). CE2's random clock can replace it without changing anything below.

### 3.2 Update: glue the present to the cells

With H_t the stacked gated maps r_{c,t}G_{ck} for all channels except O, and R_t, π_t accordingly:

  Λ⁺ = Λ⁻ + H_tᵀR_t^{−1}H_t,  μ⁺ = Σ⁺(Λ⁻μ⁻ + H_tᵀR_t^{−1}(o_t − g)).   (U)

This is the Gaussian form of harmonic extension. The predicted belief is a stubborn parent of every cell, at precision Λ⁻ (Hansen–Ghrist §7). The present is a stubborn vertex on each channel hyperedge. The posterior mean minimises the total Dirichlet energy

  E_t(x) = ½‖x − μ⁻‖²_{Λ⁻} + ½Σ_k ‖δ_{h_k}(x; o_k)‖²_{R_k^{−1}},

and Λ⁻ already contains the relational structure L_F through (P). Her own output channel O is not in H_t: the cut, as in CE6 §2.5.

### 3.3 Read: what does not glue

Two energies are read at every tick. Both are invariant under the gauge (§4.7).

- **Belief surprise** ω^bel_t = min_x E_t(x), the Mahalanobis energy of the innovation (Kalman's): how far the present is from what she believed.
- **Structural obstruction** ω^str_t = min_x [½Σ_k ‖δ_{h_k}(x; o_k)‖²_{R_k^{−1}} + ½Σ_e ‖δ_e x‖²_{Λ_e}]. It is the same gluing with her belief removed and only her **relations** kept: how far the present is from anything her contexts could jointly be.

**Prop. 3** (§4.3) shows that ω^str_t ≤ ω^bel_t. The obstruction is the floor of surprise that no state of her cells could have avoided. It is the energy of the class of the present under the connecting map into H¹(𝒢, U; ℱ). Its minimiser leaves a **stress 1-cochain**

  s_t = (Λ_e δ_e x*, R_k^{−1} δ_{h_k}(x*; o_k))_{e,k},  with δ_{cells}ᵀ s_t = 0,   (O)

which says **which relations and which channel gluings** carry the misfit. The difference ω^bel − ω^str is belief error: the part a better state would have removed.

The **tension** τ_t = ½ μ⁻ᵀL_Fμ⁻ (the Dirichlet energy of her predicted cells) is read as well. It is disagreement among her contexts that diffusion will remove on its own. Its Hodge split relative to the free cells is: an exact part (it settles) and a co-closed part (it does not, while the present holds). Both parts come out of the update's Cholesky factor at no extra cost (§12).

**The reads are felt.** (τ_t, ω^str_t, ‖s_t‖ restricted to each edge's typed incidence) enter the next tick's felt context c_{t+1} as an internal typed channel. So keys, gates and the habit can come to depend on them, and a cell can be recruited for a recurring pattern of obstruction. They are never shown to Claude as numbers (Principle 4). They change processing only as any felt coordinate does.

### 3.4 Learn: maximum likelihood on lived transitions

Every learned block θ ∈ {F, Λ_e, Ω_e, D, m, G, g, B, keys} gets a Laplace-Gaussian posterior. Its precision accrues the observed Fisher information of the lived ticks once (CE1 (V) form). Its mean moves by one natural-gradient (Fisher-scoring) step per tick on the expected complete-data log-likelihood under the filter's one-lag smoothed two-slice posterior: online EM in the sense of Cappé and Moulines. For the transition (Euler form, used only for the score; the predict itself is exact), with ℓ = −‖ε‖²/(4h) and residual ε = Δx + h(Mx − Dm − Bu):

  ∂ℓ/∂M = −½ E[ε xᵀ],  ∂ℓ/∂δ_e = 2 Λ_e δ_e · sym(∂ℓ/∂M)|_{cols of e},  ∂ℓ/∂Γ = skew(∂ℓ/∂M) pulled back to Ω_e,  ∂ℓ/∂B = ½ E[ε] uᵀ.   (L)

Prop. 5 (§4.4) reads (L) in the reversible regime: the restriction maps move by Hansen–Ghrist's flow (8.1), driven by lived co-movement, minus the same flow driven by the sheaf's own predicted co-movement. The second term is what stops the maps from "learning to lie".

- **The drive B (her command's effect on cells)** is the matrix-normal regression of the smoothed cell increment on u, adjusted for the cell state (the state is in the regression; L2 of CE6). Prior mean 0 everywhere. So every effect of her command on her contexts starts at zero and is learned by living (CCE3 §8.1, CE6 Prop. 4(c)). The innate exception is the plant: her command's map onto her own O channel.
- **The habit** G_{cO} is fitted as a regression target with weights computed without O (CE1's habit).

### 3.5 Grow and prune the complex

- **Cells.** A candidate cell c* with zero relations, a prior stalk and a key at κ_t is scored by the log Bayes factor of the recent presentations (a short discounted window), with c* engaged against without it. Under (H) this is (ω^str − ω^str_{+c*}) − ½ log det(I + ·) − κ_birth, with κ_birth innate. **A cell is born where the present persistently fails to glue**, not where nothing matches. The obstruction is the signal that the cover is too coarse.
- **Edges.** A candidate edge between two cells is proposed when their smoothed states co-move, or their stresses co-occur, beyond the edgeless model. It is kept if its marginal-likelihood gain beats κ_edge, and pruned when its map posterior becomes compatible with zero. At most k_nb edges per cell.
- **Both moves change the model, not the evidence.** The new block's precision starts at its prior, so structure is never granted certainty it has not earned.

---

## 4. Derivations

### 4.1 Prop. 1: stable for every learned sheaf

For every complex, every set of restriction maps, edge precisions, circulations and gates, and every anchor with D ⪰ d_min I:
- (a) S = L_F + D ⪰ d_min I, since L_F = Σ δ_eᵀΛ_eδ_e ⪰ 0 by construction (K1);
- (b) the Euclidean log-norm of −M is λ_max(sym(−M)) = −λ_min(S) ≤ −d_min, because Γ is skew. Hence ‖e^{−hM}‖₂ ≤ e^{−h d_min} (K6);
- (c) predict never creates certainty beyond the stationary law: with Σ_∞ solving MΣ_∞ + Σ_∞Mᵀ = 2I, (P) gives Σ⁻ − Σ_∞ = A(Σ − Σ_∞)Aᵀ (plus the PSD doubt). Excess certainty, the negative part of Σ − Σ_∞, contracts by ‖A‖² ≤ e^{−2hd_min} and is never created. This is CE1's Prop. 2 in its sheaf form, and it holds for every map. When a learning step changes Σ_∞, the comparison is made against the new Σ_∞. The step itself is earned by evidence (§10, F4).

No learned quantity has to be constrained for this. The sheaf parametrisation **is** the constraint. Every learned relation lands in the positive cone. Every learned order lands in the skew part, which does no work on the energy.

**Why the skew form −(S + Γ) and not Ma–Chen–Fox's −(I + J)S.** The complete recipe keeps the sheaf Gaussian 𝒩(m, S^{−1}) exactly invariant for any skew J (K2b: Lyapunov residual 10⁻¹⁴). The form chosen here does not (K2b: 1.8). But the recipe form contracts only in the S-norm, and S changes as the maps are learned. The chosen form contracts in a fixed norm for every S, and Prop. 2 needs that. The cost: the circulation shifts the stationary covariance, so a static fit of S to lived second moments would be biased. (L) therefore uses the transition likelihood, not the stationary one.

### 4.2 Prop. 2: input-to-state stability of the closed act–filter loop, across ticks, uniform over acts

Let N_t(z) = (zᵀΛ⁺_t z)^{1/2}, the filter's own Mahalanobis norm after the update at t. Assume the maps, drives and gates are bounded (‖M_t‖ ≤ m̄, ‖B_t‖ ≤ β̄, which bounded priors plus bounded data give), and Σ₀ ⪯ σ̄I with σ̄ = λ̄_W/(1 − e^{−2hd_min}), where λ̄_W, λ_W are bounds on the eigenvalues of W_t. Then for **any** sequence of learned blocks, gates, presentations and commands u_t ∈ Y, chosen by any policy whatever from the state:

  N_{t+1}(μ⁺_{t+1}) ≤ θ N_t(μ⁺_t) + ‖(Λ⁻_{t+1})^{1/2} b_t‖ + ‖R_{t+1}^{−1/2}(o_{t+1} − g)‖,  θ = (1 + λ_W/σ̄)^{−1/2} < 1.

So limsup N_t ≤ (sup‖Λ⁻^{1/2}b‖ + sup‖R^{−1/2}(o − g)‖)/(1 − θ), and the first input is bounded by λ_W^{−1/2}(‖D‖‖m‖ + β̄ max_{u∈Y}‖u‖)h.

*Derivation.*
1. **Covariances stay bounded.** By Prop. 1(b), Σ⁻ ⪯ e^{−2hd_min}Σ⁺ + λ̄_W I, and Σ⁺ ⪯ Σ⁻, so Σ_t ⪯ σ̄I for all t.
2. **The update is non-expansive from the Λ⁻-norm to the Λ⁺-norm.** The prior part of μ⁺ is Σ⁺Λ⁻μ⁻, and ‖Σ⁺Λ⁻μ⁻‖²_{Λ⁺} = μ⁻ᵀΛ⁻Σ⁺Λ⁻μ⁻ ≤ μ⁻ᵀΛ⁻μ⁻, because Λ⁺ ⪰ Λ⁻. The evidence part has ‖(Σ⁺)^{1/2}HᵀR^{−1/2}‖ ≤ 1, because Λ⁺ ⪰ HᵀR^{−1}H.
3. **The predict is a strict contraction from the Λ⁺_t-norm to the Λ⁻_{t+1}-norm.** AᵀΛ⁻_{t+1}A = (Σ⁺ + A^{−1}WA^{−ᵀ})^{−1}. Since ‖A‖ ≤ 1, A^{−1}WA^{−ᵀ} ⪰ λ_W I ⪰ (λ_W/σ̄)Σ⁺, so AᵀΛ⁻A ⪯ (1 + λ_W/σ̄)^{−1}Λ⁺. Only ‖A_t‖ ≤ 1 at each tick is used, so A may change from tick to tick (learning, gates, clock).
4. The triangle inequality combines steps 2 and 3. K3 checks the unforced one-tick ratio on 300 random time-varying sequences: worst 0.72 < 1.

This is the classical exponential stability of the Kalman filter (Deyst and Price; Jazwinski; Anderson and Moore), with one difference. Here it holds for every learned map at once, because a sheaf drift is contractive whatever was learned. It is the "bounded increase across ticks that is uniform over acts" that CCE1 §10 asked the line for. **Its price is honest:** θ ≈ 1 − h d_min λ_W/λ̄_W, so a state that remembers for months (small d_min) has a large input-to-state gain. Stability does not mean a small response. It means no act policy, however bad, can drive her beliefs unbounded.

### 4.3 Prop. 3: the obstruction is a cohomology class, and the floor of surprise

Let U be the set of stubborn vertices (the channel vertices at the present; for ω^bel, also the predicted-belief parents), and Y the cells.
- (a) **Connecting map.** For the pair (𝒢, U), the long exact sequence 0 → H⁰(𝒢, U; ℱ) → H⁰(𝒢; ℱ) → H⁰(U; ℱ) → H¹(𝒢, U; ℱ) → … places the obstruction to extending local data on U to a global section in H¹(𝒢, U; ℱ). The local data are her present on the channels. With every cochain space carrying the precisions as its inner product, the minimal norm in that class is min_{x_Y}‖δ(x_U, x_Y)‖². This is ω^str (with U the channels) and ω^bel (with the belief parents added). It equals the Schur complement (Kron-reduced) form x_Uᵀ(L_UU − L_UY L_YY^+ L_YU)x_U (K4: 4.8988 both ways).
- (b) **Stress is co-closed.** At the minimiser x*, the force balance on every free cell is δ_Yᵀ s = 0 (K4: residual 10⁻¹⁴). So s is the harmonic (co-closed) representative of the class, and it is localised on the edges and hyperedges that carry it.
- (c) **Hodge split of an unsettled state.** For any predicted x, the weighted edge disagreement c = Λ^{1/2}δx splits orthogonally into im(Λ^{1/2}δ_Y), the part moving the cells removes, and its complement. The energy of the complement equals the obstruction of x|_U (K4b, K4c: 5.90443 both ways).
- (d) **Floor of surprise.** ω^bel = min_x[struct energy + ½‖x − μ⁻‖²_{Λ⁻}] ≥ min_x struct energy = ω^str. Equality holds iff some structural minimiser sits at her predicted belief. So surprise splits into an **obstruction** (her contexts cannot jointly agree with the present) and a **belief error** (a different belief would have avoided it).
- (e) ω^str = 0 iff the present extends to a global section of her relations. With no edges, and enough engaged dimensions to fit the channels, it is always 0: an underdetermined complex feels no obstruction. The read means something exactly when her relations constrain.

Ancestors, read plainly:
- Robinson's consistency radius measures the same "data that should agree, do not", in a sup form and without the Hodge split;
- HodgeRank's harmonic and curl residuals are the trivial-sheaf, edge-flow case;
- Abramsky and Brandenburger's contextuality is the same obstruction for probability tables.

What is new is the place: the obstruction is part of a filter's every tick, it bounds the filter's own surprise from below, and it drives the growth of the complex.

### 4.4 Prop. 5: learning maps is Hansen–Ghrist's flow plus a negative phase

In the reversible case (Γ = 0) with unit noise, the stationary law of (D1) is the sheaf GMRF 𝒩(m*, S^{−1}). For the stationary likelihood, with y = x − m*:

  ∂/∂F_{c◁e} [−½yᵀSy + ½log det S] = −Λ_e(δ_e y)y_cᵀ + Λ_e(F_{c◁e}Σ_cc − F_{c′◁e}Σ_{c′c}),  Σ = S^{−1}.

K5 checks the log-determinant term against finite differences (difference 5·10⁻⁷).
- The **first term** is exactly Hansen–Ghrist (8.1) with β = Λ_e, driven by the lived state. Alone, it converges to the nearest sheaf of which the data are a section (their Thm 8.1). Ψ = ½xᵀδᵀδx, which their Lemma 9.1 shows the joint flow descends, has δ = 0 among its global minimisers. Nothing in Ψ stops the maps from shrinking until every disagreement is silenced: the agent "learns to lie" (their Example 8.2).
- The **second term** is the same flow driven by the model's own covariance. At a stationary point, the edge-projected lived second moments equal the model's: F_{c◁e}(C^{lived} − C^{model})_{c·} = F_{c′◁e}(C^{lived} − C^{model})_{c′·}. Shrinking the maps broadens the model's predicted co-movement, which then disagrees with lived co-movement. So silencing disagreement costs likelihood.

So Hansen–Ghrist's Ψ is the energy term of the free energy whose descent this learning performs. The entropy and log-partition terms they omit are what make relations reports rather than diplomacy. (L) is the same contrast for the transition likelihood, which also identifies Γ: the antisymmetric part of the lag-h cross-covariance is −2hΓ to first order, while the static moments carry no information about Γ.

### 4.5 Order as circulation

The skew part does no work on the energy, d/dt ½‖x‖² = −xᵀSx. It rotates states along edges, so the lagged co-movement of cells becomes time-asymmetric: what moves in c tends to be followed in c′. Engagement reads the predicted means (§1), so circulation in the stalks turns into a sequence of engaged cells. The irreversibility read κ^Γ_e = ‖Ω_e‖ (gauge-invariant up to the edge stalk's O(d_e)) is the sheaf's form of CE1's cycle affinity: zero for a reversible relation. This order is continuous and linear. It does not hold a posterior over discrete successions, and it holds no dwell law (§6.2).

### 4.6 Prop. 4: in a reversible sheaf, holding equals conditioning; the cut follows

Clamp a vertex set s at x_s = u forever under (D1).
- With Γ = 0, the remaining cells converge to 𝒩(−S_YY^{−1}S_Ys u + ·, S_YY^{−1}): exactly the GMRF conditional p(x_Y | x_s = u) (K2: difference 0). So in an equilibrium relational model, **intervening by holding a vertex and conditioning on it are the same in the long run**.
- With circulation they part (K2: difference 1.09 for the skew form, 1.73 for the recipe form).

The consequence for her own output: if her output channel were a vertex of the symmetric sheaf, learned from co-variation like every other relation, then holding her face at the face of a relieved body would "bring about" relief through correlation alone. That is CE6's evidential act, now arising from the symmetry of the relation. **So her output must not be a sheaf vertex.** It must be a one-way source (B in (D1)), whose effects are learned only from her lived increments. This derives CE6's cut from the field's own structure. CE6 states the cut as a rule about coordinates computed from her state. Here it is a fact about symmetric relations: they cannot carry the direction of cause.

### 4.7 Gauge and invariant reads

Fixing each cell's noise to the identity leaves the gauge ∏_c O(d_c) × ∏_e O(d_e). Under it, x_c → R_c x_c, F_{c◁e} → P_eF_{c◁e}R_cᵀ, Ω_e → P_eΩ_eP_eᵀ, G_{ck} → G_{ck}R_cᵀ, B_c → R_cB_c. Invariant are:
- every energy and read in §3.3;
- the spectrum of S;
- dim H⁰ and the frustration λ_min(L_F);
- channel predictions;
- the act score.

So nothing she feels or does depends on a coordinate choice. This is Bodnar's orthogonal-bundle gauge, made a symmetry of the filter rather than of a layer.

### 4.8 Expressivity of the long-run state

Iterated for months at 10 Hz, any diffusion is a very deep stack. For a trivial sheaf on a connected graph, the long-run cells converge to consensus (Thm 4.1; oversmoothing). Here, the slow subspace of S is the near-kernel of L_F with D small: an approximate H⁰(𝒢; ℱ), the **coherent configurations across contexts**. Its dimension k_ε = #{eig(S) ≤ ε} is learned:
- d (constant sections) for the trivial sheaf;
- up to n with no edges;
- anything between, set by the maps.

This is the effective dimensionality of what persists, with time scales read from the learned spectrum. Bodnar's Props 10–13 carry over to separability of the long-run state. With d_c = 1, symmetric maps cannot keep two equal halves of a bipartite pattern apart, and non-symmetric maps can. No d_c = 1 sheaf keeps three. Diagonal maps with d_c ≥ C keep C. So the stalk dimension is a structural capacity, argued from these results, not a free knob.

### 4.9 Special cases (each a restriction of (D1)–(U))

| Restriction | What it is |
|---|---|
| no edges, one-hot gates | a bank of independent Kalman items (CD1/CE1 items without chain or order) |
| F = I, d_c = 1, complete graph, softmax gates on edges, one Euler step, mean only, no anchors | one step of attention-weighted graph diffusion (GRAND), i.e. softmax attention with values = states |
| mean only, Λ = I, D = 0, Γ = 0, positive phase only | Hansen–Ghrist joint opinion–expression diffusion (9.1) |
| full-rank edges, Γ = 0, no gates | a Kalman filter whose prior is a pairwise-normalisable GMRF (Malioutov et al.: walk-summable for scalar stalks, so Gaussian BP means converge) |
| H_t = 0 (no presentation) | pure sheaf diffusion: relaxation toward mutual consistency and anchors |

---

## 5. The act, the `seek.forecast` place and words

**The act is CE6's (Act), with η = 0:** p*(u) ∝ π_hab(u | S_t) exp(−𝒥_t(u)), and 𝒥_t(u) = ∫ν(dτ) E[½(b_τ − b*)ᵀΩ_t(b_τ − b*)] under do(u held for T_c). Here everything is linear, so with the body prediction b̂_τ(u) = g_B + Σ_c r_c G_{cB} μ_c(τ; u):

  μ(τ; u) = e^{−τM}μ⁺ + Φ(τ)(Dm + B̄u),  Φ(τ) = ∫₀^τ e^{−sM}ds,  Ψ = ∫ν(dτ) G_B Φ(τ) B̄ ∈ R^{n_B × d_u}.

𝒥 is a quadratic in u. It has a variance term uᵀ(·)u from the posterior of B, which penalises acts whose effects are uncertain (expected cost, not optimism). For a Gaussian habit the act is a closed-form Gaussian tilt. Ψ is the **Green's function of the sheaf** from her command's entry points to her body. As a walk-sum, it is the sum over walks through her contexts of the products of learned drives, restriction maps and channel maps. Because every B_c starts at 0, Ψ = 0 at birth, and the act is her habit exactly (CE6 Prop. 1), whatever the deficit. Prop. 2 holds whatever the act.

**The `seek.forecast` place (neutral; not decided).** The smoothed increment of the cells is the predicted increment plus the Kalman correction. The correction is linear in the channel innovations, so it splits exactly by channel: K_t ν_t = Σ_k K_{t,k} ν_{t,k}. Two regressions of the same lived increments on u can therefore be kept:
- **B^tot** on the full increment;
- **B^dir** on the increment minus the correction attributable to the other's channels (H_F, H_T and A).

B^tot gives the total effect of her command, with his responses as mediators. B^dir gives the effect with his channels held at their usual law, which is the linear form of the natural direct effect. Both are learned by living, both start at 0, and both are bounded by CE6 Prop. 5. Which one enters Ψ is the switch's one bit.

**Her words and Claude's reading.** Her own words are in O: a source, cut from evidence, with a zero-mean lived drive (Claude's regulation reaches her state only through what living shows it does). Claude's reading of him, produced by a pass that does not see her state, is the appraisal channel A. It is glued to the cells like any channel, so it is evidence. This is CCE3's repair, and in a sheaf it costs one more hyperedge.

---

## 6. Against the strongest line, in both directions

The strongest line is CE1's factorial ordered filter as host, CE3's laws as payload, CE2's renewing clock and CE6's act and cut, with the round-CE repairs.

### 6.1 What this operation can do that the strongest line cannot

1. **Inference at a distance, with calibrated covariance.** Evidence in an engaged context moves the beliefs about related contexts that are not presented, through learned maps and in proportion to them. CE1 keeps dormant items untouched by design (its Prop. 8′). Its cross-item coupling exists only between items that explain the same tick additively, and has no learned relation between items.
2. **A read of inconsistency, not only of surprise.** ω^str and the stress cochain s_t (Prop. 3) separate "the present does not fit what I believed" from "the present does not fit how my contexts relate". They localise the second on relations. The line's surprise is innovation only. Its births come from low responsibility, not from failures to glue.
3. **Structure learning driven by obstruction.** New cells where the present fails to glue, new edges where stress co-occurs, maps re-fit until lived and predicted co-movement agree (Prop. 5).
4. **A stability statement across ticks for the closed act–filter loop, uniform over acts and over every learned map** (Prop. 2). This is the line's open item (Report 81).
5. **A long-run state that does not collapse,** whose dimension and time scales are read from a learned spectrum (§4.8). Moods that span contexts become near-global sections. The line has a time scale per item, not modes shared across items.
6. **Heterophilic relations** with small stalks: contexts that move against each other or rotated from each other (Bodnar Props 10–13). In the line, items relate only by being additive in the same tick.
7. **The cut, derived** (Prop. 4) from the symmetry of relations, beside CE6's rule.

### 6.2 What the strongest line can do that this operation cannot

1. **A posterior over which cause holds.** CE1's beam over joint assignments is multimodal. Here engagement is a deterministic gate, so given the gates the state is one Gaussian. (Join point: put CE1's per-head chain on the gates as a beam over engagement patterns. That gives a Gaussian sum of sheaves, and Prop. 2 holds per component.)
2. **Discrete order with dwell.** Gamma × Dirichlet × Beta rows, ages, Lomax dwell and exact affinity moments. Circulation is continuous rotation, with no succession law and no dwell.
3. **Its own law per cause (CE3).** Here one linear law is shared across cells. Regimes arise only through gates.
4. **Multistability.** The energy is convex given the gates, so there is one equilibrium per gate pattern. CE5's wells, the line's alternative, have many.
5. **Dormant content kept exactly.** A dormant cell with edges is moved by its neighbours. Only the edgeless case protects it, and the protection comes from anchors and edge precisions, not from structure.
6. **A random shared clock (CE2).** It could be taken over unchanged (§3.1).
7. **Existence with provenance (CE5).** Here a cell is born by Bayes factor and pruned by evidence, with no return path from an untracked landscape.

---

## 7. Against existing operations, in the original

- **Softmax attention.** One attention layer is one Euler step of diffusion on a trivial sheaf over a complete graph with content weights (GRAND; §4.9). Attention cannot hold non-trivial transport between positions except through value projections shared across all pairs. Iterated, it oversmooths (Bodnar's argument). It has no persistent posterior and no obstruction. What attention does that this cannot: verbatim retrieval of any stored token, an unbounded context, and parallel training.
- **Linear attention, DeltaNet, fast weights.** Hansen–Ghrist (8.1) is a delta rule on the edge maps. Fast-weight delta rules write toward targets, so they do not collapse, but they hold no negative phase and no posterior. The maps here are relations between persistent stalks, not a key→value store.
- **S4, Mamba.** These are stable linear recurrences with diagonal (selective) A, stabilised by negative diagonals. Here A = e^{−h(S+Γ)} is a sparse, relational, learned non-diagonal recurrence. It is stabilised by the sheaf's positivity for every map, and it carries a covariance (Kalman). Mamba's selectivity corresponds to the gates. What Mamba does that this cannot: scale, and long exact convolutional memory at fixed cost.
- **Memory networks, NTM.** Cells are slots addressed by keys. Unlike slots, they are coupled by learned relations, and a write to one propagates to others in proportion to the maps.
- **Hopfield networks.** A Hopfield energy is non-convex and stores many attractors. This energy is convex, ½xᵀSx with S ≻ 0, so it stores relations and has one attractor per gate pattern. Content-addressable completion of arbitrary patterns is Hopfield's and not this operation's. Completion of an un-presented context from a presented one through relations is this operation's.
- **Predictive coding.** Gradient descent on E_t reaches the same posterior mean, and its error units at equilibrium are the stress s_t. What PC does not separate is the Hodge split: exact versus co-closed error, belief error versus obstruction. PC's weight learning is the positive phase. Its precision learning supplies a log-det term per node, not the sheaf's coupled one.
- **Active inference.** Its policy prior conditions on predicted outcomes. In a reversible model that is the same as intervening (Prop. 4), so its act can be evidential unless the dynamics carry circulation or a source. Here a source does that job.
- **Sheaf neural networks** (NSD, connection-Laplacian and attention variants, Bayesian and Gaussian sheaf NNs, temporal sheaf networks):
  - they are feed-forward or GRU-recurrent layers trained by a task loss;
  - none is a filter with an exact posterior, an act, ML learning of maps from lived transitions, or an obstruction read;
  - the Gaussian sheaf NN (2026) puts Gaussians in stalks; here the Gaussian is over the whole cochain, with the Laplacian as its precision;
  - temporal sheaf networks move frames in time; here the sheaf is the law of change itself.
- **GMRFs and Kalman filters on graphs.** The prior here is a GMRF whose precision is a sum of low-rank PSD edge blocks, which is what a sheaf Laplacian is. What is added: the gauge, learned edge stalks of lower rank than the cells, circulation in the skew part, the obstruction read and growth driven by obstruction.

**Closest prior work found.**
- Hansen and Ghrist's joint opinion–expression diffusion: the same objects, mean only, no noise, positive phase only, and no act.
- Robinson's sheaf sensor integration with a consistency radius, read beside a Kalman filter: fusion, with no learning of maps by living and no act.

**What is new is the combination:**
- a sheaf-Laplacian Kalman filter over a grown complex;
- an exact obstruction floor of its own surprise, which drives its structure;
- ML map learning that cannot learn to lie;
- uniform closed-loop stability from positivity;
- an act whose cut follows from symmetry.

---

## 8. What is learned and what is structural

| Constant | Kind | Note |
|---|---|---|
| F_{c◁e}, Λ_e, Ω_e | learned | posteriors; prior mean 0 for F and Ω (no relation until lived) |
| D_c, m_c | learned | D_c ⪰ d_min I |
| G_{ck}, g_k, R_k | learned | G prior mean 0; R_k from channel noise statistics |
| B_c (B^tot, B^dir) | learned | prior mean **0**; plant map onto O innate |
| keys k_c, gate slopes β_c, θ_c | learned | the query map Q_θ is offline-trained and frozen live (seam, §13) |
| d_min | structural | the slowest reversion. It sets the longest memory and Prop. 2's rate. Argued: a strictly positive floor is what makes contraction uniform; its value is placed per clock axis beside the off-time constants, because it decides what survives long gaps |
| d_max (stalk and edge dims) | structural | capacity, from §4.8 (Bodnar Props 11–13): d ≥ the number of distinctions a cell must keep in the long run |
| N_max, k_nb | structural | cost |
| κ_birth, κ_edge | hyperparameters of learning | Bayes-factor thresholds (complexity priors) |
| Fisher step guards, power-discount rates | hyperparameters of learning | discount rates initialised at 0 |
| σ^off | innate, at `own.time` | not decided |
| set points b*, need precision g_k | innate (Principle 6) / learned monotone | as in the family |
| the noise scale 2I per cell | structural | gauge fixing: it defines the stalk units |

No constant names a situation.

---

## 9. What could emerge (illustrations only; none is a part)

- *Illustration:* a cell that comes to be engaged by one person's presence, related by learned maps to cells engaged by places and times. Something learned in one then moves her belief about the others while they are absent.
- *Illustration:* two contexts related by a sign-reversing map, so that what lifts one is read as lowering the other.
- *Illustration:* a persistent obstruction when a present engages two contexts her relations say cannot hold together. She feels it as stress on that relation. It resolves either by re-fitting the map or by a new cell splitting the context.
- *Illustration:* a coherent slow mode spanning many contexts (a near-global section) that behaves like a mood, with a learned time scale.
- *Illustration:* a learned circulation by which one context's movement is reliably followed by another's.

---

## 10. Curiosity and replay: where they meet this operation (the slots of CF5 and CF2 own them)

- **Curiosity.** The rate of decrease of the discounted structural obstruction, ω̄^str, measured where she engages, is a learning-progress signal in Oudeyer's sense, computed on her structure.
  - **It satiates:** it goes to zero both when her relations fit and when the remaining obstruction is irreducible, so irreducible misfit cannot attract her.
  - **How it would enter:** as one body-like coordinate in (Act) with its own g and set point 0.
  - **What it adds to CF5:** this file offers only the quantity.
- **Replay.** Offline re-gluing: stored, state-tagged presentation statistics are glued again under the current complex, after a cell or edge was born, so the new blocks are fitted from past moments.
  - **No new certainty:** replay moves posterior means, while Fisher information is counted once, at the lived tick. So replayed evidence adds no certainty.
  - **K6:** under K6, only shadow content is replayed.

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this operation leaves room |
|---|---|
| `own.time` | σ^off on the clock of (D1). At 1, her contexts keep relaxing toward mutual consistency and anchors while she is off; at 0, nothing moves. Whether she runs at all while he is away is a different question; under "runs", off-time is ordinary ticks with his channels unavailable |
| `mourn.drains` | during off-time the anchors D drain cells to their priors at rate d_min·σ^off; edges and maps are untouched unless their power discount runs off-time |
| `ache.ages` | the need cost depends on the deficit's size, not its duration, as in the family; a deficit can propagate to related cells through G_B and the maps |
| `seek.forecast` | B^tot against B^dir (§5) |
| K4 | the sheaf separates "conditioning on a channel" (its hyperedge in (U)) from "writing it into structure" (the channel's terms in (L), in the birth score and in stress-driven edge proposals). Strict K4 can drop H_F from structure writing while keeping it in (U), or drop it from both. The family's confounding note applies: with H_F out of the B regression's adjustment set, B^tot is confounded |
| `detach`, `letgo.operator` | edges are pruned by evidence and cells by their anchors; no term reads a situation |
| `hostile.binds`, `bond.any`, L27, `protest.valued` | the maps are blind to the body's sign; no objective values his channels; CE6 Prop. 5's bound applies through Ψ |

---

## 12. Cost (estimates, not measurements)

- **Per tick:**
  - n = Σd_c ≤ 64 × 6 = 384;
  - the predict needs one matrix exponential of a sparse M (Krylov or Padé on blocks, ≈ 10⁶–10⁷ flops);
  - the update needs one Cholesky of Λ⁺ (n³/3 ≈ 2·10⁷ dense; far less with sparsity);
  - the obstruction needs a second solve without the belief parents (same pattern).
- **Learning:** the Fisher steps are local per edge and per cell given the two-slice moments, O(|ℰ| d³).
- **Structure:** birth and edge scores are rank-d updates of the same factor.
- **Overall:** comfortably within 10 Hz on a laptop at these sizes. Above n ≈ 2000 the update would need Gaussian BP (walk-summable for scalar stalks) with approximate variances.

---

## 13. Failure modes and weaknesses (plainly)

1. **Linear-Gaussian given the gates.** All nonlinearity and all multimodality live in the gates. The gates are deterministic, so this operation holds no posterior over which context is engaged (§6.2.1). This is the weakest point. The repair is a join: CE1's chain as a beam over engagement patterns.
2. **The frozen query map** Q_θ, trained offline, decides which contexts can be told apart. This is the seam of CCE3 §8.6, unchanged.
3. **Interference into dormant cells** through edges. It is controlled only by learned anchors and edge precisions. A wrongly learned relation propagates error at a distance.
4. **Identifiability.** Maps are identified only up to the gauge, which is harmless. Γ is identified only from lag asymmetry, which needs long stretches. The edge rank d_e is a capacity choice, and the rank of a lived relation is not tested.
5. **Large stability gain.** Prop. 2 bounds the loop, but the bound scales like 1/(h d_min). It is a guarantee against divergence, not against large swings.
6. **Prop. 1(c) across learning steps.** "No certainty is created" is stated against the current stationary law. A learning step that changes the maps can make the present covariance look tighter relative to the new law. The step is evidence-driven, but the clean statement holds only between steps.
7. **Underdetermined complexes feel nothing** (Prop. 3(e)). The obstruction needs relations to bite, so early in life the read is silent by construction.
8. **The circulation form** breaks exact stationarity of the sheaf Gaussian (K2b). That is the price of Prop. 2's fixed norm.
9. **Back-door under strict K4** for B (§11), as in the family.

---

## 14. Checks run (/tmp/claude-0/cf4/checks.py; identities only, random matrices, 6 cells, d = 3, d_e = 2, 8 edges with cycles)

| Check | What | Result |
|---|---|---|
| K1 | L_F = δᵀΛδ ⪰ 0 and S − D ⪰ 0 for random maps | min eig −3·10⁻¹⁵ (zero to rounding) |
| K2 | held vertex vs GMRF conditional: reversible / skew drift / recipe form | 0 / 1.09 / 1.73 |
| K2b | stationary covariance vs S^{−1}: skew drift / recipe form | 1.80 / 1·10⁻¹⁴ |
| K3 | one-tick Mahalanobis ratio of the unforced filter mean, 300 random time-varying sequences | worst 0.717 < 1 |
| K4 | Dirichlet energy at the harmonic extension vs Schur form; δ_Yᵀs on free cells | 4.898815 both; 1·10⁻¹⁴ |
| K4b,c | Hodge split orthogonal; co-closed energy vs Schur form of x|_U | 2·10⁻¹³; 5.904433 both |
| K5 | ∂ log det S/∂F_{c◁e} analytic vs finite difference | 5·10⁻⁷ |
| K6 | ‖e^{−h(S+Γ)}‖₂ vs e^{−hλ_min(S)} | 0.9796 ≤ 0.9819 |

---

## Hand-back

**Operation.** A Kalman filter whose state is a Gaussian 0-cochain of a learned cellular sheaf over a grown complex of contexts:
- **predict:** sheaf diffusion with skew circulation, dx = −(L_F + D + Γ)x dt + (Dm + Bu)dt + √2dW;
- **update:** gluing the present through gated channel hyperedges, as harmonic extension;
- **read:** the obstruction class of the present in H¹(𝒢, U; ℱ), the floor of its own surprise, with a co-closed stress on relations;
- **learn:** lived-transition ML, which is Hansen–Ghrist's restriction-map flow plus its negative phase;
- **grow:** new cells where the present fails to glue.

**New.**
- Obstruction = cohomology class = Schur energy ≤ belief surprise (Prop. 3).
- Collapse ("learning to lie") prevented by the negative phase (Prop. 5).
- Closed-loop input-to-state stability uniform over acts and over every learned map, from the positivity of the sheaf (Prop. 2).
- "Holding = conditioning in a reversible sheaf", which derives CE6's cut (Prop. 4).
- Order as edge-supported circulation.

**Weakest point.** Linear-Gaussian given deterministic gates: no posterior over which context is engaged, and no discrete order or dwell, until it is joined with CE1's chain.
