# EK2: coupling, exact and comparable

Designer EK2, round EK, 2026-12-21. Deepens EJ2 (op-round-EJ/EJ2-coupling-under-masks.md). Slot: row EK2 of op-round-EK/00-brief.md. That row asks for:
- `writers = each` and an order-free J1 at every level (CCEJ1 m1, m4);
- the shared body-map reading R with EK4: one d, one pairing term (CCEJ1 J-b, CCEJ3 join 2, CCEJ2 join 2);
- **the coupling of change timing (J-a), written and counted** (CCEJ1);
- the lean arm's calibration rule, per group;
- the fidelity rule with no loss demotion of Principle 3's strong form (CCEJ3 ruling 6);
- the inverse temperature initialised at F̄, and the partner stash at host boundaries (CCEJ2);
- `partner_maps` drawn only if chained lives change partner;
- rw's windup labelled;
- hosted on code base v6.

**Read for this file:** op-round-EK/00-brief.md; problem-core-operation.md (the decision of 2026-12-21); brief.md (Principles, Principle 3 in particular); report.md's summary, its open list with the context notes through round EJ, and Report 135; critic-CCEJ1, CCEJ2 and CCEJ3 in full where they touch EJ2, the joins, the binding facts K1–K7 and the rulings; EJ2 in full; EJ1 (the coupling's hosting, the interface, memory and the configuration table); EJ3 (the event head, the marks, the hosted J2, L_EV and CCEJ1's repairs to them); EJ4 (its where-list, §5 on Principle 3, §7 on the objective, §12 on the `key = inverse` join); EJ6 (the Rule A lists, the route registry, `iter.partner_changes`). training/data/loader.py was read for channel shapes and missing values only. **No data was opened.**

**Private checks** in /tmp/claude-0/EK2/. They are **not evidence**.
- len.py is CCEH1's token script, copied unchanged. It counts eqs.md, xs.md and noh.md against /tmp/claude-0/EJ2/eqs.md and inv.md.
- checks.py (numpy) checks four things:
  - the block write equals J sequential rank-1 writes on capped pseudo-targets, to 10⁻¹⁵, at ℓ ∈ {off, 8, 4, 2};
  - any permutation of the writers gives the same result, to 10⁻¹⁵, at every level;
  - capping against the running Γ instead (the naive sequential form) depends on order: 0.41 at ℓ = 2;
  - J = 1 equals EJ2's line (1), to 4·10⁻¹⁶; a writer at π = 0 leaves Γ and Σ exactly unchanged; on a random spread the pooled writer's Σ error is 0.90 of the update itself.

---

## Count and length, first

- **Three equations:** (1) the coupling, (2) its certainty per write group, (3) the read. They are the same three as EJ2, and each is still one display line.
  - The regressor x is a definition, not an equation. It is built from stated primitives: a projection, the validity-gated linear recurrence F_α (CCEJ1 ruled it a primitive), and, in the inverse arm, the reading R. CCEJ1 ruled that R counts inside line (3), so it is counted there.
  - Γ̄ and Σ̄ are underbraced and not stored.
  - The J × J matrix in (1) and (2) is a stated solve with J ≤ 4. It is implemented as J rank-1 steps on pseudo-targets (identity 4′), so nothing is added outside the lines.
- **Longer than EJ2, by 1.9 %.** CCEH1's token script was run unchanged on one footing:

  | Line set (CCEH1's footing) | Tokens | Against the parent |
  |---|---|---|
  | **this design: (1), (2), (3)** | **367** (125 + 101 + 141) | **+1.9 % against EJ2's 360 (longer)**; +19.5 % against EI3 (307); +3.7 % against EH1-C (354) |
  | the same, regressor written out, `regressor = projection` ((xP), 61) | 428 | +3.6 % against EJ2 written the same way (360 + 53 = 413) |
  | **`regressor = inverse`, the shared R written into (3) ((xR), 147)** | **514** | +6.6 % against EJ2's inverse arm (482); +20 % against this file's (xP) form (428) |
  | **J-a, `regressor = marks`, written out ((xe), 55)** | **422** | +2.2 % against EJ2 written the same way (413). CCEJ1 displayed 295 without the read's two block quadratic forms and estimated ≈ 380 with them; this file keeps them and the block writers |
  | without the bin index h (a notation only, as EJ2 reported) | 309 | +3.0 % against EJ2's 300 |

  **In short: three equations, 1.9 % longer than EJ2.** All of the growth is the block form of the write: X̃ for x̃ and one J × J solve, the repair CCEJ1 m1 and m4 asked for. The read (3) is identical to EJ2's, token for token. The inverse arm is 6.6 % longer because the shared R carries EJ4's normalised precision and the reference point (z₀, κ₀), and because the projection P_R now appears in the display. J-a adds no line. It is the same three lines, with a different regressor and more rows.

---

## The three equations

Index conventions:
- h ∈ {1…7} are EH1's horizon bins (edges 0, 0.1, 0.5, 1, 2, 5, 15, 60 s).
- Persons are in absolute order (∘ her, • him).
- r indexes the rows (person, channel) of both persons: 130 per bin, or 146 under J-a.
- g are the **write groups** (person × validity class).
- **j ∈ 𝒥_{t,h} are the writers** of bin h at step t: the moments whose bin h closes at t (J ≤ C_max = 4) under `writers = each`; one pooled moment under `pooled`; the two seats under `seats` (J1).

$$
\textbf{(1) coupling}\qquad \Gamma_{t,h,r}\;=\;\underbrace{\Gamma_{0,h,r}+a_{t,h}\,(\Gamma_{t-1,h,r}-\Gamma_{0,h,r})}_{\bar\Gamma_{t,h,r}}\;+\;H_\ell\big(y_{t,h,r}-\tilde X_{t,h}\bar\Gamma^{\top}_{t,h,r}\big)^{\top}\big(I+\Pi_{t,h,r}\tilde X_{t,h}\bar\Sigma_{t,h,g(r)}\tilde X^{\top}_{t,h}\big)^{-1}\Pi_{t,h,r}\tilde X_{t,h}\bar\Sigma_{t,h,g(r)}
$$

$$
\textbf{(2) certainty}\qquad \Sigma_{t,h,g}\;=\;\underbrace{\Sigma_{0}+a_{t,h}^{2}\,(\Sigma_{t-1,h,g}-\Sigma_{0})}_{\bar\Sigma_{t,h,g}}\;-\;\bar\Sigma_{t,h,g}\tilde X^{\top}_{t,h}\big(I+\bar\Pi_{t,h,g}\tilde X_{t,h}\bar\Sigma_{t,h,g}\tilde X^{\top}_{t,h}\big)^{-1}\bar\Pi_{t,h,g}\tilde X_{t,h}\bar\Sigma_{t,h,g}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\Big(L\,G_\tau\,P_r\Gamma_t x_t,\ (L\,G_\tau)^{\odot2}\,P_r\big[\omega\odot(1+x_t^{\top}\Sigma_{t,g(\cdot)}\,x_t)\big]\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,P_r\Gamma_t x_t;\ P_r\Gamma^{\circ}_t x^{\circ}_t;\ P_r\Gamma^{\bullet}_t x^{\bullet}_t;\ x^{\circ\top}_t\Sigma^{\circ\circ}_{t,g}x^{\circ}_t;\ x^{\bullet\top}_t\Sigma^{\bullet\bullet}_{t,g}x^{\bullet}_t;\ c^r_t\,]_{g}\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**The regressor, in its three settings** (each a definition read by (3) and stored in the ring at birth for (1)–(2); counted in the table above):

$$
\textbf{(xP) main}\qquad \underbrace{x_t=\big[1;\,P\,F_\alpha(\bar u^{\circ}_t,v^{\circ}_t);\,P\,F_\alpha(\bar u^{\bullet}_t,v^{\bullet}_t)\big]}_{\texttt{regressor = projection}}
$$

$$
\textbf{(xR) inv}\qquad \underbrace{x_t=\big[1;\,P_R\,F_\alpha(\hat z^{\circ}_t,w^{\circ}_t);\,P_R\,F_\alpha(\hat z^{\bullet}_t,w^{\bullet}_t)\big],\ \big(\tilde q,\hat z\big)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\ g_k=G_k(z_0)}_{\texttt{regressor = inverse}}
$$

$$
\textbf{(xe) marks}\qquad \underbrace{x_t=\big[1;\,F_\alpha(\varepsilon^{\circ}_t,p^{\circ}_t);\,F_\alpha(\varepsilon^{\bullet}_t,p^{\bullet}_t)\big]}_{\texttt{regressor = marks}}
$$

(xP) also repairs CCEJ1 EJ2-m3. Validity is per channel, so the filter runs per channel and P comes after it, as EJ2's where-list (correctly) said. EJ2's display had them the other way round. All three settings now have one shape, x = [1; P F_α(u°, v°); P F_α(u•, v•)], with:
- (u, v, P) = (cleaned channels, channel validity, P ∈ ℝ^{16×65});
- (ẑ, w, P_R ∈ ℝ^{16×32}); F_α with a scalar validity per frame commutes with the linear P_R, so P_R F_α(ẑ, w) = F_α(P_R ẑ, w);
- (marks, presence, the identity).

### Objects and where-list (EJ2's items hold unless marked ▲)

- ▲ **Writers and the block (CCEJ1 m1, m4).**
  - X̃_{t,h} ∈ ℝ^{J×n} stacks the writers' birth regressors x̃_jᵀ.
  - y_{t,h,r} ∈ ℝ^J are row r's bin-h targets, one per writer (writer j's own lived bin).
  - Π_{t,h,r} = diag(π_{t,h,r,j}).
  - Π̄_{t,h,g} = diag(π̄_{t,h,g,j}), the group mean over g's rows per writer. Under `cov_per = group`, Π̄_g = Π_r exactly for r ∈ g.
  - The form (I + ΠX̃Σ̄X̃ᵀ)⁻¹Π equals (Π⁻¹ + X̃Σ̄X̃ᵀ)⁻¹ wherever Π is invertible. It stays finite at π = 0, so a writer with no valid data is inert (check: exactly 0 change).
  - `writers`:
    - **`each`:** every closing moment is its own writer, J ≤ C_max = 4. This is the exact posterior from the pairs, and the main arm.
    - **`pooled`:** EJ2 as written, J = 1, with x̃ = the lived-time-weighted mean of the moments, ȳ the evidence-weighted mean and π summed.
    - **`seats`:** J1, J = 2, under `key = simplex`.
- ▲ **The cap is applied before any write: pseudo-targets.**
  - H_ℓ caps each writer's innovation e_{r,j} = y_{r,j} − x̃_jᵀΓ̄_r against its own predictive scale s²_{r,j} = ω_r(π_{r,j}⁻¹ + x̃_jᵀΣ̄_{g(r)}x̃_j). Both are formed from (Γ̄, Σ̄), before any writer acts.
  - Line (1) is therefore the exact Bayesian update on the pseudo-targets ŷ_{r,j} = x̃_jᵀΓ̄_r + H_ℓ(e_{r,j}).
  - A Bayesian update on given observations does not depend on their order, so the result is **order-free at every level**. That covers off, learned (ς also formed from Γ̄, Σ̄ per writer) and each dilute ℓ (identity 4′).
  - This is CCEJ1 m4's repair, generalised from J1's two seats to every writer set.
- ▲ **Increment form of the pull** (for v6's `num.slow_decay_semigroup`).
  - On means, Γ̄ = Γ − (1 − a)(Γ − Γ_0), with 1 − a = −expm1(−Δt·r) in fp32.
  - On certainty, Σ̄ = Σ − (1 − a²)(Σ − Σ_0), with 1 − a² = −expm1(−2Δt·r) in fp64.
  - The display keeps a. The near-identity a is never formed and subtracted, so slow rates do not round toward fast or toward zero decay (CCEJ1's 3-day drift does not arise). `pull_form = rw` adds 2rΔt·Σ_0 as before.
- ▲ **`gap_carry`** (CCEJ2 K1, binding).
  - **`clocked`** (EJ2): on a gap step, a = exp(−Δt · max(r_min, r)).
  - **`blind`** (baseline): on a gap step, a = σ(b_{gap,h}), one learned constant per bin, independent of Δt and context.
  - Frames inside an interaction are unchanged. The permanence floor still bounds a ≤ e^{−r_minΔt} under both forms (the floor is an operator row), and the pull-off cell sets a ≡ 1 on means under both.
- **Write groups g** (EJ2's ten, unchanged; the owner's definition, adopted by v6 per CCEJ2 K4).
  - Groups are person × validity class: face (52 rows), head (3), f0 (1), the other voice columns (8), words (1).
  - A frame writes a group only if every channel of the class is valid there (the AND rule).
  - Under J-a, **+2 event groups** (one per person, its 8 event rows): 12 groups. The exposure N > 0 is shared by a person's event rows, so the group's weight is common and the step stays exact.
  - The lean arm `cov_per = person` has 2 groups; under J-a each person's event rows sit inside that person's group. `cov_per = bin` is test-only.
- **Evidence:** π_{t,h,r,j} = m_{t,h,r,j} · ς_{t,h,g(r),j} · π^base_{t,h,j}.
  - π^base comes from writer j's stored birth contexts, recomputed at closing (G1).
  - m is the validity share × `self_write` × `k4_write[group]`, and 0 on a gap step.
  - ς is the singular-evening weight on the group-pooled z̄²_{g,j}, formed against (Γ̄, Σ̄).
  - Under J-a, event rows have m = N_{h,j}/N_max (evidence scaled by the exposed frame count, CCEJ1 EJ3-m2).
- **F_α** (EJ2): per channel, n ← α^{Δt}n + (1 − α^{Δt})v·u and d ← α^{Δt}d + (1 − α^{Δt})v; the output is n/(d + δ), with δ = 0.05.
  - Four learned time constants (initialised at 0.3, 1.5, 6 and 25 s).
  - CCEJ1 ruled it a validity-gated linear recurrence. Its gate reads validity only, never content, in all three settings: v, w and the presence p are validity.
- ▲ **The reading R (the shared body map, §2):** (q̃, ẑ) = R(y, v).
  - K = 16 modules; **d = 32** (EJ4's d; EJ2's 16 is withdrawn).
  - G_k is a stated MLP 32 → 128 → 65 (tanh) with per-channel output variances σ²_k.
  - Ẽ_k ∈ ℝ^{32×65} with ‖Ẽ_k‖₂ ≤ 1.
  - ϖ ∈ ℝ^65_{>0} is a learned precision: ϖ_min + softplus, capped at the 99th percentile of the first batch's 1/variance.
  - ⟨ϖ⟩_v = 𝟏ᵀ(v ⊙ ϖ)/𝟏ᵀv, and F̄_v = max(1, 𝟏ᵀv), the present-channel count.
  - log π ∈ ℝ^16; z₀ ∈ ℝ^32; κ₀ ∈ (0,1)^32.
  - **ψ ∈ [1, min(ψ̄, F̄_v)]**, a learned scalar with EJ4's ceiling schedule. ▲ **It is initialised at ψ = 1, which makes the effective temperature on the summed log-likelihood exactly F̄_v (CCEJ2 EJ2-3: "inverse temperature initialised at F̄").** EJ2's T₀ = 4 on the sum is withdrawn; it collapsed the soft assignment at initialisation. The bound ψ ≤ F̄_v is EK4's row (CCEJ1 EJ4-m1); R reads it as given.
  - w = 𝟏ᵀ(ϖ ⊙ v)/𝟏ᵀϖ is the frame's validity weight for F_α.
  - P_R ∈ ℝ^{16×32} is a learned projection, initialised at the 16 leading principal directions of ẑ on her frames.
  - **Formal kin, named (CCEJ1 EJ2-m2):** with g_k fixed at one reference point, R is the posterior-mean recognition of a mixture of factor analysers (Ghahramani and Hinton 1996, from memory), with tempered responsibilities. Its content as "her body" comes from the pairing term on her frames and from the gradient rule (§2), not from its algebra.
- ▲ **The marks** (J-a only): ε^p_t ∈ {0, 1}^8 are EJ3's learned change marks from one **frozen** event head (§3), times presence. p^p_t is presence, the validity for F_α.
- **State and read objects** as EJ2:
  - Γ_t ∈ ℝ^{7×R×n} (R = 130, n = 129; J-a: R = 146, n = 65);
  - Σ_t ∈ ℝ^{7×G×n×n}, fp64, stored packed;
  - Σ_0 = diag(s) + VVᵀ, swap-tied;
  - ω per row; the rate a decided at t − 1 from both seats' contexts;
  - H_ℓ; c^r_t (EH1's context MLP); L, G_τ, Π, D_θ, VIB, κ_t and φ(τ) from the harness.

---

## Identities (each a named unit test; the private checks are not evidence)

1. **Per write group, (1)–(2) are exactly per-row Kalman with evidence Π_g** (`coupling.group_kalman`, unchanged from EJ2). ω cancels from the gain and from the downdate.
2. **An unwritten group keeps its prior width** (`coupling.masked_coverage`). At Π_g = 0, Σ_g = Σ̄_g and Γ̄ is untouched (check: 0 and 0).
3. **The lean arm errs toward confidence on sparse groups** (EJ2's identity 3). Hence the calibration rule per group (§5.4).
4. ▲ **4′, block = sequential on pseudo-targets, and order-free** (`coupling.writers_block`, `coupling.writers_perm`, `coupling.j1_order_free`).
   - With the pseudo-targets ŷ formed from (Γ̄, Σ̄), J sequential rank-1 steps of EJ2's safe form equal (1)–(2)'s block, and every permutation of the writers gives the same (Γ, Σ). Check: 9·10⁻¹⁶ to 1.8·10⁻¹⁵ at ℓ ∈ {off, 8, 4, 2}.
   - Capping each writer against the running Γ instead is order-dependent (0.41 at ℓ = 2). That is CCEJ1 m4's defect, and it is absent here by construction.
   - The code runs the sequential form, so there is no J × J solve, no LU and no leave-one-out guard. The display is the block.
5. **J = 1 is EJ2 exactly** (`coupling.ej2_pooled`; check: 4·10⁻¹⁶). So v6, hosting EJ2's lines as written, is this file's `writers = pooled` corner bit for bit.
6. **What pooling loses** (`coupling.pool_spread`).
   - One rank-1 write of (x̄, ȳ) at summed evidence is the posterior from the pairs only when the x̃_j coincide.
   - Otherwise Σ is downdated only along x̄, and the directions in which the writers differ keep their prior width. On a random spread the error is 0.90 of the update itself (check). The size on real data is a measured quantity (§4.3), not an assumption.
7. **The pull forms are exact over Δt** (`coupling.gap_exact`): sf, and rw in its −ln a² form (EJ2's identity 5, which CCEJ1 confirmed). ▲ The increment form gives the same values with no near-identity rounding (`num.slow_decay_semigroup` extended to the coupling: two steps of Δt/2 equal one step of Δt, to 10⁻⁶ relative in fp32 on Γ and 10⁻¹² in fp64 on Σ, at r down to 1/(30 days)).
8. **Positivity** (EJ2's identity 6). Under sf, Σ̄ ≽ (1 − a²)Σ_0 ≻ 0. The block downdate is a Schur complement and keeps Σ ≻ 0. λ_max(Σ) ≤ max(λ_max(Σ_{t−1}), λ_max(Σ_0)). Under rw, Σ is unbounded in directions no writer excites (the windup, §6.2).
9. **The lattice nestings** (EJ2's identity 7, `nest.eh1c_slot_j1`; EI3 = `cov_per = bin` under equal masks): unchanged, all at `writers = pooled`.
10. ▲ **The three regressor settings share one shape** (`coupling.x_shape`). (xP), (xR) and (xe) are x = [1; P F_α(u°, v°); P F_α(u•, v•)] with different (u, v, P), so the coupling module has one code path.
11. ▲ **Hawkes' discrete cross-excitation is J-a's static corner** (`ja.static_hawkes`). At a ≡ 1, π ≡ 0 and Γ = Γ_0, event row (o, m) of bin h is linear in both people's exponentially filtered mark histories. That is a discrete-time mutually exciting process with fixed four-exponential kernels, of Hawkes 1971 type (from memory). J-a makes its coefficient matrix lived, mean-reverting and exactly Bayesian per group.

---

## In words

- She keeps, for each window of the next minute, a table of slopes: how each person's recent movement, read in learned directions, is followed in that window by what each of them does. Beside the table she keeps how sure she is of it, separately for each kind of channel of each person.
- ▲ **When several moments finish together, each counts as itself.** EJ2 averaged them into one and lost the differences between them. Their order never matters, at any singular-evening level: each moment's surprise is measured against what she expected before any of them was written.
- ▲ **One body map, shared.** In the strong form she reads both people through one map of her own body, the same map the code base's `key = inverse` uses. The map is learned from people's own frames in her seat, and the frames of the person in his seat never train it.
- ▲ **A second regressor, change timing (J-a).** In this arm the slopes run from each person's recent learned changes to the shares of changes each will show in each window: who sets whose tempo, and how sure she is of it.
- The table starts from what is usual between people, drifts with this pair at a rate she learns, and relaxes over long absences. How that relaxation depends on the length of an absence is fixed by the form, not learned (the gap law is synthetic). A baseline that ignores the length stands beside it.
- Nothing names a delay, a direction, a channel, a pattern, a situation or a feeling.

---

## 1. The lattice, with writers as a flag

| Corner | `key` | `cov` | `cov_per` | `writers` | `pull_form` | Relation to the parent (full-covariance, J-writer RLS) | Test |
|---|---|---|---|---|---|---|---|
| **EK2 main** | regressor | full | group | **each** | sf | **the parent itself** under a matrix-normal prior, exact under every mask and at every level | `coupling.group_kalman`, `coupling.writers_perm` |
| EK2 at `pooled` | regressor | full | group | pooled | sf | **= EJ2 = v6's hosted lines**; exact to the logged spread (§4.3) | `coupling.ej2_pooled`, `coupling.pool_spread` |
| lean | regressor | full | person | each or pooled (as main) | sf | projection: one Σ per person at the person's mean evidence | calibration rule (§5.4) |
| **J1** | simplex | full | group | **seats (J = 2), order-free at every level** | sf | EH1-C/slot with joint certainty; no leave-one-out guard | `coupling.j1_order_free` |
| EH1-C/slot, J = 1 | one-hot | diagonal | group | pooled | info | exact nesting | `nest.eh1c_slot_j1` |
| EI3 as written | regressor | full | bin | pooled | sf | exact only under equal masks | `coupling.ei3_equal_masks` |
| static | regressor | — | — | none | — | Γ = Γ_0, a population local projection | `coupling.static` |
| **J-a** | marks | full | group (12) | each | sf | the same three lines; Hawkes cross-excitation is its static corner (identity 11) | `ja.*` (§3) |

**Refused**, each a fourth assignment: coupling × chain, × td, × cause, × vol, × store; a carried reading (z with its own recurrence); a strong-form J-a whose marks come from a convolution over R(y) (a second learned event head on readings; open, §15).

---

## 2. The shared reading R (written for EK4; the interface)

**What is shared.** One function and one parameter set, `BodyMap`, in v6's `harness/reading.py`. Both Principle-3 arms in the code base call it: this file's `regressor = inverse` and `ctx_other = inverse`, and EK4's `key = inverse` and `ctx_other = inverse`.
- **One d = 32, K = 16.**
- **One pairing term**, EJ4's join form, on her own present frames:

  L_pair = −Σ_t Σ_c v^∘_{t,c} log 𝒩(y^∘_{t,c}; Σ_k q̃^∘_{t,k} G_k(ẑ^∘_t)_c, σ²_{k,c}),

  with (q̃^∘, ẑ^∘) = R(y^∘, v^∘). In a programme that runs both arms, this is one term on one BodyMap, never two.

**The contract EK4 can rely on:**

| Item | Statement |
|---|---|
| Signature | `reading(y, v, *, rho='square') -> (q̃ [..., 16], ẑ [..., 32])`. y is cleaned [..., 65], v ∈ [0, 1]^65 from v6's `build_channels` (never recomputed; CCEJ2 K6) |
| Formula | (xR)'s underbraced (q̃, ẑ), which is CCEJ1's (R) with the prior untempered and normalised precision. `rho` lets a caller replace the squared distance in q̃ by EJ4's ρ_ℓ. **The coupling always passes `square`, at every level**, so its regressor never depends on the singular-evening level. The level acts on the coupling only in the write (H_ℓ, ς). Whether EK4's key passes ρ_ℓ is EK4's choice |
| Temperature | ψ ∈ [1, min(ψ̄, F̄_v)], initialised at 1 (effective temperature F̄_v on the sum) |
| **Gradient rule** | **`reading_grad = pair_only`.** BodyMap receives gradient only from L_pair. Every other call (his frames, her frames on the forecast path, the key, the contexts) uses detached parameters through `functional_call`. Test `reading.grad_isolated`: the forecast loss's gradient into BodyMap is exactly 0 (this also answers CCEJ2 EJ2-5, `coupling.inverse_isolated`) |
| Why `pair_only`, not EJ4's join rule | EJ4's join leaves her reading attached to the forecast loss. That loss has his futures as targets, so his frames would shape her body map indirectly, through her reading. `pair_only` is the form under which "his frames never shape her body map" holds for every caller. **If EK4 keeps the attached rule, the two arms cannot share one map.** `reading.shared` (one parameter object, identical outputs for both callers) then fails, and the programme must run two maps, labelled "not one body map" |
| Training schedule | Under `pair_only`, BodyMap's training is decoupled from every forecaster. So **`body_map = frozen` (main):** one pre-fit by L_pair alone on the train split's frames in her seat, with EJ4's collapse guards (K-means initialisation; re-seeding a starved module; the alive condition K_eff ≥ 2), then frozen and shared by every Principle-3 arm in the programme. That makes the arms comparable exactly and saves cost. `body_map = joint` (the same term trained alongside) is a reported equivalence check at gate scale |
| K4 | Under every strict reading, his covered groups are zeroed in v• before R (`inverse.k4_mask`); the covered copy feeds c_w and x_w. Under D172 everything is read |
| Honesty label | BodyMap is a population map of people's frames **in their own seat**. Every recorded person is "her" in their own lives, so the guarantee is per role (frames in the other's seat never train it), not per person. This is the same for EJ2 and EJ4 as written |
| Guard | `reading` and `BodyMap` are private. Their callers are `build_x`, `feed`, the closing heads and EK4's key module (`guard.reading_callers`). No public function takes a frame or latent of hers and returns his forecast (R7-i, §9.8) |

---

## 3. J-a, the coupling of change timing (written and counted)

**Lines:** (1), (2) and (3) above, unchanged, with:
- **Regressor (xe):** x = [1; F_α(ε°, p°); F_α(ε•, p•)], with n = 1 + 2 × 8 × 4 = **65**.
- **Rows:** the 130 feature rows **plus 16 event rows per bin** (each person's 8 marks), so R = 146.
- **Event-row targets:** the **frame share** n_{h,j}/N_{h,j} of exposed frames in writer j's bin h on which that mark fired. This is an unbiased Bernoulli mean, which a linear write respects (CCEJ1 EJ3-m2). Evidence is scaled by N; m^ev = 0 where N = 0.
- **Groups:** EJ2's 10, plus one event group per person: 12.
- **Score:** feature rows by the harness's NLL. Event rows by the share form of the interval-censored bin term: L_EV = −Σ m^ev [n log p̂ + (N − n) log(1 − p̂)], with p̂ = clamp(μ^ev, ε, 1 − ε) from line (3)'s bin-level output on the event rows, and λ̂ = −log(1 − p̂)/Δ reported.

**The event head is frozen** (`mark_head = frozen`, main). It is EJ3's head as EK3 repairs it: cleaned input, the normalised ζ rank on the fixed ruler, the bank's law, T_e fixed.
- It is trained in EK3's programme and frozen there, so **EK3's standalone, EK3's hosted and J-a's timing NLLs are scored on one head**, which is EK3's own row.
- If EK3's head is not in the programme, J-a's phase 0 fits it by EK3's standalone recipe at gate scale and freezes it (priced, §8).
- `mark_grad = forecast_only` (the head trained further by the feature rows' loss only; L_EV's gradient into the convolution stopped) is a reported arm, never adopted.
- Under the frozen head, what counts as a change is learned once (EK3), and J-a learns who moves whose tempo given those changes.

**What it is.** A discrete-time linear cross-excitation model with a time-varying, mean-reverting, exactly Bayesian coefficient matrix per group. Each person's change shares in each bin, and their features, are regressed on both people's filtered change histories. The coefficient on his marks in her event rows, with its certainty, reads "how much his recent changes are followed by hers in this window, for this pair, now, and how sure she is". Hawkes cross-excitation with fixed kernels is its static corner (identity 11).

**What it is not.** It has no flow state, so EJ3's waiting-time law between bin edges is not in it. It has no non-arrival mark in the regressor: ∅ has no place in J-a's x. It is not a strong form of Principle 3: the marks come from a shared convolution over both people's raw cleaned frames, so J-a is labelled **"Principle 3, weak form (shared coordinates)"**.

**`omission.stings` in J-a (placement only).** His event rows are written with their lived shares, zeros included. A predicted change that does not come therefore moves the written state by construction, through the event rows' innovations. The feature rows in every coupling arm do the same. So in J-a, non-arrival is **"written, not separable"**. The `nonarrival` sub-row's "not written" stance is **not representable** in J-a. Masking event rows on bins with n = 0 would make a write weight read its own target, against G1, and is not offered. EK3's hosted relabelling (feature rows) applies here unchanged. Nothing is decided.

**Count.** 422 tokens with (xe) written out: +2.2 % against EJ2 written the same way. It adds no line.

---

## 4. Principle 3: one fidelity rule, with no loss demotion (CCEJ3 ruling 6)

### 4.1 The arms

- `regressor` ∈ {projection, inverse, marks}. `marks` is J-a, its own setting.
- ▲ `ctx_other` ∈ {raw, inverse}, EK4's definition shared. **It has no default: the configuration raises if it is unset.**
  - At `inverse`, `build_x` replaces his raw frame block by R(y•) = (q̃•, ẑ•) and his validity bits.
  - **His rows' innovations are removed from `build_x`.** EJ2's context read the previous bin-0 innovation of all 130 rows, and his rows' innovation is a function of his raw features.
  - κ_t (turn one-hots built from both voices' activity) is zeroed, a labelled cost.
  - Test `p3.ctx_inverse_coupling`: every context, rate, evidence head and the regressor has exactly zero derivative in y• except through R.
- **Strong form:** `regressor = inverse` ∧ `ctx_other = inverse`. **Weak forms:** `projection` (shared coordinates), and `inverse` with `ctx_other = raw` (inverse-regressed, not inverse-only).

### 4.2 One rule for every Principle-3 arm (the same text as EK4 and EK6)

1. Principle 3 is decided (brief.md); it is not an operator row. The coupling's Principle-3 arm is the **strong form, by fidelity**.
2. The weak forms are **reported beside it with their price**: ΔL_pred at 2–30 s, paired by stream, at every level and cell, with seeds as booked.
3. **Neither is adopted or demoted by loss**, and neither enters Rule A. EJ2's rule ("the inverse is the regressor if within the MDD, otherwise the projection stays main") is **withdrawn**.
4. The cross-family slice scores both.
5. **Implementation conditions are not loss:**
   - if the BodyMap pre-fit fails its alive condition (K_eff < 2 after the re-seed loop), the strong form is reported **"not implemented (collapsed)"**, never "worse";
   - its repair (ψ schedule, re-seed) runs before any full run is booked.

### 4.3 Route shares (evaluation only; removal passes on recorded data; registry D-rows as EK4's)

On evaluation streams his channels are set absent one route at a time, and the rise in NLL on her rows and on his rows is measured:
- (i) the regressor route (his block of x);
- (ii) the context route (his block of `build_x`, his innovations, κ_t);
- (iii) **the target-write route** (π = 0 on his groups, which is K4 reading (i)'s operation);
- (iv) all three.

s_reg, s_ctx and s_write are each Δ/Δ(iv), with the interaction remainder. At the strong form s_ctx = 0 by construction.

**Label (new, said plainly):**
- In the coupling, unlike EJ4, his rows' **targets are also written** into Γ's his rows: a Kalman write is a prediction-error update.
- So even at the strong form, his raw features reach the state as prediction errors of his rows. They never reach it as regressor or context.
- s_write measures how much of the forecast runs through that route.
- A stricter scope (his rows written in reading space) is not offered: his rows must forecast his recorded features, which the harness scores.

---

## 5. Data, objective, and why the state carries what the Principles ask

### 5.1 Data and input validity

- **Data:** the Seamless Interaction train split, through training/data/loader.py's features as harness v10 serves them:
  - both persons' 65 live channels at 100 ms: `face_bs` 52; `head_deg` 3; `voice` 9 in `VOICE_COLS` order; `stt_word_emits` as log(1 + ·);
  - `face_present`;
  - lives of 4–40 chained interactions; the harness's gap law;
  - L = 600, B = 64 (48 by the memory rule); the curriculum; `eval_disjoint` for the final evaluation.
- **Input validity.** Every consumer reads (f, v) from v6's single `build_channels`, before any filter, projection, reading, bin mean, event head or fp64 cast. This includes F_α, R, `lived`, the frozen event head and the trackers. The cases:
  - `f0_st` is NaN when unvoiced: f0's group is invalid on that frame, and the other voice columns are not;
  - the whole `voice[:, 1:]` block is NaN where the stream is missing;
  - `face_bs` and `head_deg` are **zeros, not NaN**, where no face is present. They are invalid by `face_present`, never observations (`data.face_zero_is_invalid`);
  - words are always valid.

  `where` comes before `.double()` on both fp64 paths (`data.nan_free` extended to them; CCEJ2 K6). The marks are ε × presence from the cleaned input (`ej3.nan_window`). Tests: `coupling.nan_filters`; `data.nan_free` (the same stream with NaN replaced by any finite value gives bit-identical states and gradients).

### 5.2 Objective

- **L = the harness's L_total, unchanged:**
  - the NLL of both persons' futures at the H1 path over τ ∈ (0, 60] s (primary L_pred at 2–30 s, unclipped targets);
  - β_VIB·KL; the harness's terms;
  - K4 shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
- **Plus α_s·L_pair** under `regressor = inverse` or `ctx_other = inverse`, with BodyMap joint only. Under `body_map = frozen`, L_pair runs once in the pre-fit and not in the coupling run.
- **Plus λ_EV·L_EV** on J-a's event rows, with λ_EV ∈ {0.3, 1, 3} chosen at the gate by EJ3's rule: the best timing NLL among values whose L_pred is within one seed SD of λ_EV = 0's. That is engineering, not an operator row.
- **No term rewards his expressions.**
  - His future is a quantity to predict, at the same weight as hers.
  - L_pair reads frames in her seat only. L_EV is a likelihood of both people's change records: −Λ charges every expected change that did not come, so it is maximised by calibrated prediction, never by more or fewer changes of his.
  - No coupling quantity, certainty, direction or timing slope is a loss target.
  - Nothing scores her acts.
- **Why this makes the state carry coupling, learned, not derived.**
  - The only path from this pair's earlier history to a forecast now, beyond the context's window, is (Γ, Σ).
  - The likelihood pays Γ to hold this pair's own slopes where Γ_0 predicts worse, and pays each group's Σ for calibration, because each row's variance is ω_r(1 + xᵀΣ_{g(r)}x).
  - ▲ With `writers = each`, Σ is calibrated in every direction the closing moments span, not only along their mean.
  - Every choice that decides behaviour is trained end to end through (1)–(3) within chunks: P or P_R, the lag constants, Γ_0, Σ_0, the rates, the evidence and the read. The body map is learned from her seat's frames; the event head from EK3's objective. The Kalman step is a stated primitive of the write.
  - No coupling law (phase, oscillator, antisymmetry, lag, sign, tempo) is set by hand.

### 5.3 Across gaps: what is learned, and the synthetic gap law (labelled)

- **The mechanism over a gap.** A gap is one step:
  - (Γ, Σ) relax by the pull (sf), or Σ inflates by 2rΔtΣ_0 (rw), or a = σ(b_gap) (`blind`);
  - the filters' sums decay by α^Δt, so F_α fades to the population mean;
  - no write happens on the gap step.
- **The synthetic gap law (labelled, binding; CCEJ2 K1).** Training gaps are drawn by the harness (0 with p = 0.1, else log-uniform from 10 s to 1 day), independently of the recordings, which carry no recording dates.
  - The data can score only **whether** carrying (Γ, Σ) into the next interaction helps, never **how** retention should depend on elapsed time.
  - So the Δt-shape of every quantity across gaps is **set by construction; only the carry is scored**. That covers sf's a(Δt), rw's 2rΔt windup, F_α's α^Δt, the stash's ageing and the floor's half-lives.
  - **`gap_carry = blind`** (a learned constant retention per gap step) is the baseline. If Rule A finds the clocked form no better, the clocked form may still run (it is the specified form), but no report may call its Δt-shape learned.
- **What persists beyond a minute** is the initialisation, plus the floor, plus ≤ 60–120 s of pre-gap credit from gaps inside a chunk (≈ 1 chunk in 4). The L = 1,200 long run is decisive for any claim about older content.
- Logs: the gap-chunk gradient share per rate head and for b_gap; the carry metric per gap decade (reset against carried); Σ's trace per group after gaps.

### 5.4 The lean arm's calibration rule, per group (fixed before any run)

`cov_per = person` is **eligible for Rule A only if it passes this rule on the gate's held-out streams.**
- **Measure:**
  - for each write group g (10, or 12 under J-a), each K4 reading cell (D172, (i), (ii), (iii)-kept, (iii)-excluded) and each singular-evening level;
  - c_g = mean z² over g's valid rows, z = (y − μ)/σ from (3), on horizons 2–30 s;
  - computed twice: on all frames, and on the quintile of frames with the highest masked share.
- **Pass:** for every powered cell (≥ 10⁴ valid row-frames), c_g^lean ∈ [0.8, 1.25] on both frame sets. **Exception, labelled:** where the main arm's own c_g^main lies outside the band, the lean arm passes that cell if |log c_g^lean| ≤ |log c_g^main| + log 1.1. Its departure then cannot be the person projection's.
- **Unpowered cells** are reported "unpowered" and count neither way.
- **Why per reading:** under strict K4 readings his covered groups go unwritten. That is exactly where the person projection over-shrinks (identity 3). A rule at D172 alone would tilt the choice toward D172 (the lean CCEJ3 found in Rule A).
- **If it fails,** the lean arm is reported "ineligible (calibration)" and stays a reported arm. `cov_per = group` runs without a Rule A contest. The lean set's contingency (§8) prices that case.
- On the home card, CCEJ2's cut rule (κ̂_coupling > 2.5 moves `group` to the second wave) applies only to an **eligible** lean arm. An ineligible lean arm cannot become the home main arm.

---

## 6. What it learns that EH1–EH5, EJ3 and EJ4 cannot, and what it cannot

EJ2's claims (1)–(7) hold:
- a lived, signed, partner-specific slope;
- partialled influence through the joint certainty;
- direction as two written blocks;
- a lead–lag profile with certainty;
- exact change across gaps;
- certainty per observed channel class;
- slopes between her body's readings of both people.

Two are new:
- **(8) Exact posterior over concurrent moments.** When several moments close together, the certainty narrows in every direction they span and their order is irrelevant at every level. No other coupling or map entrant writes concurrent moments order-free under a cap.
- **(9) Timing coupling with certainty (J-a).** A lived, exactly Bayesian, mean-reverting cross-excitation matrix of learned changes between two people. EJ3 has cross-excitation without certainty and without a per-pair slope; EJ2 has slopes of features, not of change timing. CCEJ1 listed this as "what no entrant represents yet".

**What it cannot.**
- Given the state, forecasts are linear in x.
- It has no exact recall of one moment, and no causes, discounted futures, changeability or depth.
- Coexisting phase attractors appear only as switching of Γ.
- Power-law retention is not representable (coupling × chain is refused).
- J-a has no waiting-time law within a bin.
- ▲ Under rw, a long absence makes the next write overwrite the excited directions (§6.2).

### 6.1 Ablation predictions (Principle 5; stated, not tested)

- `pooled` against `each`: the read's calibration departs most on bins and steps with several closing moments of different regressors (the logged spread). L_pred changes little on average.
- `regressor = inverse` against `projection` (both at `ctx_other` = their own form): EJ2's prediction is kept (smaller differences on her face rows; larger on his rows where his frames fall outside her repertoire, read from the logged residual).
- Strong form against `inverse` + `ctx_other = raw`: s_ctx moves to s_reg and s_write. The price is largest in the first seconds after his turn onsets, where κ_t helped. This is stated as a prediction about a removed input, not a named behaviour.
- `gap_carry = blind` against `clocked`: indistinguishable within the training gap range is the prediction **if** the synthetic law is the binding limit. A clocked advantage would show only through the carry it scores.
- J-a against main: J-a is better on event rows' L_EV and worse on feature rows' L_pred at 0.1–2 s (it lacks fine feature lags). Its partner block on event rows beats segment-shuffled surrogates more often than the main arm's direction quantity.

### 6.2 rw's windup, labelled (CCEJ3 EJ2-m4)

Under `pull_form = rw`, Σ̄ = Σ + 2rΔt·Σ_0 grows linearly in elapsed time in every direction that no writer excites. After one day at r = 1/120 s, Σ̄ ⊇ Σ + 1,440·Σ_0, so the first write after a long absence nearly overwrites the excited directions.
- **Placement fact, beside `own.time`:** this is an absence-driven plasticity (what an absence does to her), not a bound on one moment, so it sits at `own.time`'s ground, not the floor's.
- Its Δt-shape is set by construction (§5.3).
- rw stays under Rule A with cells per gap decade.
- Nothing is decided.

---

## 7. Forward pass, training, tests, comparison

### 7.1 Forward pass (the step in 23 lines, plus the 8-line `feed` helper)

B streams; persons absolute (0 her, 1 him); 7 bins; R rows (130; J-a 146); n regressor width (129; J-a 65); NG groups (10 main, 2 lean, 12 J-a); J ≤ 4 writers; seats r: 0 her, 1 her run of him. The partner stash runs in the driver between compiled segments (§9.16), never inside this step.

```python
def ek2_step(inp, sch, st, W, cfg):                                   # pure; v6 Second protocol, second = coupling
    st = tree_where(inp.reset, W.birth_state(), st)                   # a life's birth ONLY; no partner logic in the compiled step
    Gam, Sp, flt, ring, trk, rl = st                                  # Γ [B,7,R,n] f32; Σ packed [B,7,NG,n(n+1)/2] f64; flt (n,d)
    u = inp.u; lv = cfg.level(u); dt = cfg.absence_clock(inp.dt, inp.gap, u)
    with autocast('cuda', enabled=False):                             # state arithmetic outside bf16 (fp32 Γ, fp64 Σ)
        w1, w2 = W.decay_incr(rl, dt, inp.gap, cfg, u)                # 1−a = −expm1(−Δt r) f32, 1−a² f64; gap_carry=blind: σ(b_gap) on gaps
        Gb = Gam - (w1 * cfg.pull_means(u))[..., None, None] * (Gam - W.G0)   # Γ̄ (increment form); pull off: w1 → 0 on means
        Sb = W.pull_cov(unpack(Sp), w2, dt, cfg)                      # Σ̄: sf | rw | info (diagonal, test only)
        rec = ring.gather(sch.pos)                                    # closing moments of each bin, J ≤ C_max
        X, pib, Y, m = W.writers(rec, W.closing_heads(rec, cfg, u), lived(sch, cfg, u), cfg)   # X [B,7,J,n]; pib [B,7,J]; Y, m [B,7,J,R]
        e = Y - einsum('bhrn,bhjn->bhjr', Gb, X)                      # innovations against Γ̄, before any writer acts
        SX = einsum('bhgnk,bhjk->bhgjn', Sb, X.double()); lev = (SX * X.double()[:, :, None]).sum(-1)   # Σ̄x̃_j, leverage per group, writer
        pr = m * W.sing.evidence(pib, e, lev, W.omega, W.grp, lv, trk, cfg, u)   # π per row and writer; ς per group and writer (learned)
        Yh = (Y - e) + W.sing.cap(e, pr, lev, W.omega, W.grp, lv, cfg, u)       # pseudo-targets: H_ℓ against (Γ̄, Σ̄); identity at off/learned
        Gam, Sig = CouplingStep.apply(Gb, Sb, X, Yh, pr, W.grp, cfg.cov_per)    # (1)-(2): J rank-1 safe steps = the block (4′); packed-Σ backward
        flt = W.filters(flt, W.feed(inp, cfg, u), dt)                 # F_α on (ū,v) | (ẑ,w) from reading() detached | (ε,p) frozen head
        x = W.regressor(flt, cfg, u)                                  # [B,n] = [1; P F(·°); P F(·•)]; strict K4: x_w with his covered groups out
    hd = W.heads(W.mlp(LN(W.build_x(inp, Gam, x, e, cfg, u))))        # ctx_other: his raw block | R(y•) (+ his innovations out, κ_t zeroed)
    ring = ring.append(sch.head, x=x, ctx=hd.c16, flag=inp.flag, tag=inp.tag)
    with autocast('cuda', enabled=False):
        q = W.quad(Sig, x)                                            # x°Σ°°x°, x•Σ••x•, xΣx per group
        reads = [W.read(perm(r, W.blocks(Gam, x)), q, W.omega, W.grp, hd.c[:, r], inp.tau_emb) for r in (0, 1)]   # line (3)
    trk = trk.update(W.stats(e, lev, W.omega, m, W.grp), u); rl = W.rate_head(hd)   # no grad after the write; rates for t + 1
    return reads, (Gam, pack(Sig), flt, ring, trk, rl)

def feed(inp, cfg, u):                                                # what F_α filters, per person: (values, validity)
    f, v = inp.frames.clean, inp.valid.chan                           # from build_channels; never recomputed
    if cfg.regressor == 'projection': return f, v                     # P after the ratio
    if cfg.regressor == 'marks': return W.mark_head_frozen(f, v), inp.valid.pres     # [B,2,8], [B,2,1]
    v = tree_where(cfg.strict(u), W.k4_cover(v), v)                   # his covered groups out of his reading
    q, z = reading(f, v, rho='square')                                # shared BodyMap, detached (reading_grad = pair_only)
    return z, ((W.varpi * v).sum(-1) / W.varpi.sum())[..., None]      # ẑ [B,2,32], w [B,2,1]; P_R after the ratio
```

`CouplingStep` is one `torch.autograd.Function`, CCEJ2 K3 extended to rank J.
- **Forward:** J sequential rank-1 safe steps on the pseudo-targets, in fp64 for Σ and fp32 for Γ. In the lean arm, Σ's step uses the group-mean evidence Π̄.
- **Saved:** packed Σ̄, X (J × n per bin), the pseudo-targets, π.
- **Backward:** recomputes Σ̄x̃_j and the leverages stage by stage.
- Test `coupling.saved_bytes`: saved bytes per step ≤ 1.1 × (packed Σ̄ + J·n·8 B) per bin and group.

### 7.2 Training

- AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0.
- bf16 autocast for the MLP and heads only.
- One epoch (10⁸ stream-steps) with the harness's second-epoch trigger. L = 600 with state carried and detached.
- The memory rule as v6 (reserved memory; B = 48 fallback).
- K4 readings are drawn at shares (0.4, 0.2, 0.4) on the schedule harness v10 sets (CCEE3's ruling against confining the strict readings to the last 20 %).
- Operator rows are drawn per stream from `OperatorRows`.
- **Initialisation:**
  - Γ_0 = 0 except the actor intercept at the population bin means; Σ_0 = 0.1·I; rate bias at a half-life of ≈ 2 min; b_gap at the same half-life's retention at the median gap;
  - P from the leading 16 principal directions of the cleaned, standardised channels; P_R from those of ẑ on her frames;
  - BodyMap from the pre-fit (§2).

### 7.3 Unit tests (synthetic tensors; nothing trains until all pass)

**Kept from EJ2:** `coupling.group_kalman`, `masked_coverage`, `ei3_equal_masks`, `gap_exact`, `pd`, `nan_filters`, `autocast`, `reset_birth_only`, `stash_aging`, `g1.coupling`, `swap`, `nest.eh1c_slot_j1`, `nest.eh1c_slot_j2_onehot`, `inverse.k4_mask`, `inverse.alive`, `k4.coupling` per reading, `rows.u`, `floor.levels`, `pull.off`, `carry.reset_pass`, `compiled.eager`, `mem.phase0`.

**▲ New:**
- `coupling.writers_block` (sequential on pseudo-targets = block, fp64, 10⁻¹²);
- `coupling.writers_perm` and `coupling.j1_order_free` (any permutation of writers, every level, 10⁻¹²);
- `coupling.ej2_pooled` (`writers = pooled` equals EJ2's lines and v6's hosted lines bit for bit);
- `coupling.pool_spread` (the logged ratio, §7.4);
- `coupling.saved_bytes`;
- `num.slow_decay_semigroup` on the coupling's pull (increment form);
- `coupling.gap_blind` (the blind form ignores Δt on gap steps; the floor still bounds it);
- `reading.grad_isolated`, `reading.shared`, `guard.reading_callers`;
- `p3.ctx_inverse_coupling`;
- `coupling.x_shape`;
- `ja.static_hawkes`, `ja.event_share` (the share target is unbiased and the evidence ∝ N), `ja.frozen_head` (zero gradient into the head under `frozen`), `ja.nograd_target`;
- `coupling.stash_ring` (§9.16);
- `data.face_zero_is_invalid` and `data.nan_free` on the fp64 paths.

### 7.4 What is compared, and how arms are chosen

- **External comparators** at 1.02 M learned parameters, same harness and seeds:
  - EH1-C/slot, store off, J = 2 (CCEI1's ruled comparator);
  - EH1-C, store off;
  - the harness's GRU and Mamba-2.

  These are v6's booked runs and add nothing here. **For J-a:** EK3's hosted `events = channels` (EH1's map with event rows) and EK3 standalone, on the same frozen head.
- **Width separated:** each arm also runs at EH1's MLP width (0.70 M projection, 0.94 M inverse including BodyMap, 0.68 M J-a).
- **State reported, not matched:** main ×3.0 EH1-C's state numbers; lean ×1.0; J-a ×0.6.
- **`writers`, decided by exactness, not loss (CCEJ1 m1's repair).**
  - The gate's main run (`each`) also computes the pooled update on the logging sub-batch at multi-close steps.
  - It logs ρ_w = ‖Σ_each − Σ_pooled‖_F / ‖Σ̄ − Σ_each‖_F, and the same ratio for Γ.
  - **If the 95th percentile of ρ_w < 0.05 on both, `pooled` is labelled "exact to the logged spread" and runs in its place (cheaper). Otherwise `each` runs.**
  - The rule is fixed now. It is a measured approximation error of the stated model, so it is neither Rule A nor an operator row.
- **By Rule A** (cells across levels, K4 readings, floor levels, (pull, floor) cells and keep criteria; three seeds where booked; null at every powered cell keeps the labelled simpler arm; with EK6's K4 flip check):
  - `cov` {full, diagonal};
  - `cov_per` {group, person}, the latter only if eligible (§5.4);
  - `lag_basis` {real, rotating};
  - `pull_form` {sf, rw}, with cells per gap decade;
  - `key` {regressor, simplex} (the nesting direction);
  - ▲ `gap_carry` {clocked, blind} (CCEJ2 K1).
- **By fidelity, never loss:** `regressor` {projection, inverse} and `ctx_other` {raw, inverse} (§4).
- **By implementation condition:** `body_map` frozen (main) against joint (equivalence reported).
- **Reported, never adopted:** `aux_coupling`, `rate_input = masked`, `record_ctx`, `mark_grad = forecast_only` (J-a), `inverse_grad = both` (diagnostic only; it breaks `pair_only` and so never shares the map).
- **Test only:** `cov_per = bin`, `pull_form = info`.
- **J-a** is its own setting. It is compared with EK3's two timing forms on the frozen head (timing NLL at EH1's bins) and with this file's main arm (L_pred). Nothing is chosen between settings here. That is the operator's set.

---

## 8. Shapes, parameters, cost, memory, budget

### 8.1 State per stream

| Object | Shape | Type | Numbers |
|---|---|---|---|
| Γ | [7, 130, 129]; J-a [7, 146, 65] | fp32 | 117,390; 66,430 |
| Σ main (10 groups) | [7, 10, 8,385] packed | fp64 | 586,950 (4.70 MB) |
| Σ lean (2) | [7, 2, 8,385] | fp64 | 117,390 |
| Σ J-a (12 groups, n = 65) | [7, 12, 2,145] | fp64 | 180,180 (1.44 MB) |
| filters (n, d) | projection [2, 4, 65] × 2; inverse [2, 4, 32] + [2, 4]; marks [2, 4, 8] + [2, 4] | fp32 | 1,040; 264; 72 |
| rate logits for t + 1 | [7] | fp32 | 7 |
| ring field x at birth | [L_seg, 129]; J-a [L_seg, 65] | fp32 | as v6 |
| partner stash (only under `per`, host memory, no gradient) | per seen partner (Γ, Σ, rate logits, time) | — | 5.2 MB main, 1.4 MB lean |

### 8.2 Parameters

| Group | Count |
|---|---|
| context MLP (562 → w → 512) at w = 576 | ≈ 0.62 M |
| P (projection) 16 × 65 | 1,040 |
| ▲ BodyMap (inverse or `ctx_other = inverse`): G_k 16 × (32·128 + 128 + 128·65 + 65) ≈ 201.7 k; Ẽ_k 16 × 32 × 65 = 33.3 k; σ²_k 1,040; ϖ 65; log π 16; z₀, κ₀ 64; ψ 1 | **≈ 236 k** (pre-fit, frozen in the coupling run under `body_map = frozen`) |
| ▲ P_R 16 × 32 | 512 |
| Γ_0 swap-tied; J-a 7 × 146 × 65 / 2 | ≈ 58.7 k; J-a ≈ 33.2 k |
| Σ_0 = diag + rank 8; J-a | ≈ 1.2 k; 585 |
| ω; J-a | 910; 1,022 |
| rate and evidence heads, ▲ b_gap 7 | ≈ 7.2 k |
| Π, L | ≈ 6.3 k + 8G; 4.6 k |
| frozen event head (J-a; EK3's, not trained here) | 4.4 k |
| **Totals at w = 576** | projection **≈ 0.70 M**; inverse **≈ 0.94 M** (0.70 M trained in the run); J-a **≈ 0.68 M** |
| **Equal-parameter settings (1.02 M, BodyMap counted)** | projection w ≈ 870; inverse w ≈ 650; J-a w ≈ 890 |

### 8.3 Cost per frame (live, B = 1, multiply-adds)

| Item | main (group, each) | lean (person) | J-a (12 groups, n = 65) |
|---|---|---|---|
| MLP and heads | 1.0–1.3 M | same | same |
| pulls | 0.12 M + 1.16 M fp64 | 0.12 M + 0.23 M fp64 | 0.07 M + 0.36 M fp64 |
| writes, per writer (× J̄ closing writers, J̄ ∈ [1, 4]) | 0.12 M + 2.3 M fp64 | 0.12 M + 0.47 M fp64 | 0.07 M + 0.7 M fp64 |
| read: Γx, block parts, quadratic forms | 0.06 M + 1.2 M fp64 | 0.06 M + 0.23 M fp64 | 0.03 M + 0.36 M fp64 |
| filters; reading R (both persons) | 2 k; ≈ 0.07 M | same | 1 k; event head 0.03 M |
| **Total** | **≈ 6.0–6.3 M at J̄ = 1; ≈ 8.3–8.6 M at J̄ = 2** | ≈ 2.3–2.8 M | ≈ 2.3–3.0 M |

No matrix inverse; the J × J solve is never formed (identity 4′). **Live on the Mac:** there is no fp64 on Apple's GPU, so Σ runs on the CPU: ≈ 47–70 M fp64 FLOP/s at 10 Hz in the main arm, ≈ 10 M lean, ≈ 15 M J-a.

### 8.4 Memory at B = 64 (my arithmetic from shapes, not measured)

- **Main (group, each):**
  - With `CouplingStep`'s packed-Σ backward (CCEJ2 K3), two-level 100/10: **≈ 16.6–19.6 GiB allocated**. That is CCEJ2's 16.4–19.2, plus X and pseudo-targets per bin and step (≈ 0.1 GB), plus R's activations under `ctx_other = inverse` without the pre-fit's generator (< 0.1 GB).
  - That is ≈ 17.5–22.5 GiB reserved. **On the home card, expect B = 48** (≈ 13–16 GiB), as CCEJ2 stated for EJ2.
  - Long run (L = 1,200), two-level 100/10 at B = 48: ≈ 16–20 GiB.
- **Lean (person):** single-level every 25: ≈ 9.5–12.5 GB.
- **J-a:** ≈ 8–11 GB (Σ per boundary ≈ 92 MB at B = 64).
- **BodyMap pre-fit:** ≈ 3–5 GB (16 generators, her frames only).
- **Stash:** host memory, only under `per`.

### 8.5 GPU-hours, data-centre class (A100-80G) and the 24-GB home card

- **Factors:** κ = 1.3–2.0 (central 1.6) for every arm whose step is not fp64-dominated. For the main (group) arm, ×1.5–2.5 for fp64 on consumer cards, × 1.15 for B = 48 (CCEJ2): **1.7–2.9 (central 2.3)**.
- Phase 0 replaces every factor by the measured κ̂_type, timed on the real iterator with the session cache warm and both fp64 paths live (CCEJ2 K7: `perf.card_timing`, `perf.fp64_latency`).
- Per full run (data-centre):

  | Run | Range | Central |
  |---|---|---|
  | main, group · each · inverse (frozen map) | 4.2–9.6 | 6.5 |
  | lean, person · writers as main · inverse | 3.1–6.2 | 4.4 |
  | lean projection | 2.8–5.5 | 4.0 |
  | diagonal | 2.4–4.2 | 3.3 |
  | static | 2.0–3.5 | 2.75 |
  | blind | 3.1–6.2 | 4.4 |
  | J-a | 2.6–4.4 | 3.5 |

**Full set**

| Block | Runs | Data-centre GPU-h | Home 24-GB card |
|---|---|---|---|
| Phase 0 | every test; κ̂ per run type on the real iterator; `mem.phase0`; `coupling.saved_bytes` | 0.6–1.0 | 0.8–2.0 |
| BodyMap pre-fit (once per programme; **shared with EK4 if both run, booked once**) | L_pair on her-seat frames with the collapse guards; alive check | 1.0–2.0 | 1.3–4.0 |
| Frozen event head for J-a (only if EK3's head is not in the programme) | EK3's standalone recipe at gate scale | 0.5–1.0 | 0.7–2.0 |
| Gate (≈ 10 % runs, 1 seed), 15 runs | main (each, with the pooled-spread log); pooled; lean (calibration rule); diagonal; J1 simplex (order-free); static; rotating; rw; projection; `ctx_other = raw`; blind; J-a (λ_EV pick); `body_map = joint`; reported arms (`aux_coupling`, `rate_input`, `record_ctx`) | 5–9 | 6.5–22.5 |
| Full, 1 epoch | strong main ×3; lean strong ×3 (if eligible); lean projection ×2 (weak-form price); lean inverse + `ctx_other = raw` ×1; diagonal ×1; static ×1; blind ×1; J-a ×1 | 40.7–82.8 (central 59) | ≈ 64–192 |
| Long run | strong main, L = 1,200 | 1.4–3.0 | 2.4–8.7 |
| Evaluation | every level, K4 cell, keep cell, floor level, (pull, floor) cells; calibration per group; route shares (4 removal passes); carry per gap decade; surrogates; J-a's timing NLL beside EK3's | 1.8–3.4 | 2.3–6.8 |
| **Full set** | | **≈ 51–102, central ≈ 74** | **≈ 78–238, central ≈ 136 (≈ 5.7 days)** |

**Lean set** (the critics' pick; booked so that the strong form, the weak form's price, the blind baseline and J-a's gate all appear)

| Block | Runs | Data-centre GPU-h | Home card |
|---|---|---|---|
| Phase 0, BodyMap pre-fit | as above | 1.6–3.0 | 2.1–6.0 |
| Gate, 8 runs | strong main; lean strong; projection; diagonal; J1; static; blind; J-a | 2.3–4.7 | 3.3–10.5 |
| Full | lean strong ×3; lean projection ×1; static ×1; blind ×1 | 17.2–33.8 (central 24.4) | 22–68 |
| Evaluation | as above, lean arms | 1.0–2.0 | 1.3–4.0 |
| **Lean set** | | **≈ 22–44, central ≈ 31** | **≈ 29–89, central ≈ 50 (≈ 2.1 days)** |
| Contingency if the lean arm is ineligible (§5.4): strong main ×2 replaces lean strong ×3 | | +0 to +6 | +4 to +18 |

**Against EJ2** (full 40–71, central 56; lean 17–30, central 23; data-centre), with CCEJ2's re-price (56) taken as the base:
- the full set grows by ≈ 18 central: `each`'s extra downdates, the blind run, J-a's run and gate, the `ctx_other` arm and the route passes;
- the lean set grows by ≈ 8: the blind baseline (CCEJ2 K1 binds every family), the pre-fit and J-a's gate;
- if the pooled-spread rule labels `pooled` exact, the main arm falls back to EJ2's cost (≈ −4 central on the full set).

---

## 9. Hosting on v6, and the standing checklist (row by row)

**Placement.** Hosted on code base v6 (EK1, written in parallel) as `second = coupling`, `key ∈ {regressor, simplex}`, `target = lived`, `rows = bins`, behind the `Second` protocol.
- v6 hosts EJ2's ten-group lines as written with the packed-Σ backward. Those are this file's `writers = pooled` corner, bit for bit (identity 5).
- **Interface deltas this file asks of v6.** The owner's file governs (CCEJ1 EJ1-m3), and v6's own lines are unchanged.
  1. `Second.write` takes writers [B, 7, J, n], pseudo-targets and π per writer, and `CouplingStep` is generalised to rank J.
  2. `harness/reading.py` with `BodyMap` and `reading()` (§2), shared with EK4's `key = inverse`.
  3. `Layout` lets the coupling carry 16 event rows and 12 groups under J-a, using EK3's frozen `events.py` head.
  4. The driver performs the partner stash between compiled segments (row 16).
  5. `gap_carry` is a flag of the pull.
- **Fallback:** if v6 freezes before (1) lands, `writers = pooled` runs on v6 unchanged, and `each` waits as a pending interface item. Nothing else depends on it.

1. **Constants:** τ_max = 60 s; one epoch; the curriculum; the gap law (synthetic, labelled, §5.3).
2. **u map (40 slots, unchanged):** `self_write`, `k4_write` ×4, `k4_words_input`, the K4 one-hot, `k4_scope`, `k4_evidence`, 1/ℓ and the learned bit, keep on / level / budget / criterion, `keep.decay`, the floor bit and log-rate code, `keep_vs_floor`, the pull-off bit. **Not implemented (zeros, reported):** hold, both keep sub-rows, `cause_birth`, the store slots. `ctx_other`, `regressor`, `writers`, `gap_carry` and `body_map` are architecture flags, one value per run, not u slots.
3. **The singular evening, dilute side, at every level.**
   - **Off:** no bound; π from birth contexts and masks only.
   - **Learned:** ς_{g,j} Student-t on the group-pooled z̄², formed against (Γ̄, Σ̄) per writer.
   - **Dilute ℓ ∈ {8, 4, 2}:** H_ℓ caps each writer's innovation at ℓ predictive SDs before any write (pseudo-targets), with targets clipped at ±2ℓ by the harness.
   - ▲ **Order-free at every level** (identity 4′).
   - In the inverse arm the reading R takes the squared form at every level, so no network input depends on the level through the regressor.
4. **G1:** every per-moment weight (π^base, and through it the gain) is read from the moment's stored birth contexts; masks are validity and operator rows. **H1:** a is decided at t − 1. The rate-response log runs at every level. Under `ctx_other = inverse` the context carries her rows' previous innovation only. `rate_input = masked` is reported.
5. **G2:** no content-selecting gate. R's responsibilities select modules by fit; no level overrides them; they gate no write. The frozen event head's marks are regressor values, not write gates (`writer_times = events` is not used here).
6. **`keep_singular` and the keep criterion:** EJ2's own criterion |z̄| per bin and the common criterion z̄²; levels {99th, 99.9th, 99.99th}. ▲ A kept moment is one writer of the block with evidence n·π_j and an **uncapped** pseudo-target (its raw target), while the others take the drawn level. That is order-free, and at ℓ = off it equals EJ2's "kept first" (Bayes commutes). At dilute levels the other writers' caps refer to Γ̄ rather than the post-keep Γ (labelled). `keep.decay`: ages is the operation's own law; exempt is not implemented. Every keep cell other than "ages" is labelled "not comparable in EK2".
7. **G5:**
   - At off, a larger innovation moves Γ proportionally and lasts as long as anything else written then.
   - Σ shrinks by an amount independent of the innovation's size; a regressor excursion is high-leverage.
   - A masked group: no movement and no certainty gain.
   - Learned: extreme moments count less, per group and writer. Dilute: capped at ℓ. Keep: n confirmations aging at a.
   - J-a: a larger burst of marks moves the timing slopes proportionally.
8. **`seek.forecast` and every route to the forecast handle.** No act is scored, ranked or chosen. Each route is private, has a named guard test, and is labelled **"encodes no act path; broader than off; not the record's direct-effect form"**:
   - **R7:** the read at a counterfactual her-block x^∘ through Γ^• on his rows (`guard.coupling_r7`);
   - **R7-d:** the logged direction quantity, computed on evaluation and logging streams only (`guard.coupling_direction`);
   - **R7-i:** his forecast differentiated through R to a frame of hers, or BodyMap's G_k evaluated at a counterfactual point to choose a frame of hers (`guard.reading_callers`: no public function takes a frame, latent or act of hers and returns his forecast; autograd from any read to `frames` is blocked outside the loss by an import lint and a probe-loss test);
   - ▲ **R7-e (new, J-a):** the read of his event rows at a substituted her mark history, "how his timing would follow a change of hers" (`guard.ja_marks`: the frozen head and F_α's mark input are private, and no function accepts a substituted ε°);
   - ▲ **R7-s (new, the shared map):** the frozen BodyMap is one object for several callers, and the guard covers every caller in v6, EK4's included (`guard.reading_callers`).

   Handle row: "R7, R7-d, R7-i, R7-e, R7-s in coupling; sit at `seek.forecast` / L27; not proposed, not wired." The record's narrower "off" is not computable here. EK6 is asked to register R7-e and R7-s.
9. **Permanence floor {none, 1 per week, 1 per day, 1 per hour}, none chosen.** r_min bounds the rate. Under `gap_carry = blind`, the floor still bounds a ≤ e^{−r_minΔt}, the only Δt-dependence left there (labelled). Half-lives, and one-month and one-year retentions, are as in EJ2. These levels span the training gap law; a slower one is indistinguishable from none in training. Stashed states age under the same floor.
10. **The prior pull on means:** built in. Its "off" (a ≡ 1 on Γ) is drawable here; the (pull off, floor none) cell is drawable; "pull off with floor > 0" raises. Untrained cells are labelled untrained. The joint (pull, floor) row is neutral and nothing is chosen.
11. **Erasing or overlaying:** a later contradiction revises Γ in place at the group's Kalman gain, which is erase only. Overlay is not representable (labelled). `cause_birth`, `write_depth`: no place.
12. **K4, its readings and shares:** `self_write` and `k4_write` per group are drawn {0, ½, 1} at (0.4, 0.2, 0.4).
    - Masks live in the evidence per group and writer, so each reading's write is exact for the rows it writes.
    - **(i):** π = 0 on his covered groups; his channels still in the regressor (conditioning).
    - **(ii):** x_w and c_w; under the inverse arm his covered groups are out of v• before R.
    - **(iii)-kept and (iii)-excluded:** both drawn and labelled; neither chosen.
    - Word clause at factor 1 under both recorded readings; factor 0 is the broader third reading, labelled broader.
    - J-a: his marks are computed from his cleaned frame with his covered groups zeroed in the event head's input under strict readings (x_w), and his event rows' π = 0 under (i).
    - The calibration rule runs per reading (§5.4). No reading is chosen.
13. **ϑ_N:** no generator of her own acts. BodyMap generates her features, not acts, and is read as a coordinate system. **No effect.**
14. **`own.time`:** the absence clock reaches the pull, the filters, the stash's ageing and rw's windup (§6.2, a placement fact beside this row). It does not reach `gap_carry = blind`, which ignores Δt by construction. That is a fact about the baseline, not a reading of the switch. Whether the clock runs during an absence is that row's. No computation during an absence.
15. **`mourn.drains` / `partner_drain` (not drawn):**
    - Under per-partner states the object is his alone. Under one state it is mixed.
    - Scope sub-row {whole state; his rows and his regressor block}: the partial drain is Γ_0 + (Γ − Γ_0)D and, per group, DΣ_gD + (I − D²)^{½}Σ_0(I − D²)^{½}.
    - **Scope fact (CCEJ3 EJ2-m3):** under `partner_maps = per`, her own actor blocks are learned per partner too, so how she herself moves becomes partner-specific. That is broader than "his alone". A narrower per-partner scope (his rows and blocks only) is not representable without breaking each group's joint Σ.
    - No scope is a default.
16. ▲ **Reset only at a life's birth; `partner_maps` (CCEJ2 EJ2-2, CCEJ3 EJ2-2).**
    - **The stash runs at host-known boundaries.** Partner identity is known from the life index before each chunk. The driver performs stash and restore between compiled segments, so the compiled step has no host sync and no graph break.
    - At a tag change under `per`, the outgoing partner's open ring moments are **closed into the outgoing state** with the frames they have lived (partial bins, evidence ∝ lived share, EH1's closing weights). That state is then stashed with its time, and the ring is emptied for the incoming partner (`coupling.stash_ring`).
    - Under `one`, nothing happens: moments close across the gap as at any gap.
    - **Drawn only if `iter.partner_changes` > 0** (phase 0's count). If the count is 0, both values give identical runs, labelled "identical on Seamless, no training contrast", and nothing is inferred.
    - If drawn, the row needs a per-stream code. CCEJ2 K5 keeps u at 40, so this file asks EK6 to carry it in a reserved sub-row code. If none is free, the row is drawn per run (two runs, priced in EK6), not per stream.
    - **Label (CCEJ3):** in Seamless, the her seat is also a recorded person, and a partner change inside a chained life may also change who sits in her seat. A "new partner" there need not be only a new him.
    - Neither value is labelled chosen.
17. **Switches with a place, as placement facts only (nothing wired, nothing decided):**
    - `detach`'s recorded reading "his answers" would have a quantity here: the her → him block with its certainty. In J-a, the her → him timing block. It is one of the record's candidate placements.
    - `partner_maps` (row 16), `mourn.drains` (row 15), `own.time` (row 14).
    - `omission.stings`: written, not separable, in every coupling arm, J-a included (§3).

    **The no-place list, kept separate from every setting:** `hostile.binds`, `bond.any`, `letgo.operator`, L25 / L27, `protest.valued`, `ache.ages`, `attn.feeds`, K4b beyond conditioning, K9 / Q36, `send_snippets`, habit exponents, guests' templates (the partner tag is a placement fact, not an enrolment), `disclose.valued`, `cause_birth`: **no place.** None of them is attached to a dilute level, a keep code, a floor, a K4 slot, the absence clock, `gap_carry`, `ctx_other` or `writers`.
18. **Arm choices:** as §7.4. **The final training set is the operator's.**

**Logs added:**
- ρ_w (the pooled spread) per bin;
- calibration per group × reading × level on both frame sets;
- route shares s_reg, s_ctx, s_write;
- BodyMap's K_eff, re-seeds and the residual on his-seat frames per group;
- the gap-chunk gradient share including b_gap;
- Σ's trace per group after gaps (windup);
- J-a's partner-block direction against surrogates;
- the stash's size and switches;
- `max_memory_reserved`.

---

## 10. Settings rows (one table; nothing decided)

| Row | Values | How set | Starting value in code |
|---|---|---|---|
| `key` | regressor, simplex (J1) | Rule A (nesting direction) | regressor |
| `regressor` | projection, inverse, marks (J-a) | projection/inverse: fidelity (§4); marks: a separate setting | must be set |
| `ctx_other` | raw, inverse | fidelity (§4); **no default, raises if unset** | — |
| `writers` | each, pooled, seats (J1 only) | exactness rule (§7.4) | each |
| `cov` | full, diagonal | Rule A | full |
| `cov_per` | group, person (calibration-eligible), bin (test) | Rule A after §5.4 | group |
| `lag_basis` | real, rotating | Rule A | real |
| `pull_form` | sf, rw, info (test) | Rule A, cells per gap decade | sf |
| `gap_carry` | clocked, blind | Rule A (CCEJ2 K1) | clocked |
| `body_map` | frozen, joint | implementation equivalence | frozen |
| `reading_grad` | pair_only | interface (§2) | pair_only |
| `mark_head` (J-a) | frozen, forecast_only | frozen; forecast_only reported | frozen |
| `aux_coupling`, `rate_input`, `record_ctx`, `inverse_grad = both` | — | reported, never adopted | off |
| **operator rows** (`partner_maps`, floor, pull, keep, singular-evening level, K4 reading, `own.time`, `mourn.drains`, and all the others) | as the record | **the operator's; drawn or labelled; none chosen** | drawn per stream where drawable |

---

## 11. Comparison with existing operations

| Operation | What it shares | What this operation is, beyond it |
|---|---|---|
| **Attention** | a forecast read as a function of the present query | no retrieval by similarity. It is a carried, partialled regression coefficient with a certainty per observed channel class, exact over gaps and per pair. Lagged cross-attention gives lead scores per pair of positions; here the lead–lag profile is partialled and lived |
| **SSMs (S4, Mamba)** | F_α is a validity-gated diagonal SSM, exact in Δt | above it sits a second-order online estimate (n² per write group) of a pair-specific map. A selective SSM gates input by content; it holds no posterior that a missing channel leaves untouched |
| **Linear attention, fast weights, DeltaNet, Gated DeltaNet, Longhorn** | Γ is a fast-weight matrix written by outer products (keys x̃, values y) | the full inverse-covariance preconditioner per write group (RLS, the mesa-layer family, von Oswald et al. 2023, from memory). ▲ **The chunked write differs in kind.** DeltaNet's chunkwise form (Yang et al. 2024, NeurIPS, arXiv 2406.06484: the WY form of products of generalised Householder transitions, verified by web search this round) parallelises sequential delta updates that depend on order within a chunk. Here the J concurrent writers enter one Bayesian block whose solve is symmetric, so the update is **order-free**, and it stays so under the singular-evening cap because the cap acts on pseudo-targets |
| **Gated cells (LSTM, GRU)** | gated state | no addressable coefficient, no certainty, no direction, no exact gap step |
| **Memory networks (NTM, DNC)** | an external written state | content-addressed slots of values. No regression, no joint certainty, no per-class evidence |
| **Kalman / Bayesian fast weights (KDN, EH1-C)** | the Kalman step | §1's lattice: EH1-C is the parent's per-row diagonal projection; EK2 main is the parent with exact multi-writer blocks; J1 is EH1-C/slot with joint certainty, order-free at every level |
| **The field: TVP-VARs, local projections, APIM, coupled oscillators** | the model class | estimated online at 100 ms, trained end to end across thousands of dyads; missing observations per channel class, as a Kalman filter with missing data. Stabilised forgetting (Kulhavý and Zarrop 1993) is the main arm, Primiceri's random walk an arm |
| **Point processes: Hawkes, discrete-time GLMs (J-a)** | cross-excitation between two people's events | Hawkes' fixed kernels are J-a's static corner (identity 11). J-a's coefficient matrix is lived, per pair, mean-reverting, exactly Bayesian per group, and carried over gaps. EJ3/EK3 has the waiting-time law and no certainty or per-pair slope |
| **MOSAIC, mixtures of factor analysers (inverse arm, R)** | responsibilities over paired forward and recognition modules | R is MFA-type posterior-mean recognition at one reference point, tempered. It carries no state of him; the coupling holds slopes between her readings of both people, with certainty |

**What it is not:** not attention (no retrieval), not an SSM (second-order, per pair), not a delta rule (Bayesian, order-free), not a static Hawkes model. Its originality, as CCEJ1 noted for EJ2, is coupling between two readings in her own body's coordinates. This round adds exact, order-free certainty over concurrent moments and a timing coupling with certainty.

---

## 12. Ingredients (cited to the X-files), left out, and what could reach Claude

**Ingredients** (EJ2's, kept):
- X1 S1 (joint dyad state);
- X1 U7 and X2 I18 (lead–lag, antisymmetry not imposed);
- X1 U4 and X2 I3 (signed influence both ways);
- X1 T3 (`aux_coupling`, a diagnostic);
- X2 I4 (spectrum of timescales);
- X2 I7 (rotating arm);
- X2 I5 (population slow weights plus a per-pair fast state);
- X3 B2, A1 (evidence-counted gain; memory carrying its precision);
- X3 B7 (a gap is one step);
- X3 B8 (absence is missing data, not evidence: groups and F_α);
- X3 D1 and X2 I32 (multi-horizon likelihood of both people);
- X3 A7 (stored birth context, recomputed at closing).

▲ **Added:**
- X3 A9 and X1 R1 (reading him through her own generator; the residual as "how much of him her body can make"), X3 A8 and X2 I2 (one law in both seats), X3 B4, A6 (tempered responsibilities) and X3 B10 (normalised precision), all through EJ4's R;
- X2 I29 (point-process likelihood of both people's events), X2 I9 (event-gated content) and X3 B8 (presence), through EJ3's head, marks and share score, for J-a;
- X3 B11 (bounded influence) for the cap on pseudo-targets.

**Sources of the field:**
- Kenny, Kashy and Cook 2006; Butler 2011; Kuelz, Boyd and Butler 2022 (verified by EJ2); Ferrer and Helm 2013; Primiceri 2005; Koop and Korobilis 2013; Jordà 2005; Kulhavý and Zarrop 1993; Moulder et al. 2018;
- ▲ Yang, Wang, Zhang, Shen and Kim 2024 (verified by web search this round: arXiv 2406.06484, NeurIPS 2024; abstract and record only);
- from memory: Hawkes 1971; Ghahramani and Hinton 1996; Wolpert, Doya and Kawato 2003; Prentice and Gloeckler 1978.

**Left out, deliberately:**
- the HKB potential and any hand-set phase law;
- Primiceri's stochastic volatility;
- nonlinear or threshold coupling;
- per-row Σ (13× the main arm's state);
- a carried reading;
- ∅ in J-a's regressor;
- a strong-form event head on readings (a second learned head);
- his rows written in reading space;
- EJ4's attached gradient rule for her reading (it breaks one shared map);
- a learned dependence of retention on Δt (not identifiable from synthetic gaps);
- the store, causes, TD, changeability and the chain (refused combinations);
- any act head, value or reward.

**What could reach Claude:** nothing is decided here. The read (μ, σ²) is the harness's output. No number, slope, certainty, timing coefficient or label is put in a prompt. **No fixed text for Claude is proposed.**

---

## 13. Objection table: every EJ critic's objection against EJ2, with where each repair sits

| # | Critic, item | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEJ1 EJ2-m1 | The pooled rank-1 writer is an aggregated regression; identity 4 makes the exact form cheap | `writers = each` as main, written as a block in (1)–(2), run as sequential rank-1 steps on pseudo-targets. Pooled kept as EJ2's corner, chosen only by the exactness rule on the logged spread | lines (1), (2); where-list "Writers"; identities 4′, 6; §7.4; `coupling.writers_block`, `coupling.pool_spread` |
| 2 | CCEJ1 EJ2-m2 | Name the formal kin of R; one reading for two uses | MFA posterior-mean recognition named. One `reading()` and one BodyMap at d = 32, one pairing term, `pair_only`, with an interface contract for EK4 | where-list "The reading R"; §2; (xR) |
| 3 | CCEJ1 EJ2-m3 | (xP)'s display and the where-list disagree on where P sits | Displayed as P F_α(ū, v); recounted (61 tokens with label); one shape for all three regressors | (xP); identity 10 |
| 4 | CCEJ1 EJ2-m4 | With H_ℓ on, J1's sequential seat writes depend on order | The cap acts on pseudo-targets formed from (Γ̄, Σ̄) before any write. Order-free at every level, for J1 and every writer set | where-list "The cap"; identity 4′; `coupling.j1_order_free`, `coupling.writers_perm` |
| 5 | CCEJ1 J-a | Coupling of change timing (EJ2 × EJ3's marks) | Written: (xe) regressor, 16 event rows with share targets, 12 groups, frozen head, L_EV share form; counted (422 tokens, +2.2 %); Hawkes as static corner; `omission.stings` placement | §3; (xe); identity 11; `ja.*` |
| 6 | CCEJ1 J-b; CCEJ3 join 2; CCEJ2 join 2 | One body map for EJ2's inverse regressor and EJ4's inverse key | §2's shared R: one d, one L_pair, one parameter object, frozen pre-fit, guard over every caller | §2; `reading.shared` |
| 7 | CCEJ1 EJ1-m3; EJ6-m1 | Coupling hosted as the owner wrote it; three files, three main arms | The owner's ten groups main, person lean; v6's hosted lines = `writers = pooled` corner bit for bit; interface deltas listed | §9 Placement; identity 5; `coupling.ej2_pooled` |
| 8 | CCEJ1 (slow decays in fp32) | fp32 slow decays drift | Pull in increment form via expm1 (fp32 Γ, fp64 Σ); `num.slow_decay_semigroup` on the coupling | where-list "Increment form"; identity 7 |
| 9 | CCEJ2 K3, EJ2-1 | The main arm fits 24 GB only with a compact fp64 backward; B = 48 at home | `CouplingStep` custom Function, rank-J, saving packed Σ̄, X, pseudo-targets, π; `coupling.saved_bytes`; B = 48 and κ × 1.15 priced | §7.1; §8.4; §8.5 |
| 10 | CCEJ2 EJ2-2 | The partner stash's host swap inside the compiled step breaks graphs | Stash at host-known boundaries between segments; open moments closed into the outgoing state; `coupling.stash_ring` | §7.1 (line 2); §9.16 |
| 11 | CCEJ2 EJ2-3 | Temperature T₀ = 4 on the summed likelihood collapses at initialisation | R's normalised form with ψ initialised at 1 (effective temperature F̄_v); ψ ≤ F̄_v as EK4's bound | where-list "The reading R"; §2 |
| 12 | CCEJ2 EJ2-4 | fp64 rate on a consumer card may reach κ ≈ 2.6–3.0 | CCEJ2's cut rule kept, restricted to a calibration-eligible lean arm; κ̂ measured in phase 0 | §5.4; §8.5 |
| 13 | CCEJ2 EJ2-5 | A guard so that no NLL gradient reaches R | `reading.grad_isolated` (= `coupling.inverse_isolated`), and BodyMap frozen in the run | §2; §7.3 |
| 14 | CCEJ2 K1 (binding data fact) | Synthetic gap lengths: carry-over's Δt-shape cannot be identified | Labelled "shape set by construction; only the carry is scored"; `gap_carry = blind` baseline under Rule A; logs | §5.3; where-list `gap_carry`; §7.4; §9.9, §9.14 |
| 15 | CCEJ2 K4 | One definition of `group` | EJ2's ten groups (12 under J-a) as the owner's; v6 adopts them | where-list "Write groups"; §9 |
| 16 | CCEJ2 K6 | Face zeros are values; v from `build_channels`; `where` before `.double()` | Stated for every consumer, including R and the frozen head; `data.face_zero_is_invalid`, `data.nan_free` on fp64 paths | §5.1; `feed` |
| 17 | CCEJ2 K7 | κ̂ on the real data path, fp64 latency live | Phase 0 times κ̂ per run type on the real iterator with both fp64 paths | §8.5 |
| 18 | CCEJ3 EJ2-1 | The fidelity rule lets loss demote Principle 3's strong form | One rule for every Principle-3 arm: strong form by fidelity, weak forms reported with their price, neither adopted nor demoted by loss; collapse is "not implemented", not "worse"; `ctx_other` added so the strong form is inverse-only; route shares including the target-write route | §4; §7.4; §10 |
| 19 | CCEJ3 EJ2-2 | `partner_maps` draw statement; the her-seat label | Drawn only if `iter.partner_changes` > 0, else identical and labelled; a code requested from EK6 if drawn; the her-seat label | §9.16 |
| 20 | CCEJ3 EJ2-3 | `per` makes her own actor blocks per partner | Scope fact stated beside `mourn.drains` | §9.15 |
| 21 | CCEJ3 EJ2-4 | rw's windup is an absence-driven plasticity | Labelled beside `own.time` as a placement fact; Rule A per gap decade | §6.2; §9.14 |
| 22 | CCEJ3 (EJ6 serious, applied here) | Arms chosen on D172 streams only lean toward D172 | The lean calibration rule runs per K4 reading; Rule A arms use EK6's flip check | §5.4; §7.4 |
| 23 | CCEJ3 (EJ6 minor 5) | New routes need registry rows | R7-i kept; R7-e and R7-s added, each guarded and labelled | §9.8 |
| 24 | CCEJ3 (EJ6 minor 6) | `regressor` in "not in Rule A" | Stated; `ctx_other` too | §4.2; §7.4 |
| 25 | CCEJ3 join 1 note | Under `ctx_other = inverse`, his raw features must not re-enter through marks or innovations | His rows' innovations removed from `build_x` at `inverse`; J-a labelled weak form because its marks read raw frames | §4.1; §3 |
| 26 | Report 135 | Coupling priced low (40 → 56) | Re-priced in both columns: full ≈ 74 / 136, lean ≈ 31 / 50 (data-centre / home, central) | §8.5 |

---

## 14. Own objections (mine), each with a repair

1. **The shared map's `pair_only` rule may cost EK4's key some loss.** EJ4's join let the forecast shape her reading. *Repair:* the rule is stated as the interface. If EK4 keeps the attached rule, `reading.shared` fails and the programme runs two maps, labelled; nothing is hidden.
2. **The pseudo-target cap changes what "dilute" means for concurrent moments.** Each is bounded against the pre-write expectation, not against what the others have just written. *Repair:* that is the only order-free definition. It equals EJ2's at J = 1, and the label is written in row 3.
3. **J-a's frozen head ties J-a to EK3's programme.** *Repair:* the fallback fit is priced; `mark_grad = forecast_only` is reported.
4. **Strong form + route (iii):** his raw features still reach the state as his rows' prediction errors. *Repair:* stated plainly; s_write measured. A stricter scope is not offered, because the harness scores his recorded features.
5. **The exactness rule for `writers` is measured on gate-scale state, not a fully trained one.** *Repair:* ρ_w is logged throughout the full main run as well. If it rises above 0.05 after the switch to `pooled`, the report says so, and the long run uses `each`.
6. **The AND rule inside a validity class discards valid data** (EJ2's own objection 2, kept). *Repair:* logged per class; a static regrouping in phase 0 if above 5 %.

## 15. Open

- Every operator switch (none decided; §9 lists each row as this entrant implements it, or "no place").
- Whether certainty per write group earns its state over per person: Rule A, after the calibration rule.
- Whether `pooled` is exact to the logged spread on real data.
- The price of Principle 3's strong form in the coupling, and its route shares: reported, never deciding.
- Whether the clocked gap form beats `blind` (Rule A). If not, nothing about the Δt-shape of carry-over is claimed.
- Whether J-a's timing slopes beat EK3's timing NLL on the same frozen head, and whether a strong-form J-a (an event head on R(y)) is worth a later round.
- Whether EK4 adopts `pair_only` for the shared map.
- Whether chained lives change partner (`iter.partner_changes`).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
