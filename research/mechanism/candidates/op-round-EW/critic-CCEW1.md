# Critic CCEW1, round EW: mathematics and depth

Critic CCEW1, 2026-12-22. This review covers EW1–EW6 against op-round-EW/00-brief.md. Every objection carries a repair. A design is out only if no repair keeps it at most three equations, learned and unnamed. I decide no operator switch and label no default as chosen. I price training options and rank none: the final set is the operator's. I propose no fixed text for Claude.

**Read:**
- the EW brief; problem-core-operation.md (last section); report.md's summary and Report 147; brief.md at the repository root (Goal, Principles and the start of the Foundations section; there is no research/mechanism/brief.md);
- CCEV1, CCEV2 and CCEV3;
- EW2 to EW6 in full. EW1 in full except its B.10 cells and the lines after them (B.11 to B.14), which I read only in part. I rule on no cell of B.10.

No data, loader or data-prep file was opened.

**Private files** in /tmp/claude-0/CCEW1/. None of this is evidence.
- len.py, len2.py: CCEH1's script (`cmp`-identical), run over every display block; art.py: CCEU1's glue scan.
- cmpb.py: compares each EW display block with its EV parent's.
- c.py: exact enumeration on CCEV1's N = 3 toy, with q left attached and the score term dropped (§3).
- Inline arithmetic: the walk ratio's distribution, the floor of B_t, and one gate schedule through EW6's own `compose` function.

**Web:** not used. Citations are from memory unless a design file is named.

---

## 0. Equation count first: longer or shorter

R footings as each parent filed them. J-sm's joins and EW5 B take 27 off the displayed sum for the weak form of ĝ.

| Design (setting) | Lines (my run) | Weak / R sym. / R wr. | Against its EV parent | Serious | Out? |
|---|---|---|---|---|---|
| **EW1** v10.8 | (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156 | **2,954** over EO1's 28 blocks; de-glued **2,956** | **same (0)**; all five reprinted blocks are EV1's and EO1's | S-1, S-2 (shared) | no |
| **EW2** J-sm | 52, 100, 57 | 209 / 229 / **312** | **same (0)** | S-1 (shared) | no |
| arm hardtanh | 62, 100, 57 | 219 / 239 / **322** | same (0) | | |
| J-sm·𝒮 | 272, 100, 137 | 482 / 529 / **612** | same (0) | | |
| J-sm·𝒮·h (new) | 281, 100, 137 | 491 / 538 / **621** | +9 on J-sm·𝒮 | | |
| J-sm-b (new) | 290, 100, 137 | 500 / 547 / **630** | +18 on J-sm·𝒮 | | |
| **EW3** main | 176, 93, 123 | 392 / 412 / **495** | **same (0)** | S-1 (shared) | no |
| arm `ps.grad = sg` (new) | 181, 93, 123 | 397 / 417 / **500** | +5: 2 for `sg`, 3 for the label | | |
| arm `ot` | 127, 169, 123 | 419 / 439 / 522 | same (0) | | |
| J-ps·sm, tanh / hardtanh | 176, 141 / 150, 123 | 440 / 460 / **543**; 449 / 469 / **552** | same (0); a_t's form changed | | |
| **EW4** main | 199, 165, 103 | — / 467 / **546** | **same (0)** | S-1 (shared) | no |
| J-cat-b | 357, 165, 103 | — / 625 / **704** | same (0) | | |
| J-cat-b·n (new) | 357, 165, 192 | — / 714 / **793** | +89 on J-cat-b; −30 on EW5 C | | |
| J-sm·cat (new) | 247, 267, 108 | — / 622 / **701** | +155 on main | | |
| **EW5** A / B / C | 219, 123, 120; 365, 167, 114; 352, 206, 186 | 462 / **541**; 619 / 666 / **749**; 744 / **823** (de-glued 746 / 825) | **identical**; nine blocks byte-equal | 0 | no |
| **EW6** record / E / perm | 180, 254, 483; 180, 457, 519; 180, 549, 519 | 917 / 937 / **1,020**; 1,156 / 1,176 / **1,259**; 1,248 / 1,268 / **1,351** | **identical** | S-2 | no |
| J-ct-ag·h | 259, 150, 237 | 646 / — / **725** | identical | | |

**Verdicts.** Every figure the brief asked me to recount reproduces to the token. No design is shorter than its parent and none is longer in a setting the parent had. All growth is in new settings. Every setting has three display lines. **None is out.** EW4's `sg` figures for its two new joins (819, 727) are its own arithmetic, not displayed, so I could not recount them.

---

## The checks the brief names

| Check | Verdict | Where |
|---|---|---|
| Is the body law truly one text? | **✓ the law itself.** EW5's module meets the BL items I compared (1, 2, 3, 5, 6, 7, 9, 10, 11), and EW1 prints no copy. **✗ around it:** one EW4 call fails EW1's lint, and the ladder rule exists in two thresholds | §1, §5 |
| `coef` order | ✓ `(1 - a) * i / (i + l)` in both files; the forward nests can be bit-exact again | §1 |
| Keyword-only durations; call sites | ✓ EW2's, EW4's and EW5's `composed` calls all pass `D_flow=` from `W.own_time`. ✗ EW4's `perm=u.perm_d` cannot be traced to `need.derange` | §1 |
| EW2: pull on = pull off at floor 0, fp32 | ✓ exp(−0·Δ) = 1, 1 − c = +0, so z̄₀ enters as ±0; equal under `==`, not in the sign bit, as EW2 says | §2 |
| EW2: (moves, floor > 0) | ✓ fixed point, μ, uniqueness and rate. The quoted limit of μ needs D_clock = D_eff | §2 |
| EW2: J-sm-b's centring | ✓ the absent flow is exactly J-sm's. The first real frame reads a stale level | §2 |
| EW2: per-tick adjoint | ✓ every term re-derived | §2 |
| EW3: P-C under forward Euler | ✓ (i)–(iii) | §3 |
| EW3: P-E | ✓ | §3 |
| EW3: P-SG | ✓ the result; one step of the proof is unstated | §3 |
| EW3: the absent column must be 0 | **It must be constant over gaps; 0 is a good choice, not a necessity** | §3 |
| EW4: stable log-birth | ✓ equal where finite, gradient bounded | §4 |
| EW4: J-cat-b·n → J-cat-b at satiation | ✓ bit for bit up to one signed zero | §4 |
| EW4: J-sm·cat nests EV4 main | ✓ bit for bit at L-z, in value at z ≡ 0 | §4 |
| EW5: Proposition T | ✓ valid, not tight; its subnormal floor is slightly too small | §5 |
| EW5: B_t ≥ 5.5·10⁻⁷ and FTZ invariance | ✓ in exact arithmetic (5.507·10⁻⁷); in fp32 the floor can be about 5.36·10⁻⁷. The conclusion is untouched | §5 |
| EW5: 0.1 lies below Adam's noise walk (0.138 at 1,000 steps, momentum 0.9) | ✓ as a mean. **✗ "would never fire" is too strong**, and at 2,000 steps the mean is 0.097, below the bar | §5 |
| EW6: Lemma W | **(i) is false as stated; (ii) is not realisable on one life; (iii) holds with a caveat** | §6 |

---

## 1. EW1: code base v10.8 and harness v22

**Strongest form.** v10.8 settles last round's serious objection the right way: the module's text belongs to its owner, the host states requirements and runs tests, and an AST lint checks what an identity test cannot see. The one-step or fp64-trajectory dichotomy in `num.tol` is the correct numerical rule for non-expansive recurrences, where rounding errors add and do not decay. The snapshot kind is exact, because parameters do not change inside a forward pass.

### Serious objection S-1 (shared by EW1, EW2, EW3 and EW4; 0 display tokens)
**The body law is now one text; the slow manifold's step is not yet one interface.** The files were written in parallel, and four forms are filed:

| File | Form |
|---|---|
| EW1 registry | `sm.Step(z, C, τ, Δ^f, Δ, zb, r_min)`; host planner `W.tick_plan(batch, n_fn, snapshot)` |
| EW2 (owner) | `Step(N, R, *, act)`; `forward(z, C, tau, *, df, dr, pad, zb, r_min, UV)`; its own `plan(gaps, L, *, tau0, n_cap)` |
| EW3 §9.2, §16 | `W.sm.step(z, C=, tau=, dt_flow=, dt_clock=, zb=, r_min=)`, plus `drive`, `tau`, `normalised`, `tau_snapshot` |
| EW4 | EW1's positional form |

- EW3's calls name members that EW2's class does not have. EW1's and EW4's positional form does not bind to EW2's keyword-only one. These fail loudly, not silently, and EW3 already says it follows EW2's text, so no value is wrong; but J-ps·sm and J-sm·cat cannot be coded as written.
- There are two planners for one tick plan, so `gap.own_line_equal` could test one and run the other.
- EW2 reads `W.own_time(...).flow` on the result and calls `W.own_time.gaps(...)`. EW1 returns an unnamed triple with accessors on the hook (`W.own_time.flow(inp, part=…)`, EW4's form), and has no `gaps` accessor. EW3 calls `W.own_time.clock(inp)` without a part.
- EW4 passes `perm=u.perm_d`, a field of the row object. EW1's lint requires `perm` to be rooted in `need.derange` within the function, so the lint rejects J-cat-b·n. EW2's `pBL` is derived from `perm` by arithmetic, so it passes only if the lint follows assignments.

*Repair:*
- (a) S-1's rule of round EV applied here: engine/sm/step.py as EW2 files it governs unconditionally. EW1's registry row becomes a pointer.
- (b) One planner: `W.tick_plan` calls EW2's `plan` and returns its `Plan`.
- (c) `W.own_time` returns a named triple with `.raw`, `.clock`, `.flow`, and `.gaps` is added as an accessor.
- (d) EW3's §9.2 restated: C = W_ps u + b and τ = `tau_of(·)` formed by J-ps·sm itself, then `forward(..., df=, dr=, pad=, UV=norm(snap))` tick by tick. It should not use `scan` with a precomputed drive, which would need the ≈ 2.5 GB that EW3 itself rules out.
- (e) A lint `sm.call_sites`, the twin of `body.call_sites`.
- (f) EW4 binds `perm = need.derange(...)` in the calling function, and the lint follows local assignments.

### Minor objections
- **EW1-m1. The ladder has two texts.** EW1 registers `ladder.body_alive` with CCEV2's fixed bar of 0.1. EW5 puts `ladder_rule`, with a bar of 2·ρ_null, in the module and asks for `host.ladder_rule` to be that object. EW2 and EW4 also quote 0.1. *Repair:* `ladder.body_alive` calls the module's `ladder_rule`; the 0.1 is deleted in all three files.
- **EW1-m2. The backward tolerance is written twice.** v10.8-4 has 4·L·u·Σ|g_t| and also a fixed 10⁻⁶ + 10⁻⁶|g| over 32-frame chunks. The worst case for 32 steps is about 64u ≈ 3.8·10⁻⁶ relative to S, above that fixed bound. Its one-step form, also 10⁻⁶ + 10⁻⁶|ref|, sits below EW5's derived bound for a folded frame (28u ≈ 1.7·10⁻⁶), and the constant c differs (⌈log₂ N⌉ + 2 against 2⌈log₂ n⌉ + 2). *Repair:* cite EW5's Proposition T and its one-step form; drop the fixed one.
- **EW1-m3.** `ps.resample = sg` should become EW3's `ps.grad = sg`, as an alias, since the forward pass does not change.
- **EW1-m4. J-sm-b now exists.** v10.8 still prints "J-sm-b recorded, not booked" and "the level enters no write" for the slow manifold. That stays right for J-sm·𝒮 and is wrong for J-sm-b, which gives the level a write path. *Repair:* J-sm-b takes its own column, with the placement fact and its lesions beside it, when [P-EW2] is hosted.

**Expressivity and originality.** No new operation. Against attention, SSMs, fast weights, gated cells, memory networks and Kalman fast weights, its settings S and C are what they were in v10.

---

## 2. EW2: the slow manifold, final

**Strongest form.** This is the shortest trained state in the comparison (312), with a proved account of what it forgets. Proposition F now holds at any floor, as the minimum of two bounds. I re-derived it: the floored step gives u_{k+1} ≤ c_f·(u_k − hψ(u_k)), which implies both bounds at once.

**Checks.**
- *Floor cell.* z = z̄₀ + c((1 − h)z + hT(z) − z̄₀) rearranges to z(1 − c(1 − h)) = (1 − c)z̄₀ + chT(z), so μ = ch/(1 − c(1 − h)). Since μ < 1 and T is 1-Lipschitz, the solution is unique. At pull off ‖z*_f‖ ≤ μ, because ‖T‖ ≤ 1.
- *Adjoint.* With y = a z + (1 − a)Ṽᵀp/N, all of g̃, δ, g_{k−1}, g_a, g_τ = g_a·df/τ², ∂Ũ and ∂Ṽ are right. Forming the last two as fixed-order GEMMs changes no value beyond rounding.
- *σ_max = ‖Uv₁‖* with v₁ held has the exact gradient u₁v₁ᵀ for a simple top value.
- *Centring.* On a substep the level is read at its balance, so the added term is zero and the absent flow is J-sm's. With W_b = 0 at birth, J-sm-b starts as J-sm·𝒮.

**Serious objection.** Only its share of S-1.

**Minor objections.**
- **EW2-m1. The limit μ → 1/(1 + r_min τ_∅) assumes D_clock = D_eff.** Beyond the horizon, or under a warped clock, the limit is 1/(1 + r_min τ_∅ D_clock/D_eff), so the destination moves further toward z̄₀ as the absence outlasts H. *Repair (label):* print this form.
- **EW2-m2. J-sm-b's first real frame after a gap reads the level from before the gap.** The body has already relaxed over the absence, so the population is pushed by a level she no longer has. EW2 labels it. EW4's J-sm·cat does the opposite and places with the post-absence z. *Repair (0 display tokens):* on that frame read the level after the absence part of the fold; if not, keep the label and add "one frame, but as stale as the gap is long". `max_delay = 1` stays true in frames only.
- **EW2-m3. P2 is exact in real arithmetic only.** σ_max is rounded, so the computed Lipschitz constant can exceed 1 by a few u per tick. *Repair (label):* "to rounding"; the fp64 trajectory test already covers it.

**Expressivity.**
- It is a leaky recurrent network with a spectrally normalised one-hidden-layer transition.
- SSMs have a parallel scan and linear memory at many scales; attention, fast weights and Kalman fast weights have content addressing. J-sm has none of these.
- It has what they lack: an input-uniform forgetting law of order D^{−1/2}.
- Unlike LSTM and GRU, its gate reads inputs only. NTM and DNC address slots; here persistence is geometric.
- J-sm·𝒮, J-sm·𝒮·h and J-sm-b reduce to one another by the flags EW2 lists. None is a special case of a line from before EU4.

---

## 3. EW3: the particle state on the slow manifold's step

**Strongest form.** A carried distribution over joint hypotheses, now moving by the same step as J-sm, with an exact account of the weights over an absence and a stop-gradient arm whose scope is stated correctly.

**Checks.**
- *P-C.* z′ is a convex combination of W̄₀, z^A and T with weights 1 − c, ca and c(1 − a). That needs only a ∈ [0, 1], which h ≤ 0.8 gives. The Lipschitz bound c ≤ 1 follows. Two particles on substeps share one drive, so Proposition F applies to every pair. The new floor > 0 statement for hardtanh is right: a c-contraction has one fixed point.
- *P-E.* log softmax(ω log softmax(v)) = log softmax(ωv), because the normaliser is a constant shift. The clipped evidence is zero when k = 0. The product of fades depends on D_clock alone.
- *P-SG.* True as claimed. The estimator is unbiased for ∇E[Ẑ] at every α ∈ (0, 1], and biased for ∇E[log Ẑ]. CCEV1's enumeration covers the positive half. Mine covers the negative control on the same toy: with q attached and the score dropped, the mean gradient is −0.1226 / 0.3570 / −0.0451 at α = 0.5 against the true −0.0876 / 0.2305 / −0.0321, and it is also off at α = 1. So control (a) of `ps.sg_grad_unbiased` can fail when it should.

**Serious objection.** Only its share of S-1.

**Minor objections.**
- **EW3-m1. P-SG's proof skips linearity.** It takes f = V_t as a function of each particle, but the rest of the product also depends on all corrected weights, through later resampling laws. *Repair (one sentence):* by backward induction from T, E[rest | cloud, weights v] = Σ_n v_n V_t(z_n), because each later resampling is conditionally unbiased whatever its law.
- **EW3-m2. "Must be 0" is "must not vary with the gap".** The finding is right and valuable: a column carrying log(1 + D) makes τ_∅ gap-dependent and voids both the snapshot's h ≤ 0.8 and Proposition F1's single τ_∅. Any constant repairs that. Zero has a real reason of its own, since it is also the "only fades" value (D_flow = 0). *Repair (wording):* "constant over gaps; 0 is used".
- **EW3-m3. The frame hook returns z only.** The weights and the log-mass must be carried outside it. *Repair:* the per-tick `forward` form of S-1 (d).
- **EW3-m4. Under tanh, J-ps·sm's distinctive claim fades with the absence.** The spread is at most √(8.39 τ_∅/D). EW3 says so, and P4 tests the only setting where it need not hold (hardtanh, floor 0, a non-generic flat). *Repair:* none beyond printing P4 beside any J-ps·sm result.

**Expressivity.**
- At N = 1 with noise off, J-ps·sm is J-sm's step. Main at N = 1 is a stochastic GRU.
- Attention reads stored moments; this reads hypotheses weighted by their own past forecasts.
- SSMs, linear attention and gated cells carry one trajectory. Kalman fast weights carry a Gaussian belief. NTM and DNC slots are not reweighted by evidence.
- It belongs to the particle-filter network family (Ma et al. 2020; Le et al. 2018). P-SG is, to my knowledge, a small new statement: a one-line consequence of unbiased resampling, not a new method.

---

## 4. EW4: the unnamed categories, final, with two joins

**Strongest form.** The rule order is right: the churn remedy raises the worst-case gain through a dying slot from 10 to 50, so the gradient rule must not be read on a run that is about to change. J-cat-b·n lets a need select among lived categories without touching a write, and J-sm·cat couples two record lines one way, so both keep their proofs.

**Checks.**
- *Birth term.* log((N + 1)σ(v)) = log(N + 1) + logsigmoid(v); its derivative in v is σ(−v) ∈ (0, 1).
- *P-N1.* At d̂ = 0, key and twin agree, so k − k⁰ = +0, the reweighting is ±0, Π_d has no bias, and only a −0.0 output can change sign. EW4 writes W_d d̂ = +0; it can be −0.0, and EW5's canonicalised port is what makes the step true.
- *P-Z1* holds. *P-Z2* holds: the joint Jacobian is block-triangular with diagonal blocks of norm ≤ 1 under `sg`.
- *All −∞ row.* The NaN from softmax is masked in the forward. In the backward it is stopped only by the later masks on unborn slots. `cat.capacity_guard` tests this case, and should.

**Serious objection.** Only its share of S-1 (the `perm` call and the positional `sm.Step` form).

**Minor objections.**
- **EW4-m1. P-Z3's constant may not exist.** It uses Lip_z(MLP_e∘LN), but the code applies LayerNorm after the MLP, and LayerNorm is not uniformly Lipschitz: its slope grows as its input's spread goes to zero, up to a very large value set by ε. *Repair (0 tokens):* state the bound on the set where the pre-norm spread is at least s₀, print the share of frames below s₀, and keep the bound on ‖z − z′‖, which is unconditional.
- **EW4-m2. "Transiently amplify" understates P-Z2.** With both diagonal blocks near 1, the cross term can add up over the whole chunk: ‖∂Ξ_T/∂z_0‖ ≤ Σ_t ‖X_t‖, linear in length. It cannot grow exponentially. *Repair:* state that bound and print the sum, not only the per-frame `catz.gain_bound`.
- **EW4-m3. The need selects only when there is something to select between.** The term Ȳᵀ(q ⊙ Ū(k − k⁰)) is not centred. If one category holds all the placement mass, it is a pure gain on that category's outcomes. *Repair (label and print, 0 tokens):* split the score into its q-mean and the rest, and print the share of the second as `catbn.select_share`. The claim "which categories her forecast leans on" is then checked.
- **EW4-m4. R3's bar of 0.1 for `body.rate_walk`.** For a weight matrix the walk ratio concentrates at ρ_null instead of spreading, so an inert MLP gives about 0.138 at 1,000 steps and 0.097 at 2,000. The bar then misses it at 1,000 and barely fires at 2,000. *Repair:* EW5's rule, 2·ρ_null(n_w, β₁).

**Expressivity.**
- With births off, prototypes frozen, ρ = 1 and κ₀ = 0, main is normalised linear attention. It stays near EH2, and the frozen equal-state cell is the right judge.
- Closest elsewhere: DNC allocation and DP-means. SSMs, gated cells and Kalman fast weights have no births.
- J-cat-b·n is a second attention head over the same memory, with the need's part exactly separable. J-sm·cat resembles a context-dependent mixture whose context is a deterministic flow. EW4 says neither is a new field, and I agree.

---

## 5. EW5: the need family's first-wave freeze

**Strongest form.** The best numerical work of the round. It derives its tolerances, separates the bit claim from the law's tolerance, and catches three things the critics missed: the tilt can itself be −0.0, the old display tolerance was below its own error budget, and a walk ratio means nothing without its null.

**Checks.**
- *Proposition T.* (i) and (ii) follow because errors are multiplied by A ∈ [0, 1]. (iii) is valid with room: the two parts are 2(L − t) and 2t, so 2L + k + 1 suffices where EW5 has 4L + k + 1. τ_600 ≈ 1.43·10⁻⁴·S is right.
- *Proposition D.* B's minimum is at ι = r_lo, ℓ = r_b: 5.507·10⁻⁷. A product below 2⁻¹²⁶ cannot move a sum of that size, so the forward is the same under any denormal mode.
- *Proposition W.* E|displacement| over path is √((1 + β₁)/((1 − β₁)n)): 0.138 at n = 1,000 and 0.097 at 2,000. The √(2/π) factors cancel, as EW5 has it.

**Serious objection.** None.

**Minor objections.**
- **EW5-m1. "An inert body would never fire" the 0.1 bar is too strong.** For one scalar parameter the ratio is |Z| times a constant, so it varies widely. By my arithmetic (Gaussian, independent parameters), a pure walk falls below 0.1 with probability 0.44 at 1,000 steps, and the median of 16 falls below with probability about 0.3. At 2,000 steps, which is EW5's own n_w, those are 0.59 and about 0.75. CCEV2 set its bar at 20 % of the gate run and gave no step count. *Repair (wording):* "at 1,000 steps the bar lies below the walk's mean, so it misses an inert body more often than not". The rule itself is good: 2·ρ_null catches a pure walk almost surely on the median.
- **EW5-m2. The sign of the heavy-tail remark (§16) is reversed.** Heavier tails lower E|step| relative to its standard deviation, which shortens the path and **raises** the ratio. Positively correlated gradients raise it too. *Repair:* say so; the factor 2 is what absorbs both.
- **EW5-m3. The fp32 floor of B.** At the slow corner 1 − a is a multiple of 2⁻²⁴, so B can be about 5.36·10⁻⁷. *Repair (wording):* "≥ 5.5·10⁻⁷ in exact arithmetic, ≥ 5·10⁻⁷ in fp32".
- **EW5-m4. The subnormal floor L·2⁻¹²⁶** counts one flush per step and assumes |g| ≤ 1. A flushed sum is a second flush, and a flushed A costs up to 2⁻¹²⁶·|g|. *Repair:* (2L + 1)·2⁻¹²⁶·max(1, S). It matters only when S is near zero.
- **EW5-m5.** At the slowest rates A turns subnormal after about 87 days, not "many hours". Wording only.

**Expressivity.** Unchanged: a diagonal selective recurrence in a box, whose deficit keys a read and never a write. A at β ≡ 0 is a one-minute causal attention; B at W_d ≡ 0 is J-vp. EW5 rightly calls the freeze engineering, not depth.

---

## 6. EW6: the acts line on v10.8

**Strongest form.** The displays are frozen, and the coverage idea is the round's most original piece of harness mathematics: count each stage's delay in its own gating events, so that a checker knows which window to run before any value is read. Naming the tied rows' inherited association in the common sentence is exact: only h reads those rows, h serves his targets only, and the contrast cancels it.

### Serious objection S-2 (shared with EW1's event-dense life; 0 display tokens)
**The gated guard, as specified, rejects correct code or cannot be set up.** Three separate defects:
1. **"Every gate open at every frame" cannot hold.** By line (1·r), a mark carries the factor (1 − ε): a seat's change and its timed mark exclude each other on a frame. Her mark's gate is "no change of hers". So on one dense life, either the change columns or the mark columns are never written. For those groups the bound is ∞, not s + δ + 2, `tc.paths_dense_equal` fails, and decision rule 5 then blocks the line's gate run. The mark also needs S^χ(s + Δ) ≤ κ^∅, so it is state-dependent and cannot be open on every frame by schedule.
2. **Lemma W (i) is false once an exact stage follows a waiting one.** Opening an earlier gate moves the exact stage to a different frame, which may be closed. Example through EW6's own `compose`, arm path at lag 33 with ν open only at frame 36: with two real frames removed the path lands at 36; with every real frame open it is ∞. EW6's 2,000 random schedules compared each schedule only with the all-open one, so they could not see this.
3. **The sparse life's key rule may never terminate.** It asks that every declared path's bound be finite at every draw frame. The arm's exact ν stage is open with probability 0.1, so all four lags survive one draw frame with probability about 10⁻⁴, and several draw frames multiply that.

*Repair (all harness):*
- (a) Replace (i) by what is true and sufficient: no schedule lands earlier than the all-open one; full monotonicity holds for paths with waiting stages only.
- (b) Use two dense lives, change-dense and mark-dense, the second with a synthetic law that puts S^χ below κ^∅. Assert dense equality per element group on the life where its gate is open. One of the six mixed lives gives up its place, so the count stays eight.
- (c) Apply the key rule to waiting-only paths. A cut path prints "cut on this life", and each arm lag must be uncut on at least one of the eight lives.
- (d) Lemma W (iii) needs its caveat: gates that read her own changes are the control run's, so the assertion covers the tangent run, not a forced run that flips a change.

**Minor objections.**
- **EW6-m1. The window arithmetic adds waits to the wrong path.** The window is a maximum over paths. At δ = 3 the longest is the arm's, whose waiting gate is "real frames" only, so on mixed lives it adds nothing outside an absence. The table's path starts from δ + 2 and would need about 30 frames of waiting to overtake it. The central 3.74 GPU-h is therefore likely an overestimate; the uniform 3.32 is nearer. *Repair:* recompute W as the maximum per life.
- **EW6-m2.** C-ct with the floor loop is right, since a constant clamp of a 𝒢-measurable rate stays measurable. No repair needed.

**Expressivity.**
- Typed, decayed co-occurrence counts read through logs: linear attention with a negative-control row inside the same matrix.
- No SSM, gated cell, memory network or Kalman fast weight in the comparison has a part of its state centred, for every parameter value, under "my acts do not move him".
- At `rate_view = her` J-ct-ag·h is ET6's J-ct-ag. Nothing new in expressivity this round. The gated bound is close to delay composition in timed event graphs, as EW6 says.

---

## 7. Joins and special cases (each at most three equations)

- **J-sm·𝒮·h (621), J-sm-b (630), J-ps·sm (543 / 552), J-cat-b·n (793), J-sm·cat (701):** all hold as three assignments; those touching `sm.Step` wait on S-1's code repair.
- **Proposed, estimate only: J-sm·cat·h**, the categories over the hard-tanh slow state, at EW4's own figure of about 632 / 711. It is the only version whose slow context has no ceiling, so it says whether P-Z3's limit costs anything. It should wait for EW2's arm cell.
- **Special cases found:** J-ps·sm at N = 1, noise off, is J-sm's step with another encoder. J-sm·cat at L-z is EV4 main; it does not contain J-sm, because its drive differs. J-cat-b·n at W_d ≡ 0 is J-cat-b. J-sm-b at L-b is J-sm·𝒮.
- **Refused:** the body and the slow state both inside the categories (not three lines as written, as EW4 says).

---

## 8. Most promising and boldest

- **Most promising: EW2.** The shortest state, and every proposition I checked holds. Its adjoint is written out and correct, its forgetting law now covers every floor, and three other lines can stand on its step. What it lacks is only that the others call it as filed.
- **Boldest: EW3.** The only state that is a distribution over joint hypotheses. It carries a precise statement of what its gradient is and is not unbiased for, and two ablations (C2, C6) that can refute it.

---

## 9. For the home desktop (proposed, not decided; the final set is the operator's)

Three designs, each priced as a set in EW1's table B.1. Data-centre figures are A100-80G-class GPU-h; home days are GPU-h × κ / 24. All are planning priors, not measurements, and phase 0a's profile replaces them. **The order is not a ranking.**

| Proposal | Blocks | Data-centre GPU-h | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| **EW2 with J-sm·𝒮** (Z22) | base 184.10 + A 13.7 + A-N 1.3 + J-sm block 25.65 + adder 19.55 | **244.30** | **13.23 / 16.29 / 20.36** |
| **EW3** beside J-vp (Z23) | base + B 9.67 + V-N 1.86 + 38.79 | **234.42** | **12.70 / 15.63 / 19.54** |
| **EW4 with J-cat-b** (Z24) | base + A + A-N + 21.1 + 13.8 | **234.00** | **12.67 / 15.60 / 19.50** |

Beside, not in the sums (owners' estimates): J-sm-b with its sham 5.66; J-ps·sm's gate cell ≈ 3.6; J-cat-b·n 14.0; J-sm·cat ≈ 19.8. S-1 must be repaired before J-ps·sm or J-sm·cat is coded. Z22 as priced holds neither.

---

## 10. Slots for round EX (widening)

I searched the text of every file in rounds EA to EV for the four fields below. Port-Hamiltonian systems, tensor networks and score-based models do not appear. Dynamic neural fields appear only as an alternate CCEE1 named and nobody built. Port-Hamiltonian forms do appear in report.md from the stopped search before EA (CR4's proximal port step), so that designer should read it first. A keyword search can miss a field used under another name.

**Six designers, three critics** (if EX starts before 2026-12-23 03:00 KST):

| Slot | Origin | What it does |
|---|---|---|
| EX1 | **new: dynamic neural fields** | a state that is an activity profile over a learned continuous space, with a trained interaction kernel; what one lateral-interaction line can hold that slots and low-rank states cannot |
| EX2 | **new: port-Hamiltonian systems** | a learned stored energy with dissipation and two ports, one per person; stability from the form, not from a spectral bound |
| EX3 | **new: tensor networks** | a joint state of both people as a low-bond contraction, so that what they share is a measurable rank |
| EX4 | **new: score-based generative models** | the state conditions a learned score of both people's joint next seconds; compared with EW3's mixture at equal state |
| EX5 | deepens EW1 + EW2 + EW3 | v10.9: `sm.Step` as one interface (S-1), one planner, one ladder rule; J-ps·sm and J-sm·cat restated on it |
| EX6 | deepens EW6 + EW5 + EW4 | the guard repaired (S-2) with two dense lives; the need family's and categories' minor items; J-allo-a's stage lists |

**Two designers, one critic** (if EX starts after that time):

| Slot | Origin | What it does |
|---|---|---|
| EX1 | **new: port-Hamiltonian systems or dynamic neural fields** (the designer picks one and says why) | one operation in at most three equations, with its training data, objective and ablations |
| EX2 | deepens EW1, with EW2, EW3 and EW6 | S-1 and S-2 closed in one file; every other EW minor item recorded as a label or test |

The one critic covers mathematics, trainability and principles.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
