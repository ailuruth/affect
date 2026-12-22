# EQ6: timed contingency, final, with J-tc-inn written and counted

Designer EQ6, round EQ, 2026-12-22. Slot: row EQ6 of op-round-EQ/00-brief.md. **Deepens EP6 (J-tc).** EP4 is read for its dead time, its window form and the sustained-bleed repair that CCEP1 asked of it.

## Count and length, first

- **Three equations in every setting, three display lines, three assignments.** The main setting's lines (1), (2), (3) and the strong-form block (1s) are **byte-identical to EP6 as filed**. Every repair in this file sits in the where-list, the harness or a label.
- **Counting convention.** CCEB1's convention as kept through CCEN1, with R-N1 applied once and CCEO1's rulings R-O1 to R-O6, counted with CCEH1's script (copied unchanged to /tmp/claude-0/EQ6/len.py) over the display blocks of this file. R is given on both footings (R-O2). On R-O4's footing ∅ is a symbol (−41).
- **The recount (CCEP1 EP6-m1).** EP6 filed 565 / 585 / 668. The filed line (3) is labelled "law and read" (230 tokens). The 235 came from a private copy labelled "lift, law and read". The correct figures are **560 weak; 580 strong with R symbolic; 663 strong with R written** (519 / 539 / 622 on R-O4's footing). I reran the script over EP6's file and got 177 + 153 + 230, with (1s) at 103.

| Setting | Lines | Weak | Strong, R symbolic | Strong, R written | R-O4 footing | Against EP6 (recounted) |
|---|---|---|---|---|---|---|
| **J-tc final (main)** | (1), (2), (3) | **560** | **580** | **663** | 519 / 539 / 622 | **identical (0 %)** |
| **J-tc-inn** (`tc.source = innovation`) | (1), **(2·inn)**, (3) | **610** | **630** | **713** | 569 / 589 / 672 | +50 (+8.9 % weak; +7.5 % R written) |
| arm `nonarrival_ref = compensator` | **(1·A)**, (2), (3) | 585 | 605 | 688 | — | +25 (+4.5 % / +3.8 %) |
| J-tc-inn with the arm | (1·A), (2·inn), (3) | 635 | 655 | 738 | — | +75 |
| CCEP1's J-tc-inn as proposed (positive-part source; λ° written out) | (1), its (2·inn), (3) | 638 | 658 | 741 | — | the critic's figure |
| the same, with λ° written p°_{t−1}(Δ) as here | | 609 | 629 | 712 | — | one footing with this file's 610 |

- **Longer or shorter than the parent:** the main setting is **the same length as EP6 (0 %)**. J-tc-inn is a new setting written this round. It is 28 tokens shorter than CCEP1's estimate of 638 / 741, but only because λ° is written as the displayed p°_{t−1}(Δ); on that same footing it is **one token longer** than CCEP1's form (610 against 609). §5 explains why the source differs. The compensator-clock arm is +25, not CCEP1's ≈ +12, because the reset factor has to be displayed for two clocks.
- **No repair adds a line.** Nothing is hidden: no sub-equation is defined outside the display except by a stated primitive, a parameter-only term or a schedule fact.

---

## The three equations

$$
\textbf{(1) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^r_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

$$
\textbf{(3) law and read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad h_t=\mathrm{MLP}_c\Big(\big[\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\big]_{\ell}\Big),\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big)
$$

**Under `strong` and `complete`** (unchanged from EP6), both seats' code inputs are read through her body map:

$$
\textbf{(1s)}\qquad x^{r}_t=\big[R(y^{r}_t,m^{r}_t);\ m^{r}_t\big],\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

**J-tc-inn, the setting `tc.source = innovation`.** Line (2·inn) replaces (2); lines (1) and (3) are unchanged. Her source rows are written twice: once as her actual typed changes e°, and once as her **compensator** c°, the change mass her own calibrated law expected in that frame (her change hazard times her type law):

$$
\textbf{(2·inn) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,e^{\circ};\ c^{\circ};\ e^{\bullet}\,]_{t-\delta}\big),\quad c^{\circ}_t=\mathrm{sg}\big(p^{\circ}_{t-1}(\Delta)\,\pi^{\circ}_{t-1}\big),\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

**Arm `nonarrival_ref = compensator`** (CCEP1 EP6-m5; reported, never chosen by loss). Line (1·A) replaces (1). The mark then reads the compensator accumulated along the laws she actually held, not the present law at his age:

$$
\textbf{(1·A) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t,\ A^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,\big(s^r_{t-1}+\Delta,\ \tilde A^r_t\big)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[\tilde A^r_t\ge-\log\kappa^{\varnothing}\big],\quad \tilde A^r_t=A^r_{t-1}-\log\big(1-p^r_{t-1}(\Delta)\big)
$$

**Order at each step** (EP6's order, plus the dead-time ring):
1. line (1) on both seats;
2. line (2): the decay, then the write of moment t − 0.1 from the one-frame buffer, weighted by that moment's own keep flag;
3. the dead-time ring takes frame t's source vector and exposure, and the traces advance on the frame δ steps back (b_{t+1}, χ_{t+1});
4. line (3).

A gap is one absence step: g_t = 1, no write (m = 0), Δt_t = κ_u(Δ), and the ring and traces are frozen.

### Where-list: changes from EP6 marked ▲ (everything unmarked is EP6's where-list verbatim)

**Line (1): the change record and the clocks**
- x^r_t, E (a causal convolution over 8 frames, in → 128, GELU, 128 → 32; one weight set per input type, shared by both seats; body in bf16; last layer, ξ − ξ̄ and q in fp32), π^r_t, g_t, o^r, κ^∅ = 0.05 and S^r_{t−1}: as EP6.
- ▲ **γ = ρ_{ι,k} · γ̂** (CCEP2 EP6-T1, T2, T4). γ̂ = exp(θ − mean θ) ∈ ℝ³²_{>0}, with its geometric mean pinned at 1.
  - **There is one ρ per input type ι** (raw 68, reading 49) **and per decimation level k ∈ {1, 2, 3}.** Each is a no-gradient running population quantile set so that, pooled over both seats and the batch, ρ̄ = 5 % of the present frames of that type and level have ‖γ̂ ⊙ (ξ − ξ̄)‖ > 1/ρ.
  - **ρ is read at chunk start and held for the whole chunk.** After the backward, the 95th percentile of ‖γ̂ ⊙ (ξ − ξ̄)‖ over the chunk's present main-row frames of that type and level is taken (`kthvalue` on ≤ 76,800 numbers). ρ's EMA, with a half-life of 200 optimiser steps, moves toward its reciprocal. Pair rows (§6.2) never enter the pool.
  - The fixed point (q depends on ξ̄, which depends on past changes, which depend on ρ) converges because the EMA is slow against one chunk. `tc.rho_share` checks it, per seat, per type and per level.
  - All the ρ_{ι,k} are frozen at the end of training. Live, a person who moves more crosses more often.
- ▲ **The surrogate's temperature T_e is held per chunk and kept wide enough for a live gradient band** (CCEP1 EP6-m4). The forward is hard (𝟙[q ≥ 1]); the backward is σ(log q / T_e) on log q.
  - T_e = min(4, max(0.25, Q_{β̄}(|log q|) / 2.06)). Here Q_{β̄} is the β̄ = 10 % quantile of |log q| over the chunk's present main-row frames of that type and level, read at chunk start from the previous chunk's statistics with the same EMA as ρ.
  - **Why 2.06:** σ(z)(1 − σ(z)) ≥ 0.1 (40 % of its peak) exactly when |z| ≤ 2.063. So at least β̄ = 10 % of present frames lie where the surrogate's slope is at least 40 % of its peak, **whatever the shape of the distance distribution**. Pinning a quantile (ρ) fixes where q = 1 sits; T_e fixes how many frames are near it in log units.
  - If the distribution separates, T_e widens and the gradient per frame shrinks as 1/T_e, but the gradient never empties. The cap at 4 bounds the surrogate's bias; when the cap binds it is logged and printed beside results, and nothing is redrawn.
  - Logged per seat: the share of frames with σ′ > 10⁻³, the share in the 40 % band, and T_e.
  - **Label:** "the straight-through surrogate is biased; its band is kept populated by a pre-registered share (β̄ = 10 %), never by loss".
- ▲ **Wording of the mark** (CCEP1 EP6-m5): ∅•_t fires when, under the law held before this frame and read at his own age, **a quiet span as long as his present one has probability at most κ^∅**. It is not "his staying unchanged through this frame".
- ▲ **Arm (1·A):** A^r is the compensator clock, the accumulated −log(1 − λ) along the laws actually held. Ã^r_t is its value before this frame's reset. It resets with the age. Under a calibrated law, A at each change is unit-exponential (time rescaling, Brown et al. 2002, from memory), so the mark then reads "a wait this long was a κ^∅ event under what she believed at each moment". Its state is one fp64 scalar per seat.

**Line (2): the table**
- Events e^r_t ∈ [0,1]^{K+1} (K = 8 learned types and the non-arrival mark; one W_p for both seats), exposure x^r_t, C̄₀, the rate a_t, the increment-form decay in fp64, and m_{t−1} with the buffered keep flag: as EP6.
- ▲ **Traces with a dead time** (CCEP1 EP6-m2, EP1-m4): b_{t,ℓ} = α_ℓ^{Δt} b_{t−1,ℓ} + (1 − α_ℓ^{Δt}) e_{t−δ}, and χ likewise with x_{t−δ}.
  - **δ is the one shared dead time** `qc.dead_time` (the harness item that v10.2 takes over from EP4; §4). It is measured in phase 0a, frozen with R's hash, and never chosen by loss.
  - A source then meets a target no fewer than δ frames later in every quadrant, self and cross.
  - The ring of δ frames is frozen on gaps and zeroed at a life's birth.
  - Trace constants are bounded, τ_ℓ = 0.3 s + 14.7 s · σ(θ_ℓ) (EP4's form), and initialised at 0.3, 1, 3 and 10 s.
- ▲ **C̄₀ wording** (CCEP3 §3.6): "C̄₀ is the relaxation target (C₀ with the pull on, 0 with it off); a life is born at C₀ at either pull; a drain returns the scoped table to C₀ whatever the pull."
- **Distinct entries:** [b; χ] ∈ ℝ²⁰, C_{t,ℓ} ∈ ℝ^{20×20}, so 1,600 fp64 numbers per stream. Under `nonarrival = off` with `self_nonarrival = off`, the ∅ columns are identically zero and are not stored: 18 × 18 = 324 per lag, 1,296 per stream, EP4's size exactly (§9).

**Line (2·inn) only**
- ▲ **The compensator c°_t ∈ [0,1]^K:** her change hazard of frame t, p°_{t−1}(Δ) = 1 − S°_{t−1}(s°_{t−1} + Δ)/S°_{t−1}(s°_{t−1}) (line (3) at t − 1), times π°_{t−1}, the softmax of her type logits from MLP_ℓ(h_{t−1}) (the type law of her next change).
  - It is under stop-gradient (sg) and formed before frame t's content (G1).
  - It is zero where her seat is absent, not at risk, or on a gap step.
  - p° is computed in fp64 as −expm1(d), with the cast made before log S (§3); c° then enters the fp32 traces.
  - Σ_k c°_{t,k} = p°_{t−1}(Δ) ≤ 1, so a frame writes at most its own mass on this row too.
- ▲ **The source vector** [e°; c°; e•] ∈ [0,1]^{9+8+9} = [0,1]^{26}. His rows stay his events. The targets are unchanged (e ∈ [0,1]^{18}). So C_{t,ℓ} ∈ ℝ^{28×20} (560 per lag; 2,240 per stream), or 26 × 18 = 468 per lag with ∅ off.
- **What the table then holds** (§5): N's her-actual rows and her-compensator rows against the same target columns and the same exposure. Their difference is the cross-moment of her **signed** point-process innovation e° − c° with his later changes, and their log-ratio is its lift. Both are stored as non-negative counts, so the log read stays defined.

**Line (3): the lift, law and read**
- Everything is EP6's: the proportional pseudo-counts γ̄ (with p̄ from C₀); ω_ℓ initialised at the lift; MLP_c 1,672 → 256 → 128 with mLN (2,312 inputs under J-tc-inn); MLP_ℓ 128 → 256 → 66 in fp32; m̂^r; L^r; B^r(τ); Π, VIB and D_θ in fp32; κ_t with `p3.kappa_inverse` under strong.
- ▲ **The log-survivals are evaluated in fp64 with the cast before log S** (CCEP2 EP6-T5): lawp and s are cast to fp64, then logsumexp and log_ndtr run in fp64. A cast of the difference after fp32 evaluation is refused (test `tc.score_fp64_order`).
- ▲ **Label** (CCEP1 EP6-m5): "the type term is a soft cross-entropy, exact only for one-hot types".
- **Label** (kept): "the closed-form part of the read, L[ξ̄ + p m̂], carries the first change only; later changes reach the read through D_θ".
- ▲ **Label** (D171, after CCEP3 ruling 7): "δ delays what the table counts and what the table's read is addressed by; the present held codes ξ̄ and both ages enter the read undelayed, so δ bounds no output and is not there to prevent copying."

---

## In words

- **Her state is a table** kept per lag. It records how often each learned kind of change in either person was followed, at least δ frames later, by each kind of change in either person, and how often a person's expected change failed to come. Beside that it keeps how often each could have been seen.
- **A change is learned:** the frame where a person's learned code leaves a learned ball around the value it held. Its content is sorted into one of K learned types, one alphabet for both people. How many frames count as changes overall is a pre-registered grain (about the top 5 % of departures); who changes when is learned.
- **Each person has their own clock.** From the table, addressed by what each just did, she reads the law of when each of them will next change, on that person's own clock, and of what kind the change will be.
- **In J-tc-inn the table also holds, beside her actual changes, the change mass her own law expected of her at each frame.** So "his changes follow what she actually did more than what she was expected to do" is a region of her state. Under a calibrated law, the part of her → him that her following of him explains cancels between the two rows.
- **Across an absence** the table only fades: toward the population's table with the pull on, toward "holding nothing" with it off.
- **Nothing in the operation names a partner, a situation, a behaviour or a feeling.**

---

## 1. Every EP-critic objection against EP6, with its repair and where it sits

The table covers EP6 itself, the joins the critics proposed from EP6 (J-tc-inn, J-tc-δ, J-tc-ι), and the objections against EP4 or EP1 that the brief carries into this slot (the dead time and sustained bleed).

| # | Critic, objection | Repair | Where |
|---|---|---|---|
| 1 | **CCEP1 EP6-m1** (also the figures in CCEP2 §0 and CCEP3 §0): the count is 560 / 580 / 663, not 565 / 585 / 668 | Recounted with the script over the filed lines: 560 / 580 / 663 (R-O4: 519 / 539 / 622). The [P-EP6] / O7 cell is filled with these figures (§12) | Count; §12 |
| 2 | **CCEP1 EP6-m2:** no dead time; "ℓ ≥ 2" is a trace index, not a lag; the 8-frame detector window lets two detectors fire up to several frames apart on one movement | (a) **The traces read e_{t−δ}** with the shared, measured δ (`qc.dead_time`). (b) **`pair_lag_min` is restated in frames:** L_pair's window counts use delay δ_pair = δ + 7, the dead time plus E's receptive field minus one, so one movement seen by both detectors at different points of their windows is never a pair L_pair counts. (c) The near-aligned diagnostic runs at ±1 … ±8 frames. The index rule is retired | where-list (line 2); §4; §6.2 |
| 3 | **CCEP1 EP6-m3:** L_pair windows start from C₀ and relax toward C̄₀, which brings the marginals back (independent-pair lift 1.257 against 1.000) | **EP4's window form:** window-own counts from zero, a ≡ 1, m ≡ 1, no C₀, the shrunk lift log((NT/(B̃Ẽ) + g)/(1 + g)) with B̃, Ẽ ≥ 1 frame and g = 0.1. No gradient from L_pair to ω, C₀ or γ̄. Test `tc.pair_invariance` (rescaling either person's type rates leaves Λ^pair unchanged to 10⁻⁶) | §6.2 |
| 4 | **CCEP1 EP6-m4:** pinning P(q > 1) = 5 % does not pin the density at q = 1, so the surrogate band can empty | **T_e from a running quantile of |log q|**, so that ≥ 10 % of present frames always lie where σ′ ≥ 40 % of its peak; held per chunk, per type and per level; capped at 4 (logged) | where-list (line 1); §2 |
| 5 | **CCEP1 EP6-m5:** the mark's wording; it reads the present law, not the compensator of the laws lived through; the type term's label | The wording is corrected. **The compensator-clock arm (1·A)** is written and counted (+25), reported with cells split and never pooled; the main setting keeps the filed reference (it decides nothing about the switch; §8). The soft cross-entropy label is added | where-list; (1·A); §8 |
| 6 | **CCEP1 EP6-m6:** the row changes his likelihood, not only his state | Label beside the row: "with the mark on, the survival law after a mark is a fresh wait, so the row also changes what his law learns; one law serves both draws and can tell a fresh wait from a long one only through the ∅ trace in Λᵀb". NLL_time is printed per row level and never pooled | §8; §13 |
| 7 | **CCEP1 EP6-m7:** price footing | Every set sum quotes the one-seed figure and the two-seed figure beside it (EO5's footing) | §11.3 |
| 8 | **CCEP1 EP1-m4:** one dead time for every family; EP6's traces need it | `qc.dead_time` is consumed, not re-measured: one δ per R hash, read by every family that forms a cross-person lag. This file asks v10.2 for it (§12) | §4; §12 |
| 9 | **CCEP1 EP4-S1, carried into this slot:** the dead time guards offset and instantaneous bleed, not sustained bleed | (a) **`inputs.debleed`**: the shared harness item at the 100-Hz input, with b̂ fixed in phase 0a and frozen with R's hash. (b) **A pre-registered voice rule for L_pair** in this family's form: the window rows' codes are formed from voice-masked inputs when the rule fires; the state is unchanged. (c) The label. (d) A structural fact: events here are changes, so a sustained level writes nothing (§4.3) | §4 |
| 10 | **CCEP1 EP4-m2:** p̂° is a capped product of lifts, not a probability | J-tc-inn uses her **calibrated per-frame change hazard and type law** from line (3), trained by the exact likelihood; no product of lifts | (2·inn); §5 |
| 11 | **CCEP1's J-tc-inn as proposed** (positive-part source (1 − sg λ°)e°): **found here** to remove almost nothing at per-frame hazards and to over-correct at large ones (§5.2: lift 1.663 → 1.617 under a confounded null at λ ∈ {0.03, 0.12}; 1.467 → 0.892 at λ ∈ {0.3, 0.8}) | **The compensator form:** her actual rows and her compensator rows are kept side by side. Their expected counts are equal under the null given calibration, exactly, at any hazard (algebra in /tmp/claude-0/EQ6/inn.py, not evidence). CCEP1's form is kept as a priced reference cell in the full set (`inn_form = positive_part`), never adopted | (2·inn); §5 |
| 12 | **CCEP3 §6.1:** J-tc-inn with EP4's p̂° (≈ 755) | Answered by row 10: the calibrated hazard replaces p̂°. Counted: 610 / 630 / 713 | Count; §5 |
| 13 | **CCEP2 EP6-T1:** ρ must be held within a chunk, with its update order stated | Held at chunk start; updated after the backward by `kthvalue` and the EMA; fixed point by a slow EMA; `tc.rho_share` per seat, per type and per level | where-list (line 1); §2 |
| 14 | **CCEP2 EP6-T2:** under `own_code = raw` the pool mixes two code types | One ρ (and one T_e) per input type, pooled across people | where-list (line 1) |
| 15 | **CCEP2 EP6-T4:** ρ frozen live is wrong at another decimation level | One ρ (and one T_e) per decimation level k ∈ {1, 2, 3}, each set by the same rule; the live k reads its own | where-list (line 1) |
| 16 | **CCEP2 EP6-T5:** `.double()` after the subtraction | **Cast before log S** in the step (the mark and p°) and in the score; `tc.grid_exact` tests ages up to the longest in-session quiet span; `tc.score_fp64_order` refuses a post-subtraction cast | where-list (line 3); §3; §10 |
| 17 | **CCEP2 EP6-T7:** L_pair windows as a second sequential loop | **Run as extra batch rows** inside the main time loop: B′ = B + M·B rows (his seat only on pair rows, no MLP_c, no law, no decoder), fed from the declared, prefetched cache (E4). Each window's counts accumulate in P | §6.2; §10 |
| 18 | **CCEP2 EP6-T8 and E1, E3, E4, E6:** interface | The step returns v10.2's tuple ((cd_her = None, μ, σ², aux), st); `keep_lag = 'buffer'`; aux carries her 0.1-s forecast, the reading index and the held code ξ̄; L_pair's shifted partners are declared negatives (`negatives_source = cache`) | §10; §12 |
| 19 | **CCEP2 EP6-T9:** a per-frame Python loop is launch-bound; MAC scaling over-states the saving | One full run is priced at 3.36 (3.2 × 1.05 for merged pair rows at M = 7), with the low end read as not below 2.9. A `torch.compile` / CUDA-graph step is an engineering option (the step is pure, its shapes static). κ̂ per block is from phase 0a (§11.3) | §11 |
| 20 | **CCEP2 K1:** κ by time share; the 3090 and 4090 priced apart | Per-block κ types declared with planning shares (launch 0.6, bf16 MLP 0.3, fp32 decode 0.1). Planning κ is 1.24 on a 4090 and 1.60 on a 3090. Phase 0a's κ̂ replaces both | §11.3 |
| 21 | **CCEP2 memory:** merged rows add 0.3–0.6 GiB | Booked: + ≈ 0.4–0.7 GiB at M = 7; headroom still ≥ 11 GiB (estimate; `mem.reserved` measures) | §11.2 |
| 22 | **CCEP2 E1:** four step signatures; no `read` | `tc_step(inp, sch, st, W, cfg) → ((None, μ, σ², aux), st)`; `read` = line (3) at given horizons | §10; §12 |
| 23 | **CCEP2 E2:** no chunk-level step | tc uses the default `run_chunk` (the per-frame loop). It needs the default to pass the prefetched pair rows per frame (`inp.pair`) and the chunk schedule `sch` (ρ, T_e, gap bits, window flags) | §12 |
| 24 | **CCEP2 E3:** the family loop runs no keep flag | Needs `W.keep.flag_from_aux(aux_{t−1}, inp_t, trk)` run by the harness before step t; its result enters `inp.keep_n`. tc's aux carries what the flag needs: her 0.1-s forecast from code° and the fp32 reading index | §10; §12 |
| 25 | **CCEP2 E4:** `score_chunk_local` against cached negatives | L_pair's shifted partners are declared `negatives_source = cache`, prefetched with the batch by (interaction, frame range) including 7 warm-up frames before w₀; the amended test shuffles only undeclared frames | §6.2; §12 |
| 26 | **CCEP2 E5:** no acts re-entry on families | **Not used:** tc refuses acts (`cd_her = None`; code° holds the her → him quadrants, route TC6). `Family.reenter` stays the default and is never called for tc | §12; §13.3 |
| 27 | **CCEP2 E6:** aux lacks the held code | aux carries ξ̄ (main rows); `l_dist` reads it | §10 |
| 28 | **CCEP2 J-tc-δ** (δ as `pair_lag_min` and the trace floor's bound) | Taken in a stronger form: δ in every trace (state and read), δ + 7 in L_pair's windows | where-list; §6.2 |
| 29 | **CCEP2 J-tc-ι** (events weighted by 1 − sg λ) | The same weighting as CCEP1's positive part, on both seats. Row 11's algebra applies: at per-frame hazards it is ≈ e, so it is not taken. The compensator form is the repair | §5.2 |
| 30 | **CCEP3 §3.6:** "off" means "no timed mark"; never pooled with O3's row | Label and harness: J-tc's `nonarrival` results are never pooled with O3's (EO3/EK3/EJ3) row. The B.10 O7 cell reads "off = no timed mark; untimed non-arrival still written as exposure without event (by construction, not separable)" | §8; §12; §13 |
| 31 | **CCEP3 §3.6:** ρ̄ labels | "A change is a departure as large as about the top 5 % of Seamless's frames' departures (per input type and decimation level); ρ is frozen live, so live a person who moves more crosses more often." Beside `omission.stings`: "an expected change is expected at this grain" | where-list; §8 |
| 32 | **CCEP3 §3.6:** C₀ birth wording | "C̄₀ is the relaxation target; a life is born at C₀ at either pull" | where-list (line 2) |
| 33 | **CCEP3 ruling 7 (EP4's δ), carried:** D171 and live labels for δ | Both labels printed here, since J-tc now has δ (where-list line 3; §4.4) | where-list; §4 |
| 34 | **CCEP3 ruling 8 (EP4's `inn_sign = both`), carried:** her expected-but-absent events are her own non-arrival | The compensator row is her expected change mass at every frame. Where she did not change it is her expected-but-absent mass: her own non-arrival in the record's sense, outside `omission.stings`. `tc.source` is a setting, never pooled, never reported against the switch | §5.4; §13 |
| 35 | **CCEP3 §8 (EQ-b): EP5's guard set wherever her-source quadrants are read** | `guard.act_reader_formed_with` with **checkpoint lineage**: no act head is trained or run on any tc checkpoint, main or J-tc-inn | §13.3 |
| 36 | **CCEP3 slot EQ2 / brief:** equal-state comparison with EP4 at the same alphabet size | §9: tc at ∅ off (1,296) against ctg L = 4 (1,296), identical; tc at ∅ on (1,600) against ctg L = 5 (1,620, +1.25 %); J-tc-inn against J-ct-inn at L = 6 and 7 in the full set. Same K = 8 per person, same δ rule, R, decoder, targets and L_pair form | §9 |

**Serious objections against EP6:** none was filed (CCEP1, CCEP2 and CCEP3 all found 0). **The one serious objection carried into this slot** (CCEP1's EP4-S1, sustained bleed) is answered at the input, at L_pair and by a label (row 9). **The one new finding** (row 11: the positive-part innovation removes almost nothing at per-frame hazards) is repaired inside the same three lines.

---

## 2. The change detector: the pin, the band, the order

- **What the scale is.** ρ_{ι,k} fixes, per input type ι and decimation level k, the radius at which the pooled 5 % of present frames cross. ρ̄ is a pre-registered grain (CCEP3 ruling 10: an admissible resolution constant, like K or the frame length). It is never chosen by loss, Rule A or a gate; the 2.5 % and 10 % arms are reported only.
- **What is learned.** Which axes count (γ̂), what the code encodes (E), when changes fall, and how often each person changes relative to the pooled grain. Distortion (L_dist) keeps the definition honest: at a fixed rate, changes should fall where the stream moved most.
- **The order inside a step:** ρ and T_e are read from `sch` (held for the chunk) → q → hard bit forward, surrogate backward → held code → ages. After the backward: `kthvalue` for the 95th percentile of ‖γ̂ ⊙ (ξ − ξ̄)‖ and the 10th percentile of |log q|, per (ι, k), main rows only. Then the two EMAs (half-life 200 steps).
- **The band.** T_e is set from the previous chunks' |log q| distribution so that ≥ 10 % of present frames sit where σ′(log q / T_e) is at least 40 % of its peak. CCEP1's failure case is a separated distribution: most frames near q ≈ 0, 5 % far out. There Q_{10 %}(|log q|) is large, so T_e widens. The gradient per frame falls as 1/T_e but stays on a fixed share of frames, so E and γ̂ keep learning where the decision is. At T_e's floor of 0.25 (the filed value), a distribution dense around q = 1 keeps its filed band.
- **Why a band defined on |log q| is the right object.** The forward cut is q = 1 (log q = 0). The surrogate's slope depends on log q / T_e only. So "a fixed share of frames within 2.06 T_e of the cut in log units" is exactly "a fixed share of frames with a live surrogate".
- **Stuck states stay unreachable:** the pooled rate cannot collapse or saturate (ρ), and now the band cannot empty either (T_e). `tc.band_alive` (phase 0b, synthetic tensors) feeds a separated distance distribution and checks that ≥ 10 % of frames have σ′ ≥ 0.1.
- **Live:** ρ_{ι,k} frozen; T_e is unused (the forward is hard).

**Label:** "the overall change rate is pre-registered (ρ̄) per input type and decimation level, never learned; how it varies between people and moments is learned; ρ is frozen live; the surrogate's band is kept populated by a pre-registered share".

---

## 3. The likelihood and the fp64 score

The generative reading is EP6's and CCEP1 confirmed it:
- each present seat changes in frame t with probability λ^r_t = p^r_{t−1}(Δ), the law held before the frame at that seat's own age;
- the type is drawn from the type law;
- ∅ is a stopping time;
- the product over frames and present seats is the chain rule of the record's bits;
- with a constant law it telescopes to the left-truncated interval form.

**The score, with the cast in the right place:**
- d = log S_{t−1}(s + Δ) − log S_{t−1}(s), with lawp and s **cast to fp64 before** log S (logsumexp over the 8 components and log_ndtr in fp64);
- L_time = −mean over present, at-risk seat-frames of [ε log(−expm1(d)) + (1 − ε) d];
- L_type = −mean over changes of Σ_k sg(type_k) log π_k (soft cross-entropy, labelled);
- L_dist as EP6, reading ξ̄ from aux (E6);
- the fp64 work is [64, 600, 2, 8] × ≈ 30 operations per chunk, ≈ 18 M FLOP: invisible in the price even at a 3090's fp64 rate (CCEP2's arithmetic).
- **Why it matters for J-tc-inn too:** c° is built from p°_{t−1}(Δ) = −expm1(d). At long ages d is tiny and log S large and negative, so the post-subtraction cast that CCEP2 found would put up to ≈ 50 % error on exactly the small hazards that make up the compensator. The step computes p° the same way as the score.
- **Tests:** `tc.grid_exact` with ages up to the longest in-session quiet span on synthetic laws; `tc.score_fp64_order`; `tc.s0` (finite values and gradients at s = 0); `tc.chunk_split` (ages and the law before the frame are state, so no carry is needed: `carry_out = None`).

---

## 4. The dead time and sustained bleed (shared harness items; this family consumes them)

### 4.1 The dead time δ

- **One δ for every family** (CCEP1 EP1-m4): `qc.dead_time`, measured in phase 0a on the dev split per vendor (V00–V03), δ the maximum over vendors, frozen with R's hash, printed, never an arm, never chosen by loss.
- **The measures, in the order CCEP2 asked (EP4-T1):**
  - **M2 leads:** the centre of the cross-person co-movement lift peak at −5 … +5 frames, with a fixed, untrained event definition (|Δẑ| above its 90th percentile per coordinate) and an interaction bootstrap.
  - **M1 is a check:** 100-Hz energy cross-correlation over one-speaker spans at ±300 ms. On bleed-suppressed audio it will likely return "unmeasured".
  - **The QC clock-lag field: absent on the present extraction.** **Fact from reading training/data/qc.py and research/data-prep/README.md §2 (shapes and code only):** qc.py writes no A/B clock lag. It was tried and dropped ("r < 0.4 with lags at the window edges"; qc.py's docstring), even though training/data/README.md's file table still lists "A/B clock lag" among qc.py's checks. The per-interaction QC fields that do exist are:
    - `ref_movement*_jaw_lag_s`: a per-participant lag between the released Imitator stream and our face, not an A/B lag;
    - `audio_s_diff_AB` and `video_s_diff_AB`: duration differences, which bound a constant offset only if both recordings start together, an assumption nothing in the extraction checks;
    - `released_vs_live_vad_agree`.

    So CCEP2's third input reads **null** unless v10.2 (EQ1) adds a field. Adding one would mean re-running a QC pass over the shards (CPU), which is the operator's run. This file asks EQ1 to state which applies and to correct the README's file-table line.
- **The rule (EP4's, pre-registered):** δ = 2 + ⌈(max(|ô|) + 2·max(ŝ)) / 0.1 s⌉ over the measures that returned a value; **δ = 3 if none did**, labelled "offset unmeasured". A long δ only drops short lags from what is counted. It cannot create a contingency.

### 4.2 Sustained bleed: input, L_pair and label

- **(a) `inputs.debleed`** (EQ1's and EQ4's harness item, shared). This family needs it in this form:
  - at the 100-Hz input, before window aggregation and before R, each listener's energy is replaced, in **linear power**, by max(P_listener − b̂ · P_speaker(t − ô_v), floor);
  - this is per vendor, with b̂ and ô_v from M1, fixed in phase 0a and frozen with R's hash; pitch, voiced share and VAD are untouched (labelled);
  - **where M1 is unmeasured, b̂ = 0 and nothing is subtracted.** Label: "bleed below detection on the bleed-suppressed release; residual sustained co-fluctuation is not separated from contingency at lags of δ or more";
  - the fp32 readings cache is computed after debleeding, so its hash includes b̂.
- **(b) The voice rule for L_pair, in this family's form.** EP4's types have voice-level columns to mask; here the code mixes face and voice, so the mask goes on the input of the window rows. The rule is pre-registered and evaluated once at the gate on dev, before freeze 2.
  - **It fires if either:**
    - (i) b̂ is above detection, and the voice-only L_pair accuracy exceeds the face-only accuracy by more than its bootstrap interval; or
    - (ii) the voice-only scorer rejects the near-aligned negatives (±1 … ±8 frames) above chance while the face-only scorer does not. A one-frame shift barely changes turn structure, so frame-exact discrimination is the signature of bleed or offset, not of contingency.
  - **If it fires**, every L_pair window row (her and his) forms its code from inputs with the voice groups masked before R (or before E under `weak`), as invalid groups are masked in training. The state, the read and L_pred are unchanged.
  - Its outcome is printed beside every cross-quadrant result. It is never chosen by loss.
  - If it fires, her face-only window row costs one more E row per stream on window frames (priced inside the gate's margin).
- **(c) Label, beside δ:** "δ guards a clock offset and instantaneous bleed; sustained bleed is removed at the input where measured (b̂ printed); co-movement that lasts longer than δ is not separated from contingency in the state; L_pair counts pairs at δ + 7 frames or more."

### 4.3 What is structurally different from EP4 here

- **Events are changes, so a sustained level writes nothing.** EP6 already gave up level-sensitive events (§9 there), and that turns out to be a guard. A bleed level held through his utterance does not fire her change events frame after frame, which was the mechanism of CCEP1's EP4-S1. What bleed can still do is make her code move at his onset or offset, or with his energy's fluctuations.
- **Onset and offset coincidences** land within the detector window, at lags 0 … 7. They are excluded from L_pair by δ_pair = δ + 7. In the state they are counted only from δ on, and only by the likelihoods, which cannot be won by a shortcut (no contrastive term reads the state).
- **Fluctuations within an utterance** are reduced at the input by (a) where measured and diagnosed by (b).

### 4.4 Labels on δ (CCEP3 ruling 7, carried)

- **D171:** "δ limits what the contingency table counts and what its read is addressed by, for recording artefacts; it limits no output and is not there to prevent copying; genuine answers faster than δ frames are not counted as contingency."
- **Live:** "δ is Seamless's measured guard and stays as trained live; the live render-to-camera latency is measured (EP5's L5) and printed beside it."

---

## 5. J-tc-inn: timed contingency of her unpredicted changes

### 5.1 What it asks

- In closed loop, two things inflate the her → him lift with no path from her to him: her following of him (his change → her change) and his persistence (his change → his later change). J-tc-inn removes from her source what her own state predicts of her changes, which includes her following of him.
- EP6 already holds a calibrated forecast of her changes: the per-frame hazard and type law of her own seat, trained by the exact likelihood (L_time, L_type). CCEP1's proposal was to use it. This section shows that the positive-part weighting does not use it well, and writes the form that does.

### 5.2 Why not the positive part (CCEP1's and CCEP2's forms)

- CCEP1 writes ι° = (1 − sg λ°) e°, the positive part of the compensated increment ε° − λ°. For binary ε the parts do sum to ε − λ. **But only the positive part enters the table**, and the table is read through logs, so the negative part has nowhere to go.
- **At the frame scale the positive part is almost the raw event.** With ρ̄ = 5 %, per-frame hazards sit near a few per cent, so 1 − λ ≈ 0.95–0.99: the weight barely varies, and nearly all of the innovation's correction lives in the negative part −(1 − ε)λ, spread over the frames without a change. In the continuous-time limit the positive part is dN itself and the compensator is the whole correction.
- **Exact expectations in a two-state confounded null** (no her → him effect; his state H ∈ {0, 1}; her hazard λ_H; his later change rate μ_H; /tmp/claude-0/EQ6/inn.py; algebra, not evidence):

  | λ₀, λ₁ (her hazard) | μ₀, μ₁ (his later rate) | plain lift | positive-part lift | compensator ratio |
  |---|---|---|---|---|
  | 0.03, 0.12 | 0.05, 0.30 | 1.663 | **1.617** | **1.000** |
  | 0.30, 0.80 | 0.05, 0.30 | 1.467 | **0.892** | **1.000** |
  | 0.05, 0.05 (no following) | 0.05, 0.30 | 1.000 | 1.000 | 1.000 |

  At per-frame hazards the positive part removes about 5 % of the log-lift. At large hazards it over-corrects below 1, because E[ε(1 − λ) | H] = λ(1 − λ) is not monotone in λ. **CCEP2's J-tc-ι is the same weighting** and has the same defect.

### 5.3 The compensator form

- **Write both** her actual typed changes e°_t and her compensator c°_t = sg(p°_{t−1}(Δ) π°_{t−1}) as source rows. Both are non-negative, so both N blocks are counts and the log read stays defined.
- **Identity.** N_{e°k→j} − N_{c°k→j} = Σ_t Σ_s w_ℓ(t − s) (e°_{s,k} − c°_{s,k}) e•_{t,j}: the cross-moment of her **signed**, typed point-process innovation (dN° − dΛ°, per type) with his later changes, at lag ≥ δ. Their log-ratio is the innovation's lift. So the table now holds exactly what CCEP1 asked for (dN − dΛ), not its positive part.
- **Why the null cancels exactly.** Let F_{s−1} be the past before frame s. Suppose (i) the law is calibrated, so E[e°_{s,k} | F_{s−1}] = c°_{s,k}, and (ii) under the null his later changes do not depend on her frame-s change given F_{s−1}. Then E[e°_{s,k} e•_t] = E[c°_{s,k} E[e•_t | F_{s−1}]] = E[c°_{s,k} e•_t], **at any hazard size and through any confounding by his past**. The table's actual and compensator rows then have equal expected counts.
  - The per-frame factorisation (seats conditionally independent given the state before the frame) is EP6's likelihood assumption, so (ii) holds within it.
  - For soft types, the soft cross-entropy is minimised by π_k = E[τ_k | F], so the type part is calibrated at the optimum too.
- **What it assumes:** calibration relative to her state h_{t−1}, not the full past. **Label:** "proxy: sequential ignorability given her state; the innovation lift is only as good as the law's calibration (her rescaled-time KS on dev, printed beside every J-tc-inn result); it is never causal. Live, only a randomised act of hers would make it an instrument (J-ct-a's route; EP5's guard set)."
- **The read needs nothing new.** MLP_c's first layer is linear in log C, so log N_{e°} − log N_{c°} is representable exactly by it. ω's block contrasts act on both rows alike. Λᵀb is addressed by the traces of both her actual and her compensator rows.
- **His rows are unchanged.** The symmetric him → her innovation (his compensator rows) would be a forecast of him written as a source. It is admissible for the state under strong (R-clean), but it is not this slot; it is left out and noted (§15).
- **Sizes:** the source vector is 26 numbers and C_{t,ℓ} ∈ ℝ^{28×20}, so 2,240 fp64 per stream (1,872 with ∅ off). MLP_c takes 2,312 inputs. Parameters are ≈ 1.44 M under strong (+0.165 M over main).
- **L_pair is the same in both settings** (actual rows only, both cross quadrants, window-own counts). Two reasons:
  - the comparison isolates the state's source;
  - in the windows, her compensator is computed against the **aligned** partner's past (her stream is shared by every candidate), so a scorer that saw her compensator lift alone could tell the aligned window by it.

  Scoring the innovation contrast in L_pair is left out for that reason (§15).

### 5.4 Placement and labels

- **G1:** c° reads the law held before frame t.
- **G5:** "the compensator row writes at most p°_{t−1}(Δ) ≤ 1 per frame, times n".
- **`omission.stings`:** the compensator at frames where she did not change is her expected-but-absent change mass: her own non-arrival, outside the switch (CCEP3 ruling 8). It is never reported against the switch. His non-arrival is unchanged (the drawn row).
- **New routes** (§13.3): TC7, the compensator rows (a forecast of her own changes; it encodes no act path); TC8, the innovation contrast of her → him (a proxy of her effect on him under sequential ignorability).
- **Status:** `tc.source ∈ {changes, innovation}` is a setting, not a Rule-A arm. Its comparison with main is printed, never chosen by loss. It is booked as one gate cell in the lean set and one full run in the full set.
- **Ablation prediction** (written before anything is built): the her → him lift on her actual rows over her compensator rows is lower than the plain her → him lift in dyads where her following of him is strong (high him → her lift at lags 0.3–3 s), and close to it where he rarely leads.

---

## 6. Training data and objective

### 6.1 Data and objective

**Data.**
- The Seamless Interaction `official_split = train`, both people per 100-ms window, through the harness's session cache and stream iterator over training/data/loader.py's features after `inputs.clean` (and `inputs.debleed` where b̂ is above detection).
- Phase 0a also reads the loader's native 100-Hz voice arrays (`energy_db`, `vad`, `speech`) on the dev split for M1 and the debleed coefficient.
- **Shapes only were read; no data was opened.**
- Lives of 4–40 interactions; gaps by the harness's synthetic law, one step each. **Label:** "shape in Δt set by construction; only the carry is scored".
- Decimation k ∈ {1, 2, 3}. Chunks L = 600 at B = 64, plus 7·B pair rows on window frames. State carried and detached. A single-interaction curriculum for the first 15 %.
- Each seat is "her" in turn. **Label:** on Seamless her changes are a recorded person's.
- Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test.

**Objective** (EP6's, unchanged in form):

L = L_harness + λ_PP (L_time + L_type) + λ_D L_dist + λ_pair L_pair + β L_VIB

- **L_harness:** the masked Gaussian NLL of both people's features at τ log-uniform on (0.1, 60] s through line (3); the mismatched-partner contrast; λ_• times his seat's loss; the K4 terms at shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
- **L_time and L_type:** the exact per-frame score of both people's change times and types on their own clocks, in fp64 (§3).
- **L_dist:** each present frame's features given its held code.
- **L_pair:** the lift-corner InfoNCE on window-own counts (§6.2).
- λ_PP and λ_D ∈ {0.3, 1, 3} and λ_pair ∈ {0.1, 0} are set by the gate rule (engineering).

**What learns from what.**
- E, γ̂, W_p, θ (the trace constants), W_r, C₀, γ₀, ω, MLP_c, MLP_ℓ, M, L, Π, VIB, D_θ and MLP_s learn.
- **R never learns** (`tc.R_isolated`).
- ρ_{ι,k} and T_e are running normalisers.
- δ, b̂ and the voice rule's outcome are phase-0a or gate measurements.
- ω learns from L_harness and L_time only. L_pair reaches E, γ̂, W_p, θ and MLP_s only.

### 6.2 L_pair as extra batch rows, in EP4's window form

- **Windows.** Each stream contributes one window of W = 300 frames at a valid start w₀ with no gap inside. The candidates for his seat are the aligned stream and **M = 7** shifts of the same person in the same interaction, s_m uniform on [−w₀, −s_min] ∪ [s_min, n_int − W − w₀], s_min = 60 s, drawn without replacement and at least 10 s apart.
  - If the interaction is shorter than 90 s, the same pair's other interactions in the session are used (flagged and counted); otherwise the stream contributes no term in that chunk.
  - There is no circular shift. The composition of the negatives is logged.
  - M = 7 (EP6 had 3) puts both families on one pair form, so EP4's main cell can be borrowed in §9's comparison; M = 3 would save ≈ 0.6 GPU-h.
- **Rows.** The shifted streams of his seat run as **extra batch rows** inside the main time loop, 7·B rows on window frames. On those rows only line (1)'s change detector (E, γ, the hard bit, the held code) and the type softmax run: no clocks are scored, and no MLP_c, law or decoder runs.
  - The aligned candidate is the main row's own him; her side is the main row's her.
  - Each pair row starts 7 frames before w₀ to fill E's window. Its held code is set to its first code, and the frames before w₀ are never counted.
  - The rows are fed from the declared, prefetched cache (E4): fp32 readings under strong, cleaned features under weak.
- **Window-own counts (EP4's form; CCEP1 EP6-m3).** For each candidate, a count accumulator P_m (N, B, E, T for the two cross quadrants at the four trace constants) starts from zero at w₀ and runs at a ≡ 1 and m ≡ 1, with no C₀.
  - Its traces read events **δ_pair = δ + 7 frames back**.
  - P_m is fp64 and costs ≈ 0.3 k numbers per candidate.
- **The score:** Λ^pair_{ij,ℓ} = log((N_{ij}T_{ij}/(B̃_{ij}Ẽ_{ij}) + g)/(1 + g)), with B̃, Ẽ = max(·, 1 frame) and g = 0.1. It is computed on both cross quadrants (her → him, him → her) of the 9 × 9 type and ∅ entries at all four traces, so 648 numbers go into MLP_s (648 → 64 → 1, ≈ 42 k parameters, training only).
  - L_pair = −log softmax(s)[aligned].
  - No gradient flows to ω, C₀ or γ̄.
  - The lift corner is invariant to either person's rate level (`tc.pair_invariance`).
- **Diagnostics, read by nothing:**
  - near-aligned negatives at ±1 … ±8 frames, which print "short-lag alignment may reflect clock offset or bleed" if they are rejected as easily as 60-s shifts;
  - face-only and voice-only L_pair (the inputs of §4.2's voice rule);
  - L_pair^other (other-session partners, validation only);
  - `pair.drift_probe` (accuracy at shifts in [60, 120] s against longer);
  - `pair.marginal_probe` (a probe on B, E, T only);
  - the phase-0a measures.
- **λ_pair = 0** is a Rule-A cell judged on held-out L_pred, so L_pair cannot select itself.
- **What can still separate aligned from shifted windows** (EP4's label, carried): rate co-variation between the longest trace (≤ 15 s) and the shortest shift (60 s). EP4's arm `pair_ref = longest` is booked here as a reported arm in the full set.

### 6.3 Why this objective gives her state what the Principles ask

- **No term rewards his expressions.**
  - L_time, L_type and L_dist are likelihoods of both people's records under her model. They are maximised by calibrated prediction, never by more or fewer changes of his.
  - L_pair rewards detecting the alignment of two recorded streams and scores no act of hers. Watson's "contingency maximising" stays out (Principle 6).
  - J-tc-inn adds no term.
  - No act is generated, scored or chosen.
- **Persistence:** C is the only path from a past change to any later forecast. Its slow lags and the pull carry it across turns and, by the absence clock, across days (Goal). Only the carry across gaps is scored.
- **Contingency in time:** the cheapest way for L_time to predict his next change after hers is to hold "what of his follows what of hers, how long after, against how often it comes anyway". That is the coupling of two agents' models with its time course, which the brief lists as an open problem. It is also the engine's own estimate of what S5 will measure on the human: held, never rewarded, and never the judge of S5.
- **Under J-tc-inn,** the her → him region is additionally separated from what her own state predicts of her, which is the closest a recorded dyad comes to "his changes that follow hers, beyond her following of him", without a randomised act.
- **Learned, not derived:** what a change is; its types; who changes how often against the pinned grain; the waiting-time shapes; the table's modulation of them; the lags; the forgetting rate; the read. The forms (send-on-delta, a decayed outer-product table, a log-normal mixture, a compensator row) are stated primitives with no behavioural content.
- **Principles 1 and 2:** continuous features in, no label, no emotion variable, an unnamed code. **Principle 3:** §7. **Principle 6:** no reward term.

---

## 7. Principle 3 (unchanged from EP6, extended to J-tc-inn)

- **`strong` is live, with D19 in EN2's form;** `complete` is booked beside it, "equal to `strong` for the state; `complete` still changes his target space, which this stand-alone does not represent; hosted, Δ(complete ‖ strong) applies and is never printed as zero", labelled broader; `weak` is the third form.
- **What of him reaches each part:** EP6 §5.1's table holds. Under J-tc-inn, c° reads h, which reads C and the traces, which are built from R at his recorded frames, so it is R-clean.
- **The pinned door:** `p3.her_state[tc]` and **`p3.her_state[tc_inn]`**.
  - Serve R's outputs from the fp32 cache (after debleed). Perturb his raw body channels over a 64-frame window, with a forced change, a forced ∅•, a forced gap step and a forced pair window.
  - Every listed quantity must be bit-identical: C, the ring, the traces, c°, P, h, the law, both (μ, σ²) and the keep flag. A power check unpins R and must see C move.
  - It runs on v10.2's batched full grid on every code change.
- **D19-tc** (validation only, read by nothing; `guard.d19e_unread`), with its three facts (his non-arrival on his own clock; conditioned on her recent changes; on the learned record). It is unchanged under J-tc-inn.
- **Seat symmetry:** `own_code = reading` stays the main value for the mechanical reason in EP6 §5.4. `own_code = raw` is priced apart from any Principle-3 price, with one ρ and one T_e per input type.

---

## 8. `omission.stings`: the drawn row on this state (labels repaired; nothing decided)

- **His mark** (main reference): ∅•_t fires when, under the law held before this frame and read at his own age, a quiet span as long as his present one has probability at most κ^∅ = 0.05, and he did not change. It is written as his non-arrival column, his clock restarts from it, and her changes move his law, never his clock (`tc.clock_per_person`).
- **The arm `nonarrival_ref = compensator`** ((1·A)): the mark reads the compensator of the laws actually held. It is engineering on the mark's reference, not a level of the switch: reported, cells split, never pooled, never chosen by loss or Rule A. **Prediction:** under (1·A) his marks per minute of quiet are less sensitive to how often her changes moved his law within the span than under the main reference.
- **Sub-rows** (EK3's encoding, drawn as the harness draws them; none chosen, none a default): sub-row 1, his mark off or on; sub-row 2, under "on" only, `present` or `session`.
- **"Off" (CCEP3 ruling 9):** "at `nonarrival = off`, his non-arrival is never a timed mark; it still enters the table as exposure without his event (his sufficiency falls), untimed, by construction, not separable from elapsed exposure; this family's `nonarrival` results are never pooled with O3's row (EO3, EK3, EJ3), where off wrote nothing."
- **Grain:** "an expected change is expected at the pre-registered grain ρ̄ of the change record."
- **Likelihood:** "with the mark on, the survival law after a mark is a fresh wait, so the row also changes what his law learns; one law serves both draws; NLL_time is printed per row level, never pooled."
- **`self_nonarrival`** (her mark) stays an engineering arm outside every switch: off in main runs, a ½ draw at gate scale, never reported against the switch. **Under J-tc-inn** her compensator mass at frames without her change is also her own non-arrival, outside the switch (§5.4).
- EP6 §6's stance table and the long-quiet-tail label beside `omission.stings` and `detach` stand. Nothing is decided.

---

## 9. Equal-state comparison with EP4 at the same alphabet size

**What is held equal:**
- K = 8 learned types per person, the same lags L, the same trace parametrisation and bounds;
- the same shared δ, and the same pair rule (δ_pair = δ + the family's event receptive field − 1: + 7 for tc, + 1 for ctg, whose event map reads two frames);
- the same R, readings cache, decoder (Π, VIB, D_θ), targets, validity rule, iterator, chunking and harness;
- the same L_pair form (window-own counts, shrunk lift, M = 7, s_min = 60 s);
- the same Rule-A cells.

**What differs, and is the object of the comparison:**
- typed changes of a learned send-on-delta code against EP4's soft frame events over the reading and its step;
- the per-person survival law and its exact likelihood;
- the non-arrival column.

**Sizes** (the table, the state that carries contingency, as EP4's §7 counts it; private arithmetic in /tmp/claude-0/EQ6/):

| Pair | tc | ctg (EP4) | Difference | Parameters (tc / ctg) |
|---|---|---|---|---|
| **E1: ∅ off** (both o bits 0 for this cell only, to equalise; printed per row level) | 18 × 18 × 4 = **1,296** | L = 4: **1,296** | **0 %** | 1.19 M / 1.11 M (MLP_c identical, 1,360 → 256 → 128; tc adds E, MLP_ℓ and L^r) |
| **E2: ∅ on** (his row drawn as in main) | 20 × 20 × 4 = **1,600** | L = 5: **1,620** | +1.25 % for ctg | 1.27 M / ≈ 1.20 M |
| E3 (full set): J-tc-inn, ∅ off | 26 × 18 × 4 = 1,872 | J-ct-inn, L = 6: 1,944 | +3.8 % | 1.34 M / ≈ 1.29 M |
| E4 (full set): J-tc-inn, ∅ on | 28 × 20 × 4 = 2,240 | J-ct-inn, L = 7: 2,268 | +1.25 % | 1.44 M / ≈ 1.37 M |

The rest of the carried state, printed beside each pair:
- tc: traces 72, held codes 64, ages 2, the previous law 66, h 128, the one-frame buffer ≈ 91, the ring 18δ;
- ctg: traces 72, h 128, ẑ_{t−1} 64, the ring 36δ.

At δ = 3 the totals are 1,773 against 1,676 (+5.8 % for tc).

**Labels:**
- each family's alphabet comes from its own run (EP4-m4); ctg's neutral corner `alphabet = H*` has no tc counterpart, because tc's events are changes of its own code;
- at E1 the row is fixed at off only to equalise state, which decides nothing about `omission.stings`.

**Predictions** (written before anything is built; evaluation, not mechanism):
1. **tc better** on his-target L_pred in the 0.3–3 s after her changes, and on the timing of his next change (NLL_time, scored for tc and for a hazard probe read from ctg's h at equal state), because only tc holds a law of *when* on his own clock.
2. **ctg better** at 10–30 s horizons on amplitude-like features whose information is a sustained level, because tc's events exist only at changes.
3. **At E2**, tc's advantage concentrates on frames at long ages of his, after expected changes did not come (the non-arrival column), and vanishes at short ages.
4. **Decisive negative:** if ctg at equal state is at least as good as tc on every horizon and on the probe's timing, then the survival law adds nothing over a contingency table of the same size. That is printed as such.

**Booked:**
- E1 is two gate cells (tc ∅-off; ctg L = 4, borrowed from EP4's main when EP4 is in the set);
- E2 is one cell (ctg L = 5; tc's side is the main gate cell);
- E3 and E4 are four cells in the full set.

---

## 10. Implementable directly

### 10.1 Forward pass (`Family.step` under v10.2; 29 lines from `def` to `return`, both included)

```python
def tc_step(inp, sch, st, W, cfg):                                        # v10.2 Family.step -> ((cd_her, mu, var, aux), st); rows: B main (both seats), then 7*B pair rows (his seat)
    st = tree_where(inp.reset, W.init_state(), st)                        # a life's birth only: C <- C0 at either pull; ring, traces, ages, buffer, pair counts 0
    C, ring, b, chi, xb, s, win, lawp, buf, h, pprev, P = st              # C [B,L,Ns,20] f64 (Ns 20 | 28); ring [B,delta,Ns]; xb [B',2,32]; s [B',2]; P [B,8,L,...] f64
    f, v = inputs.clean(inp.f_raw, inp.face_present)                      # voice energy debleeded upstream (inputs.debleed; b-hat frozen in phase 0a)
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)  # [B',2,8,49]; pair rows: his shifted stream (declared cache)
    xi = W.E.last(W.E.body(win).float())                                  # code [B',2,32]; last layer, difference and q in fp32
    um = sch.rho[:, None, None] * W.gamma_hat() * (xi - xb); q = um.pow(2).sum(-1)    # rho held for the chunk, per input type and decimation level
    eps = st_hard(q.detach() >= 1, sigmoid(log(q + 1e-12) / sch.Te[:, None])) * inp.pres  # Te held per chunk: >= 10 % of present frames in the live band
    xb = xb + eps[..., None] * (xi - xb)                                  # line (1): held code
    lS0, lS1 = (W.law.logS(lawp.double(), a.double()) for a in (s, s + W.Dt))       # fp64 BEFORE logS; safe-where at s = 0
    na = W.o(inp.u) * inp.pres * (1 - eps.detach()) * (lS1 <= log(0.05)).float()     # his mark by the row; hers by the arm (off in main)
    s1 = (1 - sch.gap)[:, None] * (1 - W.pc_gate(inp.pres != pprev, inp.u)) * (1 - eps.detach()) * (1 - na) * (s + W.Dt)  # one clock per person
    e = cat([eps[..., None] * softmax(W.Wp(um), -1), na[..., None]], -1)  # [B',2,9]: typed changes, non-arrival
    src = W.source(e, (-expm1(lS1 - lS0)).float().detach(), lawp, cfg)    # [B',Ns]: e; under tc.source=innovation also c = sg(p(Delta) pi) on her seat
    xe = W.exposure(v, inp, inp.u)                                        # [B',2] step-valid x self_write (her) / k4 eta (him)
    dt = cfg.step_time(inp.dt, sch.gap, inp.u); C0 = W.C0() if cfg.pull_on(inp.u) else 0.0
    rate = clamp_min(softplus(h @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u)
    C = C + expm1(-dt[:, None] * rate).double()[..., None, None] * (C - C0) + W.outer(buf, inp.keep_n).double()  # line (2): moment t-0.1 with its own flag
    ring, old = W.ring_push(ring, src[:B], xe[:B], sch.gap)               # dead time delta (qc.dead_time); frozen on gaps
    b1, chi1 = W.traces(b, chi, old, sch.gap)                             # F_alpha on frames t - delta; tau in (0.3 s, 15 s)
    P = W.pair_accumulate(P, e, xe, sch.pair)                             # window-own counts: zero at w0, a = 1, m = 1, delay delta + 7, no C0
    lC = log(C + W.gbar()).float(); Lam = W.contrast(lC)                  # proportional pseudo-counts; omega per lag (init: lift)
    h = W.mlpc(mLN(cat([lC.flatten(1), einsum('blij,bli->blj', Lam, b1).flatten(1)], -1)))   # bf16 body, main rows only
    lawp1 = W.law(h.float())                                              # per seat: beta, 8 log-normal comps, 8 type logits (fp32)
    mu, var = W.read(h, xb[:B], lawp1, s1[:B], inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))   # line (3), fp32 decoder
    aux = dict(lawp=lawp, s=s, eps=eps.detach(), typ=softmax(W.Wp(um), -1).detach(), pres=inp.pres, pprev=pprev,
               na=na, xb=xb[:B], mu01_her=W.mu01_her(h, xb, lawp1), rd=inp.rd_index, P=P)    # E3: flag inputs; E6: held code
    buf = ((1 - sch.gap) * W.sing(h, inp.u), b, chi, e[:B], xe[:B])       # write of moment t, applied at t+0.1 with its own flag (keep_lag = 'buffer')
    return (None, mu, var, aux), (C, ring, b1, chi1, xb, s1, win, lawp1, buf, h, inp.pres, P)
```

Notes on the code:
- `W.outer(buf, n)` is m·n·[b; χ][e; x]ᵀ of moment t − 0.1, with n that moment's flag, computed by the harness before step t from aux_{t−1} (E3).
- `W.source` returns e for main, and [e°; c°; e•] under `tc.source = innovation`, with c° = sg(p°_{t−1}(Δ) · softmax(her type logits)) on her seat, zero where she is not at risk.
- Under the arm (1·A), lines 11 and 12 read Ã = A + (−log(1 − p)) (fp64, with the same reset) in place of lS1.
- `cd_her = None`, so the acts path refuses this family (E1's rule).

**Score (`Family.score`; training only):**

```python
def tc_score(self, aux_seq, chunk, carry):                                # reads no undeclared frame beyond the chunk; scores no act
    a = aux_seq; lp, s = a.lawp.double(), a.s.double()                   # [B,L,2,...] main rows; fp64 before logS
    d = self.law.logS(lp, s + self.Dt) - self.law.logS(lp, s)
    t_term = where(a.eps > 0, log(-expm1(d)), d)                          # change in this frame | own age, law before the frame
    k_term = a.eps * (a.typ * log_softmax(lp.type_logits, -1)).sum(-1)   # soft cross-entropy (exact only for one-hot types)
    msk = a.pres * a.pprev * at_risk(self.cfg.pp_exposure)               # absent seats contribute nothing
    L_dist = l_dist(chunk.f_tilde, self.W.L(a.xb), self.W.B0)             # held code from aux (E6)
    L_pair = self.pair_loss(a.P[chunk.pair_end], chunk.pair_meta)         # shrunk lift at the fixed corner, cross quadrants; declared negatives
    return {'L_time': -(t_term*msk).sum()/msk.sum(), 'L_type': -(k_term*msk).sum()/msk.sum(), 'L_dist': L_dist, 'L_pair': L_pair}
```

### 10.2 Training

**Run order:**
1. Phase 0a (shared): R's pre-fit; `qc.dead_time` (M2, M1, QC-lag null); `inputs.debleed`'s b̂; the fp32 readings cache after debleed; κ̂ per block on both card types where available.
2. Phase 0b: the `tc` group.
3. The gate (20 % runs), including the voice rule's evaluation.
4. Freeze 2.
5. Main.

**Recipe:**
- AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0.
- fp64 for C, the decay, the log-survivals and p°. fp32 for the other logs, the law, the decoder, E's last layer and the change decision. MLP_c's and E's bodies in bf16. TF32 off.
- B = 64 main rows plus 7·B pair rows on window frames; L = 600; state carried and detached. C checkpointed every 50 frames.
- One epoch; the K4 phase in the last 20 %. Operator rows drawn as the harness draws them, including the `nonarrival` sub-rows.

**Phase 0b tests** (code tests on synthetic tensors, not experiments):
- EP6's list: `tc.clock_per_person`, `tc.s0`, `tc.p_unit`, `tc.grid_exact` (now up to the longest in-session quiet span), `tc.chunk_split`, `tc.absent_neutral`, `tc.no_second_backward`, `tc.rho_share` (per seat, type and level), `tc.R_isolated`, `ctg.pairwise_exposure`, `tc.gbar_unbiased`, `ctg.order_free`, `own.stopped_held`, `p3.her_state[tc]`, `p3.tc_d19e`, `p3.kappa_masked`, `keep.flag_fp32_source`, `data.face_zero_is_invalid`, `mem.reserved`, `perf.card_timing`;
- **new:**
  - `tc.score_fp64_order`;
  - `tc.band_alive` (a separated distance distribution still has ≥ 10 % of frames with σ′ ≥ 0.1);
  - `tc.dead_time_applied` (no N entry from a pair closer than δ frames; in P, none closer than δ + 7);
  - `tc.pair_invariance`;
  - `tc.pair_rows_equal` (a pair row fed the aligned stream gives the main row's change bits and types exactly);
  - `tc.inn_null` (synthetic independent streams with a hazard that reads his past: E[N_{e°}] = E[N_{c°}] within Monte-Carlo-free exact expectation on enumerated schedules);
  - `p3.her_state[tc_inn]`;
  - `slot.conform.*` under v10.2, including `signature`, `keep_lag`, `score_chunk_local` (amended), `routes` and `act_reader_formed_with` (lineage);
  - `cache.bit_equal` after debleed.

### 10.3 Arms, settings, corners, baselines, decision rules

**Rule-A arms** (engineering; at gate scale on held-out L_pred; cells over every singular-evening, floor, pull and `nonarrival` cell, never pooled; K4 flip check applied):
- K ∈ {8, 16};
- the rate form, {clocked, blind} × {context, static};
- λ_pair ∈ {0.1, 0};
- `law` ∈ {lognormmix, rmtpp};
- `def_grad` ∈ {priced, joint};
- λ_PP and λ_D;
- lr.

**Settings** (printed, never chosen by loss): `tc.source` ∈ {changes, innovation}.

**Reported only:** ρ̄ ∈ {2.5 %, 10 %}; `own_code = raw`; `self_nonarrival`; κ^∅ = 0.2; `nonarrival_ref = compensator`; `pair_ref = longest` (full set); `inn_form = positive_part` (full set; the reference for §5.2).

**Never by loss:** ρ̄, β̄ = 10 %, T_e's floor and cap, δ, δ_pair, b̂, the voice rule's outcome, ω_pair, κ^∅, `p3_form`, `keep_stat`, D19-tc's scale.

**Corners that test the mechanism** (each must be beaten or priced):
- `clock = shared` (EO3's filed clock; the decisive test of the per-person clocks; never adopted);
- no table (C frozen at C₀, rate 0);
- ω fixed at the lift; ω fixed at sufficiency (linear attention's normalisation);
- no Λᵀb read;
- `alphabet = split`;
- **δ = 0 in the state** (diagnostic only, never adopted: measures how much of the cross-quadrant gain sits at lags under δ).

**Baselines:**
- the harness's GRU, Mamba-2 and GDN at ≈ 1 M;
- the GRU with a cloglog hazard head (EK3's C3);
- **EO3 repaired at equal state** (per-person clocks, ρ, fp64 score);
- **EP4 at equal state (§9)**;
- EK2's lean coupling and EK3's events line where the set holds them.

**Decision rules** (fixed before training):
1. J-tc earns a wave slot if all three hold:
   - its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline;
   - its NLL_time on a frozen change record beats both EO3-at-equal-state and `clock = shared` by more than the seed spread;
   - its cross-quadrant L_pred gain over the self-quadrants-only corner falls on the shifted partner.
2. §9's decisive negative is printed if it holds.
3. Otherwise J-tc is a reported diagnostic family.
4. **No operator row is chosen by loss.**

**Ablation predictions** (Principle 5; written before anything is built):
1. **Clock:** under `clock = shared` his ∅• rate falls as her change rate rises; under per-person clocks it does not, given the law.
2. **Timed answer:** zeroing her traces in Λᵀb raises his NLL_time over his ages 0.3–3 s after her changes, more than at other ages. Delaying his stream by 1 s in evaluation moves the mode of his hazard after her changes by about 1 s.
3. **Dead time:** the near-aligned negatives at ±1 … ±8 frames are rejected at chance. If not, the label prints.
4. **Band:** with T_e fixed at 0.25 (diagnostic) and a separating distance distribution, the share of live-band frames falls toward 0 and E's gradient norm with it; with the held T_e it stays ≥ 10 %.
5. **J-tc-inn:** §5.4's prediction.
6. **Across gaps:** under the clocked rate, the cross-quadrant lift after a day's absence lies between the life's and C₀'s; under blind it does not depend on Δ.

---

## 11. Shapes, parameters, cost, memory and price

### 11.1 Parameters

Arithmetic in /tmp/claude-0/EQ6/; R is v9's frozen map, not counted.

| Item | Main (strong) | J-tc-inn (strong) |
|---|---|---|
| E (reading type) | 54,432 | 54,432 |
| γ̂, W_p, α (θ), W_r | 816 | 816 |
| C₀ (distinct), ω, γ₀ | 1,617 | 2,257 |
| MLP_c | 461,184 (1,672 → 256 → 128) | 625,024 (2,312 → 256 → 128) |
| MLP_ℓ | 49,986 | 49,986 |
| M^r, L^r | 4,802 | 4,802 |
| Π, VIB, D_θ, B(τ) | ≈ 0.7 M | ≈ 0.7 M |
| **Total learned** | **≈ 1.27 M** | **≈ 1.44 M** |
| MLP_s (training only; 648 → 64 → 1) | 41,601 | 41,601 |

### 11.2 State, cost per frame, memory

**State per stream:**
- main: C 1,600 fp64; the ring δ × 20; traces 80; held codes 64; ages 2; the code window 784; the previous law 66; h 128; the buffer ≈ 100; ≈ 18 KB;
- J-tc-inn: C 2,240 fp64, ≈ 23 KB;
- arm (1·A): + 2 fp64.

**Cost per frame, live, B = 1:**
- R ≤ 0.3 M (shared);
- E on both seats ≈ 0.11 M;
- the write 1.6 k (2.2 k under inn) fp64;
- logs and Λ ≈ 7 k (≈ 10 k);
- MLP_c 0.46 M (0.63 M);
- MLP_ℓ 0.05 M;
- D_θ 1–2 M.

**Total ≈ 1.8–2.8 M (2.0–3.0 M under J-tc-inn).** The 10-Hz Mac budget is met with a large margin. Pair rows do not exist live.

**Training memory** (B = 64, L = 600; from shapes; `mem.reserved` measures):
- MLP_c activations ≈ 0.3 GB (0.4 under inn);
- E windows ≈ 0.2 GB on main rows, plus ≈ 0.35 GB on pair rows (his seat, 7 rows, half the chunk);
- C checkpointed every 50 frames ≈ 0.05 GB;
- P ≈ 0.01 GB;
- the decoder as v9's.

**Peak ≈ 5.5–9 GiB allocated, ≈ 6.5–10.5 GiB reserved: ≥ 11 GiB headroom on the 24-GB card with a display.** The 1.8 GiB rule holds without a named condition.

### 11.3 GPU-hours

Arithmetic, not measured. Data-centre = A100-80G-class. κ̂ from phase 0a replaces every home figure.

**Per-run footing.**
- One full run is 3.2 (EP6's) × 1.05 for the merged pair rows at M = 7, so **3.36 (2.9–4.6)**. The low end follows CCEP2 T9: the loop is launch-bound, so MAC scaling over-states savings.
- Gate cells are 20 % runs at the same +5 %: ≈ 0.67 each.

**Blocks** (central, with EP6's ±range ratio):

| Block | Data-centre GPU-h central (low–high) | Note |
|---|---|---|
| phase 0b `tc` group (with the new tests) | 0.35 (0.25–0.45) | |
| gate: EP6's 11 cells (main; ρ̄ 2.5 %, 10 %; λ_pair 0; `own_code = raw`; `law = rmtpp`; `clock = shared`; rate blind, static; ω at the lift; no Λᵀb) | 7.35 (5.5–10.2) | |
| gate: J-tc-inn (setting) | 0.68 | |
| gate: `nonarrival_ref = compensator` (arm, reported) | 0.68 | |
| comparisons: EO3 repaired at equal state | 0.95 | |
| comparisons: §9 E1 and E2 (tc ∅-off 0.68; ctg L = 4 0.6, borrowed if EP4 is in the set; ctg L = 5 0.65) | 1.93 | |
| main, 1 seed | 3.36 | |
| **lean (incl. phase 0b, net of the cache)** | **15.31 (11.5–21.1)** | EP6: 12.4 (+2.91) |
| lean net of phase 0b (CCEP1's / CCEP3's footing) | 14.96 | |
| lean on the two-seed footing (EP6-m7) | 18.67 (net of 0b: 18.32) | |
| lean with EP4 in the same set (ctg L = 4 borrowed) | 14.71 | |
| full set adds: 2 seeds; the long run (2×); the two strongest corners as full runs; J-tc-inn full; §9 E3–E4; `inn_form = positive_part` and `pair_ref = longest` cells | + ≈ 27.6 | |
| **full set** | **≈ 42.9** | EP6: 31.6 |

**Home card, by hardware** (planning κ by time share, CCEP2 K1):
- the per-frame loop is launch-bound (share 0.6; κ ≈ 1.1 on a 4090, 1.2 on a 3090);
- bf16 MLPs (0.3; ≈ 1.6 and 2.5);
- the fp32 decoder and elementwise (0.1; ≈ 1.0 and 1.3);
- fp64 negligible.

That gives **κ ≈ 1.24 on a 4090 and ≈ 1.60 on a 3090.**

| Lean (15.31) | Home GPU-h | Home days |
|---|---|---|
| 4090, κ 1.24 | 19.0 | 0.79 |
| 3090, κ 1.60 | 24.5 | 1.02 |
| the record's κ 1.3 / 1.6 / 2.0 | 19.9 / 24.5 / 30.6 | 0.83 / 1.02 / 1.28 |

**Inside the sets the EP critics proposed** (prices only; none ranked; the final set is the operator's; cache 0.75 booked once):

| Set (not a ranking) | With EP6's lean (critic's figure) | With this file's lean | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| CCEP1 C: A + lean + cache | 213.85 | **216.71** (two-seed 220.07) | 11.74 / 14.45 / 18.06 |
| CCEP2 H2: anchor + EN2 + lean (incl. 0b) + cache | 180.8 | **183.71** (two-seed 187.07) | 9.95 / 12.25 / 15.31 |
| CCEP2 H4: H2 + EP2 memory lean 24.85 | 205.65 | **208.56** | 11.30 / 13.90 / 17.38 |
| CCEP3: anchor + EN2 + lean + g3 + cache | 184.4 | **187.26** | 10.14 / 12.48 / 15.60 |

**Against EP4 and EP6 apart:**
- EP4 lean net 21.25 + EP6 lean 12.4 = 33.65 (two families, two gates);
- this file's lean, which holds EP6's line, J-tc-inn's setting and EP4 at equal state, is 15.31.
- With EP4 already in a set, the adder is 14.71.

---

## 12. Hosting in v10.2: the interface this file needs from EQ1

`family = tc`. Nothing below changes a v10 line. **The interface items, against CCEP2's E1–E6:**

| Item | What tc needs from v10.2 | What tc gives |
|---|---|---|
| **E1 signature** | `step(inp, sch, st, W, cfg) -> ((cd_her, mu, var, aux), st)`; `cd_her = None` allowed and refused by the acts path; `read` an optional member; `keep_lag: Literal['buffer', 'shift', 'reader_only']` | `keep_lag = 'buffer'`; `read` = line (3) at given horizons; `needs_reading = True` under `strong`, `complete` or `own_code = reading` |
| **E2 chunk step** | the default `run_chunk` (per-frame loop) passing, per frame, the chunk schedule `sch` (held ρ_{ι,k}, T_e, gap bits, the pair-window flags) and the prefetched pair rows as extra batch rows (`inp.pair`, aligned to the main frame index) | no `run_chunk` override; no `prepass` |
| **E3 keep flag** | `W.keep.flag_from_aux(aux_{t−1}, inp_t, trk)` run by the harness **before** step t; its result enters `inp.keep_n` | aux carries `mu01_her` (her 0.1-s forecast from code° via D_θ at φ(0.1 s)) and `rd` (the fp32 reading index, for D19 `hers_reading`) |
| **E4 declared negatives** | `negatives_source = cache`; indexed prefetch by (interaction, frame range), with 7 warm-up frames before w₀; `slot.conform.score_chunk_local` amended to shuffle only undeclared frames | L_pair's shifted partners declared; composition logged |
| **E5 acts re-entry** | nothing (`reenter` stays the default and is never called for tc) | acts refused |
| **E6 held code** | — | aux carries ξ̄ (main rows) |
| **shared phase 0a** | `qc.dead_time` (δ per R hash; M2 leading, M1 a check, a QC clock-lag input **null on the present qc.py**, δ = 3 fallback); `inputs.debleed` (b̂, ô_v per vendor, in linear power at 100 Hz, frozen with R's hash); the fp32 readings cache after debleed | consumes δ, δ_pair = δ + 7, b̂ |
| **running normalisers** | per-family no-gradient buffers saved in `ckpt` and frozen at freeze: ρ_{ι,k} and T_e{ι,k} | declared shapes: 2 input types × 3 levels |
| **κ types (K1)** | κ̂ per block by time share, 3090 and 4090 apart | declared blocks: launch (the per-frame loop), bf16 MLP (MLP_c, E), fp32 decode, fp64 elementwise (write, log-survivals) |
| **routes** | prefix TC- (or O7-, aliased) | TC1–TC8 (§13.3) |
| **guards** | `guard.act_reader_formed_with` with checkpoint lineage | lineage declared: no act head on any tc checkpoint |
| **B.1 / B.2** | the O7 block | lean 15.31 (11.5–21.1) incl. 0b; 14.96 net; two-seed 18.67; full ≈ 42.9; κ shares as §11.3 |
| **[P-EP6] / O7 count cell** | — | main 560 / 580 / 663; J-tc-inn 610 / 630 / 713; arm (1·A) 585 / 605 / 688 |
| **B.10 O7 cells** | — | §13.2, including "off = no timed mark; untimed non-arrival still written as exposure without event"; never pooled with O3 |
| **a documentation fix** | training/data/README.md's file table lists "A/B clock lag" for qc.py, which writes none | — |

**The slot contract, item by item** (v10.1 A.9, as v10.2 amends it):
1. **Lines:** the count table above, both R footings.
2. **Protocol:** `Family`.
3. **Read:** both persons' (μ, σ²) through D_θ(VIB(Π[·])), fp32; "`complete` = `strong` for the state".
4. **Time:** Δt only from `cfg.step_time`; only fades.
5. **Validity and R:** R(f, v · k4mask); mLN; the cache after debleed.
6. **Keep:** the flag only through `keep_flag`. **6′:** `buffer`.
7. **"Off":** the write is at most one frame's mass (events, compensator and exposure in [0, 1]) times n.
8. **Rows:** §13.2; no new u slot.
9. **Routes:** TC1–TC8.
10. **Memory:** B = 64 with 7·B pair rows; ≥ 11 GiB headroom.
11. **Price:** §11.3 with κ types.
12. **Objective:** no term rewards his expressions; only declared negatives are read beyond the chunk.
13. **Births and drains:** birth at C₀ at either pull; drains to C₀ whatever the pull.
14. **Comparison:** EO3 repaired, and EP4 at equal state (§9).
15. **Claude:** nothing reaches a prompt.

**Refused** (as in EP6):
- tc inside S or C as a `second` (more than three lines);
- a hosted arm beside a host;
- EO3's gated cell beside the table;
- EP3's scan inside tc (two states);
- EP2's span step on the table (no regression to precondition).

---

## 13. The standing checklist and the settings rows (no switch decided; no default labelled chosen)

### 13.1 G1–G5, H1–H3

- **G1 at "off":**
  - m and the rate are read from h before the moment's content;
  - ∅ reads the law held before the frame;
  - c° (J-tc-inn) reads the law held before the frame;
  - the type enters only the written content.

  The stated exception: the change bit is a selection by size.
- **G2–G4:** keep criteria per `p3_form`, never pooled.
- **G5 line:** "only changes and marks are events, at every level; a change is selected by its size against a learned tolerance at a pre-registered pooled rate, never by which axes moved; a moment's write is at most its own frame's mass (events, the compensator row and exposure in [0, 1]) times n, and it fades at the same learned rate as every other moment, so size changes persistence at no level."
- **H1:** m sees the present only through n and h_{t−1}.
- **H2:** the floor's levels span the gap law.
- **H3:** the hold of individual moments is not representable.

### 13.2 Settings rows (placement facts only; every level open)

| Switch or row | Place in J-tc / J-tc-inn | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | `p3_form`: `strong` live with D19 in EN2's form; `complete` booked beside it ("equal for the state; changes his target space"), labelled broader; `weak` | as the record |
| **K4, its readings, shares** | his codes, changes, marks and exposure that write come from the write copy; ∅• scaled by the whole-seat `k4_write`; his targets from full features. The compensator is hers | shares (0.4, 0.2, 0.4); the word clause at 1; (iii)'s two forms |
| K4b | no place | — |
| **the singular evening, `keep_singular`** | ς in m: `off` (a moment's write is bounded by construction by its frame's mass) and `learned` are representable; the dilute levels {8, 4, 2} are not separable from off and raise; keep × budget × criterion through n (`buffer`); `keep.decay` and `keep_vs_floor` are not representable | the record's levels |
| the keep criterion | v10's `keep_stat`; D19-tc an evaluation | as the record |
| **`omission.stings`** | the drawn `nonarrival` row: his mark (sub-row 1) and his clock under absence (sub-row 2). **Off = no timed mark; untimed non-arrival still written as exposure without event (by construction, not separable); never pooled with O3's row.** "An expected change is expected at the grain ρ̄." "With the mark on, the law after a mark is a fresh wait, so the row also changes what his law learns." `nonarrival_ref` is an engineering arm on the mark's reference. `self_nonarrival` and the J-tc-inn compensator's expected-but-absent mass are hers, outside the switch | off / on-present / on-session, drawn as EK3's encoding |
| **`own.time`: absence clock** | κ_u(Δ) on gap steps reaches the decay; stopped ⇒ no gap step ⇒ everything is held | {raw; warped; stopped} |
| **`own.time`: absence flow** | only fades, by construction; "moves" is not representable and its configuration raises; stance column "only fades" | {moves; only fades} as a row |
| `gap_grad` | no place | — |
| **`ache.ages`** | **no place** (no deficit exists); the ages are waiting-time arguments reset at every gap; the table's ageing over an absence belongs to `own.time` and the floor | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain returns C (or its scoped quadrants) to **C₀, whatever the pull**; the change record (held codes, ages) is the present stream's state and is not drained (labelled). `drain_scope` is {whole table; his quadrants (her → him including her compensator rows onto him, him → her, him → him, his ∅ column)}, both representable, live only. `partner_maps` is drawn only if `iter.partner_changes` > 0 | the record's rows |
| **erasing or overlaying** | erase only, by decay; overlay not representable | — |
| `cause_birth`; `write_depth` | no place | — |
| **`permanence_floor`** | r_min clamps the rate; the floor sets a rate, and where content fades to is the pull's | {none; 1/week; 1/day; 1/hour} |
| **the prior pull on means** | C̄₀ ∈ {C₀; 0} as the relaxation target; **birth at C₀ at either pull**; every (pull, floor) cell definable; (pull off, floor > 0) fades counts toward 0, lift 1, "toward holding nothing". **"Pull off" is not "no prior":** she is born at the population's table and never drawn back to it | the joint row's cells |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`** | no act path; routes TC1–TC8, each guarded; the direct effect is not computed here | — |

**No place in J-tc** (the record's no-place list; none mapped onto a setting here): `hostile.binds`, `bond.any`, `detach` (∅ releases nothing; the long-quiet-tail label sits beside it), `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, K4b, K9/Q36, `send_snippets`, the habit exponents, guests' templates, `ache.ages`.

**Not switches** (labelled so): δ, b̂ and the voice rule's outcome are measurements; ρ̄, β̄, T_e's bounds, κ^∅, δ_pair, M and s_min are engineering; `tc.source` is a setting of this family; `nonarrival_ref` and `inn_form` are reported arms.

### 13.3 `seek.forecast`: routes named, none wired

**Guards:**
- `guard.tc_no_act`: no act is generated, scored or chosen;
- `cd_her = None`;
- `guard.act_reader_formed_with` with **checkpoint lineage**: no act head is trained or run on any tc checkpoint, main or J-tc-inn (EP5's O6-18 form, as CCEP3 asked).

Every route carries the label "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".

| Route | What it is |
|---|---|
| TC1 | his law after a counterfactual change of hers injected into line (1) |
| TC2 | a change of hers withheld, moving the timing of ∅• through his law only, never his clock |
| TC3 | the content-addressed read Λᵀb |
| TC4 | D19-tc at a substituted record of hers |
| TC5 | the L_pair scorer and its diagnostics (training and validation only) |
| TC6 | the her → him quadrant of Λ in h, and the dependence of his hazard on her traces |
| **TC7** | **the compensator rows c° (J-tc-inn): a forecast of her own changes** |
| **TC8** | **the innovation contrast log N_{e°→•} − log N_{c°→•} (J-tc-inn): a proxy of her effect on him under sequential ignorability**. Its results may be shown to the operator beside `seek.forecast` as context. They never reach Claude, an act head, an operator row, a loss or a default |

### 13.4 Labels (context only)

- The lift and log T measure how contingent and how surely. They are not a stability of coordination.
- **Predictive, not causal:** beside every her → him quantity and the hazard's dependence on her traces. Under J-tc-inn: "proxy: sequential ignorability given her state".
- Gaps are synthetic: "shape in Δt set by construction; only the carry is scored".
- The contingency state holds the engine's own estimate of what S5 measures. S5 is judged by the accepted instrument, never by this estimate.

---

## 14. Comparison with existing operations

| Operation | What J-tc does that it cannot | What it does that J-tc cannot |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a read normalised by both marginals and the total (the lift), and a law of when the next change comes on each person's own clock, from a fixed-size state at constant cost per frame | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | a second-order table (outer products of lagged events and exposure) under learned change events; time enters as the argument of a survival law. The traces are a diagonal SSM with a dead-time input; nothing above them is | dense first-order mixing of every frame; long linear memory of content |
| **Linear attention, fast weights, DeltaNet / GDN, Kalman fast weights** (from memory) | line (2) is a decayed outer-product memory with exposure; linear attention's read is Watson's sufficiency, one corner of ω; the lift and necessity need the value-side marginal and the total. **J-tc-inn's compensator rows are not a delta rule.** DeltaNet subtracts the value's prediction from the write, which loses the counts. J-tc-inn writes the source's prediction as its own non-negative row beside the source, so both the counts and the innovation (their difference) survive | associative storage of arbitrary values; Kalman fast weights' posterior certainty |
| **LSTM, GRU** | exact pairwise exposure under masks; an exact long-gap step; a scored point process of when each person changes on their own clock | free per-frame content |
| **NTM, DNC** (from memory) | C is a temporal link matrix over learned change types of two people, plus non-arrivals and (inn) her expected changes, with exposure-matched marginals and a timing law | external addressable memory |
| **Multivariate Hawkes; the neural Hawkes process** (Mei and Eisner 2017) | duration dependence on each person's own clock, modulated by a base-rate-normalised table; learned events; an exact grid likelihood with no Monte-Carlo integral | a state that flows between events |
| **Point-process Granger causality; martingale residuals** (from memory) | J-tc-inn stores the cross-moment of her compensated counting process (dN − dΛ, the martingale innovation of the time-rescaling theorem, Brown et al. 2002) with his later changes, as two count tables read through logs, inside a trained state | a formal test with a null distribution |
| **Orthogonalised (residualised-treatment) estimators** (Robinson 1988; double machine learning, Chernozhukov et al. 2018; from memory) | the same idea, residualising the "treatment" (her change) on its own forecast before associating it with the outcome, done online, per lag and per type, as a state the read uses | identification guarantees; cross-fitting (J-tc-inn's forecast and table are trained on the same stream) |
| **Modulated renewal processes; discrete-time hazard models** (Cox 1972; Allison 1982; from memory) | the nearest classical forms. J-tc learns the events, the baseline shape and the covariates, which are a contingency table of both people | — J-tc is in this class, trained end to end |
| **RMTPP; LogNormMix** (Du et al. 2016; Shchur, Biloš and Günnemann 2020) | two people on separate clocks with cross-person modulation through a lift-normalised table; learned events from continuous streams | — the law is LogNormMix's |
| **EP4 (contingency)** | when, not only which; non-arrival as a timed event; a calibrated forecast of her own changes for the innovation (EP4's p̂° is a capped product of lifts) | level-sensitive frame events; a 285-token display |
| **EO3 (point process)** | per-person clocks; base-rate normalisation; non-arrival in a table | a free gated state; a 32-dimensional mark density; "moves" across an absence |

**Special cases** (exact by flags):
- `clock = shared` is EO3's clock on EP4's table.
- C frozen at C₀ with `law = rmtpp` is a nonlinear Hawkes intensity on learned exponential kernels.
- At J-a's no-pull, full-validity, one-writer corner (alphabet set to tc's change types), N, B, E and T are a projection of J-a's statistics (Σbbᵀ dropped).
- J-tc-inn with c° ≡ 0 holds main's table plus empty rows, so its read equals main's up to MLP_c's input width.
- Neither EP4 nor EO3 is a special case of J-tc, nor J-tc of either.

**Original here:** Watson's two indices are held per lag between learned send-on-delta changes and non-arrivals of two people, and they modulate each person's own-clock waiting-time law. In J-tc-inn the table also holds the compensator of her changes, so her point-process innovation's contingency with his changes is held as two non-negative tables inside the same state.

---

## 15. Ingredients (cited to the X-files and the parents) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (Reports 34–54) | L_time, L_type |
| an event-gated write; omission as a drawn row, his only | X2 I9 | line (2); ∅• |
| a discrete-time survival read | X3 C3 | line (3) |
| an elapsed-time step; a gap is one step | X3 B7 | Δt_t; κ_u |
| presence as a point of the domain | X3 B8 | clock resets; MAR exposure |
| a store of "when" | X2 I7 | ages, law |
| learned forgetting hazards | X3 B5 | a_t; r_min |
| evidence-counted state | X3 B2 | the counts |
| one law for both people | X3 A8; X2 I2 | one E, γ̂, W_p, MLP_ℓ |
| reading him through her own generator | X3 A9 | (1s) |
| a contrast against a time-shifted partner | X3 D2; X2 I31 | L_pair |
| predicting both people's next features | X3 D1; X2 I32 | L_harness |
| a population prior plus a per-pair part | X2 I5 | C₀, C |
| births at the population point | X3 B13 | reset to C₀ |
| send-on-delta; the log-normal mixture | EO3 (Åström and Bernhardsson 2002; Shchur et al. 2020) | lines (1), (3) |
| Watson's sufficiency and necessity | EO5 / EP4 (research/watson-1997-contingency-two-indices.md) | ω |
| the dead time measured in phase 0; window-own counts; the shrunk lift; bounded shifts | EP4 §2–§3; CCEP1 EP4-S1 for debleed; CCEP2 EP4-T1 for the order of measures; research/data-prep/README.md §2 and training/data/qc.py for the hazard | where-list; §4; §6.2 |
| the compensator and time rescaling | CCEP1 EP6-m5 (Brown et al. 2002, from memory) | (1·A); (2·inn) |
| the innovation source | CCEP1, CCEP2, CCEP3's J-tc-inn / J-tc-ι proposals; EP4's J-ct-inn | (2·inn), repaired to the signed form |

**Left out, deliberately:**
- CCEP1's and CCEP2's positive-part source (§5.2; a reference cell only);
- the innovation contrast in L_pair (the scorer could identify the aligned window by her compensator; §5.3);
- his compensator rows (the symmetric innovation; not this slot);
- EO3's gated cell, continuous mark density and "moves";
- EP4's level-sensitive events;
- other-session negatives in the trained term;
- a law of session returns across gaps;
- a size-graded write at "off";
- partialling on his own past;
- any act head, value or reward;
- body variables;
- every named paradigm.

---

## 16. What could reach Claude

Nothing. No count, contrast, compensator, age, hazard, mark, code, dead time or score produces text or enters a prompt. **No fixed text for Claude is proposed.**

## 17. Left open (recorded, nothing decided)

- **ρ̄ and β̄.** Whether a 5 % pooled change share and a 10 % live band put changes and gradient at a useful grain is a first-run question. The arms are reported, never chosen by loss.
- **δ on Seamless.** M2 alone will likely set it (M1 unmeasured; no QC clock-lag field exists). Whether v10.2 adds a clock-lag field before the run is the operator's extraction run, not this file's.
- **Sustained bleed below detection.** If b̂ is unmeasured, co-fluctuation at lags ≥ δ stays in the state, labelled. Only the voice rule and the diagnostics can show it.
- **Calibration of her law.** J-tc-inn is as good as her rescaled-time calibration on dev. If her law is poorly calibrated, the innovation contrast carries the miscalibration, printed.
- **The equal-state contest with EP4.** §9's decisive negative is a real possibility, printed if it holds.
- **The interface names** are EQ1's. The route prefix TC- may be aliased to O7-.
- **Whether chained lives change partner** (`iter.partner_changes`), which decides whether `partner_maps` can be contrasted in training.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
