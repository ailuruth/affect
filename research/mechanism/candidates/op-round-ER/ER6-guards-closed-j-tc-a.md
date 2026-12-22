# ER6: one guard, three files, and J-tc-a

Designer ER6, round ER, 2026-12-22. Slot: row ER6 of op-round-ER/00-brief.md (deepens EQ5, EQ4 and EQ6). Read: the operator decision (problem-core-operation.md, last section), brief.md, Report 142, the three EQ critiques, EQ1, EQ4, EQ5 and EQ6, and ER5 (v10.3 and harness v17, filed while this file was written; its guard definition is the one used here, §1).

## Count and length, first

**Three equations.** They are J-tc-a's three display lines, written below. No EQ parent's display changes: every repair to EQ4, EQ5 and EQ6 in this file sits in a where-list (a parameter-only definition), in code, in a test, in a phase-0a rule or in a label.

**Counting convention.** CCEB1's rule as kept through CCEN1, with R-N1 and CCEO1's R-O1 to R-O6. Terms that depend on input or state are displayed in the line. Parameter-only terms, schedule facts and operator-row events go in the where-list. R is counted once per setting, on two footings: R symbolic, and R written. Tokens come from CCEH1's script (`tok()`), with each line's label included. The script was rerun privately in /tmp/claude-0/ER6/; that check is not evidence.

| Setting | Lines | Tokens (R symbolic weak / strong; R written) | Against | Longer or shorter |
|---|---|---|---|---|
| **J-tc-a** (new; `tc.source = draw`) | 3 | **935 / 955; 1,038** ((1·tc-a) 183, (2·tc-a) 249, (3·tc-a) 503; 880 without labels) | EQ6 main 560 / 580; 663 | **longer, +375 (+67 % / +65 %; +57 % written)**. A new setting, not a replacement |
| | | | J-tc-inn 610 / 630; 713 | longer, +325 |
| | | | J-ct-a 638; 717 (EQ4's footing, +79 for R written) | longer, +297 symbolic. On EQ4's footing J-tc-a is 1,014 written |
| | | | the critics' estimates: CCEQ1 ≈ 910 weak; CCEQ3 ≈ 1,000 written | +25; +38 |
| EQ5 main; J-iv-a; J-ci′ | 3 each | 539 / 618; 713 / 792; 399 / 478 | EQ5 as filed | **the same, to the token** |
| EQ4 main; J-ct-inn; J-ct-a | 3 each | 285 / 364; 372 / 451; 638 / 717 | EQ4 as filed | **the same** |
| EQ6 main; J-tc-inn | 3 each | 560 / 580; 663 and 610 / 630; 713 | EQ6 as filed | **the same** |

**Where J-tc-a's length goes.** EQ6's line (1) is unchanged, except that the mark reads S^χ (+6 tokens). Line (2) gains the draw source, +96 over EQ6's (2). Line (3) gains +273: the masked lift h^χ (about 70 tokens, as in (2·ct-a)), the law's MLP and the restriction S^χ (about 30), and EN3's act head (about 170, as in (3·ct-a)). The act head is displayed because it reads the state. J-tc-a is within the rule, and it is the longest setting in the record.

---

## The three equations (J-tc-a)

$$
\textbf{(1·tc-a) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2·tc-a) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \hat e_t(\epsilon'_t);\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi}_{t-1})}
$$

$$
\textbf{(3·tc-a) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad S^{\chi r}_t=S^r_t\big|_{h^r_t\to h^{\chi}_t},\quad h^{\circ}_t=h^{\chi}_t,\ h^{\bullet}_t=h_t,\quad h_t=\mathrm{MLP}_c\Big(\big[\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\big]_{\ell}\Big),\quad h^{\chi}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi_\circ}\big(\big[\chi_{\circ}\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi^{s}_{\circ}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Where-list** (parameter-only terms, schedule facts and operator-row events; EQ6's where-list holds unless amended here):
- r ∈ {∘ her, • him}. The input x^r_t = [R(y^r_t, m^r_t); m^r_t] is EQ6's (1s), counted on the strong and written footings as EQ6 counts it. E is EQ6's change encoder over 8 frames; γ, W_p, Δ, g_t (gap) and π^r_t (presence change) are EQ6's.
- **ε′_t, the ghost draw:** a truncated normal at ±ε_max of the same law as the live draw. It comes from a counter-based generator keyed by (stream, frame), `W.ghost`, so replay is bit-exact. It is **never rendered** and reaches nothing but the ghost rows.
- **ε_t, her draw:** read from v10.3's act-draw record `inp.act_draw` (ER5 v10.3-3), formed after step t − 1 from sg(code°_{t−1}):
  - in training it is EN3's implied, clipped draw (displayed);
  - live it is one truncated-normal draw per frame;
  - on a gap frame there is no draw, and `valid = 0` zeroes both draw sources.
- **The draw source ê_t(ε):** her change rows, computed exactly as e° but with her current frame replaced by the frame her command would render. That frame is (q̂, c^z(ε)) in reading space, with her validity m°_t, under the same E, γ, ρ, W_p and forward hard threshold. Both ê rows are under stop-gradient. They are 8 type entries each, with no ∅ entry: a commanded frame has no non-arrival.
- **Masks:**
  - χ∘ zeroes the draw and ghost rows of log C (all four quantities, all lags);
  - χˢ∘ zeroes the draw and ghost rows of the traces;
  - mLN_{χ∘} normalises over kept entries only (EQ4's `W.kept`).
- The act-head symbols G_k, MLP_g, Conv_g, κ°, VIB and Π are EN3's and EQ4's. ε_max is EN3's.
- m_{t−1} = ς(h^χ_{t−2}) · n_{t−1} · (1 − g), with the keep flag n from aux(h^χ). F_α, δ (phase 0a), C̄₀, γ̄, γ̄^q, ω, κ^∅, o^r and L^r, B^r, ⊕, φ(τ) are EQ6's.

**Sizes.** [b; χ] has 8 (draw) + 8 (ghost) + 9 (his typed changes and his mark) source rows, plus 2 exposure rows, for 27 rows. [e; x] has 9 + 9 target columns plus 2 exposures, for 20 columns. So there are **540 entries per lag and 2,160 at L = 4** (J-tc-inn has 560 and 2,240). The source × target block is 25 × 18 × 4 = 1,800, against J-tc-inn's 1,872.

---

## In words

**EQ6 and J-tc-a.** EQ6 learns, per person, what counts as a change, what type it is, and when the next one comes. It counts which of her changes are followed, at which lags, by which of his changes, against how often each happens anyway.

J-tc-a makes her side of that table come from **her own randomised act** rather than from her recorded changes. Each frame her act head draws a command. The change that command would make, typed by the same change definition as every lived change, is written as her source rows. Beside them goes the change a **second, never-rendered draw from the same head** would have made: the ghost.

Live, his later changes can depend on the rendered draw and cannot depend on the ghost. The difference between the two rows' lifts at a lag is therefore the engine's own randomised estimate of *when* her act moves him. With the write weight fixed given the past, it is exactly centred at zero when it does not move him (§5.3).

**What reads that estimate.** Only his side does: his forecast and his law. Everything her side reads is a function of C with those rows removed:
- her law, her targets and her code;
- the rate, the gain and the keep flag;
- the timing of both persons' marks;
- the act head.

The partition is one-way by construction (§5.2). It is J-ct-a's partition carried into the timed family, and it holds bit for bit.

**The rest of this file.** It also closes what the EQ critics left on EQ5, EQ4 and EQ6, against ER5's one guard definition:
- §2: EQ5's prior partialled, with T3; the fp64 her block; the exact gradient; the per-state tolerance; `iv.flat_dof`; the launch-footing price.
- §3: EQ4's V1 fit spans, V2 decided by the leak's lag signature with a placebo, and the door's bound test.
- §4: EQ6's broadcast fix, chunk-aligned windows and the null's keep-weight scope.

---

## 1. The guard contract this file is checked against

ER5 filed v10.3 while this file was being written. Its v10.3-1 is the one definition, and this file states every guard against it **without amendment**.

**The definition.** A family declares its **her-span group** G_f: the transformations of its stored state that change only what her own source explains.
- For a moment state, G_f is the block-unipotent maps S ↦ USUᵀ on lived rows (T1, T2), and on pseudo-rows where the family declares T3.
- For a count or trace state, it is substitution of her source rows.

An act-reader input r is admissible iff r(g·s) = r(s) for every g ∈ G_f and every reachable s. Admissibility is proved by one of two certificates:
- **(a) `not_formed_with`:** bit-exact invariance under substitution of every her-source leaf, and no her-source leaf in r's traced graph;
- **(b) `formed_with_invariant`:** value perturbation and a JVP along each generator, both within tol(s) = max(tol₀, leak bound at s), with a power check that the family's declared reference reader moves by more than 10⁻².

Both certificates are checked with `num.sg_transparent` on, on random, early-life and near-rank-change states.

**Common clauses:**
- the typed door: `ActReadable`, built only by `Family.act_reader`;
- `acts_forms(cfg)`, with `acts_allowed` derived from it;
- the act-draw record `inp.act_draw` for frame t;
- lineage as a union, with each family's `taints`;
- the record's label: "a guard, broader than `seek.forecast = off`; not the record's direct-effect form; his realised data, including his realised response to her, are data, not an estimate".

**What this file declares into that definition.** Nothing below changes ER5's wording; each item is a [P-ER6] fill.

| Family / setting | Act reader r | G_f declared | Certificate | tol₀ and leak bound | Reference (power) | Taints declared |
|---|---|---|---|---|---|---|
| **EQ5** `iv.code_solve = flat` (J-iv-a) | her code's inputs: Γ♭'s his columns, Q♭ (ν°), k, c; typed `her_span_free` | **T1, T2 on lived rows; T3 on the population prior's pseudo-moments** (§2.1) | (b) | **tol₀ = 10⁻⁵** with `iv.flat_dtype = fp64_her_block` (§2.2); bound σ̂_k√ε_A/(2√ρ_b)·‖Δ‖/‖Γ♭_•‖; > 10⁻³ reported "near a rank change" | the joint solve (B4″'s reader) | B4, B4′, B4″ forbid {her_span_free} (EQ5 as filed) |
| **EQ5** J-ci′ | h̃ (his-source counts, no her source) | substitution of her source rows | (a) | — | — | as EQ5; CI-1 is realised data (§2.6) |
| **EQ4** `ctg.source = draw` (J-ct-a) | code° from h^χ | substitution of her draw rows of C, ring and traces | (a) | — | — (sensitivity print, read by nothing) | an unmasked act reader forbids {draw} (EQ4 as filed) |
| **EQ4** main, J-ct-inn | none | — | acts_forms = ∅ | — | — | — |
| **EQ6** main, J-tc-inn | none | — | acts_forms = ∅ | — | — | `tc.source ∈ {changes, innovation}` forbids every form (ER5, as filed) |
| **J-tc-a** `tc.source = draw` | code° = VIB(Π[h^χ; …]); typed `draw` | **substitution of the draw rows and the ghost rows of C (all q, all lags), of the ring and of the traces** | **(a)** | — | — (`tc.draw_lift_sensitivity` printed, read by nothing) | **any record with `tc.source ∈ {changes, innovation}`, or with `tc.source = draw` and the mask off (`chi = none`), forbids {draw} for the child and every descendant; J-tc-a starts from no tc checkpoint** |

**Three facts about the definition, stated so a reader cannot mistake a guard for a level:**
1. **Neither certificate decides `seek.forecast`.** Each removes from what her act reads more than the record's "off" form, the interventional direct effect with his responses held at their law. Neither writes that form. Neither makes "on" representable: no function in any of the three families maps a candidate act to an estimate of its effect on him.
2. **L27 has no place.** No row, level or loss reads C's draw or ghost rows, h, Γ, Γ♭, or the lift difference (`rows.no_place`, unchanged).
3. **If v10.3 admitted only certificate (a),** EQ5's J-iv-a would have no admissible form and would be unrepresentable, while J-ct-a and J-tc-a would be unaffected. That is a consequence of the definition, recorded; this file chooses nothing.

---

## 2. EQ5 closed (influence; no display change; 539 / 618 kept)

### 2.1 The population prior partialled, and T3

**The defect** (CCEQ1 EQ5-m4; CCEQ3 §3.5). S♭ = S − ζS₀^{[∘]}, with S₀^{[∘]} taken as S₀'s her-key *entries*. That leaves the pseudo-rows' his-side moments marginal, so Γ♭'s prior is the population's marginal regression on his keys. That regression includes the population's her-source coefficient times the population's her–his key cross-moment. T1 and T2 act on lived rows only and cannot see this.

**The repair (where-list; parameter-only; 0 tokens).** Redefine S₀^{[∘]} as S₀'s **her-span part**:

S₀^{[∘]} = [[A₀, B̃₀], [B̃₀ᵀ, B̃₀ᵀA₀⁻¹B̃₀]], with A₀ = S₀^{∘∘} (PD, since w₀ ≥ w_min) and B̃₀ = S₀'s her rows over his keys and over y.

So S₀ − S₀^{[∘]} is zero on her block and on the her–his block, and equals the population's **Schur complement on her block** on his block and on his outcomes:
- S₀♭^{••} = S₀^{••} − S₀^{•∘}A₀⁻¹S₀^{∘•};
- S₀♭^{y•} = S₀^{y•} − S₀^{y∘}A₀⁻¹S₀^{∘•}.

It is computed once per parameter update in fp64: 28 cells × one 48 × 48 Cholesky and a solve with 145 right-hand sides, ≈ 3 MFLOP per update. The displayed S♭ = S − ζS₀^{[∘]} is unchanged, so the count is unchanged. The joint solve (his code, the forecast) still reads S₀ whole.

**T3 (declared in G_f).** Apply T1 (y ← y + Δk∘) and T2 (k• ← k• + Δ′k∘) to the **pseudo-rows** that S₀ summarises, i.e. S₀ ↦ US₀Uᵀ. Pass: Γ♭'s his columns and Q♭ move by at most tol(s), at pull on and off, in every (pull, floor) cell. With the Schur prior this holds exactly in exact arithmetic, because the Schur complement is the maximal invariant of the block-unipotent action (CCEQ1's argument, applied to S₀). The power check is the same as T1/T2's: B4″'s reader must move by more than 10⁻².

*Private check, not evidence.* Script t3.py: random keys with a population her–his correlation, 64 pseudo-rows, 200 lived rows. Under T3 the filed prior (her entries zeroed) moves Γ♭'s his columns by 0.94 relative. The Schur prior moves them by 3·10⁻¹⁵.

**Label, replacing EQ5's birth label:** "her code's his-side maps are born at the population's his-side responses **given her keys**, and relax there at pull on."

**Placement sentence for `seek.forecast` (EQ5's, made true after the repair).** It is a placement and decides nothing: "an estimate of her acts' influence on him is part of her state; no act reads it, nor any key, residual, leverage or coefficient formed with it: her code's maps are invariant to whatever her keys explain in his lived outcomes, in his lived unpredicted acts, and in the population prior's pseudo-moments (tested by perturbation, T1–T3); no act is chosen by it."

**O6-21:** closed at the population level as well. The label "one-way in the state, not in the parameters" is withdrawn for the prior's her-span share. It stays true of shared parameters (keys, gate, rates), which his code's loss also trains.

### 2.2 fp64 her block, and the tolerance

**The choice (engineering, fixed before any run; never by loss): (a), `iv.flat_dtype = fp64_her_block`.**
- The her-indexed moment entries (S^{kk}_{∘·}, S^{y∘}; ≈ 259 k numbers per stream) are stored, decayed and written in fp64.
- The her-block factor, X and Z are fp64 (EQ5 as filed for X).
- tol₀ = 10⁻⁵.

CCEQ2's fp32 check put the margin at 1.07·10⁻⁵ at 40 lived rows. With fp64 storage it put the margin at ≤ 2·10⁻¹¹.

**Memory (ER5 v10.3-16):** ≈ 2.8 GiB headroom at the first gate (`tick = frame`), and ≈ 5.7 GiB at the 1-s tick. Both pass the 1.8-GiB rule.

**Pre-registered order if `mem.reserved` shows less than 1.8 GiB at the first gate:**
1. 10-frame segments (CCEQ2's named fallback);
2. if those also fail, (b): fp32 moments, tol₀ = 10⁻⁴, power at 10⁻².

The order is fixed here and is not chosen by loss.

### 2.3 The exact gradient (envelope form; code; 0 tokens)

The defect (CCEQ1 EQ5-m2): with X = A♭⁻¹B♭ stopped, Q♭ = D♭ + ρnI − B♭ᵀX loses half the B♭ term and the whole A♭ term of its derivative, and the numerator has the same defect.

**Repair:**
- Q♭ = D♭ + ρnI − B♭ᵀX − XᵀB♭ + XᵀA♭X;
- N♭ = S♭^{y•} − S♭^{y∘}X − ZB♭ + ZA♭X;
- X = A♭⁻¹B♭ and Z = S♭^{y∘}A♭⁻¹, both fp64 and stopped. Z costs one more triangular solve pair on the existing Cholesky, 96 right-hand sides.

Forward values are unchanged, and each form is stationary in its stopped factor, so the gradient with respect to S♭ is exact.

**Consequence for the guard.** Because each form is stationary, its derivative is **the same whether the stop-gradient is honoured or made transparent** (ER5's `num.sg_transparent`). So the training gradient and the guard's JVP agree.

**Tests:**
- `num.envelope_forward_equal` (forward values bit-equal to EQ5's at fp64);
- `iv.envelope_grad_exact` (sg honoured against sg transparent, equal to 10⁻¹⁰ in fp64 on synthetic states, near-rank-change states included).

Keep `num.finite_grads` and the global-norm clip: near a rank change the exact gradient is large because the map is.

*Private check, not evidence.* Script env.py, on a random 6 + 5 block: the envelope gradients match central finite differences to 2·10⁻⁸, and EQ5's stopped form is off by 0.63 in A and 1.10 in B.

```python
def flat_his(SL, S0, zeta, rho, eps_A, n):                                # iv.flat_his v2 (ER6), per (b, s); her block first (48), his (49), outcomes (96)
    A0, B0, Y0 = S0.kk[:48, :48].double(), S0.kk[:48, 48:].double(), S0.yk[:, :48].double()
    T0 = cho_solve(cholesky(A0), cat([B0, Y0.T], -1))                     # population her-span regression; fp64; parameter-only
    D0p, Y0p = S0.kk[48:, 48:] - B0.T @ T0[:, :49], S0.yk[:, 48:] - Y0 @ T0[:, :49]   # Schur: S0 - S0^[o] (2.1)
    A = SL.kk[:48, :48] + rho * n * eps_A * eye(48)                       # lived her block, fp64 storage (2.2)
    Bm, D = SL.kk[:48, 48:], SL.kk[48:, 48:] + zeta * D0p + rho * n * eye(49)
    Ya, Yb = SL.yk[:, :48], SL.yk[:, 48:] + zeta * Y0p
    Lc = cholesky(A); X, Z = sg(cho_solve(Lc, Bm)), sg(cho_solve(Lc, Ya.T).T)   # fp64, stopped
    Q = D - Bm.T @ X - X.T @ Bm + X.T @ A @ X                             # = D - B^T A^-1 B; exact gradient (2.3)
    N = Yb - Ya @ X - Z @ Bm + Z @ A @ X                                  # = Yb - Ya A^-1 B; exact gradient
    Lq = cholesky(Q.float()); return cho_solve(Lq, N.float().T).T, Lq    # Gamma-flat his columns [96,49]; chol(Q-flat)
```

This replaces the body of EQ5's `iv.flat_his`. EQ5's 30-line `iv_step` is unchanged.

### 2.4 Per-state tolerance, `iv.flat_dof`, the lived share, and ζ

- **Per-state tolerance (CCEQ1 EQ5-m1).** tol(s) = max(10⁻⁵, σ̂_k√ε_A/(2√ρ_b)·‖Δ‖/‖Γ♭_•‖), as ER5's §2.5 runs it, printed with `iv.her_block_min_eig`. A state whose bound exceeds 10⁻³ is reported as "near a rank change", never passed silently. The guard's synthetic states include such states.
- **`iv.flat_dof`** = n_eff − rank(A♭) per (b, s), with n_eff = (Σw)²/Σw² under the learned decay. The share of (b, s) with flat_dof ≤ 0 is logged and read by nothing. **Label beside ι° and ν°:** "her code's maps learn from this life only beyond her 48 key dimensions' worth of lived rows in each slot and bin; until then they are the population's his-side responses given her keys".
- **`iv.lived_share`** per cell is 1 − ζ̂/(ζ̂ + Ŝ_L[0,0]), logged (CCEQ2 EQ5-T2), with that label.
- **ζ (CCEQ1 EQ5-m5):** "a schedule fact (R-N3), carried as one scalar per (b, s)": 1 at pull on; at pull off, the product of retentions since birth, times drains.

### 2.5 The price on a launch-count footing (my arithmetic, not measured)

CCEQ2 §6 re-priced EQ5 on a launch footing: each per-frame kernel costs a launch, and the fp64 small solves are a time share of ≈ 0.02, not a FLOP share. On that footing, a run is 7.5 h at the 1-s tick and 12.1 h at `frame`, and the lean is 39.8 gross / 38.9 net.

| Addition in this file | Per-frame effect | Run factor |
|---|---|---|
| Z solve (one triangular-solve pair on the existing factor, per tick) | ≈ 12 MFLOP fp64 per tick per stream; one more batched kernel per tick | +0.5–1 % |
| fp64 her-indexed moments (read, decay, write) | ≈ +67 MB per frame at B = 64 (fp32 → fp64 on 259 k numbers); bandwidth-bound | +2–4 % |
| envelope backward (fp32 matmuls 96 × 48 × 49 per cell) | small | +0.5–1 % |
| Schur prior (per parameter update) | ≈ 3 MFLOP fp64 per update | ≈ 0 |
| T3 in the guard; `iv.envelope_grad_exact` | phase 0b | +0.05 |

**EQ5 on the launch footing:**
- lean ≈ **41.8 gross, 40.8 net** (41.0–43.0 gross; 40.1–42.0 net), i.e. CCEQ2's 39.8 / 38.9 times 1.05 (1.03–1.08);
- gates only ≈ **10.4**;
- on EQ5's FLOP footing, for the record: ≈ 54.4 gross / 53.4 net.

At κ̂ 1.25 / 1.65 the net lean is ≈ 51 h on a 4090 (2.1 days) and ≈ 67 h on a 3090 (2.8 days). `perf.flat48d`, `perf.chol97` and `perf.block_profile` replace all of it.

### 2.6 Labels owed by CCEQ3

- **CI-1 (J-ci′):** "his realised response: his marginal counts contain co-occurrence her acts drove; no count is formed with her source; data, not an estimate (CCEP3 EP ruling 2); same class as O5-9". CI-2's act head is certificate (a), with that label.
- **Placement beside `omission.stings`** (a fact, not a setting): "his non-response to her unpredicted act lowers Γ^{•←∘}, which his code reads; her code reads Γ♭, which by construction carries no estimate of it; she sees his non-response only as realised data (his innovation)". The row stays "written by construction (not separable)".

---

## 3. EQ4 closed (contingency; no display change; 285 / 364 kept)

ER5 runs an interim input stage (its §2.6) until this file fills [P-ER6]. The rules below **are** that fill. They run once, in phase 0a, for every set, before R's pre-fit. Every threshold is engineering and pre-registered, never chosen by loss.

### 3.1 V1's fit spans (CCEQ1 EQ4-m1)

β(o) = Σ_S(p_L − φ_L)p_S / Σ_S p_S², fit through the origin as filed, but only on spans S where all of the following hold:
- the speaker's speech label is on;
- there is no timed word of the listener within ±0.5 s;
- the span lasts at least 1 s, with both faces present;
- **the listener's live VAD share and her voiced share over the span are both below their 95th percentile over quiet spans** (spans where neither speech label is on, same vendor).

That last condition removes spans that carry her own untranscribed sound. Printed per vendor beside β̂ and read by nothing: **"share of the listener's voiced frames inside his speech that V1 takes to her floor"**. If that share exceeds 5 % on a vendor, the vendor's voice results carry "V1 may have removed some of the listener's own sound on this vendor".

### 3.2 V2 decided by the leak's lag signature, with a placebo (CCEQ3 §3.4; CCEQ1 EQ4-m2)

The criterion is computed per vendor v and voice column c, on V1-cleaned features at 100-ms frames, inside the spans of §3.1. ô_v is rounded to the nearest frame. r̂_c(ℓ) is the correlation of her column c with his column c at lag ℓ.

- **Signature statistic:** Σ_c = r̂_c(ô ± 1)_max − max_{3 ≤ |ℓ| ≤ 10} |r̂_c(ℓ)|. A leak concentrates co-modulation at the acoustic lag; accommodation is slower and spreads it over seconds.
- **Placebo:** the same statistic, Σ_c^{pl}, with his envelope taken from another span of the same vendor (a different interaction, matched in length) and passed through the same V1 transform, so the clip and the floor enter both sides.
- **Flag column c on vendor v iff all three hold:**
  - the 95 % bootstrap lower bound of Σ_c (1,000 resamples over interactions) is > 0;
  - that lower bound exceeds the upper bound of Σ_c^{pl};
  - r̂_c(ô) > 0.05 (EQ4's size floor, kept).
- **Level shift d̂ (diagnostic):** d̂ for `energy_db` (and every voice column) is computed against neither-speech frames passed through the same transform with the placebo envelope (CCEQ1's first option, pre-registered here; "r̂ alone" is not taken). d̂ is printed and does not remove a column, **except a suppression gate**: a column is also flagged if the upper bound of the placebo-corrected d̂ is below −0.10 SD.
- **Removal:** whole column, both seats, validity 0 for that vendor (EQ4's V2 form, unchanged).
- **Printed beside the kept-column table** (read by nothing): Σ_c, Σ_c^{pl}, d̂, and the lagged co-modulation at 3–30 frames for every column, removed or not.
- **Label:** "V2 removes a column only where its co-modulation with the partner's same column sits at the acoustic lag and exceeds a placebo pairing; a removed column may still have carried some genuine vocal accommodation, which is then not seen on that vendor."

This is ER5's interim form with three additions: the placebo on the signature, the size floor, and the exact bootstrap rule. ER5's `lag_signature` and `level_shift_placebo` take these definitions.

### 3.3 The door's bound test, and the door label (CCEQ3 §3.4)

- **`p3.debleed_bound` (phase 0a, after the stage):** on 10⁴ sampled frames per vendor, add a perturbation η (±3 dB, random sign) to his **native** energy before the offline stage, then rerun the stage with β̂, ô and the kept columns frozen. **Pass:** her materialised `energy_db` moves by at most β̂·|η| in linear power, and no other column of hers moves (bit-equal). Any other movement raises.
- **Label beside the P3 door:** "the door is pinned at step time on cleaned features; the offline stage subtracts β̂ times his recorded energy from her recorded energy channel, during training only; live, nothing of his is subtracted from hers."
- **Footing label (CCEQ1 EQ4-m3):** "debleed is a recording-cleaning stage on Seamless only; if any live stage ever subtracts on a channel the state reads, the +44-token footing applies." With ER5's v10.3-4, that case does not arise.

### 3.4 K4 per vendor, the kept-column table, and J-ct-a's label

- **K4 (CCEQ3):** "on vendors where V2 removed voice columns, K4 readings that differ only in voice coverage coincide; the flip check reports per vendor and names such vendors underpowered for that contrast." The shares (0.4, 0.2, 0.4) and the word clause at factor 1 are untouched.
- **CCEQ2 EQ4-T2:**
  - the kept-column table is printed beside every per-vendor result, and checked in `fair.same_inputs`;
  - `data.vendor_from_validity` (a linear probe on validity bits) is logged and read by nothing;
  - comparison cells report "voice columns differ by vendor" if V2 removes any column.
- **J-ct-a's u° (CCEQ1 EQ4-m4), label:** "the draw's share by finite difference through the event map; not linear in ε". J-tc-a does not inherit this, since its draw source is a change by the lived definition (§5).

**Price:** the stage gains the placebo bootstraps (CPU, +0.05) and `p3.debleed_bound` (+0.02). **EQ4's lean stays 21.9 net** (23.3 gross).

---

## 4. EQ6 closed (timed contingency; no display change; 560 / 580; 663 kept)

### 4.1 The broadcast fix (CCEQ2 EQ6-T1)

The law, mark and clock lines (EQ6 §10.1 lines 10–12) run on the **main rows `[:B]` only**:
- lawp is [B, …]; s is [B, 2];
- pair rows carry s ≡ 0 and na ≡ 0, and their e is the typed change with a zero mark entry, which is all P needs;
- `tc.pair_rows_no_law` (phase 0b) checks that no pair row reads or writes lawp, s or na.

J-tc-a's forward pass (§7) shows the fixed lines. No display line changes.

### 4.2 Chunk-aligned windows (CCEQ2 EQ6-T2, option (a))

Every stream's L_pair window occupies **chunk frames 300–599**, with warm-up frames 293–299 for E's 8-frame window. The per-frame loop is a static two-phase loop:
- frames 0–292 run on B rows;
- frames 293–599 run on 8B rows (B main plus 7B pair rows, his shifted stream from the declared cache).

**Static shapes hold within each phase**, so CUDA graphs and `torch.compile` apply.

A stream with a gap inside 293–599 contributes no L_pair term in that chunk. It is masked, and its share is logged (`tc.pair_masked_share`). The negatives (64 × 7 × 307 × 49 fp32, ≈ 27 MB) are prefetched with the batch.

**Label:** "L_pair windows sit at chunk frames 300–599; window position is not a mechanism variable." The memory row stays ≥ 11 GiB, with no +0.35 GiB.

### 4.3 The keep-weight scope of the null (CCEQ1 EQ6-m2)

- **Label** (beside J-tc-inn and J-tc-a, and beside `tc.source` in B.10): "the compensator contrast (J-tc-inn), and the draw-minus-ghost contrast (J-tc-a), are exactly null-centred where the write weight is fixed given the past at source time: keep rows off and the singular-evening level off. Elsewhere they also carry the covariance of her change with the write weight, at lags within the detector's 8-frame window."
- **`tc.inn_null`** (ER5 v10.3-15): a synthetic confounded generator (his hazard reads his own and her past) at keep on and keep off, for J-tc-inn and J-tc-a. It prints the residual contrast per lag and per type. It is an acceptance test at keep off (|residual| within the Monte-Carlo-free expectation on enumerated schedules) and a print at keep on.
- **The source-time weight, as a diagnostic only:** `tc.contrast_ms`. On each gate checkpoint, one forward-only pass recounts the contrast with every source weighted by its own m_s (F_s-measurable, identical for the paired rows), b = F_α(m_s · src_s), and prints it beside the trained contrast. It is read by nothing and never trained. Making it a trained arm would add a gate cell for an engineering choice that no row reads, so it is not booked.

### 4.4 The remaining EQ6 items

- **Wording (CCEQ1 EQ6-m1):** "the positive part alone removes almost nothing; CCEP1's `both` arm carries the same signed innovation; the compensator form is preferred for its nesting and unweighted actual row."
- **KS per seat and per type (CCEQ1 EQ6-m3):** printed beside every J-tc-inn and J-tc-a result.
- **Beside TC7 (CCEQ1 EQ6-m4):** "her compensator enters his law's address; it is her forecast of her own changes, read by no act."
- **Interface (CCEQ1 EQ6-m5):** `pair_rows = 7`, the warm-up frames and `sch` carrying ρ_{ι,k} and T_e are ER5's v10.3-7 and -8.
- **T_e cap (CCEQ2 EQ6-T4):** "if the cap binds on more than 5 % of chunks after warm-up, report `tc.band_alive` per (ι, k) beside every L_time result"; never adjusted by loss.
- **One V1 (CCEQ2 EQ6-T5):** EQ6 reads §3's stage. Its pair-row voice rule reads the shared voice-masked cache (+0.75 and ≈ 36 GB only if it fires).
- **CCEQ3 labels:**
  - O7 cell: "under `tc.source = innovation`, her own expected-but-absent change mass is written as compensator rows whatever `self_nonarrival` is; results split by `tc.source` and by `self_nonarrival`, never pooled, never reported against `omission.stings`";
  - "under J-tc-inn the drawn row's ∅• column is also counted against her compensator; J-tc-inn's `nonarrival` results are never pooled with main's";
  - registry: β̄ and T_e's bounds are "engineering, never Rule A".

### 4.5 Price at +10 % (CCEQ2 EQ6-T3; my arithmetic)

- One run: 3.52 (3.36–3.68).
- **Lean net of 0b: 15.6 (15.0–16.2)**, plus `tc.inn_null` and `tc.contrast_ms` at 0.15, gives **15.7 (15.1–16.3)**.
- Two-seed: 19.25.
- Home: ≈ 17.3 h on a 4090 and ≈ 24.2 h on a 3090 (κ̂ 1.10 / 1.54).

CCEQ2's 15.7–16.4 agrees within 0.1 at the top.

---

## 5. J-tc-a: what it is, why it is one-way, and what it costs

### 5.1 The source: draw and ghost rather than a difference

CCEQ1 and CCEQ3 proposed carrying J-ct-a's source over as [u°]₊, [u°]₋, the positive and negative parts of σ(W_e[c^z]) − σ(W_e[ẑ^act]). Two reasons favour the draw-and-ghost form here:
1. **The difference is not null-centred given the past.** Its conditional mean is E[σ(w(ẑ + sε))] − σ(wẑ), which depends on ẑ and ŝ through the map's curvature. *Private check, not evidence (ghost.py; Gauss–Hermite):* at ŝ = 1 it ranges from −0.147 to +0.041 over ẑ ∈ {−2, …, 2}. Through the past, the lift on [u]± rows is then confounded with his later events. In the timed family the change map is a hard threshold, so the twin's change bit is a deterministic function of the past while the draw's change probability is not (0.03 to 0.36 over ẑ ∈ {0, 0.5, 0.9} at ŝ = 0.5).
2. **A ghost is an exact placebo.** ê(ε) and ê(ε′) have the same conditional law given the past F_{t−1}, because ε and ε′ are i.i.d. and independent of F_{t−1}. Only the rendered one can reach him. So under the null "her draw does not move his later changes", E[ê(ε)·w·e•_{t+ℓ}] = E[ê(ε′)·w·e•_{t+ℓ}] for any F_{t−1}-measurable weight w, at every lag ℓ ≥ δ, at any hazard, with no calibration assumption.

    This is stronger than J-tc-inn's identity, which needs her law calibrated. Its scope is the same keep-weight scope (§4.3), because m can depend on the rendered draw through her own surprise.

Both rows are non-negative typed changes, so no sign split is needed. They use the same change definition as her lived changes, so CCEQ1's "finite difference" label does not apply.

**Train against live (label).**
- In training, ε_t is EN3's implied draw: her recorded deviation from the head's mean, clipped. So the draw rows are close to her recorded changes as the head sees them. On Seamless that is a proxy, as every key is.
- Live, the draw is randomised and the contrast is an intention-to-treat estimate.
- The ghost is a never-rendered draw of the head's law in both.

**What J-tc-a does not write.** Her recorded changes as source rows (as J-ct-a), and her compensator (J-tc-inn's). Her own timing is held in her clock and law, which read h^χ.

### 5.2 The one-way partition (by induction; certificate (a))

Let 𝓗 be the draw and ghost rows of C (every q, every lag), of the ring and of the traces. **Claim:** for every t, everything in the following list is a function of the inputs, the draw record and the non-𝓗 state only:
- h^χ_t, code°_t, her law S°_t;
- the marks' laws S^{χr}_t, the marks ∅^r_t and clocks s^r_t;
- the rate a^C_{t+1}, the gain ς, the keep flag;
- the act draw for t + 1;
- every non-𝓗 entry of C_{t+1}.

**Induction step:**
- **Non-𝓗 entries of C_{t+1}** are written from five things: (i) their own past values; (ii) a^C from h^χ; (iii) m from ς(h^χ) and the flag from aux(h^χ); (iv) the e• and exposure rows of b, χ (his typed changes from his inputs, his mark from S^{χ•}); (v) the target columns e^r, x^r (each person's changes, from inputs, and marks from S^{χr}).
- **h^χ** reads χ∘ ⊙ log C (non-𝓗 only) and Λᵀ(χˢ∘ ⊙ b). In that sum Λ's rows are weighted by masked traces, so only Λ's non-draw rows enter, and Λ's E and T quantities sit in the exposure rows. mLN's statistics run over kept entries only.
- **The act head** reads sg(code°_{t−1}) (h^χ), her own past inputs and κ°.

None of these touches 𝓗. 𝓗 is written from outside and read only by h, which serves his forecast and his read's law.

**Each masking step is necessary.** Remove any one of the following and a perturbation of 𝓗 reaches the act within two frames:
- χˢ∘ before the sum;
- χ∘ on log C;
- mLN's kept set;
- a^C from h^χ;
- ς from h^χ;
- the flag from h^χ;
- **the marks timed by S^χ:** with ∅• timed by h, his mark column reads 𝓗, and his rows of C and h^χ then follow;
- code° from h^χ.

**Tests (phase 0b):**
- `guard.act_reader` at certificate (a) (ER5 §2.5): substitution of every 𝓗 leaf, plus the traced-graph check;
- **`guard.tca_one_way`:** arbitrary values written into 𝓗 at a random frame of a synthetic 600-frame life leave code°, the act record, a^C, m, ∅^r, s^r and every non-𝓗 entry bit-identical at every later frame;
- `p3.tc_a_state` (the P3 door on the J-tc-a state);
- `tc.nonneg_counts`.

**Partition boundaries (labels).**
- **Live, her rendered act re-enters her inputs at t + 1** (v10.2's `reenter`). Her later frames, her lived changes and his realised responses are then realised data. His rows of C hold his realised response to her draws, with its size printed and not required to be zero. That is the record's ruling (O5-9's class, carried as O7-10 below).
- **"One-way in the state, not in the parameters":** MLP_c, MLP_ℓ, Λ's ω and D_θ are shared, and his targets' loss trains them through h.

### 5.3 What the contrast is, and what reads it

- **Is:** the her → him lift difference between draw and ghost rows at each lag ≥ δ. Live, it is the engine's randomised estimate of whether, and when, her own act moves his next change; on Seamless it is a proxy.
- **Read by:** his law and his forecast, through h.
- **Read by no act, row, loss or default:**
  - the act head reads code° from h^χ;
  - L_self reaches the head only;
  - no loss term rewards any of his features beyond predicting them.

**Route registry (new, under ER5's reserved O7-9…):**
- **O7-9:** "the draw-minus-ghost contrast: an estimate of her draw's effect on when he changes; read by his side only; shown at most to the operator as context, beside `seek.forecast`; never to Claude, an act head, a row, a loss or a default".
- **O7-10:** "his realised response to her rendered acts, in his rows and his inputs: data, not an estimate; size printed (`tc.draw_lift_sensitivity`)".
- **O7-11:** "a checkpoint whose lineage held an unmasked act reader, or any tc checkpoint of another source: no act head (taints)".

The instanced O6-1…20 forms hold as in J-ct-a.

### 5.4 Parameters, state, inputs, outputs, cost

| Object | Shape | Count |
|---|---|---|
| EQ6's change encoder E, γ̂, W_p, MLP_ℓ, W_r, C̄₀, γ̄, ω, Π, VIB, D_θ, L^r, B^r | EQ6's | EQ6's ≈ 1.44 M (J-tc-inn), less ≈ 20 k |
| C̄₀ (distinct) | 4 × 540 | 2,160 |
| MLP_c (shared by h and h^χ) | 2,240 → 256 → 128 (J-tc-inn 2,320) | ≈ 0.61 M |
| act head (EN3's: Conv_g, MLP_g, G_k readout as EQ4's J-ct-a) | EN3's | ≈ 0.66 M |
| **Total learned** | | **≈ 2.08 M** |

- **State per stream:**
  - C: 2,160 fp64;
  - ring: δ × 27 (81–216 numbers);
  - traces: 4 × 27 × 2;
  - EQ6's held codes, clocks, laws (lawx), window, buffer and P;
  - h^χ_{t−1}: d_h.
  - The act head's 8-frame ring of her inputs sits in v10.3's `ActDraw` path.
  - About 25 KB in total.
- **Inputs:** EQ6's (both persons' 65 cleaned features and validity per 100-ms window, presence, gap, Δt, operator rows, cached fp32 readings), plus `inp.act_draw` (v10.3-3), plus the ghost from `W.ghost` (no input).
- **Outputs:** (μ, σ²) of both persons' features at 2–30 s; her 0.1-s forecast for v10's tracker; code° (typed `ActReadable`, form `draw`, certificate (a)); her act a_t via `W.acts.draw`.
- **Cost per frame, forward, over EQ6:**
  - one more MLP_c pass, ≈ 0.61 M MAC;
  - MLP_ℓ on h^χ (small);
  - two change maps on her commanded window (E body, ≈ 2 × 0.055 M);
  - the act head, ≈ 0.7 M (in `W.acts.draw`);
  - in total **≈ +1.4 M MAC per stream-frame**. The live 10-Hz budget on the Mac is met with a wide margin.
- **Memory (B = 64, 600-frame chunks; my arithmetic, which `mem.reserved` replaces):** h^χ's activations ≈ 0.19 GiB in bf16; two extra change maps ≈ 0.3 GiB; act head ≈ 0.5 GiB. **Headroom ≥ 9.5 GiB** against EQ6's ≥ 11. The 1.8-GiB rule holds.

### 5.5 Price (my arithmetic, not measured; `perf.block_profile` replaces it)

- **One J-tc-a run** = EQ6's run at +10 % (3.52) × 1.30, which gives **4.58**. The 1.30 covers the second MLP_c pass, the two commanded change maps, the act head and the wider launch count. The extra per-frame work is about half of EQ6's MAC, but the loop is launch-bound.
- **J-tc-a trains from scratch** (taints, §1): no tc checkpoint may host an act head.

| Block | Data-centre GPU-h, central (low–high) |
|---|---|
| phase 0b: `guard.act_reader` (a), `guard.tca_one_way`, `p3.tc_a_state`, `tc.inn_null` (J-tc-a cell), `tc.draw_ghost_null`, `slot.conform.*` | 0.6 (0.4–0.8) |
| gate cell at 20 % | 0.92 (0.64–1.19) |
| full run | 4.58 (3.2–6.0) |
| second seed | 4.58 (3.2–6.0) |
| evaluation (`tc.draw_lift_sensitivity`, KS per seat and type, D19-tc) | 0.2 |
| **J-tc-a adder** | **10.9 gross; 10.3 net of 0b (7.5–13.9)** |
| one-seed form (no second seed) | 6.3 gross; 5.7 net |
| **EQ6 lean net + J-tc-a adder net** | **15.7 + 10.3 = 26.0** (CCEQ3's ≈ 23 assumed one seed and EQ4's two-stage adder) |

- **Home, the adder alone:** at κ̂ ≈ 1.15 / 1.55 (EQ6's footing with the act head's bf16 share), ≈ 11.8 h on a 4090 and ≈ 16.0 h on a 3090.
- **Set sums** (v15's footing: R once, the readings cache 0.75 booked once; none ranked, none proposed):

| Set | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| anchor 146.9 + EN2 20.75 + EQ6 lean (this file) 15.7 + cache 0.75 | **184.1** | 9.97 / 12.27 / 15.34 |
| the same + J-tc-a adder 10.3 | **194.4** | 10.53 / 12.96 / 16.20 |

---

## 6. Training data and objective

**Data.** The Seamless Interaction train split, through training/data/README.md's features and loader.py's shapes:
- both persons' 65 features and validity per 100-ms window;
- after this file's offline input stage (§3), materialised once before R's pre-fit;
- 600-frame chunks, B = 64, one epoch per full run;
- dev split for phase 0a only, stratified by vendor.

No data were opened for this file.

**Objective** (EQ6's, with J-tc-a's routing and EN3's act term):

L = Σ_r NLL(features^r_{t+τ} | μ^r_t(τ), σ^{2r}_t(τ)) + λ_time [L_time°(S°) + ½ L_time•(S•) + ½ L_time•(S^{χ•})] + L_type + λ_pair L_pair + β_VIB KL + L_self

- **Routing:** her targets and her law read h^χ; his read h. His change times are scored under both his laws at fixed halves, so the marks' law is trained too (an engineering constant; never Rule A).
- **L_self** is EN3's likelihood of her own recorded command under (q̂, ẑ^act, ŝ) at the implied draw. It reaches only the act head, whose input is sg(code°).

**Why this objective fits the Principles:**
- **P1, P2:** continuous features only; no label or named variable enters. Change, type and timing are learned definitions.
- **P3:** her state reads him through her own R. His raw values do not reach her state at step time (the door, with its offline label and the bound test, §3.3). Nothing bounds mirroring.
- **P4:** Claude reads no state. The only export is v10's, from code°.
- **P5:** every component has an ablation prediction written before it is built (§8).
- **P6:** nothing optimises his expressions. His features are only predicted. The act head is trained to reproduce her own commands. The draw-minus-ghost contrast is read by no act, row or loss.
- **P10:** one likelihood objective over both persons' futures; the act head is its own-command term.

---

## 7. Forward pass (J-tc-a; v10.3 `Family.step`; 29 lines from `def` to `return`)

```python
def tca_step(inp, sch, st, W, cfg):                                       # J-tc-a (tc.source = draw); rows: B main, then 7B pair rows on chunk frames 293-599 only
    st = tree_where(inp.reset, W.init_state(), st)                        # a life's birth only: C <- C0; ring, traces, ages, buffer, P zero
    C, ring, b, chi, xb, s, win, lawx, buf, hx, pprev, P = st             # C [B,L,27,20] f64; s [B,2]; lawx: both persons' laws from h^chi
    f, v = inputs.clean(inp.f_raw, inp.face_present)                      # features cleaned offline in phase 0a (V1, V2; section 3)
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)   # [B',2,8,49]
    xi = W.E.last(W.E.body(win).float())                                  # [B',2,32]
    um = sch.rho[:, None, None] * W.gamma_hat() * (xi - xb); q = um.pow(2).sum(-1)
    eps = st_hard(q.detach() >= 1, sigmoid(log(q + 1e-12) / sch.Te[:, None])) * inp.pres   # [B',2]
    xb0, xb = xb[:B, 0], xb + eps[..., None] * (xi - xb)                  # line (1·tc-a): held code; her previous held code kept for the draw
    ep = cat([eps[..., None] * softmax(W.Wp(um), -1), zeros_like(eps)[..., None]], -1)   # [B',2,9]; pair rows: na = 0, no law (EQ6-T1)
    lS0, lS1 = (W.law.logS(lawx.double(), a.double()) for a in (s, s + W.Dt))   # [B,2]; main rows only; fp64 before logS
    na = W.o(inp.u) * inp.pres[:B] * (1 - eps[:B].detach()) * (lS1 <= log(.05)).float()   # both marks timed by the laws of h^chi
    s1 = (1 - sch.gap)[:, None] * (1 - W.pc_gate(inp.pres[:B] != pprev, inp.u)) * (1 - eps[:B].detach()) * (1 - na) * (s + W.Dt)
    e, d = cat([ep[:B, :, :-1], na[..., None]], -1), inp.act_draw         # [B,2,9]; ActDraw for t, formed after t-1 from sg(code°_{t-1})
    eh = [W.change_of(win[:B, 0], W.frame_cmd(d.q, d.z_act + (d.s / 2).exp() * z, inp.m_her), xb0).detach() for z in (d.eps, W.ghost(inp.stream, inp.frame))]
    src, xe = cat([eh[0] * d.valid, eh[1] * d.valid, e[:, 1]], -1), W.exposure(v, inp, inp.u)   # [B,25]: draw, ghost, his changes and mark
    dt = cfg.step_time(inp.dt, sch.gap, inp.u); C0 = W.C0() if cfg.pull_on(inp.u) else 0.0
    rate = clamp_min(softplus(hx @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u)   # from h^chi
    C = C + expm1(-dt[:, None] * rate).double()[..., None, None] * (C - C0) + W.outer(buf, inp.keep_n).double()   # line (2·tc-a)
    ring, old = W.ring_push(ring, src, xe[:B], sch.gap); b1, chi1 = W.traces(b, chi, old, sch.gap)   # dead time delta; F_alpha
    P = W.pair_accumulate(P, ep, xe, sch.pair)                            # chunk frames 300-599 only (static two-phase loop)
    lC = log(C + W.gbar()).float(); Lam = W.contrast(lC)                  # [B,L,27,20]
    h = W.mlpc(mLN(cat([lC.flatten(1), einsum('blij,bli->blj', Lam, b1).flatten(1)], -1), None))   # his side: every row
    hx = W.mlpc(mLN(cat([(W.chic * lC).flatten(1), einsum('blij,bli->blj', Lam, W.chis * b1).flatten(1)], -1), W.kept))   # h^chi
    lawx1, law1 = W.law(hx.float()), W.law(h.float())                     # her law and both marks' laws from h^chi; his read's law from h
    mu, var, cd_her = W.read((hx, h), xb[:B], (lawx1, law1), s1, inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))   # line (3·tc-a); code° from h^chi
    buf = ((1 - sch.gap) * W.sing(hx, inp.u), b, chi, e, xe[:B])          # gain from h^chi; moment t written at t+0.1 with its own flag
    aux = dict(lawp=lawx, s=s, eps=eps[:B].detach(), na=na, xb=xb[:B], mu01_her=W.mu01_her(hx, xb[:B], lawx1), rd=inp.rd_index, P=P)
    return (cd_her, mu, var, aux), (C, ring, b1, chi1, xb, s1, win, lawx1, buf, hx, inp.pres[:B], P)
```

**Notes on the code:**
- **`W.change_of(window, frame, xb0)`** is line (1)'s change map, with her current frame replaced by `frame`:
  - it uses E's body, γ̂·ρ, the forward hard threshold and W_p's softmax;
  - it runs under the same `sch` constants and is detached;
  - it returns [B, 8].
- **`W.frame_cmd`** builds the reading-space frame [q̂; c^z; m°].
- **`W.ghost`** is a counter-based (Philox) truncated normal at ±ε_max, keyed by stream and frame.
- **Static rows in phase 2** (frames 293–599): EQ6-T1's fix is lines 10–14. Pair rows never touch lawx, s or na.
- **`Family.act_reader('draw', st)`** returns `ActReadable(cd_her, form='draw', cert='not_formed_with', …)`. The harness's `W.acts.draw` runs EN3's head on it after the step, and `inp.act_draw` carries the result into step t + 1 (v10.3-3). Her act re-enters through `reenter`. No draw is made on a gap frame.
- **`W.chic`, `W.chis` and `W.kept`** are χ∘, χˢ∘ and mLN's kept set; `W.read` routes h^χ to her targets and h to his.

**Recipe:**
- AdamW at v10's settings; C, the rate and logS in fp64; MLP_c in bf16; D_θ in fp32; TF32 off.
- C is checkpointed every 50 frames.
- First a gate cell at 20 % (one seed), then the full run and the second seed, all from scratch (taints).
- Phase 0b's J-tc-a group passes before the gate.

---

## 8. Baselines, tests and ablation predictions (none run)

**Baselines** (the harness's; not re-booked): v10's GRU, Mamba-2, GDN and linear attention; persistence and the per-stream mean; EQ6 main and J-tc-inn (same family, same cleaned inputs); J-ct-a as filed (EQ4; 1,872 distinct entries against J-tc-a's 2,160, within 15 %, no equal-state cell booked). All read the same cleaned features (`fair.same_inputs`).

**Tests added** (phase 0b, synthetic; acceptance tests, not tuned on, not evidence):

| Family | Tests |
|---|---|
| EQ5 | T3 in `guard.act_reader` (b); `num.envelope_forward_equal`; `iv.envelope_grad_exact`; `iv.flat_dof`, `iv.lived_share` (logs) |
| EQ4 | `p3.debleed_bound`; the V2 placebo printed; `data.vendor_from_validity` |
| EQ6 | `tc.pair_rows_no_law`; `tc.pair_masked_share`; `tc.inn_null` at keep on and off; `tc.contrast_ms` (diagnostic) |
| J-tc-a | `guard.act_reader` (a); `guard.tca_one_way`; `p3.tc_a_state`; `tc.nonneg_counts` |

J-tc-a also gets **`tc.draw_ghost_null`**: a synthetic closed loop with his hazard independent of her rendered act. At keep off, the draw-minus-ghost lift difference has expectation zero at every lag ≥ δ, on enumerated schedules. At keep on, the residual is printed.

**Ablation predictions** (Principle 5; written before anything is built; predictions, not results):
1. **One-way partition.** `guard.tca_one_way` holds bit for bit. Removing any one of the eight masking steps in §5.2 makes it fail within two frames.
2. **Draw against ghost, live-style synthetic loop.** On a synthetic loop whose partner's change hazard rises by β at lag ℓ* after her rendered change, the draw-minus-ghost lift difference at ℓ* rises monotonically with β, and is centred at zero at β = 0 with keep off. The ghost rows' lift does not move with β.
3. **Removing the draw rows (ghost and his rows only), on Seamless.** His-target NLL at 0.3–3 s worsens, by about the her → him share that EQ6 main's her-source rows carry. Her-target NLL changes only through shared parameters, within seed spread. Her side never read those rows.
4. **Against J-tc-inn on Seamless.** Her-target NLL is equal or slightly worse in J-tc-a: her code loses her own source rows and the her → him contingency, as B4″ prices EQ5's guard. His-target NLL is similar.
5. **The marks timed by S^χ rather than S.** With the mask removed from the marks' law only, `guard.tca_one_way` fails through his mark column. With it kept, his-target L_time changes by less than the seed spread.
6. **EQ5's Schur prior.** In early-life cells (`iv.lived_share` < 0.5), her own-target NLL moves by less than seed spread against EQ5 as filed, and T3 fails for the filed prior on every gate checkpoint where the population's her–his key correlation is non-zero.
7. **V2's lag signature.** Columns flagged by EQ4's filed level test and not by the signature show lagged co-modulation that peaks at 3–30 frames (accommodation-like) rather than at ô. Columns flagged by the signature show a peak at ô ± 1 that the placebo lacks.

---

## 9. Every objection from the EQ critics against EQ4, EQ5 and EQ6, with its repair

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEQ1 EQ5-m1 | the leak bound can exceed 10⁻⁵ at ρ_min near a rank change | per-state tolerance with the bound printed; > 10⁻³ reported "near a rank change"; rank-change states in the guard | §2.4; §1 |
| 2 | CCEQ1 EQ5-m2 | the stop-gradient on X biases the flat path's gradient | envelope form for Q♭ and N♭ with X, Z stopped; derivative equal under `num.sg_transparent`; two tests | §2.3 |
| 3 | CCEQ1 EQ5-m3 | exact partialling costs 48 effective rows per (b, s) | `iv.flat_dof` and its share logged; label beside ι°, ν° | §2.4 |
| 4 | CCEQ1 EQ5-m4; CCEQ3 §3.5 (prior) | the prior's his-side moments carry the population's her effect | S₀^{[∘]} as the her-span part (Schur), T3 in G_f; birth label "given her keys"; O6-21 closed at the population level | §2.1 |
| 5 | CCEQ1 EQ5-m5 | ζ is a schedule fact | wording: "a schedule fact (R-N3), one scalar per (b, s)" | §2.4 |
| 6 | CCEQ1 EQ5-m6; CCEQ2 EQ5-T4; CCEQ3 §3.5 (definitions) | v10.2's guard refuses Γ♭; three guard definitions across files | every guard stated against ER5's one definition; EQ5 at certificate (b) with T1–T3 | §1 |
| 7 | CCEQ2 EQ5-T1 | 10⁻⁵ marginal on fp32 moments | fp64 her block, tol₀ 10⁻⁵; pre-registered fallbacks | §2.2 |
| 8 | CCEQ2 EQ5-T2 | early-life emptiness | label; `iv.lived_share` logged | §2.4 |
| 9 | CCEQ2 EQ5-T3 | memory at the first gate | booked: ≈ 2.8 GiB with fp64 (passes); fallback order | §2.2 |
| 10 | CCEQ2 §6 | the price is on a FLOP footing | launch footing: lean ≈ 41.8 gross / 40.8 net; gates ≈ 10.4 | §2.5 |
| 11 | CCEQ3 §3.5 (CI-1) | CI-1 is realised response, not an open route | relabelled; CI-2 at certificate (a) | §2.6; §1 |
| 12 | CCEQ3 §3.5 (`omission.stings`) | a placement sentence owed | printed | §2.6 |
| 13 | CCEQ1 EQ4-m1 | V1 counts her own sound as bleed | fit spans restricted by her VAD and voiced share; share-to-floor printed | §3.1 |
| 14 | CCEQ1 EQ4-m2 | V2's level test fires on the clipped energy | d̂ against placebo-transformed frames; d̂ diagnostic except a suppression gate | §3.2 |
| 15 | CCEQ1 EQ4-m3 | the +44-token footing | label kept; does not arise under v10.3-4 | §3.3 |
| 16 | CCEQ1 EQ4-m4 | u° is a finite difference | label for J-ct-a; J-tc-a's source is a lived-definition change | §3.4; §5.1 |
| 17 | CCEQ1 EQ4-m5; CCEQ2 EQ4-T1 | the interface; debleed at step time | ER5's v10.3-4 (offline, once); this file's stage as [P-ER6]'s form | §3 |
| 18 | CCEQ2 EQ4-T2 | vendor inferable from validity | kept-column table printed; `data.vendor_from_validity`; comparison label | §3.4 |
| 19 | CCEQ2 EQ4-T3, T4 | prefetch size; J-ct-a's adder | no repair needed (CCEQ2's ruling); kept | — |
| 20 | CCEQ3 §3.4 (V2 criterion) | V2 cannot tell a leak from accommodation | lag signature plus placebo plus size floor; slow co-modulation printed; label | §3.2 |
| 21 | CCEQ3 §3.4 (door) | the pinned door cannot see the offline subtraction | `p3.debleed_bound`; door label | §3.3 |
| 22 | CCEQ3 §3.4 (K4) | K4 per vendor after V2 | label and per-vendor flip check | §3.4 |
| 23 | CCEQ3 §3.4 (`fair.same_inputs`) | the kept-column table must be checked | checked in `fair.same_inputs` | §3.4 |
| 24 | CCEQ1 EQ6-m1 | "removes almost nothing" is about the positive part | wording | §4.4 |
| 25 | CCEQ1 EQ6-m2 | the null needs the write weight fixed given the past | scope label; `tc.inn_null` at keep on and off; `tc.contrast_ms` diagnostic; carried to J-tc-a | §4.3; §5.1 |
| 26 | CCEQ1 EQ6-m3 | calibration relative to her state | KS per seat and per type | §4.4 |
| 27 | CCEQ1 EQ6-m4 | the compensator addresses his law | TC7 label | §4.4 |
| 28 | CCEQ1 EQ6-m5 | interface items | ER5's v10.3-7, -8 | §4.4 |
| 29 | CCEQ2 EQ6-T1 | the law, mark and clock lines do not broadcast | run on `[:B]`; pair rows s ≡ 0, na ≡ 0; `tc.pair_rows_no_law` | §4.1; §7 |
| 30 | CCEQ2 EQ6-T2 | per-stream windows break static shapes | chunk-aligned windows, two-phase static loop; masked share logged | §4.2 |
| 31 | CCEQ2 EQ6-T3 | +5 % is low | +10 % (+5 to +15); lean 15.7 net | §4.5 |
| 32 | CCEQ2 EQ6-T4 | the T_e cap | pre-registered `tc.band_alive` report | §4.4 |
| 33 | CCEQ2 EQ6-T5 | two V1s | one V1 (§3) | §4.4 |
| 34 | CCEQ3 §3.6 (`self_nonarrival`) | compensator mass written whatever `self_nonarrival` is | label; results split | §4.4 |
| 35 | CCEQ3 §3.6 (∅•) | ∅• counted against the compensator | label; never pooled | §4.4 |
| 36 | CCEQ3 §3.6 (β̄) | β̄ an engineering constant | registry | §4.4 |
| 37 | CCEQ1, CCEQ3 (joins) | J-tc-a owed: written, counted, priced | three lines, 935 / 955; 1,038; adder 10.3 net; certificate (a); routes O7-9…11 | equations; §5 |

---

## 10. Comparison with existing operations

- **Attention:** it attends over a window by content. J-tc-a keeps a fixed-size, decayed table of who-changes-after-whom at four lags, read through logs. Its her → him rows come from a randomised source with a matched placebo. Attention has no notion of an exposure denominator, a waiting time, or a source the model randomised itself.
- **SSMs (S4, Mamba):** a selective linear recurrence over a latent. Lines (1) and (2) are a gated linear recurrence (decay a^C, gated write m), but the state is a typed co-occurrence table with exposure marginals and per-person clocks. It reads as an observed-over-expected contrast and a survival law, which a diagonal SSM state does not represent without learning them implicitly.
- **Linear attention and fast weights:** line (2) is a decayed outer-product write (Katharopoulos's form with a denominator, as CCEP1 wrote for EP4), with Λ read through logs. What is new here is the partition: two disjoint row sets of one fast-weight matrix, one read only by a masked readout. Fast weights have no such one-way split.
- **LSTM / GRU:** gated cells carry everything in one vector; no part of their state can be certified unread by a downstream head. h^χ is exactly that certificate.
- **NTM / DNC:** content- and location-addressed memory with learned read and write heads. Here the address is the event type and the lag, fixed. The read mask is structural, not learned, which is what makes certificate (a) checkable bit for bit.
- **Against EQ5:** a solve partials her keys out (certificate (b)). Counts cannot partial, so J-tc-a keeps her draw rows apart instead (certificate (a)). The draw-and-ghost pair is the count-state analogue of a randomised instrument with a placebo arm.

---

## 11. Ingredients, and what was left out

| Ingredient | Source | Where |
|---|---|---|
| EQ6's three lines, change definition, clocks, survival law, compensator scope | EQ6 (X2 I29, I9, I7; X3 C3, B5, B7, B8, A8, A9) | (1·tc-a), (3·tc-a) |
| J-ct-a's one-way partition (masked lift, rate and gain from h^χ, mLN over kept entries) | EQ4 §7 (EP2's priced sketch) | (2·tc-a), (3·tc-a); §5.2 |
| EN3's act head and implied draw | EN3; EQ4's (3·ct-a) | (3·tc-a) |
| a never-rendered draw as placebo | the randomised-trial placebo arm; the intention-to-treat contrast (CCEQ1's reading of J-ct-a as ITT) | (2·tc-a); §5.1 |
| Frisch–Waugh–Lovell partialling; Schur complement as the maximal invariant | EQ5; CCEQ1's derivation (Robinson 1988; Chernozhukov et al. 2018, from memory) | §2.1 |
| envelope (stationarity) form of a profiled solve | CCEQ1 EQ5-m2 | §2.3 |
| power-spectral subtraction; channel selection | Boll 1979 (from memory), via CCEQ1 | §3 |
| lag-signature criterion; placebo pairing | CCEQ3 §3.4; CCEQ1 EQ4-m2 | §3.2 |
| the guard definition, typed door, act-draw record, lineage | ER5 v10.3-1, -2, -3, -9 | §1 |

**Left out, deliberately:**
- J-ct-a's [u]± difference as J-tc-a's source: not null-centred given the past (§5.1).
- Her recorded changes and her compensator as J-tc-a source rows: they would put her lived source in 𝓗's place, or leave an unmasked her → him estimate on her side.
- The m_s weight as a trained arm: diagnostic only (§4.3).
- fp32 moments with a 10⁻⁴ tolerance as the first choice: a fallback only (§2.2).
- "r̂ alone" for V2's energy column: the placebo d̂ is taken (§3.2).
- Any change to EQ4's J-ct-a lines: EQ4 is frozen. The twin form's past-dependent mean is recorded as open (§13).

---

## 12. Settings rows (the [P-ER6] column for B.10; nothing decided; no default)

| Switch | [P-ER6] (EQ5, EQ4, EQ6 as closed here; J-tc-a) |
|---|---|
| No-place list (incl. L25, L27) | no place: no row reads C's draw or ghost rows, h, Γ or Γ♭, or any contrast (`rows.no_place`) |
| `seek.forecast`; L27's handle note | **EQ5:** the placement sentence of §2.1 (T1–T3). **J-tc-a:** "an estimate of when her draw moves him (draw against ghost) is part of her state, read by his side only; no act reads it, nor anything formed with it (certificate (a)); no act is chosen by it." "On" is not representable; the record's "off" is held in no state and computed only as an evaluation, read by nothing. Every guard is broader than off. Nothing decided |
| `omission.stings` (`nonarrival`) | J-tc-a: his mark only. **"Under J-tc-a his mark is timed by his law as read without her draw rows; results split by `tc.source`, never pooled."** Her draw and ghost rows are hers, outside the switch. J-tc-a writes no compensator mass. EQ5's placement fact (§2.6) |
| `self_nonarrival` | J-tc-a: her timed mark as EQ6 (her law from h^χ); no compensator rows; split by `tc.source` |
| `mourn.drains`, `drain_scope`, `partner_maps` | J-tc-a: C ← C₀ whatever the pull, draw and ghost rows included. Scopes {whole table; his quadrants, including draw and ghost rows onto him}; live only; the change record not drained |
| `own.time` | J-tc-a: only fades (EQ6's) |
| ϑ_N | no site; J-tc-a's act head has no need term |
| K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents | K4 met on the kept columns, per-vendor label (§3.4); ∅• × whole-seat `k4_write`; the others no place |
| Singular evening; `keep_singular`; keep criterion | G5: "at most its frame's mass × n, draw and ghost rows included"; the keep flag reads h^χ only; the null's scope label (§4.3). No level chosen |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only, by decay; no place |
| The joint (pull, floor) row; prior pull | all cells representable; birth at C̄₀ (J-tc-a) and at S₀ / the partialled his-side (EQ5); none chosen |
| `attn.feeds` | no place |
| Principle 3 | for the state; door label and `p3.debleed_bound` (§3.3); `p3.tc_a_state` |
| D19 | D19-tc evaluation, read by nothing (`guard.d19e_unread`), unchanged |
| Settings this file adds | `tc.source = draw` (a family setting); `iv.flat_dtype = fp64_her_block`, tol₀, the V1/V2 thresholds, the ½ weights on his L_time (engineering, never Rule A) |

---

## 13. What could reach Claude, and what is left open

**What could reach Claude.** Nothing, as numbers or words (Principle 4). v10's export r° comes from code°, which under J-tc-a reads h^χ only and under EQ5 reads Γ♭ only (`guard.no_prompt`). Her draw reaches Claude only by changing how it processes, inside the live estimand. No fixed text is proposed.

**Left open (recorded; nothing settled here):**
1. **J-ct-a's [u]± source is not null-centred given the past** (§5.1; private check, not evidence). A ghost-row form for J-ct-a would cost tokens in EQ4's frozen lines. Whether to write it is for EQ4's owner and the critics.
2. **Train against live.** J-tc-a's draw rows hold her recorded deviation in training and a randomised draw live. The his-side contrast learned on Seamless is a proxy, and its live meaning differs (labelled; ITT live only).
3. **The ½ / ½ weights on his L_time** (his read's law and his marks' law) are an engineering constant set here. `tc.marks_law_gap` prints the two laws' divergence and is read by nothing.
4. **The per-state bound on real keys.** If `iv.her_block_min_eig` puts many early-life states "near a rank change", certificate (b) reports them, and J-iv-a's second wave waits on that report. Nothing is tuned.
5. **All prices are arithmetic:**
   - EQ5's launch factor 1.05 (1.03–1.08);
   - J-tc-a's 1.30 per run;
   - EQ6's +10 %.

   `perf.block_profile`, `perf.flat48d` and `mem.reserved` replace each.
6. **ER5's interim V1/V2 stage** becomes §3's rules once [P-ER6] is accepted. ER5 should take the placebo on the signature and the size floor into `lag_signature`.
7. **V2's 0.05 size floor and the 3–10-frame band** are EQ4's and CCEQ3's numbers, kept as pre-registered engineering. A vendor whose acoustic lag is above one frame would need the band moved before phase 0a, not after.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
