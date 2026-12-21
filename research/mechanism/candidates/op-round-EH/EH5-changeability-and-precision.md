# EH5: changeability and precision, consistent at every level

Designer EH5, round EH, 2026-12-21. Slot (op-round-EH/00-brief.md, EH5 row): **deepens EG4 and EG5 in one file with two sections.** Each family keeps its own three equations.
- **Part V** (changeability; from EG4) carries five repairs:
  - the level-consistent bracket c(level);
  - the squared form at "off", with log1p only at dilute levels;
  - far bins trained through the stored birth context;
  - the key-only extended ring for τ, with both seats counted in τ;
  - hold as its own bit.
- **Part P** (precision; from EG5) carries four repairs:
  - the moment-matched arm `kdn_fwd`, equal to EF1-C's certainty line at J = 1;
  - the corrected stationary gains μβ/n*;
  - a choice rule that can choose;
  - γ̄ overriding only entries whose key moment is flagged.

## First statement: equation counts, and longer or shorter than the parents

**Counting convention.** CCEB1's, as kept by CCEF1 and CCEG1:
- a recurrence, or a selection that changes state, is an equation;
- a ring buffer, a cumulative sum, a comparison or rank over it, and a stated MLP are primitives;
- underbraced sub-expressions that are not stored are accepted, but their tokens count;
- **a per-setting table of closed forms counts as part of its line.**

**Token footing.** Lengths are measured with CCEG1's own script (len.py: commands and single symbols; braces, spacing and decoration dropped). I ran it over EG4's and EG5's display lines and over mine, so the ratios are on the critics' footing. Script copy and inputs: /tmp/claude-0/EH5/len.py, eqV.md, eqP.md. This is not evidence.

| Family, arm | Equations | Parent (len.py) | This file (len.py) | Change |
|---|---|---|---|---|
| **V**: changeability | **3** (M, A, read) | EG4: 90 + 81 + 100 = 271 | 89 + 98 + 100 = 287 | **+5.9 % (longer)**. All the growth is the centre's definition c_ℓ = 𝔼(ς_ℓ z)², written inside line (2) as the convention requires. Without it the lines are 271 (0 %). Line (1) is one token shorter: τ loses its seat index |
| **P**, arm C (count) | **3** (o, V, n) | EG5-count: 124 + 97 + 77 = 298 | 298 | **0 % (same)** |
| **P**, arm K (KDN, reverse-KL) | **3** | EG5-kdn: 124 + 97 + 74 = 295 | 295 | **0 % (same)** |
| **P**, arm F (`kdn_fwd`, forward-KL, new) | **3** | nearest parent: EG5-kdn, 295 | 124 + 97 + 95 = 316 | **+7.1 % (longer)**. It is a new arm: its line (3f) carries the leave-one-out denominator |

**In short:**
- Part V is **6 % longer** than EG4, all of it from writing the level's centre into line (2).
- Part P's two old arms are **exactly as long** as EG5's. The new forward-KL arm is **7 % longer** than EG5's KDN arm.
- No family gains a line.
- Stored quantities that are not equations, listed as state:
  - the percentile trackers;
  - γ̄'s two running sums;
  - the key-only ring's cumulative key mass, and its clock.

---

## The equations

### Part V: changeability (three lines; EG4's lines with τ from both seats and the level-consistent centre)

Seats r ∈ {∘ her, • him}. The record i(r, h) is the moment whose bin h closes for seat r at step t. Products are entrywise over [P, K] = [910, 128] (EF1's layout).

$$
\textbf{(1) content}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)}_{\bar M_t}\;+\;\sum_r \mathcal N_r\Big[\varsigma^r_t\odot\kappa\big(\underbrace{e^{\bar A_t+u^r_{i}}\odot\tau_{i}\odot\pi^r_t\odot K^r_t}_{X^r_t}\big)\Big]\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2) changeability}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t\,r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}\;+\;\sum_r \mu^r_{i}\odot\kappa\big(X^r_t\big)^{\odot 2}\odot\Big[\big(\varsigma^r_t\odot Z^r_t\big)^{\odot2}-c_\ell\Big]\Big),\qquad c_\ell=\mathbb E_{z\sim\mathcal N}(\varsigma_\ell z)^2
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\Big(L\,G_\tau\,M_tk^r_t,\ (L\,G_\tau)^{\odot2}\,(P^+_t+V_t)\,k^r_t\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ P^+_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

### Part P: familiarity or precision (three lines per arm; line (3) has three written forms, one per arm)

Two streams σ ∈ {∘, •}. A reading seat s. Per head and layer (indices dropped).

$$
\textbf{(1) read}\quad o^s_t=\frac{A^s_{t,1:d_v}}{A^s_{t,d_v+1}},\;\; A^s_t=\sum_{\sigma}e^{q^s_t\cdot e_{s\sigma}}\Big[\sum_{i\in(t-W,t]}\pi^\sigma_i\, e^{q^s_t\cdot k^\sigma_i/\sqrt{d_k}+F^\sigma_t-F^\sigma_i}\,\tilde v^\sigma_i+e^{\omega}\big(n^{\sigma\top}_t\phi(q^s_t)\big)\begin{bmatrix}V^\sigma_t\,\hat a(q^s_t)\\1\end{bmatrix}\Big]
$$

$$
\textbf{(2) values}\quad V^\sigma_t=\bar V^\sigma_t-\frac{\mu\,\beta^\sigma_t\,\big(\bar V^\sigma_t\hat a-\tilde v_{1:d_v}\big)\big(\hat a\oslash\bar n^\sigma_t\big)^{\!\top}}{1+\mu\,\beta^\sigma_t\,\hat a^{\top}\big(\hat a\oslash\bar n^\sigma_t\big)},\qquad \underbrace{\bar V^\sigma_t=V^\sigma_0+e^{\kappa_V\Delta F^\sigma_t\,\mathbf 1\varrho^\top}\odot\big(V^\sigma_{t-1}-V^\sigma_0\big)}_{\text{not stored}}
$$

$$
\textbf{(3c) count}\quad n^\sigma_t=\bar n^\sigma_t+\frac{\mu\beta^\sigma_t}{1+\mu\beta^\sigma_t}\,\zeta_t\,a\odot\big(\mathbf 1-\bar n^\sigma_t\big),\qquad \underbrace{\bar n^\sigma_t=n^\sigma_0+e^{\kappa_n\Delta F^\sigma_t\,\varrho}\odot\big(n^\sigma_{t-1}-n^\sigma_0\big)}_{\text{not stored}}
$$

$$
\textbf{(3k) kdn}\quad n^\sigma_t=\bar n^\sigma_t+\mu\beta^\sigma_t\,\hat a\odot\hat a,\qquad \underbrace{\bar n^\sigma_t=\Big(e^{2\kappa_n\Delta F^\sigma_t\,\varrho}\oslash n^\sigma_{t-1}+\big(\mathbf 1-e^{2\kappa_n\Delta F^\sigma_t\,\varrho}\big)\oslash n^\sigma_0\Big)^{\odot-1}}_{\text{not stored}}
$$

$$
\textbf{(3f) fwd}\quad n^\sigma_t=\bar n^\sigma_t+\frac{\mu\beta^\sigma_t\,\hat a\odot\hat a}{\mathbf 1+\mu\beta^\sigma_t\big(s^\sigma_t\mathbf 1-\hat a\odot\hat a\oslash\bar n^\sigma_t\big)},\qquad \underbrace{\bar n^\sigma_t=\Big(e^{2\kappa_n\Delta F^\sigma_t\,\varrho}\oslash n^\sigma_{t-1}+\big(\mathbf 1-e^{2\kappa_n\Delta F^\sigma_t\,\varrho}\big)\oslash n^\sigma_0\Big)^{\odot-1}}_{\text{not stored}}
$$

**Order at each tick (P):** the clock F (a cumulative sum), then (3), then (2), then (1). Line (2) uses the prior n̄; line (1) uses the posterior n and V. An arm is one of (3c), (3k) or (3f); every arm is three lines.

---

**Read for this file:**
- the EH brief, its Rules for a design followed as written;
- problem-core-operation.md, both decisions, the 2026-12-21 one in full;
- brief.md: Goal, Long-term goal, Principles;
- report.md: the summary, the open list with its context notes (through round EG), and Report 132;
- CCEG1, CCEG2 and CCEG3: in full where they touch EG4 or EG5, and their shared items (CCEG2 H1–H7; CCEG3 H1–H3, the checklist and the rulings);
- EG4 and EG5 in full;
- EG1: equations, hosted interfaces (§2.6), ring records (§1.1), the u layout (§2.3), hold, §5 and §8;
- EG6 (harness v6): §3.3's u layout, §4.6, and the names of its rows.

**No data was opened. Nothing was trained, simulated or run on data.**

**Private checks** (/tmp/claude-0/EH5/; numpy, scipy, mpmath). They are not evidence; each confirms only algebra derived in the text.
- **c.py, c2.py: the centres per level.**
  - Dilute closed form against quadrature, to 10⁻⁶.
  - c_L(ν) by 64-point Gauss–Hermite against adaptive quadrature: relative error ≤ 2·10⁻⁵ for ν ≥ 1. With 32 points the error is 1.4·10⁻³ at ν = 1 and 1.5·10⁻² at ν = ½, so 32 points is not enough.
  - The squared form's efficiency at ℓ = 2: 0.665.
- **g.py: arm K's stationary precision and gain.** The closed form for n* agrees with iteration; the stationary gain is μβ/n*.
- **f.py, f2.py: the forward-KL increment.**
  - Equal to the exact moment-matched marginal, at 40-digit precision: relative error 6.5·10⁻¹⁵.
  - Equal to EF1-C's (2C) at J = 1: 2.1·10⁻¹⁵.
  - n₀ ≤ n_F ≤ n_K held over 150,000 random steps, with no violation.
  - EG5's amplification probe run for all three arms.
- **len.py:** token counts.
- **The choice rule's false-flip rates:** analytic, from normal tail probabilities. No simulation.

**Primary sources:**
- **Read in the original by the parents or the critics, taken as they quote them, and not re-read here:**
  - Mathys et al. 2011, eqs. 27–34 (EG4, CCEG1);
  - Kalman Delta Networks (arXiv 2609.07816), eqs. 11, 12, 17–18, 21, 22, 25 and Appendix B (EG5, CCEG1).
- **From memory, said so wherever used:**
  - Huber 1964 (Ann. Math. Statist. 35), Proposal 2: the scale equation's consistency constant E_Φ[ψ²];
  - moment matching as forward-KL projection (Minka 2001, expectation propagation);
  - Sherman–Morrison.

---

# Part V: changeability, consistent at every level (deepens EG4)

## V.1 What changed from EG4, and the where-list

Every object of EG4 is kept: M, A, W₀, A₀, S₀, κ(x) = 2√x/(√x + √(x + 4)), 𝒩_r, ς, π = φ_h m ⊘ ω, K, Y, Z, P⁺, V, r_A, and the read's L, G_τ, Π, VIB, D_θ. EG4's where-list items that are not named below are unchanged. **Changed or new:**

**1. The centre c_ℓ (CCEG1 EG4-S1).**
- c_ℓ is the mean of the squared, weighted, standardised error at calibration, at the stream's singular-evening level ℓ. It is Huber's Proposal-2 consistency constant (from memory), applied to the HGF's level-3 error.
- **Off** (ς ≡ 1): c = 1. The bracket is EG4's Z² − 1, the HGF's δ₂/κ at the fixed point.
- **Dilute ℓ** (ς = ℓ·rsqrt(max(Z², ℓ²)), so (ςZ)² = min(Z², ℓ²)): c(ℓ) = (2Φ(ℓ) − 1) − 2ℓφ(ℓ) + 2ℓ²(1 − Φ(ℓ)), in closed form.
  - c(8) = 1 − 3·10⁻¹⁴, c(4) = 0.99988, c(2) = 0.92054.
- **Learned** (ς = (ν_g + 1)/(ν_g + Z²) per row group): c_L(ν_g) by a fixed 64-node Gauss–Hermite sum. It is differentiable in ν_g; for example dc_L/dν = 0.0158 at ν = 8.
  - c_L(1) = 0.6227, c_L(2) = 0.6156, c_L(4) = 0.6678, c_L(8) = 0.7502, c_L(30) = 0.8954.
  - ν_g = 1 + softplus(·), so ν ≥ 1. That is where 64 nodes are accurate to 2·10⁻⁵ (check c2). This floor is engineering of the "learned" level, labelled as such. It is not a setting of the switch.
- **The log1p arm, at dilute levels only** (CCEG3 S1; §V.3): the bracket is log1p(min(Z², ℓ²)) − c₁(ℓ), with c₁(8) = 0.53345, c₁(4) = 0.53345, c₁(2) = 0.52111 (quadrature; a three-entry constant table).
  - **At "off" and "learned" the squared form is the only form.**
- **One function `vol_centre(level, ν, form)`** returns c_ℓ. It is exported for EG1's vol interface (EH1) and for EG3's changeability arm (EH4), which carry the same bracket (CCEG1 EG3-m3, EG6-m1).

**2. τ_i, each association's own interval, counted over every seat that writes the map** (CCEG1 EG4-m1; CCEG2 minor 1, minor 2).
- τ_{i,j} = min{T : Σ_{records ℓ of any seat writing this map, t_ℓ ∈ (t_i − T, t_i)} k_{ℓ,j} ≥ k_{i,j}}.
  - Under one shared map both seats' writes inform association (p, j). EG4 counted only the moment's own seat, so it overstated τ and the gain wherever both seats keyed one slot.
  - Under per-partner maps or `maps = two`, it counts the writers of that map.
- **Read from a key-only extended ring** `xr`:
  - 4,096 records (409.6 s at decimation 1) of the **running cumulative key mass** per slot (fp64, [4096, 128] per map) and the running clock (fp64, [4096]);
  - τ by `searchsorted` per slot on the monotone cumulative mass;
  - no sparsemax is recomputed (CCEG2 minor 2);
  - a gap record carries its Δt from `absence_clock`, so the first touch after an absence still has τ ≥ the gap.
  - It is a ring buffer and a cumulative sum, both primitives. τ is computed once at the moment's birth, stored (log τ, bf16) in its main-ring record, and carries no gradient.
- **The cap moves from 64 s to 409.6 s within a session.** The share of τ at the cap is logged per bin.
- **A per-slot last-touch cache (CCEG1 m2's alternative) is not adopted.**
  - It is exact only for one-hot keys: with fractional keys the interval to reach a share needs accumulated mass.
  - Under the convention, a carried value overwritten at each write is a selection that changes state.
  - The ring gives exact τ to 7 minutes and stays a primitive.

**3. Heads recomputed at closing from the stored birth context** (CCEG2 S1 = H1; the far bins trained).
- Each main-ring record stores the moment's **birth contexts** (c_{t_i}, c_{w,t_i}) (fp16, 2 × 512 per seat). The two are the same tensor outside streams on a strict K4 reading.
- At closing, the keys (from c) and the per-moment weights ω, μ, u (from c_w) are recomputed **with the current head weights**:
  - K = sparsemax(ℓ(c_{t_i})/T);
  - (ω, μ, u)_i = heads(c_{w,t_i}).
- **G1 holds unchanged:** the inputs are the birth contexts, which had not seen the moment's future (V6* is kept).
- **The head weights now get gradient from every closing**, bin 6 at decimation 1 included. That is the 60 % of streams on which EG4's μ (the third factor) got none.
- The context vectors themselves are detached across chunk boundaries: the encoder gets far-bin gradient only within a chunk. This is stated, and the per-bin share of head gradient and of encoder gradient is logged.

**4. Hold is its own bit** (CCEG3 m3 = H3; CCEG2 H3).
- **Criterion: EG1's.** ℍ = 𝟙[|M_{t−1} − W₀| ≥ κ_h] ⊙ 𝟙[rank in row ≤ n_k].
  - κ_h is the stream's running percentile, at the keep level's code, of |M − W₀| over **unheld** touched entries per row group (CCEG3's EG1 ruling: the tracker runs over unheld entries).
- **Held entries:** no ordinary write, and dA = 0.
- **`keep.decay` sets their decay:**
  - exempt: OU factor 1, and A frozen;
  - ages: content relaxes at e^A/2S₀ and A at r_A.
- **Hold is never entered through `keep.decay`.** A kept moment's entries are not put into the held set. With hold off, `keep.decay` has no object in this family: it is inert, and the test says so (V17).

**5. Trackers are state** (CCEG2 H2). One harness tracker class, carried per stream, without gradient:
- 128 log bins over [10⁻⁴, 10⁴], per stream × statistic × row group;
- reset at a life's start;
- a level code active only after ≥ 10/(1 − p) samples at its percentile p, with the warm-up share logged;
- included in every live-parity and checkpoint test.

This family carries three trackers:
- κ_k, on the keep criterion: own |Z|, or the harness's common z̄²;
- κ_h, on |M − W₀| over unheld entries;
- the harness's z̄² flag, read only.

**6. Names and slots** (CCEG2 minor 4, H3, H4).
- The harness's `OperatorRows` (v6, or v7 when EH6 lands) is imported. This family adds **no u bits**: `keep_changeability` and `keep_vs_floor` are already harness slots.
- `keep_vs_floor` takes v6's values: **reaches** (EG4's floor_first) and **exempt** (EG4's keep_first).
- The strict-reading context is selected per stream with `tree_where` and is computed for every stream in the K4 phase. There is no Python branch.

**7. Wording** (CCEG1 EG4-m3). Line (2) is **the HGF's level-3 mean step at the Riccati fixed point**. Away from the fixed point, Z is normalised by the steady-state spread at (A, τ), not by the filter's actual P. mean((ςZ)²) − c_ℓ is logged per association-age decile.

## V.2 Identities behind the lines

- **Level consistency.**
  - At the true drift variance, Z ~ N(0, 1) at every key share and interval (EG4's checks c and d; CCEG1 re-derived them).
  - So 𝔼[(ς_ℓZ)² − c_ℓ] = 0 **at every level**, by the definition of c_ℓ. Line (2)'s fixed point is the calibrated changeability at off, at learned and at every dilute level.
  - EG4's bracket (−1 at every level) settled where Var(Z) ≈ 1.3–1.6 at "learned" and about 8 % high at ℓ = 2 (CCEG1's table). That **underestimated every association's changeability at those levels**, not only that of singular moments.
  - With c_ℓ, a level acts on A only through the moments it bounds. That is what the singular-evening comparison is meant to isolate. Test V3′ pins it.
- **What each level bounds.**
  - Off: nothing; (ςZ)² = Z².
  - Dilute ℓ: (ςZ)² ≤ ℓ², so one moment's evidence on A is ≤ ℓ² − c(ℓ). With the log1p arm it is ≤ log1p(ℓ²) − c₁(ℓ).
  - Learned: (ςz)² = z²(ν + 1)²/(ν + z²)² is maximal at z² = ν, so it is ≤ (ν + 1)²/(4ν), a bound learned per row group. That is what "learned" means, and it is stated in G5.
- **Efficiency of the squared form at each level** (sensitivity to a variance ratio over the bracket's SD): 0.707 at off and at ℓ ∈ {8, 4}; 0.665 at ℓ = 2 (check c). The bound costs 6 % per step at ℓ = 2, the same as log1p costs at off.
- **The HGF identity:** δ₂ = κ(Z² − 1) and w₂ = κ at the Riccati fixed point (Mathys 2011 eqs. 32, 34; V8). At ℓ ≠ off, line (2) is that step with the Proposal-2 scale equation in place of the Gaussian one, consistent at the Gaussian model.
- **τ from both seats.**
  - τ has frame granularity, as in EG4: a slot keyed in every frame has τ = Δt whichever seats key it.
  - Counting both seats changes τ where they key a slot **intermittently and at different times**. Take two seats each keying slot j every 1/f frames, offset by half a period, on one shared map:
    - the filter is informed every 1/(2f) frames, so τ = Δt/(2f);
    - EG4's own-seat τ = Δt/f was twice that, which made the gain too large by up to √2 in the small-gain regime, where κ ∝ √X.
  - With `partner_maps` or `maps = two`, the per-map count is exact (V9′).
- **Every other identity of EG4 holds unchanged:**
  - the gain is the Kalman gain at the association's own interval and share;
  - Z has unit mean square for fractional keys;
  - P⁺k = ω Σ_j κ(X̄_j);
  - the hull bound, since κ < 1, keep gain ≤ 1 and Σ_r ≤ 1 after 𝒩;
  - a gap is one step;
  - rate invariance across decimations;
  - finite gradients (`sqrt_safe` with its floor at K_ε = 10⁻³).

## V.3 Arms and nestings (each pinned by a unit test)

| Arm | What it is | Role |
|---|---|---|
| **VOL-off** (A ≡ A₀) | a per-association slot write at the population's changeability and the association's own interval | **decisive** (rule V1) |
| **MOD-const** | μ a learned signed constant per row group | **decisive for μ** (rule V2) |
| `read = none` | V ≡ P⁺ ≡ 0 in (3) | decisive for the gain claim (rule V3) |
| `forget = free` | OU rate from an independent head | decisive for the OU tie (rule V4) |
| `vol_pe = log1p` | the bracket log1p(min(Z², ℓ²)) − c₁(ℓ), **at dilute levels only**; off and learned keep the squared form | gate; rule V5 |
| `centre = off_only` | EG4's −1 at every level | **reported only, never adopted**: it measures the level bias c_ℓ removes |
| `interval_span = 64` | EG4's 64-s cap | gate; replaces 409.6 only by the margin |
| `tau_seats = own` | EG4's own-seat τ | gate; replaces only by the margin |
| `vol_weight = none`; `mod_sign = positive`; `obs_interval = frame`; `gain_map` ∈ {κ, sigmoid, learned}; `slot_var` ∈ {mixture, linear}; PH-off | EG4's arms, unchanged | gate |
| `head_time = closing` | heads from c at closing time | reported only (fails V6*) |
| `regrad = birth_logits` | EG4's stored pre-activations, with no recompute | reported only, at gate: the H1 cost |
| EF1 C/slot at equal state | "how sure" against "how changeable" | rule V6 (shared run) |

## V.4 Forward pass (30 lines with its header) and tests

```python
# second='vol' in the code base; write_form=slot; store=off. rows (o,h,c)=(2,7,65); K=128; xr: key-only ring (cum. mass, clock), fp64
def vol_step(inp, sch, st, W, cfg):
    st = tree_where(inp.reset, W.init_state(), st)                    # births at (W0, A0); rings empty; trackers reset (H2)
    M, A, ring, xr, trk = st; u = inp.u                               # M, A [B,nm,2,7,65,K]
    Tg = cfg.absence_clock(inp.dt, inp.gap, u)                        # Δt the decays and the clock see (own.time)
    H = W.hold(M, trk.kappa_h, u)                                     # own bit: |M-W0| >= κ_h (tracker over unheld), top n_k; None if bit 0
    Mb, Ab = W.forget_V(M, A, Tg, inp.gap, H, u)                      # OU at e^A/2S0; Ā -> max(A0, A_min); held per keep.decay
    rec = ring.gather(sch.pos)                                        # closing records: birth contexts (c, c_w), log τ, Δt
    hk, hw = W.heads(rec.c), W.heads(rec.cw)                          # H1: recomputed now from birth contexts, current weights
    K = pool(sch.w, sparsemax(hk.l / W.T)); om, mu, uu = W.decode_heads(pool(sch.w, hw))
    tau = pool(sch.w, rec.logtau.exp())                               # interval over every seat writing this map
    pi = W.phi(sch.dT) * sch.m / om; X = exp(Ab[:, None] + uu) * rows(tau) * pi[..., None] * rows(K)
    k0 = W.kap(X); d = sch.Y[..., None] - Mb[:, None]                 # κ; each association's own error (clipped at dilute)
    z = d * sqrt_safe(pi[..., None] * rows(K) * (1 - k0), W.K_eps)    # Z, unit mean square when calibrated
    s, kp_ = W.sing(z, cfg, u), W.keep(z, sch, trk.kappa_k, u)        # ς with override; keep by the harness code
    h = where(kp_.on, 1 - (1 - k0) ** kp_.n, s * k0)
    h = h if H is None else h * ~H[:, None]; h = h / h.sum(1, keepdim=True).clamp_min(1)
    M1 = Mb + (h * where(kp_.on, sch.Yu[..., None] - Mb[:, None], d)).sum(1)          # (1); kept: unclipped target
    br = W.vol_pe(s * z, cfg.level(u), W.nu, cfg.form)                # (ςZ)^2 - c_ℓ; log1p - c1(ℓ) only at dilute under the arm
    dA = where(kp_.on, -kp_.logn * cfg.keep_lower(u) * (rows(K) > 0), mu * k0 ** 2 * br)
    A1 = W.floor_V(Ab, dA if H is None else dA * ~H[:, None], kp_.on, H, u)          # (2); keep_vs_floor: reaches | exempt
    x = W.build_x(inp, Mb, Ab, K, sch, u); c = W.mlp(LN(x)); hd = W.heads(c)
    cw = tree_where(cfg.strict(u), W.mlp(LN(W.build_xw(inp, Mb, Ab, sch, u))), c)    # H4: per-stream where
    k, q = sparsemax(hd.l / W.T), sparsemax((hd.q + cfg.need(u) @ W.Gn.T) / W.T)
    kf = tree_where(cfg.keys_from_w(u), sparsemax(W.heads(cw).l / W.T), k)           # filing key: c (D172, (i)) or c_w ((ii), (iii))
    tau_w, xr = xr.interval(kf), xr.append(kf, Tg, cfg.maps)          # own interval from records before t, then append (no grad)
    Pk, Vk = W.post_read(A1, hd, k, xr.interval(k)), W.drift_read(A1, k, cfg)
    r = cat(W.Pi[0](rd(M1, k)), W.Pi[1](Pk), W.Pi[2](Vk), W.Pi[3](rd(M1, q)), c, -1)
    ring = ring.write(inp.head, c=c.half(), cw=cw.half(), logtau=tau_w.log(), dt=Tg); trk = trk.update(z, M1, H, inp.flag, u)
    return (r, W.L(rd(M1, k)), (W.L * W.L)(Pk + Vk)), (M1, A1, ring, xr, trk)
```

**Helpers** (one where-list item each):
- `vol_pe(v, level, ν, form)`: `v**2 - vol_centre(level, ν, 'sq')`, or at dilute levels under the arm `log1p(v**2) - vol_centre(level, ν, 'log1p')`.
- `xr.interval(k)`: per slot, `searchsorted` on the cumulative mass for (C_now − k_j), returning the clock difference, capped at the span. No gradient.
- `trk`: the harness's tracker class.
- Everything else is EG4's.

**Tests.** EG4's V1–V14 are kept. Those restated or new here:

| # | Test | Pins |
|---|---|---|
| V3′ | Streams generated with known q and ω; one-hot intermittent keys (f ∈ {1, ⅛, 1/64}) and fractional keys (k ∈ {1, ½, ¼}). At A = log q, the mean of (ςZ)² − c_ℓ is 0 **at off, at learned (ν ∈ {1, 2, 8, 30}) and at ℓ ∈ {8, 4, 2}**, within statistical tolerance. The same for log1p − c₁(ℓ) at dilute levels. `centre = off_only` fails at learned and at ℓ = 2, and the failure is reported | CCEG1 EG4-S1 |
| V8′ | V8, worded "at the Riccati fixed point" | CCEG1 m3 |
| V9′ | `xr.interval`: Δt for a slot keyed every frame at share k (one seat or two); Δt/(2f) for two seats keying every 1/f frames at half-period offset on one shared map (Δt/f under `tau_seats = own`); per-map counts under `maps = two`; Δt/f for intermittent keys; gap Δt plus elapsed time after a gap; capped at 409.6 s (and at 64 s under the arm); equal to a brute-force sum over 4,096 records | CCEG1 m1, m2; CCEG2 minor 1, minor 2 |
| V10′ | log1p is reachable only at dilute levels: at off and learned `vol_pe` is the squared form whatever the arm flag says | CCEG3 S1 |
| V15 | **Birth-context recompute:** with frozen weights, heads recomputed at closing equal heads at birth bit for bit. At decimation 1, μ's head receives non-zero gradient from bin-6 closings. V6* (perturb the stream after t_i: pooled K, τ, ω, μ, u unchanged) still holds | CCEG2 S1, H1 |
| V16 | c_L(ν) by 64-node Gauss–Hermite against adaptive quadrature to 2·10⁻⁵ for ν ∈ [1, 10³]; ∂c_L/∂ν finite; c(ℓ) closed form to 10⁻⁶ | the centres |
| V17 | **Hold as its own bit:** hold on with `keep.decay = ages`: held entries take no write, dA = 0, and decay at their rates. Hold on with `exempt`: factor 1 and A frozen. Hold off with `exempt`: `keep.decay` changes nothing, and that is logged. A kept moment's entries never enter ℍ unless they pass κ_h. κ_h's tracker sees only unheld entries | CCEG3 m3 = H3 |
| V18 | Trackers: reset at a life's start; warm-up rule; checkpoint round trip; live equals training over a cached stream | CCEG2 H2 |
| V19 | u map round trip against `OperatorRows`; no added bits; `keep_vs_floor` ∈ {reaches, exempt} | CCEG2 H3 |
| V11′ | Live parity extended to xr and the trackers | live parity |

## V.5 Shapes, parameters, state, cost

**Parameters:** EG4's ≈ 1.03 M, unchanged. ν's floor adds none. The heads are the same heads, now evaluated on stored contexts.

**State per stream (live):**

| Item | Size |
|---|---|
| M and A | 2 × 116,480 fp32 (0.93 MB) |
| main ring, 640 records × 2 seats × (2 × 512 fp16 + 128 bf16 + fp32) | ≈ 2.9 MB |
| xr, 4,096 × 128 cumulative mass + clock, fp64, one map | ≈ 4.2 MB |
| trackers | ≈ 14 kB |
| **Total** | **≈ 8 MB** (EG4: 1.3 MB). It does not grow with the life lived |

**Cost per step** (both seats; in PK = 116,480 multiply-adds; estimates from shapes):
- EG4's ≈ 47 PK;
- head recompute at closing, about 14 closing contexts × 512 × 298 outputs at decimation 1, ≈ 2.1 M ≈ 18 PK;
- interval search, 12 comparisons × 128 per birth (negligible).
- **≈ 65 PK ≈ 7.6 M**; **≈ 9 M multiply-adds per step** with the encoder, under 0.1 GFLOP/s at 10 Hz.

**Training memory** (B = 64, L = 600; estimates, not measured):
- main ring blocks ≈ 0.5 GB, xr ≈ 0.27 GB;
- **≈ 11.5 GB compiled, ≈ 17 GB eager**;
- the long run at L = 1,200 checkpoints every 10 steps by default, with expandable segments (CCEG2 H5): ≈ 14–16 GB including the K4 phase's second context pass.

**Time:** ≈ **2.4–4.4 h per epoch** (EG4 2.3–4.0; +5–10 % for the head recompute).

## V.6 G1–G5 (CCEG3), with H1

- **G1.**
  - Every weight on moment i (K, τ, ω, μ, u) is a function of its stored birth contexts and of the records before t_i (V6*, V15).
  - The state (Ā, M̄) at closing has been written by the same moment's nearer bins. That is the operation's law, stated in G5.
- **G2.** No content-selecting gate. Not applicable.
- **G3.** The joint rule: keep is drawn independently of ℓ; a crossing moment is written at the keep gain with its unclipped content; below it, ς and the data clip.
- **G4.** One keep code (level as the stream's running {99th, 99.9th, 99.99th} percentile; budget n ∈ {10, 30, 100}; criterion; `keep.decay`). **Hold is its own bit** (§V.1 item 4).
- **G5, size and persistence, per level.** This is the column for the harness:

| Level | A larger moment's effect on its own persistence |
|---|---|
| **off** | Its Z² − 1 enters A with weight μκ², unbounded. **The direction is learned** (signed μ): where μ > 0 its association becomes more changeable (content forgotten and rewritten faster); where μ < 0, stiffer. Ordinary associations are calibrated (c = 1). The data's sign, per row group, is shown beside the switch **only where the row group's accumulated κ² mass ≥ 100** (CCEG1 m4); elsewhere "not identified". The clamp share at off and A's response beyond the stream's 99th percentile are reported here (CCEG3 S1) and are never a reason to change the form at off |
| **learned** | (ςZ)² − c_L(ν): one moment's evidence ≤ (ν + 1)²/(4ν) − c_L(ν), a bound learned per row group. Ordinary associations are calibrated (c_L) |
| **dilute ℓ** | evidence ≤ ℓ² − c(ℓ) (log1p arm: ≤ log1p ℓ² − c₁(ℓ)); content gain ≤ ℓ. **Ordinary associations are calibrated at every ℓ**, so the level changes only how far a singular moment moves A, in the learned direction |
| **keep (crossing)** | override: content at the gain of n repeats, unclipped; A lowered by log n (`lower`), or dA = 0 (`unchanged`) |
| **hold (own bit)** | held entries: no write, dA = 0; decay by `keep.decay` |
| **H1, at every level** | **The rates are not all blind to the present.** The OU rate is the state e^A/2S₀ (the law above) and r_A is static. But the heads that set u, μ and ω **of moments born after** a given frame read it through x (present innovation). So "after an unusual stretch, later moments write more plastically, or their surprises move A more" is a learned coupling at "off". It is logged (u and μ of moments born within 10 s after a p99 frame, against all moments). Masking the innovation from those heads is an optional labelled arm, not proposed as a default |

## V.7 Configurations the operator chooses (nothing decided; no default labelled as chosen)

| Row | What it sets in Part V | Training |
|---|---|---|
| `innovation_bound` (singular evening, dilute side) | ς with override semantics. **Off:** ς ≡ 1, squared form, c = 1. **Learned:** Student-t ς, squared form, c_L(ν). **Dilute ℓ:** H_ℓ in (1), (ςZ)² ≤ ℓ² in (2), c(ℓ), ω_min = ℓ⁻²; the log1p arm, if adopted by rule V5, acts here only | the harness's draw, equal shares; every level scored side by side |
| `keep_singular` | the harness's code; gain 1 − (1 − κ)^n, unclipped target; criterion common or own | the harness's draw after the curriculum |
| `keep_changeability` | `lower`: −log n on the kept entry. `unchanged`: dA = 0 exactly. Neither chosen | harness slot, ½ / ½ |
| **hold** (own bit) | the held set ℍ by accumulated deviation (§V.1); never through `keep.decay` | harness slot, ½ when keep is set |
| `keep.decay` | held entries: exempt (factor 1, A frozen) or ages; **inert without hold** (V17) | harness slot |
| **`permanence_floor`** | A ≥ log(2S₀ r_min) entrywise: content lifetime ≤ 1/r_min; it also floors the gain. **Levels span the gap law** (CCEG3 H2): r_min ∈ {none, 1/week, 1/day, 1/h}. **1/week is ≈ none inside training** (gaps ≤ 1 day) and labelled so. No level is chosen | the harness's levels (v7) at equal shares after the curriculum |
| `keep_vs_floor` | **reaches:** the floor clamps the state after keep and reaches held entries. **exempt:** the floor bounds ordinary writes only. Neither chosen | ½ / ½ where both act |
| The prior pull on means (placement only) | Built in: M → W₀ at e^A/2S₀, A → A₀ at r_A. **The pull and the floor act on the same rate from opposite ends:** pull off ⇒ rate ≡ 0 on means, permanence forced; floor ⇒ rate ≥ r_min, permanence forbidden. Not the same switch; no row wired; nothing chosen | trained at learned rates |
| `self_write`, `k4_write` | factors in m (both lines) | {0, ½, 1} at **(0.4, 0.2, 0.4)** |
| K4 readings | **(i):** ω, μ, u from c_w (stored, recomputed at closing); keys from c; **τ from the filing keys, labelled "(i), τ from c"** (CCEG3 m4). The form "(i), τ from c_w's keys" is named and not drawn: it would misstate the interval of the writes that happen. **(ii-a)/(ii-b):** keys and τ from c_w. **(iii):** every write quantity from c_w; its two labelled forms (her targets kept; her targets excluded). None chosen | the K4 phase, streams born in it |
| K4 word clause | no act is credited: met at `k4_write[words] = 1`; 0, `k4_words_input = off` and `w_other_words = 0` are broader, labelled as broader | inside the phase |
| `need_acts_stored` (ϑ_N) | no effect (no generator of her own acts) | n/a |
| `absence_clock` (`own.time`) | Δt of the OU step, of Ā, and of the gap record in xr (so how strongly associations reopen) | raw; a zero gap trains "stopped" |
| `partner_drain` (`mourn.drains`) | extra decay on gap steps of the object `partner_maps` names. Sub-row `drain_changeability`: "yes" is labelled **the record's neutral scope under per-partner maps; under one map a mixed object (it also drains what his seat wrote about her), labelled** (CCEG3 m1); "no" is narrower. Neither chosen | not drawn |
| `partner_maps` | one map or per partner; **also sets which seats' key mass τ counts** | identical on Seamless |
| `keep_vs_drain`; `map_rebuild` | as EG4 | live only; n/a |
| Erasing or overlaying | erase: in-place revision at the gain set by A and τ. Overlay: held entries (hold bit). Nothing else survives a revision. `cause_birth` has no object | — |
| `seek.forecast`, L27 | not used; structural guard V14 (no module consumes M, A, P⁺ or V outside the decoder; no gradient from any act path) | — |
| No place in Part V | `ache.ages`, `detach`, `letgo.*`, `hostile.binds`, `bond.any`, `protest.valued`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b, guests' templates, `send_snippets`, K9/Q36, habit exponents, `cause_birth` | — |

## V.8 Decision rules and budget (fixed before any run)

**The level-cell rule (shared with Part P; written once in §P.4).**
- Comparisons are scored on **15 pre-registered cells**: 5 innovation levels × {keep unset; keep set, pooled over level code, budget, criterion, `keep.decay` and `keep_changeability` by a fixed evaluation draw per dev chain; keep set with hold on}.
- A rule's winner needs a pooled win.
- A cell flips only if its interval excludes zero on the opposite side, at one-sided α_c = 0.05/(15 × number of comparisons in the rule).
- Every harness cell is still reported side by side.

**Rules:**
1. **V1, decisive:** EH5-V against VOL-off on L_pred at 2–30 s, interactions k ≥ 2, unclipped targets.
   - A win: pooled over the 15 cells, by the margin (the pooled interval excludes 0, and the difference is ≥ the pre-registered MDD), with no significant opposite cell.
   - Significant cells of both signs: "level-dependent", with the levels named.
   - EH5-V may also count by calibration per bin at equal L_pred.
2. **V2:** signed μ from context against MOD-const, by rule V1's test.
3. **V3:** `read = none` against VOL-off.
4. **V4:** `forget = free`, as EG4's rule 4.
5. **V5: `vol_pe = log1p` replaces the squared form at dilute levels only.** It does so if it wins on the dilute cells by the margin, or if the squared form fails the alive check at a dilute level while log1p passes. **Nothing measured at off or learned can install log1p** (CCEG3 S1: rule 5's off trigger is struck).
6. **V6:** EH5-V against EF1-C/slot at equal state (shared run); a winner only by the margin.
7. **Engineering arms:** `interval_span = 64`, `tau_seats = own`, `vol_weight = none`, `mod_sign = positive` and `obs_interval = frame` replace the default only if they win by the margin. `head_time = closing`, `regrad = birth_logits` and `centre = off_only` are reported only.
8. **Across families:** the baseline-representable slice (D172, keep unset, hold off, `partner_drain` unset).

**Alive** (EH5-V's own arm):
- the spread of A − A₀ is neither 0 nor at the clamp (clamp share < 1 % **at every level except off**; off's share is reported in G5);
- the bracket centred within ±0.2 **per level** and per key-support bin;
- median |μ| > 10⁻³;
- coverage of the 68 % interval 55–80 % per bin;
- > 8 slots in use;
- the hull holds;
- the per-bin share of head gradient > 0 in bin 6 at decimation 1.

**Budget** (GPU-hours, one 24-GB GPU, 1 epoch; estimates, not measurements):

| Phase | Runs | GPU-h |
|---|---|---|
| 0 | tests (EG1's that apply, V1–V19), throughput | < 0.4 |
| Gate | 17 runs (EH5-V × 2 lr, VOL-off, MOD-const, `read = none`, `forget = free`, `vol_pe = log1p`, `vol_weight = none`, `mod_sign = positive`, `obs_interval = frame`, `head_time = closing`, `gain_map = learned`, `slot_var = linear`, PH-off, `centre = off_only`, `interval_span = 64`, `tau_seats = own`) × 0.16–0.30 | 2.7–5.1 |
| Full, 1 seed | EH5-V, VOL-off, MOD-const, `read = none`, `forget = free` (5 × 2.4–4.4) | 12–22 |
| Seeds (2 more) | EH5-V and VOL-off | 9.6–17.6 |
| K4 phase | inside each run (+5–9 %) | 1–3 |
| Long pair, L = 1,200 | EH5-V and VOL-off, checkpoint every 10 | 5–9 |
| Evaluation | 15 rule cells × 9 runs on the pre-registered half of the dev chains; every harness cell; the 60–120-s band; carry per gap decade; per level centring | 3–6 |
| **Total** | | **≈ 34–63, central ≈ 47** |

**Lean (≈ 29–54, central ≈ 41):** `read = none` and `forget = free` as full runs only on a pre-registered trigger (alive, and within the GRU's seed spread of EH5-V or better at the gate). This weakens rules V3 and V4 to gate scale, which is stated.

## V.9 Every objection from the EG critics against EG4, and its repair

| # | Critic, item | Objection | Repair | Where it sits |
|---|---|---|---|---|
| 1 | CCEG1 count | −4 % on the common footing (EG4 said +3 %) | Measured with CCEG1's script: EH5-V is +5.9 %, all from c_ℓ's definition in line (2); 0 % without it | first statement |
| 2 | **CCEG1 EG4-S1** | the bracket is centred only at off; at learned and ℓ = 2 changeability is biased for every association | **c_ℓ = 𝔼(ς_ℓz)² (Proposal 2):** closed form at dilute levels, 64-node Gauss–Hermite at learned (ν ≥ 1), 1 at off; c₁(ℓ) for log1p; one exported `vol_centre`; V3′ at every level; the centring logged per level | line (2); §V.1 item 1; §V.2; V3′, V16 |
| 3 | CCEG1 EG4-m1 | τ counts only the seat's own keys | τ counts every seat writing the map; exact per map under `partner_maps`; arm `tau_seats = own` | line (1); §V.1 item 2; V9′ |
| 4 | CCEG1 EG4-m2 | τ capped at 64 s | the key-only extended ring (409.6 s), the cap share logged; the last-touch cache considered and not adopted (inexact for fractional keys; a state-changing selection) | §V.1 item 2; V9′ |
| 5 | CCEG1 EG4-m3 | "exact" should read "exact at the Riccati fixed point" | reworded; mean((ςZ)²) − c_ℓ per association-age decile logged | §V.1 item 7; V8′ |
| 6 | CCEG1 EG4-m4 | μ's sign weakly identified on barely touched associations | the sign is shown only where the accumulated κ² mass ≥ 100; MOD-const stays decisive | §V.6 G5; rule V2 |
| 7 | CCEG1 EG1-m3, join 2 | the vol interface should be EG4's lines and tests | Part V's lines (1)–(3), `vol_centre`, `xr.interval` and V1–V19 are the interface, for EH1 | §V.1 item 1; §V.4 |
| 8 | CCEG1 EG3-m3, join 3 | EG3-A inherits S1 | the same `vol_centre`, exported to EH4 | §V.1 item 1 |
| 9 | CCEG1 EG6-m1 | the harness needs a centre column for squared statistics | c_ℓ per level (and c₁(ℓ)) is given for the column, with V3′ as its compliance test | §V.1 item 1; V3′ |
| 10 | CCEG2 count | +3 % | stated on CCEG1's footing | first statement |
| 11 | **CCEG2 EG4-S1 = H1** | far-bin μ, ω, u ungraded on 60 % of streams | the birth contexts (c, c_w) stored by default; keys and heads recomputed at closing with current weights; V15; per-bin gradient share logged | §V.1 item 3; §V.4; V15 |
| 12 | CCEG2 minor 1 | interval capped at 64 s | `interval_span = 409.6` by default; 64 s is an arm | §V.1 item 2; §V.3 |
| 13 | CCEG2 minor 2 | sparsemax recomputed over 640 records per step | running cumulative key mass (fp64) and `searchsorted`; no sparsemax recompute | §V.1 item 2; helpers |
| 14 | CCEG2 minor 3, H5 | the long run near 22–23 GB eager | checkpoint every 10 steps by default in long runs, with expandable segments; ≈ 14–16 GB | §V.5 |
| 15 | CCEG2 minor 4, H3, H4 | duplicate u bits; names; a Python branch on a per-stream row | `OperatorRows` imported, no added bits; `keep_vs_floor` ∈ {reaches, exempt}; `tree_where` | §V.1 item 6; §V.4; V19 |
| 16 | CCEG2 H2 | the trackers are unspecified state | the harness tracker class; three trackers listed; V18 | §V.1 item 5 |
| 17 | CCEG2 H6 | every-cell sign rules almost always say "level-dependent" | the significant-flip rule on 15 pre-registered cells, with MDDs | §V.8; §P.4 |
| 18 | CCEG2 §2.4 placement | "waits for H1's default" | H1 is now the default | §V.1 item 3 |
| 19 | **CCEG3 S1** | log1p at off is a bound on one moment | **squared form at off and learned**; log1p only at dilute levels (arm); rule V5 cannot be triggered from off; the clamp share at off reported in G5 | line (2); §V.3; rule V5; V10′ |
| 20 | CCEG3 S2 = H2 | permanence-floor levels lean toward none | levels spanning the gap law {none, 1/week, 1/day, 1/h}, 1/week labelled ≈ none in training; none chosen; the prior pull's fact beside it | §V.7 |
| 21 | CCEG3 ruling | show the data's sign of μ beside the switch | G5 column, with item 6's threshold | §V.6 |
| 22 | CCEG3 m1 | `drain_changeability = yes` drains a mixed object under one map | labelled: neutral scope under per-partner maps, mixed under one map | §V.7 |
| 23 | CCEG3 m2 | "exempt: touched entries enter the held set" contradicts hold's criterion | removed: keep never enters ℍ; hold by accumulated deviation only | §V.1 item 4; V17 |
| 24 | CCEG3 m3 = H3 | hold tied to `keep.decay = exempt` | hold is its own bit; `keep.decay` sets the held entries' decay; inert without hold | §V.1 item 4; V17 |
| 25 | CCEG3 m4 | τ under (i) comes from keys built from c | labelled "(i), τ from c"; the c_w-key form named and not drawn, with its reason | §V.7 K4 |
| 26 | CCEG3 H1 | rate heads see the present innovation at off | stated in G5: the OU rate is state, but u, μ, ω of later moments read the present; logged; a masking arm optional | §V.6 |
| 27 | CCEG3 checklist | K4 shares, word clause, (iii) forms | (0.4, 0.2, 0.4); factor 1; two labelled forms, neither chosen | §V.7 |

---

# Part P: familiarity or precision, with a rule that can choose (deepens EG5)

## P.1 What changed from EG5, and the where-list

EG5's where-list is kept: the clock F, streams, queries, lags, values, feature map φ, addresses â, a and â(q), s_t = âᵀ(â ⊘ n̄_t), μβ, ζ, the rates, priors, keep, kernels. **Changed or new:**

**1. The arm `kdn_fwd`, line (3f)** (CCEG1 EG5-S1).
- It is the **moment-matched (forward-KL) marginal precision** of the exact rank-one posterior diag(n̄) + μβââᵀ:
  - n_j = n̄_j + μβâ_j²/(1 + μβs_{−j}), with s_{−j} = s − â_j²/n̄_j.
  - By Sherman–Morrison, 1/[(diag(n̄) + μβââᵀ)⁻¹]_jj = n̄_j(1 + μβs)/(1 + μβs_{−j}), and the increment above follows (f2.py: 6.5·10⁻¹⁵ at 40 digits).
- It uses the same OU predict as (3k): the variance relaxes to p₀ on the memory's clock.
- **It is EF1-C/delta's (2C) at J = 1** in the φ-feature metric, with π = μβ, a = â and Σ̄ = 1/n̄ (f.py: 2.1·10⁻¹⁵).
- **Arm K is unchanged:** KDN eq. 17, the reverse-KL mean-field diagonal. It is labelled **mean-field** wherever its precision is called certainty.

**2. Bounds of arm F.**
- **n₀ ≤ n_F:** the increment is ≥ 0, and the predict is EG5's harmonic mix.
- **n_F ≤ n_K under the same history:**
  - the increment is ≤ μβâ_j², since the denominator is ≥ 1;
  - the harmonic predict is increasing in n;
  - so by induction n_F,t ≤ n_K,t (f.py: no violation in 150,000 steps).
- So arm F lies within K's bounds and below K's stationary value n*.
- **The read mass** is ≥ n₀‖φ‖₁, with no 0/0, as in EG5.
- **Non-expansion of line (2)** holds for any positive n̄ (EG5 §2.3), so it holds in arm F.
- On a one-hot key, s_{−j} = 0 and F = K exactly.

**3. The stationary gains, corrected** (CCEG1 EG5-m1).
- At the stationary value the prior precision at the write is n* − μβ, so the gain along a one-hot written key is **μβ/n***, not μβ/(n* + μβ).
- At initialisation (n₀ = 0.05, μβ = 3.5, κ_n = 0.3, a write every 0.1 s; g.py):

| Head (clock rate) | n* | **gain μβ/n*** (corrected) | EG5's printed value |
|---|---|---|---|
| 1 s | 4.22 | **0.83** | 0.45 |
| 10 s | 7.45 | **0.47** | 0.32 |
| 1 min | 15.1 | **0.23** | 0.19 |
| 1 h | 104 | **0.034** | 0.033 |
| 10 h | 326 | **0.011** | 0.011 |

- The qualitative contrast stands: arm K's floor on plasticity is set by the clock, and arm C's floor, μβ/(1 + μβ) ≈ 0.78, is not.
- The contrast is weaker on fast heads than EG5 said, and unchanged on slow ones.
- T-E5's closed-form check now tests μβ/n*.
- Arm F has the same value on one-hot keys. On dense keys its stationary precision is lower and its gain higher.

**4. `kdn_noise = free`, labelled** (CCEG1 EG5-m3).
- ω = (1 − α²)p₀ + δt·softplus(·): the free head is ≥ 0 and is added to the tied term.
- Where it is positive, n no longer relaxes to n₀, and **n ≥ n₀ is lost** (the variance can exceed p₀).
- Labelled "not self-consistent at ω ≠ (1 − α²)p₀, lower bound lost". The test asserts n > 0 and logs the share with n < n₀.
- It is a sub-arm of K and of F, at gate scale only.

**5. The override on key-flagged entries only** (CCEG3 ruling on γ̄, m1).
- The override flag f°_i now fires only when the harness's common statistic z̄² is at or above the stream's running 99th percentile **at a frame of the entry's key moment**.
- An entry flagged only in its box (what followed) keeps its learned gate γ(context): that gate reads key context and c only, so it is already blind to the box's size.
- γ̄ is the running mean gate over entries **not key-flagged**: two no-gradient cumulative sums per head and stream (72 numbers), **listed as stored state** (not an equation; CCEG1 ruled it a primitive).

**6. Operator codes from the harness** (CCEG2 H3). EG5's c_t ∈ ℝ¹⁷ is replaced by the harness's `OperatorRows` vector u (v6: 39 slots), through the same projection widened to 39 × 128 (+2,816 parameters). The code-to-parameter map is tested against `OperatorRows`.

**7. The probe, capped** (CCEG2 minor 2). The per-head amplification probe iterates at most 10⁶ writes per head. It reports Â_h for **all three arms**, and whether |Vu|/x* changed by less than 10⁻³ over the last 10⁴ writes (converged) or not.

## P.2 What the probe says about the three arms (not evidence; algebra only)

EG5's two-key probe (c = 0.99, conflicting unit targets, β = 1, μ = 4, 60,000 writes; f.py):

| 1 − α per write | arm C | arm K | **arm F** |
|---|---|---|---|
| 10⁻⁴ | 0.985 | 0.983 | 0.984 |
| 10⁻³ | 0.87 | 0.94 | 0.95 |
| 1.6·10⁻² | 0.34 | 0.66 | **0.77** |
| 5·10⁻² | 0.19 | 0.36 | **0.51** |

- **The ordering is C < K < F.** The forward-KL arm amplifies **more** than the mean-field one in this probe, not less.
- **The reason.** Amplification in the probe is the read along the difference of the two keys growing toward the ridge-free least-squares answer x*. Anything that keeps the gain high along that direction weakens the implicit ridge.
  - K overstates certainty on the shared column, which damps the gain there.
  - F stores the calibrated (smaller) increment, so its gain stays higher and its fit is closer to the exact one.
- **What this changes in CCEG1's account.**
  - CCEG1 was right that K's "certainty" is overconfident by construction, so the old tie-break leaned.
  - But the probe does not support "that sense is what makes K prone to amplification". Overconfidence here **damps** amplification.
  - Arm F is added for **calibration** (its stored precision is the marginal of the exact posterior given its prior), not as an amplification repair.
- **Consequence for the rule.** The eligibility step reads the data's amplification measures, with Â_h reported for all three arms. If F fails eligibility where K passes, K is kept and labelled mean-field (§P.4).
- **The prediction is written before training:** on near-parallel conflicting keys, ρ_amp orders C < K < F.

## P.3 Nestings (each pinned by a unit test)

EG5's nestings are kept:
- N-plain = EE5;
- n₀ = 1 under C gives GDN eq. 10;
- arm K at W = 0, one stream, V₀ = 0, scalar α gives KDN with tied noise (T-E1);
- N-count-free = EF2;
- N-count-off; N-slot; N-full.

**Added:**
- **Arm F at W = 0, one stream, V₀ = 0** gives KDN's step with the posterior projected by moment matching instead of eq. 17 (T-E7).
- **Arm F's line (3f), at J = 1, is EF1-C/delta's (2C)** in the φ metric, with KDN's OU predict (T-E7).
  - This is a testable kinship, not a join: n beside Λ would be a fourth state (CCEG1, CCEG2).
- **On one-hot keys F ≡ K** (T-E8).

## P.4 The rule that chooses (written before training; an engineering choice, deciding no switch)

**Why EG5's rule could not choose** (CCEG2 S1, H6). It needed the same sign in every cell: 5 levels × (keep unset + 9 keep codes × 2 criteria × 2 decays) = 185 cells, with 3 seeds. With a true difference of 2 cell-SEs and independent cells, P(some cell flips by noise) = 0.986 (normal tails, analytic). The rule then fell to its tie-break, which gave arm K the levels where it lost (CCEG3 S1).

**The cells (pre-registered).**
- **20 rule cells:** 5 innovation levels (off, learned, 8, 4, 2) × {keep unset; keep budget R = 2, 4, 8}.
- Within a keep cell, each dev chain carries a code drawn once with a fixed evaluation seed from that budget's sub-codes (level code × criterion × `keep.decay`). The draw is the same for every arm and seed, so the cells are paired.
- **Streams per cell:** a fixed, pre-registered random half of the `eval_disjoint` dev chains with k ≥ 2, the same half for every cell and arm.
- Every harness cell (all 185) is still evaluated and reported side by side, outside the rule.
- **Where levels act in Part P** (CCEG1 m2): no arm's write reads the innovation. Levels reach the memory only through:
  - the γ̄ override on key-flagged entries (off and caps);
  - the data clip at ±2ℓ (caps);
  - the reserved keep columns.
  A level-dependent result is therefore read as the gate's, the clip's or the keep block's. It is stated so in the report.

**Per-cell statistic.**
- d_c = the mean over seeds and chains of L_pred(A) − L_pred(B), at 2–30 s, unclipped targets.
- Its SE combines:
  - the seed variance, pooled over every EG5-family arm run with 3 seeds (df = 2 × arms);
  - an interaction bootstrap paired across arms (2,000 resamples).

**Before the full runs, the minimum detectable difference is recorded per cell.**
- MDD_c = (z_{1−α_c} + z_{0.8})·SE_c, with α_c = 0.05/60 one-sided (20 cells × at most 3 comparisons), so MDD_c ≈ 3.99·SE_c.
- SE_c is taken conservatively from the gate: the larger of the GRU's two-seed variance in that cell and the variance between the arm's two learning-rate gate runs, plus the gate's bootstrap variance.
- If 240 evaluation passes would exceed 5 GPU-hours at the gate's measured pass time, the chains per cell halve once (pre-registered), and the MDDs are recomputed and stated.

**Comparisons, in order.**

1. **Eligibility** (EG5's rule 1, kept): the learnability gate and the data amplification measures (‖V − V₀‖_F ≤ 10× its 10-min value; ρ_amp ≤ 3 over the stream's whole history). Â_h is reported for C, K and F. An ineligible arm leaves the comparison; if all fail, EG5's fallback order applies.
2. **Stage 1, the projection (F against K).** This is one comparison; its outcomes are the four below. The KDN representative(s) go to stage 2.
3. **Stage 2, familiarity against precision (C against the KDN representative or representatives).** Same outcomes, with the null going to the KDN representative.

**The outcomes of one comparison (A against B).** Let 𝒲_A be the cells where A is better with its interval excluding 0 at α_c, and 𝒲_B likewise.
- **𝒲_A ≠ ∅ and 𝒲_B ≠ ∅: level-dependent.** **Both arms are kept** and reported per cell, with the levels named (CCEG3 S1).
- **𝒲_A ≠ ∅ and 𝒲_B = ∅:** A is chosen. It wins where the arms differ and is not significantly worse anywhere.
- **Both empty, and the pooled difference over the 20 cells (equal weights) significant at 0.05 two-sided and ≥ the pooled MDD:** the pooled winner is chosen (a small, consistent effect).
- **Both empty and the pooled difference not significant: null at every level.**
  - In stage 1 it goes to **F** if F is eligible (self-consistent in the forward-KL sense, CCEG1); otherwise to **K**, labelled mean-field.
  - In stage 2 it goes to **the KDN representative** (CCEG3).
  - Each null is labelled engineering, with the achieved power (the MDDs) stated.

**Secondary, only on a stage-2 null.**
- The paired long runs (L = 1,200, one seed each): L_pred at 2–30 s on late interactions (k ≥ 4) and the carry after gaps ≥ 10 min, by the same outcome rules.
- Their seed SD is **borrowed from the main runs** (CCEG2 S1), not taken from the single long-run seed.

**Noise check, at no training cost.**
- Inside the gate's evaluation, arm labels are permuted within learning-rate pairs, and the rule's code is run on the permuted results.
- The share of "level-dependent" outcomes under permutation is reported beside the result. Under the Bonferroni α_c it should be ≤ 0.05; a larger share is reported, not acted on.

**Familywise.**
- Under a true difference ≥ 0 in every cell, P(any false opposite flip) ≤ 0.05 over all 60 cell tests.
- At the MDD a cell is detected with probability 0.8.
- So "level-dependent" now needs evidence of both signs.

**What each outcome means is fixed now:**
- C: n is a familiarity metric, and the word "precision" is withdrawn for it.
- K: n is a mean-field posterior precision, overconfident on shared columns (labelled).
- F: n is the moment-matched marginal precision.
- Both kept: the report carries both, per level.

**Seeds** (CCEG2 minor 1). Three seeds each for C, K and F are **booked here and never cut**, because the rule needs them. Whenever this family is a first-wave pick, the harness must book them too.

## P.5 G1–G5

- **G1.**
  - The gate reads key context and c only (T-G1).
  - n̄ is the prior, μ is per head, and no arm's precision increment reads the innovation (C, K and F alike).
  - The clock reads every frame; it is dynamics, not a per-moment weight (H1, below).
- **G2.**
  - γ̄ on **key-flagged** entries at off and at caps: an ordinary moment's gate.
  - Box-only flagged entries keep γ(context).
  - γ = 1 only on the keep side (T-G2′).
- **G3, G4.** EG5's: the joint keep-with-cap rule; percentile levels; R ∈ {2, 4, 8}; `keep.decay` sets ϱ on the reserved columns. Part P has no hold set; the hold bit maps to "not implemented" for this family (CCEG3 H3's layout), tested.
- **G5, per arm:**

| | What a larger moment does to its own persistence at "off" |
|---|---|
| C | neutral: the count's increment ignores size; content enters linearly; absorbed at ≥ μβ/(1 + μβ) |
| K | neutral in the same sense; on long-lived addresses of slow heads absorbed weakly (gain down to μβ/n*) |
| F | neutral in the same sense; precision ≤ K's, so the same moment is absorbed at least as strongly as under K |
| All | **H1:** an extreme frame can raise the forget rate for the whole window, which shortens every evicted entry's weight, its own included. Logged |
| Cap level | content capped at 2ℓ; persistence as at off |
| Keep | exact in the reserved block; lasts by `keep.decay` |

## P.6 Forward pass (30 lines with its three-line header) and tests

```python
# u, uw [B,T,2,128] read/write tokens (±2ℓ clip; raw box for kept entries); ops [B,T,39] (OperatorRows); pi, w [B,T,2]; dt, dtc, gap [B,T]
# fok [B,W+T,2]: harness flag on the entry's KEY MOMENT (z̄² ≥ stream p99); fk: keep flag; trackers harness-owned; sch outside autograd
def eh5p_chunk(u, uw, ops, pi, w, dt, dtc, gap, fok, fk, sch, st, P):
    h, hw = u + P.c(ops)[:, :, None], uw + P.c(ops)[:, :, None]      # c: 39 -> 128 projection of the harness's u
    for l, Lp in enumerate(P.layers):
        ring, D, n, nb_last, Fp, gs = st[l]
        x, xw = LN(h), LN(hw)
        rate = maximum(softplus(Lp.wf(cat(*where(ops.rates_src, xw, x).unbind(2), ops)) + Lp.bf), ops.r_floor)
        F = Fp[:, None] + cumsum(-(1-gap)*dt*rate - gap*(dtc*softplus(Lp.rho) + dt*ops.drain*Lp.dmask), 1)
        dF, X, Xw = F - cat(Fp[:, None], F[:, :-1], 1), cat(ring.x, x, 1), cat(ring.xw, xw, 1)
        k, v, kw = Lp.Wk(interp(X, sch)), Lp.Wv(box(X, sch)), Lp.Wk(interp(Xw, sch))
        kp = fk[sch.ev] & ops.keep_on
        vw = Lp.Wv(box(Xw, sch, raw=kp))                                     # unclipped only if kept (G3)
        gl = sigmoid(Lp.ug(cat(interp(Xw, sch)[sch.ev], ops[sch.ev])) + Lp.bg)  # G1: key context and codes
        gbar, gs = cum_mean(gl.detach(), ~fok[sch.ev], gs)                    # γ̄ over entries not key-flagged (stored state)
        gam = where(kp, 1., where(fok[sch.ev] & (ops.level != LEARNED), gbar, gl))   # G2: key-flagged only
        beta = w_ring(ring, w)[sch.ev] * exp(F - F_ago(ring, F, sch)) * gam
        f = route(phi(where(ops.keysrc, k, kw)[sch.ev], Lp), kp, ops.R); ah, al = l2n(f), f / f.amax(-1, keepdim=True)
        mb, rc = softplus(Lp.mu) * beta, Lp.kn * dF[..., None] * rho_cols(ops)
        if P.arm == 'count': nb, nt = affine_scan(n, Lp.n0, rc, (mb/(1+mb))[..., None] * minimum(1, dt[..., None]/Lp.wbox) * al)  # (3c)
        elif P.arm == 'kdn': nb, nt = mobius_scan(n, Lp.n0, rc, mb[..., None] * ah * ah)                                       # (3k)
        else:                nb, nt = fwd_scan(n, Lp.n0, rc, mb, ah)          # (3f): sequential fused kernel, leave-one-out increment
        s = (ah*ah/nb).sum(-1); c = where(kp, 1/s, mb/(1 + mb*s))            # (2); keep: zero-noise limit, no inf
        lg = Lp.kV*dF[..., None]*rho_cols(ops) + 0.5*log(nb / cat(nb_last[:, None], nb[:, :-1], 1))
        qa = l2n(phi(Lp.Wq(x) + Lp.Gneed(ops), Lp))
        mv, Dt = kda_chunk(qa/sqrt(nb), ah/sqrt(nb), vw[sch.ev] - mm(Lp.V0, ah), lg, c, D*sqrt(nb_last))
        h = h + Lp.Wo(read(x, k, v, F, pi, nt, mv + mm(Lp.V0, qa), Lp)); h = h + Lp.mlp(LN(h))   # (1)
        hw = tree_where(ops.strict, write_stream_read(hw, xw, kw, vw, F, nt, Dt, nb, Lp), h)  # per stream; = h for D172
        st[l] = (keep_last(sch, X, Xw, F, pi, w), Dt/sqrt(nb[:, -1]), nt[:, -1], nb[:, -1], F[:, -1]-F[:, -1], gs)
    return LN(h[:, :, 0]), LN(h[:, :, 1]), st
```

**`fwd_scan`** (arm F): for each tick in the chunk:
- the harmonic predict n̄ = 1/(α²/n + (1 − α²)/n₀);
- s = Σ â²/n̄;
- n = n̄ + μβâ²/(1 + μβ(s − â²/n̄)).
- It is sequential in time, because s couples the columns.
- It is written as one fused recurrent kernel per layer (time loop inside; [B, 2, H, 64] per step, fp32), differentiated by autograd through the compiled loop, with no hand-written backward.
- It stores n̄ per step for `kda_chunk` (≈ 0.24 GB per layer at B = 128, T = 600).
- Arms C and K keep their parallel scans.

**Tests.** EG5's tests are kept (EF2's 18; T-E1–T-E6; T-G1; T-A1; T-L1; T-L2; T-S1; the row-compliance tests). New or restated:

| # | Test | Pins |
|---|---|---|
| T-E5′ | the stationary gain along a one-hot key equals μβ/n* (closed form against iteration, 10⁻¹⁰) at the five heads of §P.1 | CCEG1 m1 |
| T-E7 | arm F: the stored n equals 1/diag((diag(n̄) + μβââᵀ)⁻¹) in fp64 (10⁻¹²); equals EF1-C/delta's (2C) at J = 1 with π = μβ, a = â, Σ̄ = 1/n̄; at W = 0, one stream, V₀ = 0 it equals a reference KDN step with a moment-matched projection | CCEG1 S1, join 4 |
| T-E8 | n₀ ≤ n_F ≤ n_K under a shared random history (10⁵ steps, gaps, exempt columns); F ≡ K on one-hot keys | bounds |
| T-E9 | `fwd_scan` equals the per-step reference over ≥ 1,000 steps including gaps; gradcheck in fp64 | the kernel |
| T-N1 | `kdn_noise = free`: n > 0 always; the share with n < n₀ logged; the label is printed | CCEG1 m3 |
| T-G2′ | at off and caps a **key-flagged** entry's γ equals γ̄ (the mean over entries not key-flagged, no gradient); a **box-only** flagged entry keeps γ(context); γ = 1 only when kept | CCEG3 m1 |
| T-A1′ | the probe capped at 10⁶ writes; convergence flag; Â_h for C, K, F | CCEG2 minor 2; CCEG1 S1 |
| T-R1 | **the rule's code** on fixed synthetic tables of cell differences and SEs (inputs written by hand, not data): each of the four outcomes returned where expected; Bonferroni α_c; the borrowed seed SD | CCEG2 S1; CCEG3 S1 |
| T-U1 | the `OperatorRows` map round trip; the hold bit "not implemented" (0) for this family | CCEG2 H3; CCEG3 H3 |
| T-L1′ | live parity extended to γ̄'s sums over entries not key-flagged and to the trackers | CCEG2 H2 |

## P.7 Shapes, parameters, state, cost, budget

**Defaults (EG5's):** L = 3 layers, d = 128, H = 6, d_k = d_v = 32, d_φ = 64, W = 300 ticks, lags (0, 0.1, 0.5, 2, 10, 30) s, R ∈ {2, 4, 8}.

**Parameters:** EG5's ≈ 1.002 M, plus the code projection widened from 17 to 39 inputs (+2,816): **≈ 1.005 M**. Arm F adds none.

**State per stream pair (live):**
- memories (V, n) 76,032 fp32;
- γ̄'s sums 72;
- window ring ≈ 1.18 M fp16;
- clocks 36;
- trackers ≈ 14 kB.
- **≈ 2.6 MB** (≈ 4.9 MB with a filtered write stream).

**Cost per tick:**
- ≈ 3.6 M multiply-adds;
- arm F's recurrence ≈ 6 operations per column against the Möbius scan's 4, under 0.1 % of a step's arithmetic;
- arm F's sequential kernel costs time, not arithmetic: estimated **+5–20 % per epoch** (fused kernel at the low end, a compiled loop at the high end).

**Time per epoch:** C and K 1.0–2.2 h; F 1.1–2.6 h.

**Budget** (GPU-hours, one 24-GB GPU, 1 epoch; estimates, not measurements):

| Phase | Runs | GPU-h |
|---|---|---|
| Gate | EG5's 29 runs plus F × 2 lr (31) | 2.2–3.7 |
| Full, 1 seed | C, K, F, N-plain, N-window, N-lin, N-count-off; N-full `whole_session` (2–3) | 9.1–18.8 |
| Seeds (2 more) | **C, K, F** (never cut), N-plain | 8.2–18.4 |
| Long runs, L = 1,200 | C, K, F, N-plain | 2.9–6.0 |
| Extras off; L = 1 matched | EG5's | 1.8–3.9 |
| K4 phase | write pass for phase-born streams. Sub-batched at B/4 = 32 where the reading needs a shadow pass, the one remaining sub-batch cost (CCEG2 minor 3) | 1.8–3.6 |
| Evaluation | EG5's (1–1.5), plus the rule's 20 cells × 12 runs on half the dev chains (2–4.5) | 3–6 |
| **Total** | | **≈ 29–60, central ≈ 43** |

**Lean (≈ 19–41, central ≈ 29):**
- gate;
- C, K, F, N-plain, N-window, N-lin at 1 seed;
- two more seeds for C, K and F;
- the K4 phase;
- evaluation with the rule's cells.

The long runs are cut first; the secondary rule then cannot run, and a stage-2 null is reported as null. N-plain's seeds are cut next.

**Against EG5** (central 32, lean 18): +11 central and +11 lean. All of it is arm F (its runs and seeds) and the rule's evaluation passes, which CCEG1 and CCEG2 asked for.

## P.8 Configurations (nothing decided)

EG5 §7's rows are kept as written, with these changes:
- **`permanence_floor`:** r_floor on ordinary columns' clock rate. **Levels span the gap law, {none, 1/week, 1/day, 1/h}, with 1/week ≈ none inside training, labelled.** None chosen. `keep_vs_floor` ∈ {reaches, exempt} on the reserved columns under `keep.decay = exempt`; neither chosen.
- **The prior pull on means (placement):** built in (V → V₀ at κ_V, n → n₀). It acts on the same rate as the floor, from the opposite end. Removing it loses the non-expansion bound. No row wired; nothing chosen.
- **`self_write`, `k4_write`** at (0.4, 0.2, 0.4).
- **K4 readings per stream lifetime:**
  - D172, (i), (i) rates filtered (labelled broader), (ii), and (iii) in its two labelled forms, neither chosen;
  - the word clause met at factor 1; 0 and `k4_words_input = off` labelled broader.
- **`drain_trained`** is labelled **diagnostic, never adopted** (CCEG3 m2). `drain_precision` "yes" is the record's neutral scope, labelled; neither chosen.
- **`innovation_bound`:**
  - off: identity, γ̄ on key-flagged entries;
  - learned: the learned gate everywhere;
  - 8, 4, 2: the shared ±2ℓ clip with γ̄ on key-flagged entries.
- **`keep_singular`:** the harness code; reserved columns R ∈ {2, 4, 8}.
- **`precision_write` ∈ {count, kdn, kdn_fwd}, `gain_form`, `kdn_mu`, `kdn_noise`, `gate_box`, `delta_norm`** are engineering arms, chosen by §P.4 or the gate. They are not operator rows.
- **`seek.forecast`, L27:** no handle; guard T-S1.
- **ϑ_N:** no effect.
- **`absence_clock`:** δt̃ on gap ticks, for window, values and precision.
- **`cause_birth`:** no object (no causes).
- **No place in Part P:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `ache.ages`, `attn.feeds`, `omission.stings`, K4b, K9/Q36, `send_snippets`, habit exponents, `disclose.valued`, guests' templates.

## P.9 Every objection from the EG critics against EG5, and its repair

| # | Critic, item | Objection | Repair | Where it sits |
|---|---|---|---|---|
| 1 | CCEG1 count | +2 % / +1 % on the common footing | measured: C and K 0 % against EG5; F +7.1 % against EG5's KDN arm | first statement |
| 2 | **CCEG1 EG5-S1** | arm K's precision is mean-field and overconfident; the tie-break leans to it | **arm F (`kdn_fwd`, line 3f), the moment-matched marginal**, equal to EF1-C's (2C) at J = 1; the stage-1 null goes to F if eligible, else K labelled mean-field; Â_h for all three. The probe shows F amplifies more, not less (§P.2), stated | line (3f); §P.1 items 1–2; §P.2; §P.4; T-E7, T-E8 |
| 3 | CCEG1 EG5-m1 | the stationary gain should be μβ/n* | the table corrected (0.83 at 1 s; 0.011 at 10 h); T-E5′ | §P.1 item 3 |
| 4 | CCEG1 EG5-m2 | the level rule applies to a write without ς | stated: levels act only through γ̄ on key-flagged entries, the clip and the keep block; a level-dependent result is read as theirs | §P.4 |
| 5 | CCEG1 EG5-m3 | `kdn_noise = free` loses n ≥ n₀ | labelled "not self-consistent, lower bound lost"; the free part ≥ 0 and additive to the tied term; T-N1 | §P.1 item 4 |
| 6 | CCEG1 join 4 | K with the forward projection ≡ EF1-C/delta at J = 1 | written as arm F and tested; a kinship, not a join (a fourth state) | §P.3; T-E7 |
| 7 | CCEG1 ruling | γ̄ a primitive | kept, and listed as stored state | §P.1 item 5 |
| 8 | CCEG2 count | +3.3 % / +2.7 % | stated | first statement |
| 9 | **CCEG2 EG5-S1, H6** | the rule almost always says "level-dependent" and so defaults to K | significant flips only; 20 pre-registered cells, chains per cell pre-registered; MDDs from the gate's variance before full runs; Bonferroni α_c; a pooled test for consistent small effects; the secondary borrows the main seed SD; the label-permutation check | §P.4; T-R1 |
| 10 | CCEG2 minor 1 | the harness may not book the seeds | three seeds each for C, K and F booked and never cut; the harness must book them when the family is a pick | §P.4; §P.7 |
| 11 | CCEG2 minor 2 | probe length unbounded | capped at 10⁶ writes, with a convergence flag | §P.1 item 7; T-A1′ |
| 12 | CCEG2 minor 3 | K4 write stream sub-batched | noted as the one remaining sub-batch cost; priced | §P.7 |
| 13 | CCEG2 H2 | trackers unspecified | the harness tracker class for the key-flag and keep flags; T-L1′ | §P.1 item 5; T-L1′ |
| 14 | CCEG2 H3 | c ∈ ℝ¹⁷ is not the harness's u | `OperatorRows` (39) through the widened projection; T-U1 | §P.1 item 6 |
| 15 | **CCEG3 S1** | a level-dependent result went to KDN | null at every level → KDN (labelled engineering); **level-dependent → both kept**, reported per level | §P.4 |
| 16 | CCEG3 ruling on γ̄, m1 | the override also fired on box-only flags | key-moment flags only; box-only flagged entries keep γ(context); γ̄ listed as stored state; T-G2′ | §P.1 item 5; §P.5 |
| 17 | CCEG3 m2 | `drain_trained` teaches compensation | labelled diagnostic, never adopted | §P.8 |
| 18 | CCEG3 m3, H2 | floor levels lean toward none | {none, 1/week, 1/day, 1/h}; the prior pull's fact beside it | §P.8 |
| 19 | CCEG3 H1 | the clock reads every frame | kept, stated in G5 and logged | §P.5 |
| 20 | CCEG3 H3 | one hold layout | hold "not implemented" for this family, mapped to 0 and tested | §P.5; T-U1 |
| 21 | CCEG3 checklist | K4 shares, word clause, (iii) forms, ϑ_N, no Claude text | as in §P.8 | §P.8; §S.6 |

---

# Shared sections

## S.1 Training data and objective (both families)

**Data.**
- Seamless Interaction, `official_split = train`: both people of every interaction, 100-ms windows, through training/data/loader.py's `Windows`.
  - Part V uses EF1's chained-stream server.
  - Part P uses EB6's session cache and chained iterator.
- Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test.
- Similar corpora only if extracted by the same pipeline; none is named.
- **Live inputs only:**
  - face blendshapes, presence, head, voice with `vad_live`, Mimi codes of the last complete frame, `stt_word_emits`, live-rebuilt text;
  - offline speech and word onsets are targets only.
- **Streams:**
  - lives of 4–40 interactions;
  - gap steps between them (Δt 0 with p = 0.1, else log-uniform on [10 s, 1 day]);
  - decimation k ∈ {1, 2, 3} drawn per stream;
  - Part V: B = 64, L = 600; Part P: B = 128, chunks of 600 with carried, detached state.
- **No data was opened for this file.**

**Objective (the harness's; nothing new):**

L = L_pred + β·Σ_t Σ_d max(λ_fb, KL_d) − α·(InfoNCE contrast of the bottleneck against his true future) [+ Part P's code and kernel terms, EB6's formula 2]

- L_pred is the masked Gaussian likelihood of both people's channels and words over horizons τ ∈ (0, 60] s.
- **The 60–120-s band is reported, not trained.**
- Targets are clipped at ±2ℓ at dilute levels and scored unclipped.
- One epoch per run (1.0·10⁸ processed steps), with the pre-registered trigger for a second epoch on the final pick only.
- **The writes are not losses.** Lines (1)–(2) of each family regress their state online, and BPTT trains everything that shapes them.

**Why this objective makes her state carry what brief.md's Principles ask:**
- **Changeability (V) gets three gradients from the one likelihood:**
  - through the read's spread;
  - through later gains, which pay only if a change persisted;
  - through forgetting across gaps.
  The level-consistent centre makes all three see a calibrated A at every level, so a level's effect is only what it does to singular moments.
- **Precision (P)** is trained by whether a familiar address should resist and a fresh one yield. The three arms are three hypotheses about how that protection accrues: bounded familiarity, mean-field precision, or moment-matched precision. The data choose by a rule that can now choose.
- **Persistence across turns and days (Goal):** what lasts over a gap is (M − W₀, A − A₀) in V and (V − V₀, n − n₀) in P. How much lasts is lived state, through the operator's clock.
- **Others through her own body (Principle 3):** one map in seat order (V), or two weight-tied towers (P). His lived futures write her state through the same law.
- **Homeostasis (Principle 6):** every term is a proper score or a discrimination of his real future. Nothing maximises his expressions.
- **One objective (Principle 10).** **Learned, not derived:**
  - the update forms (the Riccati gain, the HGF step, the Kalman delta step and its projections) are forms, like the delta rule;
  - every rate, sign, noise, key, gate, prior and plasticity is learned;
  - the HGF's coupling is a learned signed head;
  - `gain_map = learned` lets V depart from κ's shape;
  - P's arm is chosen by data.
  - No behaviour is derived by hand. No situation, behaviour or emotion category appears in either mechanism.

## S.2 Comparison with existing operations

| Operation | Part V (changeability) | Part P (precision) |
|---|---|---|
| **Softmax attention** | Attention keeps items and has no per-item rate. V's rings serve **when each association was last informed, by anyone** and each moment's own weights. Its memory is a fixed P × K map | Line (1) is attention over the 30-s window, with a lived memory competing inside the same normaliser, weighted by its familiarity or precision row |
| **S4, Mamba** | Δ comes from the present input. V's timescale per association is accumulated from lived surprise, persists across gaps, and sets gain and spread together; its interval is the association's own | the decay is per-stream clock; the write corrects rather than accumulates; the step size is lived state |
| **Linear attention, fast weights, DeltaNet, GDN** | GDN's gain is one scalar per head from the present input. V's gain is a P × K matrix of state (A) × own interval (τ) × share | Line (2) at n₀ = 1 is GDN eq. 10; P adds a lived diagonal preconditioner relaxed to a trained prior |
| **LSTM, GRU** | O(C) state, no binding; V holds 116,480 bindings, each with its own lived rate | exact recall within W; per-address lived plasticity beyond it |
| **NTM, DNC, memory networks** | usage decides allocation there; V's usage-like quantity (τ, now from both seats) sets each association's **gain**, not where to write | the count or precision is a continuous usage that sets the step and the read mass; no link matrix |
| **Kalman filters, KDN, Gated KalmaNet, Kalman/Bayesian fast weights** | process noise is constant or from the input there; in V it is per-association state written by the HGF step, at the association's own interval | arm K is KDN's diagonal step; **arm F is KDN's step with a moment-matched projection**, the marginal of the exact rank-one posterior. Both sit inside a two-tower read with tied OU noise, and a bounded familiarity alternative is chosen against them by data |
| **HGF, volatile Kalman filter** (Mathys 2011, 2014; Piray and Daw 2020) | line (2) is the HGF's level-3 step at the Riccati fixed point. **At non-"off" levels it is the HGF step with a Proposal-2 consistent scale equation**, a robust-scale HGF that stays calibrated at every bound. To my knowledge no published HGF or VKF uses such a centre. The coupling is a signed, context-decided head | — |
| **Changepoint models** (BOCPD; Adams and MacKay 2007, from memory) | they keep a run-length posterior; V keeps only a lived log-volatility per association, so a change raises A and then decays, with no run-length state | — |
| **Latent-cause models (EG2)** | the complement: EG2 files apart; V revises in place at a rate the association has learned. Joining them needs four assignments, refused | P has no causes |
| **EF1-C (the first pick's certainty)** | V has no count; its gain settles where surprises match their predicted spread; it reopens after absence (τ) | **arm F is EF1-C/delta's certainty line at J = 1** in the φ metric; kin, not joinable (n beside Λ is a fourth state) |

**What neither family can do:** recall one moment exactly beyond its window or ring; represent a new cause; value or choose her own acts.

## S.3 Ingredients (cited to the X-files, op-round-EA/X1–X3) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Matrix fast-weight state | X3 A3 (R79, R80, R95); X1 U1 | M (V); V (P) |
| Values filled in by what followed; an event-gated retroactive write with an eligibility trace as key | X1 S8 (R22–R31); X2 I9 (R35, R39) | V's ring with birth contexts; P's eviction write |
| Write by innovation | X3 B1 (R123–R125) | both line (1)/(2) writes |
| Evidence tempered by responsibility; evidence-counted gain | X3 B2 (R77, R78, R85) | πK inside κ (V); μβ along â (P) |
| Drift volatility on evidence; two clocks per item | X3 B5 (R78, R79) | A (V) |
| Forgetting in the variance only | X3 B6 (R86, R87) | κ_n separate from κ_V (P) |
| Elapsed-time step; a gap is one step | X3 B7 | OU steps; xr's gap record; P's clocks |
| Presence as missing data | X3 B8 | m in π (V); w (P) |
| Memory carrying its own uncertainty; a floor on plasticity | X1 U10 (R23–R30) | P⁺, V (V); n* and μβ/(1 + μβ) (P) |
| Bounded-influence weight | X3 B11 (R88, R89) | ς, now with its consistent centre |
| Low-dimensional modulation of the operation's learning rates; broadcast modulators | X1 R4 (R22, R25, R27); X3 D5 (R94, R95) | u, μ heads (V) |
| Population prior plus a per-pair fast part | X2 I5; X3 D4 | (W₀, A₀, S₀); (V₀, n₀) |
| One law for both people | X3 A8 | seat order; tied towers |
| Multi-horizon likelihood; contrast; bottleneck | X3 D1–D3 | the harness loss |
| Need keys a read, never shifts a mean | X3 D6 | G_need in q only, zero on Seamless |

**From outside the X-files:**
- the HGF's level-3 step (Mathys 2011, as read by EG4 and CCEG1);
- KDN eqs. 11–25 (as read by EG5 and CCEG1);
- **new here, from memory:** Huber's Proposal-2 consistency constant; forward-KL moment matching (Minka 2001); Sherman–Morrison.

**New in this file:**
- a level-consistent centre for a learned volatility step;
- each association's interval counted over every writer of a shared map, from a cumulative-mass ring;
- weight heads recomputed at closing from stored birth contexts;
- a moment-matched precision arm in a two-tower Kalman memory;
- a pre-registered arm-choice rule with significant flips and MDDs.

**Left out, deliberately:**
- σ₃ as a state, and a run-length state: a fourth state each;
- a per-association last-touch timestamp: inexact for fractional keys, and a state-changing selection;
- KDN's dense covariance: d_φ² per head, a fourth state;
- an innovation-dependent precision weight: it would read the moment's size at "off";
- log1p at off or learned (CCEG3's ruling);
- the store, and replayed volatility evidence (V);
- joining V and P: four assignments.

## S.4 Ablation predictions (Principle 5; written before training)

| Removed or changed | Predicted change |
|---|---|
| `centre = off_only` | A lower by roughly log 1.3–1.6 on ordinary associations at "learned" and slightly lower at ℓ = 2; carry across gaps longer and gains smaller there; the level comparison shows a difference on ordinary content that the centred form does not |
| `tau_seats = own` | gains too large on slots both seats key; worse calibration right after turn exchanges; A slightly lower to compensate |
| `interval_span = 64` | associations untouched for 1–7 min in session reopen less; L_pred in the first seconds after their reuse worse |
| `regrad = birth_logits` | μ on bins 5–6 stays near initialisation at decimation 1; MOD-const ties on far bins |
| `vol_pe = log1p` at dilute levels | about equal on average; fewer clamp hits at ℓ = 8 |
| arm F against arm K | equal on sparse keys; on dense keys F follows changes on familiar addresses faster, and ρ_amp is higher (C < K < F) |
| arm C against the KDN arms | C better on slow heads after long lived histories (clock-free floor); the KDN arms better where a fresh context should be learned in few writes and protected after |
| override on key-flagged only, against EG5's any-frame flag | no change at "learned"; at off, box-only extreme entries are gated as ordinary ones by context, which is what they were |
| `keep_singular` forced at test | kept moments read back across gaps (P exempt); V's `lower` holds them longer than `unchanged` |
| permanence floor forced at test (1/day) | everything lived across an overnight gap relaxes toward the population; for 1/week, no change within the sampled day |

## S.5 Relations, joins, hand-offs

- **EH1 (code base v3):**
  - Part V is `second = vol`: lines (1)–(3), `vol_centre`, `xr.interval`, the birth-context recompute, hold's own bit, V1–V19.
  - vol × td (EG3-A) uses the same `vol_centre`.
- **EH4 (EG3 deepened):** EG3-A takes `vol_centre` and the per-level alive check.
- **EH6 (harness v7):**
  - the centre column (c_ℓ, c₁(ℓ));
  - the §P.4 rule as a harness rule for any arm choice (15 or 20 cells, significant flips, MDDs, borrowed seed SD, permutation check);
  - the tracker class;
  - the permanence-floor levels spanning the gap law;
  - hold as its own bit, "not implemented" for Part P.
- **Refused joins:**
  - V × P (A beside n: four assignments);
  - V with the store;
  - P's n inside EF1 (beside Λ).

**Left open (each with its honest limit):**
- **O1.** Change against noise is still confounded within one association's history (EG4's O1). Repair: the logged correlation of A with later persistence; scored as VOL-off if absent.
- **O2.** τ is exact only within 409.6 s without a gap. The cap share is logged.
- **O3.** c_ℓ is the consistency constant at the Gaussian model. Under heavier tails the calibrated A at non-off levels differs from the true drift variance by a level-dependent factor. Logged as mean((ςZ)²) − c_ℓ by level and by age decile. No repair within three lines, because a data-adaptive centre would need a state.
- **O4.** Arm F's sequential kernel is untested on the installed stack. If T-E9 fails or the time cost exceeds +20 %, F runs at gate scale only, and the stage-1 null goes to K, labelled mean-field. That is stated now.
- **O5.** The probe's ordering (C < K < F) is a probe, not a bound. The data measures decide eligibility.

## S.6 What could reach Claude (named, nothing decided)

Reads usable for evaluation:
- Part V: Ā at the present key, u, P⁺k and Vk, τ at the present key;
- Part P: nᵀφ(q), β_eff at the query's address.

They drive nothing inside the operation. Whether any is offered to the coupling is the operator's (`send_snippets`, K9, Q36), and it is not decided here. **No numbers or words are proposed for Claude's prompt, and no fixed text for Claude is proposed.**

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
