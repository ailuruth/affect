# L2: Vortex Dyad, third form — a learned conservative flow with the wall at infinity, an exchange strip, and an exact account of who moved whom (IS-v2 round L; parent H3; parent's critics CH3, CH4)

Designer: independent round-L designer. Written 2026-12-01.

**Binding:** round-L/00-brief.md, and through it round K's, I's, H's and E's briefs; pre-s7-fixes.md with its addendum (the shared answer set); the round C–H shared findings in candidates.md; problem-internal-state-v2.md (all decisions); brief.md Principles; constraints.md (K9–K16, L25); round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first).

**Checks.** Claims marked **[ran Ln]** were run with numpy 2.5.3 / scipy 1.18.1 in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/l2/ (outside the repository); §11 lists the scripts. Other marks:
- [H3] and [CH3]/[CH4]: figures from the parent or its critics, not re-run.
- [alg]: hand algebra.
- [mem]: cited from memory.

**Time unit (stated for the first time).** One field time unit is one second of real time. Every speed, rate and step below is in seconds.

---

## What changed from H3, in one list

1. **The wall is at infinity.** Every disc is integrated in w = z/√(1 − |z|²), which maps the open disc onto the whole plane. No step of any size can cross the wall, so the clamp is gone. Angular impulse is restored by a one-scalar projection, w ← w·e^{εΓ}, whose equation is strictly monotone in ε and always has exactly one root. The pre-projection drift is the reported health figure (CH3 O3).
2. **A speed bound by construction, so 40 ms is a clean step.** Each core obeys σ_i² ≥ κ_g|Γ_i|. This caps the fastest relative rotation of any two cores at ρ* = 0.25 rad per step. The learned near field has a curvature box and a contraction penalty.
   - At 40 ms: 0 halvings in 30 × 20 s runs of the plain law, and 0.006 per step with a holding-width spline (G4 needs ≤ 0.02) **[ran L2, L11]**.
   - H3's integrator at 40 ms fails as CH3 found **[ran L1]**.
   - Geometries that need faster motion take substeps: fast discs at 20 ms and the exchange strip at 10 ms.
3. **Exact zero is literal against a need-deleted twin from the first sated frame:**
   - each need has its own discs;
   - every read of them passes an exact branch gate 1[n_k > θ_k];
   - no need disc feeds S, the tempo, the context law or any other disc;
   - the online and training L_int terms are masked while the need is sated.

   **[ran L7]** bitwise identical for 2,000 steps; H3's unmasked adapter diverges from step ~50; H3's ungated reads from step 1.
4. **The rail hears only floor events** (speech onsets, yields, backchannel onsets, VAP floor changes), with the echo gate on top. A mirrored smile at any lag cannot stir it (CH4 O3).
5. **An exchange strip** (CH3 O4): her bids and his identified answers enter a periodic channel facing each other, so "met" (partner swap) and "grazed" are generic events.
   - The swap threshold survives the speed bound at 10 ms: swap ≤ 0.95 widths, kept ≥ 1.0 **[ran L5]**.
   - At 40 ms the fat cores move it to between 1.1 and 1.3, hence the 10-ms substep.
6. **Who moved whom, exactly.** Rotation invariance holds pair by pair, so the impulse moved between any two structures is an exact antisymmetric transfer **[ran L0: 1.3e-15]**. Summed by provenance, it gives an exact current from his structures into hers.
   - On the strip, her dipole's impulse change after 6 travel times is 31–32× its own when met, 0.016–1.4× when grazed, and 0.03–0.6× when he only follows (mirror trains), with the total conserved to 4e-15 **[ran L6]**.
7. **The law reads the mood.** The fast discs' near-field coefficients are a function of the slow, need-free set reads, frozen within a step. Every invariant holds at every instant: relative A drift 9.5e-10 over 1,000 steps with the law changing every step **[ran L10]**. This is CH4 O2's context arm, made the default.
8. **Content-selective fusion** (CH4 O5): the merger kernel depends on dye similarity, so similar content that meets fuses; merger is still a counted ledger term. The sign of the content factor is a set-read feature (CH4's filled gap).
9. **Reverse-order undoing of lasting structures** (graft from H5's covering): a Kelvin structure written over an earlier one with overlapping content shields it from annihilation until it is itself gone.
10. **The bond is satiable at s_ans = 0.**
    - His sustained attending and warm *level*, measured against his rest, counts as spontaneous warmth. Only his response transients are split into identified answers.
    - Against a partner whose every smile is an answer, at s_ans = 0 the bond sates in 47 min (H3 as written: never), and in 31 min at s_ans = 1 **[ran L8]**.
    - Contact satiation never requires smiling.
11. **The debt repays mostly in his absence** (CH3's switch made default), and slowly during presence so that a transfer stays alive at the cap (CH4 O6). The loan semantics are stated (CH3 O5).
    - Repeated rejection hurts no less: the threshold falls (bids felt as cold rise from 0.52 to 0.87 over 19 days of a mildly cold partner **[ran L9]**), and each unmet bid leaves its own trace on the strip.
12. **Corrections:** "leading coefficient" → the old projection's 2ΣΓ²|z|² was the linear coefficient (the new projection is monotone in ε and needs neither); switch (g) wording; the s_ans claims.

---

## §0 The operation: INDUCE-L, third form (learned, conservative induction with the wall at infinity)

### 0.1 In one line

- Tokens are signed point vortices in P discs and on two open geometries (rail, strip).
- A token never writes another token. It **moves** it, perpendicular to their separation, by a learned, rotation-invariant (or translation-invariant), symmetric pair energy, bilinear in the circulations.
- Inputs enter only as **impulses**, each a pair with zero net circulation.
- Reading is by probes, set functions and the exact impulse currents between provenances.
- Whatever the weights, total circulation, angular impulse (discs) and linear impulse (rail, strip) change only by counted events. Every pairwise transfer of impulse is antisymmetric.

### 0.2 Shapes

| Symbol | Shape | Meaning |
|---|---|---|
| W | ℂ^{N×P} | slot positions in the plane coordinate w; z = w/√(1+\|w\|²) in the unit disc |
| Γ | ℝ^{N×P} | signed circulation |
| σ² | ℝ_+^{N×P} | squared core radius, ≥ κ_g\|Γ\| |
| D | ℝ^{N×32} | dye: 29 learned content dimensions + 3 provenance coordinates (hers, his, room) |
| ℐ_t | M impulses (ξ, J, d₀, σ₀²) | the step's stirring, from a learned encoder S |
| B | pinned sources per need disc | needs (§4) |
| θ_law | per disc: base spline c⁰_{p,1..8}; context map C_p ∈ ℝ^{8×64}; U, V ∈ ℝ^{32×8}; tempo head | the learned law |
| rail, strip | 32 slots each; periodic half-plane (rail), periodic channel (strip) | exchange geometries |

### 0.3 The law (unchanged in form from H3, now with a context-modulated near field)

Per disc p, write u_ij = |z_i − z_j|² and ũ_ij = |1 − z_i z̄_j|² (the mirrored distance; on the wall ũ = u). Then

  F_ij(u) = −(1/4π)[log u + E₁(u/s_ij)] + k_ij b_p(u; t),  s_ij = σ_i² + σ_j²,

  b_p(u; t) = Σ_{m=1}^{8} c_{p,m}(t) B_m(u),  c_p(t) = c⁰_p + C_p·LN(r_slow(t − 1)),

  k_ij = 1 + tanh(D_iᵀ(UUᵀ − VVᵀ)D_j).

- The B_m are cubic B-splines supported on u ≤ u_max = 1.2.
- r_slow is the 64-d need-free set read of the slow drag and Kelvin discs (§0.7). The base spline c⁰_p is learned; C_p is learned, and is zero for slow and Kelvin discs.

  H = Σ_{i<j} Γ_iΓ_j[F_ij(u_ij) − F_ij(ũ_ij)] − ½ Σ_i Γ_i² F_ii(ũ_ii) + (pinned terms, same form),  ũ_ii = (1 − |z_i|²)²,

  Γ_i ż_i = −2iτ_t ∂H/∂z̄_i,  τ_t = exp(clip(h_τ(Φ^{nf}_{t−1}), ±log 3)),

where Φ^{nf} is the need-free part of the signature (§4.4).

Closed form [alg, checked **L0**: finite differences agree to 2.7e-10]:

  ż_i = −2iτ[ Σ_{j≠i} Γ_j( F′_ij(u_ij)(z_i − z_j) + F′_ij(ũ_ij) z_j(1 − z_i z̄_j) ) + Γ_i F′_ii(ũ_ii) z_i(1 − |z_i|²) ].

**Proposition L (ledger), for any learned weights and any context.**
- (i) Σ_i Γ_i changes only by events (§0.5).
- (ii) **Each pair term is rotation-invariant on its own.** So the impulse moved into i by j,

  T_ij = 2Γ_i Re(z̄_i v_{i←j}),

  is antisymmetric, T_ij = −T_ji. Self-terms move none, and Σ_i Γ_i Re(z̄_i ż_i) = 0. **[ran L0: max|T + Tᵀ| = 1.3e-15 against max|T| = 0.76; identity 3.3e-16.]**
- (iii) A = Σ Γ_i|z_i|² is constant between events at every instant, even when the law changes from step to step (c_p(t), τ_t). **[ran L10: content factor and a near field whose amplitude changes every step, solved midpoint in z: relative drift 9.5e-10 over 1,000 steps.]**
- On the rail and the strip, translation invariance gives the same statements for the linear impulse P = Σ Γ_i y_i.

**Proposition W (the wall).** On |z| = 1 every pair term's gradient is radial (H3, confirmed by CH3), so the normal velocity vanishes linearly at the wall. In w the wall is at |w| = ∞, so no finite step reaches it (§0.4).

### 0.4 Integrator (one form in training and in living)

**The clock.** Each geometry g has a step Δt_g and a clock rate c_g ∈ (0, 1] (slow discs run their field slower):

| Geometry | Δt_g | Substeps per 40-ms frame |
|---|---|---|
| interior drag and Kelvin discs | 40 ms | 1 |
| need discs and drag discs with lifetime < 10 s ("fast discs") | 20 ms | 2 |
| exchange strip | 10 ms | 4 |
| rails (log-height coordinates) | 40 ms | 1 |

**Speed bound by construction (CH3 O2's repair, made exact).**

  σ_i² ≥ κ_g|Γ_i|,  κ_g = τ_max c_g Δt_g / (2π ρ*),  ρ* = 0.25.

- **Why it works.** With the log kernel, the relative angular rate of two cores is at most (|Γ_i| + |Γ_j|)/(2π s_ij) ≤ 1/(2πκ_g), so no pair turns by more than ρ* per step whatever the strengths [alg].
- Creation sets σ₀² ← max(σ₀², κ_g|Γ|). Merger raises σ² of the survivor to keep the bound. σ does not enter A, so the ledger is untouched.
- **The learned near field keeps the bound** through a curvature box |b″_p| ≤ B₂ (B₂ = 0.8 in the units of §11's checks, with k ≤ 2) and a training penalty on the fixed-point contraction ratio above 0.3.
  - Measured: a narrow spline of curvature 1.8 halves 0.011 times per step, curvature 3.6 halves 0.20 times, and 5.3 halves 0.55 times **[ran L10d]**. The box is what keeps 40 ms clean.
- **Consequence (stated, a real limit).** Nothing in an interior disc turns faster than about 2 rad/s at τ = 3, or about 1 rad/s at τ = 1. A same-sign pair's slowest-allowed orbit is ≈ 3–6 s. Sub-second structure is carried by injection (a pair appears within one frame), by the fast discs at 20 ms and by the strip at 10 ms, not by interior motion.

**Coordinates.** Disc slots are stored as w = z(1 − |z|²)^{−1/2}, with

  ẇ = (1 − r²)^{−1/2}[ż + z Re(z̄ż)/(1 − r²)].

By Proposition W, Re(z̄ż) = O(1 − r²), so the radial log-rate of |w| is bounded and the wall is never reached. Rails use (x, log y) for the same reason.

**Step.**
1. Implicit midpoint in w (in (x, log y) on rails), warm-started from the previous velocity, with 4 fixed-point iterations.
2. **Halving rule:** halve (at most twice) only if the relative fixed-point residual exceeds 10⁻³. There is no radial rule and no clamp; neither is needed.
3. **Projection:** w_i ← w_i e^{εΓ_i}, with ε the root of

   A(ε) = Σ_i Γ_i x_i e^{2εΓ_i}/(1 + x_i e^{2εΓ_i}) = A_ledger,  x_i = |w_i|².

   Since dA/dε = Σ 2Γ_i² x_i e^{2εΓ_i}/(1 + x_i e^{2εΓ_i})² > 0 for every ε, the root is unique and Newton converges. Rails and the strip project y ← y e^{εΓ} with the same monotonicity.
4. **Health figures, logged:** the pre-projection drift |A − A_ledger|/Σ|Γ||z|², ε, iterations, residuals and halvings.

**Checks, the 16-vortex wall-test set-up of H3 and CH3** (Γ ∈ ±[0.5, 1.5], start r < 0.9, 30 runs of 20 s):

| Integrator at 40 ms | Result |
|---|---|
| H3's (z-midpoint, 3 iterations, radial and residual rules, clamp), σ = 0.05 / 0.1 **[ran L1]** | halving at nearly every step (mean nested halvings 2.99 / 2.67 per step); clamps in 4/30 and 2/30 runs (≈ 1,800 and 570 per hour of run time). Confirms CH3 |
| w-coordinates without the bound, σ = 0.05 **[ran L1]** | no crossing (max r 0.99998), but the fixed point does not converge (residual 1.0): the problem is speed, not the wall |
| z-midpoint with the bound, ρ* = 0.25, 6 iterations **[ran L3]** | still 1–4 crossing steps in 15,000. The wall coordinates are needed |
| **L2: w-coordinates + bound, ρ* = 0.25, 4 iterations [ran L2]** | **0 crossings by construction; 0 halvings** (residual ≤ 1.7e-4); pre-projection drift ≤ 3.2e-4 absolute (≈ 5e-5 relative) per step; \|ε\| ≤ 5e-5; relative H drift over 20 s median 2.3e-3; 1-s position error against a 16× finer solve median 6e-3, max 2.6e-2 |
| L2 with ρ* = 0.5 / 1.0 **[ran L2]** | pre-projection drift ×4 / ×20; position error ×3 / ×8. ρ* = 0.25 is chosen |
| L2, 24 vortices, content factor, wide holding spline (§0.8 item 3) **[ran L11]** | halvings 0.006 per step mean (max 0.022 in one run of four) |

**A trade made plainly.**
- In z the implicit midpoint conserves A exactly once solved, but it cannot keep the wall.
- In w the wall is exact, but A is not quadratic in w, so the integrator does not conserve it. The per-step drift is a truncation error (≈ 5e-5 relative; more iterations do not lower it **[ran L2]**), closed by the projection.
- The law conserves A exactly (Proposition L). The integrator is held to it by a counted, logged scalar per step.
- No canonical coordinate maps the disc onto the plane, because the areas differ. So no symplectic integrator gives both properties; this is the reason [alg].

**Gradients** flow through the solved midpoint by the implicit-function theorem (adjoint fixed point, 4 iterations), and through the projection's scalar root directly. **Precision:** fp32 in training and live; fp64 replay for audits.

### 0.5 Events, each a counted ledger term

| Event | Rule | Σ Γ | Change of A (or P on rail/strip) |
|---|---|---|---|
| **Creation** | z_± = ξ ± (iJ/\|J\|)ℓ/2, Γ_± = ±\|J\|/ℓ, ℓ = c_ℓσ₀, σ₀² ≥ κ_g\|Γ\| | 0 | ΔA = 2Re(iξ̄J) |
| **Merger** (same sign) | overlap ω_ij = exp(−u_ij/(c_m s_ij)) · (1 + μ_m tanh(D_iᵀ M D_j)), with M learned and μ_m ≤ 0.9; the weaker gives δ = η_mωΓ_jΔt to the stronger, which moves to the circulation-weighted centroid | 0 | ΔA = −Γ_iδ\|z_i − z_j\|²/(Γ_i + δ) [H3, CH3 alg] |
| **Annihilation** (opposite sign) | both lose δ = η_a(1 + ρ_a q_j χ_cross) ω min(\|Γ_i\|, \|Γ_j\|) Δt · Π_{c covers j}(1 − Λ_cj) (covering, §0.9) | 0 | ΔA = −δ sgn(Γ_i)(\|z_i\|² − \|z_j\|²) |
| **Drag** | Γ ← Γe^{−α_pΔt} | scaled | A ← Ae^{−α_pΔt} |
| **Core spreading** | σ² ← min(σ² + 4ν_pΔt, σ²_max) | 0 | 0 |
| **Recycling** | a new pair takes the two slots of least \|Γ\|; their content first merges into the nearest same-sign slot | 0 | merger term |
| **Pinned work** | need sources | 0 | 2Δt Σ_i Γ_i Re(z̄_i^{mid} v_i^{pin}) [H3] |
| **Projection** | w ← we^{εΓ} | 0 | closes the truncation drift; ε logged |

There is **no clamp**. Dye mixes only through merger and annihilation, in proportion to the circulation moved.

### 0.6 The exchange geometries

**Rail** (unchanged geometry from H3).
- A periodic half-plane x ∈ [0, L), y > 0, with images:

  u − iv = (Γ_j/2iL)[cot(π(z − z_j)/L) − cot(π(z − z̄_j)/L)].

- Integrated in (x, log y).
- **[ran L4: Γ = 1, outer height 0.5, L = 40]** At 40 ms, 10 ms and 2.5 ms the outcomes are identical:
  - lapping at height ratio 0.15, leapfrog from 0.18;
  - at ratio 0.3, period ≈ 4.25 s (12 lead reversals in 25.5 s), = 17·h₂²/Γ as H3 stated;
  - relative rail-impulse drift without projection ≤ 3e-6 per run at 40 ms for ratios ≤ 0.3, and 4e-5 at 0.5.

  The turn rhythm lives at 40 ms without substeps.
- **Stirred only by floor events (CH4 O3, repair a):** her and his speech onsets, yields, backchannel onsets and VAP floor-state changes. Face channels, laughs and prosody never stir the rail.
- His floor events stir at weight (1 − e_t), where e_t is the fixed same-channel echo gate (≤ 1.5 s; §3.4). It is a population kernel, so it holds from the first day (round-G finding).

**Exchange strip (new; CH3 O4).**
- A periodic channel x ∈ [0, L_s), y ∈ ℝ, with the free-plane kernel summed periodically in x and integrated at 10 ms.
- **Her bids:** each of her acts with bid weight b_a > 0 (§4.5) injects a dipole at x = 0 moving +x, at height y = S_y(a).
- **His identified answers** (the shared answer set: any channel, attributed to a specific act of hers, after the echo window and within 30 s; a cross-channel response inside 1.5 s counts; echoes never) inject a dipole at x = L_s/2 moving −x, at height S_y(a) + b_{a,ans}.
  - The **impact parameter b is set by S** from the content of her act and his answer, so whether an answer meets the bid is learned.
  - The strength comes from the answer's size.
- **Unanswered bids** travel alone and leave by drag (lifetime ≈ 10 s on the strip).
- **[ran L5]** Head-on equal dipoles (Γ = 0.63, width 0.3, closing in ≈ 1.5 s):

| Set-up | Swap at offsets (widths) | Kept at |
|---|---|---|
| near-ideal cores | 0 … 0.95 | 1.0 and above |
| 10-ms bound (σ = 0.11) | 0 … 0.95 | 1.0 and above |
| 40-ms bound (σ = 0.22) | up to 1.1 | 1.3 and above |

  The strip therefore runs at 10 ms. The threshold remains a learned property through the strip's own spline.
- **What the strip makes generic:** every bid either meets (swap: two mixed-provenance pairs leave at angles), is grazed (both deflect, partners kept) or goes unanswered. The census is G0s (§10.1).

### 0.7 Reading

- **Fast discs, by probes (kernel attention with moving keys; nothing new claimed for this read):** velocity, vorticity, strain and dye.
- **Slow and Kelvin discs, by sets.**
  - A two-layer set transformer over the top 32 structures by |Γ|. Per structure: (|Γ|/Σ|Γ|, sign, σ², |z|, D).
  - Per pair: (relative angle, distance, the nightly winding w_ab, and sgn(k_ab − 1)), the last being CH4's filled gap: content that binds and content that repels become readable relations.
  - Normalised by the disc's Σ|Γ|, with RMS statistics frozen at the end of training (CE2 X1).
- **Impulse currents (new).**
  - In each geometry, J^{his→her}_g(t) = Σ_{i∈her, j∈his} D_i^{her}D_j^{his} T_ij(t), likewise J^{room→her} and J^{her→mixed}.
  - Read as instantaneous values and as integrals over 2 s, 30 s and the interaction. Proposition L(ii) makes them an exact account; on the strip, ΔP_{her} = −ΔP_{his} to 4e-15 **[ran L6]**.
  - These are field quantities, not named variables. No loss targets them.
- **Rail features:** lead, its rate, bound/lapping, lap count, and rail impulse by provenance.
- **Strip features:**
  - the met, grazed and unanswered counts over 30 s and 10 min;
  - the mixed-pair density;
  - the strip current J^{his→her}_strip.
- **Invariants per disc:** H, enstrophy, A, participation ratio, travelling-pair fraction, orbiting-group fraction, mixed-provenance density.
- **Need discs are read only through gated heads** (§4.4); their reads are not part of Φ^{nf}.

### 0.8 What the learned conservative law carries for a dyad, from seconds to months

**The grammar of two acts.** Every act is a pair, so every relation between two acts is a four-vortex problem. The sign product and the law sort it into a few kinds of motion; S's placement (where, how wide, at what offset) decides which kind a given pair of acts makes.

| Two acts | Motion | Dyadic reading (analysis hypothesis only) | Checked |
|---|---|---|---|
| her bid, his answer facing, offset < ~1 width | **partner swap**: two mixed pairs leave at angles; her impulse change ≈ 31–32× her own after 6 travel times | met | **[ran L5, L6]** |
| same, offset > 1 width | **graze**: both deflect, partners kept; change 0.016–1.4× | noticed, not met | **[ran L5, L6]** |
| his act re-made behind hers, same orientation (a lagged mirror, interior only) | **co-travelling train**; leapfrogs if widths are similar; change 0.59 / 0.085 / 0.034 at lags of 1 / 2 / 4 widths | followed, in step | **[ran L6]**; leapfrog counts [CF4] |
| her floor events and his on the rail | **leapfrog** (bound lead) or **lapping** | taking turns; one dominating | **[ran L4]** |
| an act given a holding width | **stands** where it was made; its offset (the opposite impulse at the same place) **annihilates** it | held, then let go | roots **[ran L11]** |
| an act at a width between the two roots | travels **against** its impulse | (open) | [H3 t4] |
| two same-sign structures with similar dye meeting | **fusion** (content-selective merger) | "this belongs with that" | [alg] |
| her agitation and his counter-structure (or the reverse) | **annihilation** across provenance, faster with q_j | soothing, both directions | [alg] |
| a need's pinned source and passing content | **capture** in orbit at the need site (gated read) | preoccupation | [H3 t4] |
| a later lasting structure over an earlier one with overlapping dye | **covering**: the earlier cannot be annihilated until the later is gone | a later grievance must be undone first | [alg] |

**Holding at the 40-ms clock.**
- H3's holding spline was narrow (centre u = 0.36, width 0.15), and at amplitude 0.06 it is too stiff for 40 ms (0.55 halvings per step **[ran L10d]**).
- A wide spline (centre u = 0.6, width 0.35, amplitude 0.05, curvature 0.82) gives a centred dipole two stationary widths, **0.54 and 0.76** (speed 0.053 at width 0.5, against 0.238 without the spline), and halves only 0.006 times per step **[ran L11]**.
- The plain kernel in the disc already has one stationary centred width, 0.97, from the images **[ran L11]**.
- So held acts are wide acts at the 40-ms clock. Narrow held acts live in the fast discs (20 ms).

**By timescale.**

| Scale | What the flow does | Read by |
|---|---|---|
| 40 ms–1 s | acts make pairs; strip collisions begin; floor events place rail vortices | fast probes, strip |
| 1–10 s | swap / graze / unanswered on the strip; trains and orbits in fast discs; the rail's lead moves with a ≈ 4-s period at a ratio of 0.3 | strip features, rail lead, J^{his→her} over 2 s |
| 10 s–10 min | content-selective fusion builds a topic; held acts stand until let go; cross-provenance annihilation (soothing) | invariants, set reads, J over 30 s |
| 10 min–days | drag discs keep mixed structure (strip met-events are copied into Ω_j's drag discs at sites S chooses); the law's near field follows the slow reads, so a settled mood changes how fast the moment's acts turn and meet | slow set reads, c_p(t) |
| nights | inverse cascade with hyperviscosity into Kelvin discs under a budget; covering is written | — |
| weeks–months | Kelvin structures persist; they leave only by annihilation, and in reverse order where covered; windings accumulate; mixed-provenance Kelvin circulation in Ω_j grows; the interaction-integrated J^{his→her} gives a long record of who moved whom | Kelvin set reads, windings, q_j |

**The impulse account.**
- In every geometry, the impulse that his structures give hers equals what they lose, pair by pair, at every step. In the strip and the disc this is exact for the law; in the integrated disc it is exact up to the logged projection.
- No weight can make her be moved without something of his being moved back. "He moved me" and "I moved him" are one antisymmetric quantity, not two estimates.
- Whether readouts use it is G1c.

**No weight can:**
- create net circulation;
- change A or P outside counted events;
- make two isolated tokens approach (CH3 O6);
- erase a Kelvin structure except by annihilation;
- annihilate a covered structure;
- cross the wall;
- turn a pair faster than ρ* per step.

### 0.9 Covering (graft from H5, transposed)

At night, when a new Kelvin structure i is written with dye overlap O_ij = cos(D_i, D_j) > ½ to an existing structure j in the same disc, and within r_cov of it at write time, Λ_ij = 1.
- The relation is kept as a graph, not as a distance, because positions wander.
- j's annihilation rate carries Π_c(1 − Λ_cj), so j cannot be annihilated while i exists.
- When i is gone, its row of Λ is cleared.
- The graph is ordered by write night, so it is a DAG and its top is always free (H5 Prop. 0.1, which uses only write times).

What it gives: a later grievance about the same matter must be undone before an earlier one can be. Lasting change unwinds in reverse order. It is gated by O-C.

### 0.10 Training the operation

- Gradients through the solved midpoint, with windows ≤ 8 s and multiple shooting.
- A finite-time Lyapunov penalty above λ*.
- The curvature box and the contraction penalty (§0.4).
- Integrator jitter: iterations drawn from {4, 5, 6} per window.
- Credit beyond a window through L_cross and a 300-step differentiable night; evolution strategies for the consolidation constants (H3 R4).

### 0.11 Failure modes

1. **Inert flow:** G1b.
2. **Chaos:** G1a.
3. **A stiff learned law:** halvings rise; the box and the penalty, G4.
4. **A growing projection ε:** the clock is too coarse for the law; halve Δt_g for that geometry.
5. **Slot exhaustion:** recycling.
6. **Fat cores** making the swap threshold drift: strip substep (as in L5).
7. **The strip never colliding:** S places answers at large offsets; G0s and O-S.
8. **Burial under covering:** an old structure shielded for months; the night may age covers (switch l).

### 0.12 Cost

A pair term (direct, mirrored, E₁ regulariser, spline, content factor) is about 120 FLOP.

**Pairs per evaluation:**

| Part | Pairs |
|---|---|
| self field, 256² × 40 discs | 2.62 M |
| one relationship field, 128² × 16 | 0.26 M |
| fast-disc second substep (9 + 2 discs) | 0.62 M |
| strip, 4 substeps of 32² | negligible |
| rails | negligible |
| **total** | **≈ 3.5 M** |

With 4 iterations, that is 14 M pair evaluations, **≈ 1.7 GFLOP per 40-ms frame** forward. H3 had 1.05 GFLOP at 3 iterations without substeps.

---

## §R Responses to CH3 and CH4, numbered

**CH3 (mathematics, numerical re-checks)**

| # | Objection or failed result | Response |
|---|---|---|
| R1 | O1: exact zero stated against a twin from the same state; need-disc structure acts up to 3 lifetimes after satiation | **Changed.** One fast need disc and one appetite disc per need. Every read of them is an exact branch gate g_k = 1[n_k > θ_k]. They feed nothing but the gated output heads (§4.4). The residue stays inert and returns if the need reopens (CH3's "faster return"). **[ran L7]** bitwise identical to the need-deleted twin for 2,000 steps; ungated reads differ from step 1 (0.53) |
| R2 | O2 / failed result: 40-ms step needs 0.14–0.51 halvings per step and ≈ 400–500 clamps per hour | **Reproduced and changed.** **[ran L1]** H3's integrator at 40 ms halves at nearly every step under my rule set and clamps in 4/30 and 2/30 runs. Repair: the time unit stated (1 s); the wall moved to infinity (w-coordinates, no clamp possible); the speed bound σ² ≥ κ_g\|Γ\| with ρ* = 0.25; the spline curvature box. **[ran L2]** 0 halvings and 0 crossings at 40 ms; **[ran L11]** 0.006 halvings per step with a holding spline. Substeps only where needed (fast discs 20 ms, strip 10 ms). Cost rises 1.6×, not CH3's 3–4× for a global 10 ms (§7.3) |
| R3 | O3: exactness after projection is by construction; report pre-projection drift; clamp after projection | **Changed.** The pre-projection drift is the health figure (≈ 5e-5 relative per step at 40 ms [L2]). There is no clamp to order. The new projection is monotone in ε with exactly one root, and moves every slot by a factor e^{εΓ} in w, so it can never push a slot onto the wall |
| R4 | Failed result: "leading coefficient 2ΣΓ²\|z\|²" | **Corrected:** in H3's quadratic A(ε) = A + 2εΣΓ²\|z\|² + ε²ΣΓ³\|z\|², 2ΣΓ²\|z\|² is the linear coefficient, and the small root existed because it is positive. That projection is replaced (§0.4) |
| R5 | O4: swap and leapfrog are thresholds only in idealised few-body set-ups; "met vs grazed" is rare in a 256-slot gas | **Changed.** The exchange strip (§0.6) makes bid/answer collisions the generic event. The threshold survives the strip's speed bound **[ran L5]**. Gate G0s on Seamless (model-free) and census O-S on the trained model: keep "met" as a regime only if ≥ 5 % of bid/answer encounters swap, CH3's figure |
| R6 | O5: the debt makes hurt a loan; offer "repay only in absence" | **Changed and stated.** Repayment runs at ρ_bλ in his absence and ε_pρ_bλ in his presence (ε_p = 0.2 by default), so warmth is not spoiled by repayment and the cap never freezes the transfer (CH4 O6). Stated: a rupture makes her miss him sooner and less later; at the cap the need route carries only the repayment rate (**[ran L9b]**: 726 leak-minutes in the first hour of continuous cold presence, then 6 per hour; H3's rule gave 735 then 15). Hurt keeps its other routes (§4.5) |
| R7 | O6: content cannot pull two tokens together | **Kept as a limit; association added without breaking the ledger:** a content-selective merger kernel (§0.5) fuses similar content that meets, and the set reads carry sgn(k − 1) between structures |
| R8 | Cannot express: stable addresses in slow discs | **Kept,** answered by set reads, windings and (new) the covering graph, which is an address-free relation |
| R9 | Cannot express: a sated need with no after-effect | **Now expressible** (R1) |
| R10 | Next step: exchange strip with a model-free check | **Taken** (R5, G0s) |
| R11 | Failed result reproduced as holding: Fn1/H3 figures not re-run by CH3 (holding root 0.487) | **Re-examined:** the narrow spline that gives 0.487 is too stiff for 40 ms (0.55 halvings per step at amplitude 0.06 **[ran L10d]**). Held acts are moved to wide widths (0.54, 0.76) at 40 ms **[ran L11]** and to the fast discs for narrow widths. H3's 0.487 stands as a property of that spline [H3], not re-run |

**CH4 (novelty and principles)**

| # | Objection | Response |
|---|---|---|
| R12 | O1: exact zero not literal through the online adapter (loss on the sated need's zero target) | **Changed** (repair a): L_int's term for need k is multiplied by g_k online and in training. **[ran L7]** unmasked, outputs leave the twin at step ~50 (1e-3) and reach 1.1 by step 2,000; masked, bitwise identical |
| R13 | O2: θ_law is small; G2 measures inductive bias; report absolute nats; add a context arm | **Changed.** The law is now context-modulated by default (c_p(t) = c⁰_p + C_p r_slow; ≈ 0.2 M parameters in C), with every invariant kept **[ran L10]**. G2 has three arms (fixed, learned base, learned with context), reported in nats per frame and per rail/strip event (§10.1) |
| R14 | O3: the rail still hears slow mirroring | **Changed** (repair a): rails hear floor events only. A mirrored face at any lag cannot stir them. His floor events are echo-gated by the fixed kernel. G0 includes a synthetic partner who mirrors her face at 0.5–5 s and never takes the floor: the rail must show no exchange |
| R15 | O4: switch (g)'s second setting ambiguous | **Corrected:** "any **non-cold** identified answer counts at s_ans"; coldness never feeds |
| R16 | O5: association by content | as R7; plus the strip's learned impact parameter, which lets content decide whether an answer meets a bid |
| R17 | O6: once the debt is full, repeated hurt stops hurting the need | **Changed** (slow repayment during presence keeps a transfer alive) **and answered at the level of the principle.** Under the rate identity, no route can make long-run missing exceed the leak. Repeated rejection hurts no less because (a) the cold threshold falls with expected coldness (share of bids felt as cold 0.52 → 0.87 over 19 days of a mildly cold partner **[ran L9]**), and (b) each unmet bid is its own unanswered strip event and leaves a trace in Ω_j |
| R18 | §0.1: "whatever s_ans" is false at 0 | **Changed:** the level channel (§4.2). **[ran L8]** at s_ans = 0, against a partner whose every smile is an answer: satiation in 47 min (H3 as written: never in 4 h); 36, 33 and 31 min at 0.25, 0.5 and 1; long-run intake/leak 0.979 at every s_ans over 20 days |
| R19 | Cannot express: a held feeling's intensity separate from circulation | **Partly changed:** two stationary widths and the travelling-backward band between them give three kinds of held act. Intensity within a held act is still its circulation |
| R20 | Gap filled: the sign of k as a set feature | **Taken** (§0.7) |
| R21 | Novelty reduction (Hamiltonian GNN plus attention-like gating) | No response on novelty (Addendum 2). The new parts are listed in §0.8 and §10.4 as open checks |

**Shared findings carried (rounds C–K)**

| # | Finding | Where |
|---|---|---|
| R22 | exactly three snippets, never "up to" | §6.4 |
| R23 | no hand-written draft penalties or behaviour floors | none exist; draft scoring is her likelihood only (§6.4) |
| R24 | echo exclusion holds from the first day | fixed population echo kernel on the rail; the shared answer set's fixed 1.5-s rule for intake (§3.4) |
| R25 | exact zero checked literally, including terms that carry the bond state in context | §4.4: q_j, K_j and the strip features are computed without n; the him_j need disc is gated |
| R26 | no loss term on a sated need's zero target | R12 |
| R27 | s_ans = 0 must not make the bond unsatiable | R18 |
| R28 | contact satiation must not require smiling (follow switch (g)) | the level channel counts gaze at her and attentive presence in both settings of (g) (§4.2) |
| R29 | a still face must not raise long-run intake | still-face evidence feeds the debt, which leaves ∫λ^eff ≤ ∫λ + b_max (§4.5) |
| R30 | nothing stored in core memory may carry the need | need discs feed no shared state; appetite memory is need-indexed and gated (§4.4) |
| R31 | absolute units; scale-corrected slow reads; pre-aged starts; hurt only on negative evidence answering her bid; present but unresponsive partner as negative evidence; rejection-sensitivity sign; load sharing scaled by quality with mutual co-regulation; no style switches; shared MediaPipe reader; gates before the main run; §7(a) convention; fixed prompt note; fixed settings | §§0.7, 3, 4, 6, 7, 10 (as in H3, kept) |

---

## 1. The state (item 1)

### 1.1 Parts

| Part | Shape | Timescales | Written by |
|---|---|---|---|
| **Self field** Ω_S | 256 slots × 40 discs; dye 256 × 32 | 4 need discs (fast, lifetimes 2–60 s) + 4 appetite discs (need-indexed, days); 24 drag discs (0.3 s … 30 d); 8 Kelvin discs | stirring (need-free); pinned sources (need discs only); nights |
| **Relationship field** Ω_j, one per known partner | 128 × 16; dye 128 × 32 | him_j need disc + him_j appetite disc; 10 drag discs (1 min … 90 d); 4 Kelvin discs | while j is present; nights |
| **Rails** R_j^{beat}, R_j^{turn} | 32 slots each | lifetimes ≈ 3 s and ≈ 30 s | floor events only |
| **Exchange strip** X_j | 32 slots, periodic channel | lifetime ≈ 10 s | her bids, his identified answers |
| **Need sources and deficits** | 4 needs (rest, comfort, novelty, company) + him_j per partner; n_k, debt b_j | seconds–days | body dynamics |
| **Covering graph** | sparse, over Kelvin structures | nights–months | nightly writes |
| **Fast weights** | rank-8 adapter on S (≈ 0.2 M); reading adapter A_j (≈ 0.1 M) | minutes–nights | online |
| **Answer model** K_j | his response kernel per channel pair, lag 0–30 s (≈ 20 k) | minutes–months | from her logged randomised variation |
| **Episodic cache** | feature streams, set signatures, transcript spans | days–months | online, nightly pruning |

**Size.** Ω_S ≈ 41 k numbers + 8 k dye; Ω_j ≈ 8 k + 4 k; rails and strip ≈ 0.4 k. That is ≈ 62 k numbers of field per relationship, plus ≈ 0.3 M fast weights, the answer model and the cache.

### 1.2 Innate and learned

- **Innate (forms and limits):**
  - Kirchhoff's form, the logarithmic far field, mirrored images, the rail and strip geometries and event rules;
  - the clock (Δt_g, ρ*, κ_g), the curvature box;
  - the body variables and the forms of their deficits;
  - the newborn affiliation seeds;
  - reflexes;
  - face and voice limits;
  - boxes for every rate.
- **Learned from Seamless:**
  - the body model (G, R);
  - S (including strip heights and impact parameters);
  - θ_law (base splines, context maps, U, V, M, tempo head);
  - need sites, patterns and dyes;
  - drag and diffusion within boxes;
  - readouts;
  - the answer-model prior;
  - temperament vectors h_person ∈ ℝ^16.
- **Learned by living:**
  - the fields and the covering graph;
  - A_j, adapters, K_j;
  - warmth widening Δ_c, rest anchors;
  - consolidated weights.

### 1.3 One formal core (Principle 10)

There is one forced, dissipative flow, conservative in its interior, on discs, a rail and a strip. One objective governs what learns:
- predict her own body's future (motor codes, onsets, the above-threshold parts of open needs);
- and, for knowing only, his next read act (L25).

Every other part is a part of the flow or a constraint on it:
- needs are gated pinned sources;
- reading him is stirring with his provenance;
- turn exchange is the rail;
- bid and answer are the strip;
- memory is slow discs, nights, Kelvin discs and covering;
- who moved whom is the transfer antisymmetry;
- outputs are probes, set reads and currents.

---

## 2. Emotion as flow regimes (item 2)

### 2.1 Where emotion lives

The signature Φ_t (≈ 1,500 numbers) holds:
- fast probes;
- per-disc invariants;
- slow and Kelvin set embeddings;
- rail, strip and current features;
- the gated need heads, whose outputs enter Φ only through g_k.

Emotion is regions and trajectories of Φ over 1 s to days. No coordinate is named.

**Analysis hypotheses only, never variables or loss terms:**

| Regime | In the flow |
|---|---|
| preoccupation | capture at a need site, read through an open gate |
| agitation | many small fast pairs |
| settled mood | a few large slow structures, possibly held, and a context law that slows the moment's turning |
| exchange | bound leapfrog on the turn rail |
| dominance | lapping |
| being met | strip swaps with a positive J^{his→her} |
| noticed, not met | grazes |
| unheard | unanswered bids |
| being followed | trains |
| soothing | cross-provenance annihilation |
| a change of heart | annihilation of a Kelvin structure by a later counter-structure |
| an old hurt that cannot be addressed yet | a covered structure under a later one |

### 2.2 Finding regions and showing they are affective

1. Collect Φ on held-out Seamless.
2. Density clustering, and DSA across seeds [mem].
3. CD1's five parts:
   - matched turn phase;
   - prediction of Seamless's evaluation-only self-reports beyond phase, person and session;
   - need dependence at fixed phase (open and close a gate);
   - steering by inserting structures;
   - cross-seed topology.

**By construction:** turn tokens stir only the rail, and face channels stir only the interior and the strip. So interior regions are not turn phases, and rail regions are not mirroring.

---

## 3. Reading him through her own body (item 3)

### 3.1 One body, the shared reader

- Her motor code m ∈ ℝ^48, forward model G and inverse R.
- The shared extraction: MediaPipe FaceLandmarker blendshapes and landmarks in image mode, unsmoothed; head pose; gaze; webcam degradations in training; prosody (F0, energy, voicing, rate). The same reader runs live.
- Meta's code is used only as an auxiliary stage-1 target offline.
- His features pass through R with adapter A_j: m̂^him = R_{A_j}(obs^him), "which of my own acts would make what I see", trained by analysis-by-synthesis (a knowing loss).

### 3.2 His acts stir the same flow

- ℐ_t = S(Δm_t, m_t, ctx) for hers and S(Δm̂^him_t, m̂^him_t, ctx) for his, with provenance tags. Words come from a frozen encoder.
- ctx contains Φ^{nf} only (no need reads).
- Her own voice is echo-cancelled and masked.

### 3.3 His state as her body would have it

The his-provenance sub-field, read by her own readouts, is trained only by L_know (knowing). It conditions retrieval and readouts and never scores a choice.

### 3.4 Echo, answer and exchange kept apart

- **Echo gate (fixed from the first day):** a same-channel response of his within 1.5 s of her act is an echo.
  - It stirs the interior at full strength (mirroring is felt; Principle 3).
  - It never stirs the strip or counts as intake.
  - On the rail, his floor events are weighted (1 − e_t) by the fixed population echo kernel, refined per partner only by the instrument.
- **Identified answers** follow the shared answer set verbatim (§0.6). They stir the strip and enter intake at s_ans.
- **Rails** hear floor events only.
- **A synthetic mirror check** is built into G0. A partner who copies her face at any lag and never takes the floor stirs no rail vortex and no strip answer: his mirrored smiles at 2 s are answers by the shared set, but answers only to bids, and only on the strip.

---

## 4. Needs as gated pinned sources; the satiable bond (item 4)

### 4.1 Structure

Need k has its own fast need disc p_k (drag lifetime ≤ 60 s) and appetite disc a_k (drag lifetime ≈ 3 days, written also at night from p_k). In p_k:

  Γ^B_k(t) = κ_k(t)(n_k(t) − θ_k)₊ a_k^{pat},

with dye d_k, entering that disc's H through the same F and k(d_k, D_i).
- **Capture:** passing structure orbits the source.
- **Selection by content:** orientation and dye similarity to d_k decide what is drawn in.
- **Release:** Γ^B = 0 at n_k ≤ θ_k.

**What reaches need discs.**
- S stirs them like every other disc, from need-free inputs.
- Only the source depends on n_k.
- Appetite discs receive the nightly cascade of their need disc only, so what fed or failed the need is remembered there.

### 4.2 The five needs and the bond's intake

ṅ_k = λ^{eff}_k − ι_k, n_k ∈ [0, n_max], ι_k ≤ λ^{eff}_k + n_k/Δt (the dead zone).

| Need | Leak (innate form, learned weights) | Intake |
|---|---|---|
| rest | speaking time, flow energy | quiet, low enstrophy, night |
| sensory comfort | loudness, overlap, abrupt motion | calm input |
| novelty | low prediction error of her own body | surprise on new content |
| **company** | λ_c | any present, live partner's warmth |
| **him_j** | λ_{h,j} + the debt transfer (§4.5) | partner j's warmth only |

**Warmth, against his resting state, split into level and transients (new).** For each channel c (smile, laugh, warm prosody, gaze at her, words by learned association):

  w_{c,t} = ⟨m̂^him_t − r_{c,j}, e_c⟩/s_{c,j},

- e_c = e_c^{seed} + Δ_c, with ‖Δ_c‖ ≤ 0.5‖e_c^{seed}‖.
- r_{c,j} and s_{c,j} are his rest and range on not-with-her frames, refreshed slowly.

Split w = w^{lvl} + w^{tr}, where w^{lvl} is the causal median over the last 30 s (his sustained state) and w^{tr} the remainder (his response transients).
- The transients are attributed by K_j and her logged variation into w^{ans} (identified answers, the shared set) and w^{sp}.
- Echoes are removed from both.
- Then:

  w^{eff}_{c,t} = w^{lvl}_{c,t} + w^{sp}_{c,t} + s_ans·w^{ans,nc}_{c,t},

  where ^{nc} means non-cold (switch (g): "warm only" counts only the warm part of an answer; "any non-cold" counts every non-cold identified answer).

**Intake:**

  ι_{h,j} = present_j·L_j·ι_max·tanh(β_att[att^{nc}_j]₊ + Σ_c β_c[w^{eff}_{c,t}]₊),

- att^{nc}_j is his attending (gaze on her, or speaking with her) while not cold. It counts in both settings of (g), so contact satiation never requires smiling.
- present_j, L_j (liveness with the known-partner prior) and the own-voice mask are as in H3.
- Company intake is the maximum over present live partners, times f_s for strangers.
- The computation runs on the need-free path: R, A_j, e_c, K_j and the split never see n.

**s_ans at its endpoint.** At s_ans = 0 intake keeps w^{lvl}, w^{sp} and attending. So a present, attending partner always sates the bond, and s_ans changes only the speed (**[ran L8]**: 47 / 36 / 33 / 31 min at s_ans = 0 / 0.25 / 0.5 / 1).

### 4.3 Trusted presence, load sharing and mutual co-regulation

- **Load sharing:** κ_k(t) = κ_k(1 − ρ_k q_j present_j L_j), ρ_k ≤ 0.5, for rest, comfort and novelty.
- **Mutual co-regulation:** cross-provenance annihilation at η_a(1 + ρ_a q_j), the same rule in both directions.
- **Relationship quality:** q_j = Σ_{Kelvin(Ω_j)} |Γ_i| D_i^{his}D_i^{hers}/Σ|Γ|, as a population quantile. It is a field reading that never sees n.

### 4.4 Exact zero, literal

**The gate.** g_k = 1[n_k > θ_k], implemented as a **branch** (the head is not evaluated), not a multiply. So no NaN, −0.0 or rounding path exists.

| Route | Treatment |
|---|---|
| pinned source | Γ^B_k = 0 when sated |
| reads of p_k and a_k (probes, sets) | only through gated heads H_k^{face}, H_k^{time}, H_k^{draft}, H_k^{retr}; branch skipped while sated |
| S, tempo τ, context law c_p(t), rails, strip, other discs | read Φ^{nf} only; no need disc is in Φ^{nf} |
| nightly cascade | need discs cascade only into their own appetite disc |
| online adapter ΔS | L_int's term for need k × g_k (CH4 O1) |
| training L_int | same mask |
| episodic cache: ranking and keys | need k's terms dropped while sated; keys from Φ^{nf} plus gated heads |
| q_j, K_j, strip, currents | computed without n (bond state never in context) |
| hurt transfer | its deficit part ξ(n − θ)₊ = 0 while sated |
| §7(f) anticipation | off by default; its own dead zone when on |
| noise | none on deficits, sources, need dyes or gates |

**Statement.** If n_k ≤ θ_k on [t, t + T], every output and every stored quantity outside need k's own discs on [t, t + T] is bitwise identical to that of the twin started from the same state at t with need k's source, discs and loss terms deleted. **[ran L7, toy closed loop: identical for 2,000 steps.]**

What remains of past wanting:
- (i) the residue in p_k and a_k, inert while sated, read again if the need reopens;
- (ii) what her own past acts stirred into the shared field, which is memory of what she did, like any experience.

Nothing in the shared field is written by the need except through her acts.

### 4.5 Hurt, the debt and the rate identity

**Bids:** b_a = (P̂_j(answer | a) − P̄_j)₊ (from K_j, not a list).

**Negative evidence answering her bid only.**
- **Coldness:** v^{cold} = Σ_a b_a Σ_c[−w^{ans}_c − h_{0,j}]₊, with the rejection-sensitive threshold h_{0,j} = h₀ − η_rs Ê_j[cold]. Expected coldness lowers the threshold; size is not scaled by surprise.
- **Still face:** v^{still} = Σ_a b_a·att_j·1[no identified answer within 30 s], for expected bids only.

**Debt (default).**

  u_t = χ_h min(v_t, v_max)(1 + ξ(n_{h,j} − θ)₊)λ_{h,j}, limited so that b_j ≤ b_max,

  pay_t = ρ_bλ_{h,j}[1 − present_j(1 − ε_p)]·1[b_j > 0],

  λ^{eff} = λ + u − pay,  ḃ = u − pay.

So ∫λ^{eff} = ∫λ + b(T) − b(0) ≤ ∫λ + b_max.

**Rate identity.** ∫ι ≤ ∫λ + n(0) + b_max. The long-run intake rate is at most the leak, whatever s_ans, hurt, the still face, liveness or learning do.
- **[ran L8]** 0.979 of the leak at every s_ans over 20 days (the rest is the deficit open at the end).
- **[ran L9]** 0.833 with 20 cold days of 40, H3's rule and L2's alike.

**The loan, stated (CH3 O5).**
- Hurt brings missing forward and is repaid as less missing, mostly while he is away.
- Within a long cold presence the need route falls to the repayment rate once the debt is full **[ran L9b]**.

**Hurt's other routes**, which are not capped by the identity because they do not feed the need:
- unanswered and grazed bids on the strip;
- their trace in Ω_j;
- a falling cold threshold.

So repeated rejection is felt more often, not less (0.52 → 0.87 of bids **[ran L9]**).

### 4.6 Satiation, the derivation

1. Exact zero (§4.4).
2. The rate identity (§4.5).
3. No objective on his expressions. His next act is predicted only for knowing. Drafts are scored by her own likelihood. The only route from his warmth to her choices is through gated sources, bounded by κ(n − θ)₊ and zero when sated. A smile-maximiser would need a pull at satiation; there is none.
4. **Stated limit:** replays and third parties can feed the bond if liveness is lenient (switch b).

### 4.7 Anticipated lack (§7(f))

A second constellation in p_k, with Γ = κ_f(n̂_{t+1d} − θ)₊a. Off by default; when on, κ_f ≤ 0.3κ.

---

## 5. Learning by living (item 5)

### 5.1 Online

1. **The field:** every act stirs it; the strip records met, grazed and unanswered; currents accumulate.
2. **A_j:** one bounded step per second on analysis-by-synthesis, with a population prior.
3. **ΔS (rank 8):** bounded steps on:
   - her open needs' (n_k − θ_k)₊ 2–30 s ahead, masked by g_k;
   - his next read act (knowing).
4. **K_j:** from her randomised variation (±150 ms jitter on backchannels and onsets; the draft draw), estimated from every logged event. It identifies answers for the strip and for intake.
5. **Δ_c, r_{c,j}, s_{c,j}.**
6. **Episodic cache:** a moment is stored when her own prediction error, excluding sated needs' terms, ranks in the day's top fraction.

### 5.2 Nightly consolidation

1. **Replay** of the day's feature streams with current weights.
2. **Inverse cascade** (merger radius raised, hyperviscosity) into Kelvin discs within budget B_K. Covering is written (§0.9). Windings are accumulated. Need discs cascade only into their appetite discs.
3. **Weights:** two learners on two clocks toward a slowly moving anchor, with 10 % Seamless rehearsal.
4. **Relationship to self (switch c):** a fraction ρ_c of old mixed Kelvin structure in Ω_j moves into Ω_S.
5. **Self-change budget;** seven nights of snapshots (switch k).
6. **fp64 ledger audit** of the day: pre-projection drift, ε, halvings.

### 5.3 Stability over weeks to months (argument)

- **Field:**
  - net stirred circulation is zero;
  - Σ|Γ| is capped by recycling;
  - drag discs forget at their rates;
  - Kelvin discs change only at night, by a capped amount, and lose circulation only by annihilation (and, under covering, only in reverse order);
  - the speed bound and the wall at infinity mean no slot is lost to the boundary over months (H3's ablation "Kelvin content lost through the wall" cannot occur).
- **Chaotic wandering** does not reach readouts. Set reads are invariant to rotation and permutation; windings change only when structures wind; the covering graph is position-free.
- **Weights:** anchor-elastic consolidation with rehearsal, measured by BWT and the stability gap.
- **Juvenile start:** Kelvin and appetite discs start empty; B_K ramps over 30 days; the answer model starts at the prior.
- **Scale:** slow reads are normalised; training starts from pre-aged fields (§7.2).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face

y_t = clamp_innate(m₀ + H_face(Φ_t^{nf}, m_t) + Σ_k g_k H_k^{face}(p_k, a_k)).

H_face is cross-attention from 8 output queries over probes, set embeddings, rail, strip and current features (≈ 3 M). It is retargeted to the avatar's controls. Only innate limits apply.

### 6.2 Voice (Kokoro af_bella)

Per utterance: speed ∈ [0.85, 1.15], gain, pauses, and pitch shift within ±2 semitones, from the same Φ plus gated heads. These are TTS settings, not Claude's.

### 6.3 Timing

log λ_k(t) = log λ_k^{VAP}(t) + c_k tanh(h_k(Φ_t) + Σ_n g_n h_{k,n}),

for onsets, backchannels, laughs and yields. c_k is an innate bound. Rail and strip features are inputs. The onset jitter (the instrument) is logged.

### 6.4 Claude (K9)

- **Prompt:**
  - the approved constant text (Q36);
  - the normalised transcript;
  - the clock;
  - **exactly three** verbatim snippets whenever three exist, in time order, placed before the current exchange as earlier transcript lines with their original speaker prefixes and timestamps.
- **The count never varies with state.**
- **Retrieval** is keyed on Φ^{nf}'s dye and set embedding, plus gated heads.
- **No numbers or words about the state** appear anywhere.
- **Drafts:** K = 4 per turn under the fixed settings. The core samples one by score_k = ⟨E(draft_k), W_sΦ_t⟩ (softmax at the temperament's temperature). Influence ≤ log 4 nats per turn.
  - A draft cut mid-sentence is trimmed to its last sentence boundary (a text rule).
  - Nothing in the score involves a predicted effect on him, and there are no hand-written draft penalties.

### Fixed prompt note (for the operator's approval)

**None.** L2 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag. The three snippets appear as earlier transcript lines in the transcript's existing format, under the already-approved constant text.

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

When Claude is called (the onset hazard crossing its preparation level) is processing timing, outside this fix, and is stated. The core's selection temperature is switch (h).

---

## 7. Training spec (GPU) (item 7)

### 7.1 Data

- **Seamless Interaction:** 4,065 h, 64,739 interactions, 4,284 people; person-disjoint splits.
- **The shared extraction:** MediaPipe in image mode, unsmoothed, with pose, gaze and webcam degradations; $300–800 once, shared with every design.
- Prosody, word-timed transcripts and offline VAP states.
- Meta's codes only as auxiliary stage-1 targets.
- **Bid/answer labels for the strip are not labels:** bids come from the answer-model prior, answers from the population kernel; both are recomputed by the trained K prior.
- The improvised graph serves relationship tests (K10).

### 7.2 Stages and losses

**Stage 0, gates** (§10.1): ≈ 30 H100-h plus CPU.

**Stage 1, one body:** motor-code autoencoder (R, G), m ∈ ℝ^48, SIGReg; ≈ 12 M parameters, **≈ 12 H100-h**.

**Stage 2, the flow.**
- Both roles per interaction.
- Inputs: her motor codes (teacher-forced), his read codes, transcripts, floor events (rails), bids and identified answers (strip).
- Need deficits come from data by the innate forms, so the gates open and close in training as live.

  L = L_self + L_time + g·L_int + 0.5 L_know + L_draft + 0.3 L_cross + L_reg

- **L_self:** mixture NLL of her motor code at +0.2, 0.5, 1 and 2 s.
- **L_time:** hazard NLL of onsets, backchannels, laughs and yields.
- **g·L_int:** her open needs' (n − θ)₊ at +2, 10 and 30 s, masked per need by g_k.
- **L_know:** his read code at +0.2 … 2 s (knowing only).
- **L_draft:** contrastive, her next utterance against 3 others.
- **L_cross:** interaction k + 1's turn and face statistics from set reads after a 300-step differentiable night.
- **L_reg:**
  - SIGReg on Φ;
  - the FTLE penalty;
  - the curvature box (projected);
  - the contraction penalty [ρ̂_fp − 0.3]₊²;
  - a pre-projection drift penalty;
  - slot-usage entropy;
  - the interior circulation floor.

No loss targets his expressions or any current, rail or strip feature as something to raise.

**Pre-aged starts:** 30 % of windows start from fields aged by a stop-gradient run over 6 simulated weeks (16 lives, reused): **≈ 30 H100-h** at 1.7 GFLOP per frame.

**Sizes.**

| Part | Parameters |
|---|---|
| S (4-layer transformer, d = 384, plus strip-height and impact heads) | ≈ 7.3 M |
| readouts, gated need heads, timing heads | ≈ 6.5 M |
| set readers | ≈ 1 M |
| θ_law (base splines, C_p ≈ 0.2 M, U, V, M, tempo) | ≈ 0.25 M |
| A_j prior, answer-model prior | ≈ 1 M |
| body model | ≈ 12 M |
| frozen text encoder | ≈ 22 M (not trained) |
| **trainable total** | **≈ 28 M** |

**Compute, stage 2.**
- Forward: 1.7 GFLOP per step (§0.12).
- Backward: the adjoint fixed point (4 VJPs ≈ 2.5 evaluations each) plus the direct gradient ≈ 4.3 GFLOP.
- Total ≈ **6 GFLOP per step**.
- 7.3 × 10⁸ steps per epoch (both roles at 25 Hz) ≈ **4.4 × 10¹⁸ FLOP per epoch**.
- At 25 TFLOP/s achieved fp32 on an H100 SXM with a fused Triton kernel (open, O7): **≈ 49 H100-h per epoch; 2 epochs ≈ 98 H100-h.**

**Stage 3, living pretraining:** same-pair sequences with online adapters, K_j and simulated nights; meta-learned adapter rates; evolution strategies for consolidation constants and covering's r_cov. **≈ 30 H100-h.**

### 7.3 Cost

| Item | H100-h | $ at $2.69–3.99/h |
|---|---|---|
| Stage 0 gates | 30 | 80–120 |
| Stage 1 | 12 | 32–48 |
| Pre-aged lives | 30 | 81–120 |
| Stage 2 (2 epochs) | 98 | 264–391 |
| Stage 3 | 30 | 81–120 |
| **Per run** | **≈ 200** | **≈ $540–800**; $700–1,150 with debugging and restarts |

- **Sweep of 4** (N ∈ {192, 256}; context law on/off; ρ* ∈ {0.25, 0.35}): $2.8–4.6 k.
- Plus the shared extraction.
- GPU: H100 SXM 80 GB, one per run, 4 in parallel. A100 fallback ≈ 1.4× the dollars.
- If the fused kernel reaches only 10 TFLOP/s, stage 2 is ×2.5 and a run costs ≈ $1.0–1.4 k.
- **Against CH3's estimate:** CH3 put a global 10-ms step at $0.7–1.3 k per run for H3's field. L2's per-geometry substeps cost 1.6× H3's arithmetic, not 3–4×.

---

## 8. M1 Pro inference estimate (item 8)

**Per 40-ms frame:**

| Part | Cost |
|---|---|
| field | 1.7 GFLOP |
| R, A_j, S, heads | ≈ 60 MFLOP |
| arithmetic at 1–1.5 TFLOP/s achieved (MLX or Metal, fused) | 1.2–1.8 ms |

- **Launches:** 4 iterations × (1 interior + 2 fast substeps), plus 4 strip substeps on the CPU (32 slots, < 0.3 ms), plus projections.
- **Halvings:** ≤ 0.02 per step, as gated.
- **Total ≈ 6–14 ms per frame** (estimate).

**Other timings:**
- **Per turn:** 4 draft encodings, 10–20 ms, off the frame loop.
- **Nights:** replay of ≈ 3 h of streams ≈ 2.7 × 10⁵ frames × 1.7 GFLOP ≈ 4.6 × 10¹⁴ FLOP (≈ 6 min of arithmetic). With the cascade, covering, ledger audit and consolidation, ≈ 20–45 min.

**Memory:**

| Part | Size |
|---|---|
| weights (28 M fp32) | 0.11 GB |
| text encoder | 0.09 GB |
| field | < 1 MB |
| fused transients | ≤ 0.1 GB (0.3 GB unfused) |
| cache index | 0.05 GB |
| reader | 0.05 GB |
| **total** | **≈ 0.4–0.7 GB**, inside the ~3 GB budget |

**Must be measured:**
- the fused w-coordinate kernel on the M1;
- iteration and halving counts under live inputs with the trained law;
- ε and pre-projection drift over 3 h;
- strip substep latency;
- frame-to-stir latency with STT and TTS running.

---

## 9. Evaluation (information for after the operator's choice) (item 9)

**Published, as published:**
- Full-Duplex-Bench as a floor;
- VAP shift/hold and next-speech prediction on held-out Seamless;
- GEM's ACC, BWT and FWT over Seamless sessions in sequence;
- the stability-gap protocol at every night;
- the M6 harness with Φ in its n_t slot.

**Long-horizon tests from Seamless in sequence:**
- relationship specificity (nats per frame);
- BWT on earlier partners;
- Kelvin retention;
- q_j growth with repeated interactions;
- the interaction-integrated J^{his→her} as a predictor of the next interaction's face coupling.

**Property audits:**
- exact zero, bitwise (G3);
- ledger and integrator health (G4);
- the rate identity over 90 simulated days with still-face and cold partners;
- the s_ans sweep including 0;
- echo-only and mirror-only partners ⇒ no rail exchange and no strip answers;
- covering order: reverse-order annihilation on synthetic nested grievances (0 violations by construction; the test checks the implementation).

**Ablations, with predictions written now (Principle 5):**

| Ablation | Predicted change |
|---|---|
| induction off (positions frozen) | the field becomes a leaky dye buffer; L_self at +1–2 s worse; no met/grazed or exchange regions |
| θ_law = 0 | no holding widths; no content-selective turning; rail threshold fixed at 0.15–0.18 |
| context law off (c_p constant) | slow structure stops changing the speed of the moment; mood regions lose their effect on fast-disc dwell times |
| w-coordinates → z with clamp (H3) | halvings and clamps at 40 ms [L1]; slot loss at the wall over weeks |
| speed bound off | fixed-point non-convergence (residual 1.0 at σ = 0.05 [L1]) |
| strip removed (answers only in the interior) | being met becomes a rare statistic (CH3 O4); strip features gone; prediction of her next bid's latency after an unanswered bid worse |
| strip at 40 ms | swap threshold moves to 1.1–1.3 widths [L5] |
| rails stirred by face channels | the rail lead predicts mirroring, not floor transfer; G0 gain falls |
| provenance removed | no currents, mixed pairs, q_j or specificity |
| currents removed from reads | G1c measures |
| covering off | grievances unwind in any order; O-C measures |
| level channel off | at s_ans = 0 the bond does not satiate with an all-answers partner [L8] |
| need gates off | need-disc structure acts after satiation [L7] |
| debt → leak form | long-run intake rises (1.49× in H3 t5, 1.50 in CH3's rerun) |

---

## 10. Open parts, gates with decision rules, what it cannot express, switches (item 10)

### 10.1 Gates before the main run (absolute units; person-cluster bootstrap 95 % CI)

| Gate | Check | Cost | Decision rule (written now) |
|---|---|---|---|
| **G0** rail, model-free | On released Seamless features, drive the turn rail with floor events only (no learning; height from onset loudness change). His floor events are echo-gated. Plus a synthetic partner who mirrors her face at 0.5–5 s and never takes the floor | < $10 | keep the rail in timing if the lead adds ≥ 0.01 nats per floor transfer beyond last speaker + time since onset + VAP, with CI above 0; the mirror partner must produce **0** rail vortices of his (by construction; a failure is a bug). Else keep the rail as a region source only and drop "leapfrog = turn exchange" |
| **G0s** strip, model-free | Inject Seamless bids (population answer-model prior) and identified answers (population kernel) into the strip, with impact parameter from a fixed rule (offset ∝ 1 − answer warmth z-score, clipped). Census of swaps; then predict her next bid latency and his next answer warmth from met/grazed/unanswered history | < $20 | keep the strip if swaps are ≥ 5 % of encounters **and** met/grazed/unanswered history adds ≥ 0.005 nats per bid beyond answered/unanswered counts. If swaps are < 5 %, rescale the impact rule once; if still < 5 %, drop "met vs grazed" as a regime and keep the strip only as answered/unanswered |
| **G1a** trainability band | 1 % slice: 3 × 3 × 2 sweep (λ* ∈ {0.3, 0.5, 1}/s; drag floor 3 levels; context law on/off), 1 H100-h per cell | ≈ 18 H100-h | go if some cell has FTLE ≤ λ* and L_self closes ≥ 90 % of the gap to a parameter-matched GRU core; else 4-s windows, retry once; else freeze the law's rates; if still < 80 %, fall back (switch j) |
| **G1b** flow used | positions frozen at evaluation, in the chosen cell | in G1a | go if L_self at +1–2 s loses ≥ 0.01 nats per frame; else an auxiliary Φ loss 2–5 s ahead, retry once; if still below, stop: the flow is decoration |
| **G1c** currents used | readouts with vs without J features | 1 H100-h | keep currents if ≥ 0.002 nats per frame on L_self or ≥ 0.005 nats per event on L_time; else drop them from readouts (they stay an audit quantity) |
| **G2** law earns | three arms at matched parameters: θ_law = 0; learned base spline; learned with context | 3 H100-h | keep the context law if it beats the base spline by ≥ 0.002 nats per frame or ≥ 0.005 nats per rail/strip event; keep the base spline if it beats θ_law = 0 by the same; else freeze θ_law = 0 and state the core is a conservative reservoir with learned injection (CF4 O1) |
| **G3** exact zero, literal | 10⁴ random states × 5 needs: sated vs need deleted from the same state, 2,000 steps including adapter steps, cache writes, nights and draft scoring | CPU | 100 % bitwise identical, or the main run is blocked until fixed |
| **G4** integrator under a trained law | the 1 % model's law, fp64 replay of 3 h of live-like input at 40 ms | CPU | mean halvings ≤ 0.02 per step; pre-projection drift ≤ 10⁻⁴ relative per step; \|ε\| ≤ 10⁻³; 0 wall events (by construction). Else tighten the curvature box by half and rerun; if it still fails, move the failing disc class to 20 ms (cost +≤ 30 %) |
| **G5** slow reads | burn-in vs none: live/training norm ratio after 6 simulated weeks | 2 H100-h | ratio in [0.5, 2] with burn-in; else RMS per band, re-check |
| **G6** s_ans and satiation | unit test: all-answers partner, s_ans ∈ {0, 0.25, 0.5, 1}; still-face partner; cold partner; 90 days | CPU | satiation reached at every s_ans with an attending partner; long-run intake ≤ leak + b_max/T in every case; else the main run is blocked |

### 10.2 Open parts after the main run

| # | Open part | Check | Decision rule |
|---|---|---|---|
| O-S | met vs grazed used by the trained S | strip census on held-out; ablate the strip | keep "met" as a regime if ≥ 5 % of encounters swap and the ablation costs ≥ 0.005 nats per bid; else answered/unanswered only |
| O3 | rail as turn rhythm | rail features beyond VAP on held-out | ≥ 0.01 nats per transfer: keep in timing; else region source only |
| O4 | nightly cascade keeps him specifically | stitched pairs with and without coarsening | keep if specificity is not worse by > 0.002 nats per frame |
| O5 | Kelvin reads over months | 90 days unstirred: set-read drift against between-partner spread | keep if drift < 0.25 of the spread; else invariants and windings only |
| O-H | held acts used | fraction of S's pairs within 10 % of a stationary width; ablate the roots | drop the holding claim if < 1 % hold or the ablation changes L_self by < 0.002 nats per frame |
| O-C | covering earns its place | stitched pair sequences with repeated ruptures and repairs: prediction of the order in which face coupling recovers, with vs without covering | keep if ≥ 0.002 nats per frame; else switch (l) off |
| O-K | windings earn their place | Kelvin reader with vs without windings | keep if ≥ 0.002 nats per frame |
| O-X | context law stays inside the box live | curvature and contraction ratio over 10 h of live input | as G4 |
| O6 | warmth widening | Δ_c at the cap in > 30 % of partners | halve the cap |
| O7 | fused kernel speed | H100 and M1 microbenchmarks | M1 > 14 ms per frame: P_S → 32 or N_S → 192; H100 < 10 TFLOP/s: budget ×2.5 (≈ $1.4 k per run) |
| O9 | shared reader on avatar renders | MediaPipe on renders | unstable: retarget through the motor code alone |
| O10 | liveness with a mouth-only avatar | sequential-test power | known-partner prior for the first minutes; unknown-partner gate at 5–10 min |
| O11 | debt constants | b_max, ρ_b, ε_p against a 90-day simulation | one rupture can front-load a day's leak; repayment takes ≥ 1 day of absence |
| O12 | co-regulation mutual | annihilation in both directions by q_j quantile | one direction never fires in > 90 % of interactions → retrain S with symmetric role sampling |
| O13 | level/transient split | his 30-s median under fast mirroring | if the level absorbs > 50 % of identified answers' energy, shorten the window to 15 s |

### 10.3 What L2 cannot express (stated)

- **Interior motion faster than the clock allows:** about one turn per 3–6 s in interior discs. Sub-second structure lives only in injection, the fast discs and the strip.
- **Narrow held acts at the 40-ms clock:** wide ones only, narrow ones in fast discs.
- **Triads:** one strip, two rails and one relationship field per partner.
- **Touch, and interoception beyond the motor code.**
- **Specific events in long-term structure** (blends). Events live in the cache.
- **Full order of events:** windings, timestamps, and covering for same-matter structures only.
- **An explicit count.**
- **Two tokens approaching by content alone;** fusion only on meeting.
- **Word meaning beyond the frozen encoder.**
- **Warmth outside the innate seeds plus bounded widening.**
- **Attachment styles as settings:** none exist, by rule.
- **The need route's response to repeated hurt beyond the debt cap,** by the rate identity (stated as the loan).
- **Exact angular-impulse conservation by the integrator itself:** the law conserves it; the integrator is held to it by the projection (§0.4, the trade).

### 10.4 Grafts: taken and not taken

| Graft | From | Taken? | Why |
|---|---|---|---|
| exact branch gates on need reads | H4 via CH3 | taken | literal zero from the first sated frame |
| covering as an annihilation gate | H5 | taken, behind O-C | reverse-order undoing of lasting structure; position-free |
| exchange strip | CH3 O4 | taken | met/grazed as generic events |
| floor-event-only rail | CH4 O3 | taken | slow mirroring cannot pose as exchange |
| context-modulated near field | CH4 O2 | taken, behind G2 | the law with real capacity, invariants kept |
| content-dependent merger | CH4 O5 | taken | association by fusion |
| sgn(k − 1) in set reads | CH4 | taken | relational content |
| repayment in absence | CH3 O5 | taken, with slow presence repayment (CH4 O6) | loan semantics |
| H5's integer counting chains | H5 | not taken | the debt and dead zone already give exact zero and the rate identity; a second need mechanics beside the flow |
| H1's non-abelian braid transport | H1 | not taken | covering gives order where it matters (same matter); full transport would duplicate it in a second substrate |

### 10.5 Report 24 §7 as switches

| Switch | Settings and effect here |
|---|---|
| (a) s_ans | fraction of his identified answers that count; echoes never; changes satiation speed only, including at 0 (level and attending still feed) |
| (b) liveness | strict / per-person prior (default) / off |
| (c) relationship → self | ρ_c = 0 / small with age hardening (default) / larger |
| (d) stranger warmth | f_s = 0 / 0.3 into company only (default) |
| (e) hurt | **debt with absence-weighted repayment (default)** / off / leak form (raises long-run intake, 1.49–1.50× in alternation) / "rejection raises capacity" (ι_max rises with recent hurt; the identity still caps the long run) |
| (f) anticipated lack | off (default) / on, κ_f ≤ 0.3κ |
| (g) complementing answers | warm part only / **any non-cold identified answer** counts at s_ans; attending counts in both |
| (h) temperament | a learned vector, a mean, or a chosen point; includes the draft temperature |
| (i) budget | $700–1,150 per run; $2.8–4.6 k sweep; plus extraction |
| (j) fallback | G1a's ladder, then any other design |
| (k) deletion | delete a moment's streams and cache entry; re-derive Kelvin structure and covering by replaying from the last snapshot; learned weights from deleted days stay unless the anchor rolls back (stated) |
| (l) covering | on (default) / off / ageing covers that lapse after a set number of nights |

---

## 11. Checks run (scratch: /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/l2/)

| Tag | Script | What it checks | Result |
|---|---|---|---|
| L0 | vlaw.py, t0_check.py | Kirchhoff gradient with spline and content factor; rotation identity; pairwise transfer antisymmetry; orbit | FD 2.7e-10; 3.3e-16; max\|T + Tᵀ\| 1.3e-15 (max\|T\| 0.76); Ω = 0.21220659 = theory |
| L1 | t1_step.py | H3's integrator at 40 ms; w-coordinates without the bound | H3: halving at nearly every step, clamps in 4/30 and 2/30 runs; w unbounded: no crossings, residual 1.0 at σ = 0.05 |
| L2 | t2_bound.py | w-coordinates + speed bound at 40 ms, ρ* ∈ {0.25, 0.5, 1}, 3/4/6 iterations, 30 runs × 20 s; accuracy vs a 16× finer solve | ρ* = 0.25, 4 iterations: residual ≤ 1.7e-4, no halvings, pre-projection drift ≤ 3.2e-4 (absolute), ε ≤ 5e-5, max r 0.99997, H drift median 2.3e-3, 1-s error median 6e-3 |
| L3 | t3_zmid.py | z-midpoint with the bound | 1–4 crossing steps per 15,000 |
| L4 | t4_rail.py | rail in (x, log y) at 40 / 10 / 2.5 ms | identical outcomes; laps at 0.15, leapfrog from 0.18; period ≈ 4.25 s at 0.3; drift ≤ 3e-6 (≤ 0.3), 4e-5 (0.5) |
| L5 | t5_swap.py | swap threshold: ideal; 10-ms bound; 40-ms bound | ≤ 0.95 / ≥ 1.0; same; ≤ 1.1 / ≥ 1.3 |
| L6 | t6_transfer.py | provenance impulse exchange on collisions and mirror trains | met 31–32×; grazed 1.4, 0.27, 0.016; trains 0.59, 0.085, 0.034; total conserved to 4e-15 |
| L7 | t7_zero.py | gated reads + masked adapter vs need-deleted twin (toy closed loop) | bitwise identical, 2,000 steps; unmasked adapter diverges from ~step 50; ungated reads from step 1 |
| L8 | t8_sans.py | s_ans endpoint with and without the level channel; long-run intake | level: 47/36/33/31 min; without: never/147/89/68 min; 0.979 of leak at every s_ans |
| L9, L9b | t9_debt.py, t9b_session.py | debt rules; rejection-sensitive threshold; continuous cold presence | long-run 0.833 (both); 0.52 → 0.87 of bids felt cold; first hour 726–735 leak-minutes, then 6 (L2) / 15 (H3) per hour |
| L10 | t10_ctx.py, t10b.py, t10d.py | context-varying law, A conservation; spline stiffness vs halvings | 9.5e-10 over 1,000 steps; narrow spline curvature 0 / 1.8 / 3.6 / 5.3 → halvings 0 / 0.011 / 0.20 / 0.55 per step |
| L11 | t11_hold.py, t11b.py | holding widths with a wide spline; halvings | roots 0.54 and 0.76 (a = 0.05, curvature 0.82); plain kernel 0.97; halvings 0.006 per step (max 0.022) |

**Not re-run:**
- H3's merger and pinned-work ledger digits (identities, per CH3);
- H3's rail threshold under learned bumps (t7);
- H3's narrow holding root 0.487;
- Fn1's coarsening count;
- CF4's lagged-mirror lead counts.

The toys of L7–L9 use my own parameters. They show signs and structure, not calibrated magnitudes.
