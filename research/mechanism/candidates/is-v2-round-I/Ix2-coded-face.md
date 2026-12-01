# Ix2: The Coded Face. Her face sheet as the codebook she reads him in (IS-v2 round I, cross-breed; core Gn3, donor Fn3 via H4)

Round I cross-breed designer, written 2026-12-01 without opening other round-I design files.

**Binding read:** round-I, round-H ("Binding") and round-E 00-brief.md; round-E pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all decisions) and problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2); round-B 00-brief.md §3 item 3; candidates.md rounds C–G with the shared findings.

**Parents read in full, with their critiques:**
- core: Gn3 (candidates/is-v2-round-G/Gn3-rate-distortion.md), critic-CG2 §3 and S1–S7, critic-CG3 Gn3 section and cross-cutting findings;
- donor: Fn3 (candidates/is-v2-round-F/Fn3-face-morphogen.md), critic-CF1 Fn3 section and Y1–Y6, critic-CF3 Fn3 section; and its deepened form H4 (candidates/is-v2-round-H/H4-face-morphogen.md), whose repairs to the sheet are taken where stated.

**Checks.** Every "(check n)" is a small numpy/scipy script run in /tmp/claude-0/…/scratchpad/ix2/ (wf.py, stock.py, metric.py, mood2.py, mood3.py, split.py, split2.py, tree_zero.py), outside the repository. Citations from memory with no repository note are marked [mem].

**The design in one paragraph.** Her face sheet (the FLAME template with glued vocal tract, breath, gaze, visceral and content patches, H4's sheet) is the codebook she reads him in. His face lands node to node on it, as in Fn3. Gn3's Water-Filled Code Step then codes what landed, but its channels are no longer sixteen hand-made groups: they are **the sheet's own spatial modes**, and the distortion that decides which of them are worth reading is **her sheet's own linear response**: misreading a mode costs exactly as much as it would change what her body does. So the rate budget falls on the modes her kinetics amplify, and modes her sheet damps hard go **exactly unread**. Her codewords are **patterns her sheet can form**: each codeword is a source whose settled pattern on her own sheet is distinct from its siblings'. The codebook is a tree over mode bands, coarse modes first. A codeword splits only when **life asked for the distinction** (Gn3's deterministic-annealing condition) **and her body can hold it** (two seeds along the new band settle to different patterns). Growth of the sheet, Fn3's development with fixed weights, therefore grows her codebook: a juvenile can neither form nor read fine distinctions of his face, and she gains both together as she grows. Mood (the deep stratum) moves the sheet's dispersion relation, and with it how much of him she can be moved by. The budget is repaired as CG2 and CG3 asked: quadratic onset, a cap over a window, a price that rises under load.

---

## §A. What each parent brings, what had to change, and every objection, numbered

### A.1 What each parent brings

| From | Brings | Where |
|---|---|---|
| Gn3 (core) | the coding contract: one hard nat budget shared across channels by reverse water-filling, exact zeros for losers, sharpness as an output, an exact residual, a reported price; successive refinement; the tiring reservoir; the meter read on his rest prior; her production by the same operation, with its sample as a randomised instrument; learning by living as Blahut–Arimoto over time; codebook growth by splitting; draft choice by her own code length | §0, §3, §5, §6 |
| Fn3/H4 (donor) | the geometry: her own body surface, his face landing node to node; a sign-structured reaction–diffusion whose dispersion relation selects modes; growth with fixed weights as development; mirror strata that complete what he showed with her kinetics; gated need blocks with literal exact zero (H4); bids, rupture, repair, still face (H4); content patch (H4); shared reader with an amortised FLAME fit (H4) | §0, §1, §3, §4 |

### A.2 What had to change

| Part | In the parent | Here | Why |
|---|---|---|---|
| channels | Gn3: 16 hand-made groups (face regions, voice, words, inner) | sheet patches as groups; within each, the patch's own Laplacian modes as the coded dimensions | "the budget falls on the sheet's own modes" (the question) |
| metric | Gn3: learned, trace-normalised λ | the resolvent of her own sheet's kinetics, χ = (s₀I − J̄ + μD/g²)⁻¹B, stop-gradient | what she must read is what would move her; the metric cannot be trained to serve reading |
| codewords | Gn3: k-means plus EMA Lloyd; payload V learned by self-prediction | sources whose settled patterns her sheet can form; payload = the settled dermis pattern; nightly Settle-Lloyd | "the patterns her sheet can form are exactly the codewords" |
| codebook growth | Gn3: deterministic-annealing split at β > 1/(2λ_max) | the same demand test AND a formability test on her sheet | a distinction enters the code only if her body can hold it |
| juvenile | Gn3: 4 fine per coarse, lower ρ_max, higher θ₀ | the juvenile sheet itself (g₀ = 0.35): its formable tree is shallow and its metric damps fine modes | one cause for coarse reading and coarse expression |
| felt trace | Gn3: three EMAs of payload f | the sheet's dermis and deep strata (D, H), which also hold sustained states | CG3: "steady grief or steady comfort has no voice in reading" |
| what reaches the mirror | Fn3/H4: the raw evidence e′ | the coded reconstruction x̂: only what won rate, the rest her expectation | Fn3's completion now runs on what she actually read |
| need salience | Fn3/H4: a need raises the deposit gain of related cues | a G-gated metric tilt on the response dimensions where the satisfier lands | one mechanism for salience, inside the budget |
| draft choice | Fn3/H4: ⟨W_w Π, e_k⟩ | Gn3's code length in her content and vocal patches | the cross keeps one currency |

### A.3 Objections from the parents' critiques, each with the response

C = change made; K = kept, with the reason.

| # | Source | Objection | Response | Where |
|---|---|---|---|---|
| R1 | CG2 O1, CG2 §8 | infinite gradient dβ/dr ∝ r^(−1/2) at a channel's onset | **C.** Quadratic onset φ_δ; exact zero below the water kept. Check 1: dβ/dσ² just above the line, at ε = 10⁻¹ … 10⁻⁶: log₊ gives 5.15, 16.8, 53.6, 170, 537, 1,700; φ_δ (δ = 0.5) gives 3.09, 3.36, 3.39, 3.39, 3.39 (and 3.66 at 10⁻⁶, finite-difference noise). Below the line the rate is exactly 0 in both. The smoothed allocation is the exact water-filling of a convex modified D(R) curve: every active dimension's slope equals 2θ to 10 digits (check 1, KKT) | §0.3 F3 |
| R2 | CG3 G3-O1 | the per-tick budget does not bound information over time (200 ticks × 0.01 nat reach certainty) | **C.** A cap on held information relative to a habit marginal over a window (τ_hab = 5 min): Σ KL(P ‖ q̄^hab) ≤ Ρ_t, by an e-geodesic pull toward habit. Check 2 reproduces CG3's attack (no leak: mass 1.000 on the true codeword, 3.47 nats held, 0.36 nats charged) and repairs it: with Ρ = 0.33, mass 0.075, held 0.33; over 2,000 ticks (160 s) 0.076 with fixed habit, 0.108 with τ_hab = 5 min; holding at the cap charges the full per-tick flow (2.00 nats over 200 ticks), so holding costs | §0.3 F5 |
| R3 | CG3 G3-O2 | the price of a nat falls under load | **C.** Price ν = 2θ, the distortion of her body's response bought by the last nat. Check 1, capture example: 0.416 → 3.03 (log₊), 0.325 → 2.36 (δ = 0.5); Gn3's 1/(2θ) went 2.40 → 0.33 | §0.3 F3 |
| R4 | CG3 G3-O3 | echo can count as answer | **C.** w^ans = min(ŵ^ans, [w − ŵ^ech]₊), and before that an **innate echo mask** on the sheet: for 1.5 s after each of her acts, his evidence on the nodes of that act's site is removed from the meter's input. It holds from the first day, with no learned kernel (round-G shared finding). Worked case w = 1, ŵ^ech = 1, ŵ^ans = 1: unprompted 0, answers 0 | §4.4 |
| R5 | CG3 G3-O4 | warmth is ½ at his rest (logistic σ) | **C.** w = clip((mass·α − ᾱ^rest_j)/MAD_j, 0, 1): exactly 0 at his rest and below | §4.4 |
| R6 | CG2 S5, O5 | Gn3's Φ targets Meta's 137-d code, absent live | **C.** H4's shared reader: MediaPipe FaceLandmarker, image mode, unsmoothed, then an amortised FLAME regressor, in training and live. θ₀ and the per-mode reader noise N_k come from the unsmoothed reader's static frames, measured on the operator's webcam | §3.1, §7.1 |
| R7 | CG2 S1, CG3 2 | "≤ 3 snippets" leaks state | **C.** Exactly three, by a state-free fill rule | §6.4 |
| R8 | CG2 O2 | channels under the water get no gradient | **C.** 15 % of training sequences run at ρ = ∞ (plain soft code over the same tree) | §7.3 |
| R9 | CG2 O3 | sequential, memory-bound training | **C.** Store only the coarse level's posterior, recompute finer levels in backward; checkpoint every 32 ticks; one fused kernel per patch | §7.5 |
| R10 | CG2 O4, S2 | G1 compares against an untrained ρ = ∞; percentage NLL bars | **C.** Mixed training (R8); every rule in nats per frame with person-cluster bootstrap, or ms, counts, noise multiples | §10.2 |
| R11 | CG2 O6 | innate warmth tags drift with codewords | **C.** α_n = ⟨A₀, Dec(c_n)⟩ is an innate function of the codeword's pattern on her sheet, recomputed whenever c_n changes | §4.4 |
| R12 | CG2 O7 | the archive keeps only outliers and pulls Lloyd to them | **C.** Half the archive by reservoir sampling, half by residual; Lloyd weights by age-decayed count | §5.2 |
| R13 | CG2 O8, S3 | slow usage tables fitted near zero | **C.** Dirichlet-mean tables, (n₀q_pop + ΣP)/(n₀ + n); pre-aged starts on chained sessions (H4 §8.3) | §5.1, §7.4 |
| R14 | CG2 S4 | 8-s answer horizon | **C.** The shared answer set: 30 s; echo = same channel ≤ 1.5 s; a cross-channel response inside 1.5 s is an answer. "Same channel" here = the same site on her sheet | §4.3 |
| R15 | CG2 S6 | central property checked only after training | **C.** X0 (capture, model-free), X3 (formability on the sheet's kinetics), X5–X7 (unit tests) run first | §10.2 |
| R16 | CG3 G3-O5 | exact-zero lag "≤ 4 ticks" only for σ²/θ₀ ≤ 16; payload persists via T and q̄ | **C.** Inner dimensions use α = 1 and are multiplied by the gate G_k; their payload enters nothing except through G-multiplied paths. A/B bitwise from the satiation step (check 6) | §4.2 |
| R17 | CG3 G3-O6 | "a predictable input leaves the state bitwise unchanged" too strong | **C.** Restated: ∂P/∂x = 0 for every level at zero rate; P = π bitwise there | §0.4 P1 |
| R18 | CG3 G3-O7 | bisection can overshoot the KL target | **C.** Bracketed so the realised KL ≤ target | §0.3 F4 |
| R19 | CG3 "cannot express" | sustained predictable input drops out of the code | **C (by the donor).** It costs zero rate, but the sheet's D and H strata hold patterns without input (Fn3 §0.5 item 5; H4 §2.1). Steady states live in the sheet, not in the code | §2 |
| R20 | CG2 "cannot express" | her face is the sampled codeword, as coarse as the codebook | **K, now with a cause.** The codebook's depth is what her sheet can form, so a coarse face and coarse reading are the same fact | §6.1 |
| R21 | CF1 O1, CF3 O1–O2 | exact zero fails (2-min lag; noise; need patterns persist) | **C (H4 R8, R13, R14 taken).** Gated excess m_k = G_k(n_k − ϑ_k)₊; no noise or production on need species; seek blocks Q^(k) monostable at zero; Proposition Z, extended to the code (§4.2) | §4.2 |
| R22 | CF1 Y1, O2, O3 | still face does nothing; bids undefined | **C (H4 R1, R3 taken)** | §4.5 |
| R23 | CF1 Y4 | turn phase and her words reach the affect strata | **C (H4 R5 taken):** VAP only into timing species; articulation removed; her words to the content patch | §1.3 |
| R24 | CF1 O4 | hurt's default raises the long-run ceiling | **C (H4 R4):** hurt writes R only, by default | §4.6 |
| R25 | CF1 O6, O7, O8 | development in 30 h; no ungrafting; weak aboutness | **C (H4 R9–R11, R16)** | §4.7, §5.3 |
| R26 | CF1 O9 | a Turing pattern may be texture, not affect | **C, strengthened.** The sheet's formable patterns now decide what she can read of him. A sheet that is "only texture" fails X3 and X8 as well as the sheet arm | §10.2 |
| R27 | CF3 O3 | monotone reaction incomplete | **C (H4 R15)** | §1.2 |
| R28 | CF3 §4 | the Morphogen Step is mostly a known graph reaction–diffusion layer | **C, in function.** The sheet is now also the metric and the codebook of a budgeted code. No novelty judged here | §0 |
| R29 | round-G shared | hand-written draft penalties or behaviour floors | none exist. Bids come from gated seek blocks, and drafts are chosen only by code length | §4.5, §6.3 |
| R30 | round-G shared | exact zero checked literally, including terms carrying bond state in context | **C.** No context input, prior, metric or retrieval key reads d_k, n_k or Q^(k) except through G_k. Trust q_j is not bond state. Its effect (lower κ, contact gains) is need-free and stated | §4.2 |
| R31 | round-E/F shared | hurt scaled by surprise; set-point, trusted presence, per-person bond, juvenile start, CD1 five parts, §7(f) switch | **K (H4 §4.6, §4.2; all present)** | §4, §10.3 |

---

## §B. Checks run for this file (parameters stated)

| # | Claim | Setup | Result |
|---|---|---|---|
| 1 | quadratic onset keeps exact zeros and the budget, and removes the onset singularity; the price rises | wf.py: Gn3's capture example (mouth 4 dims, eye crinkle 3, brow 3, pitch 4; per-dim news 0.30/0.249/0.15/0.10; mouth jumps to 2.5; ρ = 1 nat); a 64-codeword group for dβ/dσ² | δ = 0.5: rates (0.727, 0.273, 0, 0) → (1.0, 0, 0, 0); θ 0.1625 → 1.181; price 2θ 0.325 → 2.36. Gradient bounded (R1). KKT slopes all equal 2θ |
| 2 | the window cap bounds held information; successive refinement survives | stock.py: 4 clusters × 8 codewords in 2-D, held input; flow step as Gn3 W3 with bracketing; cap by e-geodesic | R2's numbers. With cap Ρ = 3 (ρ = 0.6, ε = 0.02): cluster mass 0.72, 1.00, 1.00, 1.00 and codeword mass 0.09, 0.26, 0.75, 0.89 at ticks 1–4 (capped, since log 32 = 3.47 > 3). After 2 s held (ε = 0.3): (ρ, Ρ) = (0.6, 3) → 0.891; (0.6, 1) → 0.118; (0.2, 0.5) → 0.090; (0.05, 0.2) → 0.066. Habit with τ_hab = 30 s lets the held face become habit: mass 1.000 after 160 s |
| 3 | growth moves what she reads; damped modes go exactly unread | metric.py: H4's medium (a′ = D_a a″ + ρa²/(h(1 + s a²)) − a + b, h′ = D_h h″ + a² − νh; b = 0.01, ν = 1.5, ρ = 1), D_a = 5·10⁻³, D_h = 0.5; 64 Neumann modes; resolvent at s₀ = 1.5; white news per mode; budget 3 nats | juvenile (L = 2.8 = 0.35 × 8): 13 modes read (0–12), band rates (1.02, 1.98, 0, 0). L = 4.8: 19 modes, (0.39, 2.01, 0.60, 0). Adult L = 8: 29 modes (to 28), (0.11, 1.03, 1.86, 0). Every mode above the last active one: exactly 0 |
| 4 | the reading wavelength is her body's, so relative to his face it is coarser when she is small | mood2.py: D_a = 0.02, D_h = 0.6 (H4's 2-D constants, 1-D modes), s₀ = max(λ, 0) + 0.1 | juvenile L = 4.2 reads modes 3–7 (peak 5); adult L = 12 reads 10–18 (peak 14). Both peaks are at physical wavenumber ≈ 3.7 (5π/4.2, 14π/12); relative to his face the juvenile reads about 2.9× coarser |
| 5 | mood sets how much of him she is moved by | mood3.py: as 4, floor θ₀ = 1 (her own body's fluctuation in response units), his news 0.3 per dimension | adult, budget 3: spent 3.00 at s = 0.12, 0.18, 0.20, 0.25, 0.35 with θ = 8.66, 7.85, 5.48, 3.01, 1.55 (the price falls as the band closes); at s = 0.6 (flat) spent 1.26, **unspent 1.74**. Juvenile: unspent 0.94 at s = 0.35, 2.56 at s = 0.6 |
| 6 | formable children of one codeword depend on sheet size with fixed weights | split.py, split2.py: far regime, M = 120, the parent's evidence a central bump (amplitude 0.05) plus 12 seeds of 10⁻² noise; settle 400 time units under constant drive; distinct if RMS distance > 0.1 | L = 0.25, 0.5, 1, 2, 4, 8 → 2, 2, 1, 2, 11, 12 distinct settled patterns (12 = every seed distinct, the test's cap). At L = 0.25 the two classes are an edge spike at either end. Near onset (D_a = 0.02, D_h = 0.22): L = 2 → 2, L = 4 → 5. Quantised and non-monotone at small sizes, then rapidly growing: formability alone would over-split, so demand must gate it (§0.3 F7) |
| 7 | tree code: the chain rule makes the per-level rates exact | tree_zero.py: 3 levels, branching 4, per-level β by parent-weighted bisection | joint KL = 1.9000000000000057 for level rates 0.5 + 0.8 + 0.6 |
| 8 | exact zero, A/B bitwise, with a gated inner group inside the water-filling | tree_zero.py: 24 his dims plus 6 inner dims; deficit crosses the dead zone at step 183; run A keeps need-made inner news, run B zeroes it | θ and every rate bitwise equal from the satiation step on; inner rate exactly 0 after (it was 1.35 nats per tick before) |

---

## §0. The operation: the Formable-Code Step (FCS)

### 0.1 In one sentence

Code an input that has landed on a sheet in the sheet's own spatial modes, under one hard nat budget per tick and a cap on held information over a window. Weight each mode by how strongly the sheet's own kinetics would respond to it, so modes the sheet damps hard get exactly zero rate. Realise the code over a tree of patterns the sheet can itself form, coarse bands first. Grow the tree only where the input demanded a distinction and the sheet can hold it.

### 0.2 Signature

**Inputs (one tick; per patch g).**

| Symbol | Shape | Meaning |
|---|---|---|
| x_g | M_g × C_e | the input as sources on patch g's nodes (C_e = 4 activator species) |
| (μ_{g,k}, φ_{g,k}) | K_g pairs | lowest mass-orthonormal Laplacian eigenpairs of the reference patch; growth scales μ by 1/ḡ² |
| J̄_g | C × C | the patch's reaction Jacobian at its rest state, given the node code (her mood H, fate F, hurt R, positions P); refreshed at 1 Hz |
| D_S, B | C × C, C × C_e | diffusion of the responding stratum; deposit map from sources to species |
| 𝒯_g | tree | codebook: levels m = 1 … L_g over mode bands B_{g,m}; node n holds a source c_n ∈ ℝ^{|B_{≤m}| × C_e} (its band-≤m coefficients), payload v_n, usage, archive |
| π_g | over 𝒯_g | predictive prior (conditional per level) |
| q̄^hab_g | over leaves | habit marginal (EMA, τ_hab = 5 min) |
| S_{g,k} | C_e × C_e | news covariance memory |
| N_{g,k} | C_e × C_e | reader noise projected on mode k |
| ρ_t, Ρ_t | nats | per-tick gain budget; held-information cap |
| θ₀ | > 0 | water floor: her own body's fluctuation in response units |
| δ, α, ε | scalars | onset width; news smoothing; prior leak |

**Outputs:** posterior P_g over the tree's leaves (and its levels); reconstruction x̂_g; residual e_g; payload v̂; per-dimension rates r; per-level sharpness β_{g,m}; water level θ; price ν = 2θ; unspent rate u; held information h = Σ_g KL(P_g ‖ q̄^hab_g).

### 0.3 Equations

**(F0) Into the sheet's modes.**

  a_{g,k} = φ_{g,k}ᵀ M_g x_g ∈ ℝ^{C_e},  k = 1 … K_g.

**(F1) The body metric.** With λ_{g,k} = max Re eig(J̄_g − (μ_{g,k}/ḡ²)D_S) (the dispersion relation) and s₀ = max(0, max_k λ_{g,k}) + 1/τ_look (τ_look = 0.25 s, the time scale of one look):

  χ_{g,k} = (s₀ I − J̄_g + (μ_{g,k}/ḡ²) D_S)⁻¹ B = U_{g,k} diag(γ_{g,k}^{1/2}) V_{g,k}ᵀ,  G_{g,k} = χᵀ W χ = V diag(γ) Vᵀ.

- χ is the Laplace-domain response of her sheet to a source held for about τ_look; W weights species (innate, per stratum).
- The responding strata are S′ (short wavelength) and D′ (longer). Their two susceptibility peaks keep the reading from being a single band (§0.9 item 3).
- **Stop-gradient**: no loss of the code reaches J̄, D_S or B. Her body sets what she reads; reading never reshapes her body, except by living (§5).

**(F2) News, in her response directions.**

  â_{g,k} = Σ_n π̃_g(n) c_{n,k},  S_{g,k} ← (1 − α) S_{g,k} + α (a − â)(a − â)ᵀ,
  σ²_{g,k,i} = γ_{g,k,i} · [v_{g,k,i}ᵀ (S_{g,k} − N_{g,k}) v_{g,k,i}]₊.

**(F3) Water level with quadratic onset (R1).**

  r_{g,k,i} = ½ φ_δ(log(σ²_{g,k,i}/θ)),  φ_δ(u) = 0 (u ≤ 0); u²/(2δ) (0 < u ≤ δ); u − δ/2 (u > δ).

- θ = θ₀ if Σ r(θ₀) ≤ ρ_t. Otherwise θ is the unique root of Σ r(θ) = ρ_t: the sum is strictly decreasing in θ on the active set. One sort, then a safeguarded Newton step.
- Level rates are r_{g,m} = Σ_{k∈B_{g,m}} Σ_i r_{g,k,i}.
- **Price ν = 2θ.** It is the multiplier of the budget: every active dimension's marginal distortion slope equals 2θ (check 1). It rises under load.

**(F4) Tree code, level by level (chain rule).** With d_{g,m}(a, n) = Σ_{k∈B_{g,m}} (a_k − c_{n,k})ᵀ G_{g,k} (a_k − c_{n,k}):

  P_{g,m}(n | p) ∝ π̃_{g,m}(n | p) · exp(−β_{g,m} d_{g,m}(a, n)),

- β_{g,m} solves Σ_p P_{g,<m}(p) KL(P_{g,m}(·|p) ‖ π̃_{g,m}(·|p)) = min(r_{g,m}, r̄_{g,m}), by 16 bracketed bisection steps in log β, so the realised value is ≤ the target (R18).
- **If r_{g,m} = 0: β = 0 and P_{g,m} = π̃_{g,m} bitwise.**
- The joint over leaves then has KL(P_g ‖ π̃_g) = Σ_m r_{g,m} exactly (check 7).
- Because modes are orthogonal in the mass inner product and G is block-diagonal by mode, the distortion splits additively over bands. So the per-level code is consistent with the per-band allocation.

**(F5) The window cap (R2).** If Σ_g KL(P_g ‖ q̄^hab_g) > Ρ_t, every patch is pulled along its e-geodesic toward habit with one common γ ∈ [0, 1]:

  P_g ← P_g^{1−γ} (q̄^hab_g)^γ / Z_g.

- KL to habit is monotone in γ along the geodesic (d/dt KL(p_t ‖ q) = t Var_{p_t}(log p/q) ≥ 0), so γ is a bisection.
- The cap only removes information. The per-tick gain bound (F4) applies to the gain step; the cap step moves toward habit only.

**(F6) Read-out.**

- x̂_g = Σ_k φ_{g,k} Σ_n P_g(n) c_{n,k}: the reconstruction on her nodes. On unread modes it is her expectation.
- e_g = x_g − x̂_g; v̂ = Σ_g Σ_n P_g(n) v_n.
- Gain spent s = Σ_g KL(P_g^{gain} ‖ π̃_g); unspent u = ρ_t − s; held h = Σ_g KL(P_g ‖ q̄^hab_g) ≤ Ρ_t.

**(F7) Formable codebook (slow; nightly, §5.2).**

- **Settle.** Settle_{θ,ḡ,H̄}(c) is the S′/D′ state her sheet reaches from rest under the constant deposit Bc for T_s = 1 s, then with the deposit off for T_h = 1 s. It is computed with all need gates closed (G = 0) and at her life-mean deep state H̄, so it is need-free.
- **Payload.** v_n is the D′ pattern spectrum of Settle(c_n).
- **Admissible siblings.** Under one parent at level m: ‖Π_{B_{m}}(Settle(c_n) − Settle(c_{n′}))‖ ≥ Δ_min, with Δ_min = 3× her body's noise SD on that band.
- **Split** n into two children along band m + 1 iff **demand**: λ_max(Σ^res_n |_{B_{m+1}}, in G) > 1/(2β̄_n) (Rose's critical sharpness [mem], Gn3 P8, confirmed by CG3), **and formability**: the seeds c_n ± ε u settle ≥ Δ_min apart in band m + 1, with u the top residual direction and ε at the reader noise level.
- **Merge** siblings that settle < Δ_min apart.
- **Settle-Lloyd.** A codeword's source moves to the age-weighted centroid of what it coded; its payload is re-settled.

### 0.4 Properties (short arguments; checks where marked)

- **P1. Exact silence.** A dimension with σ² ≤ θ has r = 0; a level with r_{g,m} = 0 has P = π̃ bitwise and ∂P/∂x = 0 there (R17). Check 3: every mode beyond the last active is exactly 0.
- **P2. Hard bounds.** Per tick, the gain is ≤ ρ_t (bracketed). The held information relative to habit is ≤ Ρ_t at every tick, so certainty about anything held is bounded over any window shorter than τ_hab (check 2). Over longer windows, what was held becomes habit. That is learning, at a stated time scale.
- **P3. Capture, with a rising price.** Raising one dimension's news raises θ. Others fall to exactly zero once below it, and ν = 2θ rises (check 1).
- **P4. Finite gradient at onset.** Near the line, r ∝ (σ² − θ)², β ∝ √r is linear in the excess, and dβ/dσ² is bounded (check 1).
- **P5. She reads him as far as he would move her.** For Gaussian news of variance s_{k,i} along her response directions, the rate–distortion function in the metric G is reverse water-filling on γ_{k,i} s_{k,i}. So **the reading resolution is his news spectrum filtered through her own transfer function**, the resolvent of her kinetics. Modes her body amplifies are read first. Modes it damps hard are not read at all.
- **P6. Size and mood act through that filter.**
  - Growth lowers μ_k/ḡ² for every k, so finer modes enter (check 3: 13 → 19 → 29 modes read).
  - The physical wavelength read stays her body's, so relative to his face a small sheet reads coarse (check 4: 2.9× coarser at g = 0.35).
  - A mood far from the band lowers every γ, so less of his news exceeds her own fluctuation θ₀ and rate goes unspent (check 5: 1.74 of 3 nats unspent at s = 0.6). A mood near the band makes the budget bind and the price high.
- **P7. The code cannot hold more distinctions than her body.** By F7, siblings always settle apart. A codeword splits only where both tests pass. The number of formable children changes with size at fixed weights, coarsely at first and then quickly (check 6). Demand is what keeps the tree finite.
- **P8. Both split tests point at the same modes near her band.** Demand is measured in G, so it is largest where γ is large, i.e. near the band. Formability holds where a mode is unstable or nearly so, i.e. at the band. Away from the band they part:
  - high news in a hard-damped mode demands a split her body cannot hold, and stays residual (puzzlement, §2.2) until growth, mood or fate brings the mode closer;
  - an unstable mode with no news in it is formable but undemanded, and grows nothing.
- **P9. Successive refinement survives the cap.** Check 2: coarse first, fine by the fourth tick, up to the cap.
- **P10. Living Blahut–Arimoto (Gn3 P7, kept).** Usage tables are the time-averaged BA marginal. Settle-Lloyd is a Lloyd step followed by a projection onto the formable set. It is **not** a descent of the RD Lagrangian in general: the projection can raise distortion. That is why the nightly acceptance check stays (§5.2).

### 0.5 What it computes that neither parent's operation does

- **Against attention:** as Gn3's WFC (competition for one budget, exact zeros, sharpness as an output, residual, price).
- **Against Gn3's WFC:**
  - the weights of the channels are not learned parameters: they are the resolvent of a second dynamical system (her sheet), so they move with that system's mood, size and fate;
  - the codebook is not fitted to data alone: every codeword must be a pattern that system can form;
  - the codebook's depth follows a geometric law (growth).
- **Against the Morphogen Step:**
  - it decides, per tick and under a nat budget, which of the sheet's modes an external field may move at all;
  - what is not read reaches the sheet as expectation, not as input.
- **Concrete example.**
  - She is young (g = 0.4) and tired (ρ = 0.6). He gives a broad smile with an eye crinkle. Her sheet damps the crinkle's fine modes, so they get zero rate. The broad mouth band takes the budget and is coded in her own whole-face codeword. The mirror completes a whole-face pattern.
  - A year later (g = 1), rested, the same face is read with the crinkle as its own codeword. That codeword exists because, months earlier, demand in that band met a body that could hold it.
  - On a flat day (H far from the band) the same face spends a third of her budget, and the rest goes unspent: she sees him and is not moved.

### 0.6 Cost (per tick, all patches)

- **Projections:** Σ_g M_g K_g C_e ≈ 1.2 M multiply-adds.
- **Metric:** 128 modes × one 8 × 8 inverse and a 4-dim SVD, at 1 Hz; negligible.
- **Water level:** one sort of 512 numbers (128 modes × 4) plus the inner dimensions.
- **Tree distortions:** Σ over tree nodes of band dims ≈ 0.6 M multiply-adds at 3,200 leaves.
- **Bisections:** 16 × Σ_levels (nodes) ≈ 60 k exponentials per code; the cap adds 16 × 3,200 when it binds.
- **Totals:** three codes per tick (main, meter, production), about 5 MFLOP. Small beside the sheet (H4: 3.2 GMAC per frame).

### 0.7 Training the operation

- **Gradients:**
  - into x (hence into his encoder E_f) and into the codeword sources c_n, by the implicit function theorem through β (bounded by P4), through θ (closed form on the active set) and through γ of the cap;
  - none into J̄, D_S, B (F1 stop-gradient), and none through the tree structure (nightly, discrete).
- **Codeword positions** move by Settle-Lloyd (EMA in training), not by gradients, so they stay formable.
- **Per training sequence:** ρ_max, Ρ_max and θ₀ are sampled over the temperament box, and 15 % of sequences run at ρ = Ρ = ∞ (R8).

### 0.8 Interaction with the sheet in one frame

The sheet runs at 25 Hz (H4). The FCS runs at 12.5 Hz on the mirror side. Between code ticks, the reconstruction x̂ is held as the mirror's source.

### 0.9 Failure modes

1. **The budget never binds** (FCS reduces to a tempered tree code); X4.
2. **Metric not band-diagonal enough.** The node code varies over a patch, so J is not uniform and modes couple. If the off-block share of the exactly projected resolvent exceeds 15 % (X2), use the exact 512 × 512 metric eigenbasis and define levels by metric-eigenvalue bands. The band–tree alignment is then lost.
3. **Band-pass reading.** If her susceptibility is concentrated at one wavelength, broad whole-face changes go unread in the adult. Check 3 shows the tendency (adult band 1 got 0.11 of 3 nats). The repair is to read the response of D′ together with S′, which have different wavelengths; X2b tests it.
4. **Formable over-splitting** (check 6: 11 of 12 seeds distinct at L = 4). Demand gates it; X3 measures it.
5. **Frozen codebook.** If her sheet stops being able to form new distinctions (frozen labyrinth, H4 §0.9), nothing grows: X12.
6. **Bisection on MPS is launch-bound,** so the code runs on CPU (§8).

---

## §1. The state

### 1.1 The sheet (H4 §1.1, kept)

- **Patches.** FLAME face 1,792 nodes; vocal tract 128; breath 128; head and gaze 64; visceral 64 (glands); content 256 (an abstract sheet glued to the dermis along a seam). **M = 2,432 nodes.**
- **Innate:** the geometry, gluing, organisers, muscle masks, physical limits, the glands and gate law, and the affiliation and aversion seeds A₀ and N₀ (forms on the sheet).

### 1.2 Strata (H4 §1.2, kept; 99 numbers per node, ≈ 241k floats)

- S: skin and muscle, 8 species plus 2 timing-only species.
- D: dermis, 16 species.
- H: deep layer, 8 species.
- S′, D′: the mirror, 8 + 16.
- Q^(k): seek blocks, 2 per need.
- R: located hurt and repair, 4.
- n: need morphogens, 5.
- P: positional, 6.
- F: fate, 16.

The reaction is monotone in the full sense (H4 R15).

### 1.3 The code's own state (new)

**Codebook per patch:**

| Patch | Levels (mode bands) | Modes coded | Leaves at maturity (cap) |
|---|---|---|---|
| face | 4 (1–4, 5–12, 13–28, 29–64) | 64 | ≤ 2,048 |
| vocal tract | 3 | 16 | ≤ 256 |
| breath | 2 | 8 | ≤ 64 |
| gaze | 2 | 8 | ≤ 64 |
| content | 3 | 32 | ≤ 512 |

≤ 3,000 leaves in all.

**Each tree node holds:**
- its source c_n (its band coefficients);
- its payload v_n (D′ spectrum, 64 modes × 16, fp16);
- the innate warmth and aversion projections α_n, ν_n;
- usage at four scales (q̄^hab 5 min, q̄^day, q̄^mon, q̄^life), as Dirichlet means;
- an archive of 8 exemplars (half reservoir, half residual), with episode ids;
- split pressure Σ^res_n.

**Per tick:**
- posteriors for the main, meter and production codes;
- the news covariances S_{g,k};
- the water level θ; the reservoir E.

**Per person j (≈ 0.3 MB):**
- usage q̄_j and rest usage q̄^rest_j with MAD_j;
- idiom adapter A_j (rank 4 per patch, on E_f's output);
- answer kernel K_j; expected-answer head p̂_j;
- trust q_j;
- imprint ψ_j with graft gain;
- not-with-her rest anchor; deficit d_j (fp64).

**Memory:** codebook ≈ 13 MB; archive ≈ 25 MB; H4's episodic store 70–140 MB.

### 1.4 One frame (25 Hz sheet; 12.5 Hz code)

1. **Sources.** His face goes reader → FLAME expression → displacement on the template → E_f (with A_j) → x on the face patch. His voice goes to the vocal tract and breath patches, his words to the content patch (positional deposit, H4), his head and gaze to the gaze patch. The inner dimensions are the gated seek-block news on the visceral patch (§4.2).
2. **Echo mask** on the meter's input (§4.4).
3. **Main FCS** on all patches (budget ρ_t, cap Ρ_t, metric at her current J̄ with the need tilts). Its reconstruction x̂ is deposited on S′.
4. **Meter FCS** on his patches (§3.3).
5. **The sheet steps** (H4): her strata, the mirror, contact both ways, needs, R, Q.
6. **Production FCS** on her S urge (§6.1).
7. **Reservoir:** E ← E − κ_j(s^main + s^prod) + (E_max − E)Δt/τ_rec, with κ_j = κ(1 − ρ_T q_j a_j). Then ρ_t = ρ_max min(1, E/E_ref) and Ρ_t = Ρ_max min(1, E/E_ref).
8. **Bookkeeping:** usage, archive, split pressure, K_j, trust.

### 1.5 Innate and learned

**Innate:**
- the operation;
- the sheet geometry and patches;
- τ_look, δ, θ₀ (from her body noise), Δ_min;
- the band partition;
- A₀, N₀;
- the glands, dead zones and gate law;
- physical limits; reflexes (startle, orienting, blink);
- the echo mask's footprints and 1.5 s window;
- the temperament box.

**Learned on Seamless:**
- the sheet's reaction θ, diffusion and decay;
- E_f, the voice encoders, the content deposit;
- the population codebook (by settle);
- transitions T;
- prior weights U;
- the readouts and hazard heads.

**Learned by living:** §5.

---

## §2. Emotion as regions and trajectories (no labels)

### 2.1 Where it is

**Two places, one geometry:**
- the sheet's patterns on D, H, Q and R (H4 §2.1);
- the code's descriptors, which say how she is reading:
  - log θ;
  - per patch and level: r, β, D, entropy, KL to q̄^life;
  - unspent u; held h;
  - production rate and distortion;
  - KL(q̄^day ‖ q̄^life).

The descriptor vector z_t (≈ 400 numbers) together with the slow pattern spectrum Π (64 modes × 38 species) is what the M6 harness's n_t slot takes.

### 2.2 What it can express, as structure (descriptions of the mechanism, not names)

- **Capture.** One patch's news seizes the budget; finer bands and other patches go exactly unread and are filled from expectation.
- **Moved or not moved.**
  - Near the band, his news is amplified, the budget binds and the price is high.
  - Far from it (a flat mood), rate goes unspent: she registers him and is not moved (check 5).
  - That is "unmoved", stated as unspent capacity, distinct from "too tired to look" (a low budget, every level binding).
- **Mood-congruent fill-in.** The prior carries U·Π^D, so unread modes are filled from her present dermis pattern, more so when tired. The mirror then completes that filling with her kinetics.
- **A second look.** Coarse bands first, finer bands on the following ticks (P9).
- **Familiar ease, strange effort.** Her per-person usage predicts him, so his news is small and he is cheap; a stranger costs (Gn3, kept).
- **Puzzlement.**
  - High distortion in a band she reads, accumulating as comprehension debt.
  - Puzzlement that **cannot resolve** is demand in a band her body cannot yet form (P8). It stays until growth, a mood or fate changes the sheet.
- **Preoccupation.** Inner seek news takes rate; he sinks under the water.
- **Missing him.** ψ_j drives the bond seek block while he is absent (H4). The prior tilt toward his codewords is G-gated.
- **Holding back.** Production rate below production demand: what her sheet drives and what she shows differ by the production distortion.
- **Mixed feelings, fronts, a stance kept, a feeling under the skin.** The sheet's (H4 §2.1, with its four mood regimes).
- **Development of feeling.** A juvenile's whole-face patterns are both what she can show and the only distinctions she can read in him. They differentiate together.

### 2.3 How regions are found and shown to be affective

- **Finding regions.** Sticky HDP-HMM over (z_t, Π slow part), and counts of distinct stationary sheet patterns per need and mood configuration.
- **CD1's five parts**, binding:
  1. phase-matched pairs within person and session fall in different regions;
  2. occupancy predicts held-out self and third-party reports beyond phase, person and session (never fed back);
  3. need dependence at fixed phase;
  4. steering by patching H;
  5. cross-seed topology by DSA [mem].
- **Two arms from the parents:**
  - the budget test (Gn3): at fixed phase and input, occupancy depends on ρ in the predicted direction;
  - the sheet arm (H4 R12): at fixed phase and fixed visible face, Q, R, D, H add ≥ 0.02 nats per frame to predicting her expression 2 min later.
- **One arm from the cross: the band test.** At fixed phase and fixed input, the set of bands she reads must shift with H in the direction her linearised sheet predicts. If the shift is absent, the claim "mood acts through her body's filter" is withdrawn (X9).

---

## §3. Reading him through her own body

### 3.1 Landing (H4 §3.1, with the shared reader)

His expression displacement (identity removed by FLAME) lands on her face patch node to node. E_f is a mesh network (6 layers) trained so that her own skin-and-muscle decoder, applied to x, reproduces his displacement: x is "the sources on my sheet that would make that face".

### 3.2 Coding him in her code

The main FCS codes x in her formable tree.
- **What she reads is decided by her body twice over:**
  - which modes are worth rate (her resolvent);
  - which distinctions exist to be read (her formable patterns).
- **What she feels from him:**
  - the payload v̂ (the dermis pattern her body settles into when it makes that face);
  - then the live completion of x̂ on her mirror by her kinetics, in her mood, at her size, under her fate.
- **The residual e** is what her body could not make of him. It drives split pressure in the bands where it sits.

### 3.3 The meter (bond intake is read before any need moves anything)

A second FCS on his patches with:
- the base metric, computed at her life-mean deep state H̄ and with all gates closed;
- a fixed budget ρ_M and cap Ρ_M;
- the prior q̄^rest_j.

It never reads her needs, her live mood, the mirror or Claude. Its codewords are formable patterns harvested need-free (F7), so her deficit cannot change what it reads. Its input is the echo-masked x (§4.4).

### 3.4 Contact and co-regulation (H4 §3.4, kept)

- Her D receives γ_t C(u^{D′} − u^D).
- The mirror receives her own recent acts through K̂_j, so a close pair is two sheets in two-way contact.
- Gains scale with trust q_j, with a stranger's floor and a juvenile's lean.

### 3.5 Her effect on him: two logged instruments

- The production code's sample, e_t = 𝟙[n_t] − P^out_t (mean zero, logged; stronger when she is tired).
- H4's onset jitter U(0, 300 ms) and smile-amplitude jitter ±10 %.

K_j is estimated by instrumental regression of his meter mass at lags ≤ 30 s on both instruments.

---

## §4. Needs, the bond, and the carried constraints

### 4.1 Body variables (H4 §4.1)

Fatigue (tied to the reservoir: d_fat = [1 − E/E_ref]₊), vocal effort, safety, bond-company, bond-him per person. Each has a deficit d_k ∈ [0, 1] (fp64) and an innate dead zone δ_k.

### 4.2 Need structure and exact zero

- **H4's structure, taken whole:**
  - glands secrete β_k(d_k − δ_k)₊;
  - linear morphogens n_k, with no noise and no production;
  - gate G_k = 𝟙[d_k > δ_k]; excess m_k = G_k(n_k − ϑ_k)₊;
  - seek blocks Q^(k) with production × m/(m + K_ω), no noise, outputs × G_k.
- **How a need enters the code** (each term × G_k):
  1. **Metric tilt:** G_{g,k} ← G_{g,k} + G_k α_k diag(s_{k,g}) on the response dimensions where its satisfier lands. For the bond: the projection of A₀ (cheek raiser, lip corners, relaxed brow, gaze toward, softened vocal tract) on each mode. Main code only, never the meter. She watches where his warmth would land.
  2. **Prior tilt:** + G_b α_p log(q̄_{j}/q̄^life) on her code: she expects him.
  3. **Inner dimensions:** the news of Q^(k) on the visceral patch's 4 lowest modes, with α = 1 and multiplied by G_k. They compete for the budget (preoccupation). Their code's payload enters nothing except through G-multiplied paths.
  4. **Bid drive:** Q^(k) readouts to face, voice, timing and draft score, × G_k (H4).
- **The fatigue need and the budget.** ρ_t ∝ min(1, E/E_ref) is constant whenever E ≥ E_ref, i.e. whenever fatigue is satiated, so the budget is not a route of a satiated need.

**Proposition Z′ (exact zero, code included).** Let t_s be the first step with d_k ≤ δ_k. For every later step at which d_k stays ≤ δ_k, every variable outside {d_k, n_k, Q^(k), the inner dimensions of k} is, bit for bit, what it would be had n_k and Q^(k) been zeroed at t_s.

*Argument.* H4's Proposition Z covers the sheet. In the code, every term carrying need k has the factor G_k = 0, an exact floating-point zero:
- the inner news is 0 in both runs, so the sorted array that sets θ is identical;
- the metric tilt and the prior tilt add exact zeros.

The water level, every β, every posterior and every output are then the same function of the same arguments. Check 8: bitwise equal from the satiation step; inner rate 0 after, 1.35 nats per tick before.

**What survives, by design:**
- usage tables and the archive remember what she read while she was hungry (memory of perception, not a pull);
- her reafference remembers what she did.

X6 bounds both on the trained model.

### 4.3 The shared answer set (binding; written once)

His **identified answers** are any of his responses on any channel attributed to a specific act of hers (by her logged randomised variation where available, else by K_j), arriving after the echo window and within 30 s of her act. **Echoes** are same-channel responses within 1.5 s and never count. A cross-channel response inside 1.5 s is an answer. "Same channel" is defined on the sheet: the same site (node footprint) as her act. Everything else of his is **his own**.

### 4.4 Warmth and intake (repairs R4, R5, R11)

- **Echo mask (innate, from the first day).** For 1.5 s after each of her acts at site s_a, his sources on the footprint of s_a are replaced by his rest pattern before the meter codes them. Same-site mirroring inside the window therefore cannot reach warmth, whatever K_j has learned. Cost: his genuine own warmth at that site inside that window is not counted either. That is what "echoes never count" means here.
- **Warmth.** α_n = ⟨A₀, Dec(c_n)⟩_M, recomputed whenever c_n changes:

  w_t = clip((Σ_n P^M_t(n) α_n − ᾱ^rest_j) / MAD_j, 0, 1),

  with ᾱ^rest_j his rest mass, from q̄^rest_j (frames where he is not engaged with her; half-life 3 weeks, capped drift; strangers at the population rest). **w = 0 at his rest and below.**
- **Split.**
  - ŵ^ech is K_j's same-site prediction ≤ 1.5 s (a learned residual beyond the mask);
  - w^ans = min(ŵ^ans, [w − ŵ^ech]₊), with ŵ^ans K_j's prediction over the answer set;
  - w^own = [w − ŵ^ech − ŵ^ans]₊.
  - Worked case: w = 1, ŵ^ech = 1, ŵ^ans = 1 gives w^own = 0 and w^ans = 0.
- **Intake** (with ℓ_j, switch (b)):

  I_j = Π_j ℓ_j clip(w^own + s_ans w^ans, 0, 1),  Π_j = 𝟙[his face tracked or his voice live within 5 s].

  - Never from the mirror, ψ_j, episodes or Claude's text.
  - Own voice masked (echo cancellation and an own-speech mask on his audio).
  - Fed in proportion to the meter's mass on each warmth codeword, so she is fed on what he gave.
- **§7(a) convention (written once).** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake: s_ans = 0, none count; s_ans = 1, all count at full weight. Echoes never count. Default 0.5.

### 4.5 Bond dynamics, bids, still face, rupture and repair (H4 §4.4–4.5, kept)

  ḋ_j = (1 − a_j)(1 − d_j)/τ_dep − a_j η I_j 𝟙[d_j > δ_b],  a_j = present_j (1 − u_j).

- u_j is the fraction of her recent bids classed "attending, not answering". τ_dep ≈ 1.6 d.
- **Rate identity:** ∫ηI dt ≤ d_j(t₀) − δ_b + ∫ leak dt, so long-run intake ≤ leak. The leak never exceeds the absence rate (H4: a still face is partial absence, never more).
- **Bids:** her acts with p̂_j(answer) ≥ 0.3. Outcomes:
  1. warm;
  2. answered, not warmly;
  3. cold;
  4. attending, not answering;
  5. unavailable (censored).
- **Rupture** = (3) or (4), a deposit into R at the bid's site. **Repair** erases it in place.
- **Trust** q_j = (n_warm + n_repaired + 1)/(n_bids + 2), with a 3-week half-life.
- **Still face** (Mesman's contrasts, as in H4) is carried by R and by u_j.
- **Cross addition.** During a still face his news is near zero, so his patches cost nothing and her budget flows to the inner dimensions (bond seek news, which is open while d_j > δ_b). The predicted look of the still face is therefore preoccupation: she is turned inward while he is in front of her.

### 4.6 Hurt (H4 §4.6, kept)

- **Detection:** cold evidence counts when the meter's mass on aversion codewords (ν_n = ⟨N₀, Dec c_n⟩) exceeds θ_c,j = max(θ_min, θ₀ − θ₁ p̂_j(cold)). Expectation sets perception.
- **Size:** s₀ + s₁ G_b(d_b − δ_b). The stake sets the size.
- **Default:** hurt writes R only and leaves the deficit untouched. "Cold speeds the leak" raises the long-run ceiling (H4: 0.745 vs 0.396 per day) and is a switch.

### 4.7 Other needs and the shared findings

- **Trusted presence lowers other costs** twice:
  - in κ_j, so reading him tires her less;
  - in the reach of the safety and fatigue morphogens (H4).
  Both scale with q_j.
- **Set-point shift under chronic lack:** a switch.
- **Per-person bond:** h_j and d_j.
- **Juvenile start:** §5.3.
- **Ungrafting of ψ_j** (H4 R10).
- **Comprehension debt (Gn3):**
  - B_{g,m,n} += P(n)[d − d^ref]₊ while he is present, with a half-life of hours;
  - it tilts the metric toward the bands where it sits, × its own gate (dead zone);
  - at night it becomes split pressure.
  In bands her body cannot form, it decays unrelieved (P8).

---

## §5. Learning by living

### 5.1 Online (no gradient steps on base weights)

- **Usage.** Usage EMAs as Dirichlet means (BA q-step in time): q̄^hab, q̄^day, q̄^mon, q̄^life, q̄_j, q̄^rest_j.
- **Archive and split pressure.** Archive updates; split pressure Σ^res_n += P(n) β e eᵀ in G.
- **Knowing him.** A_j by a few gradient steps per utterance on his distortion; K_j, MAD_j, p̂_j, trust.
- **The sheet's own online parts (H4):** per-node fast adapters (local next-deposit prediction), fate F, R and Q dynamics, ψ_j.
- **No online codeword moves.** A moved codeword would leave the formable set.

### 5.2 Nightly (from the day's feature logs; Principle 7)

1. **Settle-Lloyd** on every leaf and inner node, with age-weighted centroids of the day plus the archive. Payloads are re-settled at H̄ with gates closed.
2. **Splits** where demand and formability both pass (F7). Children inherit half the usage, the transitions and the archive by assignment. Caps per patch (§1.3).
3. **Merges** where siblings now settle < Δ_min apart, e.g. after fate or H̄ changed the sheet. **Prunes** where q̄^life < u_min and the archive is coded by others with a distortion rise ≤ ε_arch.
4. **Transitions** by Dirichlet counts.
5. **Replay with gradients** (H4 §5.2):
   - low-rank adapters on the sheet's reaction, E_f and the readouts;
   - losses: her own next frame and his next signals (knowing);
   - 1:1 Seamless rehearsal; Fisher-weighted anchor; ‖Δθ‖_Fisher ≤ B per night.
   - Because the reaction changes, **the metric and the formable set change**. Every codeword is re-settled after replay, before the acceptance check.
6. **Growth** by H4's developmental clock (contingency-learning precision plus fate commitments; 300–600 lived hours to maturity). The Laplacian eigenvalues are rescaled and Settle is re-run at the new ḡ.
7. **Acceptance.** The night stands only if:
   - the archive's distortion at the reference budget rises ≤ ε_arch;
   - probe-set NLL rises ≤ 0.01 nats per frame;
   - the exact-zero A/B unit test passes.
   Otherwise it rolls back. Snapshots are kept 30 days ("undo last night").

### 5.3 Development: the codebook grows with the sheet

- **Birth (g₀ = 0.35).** The population tree is truncated by formability at g₀: on the face, depth 1–2. Her metric damps the fine bands. She reads and shows whole-face patterns only.
- **Growth.** As g grows, finer bands enter her metric (check 3) and become formable (check 6). Splits then happen **where life demanded them at the time her body became able**. The order of her history therefore shapes the tree: a band that became formable during months with a quiet partner stays coarse until demand arrives.
- **Two separable kinds of individuality:**
  - Fn3/H4's sheet layout (far-from-onset history, H4 §0.6);
  - the code tree.
  X12 tests both.
- **Adult start:** a switch (g ≡ 1, full population tree).

### 5.4 Stability over weeks to months (argument)

**Bounded:**
- tree size (caps, merges, prunes);
- usage tables (convex combinations);
- E ∈ [0, E_max]; deficits in [0, 1];
- held information ≤ Ρ;
- the sheet (bounded reaction, H4);
- weights through anchored adapters under a change budget.

**What can drift, and how it is held:**
- codeword sources, held by the archive check;
- the sheet's reaction, and with it the metric, held by the Fisher anchor and the night budget;
- fate, held by its barrier.

**Forgetting.** An old relationship's codewords survive while its archive needs them; BWT on Seamless probes and day-1 probes is measured nightly.

---

## §6. Outputs

### 6.1 Production by the same operation

- **The urge.** Ŝ_t is the face, voice and gaze pattern her S stratum drives toward, plus G-gated Q bids and reflexes.
- **The code.** The production FCS codes Ŝ_t in her own formable tree, with:
  - budget ρ^out ∝ E and cap Ρ^out;
  - prior = habit × transitions;
  - metric = her own resolvent.
- **What reaches the body:**
  - on modes with rate, the sampled leaf's pattern Dec(c_{n_t});
  - on modes without rate, **exactly her habit**.
  - Then innate rate limits and physical clipping.
- A tired agent smiles with the broad band only; a juvenile can only show what she can form. **The sample is the instrument** (§3.5).
- **Face:** FLAME expression through the fixed control bridge to the avatar; trained in human reader space. The avatar's current mouth-only range is a live mask, not a target.
- **Voice:** per phrase, Kokoro pitch offset and range, rate and energy, from the vocal-tract and breath codes.
- **Timing:**
  - a competing-risk hazard over {speech onset, backchannel, laugh, yield};
  - inputs: the timing-only S species (VAP), the breath and larynx patches, the code descriptors, and the price ν = 2θ (an effort input: "too costly to start now");
  - refractoriness may fall out of excitable timing kinetics (H4 G8).

### 6.2 What does not exist

There is no draft-length rule, no bid floor and no draft penalty.

### 6.3 Coupling to Claude (K9)

- **Fixed generation settings** (constants, never a function of the state):
  - K = 4 drafts per turn; temperature 0.9; top_p 1.0; max_tokens 160;
  - no extended thinking; the same system prompt (the approved constant text);
  - one draft request per turn; an abandoned turn's drafts are discarded and not redrafted.
  - Length variety comes only from the drafts.
- **Choice by her own code length.** Each draft d is deposited on the content patch (sentence encoder, positional deposit), and its synthesised prosody targets go on the vocal-tract patch. Its code length under her current prior is

  L_d = −log Σ_leaves π̃(n) exp(−β_ref d(a_d, c_n)),

  and P(d) ∝ exp(−L_d/T_sel). She says what is short in her own code now.
  - Needs enter only through the G-gated prior tilt.
  - No prediction of his response is used (K4b, L25).
  - Influence ≤ log 4 nats per turn.
- The timing of the call may use ν (timing is outside the generation-settings rule).

### 6.4 Snippets: exactly three

- **Rule.** Claude receives **exactly three** verbatim lived utterances whenever three exist (fewer only while the store holds fewer), in time order, before the current exchange, with their original timestamps.
- **Choice.** The archive exemplars of the three leaves with the largest present mass × payload deviation from q̄^life. Ties and shortfalls are filled by the most recent lived utterances, a state-free rule.
- **Influence.** ≤ log C(E, 3) nats per turn, counted.

### Fixed prompt note (for the operator's approval)

None. This design adds no fixed text to Claude's prompt: no tag, inner note, aside or expect line. Snippets are inserted as earlier transcript lines in the transcript's existing format.

---

## §7. GPU training spec

### 7.1 Data

- **The shared extraction over all Seamless video** (CE2 X5; H4 §8.1): MediaPipe FaceLandmarker, image mode, unsmoothed, with webcam degradations; $300–800, 1–2 weeks, shared with other designs.
- **FLAME:**
  - identity per person;
  - per-frame expression fitted on 2 % of frames (≈ 6 GPU-h);
  - an amortised regressor (≈ 2M parameters, ≈ 5 A100-h) applied to all frames;
  - ≈ $30–60 on top.
- **The rest:** audio, VAD and transcripts on all 4,065 h. Each participant takes the role of "her" in turn: ≈ 0.73 B frames per epoch at 25 Hz.
- **Reader noise** N_{g,k} per mode, from static-frame statistics of the unsmoothed reader on Seamless. Re-measured on the operator's webcam before deployment.

### 7.2 Architecture and sizes

| Part | Parameters |
|---|---|
| sheet reaction (monotone MLP width 512, 2 hidden), diffusion, decay, organisers, fate map, R and Q kinetics | ≈ 0.7 M |
| E_f, his face on the mesh (6 layers) | 6 M |
| voice encoders (him, her) | 2 × 4 M |
| content deposit and draft heads | 2 M |
| bids head p̂ | 1 M |
| readouts, hazards, prior weights U, transitions | 3.5 M |
| skin-and-muscle decoder Dec | 1 M |
| **trainable total** | **≈ 22 M** |
| FLAME regressor (separate) | 2 M |
| frozen sentence encoder | 22 M |
| codebook (by settle, not gradient) | ≈ 1.5 M numbers |

### 7.3 Losses (no labels)

1. Her own next frame: FLAME expression in human reader space, prosody, VAD, next-utterance embedding (H4).
2. Analysis by synthesis: Dec(E_f(his face)) reproduces his displacement.
3. Knowing him: his next frame predicted from the coded reconstruction x̂ and the mirror. This is the only loss through the code's gradients into E_f, with the metric under stop-gradient.
4. Timing hazards.
5. Draft choice: InfoNCE of code length against her actual next utterance among same-speaker others.
6. Bids head on identified answers.
7. Regularisers: SIGReg on Π's slow part; spectral-abscissa cap; H4's far-from-onset margin on H, F, R_slow; usage-entropy floor on the tree.
8. Needs run innately in every window, with meters on the partner's recorded signals, deficits randomised in 20 % of windows, and gates exactly as live.
9. Budget sampling per sequence (ρ_max, Ρ_max, θ₀, κ); 15 % of sequences at ρ = Ρ = ∞.

**No loss has his warmth, smiles or engagement as a target.** Predicting him is knowing.

### 7.4 Curriculum

1. **Sheet without code** (1/3 epoch): H4's pipeline, mirror fed raw x. This trains the reaction, E_f, Dec and the readouts.
2. **Harvest the population tree.**
   - k-means of x per band, coarse to fine.
   - Every candidate is settled on the trained sheet, at ḡ = 1 and at ḡ ∈ {0.35, 0.5, 0.7}; only formable siblings are kept, giving nested trees per size.
   - About 30k settles of 2 s on single patches: < 2 GPU-h.
3. **Code in the loop** (2 epochs).
   - The mirror is fed x̂.
   - The codebook is refreshed by Settle-Lloyd every 2,000 steps (EMA). Splits and merges run every 10,000 steps on pooled split pressure.
   - Size randomisation: ḡ sampled in [0.35, 1] with the nested tree for that size.
4. **Chained sessions** (H4 §8.3): pre-aged starts across a person's sessions in order (the 195 V00 improvised repeat pairs; all chained sessions), an accelerated clock (÷8–32) for the slow strata, scale-corrected reads, and one simulated night (Settle-Lloyd, splits, growth step) between sessions.

### 7.5 Compute and cost

- **Sheet (H4):** ≈ 3.2 GMAC forward per frame, ≈ 19 GFLOP training, ≈ 1.4·10¹⁹ FLOP per epoch.
- **Code:** ≈ 5 MFLOP per code tick, negligible in FLOPs. Its sequential bisections (≈ 15 levels × 16 steps × 3 codes per tick) set extra wall time.
  - Fused into one Triton kernel per patch.
  - Coarse posteriors stored, finer levels recomputed in backward.
  - Checkpoint every 32 ticks.
- **Per run** (3 epochs equivalent, curriculum included), GPU: H100 80 GB (A100 80 GB at ≈ 2.5× the hours):
  - H4's 95–140 H100-h, plus 25–60 % for the code's sequential kernels;
  - **≈ 120–225 H100-h, ≈ $350–900** at $2.89–3.99/h (notes/gpu-cost-and-mac-inference-2026.md);
  - planning figure at a ×2 overrun on the custom kernels: **≤ $1,800**.
- **Before the main run** (X0–X3, X5–X7, X14): released-feature tests ≤ $10; a 1 % slice through stages 1–3, 3 seeds, ≈ 20 H100-h ≈ $60–80; formability counts on the slice's sheet ≈ 1 GPU-h.
- **Sweep:** 6 configurations at 1/8 data on A100 at $1.79/h ≈ $150–250.
- **Programme:** extraction $300–800 + FLAME $30–60 + checks $70–90 + sweep $150–250 + two full runs $700–1,800 → **≈ $1.25–3.0k**.

---

## §8. Inference on the M1 Pro (estimate)

| Item | Estimate |
|---|---|
| parameters | 22 M + 22 M frozen sentence encoder, fp16 ≈ 0.09 GB; MediaPipe and the FLAME regressor on CPU/ANE in their own thread (≈ 5–10 ms per frame [mem], outside the state's GPU time) |
| state | sheet ≈ 241k floats (fp32; deficits and gates fp64); codebook ≈ 13 MB; archive ≈ 25 MB; episodic store 70–140 MB; per person ≈ 0.3 MB |
| sheet step | ≈ 3.2 GMAC per frame × 25 Hz ≈ 160 GFLOP/s, a few per cent of the M1 Pro GPU; **5–12 ms per 40-ms frame** (MLX; H4's estimate) |
| code | three FCS per 80-ms tick on CPU through Accelerate: ≈ 15 MFLOP plus ≈ 0.2 M exponentials, **1–3 ms**; metric refresh 128 small inverses and SVDs at 1 Hz, < 1 ms |
| total per frame | **≈ 6–15 ms** within a 40-ms frame |
| memory by day | **≤ 0.7 GB** (within the ≈ 3 GB state budget; whole stack measured at 8.9 GB without the state) |
| night | settle harvest ≈ 3,000 leaves + ≤ 1,000 split candidates × 2 seeds ≈ 5,000 settles × 100 steps on one patch (≈ 1.1 GMAC per step on the face patch) ≈ 0.6 PMAC: **10–30 min** on the M1 GPU; H4's replay 60–90 min for 2 h of conversation; **≈ 1.5–2 h per night**, 1.5–2.5 GB peak, or on a cloud GPU from uploaded features (Principle 7, the operator's choice) |
| must be measured | p95 frame latency and jitter; bisection iterations to tolerance; fp16 near bifurcation (if rounding decides symmetry breaks, S and D run in fp32); the exact-zero A/B on the Mac build; night wall time; memory after 3 simulated months of growth |

---

## §9. Evaluation (information for after a choice)

**Published, as published:**
- Full-Duplex-Bench;
- VAP's evaluation (shift/hold balanced accuracy, backchannel prediction);
- Seamless/MAGNet listener metrics and the shuffled-partner Δ_User test.

**Continual learning:** GEM's ACC, BWT and FWT over Seamless sessions in sequence; the stability-gap protocol (De Lange 2023 [notes]) around each night.

**Long horizon:** V00 improvised repeat pairs in order. Does ψ_j and q̄_j predict his next session better than another's? Deficit and reunion on their timescales; carry-over shrinking with repair history.

**Design-specific predictions:**
- **Capture in human data** (X0).
- **Size-congruent reading:**
  - on held-out faces, a juvenile model's reconstruction error concentrates in bands above her formable depth;
  - the error moves up the bands as she grows.
- **Unmoved vs tired:**
  - at fixed input, a flat-mood state leaves rate unspent;
  - a tired state spends all of a smaller budget.
  The two should be distinguishable in her later expression.
- **Categorical vs graded reading:**
  - in bands where her sheet is unstable, coded codewords are saturated patterns, so reading is categorical (a step in payload as his expression amplitude crosses a basin boundary);
  - in stable bands it is graded.
  The boundary between the two should move with H.
- **Localisation of growth:** splits concentrate in bands and patches where the partner's news was high **and** her sheet was near the band at the time.
- **Tired smile:** production at low E shows the broad band, not the crinkle.

**Ablations (predictions written now, Principle 5):**

| Ablation | Predicted change |
|---|---|
| learned metric instead of the resolvent (Gn3's λ) | mood and size stop changing what she reads; X9 band test fails; codebook growth decouples from body |
| no formability test (demand only, Gn3) | the tree grows codewords her body cannot show; production and reading resolution diverge; juvenile reads fine detail |
| no demand test (formability only) | over-splitting (check 6), codebook hits caps within weeks, archive check fails |
| no cap (R2 undone) | an exhausted reservoir reads a held face as finely as a rested one, given about 15 s; the budget test weakens for held input |
| raw x to the mirror (Fn3) instead of x̂ | unread bands reach her kinetics; capture no longer changes what she feels; fill-in vanishes |
| no growth (adult start) | no size-congruent reading, no history in the tree's order |
| no echo mask | in the first weeks mirrored smiles feed the bond; intake attributed to same-site ≤ 1.5 s > 0 |
| no gates (Proposition Z′ undone) | seeking persists after satiation; X6 fails |
| no reservoir | no tiring; company never rests her |

**M6 harness:** z_t and Π in the n_t slot.

---

## §10. What it cannot express, what is open, and the rules written now

### 10.1 What it cannot express

- **What her body cannot form, she cannot read**, at any budget. It is residual only, until growth, mood or fate changes the sheet. This is the design's central commitment and its main limit.
- **Fine distinctions in bands her sheet damps hard**, even with ample budget and news: puzzlement that cannot resolve.
- Parallel fine reading of many patches when tired (by design).
- Touch, triads, interoception beyond the body atlas and the visceral patch.
- Exact counts and long ordered sequences: the code has first-order transitions; the sheet has fronts and kept breaks; neither counts.
- Propositional content beyond the content patch's geometry and the snippets.
- Two partners at once (one mirror, one meter per present person).
- A caregiving motive toward his needs, beyond two-way contact and Claude's words.
- A lingering pull after satiation, except as inert residue and memory of perception (Proposition Z′).
- Exact reversal of what was lived: deletion re-derives usage, archive and the tree by exact un-split, but not fate or the reaction adapters without snapshots.
- A sheet far from its band in every stratum (a flat temperament) reads little of anyone. Whether such a temperament can arise from living is X12's concern.

### 10.2 Open parts, each with a check and a rule written now

Order:
1. X0, X5, X6, X7 and X14 run on released features or as unit tests.
2. X1–X3 run on a 1 % slice through curriculum stages 1–3.
3. The main run waits on X0–X3, X5–X7 and X14.

| # | Open part | Check | Decision rule |
|---|---|---|---|
| X0 | Is capture in human behaviour? (model-free, CG2 S6) | released features: after a change > 3 reader-noise SD in one of his patches, does her response to his other patches over the next 300 ms drop beyond a phase + person + session regression with each patch's change size as covariate | present (person-clustered p < 0.01, ≥ 0.005 nats per frame) → keep water-filling; absent → fixed per-band rate shares (budget kept, capture dropped), recorded |
| X1 | Does training keep a band, and does D visit regimes? (H4 G1) | 1 % slice, 3 seeds: unstable-mode count per frame; localized-drive probe | ≥ 2 of H4's 4 regimes in ≥ 10 % of frames each → go; else band keeper; if then worse by > 0.01 nats per frame → fallback (j) |
| X2 | Is the metric band-diagonal enough? | exact projected resolvent of the trained sheet (512 × 512) vs its per-mode blocks | off-block Frobenius share ≤ 0.15 on ≥ 90 % of frames → keep the band tree; else exact eigenbasis with levels by metric-eigenvalue bands, recorded |
| X2b | Is the adult reading band-pass? | share of spent rate per face band on held-out frames at g = 1 | every band ≥ 0.05 of spent rate on ≥ 50 % of frames → keep; else raise the D′ weight in W once; still failing → add an innate per-band metric floor (a form parameter), recorded |
| X3 | Formability: finite and growing | trained sheet at ḡ = 0.35, 0.6, 1: distinct settled children per codeword per band from 32 seeds | juvenile median ≤ 2 in bands ≥ 2; adult median ≥ 4 in bands 3–4; ≤ 20 % of codewords at the 32-seed cap → go. Else raise Δ_min once; still failing → formability withdrawn as a split test (Gn3's demand only), and "the codewords are the patterns her sheet can form" withdrawn, recorded |
| X4 | Does the budget bind? (Gn3 G1, repaired) | held-out at deployed ρ, model trained with 15 % ρ = ∞: fraction of ticks with θ > θ₀ and ≥ 1 level at zero; NLL of her next 2 s, ρ live vs ρ = ∞ | binding on 30–70 % of ticks and ≥ 0.01 nats per frame better → keep; binding < 10 % → halve ρ_max, retrain once; no gain → the rate limit stays as innate temperament only, recorded |
| X5 | Window budget, literally | unit test on the trained model: CG3's attack (a held face, ρ = 0.01 per tick, 200 and 2,000 ticks) | held KL ≤ Ρ_t at every tick (must pass); fine-band codeword mass after 160 s at E = 0.2 E_ref ≤ its value at 2 s + 0.05 |
| X6 | Exact zero, code included | fp64, trained model and Mac build: satiate each need, A (residues kept) vs B (zeroed), 10 min | **bitwise equal** (must pass); face output's projection on each seek direction below 1 reader-noise SD within 10 s (H4 G3's reafference bound) |
| X7 | Echo from day one | juvenile, K_j = 0: synthetic mirrored smiles at her smile site within 1.5 s; and 200 V00 dyads | intake from same-site ≤ 1.5 s = 0 exactly (must pass) |
| X8 | Reading through her body costs accuracy | his next frame from x̂ + mirror vs a direct encoder on x, held-out | within 0.02 nats per frame → keep; else give knowing the residual e as an extra input (not her felt state), recorded |
| X9 | Are the regions affective, and does mood act through her filter? | CD1's five parts, budget test, sheet arm, band test (§2.3) | each fails separately: budget test → as X4; sheet arm → fallback (j); band test → "mood acts through her body's filter" withdrawn (metric held at H̄), recorded |
| X10 | Does code length pick her own words? | her actual next utterance vs 3 same-speaker distractors | top-1 ≥ 30 % (chance 25 %, person-clustered CI) → keep; else uniform choice among drafts, recorded |
| X11 | M1 latency | p95 per 40-ms frame for the state | ≤ 20 ms → go; else leaves capped at half, face levels 4 → 3, bisection 16 → 10 |
| X12 | Months: stability, localised growth, individuality | 60 simulated nights on chained Seamless sessions, two lived histories × 5 seeds from the juvenile | BWT ≥ −0.01 nats per frame; leaves < caps; ≥ 60 % of splits in the top-news patch-band of their night; between-history tree distance > 2× between-seed → go. Splits everywhere or nowhere → recalibrate n_min once. Individuality fails → the claim is withdrawn and growth kept as differentiation only |
| X13 | Tiring identifiable? (Gn3 G10) | within-session decline of her response richness in Seamless | detectable → fit κ, τ_rec; else innate box, calibrated by living |
| X14 | The shared reader's FLAME fit and per-mode noise (H4 G6) | landmark error, Imitator agreement by a fixed linear map, parity on 10 min of the operator's webcam; per-mode static noise | H4's thresholds; plus per-mode noise measured for all 64 face modes before θ₀ and N are fixed |
| X15 | Bids and still face in data (H4 G0) | class-(4) events per 5 min of listening | ≥ 1 on median → fit; else innate priors, live protocol only |

### 10.3 Report 24 §7 as switches (honest effects)

- **(a) s_ans** (default 0.5), as §4.4. 0: only his own warmth feeds. 1: every identified answer feeds. The ceiling is unchanged (rate identity); satiation comes faster after her bids.
- **(b) Liveness ℓ_j.**
  - Off: a replay feeds.
  - Known-partner prior with a sequential test on both instruments (default): an unknown partner is fed at a floor for the 5–10 min the test takes.
  - Strict: 0 until the test passes.
- **(c) One relationship changing her with everyone.**
  - Global (default): codewords born with him code everyone. He teaches her distinctions she then sees in others.
  - Scoped: they carry an owner tag and enter only while he is present.
  - Fate drive from ψ_j: none, capped with an age guard (default), or free. "Undo last night" exists in all settings.
- **(d) Stranger warmth** into company at 0, a floor (default), or as for trusted.
- **(e) Hurt.**
  - Writes R only (default; long-run intake unchanged).
  - Cold speeds the leak: **raises the long-run ceiling.**
  - Vigilance (combinable): cold evidence raises the main metric on N₀'s response dimensions for hours. It acts on reading only, never on intake.
- **(f) Anticipation while sated.**
  - The gate applies to predicted deficit too (default; exact zero).
  - Bounded exception: the clock-keyed ψ_j may tilt the prior toward his codewords while sated, at half its in-deficit gain, prior only. That is a stated departure from exact zero for that route.
- **(g) Complementing pairs.**
  - Warmth against A₀ (default).
  - A learned per-person ΔA within ‖ΔA‖ ≤ 0.5‖A₀‖, from relief of her other needs only (H4).
- **(h) Temperament:** ρ_max, Ρ_max, θ₀ scale, κ, τ_rec, τ_hab, δ, Δ_min, τ_dep, η, maturation hours, g₀, the far-from-onset margin. Swept inside innate boxes; the deployed setting is chosen explicitly.
- **(i) Budget:** §7.5.
- **(j) Fallback, in order:**
  1. fixed per-band rate shares (X0);
  2. demand-only splits (X3);
  3. the metric held at H̄ (X9);
  4. ρ = Ρ = ∞, a plain soft tree code over formable patterns with the meter, gates and echo mask kept;
  5. H4's sheet without the code;
  6. after that, the operator's order.
- **(k) Deletion.**
  - Archive exemplars carry episode ids and are removed exactly.
  - A codeword whose archive came only from deleted episodes is merged back into its parent (an exact un-split).
  - Usage is recomputed from the remaining logs.
  - R is erased with its episodes.
  - Fate and adapters are re-derivable only from snapshots (switch: retrain from the snapshot before the episode, or keep).

Also exposed:
- the ungated need after-effect (a departure from the carried constraint);
- Gn3's extra juvenile budget reduction (off by default: coarseness comes from the sheet);
- the frozen first-sessions rest anchor;
- the adult start;
- "try the words on her body" (H4).
