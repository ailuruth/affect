# CG5: The dyadic sheaf mixture filter. Two Gaussian sections over one learned sheaf of contexts, hers and his read through her own maps, switched by a chain over engagement, with the "off" form as an edge intervention on his section

Designer CG5, round CG (deepening; full pace), 2026-12-14. Slot (00-brief.md, CG5 row): *the relational state deepened. CF4 with CF6's chain over its gates (a mixture of sheaves), a section for him read through her own body (Principle 3), its surprise result repaired (CCF1's counterexample), the interventional "off" form, stability for the mixture; Boltzmann-machine and port-Hamiltonian ancestry cited.*

**Binding sources read.** Round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles, Principle 3 especially); the summary, Report 82 and the open-questions list in report.md; CF4 in full (parent); CF6 §0–§4.8 (its chain, act, `seek.forecast` place, Prop. G and Theorem S); critic-CCF1.md (summary, X1–X6, §6 on CF4, §8.4 on CF6, §§9–11), critic-CCF2.md (§5 on CF4, §§8–11), critic-CCF3.md (§5 on CF4, §§8, 11–13).

**Primary sources.**
- **Read in the original, as CF4 read them** (not re-read): Hansen and Ghrist, arXiv:2005.12798 (heat equation (4.1), harmonic extension Thm 5.1, map learning (8.1), Example 8.2, Lemma 9.1); Bodnar et al., arXiv:2202.04579 (Laplacian blocks, Props 9–13).
- **Checked this round by search (abstract or record only):** Boman, Chen, Parekh and Toledo, *On factor width and symmetric H-matrices*, Linear Algebra Appl. 405 (2005) 239–248: symmetric matrices of factor width ≤ 2 are exactly the symmetric H-matrices with non-negative diagonal (scaled diagonally dominant). Zheng, Fantuzzi and Papachristodoulou, *Block factor-width-two matrices and their applications to semidefinite and sum-of-squares optimization*, arXiv:1909.11076. Murphy, *Switching Kalman filters* (1998 technical report): collapse of the exponential mixture. A search for a sheaf-Laplacian switching Kalman filter returned nothing.
- **From prior reading, cited by standard reference** (the critics' list, plus mine): Ackley, Hinton and Sejnowski 1985 (Boltzmann machine learning: data minus model correlations); Dempster 1972 (covariance selection); Egilmez, Pavez and Ortega 2017 (graph Laplacian learning with a log-det term); Hansen and Ghrist 2019 (learning sheaf Laplacians from smooth signals, known through citing papers); Scellier and Bengio 2017 (equilibrium propagation: clamping yields the conditional); Scellier et al. 2018 (asymmetric weights); van der Schaft and Jeltsema 2014 (port-Hamiltonian systems: dx = (J − R)∇H, power-preserving interconnection); Haber and Ruthotto 2017, Chang et al. 2019 (AntisymmetricRNN), Gravina, Bacciu and Gallicchio 2023 (A-DGN); DSNN (arXiv:2506.02842), DSHN (arXiv:2510.04727), ONDA (arXiv:2610.10018), named by CCF2; Alain, Takao, Paige and Deisenroth 2024 (Gaussian processes on cellular complexes); Yang, Borovitskiy and Isufi 2024 (Hodge-compositional edge GPs); Joslyn et al., arXiv:1912.05487 (sheaf-theoretic geolocation, Kalman filter as baseline); Robinson, arXiv:1805.08927 (consistency radius, sup or other aggregate); Malioutov, Johnson and Willsky 2006 (walk-summability equals pairwise normalisability); Alspach and Sorenson 1972 (Gaussian sum filters); Blom and Bar-Shalom 1988 (IMM); Ghahramani and Hinton 2000 (variational SLDS); Linderman et al. 2017 (recurrent SLDS, state-dependent switching); Costa, Fragoso and Marques 2005 (Markov jump linear systems, moment operators); Louis 1982 (missing information); Le Gland and Mevel 2000, Atar and Zeitouni 1997 (filter forgetting with mixing); Birkhoff 1957; Boyd and Vandenberghe 2004 (joint convexity of the matrix-fractional function); VanderWeele, Vansteelandt and Robins 2014 (interventional analogues of mediation effects); Yoshida and Man 2024 (reading the other by inverting one's own model); Söderström and Stoica 1989 (closed-loop identification, instruments).

**No validation was run.** No simulation, scripted partner, gate or benchmark. Six identity checks C1–C6 (§13) in /tmp/claude-0/cg5/checks.py, each checking one equation on random matrices.

**Independence.** I read no other round-CG design.

---

## 0. The operation in one paragraph

One learned cellular sheaf of contexts carries **two Gaussian sections**. Section x is hers. Section y is his, **read through her own sheaf**: the same cells, restriction maps, anchors and circulation as hers, learned from her life. His face, voice and words are glued only to y, through her own habit maps (the maps by which her cells produce her outputs), so she infers his state by inverting her own generative mapping (Principle 3). Her body is glued only to x. The two sections are joined by learned cross-edges: agreement and lead–lag at each cell (the only couplings that need no coordinate choice), and general cross restriction maps. Each section has a **discrete engagement assignment**, one cell per head, carried by CF6's continuous-time chain. The joint state is a **Gaussian sum over engagement tuples**: a mixture of sheaves.

One tick is one filter step of one generative model:
- **predict:** the joint sheaf diffusion with circulation under each tuple's engagement, and the chain over tuples. Her command enters x as a lived drive from zero, and y as a lived cross-drive from zero;
- **update:** Gaussian conditioning of each component on the channels glued to its section, and Bayes on the tuple weights;
- **read:** three nested energies (channels alone, plus relations, plus belief) with an exact ordering, the stress cochain, and the disagreement between her section and his;
- **learn:** maximum likelihood on lived transitions (Boltzmann positive and negative phases), with information counted by Louis's rule and command effects identified by her act's own noise;
- **grow:** obstruction says where to propose a cell or edge; the predictive Bayes factor, belief included, decides.

Her act scores her command by the expected need cost of her body under do(u). The `seek.forecast` place is the choice between the total effect and the **interventional direct effect**: his section's inputs from her side are replaced by their habit-world law. Because his signals are emissions of y only, every path from her command to his signals and back to her body runs through y, and "off" removes exactly those paths.

The joint drift's symmetric part is a sheaf Laplacian plus anchors on the doubled complex. So every tuple's drift contracts in **one fixed Euclidean norm**, for every learned map and every engagement. The mixture filter actually run (pathwise Kalman components, a guarded merge, pruning with a floor) is input-to-state stable uniformly over acts and learned maps. The message over tuples and the component means forget their start jointly, up to a floor term set by pruning (Props 2–3).

**The one-line form.**

  S_{t+1} = 𝒰_{o_{t+1}} ∘ 𝒫^{u_t}_h(S_t),  S = {(q_J, μ_J, Σ_J)}_{J ∈ 𝔅_t},  u_t ~ p*_t ∝ π^{ϑ}_{hab}(u | S_t)·exp(−𝒥^σ_t(u)),  σ ∈ {TE, IDE}.   (O)

---

## 0.1 Objection ledger (every objection raised against CF4)

| Critic and objection | Answer here | Where |
|---|---|---|
| **CCF1 S1:** Prop. 3(d) "obstruction is the floor of surprise" is false (Q3: ω^bel = 0, ω^str = 16.7) | Three nested energies with an exact ordering: ω^chan ≤ ω^str ≤ ω^bel + τ⁺, where τ⁺ is the relational tension of the posterior mean. The floor holds exactly when her belief satisfies her relations; otherwise the slack is exactly that tension. Q3: 16.7 ≤ 0 + 20 (C1). A mixture version passes through log-sum-exp | §3.3, Prop. 4 |
| **CCF1 S2, CCF3 S2:** B^dir removes evidence, not a mediated path; it drifts to "on" | B^dir is dropped. His signals are emissions of his section y only, so mediation through him is real and has a node. "Off" is the interventional direct effect: y's inputs from her side are held at their habit-world law in the do(u) rollout; one B is learned. "Off" = "on" exactly when no path runs through y (C4) | §2, §5, Prop. 6 |
| **CCF3 S1:** no reading of him through her own body | His section y: her sheaf copied (tied maps), his face and voice glued to y through her own inverse plant and her habit maps, his implied command driving y through her own command drive. His felt state is read as where her body would be (G_{·B}y). His section is a read for her state and a node for the act | §1, §2, §6 |
| **CCF2 S1:** Prop. 5 and Prop. 4 are Boltzmann/GMRF learning and the clamped phase | Cited (Ackley–Hinton–Sejnowski; Dempster; Egilmez–Pavez–Ortega; Hansen–Ghrist 2019; equilibrium propagation). Kept as own: the diagnosis of Hansen–Ghrist's Example 8.2 and the cut derived from Prop. 4, now generalised to a per-section cut (Prop. 5) | §4.5, §7 |
| **CCF2 S2:** fixed-norm stability and circulation are port-Hamiltonian / antisymmetric nets / directed sheaves | Cited. The dyad is stated as a power-preserving plus dissipative interconnection of two port-Hamiltonian systems. Claims narrowed to: the law of change of a switching sheaf Kalman filter with a his-section, and the class of drifts it spans (block factor width two, Prop. 1(c)) | §4.1, §7 |
| **CCF1 m1:** matrix inequality AΣAᵀ ⪯ e^{−2hd}Σ is false | Scalar form λ_max(Σ⁻) ≤ e^{−2hd}λ_max(Σ⁺) + λ̄_W + λ̄_dbt, with the doubt term bounded | Prop. 2 |
| **CCF1 m2:** boundedness only, no forgetting, because gates read μ⁻ | Engagement is now a discrete assignment whose rates do not read the latent at birth; pathwise covariances are data-independent; Prop. 3 gives joint forgetting of message and means | Prop. 3 |
| **CCF1 m3:** "observed Fisher" under the two-slice is complete-data information | Louis's rule per tick in closed form (Isserlis), clipped to its PSD part (C6) | §3.4, Prop. 8 |
| **CCF1 m4:** lag-asymmetry identifies Γ only when whitened | Stated in general: the antisymmetric part of the lag-h cross-covariance e^{−h𝕄}Σ_∞ is −h(𝕄Σ_∞ − Σ_∞𝕄ᵀ)/2 to first order, with Σ_∞ the circulating stationary law; it reduces to a multiple of Γ only when Σ_∞ ∝ I | §3.4 |
| **CCF1 m5:** births scored on the beliefless ω^str | Obstruction only locates proposals; the score is the predictive Bayes factor under the mixture, belief included | §3.5 |
| **CCF1 m6:** D ⪰ d_min I must be a parametrisation | D_c^{(·)} = d_min I + L_cL_cᵀ | §1 |
| **CCF2 m1, m2:** Joslyn et al.; Robinson's aggregates; GP on cellular complexes | Cited | §7 |
| **CCF3 m1:** the felt obstruction is a privileged designer feature | All reads (surprise, tension, obstruction, cross-section disagreement) enter only the query, never a hyperedge; none is privileged; which matter is learned by the keys | §3.3 |
| **CCF3 m2:** is her efference in the query? | Masked: queries and keys are computed with her output coordinates removed (CF6's (L1⁺)) | §1 |
| **CCF3 m3:** one equilibrium per gate pattern, deterministic gates | Chain over engagement, a posterior over tuples; an optional learned state dependence of the rates (prior 0) gives genuine multistability | §1, §8 |
| **CCF3 m4 (and CCF1 X4):** habit from emitted commands | The habit's sources are named (Prop. 7). The write weight is (π_hab/p*)^ϑ, which targets the habit tilted by (1 − ϑ)𝒥; ϑ is the neutral place of the open question on need-driven acts | §3.4, Prop. 7 |
| **CCF3 m5:** appraisal labels and new fixed text | No Claude appraisal pass is used. His words enter y as T-typed features of a frozen contextual encoder of his turn, through her own word-habit map. A Claude pass, if the operator approves one, is one more hyperedge on y | §1 |

---

## 1. Objects

**Typed channels (constraints.md §1).** Her body B (satiable, set points b*); her outputs O = (face/voice command u ∈ Y, her word features f_w); his F-typed signals (face, head, gaze, prosody); his T-typed signals (frozen contextual embedding of his turn, given the transcript; no Claude description); timing. Masks π_k ∈ [0, 1].

**Her own inverse model (structural; the S4 place).** Π: F-typed features → Y. At S2 it is the least-squares inverse of her innate plant P_0 (u ↦ her efference features), on the shared low-level face and prosody coordinates; at S4 it is her inverse model learned by reproducing faces with her own face. û^H_t = Π(o^F_t) is **his act read in her command coordinates**. Π is never fitted to his face against her state.

**The complex (learned, grown).** Cells c ∈ 𝒞_t (|𝒞| ≤ N_max), each with a stalk R^{d_c}, partitioned into heads 𝓗 (a cell is born into the head whose proposals located it; §3.5). Each head has a null cell. Edges e ∈ ℰ_t with stalk R^{d_e}, restriction maps F_{c◁e}, precision Λ_e, circulation Ω_e (CF4 (S)). L_F = Σ_eδ_eᵀΛ_eδ_e, Γ = edge-supported skew.

**Per cell, two regimes (engaged / not).** Anchors (m_c^{(1)}, D_c^{(1)}) and (m_c^{(0)}, D_c^{(0)}), each D = d_min I + LLᵀ; command drive B_c^{(1)}, B_c^{(0)} (matrix-normal, prior mean 0); channel maps G_{ck} (prior mean 0), used only when engaged. So an engaged cell runs its own law (CE3's per-cause law, in linear form).

**Two sections.** x ∈ C⁰ = ⊕_cR^{d_c} (hers) and y ∈ C⁰ (his, read through her sheaf). Same stalks, same gauge.

**Cross-edges (learned, prior mean 0).**
- **Per cell, gauge-free:** an agreement ρ_c ≥ 0 and a lead–lag ω_c ∈ R. Because x_c and y_c share a stalk and a gauge, ρ_c‖x_c − y_c‖² and the rotation ω_c(x_c, y_c) are the only cross relations definable before anything is learned. Their priors are centred at zero (half-normal for ρ, normal for ω).
- **General cross-edges** e^× = (c in x, c′ in y) with maps (P_{e}, Q_{e}), precision and a skew part, recruited like edges.
- **Cross-drive** B^×_c: her command's lived effect on his section (prior mean 0).

**Joint drift for a tuple J = (J^x, J^y)** (engagement of each section; his engagement uses her cells and her chain's form):

  𝕄_J = [ S_{J^x} + Γ , 0 ; 0 , S_{J^y} + Γ ] + L^× + Γ^×,  S_{J} = L_F + D_J,   (M)

with L^× = Σ_c ρ_c[I, −I; −I, I]_c + Σ_{e^×}δ_{e^×}ᵀΛ_{e^×}δ_{e^×} ⪰ 0 and Γ^× = Σ_c ω_c[0, I; −I, 0]_c + (general cross skew) skew.

**Chain over engagement (CF6's rows, per head and section).** Gamma totals, Dirichlet shares, Beta loadings, zero-mean log-linear command modulation η, ages, and a teleport floor ε > 0 to the base law β (§4.3). Addressability reads the query κ = Q(c^{w∖O}_{t−1}): the felt context with her outputs masked (L1⁺), including the reads of §3.3. **Optional learned state dependence:** a log-linear factor exp(w_{ij}ᵀx_{j}) in the rate into j, prior mean 0 (a recurrent SLDS, Linderman et al. 2017). At w = 0 the model is a Markov jump linear system.

**His chain** has the same form, with rows tied to hers (her order, read onto him) and a cross modulation η^× (her command changing his transitions; prior mean 0).

**The state.** S_t = beam 𝔅_t of tuples with weights q_J and Gaussians (μ_J, Σ_J) over (x, y) ∈ C⁰ ⊕ C⁰; the posteriors of every learned block; the complex.

**Why nothing is named.** A cell is a persisting stalk engaged by a region of felt context; an edge is a learned linear relation; the second section is "her model of the source of the other-typed channels", defined by channel typing (constraints.md §1), not by any situation. No term refers to presence, absence, a stop, a return or any behaviour.

---

## 2. The generative model the filter inverts

1. **Assignments.** (J^x, J^y) follow the two chains, with u_{t−1} in her rows' modulation η and his rows' η^×.
2. **Sections move by joint sheaf diffusion with circulation:**

   d[x; y] = −𝕄_J [x; y] dt + [D_{J^x}m_{J^x} + B_{J^x}u ; D_{J^y}m_{J^y} + B_{J^y}û^H + B^×u] dt + √2 dW.   (D)

   His read act û^H drives his section through **her own** drive B (tied): what her acts do to her, read as what his do to him.
3. **Channels.**
   - Her body: o^B = g_B + Σ_c r^x_cG_{cB}x_c + ε (glued to x only).
   - His F-typed signals, through her inverse model and her habit maps: û^H = g_O + Σ_c r^y_cG_{cO}y_c + ε_hab, ε_hab ~ 𝒩(0, Σ_hab) (glued to y only). His T-typed features: through her word-habit map G_{cW}, likewise.
   - Timing: glued to x.
   - His body is never observed. G_{·B}y is a read only.
4. **Her outputs are a source.** u and f_w are drawn from her policy given her filtered state, plus noise independent of the world. They enter (D) as drives into x (B) and into y (B^×), and the habit as targets. They have likelihood weight zero in every update.
5. **Learned departures:** power discounts toward priors (rates initialised at 0); off-interval loading σ^off at `own.time` (§10).

**Why his signals are glued only to y** (structural, argued). It makes his responses a node upstream of her body (CCF3 §8.1), and it makes Principle 3 the only route by which his signals reach her state: through her own maps into his section, then through learned relations between the sections. The cost: a context visible in his signals but not about him is carried by his copy of that context cell, then reaches hers through ρ_c. Nothing is lost, since every cell has a copy.

---

## 3. The operation: one tick

### 3.1 Predict

For each beam tuple J and each successor J′ proposed by the chains (four-branch partition per head, CF6 §3.4; the floor ε to the base law):
- q⁻(J′) = Σ_J q(J)·P(J → J′ | u_{t−1}, κ_{t−1});
- the component inherits its parent's (μ, Σ) and takes the exact OU step of (D) under 𝕄_{J′}: A = e^{−h𝕄}, μ⁻ = Aμ + b, Σ⁻ = AΣAᵀ + W + Σ_dbt. Σ_dbt is the first-order doubt from the learned blocks' posteriors.
- **Merge (guarded).** Components that reach the same J′ are moment-matched only if the weighted spread of their means satisfies λ_max(Σ_iw_i(μ_i − μ̄)(μ_i − μ̄)ᵀ) ≤ s̄. Otherwise the heavier is kept as a separate component, up to the beam size K. Components below the pruning threshold c·εβ(J′) are returned to the floor (§4.3).
- **With w ≠ 0:** the jump branch into j multiplies by e^{wᵀx_j}, which tilts a Gaussian exactly: μ ← μ + Σw, Σ unchanged. The stay branch uses the Gaussian expectation E e^{wᵀx} = e^{wᵀμ + ½wᵀΣw} in its rate. This is moment closure, stated as an approximation.

### 3.2 Update

Per component, Gaussian conditioning on the channels glued under its J (her body and timing on x, his channels on y): Λ⁺ = Λ⁻ + H_JᵀR⁻¹H_J and μ⁺ = Σ⁺(Λ⁻μ⁻ + H_JᵀR⁻¹(o − g)). This is harmonic extension with the present as stubborn vertices (Hansen–Ghrist §5, §7). Weights: q⁺(J) ∝ q⁻(J)·𝒩(o; H_Jμ⁻_J + g, H_JΣ⁻_JH_Jᵀ + R). Evidence on y moves x through the posterior cross-covariance that the cross-edges create. This is inference at a distance between the two sections.

### 3.3 Read: three nested energies, the stress, and their disagreement

Per component J, with E_chan(x̃) = ½Σ_k‖δ_{h_k}(x̃; o_k)‖²_{R_k⁻¹} (x̃ = (x, y)), E_rel(x̃) = ½x̃ᵀ(L_F ⊕ L_F + L^×)x̃ and E_bel(x̃) = ½‖x̃ − μ⁻_J‖²_{Λ⁻_J}:
- **ω^chan** = min E_chan: what no state of any cell could fit;
- **ω^str** = min(E_chan + E_rel): what no state consistent with her relations could fit;
- **ω^bel** = min(E_chan + E_bel): Kalman's innovation energy;
- **τ⁺** = E_rel(μ⁺_J): the relational tension of her posterior.

**Prop. 4 (§4.4):** ω^chan ≤ ω^str ≤ ω^bel + τ⁺, and ω^chan ≤ ω^bel.

The **stress cochain** s = (Λ_eδ_ex̃*, R_k⁻¹δ_{h_k}) at the ω^str minimiser is co-closed on the free cells (CF4 Prop. 3(b), unchanged). Its restriction to the cross-edges is the **cross-section disagreement** ω^×: the part of the misfit carried by the relations between her section and his. It reads where she and he, as she reads him, fail to fit together.

**Mixture reads.** Surprise ŝ = −log Σ_Jq⁻_J e^{−(ω^bel_J + c_J)}, where c_J = ½ log det(2π(HΣ⁻Hᵀ + R)). The obstruction read is the same log-sum-exp with ω^str_J − τ⁺_J in place of ω^bel_J, and so a lower bound on ŝ (Prop. 4(c)).

**How reads enter.** The reads (ŝ, ω^chan, ω^str, τ, ω^×, and the edge-restricted stress norms) enter **only the query** κ of the next tick: a felt context coordinate that can select engagement and be keyed. They never enter a hyperedge, so they are never evidence and cannot echo. All of them are offered, and the keys learn which matter (CCF3 m1).

**The read of him through her body.** G_{·B}μ_y: where her body would be in his state. With its variance, it is a read-out feature, query-only. It is also what the `seek.forecast` "on" form can value through the cross-edges (§5).

### 3.4 Learn

Online EM (Cappé–Moulines) on the expected complete-data log-likelihood under each component's one-lag smoothed two-slice, weighted by q. The mean step is one natural-gradient step per tick.

- **Relations (her sheaf):** CF4's (L). In the reversible case the gradient is data co-movement minus model co-movement: the Boltzmann-machine contrast (Ackley, Hinton and Sejnowski 1985), the GMRF likelihood with its log-det (Dempster 1972; Egilmez, Pavez and Ortega 2017), whose sheaf instance is Hansen and Ghrist 2019. **Tied maps are written from her section's two-slices only by default.** Whether his section's two-slices also write them is the K4 place (§10).
- **Cross-edges (ρ, ω, P, Q):** from the joint two-slices of (x, y). This is how the coupling between his state, as she reads it, and hers is learned by living (Principle 6: his affiliative signals satisfy her bond need as other satisfiers do, learned by living).
- **Command blocks (B, B^×, η, η^×):** the instrumental estimating equation of CF1, with the act's own residual ε_t = ψ(u_t) − E_{p*_t}ψ as instrument (Söderström and Stoica 1989). Under any misspecification of the rest, and under strict K4, E[ε_t·(nuisance)] = 0 because ε_t is independent of the world given her history.
- **Information (CCF1 X1, m3):** each block's precision gains, per tick, Louis's observed information I^obs = E[−∂²ℓ_c | data] − Var[∂ℓ_c | data]. Both terms are closed form under the Gaussian two-slice, the variance by Isserlis' theorem. The increment is clipped to its PSD part, so it is never above the complete-data increment and is zero when the regressor is unseen (C6: Louis 0.807 against observed 0.798 against complete 5.59).
- **Circulation (CCF1 m4):** the transition likelihood identifies Γ. To first order the antisymmetric part of the lag-h cross-covariance e^{−h𝕄}Σ_∞ is −h(𝕄Σ_∞ − Σ_∞𝕄ᵀ)/2, with Σ_∞ the circulating stationary covariance (not S⁻¹); it is a multiple of Γ only when Σ_∞ ∝ I.
- **Habit (Prop. 7):** the regression of u (and f_w) on the engaged cells of x, written with weight w_t^ϑ, w_t = π_hab(u_t)/p*_t(u_t) (exact under rejection sampling from π_hab, CCF1 m1 on CF6). Σ_hab is its residual covariance and serves as the noise of the his-section gluing.

### 3.5 Grow and prune

- **Where to propose:** the stress cochain locates the relations and channels that carry persistent misfit (discounted ω^str − ω^chan per edge and hyperedge). Candidates are a new cell engaged at the present query, in the head of the stressed hyperedge; an edge between co-stressed cells; a cross-edge between co-stressed cells of x and y.
- **Whether to accept (CCF1 m5):** the log predictive Bayes factor of the recent window under the mixture, belief included: Σ_t[log p(o_t | with) − log p(o_t | without)] − κ_birth. The new block's precision starts at its prior.
- Cells born in her complex appear in his section by tying. Edges are pruned when their posterior is compatible with zero; items are reclaimed by CF6's predictive value of re-entry.

---

## 4. Derivations

### 4.1 Prop. 1: one fixed norm for every engagement, every learned map, both sections

(a) For every tuple J, sym(𝕄_J) = blockdiag(S_{J^x}, S_{J^y}) + L^× ⪰ d_min I, because each S ⪰ D ⪰ d_min I and L^× ⪰ 0. Γ ⊕ Γ + Γ^× is skew. Hence the log-norm μ₂(−𝕄_J) ≤ −d_min and ‖e^{−h𝕄_J}‖₂ ≤ e^{−hd_min} for every J.

(b) **Arbitrary switching.** V(x̃) = ‖x̃‖² is a common quadratic Lyapunov function for all modes (CCF2's reading of CF4's margin, now used as it should be: for a switched system). So the true joint process is input-to-state stable for **every** assignment sequence, whatever the chain does. C3: worst ratio 3.6·10⁻¹³ against e^{−Td_min} over 300 random sequences of a new random mode every tick.

(c) **What the parametrisation spans** (new). Sums of PSD terms each supported on two blocks are exactly the **block factor-width-two** cone FW₂ (Boman et al. 2005 for scalar blocks, where FW₂ = scaled diagonally dominant = symmetric H-matrices with non-negative diagonal; Zheng, Fantuzzi and Papachristodoulou 2019 for blocks). An edge term [F_c, −F_{c′}]ᵀΛ[F_c, −F_{c′}] with d_e = d_c + d_{c′} is any PSD matrix on its two blocks. So the drifts this operation can hold are exactly

  {𝕄 : sym(𝕄) − d_min I ∈ FW₂^{block}(complex), asym(𝕄) edge-supported},

with the rank of each relation capped by d_e. For scalar stalks this is pairwise normalisability, which equals walk-summability (Malioutov et al. 2006), so Gaussian BP means converge as a cheap update. It also says what is excluded: relations among three or more contexts that are positive jointly but not pairwise. A hyperedge among k cells would extend the cone to factor width k (left as a structural option, §8).

(d) **Port-Hamiltonian reading** (CCF2 S2). (D) is dx̃ = (J − R)∇H dt + G u dt + noise with H = ½‖x̃‖², R = sym(𝕄) and J = −asym(𝕄). Her sheaf and his copy are two port-Hamiltonian systems. Γ^× is a **power-preserving interconnection** and L^× a dissipative one, so their interconnection stays passive for any size of either (van der Schaft and Jeltsema 2014, standard). A one-way coupling K (his state drives hers, no return) has an indefinite symmetric part ±σ_i(K)/2. It is representable only together with damping that dominates it, as a cross-edge whose diagonal blocks PᵀΛP and QᵀΛQ carry that damping. That is the price of the fixed norm, and it is the precise sense in which the dyad here cannot hold an undamped one-way drive.

### 4.2 Prop. 2: input-to-state stability of the mixture filter actually run, uniform over acts and learned maps

Assume bounded learned blocks (‖𝕄‖ ≤ m̄, ‖B‖, ‖B^×‖ ≤ β̄; bounded priors and data give this), bounded doubt λ_max(Σ_dbt) ≤ λ̄_dbt, bounded observations, R ⪰ r_min I and W_t ⪰ λ_W I. Let σ̄ = (λ̄_W + λ̄_dbt + s̄)/(1 − e^{−2hd_min}).

(a) **Covariances, per component and after merges.** Predict: λ_max(Σ⁻) ≤ e^{−2hd_min}λ_max(Σ⁺) + λ̄_W + λ̄_dbt (the scalar form; CCF1 m1). Update: Σ⁺ ⪯ Σ⁻. Guarded merge: λ_max(Σ̄) ≤ max_iλ_max(Σ_i) + s̄. So λ_max(Σ_J) ≤ σ̄ for every component at every tick. Precisions lie in [σ̄⁻¹, λ_W⁻¹ + h̄²/r_min].

(b) **Means, per component.** In the filter's own norm N_J(z) = ‖z‖_{Λ⁺_J}, CF4 Prop. 2's two steps hold for each pathwise Kalman step, because they use only ‖A_t‖₂ ≤ 1, which Prop. 1(a) gives for every mode:

  N(μ⁺_{t+1}) ≤ θN(μ⁺_t) + ‖(Λ⁻)^{1/2}b_t‖ + ‖R^{−1/2}(o_{t+1} − g)‖,  θ = (1 + λ_W/σ̄)^{−1/2}.

(c) **A merge is non-expansive in the filter's own norm.** The matrix-fractional function (μ, Σ) ↦ μᵀΣ⁻¹μ is jointly convex (Boyd and Vandenberghe §3.1.7), and Σ̄ ⪰ Σ_iw_iΣ_i. So

  μ̄ᵀΣ̄⁻¹μ̄ ≤ (Σw_iμ_i)ᵀ(Σw_iΣ_i)⁻¹(Σw_iμ_i) ≤ Σ_iw_iμ_iᵀΣ_i⁻¹μ_i ≤ max_iN_i(μ_i)².

  C2: worst ratio 0.70 over 2000 random merges.

(d) **Branching, pruning and the floor** copy or delete components, and the floor component sits at the base mode's stationary law. None of them increases max_JN_J.

(e) **Conclusion.** limsup_t max_{J∈𝔅_t} N_J(μ_J) ≤ [λ_W^{−1/2}(‖D‖‖m‖ + β̄(1 + ‖Π‖)max_{Y}‖u‖)h + sup‖R^{−1/2}(o − g)‖]/(1 − θ), for **any** sequence of acts, learned blocks, engagements and merges. The tuple weights are a probability vector. No policy can drive the state unbounded.

**Why the guard is needed, and why it is absolute.** Without it, a merge adds spread, the spread is bounded only through the covariance, and the covariance then grows multiplicatively. With an absolute s̄ the bound σ̄ is fixed in advance, and θ with it. s̄ is a hyperparameter of inference: it trades beam size for accuracy.

### 4.3 Prop. 3: joint forgetting of which cause holds and what it contains

The message is carried on the whole candidate lattice 𝔏 (the tuples reachable within the beam's proposal radius). Tuples in the beam are explicit. The rest are implicit at weight εβ(J), with the floor Gaussian.

(a) **Predict on the message.** The chain kernel with teleport ε maps every positive vector into a cone of projective diameter Δ ≤ log[(1 − ε + εβ_max)/(εβ_min)]. By Birkhoff, d_H(Pq, Pq′) ≤ τd_H(q, q′) with τ = tanh(Δ/4) < 1, for every realised u (her rows' modulation is bounded on compact Y).

(b) **Update on the message.** Multiplication by likelihoods is a Hilbert isometry when both copies use the same likelihoods. With component means differing by e_J, d_H(ℓ ⊙ q, ℓ′ ⊙ q′) ≤ d_H(q, q′) + 2max_J|log ℓ_J − log ℓ′_J| ≤ d_H(q, q′) + L_ℓmax_JN_J(e_J), where L_ℓ is set by the bounds of Prop. 2.

(c) **Means.** Along a path, covariances do not depend on observations (w = 0), so two copies share Σ and their mean difference obeys N(e_{t+1}) ≤ θN(e_t) (CF4 Prop. 2 unforced). Branching copies e; max_J is non-increasing.

(d) **Pruning** changes one coordinate of one copy by a factor at most c, so it adds at most 2 log c to d_H per tick.

(e) **Cascade.** With V = d_H(q, q′) + κ·max_JN_J(e_J) and κ > L_ℓ/(1 − θ):

  V_{t+1} ≤ max(τ, θ + L_ℓ/κ)·V_t + 2 log c,  so  limsup V ≤ 2 log c / (1 − max(τ, θ + L_ℓ/κ)).

So which cause holds and what it contains forget their start together, exactly (c = 1, no pruning) or up to a floor term set by the pruning ratio. **With w ≠ 0**, the tilt makes the transition weights depend on the means. This adds a term L_w·max N(e) to (a), absorbed by the same κ. **In closed loop** with drawn acts, use CCF1 X2's coupling: TV-Lipschitz act draws give the inequality in expectation with an added gain L_TV·β̄·diam(Y).

**The price, honestly.** τ ≈ 1 − O(ε) and θ ≈ 1 − O(hd_min). Long memory of which cause holds (small ε) and of what it contains (small d_min) are exactly where forgetting is slow. ε and d_min are the two structural floors, placed per clock axis.

### 4.4 Prop. 4: the reads repaired (CCF1 S1)

(a) ω^chan ≤ ω^str and ω^chan ≤ ω^bel: adding a non-negative term raises a minimum.

(b) **ω^str ≤ ω^bel + τ⁺.** Let μ⁺ minimise E_chan + E_bel; it is the posterior mean. Then ω^str ≤ E_chan(μ⁺) + E_rel(μ⁺) ≤ E_chan(μ⁺) + E_bel(μ⁺) + E_rel(μ⁺) = ω^bel + τ⁺. CF4's floor is the case τ⁺ = 0: a posterior that satisfies her relations. Q3: ω^chan = 0, ω^str = 16.7, ω^bel = 0, τ⁺ = 20, and 16.7 ≤ 20 (C1). Over 2000 random instances, ω^bel + τ⁺ − ω^str ≥ 5.9 (C1).

(c) **Mixture.** a ↦ −log Σq_Je^{−a_J} is monotone in each a_J. So ŝ ≥ −log Σ_Jq⁻_J e^{−(ω^str_J − τ⁺_J + c_J)} ≥ min_J(ω^str_J − τ⁺_J + c_J), and likewise ŝ ≥ min_J(ω^chan_J + c_J).

(d) **The reading.** Surprise decomposes along two paths: ω^bel = ω^chan + (ω^bel − ω^chan) (belief misfit), and ω^bel ≥ (ω^str − τ⁺): the obstruction minus what her belief already spends against her relations. ω^str − ω^chan ≥ 0 is the **relational obstruction**, CF4's class in relative H¹ measured against the channel floor instead of against zero. CF4 Prop. 3(a–c, e) hold unchanged.

### 4.5 Prop. 5: the cut, per section

In a reversible sheaf, holding a vertex equals conditioning on it (CF4 Prop. 4; the clamped phase of Boltzmann machines and equilibrium propagation, Scellier and Bengio 2017). So a quantity computed from a section's own belief cannot be a vertex of that section (CF4's derivation of CE6's cut). Here there are two sections, and the rule becomes **typed by section**:
- **her output is a source for both sections**: a drive into x (B) and into y (B^×). It is evidence for neither, because given her history it carries no information about either;
- **his output is evidence for y** (it is not computed from her belief) **and a drive for y** (output feedback, as hers is for x). An emission at t and an input to t + 1 are different factors of one likelihood, so nothing is counted twice.

The general statement: a channel is evidence for a section unless it is computed from that section's filtered belief or from a belief that reads it. This is CF3's per-consumer typing (CCF3 §8.3's port swap) written as a sheaf rule. It also fixes what fills the other-slot in the swapped role: her efference reaches his section as a **drive**, never as evidence. So the self-read cannot read her own face back as his state.

### 4.6 Prop. 6: the `seek.forecast` place as the interventional direct effect

Partition the linear forecast of (D) under do(u held for T_c ~ Exp(λ_c)), per configuration path of the two chains:
- **Total effect (on):** the joint propagator. μ_x^{TE}(τ; u) = μ_x^{hab}(τ) + [Φ_𝕄(τ)(B; B^×)(u − ū_{hab})]_x.
- **Interventional direct effect (off):** his section, his chain included, is run under the habit world. y^{hab} is drawn from its law under do(hab) and **independently** of the do(u) rollout of x (the randomised analogue, VanderWeele et al. 2014). x is propagated under do(u) by its own block, with y^{hab} as input through the cross-edges:

  x^{off}(τ) = e^{−τ𝕄_{xx}}x₀ + ∫₀^τ e^{−(τ−s)𝕄_{xx}}[D m + B u − 𝕄_{xy}y^{hab}(s)] ds + noise.   (IDE)

  Its mean and covariance are closed form: one augmented linear system per configuration (x under do(u), y under do(hab)), with the cross-covariance between them set to zero.

**Properties.**
- (a) IDE = TE whenever no path runs through y: 𝕄_{xy} = 0, or no input from her side into y (B^× = 0 and 𝕄_{yx} = 0, η^× = 0). C4: 1.926 = 1.926 in both cases, and 1.226 against 1.926 when both paths exist.
- (b) Because his signals are emissions of y only, there are no co-emission effects to mistake for mediation (CCF1 X5's content-payload case cannot arise).
- (c) Nothing in "off" conditions on a post-treatment value: the configuration weights are untilted, and y^{hab} is drawn, not conditioned on (the CF6 S1 fault).
- (d) Every block in (IDE) starts at zero, so both forms equal the habit at birth.

Which form enters the act is the switch's one bit. It is left open.

### 4.7 Prop. 7: where her habit comes from (CCF1 X4, CCF3 m4)

With p* = π_hab e^{−𝒥}/Z and w = π_hab/p* = Ze^{𝒥}, w^ϑp* = Z^{ϑ−1}π_hab e^{−(1−ϑ)𝒥}. So the weighted write's normal equation targets **the habit tilted by (1 − ϑ)𝒥**:
- **ϑ = 1:** the write has zero expected drift at every habit (CCF1 Q5). The habit's content then comes only from (i) its innate prior, (ii) outputs not drawn from p* (reflexes, and the face and prosody that accompany the language layer's speech), written at weight 1;
- **ϑ = 0:** need-shaped acts enter the habit fully (CF6's H^{done}; iterated, mirror descent on the need cost);
- **in between:** a fraction 1 − ϑ of the need tilt enters.

C5: the weighted mean matches the tempered-tilt mean at ϑ = 0 (0.923/0.923) and ϑ = 0.5 (0.672/0.667). At ϑ = 1 it is noisy (0.09 against 0): the weight's variance grows like e^{2C̄} (CCF1 m2 on CF6).

Because his section is read through her habit maps, ϑ also decides **which repertoire she reads him through**. That is the open question "May need-driven acts be remembered as her acts?", and ϑ is its neutral place. Sources (i) and (ii) must exist for any ϑ near 1. That is a fact about the design, not a value.

### 4.8 Prop. 8: certainty only from the world

- Each component's predict obeys CF4 Prop. 1(c): excess certainty relative to the current mode's stationary law contracts and is never created.
- Learned blocks gain only Louis's observed information, clipped PSD (§3.4). No direction becomes more certain than the observations allow, including blocks whose regressor is latent (the law of x, the cross-edges, the tied maps).
- The tuple weights are exact Bayes on the beam. The floor and the pruning only remove certainty.

---

## 5. The act

CF6's act on this state, per beam component and chain configuration κ:

  p*_t(u) ∝ π^ϑ_{hab}(u | engaged cells of μ_x)·exp(−𝒥^σ_t(u)),  𝒥^σ_t(u) = Σ_kΣ_κ ½Ω_{t,kk}ω_κ(u)[(β^σ_{κ,k}(u) − b*_k)² + V^σ_{κ,kk}(u)].

- β^σ and V^σ are the body moments G_{·B}x under the horizon occupation (CE6's commitment rate λ_c), from (TE) or (IDE).
- With w = 0 the joint (mode, x̃) first and second moments are linear ODEs: the Markov jump linear system moment operators (Costa, Fragoso and Marques 2005). So 𝒥 is exact through resolvents, with no linearisation. With w ≠ 0 it is a stated moment closure.
- The occupation weights ω_κ(u) carry η (her command changing which of her causes comes next). For σ = TE they also carry η^× (her command changing his); for σ = IDE, his chain runs at habit law.
- Parameter uncertainty of the command path is not scored (CF6's argued choice: the newborn act is habit). Ψ = 0 at birth, so p* = π_hab exactly.

**Stability is not affected by the act:** Props 2–3 hold for any policy on compact Y.

---

## 6. Principle 3, read exactly

The Principle: "Perceived features drive the agent's own motor and affect pathways (mimicry), and the agent infers another's state by inverting its own generative mapping."
- **Inverting her own generative mapping.** Her generative path from state to face is cells → habit (G_{cO}) → command → plant (P_0) → face. His section inverts it link by link: face → Π (her inverse plant) → û^H → her habit maps → his cells. And her own forward map of what acts do to the actor (B, tied) moves his section by his read act. Nothing about him is read in coordinates other than hers.
- **His felt state through her body.** G_{·B}y is where her body would be in his state, with its variance.
- **Perceived features drive her own pathways.** His section lives in her stalks, under her gauge. The per-cell agreement ρ_c couples x_c and y_c in her own coordinates. Once ρ is learned, his read state pulls hers at the same cell, and her habit, a function of her cells, then moves her face. Whether mirroring appears, and at which cells, is learned. Nothing prevents it (D171), and nothing installs it: ρ starts at zero.
- **What is not claimed.** Π at S2 is a borrowed coordinate system (shared action units). S4 replaces it with her learned inverse model behind the same interface.
- **Depth two** (her model of his reading of her) is one more tied section z, glued to her own outputs through her habit maps, as his evidence about her. Props 1–3 hold for any number of tied sections: the drift stays an FW₂ Laplacian plus anchors plus skew. CG6 owns this slot, so I only note that the sheaf form carries it.

---

## 7. Against existing operations and prior work, in the original

- **Softmax attention.** One GRAND step on a trivial sheaf over a complete graph (CF4 §4.9). Here the beam weights q_J are a posterior over **which contexts are engaged**, updated by Bayes with likelihoods from Gaussian components. That is closer to attention over hypotheses than over tokens, with content in the components and memory across ticks. Attention cannot carry a persistent covariance, relations between dormant slots, or a second section read through the first one's maps. It retrieves any stored token verbatim; this operation cannot.
- **Linear attention, DeltaNet, fast weights.** The tied map learning is a delta rule with a negative phase. Fast weights store key→value pairs and have no posterior or tied second section.
- **S4, Mamba.** Selective diagonal recurrences. Here, per mode, a sparse relational non-diagonal recurrence with a covariance, stable under **arbitrary switching** by a common quadratic Lyapunov function. Mamba's selectivity is a deterministic gate; here engagement is a random variable with a posterior. Mamba scales; this does not.
- **SLDS, switching Kalman filters, IMM, rSLDS** (Ghahramani and Hinton 2000; Murphy 1998; Blom and Bar-Shalom 1988; Linderman et al. 2017). These are the closest operations to the mixture half. What is added:
  - per-mode drifts constrained to Laplacian + anchors + skew (so arbitrary switching is stable, which is not true of SLDS in general);
  - modes as engagement patterns over a grown complex with relations among dormant states;
  - a guarded merge with a proof that it is non-expansive;
  - the obstruction reads;
  - a tied second section.
- **Memory networks, NTM.** Slots coupled by relations; addressing is a posterior.
- **Hopfield networks.** Convex energy per mode. Multistability comes from the switching (and from w ≠ 0, which gives self-reinforcing mode-and-state pairs), not from a non-convex energy. Classical and modern Hopfield networks complete arbitrary patterns; this operation completes an unpresented context only through learned relations.
- **Boltzmann machines and GMRF learning** (Ackley et al. 1985; Dempster 1972; Egilmez et al. 2017; Hansen and Ghrist 2019). The map learning is their positive minus negative phase. CF4's Prop. 4 is their clamped phase, as is equilibrium propagation (Scellier and Bengio 2017; Scellier et al. 2018 for asymmetric weights, where clamping and conditioning part, as with Γ here). **Own:** that Hansen–Ghrist's "learning to lie" is the missing negative phase; that the cut follows from the clamped-phase identity; and, new here, the per-section cut (Prop. 5).
- **Port-Hamiltonian systems and antisymmetric networks** (van der Schaft and Jeltsema 2014; Haber and Ruthotto 2017; Chang et al. 2019; Gravina et al. 2023). The drift is (J − R)∇H with H = ½‖x̃‖². The dyad is a power-preserving plus dissipative interconnection (Prop. 1(d)). Directed and oscillatory sheaf dynamics (DSNN, DSHN, ONDA) are feed-forward layers, not filters.
- **Gaussian priors on cochains** (Alain et al. 2024; Yang et al. 2024). These are Laplacian-based Gaussian priors on cells or edges, without learned restriction maps, filtering, switching or growth.
- **Sheaf fusion** (Robinson 1805.08927, whose consistency radius is a sup or another aggregate; Joslyn et al. 1912.05487, with a Kalman filter as their comparison baseline). Fusion with no learning by living and no act.
- **Predictive coding.** It reaches the same posterior mean per component. It has no Hodge split of its errors, no chain over engagements and no tied second section.
- **Active inference.** Its conditioning-based policies are evidential in a reversible model unless a source carries the act (Prop. 5). Its theory-of-mind variants model the other with a separate generative model. Here the other's model is **hers, tied**, which is Yoshida and Man's inversion made a section of one sheaf.
- **Interactive POMDPs / recursive models.** These nest the other's belief as a full model. Here depth one costs one tied section, and the coupling between depths is a relation with a stability guarantee.

**Closest found:** switching Kalman filters (for the mixture) and Hansen–Ghrist's discourse sheaves (for the relations). A search for a sheaf-Laplacian switching Kalman filter found nothing.

**What is claimed as new is the combination and three results:**
- a switching sheaf Kalman filter whose per-mode drift lies in a cone that makes **arbitrary switching** stable;
- the guarded merge's non-expansiveness via matrix-fractional convexity, which gives ISS for the mixture actually run (Prop. 2) and joint forgetting (Prop. 3);
- the tied his-section with a per-section cut, which makes his responses a node and makes the interventional "off" form exact in closed form (Props 5–6).

---

## 8. Expressivity and inductive bias

- **What the state spans.** For each mode, any drift with sym − d_min I ∈ FW₂^{block} (Prop. 1(c)), rank-capped per relation. Across modes, a Gaussian mixture over |𝔅| engagement patterns, with a posterior over them. With w ≠ 0, state-dependent switching, which gives **multistability with hysteresis**: an engaged cell's anchor pulls x toward a region that raises the cell's own stay rate. The structure allows this; living decides whether it appears.
- **What CF4 alone could not:** a posterior over which context holds, discrete succession with dwell (rows), per-cause laws (engaged anchors and drives), a reading of him, and a mediated "off" form.
- **What CF6 alone cannot:** inference at a distance (dormant cells move through relations), relational obstruction reads, a stable fixed norm across learning, and a reading of him that **shares her relations**, so that what she learns about how her contexts relate is how she reads his.
- **Effective dimensionality** (Principle "expressive structure"): per mode, the near-kernel count k_ε of 𝕄_J's symmetric part (CF4 §4.8), read from the learned spectrum. In the joint, the near-kernel of L^× measures how far his section and hers move as one. A ρ-ablation (ρ ≡ 0) predicts that his read state no longer moves hers at any time scale.
- **Inductive bias, and why it fits an internal state.**
  - Relations are reciprocal by default and directed only through skew or damped couplings, so lived co-variation becomes structure while influence must earn a direction.
  - Engagement is sparse (one cell per head), so a few causes explain each moment.
  - His state is read only through hers, so she can understand only what she has lived (Principle 3's cost and its point).
- **Hyperedges** among k cells (factor width k) are the structural option for relations that are positive jointly but not pairwise. I do not add them: their cost grows with k, and nothing in the slot needs them.

---

## 9. What is learned and what is structural

| Constant | Kind | Note |
|---|---|---|
| F, Λ_e, Ω_e, anchors (m, L) per regime, G, g, R | learned | tied across sections; written from her section by default |
| ρ_c, ω_c, cross maps P, Q, cross skew | learned | prior mean 0 |
| B, B^×, η, η^×, w | learned | prior mean 0; instrumental estimation; Louis information |
| rows (Gamma, Dirichlet, Beta), ages | learned | CF6 |
| habit G_{cO}, G_{cW}, Σ_hab | learned | write weight w^ϑ |
| Π (inverse plant) | structural (innate plant at S2; learned self-reproduction at S4) | never fitted to his face against her state |
| d_min | structural | longest content memory and Prop. 2's rate; per clock axis |
| ε (teleport floor) | structural | longest memory of which cause holds; Prop. 3's rate; per clock axis |
| d_max, d_e, N_max, K (beam), heads | structural | capacity (Bodnar Props 10–13) and cost |
| s̄ (merge guard), c (pruning ratio) | hyperparameters of inference | trade beam size against accuracy and forgetting precision |
| κ_birth, κ_edge, discount rates, λ_u | hyperparameters of learning | complexity priors; pace |
| ϑ | neutral place | the open question on need-driven acts (§4.7) |
| σ^off | innate, at `own.time` | not decided |
| b*, need precision | innate (Principle 6) | as in the family |
| noise scale 2I | structural | gauge fixing |

No constant names a situation.

---

## 10. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this operation leaves room |
|---|---|
| `seek.forecast` | TE against IDE (Prop. 6). Both are exact, both are zero at birth, and they are equal when nothing runs through his section |
| K4 | Three separable places: (i) his channels conditioning y (the read; needed for Principle 3); (ii) his section's two-slices writing the **tied** maps and births; (iii) cross-edges and B^× learned from y. Strict K4 as "never learned from" keeps (i) and zeroes (ii) and (iii). Then his read state never moves hers (ρ stays at its prior), and her command's effect on him is not learned. The instrument keeps her own command blocks on x unconfounded either way |
| May need-driven acts be remembered as hers? | ϑ (Prop. 7); it also sets which repertoire she reads him through |
| `own.time`, `mourn.drains` | σ^off on (D)'s clock. Off-time drains cells to anchors at rate ≥ d_min·σ^off and lets the chain's floor ε act at σ^off. One constant couples ageing and draining (CCF3's note); a second σ^off for the chain's floor would separate which-cause from what-it-contains |
| `ache.ages` | Need cost depends on deficit size. A deficit propagates to related cells, and to his section through ρ (her state read into his) |
| `detach`, `letgo.operator` | Cross-edges are pruned by evidence. His section persists as long as her cells do, so whether it relaxes while his channels are absent depends only on d_min and σ^off |
| `hostile.binds`, `bond.any`, L27, `protest.valued` | No term values his channels; the maps are blind to the body's sign. Under TE, her command can value moving his section only as far as that moves her body |

---

## 11. Cost (estimates)

- n = 2Σd_c ≤ 2 × 384 = 768 per component (two sections).
- Per tick and per component: one sparse matrix exponential action and one Cholesky, about 10⁸ flops dense and far less sparse.
- Beam K = 8–16: about 10⁹ flops per tick dense, which is too much at 10 Hz on a laptop.

**Two structural economies, both exact:**
- **Predict is shared** across components with the same J′ (same A, W). Only the update differs.
- **Covariances along a path are data-independent** (w = 0), so components with identical recent engagement histories share Σ.

With these and sparsity, about 10⁸ flops per tick, within budget. Above that, Gaussian BP per component (walk-summable by Prop. 1(c) for scalar stalks).

---

## 12. Failure modes and weaknesses (plainly)

1. **Cost and the beam.** The joint tuple space is the product of her heads and his. Prop. 3's floor term grows with pruning, so a cheap beam forgets less precisely. This is the weakest point in practice.
2. **Forgetting is slow exactly where memory is long** (ε, d_min small). The rates are stated, not good.
3. **Π is borrowed at S2.** Until S4, "her own inverse model" is a shared action-unit coordinate system.
4. **His section can only be as rich as her life.** States she has not lived cannot be read in him (Principle 3's cost). Under strict K4, his signals never refine the tied maps.
5. **One-way influence needs damping** (Prop. 1(d)). An undamped drive of her state by his cannot be represented in the fixed norm.
6. **w ≠ 0 leaves exactness.** The stay branch and the act's moments become moment closures.
7. **The habit at ϑ near 1** has high-variance weights and depends on named non-act sources (Prop. 7).
8. **The frozen query map** (CCE3 §8.6) still decides which contexts can be told apart.
9. **Louis increments are clipped per tick.** Summed per-tick clipping is conservative, not exact.
10. **Prop. 3 is for fixed realised commands, or in expectation** under TV-Lipschitz draws. It is not almost sure in closed loop.

---

## 13. Checks run (/tmp/claude-0/cg5/checks.py; identities only)

| Check | What | Result |
|---|---|---|
| C1 | ω^chan ≤ ω^str ≤ ω^bel + τ⁺, 2000 random instances; CCF1's Q3 | min slack 5.86 ≥ 0; Q3: (0, 16.667, 0, 20) |
| C2 | guarded merge non-expansive in own norm (matrix-fractional) | worst ratio 0.704 ≤ 1 |
| C3 | joint drift (her + his + cross sheaf edges + skew) contracts under arbitrary switching | worst ‖x_T‖/(‖x_0‖e^{−Td_min}) = 3.6·10⁻¹³ |
| C4 | IDE against TE: no y→x path; no her→y path; both | 1.926/1.926; 1.926/1.926; 1.226/1.926 |
| C5 | tempered habit write targets π e^{−(1−ϑ)𝒥} | ϑ = 0: 0.923/0.923; ϑ = 0.5: 0.672/0.667; ϑ = 1: 0.09/0 (variance, m2) |
| C6 | Louis: complete − missing = observed information (scalar latent regressor) | 0.807 (MC) vs 0.798 observed vs 5.59 complete |

---

## Hand-back

**Operation.** One learned sheaf of contexts carries two Gaussian sections, hers and his read through her own maps. The joint state is a Gaussian sum over engagement tuples carried by CF6's chain. Predict is joint sheaf diffusion with circulation; update is gluing each section's own channels; three nested energies are read; learning is Boltzmann-phase ML with Louis information and act-noise instruments; growth is located by obstruction and decided by predictive Bayes factors.

**New.**
- Stability under arbitrary switching from a cone of drifts (block factor width two) that the parametrisation spans exactly.
- ISS of the mixture filter actually run, via a guarded merge that is non-expansive by matrix-fractional convexity.
- Joint forgetting of which cause holds and what it contains, as a cascade.
- A tied his-section that inverts her own generative path (Principle 3), with a per-section cut.
- The interventional "off" form exact in closed form.
- The surprise ordering repaired.

**Weakest point.** The cost of the joint beam over her and his engagements, with forgetting precision traded against pruning, and slow forgetting wherever memory is long.
