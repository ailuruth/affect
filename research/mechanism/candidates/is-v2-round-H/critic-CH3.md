# Critic CH3 (IS-v2 round H): H1, H3, H4. Angle: the mathematics of the operations, with numerical re-checks

Critic CH3, written 2026-12-01. I designed nothing and critiqued nothing in this competition before this file.

**Read:**
- the binding texts: round-H 00-brief.md; round-E 00-brief.md and pre-s7-fixes.md with its addendum; problem-internal-state-v2.md (all decisions, the sixth and the last two sections); brief.md (Principles); constraints.md as annotated; round-A 00-critic-brief.md (REPLACEMENT PROCEDURE) and 00-primitive-addendum.md; candidates.md rounds C–G with their shared findings;
- in full: H1-braid-dyad.md, H3-vortex-dyad.md, H4-face-morphogen.md;
- the parents and their critiques: E1 (with CE2 and CE3 on E1), Fn1 (with CF3 and CF4 on Fn1), Fn3 (with CF1 and CF3 on Fn3).

**Procedure.** For each design, in the sixth decision's order: (1) strongest form; (2) the operation restated, my checks, then objections, each with a repair, and what it cannot express; (3) novelty; (4) cost last, as a note. Then: did each parent objection land, and does H beat its parent. No scores are averaged and nothing is ranked by score.

**Marks.**
- **[ran CH3]**: re-run or newly run by me with numpy 2.5.3 / scipy 1.18.1 in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/ch3/ (never in the repository). The scripts are listed at the end.
- **[alg]**: checked by hand algebra.
- **[designer]**: the designer's figure, not re-run.
- **[mem]**: a citation from memory, not checked in an original this session.

---

## 0. Across the three (stated once)

- **All three carry the binding round items:**
  - exactly three snippets;
  - fixed generation settings;
  - no new fixed prompt text (H1 offers one optional line, worded without state);
  - the shared answer set, verbatim;
  - hurt only on negative evidence answering her bid;
  - the still face as negative evidence;
  - load sharing scaled by quality;
  - the shared MediaPipe reader;
  - gates before the main run;
  - absolute units in pass/fail rules.

  I found no K9 breach in any of them.
- **Exact zero is now argued as an architectural identity in all three, not as an approximation.** All three get there the same way: the need's only route to behaviour carries an exact factor (a gate in {0, 1}, or a mass of exactly 0), and nothing persistent reads the need. This is now correct as algebra, and I confirmed it bitwise where it is cheap. The open questions are about **what the identity is stated against** (H3), **whether the specification really routes every term through the gate** (H4), and **what the design gives up to get it** (H1).
- **The designers re-ran their parents' failed results honestly.** Most of their new figures reproduce under my independent code, often to the printed digit. Where they do not, the reason is a definition (H1's G0) or an untested regime (H1's gain bound under repeated braiding; H3's live step size). These are listed in §5.

---

## 1. H1, the Braided Dyad, fourth form (parent E1)

### 1.1 Strongest form

H1 is the one state in the competition whose relational memory has an **exact, checkable algebra of order**: three rungs of increasing order-sensitivity, each with a witness, inside one operation. Each rung is exactly invariant to re-timing and to wobble that does not change who passed whom.
- **Rung 1, windings:** who crossed whom, net.
- **Rung 2, triple orders J:** which of two rank-swaps sharing a strand came first.
- **Rung 3, the holonomy:** where content went because of that order.

Beside these sit:
- a precedence ledger, honestly named (it no longer claims "lead");
- an exact commuting "in step" channel in like-channel heads;
- needs as punctures whose mass is the deficit, now with a memoryless need head, so that satiation is literally bitwise.

If it works, it is the only design in which **"his kindness reached the memory because the memory was crossed after the exchange with him"** is a computed fact rather than a learned association. Each rung's worth on real dyads can be priced by the exact comparator below it (Full vs Nil-2 vs Abelian vs μ = 0). No other design can be ablated that cleanly along its own novelty axis.

**Gap I fill.** H1 does not say what the masses do to the three rungs. My check (§1.3) shows that each rung is one order higher in mass: windings O(μ), triple orders O(μ²), degree ≥ 3 O(μ³), each with a factor of about 2π per winding. The **learned masses are therefore the knob that chooses which rung a head expresses.** Light strands see mostly windings, and order effects appear only where 2πμ·(windings) approaches 1. That gives G1 a sharper prediction (which heads should differ between Full and Nil-2), and gives the mass budget a second meaning beyond bounding gain.

### 1.2 The operation, restated precisely

- **Strands.** n points z_k(t) ∈ ℂ, from a bounded channel-plane lift (|ℓ| ≤ ρ = 1) with a rest gap δ = 0.1.
- **Increments.** a_ij = log max(|w₁|, ε_r) − log max(|w₀|, ε_r) + i·arg(w₁/w₀), with w = z_i − z_j and ε_r = 0.3.
- **Generators.** Ω_ij = (μ_j e_i − μ_i e_j)(e_i − e_j)ᵀ: the Gassner/Lauricella representation of the Drinfeld–Kohno algebra t_n [mem: Kohno].
- **Masses, budgeted:** μ = μ_floor + (μ_head − nμ_floor)·softmax(θ), μ_floor = 0.25/n, μ_head = 1 (0.75 on pole heads, plus a pole of mass ≤ 0.25 in S⁺).
- **Step transport.** A palindromic product of exact rank-one pair factors, F_ij(a) = I + [(e^{(μ_i+μ_j)a} − 1)/(μ_i + μ_j)] Ω_ij, applied at a/2 in canonical order and again at a/2 in reverse.
- **Central factor** (like-channel heads only): exp(−sL) = I − [(1 − e^{−sM})/M] L, with L = Σ Ω_ij = MI − 1μᵀ and M = Σμ.
- **Fibre.** S_t = λ C_t G_t S_{t−1} + (1 − λ) diag(g_t) V_t. On pole heads there are twins S⁰ (pole massless, pole row masked) and S⁺, and the need head reads D = S⁺ − S⁰ through an exact gate c_m.
- **Ledgers beside the transport:**
  - the precedence ledger, the Lévy area of residualised her × his streams;
  - the together integral;
  - windings;
  - J_ijk = Lev(X_ij, X_jk) + Lev(X_jk, X_ki) + Lev(X_ki, X_ij) on the complex log-relative paths.
- **In one line:** a linear controlled differential equation dS = (Σ Ω_ij dX_ij) S with X_ij = log(z_i − z_j), whose generators satisfy the infinitesimal pure-braid relations. Its holonomy is therefore the monodromy of a Knizhnik–Zamolodchikov/Lauricella-type connection [mem], applied to a value fibre with a leak and gated writes.

### 1.3 Checks of the stated results

| Stated result | My check | Verdict |
|---|---|---|
| Relations of t_n; L central; closed central factor (P9) | [ran CH3] relation residual 2.8·10⁻¹⁷; [L, Ω_ij] 2.8·10⁻¹⁷; closed form against expm 2.2·10⁻¹⁶ | **holds** |
| P10: the phase-only connection is not flat, so the modulus is forced (4.5·10⁻² vs 7·10⁻¹⁵) | [ran CH3] my contractible loop (two strands among three, nothing enclosed): full form ‖G − I‖ = 3.5·10⁻¹⁰ (discretisation); phase only 6.9·10⁻³; **modulus only 7.0·10⁻³**. [alg] With ω = ρ + iθ, Arnold's relation Σ_cyc ω_ij∧ω_jk = 0 gives Σ(ρρ − θθ) = 0 and Σ(ρθ + θρ) = 0, not Σθθ = 0 | **holds** (magnitude is geometry-dependent; neither half is flat alone, so "the complex form is forced" is the exact statement) |
| §0.3 AB vs BA: equal windings (1, 1, 0); equal raw level-2 signature; J = ±2π²; ‖G_AB − G_BA‖ = 4.48 (1/3), 2.15 (1/6) | [ran CH3] windings (1, 1, 0) both; raw level-2 difference **0.0** (exactly, as [alg] Chen's identity requires for loops: S₂(AB) = S₂(A) + S₂(B)); J = +19.739 / −19.739 = ±2π²; 4.481 and 2.149 | **holds**, to the printed digit |
| [A,B]: windings 0, J = 4π²; [[A,B],A]: windings 0, J ≈ 0, raw level 2 ≈ 0, ‖G − I‖ = 7.76 (1/3), 2.00 (1/6) | [ran CH3] J([A,B]) = 39.478 = 4π²; [[A,B],A]: J = −7·10⁻¹⁵, raw l2 4·10⁻¹⁵, ‖G − I‖ = 7.761 and 2.000 | **holds** |
| P11: J invariant under a 9-lobed wobble and a monotone re-timing (2.7·10⁻¹⁵), while the raw level 2 changes (2.5·10⁻²) | [ran CH3] with my own warp (interpolated, so not exact): J changed by 1.3·10⁻⁷ (interpolation error), raw level 2 by 3.8·10⁻² | **holds** |
| Layer 3: "after A then B the ghost row receives 0.34 − 0.68i (\|0.76\|); after B then A, −0.08 + 0.06i (\|0.10\|) … **what he gave reaches the memory strand only if** the crossing with the memory came after the crossing with him" | [ran CH3] same numbers at masses 1/6: 0.340 − 0.678i (0.758) and −0.084 + 0.056i (0.101). **But the selectivity depends on mass:** AB/BA magnitude ratio 95 (μ = 0.02), 37 (0.05), 16 (0.10), 7.5 (1/6), 5.3 (0.20), 3.0 (0.25), 1.6 (0.30), **1.00 at μ = 1/3** (both 0.708) | **numbers hold; the "only if" fails as a property of the operation.** It holds at light masses and disappears at masses 1/3, which the budget allows in a three-strand subgroup |
| Rung scaling (not stated; my addition) | [ran CH3] ‖G_A − I‖ ≈ 12.5μ; ‖G_AB − G_BA‖ ≈ 96μ²; ‖G_[[A,B],A] − I‖ ≈ 1,200μ³ for μ ≤ 0.04; at μ = 1/6 the three are 1.78, 2.15, 2.00 | each rung is one order higher in mass, with factors of about 2π per winding |
| P5 / Prop. H2: massless rows bitwise exact with pair factors (expm leaks 5.6·10⁻¹⁷) | [ran CH3] 6 strands, massless pole, two different pole paths, 200 steps with central factor and leak: non-pole rows **bitwise equal** with pair factors. With scipy's expm they were also bitwise equal in my run; the leak depends on whether the pole changes expm's scaling choice | **holds** (the expm leak is possible, not certain) |
| P8 restated: "with Σμ ≤ 1 per head and μ_k ≥ 0.25/n, the gain on content differences is ≤ 2(ρ + δ)/ε_r = 7.33 (μ-weighted)" | [ran CH3] **Repeated braiding, not separation.** Three strands at μ = 1/3 each (Σ = 1, floor respected), the loop word (A·B⁻¹)ᵏ, no floor zone entered: the μ-weighted gain on content differences is 2.9, 26, 129, **507** at k = 1, 10, 50, 200, growing linearly. Σ = 1.2 or 1.5: exponential (spectral radius 3.99, 5.83). Σ = 0.5, 0.75, 0.9: bounded (1.0–2.3 for this word). Five strands with Dirichlet masses and the floor, random words of 3,000 generator loops, maximum over prefixes: Σ = 0.5: 1.5; 0.75: 2.3; 0.9: 3.4–5.0; 1.0: **18–25**. A fixed 4-loop word repeated 500 times: Σ = 0.9 up to **26**; Σ = 1.0 up to 9.4 | **fails** for braiding. The designer's search covered spreading from rest and random walks, not repeated words. The budget's boundary Σμ = 1 is the parabolic case (linear growth). Below it the gain is bounded, but not by 7.33 once masses are uneven |
| R-CE3.O3: CE3's pair-mean repair kills the ledger identically | [alg] A(a − m, b − m) with m = (a + b)/2 is the area of (x, −x), which is 0; A(a + c, b + c) = A(a, b) + A(a − b, c) by bilinearity | **holds** |
| R-CE2.O5: G0 two-sided; in-step dyads cross 0.92 / 0.78 / 0.34× chance (r = 0.3 / 0.6 / 0.9), lagged following 1.16 / 1.04 | [ran CH3] same OU set-up (τ = 1 s, 10 Hz, 30 min × 6, tanh lift, δ = 0.1). Crossings counted as sign changes of Re(w) with the gap along the axis: 0.99 / 0.98 / **0.84**; follow 1.23 / 1.07. Crossings counted as half-turns of the unwrapped arg(w), which is what the transport sees: 1.02 / 1.01 / **1.03**; follow 1.29 / 1.07 | **direction for following holds; the in-step figures depend on how a crossing is counted.** Under the rotation-invariant count, in-step motion does not lower crossings at all |
| Central factor mixes only like channels (R-CE3.O4) | by construction (group and whole heads have none) | holds |
| Rate identity for F_x | as E1 (P4), with fp64 totals | holds (not re-run) |
| G0′ calibration (null ΔR² −0.001; planted 0.055); J not predictable from layer 1 + raw areas (R² −0.009); magnification 6.2/7.2 under spreading | not re-run | [designer] |

### 1.4 Objections, each with a repair

**O1. The gain bound P8 fails under repeated braiding, and the budget sits exactly on the boundary where it fails without limit.** Serious; not fatal.
- **What I found.**
  - The holonomy of a closed braid word in this representation is, as far as I recall [mem: Deligne–Mostow; the Lauricella F_D monodromy], unitary for a Hermitian form that is definite when the total mass is below 1, degenerate at 1, and indefinite above.
  - My runs behave exactly so: bounded below 1, **linear growth at Σμ = 1**, exponential above.
  - H1 sets μ_head = 1 on every non-pole head. On pole heads, 0.75 + μ̄ĉ_m reaches 1 when a need is fully charged.
  - Below 1 the gain stays bounded, but by the condition number of that form in the μ-weighted norm. With uneven masses and the floor this reached 5–26 in my runs at Σ = 0.9 and 0.97, above the stated 7.33.
  - **The leak caps it only at about 1/(e(1 − λ)) per unit of linear growth.** In the relationship band (half-life in weeks) that is very large.
- **Is it realistic?** The clock strand turns continuously (one turn per 2 s, minute, hour or day by band). Together with her/his crossings it produces long products of generators of mixed sign. That is exactly a repeated non-commuting word.
- **Repairs:**
  - (a) **Strict budget:** Σμ ≤ 0.9 in every head, including μ_head + μ̄ on pole heads.
  - (b) **Bound by the form:** compute the invariant Hermitian form H_μ per head from its masses (closed form, or numerically from two generator holonomies). Restate P8 as gain ≤ √cond(H_μ) · 2(ρ + δ)/ε_r, and penalise cond(H_μ) in L_μ-entropy.
  - (c) **Test it:** add adversarial braid words (periodic words of generator loops, ≥ 500 repetitions) to unit gate U2 beside the random walks.
  - (a) costs a little twist; (b) keeps uneven masses honest.

**O2. "Routing by order" is a light-mass phenomenon; the stated "only if" is not a property of the operation.** Moderate; not fatal.
- At equal masses 1/3 the two orders deliver the same magnitude (0.708). The phases differ, so order still changes *what* arrives, but not *whether*.
- The selectivity ratio behaves like ≈ 1.8/μ at small μ, while the amount routed scales like 39μ². So **selectivity and amount trade off through the masses.**
- **Repair:**
  - restate §0.3 and §2.2 as "at light masses, content moves only along crossings in their order; at heavier masses, order changes the phase and the share of what arrives";
  - add a G1 analysis stratified by learned mass per head: the Full–Nil-2 difference is predicted only where 2πμ·|windings| ≳ 0.5;
  - add one G1 arm with fewer, heavier strands per head (like heads with ghosts dropped). That tests whether heavier strands buy order effects without O1's gain problem (keep Σ ≤ 0.9).

**O3. G0's numbers are definition-dependent.** Moderate; a gate fix.
- The rule "≥ 4 of 12 channels with |ratio − 1| ≥ 0.10" will decide GO/NO-GO. Under the rotation-invariant half-turn count, in-step motion leaves the ratio near 1.0, and only following moves it (1.07–1.29). Under a projection count the in-step effect is 0.84–0.99, not 0.34–0.92.
- A dyad that is strongly in step but rarely follows could therefore be read as "no braid structure".
- **Repair:**
  - write the G0 statistic exactly as the transport sees it: net half-turns per pair from the unwrapped arg of the floored lift, with δ and ε_r as used;
  - calibrate the 0.10 threshold on synthetic in-step and following processes under that definition;
  - add the variance of winding increments per minute as a second, two-sided statistic.

**O4. Exact zero is bought by moving needs out of almost everything that persists.** Expressive cost; a switch.
- Prop. H2 is correct [ran CH3: bitwise for the transport part], but rule 3 means the self adapter learns only on fully sated frames.
- Rule 1 means recall, ghosts and the episodic index never depend on need. So H1 **cannot express motivated encoding**: wanting cannot shape what is remembered or learned, except through the D-slice, which is read only while charged.
- The designer's own rule (per-need adapter twins below 30 % sated frames) is the right shape.
- **Repair:**
  - make the twins the default: a need-indexed LoRA and a need-indexed index slice, both read only through c_m;
  - state "motivated encoding lives only in need-indexed twins" as the design's reading of the carried constraint.

**O5. Small specification points.**
- D_m is used both for the deficit (§4.1 gate) and for the fibre difference S⁺ − S⁰ (§4.2). Rename one.
- §0.4(b)'s floor μ_floor·1 must exclude the pole in S⁰, or the pole is not massless. State this.
- J is complex-valued (complex logs). Say whether J's real part, imaginary part or both feed the head tokens. For simultaneous winding the imaginary part carries most of the signal.
- The precedence ledger is the Lévy area of residualised streams: the level-2 lead–lag signature feature known in signature methods [mem: Chevyrev–Kormilitzin primer]. Name it so.

**What H1 cannot express** (beyond E1's list, which stands):
- content-addressed routing inside a fibre;
- more than one partner;
- theory of mind beyond body comparison;
- motivated encoding (O4);
- order effects in light strands beyond the second rung (O2);
- graded closeness without relative motion, except through the like-head central term;
- any stable reading of gain-sensitive content in slow heads once O1 bites, until it is repaired.

### 1.5 Novelty

- **Reduction.** H-SCH is a **linear neural CDE** (a selective-SSM-like product of input-dependent matrices [mem: Kidger et al.; Cirone et al. 2024]). Its generators are fixed to a representation of the Drinfeld–Kohno algebra and it is driven by log pairwise differences. J is a Chen iterated-integral combination made homotopy-invariant by Arnold's relation [mem: Chen; Kohno]. The precedence ledger is the standard level-2 signature area.
- **What survives the reduction:**
  - **exact homotopy invariance** of an order-sensitive, value-carrying recurrence. Ordinary CDEs are reparametrisation-invariant but not wobble-invariant;
  - conservation of μ-weighted content;
  - massless rows that are bitwise invisible, which is what makes the need twin exact;
  - an exact commuting time channel;
  - **a ladder of exact sub-operations** (abelianisation and the 2-step nilpotent quotient) that prices its own novelty.

  None of these is attention, a signature layer or an SSM under another name.
- **What does not survive:** order-dependence as such. Any non-commuting recurrence routes content by order (O2); H1's "No ledger of invariants does this" is true of ledgers, not of recurrences.
- **Closest earlier candidate:** E1 (parent), then C3. Against E1, H1 adds the explicit three-rung ladder with witnesses, the forced-modulus result, Prop. H2 made literal, and the precedence ledger separated and renamed.

### 1.6 Cost (note)

≈ 35M trainable; $530–1,400 programme, ≤ ≈ $2.4k at ×3 risk (CE2 agreed with E1's arithmetic; the change in H1 does not move it). Live ≲ 0.6 GB, 5–12 ms; no expm live. O1's repair (a) costs nothing; (b) costs a per-head 2×2 to n×n eigenproblem once per mass event.

### 1.7 Did the parent's objections land? Does H1 beat E1?

| Objection | Landed? |
|---|---|
| CE3 O1 (magnification per cluster) | **partly.** It landed for separation (the budget; my reading agrees with the algebra), but the restated bound fails for repeated braiding (O1 here) |
| CE3 O2 (pole row; bitwise) | **yes** [ran CH3: bitwise] |
| CE3 O3 (Lévy confound) | **yes**, and H1 correctly shows CE3's own repair is identically zero [alg] |
| CE3 O4 (central term blends everything) | yes (like heads only) |
| CE3 O5 (improvised 2-core) | yes |
| CE3 O6 (unlike-channel group heads) | yes (like-only arm) |
| CE2 X1 / O1 (slow state at live scale) | yes (age-corrected reads, pre-aged starts, monitor) |
| CE2 X2 / O6 (units) | yes |
| CE2 X3 / O7 (snippet count) | yes |
| CE2 X5 / O8 (one reader) | yes |
| CE2 O2 (L_χ collapse) | yes (frozen-lift L_J, with a drop rule) |
| CE2 O3 (lift gradients) | yes |
| CE2 O4 (one discretisation) | yes |
| CE2 O5 (G0 sign) | **yes in form; the magnitudes are definition-dependent** (O3 here) |
| Gx1 (mirror heads do not carry lead) | yes (removed) |
| E1's own false claims | all six corrected; my re-runs confirm the corrections I could re-run |

**H1 beats E1: yes, clearly.**
- Six failed results are corrected, with checks that reproduce under my code.
- A false mechanism (mirror heads) is removed.
- A real new layer (J) is found and shown to be invariant.
- Exact zero is made literal.
- The new errors (O1, O2) are a parameter and a sentence.

---

## 2. H3, the Vortex Dyad, deeper (parent Fn1)

### 2.1 Strongest form

H3 makes the state a **learned conservative flow that the two of them stir**. Every act makes a zero-net vortex dipole. A learned, rotation-invariant, bilinear pair energy then decides, for any weights, which of a few qualitatively different relations two acts enter:
- orbiting;
- co-travelling (a mirror becomes a leapfrogging train);
- separating for good (a complement);
- colliding and swapping partners (a "being met" event, producing mixed-provenance pairs);
- standing still at a learned width (a held act).

Circulation and angular impulse change only by counted events. Turn exchange lives on a periodic half-plane where coaxiality is exact, so leapfrog versus lapping is generic there, and echoes never stir it.

What it makes possible that nothing else does: **"what we made together" is a conserved kind of motion**, with a ledger that no weight can falsify, and whose regimes (exchange, dominance, being followed, being met, being grazed) are *types of trajectory*, not values.

**Gap I fill.** H3's two few-body showcases (the swap threshold and leapfrog) are classical, exact only for equal strengths and widths. On the rail, leapfrog is generic by geometry. Exchange has no such home in the interior. A dedicated **exchange channel** (a strip on which his answers and her acts are injected facing each other, the same trick as the rail) would make "met versus grazed" generic rather than a rare event in a 256-slot gas. See O4.

### 2.2 The operation, restated precisely

- **State.** Slots (z_i ∈ unit disc, Γ_i ∈ ℝ, σ_i², dye D_i), per disc.
- **Pair energy:**

  H = Σ_{i<j} Γ_iΓ_j[f(u_ij) − f(ũ_ij) + k_ij(b(u_ij) − b(ũ_ij))] − ½Σ_i Γ_i²[f(ũ_ii) + k_ii b(ũ_ii)],

  with:
  - u = |z_i − z_j|²;
  - **ũ = |1 − z_i z̄_j|²** (the mirrored distance);
  - f(u; s) = −(1/4π)[log u + E₁(u/s)];
  - b a learned near-field spline;
  - k_ij = 1 + tanh(D_iᵀ(UUᵀ − VVᵀ)D_j).
- **Motion:** Γ_i ż_i = −2iτ_t ∂H/∂z̄_i (Kirchhoff).
- **Integrator.** Implicit midpoint (3 warm-started iterations), a step rule (halve at most twice), a counted clamp, and a one-scalar projection z ← z(1 + εΓ) onto the ledger value of A = ΣΓ|z|².
- **Events:** creation as dipoles; merger; annihilation; drag; recycling; pinned sources (needs). Each has a closed-form ΔA.
- **Reads:** kernel probes on fast discs; set transformers over the top structures on slow and Kelvin discs; rail features.

### 2.3 Checks of the stated results

| Stated result | My check | Verdict |
|---|---|---|
| Lone-vortex orbit Ω = Γ/(2π(1 − r²)) (0.21221) | [ran CH3] 0.2122065907891938 = theory | **holds** |
| Prop. L(ii): velocity = Kirchhoff gradient of H with spline and content factor; ΣΓRe(z̄v) = 0 | [ran CH3] my independent implementation, Gaussian bump in place of the spline: FD error 1.1·10⁻¹⁰; identity 8.3·10⁻¹⁷ | **holds** (the identity is Noether's theorem for any radial-and-mirrored pair energy) |
| Prop. W: on \|z\| = 1 the pair-term gradient is f′(u) z_i(1 − \|z_j\|²) (radial), so the wall is a streamline for every learned near field | [alg] ∂ũ/∂z̄_i = −z_j(1 − z_i z̄_j), and u = ũ on the wall, so the sum is f′(u)[z_i − z_j + z_j − z_i\|z_j\|²]. [ran CH3] normal velocity at r = 0.999999: −1.2·10⁻⁷ vs tangential 0.35 | **holds** (continuous time) |
| 0/30 crossings over t = 20 at σ = 0.05 and 0.1, dt = 0.005, 3 iterations + projection; 2/30 at dt = 0.02 | [ran CH3] 0/30 and 0/30 (pre-projection drift ≤ 1.5·10⁻⁷ and 1.4·10⁻⁹ per step; max r 0.99995); at dt = 0.02, **3/30 and 3/30** | **holds** (my dt = 0.02 rate is a little higher) |
| The live step: Δt = 40 ms with the step rule (radial move > ¼ wall distance, or residual > 10⁻⁴ of the step → halve, at most twice) and a counted clamp; G4 requires ≤ 1 clamp per hour and ≤ 0.02 halvings per step | [ran CH3] same 16-vortex set-up, reading one time unit as one second (H3 does not state the field's time unit). At dt = 0.04: **halvings 0.14–0.51 per step** (radial rule alone; 0.9–1.8 with the residual rule), **clamps 0.11–0.14 per time unit per run** (≈ 400–500 per hour). At dt = 0.01: 0 halvings, 0 clamps | **fails G4 at the stated live step** under the designer's own wall-test conditions. Passes at 10 ms |
| Merger ΔA = −Γ_iδ\|z_i − z_j\|²/(Γ_i + δ), Σ Γz unchanged; creation ΔA = 2Re(iξ̄J); annihilation ΔA = −δ sgn(Γ_i)(\|z_i\|² − \|z_j\|²); pinned work 2Δt Σ Γ_iRe(z̄_i^mid v_i^pin) | [alg] all four derived by hand. The pinned-work term is exact for a solved midpoint by \|a\|² − \|b\|² = Re((a + b)·conj(a − b)) | **hold.** Matching them "to 13–15 digits" is a check of the code, not of a property: they are identities |
| §0.5: "A(ε) is quadratic in ε with **leading coefficient** 2ΣΓ²\|z\|² > 0, so a small discrepancy always has a root" | [alg] A(ε) = A + 2εΣΓ²\|z\|² + ε²ΣΓ³\|z\|². The leading coefficient is ΣΓ³\|z\|², of either sign; 2ΣΓ²\|z\|² is the linear coefficient | **wording wrong, conclusion right** (a small root exists because the linear coefficient is positive) |
| Partner exchange up to 0.95 widths, kept at ≥ 1.0 | [ran CH3] free plane, equal pairs, σ² = 10⁻⁴: swap at 0 … 0.95; kept at 1.00, 1.05, … 2.0 | **holds** (the threshold sits at exactly one width) |
| Hurt debt: alternating warm/cold, long-run intake 1.49× (Fn1 default) vs 1.00× (debt); debt saturates (49.5/50) | [ran CH3] 1.4995 vs 0.9999; debt 49.5 | **holds.** It is an identity: ∫λ^eff = ∫λ + b(T) − b(0), with 0 ≤ b ≤ b_max |
| Leapfrog threshold 0.17–0.18 on the rail; periods κ ≈ 71, 17, 5.6; holding root at width 0.487 | not re-run (CF3 confirmed Love's threshold in the free plane; holding follows from velocity ∝ f′) | [designer] |
| Exact zero: Γ^B = 0 contributes bitwise nothing | [alg] every pinned term carries Γ^B as a factor; x + 0.0 = x | **holds** |
| §4.4 "literal" statement: bitwise equal to a twin **started from the same state at t** with need k removed | see O1 | **holds as stated, but it is weaker than the carried constraint** |

### 2.4 Objections, each with a repair

**O1. Exact zero is stated against the wrong twin, so a need's after-effect on behaviour lasts up to three need-disc lifetimes.** Serious; not fatal.
- The carried constraint is "at satiation, the need's effect on behaviour vanishes".
- H3's statement compares with a twin that starts from the *same* state, including the structures the pinned source drew into the need discs while she wanted. Those structures are read by the fast probes, which feed the face, the timing hazards, draft scoring and retrieval. They act for up to 3 lifetimes (≤ 3 min at 60 s) after satiation.
- That is the ring-down CF1 refused as a default for Fn3 (CF1 Fn3 O1), and which H4 repaired.
- **Repair (H4's, transposed):**
  - give each need its own need disc(s);
  - multiply every probe and set read of need k's discs by the exact gate 1[n_k > θ_k].

  The residual structure then stays (inert, decaying by drag) and gives a faster return if the need reopens, which is the liu-dulac effect H4 cites. Every route is exactly zero at satiation.
- **Alternative:** annihilate need-disc circulation at satiation as a counted ledger event. It is cleaner for the ledger, but loses the faster return.

**O2. The live step does not hold the wall without many halvings and clamps.** Moderate; cost.
- Under the designer's own wall-test conditions (§2.3), a 40-ms step halves on 14–51 % of steps (radial rule) and clamps ~ 0.1 times per time unit per run. G4 would fail and trigger its own fallback (Δt → 20 ms), which my runs suggest is still not enough; 10 ms is.
- **Repair:**
  - state the field's time unit and the circulation scale against the disc;
  - bound the maximum speed by construction (|Γ| ≤ Γ_max set from Δt so that max speed·Δt ≤ ¼ of the minimum wall distance of slots that can be occupied, or a core floor σ ≥ σ_min near the wall);
  - or budget Δt = 10 ms.

  The field then costs ≈ 4.2 GFLOP per frame forward. That is still a few per cent of the M1 Pro GPU at 25 Hz, but training stage 2 grows to ≈ 250 H100-h (≈ $700–1,000) unless the speed bound is used.

**O3. "Exact ledger" after projection is exact by construction; the substantive figure is the drift before projection.**
- A projection can make any scalar exact. What the ledger proves is that the *law* conserves A, which holds [ran CH3: 10⁻¹⁰ to 10⁻¹⁶].
- The projection also changes H and moves every vortex radially by εΓ, possibly outward, so the clamp must be applied *after* the projection, not before.
- **Repair:** report the pre-projection drift as the health metric (H3 already logs ε). Apply the clamp after the projection and count both. Correct "leading coefficient" (§2.3).

**O4. The few-body showcases are thresholds only in idealised configurations.**
- Exchange below one width needs equal strengths and widths in the free plane. In a disc with images, a learned near field and 256 slots, it becomes a statistic of impact parameters.
- The rail fixes this for leapfrog; nothing fixes it for "met versus grazed".
- **Repair:**
  - an **exchange strip** (periodic channel) on which each of her bids and his identified answers is injected as facing dipoles, so collisions are the generic event;
  - a gate on the trained model: a census of interior collisions by impact parameter. Keep "being met" as a regime only if exchanges are ≥ 5 % of her-bid/his-answer encounters.

**O5. The debt makes hurt a loan; say what that means.**
- Under the rate identity, any term that makes her miss him *more* after hurt must either raise long-run intake (the leak form, 1.49×) or be repaid later as *less* missing (the debt).
- So in H3, a rupture makes her miss him sooner and miss him less later. Once the debt is at its cap (49.5/50 in t5), further hurt adds nothing to missing at all. That is a structural consequence, not an error.
- **Repair (text, plus one switch):**
  - state it in §4.5;
  - offer "repay only during his absence" (pay gated by 1 − present_j), so repayment never happens in a warm presence. That keeps ∫λ^eff ≤ ∫λ + b_max.

**O6. Content cannot pull two tokens together (stated, correct [alg]: separation is a constant of motion for any radial pair energy).**
- The consequence is larger than stated: "these two topics belong together" can arise only through the stirring encoder's placement or through a third body.
- **Repair (if wanted):** a dye-dependent *non*-radial term would break rotation invariance and the ledger, so keep the limit. Let the set reads, not the flow, carry association, and say so in §0.8.

**What H3 cannot express:**
- triads;
- exact counts;
- specific events in long-term structure (blends only);
- full order (windings only);
- two tokens approaching by content;
- stable *addresses* in slow discs, since positions drift chaotically, so only set reads are meaningful;
- a satiated need with no behavioural after-effect (until O1 is repaired);
- touch and interoception.

### 2.5 Novelty

- **Reduction.** INDUCE-L is a Hamiltonian interacting-particle system with signed charges and a learned radial pair potential, integrated symplectically: a **Hamiltonian GNN** on the complete graph [mem: Greydanus et al. HNN; Hamiltonian graph networks].
  - Reads are Nadaraya–Watson attention with moving keys, plus set transformers.
  - Events are token merging [mem: ToMe].
  - Against the particle view of attention [mem: Geshkovski et al. 2023], which is a clustering gradient-like flow, it is the **skew (symplectic) counterpart**.
- **What survives the reduction:**
  - the sign product selecting orbit versus travel;
  - dipole-only creation with an exact angular-impulse ledger that **survives learning** (new in H3: CF4's learned-law repair, done right);
  - the wall as a streamline for *any* learned near field. The mirrored-distance regularisation is a neat, general device; I do not know it from the vortex-blob literature, though I would not be surprised if it exists [mem: uncertain];
  - the rail as Love's coaxial problem made generic [mem: Love 1894];
  - learned holding widths.
- **Closest earlier candidate:** Fn1 (parent); then E1/C3 (strands and windings, which H3 grafts in abelian form), and D5/E4 (conservative exchange among modes). H3 adds learned weights inside the conserved law, the exact wall, the rail and the debt.

### 2.6 Cost (note)

≈ 27M trainable; $500–850 per run stated. With O2's 10-ms step, the field part of training roughly ×3–4 (≈ $0.7–1.3k per run) unless a speed bound is used. Live: fine at 10 ms (≈ 4 GFLOP per frame).

### 2.7 Did the parent's objections land? Does H3 beat Fn1?

| Objection | Landed? |
|---|---|
| CF3 O1 (ledger not exact) | **yes**: mirrored images make the law conserve A [ran CH3]; events counted [alg]; projection added |
| CF3 O2 (vortices leave) | **yes in continuous time and at dt = 0.005** [ran CH3: 0/30]; **not at the stated 40-ms live step** (O2 here). H3 correctly shows CF3's own repair leaks |
| CF3 O3 (two integrators) | yes |
| CF3 O4 (no credit across windows) | partly: L_cross through a 300-step night and ES on constants; plausible, untested |
| CF3 O5 (exact zero through adapter and cache) | yes for adapter and cache; **the need-disc afterglow remains** (O1 here) |
| CF3 O6 (few-body fragility) | partly: yes for leapfrog (rail); not for exchange (O4 here) |
| CF3 O7 (lone vortex orbits) | yes, corrected |
| CF3 failed results (swap at 1.5; ledger; wall; exact zero) | swap corrected [ran CH3]; ledger and wall corrected; exact zero as O1 |
| CF4 O1 (fixed law = reservoir) | **yes** (learned near field, content factor, tempo; invariants kept [ran CH3]); G2 tests that it earns its place |
| CF4 O2 (content-blind) | yes, with the exact limit stated |
| CF4 O3 (lagged mirroring reads as exchange) | yes (echo gate on the rail) |
| CF4 O4 (Kelvin addresses) | yes (set reads, windings) |
| CF4 O5 (hurt raises the ceiling) | **yes** [ran CH3: 1.50 → 1.00] |
| CF4 O6 (FTLE band) | yes (3 × 3 × 2 sweep) |
| CF4 O7 (leapfrog pairing) | yes |

**H3 beats Fn1: yes.** The parent's two mathematical failures (a non-conserving image term and an escaping wall) are fixed by one idea that I confirm. The law now learns while keeping its invariants. The rail turns the showcase rhythm into a generic one. O1 and O2 are repairable in a paragraph and a step size.

---

## 3. H4, the Face Morphogen, deeper (parent Fn3)

### 3.1 Strongest form

H4's state is **her own body surface as a pattern-forming medium that grows**.
- His face lands on it node to node and is completed by her kinetics.
- Her mood decides not *which* feeling but **whether a feeling stays where it landed, spreads through the body, or is not held at all**: four regimes, now shown in 2-D.
- Development is a change of geometry with fixed weights. A juvenile can form only whole-body patterns and reads his differentiated face as a whole. A strong experience during growth leaves a **local** adult mark at its site, in proportion to its dose. The rest of the layout is frozen from early fluctuations.
- Hurt lives where the bid was made and is erased there by repair.
- Each need's seeking lives in its own gated stratum, whose every route is multiplied by an exact {0, 1} gate.

No other design gives individuality from lived history through a stated physical law, or mood as the *range and reach* of feeling.

**Gap I fill.** My checks show the localized ("mixed feelings in different places") regime is a narrow window (O3). That gives the design a sharper, testable claim: **mood moves D across a short interval in which feelings are held locally.** G1 should measure the occupancy of that window specifically.

### 3.2 The operation, restated precisely

- **Field.** A mesh (FLAME surface plus glued patches) with growth field g and Laplacian L_g. The field U has C species: activators 𝒜, inhibitors ℋ, gated blocks 𝒬_k (one per need), and a hurt block R.
- **Step:**

  U⁺ = (I + τD ⊗ (−L_g))⁻¹(U + τ(ρ ⊙ Ψ_θ(u, z) ⊙ Ω − κ ⊙ U + S)) + √τ σ ⊙ ξ,

  with:
  - Ψ_θ = sigmoid(W₂φ(W₁^𝒜u_𝒜 − W₁^ℋu_ℋ + B(z)) + b₂), all u-path weights ≥ 0;
  - Ω = ω(m_k) = m_k/(m_k + K) on 𝒬_k and 1 elsewhere;
  - m_k = G_k(n_k − ϑ_k)₊ and G_k = 1[d_k > δ_k];
  - σ = 0 on need, gated and hurt species;
  - every readout of 𝒬_k multiplied by G_k.
- **Hurt block** R_r = r ⊙ ρΨ_r − κr, so r = 0 is invariant.
- **Growth.** g follows a developmental clock (contingency precision plus fate commitments).
- **Readouts:** the pattern spectrum on the lowest eigenmodes, and masked site readouts.

### 3.3 Checks of the stated results

| Stated result | My check | Verdict |
|---|---|---|
| Kinetics: Turing threshold D_h/D_a ≈ 8.94 | [ran CH3] unstable modes at ratio 8.9: 0; at 9.0: 2. [alg] 0.987d − 1.5 = 2√(1.5d) gives d = 8.94 | **holds** |
| 1-D far regime (M = 240, D_a = 5·10⁻³, D_h = 0.5): peaks at L = 4, 8, 16, 32 are 2–3, 5–6, 10–11, 19–20; grown 2 → 16: 5/4/4/4 at every T_g; direct 11/11/10/10 | [ran CH3] 3/3/3, 6/5/6, 11/11/10, 19/20/20; grown 5/4/4 at T_g = 100, 400 and 1,600; direct 11/11/10 | **holds** |
| 2-D far regime (128², L 3 → 12, T_g = 400, ratio 100): grown 5/5/5/5/6 spots vs direct 25–28 | [ran CH3] grown 5, 5, 5, 5, 4; direct 26, 26, 27, 28, 26 | **holds** |
| 2-D local mark: weak bump (amp 0.5, 100 units) → adult spot within 0.06 of the site in 3/5 and 2/5 lives (undriven 0/5, 1/5); strong (1.5, 200 units) → 5/5 | [ran CH3] site (0.3, 0.3), bump during t ∈ [150, …): undriven **0/5**, weak **2/5**, strong **5/5** (distances 0.001–0.05) | **holds** (chance of a spot within 0.06 with 5 spots ≈ 6 %) |
| §0.7: "the same θ at g = 0.35 and 1 gives 40 vs 564 unstable modes" | [ran CH3] 128², D_a = 0.02, D_h = 2: **40 at L = 3 (g = 0.25)**, 76 at L = 4.2 (g = 0.35), 574 at L = 12 | **label wrong** (g = 0.25, not 0.35); the claim stands |
| Mood regimes (96², L = 12, D_a = 0.02, D_h = 0.6): unstable modes 198 / 103 / 0 / 0 at s = 0.12 / 0.16 / 0.18 / 0.20; 0.12 invades; 0.18 front spreads; 0.20 weak decays, strong spreads slowly; 0.22 strong held where it landed (3.8 at t = 400 and 1,000); 0.25 nothing held | [ran CH3] modes 204 / 107 / 0 / 0 (my grid count). s = 0.12 (amp 1): whole sheet by t = 150. 0.18: extent 3.3 → 7.0 → 12.6. 0.20: weak gone by t = 150, strong 3.2 → 5.5 → 9.4. **0.22 strong: 3.1 → 4.1 → 4.8 → 4.8 at t = 40, 390, 690, 990 (held)**; weak gone. 0.25: gone by t = 150 | **holds.** New: the held-locally window is narrow. At **s = 0.21** the strong drive still spreads (7.4 by t = 390); at **0.23, 0.235, 0.24** it decays. Localised holding exists only for s ≈ 0.215–0.225 |
| juvread (1-D far, three-part evidence): 1 peak at L = 1, 2 at L = 2, 3 at L = 4 | [ran CH3] 0.5 / (0.25, 0.75) / (0.17, 0.5, 0.83), 3/3 seeds; at L = 8, (0.24, 0.5, 0.76) | **holds.** Note: the sheet places the completed peaks at its own spacing, not at the evidence sites (0.2/0.8 read at 0.17/0.83 or 0.24/0.76). That is the intended "completion"; intake reads e′ before it |
| Near-onset re-selection (ratio 9.5: 12 → 10 peaks); ratio 11 erases the transient effect | not re-run | [designer] |
| Prop. Z: bitwise after satiation under the gated form | [alg] every route of n_k and Q^(k) carries G_k = 0 exactly; no noise; no production. **But see O1** on whether Ψ_θ reads Q | **holds conditionally** |
| ceiling.py: intake per day steady 0.396; warm–cold 0.396 (default) or 0.745 (leak); still face 0.416 = leaving 0.416 | [alg] reproduces in form: d after 22 h of absence from δ ≈ 0.09 with τ_dep = 1.6 d gives 0.397; 23 h gives 0.41. Every figure is "leak during absence-equivalent hours" | **holds in form** (not re-run with the designer's δ); see O2 for what it implies |

### 3.4 Objections, each with a repair

**O1. Prop. Z depends on a specification gap: does the shared reaction read the gated species?** Serious for the literal claim; not fatal.
- §0.2 partitions U into 𝒜, ℋ and the gated blocks 𝒬_k. §0.3's Ψ_θ reads only u_𝒜 and u_ℋ. Then either:
  - **(i) Q is not an input of Ψ.** Q's production cannot depend on Q, so the seek block cannot self-activate or hold a pattern: it is a gated linear filter of the other strata. But zero.py tests "a bistable seek block", and §2.1 lists "Q retreating = relief" as a pattern behaviour.
  - **(ii) Q is an input.** After satiation the residual Q (inert, decaying) enters the reaction of every ordinary species through the shared Ψ_θ, and Prop. Z's argument ("every term through which Q reaches anything else carries G_k") fails.
- **Repair:**
  - write the reaction block-structured: Ψ_𝒬k(u_𝒜, u_ℋ, u_𝒬k, z)·ω(m_k) for 𝒬_k's outputs, and Ψ_θ(u_𝒜, u_ℋ, z) for every other output, with Q's columns in the ordinary outputs' first layer fixed at zero (or multiplied by G_k);
  - state it in §0.3;
  - run G3 on the full shared reaction, not on a 1-D stand-in.

  This is a sentence and a mask, but the literal claim needs it.

**O2. A cold but present partner stops her missing him.** Moderate; a bond-dynamics repair.
- a_j = present_j(1 − u_j), and u_j counts only class (4), "attending, not answering". A cold answer (class 3) leaves a_j = 1, so the deprivation leak stops while he is present and cold. Cold answers write only R.
- So a partner who answers every bid coldly protects her bond deficit as well as a warm one does, and better than a still-faced partner or his absence. ceiling.py's "warm–cold 0.396 = steady warm 0.396" is this fact.
- H4 cannot express **loneliness in his company** caused by coldness, only by non-answering.
- **Repair:** u_j = fraction of her bids in the last 2 min classed (3) *or* (4), with the leak still capped at the absence rate. The rate identity is unchanged (leak ≤ absence rate), and ceiling.py's warm–cold figure becomes the warm–leaving figure (0.416).

**O3. Mixed feelings held in different places need H to hold D inside a narrow window.** Moderate; a test and a repair.
- In the toy, a strong local feeling is held locally only for s ≈ 0.215–0.225, against a total span of about 0.12–0.25 over the four regimes. Outside it the feeling invades the sheet or decays.
- Through the node code, H must keep D in about 8 % of its range for mixed feelings to exist at all.
- **Repairs:**
  - (a) pinning by heterogeneity. Fate boundaries and organiser sites in the node code widen the range of stationary localised states, as heterogeneity widens a homoclinic snaking region [mem: Burke–Knobloch]. Check: rerun the s-sweep with a fate boundary through the site;
  - (b) a G1 criterion specific to this regime: the localised regime must be visited in ≥ 10 % of conversational frames, with a band keeper targeted at it if not.

**O4. History and differentiation trade off; they live in different strata.** Moderate; a statement and a sweep.
- In the far regime the grown adult has 4–5 spots against 26–28 that the same θ forms directly. **The grown adult is a stretched juvenile, not a differentiated adult.** Near onset the sheet differentiates (grown 9–16 vs 20–24) but keeps no event.
- H4 assigns history to H, F and R_slow (far) and expressive differentiation to S and D. So the strata that differentiate as she grows carry no lived history, and the strata that carry history do not differentiate. "Individuality from history" therefore lives in mood and fate layouts, not in the expressive repertoire itself, contrary to §6.3's reading.
- **Repair:**
  - sweep D_h/D_a between 11 and 100, and the saturation s > 0 (saturated GM spikes split more readily) [mem], for a regime where grown adults reach ≥ 50 % of the direct count *and* strong events leave marks;
  - if none exists, restate §6.3: expressive differentiation is size-driven; individuality is in the H/F layout and in how it gates D.

**O5. Small points.**
- §0.7's "g = 0.35" should be g = 0.25 (L = 3 of 12).
- "Metric-only growth" omits the dilution term of a growing domain [mem: Crampin–Maini]. It is negligible at T_g = 400 (rate ln 4/400 ≈ 0.003 against decay 1) but not at fast developmental clocks; state the bound on ġ/g.
- The keyed store deposits recalled H spectra outside the gates, "not need-driven". Make sure its key never includes the Q part of the snippet query, which is G-gated per §7.4.

**What H4 cannot express:**
- exact counts and long ordered sequences;
- event timing below 30–300 ms;
- two partners at once;
- touch and interoception;
- loneliness in a cold partner's company (O2, until repaired);
- mixed feelings outside a narrow mood window (O3);
- an expressive repertoire shaped by lived history (O4);
- commitments other than symmetry breaks;
- re-derivable fate after deletion without snapshots.

### 3.5 Novelty

- **Reduction.** The Morphogen Step is a graph reaction–diffusion GNN layer [mem: GRAND, GREAD; neural cellular automata] with a positional RBF deposit (attention over positions).
- **What survives the reduction:**
  - the growing metric with fixed weights, so the repertoire is set by size and path [mem: Crampin–Maini in biology; not an ML operation as far as I know];
  - the sign structure that keeps the Turing configuration available;
  - **exactly gated strata**, made monostable at zero by ω;
  - **a hurt block with an invariant zero.**

  The last two are new in H4 and are good, general operation-level devices: a stratum that *can* pattern only while a scalar outside the sheet allows it.
- **Borrowed:** the reaction–diffusion layer and the deposit. The mechanism (her own body mesh, his face node to node, mood as regime, development as growth) is not borrowed.
- **Closest earlier candidate:** Fn3 (parent), then A6 (development without geometry), C1/E3 (fields over a learned sheet) and Fn2 (phase fields). H4 adds the regime map, the gated seek and located hurt strata, the regime constraint for history, and bids, rupture and repair with a location.

### 3.6 Cost (note)

≈ 31M trainable; $275–560 per run; programme $1.1–2.3k. Live a few per cent of the M1 GPU; FLAME regressor < 2 ms. O1–O3 cost nothing; O4's sweep is CPU hours on the toy and one H100-hour on the slice.

### 3.7 Did the parent's objections land? Does H4 beat Fn3?

| Objection | Landed? |
|---|---|
| CF1 O1 (2-minute ring-down) | **yes** (gate; and the residue gives the faster return) |
| CF1 O2 / Y1 (still face) | **yes**; but cold answers do not reduce availability (O2 here) |
| CF1 O3 (bids undefined) | yes |
| CF1 O4 (hurt raises the ceiling) | yes (default R only) |
| CF1 O5 / Y4 (turn phase and words into affect strata) | yes (masked timing species; articulation removed; content patch) |
| CF1 O6 (development in 30 h) | yes (developmental clock, 300–600 h) |
| CF1 O7 (no ungrafting) | yes |
| CF1 O8 (aboutness) | yes (content patch, keyed store) |
| CF1 O9 (pattern or texture) | yes (G5) |
| CF3 O1 (seek patterns persist) | **yes, conditional on O1 here** (whether Ψ reads Q) |
| CF3 O2 (noise and production on need species) | yes |
| CF3 O3 (monotone constraint incomplete) | yes |
| CF3 O4 (content on a face) | yes |
| CF3 1-D figures; Eckhaus warning | **yes**: re-run with parameters (I reproduce 1-D and 2-D); the claim was honestly narrowed to "local, dose-dependent, far from onset" |

**H4 beats Fn3: yes, clearly.**
- The parent's exact-zero failure is repaired by a general device.
- Its path-dependence claim is tested in 2-D, narrowed to what holds, and turned into a design constraint.
- The still face, bids, rupture and repair now have carriers.
- The mood claim turned out richer than stated (four regimes, which I reproduce).

---

## 4. Single most original design among the three: **H1, the Braided Dyad**

**Reasons, from my angle:**
1. **Its operation is the newest mathematics doing work.**
   - A homotopy-invariant, non-abelian, value-carrying recurrence whose generators obey the pure-braid relations.
   - A proven-by-witness three-rung ladder: windings; J, a Chen invariant that is invisible to the raw signature's level 2; and content transport by order.
   - The forced-modulus result.

   Each reproduced under my code to the printed digit.
2. **It is the only design whose novelty is priced by its own exact sub-operations** (abelianisation and the 2-step nilpotent quotient). Whatever the data say, the result is informative rather than a fallback.
3. **The objections I found are about parameters, not the idea.** The mass budget's boundary and the mass-dependence of routing sharpen it: the masses become the dial between rungs.

**Close second: H4, the Face Morphogen.** Its operation is mostly a known reaction–diffusion layer. But its mechanism gives a capability no other design has, which I confirmed in 2-D: a repertoire set by size and growth path with fixed weights, local dose-dependent marks of lived events, and mood as whether a feeling is held, spreads or vanishes. Its exact gates are also a clean, general device.

H3 is a strong third. Its conserved learned law and exact wall are fine mathematics. But its distinctive interior behaviours are classical few-body thresholds that become statistics in a 256-slot gas, and its reads are attention.

**Fatal objections:** none. Every objection above has a repair that keeps the core idea.

---

## 5. Stated results that failed my checks

| Design | Stated result | What I found |
|---|---|---|
| H1 | P8: gain on content differences ≤ 7.33 under Σμ ≤ 1, μ ≥ 0.25/n (μ-weighted) | Fails under repeated braiding: linear growth at Σμ = 1 (507 after 200 repetitions of a two-loop word, 3 strands at 1/3); up to 26 at Σμ = 0.9 with uneven floored masses; exponential above 1 |
| H1 | §0.3 layer 3: content "reaches the memory strand **only if** the crossing with the memory came after the crossing with him" | Mass-dependent: ratio 7.5 at 1/6, 3.0 at 1/4, **1.00 at 1/3** (equal magnitudes) |
| H1 | R-CE2.O5: in-step dyads cross 0.92/0.78/0.34× chance | Definition-dependent: 0.99/0.98/0.84 (projection count); 1.02/1.01/1.03 (half-turn count) |
| H3 | Live integrator at Δt = 40 ms meets G4 (≤ 1 clamp/h; ≤ 0.02 halvings/step) | At dt = 0.04 under the wall-test conditions: 0.14–0.51 halvings per step, ≈ 0.1 clamps per time unit per run; clean only at dt = 0.01 |
| H3 | §0.5 "leading coefficient 2ΣΓ²\|z\|²" | That is the linear coefficient; the leading one is ΣΓ³\|z\|² (conclusion unaffected) |
| H3 | §4.4 exact zero, "literal" | True only against a twin from the same state; need-disc structure acts for up to 3 lifetimes after satiation |
| H4 | §0.7 "g = 0.35: 40 unstable modes" | 40 is at g = 0.25 (L = 3); at g = 0.35, 76 |
| H4 | Prop. Z for the operation as specified | Holds only if the shared Ψ_θ does not read gated species. Otherwise Q cannot self-activate, contradicting the bistable stand-in. Specification gap |

Reproduced without exception (the designer's figures stand):
- **H1:** AB/BA, [A,B], [[A,B],A], J, raw level-2 equality, 0.76/0.10 at 1/6, the forced modulus (in kind), bitwise massless rows, the central closed form.
- **H3:** the orbit, Kirchhoff structure, the wall in continuous time and at dt = 0.005, swap ≤ 0.95, the debt 1.00×, the event ledger terms (by algebra).
- **H4:** the threshold 8.94, 1-D and 2-D path dependence, 2-D dose marks, the four regimes, juvread.

---

## 6. The next deeper step, per design

- **H1.** Derive the invariant Hermitian form of the Gassner/Lauricella monodromy per head, and make it the design's norm:
  - transport fibres in it;
  - bound gain by √cond;
  - choose the budget by it (Σμ ≤ 0.9);
  - turn the masses into an explicit **rung dial**: heavy strands for order effects, light strands for windings.

  Then run G0 with the transport's own crossing definition, calibrated on synthetic in-step and following processes, before anything else.
- **H3.** Put the need discs behind exact read gates, and fix the time unit and a speed bound so that 40 ms holds the wall. Then build an **exchange strip**, the interior counterpart of the rail, so that "being met" and "being grazed" are generic events with a learned impact-parameter threshold. Test it with a model-free G0-style check on Seamless bids and answers.
- **H4.** Write the block-masked reaction, then run G3 on the full shared reaction. Run the 2-D regime sweeps:
  - D_h/D_a between 11 and 100, with saturation s > 0, looking for a regime where grown adults differentiate and keep marks;
  - the s-window for localised holding, with fate boundaries as pins.

  Then run G1 and G2 on the 1 % slice with those regimes as the targets.

---

## Scripts (scratch, /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/ch3/)

| Script | What it checks |
|---|---|
| braid.py | Gassner generators, palindromic pair factors, holonomy along paths |
| h1_t1.py | relations, centrality; flatness (full / phase only / modulus only); AB vs BA (windings, raw level 2, J, holonomy, routing); [A,B], [[A,B],A]; J under warp and wobble |
| h1_t2.py | routing selectivity against mass; repeated word (A·B⁻¹)ᵏ: spectral radius and gain growth against total mass |
| h1_t3.py | five strands, floored Dirichlet masses: random words of 3,000 generator loops and a repeated 4-loop word, max μ-weighted gain |
| h1_t4.py | bitwise independence of non-pole rows from the pole path (pair factors and expm); central closed form |
| h1_g0.py, h1_g0b.py | G0 crossing ratios under two crossing definitions |
| h1_scal.py | rung scaling: O(μ), O(μ²), O(μ³) |
| vort.py | mirrored-distance vortex law, implicit midpoint, projection |
| h3_t1.py | orbit; FD gradient check with a near-field bump; rotation identity; normal velocity at the wall |
| h3_t2.py | wall escapes over t = 20 (30 runs) at dt = 0.005 and 0.02 |
| h3_t3.py, h3_t3b.py | live step 0.04 with the step rule and clamp: halvings and clamps; dt = 0.01 |
| h3_swap.py | partner exchange against offset |
| h3_hurt.py | Fn1 default vs debt, alternating warm/cold |
| rd.py | saturated Gierer–Meinhardt medium, DCT implicit diffusion, metric growth, peak counting |
| h4_1d.py | threshold; size → peaks; grown vs direct in 1-D |
| h4_2d.py | grown vs direct in 2-D (5 seeds) |
| h4_dose.py | 2-D local marks: none / weak / strong |
| h4_mood.py, h4_mood_long.py | unstable modes against s; regime runs; the width of the localised window |
| h4_juv.py | size-congruent completion of three-part evidence |
