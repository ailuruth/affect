# EU4: a low-rank recurrent state whose slow manifold is learned (J-sm)

Designer EU4, round EU, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EU4 of op-round-EU/00-brief.md. **New field: systems neuroscience of persistent internal states** (line attractors, slow manifolds, low-rank recurrent network theory). Written on v10.5's slot interface (ET1) so that it can be hosted as [P-EU4]; §11 says what it needs from v10.6. **Nothing was trained, simulated or opened; no data was read.**

**Read for this file:** op-round-EU/00-brief.md (Rules followed as written); problem-core-operation.md (the decisions of 2026-12-13 and 2026-12-21); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list with its context notes through round ET, and Report 145; critic-CCET1.md, critic-CCET2.md and critic-CCET3.md (their slot proposals, the v10.6 item list, κ̂ footing, the checklist); ET1 (v10.5 + harness v19: §A, the slot contract, B.5, B.10, B.13); the nearest earlier lines I compare against: ET5 (J-vp, J-vp-n) and ET2 (the satiable body), and EF1's map (v10's map family, its shapes); op-round-EA/X1–X3 (ingredients). The repository's notes on the field, read before writing: research/nair-2023-vmhvl-line-attractor.md, vinograd-2024-causal-line-attractor.md, liu-2024-female-line-attractor-hormone.md, mountoufaris-2024-neuropeptide-line-attractor.md, mastrogiuseppe-ostojic-2018-low-rank-rnn.md, kennedy-2020-stimulus-specific-persistent-state.md, mechanism/notes/maheswaranathan-2019-line-attractor-sentiment.md. training/data was not reopened (shapes as ET1, ET5 and CCET2 took them).

**Private files** in /tmp/claude-0/EU4/ (none of this is evidence): len.py (CCEH1's script, copied unchanged from /tmp/claude-0/ET2/; it reproduces J-vp's 145 / 167 / 60 and the (1s) block's 103 on ET5's file); eq.md, s.md (this file's display blocks); chk.py (random normalised loadings: the step's Lipschitz ratio stays below 1 at a ∈ {0, 0.5, 0.99}; the absent-input iteration's residual falls to 10⁻¹⁷; a rank-one example at the bound shows a slow segment with one fixed point); parameter and price arithmetic.

**Web (to verify citations):** Beiran, Dubreuil, Valente, Mastrogiuseppe and Ostojic 2021 (Neural Computation 33(6):1572–1615); Dubreuil, Valente, Beiran, Mastrogiuseppe and Ostojic 2022 (Nature Neuroscience 25:783–794); Valente, Pillow and Ostojic 2022 (NeurIPS); the successor perspective by Nair, Vinograd, Liu, Mountoufaris, Linderman and Anderson (Neuron, published 3 December 2025, "The neural computation of affective internal states in the hypothalamus: a dynamical systems perspective"; title, authors and date confirmed by search, volume and pages not); Reich 1979 (J. Math. Anal. Appl. 67:274–276) for the Krasnosel'skii–Mann iteration. The four hypothalamic papers and Mastrogiuseppe and Ostojic 2018 were read in the original by earlier cycles (the notes above give DOIs and quotations); I rely on those notes and say so where a number carries a claim.

## Count and length, first

- **Equations: three display lines, three assignments** (one state rule, z): (1) population, (2) slow state, (3) read. Under `strong` and `complete` both seats' inputs are read through her body map, EQ6's and ES3's (1s) block, counted on both R footings as the record does; it is not a fourth line.
- **Counting convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; R on both footings; CCER1's state-rule column R-R1 (context, not a test); CCES1's R-S1 (not needed: there is no tuple). Every state- or input-dependent term is displayed; parametrisations (the loadings' normalisation, z₀'s ball, the time-constant range), schedule facts (the absence substeps, pad frames) and logs go in the where-list. Tokens from CCEH1's len.py, unchanged.
- **Nearest earlier line: J-vp, ET5 main** (the brief's first comparator; the shortest hosted forecasting family with a carried recurrent state and the harness's read).

| Setting | Lines (tokens) | Weak | Strong, R sym. | Strong, R wr. | **Against J-vp (ET5 main), same footing** | State rules |
|---|---|---|---|---|---|---|
| **J-sm, EU4 main** | (1) 52, (2) 100, (3) 57 | **209** | **229** | **312** | **shorter: −163 tokens on each footing (−43.8 % / −41.6 % / −34.3 %)** | 1 (z) |
| arm `sm.lip = free` (reported only) | the same lines; only the normalisation in the where-list differs | 209 | 229 | 312 | −163 | 1 |
| against ET2's body (468 / 547) | — | — | 229 | 312 | −239 / −235 | ET2: 1 (h) |
| against v10's Setting S (273 on its footing) | — | — | — | — | −64 against S's weak count (273); C 354 | v10: 2 |

**J-sm is shorter than J-vp by 163 tokens** because it has no write rule, no ring, no projection head and no clip: persistence is not written by a rule but carried by the learned flow.

---

## The three equations

$$
\textbf{(1) population}\qquad p_t=\tanh\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+b\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) slow state}\qquad z_t=\bar z_0+e^{-r_{\min}\Delta t_t}\Big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1N\tilde V^{\top}p_t-\bar z_0\Big),\quad a_t=e^{-\Delta t^{f}_t/\tau_t},\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_\tau)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Under `strong` and `complete`** (unchanged from EQ6, ES3 and ET5): x^r_t = [R(y^r_t, m^r_t); m^r_t], with R written out on the R-wr. footing exactly as ET5 prints it (+83 tokens).

### Where-list

- **Seats.** r ∈ {∘ her, • him}. x^r_t is the 49-d reading under `strong`/`complete` (the 65 cleaned features with validity under `weak`), after the one offline input stage (V1, V2.pk-d). E is EQ6's causal convolution over 8 frames (in → 128, GELU, 128 → 32; one weight set per input type, both seats; learned seat offset 2 × 32), as in J-vp; ξ^r_t = 0 for an absent seat. The code window (8 frames × 2 seats) is cleared at a gap, as J-vp's.
- **(1).** N = 1,024 units (the width of the population; engineering). Ũ ∈ ℝ^{N×R} (the right connectivity vectors, "m" in Mastrogiuseppe and Ostojic), W ∈ ℝ^{N×64}, b ∈ ℝᴺ. R = 32 (rank; engineering, with the low-dimensional ablation R ∈ {1, 2} booked, §7). tanh is the primitive.
- **(2).** Ṽ ∈ ℝ^{N×R} (the left connectivity vectors, "n"). **The connectivity of the population is ŨṼᵀ/N, rank R; z ∈ ℝᴿ is the population's position in the span of Ũ.**
  - **Normalisation (parameter-only; the main setting `sm.lip = one`):** Ũ = U·min(1, √N/σ_max(U)), Ṽ = V·min(1, √N/σ_max(V)), with σ_max the exact largest singular value (`torch.linalg.matrix_norm(·, ord=2)` on an N × R matrix, once per optimiser step, differentiated through; ET5's treatment of U_r). Then the map T_ξ(z) = Ṽᵀ tanh(Ũz + Wξ + b)/N has Lipschitz constant ≤ 1 in z for every input (P2). **Arm `sm.lip = free`:** the factor is min(1, ρ_L√N/σ_max) with ρ_L = 2 (engineering), which admits bistable and multistable flows (Mastrogiuseppe and Ostojic's regime) and loses P2–P3; reported, never chosen by loss.
  - **τ_t** is one scalar per stream and frame, in [τ_lo, τ_hi] = [0.1 s, 100 s] (engineering; τ_hi brackets the slow synaptic constants, ≈ 20 s, that Vinograd et al. and Kennedy et al. needed), read from the inputs only, never from z. With the network's own spectrum it sets the network time constant (P4).
  - **Δt_t and Δt^f_t** are 0.1 s on an ordinary frame. On an absence substep (below) Δt^f_t is the flow's share and Δt_t the floor's share. On a pad frame of the iterator both are 0, so the line is the identity (`iter.pad_identity`).
  - **z₀ ∈ ℝᴿ**, the learned population point: z₀ = z̃₀/max(1, ‖z̃₀‖). **Birth:** z ← z₀ at a life's first step, whatever the pull. **Drain** (`mourn.drains`, full): z ← z₀, whatever the pull.
  - **z̄₀**, the destination of the floor's fade: z₀ at pull on, 0 at pull off (the prior-pull row, the operator's). **r_min** is the permanence-floor row's rate (the operator's; no level here). At r_min = 0, z̄₀ cancels from (2) exactly, so the pull has no effect at floor 0 on this slot (§4).
  - **Absence, as the same line (no separate step):** on the first real frame after a gap of length Δ, lines (1)–(2) are first applied n times with ξ° = ξ• = 0 (the absent frame) and then once on the real frame at 0.1 s. The absence's flow duration is D_f = κ_u(Δ)(1 − 𝟙^held_u) and its floor duration D_r = κ_u(Δ), with κ_u `own.time`'s `absence_clock` row and 𝟙^held its absence-flow bit (both the operator's, drawn as the harness draws them). n = min(⌈D_f/τ_∅⌉, n_max) with τ_∅ = τ at ξ = 0, n_max = 256; each substep has Δt^f = D_f/n and Δt = D_r/n, and on substeps a = max(e^{−Δt^f/τ_∅}, a_min), a_min = 0.1 (engineering). The real frame is never read with a gap flag; there is no gap flag anywhere in the parameters. **Absence horizon** (label): flow time beyond H_∅ = n_max·τ_∅·ln(1/a_min) ≈ 590 τ_∅ is not advanced; the floor's fade e^{−r_min D_r} is exact at any length (a product of substep factors).
- **(3).** D_θ, VIB, Π, κ_t, φ(τ) are the harness's (κ_t is the harness's context code, not this file's state); Π's input is R + 66 = 98 wide; read under `p3.kappa_inverse` with `strong`. The read sees the position z (not p): what the position selects is learned by D_θ.

**Order at each frame:** 0. if `inp.gap` = 1, the absence substeps (above); 1. line (1) on the real frame; 2. line (2); 3. line (3) reads z_t.

---

## In words

- She carries 32 numbers per life: where a population of 1,024 units sits inside a learned 32-dimensional space of slow patterns. Both people's faces and voices, read through her own body, push the population; its own recurrent connections decide which pushes last.
- Nothing writes a memory. A push lasts if it lands along directions where the network's own feedback cancels its leak (a slow manifold); a push across those directions dies within about a second. Which directions are slow, how slow, and where they end are learned, only from forecasting both people.
- The same connections run while nobody is there: an absence is the same line with an empty input, run for the absence's length. Over a long absence the state settles onto whatever set of resting points the absent flow has, and it can never blow up or leave its bounded space.
- The operator's floor, if set above zero, adds a fade toward a point the pull chooses; with no floor, the pull changes nothing here.

---

## 1. The field's primary sources, and what this operation takes from each

| Source (verified) | Finding | Taken as |
|---|---|---|
| Nair, Karigo, Yang, Ganguli, Schnitzer, Linderman, Anderson and Kennedy 2023, *Cell* 186:178–193 (note in research/) | an rSLDS fit to VMHvl activity has one dimension with τ > 100 s; position along it orders the behaviour emitted; the line attractor score log₂(τ₁/τ₂); the time constant predicts individual differences (r² = 0.77, n = 14) | persistence as one learned geometric property of a fitted flow, read by the line attractor score (log, §7); the read takes the position, not an amplitude |
| Vinograd, Nair, Kim, Linderman and Anderson 2024, *Nature* 634:501–508 | on-manifold stimulation integrates and saturates (a finite attractor); off-manifold perturbation returns to the current position, not to baseline; τ_n = τ_s/(1 − λ_max), and a slow synaptic τ_s (≈ 20 s) gives the observed τ_n over a broad band of connectivity; ramp rate is input-driven, decay intrinsic | the network time constant τ_t/(1 − λ) (P4); a learned slow channel τ_t so that persistence does not need a knife-edge eigenvalue; boundedness of the manifold by construction (P1), not by a ceiling parameter; inputs push, the network's own loadings decide what lasts |
| Liu, Nair, Coria, Linderman and Anderson 2024, *Nature* 634:901–909 | the same cells show a line attractor on some days and a point attractor on others, with mean activity unchanged and time constants changed | persistence must be able to depend on content: in (1)–(2) the inputs move the units' gains (tanh's slope) and τ_t, so the inputs change which directions are slow (P5) |
| Mountoufaris, Nair, Yang, Kim, Vinograd, Kim, Linderman and Anderson 2024, *Cell* 187:5998–6015 (the note read the bioRxiv preprint; numbers from it) | disrupting two neuropeptide receptors removes the line attractor while decodable content survives | a lesion target: content (ξ through the read) and persistence (Ũ, Ṽ, τ) are separable parameters (ablations A1, A5) |
| Kennedy, Kunwar, Li, Stagkourakis, Wagenaar and Anderson 2020, *Nature* 586:730–734 | a persistent state keeps the identity of its cause (a direction), and a gain increase cannot replace a slow time constant | the state is a direction in ℝᴿ, not a scalar arousal; the direction-shuffle lesion (A3) |
| Mastrogiuseppe and Ostojic 2018, *Neuron* 99:609–623 (arXiv 1711.09672) | in a rate network with connectivity random plus low rank, activity lies in span(m, I); n selects inputs, m sets outputs; time scales are set by the overlaps nᵀm | the population form of (1)–(2), the reduction to z (P6) |
| Beiran, Dubreuil, Valente, Mastrogiuseppe and Ostojic 2021, *Neural Computation* 33:1572–1615 | with enough populations a rank-R network approximates any R-dimensional dynamical system; a single population restricts the dynamics | why N ≫ R units with free loadings (not one Gaussian population) can learn an arbitrary R-dimensional flow |
| Dubreuil, Valente, Beiran, Mastrogiuseppe and Ostojic 2022, *Nature Neuroscience* 25:783–794 | population structure enables flexible computation by gain-controlled modulation of the collective dynamics' landscape | inputs act on z's flow through the units' gains (P5): content-dependent persistence without a gate per coordinate |
| Valente, Pillow and Ostojic 2022, NeurIPS | low-rank RNNs fitted to recorded trajectories recover the computation | the diagnostic route: after training, z's flow is directly the object such methods fit |
| Maheswaranathan, Williams, Golub, Ganguli and Sussillo 2019, NeurIPS (note in research/mechanism/notes/) | LSTMs, GRUs and vanilla RNNs trained on a task that requires integrating evidence form line attractors without being told to | the honest limit of novelty (§9): a slow manifold can emerge in any trained recurrent cell; what this file adds is the guarantees and the absence behaviour |
| Nair, Vinograd, Liu, Mountoufaris, Linderman and Anderson 2025, *Neuron* (perspective) | intensity and duration of internal states as properties of approximate line-attractor manifolds | the framing: duration as a learned property of the flow, not of a forgetting rate |
| Reich 1979, *J. Math. Anal. Appl.* 67:274–276 | Krasnosel'skii–Mann iterates of a nonexpansive map converge (weakly; in finite dimension, in norm) to a fixed point when Σα(1 − α) = ∞ | the absence behaviour (P3) |

**What the field does not license.** These are mouse hypothalamic states during social encounters, fitted with switching linear models. Nothing here names a state, a partner role or a behaviour in this operation, and nothing ties the learned manifold to any emotion. The field's role is structural: that a trained population can hold a direction for minutes by its own recurrence, that persistence and content are separable, and that inputs can switch persistence on and off.

---

## 2. Propositions (derivations; small private checks in /tmp/claude-0/EU4/ are not evidence)

Write T_ξ(z) = Ṽᵀ tanh(Ũz + Wξ + b)/N, c = e^{−r_min Δt}, so (2) is z_t = (1 − c) z̄₀ + c (a z_{t−1} + (1 − a) T_{ξ_t}(z_{t−1})).

**P1 (bounded state, no ceiling parameter).** ‖T_ξ(z)‖ ≤ ‖Ṽ‖₂‖tanh(·)‖₂/N ≤ √N·√N/N = 1. z₀ and z̄₀ lie in the unit ball. Each step is a convex combination of z̄₀, z_{t−1} and T(z_{t−1}), so by induction ‖z_t‖ ≤ 1 for every input sequence, every Δt, every row. ∎ The manifold is finite by the tanh's saturation, which is Vinograd et al.'s finding (integration saturates) obtained without a ceiling constant.

**P2 (the step is non-expansive at every step size; gradients cannot explode through the state).** Lip(T_ξ) ≤ ‖Ṽ‖₂‖Ũ‖₂/N ≤ 1 under `sm.lip = one`. For fixed inputs the step has Lipschitz constant ≤ c(a + (1 − a)·1) = c ≤ 1, for any a ∈ [0, 1], so for any Δt^f and any absence length. Hence ‖∂z_t/∂z_{t−1}‖₂ ≤ 1 on every frame and substep (τ reads inputs only): backpropagation through time cannot explode through z. (Vanishing is possible along fast directions, which is what fast means.) ∎ Check: chk.py's worst ratio 0.990 over 6,000 random pairs.

**P3 (what an absence does).** Let ξ = 0 and the absence flow "moves".
- (a) *Floor 0.* Each substep is z ← (1 − α)z + αT_∅(z) with α = 1 − a; for any absence with D_f ≥ τ_∅, each substep has D_f/n ≥ τ_∅/2 (below the cap) or a = a_min (at the cap), so α ∈ [1 − e^{−1/2}, 0.9] ≈ [0.39, 0.9]: a Krasnosel'skii–Mann iteration of the nonexpansive T_∅ on the unit ball. Fix(T_∅) is non-empty (Brouwer: T_∅ maps the closed ball into itself) and **convex** (the fixed set of a nonexpansive map on a convex subset of a Euclidean space is closed and convex). With α bounded away from 0 and 1, the iterates converge to a point of Fix(T_∅) as the number of substeps grows (Reich 1979; norm convergence in finite dimension), and ‖z − T_∅z‖ decreases monotonically. So over a long absence the state settles onto the learned resting set, at a point that depends on where it started: **what persists across an absence is exactly the learned set Fix(T_∅), a segment, a flat or a point, of dimension at most R.** No absence parameter exists: T_∅ is the same Ũ, Ṽ, b that run in session.
- (b) *Floor > 0.* The step is a contraction with factor c < 1 toward a unique fixed point z_∞ (Banach). Over an absence of floor duration D_r the distance to z_∞ shrinks at least by e^{−r_min D_r}. **The floor collapses the learned resting set to one point**: that is its place (§4).
- (c) *"Only fades".* 𝟙^held = 1 gives a = 1: the flow is stopped and the step is z ← z̄₀ + e^{−r_min D_r}(z − z̄₀); at floor 0 it is the identity.
- (d) *Consequence for expressivity (stated, not hidden):* under `sm.lip = one` the absent flow cannot hold two isolated resting points (a convex fixed set is connected); multistability needs `sm.lip = free`, which loses (a)–(b). Under any input the map T_ξ changes, so inputs can still move the state between regions; only the absent flow is restricted.

**P4 (time constants from the field's formula).** Linearise at a fixed point z* of T_ξ: the step's Jacobian is a I + (1 − a)J, J = Ṽᵀ diag(1 − p*²) Ũ/N. An eigenvalue λ of J gives the per-frame factor a + (1 − a)λ, i.e. a continuous rate (1 − λ)/τ_t: **the network time constant is τ_t/(1 − λ)**, Vinograd et al.'s τ_n = τ_s/(1 − λ_max). A learned slow τ_t (up to 100 s) turns a near-unit-eigenvalue knife-edge into a broad band (their density argument); a λ near 1 gives minutes-to-hours along one direction while |λ| small directions relax in about τ_t. The line attractor score on the absent flow is log₂ of the ratio of the two largest τ_n.

**P5 (inputs change which directions are slow).** J depends on the input and on z through the gains 1 − p², and τ_t depends on the input. So the dimension and orientation of the slow set change with content: a component of ξ that saturates some units removes their contribution to J and can turn a line of slow points into a single resting point, or the reverse (Liu et al.'s and Mountoufaris et al.'s dissociation, as a representable behaviour, not a built one). A diagonal SSM (S4, Mamba) can change only the speed of fixed coordinate axes; here the axes themselves move.

**P6 (reduction: this is a rate network of N units with rank-R connectivity).** Define the population input x_t = Ũz_{t−1} + Wξ_t + b and rates p_t = tanh(x_t). Then z_t is the network's recurrent drive ŨṼᵀp/N read in Ũ's coordinates, integrated with the exponential (zero-order hold) step, and the population vector stays in span[Ũ, W] ⊕ b (dimension ≤ R + 64). Storing z (32 numbers) is therefore exact for the whole population; mixed selectivity of the N units is generic (Mastrogiuseppe and Ostojic). ∎ The one departure from their continuous model: the input enters x without its own unit filter (E's 8-frame convolution already smooths it).

---

## 3. What it learns across real and synthetic gaps, without a separate absence step

- **In session** (ordinary frames, 0.1 s): Ũ, Ṽ, W, b, τ's gate and the read are fitted to forecasting both people over 2–30 s. A direction of z becomes slow only if holding it lowers the loss beyond 30 s: through chunk state carried across 600-frame chunks within a life (60 s), across consecutive interactions of a chained life, and across synthetic gaps.
- **Synthetic gaps** (the harness's gap law, labelled; one gap-blind definition per family): the absent flow T_∅ is the same network at ξ = 0, so the only quantities the gaps teach that sessions cannot are the operating point at ξ = 0 (through b) and τ_∅. The forecast on the first frames after a gap reads z after the substeps, so the loss asks: which part of what was held before the absence still predicts both people afterwards? The answer is learned as the shape of Fix(T_∅) and its basin (P3).
- **Real gaps** (invalid stretches inside recordings; live, between sessions): the same line. Absences longer than the gap law's support are reached by the same flow; by P3 the state then sits on the learned resting set, so what an untrained long absence does is fixed by geometry learned in sessions, not by an extrapolated rate. **Label beside every gap result:** "the absent flow is learned on synthetic gaps only; beyond the gap law's support the state follows the same flow to its resting set; flow time beyond H_∅ ≈ 590 τ_∅ is not advanced (engineering, sensitivity n_max ∈ {64, 1,024} printed at validation)."
- **What it cannot learn from minute-scale data** (the record's CD6 finding stands): whether drift along the slow set over days should be faster or slower than over minutes. Here that question has no separate parameter: it is the slow set's own speed, set by λ near 1. The horizon H_∅ is where world time is truncated; it is printed beside `own.time`.

---

## 4. Placement: the permanence floor, the prior pull and `own.time` (no level chosen)

| Row | Where it sits on this slot (placement fact) | Cells |
|---|---|---|
| **The permanence floor** | r_min in (2): an **additive fade** at rate r_min on top of the learned flow, on frames and absences alike; not a clamp of a learned rate (there is none); its fade over an absence is exact at any length. At r_min > 0 every learned resting set collapses to one point over time 1/r_min (P3b). | every level representable; none chosen |
| **The prior pull** | z̄₀ in (2): the destination of the floor's fade (z₀ at pull on, 0 = "holding nothing" at pull off). **At floor 0 the pull cancels from the line exactly: pull on and pull off coincide (n.s.; drawn once, label "the pull reaches this slot only through the floor").** At floor > 0 under "moves" the state fades to the fixed point of the floored map, which equals z̄₀ only if z̄₀ is a resting point of the absent flow (label "under 'moves' the floor's destination is a compromise between the pull's point and the learned flow"); under "only fades" it is z̄₀ exactly. Birth at z₀ and a drain to z₀ hold whatever the pull ("pull off is not 'no prior'"). | (on, 0) ≡ (off, 0) n.s.; (on, > 0), (off, > 0) distinct |
| **`own.time`** | the absence-flow bit and the absence clock enter only through Δt^f and Δt on the substeps. **"Moves":** the learned flow runs for κ_u(Δ) (settling toward the resting set) with the floor's fade. **"Only fades":** the flow is stopped; only the floor fades, toward z̄₀; at floor 0 the state is exactly where the absence found it. Stopped clock: both stances are the identity. | both representable; settable live; no default |

---

## 5. Comparison at equal state with J-vp (ET5), ET2's body and v10's map family

"Carried state" = the numbers a family carries across a gap (rings and windows the family clears at a gap are not counted; a ring a family holds across absences is).

| | **J-sm (EU4 main)** | **J-vp (ET5 main)** | **ET2's body** | **v10's map (Setting S, one map)** |
|---|---|---|---|---|
| Carried state | z: 32 | M 1,600 + h 128 = 1,728 | h: 8 per seat = 16; the minute ring is held across absences (600 × 325 ≈ 195,000) | M and S: 2 × 910 × 128 = 232,960 |
| Parameters (excl. VIB, D_θ) | ≈ 0.21 M | ≈ 0.83 M | ≈ (owner's) | ≈ 0.97 M |
| How persistence arises | learned recurrence along slow directions (no write rule) | a delayed delta write, relaxed at a learned clocked rate floored at r_min | per-variable zero-order hold toward a learned balance | a written map relaxed toward W₀ |
| Across an absence | the same lines at ξ = 0 settle to the learned resting set; "moves" and "only fades" both | only fades | moves or only fades; ring held | relaxes |
| What it can do that the other cannot | directions that are slow move with content (P5); a bounded, convex resting set learned, not set; no absence parameters | horizon-exact outcomes as writes; joint timing classes | satiable levels (Principle 6); the minute of recall | content-addressed recall of what followed per key |

**Equal-state cells (booked; §7's block):**
- **V-SM-j** J-sm at R = 1,728, N = 4,096 against J-vp (carried 1,728 each; ≈ 14.5 M MAC per frame per stream, within v10's 1.9–19 M).
- **V-SM-b** J-sm at R = 16 against ET2's 16 body numbers; ET2's held ring is the stated difference (an equal-state cell with the ring would need R ≈ 195,000, outside any low-rank reading; printed, not run).
- **V-SM-m** the map family at **equal parameters** (J-sm at N = 4,096, R = 80: ≈ 1.01 M) because equal carried state (232,960) has no low-rank meaning.

Each cell is compared on held-out L_pred, split into frames within 30 s after a synthetic gap and all other frames (the post-gap split is where the claim lives), at one input hash, one gap placement and one `qc.dead_time`.

---

## 6. Training data and objective

- **Data:** the Seamless Interaction **train** split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py; shapes only, no data opened), after the one offline input stage (V1, V2.pk-d), read through her body map under `strong`; lives chained by the iterator; gaps by the synthetic gap law (labelled), run by the family's own lines at ξ = 0.
- **Objective:** L = L_pred (the harness's masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`) + the VIB term. **No other term**: no slowness prior, no line-attractor regulariser, no penalty on z's norm. Persistence is whatever forecasting asks for.
- **No term rewards, scores or selects his expressions;** the loss is likelihoods of both people's features.
- **Why this objective gives her state what the Principles ask:** forecasting both people from a state carried across absences makes z hold only what of the lived past predicts each person's next half-minute and after an absence (Principle 2: the state's structure is learned, no emotion variable is named, valence or arousal can only be read out of z later, C4); both people enter through her body map (Principle 3); no label enters (Principle 1); one operation with one objective (Principle 10). **What it does not give:** satiable needs (Principle 6) and acts; it has neither (joins in §9).

---

## 7. Forward pass, training, baselines and ablations

```python
def sm_chunk(P, xo, xb, gap, Dlt, u, z, win):         # xo, xb [B,L,49]; gap [B,L]; z [B,R]
    Ut = P.U * min(1, N**.5 / opnorm(P.U))             # [N,R]  exact sigma_max, P2
    Vt = P.V * min(1, N**.5 / opnorm(P.V))             # [N,R]
    zb = P.z0 if u.pull_on else 0 * P.z0               # [R]   floor's destination
    rm = u.floor_rate                                  # operator row, no default
    xi = E(win, xo, xb)                                # [B,L,64] causal conv; window cleared at gaps
    tau0 = tau_of(P, zeros(64))                        # scalar: tau at the absent input
    Z = []
    for t in range(L):
        if gap[:, t].any():                            # num.hard: schedule-only (exempt)
            Dr = kappa_u(Dlt[:, t], u); Df = Dr * (1 - held(u))          # [B]
            n = clamp(ceil(Df / tau0), 1, n_max)       # [B]
            for k in range(int(n.max())):              # padded; same line, empty input
                on = gap[:, t] & (k < n)
                z = where(on, step(P, Ut, Vt, zb, rm, z, zeros_like(xi[:, t]),
                                   Df / n, Dr / n, amin=0.1), z)
        z = step(P, Ut, Vt, zb, rm, z, xi[:, t], 0.1, 0.1, amin=0.0)
        Z.append(z)
    Z = stack(Z, 1)                                    # [B,L,R]
    h = Pi(cat([Z, xi, seat_onehot], -1))              # [B,L,2,256]
    return D_theta(VIB(h), kappa, phi)                 # (mu, sigma2) per seat, horizon

def step(P, Ut, Vt, zb, rm, z, xi, df, dr, amin):      # lines (1)-(2)
    p = tanh(z @ Ut.T + xi @ P.W.T + P.b)              # [B,N]
    tau = tlo * (thi / tlo) ** sigmoid(xi @ P.wt + P.bt)               # [B]
    a = maximum(exp(-df / tau), amin); c = exp(-rm * dr)               # [B]
    return zb + c[:, None] * (a[:, None] * z + (1 - a)[:, None] * (p @ Vt) / N - zb)
```

(26 non-blank lines with shapes.) A pad frame calls `step` with df = dr = 0: the identity.

- **Training:** AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, gradient clip 1.0; B = 64, L = 600, z carried and detached between chunks; reset only at a life's birth; one epoch; E in bf16, z, the scan and the read in fp32, TF32 off for the scan; single-interaction curriculum for the first 15 %; operator rows drawn as the harness draws them (the n.s. pull cell at floor 0 drawn once). **Init:** U, V with i.i.d. 𝒩(0, 1) entries (so σ_max ≈ √N + √R and the normalisation binds slightly from step 0; overlaps VᵀU/N near 0, i.e. no slow direction at birth: persistence must be learned), W 𝒩(0, 1/64), b = 0, b_τ = 0 (τ ≈ 3.2 s), z̃₀ = 0.
- **Gate (20 % of a run):** alive bars, pre-registered: (i) the spread of ‖z‖ over validation frames > 0.05 (the state is used); (ii) held-out L_pred on post-gap frames below the rank-0 corner's; else "not alive" and the corner is the reported result. Neither bar chooses a level of any row.
- **Baselines (each beaten or priced):** the rank-0 corner (Ũ = Ṽ = 0: no state, the read from ξ alone); the linear corner (tanh → identity: a low-rank linear SSM with the same step, i.e. X3-A2 with a zero-order hold); a GRU and an LSTM of equal carried state (32) with the harness's Δt-blind gap handling (`gap_carry = blind`); J-vp, EQ6 and ET2's body at the V-SM cells.
- **Ablation predictions (Principle 5; written before anything is built):**
  - A1 rank 0: post-gap forecasts lose every gain over the input-only read; in-session forecasts beyond about τ_t lose it too.
  - A2 `sm.lip = free`: in-session L_pred may improve (multistability), post-gap L_pred after gaps longer than the gate's typical gap should worsen or become seed-dependent (P3 no longer holds).
  - A3 direction shuffle (permute z's coordinates in Ũ's frame across streams, keep ‖z‖; Kennedy et al.'s lesion): if z carries which past it holds, post-gap L_pred worsens; if it carries only a magnitude, nothing changes.
  - A4 **low-dimensional version, R ∈ {1, 2}**: by P3 the absent resting set has dimension ≤ R, so R = 1 can carry at most one number across an absence. **What R = 1 cannot do:** keep two independently varying slowly changing statistics of the two people across an absence. Prediction: the post-gap gap between R = 1 and R = 32 grows with the number of independent slow statistics a life has, which is measured afterwards as the effective dimension of z over a life (participation ratio, logged).
  - A5 τ fixed (w_τ = 0): no content-selected speed; predicted loss on post-gap frames where the pre-gap content changed abruptly.
- **Diagnostics (validation only; read by nothing; logged):** fixed points of T_∅ found by the iteration itself from visited states (the KM residual), the eigenvalues of J there, τ_n per direction and the line attractor score; input projections ℓ_aᵀ ∂T/∂ξ per input channel (Maheswaranathan et al.'s "what moves the slow mode"); the dimension of the resting set; `sm.horizon_hit` (the share of gaps that reach H_∅).

---

## 8. Shapes, parameters, cost, memory and price

- **Parameters (main, N = 1,024, R = 32):** E 54,336 (EQ6's form); W 65,536; b 1,024; U, V 65,536; w_τ, b_τ 65; z̃₀ 32; Π (98 → 256) 25,344. **≈ 0.21 M** (211,873), VIB and D_θ not counted (the harness's).
- **State per stream:** z 32 (carried); E's window 784 (cleared at gaps). **Inputs:** both people's readings and validity per 100 ms. **Outputs:** (μ, σ²) per seat and horizon.
- **Cost per frame live, B = 1:** E ≈ 0.11 M MAC (both seats), W 0.07 M, Ũz and Ṽᵀp 0.07 M, Π 0.03 M: **≈ 0.27 M MAC**, about one sixth of J-vp's. An absence costs n ≤ 256 extra substeps of 0.14 M MAC each, once.
- **Memory (B = 64, L = 600):** the scan's saved activations p [64, 600, 1,024] fp32 ≈ 157 MB plus z and the gates (< 0.3 GiB); the harness's decoder dominates as in J-vp; **headroom ≥ 12 GiB** on a 24-GB card with a display (V-SM-j's p at N = 4,096: ≈ 0.63 GiB more). `mem.reserved` measures at device level before the 0b group.
- **Price (arithmetic; not measured; data-centre = A100-80G-class GPU-h; κ̂ on CCEQ2's footing):** the scan is nonlinear, so it is sequential over 600 frames (no affine scan): launch-bound when unfused. **Filed footing (booked):** central 13.5 (range 11–17) data-centre GPU-h for a main run, κ̂ 1.30 / 1.67 (launch share ≈ 0.5, ET3's footing) → **17.6 / 22.5 home h** on a 4090 / 3090. **Fused footing** (one persistent kernel per chunk holding Ũ, Ṽ in shared memory, ≈ 256 KB fp32; only after `perf.block_profile` times it): ≈ 7.0 → 10.6 / 15.3 h at κ̂ 1.52 / 2.18. **The V-SM block** (gate cells at 0.2 of a run: R = 1, `sm.lip = free`, V-SM-j at 1.5×): 9.45 → 12.3 / 15.8 h. Phase 0b `sm` group ≈ 0.2. Parallel-in-time solvers for nonlinear recurrences (Newton/fixed-point over the sequence; from memory) are not booked.
- **Inside the record's sets** (prices only; none ranked; the final set is the operator's): CCET2's N1 193.77 + 22.95 = 216.72 data-centre GPU-h, **11.74 / 14.45 / 18.06 home days at κ 1.3 / 1.6 / 2.0**; CCET3's base + ET2 with acts 206.30 → 229.25, 12.42 / 15.28 / 19.10; CCET1's H1 209.33 → 232.28, 12.58 / 15.49 / 19.36.

---

## 9. Comparison with existing operations

| Operation | What J-sm does that it cannot | What it does that J-sm cannot |
|---|---|---|
| **Attention** | a constant-size state whose persistence is a learned flow and which runs over absences of any length with bounded state and gradients | recall of any past moment; content-addressed retrieval over a context |
| **SSMs (S4, Mamba)** | slow directions that are not fixed axes and that inputs and the state itself reorient (P5); a nonlinear resting set; still an exact any-Δt step (zero-order hold in the leak, P2) | parallel scan over the sequence; long linear memory at many scales at once |
| **Linear attention, fast weights (DeltaNet, GDN, Titans)** | no write rule: a state that holds or lets go by its own dynamics, including over absences | associative storage of key–value pairs |
| **LSTM, GRU** | the same trained cells can form line attractors (Maheswaranathan et al. 2019); what J-sm adds is P1–P3 at every step size (bounded, non-expansive, absences settle onto a convex resting set) and the field's readable diagnostics, with no absence parameter | free nonlinear content per frame; multistability (J-sm only at `sm.lip = free`) |
| **Continuous-time RNNs, liquid time-constant nets, Lipschitz RNNs** (from memory) | the closest family. J-sm is a CT-RNN with rank-R connectivity, a scalar input-gated synaptic constant and a Lipschitz-1 bound that makes its exponential step a Krasnosel'skii–Mann iteration; I claim no new mathematics, only the guarantees and the role | per-unit time constants; full-rank recurrence |
| **NTM, DNC** | no addressing; persistence by geometry | external memory with allocation |
| **Kalman fast weights (v10's C rung)** | no certainty, no write; holding is the flow's | certainty-weighted writes; variance per entry |
| **J-vp, ET2's body, v10's map** | §5 | §5 |

**Is it a special case of an earlier line?** Its linear corner (tanh → identity) is X3-A2's generator restricted to rank R with a zero-order hold and no skew part; ET2's body is a diagonal zero-order hold toward an input-set balance (J-sm with R = 8, Ũ = Ṽ diagonal, no recurrence, would be a leaky integrator, not the body). No earlier line carries a state whose persistence is a learned nonlinear resting set.

---

## 10. Ingredients, and what was left out

**Used:** X3-A2 (fixed-size recurrent state that holds directions without exploding; semi-contraction, R96 CT5 and R98 CV6), here made nonlinear and low-rank; X3-B7 (elapsed-time step: a gap is the same line run for κ_u(Δ)); X3-B8 (absence as a point of the domain: ξ = 0 and masks); X2-I4 and X1-S5 (a spectrum of time scales), here produced by the learned spectrum of J rather than a bank; X2-I13 (state-dependent step size), here input-dependent τ; X3-A8 and A9 (one law, her body map, through (1s)); X3-D1 and X2-I32 (predict both people); X3-D3 (the VIB bottleneck); X3-C4 (affect as reads of the state, never as state variables). New from the field: rank-R connectivity with free loadings (Mastrogiuseppe and Ostojic; Beiran et al.), the network time constant τ_s/(1 − λ) with a slow learned τ (Vinograd et al.), the line attractor score as a log (Nair et al.).

**Left out, deliberately:** any write rule (X3-B1), store (X3-A1), body or need (X2-I25; joined only by a later file), acts, multistable energy descent (X2-I15; available only as `sm.lip = free`), unitary transport (X2-I16), per-unit time constants (they would break P2's scalar step), a switching linear model of the rSLDS kind (the field's fitting tool, not its mechanism), any regulariser that rewards slowness.

**Possible joins (each at most three lines; not written here):** ET2's body as an input to (1) (her body's readings join ξ); J-vp's projection read from z instead of h.

---

## 11. Hosting on v10.5, and what [P-EU4] needs from v10.6

Hosted as family `sm`, [P-EU4], behind v10.5's slot contract (A.10): protocol (`forward`, `gap_substep`, `drain(scope)`, `inits`, `lr_groups -> GroupSpec`), no act forms (`acts_forms = ∅`, no ghost), routes registered (§13).

**Needed from v10.6 (no display change; code and tests):**
1. **A nonlinear sequential scan type** (`scan = nonlinear_seq`): `slot.conform.chunk_vs_step` trivially equal; the fused persistent kernel timed by `perf.block_profile`, the filed footing booked until then.
2. **The gap hook** (`SecondBase.gap_substep`, CCET2 item 6) admitting `gap_form = own_line(n)`: the family's own lines at ξ = 0 in n substeps; `slot.conform.gap_fold`'s reference is that; test `sm.gap_is_line` (the hook equals calling `step` with the absent input, bit for bit under deterministic kernels).
3. **The `num.hard` exemption** (CCET2 O-4) for the schedule- and parameter-only comparisons here (the any-gap branch, ceil and clamp of n, the a_min max).
4. **Leaf classes** (CCET2 O-2): z is one leaf of class "joint" (both seats' inputs); a his-only drain is n.r.
5. **Operator rows on this slot:** the floor row as an additive fade (label), the pull reaching only through the floor (the n.s. cell drawn once), the absence flow and clock as the harness's.
6. **`iter.pad_identity`:** Δt = Δt^f = 0 on pad frames.
7. **`sets.equal_state`** on carried-across-gap numbers, with V-SM-j, V-SM-b and V-SM-m in `requires_cells`, and the R = 1 cell as a gate cell.
8. **Determinism** (CCET2 O-3): deterministic matmul and tanh; the fused kernel's reduction order fixed; same-key control run.
9. **Exact σ_max** of U and V per optimiser step (ET5's helper reused).
10. **Logs and price rows:** §7's diagnostics (validation only, read by nothing); §8's κ̂ and memory rows; the [P-EU4] column in B.10.

---

## 12. Standing items from the ET critiques that touch any new family, with where each sits

(No ET parent; these are the v10.5/v10.6 objections that would apply to J-sm if not met.)

| Item (critic) | Repair here | Where |
|---|---|---|
| value coverage holes; `hard_exercised` (CCET1 ET1-S1) | no act path, so no draw-taint route exists; every hard op is schedule-only and registered | §11 items 3, 8 |
| leaf undefined (CCET2 O-2) | z one leaf, class joint | §11 item 4 |
| determinism and tolerances (CCET2 O-3) | deterministic kernels; same-key control; fp32 scan | §7, §11 item 8 |
| `num.hard` raises every pass (CCET2 O-4) | exemption for schedule-only comparisons | §11 item 3 |
| ghost slots K + 2 (all three) | not applicable: no ghost | §11 |
| one gap composition; real frame never read with a gap flag (CCET2 §2.2, CCES1) | the absence is the same line at ξ = 0; no gap flag exists in any parameter | where-list; §3 |
| pad frames as identity (CCET2 item 7) | Δt = 0 on pad frames | where-list |
| a live change of a row reaches only what is written after it (CCET3 on ϑ_N) | a live change of r_min or the pull acts from the next frame on z as it is; nothing is stored under an old level | §4 |
| the pull's destination never moved by a write (CCES3, ET5) | there is no write; z̄₀ is the pull's | §4 |

---

## 13. Configuration rows for [P-EU4] (one row per switch; nothing decided; no default)

| Switch | [P-EU4] J-sm |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `disclose.valued`, guests' templates, `attn.feeds`) | no place; nothing releases; no partner-specific parameter |
| **`ache.ages`** | no place (z is a position; nothing records how long a level has lasted) |
| **Erasing or overlaying; `cause_birth`, `write_depth`** | erase only (a new push moves the one position); overlay, `cause_birth`, `write_depth` n.r. |
| **The joint (pull, floor) row** | birth and drain at z₀ whatever the pull; (on, 0) ≡ (off, 0) n.s. (drawn once); at floor > 0 the destination z̄₀ under "only fades", a compromise under "moves" (labels, §4) |
| **The permanence floor** | an additive fade at r_min, not a clamp; collapses the resting set to one point; no level |
| **`seek.forecast`; L27** | no act path; routes S-1 (his forecast through z from her inputs), S-2 (the read's direct ξ° path to his forecast), S-3 the diagnostics' input projections (validation only); each "predictive, not causal; a guard, not a decision"; "on" n.r. |
| **`own.time`** | "moves" (the learned flow over κ_u(Δ)) and "only fades" (the floor alone) both representable; stopped clock: identity at both; H_∅ printed beside; no default |
| **`gap_replay`** | — (no replay) |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full drain z → z₀, independent of the pull; his-only drain n.r. (z is joint); `partner_maps` no place |
| **`omission.stings`** | n.s.: whether his unchanged readings move z is whatever the learned flow does; nothing timed; never pooled with other families' rows |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | as the harness's inputs (K4's masks act on the kept columns before E; word clause via his speech target at factor 1); no new site |
| **The singular evening; `keep_singular`; keep criterion** | no keep flag acts on z: levels n.s., `keep_singular` n.r.; G5 line "a moment can move the position only as far as the flow lets it" |
| **ϑ_N** | no site (no body, no acts) |
| **Principle 3** | `strong` live (her body map on both seats); `complete` booked, labelled broader; nothing bounds mirroring (D171); the Lipschitz bound limits the state's step, not any output, and is not there to prevent copying |
| **Drawing** | every n.r./n.s. cell not drawn and printed; the floor and pull rows as the harness draws them |

---

## 14. What could reach Claude

Nothing. No z, rate, time constant, resting set, line attractor score or diagnostic produces text or enters a prompt (`guard.no_prompt`). **No fixed text for Claude is proposed.** Every route to the forecast handle is registered (§13).

## 15. Left open (recorded)

- **Whether forecasting 2–30 s, on chained lives and synthetic gaps, makes any direction slow** is untested: at birth no direction is slow, so the gate's bars decide whether the state is alive.
- **P3(d):** under `sm.lip = one` the absent flow cannot hold two isolated resting points; whether that costs anything on Seamless is A2's reading.
- **H_∅** truncates world time on very long absences; the sensitivity print is the only check here.
- **The fused kernel** is unmeasured; the filed launch-bound price is booked.
- **Joins** with ET2's body and with J-vp's projection are named, not written.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
