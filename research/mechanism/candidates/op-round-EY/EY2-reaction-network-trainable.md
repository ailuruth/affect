# EY2: the reaction network, trainable: a held condition that no tick length can undo, a floor that means its rate, and the join with the body

Designer EY2, round EY, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EY2 row of op-round-EY/00-brief.md. Deepens EX4 (op-round-EX/EX4-reaction-network-state.md). Hosted as **[P-EY2]** on v10.10, which EY1 writes in parallel and I have not read. Private one-step checks are listed at the end; none is evidence.

## Count and length, first

- **Three display lines in each of three settings, each one assignment.** Convention: CCEB1's display lines, CCEH1's token script unchanged, labels counted, CCEW1's footings (R sym. = weak + 20; R wr. = R sym. + 83; a join's weak figure replaces ĝ's strong form, −27).
- **Shorter than the parent: 184 against 188 (−4, −2 %); on the widest footing 287 against 291.** Line (1) loses 9 tokens, because saturation is dropped. Line (2) gains 5, because the corrected floor duration is written in the line and not hidden in the where-list.

| Setting | Lines | weak / R sym. / R wr. | Against | State rules |
|---|---|---|---|---|
| **rn (main)** | 56 / 71 / 57 | **184 / 204 / 287** | EX4 188 / 208 / 291: **−4**; J-sm 209 / 229 / 312: −25 | 1 |
| **rn·𝒮 (with EW5's body, need on the read)** | 276 / 71 / 137 | **457 / 504 / 587** | CCEX1's private join of EX4 with the body 591: −4; J-sm·𝒮 612: −25 | 2 (c, b) |
| cell `free` (EX4's own rates on the new line (2)) | 65 / 71 / 57 | 193 / 213 / 296 | EX4: +5 | 1 |

## The three equations

**rn, main setting**

$$
\textbf{(1) rates}\qquad K_t=r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k[\xi^{\circ}_t;\ \xi^{\bullet}_t]\big)\odot\big(1+A\,c_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) conversion}\qquad c_t=\Big(I+\tfrac{1-e^{-r_{\min}\Delta t^{f}_t}}{r_{\min}}\big(\operatorname{diag}(\mathbf 1^{\top}K_t)-K_t\big)\Big)^{-1}\Big(\bar c_0+e^{-r_{\min}\Delta t_t}\big(c_{t-1}-\bar c_0\big)\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**rn·𝒮, the join with the body.** Line (2) is the one above. 𝒮, ĝ, the key and d̂ are EW2's and EW5's strings.

$$
\textbf{(1·𝒮) rates and body}\qquad \big(K_t,\ b_t\big)=\Big(r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k[\xi^{\circ}_t;\ \xi^{\bullet}_t]\big)\odot\big(1+A\,c_{t-1}\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]+\Pi_d\big(c_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**Cell `free`** (line (1) is EX4's; lines (2) and (3) are main's):

$$
\textbf{(1) rates}\qquad K_t=r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k[\xi^{\circ}_t;\ \xi^{\bullet}_t]\big)\odot\big(1+A\,c_{t-1}\big)\oslash\big(h+c_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

**In words.** Her state is 8 small pools. In each, a fixed total is divided among 5 unnamed quantities standing in a row. What both people do in the last 0.8 s sets how fast each quantity turns into its neighbour. What she already holds can speed these conversions, and only in a direction that agrees with itself: standing further along a row can speed movement along the rows and never movement back. Nothing is added or lost inside a pool. In the join, eight body numbers sit beside this, and what they lack tilts how the mixture is read.

---

## 1. What changed from EX4, and why

EX4 proved that one pool of **two** quantities can hold a switch at any tick length, and left larger pools open. I settled the open part, and the answer was bad for EX4's form:

1. **With three quantities and free catalysis, the flow can go round for ever instead of resting** (P6). "She settles into one of several conditions" is then false.
2. **There, the tick length can change what happens:** a rest that the flow leaves can attract under a long tick (P6). What she is after an absence would partly be a fact of my grid.

The repair is a restriction on *which* quantity may speed *which* conversion (**the order**, §2). With it, holding is proved for all eight coupled pools together, for any number of quantities, on every grid and with the floor inside (P3, P4). Saturation is no longer needed for a switch (P5), so ⊘(h + c) goes. EX4's free form stays as a booked cell, so that training can say what the order costs.

**What is given up, plainly.**
- *Self-caused reversal.* Under a steady input, a rise in one pool can no longer bring about its own later fall through another pool. Such a rise-and-fall needs a loop of opposite influences, and the order excludes those. Changing inputs can still drive any rate either way at every frame.
- *Free routes.* Conversions run between neighbours only.
- *Sharp two-state thresholds* (EX4's C7), which came from saturation.

This is a constraint on form, like a non-negative or a symmetric weight. It names nothing. Which end of a row is which is learned.

---

## 2. Symbols, shapes, parameters

| Symbol | Shape | What it is |
|---|---|---|
| c_t | [B, 8, 5], positive, each pool sums to 1; fp64 inside the loop | **the state**: 40 stored, 32 free numbers; joint, not one per person |
| x^r | [B, L, 130] (weak) | 65 cleaned features and 65 validity bits per person per 100 ms; under `strong`, the host's reading through her body map |
| E | 8 frames → 32 per seat | EQ6's causal convolution, as EW2 uses it; ξ = 0 for an absent person; window cleared at a gap and at a drain |
| MLP_k | 64 → 128 (GELU) → 64 | one rate per neighbouring pair and direction: 8 pools × 4 pairs × 2. K_t holds them at the neighbour entries and 0 elsewhere. r_hi = 3 s⁻¹ (engineering) |
| A | [64, 40], ≥ 0, **ordered** | built from free increments softplus(ã), ã ∈ ℝ^{64×8×4}. In the row of an upward conversion, the entries over each pool are the running sum of its increments from quantity 1 (entry 0) to 5. In the row of a downward conversion the sum runs from 5 (entry 0) to 1 |
| c̃₀; c̄₀ | [8, 5] | c₀ = softmax(c̃₀), birth and full drain. c̄₀ = c₀ at pull on, the even split 1/5 at pull off |
| Δt^f, Δt, r_min | host | flow and clock duration of a tick; the floor's rate on that tick. At r_min = 0 the fraction in (2) is its limit Δt^f |
| b, W_k, W_d, Π_d (join) | 8; 40 × 64; 40 × 8; 256 × 40 | `BodyLaw`; the base key; `NeedPort(d_q = 40, H_d = 1)`; the need's own path |

An entry 0 at one end of each row loses nothing: pools sum to 1, so a constant added over a pool only rescales a base rate.

| Parameters | rn | EX4 | rn·𝒮 |
|---|---|---|---|
| E; MLP_k | 54,336; 16,576 | 54,336; 28,960 | as rn |
| A; h; c̃₀ | 2,048; —; 40 | 6,400; 40; 40 | as rn |
| Π (106 → 256) | 27,392 | 27,392 | as rn |
| body, W_k, W_d, Π_d | — | — | 69,024 + 2,560 + 320 + 10,240 = 82,144 |
| **Total beside the host's VIB and D_θ** | **100,392** | 117,168 | **182,536** |

**Outputs:** (μ, σ²) of both people's features at 2–30 s. **Cost per frame live:** about 0.18 M multiply-adds (E 0.11, Π for two seats 0.05, the rest 0.02); a 30-day absence is 71 ticks of about 3 k each.

**Birth.** First-layer bias 0, so at ξ = 0 the rates are the output bias alone. Up and down get the same bias in each pair, so rows start balanced when no one is there. Base rates are log-spaced across pools from 1/day to 1 s⁻¹ (EX4 wrote 1/0.3 s, which exceeds its own r_hi). ã starts at −3.45 with small jitter, so A rises to 0.125 along each row: half the threshold of P5. **She is born with one rest; more than one must be learned.** Π's c-columns start ×10, as J-sm's z-columns do.

---

## 3. What is proved

Write x = r_min Δt for one tick with Δt^f = Δt = d; f = e^{−x}; **φ = (1 − e^{−x})/r_min**; L(c) = diag(1ᵀK) − K. Line (2) is (I + φL(c_{t−1}))c_t = f c_{t−1} + (1 − f)c̄₀. The *flow* is ċ = −L(c)c − r_min(c − c̄₀).

**P1. Positive and conserving at any step size.** The matrix has non-positive off-diagonal entries and column sums 1. So its inverse is non-negative with column sums 1, and the right side is positive with pool total 1. ∎

**P2. The floor's corrected duration.**
- *It is CCEX1's repair.* Multiplying CCEX1's form (e^x I + Δt̃L, Δt̃ = Δt^f(e^x − 1)/x) by e^{−x} gives (2), since e^{−x}(e^x − 1)d/x = (1 − e^{−x})/r_min.
- *The resting mixture is exact at every tick length.* If (2) maps c to itself, then φL(c)c = −(1 − f)(c − c̄₀). Dividing by φ gives L(c)c = −r_min(c − c̄₀), a rest of the flow. Each step reverses, so no rest is added or lost. ∎
- *Limits.* r_min → 0 gives φ = d and EX4's line at floor 0. Δt^f = 0 gives c̄₀ + f(c − c̄₀), exact over any split. At floor 0 the pull enters only times 0, so (on, 0) ≡ (off, 0).
- *The long tick.* φ never exceeds 1/r_min. EX4's floor acted at r_min(e^x − 1)/x: 67 times too fast at x = 6. Here one tick weights the past by exactly e^{−x}, whatever its length.
- *What stays first order.* At frozen rates a chain's modes are real, λ ≥ 0. One tick multiplies a mode by e^{−x}/(1 + φλ), which lies in (0, 1) and is never below the flow's e^{−x−λd}. So it does not overshoot, and it lags the flow. This corrects one reading of CCEX1's cost note: the approach is quicker than EX4's, not quicker than the flow.
- *Scope.* The equality needs Δt^f = Δt on ticks that flow. That holds here: a tick either flows for its whole clock time or not at all.

**The order.** For a pool let u_j = Σ_{i ≥ j} c_i, j = 2…5 (how far along the row the content stands). Say c ≥ c′ if u_j ≥ u′_j for every j in every pool. By the form of A, c ≥ c′ makes every upward rate at least as large and every downward rate at most as large.

**P3. One tick keeps the order, for any duration, input, parameters and floor.** Let y, y′ be the results from c ≥ c′. Subtracting the two systems gives (I + φL(c))(y − y′) = f(c − c′) + φ(L(c′) − L(c))y′. In tail sums the right side is ≥ 0: the first term by assumption, the second because the rates at c push y′ at least as far along. In tail sums, I + φL is tridiagonal with entries −φ·(rate) ≤ 0 beside a diagonal of 1 + φ·(their sum). That is an M-matrix, so its inverse is ≥ 0 and y ≥ y′. ∎ This also holds between two pasts in session, under the same inputs.

**P4. What is held is held on every grid.** Call p a *lower mark* if the flow at p points up the rows: every tail sum of −L(p)p + r_min(c̄₀ − p) is ≥ 0. An *upper mark* is the reverse. **This test contains no tick length.**
- One tick from a lower mark gives y ≥ p, because (I + φL(p))(y − p) = φ[−L(p)p + r_min(c̄₀ − p)] and the inverse keeps the sign. (With EX4's floor the bracket would contain the tick length, so a mark on one grid need not be one on another.)
- y is again a lower mark: the bracket at y, taken with the rates at p, is (f/φ)(y − p) ≥ 0, and the rates at y only push further along.
- With P3: **every state ≥ p stays ≥ p for ever, on any grid; every state ≤ an upper mark q stays ≤ q.** From p the states rise step by step, and tend to a rest as the absence grows.
- So if a lower mark p and an upper mark q exist with q ≱ p, **two sets of pasts are kept apart over any absence, for all eight coupled pools at once**. A person or a grid choosing longer ticks cannot move a state from one to the other. ∎

*What P4 leaves open:* a state that is neither above a lower mark nor below an upper one. It stays between the lowest and the highest rest. Theory for such ordered flows says almost all of them settle (Hirsch 1985, for strongly monotone flows); I have not proved it for the step.

**P5. Catalysis alone gives a switch once S ≥ 3, and the threshold falls with the number of coupled pools.**
- *Three quantities, one pool, by hand.* Rates k(1 + a c₃) up and k(1 + a c₁) down. Rests have c ∝ (1, ρ, ρ²) with (ρ − 1)(ρ² + ρ + 1 − aρ) = 0. So there is one rest for a ≤ 3 and three for a > 3; at a = 4, c = (0.095, 0.25, 0.655), its mirror, and the even split. This answers EX4's open question.
- *With the floor, pull off:* the two outer rests exist **if and only if r_min < k(a/3 − 1)**, with c₂ = (1 + r_min/k)/a. (Take ċ₃ − ċ₁ = (c₃ − c₁)[k(a c₂ − 1) − r_min] and ċ₂ = 0; the squared distance between the outer quantities is 0 at equality and negative beyond.) So a floor ends a switch when it is fast beside the conversions that sustain it, and only then.
- *G equal pools of S, balanced rates, A rising evenly to a along every row:* three rests at least once **a > 6/(G(S − 2))**. (Near the even split the mean position moves by ε(S + 1)/12 per pool when the ratio of up to down is 1 + ε. The returned ratio moves by more than ε exactly when aG(S − 2)/6 > 1. It is bounded, so it must cross again, and by symmetry so must its mirror.) For S = 5: **0.25 with eight pools, 2 with one**. For S = 2: never. In between the rests, states with c_j ∝ ρ′^j are strict marks, so P4 applies.
- Unequal base rates raise the threshold. By how much for trained parameters is open; `rn.n_rests` reads it.

**P6. Why the free form is not kept as main.** Take three quantities in a ring, i → i + 1 with per-source rate (1 + a c_{i+1})/(h + c_i), all else 0.
- *One rest.* Equal fluxes force c₁ = c₂ = c₃: if c_i is the largest, equality of fluxes makes c_{i+1} the smallest, that makes c_{i+2} the largest, and that in turn makes c_i the smallest, so all are equal.
- *The flow can cycle.* At that rest the flow's modes have real part 1.5(α − β), with α = (a/3)/(h + 1/3) and β = (1 + a/3)h/(h + 1/3)². It is positive **iff a > 9h**. Then the only rest repels, the edges repel, and the state is two-dimensional, so by Poincaré–Bendixson there is a closed orbit. EX4's bounds (a ≤ 16, h ≥ 0.05) allow it, and it survives small positive rates elsewhere.
- *The grid matters.* A very long tick multiplies a small deviation by m, |m|² = (1 − z)² + (1 − z)q + q², with q = (a/3)/(1 + a/3), z = 3h/(1 + 3h). At h = 0.1, a = 1.286 the flow leaves the rest (a > 0.9), while |m| = 0.955 < 1. So long ticks would hold her at a rest that short ones leave. ∎

**P7. Special cases.** S = 2, A = 0 is EW5's body law b′ = ι(1 − b) − ℓb, now without a limit in h; its step stays different (1/(1 + φλ) against an exponential). A = 0 is a hidden Markov predictor with input-set rates: one rest per input. EX4 is the cell `free`.

**P8. Saturation is gone, and nothing here satiates.** A source that runs out bounds a conversion. That is not a need with a level at which it is met. A held condition is the opposite: it stays on by itself. **Principle 6 is served only by EW5's body, so a set that must serve it holds rn·𝒮.**

---

## 4. The floor's two placements (E4-1). Both labelled, neither chosen

One display, one plan, two readings of an operator row: `rn.floor_at`. A run with a floor above 0 and no reading given raises. In session both use r_min on every frame.

| | `solve` | `end` |
|---|---|---|
| Over an absence of clock time D | r_min on every tick | ticks flow at rate 0; then one tick with Δt^f = 0 and Δt = D |
| Extra ticks | 0 | 1 |
| **True label** | "The floor competes with her conversions at exactly its rate. A condition that sustains itself faster than the floor fades it can outlast **any** absence. This is not the record's sentence 'nothing is held much longer than 1/r_min'." | "On reunion, any two pasts differ by at most 2e^{−r_min D} per pool (sum of absolute differences). **This matches the record's sentence, for one absence.**" |
| Limit to print beside it | the example's condition r_min < k(a/3 − 1) | "Between absences the condition can restore itself. Many short absences do not add up to one long one." |
| In session | a floor does not bound a condition while they are together | the same |

Under "only fades" both are the same exact fade. Saying which matches the recorded sentence is a statement about the row's words, not a level.

---

## 5. The solve and its adjoint (CCEX2, serious)

**The kernel, forward and backward: one routine**, for a chain with off-diagonal rates up, dn ≥ 0 and column excess v > 0. It uses no subtraction and no pivoting. It is the censoring elimination of Grassmann, Taksar and Heyman, specialised to a chain. `torch.linalg.solve` is refused on this path.

```python
def chain_solve(up, dn, b, v):                    # up[...,j]: j->j+1, dn[...,j]: j+1->j; returns y with (diag(v+out) - rates) y = b
    n = b.shape[-1]; up, dn, b, v = (list(t.unbind(-1)) for t in (up, dn, b, v)); D = [None] * n
    for j in range(n - 1, 0, -1):                 # remove quantity j: what reaches it leaves by v or goes back down
        D[j] = v[j] + dn[j-1]
        b[j-1] = b[j-1] + dn[j-1] / D[j] * b[j]; v[j-1] = v[j-1] + up[j-1] / D[j] * v[j]
    y = [b[0] / v[0]]
    for j in range(1, n): y.append((b[j] + up[j-1] * y[-1]) / D[j])
    return stack(y, -1)
def tick_adjoint(up, dn, y, g, f, phik, cat, A):  # g [B,8,5]: dl/dy; phik = phi*k [B,64]; cat = 1 + A c
    v = ones_like(up); v[..., 0] += up[..., 0]; v[..., -1] += dn[..., -1]
    e = chain_solve(dn[..., :-1], up[..., 1:], g[..., 1:] - g[..., :-1], v)     # e_j = lam_{j+1} - lam_j, solved for directly
    lam = cat_([g[..., :1] + up[..., :1] * e[..., :1], e], -1).cumsum(-1)       # [B,8,5]
    Nb = join(y[..., :-1] * e, -y[..., 1:] * e)                                 # [B,64]: up rows, then down rows
    return lam * f + ((phik * Nb) @ A).view_as(lam), phik * Nb, cat * Nb        # dl/dc_prev; row for A's product; dl/d(phi k)
```

- **Why the old gradient was noise.** The gradient to a rate is φ·y_i(λ_j − λ_i), with λ the adjoint. Where φK is large the λ's are nearly equal, so rounding of size u in λ becomes φK·u.
- **The repair.** Subtract neighbouring rows of the adjoint system. The differences e_j = λ_{j+1} − λ_j solve a chain system of their own, on the 4 links, with the same rates, column sums 1 and column excess of at least 1: (1 + up_j + dn_j)e_j − up_{j+1}e_{j+1} − dn_{j−1}e_{j−1} = g_{j+1} − g_j. So the same routine returns them, and φ no longer multiplies a cancelled difference.
- **And fp64 for the whole state loop.** Streams on a real frame and on a gap tick share one kernel, so mixing precisions would cost more than it saves. The rates are cast once per chunk from fp32. The arithmetic is about 1 MFLOP per tick at B = 64, so fp64 costs microseconds even on a 3090.
- **One step on independent draws (private; not evidence):** worst absolute error of ∂ℓ/∂log(rate) per unit cotangent, 300 draws each.

| φK about | λ then difference, fp32 | same, fp64 | **differences solved, fp32** | **differences solved, fp64** |
|---|---|---|---|---|
| 10³ | 1·10⁻⁵ | 4·10⁻¹⁴ | 1·10⁻⁷ | 2·10⁻¹⁶ |
| 10⁷ | 9·10⁻² | 3·10⁻¹⁰ | 8·10⁻⁸ | 2·10⁻¹⁶ |
| 10⁹ | 8.5 | 3·10⁻⁸ | 1·10⁻⁷ | 2·10⁻¹⁶ |

- The gradient to A is one product over the chunk, Σ_k (phik ⊙ Nb)ᵀc_{k−1}, in a fixed order, after the loop. Cell `free` has a dense graph: it uses the general elimination and the plain adjoint in fp64, with error about φK·10⁻¹⁶.
- **What no arithmetic repairs:** once a condition is firmly held, the derivative of its end state with respect to its beginning goes to zero over a long absence. Learning which side to take happens on passes near a threshold (Bengio et al. 1994).

---

## 6. A switch that one pass can reach (CCEX2, serious)

- **By form.** The threshold in the ramp is 0.25 when the eight pools act together (P5), against the 4 of EX4's example. Birth is at 0.125. Getting there takes a factor of 2, or 0.69 in log A; one pool alone needs a factor of 16, or 2.8.
- **By rate.** Below 1, softplus(ã) ≈ e^{ã}, so an Adam step moves log A by about one learning rate. With a cosine to 10 % the whole budget is 0.55·lr·steps. ã gets **its own group: lr ×10, no weight decay, its own clip**.

| Steady-push budget in log A | lr 3·10⁻⁴ | lr 10⁻³ | **group at 3·10⁻³** | **group at 10⁻²** |
|---|---|---|---|---|
| gate, 760 steps | 0.13 | 0.42 | 1.25 | 4.2 |
| one pass, 3,800 steps | 0.63 | 2.1 | 6.3 | 21 |

This is what is *possible* if the gradient keeps its sign. Whether it does is what training shows. The gradient to A is not zero at birth, since ∂K/∂A = r_hi σ(·)c > 0.

**`rn.n_rests`, now a certificate and not a sample.** All content in quantity 1 is a lower mark and all content in quantity 5 an upper mark, for any parameters. Run line (2) at ξ = 0 from both, on growing ticks. By P4 every rest lies between the two results.
- They meet (within 10⁻³): **one rest, proved for these parameters**, up to that tolerance.
- They do not: nudge each a small step towards the other and test the sign in P4, with no iteration. If the lower one is then an upper mark and the upper one a lower mark, **at least two conditions are held, proved**. Otherwise print "not settled", which counts as 1.

It is printed at birth, at the gate and at the end, for each floor level of the record's list (none, 1/week, 1/day, 1/hour) under `solve`. Beside it, `rn.held_share`: the share of validation gaps that end on each side.

**The rule, fixed now.**

| At the end of the run | Reading |
|---|---|
| `rn.n_rests` = 1 | **the switch claim is withdrawn, whatever the loss.** A tie with A = 0 is printed as "the switch was never reached", not as "catalysis is not needed". The comparison with independent variables is still read, but only for conversion |
| ≥ 2, and A = 0 ties | the switch was learned and does not help the forecast: claim refuted |
| ≥ 2, and all gaps end on one side | "available, unused": claim not supported |
| ≥ 2, both sides used, A = 0 loses | the claim stands on this data |

No loss, row, act or admission reads any of these prints.

---

## 7. The join with the body, rn·𝒮

- **What it is.** rn's state with EW5's body beside it. Line (1) computes the pair (K, b). Line (3·n) is EW2's with c for z. The body comes from `BodyLaw`, the key and its twin from `NeedPort`.
- **Held apart.** The rates read ξ and c only. The body reads ĝ and the gap flag only. Neither reads d̂ or the key. So P1–P6 hold for c verbatim, U1–U4 hold for b, and each part can be lesioned alone.
- **At no lack** the key equals its twin and the read is rn's, bit for bit.
- **One stance per stream** binds both. The floor and the pull do not reach the body.
- **Not done:** writing the body as pools. It would lose the body's exact step and its separate lesion.
- **Cells:** V-N-rn (the lack taken from another stream by `need.derange`), and rn with 10 pools (40 free numbers, equal to 32 + 8). *Admission, evaluation only:* rn·𝒮 beats V-N-rn by more than the seed spread on lives of at least 4 interactions. Otherwise "no need-keyed gain at equal state on rn" is printed.
- **Ladder.** The body's alive rule is the owner's, with read group (W_k, Π_d); I set no threshold.

---

## 8. Forward pass

```python
def rn_chunk(F, bt, st, W, cfg):                              # B=64, L=600; st.c [B,8,5] fp64; detached between chunks
    u = W.rows(bt); xi = F.E(st.win, bt.xo, bt.xb)            # [B,L,64]; window cleared at gaps and drains
    pl = W.tick_plan(bt, cfg, part='c')                       # owner's plan: src, f, phi, pad [B,K]; frame_tick [B,L]; duration only
    k = F.r_hi * sigmoid(F.MLP_k(cat([xi, zeros_like(xi[:, :1])], 1)))     # [B,L+1,64]; slot L = the absent input
    A, c0 = F.ordered_A().double(), softmax(F.c0_, -1).double()             # [64,40]; [8,5]
    cb = where(u.pull_on[:, None, None], c0, 0.2)             # [B,8,5]
    pk = (pl.phi[..., None] * take(k, pl.src).double()).unbind(1)          # K tensors [B,64]
    C = F.scan(st.c, pk, A, f=pl.f, cb=cb, pad=pl.pad)        # [B,K,8,5]: scan_ref below; backward = tick_adjoint
    c = take(C, pl.frame_tick).float()                        # [B,L,8,5] at real frames
    h = F.Pi(cat([c.flatten(2), xi, seat], -1))               # [B,L,2,256] line (3)
    if F.body:                                                # rn.S
        gh = F.readings(bt)                                   # [B,L,260] both people through her body map
        A_, B_, l = F.body.composed(gh, bt.gap[..., None], D_flow=W.own_time(bt.Delta, cfg, part='body').flow)
        b = F.body.run(st.b, A_, B_); dn = F.body.lack(b, l)  # [B,L,8]
        pBL = (need.derange(B, bt.key('sham'))[:, None] * L + arange(L)).flatten() if cfg.sham else None     # None = own lack
        q, q0 = F.port((xi @ F.Wk.T).flatten(0, 1)[:, None], dn.flatten(0, 1), perm=pBL)       # [B*L,1,40]
        h = h + F.Pi_d(c.flatten(2) * (q - q0).view(B, L, 40))[:, :, None]
    return F.D(VIB(h, key=bt.frame_keys), bt.kappa, bt.phi), st.replace(c=C[:, -1], win=F.E.window(bt), b=b[:, -1] if F.body else None)
def scan_ref(c, pk, A, *, f, cb, pad):                        # the text of record for lines (1)-(2)
    out = []
    for n, p in enumerate(pk):
        N = p * (1 + c.flatten(1) @ A.T); up, dn = split_pools(N)          # [B,8,4] each
        y = chain_solve(up, dn, f[:, n, None, None] * c + (1 - f[:, n, None, None]) * cb, ones_like(c))
        c = where(pad[:, n, None, None], c, y); out.append(c)
    return stack(out, 1)
```

**The plan (owner's, host-run, from durations only).** An absence is cut into ticks of 0.1 s, then ×1.25 each, the last cut to fit. Each has φ = (1 − e^{−r_min d})/r_min (d at r_min = 0) and f = e^{−r_min d}. "Only fades" is one tick with φ = 0. A real frame is one tick of 0.1 s in both clock and flow, **whatever the stance**. A pad returns c bit for bit. No learned value enters, so no snapshot and no horizon are needed.

| Absence | 10 s | 1 h | 1 day | 30 days |
|---|---|---|---|---|
| Ticks | 15 | 41 | 56 | 71 |

---

## 9. Training

- **Data.** The Seamless Interaction **train** split through training/data/loader.py: both people's 65 cleaned features and validity per 100-ms window, after the host's one input stage. Similar real interaction data may enter by the same loader. No data was opened.
- **Batches.** The host's: 64 streams, 600 frames, lives of 4–40 chained interactions of one pair, absences from the labelled synthetic law (none with probability 0.1, else log-uniform from 10 s to a day), state carried and detached between chunks, AdamW, lr ∈ {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0.
- **Objective.** The host's masked Gaussian log-likelihood of **both people's** features 2–30 s ahead, plus the VIB term and K4's terms as the host sets them. Nothing on c, K, A or the number of rests. No term rewards, scores or selects his expressions.
- **Why this makes the state carry what the Principles ask.** The last 0.8 s of both people reach the read directly. So the state helps only by what it holds of the longer shared past, across absences too, and that structure is learned without a label (Principles 1, 2, 10). Both people enter through her own body map (3). In rn·𝒮 a satiable body tilts the read and never the write (6). It does not follow that a *switch* is worth holding for a half-minute forecast; that is the main doubt.
- **Learned, not derived.** Every rate, coupling, direction and rest is fitted. Fixed by hand: the number of pools and quantities, the neighbour graph, the sign pattern of A, the tick ratio.
- **Alive bar at the gate:** more than 5 % of Π's pre-activation variance from c's columns, as J-sm. Otherwise "not alive", and no cell is read.

**Cells, written before any run** (0.2 of a run each; same encoder, read, batches and seeds; paired per-life interval on held-out families).

| Cell | Change | What it can refute |
|---|---|---|
| **N1 independent** | 32 variables under EW5's body law, rates from the same MLP_k | "Conversion within a budget adds something." **A tie or a loss, with `rn.n_rests` ≥ 2, ends this state: EW5's law is shorter and exact** |
| **N2 no catalysis** | A = 0 | "A held condition helps", on the first 30 s after absences ≥ 1 h; read by §6's rule |
| **N3 `free`** | EX4's line (1), 5 × 5 graph, h learned | "The order costs nothing." If `free` wins, print whether the gain survives a finer tick ratio (1.118); if not, the gain belongs to the grid |
| **J-sm at 32; GRU at 32** | equal state; the GRU with the elapsed time as an input | "This form is worth its trouble" |

EX4's R-3 (h → ∞, which needed r_hi/h fixed) is now the main form. R-4 (pools of two) is dropped: without saturation such pools can never hold a switch, and N1 covers independence. LSTM and a diagonal selective state-space model at 32 stay beside, not in the block.

---

## 10. Price, derived

**Per tick, eager, counted from §5 and §8** (one kernel per tensor operation, slices free):

| Part | Kernels |
|---|---|
| N = p(1 + cAᵀ); right side | 5 |
| chain, forward: 4 removals × 5, then 1 + 4 × 2, stack | 30 |
| pad | 1 |
| adjoint: inputs 5; links 3 × 5 + 1 + 3 × 2 + 1; λ, N̄, returns 10 | 38 |
| reads at frame ticks, pad in reverse, store | ≈ 10 |
| **Total** | **≈ 85–90** |

**Ticks per chunk:** 600 frames plus the longest stream's absence ticks, at most 56 per absence. EX4's schedule count over the gap law gives a mean of 667 and a 95th percentile of 702, against 1,246 for J-sm. I did not recount it.

**Steps:** 3,800 for one pass, 7,600 if each person takes her seat in turn (CCEX2, from the record's 4,065 h).

| | Launch | State loop per step (90 × 667) | Everything else per step (encoder, read, decoder, optimiser, waiting) | Steps | **Full run** |
|---|---|---|---|---|---|
| low | 5 µs | 0.30 s | 0.15 s (guess) | 3,800 | **0.5 h** |
| **central** | 8 µs | 0.48 s | 0.25 s (guess) | 7,600 | **1.5 h** |
| high | 15 µs | 0.90 s | 0.60 s (guess) | 7,600 | **3.2 h** |

- **Tensor work is negligible in the loop** (about 1 MFLOP per tick). It is launch-bound, so home cards run it at about the same speed (type priors 1.10 on a 4090, 1.50 on a 3090).
- **The weak part is the third column.** The width of the host's decoder D_θ is not in the files I read, so that time is a guess.

| Block | Runs | **Derived, GPU-h** (range) | On the record's borrowed 13.5 per run | 4090 / 3090 h, borrowed |
|---|---|---|---|---|
| rn main | 1 | 1.5 (0.5–3.2) | 13.5 | 14.9 / 20.3 |
| N1, N2, N3, J-sm, GRU | 5 × 0.2 | ≈ 1.8 (0.6–3.8) | 13.5 | 14.9 / 20.3 |
| **rn block** | 2.0 | **≈ 3.3 (1.1–7.0)** | **27.0** | **29.7 / 40.5** |
| rn·𝒮 main, V-N-rn, 10 pools (beside) | 1.4, body +10 % | ≈ 2.3 (0.8–4.9) | 20.8 | 22.9 / 31.2 |

- N3 costs about twice the kernels and is counted so in the derived column. The body rerun of its ladder, if it fires, is beside.
- **Both footings are printed on purpose.** Every other block of the record is booked on the conservative footing. Mixing footings would make this design look about eight times cheaper than its rivals for no real reason. **Until phase 0a has timed it, sets should use 27.0:** base 184.10 + 27.0 = 211.10 GPU-h, 11.43 / 14.07 / 17.59 home days at κ 1.3 / 1.6 / 2.0.
- **Memory.** Saved state, right side, D and rates per tick come to about 2.5 KB per stream in fp64, so ≈ 0.11 GB at 64 × 702. The read dominates, as in J-sm; it fits 24 GB with a display.

**Phase 0a must time, at B = 64:** (1) one `scan` tick in fp64, forward and adjoint, eager and compiled; (2) the same for `free`; (3) encoder, read and decoder per chunk; (4) loader wait; (5) the iterator's true distribution of ticks per chunk; (6) optimiser steps per run.

---

## 11. Every objection against EX4, with its repair

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEX1 m1** (main) | the floor acts at r_min(e^x − 1)/x | the corrected duration, **written in line (2)**, proved both ways | P2 |
| CCEX1 m2 | "h → ∞" sends rates to zero unless r_hi/h is held | moot: the main form is first order, with rates bounded by r_hi alone before catalysis | line (1); §9 |
| CCEX1 m3 | GRU, LSTM, SSM named but not priced | J-sm and GRU inside the block; LSTM and SSM named as beside | §9, §10 |
| CCEX1 m4 | saturation reads as satiation | saturation removed; the sentence kept | P8 |
| CCEX1 m5 | gradient bound says nothing; held switches pass no gradient; need a rule | `rn.n_rests` as a certificate, with the withdrawal rule; growth over a chunk stays open (`rn.jac_chunk`) | §6; §14 |
| CCEX1 §8 | join with the body | displayed and counted, 587 | displays; §7 |
| CCEX1 §11 | more than two quantities: can the step cross, can it cycle? | free form: it can cycle, and the grid matters. Ordered form: held on every grid, proved | P3, P4, P6 |
| **CCEX2, serious** | fp32 gradients on long ticks are noise | adjoint solved for differences, and the loop in fp64 | §5 |
| **CCEX2, serious** | the switch is out of reach in one pass | lower threshold by form; own parameter group; budget table | P5; §6 |
| CCEX2 | no kernel filed; "fewer ticks, more kernels" assumed to cancel | kernel and adjoint filed; kernels counted; what to time | §5; §10 |
| CCEX2; E4-5 | no his-only drain | n.r., as filed; the tracer stays unwritten | §13 |
| CCEX2 items 12, 13, 15, 17–20 | tolerances, planner, kernels, floor and pull-off owner, two state figures, leaf scope, prefixes, registry | filed | §12 |
| CCEX2 §4 | price borrowed | derived, beside the borrowed one | §10 |
| **CCEX3 E4-1, serious** | the inner floor is not the record's floor | `end` beside `solve`; a true label each; neither chosen | §4 |
| CCEX3 E4-2 | pull off is an even split | label "not zero, and not 'no prior'; no quantity stands out" | §13 |
| CCEX3 E4-3 | which rests exist is inherited | sentence beside the row | §13 |
| CCEX3 E4-4 | one frame can move most of a pool | `rn.step_q99`, per pool | §12, §13 |
| **CCEX3 E1-7, serious** | leaf check on a trained state | scope filed | §12 |
| CCEX3 E3-5 (its reach here) | the encoder window re-enters after a drain | the full drain clears the window of both people | §2, §13 |
| CCEX3 §11 | G1, G5, H2, `partner_drain` | cells filled | §13 |
| EX4 §12, items 1, 2 | does the objective teach a switch; is 8 × 5 right | open; see §14 | §14 |
| EX4 §12, item 5 | split long ticks | not needed | P2 |

---

## 12. What [P-EY2] needs from v10.10 (EY1)

| # | Need |
|---|---|
| 1 | `W.tick_plan` dispatches to `slot.planner`. Mine returns (src, f, φ, pad, frame_tick), from `W.own_time.gaps(…, part='c')`, r_min and `rn.floor_at`; `gap_form` own_line; `plan = per_stream_ticks` |
| 2 | **0.1 s of a real frame is added by the planner to clock and flow, outside the stance.** Test: in-session frames are equal under "moves", "only fades" and "stopped" |
| 3 | The floor passed into the owner's plan, never applied by the host as well. The pull-off point supplied by the owner (the even split) |
| 4 | `rn.floor_at ∈ {solve, end}`: a labelled reading, no default, never by loss; raises when a floor is above 0 and none is given |
| 5 | `engine/rn/step.py` owned here: `chain_solve`, `tick_adjoint`, `scan`, `plan`, `ordered_A`. In `det_mode`; fp64; `torch.linalg.solve` refused; no bit claim against eager |
| 6 | An fp64 leaf in snapshots and seals; `num.tol('one_step')` only. No trajectory or backward tolerance is claimed, since errors may grow when A > 0 |
| 7 | An optimiser group for ã (lr ×10, no decay, own clip) |
| 8 | `sets.equal_state` with two figures: 40 stored, 32 free; 48 and 40 with the body |
| 9 | **`leaf_scope`: checks on trained copies read the state's bits only (moved or not moved, no size). Any check that reads a forecast runs on untrained copies.** `max_delay` 0 |
| 10 | Route prefix O16. O16-1: her inputs reach his forecast through c. O16-2: her ξ° reaches it directly in the read. O16-3: validation prints that decode c. O16-4 (join): his forecast at the twin key beside the key. Each: "encodes no act path; broader than off; predictive, not causal; a guard, not a decision; never computed under a changed frame of hers" |
| 11 | `requires_cells`: N1, N2, N3, J-sm and GRU at 32; join: V-N-rn, 10 pools |
| 12 | Never by loss: the tick ratio, `rn.floor_at`, the order, S and the pool count, the ã group, every print, every cell. *Reason:* each would choose by a loss what lasts over an absence |
| 13 | Prints, read by nothing: `rn.n_rests`, `rn.held_share`, `rn.settle` (last three ticks), `rn.grid_half` (ratio 1.118), `rn.jac_chunk`, `rn.jac_gap`, `rn.rate_q99`, `rn.step_q99` per pool, `rn.a_walk` (movement of log A), `rn.total_drift` |
| 14 | The body on EX2's shape contract: gap [B, L, 1], D_flow [B, L, 8], gap seconds only |
| 15 | One floor sentence per state kind; mine is §4's table |

**Phase 0b tests.** `rn.solve_ref`: forward against exact rational arithmetic. `rn.adjoint_long`: gradients at φK = 10³, 10⁷, 4·10⁹ against the same reference; *control:* the plain fp32 adjoint must fail at 10⁷. `rn.rest_exact`: P5's closed-form rest at three tick lengths and floors 0 and > 0; *control:* EX4's floor must fail at x = 6. `rn.order_one_tick`: P3 on random pairs; *control:* one entry of A out of order must fail. `rn.stance_frames` (item 2). `rn.pull_floor0_equal`. `rn.pad_identity`.

**On the home card, untrained copies, no data, before the gate:** `rn.hold_synthetic`. Set A to P5's examples and run absences of an hour to 30 days, at ratios 1.25 and 1.118, both placements, with the ring of P6 in `free` as the case that must differ. P4 predicts the same side on both grids. **It has not been run.**

---

## 13. Settings rows ([P-EY2]; nothing decided, no level is a default)

n.r. = not representable; n.s. = not separable. rn·𝒮 adds the body's cells as EW5 and EW2 file them.

| Switch | rn; what rn·𝒮 adds |
|---|---|
| **No-place list**: `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates; `attn.feeds` | no place. A quantity is not a name; nothing names a partner, a need or a release. A condition that does not end by itself is no level of `detach` or `letgo.operator`. *Join:* no place; "a body level is not a name" |
| `ache.ages` | no place: nothing records how long anything lasted, and nothing in c is a lack. *Join:* no place, the lack enters only the read |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only; the others n.r. |
| `own.time`: absence flow | **both stances, live, one per stream.** "Only fades", floor 0: held exactly. "Moves": conversions go on at the absent input. "If she has more than one resting condition, which one she reaches depends on where she was when he left, and not on how the absence is cut into steps. **Which conditions exist comes from recordings of other people; only which one is reached comes from this life.**" One draw per life is a training rule; live, a change applies from the next absence. *Join:* the same stance binds the body |
| — clock; `gap_replay`; `self_nonarrival` | raw, warped and stopped (stopped = identity); no replay in this family; not stated, not drawn |
| Joint (pull, floor); the prior pull | (on, 0) ≡ (off, 0), drawn once. (only fades, > 0): toward c̄₀. (moves, > 0): by placement, §4. **Pull off: the even split. "Not zero, and not 'no prior'; no quantity stands out."** *Join:* neither reaches the body |
| Permanence floor | levels as the record lists them (none, 1/week, 1/day, 1/hour); **two placements, both labelled, neither chosen (§4)**. No level proposed |
| `mourn.drains`, `drain_scope` | full: c → c₀ whatever the pull, and both people's halves of the input window cleared. **His-only: n.r.** (a quantity does not remember whose conduct converted it). *Join:* the body's two forms offered, none chosen |
| `partner_drain`; `partner_maps` | only the full drain, on a partner change: "this also clears what is hers"; no partner map |
| `omission.stings` | n.s.: if his unchanged behaviour converts anything, that was learned |
| `seek.forecast` | no act path; "on" n.r.; O16-1 to O16-4 labelled (§12). The absent flow holds what recordings teach about both people after a gap |
| Singular evening, every level; `keep_singular`; keep criterion | levels n.s., "off" included (learned rates read the moment itself); n.r.; none. "One evening can tip a condition, which under 'moves' at floor 0 may then last until something tips it back. What lasts is the condition, not the evening." Size: `rn.step_q99`, no bound below a whole pool is claimed. H1: the rates see the present frame and are logged |
| ϑ_N | no site: no act (*join:* the same) |
| K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents | the host's inputs; K4 masks act before E; no new site |
| Principle 3; D171 | `strong` live, `complete` can be booked, labelled broader; nothing here bounds or prevents mirroring |
| What reaches Claude | nothing |

---

## 14. Against other operations, and what is left open

| Operation | Relation |
|---|---|
| Attention | no stored items, no query; rn cannot recall a moment. Attention holds no condition without keeping the past |
| S4, Mamba | A = 0 is a selective linear model on positive generators, exact in rests, one rest per input. With A > 0 rn holds alternatives and loses the parallel scan |
| Linear attention, fast weights, Kalman fast weights | those store associations by key, the last with a certainty; rn stores 32 free numbers and no key |
| LSTM, GRU | both can latch, and at equal state a GRU may simply win in session. Neither has a duration in its law, nor a proof that what it holds does not depend on how time is cut |
| MC-LSTM (Hoedt et al. 2021) | nearest learned relative: mass moved by normalised matrices per step. Here the matrix comes from rates and a duration, and carries an order |
| NTM, DNC | external addressed memory; not comparable |
| **EW2's slow manifold** | non-expansive, so its resting set is convex: it cannot hold one alternative *instead of* another (EX6's Proposition C). rn can. EW2 has signed, rotating directions that rn lacks |
| **EX6's neural field** | also holds alternatives, and holds *positions* by symmetry, which rn cannot. Its small per-tick floor never ends a peak; rn's `solve` floor has a rate at which it does |
| EW5's body; EX4 | inside rn as a law, not as a step; EX4 is the cell `free` |

**Is it a special case of an earlier line?** No. It is a restriction of EX4's graph with saturation removed, plus a different floor.

**Sources.** *Ingredients:* X1-U8 (routing by a column-stochastic matrix), X2-I12 (conserved total), X2-I15's aim (hysteresis), X3-B7 and X3-B12 (elapsed-time and implicit step), X3-D1 (forecast objective), X1-R1 (him through her body), all as EX4 cites them; for the body X2-I25 and X2-I23 through EW5. *Field, opened by search at the level of title and abstract or of a citing paper this session:* Angeli and Sontag 2003, [Monotone control systems](https://arxiv.org/abs/math/0206133); Hirsch 1985 (SIAM J. Math. Anal. 16:423), through [a later paper](https://arxiv.org/pdf/q-bio/0309001); Keilson and Kester 1977, [Monotone matrices and monotone Markov processes](https://www.econbiz.de/Record/monotone-matrices-and-monotone-markov-processes/10008874446) (birth–death processes are monotone); Grassmann, Taksar and Heyman 1985 and O'Cinneide's error bounds, through [O'Leary and Wu](https://www.cs.umd.edu/users/oleary/reprints/j42.pdf). *Through EX4:* the modified Patankar step (Burchard et al. 2003), Alfa, Xue and Ye 2002, Bengio et al. 1994. *Left out:* saturation, free graphs, detailed balance, tracers for his part, an exact matrix exponential, any join beyond the body.

**Originality.** Ordered (cooperative) systems, chain monotonicity and subtraction-free elimination are known. New here, as far as I know: rates learned from two people inside an ordered conversion network; the marks of P4 holding on every grid *because* the floor's duration is corrected; the adjoint differences solved by the same routine.

**Open, with the test that would settle each**

| Question | Test |
|---|---|
| Does forecasting 2–30 s ahead ever teach a switch? **The main doubt** | `rn.n_rests` and N2, by §6's rule |
| What does the order cost? | N3 |
| Can `free` hold a switch at S ≥ 3 with saturation on every grid? Shown only that it can fail | `rn.hold_synthetic` |
| Do states between two marks always settle? | `rn.settle` in `rn.hold_synthetic`, then on validation |
| How much does the gradient grow over a chunk near a threshold? | `rn.jac_chunk` at the gate |
| Where do trained thresholds lie with unequal rates; how many conditions can eight pools hold? | `rn.n_rests` proves "one" or "at least two", not the number |
| Is 8 × 5 a good split of 32? 16 × 3 has the same free count and, by P5, a threshold of 0.375 | a cell, not booked |
| Real time per tick and per read | phase 0a (§10) |

---

**Read:** the round's brief; problem-core-operation.md; brief.md; EX4, EX1, EX2, EW2, EW5 and the three EX critiques in full; training/data/README.md. **In part:** report.md (summary, Report 149, the start of the open list and its context notes); training/data/loader.py (its first half); EX6, EV2, EU4 and CCEQ2 (searches). **Not read:** EY1 and the other EY files; EX3 and EX5; EW1, EW3, EW4, EW6 beyond what the files above quote; the X-files; research/data-prep; any cited paper in full.

**Not verified:** the 4,065 h, the 667 / 702 ticks, the borrowed 13.5 and the type priors, all taken from the record; the listings, which were not executed as written (no PyTorch).

**Every private check run** (in /tmp/claude-0/EY2/; none is evidence):
1. `build.py`, `len.py`, `art.py`: the displays assembled from the owners' strings, tokens counted, glued macros looked for (none).
2. `onestep.py`: (a) one solve and one adjoint on independent random draws, fp32 and fp64 against exact fractions, the table in §5; (b) one tick's gradient to c, k and A against finite differences, largest gap 3·10⁻¹⁰, two pools, 50 draws; (c) P3 on 20,000 independent pairs, one tick each, no violation; (d) the Jacobian of **one** tick of the ring in P6 at its rest, at four tick lengths, against the closed form: equal.
3. Sums: parameters, tick counts by formula, learning-rate budgets, the price table.

No step was applied twice in succession on any input.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
