# DO3: Where her body's map folds. A certified singular atlas of the learned forward map, and the fold read that inverts it branch by branch. Her learned forward map F_ψ takes what she sets (commands) to what returns (her self-view, plant reads, and what comes back from outside, all through her learned reading). Singularity theory says what such a map generically looks like, from its jets alone. Rank drops on a stratified set: Thom–Boardman strata, folds of codimension one when commands and returns have equal dimension, cusps on the folds, and Morin's A_k chain in general. Strata whose codimension exceeds the dimension of the commands do not occur in a generic map. The images of the strata, together with the images of the physical faces of the command box, form the **critical value set** 𝒞_ψ in return space. Off 𝒞_ψ the number of command branches that explain a return is locally constant. Across a fold it changes by two. The density of what her own noisy commands produce piles up on 𝒞_ψ like a caustic. This design makes one operation out of that structure. At each commit, **FOLD** computes from the posterior over F_ψ an atlas of strata: each is located by continuation, typed by its Boardman–Morin symbol, and certified by a **topological degree with a posterior-uniform margin**, which is Thom–Mather stability made quantitative. Its resolution tube is measured by DN1/CCDN1's ordered singular values. At any tick, the **fold read** returns the pullback of a return (hers, or his through her reading) into her command space as a mixture over branches, never as their mean. Four things follow, none named. **Units** sit on certified strata and frontier faces that carry a pile-up. **Certification** is invariant to how sharply she perceives, because a stratum is a zero, not a sublevel set. **Credit** is one-sided near folds: a return that moves past her critical values is not hers, and the inverse step there is a square root, not J⁺. **Acts** aimed at critical values are robust to motor noise to second order, which an expected-loss planner finds without being told. Nothing new is counted: 2 write rules, 2 kinds of state, 4 commit laws, 3 tick laws (4 with the dominance bank), no new compartment of true state.

**The core, in one paragraph.** Let M_ψ(u) := W^{−1/2}J_ψ(u)Σ_u(u)^{1/2}, the Jacobian of her forward map whitened by return noise and command spread, with ordered singular values σ_1 ≥ … ≥ σ_q, q = min(n, p), and generic rank r* (the largest rank F_ψ attains on an open set). The singular set Σ(F_ψ) := {u : rank M_ψ(u) < r*}, taken on each face of the command box, is stratified by the Thom–Boardman symbols I = (i₁ ≥ i₂ ≥ …), with source codimension c(I) given by Boardman's formula (first symbol: c = (n − r)(p − r) at rank r). FOLD returns the atlas

  **𝒮_ψ = { (S, I_S, ζ_S, D_S, μ_S, a_S, κ_S, τ_S) },**

one entry per stratum S: its symbol, its local defining map ζ_S (the incidence equations, plus Morin's chain for higher symbols), a slice disc D_S on which deg(ζ_S, D_S, 0) ≠ 0, the margin μ_S := min_{∂D_S}|ζ_S| against the posterior's C⁰ spread of ζ, its cokernel a_S (the return direction her commands cannot move at first order), its intrinsic second derivative κ_S (with its index), and its resolution tube τ_S. FOLD also returns the critical value set 𝒞_ψ = F_ψ(⋃S) ∪ Fr F_ψ(U). The **fold read** of a return o is

  **ℛ_ψ(o) := { (w_j, μ_j, Λ_j) }_j,  π_ψ(u | o) ∝ λ_ref(u)·𝒩(o; F_ψ(u), W) = Σ_j w_j·𝒩(u; μ_j, Λ_j⁻¹) + remainder,**

with its branches the minima of the Thom family V_o(u) := −log λ_ref(u) + ½‖o − F_ψ(u)‖²_{W⁻¹}. The bifurcation set of that family in o tends to 𝒞_ψ as her return noise shrinks (§5.2). Downstream reads take expectations over the mixture. The branch count is never fed to anything.

**Count: 2 write rules, 2 kinds of state, 4 update laws inside the commit, 3 tick laws (4 joined with the dominance bank), 0 compartments of true state added.**
- **Changed:** body certification. DN1's flat cells, and CCDN1's ordered-singular-value repair, become the tube part of a two-part test. The located, typed, degree-certified stratum is the new part.
- **Changed:** the form of the inverting read (Principle 3). It is a branch mixture with continuous weights, not a mean.
- **Changed:** the credit step through the forward block near strata.
- **Added, cached in kind 2:** the atlas, beside the 𝔐 caches.
- **Added as reads:** the critical value set, the signed distance to it, and pile-up weights.
- **Withdrawn:** "flat cell" as a primitive. It becomes the tube of a stratum or of a frontier face.

Designer DO3, round DO (a widening round at half pace), 2026-12-15. Slot (00-brief.md, DO3 row): *singularity theory of smooth maps (new). Where her body's map folds. Whitney's folds and cusps, Thom–Mather stability, catastrophe sets of the forward map from commands to percepts: what folds mean for units, certification and the act; how a learned map's singularities are found and kept stable. Nothing named.* The coordinator adds: credit and the act; genericity and stability under perturbation; how it joins the line or exactly what it changes; comparison with attention, SSMs, memories and predictive coding/active inference; catastrophe theory used carefully, with no named catastrophe models of behaviour.

**Read (binding).**
- Round DO's 00-brief.md, including its "Rules for a design" and "Fields used so far". Singularity theory is not on that list. Several listed fields touch this one: hysteresis, motor synergies and the uncontrolled manifold, perceptual learning and categorical perception, topological data analysis. §10 says where this design meets them and what it does not restate.
- problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary after round DN, and Report 116.
- Round DN: DN1 in full on its body member (§2–§4) and its memory member (§5); critic-CCDN1.md, its S1 (the curving image) and its §5 slots, where this field was proposed; critic-CCDN2.md for seams and switch placements.
- DM1 and DL1 as cited in DN1.

**Independence.** I read no other round-DO design.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **H. Whitney,** *On singularities of mappings of Euclidean spaces. I. Mappings of the plane into the plane*, Ann. of Math. 62 (1955) 374–410. The generic map of the plane into itself has only folds, along curves, and cusps, isolated on the folds. Both are stable. This is where the theory starts.
- **R. Thom,** *Les singularités des applications différentiables*, Ann. Inst. Fourier 6 (1956) 43–87. For a generic map Rⁿ → Rᵖ, the set where the rank drops by k is a submanifold of codimension k(n − p + k), with the rank drop counted from p when n ≥ p. Equivalently (n − r)(p − r) at rank r, the form used here. Generic means surviving every small perturbation.
- **J. M. Boardman,** *Singularities of differentiable maps*, Publ. Math. IHÉS 33 (1967) 21–57. The iterated symbols Σ^{i₁,i₂,…}, with their codimensions. The record notes that Porteous's inductive construction with intrinsic derivatives works for "good" maps.
- **B. Morin,** *Formes canoniques des singularités d'une application différentiable*, C. R. Acad. Sci. Paris 260 (1965) 5662–5665 and 6503–6506, as cited by Boardman. Corank-one singularities are classified by their order k, with normal form (x₁, …, x_{n−1}, y) ↦ (x₁, …, x_{n−1}, y^{k+1} + x₁y^{k−1} + … + x_{k−1}y), seen in a secondary statement.
- **J. N. Mather,** *Stability of C^∞ mappings* I–VI (Ann. of Math. 1968–1970; Publ. IHÉS 35, 1968, for III, *Finitely determined map-germs*; VI, *The nice dimensions*, in LNM 192, 1971). For proper maps, infinitesimal stability implies stability (II). Finite determinacy holds (III). Stable maps are dense only in the nice dimensions.
- **M. A. S. Ruas,** *Old and new results on density of stable mappings*, arXiv 2201.03888 (abstract). Outside the nice dimensions stable maps are not dense, but topologically stable maps are dense for every (n, p). §6.3 builds on this.
- **V. I. Arnold,** *Critical points of functions on a manifold with boundary, the simple Lie groups B_k, C_k, F_4 and singularities of evolutes*, Russian Math. Surveys 33:5 (1978) 99–116 (record). The theory extends to sources with boundary, as her command box has.
- **M. V. Berry and C. Upstill,** *Catastrophe optics: morphologies of caustics and their diffraction patterns*, Progress in Optics 18 (1980) 257–346 (record). Stable caustics of ray families are classified by the singularities of a map, and the ray density diverges on them. §4.2's pile-up is the same fact for the law of what her commands produce.
- **H. J. Sussmann and R. S. Zahler,** *Catastrophe theory as applied to the social and biological sciences: a critique*, Synthese 37 (1978) 117–216, and the Behavioral Science abridgement (abstract). Thom's classification theorem alone is uninformative for applications that postulate a potential. This is why the design postulates no potential and no named catastrophe model (§11).
- **J. W. Burdick,** *On the inverse kinematics of redundant manipulators: characterization of the self-motion manifolds* (IEEE ICRA 1989, record), with the companion Caltech report. The preimage of a pose under a redundant arm's forward map splits into finitely many disjoint self-motion manifolds, and changes of their homotopy class meet singularities. This is the closest prior use of a body map's singular set (§10).
- **K. N. Stevens,** *On the quantal nature of speech*, J. Phonetics 17 (1989), with the commentaries in the same issue (records). Articulatory–acoustic plateaus. DN1's flat cell is Stevens' plateau, and §4 places it in the generic theory.

**Prior reading, not re-checked:** Golubitsky and Guillemin, *Stable Mappings and Their Singularities* (GTM 14, 1973), for the jet transversality theorem, the parametric transversality theorem and Mather's theorems in textbook form; Porteous (1971) on intrinsic derivatives; Arnold, Gusein-Zade and Varchenko, *Singularities of Differentiable Maps* I; Rieger (1987) on one-parameter families of plane-to-plane germs (lips, beaks, swallowtail); Cerf's theory of one-parameter families of functions; Arnold, *Catastrophe Theory* (on Zeeman's applications); Petitot's morphodynamic phonology; Gottlieb (1986) on manipulator singularities; Watanabe's singular learning theory; Allgower and Georg on numerical continuation; Brouwer degree and its homotopy invariance; Jordan and Rumelhart (1992), distal teachers.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Ten equation checks are in /tmp/claude-0/DO3/c.py, with output in c.out (§14). Each one evaluates one of the following on fixed maps or numbers: a codimension formula, a pushforward density near a fold by sampling a fixed normal form, a closed-form density at a cusp, a variance under fixed noise, a singular value, a weighted average on a fixed normal form, a sign condition under a fixed perturbation, the count of minima of a fixed one-dimensional potential, or a gradient descent on a fixed scalar function. None models her, another party or a situation.

**Words.**
- **stratum:** a connected piece of the singular set with one Boardman symbol.
- **fold / cusp:** Σ^{1,0} and Σ^{1,1,0} for equal dimensions (Whitney), generally the Morin A₁ and A₂ points.
- **critical value set 𝒞:** the images of the strata and the topological frontier of the image of the box.
- **frontier fold:** a fold whose intrinsic second derivative is definite, so the image lies locally on one side of it.
- **interior fold:** an indefinite one.
- **tube:** the resolution neighbourhood of a stratum or frontier face, where her motor noise moves the return by less than her return noise.
- **pile-up:** the excess of the pushforward density of her reference commands at a critical value.
- **branch:** a mode of the fold read.
- **resolution unit:** 1 in the whitened coordinates of M.

---

## 0. The operation, defined once

**Objects.** As DN1 §0. Every coordinate keeps its causal type: set (S), read (R) or outside (O).
- **U ⊂ Rⁿ:** the command box, a manifold with corners whose faces U_α are her body's innate physical limits (Principle 3: only innate physical limits bound the output). It is structural.
- **O ⊂ Rᵖ:** the returns, in her coordinates: self-view and what returns from outside through R_L ∘ h_F (NO-O), and plant reads. The dimension p counts the return coordinates the forward block predicts.
- **F_ψ : U → O:** the forward block (in kind 1), with its tempered posterior π(ψ | D) and return noise W. Σ_u is her command spread (efference law, EXEC).
- **M_ψ(u) := W^{−1/2}J_ψ(u)Σ_u^{1/2},** with SVD M = A·diag(σ)·Bᵀ.
- **λ_ref:** the ϑ_N reference law on U (box ‖ lived ‖ hab, DN1 §13). No new constant.

**Forward map (rule 1, the tick).** Unchanged laws:
- **T1, the flow step:** PLAN, ACT and the rest.
- **T2, filing.**
- **T3, retrieval.**

Where T1 inverts her generator to read a return, through her own channels or through R_L for his signals, the inversion is the fold read ℛ_ψ (§5), at the version ψ frozen at the last commit. It is per sample and state-free given ψ.

**Learning (rule 2, the commit).** DN1's order, with FOLD inside two existing steps:
- **Step 3 (U4, refresh):** for each of K posterior draws ψ_k, run FOLD: continuation (§3.3), jets and symbols (§3.2), tubes (§4.1). Write the atlas cache beside the 𝔐 caches in kind 2.
- **Step 5 (U3, KEEP-S):** certify strata by degree (§3.4), and certify units as certified strata or frontier faces with positive tube mass (§4). This replaces DN1's flat-cell test.
- **Step 6 (U2/U4):** the gestural M-step and any distal credit through F_ψ use the stratified step (§7.1).
- **Identity of strata across commits:** a stratum keeps its identity by homotopy (§6.2). No index is created.

**Composition over time.** The atlas read at a tick was written at an earlier commit. A stratum is carried from commit t to t + 1 when the parameter step moves ζ_S by less than its margin. Otherwise it dies, or is born, at a codimension-one transition of the learning path (§6.2).

**State and parameters.** Nothing new is learned except through F_ψ's posterior. The atlas is a cache, a deterministic function of the posterior and λ_ref. Units are reads of the atlas, as in DN1 §4.4.

---

## 1. Why this field, and the problem it answers

Three facts from round DN set the problem.
1. **DN1 TYPE (a):** a set place has no return of its own type, so its member is a pullback, "and a pullback can fold". Folds are where units sit. But DN1 tested flatness, not folding.
2. **CCDN1 S1:** DN1's return-side cone test certifies every small cell when the image of F curves. The repair takes ordered singular values σ_k(M), which are invariant to rotations of the kernel and the cokernel.
3. **Unity:** the body member's job is to find where her own map gives her stable places. The memory member's job is never to identify two moments.

Singularity theory is the mathematics of exactly the phrase "a pullback can fold". Its classic results answer three things the σ_k repair leaves open:
- **Which degeneracies a learned map can have at all.** Thom and Boardman give the generic strata and their codimensions, so a stratum that cannot occur generically is never tested.
- **What a stable degeneracy looks like near its core.** Whitney, Morin and Mather give finite determinacy and normal forms, so a fold is read from its 2-jet and a cusp from its 3-jet.
- **How to tell a stable feature from an accident of estimation.** Stability and topological stability give it, and a nonzero degree with a margin makes it checkable.

The σ_k repair is the first Boardman layer, Σ^i = {σ_{q−i+1} = … = σ_q = 0}, blurred to the sublevel set {σ < 1}. This design adds the zero itself, its type, its image and its stability. What that buys is stated in §4.3.

---

## 2. Generic strata: what can occur

### 2.1 Codimensions

For a generic F : Uⁿ → Rᵖ, the set where the rank is r is a submanifold of source codimension (n − r)(p − r) (Thom 1956; Boardman 1967 for the iterated symbols). With q = min(n, p) and corank i = q − r, it is nonempty only if (n − r)(p − r) ≤ n. Check C1 gives the cases.

| (n, p) | strata that occur generically (corank: codim) | meaning |
|---|---|---|
| (1, 2) | none | a curve in a plane is generically an immersion: **CCDN1's curving image has no singular set** |
| (2, 1) | corank 1: 2 (isolated critical points) | a function: Morse points |
| (2, 2) | corank 1: 1 (fold curves), cusps isolated on them | Whitney |
| (3, 2) | corank 1: 2 (fold curves in 3-D) | redundant commands into a plane |
| (2, 3) | corank 1: 2 (isolated points, Whitney umbrellas) | fewer commands than returns |
| (30, 30) | corank 1–5: 1, 4, 9, 16, 25 | equal, high dimension |
| (40, 20) | corank 1 only: 21 | many more muscles than returns |
| (20, 40) | none | many more returns than commands: an immersion |

**So the problem CCDN1 found does not arise.** When she has fewer commands than return coordinates, as with a few commands read through a rich self-view and plant reads, her generic map is an immersion. It has no singular set, and nothing can be certified from folding. Units then come only from frontier faces with tubes (§4.2) or from the plateau case. That is CCDN1's Q1b answer (C5: σ₁ = 3 at every posture, no stratum, no tube), now with a reason: the codimension exceeds the dimension of the source.

### 2.2 The higher symbols

On Σ^i, the restricted map F|Σ^i has its own kernel. Σ^{i,j} is where that kernel has dimension j, and so on, with Boardman's codimensions. For corank 1 the chain is Morin's A_k:
- the fold Σ^{1,0} = A₁;
- the cusp Σ^{1,1,0} = A₂;
- A_k has source codimension k·(|n − p| + 1) in the corank-1 family.

A_k is generic only while that number is at most n. Every Morin germ is stable in every dimension. For corank ≥ 2, the germs outside Mather's nice dimensions can carry moduli, and §6.3 says what is read there.

### 2.3 Generic rank and structural degeneracy

A body can be degenerate by construction: a command that never moves any return, or a declared bilateral symmetry of her plant. Generic theory is then applied to what remains.
- **Exact redundancy:** generic rank r* < q. The singular set is defined as {rank < r*}, so a global kernel (DN1's redundancy kernel) is not a stratum. This is the line's rotating-kernel case: CCDN1's N2, J = 3[cos u₁, sin u₁], has rank 1 everywhere, r* = 1, and no stratum.
- **Declared symmetry group G of the plant** (a Principle 8 body fact, structural): genericity is taken among G-equivariant maps, with the equivariant codimensions (Golubitsky–Stewart). On the fixed subspace of G, folds that would be non-generic in general become generic. Without a declared G the plain theory applies. That is a row, not a choice (§12).

---

## 3. FOLD: finding, typing and certifying strata

### 3.1 The incidence equations

A corank-1 point is a zero of an incidence map: (u, a) ↦ M_ψ(u)ᵀa with a ∈ S^{p−1} (the cokernel form, used when n ≥ p), or (u, b) ↦ M_ψ(u)b with b ∈ S^{n−1} (the kernel form, used when n < p). With generic rank r* < q, the same map is applied to M composed with the projector onto the complement of the generic kernel and cokernel.

The dimension check holds in both forms: zeros have dimension n + p − 1 − n = p − 1 = n − (n − p + 1) in the first, and 2n − 1 − p = n − (p − n + 1) in the second. Corank i ≥ 2 uses Grassmannian incidence the same way. Its local defining map ζ_S is the incidence map written in a frame complementary to its own kernel at the stratum, so ζ_S : (slice) → R^{c(I)}.

### 3.2 Jets and the Morin chain

At a corank-1 point with kernel K (dimension n − r* + 1 in U-whitened units), cokernel a and kernel frame b, Porteous's **intrinsic second derivative** is

  δ²(v, w) := aᵀW^{−1/2}·D²F_ψ(u)[Σ_u^{1/2}v, Σ_u^{1/2}w],  v, w ∈ K.

- **n ≥ p.** A fold Σ^{n−p+1,0} is where δ² is nondegenerate on K. Its index ι separates the **frontier fold** (ι ∈ {0, dim K}: F locally maps to one side of aᵀo = aᵀF(u), so the image ends there) from the **interior fold** (indefinite: the image continues, and the regular fibres change topology across it).
- **n = p.** K = span{b}, and the chain is Whitney's and Morin's. With the signed bottom value φ₀ := aᵀMb (sign by continuation; φ₀ = det M / Π_{k<n}σ_k) and φ_{m+1} := D_b φ_m in whitened units:
  - fold: φ₀ = 0, φ₁ ≠ 0;
  - cusp: φ₀ = φ₁ = 0, φ₂ ≠ 0, with ∇φ₀ and ∇φ₁ independent;
  - A_{m+1}: φ₀ = … = φ_m = 0, φ_{m+1} ≠ 0, with ∇φ₀, …, ∇φ_m independent.
  
  φ₁ = κ = δ²(b, b) up to the scale of the bottom singular vector's rotation.
- **n < p.** At corank 1 (dim K = 1), Σ^{1,0} is where the projection of D²F[b, b] onto the (p − n + 1)-dimensional cokernel is nonzero (Whitney's umbrella at (n, 2n − 1)).

**Jets needed:** a fold is 2-determined and a cusp 3-determined (Mather III). So FOLD needs at most third derivatives of F_ψ along one or two directions: Hessian-vector and third-order directional products, by automatic differentiation per draw, or in closed form when a block is a Gaussian process. That bounds the cost and the noise (§9).

### 3.3 Finding strata: continuation from where she lived, and from her faces

Strata are not searched on a grid of the box, which would be exponential in n. They are reached by predictor–corrector continuation (Allgower and Georg) on ζ = 0. The seeds are:
1. **Lived commands** where σ_{r*}(M) falls below a seed level. The seed level only directs the search and certifies nothing, so it has no effect on certification.
2. **Points on each face U_α,** with ζ computed for F|U_α.

From each seed, a Newton corrector reaches ζ = 0. A predictor then walks along the stratum, whose tangent is the kernel of dζ, until the stratum leaves the box or meets a stratum of higher symbol: A₂ on an A₁ curve, found as a sign change of φ₁ along the walk. Each draw ψ_k gives its atlas. Strata of different draws are matched by homotopy (§6.2).

**What is not found:** strata far from anything she lived or touched. That is honest: an unlived region has no certified unit. It agrees with DN1's background, under which unlived regions keep their unlived value.

### 3.4 Certification by degree: Thom–Mather stability made quantitative

For a candidate stratum S of symbol I, take a slice disc D_S of dimension c(I), transverse to S at a point of S, of radius ρ_S (a hyperparameter, fixed per symbol in resolution units). Define

  **deg_S(ψ) := deg(ζ_{S,ψ}, D_S, 0),  μ_S(ψ) := min_{∂D_S}|ζ_{S,ψ}|.**

**Prop. STAB (homotopy invariance).** If deg_S(ψ̂) ≠ 0 and sup_{D_S}|ζ_{S,ψ} − ζ_{S,ψ̂}| < μ_S(ψ̂), then ζ_{S,ψ} has a zero in D_S. If, in addition, the next Morin function φ_{m+1} (or, for n ≥ p, the smallest |eigenvalue| of δ² on K) stays away from 0 on D_S for ψ, the zero has symbol I under ψ.

This is the straight-line homotopy ζ_t = (1 − t)ζ_ψ̂ + tζ_ψ, which has no zero on ∂D_S. It is Thom–Mather stability in the form a posterior can check: a stable stratum persists under every perturbation smaller than a margin computable from the 2- or 3-jet. For codimension 1 (folds at n = p) the degree is a sign change across the slice. Check C8 runs a fold with margin 0.4 under a fixed sinusoidal perturbation of size ε: the sign change survives for ε = 0.1, 0.3 and 0.39, and fails at 0.5.

**The test, in the line's form.** The null for (S, D_S) is

  H⁰_S : deg_S(ψ) = 0, or inf_{D_S}|φ_{m+1,ψ}| = 0.

It is tested by universal inference against the set N_S ⊇ H⁰_S, made of the ψ that fail either condition on a grid of ∂D_S and D_S with Lipschitz slack ℓh. This is the same containment argument as DN1 §4.2, with ζ in place of the quadratic form, and the e-process under EXEC is unchanged. The grid lives on a disc of dimension c(I) and its boundary sphere, not on the box. Its cost is polynomial in n and p for each stratum.

**What a rejection certifies.** Under every posterior-plausible map, a stratum of that symbol crosses D_S. Its position under ψ lies within |ζ_ψ − ζ_ψ̂| / |∇ζ| of the estimate, by the implicit function theorem, and that number is reported as the stratum's position band.

### 3.5 What is never tested

- Symbols with c(I) > dim U_α on a face U_α. Under any posterior whose family of maps is a submersion onto jet space, they have probability zero (the parametric transversality theorem). No constant is involved: the filter is Boardman's formula.
- Structural degeneracies (§2.3). These are handled by r* and G.

---

## 4. What folds mean for her units

### 4.1 The two-part unit

A **unit** is a certified place in her command space where her returns are stable against her own motor noise. It has two parts:
1. **A located core.** Either a certified stratum S (§3.4), or a frontier face piece: a piece of a face U_α whose image lies on Fr F(U), the topological frontier of her image. The image's frontier is contained in F(Σ) ∪ F(∂U), the classical inclusion. A frontier fold (§3.2) is a core of the first kind that lies on the frontier.
2. **A tube with mass.** 𝒯 := {u near the core : σ_{r*}(M_ψ(u)) < 1 along the core's soft direction}. This is CCDN1's ordered-spectrum condition, read at the core's own soft singular vector, with E_{λ_ref}[σ²_{r*}] ≥ 1 as the generic-resolution condition. The tube's λ_ref mass must be positive under the posterior.

For a fold of intrinsic second derivative κ, the return moves along a by κt²/2 for a step t from S along b. So the tube's half-width in whitened units is √(2/κ). A sharper body (larger κ) gives a narrower tube. Return noise enters only through the whitening.

**The unit read** (DN1 §4.4, with the core in place of a cell):
- target m := the critical value F_ψ(S), a point or manifold in O;
- loading := a, the cokernel (the return direction that her commands cannot move at first order);
- spread := the tube, read in returns as the second-order variance (C4: at the fold, Var = 2s⁴; at a regular point at y₀ = 0.5 or 1, it is (2y₀s)² + 2s⁴, about 50 and 200 times larger at s = 0.1);
- type: shown, felt or mixed, from a's split between self-view and plant reads, as DN1 had it.

### 4.2 The pile-up: how a unit shows in her own life

Push her reference commands through her map. The density of what she produces, F_#λ_ref, is λ_ref/|det M| summed over branches (for n = p; the coarea formula in general). It diverges exactly on the critical values.
- **Fold:** like (2κd)^{−1/2} at distance d inside the critical value. C2: the density of y² for y ~ 𝒩(0, 1) times √d stays at 0.392, 0.389 and 0.380 for d = 10⁻², 10⁻³ and 10⁻⁴, against 1/√(2π) = 0.399.
- **Cusp:** stronger. On its axis it goes like b^{−2/3} (C3: coefficient 1/3).
- **Plateau near a frontier face:** a large but finite pile-up, like 1/σ over the tube.
- **Regular frontier point:** no pile-up at all. The density is truncated there, not raised.

Convolved with W, the divergences become finite peaks.

So **what her own body produces concentrates on her units, with no category anywhere.** This is the caustic of ray optics (Berry and Upstill), for the law of her returns. The **pile-up weight** of a core is the ratio of the W-convolved pushforward density at its critical value to the density at the generic level. It is a read and is never fed to anything. It can also be estimated from her lived returns alone, model-free, as a peak of the empirical self-view density with the fold's one-sided −½ profile. That gives a second, independent witness of each unit, against the model's (§6.4).

### 4.3 What a stratum adds to the ordered-spectrum test

| | σ_k sublevel cell (DN1 + CCDN1) | stratum core + tube (here) |
|---|---|---|
| curving image (n < p) | certifies nothing (Q1b) | certifies nothing: no stratum generically (§2.1) |
| rotating redundancy kernel | nothing | nothing (r*) |
| sigmoid plateau | both ends flat | both ends: frontier face pieces with tubes. C6: tube u < 0.617 and u > 1.383 for c = 2tanh(3(u − 1)) at command sd 0.5 |
| interior fold | a thin cell, untyped | a typed stratum: interior, two branches on one side (§5) |
| frontier fold | a thin cell | a typed stratum: the image ends, one side unreachable (§7) |
| cusp | not distinguished | A₂ core, three branches inside its critical values |
| as her return noise shrinks | plateau cells shrink and can vanish; units depend on how well she perceives | strata are zeros of ζ, independent of W; only the tube narrows. **Units at folds are invariant to her sensory improvement; plateau units are not.** |
| as the body model learns | cells appear and vanish anywhere | strata move continuously and are born or die only at codimension-one transitions (§6.2) |
| stability | Lipschitz containment of a sublevel set | homotopy invariance of degree, with a margin from the jet |

The last two rows matter for the line. A unit's identity survives learning and perceptual sharpening, so the store can refer to it across months. Its target moves continuously, because a critical value moves continuously with ψ until a transition.

### 4.4 Reading of the line's units, stated neutrally

- **Units that are folds** (A₁ cores) are lines or sheets of commands with one return edge or crease.
- **Cusps** are isolated or lower-dimensional points where two fold sheets meet.
- **Frontier units** are the edges of what she can show or feel.

None of these is named or declared. They are found in whatever map she learns. *Illustration only, not a part:* if one of her commands drives a return that saturates, the saturated end is a frontier unit with a wide tube. If two commands interact so that one return turns back on itself, the turning curve is an interior fold, and the returns on its far side have two command explanations.

---

## 5. The fold read: inverting her map branch by branch (Principle 3)

### 5.1 Definition

For a return o (her own, or his through R_L ∘ h_F under NO-O), the posterior over her commands that would have produced it is π_ψ(u | o) ∝ λ_ref(u)·𝒩(o; F_ψ(u), W). Its negative log is the **Thom family** V_o(u), whose parameter is o. FOLD gives the read its branches:
- **Branch seeds:** off 𝒞_ψ, the preimages of o lie on the sheets of F_ψ over o. They are found by Newton steps from the previous sample's branches (warm start), from the atlas's strata nearest to o, and from an attention-style kernel pass over her babbling record with keys F_ψ(u_i) and values u_i (§10.1).
- **Branches:** minima μ_j of V_o, with Laplace precisions Λ_j = ∇²V_o(μ_j) and weights w_j ∝ exp(−V_o(μ_j))·det(Λ_j)^{−1/2}.
- **Remainder:** the mass not captured, read and reported.

ℛ_ψ(o) is the weighted set. A downstream quantity g of her command (a predicted consequence, a plant value, a memory key computed from it) is read as Σ_j w_j E_j[g], never as g(Σ_j w_j μ_j).

### 5.2 Its catastrophe set is her critical value set

The number of minima of V_o changes only where o crosses the **bifurcation set** of the family. As W → 0, that set tends to 𝒞_ψ. C9 uses the fold normal form with the prior scale L = 1: V_o(y) = (o − y²)²/(2w) + y²/2 has two minima exactly when o > w. At w = 0.1, 0.01 and 0.001, the count changes between o = w/2 and o = 2w, so the bifurcation value goes to the critical value 0.

So the line's Principle 3 inversion, which reads another's state by inverting her own generative map, has a precise geometry:
- **Interior of her image, away from 𝒞:** a fixed number of branches, each well conditioned.
- **Near an interior fold:** two branches merge, the precision along b falls to the κ scale, and the inversion is ill conditioned. Small differences in o move the read far along b.
- **Beyond a frontier fold:** no branch. The read lands on the frontier, at the nearest critical value, with a large residual o − F_ψ(μ). The residual is a read, not a correction.

**What this means for reading him, stated as a fact.** A return of his that lies beyond her frontier is read as the edge of what she can produce, and the part beyond the edge is carried only in the residual. Differences of his that cross her interior folds are read as differences in which branch explains them. The read never invents a command that does not produce the return. It drives nothing by itself and is no part about him. Under K4's readings it enters tests only where a column admits his returns (§12).

### 5.3 Continuity, and nothing discrete

Branch weights w_j are continuous in o, because the Laplace weights of a merging pair go to zero together at a fold. The read's expectations are continuous in o except on a set of measure zero, and they are smoothed by W. The only continuous coordinates that leave the read are:
- **δ_ψ(o):** the signed whitened distance from o to 𝒞_ψ, positive inside her image;
- **the expectations Σ_j w_j E_j[g];**
- **the residual.**

The branch count and the stratum symbols are never inputs to any law. They exist only in reads and in the certification's bookkeeping. This answers CCDN1's check "anything discrete fed by the back door".

---

## 6. Stability: how her map's singularities are estimated from her own life

### 6.1 Genericity of a learned map

The forward block is a smooth parametric family F_ψ with a posterior that has a density. If the family's jet map ψ ↦ j³F_ψ(u) is a submersion at each u (true for any rich enough smooth family, such as a Gaussian process or a network with smooth activations and free output layers), then the parametric transversality theorem makes F_ψ transverse to every Boardman stratum for almost every ψ.
- Every posterior draw is generic with probability one.
- Non-generic strata are never certified (§3.5).

**A structural choice follows.** The forward block must be at least C³ in u: tanh, GELU, softplus or a Gaussian process, not ReLU. A piecewise-linear block has zero second and third jets almost everywhere. Its "folds" are creases where the sign of the Jacobian determinant flips across a hyperplane, a different and non-smooth theory. Argued in §12.

### 6.2 Stability over learning: births, deaths and identity

Learning moves ψ along a path ψ_t, one commit at a time. Mather: a stable map is one all of whose nearby maps are equivalent to it. Along a generic one-parameter path, the atlas changes only at isolated codimension-one transitions. For plane-to-plane maps these are Rieger's lips (a closed fold curve with two cusps born from nothing), beaks (two fold curves touch and reconnect) and swallowtails (a pair of cusps born on a fold). In general they are Morin A_k births in pairs and their Cerf-type analogues.

Consequences, stated as facts:
- **Identity by homotopy.** At commit t + 1, stratum S keeps its identity if sup_{D_S}|ζ_{ψ_{t+1}} − ζ_{ψ_t}| < μ_S(ψ_t). That holds unless a transition is crossed or the margin was thin. Units therefore have life-long identities without indices.
- **Births are local and paired.** A new unit appears with a sibling (lips, swallowtail) or by reconnection (beaks). It never appears alone in the middle of a regular region. A read records births and deaths per commit, with the parameter step that crossed them.
- **Credit for a unit's birth** goes to the commit whose step crossed the transition. That is the data that bent her map, so a unit can be traced to the stretch of life that made it.

### 6.3 Outside the nice dimensions

For large n and p, C^∞-stable maps need not be dense (Mather VI), but topologically stable maps are (Ruas's Theorem B). The degree test of §3.4 is a C⁰ criterion, so it certifies exactly topologically stable features, in every dimension. The normal-form reads (κ, index and type) are valid at Morin points, which are stable in every dimension. At corank ≥ 2 points the design reports degree, position band and the bottom singular block, with no normal form. So the theory is used only where it holds.

### 6.4 Two witnesses

Each certified core has a model witness, the atlas, and a data witness, the pile-up in her lived self-view density (§4.2). Their agreement is a read, the share of certified cores with a matching data peak. It flags a forward block that folds where her life shows no pile-up, and the reverse. It drives nothing.

---

## 7. What folds mean for credit and for the act

### 7.1 Credit through the forward map

**Distal credit** (the gestural M-step; any step that turns a return error δo into a command change) uses δu = J⁺δo away from strata. Near a fold this is wrong in two ways:
- J⁺ blows up along b;
- the true local inverse is the normal form's root.

So inside a tube the credit step is stratified:

  δu = J_⊥⁺·P_⊥δo + b·s·√(2·aᵀδo / κ)  when aᵀδo·sign(κ) > 0,

and the a-component of δo is unattainable from this branch otherwise. Here P_⊥ projects off a, J_⊥⁺ is the pseudoinverse on the complement, and s = ±1 picks the branch the current command lies on. **A fold makes credit one-sided and square-root.**

**Attribution of a change to herself or to the outside.** The returns her own command changes can cause lie, to first order, in Im J. Near a fold they add a one-signed second-order part along a. So:
- **Beyond her frontier,** δ_ψ(o) < 0 by more than her noise, a return cannot be hers by any command. That part of the change is outside, exactly.
- **Inside a tube,** a change along a with the unreachable sign is not hers from this branch.

These are half-space tests from the atlas. They sharpen whatever attribution the line already makes (reafference, DN1's EXEC conditioning), and they add no new law.

### 7.2 The act

- **Robust targets.** An expected-loss planner under motor noise minimises E‖o* − F(u + ε)‖²_{W⁻¹} ≈ ‖o* − F(u)‖²_{W⁻¹} + tr(MMᵀ) + higher terms. On a fold the trace loses its a-component to second order (C4). So a planner aiming at a return on a critical value picks fold commands **without being told about folds**, and the gain is the tube. That is Stevens' quantal advantage, here derived. The atlas only lets the planner find such commands without searching.
- **Unreachable targets.** When o* lies beyond her frontier, a gradient act stalls on the fold: the prediction-error gradient Jᵀ(o* − F) vanishes along b there (C10: descent on (y² − o*)² with o* = −0.5 ends at y ≈ 0, percept 0, the critical value). Her planner reads δ_ψ(o*) < 0 directly. The cost of the target is its distance to the frontier, and the nearest critical value is the attainable act. Nothing new is added: this is the fold read applied to the target.
- **Tracking along a path of targets.** When continuation follows a moving target on one branch, the branch ends at a fold. Past a cusp's critical values, which branch she is on depends on the path she came by. That is the delay convention of the branch structure, a property of her body map. If a channel of the dominance bank watches those returns, the bank holds the resulting extremes: one fact seen by two compartments, with no law added. *Illustration only:* sweeping a target across a cusp region forward and back yields two different command paths for the same returns.

---

## 8. What it changes in the line, exactly

| Line element | Before (DN1, CCDN1) | DO3 |
|---|---|---|
| body certification (U3, KEEP-S) | flat cell: cone form (DN1), or ordered σ_k < 1 on R against E[σ_k²] ≥ 1 (CCDN1 S1) | unit = certified core (degree with margin, §3.4) + tube by ordered σ at the core's soft direction (§4.1). The σ_k condition is kept as the tube part |
| what is certified | a cell | a stratum or frontier face: symbol, position band, cokernel, κ, index, tube |
| atlas cache (kind 2) | 𝔐 caches | + 𝒮_ψ per draw, matched by homotopy |
| inverting read at T1 (Principle 3) | a point estimate through R_L | the fold read: branch mixture, expectations over branches, δ(o) and residual |
| distal credit (U2/U4 M-step) | J⁺ | stratified root step inside tubes (§7.1) |
| self/outside attribution | EXEC-conditioned factors | + half-space facts from the atlas (§7.1), as reads and as conditioning where the factor already conditions on her commands |
| memory member | DN1 §5 | unchanged: read places never fold (TYPE b). δ_ψ(o) of her own returns is a computed R coordinate under KEY-R (inputs R plus parameters, propagated Σ) and may be a key candidate. That is a row, not a choice |
| R_L (her learned reading of the outside) | a learned map | its own singular set is a read: the differences of the outside her reading collapses. It drives nothing |
| counts | 2 / 2 / 4 / 3 (+1) / 0 | 2 / 2 / 4 / 3 (+1) / 0 |

**Why this is one operation.** Every row reads one object, the critical locus of F_ψ under its posterior, through one pair: the pushforward F_#λ_ref (units, pile-up, the act) and the pullback F^*(o) (the fold read, credit, attribution). Singularity theory states where both are non-smooth: on Σ, and on 𝒞 = F(Σ) ∪ Fr. One computation, FOLD, produces it at each commit.

---

## 9. Cost and failure modes

**Cost per commit.** K posterior draws × (number of continuation points) × (one SVD, O(np·q), plus Hessian-vector and third-order directional products along one or two directions). Certification costs a grid on a c(I)-disc and its boundary per stratum. The command dimension enters only through the jets, never through a grid of U.

**Cost per tick.** The fold read is a few warm-started Newton steps per live branch, plus the kernel pass if seeding is needed. It is per sample and state-free.

**Failure modes.**
1. **Jet noise.** Third derivatives of a learned block are poorly estimated where data are sparse. Margins μ_S then fall below the posterior spread, and cusps are rarely certified. This is honest, but it may leave few units early in her life. Read: certified share by symbol, against age.
2. **A non-smooth forward block.** With ReLU, the theory does not apply (§6.1). The design requires C³ (§12).
3. **Structural symmetry not declared.** If her plant is symmetric and G is not declared, symmetric strata look non-generic, and the codimension filter wrongly excludes them. Row G in §12.
4. **Thin margins at transitions.** Near a lips or swallowtail point of the learning path, two strata are close and their discs overlap. Identity by homotopy fails, and the read reports a birth or death. This can churn if learning hovers near a transition. Read: births and deaths per commit.
5. **Coverage.** Continuation from lived seeds misses strata in unlived regions. That is intended (§3.3), but a planner seeking robust targets will not find units she has never been near. Exploration rows (DN1 §6.7) are where that is decided, not here.
6. **High corank in large equal dimensions.** At (30, 30), corank up to 5 is generic. Those points get degree, band and singular block only. Their normal forms can have moduli (§6.3).
7. **Mixture size.** A return inside many overlapping fold regions has many branches. The read keeps the branches above a weight floor and reports the remainder. The floor is a hyperparameter of computation, and it does not change any certification.
8. **Model-only units.** A forward block can fold where the body does not. The data witness (§6.4) is the check, as a read.

---

## 10. Against existing operations, in the original

### 10.1 Attention (softmax and linear)

Take attention with keys k_i = F_ψ(u_i) over her babbling record, values v_i = u_i, a Gaussian score −‖o − k_i‖²_{W⁻¹}/2 and a weight for λ_ref. **It is exactly the sample form of the fold read's posterior.** What attention returns is Σ_i α_i v_i, the posterior mean. When o has two preimages, the mean lies between them and does not produce o. C7: the fold map (x, y²) with target (0.5, 1) gets mean command (0.497, 0.026), whose return is (0.497, 0.0007), against a target return component of 1, with branch weights 0.51 and 0.49.
- At temperature → 0, attention picks one sample, at random between branches.
- Linear attention approximates the same average.
- Multiple heads do not by themselves split branches, because nothing tells a head where branches merge.

The fold read uses attention only to seed. What it adds is the branch structure, where the number of branches changes (𝒞), and certification. **Attention cannot represent "this return has no preimage" except by a small total weight, and it has no notion of where its own output stops being an inverse.**

### 10.2 State-space models (S4, Mamba)

S4's input-to-state map is linear time-invariant, so its rank is constant and it has no singular set at all. Mamba's selective discretisation makes the map input-dependent and nonlinear, so singular sets exist, but nothing in the operation locates, types or uses them, and its recurrence is affine in the state. An SSM could carry the atlas's reads as inputs. It cannot produce them.

### 10.3 Fast-weight and delta-rule memories

W ← W + η(v − Wk)kᵀ learns a linear map. Its rank is the same everywhere, retrieval is W k, and inversion is a pseudoinverse with uniform conditioning. A linear map cannot fold. Folds need curvature in the map, which these memories do not hold.

### 10.4 Memory networks and the NTM

Content addressing is attention (§10.1), with the same averaging of branches. Location addressing has no relation to the geometry of a body map.

### 10.5 Hopfield networks (classical and modern)

These are the nearest structural cousin. Modern Hopfield retrieval is the fixed point of an energy whose minima bifurcate as the query moves, and as β changes. So the map from query to retrieved pattern has a catastrophe set of its own: basin boundaries in query space. The differences:
- Hopfield's energy is built from stored patterns. The fold read's V_o is built from her learned body map, and its bifurcation set tends to the critical value set of F_ψ (§5.2).
- Hopfield retrieval returns one basin's fixed point. The fold read returns all branches with weights.
- Nothing in a Hopfield net certifies which bifurcations are stable features of the data and which are accidents of the stored set.

### 10.6 Predictive coding and active inference

Predictive-coding inference is gradient descent on V_o: u̇ = −∇V_o.
- **One branch, by initial condition.** It lands in one branch chosen by where it starts.
- **Critical slowing near Σ.** It slows there because the Hessian JᵀW⁻¹J + prior loses an eigenvalue along b.
- **Branch switches only by noise.** It switches branches only by noise or when the branch vanishes at a fold.

So predictive coding has the catastrophe set implicitly, as hysteresis in its own inference, and never represents it. Active inference's action descends prediction error through reflex arcs. For a target beyond her frontier it converges to the fold and stays there, with the error unexplained (C10). Nothing in the free energy marks that the target is unreachable. The fold read and the atlas make both explicit: δ_ψ(o) < 0 says unreachable, and the branch mixture says which inversions exist. **What predictive coding does by falling into a branch, this operation states, certifies and uses.**

### 10.7 Closer prior work

- **Robot kinematics.** Gottlieb and Burdick study the singularities and self-motion manifolds of a known forward map. Workspace boundaries lie at critical values. Here the map is learned, its strata are certified under a posterior, and they serve as units, credit and inversion for an agent reading another through itself.
- **Stevens' quantal theory.** It names plateaus. §4 places plateaus and folds in one generic account and shows why a fold unit survives sensory sharpening while a plateau unit need not.
- **Petitot's morphodynamic phonology and Thom–Zeeman applications.** These postulate a potential, the cusp, and map categories onto it. That is what Sussmann and Zahler criticised. Here no potential is postulated. The only Thom family is V_o, the negative log posterior of her own inversion, and its catastrophe set is computed from her learned map. Nothing is classified into named catastrophes and no behaviour is mapped onto one.
- **Singular learning theory (Watanabe).** It studies singularities of the map from parameters to laws. That is a different map, ψ ↦ p_ψ, not commands to returns. Its RLCT could describe the forward block's posterior, but this design does not use it.
- **DN1 and CCDN1.** The ordered-spectrum test is this design's first Boardman layer, blurred. §4.3 lists what the higher layers add.

### 10.8 Against the line's listed fields (not restated)

- **Hysteresis (DL2, DN2).** Body-made history dependence appears here as the branch structure of a cusp (§7.2). The dominance bank is unchanged.
- **Motor synergies and the uncontrolled manifold.** Regular fibres are self-motion manifolds. This design concerns where fibres change, the singular set, which synergy accounts take as given.
- **Categorical perception.** The pile-up concentrates her own productions on units without a category. The categorical-perception signature in memory stays DN1's.
- **TDA (DL4).** Degree is a topological invariant used for certification, not a summary of data.

---

## 11. Catastrophe theory, used carefully

- No potential of behaviour is postulated. The one Thom family, V_o, is her inversion's negative log posterior, fixed by her learned map and reference law.
- Thom's seven elementary catastrophes are not used as a menu. Generic strata are whatever Boardman's formula allows at her dimensions. Their normal forms are read only at Morin points, where they are theorems (Mather III).
- No named catastrophe (no "cusp model of …") appears in any law, read or illustration about situations.
- Sussmann and Zahler's objection, that the classification theorem alone is uninformative, is met by the design's construction. Every use goes through a learned map, a posterior and a degree test, not through the theorem's menu.

---

## 12. Constants

| Constant | Class | Argued |
|---|---|---|
| command box U as a manifold with corners | structural: her innate physical limits | Principle 3; §0 |
| smoothness of the forward block (≥ C³) | structural | §6.1: folds need second jets, cusps third; a piecewise-linear block has neither |
| declared symmetry group G of the plant | structural row: none ‖ declared G | §2.3; a Principle 8 body fact |
| Boardman codimension filter | derived (Thom, Boardman) | §3.5 |
| generic rank r* | derived from F_ψ (max rank on an open set) | §2.3 |
| incidence form (cokernel when n ≥ p, kernel when n < p) | structural, by the dimension count | §3.1 |
| resolution unit 1 in M's whitening | structural: one step of her own return noise per unit of command spread, as in DN1 and CCDN1 | §4.1 |
| slice radius ρ_S per symbol | hyperparameter of learning, in resolution units | §3.4: trades margin against overlap |
| continuation step and seed level | hyperparameters of computation; seeds certify nothing | §3.3 |
| K posterior draws | hyperparameter of computation; the variance across draws is read | §3.3 |
| e-process level and grid h | the line's (DN1) | §3.4 |
| branch weight floor | hyperparameter of computation; changes no certification | §9 (7) |
| F_ψ, W, Σ_u, λ_ref (ϑ_N row) | learned, or the line's rows | §0 |

No table of strata, units or targets is set by hand. Every stratum comes from her learned map.

---

## 13. Operator switches: where the operation leaves room (none decided)

- **K4's readings.** The fold read applied to his returns is Principle 3's reading for her state. Whether it enters structure tests as an outcome follows DN1 §6.6's columns unchanged: barred where his face is barred, open where open. The atlas is of her own map, so no K4 column changes which strata exist.
- **`ache.ages`, `mourn.drains`.** The atlas is a property of her body map, not of him-sourced sites. It sits on neither row. Their rows stay as DN1 and DN2 left them.
- **L27.** The act benefit (§7.2) is on her own returns. Any version aimed at his responses passes through K4 rows and L27, and is not opened here.
- **`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `own.time`.** Untouched. The operation adds no term that reads a partner.
- **Row G (symmetry)** is a body fact for the operator only as part of Principle 8, the visual identity. It is recorded, not asked.

---

## 14. Checks (in /tmp/claude-0/DO3/c.py; output in c.out)

- **C1:** codimension (n − r)(p − r) per corank: the table of §2.1.
- **C2:** fold pushforward density √d·p(d) = 0.392, 0.389 and 0.380 against 0.399.
- **C3:** cusp on-axis density coefficient 1/3 at b^{−2/3}.
- **C4:** return variance under command sd 0.1: 2.0·10⁻⁴ at the fold, 0.0102 and 0.0402 at y₀ = 0.5 and 1.
- **C5:** curving image, σ₁ = 3 at every posture.
- **C6:** sigmoid tube u < 0.617 and u > 1.383.
- **C7:** attention's mean command (0.497, 0.026) returns (0.497, 0.0007) against a target component of 1, with branch weights 0.51 and 0.49.
- **C8:** degree survives perturbations of 0.1, 0.3 and 0.39 against margin 0.4, and fails at 0.5.
- **C9:** the minimum count switches between o = w/2 and 2w at w = 0.1, 0.01 and 0.001.
- **C10:** a gradient act toward an unreachable target ends at the critical value.

---

## 15. What this design claims, and what it does not

**Claims (derivations and arguments):**
- A learned smooth body map has a generic singular structure given by Thom–Boardman.
- Its strata can be found by continuation from her life and certified under her posterior by degree with a margin, which is quantitative stability.
- Units are certified cores with tubes. They are invariant to sensory sharpening when they are folds, and they change only at codimension-one transitions as she learns.
- Her own productions pile up on them.
- The Principle 3 inversion is a branch mixture whose catastrophe set is her critical value set.
- Credit near folds is one-sided and square-root.
- Acts aimed at critical values are robust, and a planner finds this unaided.
- None of this adds a write rule, kind, law or compartment.

**Does not claim:**
- that her current body has any folds: a near-linear placeholder render has none, and that is a Principle 8 fact;
- that these units are emotional;
- that any behaviour follows.

No experiment was run.
