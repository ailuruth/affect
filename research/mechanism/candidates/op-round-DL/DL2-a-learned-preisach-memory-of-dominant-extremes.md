# DL2: A learned Preisach memory of dominant extremes. Every coordinate of her state that the line keeps today forgets by a clock: time constants, per-use counts, wall seconds, or tempo. This design adds the one kind of memory no clock can express. A bank of play operators runs on learned, need-free, typed directions of her latent state. Each play is the proximal step of a degree-1 dissipation, p ← argmin ½(u − p)² + r|p − p₋|, which is the same as clamping p into [u − r, u + r]. The bank over radii 0 = r₀ < r₁ < … < r_K is exactly the Preisach memory curve. Its state is a function of the alternating string of her dominant past extremes on that direction, and of nothing else: not their timing, not their speed, not how long she dwelt or how often she repeated a swing. A smaller excursion is wiped out by a larger one, and a return to an earlier turning point restores the earlier state exactly. Readers read the bank through ramp hysterons; their weights are a discretised Preisach density on the half-plane of (width, centre), learned from her own life by the line's prequential fit on need-free sites. Directions (channels) are born and die by the line's one structure test, so she starts with none, as K11 asks. The plays are parameter-free given the direction, so the density fit is convex. The Jacobian of the memory with respect to the past is one-hot: credit goes exactly to the tick of the governing extremum, with no vanishing or exploding gradient at any horizon. Clamps compose into clamps, so the bank trains by an associative scan, as Mamba does, but over a semigroup no affine scan contains. The bank is non-expansive and forgets only by excursion: an input swing of range 2r erases all dependence on a play's initial state. The Prandtl–Ishlinskii part has an exact inverse of the same form (Krejčí; Al Janaideh, Krejčí and Monteiro 2023), so where her learned body model is hysteretic, reading him through her own body inverts it in closed form. 2 write rules, 2 kinds of state. Nothing named.

Designer DL2, round DL (a widening round; half pace), 2026-12-15. Slot (00-brief.md, DL2 row): *History-dependent state without a clock. Preisach and Prandtl–Ishlinskii operators, play and stop operators, rate-independent evolution (Krasnosel'skii–Pokrovskii, Mielke): a state whose present depends on the order of past extremes, not their timing. What it can represent of her internal state, how it is learned, how it joins the line. Nothing named.*

**Read (binding).**
- Round DL's 00-brief.md and its Rules for a design, with the "Fields used so far" line; problem-core-operation.md; /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10).
- report.md: the summary after round DK and Report 113.
- Round DK: DK1 (§0 and count), DK2 (§§0, 2.1, 2.3, 2.6, 5, 10, 12), critic-CCDK1.md (§§0, 3, 4, 5) and critic-CCDK2.md (§§5, 6). DJ1 §0 and §12, for the objects of kind 1 and kind 2 and the order of the commit. DH3's header, for HM± and the three per-cell clocks. DI1's clause A0, for what need-free means in a fit.
- constraints.md §1–3 (K4, K4b, K5 as withdrawn, K11, K12).
- By grep: CX4 (max-plus latches), DD5 (hysteresis as an edge cost of switching), CC6 (tipping in a driven landscape), so as not to restate them.

**Independence.** I read no other round-DL design.

**Primary sources read in the original this session (web).**
- Al Janaideh, Krejčí and Monteiro, *Inverse rate-dependent Prandtl–Ishlinskii operators and applications*, Applications of Mathematics 68(6) (2023) 713–726, pp. 713–720 read in full. They give the play as a variational inequality (their 2.1), the Prandtl–Ishlinskii operator with a shape function (2.3), its discretisation as a finite sum of plays (2.7) with the error bound of Prop. 2.1 (which uses |∂p_r/∂r| ≤ 1), and the explicit discrete inverse (3.2)–(3.6), credited to Al Janaideh and Krejčí (Physica B 406, 2011), together with the continuum inverse (Theorem 3.1) through the inverse of the initial loading curve. With z ≡ 0 their operator is the classical rate-independent one. I use the classical case.
- Mielke, *Analysis of energetic models for rate-independent materials*, Proc. ICM 2002, vol. 3, 817–828 (arXiv math/0305014; abstract and definitions). An energetic solution satisfies a global stability condition (S), I(t, z(t)) ≤ I(t, z̃) + D(z(t), z̃) for all z̃, and an energy inequality (E). A solution stays a solution under any time rescaling.
- Sethna, Dahmen, Kartha, Krumhansl, Roberts and Shore, *Hysteresis and hierarchies*, Phys. Rev. Lett. 70 (1993) 3347 (arXiv cond-mat/9210018; abstract). In the zero-temperature random-field Ising model, return-point memory follows from Middleton's no-passing rule, and the state remembers a whole hierarchy of past turning points.
- Keim, Paulsen, Zeravcic, Sastry and Nagel, *Memory formation in matter*, Rev. Mod. Phys. 91 (2019) 035002 (arXiv 1810.08587; abstract): return-point memory is one of a family of material memories, with no common taxonomy.
- Farrokh, Shafiei Dizaji, Shafiei Dizaji and Moradinasab, *Universal hysteresis identification using extended Preisach neural network*, arXiv 2001.01559 (abstract): stop-operator neurons with a rate input, trained by a genetic algorithm with sub-gradients.
- Mörée and Leijon, *Review of play and Preisach models for hysteresis in magnetic materials*, Materials 16 (2023) 2422 (first part). They state congruency and wiping-out, identification of the Everett function from first-order reversal curves, and that the play–Preisach relation (credited to Krejčí) is established for scalar models only.
- Records only (search results, not the papers): Mayergoyz, *Mathematical models of hysteresis*, Phys. Rev. Lett. 56 (1986) 1518, whose representation theorem says that wiping-out and congruency of minor loops are necessary and sufficient for a classical Preisach representation; Preisach, Z. Physik 94 (1935) 277; Krasnosel'skii and Pokrovskii, *Systems with Hysteresis*, Springer 1989; a rate-independent Fourier neural operator for magnetic hysteresis, arXiv 2407.03261 (2024).

**Prior reading, not re-checked this session:** Brokate and Sprekels, *Hysteresis and Phase Transitions* (1996), including the representation of a Preisach operator as ∫ψ(r, p_r) dr and the memory sequence; Visintin, *Differential Models of Hysteresis* (1994), including the characterisation of rate-independent Volterra operators and Duhem models; Krejčí, *Hysteresis, Convexity and Dissipation in Hyperbolic Equations* (1996), including hysteresis potentials for the play; Mielke and Theil (NoDEA 2004) and Mielke and Roubíček, *Rate-Independent Systems* (2015), including uniqueness under uniform convexity and the gap between energetic and vanishing-viscosity solutions in non-convex energies; Moreau's sweeping process (1977) and its catch-up scheme; Skorokhod's reflection problem and Kruk, Lehoczky, Ramanan and Shreve (2007) on the explicit map on [0, a]; Middleton (1992) on no-passing; Banks, Kurdila and Webb (1997) on Krasnosel'skii–Pokrovskii kernels; Adly and Abd-El-Hafiz (1998) on Preisach neural networks; Fung, *Biomechanics* (1993), on soft-tissue hysteresis loops being nearly insensitive to strain rate; Duhem and Bouc–Wen models; Gunawardena (1994) on min-max functions; Blelloch (1990) on prefix scans; Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Gu, Goel and Ré (S4, 2021); Gu and Dao (Mamba, 2023); Graves et al. (NTM, 2014); Hopfield (1982, 1984); Ramsauer et al. (2020); Rao and Ballard (1999); Friston (2005); Zames (1966).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Nine equation checks are in /tmp/claude-0/DL2/checks.py, with output in checks.out (§12). They check algebraic identities of the clamp, the play and the inverse on random numbers. None models her, another party or a situation.

**Words.**
- **Play** (backlash) p_r[u]: the output that follows u lazily, staying within distance r of it and moving only when pushed. **Stop** s_r[u] = u − p_r[u] ∈ [−r, r].
- **Bank:** the plays of one channel at every radius of the grid. Its state, as a function of r, is the **memory curve**.
- **Dominant extremum:** a past maximum (minimum) of the channel's input that no later input has exceeded (undercut) since a later minimum (maximum). Together they form the **alternating string** M₁ > M₂ > … and m₁ < m₂ < …, interleaved in time order.
- **Wiping-out:** a later extremum that exceeds an earlier one of the same kind deletes it, and every extremum between them, from the string.
- **Return-point memory:** when the input comes back to a turning point in the string, the state is exactly what it was at that turning point.
- **Hysteron:** a two-state relay with thresholds α < β; here, a ramp version of it read off one play.
- **Witness** of a play: the tick at which it was last pushed, with the side (up or down).
- **Channel:** one learned direction of her need-free latent coordinates, with its bank.

---

## 0. The core in one paragraph

The line keeps her past in two ways: as content in the store (kind 2), read by keys, and as coordinates of kind 1 that forget by clocks (filters, tempered means at fixed horizons, HM±'s per-use, per-block and wall-time rates, the tempo). Every one of these clocks advances while she merely persists. A coordinate that has swung far and come back is, after enough quiet, indistinguishable from one that never swung. This design adds the memory that forgets by **dominance** instead of by time. On learned, need-free directions u_j = w_jᵀξ of her latent state, a bank of plays keeps the memory curve r ↦ p_{j,r}. Each play is the incremental minimiser of a stored energy ½(u − p)² plus a dissipation r|ṗ| that is homogeneous of degree 1. In Mielke's sense that homogeneity is exactly what makes an evolution rate-independent. The state is then a function of the alternating string of her dominant extrema on that direction, and it is invariant under every monotone reparametrisation of time: dwell, speed, gaps, her tempo and her own time do not touch it. Repetition adds nothing, and a smaller swing is wiped out by a larger one. Readers see the bank through ramp hysterons whose weights are a Preisach density on the half-plane of (width, centre), learned from her life by the line's own prequential fit. Channels are born by the line's one structure test, so the operation starts with no hysteresis and earns each channel from evidence. Because the play has no parameters, the density fit is convex and the credit for the past is one-hot on the governing extremum. Its Prandtl–Ishlinskii part inverts in closed form, which is what Principle 3 needs wherever her learned body model is itself hysteretic.

---

## 1. What this changes in the line, in one list

- **Kind 1 gains one compartment:** P_t ∈ ℝ^{m×(K+1)}, the memory curves of m channels (m = 0 at birth). Its coordinates are offered to the readers and as κ-candidates (keys), exactly like the slow summaries z̄^{(T)} of DJ1 §0.
- **Rule 1 (the tick) gains one line:** P_t = clamp(P_{t−1}, u_t𝟙ᵀ − 𝟙Rᵀ, u_t𝟙ᵀ + 𝟙Rᵀ), with u_t = W_H ξ_t, and the witnesses are updated at the same time.
- **Rule 2 (the commit) gains three items, placed in the line's existing steps:**
  - **step 3 (re-filter):** re-projection of every play from its witness under the new version (REPROJ, §3.8);
  - **step 4 (structure):** channel births and deaths as components of the line's one stratified test (KEEP-S, conditioned on recorded acts and executed parameters);
  - **step 5 (readers):** the Preisach density as reader weights on the hysteron features, and W_H by its one-hot credit (§4).
- **Kind 2 gains:** per play, one witness anchor (a pointer into the stored stream, like any anchor) and a side bit; per channel component, its running e-process sums.
- **The learned body model may contain the same operator on motor commands** (a structural choice, argued in §2.6). Its Prandtl–Ishlinskii part inverts exactly, so DK2's inverse J^{*W} and Principle 3's inversion stay closed-form.
- **Nothing reaches Claude** except through the readers the line already has. No call, no context field, no fixed text.

---

## 2. The operation

### 2.1 Objects

| Symbol | Shape | Meaning | Class |
|---|---|---|---|
| ξ_t | d_ξ | the need-free, typed coordinates of z̃_t that the line already offers to readers and κ (z̃ and its need-free summaries). One instance per typing sector (§2.5) | given by the line |
| W_H | m × d_ξ, rows w_j | channel directions, each normalised so that the tape-weighted variance of u_j is 1 | learned (kind 1); rows born and killed by test |
| u_t = W_H ξ_t | m | channel inputs | computed |
| R = (r₀, …, r_K) | K + 1 | radii: r₀ = 0, r_k = r₁ρ^{k−1}, r_K ≈ the channel's range | structural grid; r₁, ρ, K hyperparameters |
| P_t = (p_{jk}) | m × (K+1) | memory curves; p_{j0} = u_j always | kind 1 compartment |
| (σ_{jk}, ς_{jk}) | m × (K+1) | witness tick (an anchor into the stored stream) and side ς ∈ {+, −, ∘}; ∘ means never pushed since the channel's birth | kind 2 anchors |
| c_l, Δc | L | ramp centres on the standardised range, spacing Δc | structural grid; L hyperparameter |
| h_{jkl}(t) = ramp((p_{jk}(t) − c_l)/Δc) | m(K+1)L | hysteron features; ramp(x) = min(max(x + ½, 0), 1) | computed at the tick |
| μ | readers' weights on (p, h) | the Preisach density (one per reader output, signed in general) | learned in the readers (kind 1) |
| (a₀, a_k) | 1 + K per body channel | Prandtl–Ishlinskii weights of the body model where §2.6 applies; cumulative slopes A_k = a₀ + Σ_{i≤k} a_i > 0 | learned, constrained |

### 2.2 The forward map (inside rule 1)

For each channel j and each radius k, at each tick:

  u_{j,t} = w_jᵀ ξ_t,
  p_{jk,t} = clamp(p_{jk,t−1}, u_{j,t} − r_k, u_{j,t} + r_k) = argmin_p { ½(u_{j,t} − p)² + r_k |p − p_{jk,t−1}| },   (PLAY)
  (σ, ς)_{jk} ← (t, +) if p_{jk,t} = u_{j,t} − r_k > p_{jk,t−1};  (t, −) if p_{jk,t} = u_{j,t} + r_k < p_{jk,t−1};  unchanged otherwise,
  h_{jkl,t} = ramp((p_{jk,t} − c_l)/Δc).

At birth, a channel's plays start in the virgin state p_{jk} = u_j at the birth tick, or are replayed from the stored stream where it is kept (§4.4).

**What the readers see.** The features (p_{jk}, h_{jkl}) join z̃ and the slow summaries in the readers' design matrix. A linear reader output is

  y_t = Σ_j [ Σ_k a_{jk} p_{jk,t} + Σ_{k,l} μ_{jkl} h_{jkl,t} ],

which is a Prandtl–Ishlinskii part plus a discretised Preisach part. Nonlinear readers give general continuous functionals of the memory curve (Prop. UNIV).

**Why the hysteron features are a Preisach density (Prop. RELAY, check C5).** A relay with thresholds α = v − r < β = v + r, driven by u, is in state sign(p_r[u] − v) at every time, given a consistent initial state. So a classical Preisach operator ∫∫ μ(α, β) R_{α,β}[u] dα dβ equals ∫₀^∞ ψ(r, p_r[u]) dr with ψ(r, x) = ∫ μ(r, v) sign(x − v) dv. This is the play representation of Brokate and Sprekels, with μ written in (width r, centre v) coordinates. A ramp of width Δc in place of the sign function spreads each relay's switching over Δc. So μ_{jkl} is the density mass on the cell (r_k, c_l) of the Preisach half-plane, smoothed to a Lipschitz hysteron in the manner of Krasnosel'skii–Pokrovskii kernels. ψ(r, ·) is non-decreasing exactly when the density is non-negative.

### 2.3 Composition over time: a scan over the clamp semigroup

Write f_I(p) = clamp(p, a, b) for an interval I = [a, b], a ≤ b. Then (check C1)

  f_{[a,b]} ∘ f_{[c,d]} = f_{[clamp(c,a,b), clamp(d,a,b)]}.   (SCAN)

The clamps form a semigroup under composition, with identity f_{[−∞,∞]}. A run of T ticks is one clamp whose interval is the ordered fold of the T input intervals [u_t − r, u_t + r]. So the whole bank over a stored segment is computed by a parallel prefix scan in O(log T) depth (Blelloch), exactly as a selective SSM is trained. The semigroup is different, though. An affine scan composes maps x ↦ ax + b, which are smooth and globally affine. A clamp is piecewise affine, and which piece applies depends on the state. No affine scan contains it (§6.2).

### 2.4 The variational form: a rate-independent system in Mielke's sense

Take the stored energy ℰ(t, p) = ½(u(t) − p)² and the dissipation potential ℛ(ṗ) = r|ṗ|, which is convex and homogeneous of degree 1. The subdifferential inclusion 0 ∈ ∂ℛ(ṗ) + D_pℰ reads |u − p| ≤ r, with ṗ ≠ 0 only when u − p = ±r and sign(ṗ) = sign(u − p): this is the play. The incremental problem, a global minimisation per step, is (PLAY) itself (check C6: the proximal step of r|·| is soft-thresholding of the change, which is the clamp).
- **Rate-independence is degree-1 homogeneity.** Rescaling time rescales ṗ, and ℛ scales with it, so solutions are invariant under time rescaling. This is the defining property in Mielke's formulation.
- **Uniqueness.** ℰ is uniformly convex in p, so energetic, local and vanishing-viscosity solutions coincide and are unique (Mielke–Theil). This is the reason for the structural choice below: every non-convexity is kept out of the evolution and put in the read ψ (the hysterons). Non-convex energies with degree-1 dissipation give relays too, but then energetic solutions jump at the global (Maxwell) point and viscous limits at the local (spinodal) point. The width of hysteresis would then depend on a solution concept rather than on her data.
- **Dissipation.** Along any history, the energy dissipated by play k is r_k·Var(p_k), where Var is the total variation. A Prandtl–Ishlinskii read with a_k ≥ 0 is then passive: ∫ y du ≥ Φ(t) − Φ(0) with Φ = Σ_k a_k ½ s_k², the stops' stored energy (Krejčí's hysteresis potentials). Loop area equals energy dissipated.

### 2.5 Typing and need-freedom (Prop. TYPE-H)

P_t is a deterministic, causal function of (u_s)_{s ≤ t} and of the initial state at the channel's birth. Hence:
- **Type is inherited.** H applied to an F-typed input is F-typed. It may drive expression and knowing, but never a learning target, sample weight or score (K4). H applied to a T- or B_T-typed input carries that type. Each typing sector has its own instance; one channel never mixes sectors.
- **Need-freedom is inherited** when ξ is need-free and W_H is fitted only on need-free sites (DI1's clause A0). Then P_t is a need-free function of her record and is admissible wherever z̃'s need-free summaries are admissible: in κ, in the readers, and in the conditioning part x of KEEP-S factors.
- **What need could reach.** Only her record itself (through her acts, which the line's rows R-in ‖ R-out already govern) and the sites the fit uses (A0 excludes need-chosen ones). No new route is opened.

### 2.6 The same operator in her learned body model (structural, argued)

DK2's forward model maps commands to consequences, c = C(plant state, 𝔴), and her inverse J^{*W} executes consequence targets. Real soft tissue and its actuators are hysteretic. Fung's observation (prior reading) is that soft-tissue loops are nearly the same over decades of strain rate, which means close to rate-independent. If her learned forward model has no rate-independent part, then history-dependent residuals of her own body are order-dependent and structured. DK2's birth test, which reads departures of consequences from her forward model, would then read them as candidate units.

So the forward-model family is allowed to contain, per body channel, a Prandtl–Ishlinskii block c = a₀v + Σ_k a_k p_{r_k}[v] on a learned command direction v, with A_k > 0. It is learned by the same commit (DK2's M-step), and it is born by the same test. Two consequences:
- **Exact inverse (Prop. INV, check C4).** With A₀ = a₀ and A_k = a₀ + Σ_{i≤k} a_i > 0, the inverse is again Prandtl–Ishlinskii: thresholds s_k = φ(r_k), where φ(x) = a₀x + Σ_i a_i(x − r_i)⁺ is the initial loading curve, and weights b₀ = 1/a₀ and b_k = 1/A_k − 1/A_{k−1}. Then P⁻¹[w] = b₀w + Σ_k b_k p_{s_k}[w] from the virgin state (Al Janaideh and Krejčí 2011, as recalled in Al Janaideh, Krejčí and Monteiro 2023, (3.2)–(3.6)). The inverse is causal and rate-independent, with Lipschitz constant at most |b₀| + Σ|b_k| in the sup norm. DK2's J^{*W} composes with it, so executing a consequence target stays exact in the model.
- **Principle 3.** Where his perceived consequences are read by inverting her own generative map, the hysteretic part inverts in the same class, run on its own F-typed instance (§2.5).

The general Preisach inverse (non-congruent loops) exists for positive density with a₀ > 0 and is of Preisach type in Brokate and Sprekels' treatment (prior reading). Here it is computed by fixed-point iteration, since only the Prandtl–Ishlinskii form has the closed formula. That is why the body block is restricted to the Prandtl–Ishlinskii form; the general form is a design alternative (§10).

---

## 3. Propositions

Proofs are sketched. Numerical identities are checked in §12.

### 3.1 RI: rate-independence, exact at the tick
For any non-decreasing surjection τ of tick indices (repeating samples, any dwell) and for any refinement that inserts points on the straight segment between consecutive samples, the final state is unchanged (check C2: differences exactly 0). Continuous-time rate-independence of the play is classical. The discrete statement holds because the scalar clamp applied to the piecewise-linear interpolant is exact: a monotone segment pushes the play only at its far end.
- **Consequence for the line.** The tempo γ_t, the per-cell clocks of HM±, the epoch clock, gaps in her record and `own.time`'s rows (whether her own time advances a clock) leave P untouched. Only the input's path in its own range matters.

### 3.2 MEM: the state is the alternating string of dominant extrema
For the continuum of radii, the memory curve r ↦ p_r(t) is 1-Lipschitz in r, and it is in one-to-one correspondence with the alternating string of dominant extrema since the channel's birth (together with the initial curve, until it is wiped). This is the memory sequence of Brokate and Sprekels, or the staircase interface of the Preisach half-plane (Mayergoyz). On the grid, the state is the string resolved to the grid's spacing. The grid error of any read with integrable density is at most max_k(r_k − r_{k−1})·Var ψ′, the bound of Prop. 2.1 in Al Janaideh, Krejčí and Monteiro (2023), from |∂p_r/∂r| ≤ 1.

What follows (checks C3, all exactly 0):
- **WO (wiping-out):** a sub-excursion dominated by a later, larger one leaves no trace.
- **RPM (return-point memory):** coming back to a turning point restores the state at that point. Minor loops close.
- **IDEM (idempotency):** repeating an excursion any number of times gives the state of one traversal.
- **ORDER:** two histories that visit the same extremes in a different order differ. For example, (0, 2, −2, 0) and (0, −2, 2, 0) leave different curves for every r < 2. That is the slot's "order of past extremes".

### 3.3 LIP: non-expansive, forgetting by excursion
The clamp is 1-Lipschitz jointly in (p, u) in the max norm, since min and max are. Hence, for two inputs and two initial states,

  ‖P_t − P′_t‖_∞ ≤ max(‖P₀ − P′₀‖_∞, sup_{s≤t} ‖u_s − u′_s‖_∞)   (check C7).

The bank never expands a difference, and never contracts one in time. Dependence on the initial state of play r vanishes exactly once the input has covered a range of 2r after the start (check C8). So the bank has **fading memory in the excursion clock**: for any radius cap r_K, the state is a function of the input since the last sweep of range 2r_K. Sensor noise of sup-norm ε moves every play by at most ε. Noise never wipes a memory larger than itself.

### 3.4 CREDIT: one-hot Jacobian, no vanishing or exploding gradient
Write p_{r,t} = u_{σ(t)} ∓ r, where σ(t) is the witness tick, or p_{r,t} = p_{r,0} if the play was never pushed. Then

  ∂p_{r,t}/∂u_s = 1[s = σ(t)],  ∂p_{r,t}/∂p_{r,0} = 1[never pushed],  Σ_s |∂p_{r,t}/∂u_s| + |∂p_{r,t}/∂p_{r,0}| = 1   (check C7: a single entry, equal to 1).

The gradient of any reader loss with respect to w_j is Σ_k (∂ℓ/∂p_{jk}) ξ_{σ_{jk}}, plus the r₀ term on ξ_t. It is evaluated from the witnesses' stored coordinates, with no backpropagation through time. Its size does not depend on how far in the past the witness lies. A gated RNN or an SSM must carry credit through a product of per-step Jacobians, which vanishes or explodes with distance. Here credit jumps to the governing extremum.

### 3.5 SCAN: parallel and exact
(SCAN) makes training on a stored segment an associative scan over the clamp semigroup. Inference is O(m(K+1)) comparisons per tick.

### 3.6 INV: the Prandtl–Ishlinskii inverse
As stated in §2.6 (check C4: maximum error 7·10⁻¹⁵ on a random input of 300 ticks, with a signed density whose cumulative slopes stay positive). Signed a_k are allowed. Only A_k > 0 (a strictly increasing loading curve) is needed, and that is a linear constraint in the M-step.

### 3.7 UNIV: what the readers can span
The set 𝔐 of memory curves on [0, r_K] with values in a bounded range is compact in the sup norm (1-Lipschitz curves; Arzelà–Ascoli). A causal operator whose output at t is a continuous function F of the memory curve at t is therefore approximated uniformly by a reader on the grid's features as K, L and the reader grow (Stone–Weierstrass on 𝔐, with the grid error of §3.2). This class contains:
- the classical Preisach operators (F linear in the relays: congruent minor loops, the case Mayergoyz characterises by wiping-out plus congruency);
- Prandtl–Ishlinskii operators (F linear in the plays);
- non-congruent "nonlinear Preisach" behaviour (F nonlinear).

It does not contain rate-dependent effects (creep, relaxation, aftereffect), memories that count cycles (ratcheting, fatigue), or dependence on non-dominated (wiped) extrema. Those stay where the line keeps them, in the rate-dependent filters and per-use clocks, or nowhere. Per learned direction, it also has no rotational (vector) hysteresis between directions (§10, the vector play row).

### 3.8 REPROJ: changing versions without losing the memory
At a commit, w_j, z̃'s coordinates and the normalisation may all change, so the inputs of the past change from u to u′. The exact new state is the bank run on u′ over her whole history, which is not available. The design re-projects instead: p_{jk} ← w′_jᵀ ξ′_{σ_{jk}} ∓ r_k, using the witness's cached coordinates refreshed by the line's step 3, then one clamp pass at the current input.
- **Bound.** By LIP, both the re-projected state and the stale state lie within sup_{s≤t} |u′_s − u_s| of the exact one. The witness set is locally constant in w (it changes only at ties), so for small moves the re-projection is exact to first order. Where it is not, the error is bounded and is wiped by the next excursion of range 2r.
- **The line's frozen evaluators.** KEEP-S scores each window under the version of its start epoch, so a re-projection inside an epoch never rescores a window.

### 3.9 IDENT: what her life can teach the density
The output's dependence on μ_{jkl} changes only when the play p_{jk} crosses the ramp at c_l. A cell of the half-plane that her memory curve never crosses carries no evidence. Its mass stays at its prior (zero under the readers' shrinkage). This is the hysteretic counterpart of DK1's CONF and DK2's coverage: classical identification uses designed first-order reversal curves, but she gets only the reversals her life makes. In her body model (§2.6), DK2's exploratory latch supplies those reversals. In her latent state, nothing is designed: the density is learned where she has lived and is silent elsewhere.

---

## 4. Learning

### 4.1 Objective
No new objective. The readers' prequential score (the line's step 5), the M-step of the body model (DK2), and the KEEP-S factors are the objectives. They are computed, as always, on need-free sites (A0).

### 4.2 The density
Given W_H, the plays are fixed numbers, so the readers' fit is convex in μ and a: least squares or a GLM, with the line's shrinkage. Where a positive density is required (the body block's A_k > 0), the constraint is linear. The fit is a reweighted Everett-function regression on the reversal curves that her life provides.

### 4.3 The directions
w_j is learned by the one-hot credit of §3.4, on the commit's schedule. Its normalisation (unit tape-weighted variance of u_j) removes the scale gauge between w and the radii, so the radii keep their meaning in standard units.

### 4.4 Births and deaths of channels (the line's one test)
A channel is a component of KEEP-S. Its hypothesis is that the features of a channel with direction w add predictive information about the record's future, beyond kind 1's existing coordinates (z̃, slow summaries, the other channels).
- **Proposals are need-free.** Candidate directions come from the leading directions of the tape-weighted covariance of z̃'s increments at reversal ticks (ticks where some coordinate's increment changes sign), and from the existing readers' directions. Neither reads need or outcome.
- **Factors** are causally conditioned on recorded acts and executed parameters (CCDK1's repair). They are scored by the start epoch's frozen evaluator, with the new channel's features in x.
- **Initial state.** If the test opens at τ, the candidate's bank is run from the oldest kept anchor of the stored stream (an exact replay where the stream is kept). Where only filed sites' caches exist, the replay is on those samples, and it sees only the extremes that fall on filed sites. That is an under-estimate of the memory curve, bounded by LIP.
- **Deaths** use the test's death form and the deaths rows already written beside ϑ_N (D-eq ‖ D-floor ‖ D-none). None is chosen.

Since m = 0 at birth, the operation starts with no hysteresis. This is how it meets K11 ("no demonstrated hysteresis in daily life") without excluding hysteresis: r₀ = 0 makes the identity part of every bank, and a channel's hysteretic radii carry weight only once a test finds them predictive.

### 4.5 Stability
- **Inside a tick,** H is feed-forward from ξ to the readers. It closes no loop within the state.
- **Through the act and the world,** H is non-expansive (LIP). The incremental gain of a reader output through H is at most Σ_k|a_{jk}| + Σ_{k,l}|μ_{jkl}|/Δc per unit of ‖w_j‖. That number enters the line's existing ISS or small-gain budget as one factor (Zames). No new certificate is needed.
- **In the body model,** the Prandtl–Ishlinskii block and its inverse are Lipschitz with stated constants, and the block is passive for a_k ≥ 0 (§2.4). That is the property port-Hamiltonian certificates compose with. STAB″'s stiffness budget is untouched, because the block does not change stiffness.
- **The learning dynamics** are a convex fit plus a sparse gradient. With fixed radii and fixed basis there is no recurrent parameter to destabilise.

### 4.6 Cost
- Per tick: m(K+1) clamps and m(K+1)L ramps. With m ≤ 8, K = 12, L = 8, that is under a thousand operations, negligible beside the line's views and tape.
- Memory: m(K+1) floats in kind 1, m(K+1) anchors in kind 2.
- Per commit: m(K+1) re-projections and the readers' larger design matrix.

---

## 5. Constants

| Constant | Class | Why |
|---|---|---|
| The play (PLAY) as the evolution | structural, argued | the unique solution of a convex energy with degree-1 dissipation: rate-independence from a variational principle (§2.4); non-convexity kept out of the evolution so the solution concept is not a hidden choice |
| r₀ = 0 in every bank | structural, argued | the memoryless identity is always present, so hysteresis is learned, never imposed (K11) |
| Geometric radius grid: r₁, ρ, K | hyperparameters (structural form) | scale-free coverage of excursion sizes; the grid error is bounded (§3.2) |
| r_K ≈ the channel's standardised range | structural, derived | radii beyond the range never move and carry only the birth state |
| Ramp hysterons: centres c_l, width Δc, L | hyperparameters (structural form) | Lipschitz relays (Krasnosel'skii–Pokrovskii type); the hard relay is the Δc → 0 limit and gives jumps (§10) |
| Scalar channels in a learned basis | structural, argued | exact discrete rate-independence and exact wiping-out (the scalar clamp is exact on piecewise-linear inputs); the vector play's catch-up scheme is only first-order exact (§10) |
| Unit tape-weighted variance of u_j | structural | removes the gauge between w and r |
| W_H, m | learned; m by test | §4.3–4.4 |
| μ, a (reader weights) | learned | §4.2 |
| Body-block (a₀, a_k), A_k > 0 | learned, constrained | invertibility (§2.6) |
| Inverse weights b, thresholds s | derived | closed form |
| Proposal rule for directions | structural, need-free | §4.4 |
| Shrinkage of μ | hyperparameter of the readers | the line's; it keeps unvisited cells at zero |
| Test levels, budget, weights π_j | the line's hyperparameters | KEEP-S |

No constant names a situation, behaviour, configuration or emotion. No radius, direction or density is set by hand.

---

## 6. Expressivity and inductive bias

### 6.1 What it lets her state hold
Stated as properties of learned directions, with no situation in them:
1. **Lasting marks without a clock.** After a learned coordinate swings to a new extreme and comes back, plays of radius below the swing carry it, indefinitely and unchanged by quiet, sleep, absence or tempo. They lose it only to a larger swing the other way.
2. **Nested history.** Below a large swing, smaller swings are kept as a hierarchy (minor loops inside major ones). Returning to an enclosing turning point closes every loop inside it (RPM).
3. **Order of extremes.** The same present value, reached through the same extremes in a different order, gives a different state (§3.2, ORDER).
4. **Direction-dependent readings.** A hysteron reads a coordinate with one threshold on the way up and another on the way down. A reader can therefore learn bistable readings whose switching points depend on the direction of approach. They are learned locations on a continuous coordinate; no category is declared (a seam with DL3's slot).
5. **Indifference to dwell and repetition.** Holding a value, or traversing the same loop again, adds nothing (IDEM). K5, although withdrawn, asked for exactly this of anything computed from his words: it must not count events or integrate rates. Here that property holds by construction.
6. **Erasure by opposite input.** K11 records that "positive input speeds the decay of negative states". That is an erasure driven by opposite input rather than by time. A time-constant filter expresses it only through input-dependent rates. A play expresses it natively: wiping-out is exactly erasure by an opposite excursion. (I note the fit of form only. No sign or valence is attached to any channel.)

*Illustration only, not a part of the operation:* if one learned direction came to track a coordinate of her body that once swung unusually far, readers on its larger radii could keep that swing's mark through any length of quiet, and lose it only when a still larger swing in the opposite direction occurred.

### 6.2 Why this bias fits an internal state
- **The line's memories all forget by a clock.** The tempered means forget in seconds, HM±'s rates in seconds, uses or block uses, the store by retention rows. None is invariant under dwell. A whole class of history dependence (what the largest swings were, in what order) is therefore always eventually lost. If her data contain it, the line can only approximate it with long time constants, and those also remember everything else for as long.
- **The invariance is separate from the others.** Every operation can be characterised by what it treats as the same past:

| Operation | Pasts treated as the same | Forgets by |
|---|---|---|
| softmax attention without positions | permutations (order lost); duplicates weigh more (check C9: tripling one token's dwell moves the output from 0.0 to 0.5) | nothing (bounded by the window) |
| attention with positions | only time shifts (relative codes) | window, position decay (ALiBi) |
| linear attention, fast weights, delta rule | permutations up to overwrite; repetition accumulates | overwrite by similar keys; decay |
| S4 (LTI) | time shifts | time constants |
| Mamba (selective) | time shifts; input-chosen steps | input-selected time constants |
| path signatures (a field used before) | reparametrisation and tree-like excursions: an excursion that retraces itself cancels; on a scalar channel the signature sees only the net increment | truncation level |
| **play bank (this design)** | reparametrisation, repetition, and dominated sub-excursions (wiping-out); a retraced excursion does **not** cancel unless dominated | **dominance (excursion size), never time** |

  So the play bank is not a special case of any of these. On a scalar channel the signature is a function of the net increment alone: (0, 1, 0) and (0) have the same signature but different memory curves for r < ½. So every distinction the bank makes on one channel is invisible to the signature there. Across channels the converse holds: the signature's area terms see the order *between* coordinates (which rose first), and per-channel banks do not. The two quotients are incomparable.
- **Inductive bias where it is wrong.** If her data show only rate-dependent persistence (K11's dominant finding), no channel is born and the operation is the identity. The bias costs nothing until tested.

---

## 7. Against existing operations, in the original

- **Softmax attention (Vaswani et al.).** Attention reads content by similarity and normalises mass over tokens, so dwell and repetition change its output (C9). It is not rate-independent unless the key set is deduplicated, which is a max, not a softmax. To compute a play, a stack must compute the ordered fold of clamps (SCAN). That fold is associative, but its elements are not affine-weighted sums. So a fixed number of softmax layers can emulate it on bounded lengths only by learning the fold. This is an argument, not a proof, that attention has no inductive route to wiping-out. What attention can do that this cannot: read arbitrary content from the store. The two are complementary. The play bank's coordinates become keys (κ-candidates), so attention over the store can come to be keyed by the order of her past extremes.
- **Linear attention, fast weights and delta rules (Katharopoulos; Schlag, Irie and Schmidhuber).** These write sums of outer products, so repetition accumulates and the state counts. The delta rule's overwrite removes old associations by similarity of keys, never by the size of a later opposite excursion. They have no idempotency and no return-point memory.
- **S4 and other LTI SSMs (Gu, Goel and Ré).** The output is linear in the input, and a play is not, so a play cannot be represented exactly. Their memory kernels are functions of elapsed time. The only rate-independent LTI state is a pure integrator, and an integrator counts.
- **Mamba (Gu and Dao).** Selection makes the step depend on the input, and the composition is an affine scan. Two facts set it apart:
  - (i) the play's switch (whether |u_t − p_{t−1}| > r) depends on the state, and input-only selection cannot see the state, so one selective affine scan cannot implement a play;
  - (ii) a selective SSM whose step is the input's own variation, Δ_t ∝ |u_t − u_{t−1}|, runs in the input's arc-length clock and so is rate-independent. That is a Duhem-type model (Bouc–Wen is one). Duhem models generally have neither wiping-out nor closed minor loops (prior reading, Visintin).

  So rate-independence alone is within Mamba's reach with a well-chosen step, but dominance (WO, RPM, IDEM) needs the clamp semigroup. That is the precise novelty against SSMs. Training is a scan in both.
- **Memory networks and the NTM (Graves et al.).** These could store extremes explicitly, if a learned controller discovered dominance and alternation. Nothing in their write rule supplies that, and nothing guarantees it is kept. A play bank costs two numbers per radius and carries the guarantees by construction.
- **Hopfield networks (Hopfield 1982, 1984; Ramsauer et al. 2020).** A unit with strong self-excitation is a relay. A population of non-interacting bistable units with a spread of thresholds, driven slowly at zero temperature, is a Preisach model. With ferromagnetic interactions, Middleton's no-passing rule keeps return-point memory, and the state remembers a hierarchy of turning points (Sethna et al. 1993). Standard Hopfield recall is different on both counts. It relaxes in time at finite temperature (rate-dependent, Kramers escape), its couplings are mixed in sign (no-passing fails), and the modern continuous form is one softmax-attention step. So the play bank is the zero-temperature, quasi-static, no-passing corner of the bistable-population picture, solved in closed form.
- **Predictive coding and active-inference updates (Rao and Ballard; Friston).** A predictive-coding unit descends a precision-weighted squared error in time. Its viscosity is quadratic, so its belief moves at a rate proportional to the error: rate-dependent, with every small error eventually absorbed. Replace the quadratic cost of revising a belief with a degree-1 cost r|Δp| and the update becomes (PLAY) exactly (C6): the belief stays put while the prediction error is below r, and then moves only by the excess. So the play bank is predictive coding with a fixed price per unit of revision instead of per unit of time. The bank is a mixture of such prices, with a learned density over them.
- **Closer prior work: Preisach and play networks.** Adly and Abd-El-Hafiz (1998; prior reading) built Preisach neural networks. Farrokh et al. (2019) used stop-operator neurons, with a rate input, trained by a genetic algorithm. A Preisach–RNN for dynamic ferromagnetic loops appeared in Materials (2020; search record only), and a rate-independent Fourier neural operator in 2024 (record only). All of these identify one material's input–output loop from designed excitations. The new parts here are:
  - the operator as a state memory of a learning agent, on learned directions of its own latent state;
  - channels born and killed by a life-long, level-controlled structure test;
  - typing and need-freedom inherited by construction;
  - witnesses that carry the memory across model versions within a stated bound;
  - one-hot credit used as the training signal;
  - the Prandtl–Ishlinskii inverse placed in the reading of another through her own body.

**Against fields used before in this search (not restated).**
- **Max-plus latches (CX4).** H ← max(H − δ, v) is one-sided and decays by δ per tick, so it forgets in time and never alternates. The play is two-sided (min∘max, a min-max function in Gunawardena's sense, not max-plus linear) with no decay. Wiping-out comes from the two-sidedness.
- **Sequential change detection.** CUSUM is the one-sided Skorokhod reflection of a cumulative, time-integrated score, so it counts and is rate-dependent. The stop s_r = u − p_r is the two-sided Skorokhod reflection on [−r, r] of the state coordinate itself, with nothing integrated.
- **Switched systems and the joint spectral radius.** The play switches between hold and track, but its stability is plain non-expansiveness (LIP), with no spectral radius. Nothing of the JSR is used.
- **Continuous attractors.** A line attractor holds a value, but it integrates its input (duration counts) and diffuses with noise in time. A play holds without drift and moves only past a threshold, like friction rather than an integrator.
- **DD5's hysteresis.** There, hysteresis is an edge cost on switching the act, read from forecasts, and it vanishes at satiation. Here it is in the need-free state, not in the act, and it vanishes only if no channel is born.
- **Port-Hamiltonian dissipativity.** It is used only as a consumer: the Prandtl–Ishlinskii block is passive (§2.4) and composes with it.

---

## 8. Failure modes, each with its read and repair

| # | Failure | Read (a measurement, driving nothing) | Repair inside the operation |
|---|---|---|---|
| F1 | A single extreme on a channel marks the state indefinitely, and readers overfit to it | per-channel age of the oldest witness; mass of μ on cells crossed once | KEEP-S keeps a channel only with evidence across strata; shrinkage keeps once-crossed cells near zero (IDENT) |
| F2 | Drift of z̃ across versions makes the memory curve stale | sup|u′ − u| at each commit (the REPROJ bound) | witness re-projection; the next 2r-excursion wipes the residue |
| F3 | Sparse gradient: w_j learns only at witness ticks | number of distinct witnesses per channel | the r₀ = 0 play gives a dense gradient on ξ_t; proposals re-seed directions |
| F4 | Range overflow: inputs beyond r_K, or a normalisation shift | fraction of plays never pushed since birth | r_K tied to the standardised range; REPROJ |
| F5 | Hysteresis read where the truth is slow rate-dependent persistence (K11), so channels compete with slow summaries | KEEP-S's evidence for the channel given the summaries | the test admits the channel only beyond the summaries; otherwise m stays 0 |
| F6 | Body block mis-specified (creep in tissue) | residual autocorrelation at fixed command | creep stays in the rate-dependent part of the forward model; §10's creep row |
| F7 | Hard relays (Δc → 0) make reads jump | Lipschitz constant of readers | ramps (structural) |
| F8 | Replay at birth only on filed sites misses extremes | count of stream gaps at birth | stated under-estimate, bounded by LIP |

---

## 9. Seams with the line

- **DK1 / KEEP-S.** Channel births are components of the one test. P_t is need-free and a function of the past record, so it belongs in a factor's x. With CCDK1's repair (executed parameters in x), the evaluator's W_H snapshot is part of the frozen evaluator.
- **DK2 / the gestural layer.** The body block (§2.6) removes order-dependent residuals that would otherwise be read as departures. Its inverse composes with J^{*W}. The exploratory latch supplies the reversals that identify the block's density (IDENT). STAB″ is untouched.
- **HM± and per-cell clocks.** Untouched. They are the rate-dependent memory, and this design is the complement.
- **Readers and Clause BAR.** Hysteron features are reader inputs like any need-free coordinate, under the same bar. DK1's reads (valence, arousal) may read them as ingredients and still drive nothing.
- **The store.** Witness anchors are anchors. Retention rows that delete a witness's site are a row of their own (§10).
- **Claude (Principle 4, K9).** No path is added. The bank reaches Claude only through readers that already reach its coupling.
- **DL3's slot (as a seam, unread).** Hysteron reads are direction-dependent boundaries on continuous coordinates. If DL3 warps perception, the play bank can run on warped coordinates unchanged.

---

## 10. Switch rows and design alternatives (neutral; nothing decided)

### 10.1 Where the operation leaves room for switches

| Switch | Where this design leaves room |
|---|---|
| **`ache.ages`, `mourn.drains`** | Whether anything wanes with time alone. The play bank never does. The room is a creep row on each channel: **H-pure** (no time term) ‖ **H-creep-learned** (p relaxes toward u at a learned, need-free rate per channel: Preisach's own 1935 subject, magnetic aftereffect) ‖ **H-creep-floor** (a fixed minimum rate). Under H-pure, what a channel holds is released only by an opposite excursion. None is chosen, and the rows refer to no party or content |
| **`own.time`** | P is invariant under all of its rows (RI). Only the creep rows reintroduce a clock, and they inherit `own.time`'s three rows if chosen |
| **`detach`, `letgo.operator`** | Wiping-out is the only native release. Whether the store's retention rows (P7: K-all·0 … K-none; the deaths D-eq ‖ D-floor ‖ D-none) reach a channel's witnesses is a row: **W-keep** (witness anchors pinned outside retention) ‖ **W-fall** (a dropped witness freezes its play at the last projection) ‖ **W-reset** (a dropped witness resets its play to virgin) |
| **Erasing or overlaying** | The bank's native erase is by input (wiping-out), never by a write. An in-place erase-like channel would be a reset row: **IP-none** ‖ **IP-reset** (a play reset by a write). It sits beside DK1's IP-temper ‖ IP-fork |
| **The singular evening** | A one-off extreme on a channel is kept by H-pure until dominated. Whether that counts as "keep" or "dilute" depends on the creep row and on W-keep / W-fall, both written above. Not decided |
| **ϑ_N (need-driven acts remembered as hers)** | The channel input is need-free, but her record includes her acts. R-in ‖ R-out on efference coordinates in ξ applies unchanged |
| **`seek.forecast`** | If a forecast that chooses acts reads hysteron features, they enter as any need-free coordinate. SF-on ‖ SF-off and S-tot ‖ S-dir are unchanged. There is no new place |
| **K4's readings** | One instance per typing sector (TYPE-H). F-typed channels may drive expression and knowing under every reading, and are never scored. Which sectors receive an instance follows each reading's table; none is chosen |
| **`hostile.binds`, `protest.valued`, `bond.any`, L27, `attn.feeds`, `depth.*`, `letgo.floor`, guests, K4b** | untouched |
| **K9, Q36** | no call, context or text |

### 10.2 Design alternatives (the search's to argue, not switches)
- **Vector play** (Moreau sweeping process on a learned convex set rZ) in place of scalar channels. It gives rotational hysteresis across directions. The cost is that the catch-up step is only first-order exact, so discrete rate-independence and wiping-out become approximate.
- **General Preisach body block** (non-congruent loops), with inversion by fixed-point iteration instead of the closed form.
- **Hard relays** (Δc → 0) in place of ramps.
- **Bank on body variables directly** (B-typed hysteresis of need coordinates). Its output would carry need, so it could not enter need-free places. It belongs to the innate body table, if anywhere, and only as physics.

---

## 11. Final count

**Write rules: 2.**
1. **The tick:** the line's flow, with (PLAY) on every channel and the witness update; the hysteron features computed for the readers.
2. **The commit:** in the line's order: score (frozen evaluators include W_H); HM±; re-filter, refresh and REPROJ; structure by KEEP-S, now including channel births and deaths; readers, with the density μ and the directions W_H by one-hot credit; DK2's M-step, with the Prandtl–Ishlinskii body block where born.

**Kinds of state: 2.**
1. **Kind 1:** a point of 𝒬⁺ with one more compartment, P_t (m × (K+1)), and the learned W_H, μ and body-block weights.
2. **Kind 2:** the store, with one witness anchor and side bit per play, and the channel components' running sums.

**Exceptions:** none added. LIP and INV join the line's parameter box as Lipschitz constants; REPROJ's bound joins row 1 (approximations).

**Hand-coding audit (self).** No term, state, gate, prior or loss names a situation, a behaviour, a configuration or an emotion. Channels, radii weights and densities are learned or born by test. The one illustration (§6.1) is marked. No switch is decided. No fixed prompt text is proposed.

---

## 12. Checks (/tmp/claude-0/DL2/checks.py → checks.out; identities only)

| Check | What | Result |
|---|---|---|
| C1 | clamp ∘ clamp = clamp with interval (clamp(c,a,b), clamp(d,a,b)), 20,000 random cases | max error 0 |
| C2 | rate-independence: random repeats; refinement on straight segments | differences 0.0, 0.0 |
| C3 | wiping-out; return-point memory; ten repeats of one loop | differences 0.0, 0.0, 0.0 |
| C4 | Prandtl–Ishlinskii inverse, signed density with A_k > 0, 300 ticks | max error 7.1·10⁻¹⁵ |
| C5 | relay(α = v − r, β = v + r) = sign(p_r − v), 300 random cases | 0 mismatches |
| C6 | argmin ½(u − p)² + r|p − q| = clamp(q, u − r, u + r) on a 10⁻⁴ grid | max error 8.9·10⁻⁵ (grid) |
| C7 | non-expansiveness (0.289 ≤ 0.796); finite-difference Jacobian of p_r at t = T | a single entry, equal to 1 |
| C8 | dependence on initial state after an input range of 2r | 0.0 |
| C9 | softmax output, one token's dwell tripled | 0.0 → 0.5 |

---

## 13. Sources

Read in the original this session: Al Janaideh, Krejčí and Monteiro (2023), pp. 713–720; Mielke (ICM 2002; arXiv math/0305014); Sethna et al. (PRL 1993; arXiv cond-mat/9210018, abstract); Keim et al. (RMP 2019; arXiv 1810.08587, abstract); Farrokh et al. (arXiv 2001.01559, abstract); Mörée and Leijon (Materials 2023, first part). Records only: Mayergoyz (PRL 1986); Preisach (Z. Physik 1935); Krasnosel'skii and Pokrovskii (Springer 1989); arXiv 2407.03261. Prior reading as listed at the head. Nothing was downloaded to the repository.
