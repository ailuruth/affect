# IS-v2 round A, P1 (physics): the covariant propagator, and a gauge-field internal state

Designer P1, new-primitive group. Field: physics (fields, interference, symmetry and gauge, renormalization). Written 2026-12-01 under the designer brief, the primitive addendum and Addendum 2 of both (boldest mechanism that can still be stated in equations; open parts marked **[open]**; no self-judged novelty).

Notation: d is the fiber dimension, n the number of sites, e the number of links, Δ = 40 ms the tick, skew(M) = (M − Mᵀ)/2.

---

## 0. The operation: the covariant propagator (CovProp)

**In one line, the way one states attention:** *carry every signal along a learned connection, sum over every path at once, and let the paths interfere.*

Attention scores by a query and mixes by the scores: one hop, scalar positive weights, convex mixing. A lattice field theory does something else. A source anywhere sets up a field everywhere. The field at a point is the sum over all paths from all sources. Each path is weighted by a decay set by a mass, and it is rotated by the parallel transport (the Wilson line) along it. Two paths that arrive with different rotations interfere. CovProp makes that a differentiable layer.

### 0.1 Inputs and outputs

- **Sites:** X ∈ ℝ^{n×d_x}, with n sites (tokens, lattice sites or memory slots).
- **Links:** an undirected sparse graph E with |E| = e. It is given (a lattice, a pyramid, a causal window) or built from content (top-k).
- **Outputs:**
  - a field Ψ ∈ ℝ^{n×d} (one d-vector per site, its "fiber");
  - the readout Y = ΨW_O ∈ ℝ^{n×d_y};
  - **gauge-invariant observables**: site energies, link tensions and loop holonomies (§0.3).

### 0.2 Equations

From the inputs, per site i and link (i, j):

| Quantity | Equation | Meaning |
|---|---|---|
| source (charge) | J_i = W_J x_i ∈ ℝ^d | what site i emits |
| mass | m_i = m₀ + softplus(w_mᵀ x_i), m₀ > 0 | screening: how far and how long i's influence carries |
| conductance | a_ij = a_ji = softplus(φ(x_i, x_j)) ≥ 0 | how strongly i and j are coupled (symmetric, unnormalised) |
| transport | U_ij = exp(Ω_ij) ∈ SO(d), Ω_ij = h(x_i, x_j) skew; U_ji = U_ijᵀ | how j's fiber is rotated when seen from i |

**The operator** is the screened connection Laplacian:

K = diag(m_i + Σ_j a_ij) ⊗ I_d − [a_ij U_ij]_{i,j}, i.e. (KΨ)_i = m_iψ_i + Σ_j a_ij(ψ_i − U_ij ψ_j).

**The operation:**

  **Ψ = CovProp(X) = K(X)⁻¹ J(X).**

Equivalently, Ψ is the unique minimiser of the quadratic energy

  E(Ψ) = ½ Σ_i m_i‖ψ_i‖² + ½ Σ_{(i,j)∈E} a_ij‖ψ_i − U_ij ψ_j‖² − Σ_i ⟨J_i, ψ_i⟩.

**The path-sum form** is the hopping expansion of lattice field theory. Write D = diag(m_i + deg_i) and A_U = [a_ij U_ij]. Then

  Ψ = Σ_{ℓ≥0} (D⁻¹A_U)^ℓ D⁻¹ J,  so ψ_i = Σ_j Σ_{paths γ: j⇝i} ω(γ) · U(γ) · J_j.

- ω(γ) = Π_{steps (u→v)} a_uv/(m_u + deg_u), times 1/(m_j + deg_j). It decays geometrically with length, at a rate set by the masses.
- U(γ) is the ordered product of transports along γ (the Wilson line).
- The series converges because every block row of D⁻¹A_U has weight Σ_j a_ij/(m_i + Σ_j a_ij) < 1, and the U are orthogonal.

**Readouts that do not depend on the choice of frames (gauge invariants):**
- site energy ε_i = ½m_i‖ψ_i‖²;
- link tension τ_ij = a_ij‖ψ_i − U_ij ψ_j‖²;
- link overlap ⟨ψ_i, U_ij ψ_j⟩;
- loop holonomy χ(□) = tr(U_{i₁i₂}U_{i₂i₃}⋯U_{i_k i₁})/d around small cycles;
- the frustration λ_min(L_U) of the connection Laplacian L_U (K with m = 0).

### 0.3 Properties (each a short derivation)

- **(a) Existence, uniqueness, bound.** xᵀL_U x = ½Σ a_ij‖x_i − U_ij x_j‖² ≥ 0, so K ⪰ m₀I and ‖Ψ‖ ≤ ‖J‖/m₀. The energy is strictly convex.
- **(b) Gauge covariance.** Change every site's frame by g_i ∈ SO(d), with J_i → g_iJ_i and U_ij → g_iU_ijg_jᵀ. Then K → GKGᵀ, with G block-diagonal, so Ψ_i → g_iΨ_i. Every invariant in §0.2 is unchanged. **Per-site nuisance frames drop out of everything read as an invariant.**
- **(c) Flat versus curved.** λ_min(L_U) = 0 iff there is a nonzero global parallel section, i.e. ψ_i = U_ij ψ_j on every link. With uniform mass m, ‖K⁻¹‖ = 1/(m + λ_min(L_U)). The operator therefore *measures* whether a set of pairwise relations is globally consistent. **On a tree every connection can be gauged to the identity, so holonomy needs cycles.**
- **(d) Limits** (what it reduces to):
  - U ≡ I with constant m and a on a lattice gives a screened-Poisson (Yukawa) kernel, i.e. a fixed convolution;
  - a → 0 gives ψ = J/m, a pointwise map;
  - a time-directed chain (non-symmetric) gives a linear recurrence with orthogonal transitions.
- **(e) Interference, computed.** Take a triangle, d = 2, m = 0.2, a = 1, a unit source at node 0, read at node 1. The two paths 0→1 and 0→2→1 differ by the loop holonomy R(θ). Numerically (numpy, scratch check):

| holonomy θ | ‖ψ₁‖ | λ_min(L_U) | tr G₀₀ |
|---|---|---|---|
| 0 | 1.563 | 0 | 3.750 |
| π/2 | 0.597 | 0.268 | 1.897 |
| π | 0.198 | 1.000 | 1.270 |

  The same source, the same conductances and the same masses give a field 8× weaker when the loop's relations are inconsistent. Only the composition of relations around the loop differs.

### 0.4 What it computes that attention or a recurrent update does not

1. **Consistency of relations around loops, in one layer.**
   - Each link carries a content-made relation (a rotation). The output at a site depends on the products of relations around every cycle through it, weighted by length.
   - **Example (no affect).** Several body-worn sensors, each in its own unknown orientation. Content gives pairwise relative-rotation estimates. One CovProp layer returns:
     - each sensor's reading fused in every other sensor's frame, through every chain of sensors (Ψ is the regularised synchronisation solution);
     - a flag, in the tensions and in tr G_ii, when one sensor has slipped and the loops no longer close.
   - **Attention** mixes with positive scalar weights. It cannot form an ordered product of three relations in one layer. A stack must route each path explicitly.
   - **A recurrence (PaTH, orthogonal RNNs)** composes products only along the sequence order, not around cycles defined by content.
2. **A content-dependent range.** The mass m_i sets a correlation length ξ_i ≈ √(ā/m_i) in link units. A site can be local or global depending on its content, in one operation.
   - Attention's reach is global but has no notion of graph distance.
   - Convolution's reach is fixed.
3. **Signed cancellation by route.** Attention can cancel only through opposite values. CovProp cancels the same source with itself when it arrives by two routes with opposite transport.
4. **Frame invariance by construction (gauge covariance).** Inputs that carry per-site or per-source nuisance frames are handled exactly. Attention's dot products change when sites are rotated independently.

### 0.5 Cost

- **Building the operator:**
  - O(e · c_h) for the link network h;
  - O(e · r d) for a rank-2r transport applied by the Rodrigues form, or O(e d³) if U is formed densely with matrix_exp.
- **The solve:** conjugate gradients (K is symmetric positive definite), T iterations of O(e d² + n d).
  - T = O(√κ(K) · log 1/ε), with κ(K) ≤ (m_max + 2 deg_max a_max)/m₀.
  - With a multigrid preconditioner (natural on a lattice pyramid) T is roughly constant.
  - When streaming, a warm start from the last tick's solution gives T ≈ 4–8.
- **Memory:** O(e d² + n d), with the implicit adjoint (below); or ×T if unrolled.
- **Dense all-pairs graph:** O(T n² d²). That is d·T times attention's O(n² d), so CovProp is meant for sparse or structured graphs: O(T n k d²).

### 0.6 How it trains

- **Implicit differentiation** (one adjoint solve with the same symmetric K). For a loss ℓ with ḡ = ∂ℓ/∂Ψ, let Λ = K⁻¹ḡ. Then:
  - ∂ℓ/∂J_i = Λ_i;
  - ∂ℓ/∂m_i = −⟨Λ_i, ψ_i⟩;
  - ∂ℓ/∂a_ij = −⟨Λ_i − U_ijΛ_j, ψ_i − U_ijψ_j⟩;
  - ∂ℓ/∂U_ij = a_ij(Λ_iψ_jᵀ + ψ_iΛ_jᵀ), carried into the Lie algebra as ξ_ij = skew((∂ℓ/∂U_ij)U_ijᵀ), and from there through h by ordinary backprop.
- **No special estimator is needed.** Truncation error of the solve enters the gradient at the same order as in the forward pass.
- In practice: a fixed T, unrolled, with checkpointing, or the implicit adjoint.

### 0.7 The operation's own learning rule (how CovProp becomes a learner)

The connection can also be a **state variable that descends the same energy**. At the solution Ψ*, the envelope theorem gives ∂E*/∂U_ij = −a_ij ψ_iψ_jᵀ. Adding a prediction loss ℓ_pred gives one update on the group:

  **U_ij ← exp(−η ξ_ij) U_ij,  ξ_ij = skew([ −a_ij ψ_iψ_jᵀ + λ_p a_ij(Λ_iψ_jᵀ + ψ_iΛ_jᵀ) ] U_ijᵀ).**

- **The first term is a Hebbian "matter current".** It rotates U_ijψ_j toward ψ_i, so the relation learns to map what co-occurs at j onto what co-occurs at i.
- **The second term is error-driven,** as in test-time training.
- **The memory is relational, not associative.** It holds e · d(d−1)/2 numbers.
- **It lives on a compact group,** so it cannot blow up, whatever the learning rate or the input. No decay is needed for boundedness, only for forgetting.

### 0.8 Failure modes

- **Collapse to a flat connection** (all holonomies ≈ I): CovProp becomes a screened smoother, and interference is lost. Monitor the plaquette traces.
- **Oversmoothing** when masses are small: the field becomes one transported vector everywhere (low rank).
- **Ill-conditioning** when m₀ is too small: CG stalls and gradients grow.
- **Angle wrapping and non-convexity** of learning rotations: synchronisation problems have many local minima.
- **Symmetry:** within one solve, influence is reciprocal. Direction must come from elsewhere (time links, asymmetric sources).
- **Content-made graphs** need a top-k choice, which is not differentiable.
- **Frustration is not always signal:** noise in the relations looks like frustration until enough data is averaged.

---

## 1. The state: space, dimension, structure; what is innate and what is learned

### 1.1 Geometry: two sheets, each a renormalization pyramid

The internal state is a **matter field Ψ on a lattice, coupled to a gauge field U on its links**. Both evolve in time.

**The lattice** has two sheets, S (self) and P (partner). Each sheet is a five-level block-spin pyramid:

| Level ℓ | Sites per sheet | Intra-level links | Role (by time constant, §1.3) |
|---|---|---|---|
| 0 | 16 × 16 = 256 (torus) | 512 | sensorimotor sheet, about 0.1 s |
| 1 | 8 × 8 = 64 | 128 | about 1 s; the need fields live here |
| 2 | 4 × 4 = 16 | 32 | about 10 s |
| 3 | 2 × 2 = 4 | 4 | about 100 s |
| 4 | 1 | – | about 17 min and longer |

**The links:**
- **intra-level links**, as in the table;
- **block-spin links** from each coarse site to its four children: 340 per sheet;
- **mirror links** S_x ↔ P_x at every one of the 341 sites;
- **memory links:** up to 32 retrieved episodic sites, each attached to its 8 best-matching level-1 or level-2 sites (≤ 256 links);
- **time links:** each site at t to itself at t−1.

Totals: **682 sites, about 2,630 spatial links, plus 682 time links.**

**The fiber** is d = 16, and the gauge group is SO(16).

**State sizes:**
- The fast matter state Ψ_t has 682 × 16 = **10,912 dimensions**.
- The gauge field holds 2,630 × 120 = **315,600 Lie-algebra coordinates per memory level**. With the six-level consolidation chain (§5) that is about 1.9 M numbers per person sector.
- The need fields have **256 dimensions** (§4).
- The episodic store holds up to 10⁵ episodes (§5).

### 1.2 The dynamics in one equation per tick

At tick t, given sources J_t (§3), the previous field Ψ_{t−1} and the current connection U_t:

  **Ψ_t = argmin_Ψ E_t(Ψ),**
  E_t(Ψ) = Σ_x ½m_x‖ψ_x‖² + Σ_{(x,y)} ½a_xy‖ψ_x − U_xyψ_y‖² + Σ_x ½κ_x‖ψ_x − U^τ_xψ_{x,t−1}‖² − Σ_x⟨J_{t,x}, ψ_x⟩.

That is, Ψ_t = K̃_t⁻¹(J_t + κU^τ_tΨ_{t−1}), where K̃_t is the spatial CovProp operator plus diag(κ). **The time link is a CovProp link** with conductance κ_x and transport U^τ_x. Each tick is one implicit-Euler step of a covariant, screened field equation.

**Stability (derived; checked numerically on random graphs).**
- In y = diag(κ)^{1/2}Ψ, the update is y_t = C_t U^τ_t y_{t−1} + diag(κ)^{1/2}K̃_t⁻¹J_t, with C_t = diag(κ)^{1/2}K̃_t⁻¹diag(κ)^{1/2}.
- K̃_t ⪰ diag(m₀ + κ), so 0 ⪯ C_t ⪯ diag(κ/(κ + m₀)).
- Hence ‖C_tU^τ_t‖ ≤ ρ = max_x κ_x/(κ_x + m₀) < 1.
- **The state is a contraction in the κ-weighted norm, whatever the content-made transports, conductances and masses.** It is input-to-state stable with gain ≤ 1/(1 − ρ) times the source bound.
- Check: 12 sites, d = 4, κ ∈ [1, 1000], 30 random SO(4) links: ‖C‖ = 0.991 ≤ ρ = 0.999.

**The transports, by time scale:**

  U_xy(t) = R_xy(t) · exp(Ā_xy + A^{(1)}_{xy}(t)).

| Part | What | Time scale |
|---|---|---|
| R_xy(t) | the content transport: a rank-4 rotation (two planes, Rodrigues form) from a link network h_θ(ψ_{x,t−1}, ψ_{y,t−1}, type_xy, c_t), where c_t is a 256-d pooled-invariant context | per tick |
| Ā_xy | the population background connection, learned on Seamless | fixed after pretraining |
| A^{(1)}_xy | the lived connection: the visible end of a consolidation chain, learned by living (§5) | minutes to months |

**Masses, conductances and time couplings** come from small networks of the local field and context:
- the base mass m_x is set at its level's value and modulated by content within ×[0.1, 10];
- the need fields modulate masses and conductances (§4).

### 1.3 The renormalization structure (time scales from reflex to temperament)

**Time constants.** Each level has its own time coupling, so a site's own time constant is τ_x ≈ Δ·κ_x/m_x:

| Level | κ_ℓ/m | τ |
|---|---|---|
| 0 | ≈ 2 | ≈ 0.1 s |
| 1 | ≈ 25 | ≈ 1 s |
| 2 | ≈ 250 | ≈ 10 s |
| 3 | ≈ 2,500 | ≈ 100 s |
| 4 | ≈ 25,000 | ≈ 17 min |

Content-dependent masses move each τ by up to ×10 either way. **Inertia is a field:** how long a configuration persists depends on what it is.

**The block-spin links make the pyramid a coarse-graining.** Training (§7) asks each level ℓ to predict the **covariantly block-averaged future of level ℓ−1 at its own horizon**:

  ψ̄^{(ℓ−1)}_{X,t} = ¼ Σ_{x∈children(X)} U^{b}_{Xx}ψ^{(ℓ−1)}_{x,t},

predicted over [t, t + τ_ℓ]. **So the coarse levels are forced to carry what is relevant at long scales, in the renormalization sense, and to let the rest decay.**

**Scale–time curvature.** Two maps leave a level-ℓ site:
- "advance one tick, then coarse-grain";
- "coarse-grain, then advance".

They differ by the holonomy of the (time, scale) plaquette,

  F^{τℓ}_{x,t} = U^{b}_{Xx,t} U^{τ}_{x,t} U^{bᵀ}_{Xx,t−1} U^{τᵀ}_{X,t},  read as 1 − tr F^{τℓ}/d.

It is large when fast events are rotating the frame of the slow state. **It is the state's own measure of "this moment is changing my longer-term configuration".**

**Persistence across sessions:**
- At session end, levels 3–4 of Ψ and the whole gauge chain are saved.
- Across a night, levels 3–4 decay by a night factor (learned in Stage 2, §7).
- Levels 0–2 restart from the population mean.

### 1.4 Innate and learned

| Innate (form, physical limits, reflexes) | Learned from Seamless (population, pretraining) | Learned by living (online and nightly) |
|---|---|---|
| The lattice's form: two sheets, the pyramid, the fiber d, the group SO(16), CovProp as the update | The channel encoders and injection profiles (§3) | The lived connection A^{(1)} and its chain (§5) |
| m₀ and the per-level κ ranges | The link networks h_θ, the mass and conductance networks | The per-person boundary gauge and baselines (§3) |
| The weight tying of S and P (§3) | The population background connection Ā | The episodic store |
| The need set (bond, rest, safety, novelty), their deficit dynamics and constants (§4) | The forward body model F (§3) | Nightly: the slow networks θ, with rehearsal (§5) |
| The presence gate and the own-speech mask | The readouts to face, voice and timing (§6) | Per-person night decay and the relief template n_b (nightly recompute) |
| Reflexes: startle; satiety display at bond relief; blink | Need-to-geometry gains σ, γ (§4), fitted by likelihood with simulated deficits | |
| Physical limits: the 52-control box and slew rates; Kokoro parameter ranges | The intake predictor (for valuation; then refined by living) | |

---

## 2. Emotion as regions and trajectories of the field

No variable is named for emotion. The field has a small set of **gauge-invariant observables**, about 5.5 k per tick. Emotion is expected to appear as regions and trajectories in this space and in the gauge-fixed field itself.

### 2.1 The observables

| Observable | Count | Physics name | What it carries |
|---|---|---|---|
| site energies ½m_x‖ψ_x‖² | 682 | energy density | where the state is loaded |
| link tensions a_xy‖ψ_x − U_xyψ_y‖² | ≈ 2,630 | magnetic or frustration energy | where relations fail to close: incongruence (face against voice against words, him against me) |
| temporal tensions κ_x‖ψ_{x,t} − U^τψ_{x,t−1}‖² | 682 | electric energy | the rate of reconfiguration |
| mirror overlaps ⟨ψ^S_x, U^{SP}_xψ^P_x⟩ | 341 | — | co-configuration with him, signed |
| plaquette holonomies χ(□) and scale–time curvature | ≈ 700 | curvature | how the learned relations themselves are bent right now |
| masses and time constants m_x, κ_x/m_x | 682 | correlation lengths | how far and how long things carry: inertia |
| the need fields ρ_k(x) | 256 | charges | §4 |

### 2.2 Expected structure (hypotheses, each a derivation from the equations or a test, not a built-in)

**H1. Arousal-like axis = total electric energy** plus the scale–time curvature.
- Arousal should be high when the configuration is being rewritten fast, and when fast events rotate slow frames.
- Prediction: it covaries with partner prosody energy and with the agent's own movement amplitude in Seamless, and its decay follows the masses.

**H2. Valence-like structure = the signed change of total need energy** Σ_k Σ_x D(ρ_k(x)), and of the mirror overlap.
- That is drive reduction read off the structure, in the sense of Keramati–Gutkin and Tschantz (index, round 7).
- It is a *candidate* axis, tested for, not a readout that drives anything.

**H3. Incongruence and ambivalence = curvature.**
- A smile with a tense voice or bitter words: on the P sheet, the face sites, the voice sites and the word sites receive sources whose content-made transports do not close around the loops between them. Link tensions and λ_min rise even when each channel alone is ordinary.
- This is the §0.4 computation applied to him.
- **Prediction:** on Seamless, frames where a person's face code and prosody combine unusually relative to that person's baseline have higher P-sheet frustration. Frustration predicts the listener's later response (a longer gap, less mirroring) beyond the channels taken one at a time.

**H4. Moods and inertia = slow, low-mass configurations of levels 2–4.**
- Emotional inertia (the lag-1 autoregression of Kuppens 2010) is the learned κ/m of the configuration occupied.
- **Critical slowing down** (van de Leemput 2014) appears as masses falling and correlation lengths growing before the state switches region. Both are direct readouts here, not inferences.

**H5. Category-like states = metastable configurations with topological protection.**
- On the coarse torus, a configuration whose phase (in a plane of the fiber) winds around a frustrated plaquette cannot relax continuously to a uniform state without the field vanishing somewhere. It is a vortex.
- Such configurations persist until an opposing input annihilates them. **Discreteness can arise from topology in a continuous field.**
- Exact for the abelian ablation (U(1)⁸ fibers: integer winding per plane per plaquette, computed covariantly as (1/2π)Σ_edges arg(ψ̄_x U ψ̄_y) − hol(□)).
- **[open]** The classification of defects for SO(16) is not worked out. Low-|ψ| sites ringed by high tension are used as an operational defect detector.

### 2.3 How the regions are found

1. **Slow and fixed points.** Run the autonomous dynamics with the inputs held at the partner's baseline and needs at chosen charges. Minimise q = ‖Ψ_{t+1} − Ψ_t‖² in a fixed gauge (fixed by the boundary frames, §3). Linearise and read the time constants (Sussillo–Barak; Maheswaranathan 2019; JSLDS, notes).
2. **State segmentation** of the 5.5 k invariants (after PCA to about 128): a sticky HDP-HMM or GLM-HMM (Calhoun 2019, notes), on Seamless and on lived data.
3. **Across people:** Dynamical Similarity Analysis (Ostrow 2023, notes) between persons' and pairs' trajectories, to separate shared regions from person-specific ones.

### 2.4 How the regions are shown to be affective (without labels)

A region counts as affective only if it passes, against shuffled and person-permuted nulls:
- **(i) it depends on the needs:** in living, occupancy changes with the need charges;
- **(ii) it is moved by his affiliative or aversive signals through the mirror links,** and the effect disappears when the mirror links are cut;
- **(iii) it changes expression:** occupancy predicts face, prosody and timing readouts, held out;
- **(iv) it persists** with time constants in the range of emotion durations (Verduyn 2014, notes) and shows inertia;
- **(v) lesion:** clamping the region's invariants (by adding the reverse source) changes behaviour in the direction its occupancy predicts.

**Grounding in words.** Claude never sees the state. Region identity should nonetheless become decodable from the words Claude's selected drafts use (§6.4). Decodability above a shuffled null is the grounding test.

---

## 3. Reading the partner through the agent's own body

### 3.1 Exchange symmetry (the core constraint, made structural)

- **The sheets are weight-tied.** Each sensor channel c enters P with exactly the same encoder, injection profile and frame as the agent's own read-back of the same channel enters S:
  - his face (52 ARKit-like controls, see below) against the avatar's own face as read by the same face reader;
  - his voice features against Kokoro's own output features;
  - his words against the agent's own spoken words, both through the same text encoder.
- **The forward body model F** (level-0 field → predicted features) is one network used on both sheets.
- **The model is invariant under swapping S and P together with swapping the inputs.** Only four things break the symmetry:
  - **(1) efference:** only S receives the agent's motor commands;
  - **(2) needs:** only S carries deficit fields;
  - **(3) the mirror links' learned transports;**
  - **(4) masses** may differ by sheet (a gain asymmetry, as Gallese 2014 puts it, notes).
- **Training uses both role assignments of every Seamless dyad.** Each person is "self" once and "partner" once, with the same weights.

### 3.2 Reading is inversion through the agent's own forward model

The P sheet's sources are:

  J^P_{t,x} = E(x^P_t)_x + E_err(x^P_t − F(Ψ^P_{t|t−1}))_x.

- The first term is direct injection through the shared encoder.
- The second is the prediction error of his features under the **agent's own forward body model** applied to his sheet.
- So his field is the configuration that, run through the agent's body, would produce what he shows. This is amortised analysis-by-synthesis (Kilner–Friston–Frith 2007, notes: "no separate inverse model").
- **His smile is understood as the configuration that would make the agent smile. That configuration is a whole field,** with its relations to voice and words and its frustration, not a smile score.

### 3.3 The mirror links

- S_x ↔ P_x carry learned transports U^{SP}_x(t) = R^{SP}_x(t)·exp(Ā^{SP}_x + A^{(1),SP}_x(t)). So his configuration induces self configuration through the CovProp solve.
- **The transport is free:**
  - identity gives contagion;
  - a rotation gives a complementary response (his distress → the agent's concern rather than distress);
  - a sign flip gives counter-mirroring.
- **Its strength** is the conductance a^{SP}_x, set by context and, through the bond need, by deficit (§4).
- Copying is neither prevented nor built in. Mirroring emerges where Seamless and living make it predictive (D171).

### 3.4 The per-person baseline

**Per-channel normalisation T_j.** For partner j:
- per-channel median and MAD over all his past sessions, consolidated nightly;
- the population prior for his first 30 minutes;
- F0 in semitones relative to his long-run median.

**The boundary gauge g_{j,x} ∈ SO(16)** at P's level-0 injection sites.
- It is updated online by the same gradient as the connection (§0.7).
- It absorbs his idiosyncratic expression geometry, e.g. his "neutral" sits where another person's half-smile sits.
- **By gauge covariance (§0.3b), any change of his expression geometry that is a pure frame change is absorbed here exactly,** with zero change in the interior relations. This is the per-person baseline in the form of a frame.

### 3.5 What his signals are, in practice (live and in training)

- **Face.**
  - Live: MediaPipe 52 blendshapes, the same coordinates as the avatar's 52 controls.
  - Training: Seamless's 137-d Imitator code (released for all hours), mapped to the 52-d control space by a bridge network trained on a subset where MediaPipe is run on Seamless video (≈ 400 h, §7). So the body coordinate is the agent's own control space in both.
- **Voice:**
  - an audio encoder over 80-bin log-mel at 25 Hz;
  - F0, energy, voicing and speaking rate, all relative to his baseline;
  - the frozen turn model's (MaAI VAP) frame features, injected at a fixed set of level-0 sites on both sheets.
- **Words:** streaming STT text, embedded at word ends (frozen MiniLM-L6, PCA 64).
- **Own-voice echo mask:** while the agent speaks, plus 300 ms, his voice channels are zeroed at P's injection and excluded from presence and intake.

---

## 4. Needs as structure: charges that change the geometry, satiation as neutrality

### 4.1 Needs are charge fields, not scalars

There are four innate needs: k ∈ {bond, rest, safety, novelty}. Each is a **deficit field ρ_k(x) ∈ [0, 1] over the 64 level-1 sites of the S sheet.** Together they make 256 variables, with drive D(ρ) = ρ²/2 per site.

  ρ_k(x, t+Δ) = clip_[0,1]( ρ_k(x,t) + Δ[ λ_k(x) − κ_k ι_k(x,t)·1[ρ_k(x,t) > 0] − ν_k(L_grid ρ_k)(x,t) ] ),

where:
- λ_k(x) is the innate leak;
- ι_k ≥ 0 is the intake density at site x;
- L_grid is the scalar 8 × 8 Laplacian. Diffusion spreads relief across sites and conserves the total.

**Why a field.** Relief is local: intake lands where the satisfying signal's representation lands. Different affiliative signals (his smile, his laugh, a warm voice, his gaze while the agent speaks, his words) occupy different parts of the level-1 sheet, so **the bond need has a shape.** It can be sated where "being smiled at" lands and still hungry where "being listened to" lands. Diffusion gives partial cross-satiation, at learned-by-Seamless distances (the injection profiles decide what lands near what).

### 4.2 The intake densities

**Bond.** Intake is read from the **partner-evidence field Ψ^{P|ev}:** a second CovProp solve on the P sheet alone, mirror links cut, with its own time recursion.

  ι_b(x,t) = π^p_t · ( [⟨n_b(x), Ū^{SP}_x ψ^{P|ev}_{x,t}⟩ − med_j(x)] / MAD_j(x) − θ_b )₊.

- **Presence π^p_t** is required: bond intake happens only while he is present. As in IS-9, presence means:
  - a face detected with confidence ≥ 0.5 and landmark-motion variance above the reader's noise floor in the last 2 s; or
  - his voice activity in the last 5 s, masked during own speech + 300 ms.
- **The relief template n_b(x)** is the normalised level-1 response of the S sheet to the **innate satiety-display source J^sat**, computed with the needless base operator. It is recomputed nightly and fixed during the day. "Affiliative" means: his evidence, carried into the agent's frame, overlaps the configuration that the agent's own relief produces.
- **Ū^{SP}** is the consolidated (nightly-frozen) mirror transport, not the content or fast part.
- **med_j and MAD_j** are his long-run baseline of this overlap at x: the per-person baseline.
- **The own state cannot feed the intake through the coupled field,** because the evidence field excludes S. The agent's own satiety display can still reach him and come back through his face; that is real social contingency, bounded in §4.4.

**Rest.**
- The load density is own motor energy (efference magnitude and own speech energy) at x's level-0 children.
- Intake is quiescence of those children.
- Fatigue is therefore local to the parts of the body used.

**Safety.**
- The deficit grows with startle sources (innate detector, as in IS-9 §4) and with large evidence-prediction errors at x.
- Intake is sustained low error at x over tens of seconds.

**Novelty.**
- The deficit grows when the prediction error at x sits below its running baseline (boredom).
- Intake is learning progress, the drop in error at x over the last chunk.

### 4.3 How a need acts: it bends the geometry of the field

Every need effect is proportional to the local drive gradient D′(ρ_k(x)) = ρ_k(x).

1. **Salience as range (screening).**
   m_x ← m^{base}_x · exp(−Σ_k s_k σ_k(x) D′(ρ_k(x))), with s_k = +1 for bond, safety and novelty, and −1 for rest.
   - A deficit lowers the mass where its satisfiers live. Their signals then carry further and longer through the state and reach readouts and memory queries more: **hunger makes food cues long-range.**
   - Rest raises mass at the loaded motor sites: tiredness as damping.
2. **Coupling to him.**
   a^{SP}_x ← a^{SP,base}_x (1 + γ_b(x) D′(ρ_b(x))).
   A bond deficit strengthens the mirror coupling where it is unsated: more moved by him (social baseline theory; Liu–Dulac's need population, notes).
3. **Recall.**
   Each episodic memory site i stores the relief r_i(x) ≥ 0 it was followed by. When attached, its mass is lowered by exp(−μ Σ_x w_ix r_i(x) D′(ρ_b(x))): episodes that relieved the present deficit carry further.
4. **Choice (bounded valuation).** For discrete options a (onset now or wait, backchannel and laugh options, Claude's drafts, §6), with a likelihood-trained intake predictor:
   V(a) = Σ_k Σ_x [D(ρ_k(x)) − E_a D(ρ̂_k(x, t+h))],
   log π(a) = log π_lik(a) + β V(a), with β innate.

The gains σ, γ, μ ≥ 0 are fitted on Seamless by likelihood, with deficits simulated by the innate dynamics on each participant's real partner signals (§7). They are floored at small innate minima, so needs never become inert.

### 4.4 The carried constraints, shown in this form

- **(C1) The pull fades to exactly zero at satiation.**
  - Every route in §4.3 is multiplied by D′(ρ(x)) = ρ(x) or bounded by D(ρ(x)).
  - At ρ_k ≡ 0 the operator equals the needless base operator, so **Ψ is identical to the state of the model with the need removed: an exact ablation equivalence.**
  - Surplus intake (ρ = 0) is cut by the indicator, and ρ ≥ 0 by the clip, so there is no push below the setpoint.
  - **The fade is local:** the pull persists only on the support of the unsated part of the field. **Satiation is a property of the field's support, not of a number.**
- **(C2) Bond intake only while he is present:** the π^p factor.
- **(C3) Per-person baseline:** T_j, med_j and MAD_j, and the boundary gauge g_j.
- **(C4) The own-voice echo is masked** from injection, presence and intake.
- **(C5) Nothing learned targets his expressions.** Every learned part and its target:

| Learned part | Its target or loss |
|---|---|
| encoders, link, mass and conductance networks, F | multi-step likelihood of *both* people's features (knowing, not choosing) |
| hazards and prosody readouts | likelihood of the self role's events and prosody |
| fast connection | the energy plus prediction loss (§0.7) |
| intake predictor | likelihood of intake |
| need gains σ, γ, μ | likelihood |

  - **No target, sample weight or reward is a function of his expressions, his smiles or engagement.**
  - The only relief-weighted quantity is V. It is drive reduction of a satiable deficit field, bounded by the current drive (Laurençon's corollary, notes) and zero at satiation: L25 as narrowed.
  - Face and voice readouts are never valued. Only discrete timing and draft options are.
- **(C6) The rate identity.** Sum the deficit dynamics over sites and time. Diffusion sums to zero over the torus, so
  Σ_xρ_b(x,T) − Σ_xρ_b(x,0) = Λ_b T − κ_b Σ_t Σ_x ι_b(x,t)1[ρ_b > 0]Δ + C⁻_T − C⁺_T,
  where Λ_b = Σ_xλ_b(x) and C^± are the clip corrections.
  - The left side lies in [−64, 64].
  - **So the long-run rate of relieving intake is at most Λ_b/κ_b, whatever he does.**
  - The agent cannot usefully absorb more of his warmth than the leak. With V bounded by the current drive, nothing in the loop grows with his expressions.
- **Stated limits (carried):**
  - replays, a television, a video call or a third party in view can feed the bond;
  - his genuine response to the agent's own display counts as intake (contingency is not tested);
  - **the avatar's own read-back is a mouth smile today, so the self side of the exchange-symmetric encoder learns most face channels from Seamless people, not from its own face** (until D173).

---

## 5. Learning by living, inside the core

### 5.1 Online, in conversation (every tick, or every 200 ms where marked)

1. **The matter field Ψ_t:** §1.2.
2. **The lived connection**, by the operation's own rule (§0.7), every 200 ms:
   A^{(1)}_e ← A^{(1)}_e − η_{type(e)} ξ_e + (g₁₂/C₁)(A^{(2)}_e − A^{(1)}_e)Δ′.
   - ξ_e is the Hebbian matter current plus the error-driven term.
   - Its loss is the next-k-ticks prediction of both people's features through F.
   - Its adjoint is one extra CovProp solve.
   - Edge types learn at meta-learned rates η: P-sheet, mirror and memory links learn fastest; S-sheet links slowest.
3. **The boundary gauge g_j and the baselines T_j:** running medians and MADs, plus the gauge by the same gradient.
4. **The episodic store.** Write an episode every 2 s, and at events (an electric-energy peak, a need-charge change, a turn end):
   - **key:** 256 invariants of levels 1–2;
   - **value:** a snapshot of levels 1–3 in the boundary-fixed gauge, the relief r(x) that followed, and a pointer to the transcript snippet.
   - Retrieval is top-32 by key, with the need-biased masses of §4.3.
5. **The need fields:** §4.

### 5.2 Nightly, on the Mac (replay and consolidation)

1. **The consolidation chain** (Benna–Fusi 2016, notes) on every link's Lie-algebra coordinates:
   - C_k dA^{(k)}/dt = g_{k−1,k}(A^{(k−1)} − A^{(k)}) + g_{k,k+1}(A^{(k+1)} − A^{(k)});
   - six levels, C_k = 4^{k−1}, time constants from about 5 minutes to about 3 months;
   - integrated at night over the elapsed day.
   - Memory traces decay as about t^{−1/2}. The chain neither freezes nor forgets abruptly.
2. **Replay of the day's stored feature streams** (Principle 7: features only, kept on the Mac):
   - The streams run through the model to fine-tune the slow networks θ (encoders, link networks, readouts) at a small learning rate.
   - **Seamless rehearsal** at mixing ratio r_n = 1/n over lived days (Shin 2017's reading: joint training on everything lived).
   - **An EWC anchor** with decaying Fisher, and continual backprop to keep plasticity (Dohare 2024, notes).
   - Cost: about 1–3 h of the day's features is 0.1–0.3 M ticks per role. On the M1 that is minutes per pass. **[measure]**
3. **Consolidation of baselines and frames:** T_j and g_j.
4. **Episodic merge:** cluster near-duplicate episodes, keep prototypes, prune by age × relief.
5. **Recompute n_b** with the updated base operator. Recompute the coarse-state night decay.
6. **Offline region analysis** (§2.3), for the record only.

### 5.3 Stability against forgetting over weeks to months (the account)

- **(i) Compactness.** The relational memory lives on SO(16)^E and cannot blow up or saturate. The matter state is a contraction (§1.2).
- **(ii) Power-law retention** through the six-level chain, with lifetime about N/log N per Benna–Fusi.
- **(iii) Gauge separation of person-specific change.** A partner's change of expression geometry is absorbed first by the cheapest degrees of freedom: the boundary gauge g_j and the partner-sector links. Interior S relations, shared across partners, move least.
  - Per-person sectors of A^{(k)} (P-sheet, mirror and injection links) are stored per person, so a second person does not overwrite the first.
- **(iv) Slow weights** change only at night, with rehearsal of Seamless and of all lived days, under an EWC anchor.
- **(v) A curvature prior** on the slow connection: the Wilson action β_W Σ_□(d − tr U_□), with β_W small and learned. It keeps relations from fragmenting under noise without forcing them flat.
- **(vi) Measured, not assumed:** the stability gap within sessions and BWT across them (§9).

### 5.4 What living converges to (argument)

- **The matter field** has a unique fixed point for fixed sources and connection (contraction).
- **The fast connection** is a stochastic gradient step on a bounded, smooth function on a compact manifold. With constant plasticity its iterates stay in the neighbourhood of local minima of the expected energy plus prediction loss, at O(η) misadjustment. That is a stationary, tracking regime, not Robbins–Monro convergence (Borkar; Wang–Shi–Fox, notes).
- **Two time scales** (connection ≪ field) make the field quasi-static for the connection's update.
- **[open]** Uniqueness of the lived connection's limit is not claimed. Synchronisation landscapes are non-convex.

---

## 6. Outputs

### 6.1 Face

- 52 controls: c_t = clip_box(slew(D_face(Ψ^S_{level 0,1}) + reflex_t)).
- **Reflexes (innate):**
  - startle → blink, brow raise and orienting;
  - bond relief → the satiety display, with gain ∝ −dD_b/dt (exactly 0 at the floor);
  - spontaneous blink.
- Each reflex is also injected as a source into S, so the state knows its own reflexes and the field shapes their context.
- **Physical limits:**
  - the control box and per-control slew rates;
  - a critically damped second-order muscle filter (innate time constants).

### 6.2 Voice (Kokoro, af_bella)

Per clause, the prosody targets from a readout of S levels 0–2 are:
- speed (Kokoro's speed parameter, within [0.8, 1.25]);
- F0 shift and F0 range (semitones), applied by post-synthesis pitch modification;
- energy (gain);
- the pre-clause pause;
- an offset of Kokoro's 256-d style vector within a small ball around af_bella.

The readout is trained on the self role's per-clause prosody statistics in Seamless. A calibration table maps targets to Kokoro settings: synthesise a grid, measure F0, rate and energy, invert.

### 6.3 Timing

Discrete-time hazards at 25 Hz, read from S levels 0–1 plus the VAP features:
- turn onset;
- backchannels, as verbal (a Kokoro "mm-hm" set) or nod;
- laughs, from a small innate bank of pre-synthesised af_bella laugh sounds (a physical vocal repertoire).

Training: Seamless self-role events, with laughter from transcript tokens. The tilt β V(a) of §4.3 is the only need route into timing.

### 6.4 The coupling to Claude (no numbers or words about the state)

1. **When:** Claude is called at the predicted turn end (onset hazard plus VAP). Speech is interruptible by the hazards.
2. **Which words:**
   - Claude writes 3–4 drafts (or forks), and the state selects one by
     score(d) = cos(T(d), T̂(Ψ^S)) + βV(d).
   - T is the text encoder. T̂ is the readout predicting the embedding of what this self would say next, trained on Seamless transcripts.
   - Claude sees only the draft it "said".
3. **Memory as words that were said:** retrieved episodes contribute verbatim snippets of past conversation to Claude's context.
4. **Claude acts on the state** through its spoken words, which enter S as the own-words source. Reappraisal is what hearing oneself say something does to the field.

Claude never receives body values, latent values or state labels.

---

## 7. Training spec

### 7.1 Data

- **The whole of Seamless Interaction:** 4,065 h, 64,739 interactions, 4,284 people, both role assignments.
- **Features:**
  - Imitator 137-d face plus head pose, at 30 Hz resampled to 25 Hz;
  - audio log-mel, F0, energy and voicing computed from the 48 kHz audio;
  - VAD;
  - transcripts with word times (text embeddings; laughter tokens);
  - MaAI VAP frame features, run offline over the audio.
- **The bridge:** MediaPipe-52 on about 400 h of Seamless video (Imitator → 52-control bridge network).
- **The avatar self-model:** drive the avatar with random controls and read back with the live face reader. This trains F's self-read part.

### 7.2 Losses (one objective)

  ℒ = Σ_t [ ℓ_pred^S + ℓ_pred^P (multi-step, k ∈ {1, 5, 25} ticks, both through the same F) + Σ_ℓ ℓ_RG^{(ℓ)} (each level predicts the covariant block-average of level ℓ−1 at horizon τ_ℓ, cosine with an EMA stop-gradient target, as in SPR) + ℓ_hazard (onset, backchannel, laugh; discrete-time NLL) + ℓ_prosody + ℓ_text (cosine) ] + β_W·Wilson(Ā) + weight decay.

### 7.3 Stages

| Stage | What | Compute (A100-hours) |
|---|---|---|
| 0 | Feature extraction: audio features, text embeddings, VAP over 4,065 h; MediaPipe on about 400 h of video (CPU). **Data movement dominates: run on a cloud machine near the Hugging Face host** | ≈ $100–300 in CPU, storage and egress; GPU small |
| 1 | Pretraining: 2 epochs, 20-s chunks, state carried across chunks, batch 128 dyads. Fast connection off; Ā learned; needs simulated by their innate dynamics on real partner signals | 22 (optimistic) to 66 (pessimistic) |
| 2 | Living meta-training: Seamless person and pair sequences (sessions of about 9 interactions; recurring pairs up to 12 sessions). Inner loop: the online connection, boundary gauge and baselines, with simulated nights (chain integration) between sessions. Outer loss: prediction on later interactions and the next session. Meta-trains η per edge type, λ_p, the chain conductances and the night decay. First-order meta-gradient through the last 250 inner steps. **[open]: the meta-gradient's truncation and its cost** | 15–60 |
| 3 | Calibration: the Kokoro prosody map, the avatar self-read model, readout fine-tuning | ≈ 5 |

### 7.4 Arithmetic and cost

- **Forward per tick:** ≈ 100 M MACs ≈ 0.2 GFLOP. Training with checkpointing is about 4×, so ≈ 0.8 GFLOP.
- **Per epoch:** 4,065 h × 3,600 × 25 × 2 roles = 7.3 × 10⁸ tick-passes, about 5.9 × 10¹⁷ FLOP.
- **Effective throughput** for batched small blocks: 5–15 TFLOP/s on an A100 with a fused kernel for the batched block-CG on the stencil (the level-0 torus matvec is 4 rolls plus batched 16 × 16 products). That gives **11–33 A100-h per epoch.**
- **The main run (Stages 1–3): about 40–130 A100-h, about $75–235** at $1.79/h. On H100 SXM at $3.99, about the same in dollars.
- **A sweep:** 16 configurations at 1/8 of Stage 1 (lattice size, d, rank of R, κ ladder, need-gain floors, η ranges) is about 50–130 A100-h, about $90–235.
- **With 2× headroom and Stage 0:** about $600–1,200 all in.
- **Main engineering risk:** an unfused implementation is about 10× slower. The Triton kernel for the batched block-CG and the Rodrigues transport is the critical piece of work.

**Parameters:** about 20 M trainable:
- encoders ≈ 5 M;
- link networks (5 edge types, hidden 64) ≈ 1 M;
- mass and conductance networks ≈ 0.3 M;
- Ā ≈ 0.32 M;
- F ≈ 5 M;
- readouts ≈ 3 M;
- the bridge ≈ 1 M;
- the remainder in context and site embeddings.

---

## 8. Inference spec (M1 Pro, 16 GB)

### 8.1 Per tick (25 Hz, 40-ms budget)

| Step | MACs |
|---|---|
| encoders | ≈ 5 M |
| link networks over ≈ 2,630 links | ≈ 37 M |
| transports | ≈ 1 M |
| the main solve: 8 warm-started CG iterations at ≈ 1.7 M MACs each, plus a pyramid V-cycle | ≈ 14 M |
| the P-evidence solve | ≈ 6 M |
| the adjoint solve and connection update, at 5 Hz | ≈ 4 M amortised |
| readouts | ≈ 5 M |
| **total** | **≈ 75–100 M (≈ 5 GFLOP/s)** |

### 8.2 Time and memory

- **Time estimate:** 4–10 ms per tick, dominated by about 150 kernel dispatches, on MLX or MPS. CPU with Accelerate is a fallback.
- **Memory:**
  - weights 80 MB fp32;
  - the gauge chain about 7.6 MB per person sector;
  - the episodic store ≤ 0.5 GB at 10⁵ episodes;
  - **under 1 GB in all, well inside the ≈ 3 GB budget.**

### 8.3 Must be measured on the Mac

- per-dispatch overhead and the tick time on MLX against MPS;
- the CG iterations needed at warm start for a 10⁻³ residual;
- Rodrigues against matrix_exp on the GPU;
- retrieval latency at 10⁵ episodes;
- the nightly replay's duration;
- the whole stack's memory with the state model running (target ≤ 12 GB).

---

## 9. Evaluation (kept for after the choice; not for selection)

**The published floor, used as published:**
- Full-Duplex-Bench v1 (pause handling, backchannel, smooth turn-taking, user interruption), v1.5 (overlap) and v2 (multi-turn), through the whole cascaded stack;
- the VAP evaluation protocol (Ekstedt–Skantze 2022: shift/hold, shift prediction, backchannel prediction, short/long) for the onset and backchannel hazards;
- published backchannel-prediction protocols (Ruede 2017; Inoue 2025, notes).

**Continual learning, on Seamless sessions in sequence** (per person and per recurring pair, several orders, compressed nights; the reports say that time is compressed):
- the GEM score matrix R_{i,j} (held-out NLL of session j after living through i), with ACC, BWT and FWT, and the frozen pretrained model as the FWT baseline;
- De Lange's continual evaluation within sessions (min-ACC, WC-ACC, WF, WP: the stability gap);
- CLEAR's next-session score as the headline "lived" number;
- planted change probes: a baseline shift mid-sequence, a swapped partner, a returning partner after others (tests the per-person sectors).

**M6:** n_t is the PCA-64 of the invariants, run causally.

**Internal-state analyses:** §2.3–2.4; critical-slowing and inertia readouts against Seamless within-person autocorrelations.

**Ablation predictions (derived from the equations):**

| Ablation | Predicted effect |
|---|---|
| flat connection (R ≡ I, A ≡ 0) | lose H3: the frustration–listener effect vanishes, and person-specific relation learning (BWT and FWT gains) shrinks to baselines only |
| abelian fibers (U(1)⁸) | lose order-dependent composition. The predicted effect is on sequences of channel cues whose order matters, e.g. a smile then a frown against a frown then a smile |
| m → ∞ (no propagation) | reduces to a pointwise model. Lose the pyramid's long time constants and cross-channel effects |
| mirror links cut | lose the contagion and complementarity effects; partner-conditioned self prediction falls to the population level |
| need modulation off | needs act only through V. Lose need-dependent region occupancy (§2.4 i) |
| no lived connection | no FWT or BWT beyond the baselines |
| no scale–time curvature readout | no change in behaviour (it is an observable). A control on H1 |

---

## 10. What it cannot express, and what is open

### 10.1 Cannot express

- **Relations are rotations.** A link can reorient but not anisotropically scale or compress a configuration. Magnitude changes only through scalar conductances and masses. A relation like "his strong anger becomes my mild unease, but his mild sadness my strong concern" (direction-specific gain) is not representable in one link. GL(d) or sheaf maps would allow it, at the cost of compactness.
- **Within a tick, influence is reciprocal** (symmetric K). There is no instantaneous one-way influence, so the agent's state always colours its reading of him within the coupled field (projection). Intake avoids this only through the separate evidence solve.
- **Interactions beyond pairs** exist only through loops. There is no explicit three-way term.
- **The fast relational memory has fixed capacity** (links × 120). Months of particular episodes must live in the episodic store, not in the field.
- **Words are embeddings.** Compositional meaning, irony and reasoning are Claude's, not the field's.
- **No model of his needs.** The P sheet carries no deficit fields: "he is lonely" can be read only as a field configuration.
- **The need set is fixed at four.** New needs cannot emerge, only structure within each.
- **Smooth, contractive dynamics.** Abrupt switches come from inputs, reflexes or defect transitions, not from internal instability.
- **The own face's readable range** is a mouth smile today (carried limit).
- **Replays and third parties can feed the bond** (carried limit).

### 10.2 Open

- the SO(16) defect classification (H5) and whether defects occur in the trained field at all;
- whether the content-made connection stays curved after training (collapse to flat is the main risk) and how strong the Wilson prior should be;
- Stage 2's meta-gradient truncation, its stability and its cost;
- whether the need gains σ, γ and μ are identifiable from Seamless with simulated deficits, or sit at their innate floors until living;
- the bridge from Imitator to the 52 controls, and how much partner face structure it loses;
- the Kokoro prosody map's range, and the latency of post-synthesis pitch modification;
- all M1 timings (§8.3) and the fused training kernel's real throughput (§7.4);
- the uniqueness of what the lived connection converges to.
