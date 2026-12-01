# H3: Vortex Dyad, deeper — a learned, conservative flow that the two of them stir (IS-v2 round H; parent Fn1; parent's critics CF3, CF4)

Designer: independent round-H designer. Written 2026-12-01. Binding: round-H/00-brief.md; round-E/00-brief.md items 1–4 and pre-s7-fixes.md with its addendum (the shared answer set); the round-C to round-F shared findings in candidates.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first).

**Checks.** Claims marked **[ran tN]** were run in numpy/scipy in /tmp/claude-0/h3vortex/ (outside the repository); §11 lists the scripts. Results quoted from Fn1, CF3 or CF4 and not re-run are marked [Fn1], [CF3], [CF4]. [mem] marks prior work cited from memory.

**What changed from Fn1, in one list.**
1. The law of motion now has learned weights and keeps every conserved quantity: a learned near field per disc, a learned symmetric content factor between two tokens, and a context tempo. All three sit inside one rotation-invariant pair energy (§0.3).
2. The wall term is rebuilt so the ledger is exact and the wall holds. Every image term is regularised by the *mirrored* distance |1 − z_i z̄_j|, which equals the direct distance on the wall. CF3's suggested repair, exact unregularised images beside a regularised interior, still lets vortices out [ran t1]; the mirrored form does not in continuous time [ran t1c, t1d].
3. Every event that changes angular impulse is a counted ledger term: creation, merger, annihilation, drag, recycling, pinned-source work and the wall clamp. After each step a one-scalar projection restores the ledger value exactly. Training and living use the same integrator.
4. Turn-taking lives on its own geometry, the **rail**: a periodic half-plane where coaxiality is exact by construction. Echoes never stir the rail, so a lagged mirror cannot be read as exchange.
5. Exact zero is checked literally. No adapter, cache rank, trust variable or noise term sees a need's sub-threshold deficit. Need-made structure lives only in fast discs, with a stated afterglow.
6. Hurt brings missing forward from a capped debt, so long-run intake equals the leak. Fn1's default raised it 1.49× in my check [ran t5].
7. Slow and Kelvin discs are read by scale-corrected, motion-invariant set functions with nightly winding numbers, not by fixed probes. Training starts from pre-aged fields.
8. The shared answer set, exactly three snippets, the shared MediaPipe/webcam reader, hurt only on negative evidence answering her bid, the still face as negative evidence, load sharing scaled by relationship quality with mutual co-regulation, rejection sensitivity with the right sign, and gates on a 1 % slice before the main run.

---

## §0 The operation: INDUCE-L (learned, conservative induction)

### 0.1 In one line

Tokens are signed point vortices in P two-dimensional discs. A token never writes another token. It **moves** it, perpendicular to their separation, by a pair energy that is learned but rotation-invariant, symmetric and bilinear in the circulations. Inputs enter only as **impulses**, each making a pair with zero net circulation. Reading is by probes and by set functions over the structures. Whatever the weights, total circulation and **angular impulse** change only by counted events. On the rail, the impulse along the rail plays the same role.

### 0.2 Shapes

| Symbol | Shape | Meaning |
|---|---|---|
| Z | ℂ^{N×P} | positions of N slots in P unit discs |
| Γ | ℝ^{N×P} | signed circulation per slot per disc |
| σ² | ℝ_+^{N×P} | squared core radius |
| D | ℝ^{N×d}, d = 32 | dye: 29 learned content dimensions + 3 provenance coordinates (hers, his, room), shared across discs |
| ℐ_t | M impulses (ξ ∈ ℂ^P, J ∈ ℂ^P, d₀ ∈ ℝ^d, σ₀² ∈ ℝ_+^P) | the step's stirring, from a learned encoder S |
| B | K pinned vortices (μ ∈ ℂ, Γ^B, dye d^B) per need disc | needs (§4) |
| θ_law | per disc: spline coefficients c_{p,1..8}; global: U, V ∈ ℝ^{32×8}; tempo head | the learned law |
| Q | ℂ^{R×P} | probe positions (fast discs only) |
| Rail | N_r = 32 slots per rail, 2 rails; positions in a periodic half-plane | exchange geometry (§0.7) |

Output: updated (Z, Γ, σ², D), a reading Y (§0.6), and the step's **ledger** entries (§0.4).

### 0.3 The law

Per disc p (index dropped), write u_ij = |z_i − z_j|² and ũ_ij = |1 − z_i z̄_j|² (the mirrored distance; ũ_ij = ũ_ji, and on the wall |z_i| = 1 it equals u_ij). Define

  f_p(u; s) = −(1/4π)[log u + E₁(u/s)] + Σ_{m=1}^{8} c_{p,m} B_m(u),

with B_m cubic B-splines supported on u ≤ u_max = 0.5. The far field is therefore exactly the logarithm, and only the near field is learned. Define the content factor

  k_ij = 1 + tanh(D_iᵀ(UUᵀ − VVᵀ)D_j) ∈ (0, 2),

which is symmetric and indefinite: similar content can bind more strongly or less strongly than neutral content. The factor multiplies only the spline part.

The pair energy of the disc is

  H = Σ_{i<j} Γ_iΓ_j [ f^log(u_ij) − f^log(ũ_ij) + k_ij(b_p(u_ij) − b_p(ũ_ij)) ] − ½ Σ_i Γ_i² [ f^log(ũ_ii) + k_ii b_p(ũ_ii) ] + (pinned terms, same form),

with s_ij = σ_i² + σ_j² (s_ii = 2σ_i²), f^log the logarithmic part, b_p the spline part, and ũ_ii = (1 − |z_i|²)². Motion is Kirchhoff's, scaled by a context tempo τ_t that is frozen within a step:

  Γ_i ż_i = −2i τ_t ∂H/∂z̄_i,  τ_t = exp(clip(h_τ(Φ_{t−1}), ±log 3)).

With every learned part at zero, this is the regularised point-vortex system in the disc with its circle-theorem images. The self-term gives a lone vortex its known orbit Ω = Γ/(2π(1 − r²)) **[ran t1: 0.21221 = theory to 16 digits]**.

**Proposition L (ledger), for any learned weights.**
(i) Σ_i Γ_i is changed only by events (§0.4).
(ii) H is invariant under z ↦ e^{iφ}z, so Σ_i Γ_i Re(z̄_i ż_i) = 0 identically, and the angular impulse A = Σ_i Γ_i|z_i|² is a constant of the motion. **[ran t1c: velocity equals the Kirchhoff gradient of H with spline and content factor, to 6e-10 by finite differences; the identity Σ Γ Re(z̄ v) = 1.6e-16.]**
(iii) A is quadratic, so the implicit midpoint rule conserves it exactly once its equation is solved. **[ran t6, learned law, 24 vortices, 2,000 steps: relative drift 2.5e-7 with 3 fixed iterations, 5.9e-9 with 6, 1.2e-14 solved to 1e-13 (10.7 iterations on average).]**
(iv) The projection of §0.5 makes the ledger exact at any iteration count.

**Proposition W (the wall holds).** On |z_i| = 1, the gradient of f(u_ij) − f(ũ_ij) with respect to z̄_i is f′(u)·z_i(1 − |z_j|²), which is radial, so the velocity it induces is tangential. This holds for every f, including the learned spline, because u = ũ there. The self-term depends on |z_i| only, so it too moves the vortex tangentially. Normal velocity therefore vanishes on the wall and grows smoothly away from it, and in continuous time no vortex reaches the wall.
- **[ran t1d]** Normal velocity at r = 0.999999 was at most 1.7e-6 (proportional to the distance), against a typical tangential speed of 0.26.
- **[ran t1c, t1d]** 16 random vortices, Γ ∈ ±[0.5, 1.5], dt = 0.005, 3 iterations plus projection: **0/30 crossed over t = 20** at σ = 0.05 and at σ = 0.1, and 0/30 with cores spreading to σ² = 0.04.
- Fn1's scheme, rerun on my setup over t = 6: 0/10 at σ = 0.05 and 2/10 at σ = 0.1 (CF3 found 3/10 and 8/10 on its own setup).
- **CF3's repair, unregularised exact images beside a regularised interior, still crossed: 2/10 at σ = 0.05 and 3/10 at σ = 0.1 over t = 6 with 3 iterations; with the solver converged (dt = 0.001, tolerance 1e-12) 1/10 and 4/10 crossed** [ran t1, t1b]. The cause is a mismatch: near the wall a close neighbour's direct pull is softened by its core, but its image's push is not. Mirrored regularisation removes the mismatch.
- **In discrete time a step can still overshoot:** at dt = 0.02 (4× larger) 2/30 runs crossed [ran t1d]. The integrator therefore carries a step rule and a counted clamp (§0.5).

### 0.4 Events, each a counted ledger term

| Event | Rule | Σ Γ | Change of A (counted exactly) |
|---|---|---|---|
| **Creation** (impulse J at ξ) | z_± = ξ ± (iJ/\|J\|)ℓ/2, Γ_± = ±\|J\|/ℓ, ℓ = c_ℓσ₀; Σ Γz = iJ exactly | 0 | ΔA = 2Re(i ξ̄ J): the moment of the push about the centre |
| **Same-sign merger** (overlap ω_ij = exp(−u_ij / (c_m s_ij))) | weaker gives δ = η_m ω Γ_j Δt; stronger moves to the circulation-weighted centroid | 0 | ΔA = −Γ_iδ\|z_i − z_j\|²/(Γ_i + δ) **[ran t4: −1.8028395321898e-2 measured = ledger to 15 digits; Σ Γz unchanged to 6e-17]** |
| **Annihilation** (opposite sign) | both lose δ = η_a(1 + ρ_a q_j χ_cross) ω min(\|Γ_i\|, \|Γ_j\|) Δt, with χ_cross = 1 when the two differ in dominant provenance, else 0 | 0 | ΔA = −δ sgn(Γ_i)(\|z_i\|² − \|z_j\|²) |
| **Drag** | Γ ← Γe^{−α_pΔt} | scaled | A ← A e^{−α_pΔt} |
| **Core spreading** | σ² ← min(σ² + 4ν_pΔt, σ²_max) | 0 | 0 (A has no σ) |
| **Recycling** | a new pair takes the two slots of least \|Γ\|; their content is first merged into the nearest same-sign slot | 0 | merger term |
| **Pinned work** | fixed sources (needs) | 0 (free field) | 2Δt Σ_i Γ_i Re(z̄_i^{mid} v_i^{pin}(z^{mid})) **[ran t4: −2.097454796380e-3 measured = ledger to 13 digits]** |
| **Wall clamp** (last resort) | \|z\| ← min(\|z\|, 1 − 10⁻⁴) | 0 | Γ_i(\|z_new\|² − \|z_old\|²), logged |

Dye mixes only through merger and annihilation, in proportion to the circulation moved.
- **Kelvin discs** (α = 0) change circulation only by the events above, and are written only at night.
- **Need discs** carry the pinned sources (§4) and are fast drag discs.

### 0.5 Integrator (the same in training and in living)

- **Field step:** Δt = 40 ms, one implicit-midpoint step. The midpoint equation is solved by 3 fixed-point iterations, warm-started from the previous step's velocity.
- **Step rule:** if the predicted step moves any vortex radially by more than a quarter of its distance to the wall, or if the fixed-point residual exceeds 10⁻⁴ of the step, the step is halved, at most twice, and the halving is logged. The clamp of §0.4 is the last resort and is logged.
- **Projection:** z_i ← z_i(1 + εΓ_i), with ε the small root of A(ε) = A_ledger. A(ε) is quadratic in ε with leading coefficient 2Σ Γ_i²|z_i|² > 0, so a small discrepancy always has a root. This makes A equal the ledger to rounding. ε is logged, and a growing ε is a health alarm.
- **Gradients:** through the solved midpoint equation by the implicit-function theorem, with an adjoint fixed-point solve of 3 iterations. The projection is differentiated directly.
- **Precision:** positions and circulations in fp32 live and in training, with offline fp64 replay for audits; heads in bf16.

**[ran t1c]** At dt = 0.005 with 3 iterations, the pre-projection drift was at most 2.8e-8 per step, and the projection removed it.

### 0.6 Reading

- **Fast discs (lifetimes ≤ 10 min), by probes:**
  - per probe and disc: velocity w(q) (2 numbers), vorticity ω(q) = Σ Γ_j e^{−|q−z_j|²/σ_j²}/(πσ_j²), and strain;
  - per probe: dye c(q) = Σ|Γ_j|g_j D_j / (Σ|Γ_j|g_j + ε).

  These are kernel attention with moving keys. I claim nothing new for the read (CF3, CF4).
- **Slow and Kelvin discs, by sets (CF4 O4):** a two-layer set transformer over the top-32 structures by |Γ|. Each structure gives (|Γ|/Σ|Γ|, sign, σ², |z|, D). Each pair gives (relative angle, distance, winding w_ab). The winding w_ab = (1/2π)∫ d arg(z_a − z_b) is accumulated over the last night and the last day; it is the abelian shadow of the braid of world-lines (C3/E1 graft, §10.4).
- **Scale correction (CE2 X1):** every slow read is normalised by the disc's Σ|Γ|, and RMS statistics are frozen at the end of training. The live/training ratio of each band's norm is monitored.
- **Invariants per disc:** H, enstrophy Σ Γ²/σ², A, the participation ratio of |Γ|, the travelling-pair fraction, the orbiting-group fraction, and mixed-provenance density.
- **Rail features:** see §0.7.

### 0.7 The rail (exchange geometry)

A rail is a periodic half-plane: x ∈ [0, L), y > 0, with the wall at y = 0. A vortex at height h is half of a pair whose other half is its mirror image. So the rail keeps the "pairs only" rule (zero net circulation counting images) and needs only N_r slots. The Green's function is the periodic row with its image row:

  u − iv at z from vortex j = (Γ_j / 2iL)[cot(π(z − z_j)/L) − cot(π(z − z̄_j)/L)],

with the same mirrored near-field spline. A rail vortex travels at about Γ/(4πh) along x.
- **Ledger:** x-translation invariance conserves the rail impulse P_r = Σ Γ_i y_i exactly, under any Runge–Kutta or midpoint step. It changes only by creation (Γh per push), merger, drag and recycling.
- **Coaxiality is exact by construction:** every pair on the rail is symmetric about the axis. Fn1's rare coaxial event is the only case here (CF3 O6).
- **Leapfrog on the rail [ran t3, L = 40]:** two same-sign vortices at heights h₁ < h₂ leapfrog (the lead is bounded, changes sign repeatedly, and its maximum is set by the ratio) for h₁/h₂ ≥ 0.18. At 0.17 and below they separate and the faster one **laps** the slower around the ring. The ratio-0.15 run reached half the ring and lapped. The threshold is the same as Love's 3 − 2√2 ≈ 0.172 [CF3 confirmed 0.17–0.18 in the free plane].
- **Periods [ran t3]:** κ(α)h₂²/Γ with κ ≈ 71, 17 and 5.6 at α = 0.2, 0.3 and 0.5 (h₂ the outer height). Fn1's and CF3's 70.1, 16.7 and 5.65 are these κ, i.e. periods for an outer half-width of 1 at Γ = 1. With an outer full width of 1, as in t3, periods are 4× shorter (17.8, 4.2, 1.4). A tight ring (L = 8) gave the same period at α = 0.3.
- **Rail features:** the lead ℓ_t, the wrapped x-difference between her and his most recent rail vortices, weighted by recency and |Γ|; dℓ/dt; the bound/lapping indicator (|ℓ| bounded below L/4 over the last period); the lap count; and the rail impulse by provenance.

### 0.8 What the learned conservative law computes, and what no weight can make it do

Each item holds for any S, readout and θ_law.

1. **Kind of joint motion by the sign product.** Two vortices of the same sign turn about each other; two of opposite sign travel together. Restated in pair terms, as CF3 O6 asks, since inputs only ever make pairs:
   - a pair re-made at the same place after a lag (a mirror) forms a **co-travelling train** that leapfrogs: CF4 counted 148, 12 and 2 lead changes at lags of 0.5, 2 and 5 travel times;
   - an opposite impulse at the same place (a complement) separates **back to back** for good [CF4];
   - opposite pairs made facing each other **collide**.

   Which flow a given pair of acts makes depends on where and how S places the pairs, and S learns that.
2. **Partner exchange with a threshold.** Head-on pairs swap partners for offsets up to **0.95 pair widths** and keep their partners at 1.0 and above **[ran t2: swap at 0, 0.3, 0.5, 0.7, 0.8, 0.85, 0.9, 0.95; kept at 1.0, 1.1, 1.3, 1.5, 2.0]**, in agreement with CF3's "below about 0.9". Fn1's "1.5" is withdrawn. A collision exchanges partners; a graze only deflects.
3. **Holding (new; CF3 "cannot hold still").** Where the learned near field has f′(d*²) = 0, a dipole of width d* stands still and a same-sign pair at d* does not turn. **[ran t4: spline bump (0.06, centre u = 0.36, width 0.15); roots at widths 0.487 and 0.551; at 0.487 the speed is 3e-4, against 0.327 under the plain log kernel.]** Between the two roots the pair travels **against** its impulse. So the law can make some acts hold where they were made and others travel; the width S gives an act decides which.
4. **The rhythm's threshold is learned.** With the plain kernel, coaxial pairs leapfrog from width ratio 0.18 [ran t7]. With the outer pair's width 1, a spline bump of +0.04 centred at separation 0.45 makes them leapfrog at every ratio tested down to 0.12 (not resolved further); −0.04 moves the threshold to between 0.20 and 0.24 [ran t7]. How much dominance an exchange tolerates before it breaks is a learned property of the law, not a constant of nature.
5. **Content-selective coupling.** k_ij makes similar content turn about itself faster and travel faster as a pair, or slower if UUᵀ − VVᵀ says so. In the free plane, two tokens alone never approach or separate under any learned law: their separation is a constant of motion for any radial pair energy. Content therefore decides *how fast* things turn and *whom they meet among the rest*. It cannot pull two tokens together directly; merging needs a third body or the wall. This replaces CF4's "content-blind after injection" with a precise statement of what content can do.
6. **Tempo without bookkeeping.** τ_t speeds or slows the whole flow by context. It changes how fast things happen, never what was put in.
7. **An exact ledger.** By Proposition L and §0.4, A_t = A₀ + Σ(creation moments) + Σ(pinned work) + Σ(merger) + Σ(annihilation) + Σ(clamp) − (drag), to rounding. Net stirred circulation is zero forever. No weight can drift these.
8. **Coarsening as consolidation.** Same-sign merger moves circulation to larger structures. Fn1's count (200 vortices of ±0.5 become 102 structures by t = 60, mean |Γ| 0.98) [Fn1] was not re-run here.
9. **Capture with exact release.** A pinned source sweeps free structures round its site at Γ^B/(2πr²), selecting by orientation and, through k(d^B, D_i), by content. At Γ^B = 0 its contribution is exactly zero **[ran t4: a run with the source at Γ^B = 0 and a run with no source were bitwise identical after 2,000 steps]**.

**No weight can:**
- create net circulation;
- change A or P_r outside the counted events;
- make two isolated tokens approach;
- erase a Kelvin structure except by annihilation;
- make a lone vortex in a disc stand still off-centre (it orbits; CF3 O7, corrected in item 1's wording).

### 0.9 Cost

A pair term (direct + mirrored + spline + content factor) is about 120 flops. Per evaluation:
- self field 256² × 40 = 2.6 M pairs;
- one relationship field 128² × 16 = 0.26 M pairs;
- rails negligible;
- total ≈ **0.35 GFLOP**.

A step is 3 evaluations, about 1.05 GFLOP forward. The content factor uses rank-8 projections precomputed per slot, so it costs 16 flops per pair. Memory is O(NP) for the state, with an O(N²P) transient unless the kernel is fused.

### 0.10 Training the operation

- Gradients flow through the solved midpoint by the implicit-function theorem.
- Windows are ≤ 8 s with multiple shooting (each window starts from the model's own detached field).
- A finite-time Lyapunov penalty applies above λ* (one tangent JVP per step).
- Drag and diffusion are learned within innate boxes; the near-field splines are learned with a curvature penalty.
- **Integrator jitter:** each window draws its iteration count from {3, 4, 6}, so readouts never depend on solver detail (CF3 O3).
- Readouts that must survive chaos read sets and invariants (§0.6).
- Credit beyond a window: §7.2's cross-interaction loss through a short differentiable night, and evolution strategies for the consolidation constants (CF3 O4).

### 0.11 Failure modes

1. **Inert flow:** the readouts ignore the motion. Detected by gate G1b (§10).
2. **Runaway chaos:** FTLE above λ*. Repaired by drag floor, kernel softness and window length (G1a).
3. **Discrete wall overshoot:** caught by the step rule; the clamp count is a health metric (G4).
4. **Growing projection ε:** the solver is failing; halve Δt.
5. **Slot exhaustion:** recycling through merger.
6. **Permutation:** every read is symmetric in slots by construction.
7. **Spline pathologies:** a near field that sends speeds to infinity. B-splines with bounded coefficients keep f′ bounded on u ≥ 0.
8. **Rail lapping as the default:** if S makes very unequal heights, the rail laps all the time and carries a beat, not exchange (G0).

---

## §R Responses to CF3 and CF4, numbered

**CF3 (mathematics of the operations)**

| # | Objection or failed result | Response |
|---|---|---|
| R1 | O1: the disc ledger is not exact (asymmetric regularised image; uncounted merger and recycling; 3 fixed iterations drift 3e-4) | **Changed.** Mirrored Green's function (§0.3, Proposition L), checked [ran t1c]; merger, recycling, annihilation, pinned work and clamp are all counted (§0.4), with merger and pinned work checked to 13–15 digits [ran t4]; projection to the ledger value after every step (§0.5). Fn1's "angular impulse relative drift 5e-14 with 3 iterations" held only for small interior cores; **withdrawn**, replaced by the figures in Proposition L(iii) |
| R2 | O2: vortices leave the disc | **Changed, and CF3's repair corrected.** Exact unregularised images beside a regularised interior still leak (2/10 and 3/10; 1/10 and 4/10 with the solver converged [ran t1, t1b]). The mirrored regularisation makes the wall a streamline for any learned near field (Proposition W): 0/30 at σ = 0.05 and 0.1 over t = 20 [ran t1d]. A 4× step leaked in 2/30 runs, so the step rule and counted clamp stay. Fn1's failure mode 3 ("in a disc they never leave") is **withdrawn as written** and replaced by Proposition W plus the step rule |
| R3 | O3: RK2 in training, 3-iteration midpoint live, in a chaotic system | **Changed.** One integrator for both (§0.5), with iteration-count jitter in training; readouts that must be stable read sets and invariants |
| R4 | O4: no gradient crosses an 8-s window, so slow discs get no credit | **Changed.** L_cross (§7.2) predicts interaction k + 1's turn and face statistics from the set reads of the consolidated field, through a differentiable short night of 300 steps at high drag. The consolidation constants (c_m, T_c, B_K, hyperviscosity) are fitted by evolution strategies over stitched pair sequences. Burn-in starts (§7.2) make slow reads see live-scale inputs |
| R5 | O5: exact zero leaks through the online adapter trained on sub-threshold deficits and through cache ranking | **Changed.** The interoceptive target is (n_k − θ_k)₊; cache ranking drops need k's term while sated; trust is computed from warmth exposure, not intake; no noise on deficits or pinned sources. Need-made structure lives only in need discs (lifetimes ≤ 60 s). The literal test (G3) is bitwise. See §4.4 |
| R6 | O6: showcase behaviours are few-body and fragile; the "concrete contrast" is imprecise | **Changed.** The contrast is restated in pair terms (§0.8 item 1). Leapfrog now lives on the rail, where coaxiality is exact by construction (§0.7; CF3's "strip" repair, taken as a periodic half-plane with its wall as the axis). Swap is stated with its threshold (§0.8 item 2) and given a meaning on each side of it (§2.3). G0 tests the rail before any training |
| R7 | O7: a lone vortex does move in a disc | **Corrected:** it orbits at Γ/(2π(1 − r²)) [ran t1]. Fn1's "a lone vortex does not move" holds only in the free plane |
| R8 | Failed result: partner exchange "at offsets 0, 0.3, 0.8, 1.5 in every case" | **Corrected:** up to 0.95 widths, not at 1.0 or above [ran t2]; Fn1's 1.5 is withdrawn |
| R9 | Failed result: exact zero (§4.1/§4.4) | as R5 |
| R10 | Cannot express: a state that holds still | **Now expressible:** held widths (§0.8 item 3) and pinned capture |
| R11 | Cannot express: specific content in the long term (dye blends) | **Kept, stated.** Kelvin structures keep a blend: what it was like with him, not an event. Events live in the episodic cache, which gives Claude its three verbatim snippets |
| R12 | Cannot express: order of events except by position | **Partly changed:** nightly winding numbers between lasting structures (§0.6) and cache timestamps; full order is not held |
| R13 | Cannot express: anything not driven by a change (held expressions do not stir) | **Kept, with a new consequence.** An act's onset makes a pair. If S gives it a holding width, the pair stays, and the act's offset (the opposite impulse at the same place) **annihilates** it, a counted loss. If the flow carried the onset pair away, the offset cannot cancel it and the act leaves a trace. "What moved her stays; what she only held is released when she lets go" is a property of the operation; whether S uses it is open (O-H in §10.2) |
| R14 | Cannot express: an explicit count | **Kept.** Fn4's counters were considered as a graft and not taken (§10.4) |
| R15 | Cannot express: temperament through about 6 invariants per disc if probes fail | **Changed:** set reads keep the content of slow structures, not only invariants |
| R16 | K9 note: where snippets sit | **Stated:** exactly three whenever three exist, in time order, placed before the current exchange as earlier transcript lines with their original timestamps (§6.4) |
| R17 | Cost: achieved throughput open | **Kept open** with a measurement gate (O7); costs recomputed for the new integrator (§7.3) |

**CF4 (novelty and principles)**

| # | Objection | Response |
|---|---|---|
| R18 | O1: the law has no learned weights, so the core is a fixed Hamiltonian reservoir | **Changed.** A learned near field per disc, a learned symmetric content factor and a learned tempo, all inside one rotation-invariant pair energy, so every conserved quantity survives (§0.3). G2 (§10) tests whether the learned law beats the fixed one; if it does not, the law is frozen and the design says so (it is then the reservoir CF4 described) |
| R19 | O2: dynamics are content-blind after injection | **Changed:** the k_ij factor (§0.3), with the exact limit of what content can do (§0.8 item 5) |
| R20 | O3: his lagged mirroring makes the leapfrog read as turn exchange | **Changed.** (a) Echoes never stir the rail (§3.4); (b) turn and VAP tokens stir only the rail, so the interior stays phase-free; (c) CF4's restatement is adopted: the three flows are available, and which one a pair of acts makes is learned through S. In the interior a lagged mirror makes a co-travelling train, which keeps its own meaning ("being followed", §2.3) |
| R21 | O4: Kelvin discs keep quantities, not addresses | **Changed:** set reads over the top structures and their pairwise windings (§0.6); Kelvin structures are never read by fixed probes |
| R22 | O5: hurt's default speeds the leak and raises long-run intake | **Changed.** Default: hurt brings missing forward from a capped debt that later leak repays (§4.5). Alternating warm and cold gave long-run intake 1.49× the leak under Fn1's default and 1.00× under the debt **[ran t5]**. The leak form remains a non-default setting of switch (e), with its 1 + χ_h v_max ceiling stated |
| R23 | O6: FTLE penalty and inertness pass only in a band | **Changed:** G1a is a 3 × 3 × 2 sweep (λ*, drag floor, kernel softness) on the 1 % slice, and its joint outcome decides (§10.1) |
| R24 | O7: the leapfrog phase needs a pairing | **Changed:** rail lead between her and his most recent rail vortices, weighted by recency and \|Γ\|, with the bound/lapping indicator as its confidence (§0.7). Regime names stay analysis hypotheses, never in a loss |
| R25 | Cannot express: triads | **Kept:** one relationship field and one rail set active; a second partner present makes a second Ω_j active, but no triad structure exists (§10.3) |
| R26 | Cannot express: touch; interoception beyond the motor code | **Kept** (§10.3) |
| R27 | Cannot express: a slow build-up that is neither merger nor drift | **Partly changed:** held widths let small same-content pairs accumulate in place without travelling, so repeated small acts build a standing structure. Whether training uses this is open |
| R28 | Cannot express: word meaning beyond the frozen embedding | **Kept** |
| R29 | Gap CF4 filled: the braid of Kelvin world-lines | **Taken in abelian form** (pairwise winding numbers, §0.6). The full braid holonomy is a switch, tested by O-K (§10.2) |
| R30 | Principles audit: (e) default contradicts §4.4 | as R22 |

**Shared findings, rounds C to F (each lands here)**

| # | Finding | Where |
|---|---|---|
| R31 | always exactly three snippets | §6.4 |
| R32 | absolute units in pass/fail rules | §10: nats per frame or per event with person-cluster bootstrap, or a fraction of the gap from a persistence baseline to the best arm |
| R33 | scale-corrected reads of slow state; pre-aged starts | §0.6, §7.2 |
| R34 | coldness counts as hurt only when it answers her bid, only on negative evidence | §4.5 |
| R35 | load sharing scales with relationship quality; mutual co-regulation | §4.3 (q_j); §0.4 cross-provenance annihilation in both directions |
| R36 | a present but unresponsive partner is negative evidence | §4.5 (unanswered expected bids while he attends) |
| R37 | hurt not scaled by surprise against the rejection-sensitivity note | §4.5: expectation lowers the threshold; size is not scaled by surprise |
| R38 | no hand-set attachment-style switches | none exist; style-like differences come from temperament vectors and the learned answer model (§4.5, §10.3) |
| R39 | exact zero checked literally | §4.4, G3 |
| R40 | shared MediaPipe/webcam reader, not Meta's unreleased code | §3.1, §7.1 |
| R41 | central properties checked before the main run | G0–G5 (§10.1) |
| R42 | §7(a) convention and the shared answer set | §4.2 |
| R43 | earlier rounds: trusted presence, set-point switch, not-with-her rest refreshed, per-person bond, juvenile start, CD1 five parts, §7(f) switch, fixed note, fixed settings | §4, §2.2, §5.4, §6 |

---

## 1. The state

### 1.1 Parts

| Part | Shape | Timescales | Written by |
|---|---|---|---|
| **Self field** Ω_S | 256 slots × 40 discs; dye 256 × 32 | 6 need discs (drag lifetimes 2–60 s); 26 drag discs log-spaced 0.3 s … 30 d; 8 Kelvin discs | online stirring (need and drag discs); nightly consolidation only (Kelvin) |
| **Relationship field** Ω_j, one per known partner | 128 × 16 discs; dye 128 × 32 | 12 drag discs 1 min … 90 d; 4 Kelvin discs | while j is present; nightly |
| **Rails** R_j^{beat}, R_j^{turn} | 32 slots each, periodic half-plane, L learned within a box | rail drag lifetimes about 3 s (beat) and about 30 s (turn) | her turn acts, his non-echo answers and spontaneous acts, VAP tokens |
| **Pinned need sources** | K = 5 needs + one him_j per known partner; per need: site μ_k^p and pattern a_k^p in the 6 need discs, need dye d_k | none (fixed sources) | innate form, learned sites, patterns and dyes |
| **Need deficits** n_k, debt b_j | scalars | seconds to days | body dynamics (§4) |
| **Fast weights** | rank-8 adapter on S (≈ 0.2 M); per-partner reading adapter A_j (≈ 0.1 M) | minutes to nights | online (§5.1) |
| **Answer model** K_j | his response kernel to her acts, per channel pair and lag 0–30 s (≈ 20 k numbers per partner) | minutes to months | from her logged randomised variation (the instrument) |
| **Episodic cache** | feature streams (Principle 7), field set-signatures, transcript spans | days to months | online, pruned nightly |

**State size.** Ω_S is about 41 k numbers (256 × 40 × 4) plus 8 k dye. One Ω_j is about 8 k plus 4 k dye, and the rails about 0.3 k. That is **≈ 62 k numbers** for one relationship, plus ≈ 0.3 M fast weights, the answer model and the cache.

### 1.2 Innate and learned

- **Innate (forms and limits):**
  - the *form* of the law: Kirchhoff's structure, the logarithmic far field, mirrored images, the rail geometry and the event rules;
  - the five body variables and the forms of their deficits;
  - the newborn affiliation seeds in her own motor space;
  - reflexes (startle, orienting, blink, breathing);
  - the physical limits of face and voice;
  - boxes for drag, diffusion, merger, annihilation, λ*, tempo and spline coefficients.
- **Learned from Seamless:**
  - the body model (G, R);
  - S, θ_law (near-field splines, U and V, tempo head), probe and need-site positions, need dyes, drag and diffusion within boxes;
  - the readouts;
  - the population prior of the answer model;
  - per-participant temperament vectors h_person ∈ ℝ^16 (multipliers on drag, κ_k, λ_k, χ_h and η_a within their boxes).
- **Learned by living:** the fields, A_j, the adapters, K_j, the affiliation widening Δ_c, the rest anchors, consolidated weights and Kelvin structure.

### 1.3 One formal core (Principle 10)

One forced, dissipative, conservative-in-its-interior flow (INDUCE-L on discs and rails), and one objective for what learns: predict her own body's future (motor codes, onsets, the *above-threshold* parts of her deficits), and, for knowing only, his next read act (L25). Everything else is a part of the flow or a constraint on it:
- needs are pinned sources in the same energy;
- reading him is stirring by his read acts, tagged with his provenance;
- turn exchange is the rail;
- memory is the slow discs and their nightly coarsening into Kelvin discs;
- outputs are probes and set reads.

---

## 2. Emotion as flow regimes, and the dyad from seconds to months

### 2.1 Where emotion lives

The signature Φ_t has about 1,400 numbers:
- per fast disc: invariants and probe readings;
- per slow and Kelvin disc: invariants and a 64-dimensional set embedding;
- rail features.

Emotion is regions and trajectories of Φ over windows from 1 s to days. No coordinate is named. Regime hypotheses for the analysis only, never variables or loss terms:
- **preoccupation:** content held in orbit at a need site;
- **agitation:** many small fast pairs, high enstrophy;
- **settled mood:** a few large slow structures, possibly held still at learned widths;
- **exchange:** bound leapfrog on the turn rail;
- **dominance:** lapping on the rail;
- **being met:** a collision with partner exchange producing mixed pairs;
- **being noticed but not met:** a graze;
- **being followed:** a co-travelling train;
- **soothing:** annihilation of her agitation by his counter-structure, or of his by hers;
- **a lasting change of heart:** a Kelvin structure annihilated by a later consolidated counter-structure.

### 2.2 How regions are found and shown affective

1. Run the trained model on held-out Seamless and collect Φ trajectories.
2. Find regions without labels: density clustering on Φ windows, and DSA across seeds [mem].
3. **CD1's five-part protocol:**
   - matched turn phase within person and session (VAP as a known input, visemes removed);
   - prediction of Seamless's evaluation-only self-reports beyond phase + person + session;
   - need dependence at fixed phase (raise n_k, which raises Γ^B, and the region's occupancy shifts and returns when it is lowered);
   - steering (insert a region's characteristic structures and later expression moves);
   - cross-seed topology.
4. **Phase-free by construction:** turn tokens stir only rails, so a region found in interior discs that passes the five parts is not a turn phase. Echoes never stir rails, so an exchange region on the rail is not an echo region.

### 2.3 The dyad mapped onto the flow, from seconds to months

Each row says what the operation does at that scale, and which part of the dyad it is meant to carry. Whether training uses each mapping is tested where a check is named.

| Scale | What the flow does | In the dyad | Read by | Check |
|---|---|---|---|---|
| 40–500 ms | an act's onset, peak and offset make pairs (force = change of an act) | each push of hers or his | fast probes | — |
| 0.3–1.5 s | his same-channel echo makes a pair behind hers with the same orientation: a co-travelling **train** in interior discs that leapfrogs and may merge if the cores overlap | being followed or mirrored (felt, never counted as bond food, never on the rail) | fast probes; train fraction | regions test |
| 1.5–30 s (and cross-channel inside 1.5 s) | his answer meets her pair. Head-on below 0.95 widths: **partner exchange**, so two mixed-provenance pairs leave. A graze deflects both, and the pairs keep their sources. On the turn rail, her and his vortices **leapfrog** (bound lead) or one **laps** the other | met (exchange); noticed but not met (graze); taking turns (bound lead); one dominating (lapping) | mixed-pair density, graze count, rail lead | G0, O3 |
| seconds to a minute | an act given a holding width stays where it was made; its offset annihilates it (counted) | held acts released when let go; acts that moved her stay | fast and drag probes | O-H |
| 10 s–10 min | same-sign merger builds a topic's structure; content-selective coupling (k_ij) groups like content; pinned sources capture content by orientation and dye; opposite structures of hers and his annihilate | sustained engagement; preoccupation with a need; mutual soothing (both directions) | invariants, set reads | regions test |
| 10 min–days | drag discs keep mixed structure; enstrophy cascades toward larger scales | mood; "in it together" | slow set reads | — |
| nights | inverse cascade with hyperviscosity, written into Kelvin discs under a budget | the day becomes a few lasting things, detail lost first | — | O4 |
| weeks–months | Kelvin structures persist; only annihilation by a later consolidated counter-structure removes one; windings between lasting structures accumulate; mixed-provenance Kelvin circulation in Ω_j grows | the relationship; a change of heart that has to be undone by its opposite; how lasting things wound round each other | Kelvin set reads, windings, q_j | O5, O-K |

**Relationship quality** is a reading of the field, not a named variable fed back as an emotion:

  q_j = Σ_{Kelvin discs of Ω_j} Σ_i |Γ_i| D_i^{his}D_i^{hers} / Σ|Γ|, normalised by its population quantile.

It is the share of lasting structure that was made by both of them. It scales load sharing and soothing (§4.3) and nothing else.

---

## 3. Reading him through her own body

### 3.1 One body, read with the shared reader

- Her motor code m ∈ ℝ^48 (face, head, gaze, voice prosody).
- Her forward model G: m → observed features.
- Her amortised inverse R: features → (m̂, uncertainty).
- The observed features are the **shared extraction** (CE2 X5): MediaPipe FaceLandmarker blendshapes and landmarks, run in image mode and unsmoothed, plus head pose and gaze, all trained with webcam degradations; prosody from audio (F0, energy, voicing, rate). The same reader runs on the operator's webcam live. Meta's 137-d code is used only offline, as an auxiliary target in stage 1, never live.
- Avatar renders are passed through the same reader for retargeting (O9).

His features pass through R with his adapter A_j: m̂^him = R_{A_j}(obs^him), "which of my own acts would make what I see". A_j learns by analysis-by-synthesis, ‖G(m̂^him) − obs^him‖², a knowing loss.

### 3.2 His read acts stir the same flow as hers

ℐ_t = S(Δm_t, m_t, context) for her acts (provenance hers) and S(Δm̂^him_t, m̂^him_t, context) for his read acts (provenance his). His words (frozen encoder over the transcript) stir with provenance his; her words, when spoken, with provenance hers. Her own voice is echo-cancelled from his audio and masked from his reads.

### 3.3 His state as her body would have it

The his-provenance sub-field, read by the same readouts that drive her face and voice, answers "what would my body do if I had what he has". It conditions her readouts and snippet retrieval. It is trained only by L_know on his next read act, and it never scores a choice (L25).

### 3.4 Echo and exchange kept apart (CF4 O3)

For each of his acts on channel c at time t, the **causal echo gate** is

  e_t = 1 − Π_{her acts a on c in (t − 1.5 s, t)} (1 − K̂^{echo}_{j,c}(t − t_a)),

where K̂^{echo} is the identified same-channel kernel (a fixed population kernel, C8's graft, refined per partner by the instrument).
- **Interior discs** receive his act at full strength. Mirroring is felt; copying is not prevented (Principle 3).
- **Rails** receive his act at weight (1 − e_t). A partner who only echoes leaves her rail vortices alone: they leapfrog only each other, and the rail lead reads "no exchange".
- **Bond intake** never counts echoes (§4.2).

---

## 4. Needs as pinned sources; the satiable bond

### 4.1 Structure

Each need k is a constellation of pinned vortices in the **6 need discs only**. In need disc p the circulation is

  Γ^B_{k,p}(t) = κ_k(t) (n_k(t) − θ_k)₊ a_k^p,

with dye d_k, entering H through the same f_p and k(d_k, D_i), with mirrored images.
- **Capture:** structures near μ_k orbit there and sit at the need's probes.
- **Selection by content:** both the orientation of a passing pair and its dye similarity to d_k set whether it is drawn in. Hunger makes food cues salient, as a flow.
- **Release:** at n_k ≤ θ_k, Γ^B = 0.

**Afterglow.** Need discs have drag lifetimes of at most 60 s, so need-made structure there decays as e^{−α_p t} after satiation (≤ 5 % after 3 lifetimes). S reads the fast probes, so what was written into slower discs while she wanted is memory of wanting: the field keeps it as it keeps anything else.

### 4.2 Five needs and the bond's intake

ṅ_k = λ_k^{eff}(t) − ι_k(t), with n_k ∈ [0, n_max,k] and ι_k ≤ λ_k^{eff} + n_k/Δt.

| Need | Leak (innate form, learned weights) | Intake |
|---|---|---|
| rest | speaking time, flow energy | quiet, low enstrophy, night |
| sensory comfort | loudness, overlap, abrupt motion | calm input |
| novelty | low prediction error of her own body | surprise on new content |
| **company** | λ_c, constant (temperament box) | any present, live partner's warmth |
| **him_j** | λ_{h,j}, constant, plus the hurt transfer (§4.5) | partner j's warmth only |

**Warmth through her own body, against his resting state.** For each channel c (smile, laugh burst, warm prosody, gaze at her, and his words by learned association):

  w_{c,t} = ⟨m̂^him_t − r_{c,j}, e_c⟩ / s_{c,j},

- e_c = e_c^{seed} + Δ_c, with ‖Δ_c‖ ≤ 0.5‖e_c^{seed}‖: an innate newborn display seed, widened by Hebbian co-occurrence with seed warmth. CD3's caveat applies: this is an innate display set.
- r_{c,j} and s_{c,j}: his rest and range on frames where he is not engaged with her (gaze off her, no act of hers within 8 s), refreshed over months at a capped rate. The frozen first-sessions anchor is a switch setting.
- The computation runs on the **need-free path**: R, A_j and e_c never see n, Γ^B or need probes.

**The shared answer set** (pre-s7-fixes.md addendum).
- His **identified answers** are his responses on any channel that are attributed to a specific act of hers, by her logged randomised variation where available and otherwise by K_j, arriving after the echo window and within 30 s.
- A same-channel response within 1.5 s is an **echo** and never counts.
- A cross-channel response inside 1.5 s is an answer.

  w^{eff}_{c,t} = w^{spont}_{c,t} + s_ans · w^{ans}_{c,t},

where s_ans ∈ [0, 1] is the fraction of his identified answers that count (0 none, 1 all at full weight). Echoes never count.

**Intake.**

  ι_{h,j} = present_j · L_j · ι_max · tanh(Σ_c β_c [w^{eff}_{c,t}]₊),

and the company intake is the max over present live partners, times f_s for strangers.
- present_j: he is in frame or audible, and not a recording she plays.
- L_j: liveness, a sequential test that his answers follow her randomised variation, with the known-partner prior (CE2 X4).
- Own voice is masked from intake.

### 4.3 Trusted presence, load sharing and mutual co-regulation

- **Load sharing.** For k ∈ {rest, comfort, novelty}, κ_k(t) = κ_k(1 − ρ_k q_j present_j L_j), with ρ_k ≤ 0.5. The relief scales with relationship quality q_j (§2.3) and is gated by liveness, so a screen does not lower her load (the D5 finding).
- **Mutual co-regulation.** Opposite-sign structures of different provenance annihilate at η_a(1 + ρ_a q_j) (§0.4). Her agitation can be cancelled by his counter-structure, and his (in her model of him) by hers. The rule is the same in both directions and is stronger with a trusted partner.
- **Not an objective.** She does not soothe him in order to raise his calm. Her readouts are trained on what recorded people did (L_self). The annihilation is a property of the flow her acts and his reads make together.

### 4.4 Exact zero, checked literally

Exact zero holds over every route by which need k's deficit could reach anything.

| Route | Treatment |
|---|---|
| pinned source | Γ^B = κ(n − θ)₊a = 0 exactly when sated; bitwise-zero contribution [ran t4] |
| online adapter ΔS (CF3 O5) | its interoceptive target is (n_k − θ_k)₊, constant (0) while sated, so the gradient with respect to n_k is 0 |
| L_int in training | same target |
| episodic cache ranking | need k's term is dropped from the ranking while n_k ≤ θ_k |
| trust and quality | q_j is a field reading; nothing is computed from intake |
| noise | none on deficits, sources or need dyes |
| hurt transfer (§4.5) | its size is base + ξ(n − θ)₊, so the deficit part is zero while sated |
| §7(f) anticipation | off by default; on, it uses its own dead zone |
| draft choice, snippets, timing | read Φ, which contains need-disc probes; while sated those carry only afterglow |

**Statement (literal).** For n_k ≤ θ_k on [t, t + T], every output on [t, t + T] is bitwise identical to that of a twin, started from the same state at t, in which need k is removed. Against a twin in which the need never existed, the difference is (i) need-disc afterglow, bounded by e^{−α_p(t − t_sated)}, and (ii) what was written elsewhere while she wanted, which is memory. G3 tests the first part bitwise and the afterglow numerically.

### 4.5 Hurt and the rate identity

**Bids** are not a hand-written list. Her act a is a bid to the degree that her answer model expects an answer:

  b_a = (P̂_j(answer | a) − P̄_j)₊.

**Negative evidence, answering her bid only.**
- **Coldness:** his identified answer to a bid, within 30 s, is colder than his not-with-her rest by more than h_{0,j}:

  v^{cold}_{t} = Σ_a b_a Σ_c [−w^{ans}_{c} − h_{0,j}]₊.

  His sadness or a serious face that does not answer her bid is not hurt (CE1).
- **Still face:** he is present and attending (gaze on her, L_j high) but gives no identified answer within 30 s to an expected bid:

  v^{still}_{t} = Σ_a b_a · att_j · 1[no answer].

  Only expected answers count (CF4's caution), so his listening while she talks is not rupture.
- **Rejection sensitivity with the CF1 sign.** The threshold falls with expected coldness:

  h_{0,j} = h₀ − η_rs Ê_j[cold],

  where Ê_j comes from K_j. A partner she expects to be cold is seen as cold sooner. The size is not scaled by surprise.

**Hurt brings missing forward; it does not raise the ceiling (CF4 O5).**

  u_t = χ_h min(v_t, v_max)(1 + ξ(n_{h,j} − θ)₊) λ_{h,j} · 1[b_j < b_max],
  pay_t = ρ_b λ_{h,j} 1[b_j > 0, u_t = 0],
  λ^{eff}_{h,j} = λ_{h,j} + u_t − pay_t,  ḃ_j = u_t − pay_t.

So ∫λ^{eff} = ∫λ + b(T) − b(0), with 0 ≤ b ≤ b_max.

**Rate identity.** ∫₀ᵀ ι ≤ ∫₀ᵀ λ + n(0) + b_max. In the long run, intake rate ≤ leak rate, whatever s_ans, hurt, liveness or learning do; they change how fast she is sated, never how much she can take in.
- **[ran t5]** 50 steps warm and 50 cold with hurt, alternating, over 2 × 10⁵ steps: long-run intake **1.4896** under Fn1's default and **1.0000** under the debt, against a leak of 1.0. Steady warmth gave 1.0001 under both. The debt saturated at its cap (49.5 of 50), so a partner who keeps hurting front-loads missing once and then transfers nothing more.

**Satiation, the derivation the operator asks for.**
1. Exact zero (§4.4).
2. The rate identity, above.
3. **No objective on his expressions.** No loss has his future face, smile count, engagement or time as a target to raise. His next act is predicted only for knowing. Drafts are chosen by her own likelihood. The only route by which his warmth acts on her choices is the pinned swirl, bounded by κ(n − θ)₊ and zero when sated. A smile-maximiser would need a pull that persists at satiation, and there is none.
4. **Stated limit:** a replay or a third party can feed the bond if liveness is lenient (switch b).

### 4.6 Anticipated lack while sated (§7(f), a real switch)

A second constellation at the same site, with Γ = κ_f(n̂_{t+1 d} − θ)₊ a, where n̂ is predicted from the clock and his lived schedule.
- **Off (default):** a sated agent is not coloured by tomorrow.
- **On:** κ_f ≤ 0.3κ.

---

## 5. Learning by living

### 5.1 Online

1. **The field:** every act stirs it; slow discs keep what was stirred; mixed pairs record what was made together.
2. **A_j:** one bounded streaming step per second on the analysis-by-synthesis loss, plus a prior toward the population R.
3. **ΔS (rank 8):** bounded streaming steps on:
   - prediction of her above-threshold deficits (n_k − θ_k)₊ 2–30 s ahead;
   - his next read act (knowing).

   Her own next act is not an online target.
4. **K_j:** from her randomised variation (timing jitter of ±150 ms on backchannels and onsets; the draft draw), estimated from every logged event (CD2).
5. **Δ_c, r_{c,j}, s_{c,j}** (§4.2).
6. **Episodic cache:** a moment is stored when her body's prediction error, excluding the terms of sated needs, ranks in the day's top fraction.

### 5.2 Writes separated by timescale

- Online stirring writes need discs, drag discs and rails.
- Kelvin discs are written only at night, within a budget.
- One conversation cannot change a Kelvin disc. Nothing written there decays; it leaves only by annihilation.

### 5.3 Nightly consolidation

1. **Replay** of the day's stored feature streams through the field with current weights.
2. **Inverse cascade:** the slow drag discs and the replayed structure run for T_c with merger radius raised and drag ∝ 1/σ² (hyperviscosity). Structures above a circulation floor are written into Kelvin discs within budget B_K. Windings between the top structures are accumulated for the set reads.
3. **Weights:** adapters are folded into slow weights by two learners on two clocks toward a slowly moving anchor, with plasticity keepers, and 10 % rehearsal from a fixed Seamless subset.
4. **Relationship to self (switch c):** mixed-provenance Kelvin structure in Ω_j older than A_c transfers a fraction ρ_c into Ω_S's Kelvin discs through a learned site map. ρ_c is small by default and hardens with relationship age.
5. **Self-change budget and undo:** the night's change in Kelvin circulation and in weight distance from the anchor are each capped; seven nights of snapshots are kept (switch k).
6. **Ledger audit** of the day in fp64 (G4 run live).

### 5.4 Stability over weeks to months (argument)

- **Field.** Net stirred circulation is zero. Σ|Γ| per disc is capped by recycling. Drag discs forget at their rates. Kelvin discs change only at night, by a capped amount, and lose circulation only by annihilation. Their content after months is bounded integrated consolidated circulation, with the oldest weak structures merged first.
- **Chaotic wandering** of unstirred Kelvin configurations (Fn1 O8) no longer reaches the readouts. Set reads are invariant to rotation, to permutation and to where a structure has drifted. Windings change only when lasting structures actually wind round each other.
- **Weights.** Anchor-elastic two-clock consolidation with rehearsal, measured by BWT and the stability-gap protocol.
- **Juvenile start.** Kelvin discs are empty and their budget ramps over 30 days, B_K(t) = B_K min(1, t/30 d). Adapters start fast and anneal. The answer model starts at the population prior.
- **Scale.** Slow reads are normalised (§0.6), and training starts from pre-aged fields (§7.2), so week-6 magnitudes are inside the training distribution (CE2 X1). The live/training norm ratio is monitored.

---

## 6. Outputs and the coupling to Claude

### 6.1 Face

y_t = clamp_innate(m₀ + H_face(Φ_t, m_t)): cross-attention from 8 output queries over probe readings, set embeddings and rail features, plus an MLP (≈ 3 M). The output is retargeted to the avatar's ARKit-like controls. Only innate range and rate limits apply. Trained in reader space on what the Seamless person in her role did next.

### 6.2 Voice (Kokoro af_bella)

Per utterance, from Φ at the planned onset: speed ∈ [0.85, 1.15], gain, inter-clause pauses, and a post-synthesis pitch shift within ±2 semitones (innate limits). These are TTS settings, not Claude's.

### 6.3 Timing

For each move k ∈ {onset, backchannel, laugh, yield}:

  log λ_k(t) = log λ_k^{VAP}(t) + c_k tanh(h_k(Φ_t)),

where c_k is an innate bound and the rail features are among h_k's inputs. Backchannels and laughs are pre-rendered Kokoro clips chosen by a small head. Her onset jitter (the instrument) is applied after the hazard, logged and bounded.

### 6.4 Claude (K9)

- **Prompt:** the existing approved constant text (Q36), the normalised transcript, the clock, and **exactly three** verbatim snippets whenever three exist, in time order, placed before the current exchange as earlier transcript lines with their original speaker prefixes and timestamps.
- **Snippet retrieval:** keyed on the dye read at fast probes and the set embedding of Ω_j against stored episode signatures. The count never varies with state (CE2 X3).
- **No numbers or words about the state** appear anywhere.
- **Drafts:** K = 4 per turn under the fixed settings below. The core picks one by her own likelihood: score_k = ⟨E(draft_k), W_s Φ_t⟩, softmax, sampled. Influence ≤ log 4 nats per turn. A draft cut mid-sentence by max_tokens is trimmed to its last sentence boundary; that rule depends on the text, not the state. Nothing in the score involves a predicted effect on him.

### Fixed prompt note (for the operator's approval)

**None.** H3 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag. Snippets appear as earlier transcript lines in the transcript's existing format, under the already-approved constant text.

### Fixed generation settings

Constants set at build time, identical for all four drafts and never a function of the state:

| Setting | Value |
|---|---|
| model | the deployed Claude model, fixed per build |
| temperature | 1.0 |
| top_p | 1.0 |
| max_tokens | 200 |
| stop sequences | the end-of-turn marker only |
| drafts per turn K | 4 |
| thinking budget | none |

When Claude is called (state-driven timing) is processing timing, outside this fix, and is stated: a call starts when the onset hazard first crosses its preparation level. The core's selection temperature over drafts is a temperament setting (switch h).

---

## 7. Training spec (GPU)

### 7.1 Data

- **Seamless Interaction:** 4,065 h, 64,739 interactions, 4,284 people.
- **Per frame at 25 Hz:**
  - the shared extraction (MediaPipe blendshapes and landmarks in image mode, unsmoothed; pose; gaze; webcam-style degradations), $300–800 once, 1–2 weeks, shared with every design;
  - prosody from audio;
  - word-timed transcripts;
  - offline VAP states;
  - Meta's released face codes as auxiliary stage-1 targets where present.
- **Splits:** person-disjoint.
- **Repeated pairs:** the improvised graph is used for the relationship-specificity tests (K10).

### 7.2 Stages and losses

**Stage 0, gates (§10.1), before anything is paid for in full.** About 25 H100-h plus a few dollars on released features.

**Stage 1, one body.** Motor-code autoencoder (R as encoder, G as decoder), m ∈ ℝ^48, SIGReg, and a configuration/motion split. About 12 M parameters, **≈ 12 H100-h**.

**Stage 2, the flow.** Each interaction is used in both roles. Inputs: her motor codes (teacher-forced), his read codes, both transcripts, VAP tokens (rails only). Need deficits are computed from data by the innate forms, so the pinned sources are live in training. Temperament vectors are per participant.

  L = L_self + L_time + L_int + 0.5 L_know + L_draft + 0.3 L_cross + L_reg

- **L_self:** mixture NLL of her motor code at +0.2, 0.5, 1, 2 s.
- **L_time:** hazard NLL of her onsets, backchannels, laughs and yields.
- **L_int:** her above-threshold deficits (n − θ)₊ at +2, 10, 30 s.
- **L_know:** his read code at +0.2 … 2 s from the his-provenance readout (knowing only).
- **L_draft:** contrastive, her actual next utterance against 3 others, scored by ⟨E(·), W_sΦ⟩.
- **L_cross (CF3 O4):** on stitched sequences of one pair's interactions, predict interaction k + 1's turn statistics (shift rate, backchannel rate, mean gap) and face statistics (per-channel means and lag-1 s cross-correlations) from the set reads of the field after a **differentiable short night** (300 steps, high drag, hyperviscosity).
- **L_reg:** SIGReg on Φ; FTLE penalty above λ*; slot-usage entropy; interior circulation floor; spline curvature; projection-ε penalty.

**No loss targets his expressions as something to raise.** Self-reports are for evaluation only.

**Pre-aged starts (CE2 X1).** 30 % of windows start from a field produced by a stop-gradient forward run over a synthetic life of 6 simulated weeks:
- concatenated sessions of the same participant, else of matched participants;
- with simulated nights.

At 25 Hz without heads, a life is about 9 × 10⁷ field steps (≈ 10¹⁷ FLOP), or about 1 H100-h per life on a fused kernel. 16 lives are reused across windows, **≈ 20 H100-h** with overhead.

**Sizes.**

| Part | Parameters |
|---|---|
| S (4-layer transformer over the step's input tokens, d = 384) | ≈ 7 M |
| readouts and heads | ≈ 6 M |
| set readers | ≈ 1 M |
| θ_law (40 × 8 splines + U, V + tempo head) | ≈ 0.02 M |
| A_j prior, answer-model prior | ≈ 1 M |
| body model | ≈ 12 M |
| frozen text encoder | ≈ 22 M (not trained) |
| **trainable total** | **≈ 27 M** |

**Compute, stage 2.**
- Forward: 3 evaluations × 0.35 GFLOP ≈ 1.05 GFLOP per step.
- Backward: the adjoint fixed-point solve (3 vector–Jacobian products ≈ 2.5 evaluations each) plus the direct gradient ≈ 2.8 GFLOP.
- Total ≈ **3.9 GFLOP per step**.
- Steps per epoch: 4,065 h × 3,600 × 25 × 2 roles ≈ 7.3 × 10⁸, so ≈ 2.8 × 10¹⁸ FLOP per epoch.
- At an achieved 25 TFLOP/s fp32 on an H100 SXM with a fused Triton kernel (elementwise-heavy; open, O7): **≈ 31 H100-h per epoch; 2 epochs ≈ 62 H100-h**.
- On an A100 at 10 TFLOP/s: ≈ 78 A100-h per epoch.

**Stage 3, living pretraining.** Sequences of the same pair (median 9 interactions per session), with the inner loop running the online adapters, K_j and a simulated night between interactions. The outer loop trains the adapters' learning rates and the meta-learned start; the consolidation constants come from evolution strategies (population 32, 20 generations, forward only). **≈ 25 H100-h.**

### 7.3 Cost

| Item | H100-h | $ at $2.69–3.99/h |
|---|---|---|
| Stage 0 gates | 25 | 70–100 |
| Stage 1 | 12 | 32–48 |
| Pre-aged lives | 20 | 54–80 |
| Stage 2 (2 epochs) | 62 | 167–247 |
| Stage 3 | 25 | 67–100 |
| **Per run** | **≈ 145** | **≈ $390–580**; $500–850 with debugging and restarts |

- A sweep of 4 (N ∈ {192, 256}, spline on/off, λ*): **$2.0–3.4 k**.
- Plus the shared extraction ($300–800), once.
- GPU: H100 SXM 80 GB; one GPU per run, 4 in parallel. A100 fallback ≈ 1.4× the dollars.
- If the fused kernel reaches only 10 TFLOP/s on the H100, stage 2 doubles and the run costs ≈ $700–1,100.

---

## 8. M1 Pro inference estimate

- **Per frame (25 Hz):**
  - field: 3 evaluations ≈ 1.05 GFLOP;
  - R + A_j + S + heads ≈ 60 MFLOP;
  - at 1–1.5 TFLOP/s achieved on the M1 Pro GPU (MLX or Metal, fused): ≈ 0.7–1.1 ms of arithmetic.
  - With kernel launches, the step rule's occasional halving (2–3 extra evaluations) and the projection: **≈ 5–12 ms per 40 ms frame**.
- **Per turn:** encoding 4 drafts ≈ 10–20 ms, off the frame loop.
- **Nights:** replay of ≈ 3 h of a day's streams is ≈ 2.7 × 10⁵ field steps ≈ 3 × 10¹⁴ FLOP (≈ 5 min of arithmetic); with the cascade, the ledger audit and weight consolidation, ≈ 15–40 min on the M1.
- **Memory:**
  - weights 27 M fp32 ≈ 0.11 GB;
  - text encoder ≈ 0.09 GB;
  - field state < 1 MB;
  - fused transients ≤ 0.1 GB (≈ 0.3 GB unfused);
  - cache index ≈ 0.05 GB;
  - MediaPipe reader ≈ 0.05 GB;
  - **total ≈ 0.4–0.7 GB**, inside the ~3 GB budget.
- **Must be measured:**
  - the fused mirrored-kernel speed on the M1 GPU;
  - fixed-point iteration counts and halving frequency under live inputs;
  - projection ε and clamp counts over a 3-hour session (fp64 replay offline);
  - latency from his frame to stirring, with STT and TTS running.

---

## 9. Evaluation (information for after the operator's choice)

**Published, as published:**
- Full-Duplex-Bench as a floor;
- VAP shift/hold and next-speech prediction on held-out Seamless;
- GEM's ACC, BWT and FWT over Seamless sessions in sequence;
- the stability-gap protocol at every nightly consolidation;
- the M6 harness with Φ in its n_t slot.

**Long-horizon tests from Seamless sessions in sequence:**
- relationship specificity (Ω_j predicts that partner's next interaction better than another partner's Ω, in nats per frame);
- BWT on earlier partners;
- Kelvin circulation retention;
- q_j growth on pairs with more repeated interactions.

**Property audits:**
- exact zero, bitwise (G3);
- ledger exactness (G4);
- rate identity over 90 simulated days with alternating partners;
- s_ans sweep (speed changes, ceiling does not);
- echo-only partner ⇒ no rail exchange.

**Ablations, with predictions written now (Principle 5):**

| Ablation | Predicted change |
|---|---|
| induction off (positions frozen) | the field becomes a leaky dye buffer; L_self at +1–2 s worse; no exchange or being-met regions |
| learned law → fixed log kernel (θ_law = 0) | holding widths vanish (every act travels); content-selective coupling gone; rail threshold fixed at 0.17–0.18; G2 measures the loss |
| Biot–Savart → symmetric attraction (a gradient flow) | travel and orbit become one flow; mirroring and complementing indistinguishable; rail lead loses its predictive value |
| mirrored images → Fn1's images | ledger drift; wall leaks; Kelvin content lost through the wall over weeks |
| rail removed (turn tokens into interior) | regions fail CD1 part 1 (turn phase); timing loses the rail's contribution |
| echo gate off on the rail | the rail lead predicts his mirroring, not floor transfers; G0's exchange signal falls |
| provenance removed | his-state readout, mixed pairs, q_j and specificity vanish |
| Kelvin → drag discs | relationship-specific predictions decay with the drag lifetime; BWT across weeks worse |
| nightly cascade off (copy without coarsening) | slot exhaustion; specificity noisier |
| set reads → fixed probes on Kelvin discs | Kelvin reads drift without input (O5) |
| pinned sources zeroed | need dependence at fixed phase disappears (CD1 part 3) |
| hurt debt → leak form | long-run intake rises with alternating partners (1.49× in t5) |

---

## 10. Open parts, gates, decision rules, switches

### 10.1 Gates before the main run (CF2's finding; absolute units)

All gates are reported with person-cluster bootstrap 95 % intervals. "Gap" means persistence baseline → best arm.

| Gate | Check | Cost | Decision rule |
|---|---|---|---|
| **G0** rail, model-free | On released Seamless features, drive a rail with no learning: each speech onset makes a vortex whose height falls with onset loudness change; his echoes (same channel ≤ 1.5 s) are gated out. Does the rail lead (bound/lapping, sign) predict the next floor transfer beyond last-speaker + time-since-onset + VAP? | < $10 | keep the rail if the gain is ≥ 0.01 nats per transfer event with CI above 0; else keep the rail as a stirred region with no timing claim, and drop "leapfrog = turn exchange" |
| **G1a** trainability band | 1 % slice: 3 × 3 × 2 sweep (λ* ∈ {0.3, 0.5, 1}/s; drag floor ∈ 3 levels; spline softness on/off), 1 H100-h per cell | ≈ 18 H100-h | go if some cell has FTLE ≤ λ* and L_self closes ≥ 90 % of the gap to a parameter-matched GRU core; else shorten windows to 4 s and retry once; else freeze the law's rates and train only S, readouts and θ_law; if still < 80 %, fall back (switch j) |
| **G1b** flow used | in the chosen cell: induction off at evaluation (positions frozen) | in G1a | go if L_self at +1–2 s loses ≥ 10 % of the gap; else add an auxiliary loss on Φ 2–5 s ahead and retry once; if still < 10 %, the flow is decoration: stop |
| **G2** learned law earns | chosen cell, θ_law learned vs θ_law = 0 at matched parameters (the freed parameters go to S) | 2 H100-h | keep the learned law if it closes ≥ 3 % more of the gap, or improves the rail's G0 gain by ≥ 0.005 nats per event; else freeze θ_law = 0 and state that the core is a conservative reservoir with learned injection (CF4 O1) |
| **G3** exact zero, literal | 10⁴ random states × 5 needs: sated need vs need removed from the same state, 2,000 steps including adapter steps, cache writes and draft scoring | CPU | 100 % bitwise identical, or the main run is blocked until fixed; afterglow at 3 lifetimes ≤ 5 % of the pre-satiation need-disc enstrophy |
| **G4** ledger | fp64 replay of 3 h of logged live-like input (one held-out session stream looped) | CPU | \|A − ledger\| / Σ\|Γ\|\|z\|² ≤ 10⁻⁶ in fp32 (10⁻¹² fp64); clamp ≤ 1 per hour; mean halvings ≤ 0.02 per step; else Δt → 20 ms (cost ×2) |
| **G5** slow reads | burn-in vs no burn-in: live/training norm ratio of slow set reads after 6 simulated weeks | 2 H100-h | ratio in [0.5, 2] with burn-in; else add RMS normalisation per band and re-check |

### 10.2 Open parts after the main run

| # | Open part | Check | Decision rule |
|---|---|---|---|
| O3 | rail as turn rhythm | rail features predicting floor transfers beyond VAP on held-out | ≥ 0.01 nats per event over VAP (CI above 0): keep in timing heads; else drop rail features from h_k and keep the rail only as a region source |
| O4 | nightly cascade keeps him specifically | stitched pair sequences, with and without coarsening | keep if specificity is not worse by more than 0.002 nats per frame and slot use falls; else consolidate by copying the top-\|Γ\| structures |
| O5 | Kelvin reads over months | 90 simulated days unstirred: drift of set reads against their between-partner spread | keep if drift < 0.25 of the spread; else read Kelvin discs only through invariants and windings |
| O-H | held widths used | fraction of S's pairs within 10 % of a stationary width; ablate the spline's root | if < 1 % of pairs hold, or ablation changes L_self by < 0.002 nats per frame, drop the holding claim (§0.8 item 3 stays a property, not a use) |
| O-K | windings earn their place | Kelvin set reader with and without windings, on relationship specificity | keep if ≥ 0.002 nats per frame; else drop. A full braid-holonomy reader (C3/E1) is tried only if windings pass |
| O6 | warmth widening | Δ_c at the cap in > 30 % of held-out partners | halve the cap |
| O7 | fused kernel speed | microbenchmark of the mirrored kernel at N = 256, P = 40 on the H100 and the M1 | if > 12 ms per frame on the M1: P_S → 32 or N_S → 192; if the H100 achieves < 10 TFLOP/s, the budget doubles (still < $1.2 k per run) |
| O8 | discrete wall under live inputs | clamp and halving counts over 10 h of replayed live streams | as G4 |
| O9 | the shared reader on avatar renders | MediaPipe on renders | if blendshape reads are unstable on the avatar, retarget through the motor code alone and mask non-mouth channels in liveness |
| O10 | liveness with a mouth-only avatar | sequential-test power at the avatar's range | the known-partner prior carries the first minutes; unknown-partner gate written at 5–10 min (CE2 X4); a stranger is fed at the floor setting meanwhile |
| O11 | the debt's constants | b_max, ρ_b against a 90-day alternating-partner simulation | b_max large enough that one rupture can front-load a day's leak; ρ_b so that repayment takes ≥ 1 day |
| O12 | co-regulation is mutual in the model | annihilation of her agitation by his counter-structure and of his by hers, rates by q_j quantile on stitched pairs | if one direction never fires in > 90 % of interactions, the provenance assignment of soothing acts is wrong: retrain S with symmetric role sampling |

### 10.3 What H3 cannot express (stated)

- **Triads:** one relationship field and one rail pair per partner, with no structure for "him and her together".
- **Touch, and interoception beyond the motor code** (the needs' forms are innate scalars).
- **Specific events in long-term structure:** Kelvin structures are blends. Events live only in the episodic cache.
- **Full order of events:** windings and timestamps only.
- **An explicit count:** "the third time" is not represented.
- **Word meaning beyond a frozen embedding.**
- **Two tokens approaching each other by content alone:** they cannot (§0.8 item 5). Content acts through speed and through whom things meet.
- **Warmth outside the innate display seeds plus bounded widening** (CD3's caveat).
- **Attachment styles as settings:** there are none, by rule. Whether style-like differences emerge from temperament and K_j is untested.

### 10.4 Grafts: taken and not taken

| Graft | From | Taken? | Why |
|---|---|---|---|
| mirrored regularised images | own derivation (CF3's repair corrected) | taken | the exact ledger and the wall at once |
| learned near field + content factor in H | CF4 O1/O2 | taken | learned law with every invariant kept |
| abelian braid (windings) of Kelvin world-lines | C3/E1 via CF4 | taken, behind O-K | content plus relation, invariant to re-timing |
| fixed echo kernel | C8 | taken | the rail's echo gate |
| attending-not-answering as negative evidence | Fn5 via CF1 | taken, with expected answers only | still face |
| age-corrected reads, burn-in | CE2 X1 | taken | slow reads inside the training distribution |
| known-partner prior for liveness | CE2 X4 | taken | first minutes |
| integer need counters | Fn4 | not taken | the debt and dead zone already give an exact rate identity and exact zero here; counters would add a second need mechanics beside the flow |
| active melt of seeking | Fn2 | not taken | fast need discs give the afterglow bound by drag; an active term driven by n would itself break exact zero |
| node-to-node mirror on her face mesh | Fn3 | not taken | R already reads him through her own body; a second body substrate is bulk here |

### 10.5 Report 24 §7 as switches

| Switch | Settings and effect here |
|---|---|
| (a) s_ans | fraction of his identified answers that count (shared answer set); echoes never; changes the speed of satiation only (§4.5). 0.5 is CB1's suggestion, not a decision |
| (b) liveness | strict / per-person prior (known and present ⇒ live until evidence) / off (replays feed) |
| (c) relationship → self | ρ_c = 0 / small with an age-hardening guard (default) / larger |
| (d) stranger warmth | f_s = 0 / 0.3 into company only (default), never into him_j |
| (e) hurt | **debt (default):** brings missing forward, long-run intake = leak / off / leak form (raises long-run intake by up to 1 + χ_h v_max; 1.49× in t5) / "rejection raises capacity" (ι_max grows with recent hurt; the rate identity still caps long-run intake at the leak) |
| (f) anticipated lack | off (default) / on, κ_f ≤ 0.3κ |
| (g) complementing answers | counted only through what is warm in them (default) / any identified answer counts at s_ans |
| (h) temperament | one of the 4,284 learned vectors, a mean, or a chosen point in the box; includes the draft-selection temperature |
| (i) budget | $500–850 per run, $2.0–3.4 k sweep, plus shared extraction |
| (j) fallback | G1a's ladder, then any other design |
| (k) deletion | delete a moment's streams and cache entry; re-derive Kelvin structure by replaying the remaining days from the last snapshot before it (nights are replayable and capped); learned weights from the deleted days stay unless the anchor is rolled back too (stated) |

---

## 11. Checks run (scratch, /tmp/claude-0/h3vortex/)

| Script | What it checks | Result |
|---|---|---|
| core.py, t1_ledger_wall.py | velocity = Kirchhoff gradient (Fn1 kernel with exact Robin images); lone-vortex orbit; crossings and A drift for Fn1's images vs exact unregularised images | orbit 0.2122066 = theory; Fn1 images 0/10, 2/10 crossed (σ 0.05, 0.1; t = 6); exact images 2/10, 3/10 |
| t1b.py | the same with the solver converged (dt 0.001, tol 1e-12) | exact unregularised images still cross (1/10 at σ 0.05, 4/10 at σ 0.1), so the leak is in the law, not the solver |
| core2.py, t1c.py | the H3 law: gradient check with spline and content factor; rotation identity; A drift and crossings | 6e-10; 1.6e-16; 0/10 crossed at σ 0.05, 0.1, 0.15 (t = 6); pre-projection drift ≤ 2.8e-8 per step |
| t1d.py | normal velocity near the wall; 30 runs to t = 20; core spreading; 4× step | 1.7e-6 at r = 0.999999; 0/30, 0/30, 0/30; 2/30 at 4× step |
| t2_swap.py | partner exchange against offset | swap up to 0.95 widths; kept from 1.0 |
| t3_rail.py | leapfrog and lapping on the periodic rail | threshold 0.17–0.18; periods κh²/Γ, κ ≈ 71, 17, 5.6 |
| t4_misc.py | holding widths under a learned bump; merger ledger term; bitwise exact zero; pinned-work ledger term | stationary at 0.487 (speed 3e-4); merger and pinned terms exact to 13–15 digits; bitwise identical |
| t5_hurt.py | long-run intake under Fn1's hurt default vs the debt | 1.4896 vs 1.0000 (leak 1.0) |
| t6_tol.py | A drift of the learned law against solver iterations, no projection | 2.5e-7 (3), 5.9e-9 (6), 1.2e-14 (tol 1e-13) |
| t7_lf.py | leapfrog threshold under learned near fields | plain 0.17/0.18; +0.04 bump: leapfrog down to 0.12; −0.04 bump: threshold 0.20–0.24 |

Not re-run: Fn1's coarsening count (t5 there), CF4's lagged-mirror lead counts, Fn1's cost arithmetic (recomputed for the new integrator in §7.3).
