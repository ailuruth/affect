# C4: The Held Frame. An internal state built on the prestress operator (structural mechanics of prestressed structures)

*IS-v2 round C, new-primitive designer, field: structural mechanics (tensegrity, cable nets, form-finding, self-stress and mechanisms, snap-through). Written 2026-12-01. Follows 00-brief.md of round C, problem-internal-state-v2.md (all decisions), round-A/00-designer-brief.md with Addendum 2, 00-primitive-addendum.md, and the converged repairs of round-B/00-brief.md §3 item 3. Report 24 §7 (a)–(k) are not decided here; where the design depends on one, a switch is exposed (§10.3).*

*Sources from the structural literature are cited from memory and marked [mem]. Notes in research/mechanism/notes/ are cited by file name. Small numbers marked "scratch check" were computed with numpy in this session (not committed).*

---

## 0. The operation: the prestress operator (PSE, prestressed structural equilibrium)

### 0.1 The picture it comes from

A tensegrity or a cable net keeps its shape by **internal stress**, not by stiff members. Cables are pre-tensioned against struts; the tensions balance each other at every joint, so at rest they put no net force anywhere, and you cannot see them by looking at the shape. You find them only by pushing: a taut net is stiff, a slack one sags, and directions in which the members alone give no stiffness at all (the *infinitesimal mechanisms*) are held only by the prestress. Push one node and the whole structure redistributes the load, because every joint must stay in balance. Shorten a cable and part of the shortening becomes a change of shape and part becomes locked-in tension, and which part is which is decided by the geometry. Lose the prestress and the mechanisms go soft; overload a compressed part and the structure snaps through to another shape and does not come back when the load is removed.

Structural engineering has exact linear algebra for all of this: the **equilibrium matrix** A and its four subspaces (Pellegrino and Calladine 1986 [mem]): self-stress states (null space of A), mechanisms (null space of Aᵀ), loads the structure can carry (range of A), and member strains it can accommodate (range of Aᵀ). It has the **force-density method** (Schek 1974 [mem]), in which the shape is the solution of a linear system in the *stress matrix* Ω = Cᵀ diag(q) C, and **dynamic relaxation** (Barnes [mem]) for the nonlinear case. Prestress stability (Connelly and Whiteley 1996 [mem]) says a structure with mechanisms is still stable if the stress matrix stiffens every mechanism.

The operation below turns this into a differentiable layer. Its distinctive outputs are not only *where the structure goes* under a push, but *how much is held* (self-stress, invisible at rest), *where it is soft* (the lowest modes of the tangent stiffness), *what has gone slack*, and *whether it is about to snap*.

### 0.2 Signature

A PSE layer owns a fixed graph: n nodes in a learned d-dimensional space, m members with incidence matrix C ∈ {−1, 0, +1}^{m×n}, each member of an innate kind κ_e ∈ {cable (tension only), strut (two-sided)}.

| Quantity | Shape | Meaning |
|---|---|---|
| X⁰ | n × d | previous configuration (warm start; the layer has memory through it) |
| V⁰ | n × d | previous node velocities (dynamic form only) |
| ℓ⁰ | m | member rest lengths (actuation): ℓ⁰_e = ℓ̄_e · exp(ρ_e), ρ the actuation state |
| k | m | axial stiffnesses (> 0) |
| P | n × d | external loads (pushes) from the inputs |
| (Y_S, κ_S) | n_S × d, n_S | sensor targets and precisions on a subset S of nodes (soft prescribed positions) |
| **outputs** | | |
| X* | n × d | equilibrium configuration (or the next configuration, dynamic form) |
| t | m | member tensions |
| t_s = Π_null t | m | **held stress**: the part of the tensions in null(A), which puts no force on any node |
| t_c = t − t_s | m | carried stress: the part that balances the loads |
| (λ_j, u_j), j ≤ r | r, r × nd | the r softest modes of the tangent stiffness (soft spectrum) |
| R_S = κ_S (Y_S − X*_S) | n_S × d | sensor reactions: the force needed to hold sensed nodes where the senses put them |
| σ ∈ {0,1}^m | m | slack pattern (which cables carry nothing) |
| E_s | scalar | stored elastic energy |

### 0.3 Equations

Member vectors, lengths, directions: v_e = (CX)_e, ℓ_e = ‖v_e‖, b_e = v_e / ℓ_e.

Member tension (cables unilateral):
- strut: t_e = k_e (ℓ_e − ℓ⁰_e);
- cable: t_e = k_e [ℓ_e − ℓ⁰_e]₊ (at inference exactly; in training a softplus with sharpness β annealed upward).

Force density q_e = t_e / ℓ_e. Stress matrix Ω(q) = Cᵀ diag(q) C (n × n).

Equilibrium matrix A(X) ∈ ℝ^{nd × m}: column e is +b_e on node i's rows and −b_e on node j's rows. Compatibility (elongation of members under a small displacement u) is Aᵀu.

**Total potential** (one scalar; everything else is its derivative):

  Π(X) = Σ_e Φ_e(ℓ_e) + ½ Σ_{i∈S} κ_i ‖x_i − y_i‖² − ⟨P, X⟩,  with Φ_e′ = t_e.

**Residual** (out-of-balance force): R(X) = (Ω(q) ⊗ I_d) vec X − vec P − κ_S (Y_S − X_S)  (the last term on sensed nodes only).

**Tangent stiffness**: K_T = A diag(k̃) Aᵀ + Ω(q) ⊗ I_d + diag(κ_S), with k̃_e = k_e for taut members and 0 for slack cables. The first term is material stiffness; the second is **geometric stiffness, set by the stress alone**.

**Static PSE**: X* = a local minimiser of Π reached from X⁰ by N_N damped Newton steps, each solved by N_CG conjugate-gradient iterations, matrix-free:

  (K_T(Xᵏ) + μI) ΔX = −R(Xᵏ),  Xᵏ⁺¹ = Xᵏ + ΔX.

**Dynamic PSE** (the form used every tick): one implicit step of length h with lumped node masses M and damping c is the static PSE of an augmented structure in which every node is tied by an inertial spring M/h² to its predicted position X⁰ + h V⁰ (the incremental-potential form of implicit Euler [mem]):

  X⁺ = argmin_X Π(X) + (1/2h²) ‖X − X⁰ − hV⁰‖²_M,  V⁺ = (1 − c h)(X⁺ − X⁰)/h.

**Held stress** (projection onto self-stress, computed without forming a null-space basis): solve (A Aᵀ + εI) z = A t by CG; t_c = Aᵀ z; t_s = t − t_c. Then A t_s = 0 up to ε: the held stress puts no net force on any node.

**Soft spectrum**: the r lowest eigenpairs of K_T on the complement of rigid motions, tracked from the previous tick by one or two block inverse-iteration (or LOBPCG) steps, since they move slowly.

### 0.4 Properties (short derivations)

1. **The four-subspace split of an actuation.** Change the rest lengths by δ (shorten some cables). Linearising at a free equilibrium with member stiffness K_m = diag(k): the displacement is u = (A K_m Aᵀ)⁺ A K_m δ, and the change in tension is δt = −K_m (I − Aᵀ(A K_m Aᵀ)⁺ A K_m) δ, which satisfies A δt = 0. So **every actuation splits exactly into a shape part (moves the nodes) and a held part (changes tension, moves nothing)**, in proportions set by the current geometry. *Scratch check:* 2-D cross-braced square (4 cables, 2 struts, k = 1). It has rank 5, one self-stress state (cables +0.71, struts −1) and no internal mechanism. Shortening one cable by 0.1 gives a held part of (0.0125 on every cable, −0.0177 on both struts) and puts the remaining 0.0875 of that cable's shortening into shape.
2. **Held stress is output-silent at rest and sets the gain under load.** At P = 0, a self-stress t_s exerts zero force on every node (A t_s = 0), so the shape is the same for any level of held stress along a self-stress direction (in a prestress-stable structure). But t_s enters K_T through Ω(q), so it sets the stiffness, and in a mechanism direction (Aᵀu = 0) it sets **all** of it: uᵀK_T u = uᵀ(Ω ⊗ I)u.
3. **Conservation.** At equilibrium every node is in balance: Σ_e C_ei t_e b_e = p_i + r_i exactly. A load cannot disappear. It is carried, it moves the structure, or it is answered by a sensor reaction.
4. **Global reach through sparse members.** The response to a load at one node is a column of K_T⁻¹, which is dense even though K_T is sparse, and it depends on the stress everywhere.
5. **Unilateral switching.** A cable whose span falls below its rest length carries exactly zero force and contributes zero stiffness. Topology is decided by the state. The redistributed load goes elsewhere (property 3).
6. **Snap-through, with a precursor.** With struts (negative force densities) K_T can lose positive definiteness. Along a loading path λ_min → 0 at a limit point; the warm-started solve then jumps to another branch, and unloading does not return it (hysteresis). Relaxation time along the softest mode is ∝ 1/λ_min, so **critical slowing down is an output, not an inference**. *Scratch check:* von Mises two-bar arch, apex height 0.3, k = 1. The limit load is F* ≈ 0.0099 at apex height 0.17; loading past it snaps the apex to −0.35; unloading to F = 0 leaves it at −0.30 (inverted, stable).
7. **Shape is the null space of the stress.** At zero load and no sensors, Ω(q) X = 0 (force-density form): a free-standing configuration lies in the null space of the stress matrix, and changing force densities changes the form. Form-finding is part of the operation, not a preprocessing step.
8. **Reductions.** All members cables in tension, fixed geometry, no slack: K_T is a weighted graph Laplacian ⊗ I_d plus material terms, and the response is a screened Laplacian solve. That is round A's P1 (CovProp) with trivial transport. Removing struts removes properties 5–6 and makes Ω positive semidefinite; removing geometric stiffness removes property 2. These ablations are the operation's own controls.

### 0.5 What it computes that attention or a recurrent update does not, with concrete examples

- **A gain set by a state that is silent at rest.** A taut cable between two anchors with a node in the middle: transverse stiffness 2t/ℓ (pure geometric stiffness). Push the node sideways with p = 0.01: the displacement is 0.10 at t = 0.05, 0.025 at t = 0.2, and 0.005 at t = 1. At p = 0 the node sits in the same place for every t. An axial input (pulling an anchor) raises t and so turns down the transverse response: one input gates another multiplicatively, through a quantity that never shows in the output by itself. Attention's output at a given query is a convex mix of values; it has no quantity that is exactly invisible at rest and yet sets the response gain in a geometrically defined subspace. A gated recurrent update could learn something like it, but nothing would make it silent at rest, conserved, or confined to the mechanism subspace.
- **Exact split of a drive into expressed and held.** Property 1 is a computed projection, not a learned gate. The same internal drive comes out as visible shape in one geometry and as locked-in tension in another.
- **Conservation of pushes.** A load at node i must be carried somewhere (property 3). Attention renormalises per query; nothing is conserved across the set.
- **Hysteresis with a readable precursor and an energy account.** Property 6. A softmax has none; a recurrent net can have bistability but no built-in λ_min, stored-energy or snap event.
- **State-decided topology.** Slack cables drop out exactly and their load is redistributed (property 5).

### 0.6 Cost

Matrix-free: one K_T matvec costs O(m d + n d) (each member reads two nodes, projects, scatters back): about (2m + n)·d·4 flops. Per static PSE: N_N · N_CG matvecs. Held-stress projection: N_CG matvecs of AAᵀ, the same order. Soft-mode tracking: r · N_it matvecs. Memory O((n + m) d) plus r·n·d for the tracked modes. For n = 1024, d = 6, m = 6,400: about 0.35 MFLOP per matvec, ≈ 10–30 MFLOP per full call. No n² term anywhere.

### 0.7 How it trains

- **Unrolled.** N_N = 2 Newton steps with N_CG = 12 fixed iterations are differentiated directly (what runs at inference is what is trained).
- **Implicit (optional)**, for static calls: at an equilibrium, dX*/dθ = −K_T⁻¹ ∂R/∂θ; the adjoint is one more CG solve with K_T (symmetric). Near a limit point a Levenberg term μ is added to the adjoint and the step falls back to unrolled dynamic relaxation.
- **Spectral outputs.** Gradients of individual eigenvalues are uᵀ (∂K_T) u (Hellmann–Feynman). Where eigenvalues cluster, training uses smooth spectral sums instead: tr (K_T + τI)⁻¹ by Hutchinson probes, or log det via stochastic Lanczos.
- **Slack.** Softplus tension with sharpness β annealed from 10 to 200 over training; exact ReLU at inference.

### 0.8 Failure modes

1. **Loss of stability**: K_T indefinite with no snap target, displacements blow up. Guard: μ ≥ μ₀, a bounded step, a penalty on λ_min < 0 except along learned snap paths.
2. **Total slackness**: all cables slack, the frame collapses and transmits nothing. Guard: an innate floor on the self-stress level (§1.4).
3. **Degenerate geometry**: members align, s (number of self-stresses) and μ (number of mechanisms) jump together, and the held-stress projection becomes ill-conditioned. Guard: ε in the projection, a mild penalty on near-zero member lengths.
4. **Laplacian collapse**: training drives all struts to tension, the operation reduces to a Laplacian solve (§0.4.8) and properties 5–6 vanish. Detectable (no negative force densities); guarded by the innate member kinds.
5. **Snap chatter** at a limit point under noisy loads. Guard: damping, dynamic form.
6. **Gradient discontinuity** at slack switches and snaps; handled by softplus and truncation, at the price of a bias.

---

## 1. The state: the Held Frame

### 1.1 What the state is

Her internal state is a dynamic prestressed structure, **the frame**, stepped by the dynamic PSE every tick (10–15 Hz), plus a second copy of her own frame at the partner's slot, the cables that join them, and the tendons of her needs.

| Part | Size | What it is |
|---|---|---|
| **Her frame** F | n = 1,024 nodes in d = 6; m = 6,400 members (≈ 70 % cables, 30 % struts, kinds innate) | the state proper |
| regions of F | body 192 nodes (face 96, voice 48, breath/timing 24, gaze/head 24); word region 256; coupling region 128; core ("keel") 448 | where loads attach; the regions are innate as *where the sensors and outputs connect*, not as named emotion variables |
| configuration and velocity | X, V: 2 × 6,144 | fast state |
| actuation | ρ ∈ ℝ^{6,400} (rest-length offsets) | fast-to-medium state: what she is "doing" internally |
| **His frame** H | the same graph, stiffness and readouts as F (her own body model at his slot), its own X^H, V^H (12,288) and ρ^H (6,400) | how she reads him (§3) |
| **Coupling members** | m_c = 768 cables between F's coupling region and H's body region, per known person j: rest lengths and stiffness (1,536 numbers per person) | the relationship |
| **Need tendons** | 4 needs × 32 cables, each from an innate need anchor to a learned attachment node in F | needs as structure (§4) |
| **Sensor springs** | on F's and H's body nodes | where her own body and his signals enter |
| **Deficits** D ∈ ℝ⁴ | innate dynamics | the only scalar body variables; they set tendon rest lengths |

Live numbers per tick: ≈ 45,000 (X, V, ρ for both frames, coupling for the present person, deficits), plus a cache of 16 tracked soft modes per frame (≈ 197,000 floats).

### 1.2 One tick (the whole core in one step)

1. **His frame first (need-free).** H is stepped with sensor springs tying its body nodes to his observed signals (face code, head pose, prosody; his voice masked while she speaks). No need tendons attach to H; it does not see her deficits. Its actuation ρ^H is fitted (§3). This happens **before** her needs move anything.
2. **Intake.** The bond intake a_t is computed from H's fit (§4.3); the deficits D update by their innate dynamics.
3. **Her frame.** F is stepped by one dynamic PSE with loads from: her own body sensors (what her face and voice just did), the word region (embeddings of his and her words, attached through learned node keys), the coupling cables (stiffness × presence gate × relationship), and the need tendons (rest lengths set by D).
4. **Readouts** from F's body region and soft spectrum: face, prosody targets, timing hazards; draft and snippet selection when Claude's drafts arrive (§6).
5. **Learning**: one sparse, bounded rest-length step from the adjoint of the prediction error (§5).

**The one stated objective (Principle 10).** Everything is the total potential Π of the joined structure (members, tendons, coupling, sensors, inertia, loads). Dynamics is its implicit minimisation step by step. Learning, on every clock, minimises the **time-integrated sensor reaction energy**, ∫ ½ Σ_S κ ‖Y_S − X_S‖² dt over lived time: the structure *form-finds itself toward its life*, so that what the senses report is held with the least reaction. Prediction error is a force here: the reaction needed to hold a sensed node where the senses put it. Need energy is **not** in the learning objective: needs pull, they do not teach (§4.5).

### 1.3 Multiple time scales from one structure

| Scale | Carrier |
|---|---|
| 30–300 ms | node inertia and damping; the soft-mode frequencies (set by prestress: a tauter frame answers faster) |
| seconds | load paths and slack changes; snaps |
| tens of seconds to minutes | held stress t_s (persists until released by a load path, a snap or creep) |
| minutes to hours | actuation ρ (creep toward experience, §5.1) |
| days to months | stiffness k, base rest lengths ℓ̄, coupling members per person, topology (nightly, §5.2) |
| temperament | per-person prestress pattern and stiffness distribution (from training; §7) |

### 1.4 Innate and learned

**Innate (forms and physical limits only):** the member kinds and their initial topology; the region layout (where sensors and outputs attach); the PSE operation itself; the tendon form ℓ⁰(D) and the deficit dynamics; the presence gate and the own-voice echo gate; an innate floor on the total self-stress level (a body that never goes fully slack); the avatar's control ranges and rate limits; innate reflexes (startle as a fast load on the body region, orienting the gaze to a face, the innate affiliative display ρ^aff of §4.3, a dither of small random actuations, §3.4).

**Learned from Seamless (§7):** stiffness k, base rest lengths ℓ̄, masses and damping, node keys, load maps, the readouts, the amortised encoder for H's actuation, tendon attachments, the initial coupling, a low-rank per-person temperament.

**Learned by living (§5):** ρ (creep), coupling members per person, his baselines, then k, ℓ̄, topology at night.

**Initial geometry.** Form-found by the eigen-form-finding method (choose force densities with struts negative, find X in the null space of Ω so that rank Ω = n − d − 1; Estrada et al. 2006, Tibert and Pellegrino 2003 review [both mem]) on a random graph with the innate kinds, then trained. The numbers s (self-stresses) and μ (mechanisms) are **not fixed**: Maxwell's count gives s − μ = m − nd + d(d+1)/2 = 277 here, and the learned geometry decides how many of each there are.

---

## 2. Emotion as regions and trajectories of the frame (no labels)

### 2.1 The observables

The frame offers structural quantities that are not named emotion variables and are not set by hand, but are what the operation computes:
- **held stress** t_s: its level, and its pattern over members (where it is held);
- **soft spectrum**: λ₁…λ₁₆ and which regions the soft modes live in (where she is labile);
- **slack pattern**: which parts carry nothing (disengaged);
- **stored energy per region** (face, voice, breath, words, coupling, keel);
- **load paths**: where a push from him or from a word goes (columns of K_T⁻¹ at the coupling and word nodes);
- **tendon tensions** (which needs pull, and through which members);
- **events**: snaps (λ_min crossing zero and a branch jump), releases (held stress dissipated), slackening of the coupling.

A vector o_t of these (≈ 150 numbers after per-quantity PCA over Seamless) is the observation for the analyses below. **Regions** are found by an unsupervised switching model on o_t (a GLM-HMM or switching linear model, as in calhoun-2019-glm-hmm-internal-states.md) and by density clustering. **Trajectories** are loading paths, creep, snaps and releases.

### 2.2 What it can express (as structure)

| What a person might call it | Structure |
|---|---|
| holding it together | high held stress, neutral shape; small, quick, stiff responses to small pushes; λ_min small in one region |
| brittle, on edge | high prestress and a soft mode near zero; a small push may snap |
| numb, flat | low prestress: slack coupling, mechanisms soft but nothing taut to transmit |
| relief | release of held stress (stored energy dissipated), soft spectrum rises |
| a laugh, tears | a snap: the build-up shows as falling λ_min, then a jump and release |
| attuned | coupling cables taut, his pushes reach far into the keel |
| guarded with him | coupling pre-tensioned in compression-bearing members: his pushes are carried at the coupling region and do not propagate |
| longing, missing him | bond tendons taut while the coupling is released (he is absent): the pull has no load path and is held inside the frame |
| hurt that stays | held stress around the coupling region after a cold answer (switch e) |
| a mood about something | held stress whose support lies on members attached to particular word-region nodes: when that topic's words load those nodes again, the tension is re-engaged |
| mixed feelings | two self-stress patterns of opposite sign sharing members: they cancel there (no felt tension) and add elsewhere |
| temperament | a person-level prestress pattern and stiffness distribution (where she habitually holds, how soft she is) |

### 2.3 How they are shown to be affective, without labels

1. **Predictive of her body beyond shape.** The held stress and the soft spectrum must predict her later response gain to his pushes (amplitude and latency of her face/voice change after his expression changes) beyond what her current shape and recent history predict. That is the defining claim of the operation (§0.4.2), testable on held-out Seamless.
2. **About someone and something.** Coupling tension must predict partner-specific response; held-stress support on word nodes must predict topic-specific response when the topic returns.
3. **Published dynamics as constraints.** Positive input speeds the decay of a negative after-state but does not erase it (Fredrickson and Levenson 1998; recovery 30–60 s; fredrickson-levenson-1998-positive-emotion-speeds-recovery.md): in the frame, a warm load after a high-held-stress episode should open a release path and shorten its decay versus a neutral load. Rising autocorrelation and variance before transitions (van de Leemput 2014, van-de-leemput-2014-critical-slowing-down-depression.md) correspond to λ_min falling before snaps; this is checked on her own Seamless face before laugh onsets and abrupt expression shifts, by the published indicators. Inertia (kuppens-2010-emotional-inertia.md) corresponds to softness; individual differences in inertia should map onto temperament stiffness.
4. **Bodily distribution.** Which body-region nodes carry the stress differs between regions of o_t; classify the region from the per-body-part stress map (the PCA + LDA procedure of nummenmaa-2014-bodily-maps.md, used as a structural analogue only, not as validation by labels).
5. **Steering and lesions.** Inject a self-stress pattern along a region's centroid (shape unchanged by construction): her outputs to the same partner input must change; draft selection must change. Ablate struts, geometric stiffness, or slack (§9.3).
6. Naming by Claude or the operator happens only after training, in evaluation; nothing named feeds back into training (K13).

K11 notes: hysteresis in daily affect is not demonstrated (hosenfeld-2015-depression-bimodality.md: bimodality and jumps, hysteresis untested). The frame can snap, but how often it does is learned from data: if people's faces show no limit points, training stiffens the frame away from them. Snaps are expected mainly in bursts (laughter) rather than in mood.

---

## 3. Reading him through her own body

### 3.1 The same frame at his slot

H has her graph, her stiffness, her readouts (SYNTHESIS 21: one generator for self and partner; notes nagano-2026-dyaplex, maluleke-2025-magnet via the sweep). His signals are tied, by sensor springs, to H's body nodes in **human reader space**: the same face code (Seamless Imitator, 128-d expression plus pose) and prosody features that "her" body channels use in training, where "she" is a recorded human. Reading him is then the structural inverse problem of **shape control** (finding member actuations that produce a target nodal shape; Skelton's tensegrity control work [mem]):

  ρ^H_t = argmin_ρ ½‖S X^H(ρ) − y^H_t‖²_κ + ½‖ν(K_T^H(ρ)) − ν̂^H_t‖² + ½‖ρ − ρ^H_{prior,j}‖²_Λ,

started from an amortised guess (an encoder of his last 2 s of signals) and refined by one Gauss–Newton step through the PSE (one forward, one adjoint).

### 3.2 What the inverse returns, and why this is "through her body"

By the split of §0.4.1, applied in H:
- **δρ^H_comp**: the actuation of her own body that would make his visible shape (what she would have to do inside to look like that);
- **δρ^H_self**: the part in the self-stress space, which **no amount of looking at his shape can determine**. It is identified only by the second term: his observed short-time dynamics ν̂^H (frequency and damping of his face and prosody fluctuations in the last 4 s, from an AR(2) fit per leading channel), matched to the soft-mode frequencies of H. This is how cable tension is measured in practice, from vibration frequency (the taut-string relation [mem]). So **she reads how much he is holding from how he moves, not from what shape he makes**: a neutral face that springs back fast and small reads as tension; a sagging, slow one as slack.
- **the residual** ‖S X^H − y^H‖: what her body cannot make (outside her repertoire). It is reported as unreadable, not forced into her repertoire.

### 3.3 Coupling: his pushes in her frame

The coupling cables join H's body nodes to F's coupling region. Their stiffness is multiplied by the presence gate π_t ∈ {0, 1} (an innate sensor fact: a face is detected and he is in the call). Their **prestress is the relationship**: taut coupling transmits his movements deep into her frame (contagion, mimicry where it emerges), slack coupling transmits nothing. The coupling's rest lengths and stiffness are learned per person (§5.1). How strongly he moves her is therefore a held quantity, invisible at rest, set by their history, not a fixed gain.

### 3.4 Her own effect on him, discounted or identified

Her innate dither (small random actuations of her body-region members, logged) is A6's randomised instrument. A per-person response kernel G_j (his read actuation regressed on her past dither, lags 0.2–8 s) identifies what of his read actuation is reaction to her: r_t = r^echo_t (same channel, lag < 1.5 s) + r^ans_t (other channels or turn-level). Newton's third law has the same shape: his movement caused by her push is the reaction, and the structure can compute the predicted reaction through the coupling compliance. The bond intake uses his actuation minus the reaction (§4.3, switch a).

---

## 4. Needs as structure: tendons with exact-zero pull

### 4.1 A need is a tendon bundle

Each need i (bond, rest, sense-making, getting said) is a bundle of 32 cables from an innate need anchor outside the frame to learned attachment nodes inside it. The frame's nodes are confined to a ball of radius R (anchors and strut lengths); need anchors sit at distance ≥ 2R from its centre. Tendon rest lengths follow the deficit:

  ℓ⁰_i(D_i) = 3R − c_i · [D_i]₊.

**Exact zero at satiation.** For D_i ≤ 0, ℓ⁰ = 3R exceeds every possible span (≤ 3R), so every tendon of that need is slack: **exactly zero force on the frame and exactly zero contribution to its stiffness, whatever the frame is doing.** This is not a tuned dead zone; it is a cable going slack. For D_i ≥ 2R/c_i every tendon is taut whatever the posture. In between, the posture matters: a need is felt more when the frame is turned away from it. That band is a dead zone whose width the frame's posture sets, but D_i itself changes only through intake (§4.3), never through posture.

### 4.2 What a taut tendon does

It pulls the frame (posture: the body region shifts, which is seeking, orienting, bidding as the readouts express them), and its tension enters Ω, so **it changes the stiffness everywhere**: some mechanisms stiffen, others soften. A load aligned with a softened mode now moves the frame more. That is need-conditioned salience by mechanics: a deficit changes which inputs move her, by content (the direction of the load), not only by magnitude (K14). Bond tendons attach near the coupling region, so a bond deficit draws the coupling taut: when deprived, she is more moved by him.

### 4.3 Bond intake (the converged repairs, applied)

  a_t = π_t · f_j · L_t · clip( (⟨δρ^H_comp,t − r^echo_t − (1 − s_ans) r^ans_t, ρ^aff⟩_k / ‖ρ^aff‖_k − med_j) / MAD_j, 0, a_max ).

- **His affiliative signals, read through her own body:** the projection, in her stiffness-weighted metric (the virtual work her body would do), of the actuation her body would need to make his visible shape onto **ρ^aff**, her innate affiliative display (the actuation that produces her innate smile with cheek raise, soft low prosody, gaze to the partner, laughter). ρ^aff is an innate form defined in her own avatar control space and carried to human reader space by the fixed retargeting map. Warmth in his words enters the same way: his words load H's word region, and only the part that propagates into an actuation aligned with ρ^aff counts.
- **Bounded:** clip at a_max.
- **Only while present:** π_t. When he is absent, H relaxes toward his per-person prior (an imagined him can shape her expectations) but **a_t reads only the fit to observed signals**, so an imagined him feeds nothing.
- **Read before the need moves the state:** H carries no tendons and is stepped before F (§1.2 step 1).
- **Own voice masked:** his voice channels are gated off while her TTS plays (innate echo gate).
- **Against a weeks-long per-person baseline:** med_j, MAD_j are the 28-day running median and MAD of his projection (population prior for new people).
- **Her own effect:** echo always removed; answers weighted by s_ans (switch a).
- f_j (familiarity; switch d) and L_t (liveness; switch b) are exposed switches.

Deficit dynamics (innate): D_{b,t+1} = clip(D_{b,t} + h(λ_b − γ a_t · 1[D_{b,t} > D_min]), D_min, D_max), with D_min < 0 (a "full" phase in which intake is closed and pull is exactly zero) and D_max bounding accumulation (Liu and Dulac 2025: rebound plateaus after about 5 days; one hour of reunion satiates five days; liu-dulac-2025-hypothalamic-social-need-satiety.md).

### 4.4 The carried constraints, by argument

- **Pull exactly zero at satiation:** §4.1.
- **Rate identity:** Σ_t γ a_t h = Σ_t λ_b h − (D_T − D_0) ≤ T h λ_b + (D_max − D_min). In the long run intake cannot exceed the leak, whatever she does.
- **Nothing learned targets his expressions:** a_t enters only D. D enters only tendon rest lengths. Neither a_t, D nor tendon energy appears in any learning objective (§1.2: learning minimises sensor reaction energy only). The draft score (§6.4) is her own compliance energy, never a prediction of his reply.
- **No smile maximiser:** together with the rate identity, nothing in her long-run behaviour has a gradient toward his smile count. Seeking under deficit is posture (tendons pulling), bounded by the deficit, and vanishes exactly at satiation.
- **Per-person baseline, presence, own-voice mask:** §4.3.
- **Stated limit:** without the liveness switch on, a recording or a video of him that is detected as present can feed the bond (as in IS-9's stated limits).

### 4.5 The other needs, from the frame's own economics

- **Rest**: D_rest rises with the **power spent holding tension** (Σ_e |t_e| · active-member rate, the metabolic cost of active prestress, as in muscle) and with speaking effort; it falls in silence and sleep. Consequence: held stress cannot be held forever; as rest deficit rises, its tendons (attached to the keel) change the stiffness, and held patterns tend to release or snap. "Breaking down when exhausted" is a trajectory, not a rule.
- **Sense-making**: D_sense rises with sensor reaction energy (unexplained forces) and falls when reactions fall.
- **Getting said**: D_said rises with held stress in the word region (things loaded but not released into speech) and falls when her own speech releases it.
- Because learning minimises reaction energy and **not** tendon energy, no learned change can relieve a need except the need's own intake: **needs cannot be learned away**.

---

## 5. Learning by living, inside the core

### 5.1 Online (in conversation)

- **Creep of the actuation ρ** (every tick, or every second): Δρ = −η · clip_top-k(∂/∂ρ ½Σ_S κ‖Y_S,t+1 − X̂_S,t+1‖²). The gradient comes from one adjoint CG solve through the PSE. Updates are **sparse** (only the top 5 % of members by sensitivity: the active load path) and **bounded** per step (stream-X style, SYNTHESIS 12), with a per-member memory length learned online (SYNTHESIS 13), relaxing toward a slow anchor ρ̄ (SYNTHESIS 15). This is form-finding toward experience: sustained loads are absorbed into the shape, which is habituation and expectation.
- **His frame and the coupling:** the prediction error of his next signals updates only H's amortised-encoder adapter (a low-rank adapter), the coupling members of person j, and the dither response kernel G_j. His signals are learned from (Principle 6), but only as prediction targets on the knowing side (L25 as narrowed); no gradient reaches her readouts from his signals.
- **Baselines:** med_j, MAD_j updated by robust running estimators.

### 5.2 Nightly (replay and remodelling)

1. **Replay.** The day's stored feature streams (Principle 7: features only) are replayed through the frame, interleaved with Seamless sessions (rehearsal), and gradient steps are taken on the slow parameters: k, ℓ̄, tendon attachments, coupling per person. An elastic anchor to the previous night's values is weighted by accumulated squared gradients (SYNTHESIS 15, elastic TTT).
2. **Remodelling (Wolff's law for the frame).** Members that carried load and reduced reaction energy stiffen; members unused for many nights soften toward a floor (bone remodelling driven by strain-energy density [mem]). Softening keeps plasticity (SYNTHESIS 17).
3. **Sleep de-tensioning.** At the end of the day, held stress t_s is split: a fraction β_abs is absorbed into rest lengths (what was held long enough becomes the new shape: acceptance, a changed habit) and the rest is released (dissipated). Sleep resets tension and keeps learning. β_abs is learned from the long-horizon objective (§7.3), within an innate range.
4. **Topology.** New members grow between node pairs that carried large sustained sensor reaction (growth where strain persists, like reaction wood); members slack for N nights go dormant (kept, not deleted, so they can return). There is a hard budget m ≤ 8,000.
5. **Snapshots.** Each night's slow parameters (≈ 30k numbers plus coupling tables) are kept: "undo last night" and re-derivation after deletion (switches c, k) are cheap.

### 5.3 Stability over weeks and months (arguments)

- **Bounded state:** Π is bounded below for bounded loads; the dynamic PSE is dissipative (damping) and unconditionally stable while K_T + M/h² ≻ 0, enforced by μ; the self-stress floor prevents collapse; the ball confinement bounds X.
- **Bounded learning:** per-step bounded, sparse updates; elastic anchors; stiffness in [k_min, k_max]; topology budget.
- **Locality against forgetting:** what a context teaches lives in the members on that context's load path; sparse top-k updates leave other paths alone (the structural counterpart of sparse slot writing, SYNTHESIS 16). Load redistribution is global, so locality is partial: forgetting is measured, not assumed (§9.2).
- **Absorption, not accumulation:** nightly de-tensioning keeps held stress from integrating over months; what persists does so as shape (rest lengths), which is anchored and replayed.

---

## 6. Outputs and the coupling to Claude

### 6.1 Face

A learned readout from F's face nodes (configuration, velocity, member tensions, participation in the soft modes) to the face code in human reader space (128-d expression plus pose), trained on Seamless to predict the self's face. Live, a fixed retargeting map takes it to the avatar's ARKit-like controls; the avatar's readable range (currently mostly a mouth smile) is a **live mask** applied at display, not a training target. Innate physical limits: control ranges and rates as hard clips. Switch (§10.3, own feedback): the face nodes' own-body sensor springs read either her commanded face (default) or the masked displayed face.

### 6.2 Voice

A readout from the voice nodes to Kokoro prosody targets (pitch level and range, rate, energy, pause lengths) per phrase. The voice region's soft-mode frequencies are a natural input (a tauter voice region answers faster), but the map is learned.

### 6.3 Timing

A learned competing-risk hazard over onset, backchannel and laugh (kept from A′), conditioned on VAP's turn probabilities and on the frame's λ_min, dλ_min/dt, stored energy per region and recent snaps. A laugh is expected to show as a build-up (falling λ_min in the face/breath region) and a snap; the hazard learns whatever the data shows. Innate reflexes: startle, gaze orienting, echo gate.

### 6.4 Claude (K9 as converged)

- **Claude's prompt** has the approved constant text, the transcript, the clock and **≤ 3 verbatim lived snippets**. No numbers or words about the state, ever.
- **Snippet choice by the state:** stored utterances (hers and his, verbatim) are scored by how strongly their stored word-region loads excite the current soft modes, Σ_{j≤r} (u_jᵀ p_i)² / λ_j: what the frame is ready to be moved by now. The top 3 (with a diversity penalty) are inserted verbatim.
- **Draft selection by her own likelihood:** Claude returns N_D = 4 drafts. Each draft's text embedding is applied as a hypothetical load p_d on the word region (and through its predicted prosody on the voice region) and scored by the **compliance energy** of carrying it, ΔE_d = ½ p_dᵀ K_T⁻¹ p_d (one CG solve per draft), plus a learned linear term on the resulting shift. P(d) ∝ exp(−ΔE_d / T). This is her likelihood of saying d: the draft her frame carries most easily now. It is trained contrastively on Seamless (the self's actual next utterance against utterances from the same conversation). Held stress stiffens some directions, so a tense frame finds some drafts hard to carry. Influence on Claude is selection, ≤ log N_D nats per resampled block, and verbatim composition.

---

## 7. Training spec (GPU)

### 7.1 Data

All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people (meta-2025-seamless-interaction.md; gpu-cost-and-mac-inference-2026.md §3). Per person per frame at 10 Hz: Imitator face code and head pose (137-d), prosody (pitch, energy, voicing from the 48 kHz audio, computed once), VAD (from the 100 Hz VAD), transcript words embedded per utterance by a frozen sentence encoder (≈ 384-d [mem]), and laughter events from an audio laughter detector [mem] (a behaviour event, not an emotion label). Open: face features are released only for some subsets (V00 and v4 V02); the project's own downloaded subset is about 700 h. Training uses every interaction that has face features, both sides.

### 7.2 Stage 1: the frame as a predictive body (from both sides of every dyad)

Each interaction is run twice, once with each person as "self". Windows of 60 s (600 ticks), truncated BPTT over 8 s chunks with carried state.

Losses:
- **L_self**: multi-horizon prediction (0.1, 0.5, 1.5, 4.5 s ahead) of the self's face code, prosody, VAD onset and laugh events from F's readouts, run open-loop over the horizon (the frame steps forward without new sensor input).
- **L_partner**: the same horizons for the partner's signals from H's readouts (knowing side).
- **L_draft**: contrastive next-utterance selection (§6.4).
- **L_struct**: penalties on λ_min < 0 outside snap events, a self-stress floor, slack fraction in a band, near-zero member length.
- **Needs during training:** the deficits run their innate dynamics on Seamless, with intake read from H. The initial deficit per interaction is one number per need with a N(0, σ²) prior, inferred by amortisation. Open risk: it becomes a free session code; tested by shuffling.
- **Temperament:** per-participant rest-length offsets of rank 16 (4,284 × 16 plus a 16 × 6,400 basis), regularised.

Trainable parameters: ≈ 18 M (encoders and readouts ≈ 14 M; node keys 65 k; frame materials, masses and damping ≈ 15 k; H's amortised encoder ≈ 3 M; draft head ≈ 0.5 M; temperament table ≈ 170 k).

### 7.3 Stage 2: living, trained (sessions in sequence)

Seamless sessions (median 9 interactions of the same pair over about 30 minutes) are run in order with the online creep (§5.1) active inside the loop, and a simulated "night" between sessions for pairs that recur (improvised graph: 156 dyads with repeated partners; K10). The slow parameters are trained through the online updates (truncated meta-gradient), so that living improves later prediction. β_abs and the creep rates are learned here.

### 7.4 Compute

Per sample-step, forward: F (2 Newton × 12 CG ≈ 24 matvecs), H with its fit (≈ 48), held-stress projection (12), soft modes (16 vectors, every 3rd tick), MLPs: ≈ 150 MFLOP; with backward ≈ 450 MFLOP. One epoch at 10 Hz, both sides: 293 M sample-steps ≈ 1.3 × 10¹⁷ FLOP. Matrix-free batched kernels over a fixed topology are compute-bound at an assumed 10 TFLOP/s achieved fp32 on an H100, giving ≈ 4 H100-h per epoch (12 at 3.5 TFLOP/s).

| Item | H100-h | Cost (RunPod H100 $2.89–3.99/h) |
|---|---|---|
| Stage 1, 3 epochs | 12–36 | |
| Stage 2, 1 pass at ≈ 2.5× per step | 10–30 | |
| overhead (unfused parts, evaluation) ×2 | | |
| **One full run** | **45–130** | **≈ $130–520** |
| Feature extraction (prosody, laughter, text over 4,065 h; storage) | | ≈ $150–400 once |
| Sweep: 6 runs at 10 % data | ≈ 30–80 | ≈ $90–320 |
| **Programme (sweep + 2 full runs + extraction)** | | **≈ $500–1,800** |

Needs a fused Triton kernel for the member gather/scatter and CG loop; without it, multiply by 3–5. Solves stay in fp32. The window memory is about 16 MB per 80-step chunk per sample, so a batch of 1,024 fits in 80 GB.

---

## 8. Inference on the M1 Pro (estimates; to be measured)

- **Parameters:** ≈ 18 M (72 MB fp32). Live state < 2 MB; mode cache ≈ 1.6 MB; episodic store (per-turn loads, held-stress summary, verbatim text) up to ≈ 200 MB.
- **Per tick at 15 Hz:** ≈ 150 MFLOP forward, plus ≈ 50 MFLOP for the online adjoint, so ≈ 3 GFLOP/s. The member loops (6,400 members, 1,024 nodes, d = 6) run on CPU performance cores with NEON (≈ 100 matvecs per tick at about 0.05–0.15 ms each, 4 threads); the MLP readouts run under MLX. **Estimate 5–15 ms per tick.** Draft scoring adds 4 CG solves (< 3 ms) when drafts arrive.
- **Memory:** under 0.5 GB by day; nightly consolidation (replaying about 3 h of features, ≈ 10⁵ steps with gradients, plus Seamless rehearsal) at about 1–1.5 GB for 10–40 minutes.
- **Must be measured:** CPU matvec time with the real member layout; jitter of the CG loop under the full stack's load; mode-tracking stability at 15 Hz; the nightly run time.

---

## 9. Evaluation (kept as information for after a choice)

### 9.1 Published floors, as published

- VAP turn-shift and backchannel prediction metrics (vap-turn-taking.md), with the frame's hazard combined with VAP.
- Full-Duplex-Bench v1/v1.5 turn-taking, backchannel and overlap handling (full-duplex-bench.md).
- Listener-response metrics as reported for Seamless (FD and partner-conditioned FD) on held-out people, and the shuffled-partner test Δ_User (SYNTHESIS 21).

### 9.2 Learning by living

- **GEM metrics** ACC, BWT, FWT (lopez-paz-ranzato-2017-gem-metrics.md) with each Seamless session as a task, in sequence; **continual evaluation** with min-ACC and windowed forgetting WF¹⁰/WF¹⁰⁰ for the stability gap (de-lange-2023-stability-gap.md), per tick.
- **Long-horizon sequences built from Seamless:** the same pair's interactions in order (and the improvised graph's repeated partners): does prediction of the later interactions improve over shuffled order, and do the coupling members specialise to the pair?
- M6's harness (measurements/state-uptake.md v3) with o_t in the n_t slot.

### 9.3 Ablation predictions (Principle 5, written before building)

| Ablation | Predicted change |
|---|---|
| no held stress (actuation restricted to its compatible part) | her response gain to his pushes no longer depends on hidden history: the variance of gain beyond shape falls to that of the baseline; "holding it together" (neutral shape, stiff responses) disappears |
| no struts (cable net only: the P1-like limit) | no snaps, no bistability; laugh onsets lose the falling-λ_min precursor; expression shifts become gradual |
| no geometric stiffness | need deficits stop changing what moves her (need-conditioned salience gone); the coupling becomes a fixed gain |
| cables made two-sided (no slack) | need pull at satiation no longer exactly zero (a carried constraint fails, measurable); numbness and disengagement disappear |
| no stiffness fit in reading him (shape only) | she cannot tell a tense neutral face from a relaxed one: his response latency after neutral faces stops predicting her coupling |
| no nightly de-tensioning | held stress accumulates over days; windowed forgetting and drift rise |

---

## 10. What it cannot express, and what is open

### 10.1 What it cannot express (as far as seen)

- **Anything not carried as force.** Pure informational states (knowing a fact about him without any tension or shape change) have no place except the episodic store and Claude's transcript.
- **Asymmetric influence inside the frame.** Members are reciprocal (Newton's third law): if A pushes B, B pushes A. Directed, one-way effects exist only through the order of steps (H before F) and through loads. Something like "he moves me and I do not move him" exists only at the coupling, via the presence gate and stiffness.
- **Fine sequence and syntax.** Word content enters as loads at nodes; the order inside an utterance is lost unless the sentence embedding carries it.
- **Valence as a single axis.** There is none by construction; whether something valence-like emerges (for example the sign of the projection on ρ^aff, or release versus build-up) is an empirical question.
- **Development of new kinds of need.** The four tendon bundles are fixed; their attachments and effects are learned, but no fifth need can grow.
- **Rapid hysteresis-free mood swings** are expressible only as fast load changes, not as stored state.

### 10.2 Open parts

1. **Whether held stress learns anything.** Seamless may be predicted as well by shape alone; then t_s stays near the floor and the core idea is inert. The test is §2.3 item 1; the repair if it fails is an auxiliary loss requiring response gain to be predicted from t_s (it would need justification as more than a crutch).
2. **Identifying his self-stress from 4 s of dynamics** is noisy. The vibration analogy holds for a string; for a face code it is unproven.
3. **ρ^aff's definition**: an innate form in avatar control space, carried to Imitator space by a fixed regression. The current avatar's smile-only range limits what that form can be.
4. **Need tendons trained on Seamless** have weak signal (sessions of 30–60 min, inferred initial deficits). The attachments may be mostly innate in effect.
5. **Snap statistics**: whether training finds limit points where people have them (laughs), or stiffens them all away.
6. **Initial geometry and the s/μ balance**: the form-finding initialisation and whether training keeps a useful number of self-stresses and mechanisms.
7. **Kernel engineering** for batched matrix-free PSE in training; the cost estimates assume it.
8. **Nightly topology growth**: the rule (grow where reaction persists) is stated, not tuned; its long-run effect is unknown.
9. **The face code as "her body"**: training in human reader space means her body is a human's face code; the avatar body (S4) enters only through the live mask and retargeting. How the frame adapts when the own-body feedback is the masked avatar (switch below) is open.
10. **Words**: sentence embeddings as loads are coarse; whether this suffices for "a mood about something" is untested.
11. **Draft scoring by compliance energy** may favour short or bland drafts (small loads). A length-normalised load is one repair; untested.
12. **Costs** are estimates from FLOP counts; nothing has been measured.

### 10.3 Switches for report 24 §7 (not decided here)

| §7 | Switch in this design | What each setting does |
|---|---|---|
| (a) laughed with at its own joke | s_ans ∈ [0, 1] in a_t; echo (same channel, < 1.5 s) always removed | 0: none of her identified effect on him feeds the bond; 0.5: answers count half (CB1's proposal); 1: identified answers count fully. The rate identity caps long-run intake in every setting. |
| (b) liveness | L_t ∈ {1 (none), floor f_L, strict} | none: any detected presence feeds; floor: replays feed at rate f_L; strict: intake only when his response to her dither is detected (G_j ≠ 0 at a set evidence level), with a per-person prior for a known partner |
| (c) one relationship changing her with everyone | κ_keel ∈ {0, slow-hardening, free}: whether nightly absorption of coupling-region held stress may change keel rest lengths | 0: relationships change only the coupling and their own load paths; slow-hardening: keel changes allowed with a rate that falls with relationship age; free: no limit. "Undo last night" = restore the previous snapshot (§5.2 item 5) |
| (d) strangers' warmth | f_j for unknown people ∈ [0, 1] | 0: strangers feed nothing; f_0 > 0: a floor |
| (e) what hurt does | e ∈ {0, leak, held, held+cap} | 0: cold signals do nothing to the need; leak: they raise λ_b within a bound; held: a cold answer actuates the coupling region's self-stress (hurt held until released or absorbed at night); held+cap: also raises D_max (rejection raises capacity; off unless chosen) |
| (f) anticipating lack while sated | anticipation tendon ∈ {off, on} | off: tendons follow current D only (exact zero when sated); on: an extra bundle follows predicted D_{t+h}, still exactly slack when predicted D ≤ 0 |
| (g) complementing relationships | intake requires alignment with ρ^aff (default); option to also count coordination (coupling compliance) | default: his non-smile answers do not feed even in a complementing pair; option: coordinated answers feed at a set fraction |
| (h) deployed temperament | rest-length offset and stiffness pattern ∈ {population mean, a chosen participant's, a fresh draw from the rank-16 prior} | sets where she habitually holds tension and how soft she is |
| (i) budget | §7.4: ≈ $130–520 per run, programme ≈ $500–1,800 | |
| (j) fallback | this design's own fallback: the strut-free cable-net limit (P1-like), then a GRU of the same size on the same losses | the order among designs is the operator's |
| (k) deletion | re-derive ∈ {off, on} | on: when an episode is deleted, restore the snapshot before it and re-run the nightly consolidations without it (cheap: slow state ≈ 30 k numbers plus coupling tables per night) |
| (own feedback, not in §7) | her own face sensor springs read the commanded face or the masked displayed face | commanded: the frame learns a human body; masked: it learns the avatar's limits as its own (S4-like), at the risk of drift while the avatar is smile-only |
