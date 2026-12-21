# EF6: a map of discounted futures, written by its own next prediction

Designer EF6, round EF, 2026-12-21. Slot: **new field, temporal-difference learning, successor features and γ-models** (op-round-EF/00-brief.md, EF6 row, "A state that predicts discounted futures"). The state holds learned, discounted expectations of both people's future features at several learned timescales. It is updated by bootstrapping from its own prediction at the next moment, so it does not wait up to 60 s for the lived future, as EE1 does. A second map holds the spread of those futures, written by the same recursion. It is written on EE1's frozen layout wherever the layout allows.

**Read:** the EF brief (Rules, Designs, Critique); problem-core-operation.md (both decisions, especially 2026-12-21); brief.md (Goal, Principles); Report 130 and the summary in report.md, including the open-list context notes; EE1 in full; EE6 §2 (configuration table, levels, K4, ϑ_N, `own.time`, `mourn.drains`); the summaries, checklists and slot proposals of critic-CCEE1, CCEE2 and CCEE3 (G1–G4); X1 (S5, S8, R5, T1), X2 (I4, I5, I28), X3 (A3, A7, A8, B1, B3, B5, B7, B8, B11, B13, C4, D1–D4, D6); EB3's `long_reach` and CCEB1's trace repair, EC1's trace arm, where the line has already touched bootstrapping. I did not open training/data/README.md or loader.py again, because EE1's frozen layout gives every field and shape this file uses. **No data was opened. Nothing was trained, simulated or run on data.**

**Primary sources read in the original for this file:**
- Sutton 1988, *Learning to predict by the methods of temporal differences* (Machine Learning 3:9–44): eq. (3) TD(1) equals Widrow–Hoff per sequence (Theorem 1); eq. (4) TD(λ) and its trace e_{t+1} = ∇P_{t+1} + λe_t; TD(0) replaces the outcome by the next prediction.
- Dayan 1993, *Improving generalization for temporal difference learning: the successor representation* (Neural Computation 5:613–624).
- Barreto et al. 2017, *Successor features for transfer in RL* (arXiv 1606.05312), eq. (4): ψ(s, a) = φ_{t+1} + γE[ψ(S_{t+1}, π(S_{t+1}))], features playing the role of rewards.
- Janner, Mordatch and Levine 2020, *γ-models* (arXiv 2010.14496): eq. (2), the bootstrapped target distribution (1 − γ)p(s_e | s_t, a_t) + γE[μ_θ(s_e | s_{t+1})]; Proposition 1, the optimum is the normalised SR; §5.2, the trade-off between training-time bootstrap error and test-time compounding; the delayed target network as the stability repair.
- Fedus et al. 2019, *Hyperbolic discounting and learning over multiple horizons* (arXiv 1902.06865): eq. (13), ∫₀¹ γ^{kt} dγ = 1/(1 + kt), so any such discount is a weighted sum of exponentials; the Riemann sum with a bounded γ_max for stability; multiple horizons as an auxiliary task.
- Geerts, Stachenfeld and Burgess 2019, *Probabilistic successor representations with Kalman temporal differences* (arXiv 1910.02532), the abstract and set-up: a Kalman TD estimate of the SR with uncertainty.
- Kurth-Nelson and Redish 2009, *Temporal-difference reinforcement learning with distributed representations* (PLoS ONE 4:e7362), as abstracted: many exponentially discounting µAgents, each with its own TD error, sum to hyperbolic discounting.
- Modayil, White and Sutton 2014, *Multi-timescale nexting in a reinforcement learning robot* (arXiv 1112.1133), as abstracted: about two thousand predictions of sensor values at timescales of 0.1–8 s, learned online by linear TD(λ) at over 10 Hz.

Cited by name from memory, not re-read: Gordon 1995 (averagers are non-expansions, so TD with them is stable); Tsitsiklis and Van Roy 1997 (on-policy linear TD converges); Sobel 1982, Tamar, Di Castro and Mannor 2016, and Sherstan et al. 2018 (the variance of a discounted sum obeys a Bellman equation with the squared TD error as cumulant and γ² as discount); Doya 2000 (TD in continuous time); van Seijen and Sutton 2014 (true online TD(λ)); Kearns and Singh 2000 (TD's bias–variance trade-off); Sutton and Tanner 2005 (TD networks); Sutton et al. 2011 (Horde, general value functions); White 2017 (transition-dependent discounts); Momennejad et al. 2017 and Russek et al. 2017 (SR revaluation, SR-Dyna); Momennejad and Howard 2018 (multi-scale SR); Tano, Dayan and Pouget 2020 (a Laplace code over many discounts).

**Private checks** in /tmp/claude-0/EF6/ are not evidence. The text derives what each one confirms:
- chk.py: the slot-form hull bound over 2,000 random two-seat sequences of 50 steps with random discounts, forgetting, sparse keys and seat shares (no violation); V ≥ 0 over the same runs (none negative); the expected TD(0) fixed point on a random Markov chain equals (1 − γ)(I − γP)⁻¹PF (error 2·10⁻¹⁶); the variance fixed point under i.i.d. noise equals σ²(1 − γ)/(1 + γ); the worst eigenvalue of the delta-form TD step over 20,000 random sparse key pairs at β = 1, γ = 0.99 (1.39, so the delta form can grow); the slot form's one-step Jacobian is entrywise non-negative with row sums ≤ 1.
- count.py: parameters, state and multiply-adds.
- len.py: token counts of EF6's and EE1's lines in one convention.

---

## The three equations

Seats r ∈ {∘ her, • him}. Processed step t, with elapsed time Δt_t. Rows p = (o, h, c): person o in the reading seat's order, **discount** h (7), channel c (65); P = 910. Slots j: K = 128. Line (1) is written in the per-slot form (the default; the delta form is an arm, §7). Both seats write the one map.

$$
\textbf{(1) map}\qquad M_t=\underbrace{W_0+\rho_t\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\sum_{r}\big(a^r_t\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[\underbrace{(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_t k^r_t}_{y^r_t\ \text{(TD target)}}\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2) spread}\qquad V_t=\underbrace{V_0+\rho_t\odot(V_{t-1}-V_0)}_{\bar V_t}\;+\;\sum_{r}\big(a^r_t\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[\,\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_t k^r_t\,\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_t k^r_{t-1}
$$

$$
\textbf{(3) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\,A(\tau))^{\odot2}\,V_tk^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

### The objects

- **M_t ∈ ℝ^{P×K}** is the map of discounted futures. Column j, row (o, h, c) estimates the normalised discounted average of person o's channel c from the next frame on, (1/τ_h)∫₀^∞ e^{−s/τ_h} f(t + s) ds, after moments whose key falls on slot j. These are successor features of both people's live features, with one discount per row group, held as a fast weight.
- **V_t ∈ ℝ^{P×K}_{≥0}** is the spread: the expected squared error of M's own discounted forecast in that slot, written by the variance Bellman recursion (cumulant δ², discount γ²).
- **W₀, V₀** are trained parameters: the population map of discounted futures, and the population spread. V₀ is log-factorised as row ⊕ slot, as Λ₀ is in EE1-C.
- **γ_t ∈ (0, 1)^P**, broadcast over channels, is the discount over the step just lived: γ_{h,t} = exp(−Δt_t/τ_h). It is exact in elapsed time for features held over the step (Doya 2000's continuous-time TD on the 100-ms grid). **τ_h are learned, one per row group (o, h)** (14), ordered by construction: τ_{o,1} = τ_min e^{u_{o,1}}, τ_{o,h} = τ_{o,h−1}(1 + softplus(u_{o,h})), clipped at τ_max = 1 day. They are initialised log-spaced: 0.1, 0.4, 1.6, 6.4, 26, 100, 410 s. **They replace EE1's fixed bins.** The last two reach beyond EE1's 60 s, with no ring.
- **f^r_t ∈ ℝ^P** holds the present live features of both people in seat r's order, broadcast over the 7 discounts. The values are presence-masked and standardised as in EE1 §1.1. Her rows' source is `lived`'s ϑ_N argument (§8).
- **k^r_t = sparsemax(ℓ^r_t/T)** and **q^r_t = sparsemax((q̃^r_t + G_need d_t)/T)** are EE1's keys and queries, heads of the context c^r_t. **ê^r_{t−1} = k^r_{t−1}/‖k^r_{t−1}‖_∞** is the previous moment's key divided by its largest entry, 0 at a reset. It is the only "delay" the operation keeps: **one key per seat, no ring, no closing schedule.**
- **y^r_t is the TD target** for the previous moment of seat r, (1 − γ)·(what was lived over this step) + γ·(the map's own forecast at the present key). It is a convex combination of a lived frame and a convex combination of the map's columns.
- **δ^r_t is the TD error per row:** the target minus the map's recall at the previous key. It splits into a present part (1 − γ)(f − M̄k_{t−1}) and an **outlook shift** γ(M̄k_t − M̄k_{t−1}): how much the move from the last context to this one changed the forecast.
- **a^r_t ∈ [0, 1]^P** is the write gain: β^r (gain over lived time × seat share) × m^r (presence × the operator's write factors) × ς^r (the singular-evening factor). Σ_r a^r ≤ 1.
- **A(τ) ∈ ℝ^{1×7} per person** is a learned linear map of the harness's horizon embedding φ(τ). It turns the seven discounted averages into a forecast of the harness's late-half window (τ/2, τ]. At initialisation it is set to the least-squares fit of the window's box kernel by the seven initial exponential kernels, a fixed computation that touches no data (the inverse-Laplace reading of Fedus et al. eq. (13) and Tano et al.). L, Π, VIB, D_θ, κ and φ are the harness's and EE1's.

### Where-list (one head of c, then one named primitive each)

- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 497 → 576 → 512 (GELU), deterministic. x is listed in §2.
- **Retention toward the population, exact in Δt:** ρ = exp(−Δt^clock · r), r = r_min + softplus(a^row_g + a^slot_j + b_ρ,p) (+ r_drain on the drained object, on gap steps only, §8). a^row ∈ ℝ^{14} and a^slot ∈ ℝ^{128} are heads of both seats' c_{t−1}, summed. r_min is the operator's `retention_bounds`.
- **Gain:** β^r = (1 − e^{−Δt·softplus(a_β,g^r)}) ⊙ softmax_r(a_π^∘, a_π^•), per row group (14), from c_t. Σ_r β^r ≤ 1, so Σ_r a^r ê^r_j ≤ 1 for every entry: the seats' gains are normalised by their sum (CCEE2's repair of EE1 S1, built in).
- **The singular-evening factor ς** (one item, override semantics, EE1's form). Each seat and row's surprise is normalised by **her own predicted spread**: z² = δ²/(V̄k_{t−1} + ω_min).
  - `off`: ς = 1.
  - `learned`: ς = (ν_g + 1)/(ν_g + z²), the predictive Student-t score weight, with ν_g = 1/sigmoid(b_ν,g) > 1.
  - dilute at ℓ: ς = ℓ·rsqrt(max(z², ℓ²)). This is the monotone Huber cap, the one function the EF brief fixes for every entrant.
  - keep at (κ, n): where |z| ≥ κ the entry gain a ê_j becomes 1 − (1 − a ê_j)^n, the gain of n repeated writes. The two seats' entry gains are then renormalised by their sum wherever it passes 1.
  - **The operator's value replaces the learned weight; it never multiplies it.** ω_min is numerical (10⁻⁶), or ℓ⁻² at a dilute level, as in EE1.
- **Presence and gaps:** m = presence share × write factors. **m = 0 on a gap step and on the first step after it.** No TD write crosses a gap: the transition from the last lived moment to the next interaction is never bootstrapped (arm `write_after_gap`, §7).

**Standard primitives used by name:** matrix products; sparsemax; softmax over the two seats; softplus; sigmoid; exp, rsqrt, min, max, clip and reciprocals; LayerNorm; one stated MLP; the harness's VIB, decoder and horizon embedding; the predictive Student-t score weight (named as a primitive in EE1). **Nothing else.** There is no ring buffer, no gather, no closing schedule and no 2 × 2 solve.

### Honest count, and longer or shorter than the shortest EE design covering the same ground

- **Three display lines, three assignments: (M, V, read).** M̄, V̄, y and δ are underbraced or defined on the line; they are not stored. Line (2) reuses line (1)'s δ, just as EE1's (2C) reuses G.
- **The shortest EE design covering the same ground** is EE1 in its slot forms: a map of lived futures written per slot. Its S/slot form has no state spread; its C/slot form has one. In one token convention (len.py; compare only within it):

  | | Lines (1), (2), (3) | Total | EF6 against it |
  |---|---|---|---|
  | EE1 S/slot | 35, 15, 47 | 97 | **+20 %** |
  | EE1 C/slot (M̄ and Λ̄ written inline) | 22 + 10, 10, 47 | 107 | **+8 %** |
  | **EF6** | 37, 35, 44 | **116** | — |

- **The where-list is much shorter than EE1's:** no ring, no pooled delayed-key matrix, no closing rule, no evidence clock φ, no noise head ω or ē, no read correction n_eff^ψ, no slot-surprise cache E.
- **In all: about 8 % longer in its lines than EE1-C/slot, and shorter in everything around the lines.** The growth is the bootstrapped term in (1) and the whole of (2), which carries the TD error squared.

---

## In words

- Her state is a map from "the lived context now" to "what each of us will be doing, on average, over the next tenth of a second, half second, … several minutes", each average weighted by a learned discount.
- After every frame, the moment just past is corrected toward a target made of two parts: what actually happened in that frame, and what the map now expects from the present context onward. The map does not wait for the future to arrive. It learns from the difference between two successive expectations of its own, which is Sutton's temporal difference.
- A second map learns, by the same recursion, how far off its own expectation tends to be in each context and at each timescale.
- Read with the present key, the map is already a forecast of both people at every timescale, with its spread.
- Both seats write the one map and read it in their own seat order. What she learns about what follows him enters the map she acts from.
- Nothing names a slot, a timescale that matters, or a future that matters. The timescales are learned.

---

## 1. Layout: EE1's, with one stated deviation

| EE1 §1 item | EF6 | Reason |
|---|---|---|
| P = 2 × 7 × 65 = 910, order [o, h, c], channels, channel groups, row groups (14), standardisation | **kept** | equal map size; K4 groups unchanged |
| Bins e = (0, 0.1, …, 60 s), G_τ | **deviation (flag `rows = discounts`):** h indexes 7 learned discounts; A(τ) replaces G_τ | the brief's "several learned discounts in place of fixed bins" |
| K = 128, sparsemax keys from logits, T learned, initial support ~2 (slot form) | **kept** | |
| Ring [R, 2, 128] of key logits; precomputed closing schedule; `lived` with a 640-frame back-buffer | **not used** in the default (TD(0)); used only by the arms `target = lived` and `nstep = ring` (§7), through EE1's modules unchanged | bootstrapping needs only the previous key |
| `lived`'s source argument for her rows (ϑ_N) | **kept**, as the source of f^∘ on her rows | |
| H1 path | kept, with A(τ) in place of G_τ | |
| Seat order; tied seats; one map (or `partner_maps = per partner`) | **kept** | |

**`rows = discounts` and `rows = bins` are two settings of one code base.** With `rows = bins` and `target = lived`, line (1) is EE1's (1S/slot) at τ = 0 (GDN-γ in slot form, ED4's map on this layout). That is EF6's nesting arm and is imported from EE1, not rewritten (§7).

---

## 2. Shapes, parameters, state, cost

### Inputs

- **x^r_t (497, in seat order):**
  - e^r_t and e^{r̄}_t, the harness's per-person embeddings (2 × 128);
  - the **one-step innovation** of both people, m ⊙ (f − M̄k_{t−1}) on the shortest-discount rows (2 × 65). It is computable before k_t, so x does not depend on the key it produces;
  - the prior read P_m(LN(M̄_t k^r_{t−1})) (910 → 64);
  - 14 row-group summaries of log(V̄k_{t−1});
  - **14 row-group RMS values of the last step's normalised TD error z_{t−1}** (cached; this is how the outlook shift reaches the context);
  - κ (6, with log(δt + 0.01 s));
  - u (12; §8);
  - the role bit (1).
- **Never input:** EE1's list (offline `speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`).

### Parameters (count.py)

| Parameter | Shape | Count |
|---|---|---|
| W₀ | 910 × 128 | 116,480 |
| log V₀ (row ⊕ slot); b_ρ per row | 1,038; 910 | 1,948 |
| τ increments u_{o,h}; b_ν; b_β | 14 each | 42 |
| LN on x; MLP 497 → 576 → 512 | | ≈ 591,300 |
| heads: ℓ 128, q̃ 128, a^slot 128, a^row 14, a_β 14, a_π 14 | 426 × 512 | ≈ 218,500 |
| P_m with LayerNorm | | 60,124 |
| Π (three reads, 130 → 16) | | 6,288 |
| L (65 → 69) | | 4,554 |
| A(τ): φ(τ) (16) → 7 per person | | 238 |
| T | | 1 |
| **Core total** | | **≈ 1.00 M** |

EB6's budget is 1.0 M ± 10 %. The delta-form arm has the same parameters.

### State per stream (carried across steps, chunks, interactions and, live, days)

| Tensor | Shape | Numbers |
|---|---|---|
| M | [2, 7, 65, 128] fp32 | 116,480 |
| V | [2, 7, 65, 128] fp32 | 116,480 |
| k_{t−1} (both seats) | [2, 128] | 256 |
| z summaries, rates for the next step | [2, 14]; [14] + [128] | 170 |
| **Total** | | **≈ 0.23 M numbers ≈ 0.93 MB** |

**Against EE1:** the same two P × K matrices, but **no ring** (EE1 carries 0.40 M numbers, including 164 k for the ring, plus 83 k live for the feature ring). The state does not grow with the life lived, and nothing grows with the horizon either: a ten-minute discount costs what a tenth of a second costs.

### Cost per step (both seats; PK = 116,480 multiply-adds)

| Forget M, V | Recall at k_{t−1} (M, V) | Bootstrap reads at k_t (M, V) | Slot writes (M, V) | Reads after the write (Mk, Vk, Mq) | Map total |
|---|---|---|---|---|---|
| 4 | 4 | 4 | 12 | 6 | **≈ 30 PK ≈ 3.5 M** |

Add the encoder, heads and P_m (≈ 1.7 M). The total is **≈ 5.2 M multiply-adds per step** (count.py), against EE1's 3.6–5.6 M, and under 0.1 GFLOP/s at 10 Hz on the Mac. Keys are sparse (support ~2), so the outer products are mostly zeros; the dense count is an upper bound.

### Memory and time for training (estimates from shapes, not measured)

- **Bandwidth-bound,** like EE1 (CCED2 G5). Saved per stream-step in a recomputed segment: M̄, V̄, M, V and the gain tensor ≈ 5 PK ≈ 2.3 MB. The [B, 2, 2, 7, 65, K] per-seat entry-weight tensor is formed inside two einsums, not stored.
- **Per chunk boundary:** M and V (0.93 MB per stream). No ring and no schedule tensors: about 0.33 MB per stream and 0.28 GB per chunk less than EE1.
- **Peak** at B = 64, L = 600, checkpoints every 25 steps: **≈ 8–9 GB.** At L = 1,200 it is ≈ 10–11 GB. Both fit one 24-GB GPU.
- **Time per epoch** (1.0·10⁸ processed steps, 1.56·10⁶ sequential steps at B = 64, ≈ 4–7 ms per step by EE1-S's arithmetic plus the second map): **≈ 1.8–3.2 h.**
- **A gate run** (three passes over 2 % of sessions, the shared gate-cost rule): ≈ 0.11–0.19 h.

---

## 3. The forward pass (30 lines; slot form; shapes)

```python
# B streams; seats s=0 her, 1 him; map rows (o,h,c): o person in seat order 2, discount h 7, chan c 65; K=128 slots
def td_step(inp, st, W, cfg):                                   # pure function of (inputs, state): checkpoint-safe
    st = tree_where(inp.reset, W.init_state(), st)              # per-slot reset at a session start; kp = 0, so ê = 0
    M, V, kp, zs, rt = st                                       # M,V:[B,2,7,65,K]; kp:[B,2,K]; zs:[B,2,14]
    Tg = cfg.absence_clock(inp.dt, inp.gap, inp.u)              # [B] Δt the retention sees (own.time on gap steps)
    rho = W.retention(Tg, rt, inp.gap, cfg, inp.u)              # [B,2,7,65,K] e^{-Δt r}; drain only on its object, gap steps
    Mb, Vb = W.W0 + rho * (M - W.W0), W.V0 + rho * (V - W.V0)   # M̄, V̄
    rp, vp = (einsum('bohcj,bsj->bsohc', X, kp) for X in (Mb, Vb))   # recall at the previous key [B,2(seat),2,7,65]
    f = W.rowexp(seat_order(inp.feat, inp.need_src))            # present features [B,2,2,7,65] (her rows from ϑ_N's source)
    m = W.rowexp(seat_order(inp.pres)) * cfg.write_factors(inp.u) * W.nogap(inp.gap, inp.gap_prev)  # 0 on/after a gap
    i1 = (m * (f - rp))[..., 0, :]                              # one-step innovation, shortest discount [B,2,2,65]
    x = cat(inp.e, inp.e.flip(1), i1.flatten(2), W.Pm(LN(rp.flatten(2))), W.vsum(vp), zs, bc(inp.kap, inp.u, W.role), -1)
    hd = W.H(W.mlp(LN(x)))                                      # c [B,2,512] and its heads
    k = sparsemax(hd.l / W.T); q = sparsemax((hd.q + cfg.need(inp.u) @ W.Gn.T) / W.T)   # [B,2,K]
    g = exp(-inp.dt[:, None, None, None, None] / W.tau()[None, None, :, :, None])        # γ [B,1,2,7,1]
    rn, vn = (einsum('bohcj,bsj->bsohc', X, k) for X in (Mb, Vb))    # bootstrap reads at the present key
    y = (1 - g) * f + g * rn                                    # TD target            [B,2,2,7,65]
    d = y - rp                                                  # TD error
    z2 = d * d / (vp + cfg.om_min(inp.u))                       # surprise against her own predicted spread
    eh = kp / kp.amax(-1, keepdim=True).clamp_min(1e-12)        # ê_{t-1}, 0 at a reset
    A = W.entry_gain(W.gain(hd, inp.dt) * m, z2, eh, cfg, inp.u)    # a ê per seat and entry, ς (off|learned|ℓ|keep), Σ_s ≤ 1
    M_new = Mb + (A * (y[..., None] - Mb[:, None])).sum(1)      # (1)
    V_new = Vb + (A * ((d * d + g * g * vn)[..., None] - Vb[:, None])).sum(1)   # (2)
    rk, rv, rq = (einsum('bohcj,bsj->bsohc', X, v) for X, v in ((M_new, k), (V_new, k), (M_new, q)))
    r = cat(*[W.Pi[i](z.permute(0, 1, 3, 2, 4).flatten(3)).flatten(2) for i, z in enumerate((rk, rv, rq))], hd.c, -1)
    mu_lin, var_lin = W.read_lin(rk, rv)                        # (3): L A(τ) M k and (L A(τ))² V k, per horizon in the head
    zs = W.zsum(z2, m)                                          # [B,2,14] RMS of z per row group (cached input for t+1)
    return (r, mu_lin, var_lin), (M_new, V_new, k, zs, W.rates(hd, cfg, inp.u))           # r [B,2,848] → harness W_z
```

**Notes.**
- `W.entry_gain` forms a^r ê^r_j lazily, as two einsums per seat; it is never a stored [B, 2, 2, 7, 65, K] tensor in the backward pass. It applies ς per row, then the keep transform per entry, then renormalises the seats where their sum passes 1.
- `seat_order` puts both people's features in each seat's order (self, then other), as EE1's rows do.
- The delta-form arm replaces the two write lines by `Mb + einsum('bsohc,bsj->bohcj', a*d, eh)` and `Vb + einsum('bsohc,bsj->bohcj', a*(d*d + g*g*vn - vp), eh)`, followed by a clamp of V at 0 (§7).
- **The bootstrap term is not detached in the outer loss.** Inside the forward pass the target is an ordinary computation, and the outer likelihood of real futures backpropagates through it. The "delayed target network" of Mnih et al. and Janner et al. becomes an arm (`target_net = ema`, §7), not the default, for the reason given in §5.3.

---

## 4. Training data and objective

### 4.1 Data and streams

- **Data:** Seamless Interaction `official_split = train`, both people of every interaction, at 100 ms, through EB6's session cache and stream iterator. Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test. "Similar" corpora count only if they come through the same extraction pipeline (training/data/).
- **Streams, as in harness v4:**
  - one session per stream, its interactions in a fresh order each epoch;
  - gap steps between interactions: δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day];
  - decimation k ∈ {1, 2, 3} drawn per stream per epoch (p = 0.6, 0.25, 0.15), with a 2 % jitter drop and `drop_mode = aggregate`, so f is the frame mean over Δt, which is exactly what the continuous-time γ assumes;
  - random first offsets;
  - one data seed shared with every entrant.
- **Nothing is precomputed per chunk** in the default: there is no schedule. The arms `target = lived` and `nstep = ring` use EE1's `schedule.py` and `lived.py` unchanged.

### 4.2 Objective (the harness's, unchanged)

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)\;+\;\lambda_\bullet\,\mathcal L_{\rm pred}(\bullet)\;+\;\beta\sum_t\sum_{d=1}^{64}\max(\lambda_{\rm fb},\mathrm{KL}_d)\;-\;\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi\in\{\psi^+_t\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred** is the masked likelihood of both people's 69 channels and the words group, at horizons τ log-uniform on [0.1, 30] s. The Gaussian mean is μ_lin + μ_D and the variance σ²_lin + σ²_D, from line (3). λ_• = 0 by default; the contrast is EB6's.
- **The TD write is not a loss.** Lines (1)–(2) regress the maps online by bootstrapping. The **outer loss is Monte-Carlo**: it scores the forecast against what really followed. Everything that shapes the TD learner is trained by backpropagation through time: W₀, V₀, the encoder, keys and T, the discounts τ_h, retention rates, gains, ν, A(τ), L and Π.
- **This split is the design's central bet.** The inner loop bootstraps, so it is fast and biased. The outer loop is unbiased and slow. It pays for the bias, because a biased far row forecasts real futures worse. So the outer loss pushes keys toward states that are Markov enough for bootstrapping to be right (X3 D3's predictive-sufficiency pressure, which the VIB term already carries), and pushes discounts and gains toward values where the bias does not cost.

### 4.3 Why this objective makes her state carry what brief.md's Principles ask

- **Expectation as the state.** Through the H1 path the forecast at any horizon is L A(τ) M k: the state is an outlook, not a summary of the past. It is lowest in loss when slots group moments whose discounted futures, for both people, agree.
- **Persistence across turns and days (Goal).** Only M − W₀ and V − V₀ carry this pair. The 2–30-s forecasts on later interactions are better if what was written earlier survives the gap. That trains the retention rates. Long discounts reach the loss through Π's read into the decoder at every horizon (§5.4 discusses the weakness and a repair).
- **Uncertainty native to the state.** V is scored inside the same likelihood (σ²_lin). It estimates the expected squared error of M's own forecast, its bias included (§5.2), so calibrating the forecast calibrates V without an extra term.
- **Others through her own body (Principle 3).** His seat reads the same map in the same body coordinates, and his discounted futures write rows that she forecasts and acts from. Mirroring may emerge and is not prevented (D171).
- **Contingency.** The one-step innovation and the last TD error enter c, so a key, and therefore a forecast, can depend on what she did that the map did not expect.
- **Homeostasis (Principle 6).** TD here has **no reward**. Its cumulants are both people's features, and nothing is maximised: no policy improvement, no value, no score of her acts. The map is predictive only.
- **One objective (Principle 10).** One likelihood of both people's futures, one bottleneck, one contrast on the real run. No term names a situation; there is no label.

### 4.4 Her own side live

The same as EE1 §4.7: her face and head from the renderer's blendshapes and pose; her voice and the live speech row from her TTS audio through the same live path as his. The parity check, including her synthesized voice leaking into his microphone, comes before any live claim. Nothing is chosen here.

---

## 5. What bootstrapping gives that a late write cannot, and what it risks

### 5.1 What it gives

1. **Reach without memory.** A late write needs every moment's key until its last window closes. EE1 holds a 64-s ring (164 k numbers per stream) and still stops at 60 s. A TD map holds one key per seat. Its horizon is set by learned τ_h, here initialised to about seven minutes and bounded at a day, at no cost in state.
2. **Writing at once.** EE1's far rows learn about a moment only 15–60 s after it. In a session's first minute they learn nothing, and at decimation 1 only a chunk's first moments give the encoder far-row gradient (EE1 §4.6, CCED2 ED1-minor 4). Here every row of the previous moment is written at the next frame, with an attached key, at every decimation. Every write's key gradient reaches the encoder.
3. **Revisions travel along successions.** Suppose that what follows a context B changes. A late write revises a context A that leads to B only after A's own future has been lived again in full. The TD map revises A's outlook the next time the move A → B is seen, because the target for A reads B's revised row (Dayan 1993's generalisation; the revaluation results in Momennejad et al. 2017). Her outlook in one context can then change because of what she learned about another.
4. **No overcount of overlapping windows.** EE1's far bins see windows that overlap by more than 99 % from one frame to the next, which forced the evidence clock φ. A TD write puts exactly (1 − γ_h) ≈ Δt/τ_h of fresh data into each target, per lived second, by construction. Line (1) needs no φ.
5. **Lower target variance** (Sutton 1988 §3–4; Kearns and Singh 2000). A Monte-Carlo target for a 60-s window carries the variance of the whole minute. A TD target carries one frame's variance plus the map's own error. With about nine interactions per session and one session per person, a pair gives few samples, and lower variance matters.
6. **Spread from the same recursion** (Sobel 1982; Sherstan et al. 2018). The squared TD error is the cumulant of the variance recursion, so the spread of every discounted future costs one more line of the same shape and no window statistics.
7. **A native multi-timescale surprise.** δ splits into a present surprise and an **outlook shift**. The outlook shift is a change of expectation about the next minutes caused by the move between contexts, even when the present frame is ordinary. It is a native quantity that EE1–EE5 do not have (§11).

### 5.2 What it risks, with repairs

**R1. Bias from aliasing (the classic TD–Monte-Carlo trade-off).** Bootstrapping is right only if the key at t carries what matters for the future. If two moments share a slot but have different futures, the TD map gives each the other's far future. A late write would not, because its target is lived. A small check (chk.py) confirms that under Markov keys the expected update's fixed point is exactly the SR form (1 − γ)(I − γP)⁻¹PF.
- *Repairs:*
  - (a) The outer loss is Monte-Carlo and pays for aliasing, so keys are trained toward predictive sufficiency (§4.2).
  - (b) The `nstep = ring` arm writes the lived first 64 s and bootstraps only beyond them: a truncated λ-target, n-step TD with n = ring length (§7). It removes the bias where the ring reaches and keeps the reach beyond it.
  - (c) The trace arm (TD(λ), delta form) mixes the two.
  - (d) **A bootstrap-bias log:** for discounts with τ_h ≤ 6.4 s, the lived discounted average over the chunk is computable from the loss targets already in memory, so ψ̂ − G is logged per row group as a diagnostic, not a loss.

**R2. Slow propagation without replay.** TD(0) carries information back one transition per visit. A pair lives each sequence once, and far rows of rare contexts are filled mostly by the bootstrap from W₀.
- *Repairs:*
  - (a) W₀ is trained by the outer loss as the population's map of discounted futures, so the bootstrap is a good prior from a new partner's first frame.
  - (b) The trace and n-step arms.
  - (c) A join with EE2's store, where replay during an absence propagates bootstrapped revisions without re-living them (SR-Dyna, Russek et al. 2017; §13). It is named, not taken: it needs EE2's store.

**R3. Instability (bootstrapping with function approximation).**
- **In the delta form,** one entry's step is I − β ê(k_{t−1} − γk_t)ᵀ per row. Its non-trivial eigenvalue 1 − β(k_{t−1}·ê − γk_t·ê) exceeds 1 when the next key overlaps the previous key's largest slot more than the previous key overlaps itself: up to 1.39 at β = 1 and γ = 0.99 (chk.py). This is the function-approximation half of the deadly triad. The run is on-trajectory, so the off-policy half is absent (Tsitsiklis and Van Roy 1997 cover on-policy linear TD with a fixed step; a fast-weight step is not fixed).
- **In the slot form (default) the step is an averager** (Gordon 1995). Each entry of M_t is a convex combination of entries of M̄ and of the present frame, because y is (1 − γ)f + γ·(a convex mix of M̄'s columns) and the seats' entry gains sum to at most 1. So:
  - every entry stays within [min(W₀, f), max(W₀, f)] over any sequence, at any discounts, gains, keys, gaps and orders (no violation in 2,000 random sequences);
  - V stays non-negative;
  - the one-step Jacobian ∂M_t/∂M̄_t is entrywise non-negative with row sums ≤ 1, so backpropagation through time cannot blow up through the map. That applies to the outer loop's gradient too.
- *Repairs for the delta arm:*
  - (a) it is gated, and its largest step eigenvalue is logged per 1,000 steps;
  - (b) a numerical clamp keeps V ≥ 0;
  - (c) if it diverges at the gate, it stops there with the condition named.

**R4. Feedback of the map into its own targets.** The map writes toward its own forecast, so a poor W₀ could be reinforced ("the state predicts what it predicted"). The real frame enters with weight (1 − γ), and retention pulls toward W₀. So the fixed point is the lived chain's SR around the population prior, not an arbitrary self-consistent state.
- *Repair:* `target_net = ema`, an arm in which the bootstrap reads a slowly smoothed copy of M (Janner et al.'s delayed target, inside the state). It doubles the map state, so it is outside equal state and gate-only.

**R5. Discounts collapsing or crowding.** Learned τ_h could all slide to the next-frame scale, where the gradient is largest.
- *Repairs:* the ordered parametrisation (τ_h ≥ τ_{h−1}) with a lower bound per increment (softplus ≥ 0; an arm with a floor ratio of 1.5), a log-spaced initialisation, and τ_max = 1 day (Fedus et al. bound γ_max for the same reason). The spread max τ / min τ is a gate condition (§6.2).

**R6. The variance recursion is exact only when the mean is.** The cross term 2γE[δ(G(t) − ψ̂(t))] vanishes only if ψ̂(t) is conditionally unbiased. Otherwise V misestimates the forecast's mean-squared error. It errs toward the observed squared errors, which the likelihood scores, but it does not equal them.
- *Repairs:* V is calibrated by the likelihood itself (coverage per row group is a gate condition), and `spread = off` (V ≡ V₀) is the nesting arm that measures what line (2) adds.

**R7. Box windows are only approximately sums of exponentials.** A(τ) fits the late-half window with seven exponentials, so the read is a smoothed window with some ringing. EE1's bins are exact.
- *Repair:* the decoder's residual corrects the mean. L_pred is reported at the harness's horizons, where both entrants are scored identically; A(τ) is learned.

**R8. Truncation at interaction ends.** No TD write crosses a gap, so the last moments of an interaction bootstrap from moments inside it. Long-discount rows estimate the future as if the interaction went on. That is a stated bias of the long rows, not a behaviour.
- *Repair:* `write_after_gap` is an arm. In it the first frame after a gap writes the gap step's key, so what follows a gap is learned like anything else, with γ over the gap's elapsed time.

### 5.3 Why the bootstrap is not detached by default

In RL the bootstrap is detached (semi-gradient) because the TD error itself is the loss and the full gradient is a different estimator (the residual-gradient methods), slower and biased under stochastic transitions. Here the TD error is not the loss. The loss is the likelihood of real futures, and the map is an intermediate computation, as the delta rule's recall is in DeltaNet. Detaching the bootstrap would hide from the outer loop how the target depends on the keys, discounts and W₀, which is exactly what it should learn. `target_detach = on` is an arm.

---

## 6. Training recipe, gate, baselines and decision rules

### 6.1 Recipe

- **Batch** B = 64 session streams, both seats in one pass. **Truncation** L = 600 processed steps, the state carried and detached across chunks. A paired L = 1,200 run tests the long discounts. Checkpoints every 25 steps (the step is pure).
- **Precision:** bf16 matrix products; M, V, γ, rates and reciprocals in fp32. Times are relative to the chunk start in fp32; float64 appears only in the iterator's metadata.
- **Kernels:** `torch.compile` of `td_step` with CUDA graphs per chunk. No hand-written backward is needed (no solve). A fused kernel is optional. Every arm runs the exact sequential step.
- **Optimiser:** AdamW, lr from the gate ∈ {10⁻³, 3·10⁻⁴}, cosine decay with 1,000 warm-up steps, weight decay 0.01 on the MLP, heads, P_m, Π, L and A (not on W₀, V₀, τ or static biases), gradient clipping at 1.0.
- **Curriculum:** single interactions for the first 15 % of steps, then chained sessions with sampled gaps. τ_h are learned from the start.

### 6.2 The learnability gate (EB6 §6.4)

- **Stable and competitive:** no NaN; state norm within the hull (a code check); dev L_pred at 0.5–3 s within the GRU's seed spread.
- **Alive:**
  - more than 8 slots in use and median key support ≤ 3;
  - the discounts stay spread, with max τ/min τ > 100 at the end of the gate and none of the 7 within 10 % of another;
  - the 68 % interval of the state read covers 55–80 % per row group;
  - the bootstrap-bias log (R1 (d)) on short discounts is within the dev L_pred's 1-SD error per row group;
  - the share of writes with keep active is logged.
- **Delta arm:** largest step eigenvalue logged; it stops if the state norm grows 10× within one chained stream.

### 6.3 Arms the comparison chooses (flags; never operator switches)

| Flag | Values (default first) | What it selects |
|---|---|---|
| `target` | `td` \| `lived` \| `nstep` | the bootstrapped target; EE1's lived box targets with delayed keys (needs `rows = bins`); lived over the ring's 64 s plus γ^{n}M̄k_t beyond (the truncated λ-target, CCEE1's "lived write as the λ = 1 nesting", exactly in the arm's own form) |
| `rows` | `discounts` \| `bins` | learned discounts with A(τ), or EE1's bins with G_τ |
| `discounts` | learned \| fixed | τ_h trained or frozen at initialisation |
| `spread` | `td` \| `off` \| `occupancy` | line (2) as written; V ≡ V₀ (decoder-only residual spread); or the γ-model's second moment (cumulant f ⊙ f, the same line shape: M and the second moment then form a moment-matched Gaussian γ-model per row, Janner et al. eq. (2) in moments) |
| `bootstrap` | on \| zero | γ ≡ 0 inside y only (every row becomes a one-step map; the EB1-like floor) |
| `write_form` | `slot` \| `delta` | averager, or recall-error write (R3) |
| `trace` | off \| on | TD(λ) in the delta form: ê replaced by the trace ē^h_t = γ_hλ_g ē^h_{t−1} + k_t (a linear recurrence used by name; λ_g learned per row group). **Counted honestly: a fourth stored quantity,** gate-only unless it wins |
| `discount_ctx` | static \| context | γ_t = exp(−Δt · softplus(head)/τ_h): a learned, transition-dependent discount (White 2017), so the future's clock can run faster in some contexts. Gate-only |
| `target_net` | none \| ema | R4 |
| `target_detach` | off \| on | §5.3 |
| `write_after_gap` | off \| on | R8 |
| `key_map` | sparsemax \| softmax | EE1's |
| `maps` | one \| two | one map for both seats, or one per seat |

### 6.4 Baselines (what it must beat when trained)

1. **Its own nesting arms, decisive:**
   - **N1 `target = lived`, `rows = bins`:** EE1's slot form at τ = 0 (GDN-γ slot, ED4's map on the layout), imported from EE1's code. *Bootstrapping against the late write, at equal state plus EE1's ring.*
   - **N2 `discounts = fixed`:** *learned against fixed horizons.*
   - **N3 `spread = off`:** *the spread line.*
   - **N4 `bootstrap = zero`:** *any bootstrapping against a next-frame map.*
2. **EE1's settings** S and C, delta and slot, under the same harness.
3. **EB6's general baselines:** GRU, Mamba-2, Gated DeltaNet, Transformer-XL control, whole-session Transformer; floors (partner removed, shifted, interactions reset).
4. **Across families:** EE2–EE5 and EF1–EF5, on the slice baselines can represent (harness v4 correction).

### 6.5 Decision rules (fixed before training; harness v4 as corrected in the EF brief)

- **EF6 counts only if it beats N1** on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap half-width, **scored at every level of the singular evening side by side** (off, learned, 8, 4, 2, and each keep code), on unclipped targets. A sign flip at any level makes the result level-dependent, not a win. **No winning setting is picked at one level.**
- Learned discounts are kept only if they beat N2 under the same rule. The spread line is kept only if it beats N3 on L_pred, or on coverage per row group at equal L_pred.
- `nstep = ring` replaces `td` only if it beats it under the same rule. If they tie, the ring-free form is kept and the tie is reported.
- **Across families and against baselines:** the representable slice (`k4_write` = 1, `self_write` = 1, keep unset, D172), with every level beside it.
- Results are reported with and without the H1 path, at the harness's horizons and at EE1's seven bin windows (through A(τ) at those windows).

### 6.6 Run plan and GPU-hour budget (one 24-GB GPU; estimates, not measured)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | unit tests T1–T16 (code, not experiments) | 0.2 |
| 1 Gate | ≈ 14 runs: EF6 at 2 lrs; N1 (shared with EF1's GDN-γ slot run if EF1 trains it); N2; N3; N4; `nstep = ring`; `trace`; `write_form = delta`; `spread = occupancy`; `discount_ctx`; `target_net = ema`; `target_detach`; `write_after_gap` | 1.5–2.7 |
| 2 Full, 1 seed | EF6 1.8–3.2; N1 1.4–2.4 (0 if shared); N2 1.8–3.2; N3 1.5–2.8; N4 1.2–2.2 | 7.7–13.8 |
| 3 Seeds (2 more) | EF6 and the better of N1/N2 | 6.4–12.8 |
| 4 Paired long run | EF6 and N1 at L = 1,200 | 2.2–3.8 |
| 5 Evaluation | horizons, bin windows, carry per gap decade, coverage per row group, bootstrap-bias log, lesions | 1.0 |
| **Total** | | **≈ 19–34, central ≈ 25** |

- **Pre-registered triggers** (from the shared reserve): a full run of `nstep = ring` (+1.8–3.2 h) if it beats EF6 at the gate by more than the GRU's seed spread; a full run of `trace` (+2–3.5 h) if it is stable at the gate; a full run of `spread = occupancy` (+1.8–3.2 h) if its gate coverage is closer to nominal.
- **Not in the budget:** a harness extension of the loss horizons to 120 s for every entrant (§5.4's repair), which is EF3's to decide.

### 6.7 Mechanism-alive logs (every 1,000 steps)

- τ_h per row group against initialisation;
- the share of each discount in A(τ) per horizon;
- the bootstrap-bias log per row group;
- coverage and PIT of the state read per row group;
- the present part against the outlook-shift part of δ, per row group;
- slot-usage entropy and dead slots;
- the hull check;
- ‖M − W₀‖ against stream length;
- the keep share and the dilute share at each level;
- in the delta arm, the largest step eigenvalue.

### 6.8 Unit tests (code tests, not experiments; nothing trains until all pass)

| # | Test | Pins |
|---|---|---|
| T1 | slot form: random sequences stay in [min(W₀, f), max(W₀, f)] | averager hull |
| T2 | V ≥ 0 in the slot form over random sequences | (2) |
| T3 | one-hot constant key, a = 1: row h of the slot is the exponential moving average of f with factor γ_h | TD(0) reduces to a discounted average |
| T4 | the expected update on a known Markov chain over one-hot keys has fixed point (1 − γ)(I − γP)⁻¹PF (10⁻¹²) | SR identity |
| T5 | i.i.d. noise of variance σ² under an exact mean: V's fixed point is σ²(1 − γ)/(1 + γ) | variance recursion |
| T6 | the target over one step of 2Δt equals two steps of Δt with constant f and key at a = 1 | continuous-time γ |
| T7 | `target = lived`, `rows = bins` reproduces EE1's (1S/slot) at τ = 0 step for step, by import | N1 |
| T8 | `bootstrap = zero`: every row's target is f | N4 |
| T9 | gap step and the step after: M = M̄, V = V̄, and a gap of Δt equals n substeps of Δt/n at held rates | a gap is one step |
| T10 | first step after a reset and after a gap: forward and every gradient finite at every singular-evening level, including keep | NaN guards (rsqrt, clamp_min) |
| T11 | checkpointed and plain chunk forwards give bit-identical states and gradients | pure step |
| T12 | seat swap (persons and seats exchanged, role bit flipped) gives the same map update | tied seats |
| T13 | row compliance: with `k4_write[g] = 0`, M and V on his group-g rows equal W₀ and V₀'s retained values when his group-g features are perturbed; under (ii) the gradient of M and V with respect to his covered inputs through k_t and ê is zero (§8) | K4 |
| T14 | `off` gives ς ≡ 1 whatever b_ν; a keep level beyond κ gives entry gain 1 − (1 − aê)^n, seats renormalised | override |
| T15 | τ_h ordered, ≤ τ_max, for any parameter values | discounts |
| T16 | slot-form Jacobian ∂M_t/∂M̄_t entrywise ≥ 0 with row sums ≤ 1 (random cases) | bounded BPTT |

---

## 7. Comparison with existing operations

| Operation | What it shares | What this operation adds or does differently |
|---|---|---|
| **Softmax attention** | a content-selected read; values can be futures | A fixed state. Attention keeps every item and reads it; it holds no expectation about the future of an item, and cannot hold one beyond its context window. The TD map holds, per slot, the discounted future at seven learned timescales, revised by its own later expectations |
| **Linear attention, DeltaNet, Gated DeltaNet** | a key–value fast weight written against its own recall | Their write target is an input value v_t. **Here the target contains the memory's own read at the next key**, so the memory's content feeds its own targets. As far as I know, no DeltaNet or GDN variant writes a bootstrapped target. With `bootstrap = zero` and the delta form, EF6 is a Gated DeltaNet with delayed per-row keys and feature values |
| **Fast weights (Ba et al. 2016), TTT, Titans, Longhorn, Mesa** | online regression in the forward pass | Their regression targets are same-time or next-frame values. Here it is a fixed-point equation (the Bellman equation of successor features) solved online, so a slot's value is what its successors are expected to bring |
| **S4, Mamba, LRU, diagonal SSMs** | exponential kernels e^{−Δt/τ} exact in elapsed time; learned timescales | A diagonal SSM with timescale τ holds the discounted **past** of its input (a Laplace transform of the past). The TD map holds the discounted **future**, conditioned on context and learned by bootstrapping: the mirror image, which an SSM cannot compute causally without waiting. Mamba's selective Δ is the analogue of `discount_ctx` |
| **LSTM, GRU** | gates that read the state | O(C) numbers and no binding; here P × K bindings of context to discounted futures, each written in one step |
| **NTM, DNC, memory networks** | content addressing over slots | DNC's temporal link matrix gives "what was written after slot j" in one step. The TD map gives the discounted sum over all later steps, without an N × N link matrix and without walking the links |
| **TD(λ), successor representations and features** (Sutton 1988; Dayan 1993; Barreto et al. 2017) | the Bellman equation of successor features; features as cumulants | There the map is a slow parametric function learned across a lifetime of training. **Here it is a fast weight per pair, learned within the forward pass, whose TD learner (keys, discounts, gains, population prior) is itself trained end to end by a Monte-Carlo likelihood.** Two people, seat-ordered, read through the agent's own body coordinates |
| **γ-models** (Janner et al. 2020) | the bootstrapped mixture target (1 − γ)·next + γ·model at next; continuous horizons; learned discounts against fixed ones | A γ-model is generative and slow, trained offline with a delayed target network. Here the first two moments are fast weights: `spread = occupancy` is exactly a moment-matched diagonal-Gaussian γ-model per row, and the default `spread = td` is the spread of the discounted average, which is what a window forecast needs |
| **Horde, nexting, TD networks** (Sutton et al. 2011; Modayil, White and Sutton 2014; Sutton and Tanner 2005) | many predictions of sensor channels at several timescales, learned online by TD in parallel; predictions about predictions | **The nearest prior operation.** Nexting learns about two thousand sensor predictions at 0.1–8 s by linear TD(λ) on fixed features. EF6 does the same on learned sparse keys, with learned discounts, as a per-pair fast weight over a population prior, with a spread line, two seats, and a trained encoder that makes bootstrapping valid |
| **Multi-timescale and hyperbolic discounting** (Fedus et al. 2019; Kurth-Nelson and Redish 2009; Tano et al. 2020) | a bank of exponential discounts whose weighted sum gives other horizons | Here the weights are A(τ), learned to give the harness's windows. Kurth-Nelson's µAgents each keep their own TD error; here the TD error is per row group and enters c as a native multi-timescale surprise |
| **Kalman TD, KTD-SR** (Geist and Pietquin 2010; Geerts et al. 2019) | uncertainty over the SR | KTD-SR carries epistemic certainty about the SR. Line (2) carries the spread of the future itself (aleatoric plus the map's own bias). The two join with EE1-C (§13) |

### Against EE1–EE5: what this operation can learn that they cannot

| | EE1 (S, C) | EE2 (store + certainty) | EE3 (two-seat SSM over the map) | EE4 (event-time map to a minute) | EE5 (two towers) | **EF6** |
|---|---|---|---|---|---|---|
| Futures held | 7 box bins to 60 s, lived | as EE1, plus stored moments | as EE1 | 4 lag groups to 60 s | a 30-s window plus memory of past values | **7 learned discounts, initialised to ~7 min, bounded at a day; no ring** |
| When a moment's far future is written | 15–60 s later | as EE1 (and on replay) | as EE1 | at events, from keys up to 60 s back | it is never a future: values are same-time | **at the next frame** |
| How a write's target is formed | what was lived | lived, and replayed | lived | the event's own content | the present values | **lived frame + own forecast at the next key** |
| A revision in context B reaches a context A that leads to B | only after A's future is lived again | through replay of A, if stored | no | no | no | **at the next A → B move** |
| Spread | C: certainty in confirmations (epistemic) | C's, with replay | none from the state | none | coverage (familiarity) | **spread of the discounted future (aleatoric + own bias), per timescale** |
| Native surprise | C: ε̃; S: δ | + recall standing | ‖e‖² after the map | write size | — | **present surprise and outlook shift, per timescale** |
| State per stream | 0.40 M | 0.40 M + store | ≈ 0.4 M | ≈ 0.4 M | ≈ 0.4 M | **0.23 M** |
| Cannot | reach past 60 s; credit far rows inside truncation | as EE1 | as EE1 | as EE1 | hold futures | **exact box windows; Monte-Carlo unbiasedness under aliasing; recall one moment exactly; certainty in confirmations** |

**New against known.**
- *Known:* TD(0)/TD(λ), successor features, the γ-model target, multi-discount banks, nexting, averagers, the variance Bellman equation, sparsemax, the harness.
- *New here:*
  - a TD-written successor-feature map as **the fast weight of a sequence layer**, whose learner (keys, discounts, gains, population prior) is trained end to end by an unbiased likelihood;
  - the per-slot averager form, which makes bootstrapped fast weights provably bounded at any gain, along with their gradients;
  - the variance line as the state's own spread;
  - both people in seat order;
  - the singular-evening criterion normalised by that spread.

---

## 8. Configurations the operator chooses (nothing decided)

"Trained" means sampled per stream in training and given to c in u, so one set of weights serves every value. u ∈ ℝ^{12} holds EE1's 11 codes plus one bit for `keep_statistic`.

| Configuration | What it sets in EF6 | Training |
|---|---|---|
| `self_write` s^∘ ∈ [0, 1] | the write factor on rows holding her features, in both seats | {0, ½, 1}, p (0.25, 0.25, 0.5) |
| `k4_write` s^• ∈ [0, 1]⁴ per group (face, head, voice, words) | whether his features write his rows. **At 0 his rows keep only their retained content, and nothing bootstraps into them;** they still condition c (K4b) | {0, ½, 1} per group, all ones at p = 0.5 |
| **K4 readings** (D172, (i), (ii-a)/(ii-b), (iii)) and `k4_scope` | see the K4 table below. **A TD map has one channel EE1 does not: the bootstrap key k_t**, which his signals move and which selects the target for every row, hers included | harness v4's K4 phase; both strict and permissive readings drawn |
| **K4's word clause** (w-L, w-V) | **Both met at `k4_write[words]` = 1**, because this operation credits no act: no act value, no act score, no weight vector over its features (CCEE3 G2's ruling). His words are written as recorded futures. **`k4_write[words] = 0` is the broader third reading and is labelled broader**, beside `k4_words_input = off` and `w_other_words = 0` | as harness v4, with the label corrected |
| `need_acts_stored` (ϑ_N) | the source of f^∘ on her rows (realised act, need-free act, or a mix) through `lived`'s argument. **This design has no generator of her own acts,** so ϑ_N has an effect live only if the engine supplies her need-free act stream (an efference copy from an act generator outside this operation). On Seamless realised = need-free, so it is **not trainable** here | n/a |
| `need_query` (G_need) | need enters q only; never k, a write, a target or a discount | zero, frozen |
| `innovation_bound` (the singular evening, dilute side) | off (ς ≡ 1, no bound); learned (Student-t weight on z, with V as its scale); dilute at ℓ ∈ {8, 4, 2} (the Huber cap, a monotone function, and the harness's data clip ±2ℓ). **The operator's value replaces the learned one** | the harness's draw |
| `keep_singular` (the singular evening, keep side) | unset, or (κ, n), from the harness's single keep code: level code {low, mid, high} → κ = {6, 4, 3}; budget code {small, mid, large} → n = {10, 30, 100} | the harness's keep code, **never with a dilute level** (CCEE2 H1's "nowhere") |
| `keep_statistic` | which surprise decides "singular": **the whole TD error** (present surprise and outlook shift) or **its present part only**. Both are normalised by her own predicted spread. Two scope readings of one switch, neither decided | ½ / ½ when keep is set; in u |
| `retention_bounds` | r_min: how permanent anything in M − W₀ and V − V₀ can become | {0, 1/h, 1/10 min} |
| `absence_clock` (`own.time`) | which Δt the retention sees on gap steps: raw, warped or stopped. The discount γ is not reached: no TD write happens on a gap step | raw; the zero-gap draw trains "stopped" |
| `partner_drain` (`mourn.drains`), `partner_maps` | an extra decay toward (W₀, V₀) on gap steps of the object `partner_maps` names. **One map:** the lived part of the other-person rows, which also drains what his seat wrote there about her (said, not hidden). Bootstrapping is row-local (row p reads only row p at another key), so a drain never travels into her rows through later targets. **Per partner:** one (M, V) per partner over shared (W₀, V₀); the object is his whole lived part, **his alone** | **not drawn in training** (harness v4; drawing it while the same partner returns would teach the weights to undo it) |
| `map_rebuild` | whether (M, V) is rewritten under new weights by replaying the stored live feature stream (X3 A7). For a TD map this needs only the feature stream and one key per step | n/a |
| `seek.forecast` / L27 | **listed, not wired.** Successor features plus a weight vector are the standard machinery for valuing acts (Barreto et al.'s GPI). This design has no weight vector, no act score and no act choice. Of all designs so far, it is the one where wiring L27 would be one linear head, so the critics should hold it to that | — |

**K4 in a TD map** (the same codes as harness v4; "write context" c_w is computed with his covered groups masked).

| Reading | What must not read his covered groups | Cost over D172 |
|---|---|---|
| D172 | nothing | — |
| (i) target only (no target, score or weight) | his covered rows: m = 0. Gains a, ς and the retention heads come from c_w. The bootstrap key k_t and the write key ê are **indices** and stay from c, which (i) allows | +30–50 % (second context pass) |
| (ii-a)/(ii-b) any write | as (i), and **both keys of a write**, ê_{t−1} and the bootstrap key k_t, from c_w: in a TD write the bootstrap key is a regressor of the target. There are no births, so (ii-a) = (ii-b) | as (i) |
| (iii) the original K4 | shadow: the whole write path, including her rows' targets that his face moved, from a pass with his covered groups removed | ≈ ×2 |

The row-compliance test T13 checks each reading. A reading whose test fails is reported as not implemented, never as a reading.

**Erasing or overlaying (the owed row).**
- In this operation **every revision is in place:** a slot's discounted future moves toward the new target, and nothing keeps the superseded content beside it. It sits on the erase side; overlaying is not representable without a store (EE2) or a new cause (EF4).
- Bootstrapping widens what an in-place revision reaches: on later visits, a revised outlook in one context also revises the outlooks of contexts that lead to it.
- No lever is added here. The levers that reach the row are `retention_bounds` (how long the old content takes to fade) and `keep_singular` (a kept moment writes as n moments and so needs that many to be revised). The row is written so the operator sees it; nothing is decided.

**There is no new fixed text for Claude, and no operator switch is decided.**

---

## 9. The singular evening in this design

- **Keep-criterion (the EF brief's checklist).** A moment is singular for a row group when its TD error, normalised by **her own predicted spread in that context** (|z| = |δ|/√(V̄k_{t−1} + ω_min)), exceeds κ. This is the statistic CCEE3 G3 proposed as the common one, "surprise against her own forecast". `keep_statistic` chooses between the whole TD error and its present part.
- **What keep does:**
  - the moment's entry gains become 1 − (1 − aê)^n, so its slot moves almost all the way to the TD target;
  - V in that context rises by about n·δ², so later moments in the same context are less singular. The kept moment widens the spread it is judged against, and that widening is itself kept. This is self-limiting, and it is the operation's own consequence;
  - **it travels backward:** on later visits, contexts that lead into the kept moment's slot bootstrap from its changed row. A late write cannot do this.
- **Dilute:** the Huber cap at ℓ on z, or the learned Student-t weight, which on Seamless mostly learns tracking glitches (EE1 §7.3's caveat). The data clip goes on the same draw.
- **Off:** no bound on one moment's evidence. **One route remains that I flag:** the gain heads read the one-step innovation and the last z through c, so a learned gain could come to damp single moments. That is the same as in EE1. If CCEF3 rules it a learned bound, the repair is that under `off` the gain heads read c with the two surprise inputs masked (a second head pass, gate-priced).
- **Scored at every level side by side** (§6.5). No level is a headline.

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| **Multi-horizon prediction of both people, bootstrapped** | **X1 T1** (R24, B3 eq. 1; R22 A4; R23 F3) | lines (1) and (3): T1 there is a loss; here its target is the fast weight's write |
| **Occupancy forecast at several horizons (SR)** | **X1 R5** (R25 C6) | M is the SR of features; one recurrence |
| A log-spaced bank of timescales | X1 S5 (R22–R26); X2 I4 (R41, R42, R46) | τ_h, learned and ordered |
| Values filled in by what followed | X1 S8 (R22, R25, R27, R31) | the `target = lived` and `nstep` arms |
| Matrix fast-weight state | X3 A3 (R79, R80, R95); X1 U1 | M, V |
| Write by innovation | X3 B1 (R123–R125) | δ; the slot form's per-slot error |
| Memory that carries its own uncertainty | X1 U10 (R23, R24, R27, R30) | V, with V₀ as its floor-free prior |
| Learned forgetting hazards per slot | X3 B5 (R77, R78, R81) | ρ per row group and slot |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | γ = e^{−Δt/τ}; ρ |
| Presence as missing data | X3 B8 (R77, R120, R121) | m; no write on absent rows or across gaps |
| Bounded-influence weight on the innovation | X3 B11 (R88, R89) | ς (learned Student-t, dilute Huber) |
| Births at zero weight | kin to X3 B13 (R119) | M = W₀, V = V₀ at a reset |
| One law for both people; her generator read in his seat | X3 A8 (R92, R94); X2 I2; X1 S2 | one map, seat-ordered rows |
| Population prior plus per-pair fast part | X2 I5 (R53, R54); X3 D4 (R57); X1 S7 | W₀, V₀; `partner_maps` |
| Stored records re-encoded under current weights | X3 A7 (R111, R112) | `map_rebuild` |
| Act residual as input | X2 I28 (R35, R36) | the one-step innovation in x |
| Own acts as known inputs; need-free writes | X3 B3; X2 I24; X1 K1 | `self_write`; `need_acts_stored` |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | G_need in q only |
| Multi-horizon likelihood; contrast; predictive sufficiency | X3 D1, D2, D3; X2 I31, I32 | the harness loss; D3 is what keeps bootstrapping honest (§4.2) |
| Affect as reads of the operation | X3 C4 (R89, R112) | §11, evaluation only |

**From outside the X-files:** TD(λ) and TD(0) (Sutton 1988); the SR (Dayan 1993); successor features (Barreto et al. 2017); the γ-model target and the training/test compounding trade-off (Janner et al. 2020); multi-horizon discount banks (Fedus et al. 2019; Kurth-Nelson and Redish 2009; Tano et al. 2020); averagers (Gordon 1995); the variance Bellman equation (Sobel 1982; Tamar et al. 2016; Sherstan et al. 2018); continuous-time TD (Doya 2000); transition-dependent discounts (White 2017); nexting and Horde (Modayil et al. 2014; Sutton et al. 2011). **From the line's own history:** EB3's `long_reach` and CCEB1/EC1's trace arm first wrote a bootstrapped target on far bins as an option; EF6 makes the bootstrapped target the whole operation and learns the horizons.

**Left out, deliberately:**
- a value, a reward and any policy improvement (Principle 6; `seek.forecast`);
- certainty in confirmations (EE1-C's Λ; it is the join of §13, not a fourth line);
- the ring and exact box windows (in the arms only);
- a delayed target network in the default (R4's arm);
- a generative γ-model beyond two moments (normalising flows or GANs; cost, and the harness scores a Gaussian mean and variance);
- TD(λ) traces in the default (a fourth stored quantity);
- a store and replay (EE2's; §13's SR-Dyna join);
- state-dependent discounts in the default (`discount_ctx`).

---

## 11. What of the state could reach Claude (named; nothing decided)

- **M_t q^∘_t:** her expected future of both people at seven learned timescales, in her body's coordinates.
- **V_t k^∘_t:** how variable that future is expected to be, per timescale.
- **The outlook shift** γ(M̄k_t − M̄k_{t−1}): how much the present moment changed her expectation of the next seconds and minutes. It is separate from the present surprise.
- **k^∘_t:** which slots are active, and their entropy.
- **The living share** ‖(M_t − W₀)k^∘_t‖.
- **Evaluation-only:** per-slot write count and mass; the keep share.

They drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). **No numbers or words are proposed for Claude's prompt.**

---

## 12. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| `target = lived`, `rows = bins` (N1) | 2–30-s L_pred on k ≥ 2 about equal or slightly better for N1 where keys alias; EF6 better in a session's first two minutes and after a context's successor changed; N1 cannot forecast beyond 60 s at all |
| `discounts = fixed` (N2) | small differences at 0.5–5 s; learned τ drift toward the horizons the loss and carry use; L_pred at the longest harness horizons worse with fixed τ |
| `spread = off` (N3) | coverage of the state read collapses to the population spread; the decoder's residual variance grows; NLL at 5–30 s on k ≥ 2 rises in contexts whose futures scatter |
| `bootstrap = zero` (N4) | 2–30-s L_pred falls to near the next-frame map's; carry across gaps at long horizons lost |
| `nstep = ring` | lower bootstrap bias on short discounts; equal or better 2–30-s L_pred where keys alias; equal beyond 60 s |
| `write_form = delta` | better where futures need a combination of slots; at least one divergence at the gate at high γ without the clamp |
| `spread = occupancy` | larger spreads, especially at long discounts (it includes variation within the future); coverage above nominal for window forecasts |
| `target_detach = on` | slower learning of τ_h and W₀; worse far-horizon L_pred |
| `target_net = ema` | slower adaptation to a new partner in a session's first minutes; slightly lower variance of the state across seeds |
| `write_after_gap = on` | better first-seconds forecast of a later interaction; no change within interactions |
| `keep_singular` forced at (κ = 3, n = 100) at test | after a moment beyond κ, its slot's outlook holds near that moment's target; on later visits, contexts that lead into that slot shift too (absent in EE1); V in that slot rises, so similar later moments are not kept |
| `keep_statistic = present` against `whole` | fewer kept moments; with `whole`, kept moments include ordinary-looking frames after which the outlook changed |
| operator rows not given to c | with s^• = 0, ℓ = 2 or a keep level forced at test, L_pred rises more than when they were inputs |
| H1 path removed | EF6's advantage over the GRU shrinks; the learned A(τ) drifts from its inverse-Laplace start |

---

## 13. Joins and special cases (each at most three equations)

- **EF6 is EE1's code with three flags:**
  - `target = td` (y in place of the lived Y, k_{t−1} in place of the pooled delayed keys);
  - `rows = discounts` (A(τ) in place of G_τ);
  - `spread = td` (V in place of S or Λ).
  
  With `target = lived` and `rows = bins` it is EE1's slot form at τ = 0, exactly (T7). It belongs in EF1's single code base as one more setting.
- **EF6-C, Kalman TD on EE1-C's lines (a join at three lines: M, Λ, read).** Replace EE1's (1C/slot)–(2C/slot) target Y by the TD target y and the delayed keys by k_{t−1}, and drop V. This is a per-association KTD-SR (Geerts et al. 2019) with EE1-C's certainty in confirmations. It is then a TD learner whose gain falls as a context's discounted future is confirmed. The bootstrapped observation's noise should include γ²V̄k_t, which in C is EE1-C's own read variance, so no new symbol is needed.
- **EE2 with `target = td` (SR-Dyna, Russek et al. 2017).** EE2's replayed moments written with TD targets propagate outlook revisions during an absence without re-living them. It is EE2's three lines with y in place of the lived value. It answers R2, and it puts `gap_steps` (whether she runs during an absence) directly against how far revisions travel.
- **With EF5 (volatility):** the TD error's normalised square is the natural surprise for a learned learning rate. A join would replace β's head by EF5's volatility state (it would be four assignments unless V doubles as the volatility).
- **With EE4:** discounts over event time instead of clock time (γ = e^{−Δn/τ} in events). It is three lines; it is not taken here.
- **Refused (more than three assignments):** V and Λ together; traces with V in the default; a delayed target copy inside equal state.

---

## 14. Objections I can see now, each with a repair

1. **On Seamless, pairs live each sequence once, so the TD map's far rows may be mostly W₀'s bootstrap,** and the comparison with N1 may tie. *Repair:* that is a finding, not a failure. The tie is reported, and the ring-free form is kept for its state and reach. `nstep = ring` and the SR-Dyna join are the next steps if the tie is due to propagation (R2).
2. **The harness scores horizons only to 30 s, so discounts beyond a minute get gradient only through Π and the carry across gaps.** *Repair:* ask EF3 for a shared 60–120-s horizon band for every entrant (the data have interactions of minutes); until then, report τ_h against initialisation and the share of A(τ) on long rows, and treat claims about long rows as untested.
3. **A(τ) fitted to box windows inherits the ill-conditioning of an inverse Laplace transform:** large signed weights, and noise amplified in the mean read. *Repair:* weight decay on A; an arm with A(τ) constrained to a softmax over discounts (non-negative mixtures: smoother windows, no ringing); the decoder residual.
4. **The independent-sum variance read (L A)²Vk ignores the strong correlation between discounts,** so it understates the window's variance when A has mixed signs. *Repair:* it errs low, and the decoder adds variance (it cannot subtract it), so the combined spread can still be calibrated. Coverage per horizon is in the gate. If it fails, use the bound (Σ_h |A_h|√V_h)² as an arm.
5. **K4 (ii) puts the bootstrap key into the write context's jurisdiction,** which EE1's map never needed. Under (ii) her rows' targets select their bootstrap slot from a context blind to his covered groups, which may cost more than in EE1. *Repair:* none needed for correctness (T13 checks it). The cost is reported per reading within family, never across families.
6. **The keep side's backward travel means a kept moment's influence spreads to contexts that precede it,** which an operator who sets "keep" may not expect. *Repair:* it is stated in §9 and in the erasing row, and measured (§12). No lever is added to stop it, because that would be a new switch; if the operator wants one, the faithful form is `target = lived` for kept moments only, and it would be proposed, not decided.
7. **TD learning is a hand-derived update rule, so is this "derived"?** The rule is a stated primitive of the operation, as the delta rule is in DeltaNet. It names no behaviour, and every behaviour comes from what the trained keys, discounts, gains and priors make it do. The Bellman fixed point is a property of the write, not a behavioural law.
8. **The outlook shift fed into c (through z summaries) could make keys depend on their own TD error** and chase it. *Repair:* the cached summaries are one step old and row-group pooled; `zs` off is a gate arm if the key entropy collapses.

---

## 15. Sources

**Read in the original for this file:**
- Sutton, R. S. 1988. *Learning to predict by the methods of temporal differences.* Machine Learning 3:9–44. http://incompleteideas.net/papers/sutton-88-with-erratum.pdf
- Dayan, P. 1993. *Improving generalization for temporal difference learning: the successor representation.* Neural Computation 5(4):613–624. https://www.gatsby.ucl.ac.uk/~dayan/papers/d93b.pdf
- Barreto, A. et al. 2017. *Successor features for transfer in reinforcement learning.* arXiv 1606.05312 (eq. 4). https://arxiv.org/pdf/1606.05312
- Janner, M., Mordatch, I., Levine, S. 2020. *γ-Models: Generative temporal difference learning for infinite-horizon prediction.* arXiv 2010.14496 (eqs. 2–5, Proposition 1, Theorem 1, the stability paragraph). https://arxiv.org/pdf/2010.14496
- Fedus, W. et al. 2019. *Hyperbolic discounting and learning over multiple horizons.* arXiv 1902.06865 (eq. 13; the γ_max bound). https://arxiv.org/pdf/1902.06865
- Geerts, J. P., Stachenfeld, K. L., Burgess, N. 2019. *Probabilistic successor representations with Kalman temporal differences.* arXiv 1910.02532 (abstract and set-up). https://arxiv.org/pdf/1910.02532
- Kurth-Nelson, Z., Redish, A. D. 2009. *Temporal-difference reinforcement learning with distributed representations.* PLoS ONE 4(10):e7362 (as abstracted). https://doi.org/10.1371/journal.pone.0007362
- Modayil, J., White, A., Sutton, R. S. 2014. *Multi-timescale nexting in a reinforcement learning robot.* Adaptive Behavior 22; arXiv 1112.1133 (as abstracted). https://arxiv.org/abs/1112.1133

**Cited by name, not re-read:** Gordon 1995; Tsitsiklis and Van Roy 1997; Sobel 1982; Tamar, Di Castro and Mannor 2016; Sherstan et al. 2018; Doya 2000; van Seijen and Sutton 2014; Kearns and Singh 2000; Sutton and Tanner 2005; Sutton et al. 2011; White 2017; Momennejad et al. 2017; Russek et al. 2017; Momennejad and Howard 2018; Tano, Dayan and Pouget 2020; Geist and Pietquin 2010; Mnih et al. 2015.

**Private checks:** /tmp/claude-0/EF6/chk.py, count.py, len.py. They are not evidence.

Nothing was trained, simulated or run on data. No data was opened. No operator switch is decided, and no fixed text for Claude is proposed.
