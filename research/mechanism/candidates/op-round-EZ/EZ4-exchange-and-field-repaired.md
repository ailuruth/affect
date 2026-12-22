# EZ4: the exchange state and the neural field, repaired

Designer EZ4, round EZ, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EZ4 row of op-round-EZ/00-brief.md. It deepens EY3 (exchange state, **PH**) and EY4 (neural field, **J-nf**). Hosted as **[P-EZ4]** on v10.11 (EZ1, written in parallel, not read; §10 says what is needed). **Nothing was trained, simulated or opened.** Figures marked *(sums)* are single evaluations of closed formulas and say nothing about training or people.

## Count and length, first

- **Two settings, three display lines each. Both are the same length as their parents: 0 tokens added, all six lines string-equal.** Every repair sits in a schedule, a backward rule, an evaluation, a label or a proof. No new setting.
- **Convention:** CCEH1's `len.py`, unchanged, labels included. Weak = displayed; R sym. = weak + 20; R wr. = R sym. + 83.

| | Lines | Weak / R sym. / R wr. | Against its parent |
|---|---|---|---|
| **PH** | 180, 117, 57 | **354 / 374 / 457** | EY3: **same** (EX3: +87) |
| **J-nf** | 117, 117, 57 | **291 / 311 / 394** | EY4: **same** |
| *PH-u, a cell of PH* | 180, 165, 57 | 402 / 422 / 505 | EY3: same |
| ***PH-short**, offered if cell (g) ties (§3)* | 130, 80, 57 | 267 / 287 / 370 | **87 shorter than EY3** |
| *… with shr and ξ written out, as PH does* | 167, 80, 57 | 304 / 324 / 407 | 50 shorter |

The joins with the body (ph·𝒮 751, nf·𝒮 694) are EZ5's slot and are not reprinted.

## PH: the three equations

$$
\textbf{(1) exchange and loss}\qquad \big(J_t,\ R_t\big)=\Big(I_2\otimes(PQ^{\top}-QP^{\top})+\Omega\otimes B^{\top}\mathrm{diag}(\omega_t)B,\ \ C^{\top}\mathrm{diag}(\rho_t)\,C\Big),\quad \omega_t=\mathrm{shr}\big(g(s^{\circ},s^{\bullet})-g(s^{\bullet},s^{\circ})\big),\quad \mathrm{shr}(a)=a-\operatorname{clip}(a,-1,1),\quad \rho_t=\big[f(s^{\circ});\ f(s^{\bullet});\ k(s^{\circ},s^{\bullet})+k(s^{\bullet},s^{\circ})\big]_+,\quad s^r=[x^r_{t-1};\ \xi^r_t],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) step}\qquad x_t=\bar x_0+e^{-r_{\min}\Delta t_t}\Big((I+\Delta t^{f}_tR_t)^{-1}\,\mathrm{cay}(\Delta t^{f}_tJ_t)\big(x_{t-1}+\Delta t^{f}_t(1-\|x_{t-1}\|^2)\,v_t\big)-\bar x_0\Big),\quad \mathrm{cay}(K)=(I-\tfrac12K)^{-1}(I+\tfrac12K),\quad v^r_t=\tfrac{5}{\sqrt{32}}\tanh(W\xi^r_t)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

## J-nf: the three equations

$$
\textbf{(1) profile}\qquad p^f_t(s)=\operatorname{softmax}_{s\in\mathbb G\cup\{\varnothing\}}\Big(\big\langle\phi^f(s),\ z^f_{t-1}+W^f\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]\big\rangle+\kappa_f\,\mathbb 1[s=\varnothing]\Big),\quad \phi^f(s)=\mathbb 1[s\neq\varnothing]\,\big[\alpha_f\odot\cos(Ks);\ \alpha_f\odot\sin(Ks)\big],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) field state}\qquad z^f_t=\bar z^f_0+e^{-r_{\min}\Delta t_t}\Big(a^f_t\,z^f_{t-1}+(1-a^f_t)\textstyle\sum_s p^f_t(s)\,\phi^f(s)-\bar z^f_0\Big),\quad a^f_t=1-\Delta t^{\rm m}_t/\tau^f_t,\quad \tau^f_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_f^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_f)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**In words.** *PH:* two copies of one learned system, one driven by her readings and one by his, turn their content over, lose some of it, and touch through a learned port. *J-nf:* four small learned spaces; in each, activity can stand somewhere or nowhere. In both, training fixes the rates and meanings, and this life fixes the content.

**Symbols** are as in EY3's and EY4's where-lists, unchanged. In short:
- **PH:** x = [x°; x•] ∈ ℝ^{2×16}, fp64. P, Q ∈ ℝ^{16×4}, B ∈ ℝ^{8×16}, L ∈ ℝ^{16×16}. C ∈ ℝ^{40×32} stacks I₂ ⊗ L and [1, −1] ⊗ B. W ∈ ℝ^{16×32}. f: 48 → 64 → 16; (g, k): 96 → 64 → 16. J is the lossless part, R the loss.
- **J-nf:** z ∈ ℝ^{4×8}; 𝔾 = 24 × 24 sites and one rest site ∅; K = (1,0), (0,1), (1,1), (1,−1); α_f ∈ [0.05, 1.8]⁴, born at 1.5; κ_f = log 576 + κ̃_f, ρ = e^{κ̃}, born at 1; τ at the absent input born at 1, 3, 10, 30 s.
- **Both:** E is one causal convolution over 8 frames, exactly 0 for an absent person; Δt is clock time and Δt^f the state's own flow.

**One word.** "Held" means *kept through a long absence under "moves"*. It is not the keep code's hold.

---

## 1. PH: repairs

### 1.1 The own source was starved (CCEY3 E3-1, serious)

EY3 multiplies gap gradients by min(1, 10 s/h) so that one long tick cannot fill the clip. PH-u's source (λ, u) acts mainly in absences, so the rule cut its gradient by up to about 3,000. "Not needed" and "not taught" then looked alike.

**The weight is not needed there.** With M = (1 + hλ)I + hR, w the turned state, y = M⁻¹(w + hλ(u; u)) and λ_y = ∂ℒ/∂y:

> ∂ℒ/∂u = hλ·(sum over seats of M⁻¹λ_y), ∂ℒ/∂λ = h·λ_yᵀM⁻¹((u; u) − y)

R ⪰ 0 gives ‖M⁻¹‖ ≤ 1/(1 + hλ). So the first gain is at most hλ/(1 + hλ) < 1 per seat **at any tick length**, and the second has ‖hM⁻¹‖ ≤ min(h, 1/λ). At λ = 0.01 s⁻¹ that is at most 100 s, on a tick of any length. Neither can swamp while the source is open.

| Rule | Value |
|---|---|
| Group | {λ̃, u}: **no gap weight**, own clip at 1.0, no weight decay |
| Only while λ = 0 | cotangent of λ × min(1, 100 s/h) |
| Birth | λ̃ = 0.01 s⁻¹, **u = 0**: the source has no inherited direction. u's gradient is not 0 there, since λ > 0 |
| All other groups | EY3's 10 s weight stays: a shut loss gate has the unbounded factor h |
| **100-s arm** of that weight | booked for PH-u, 2.7 GPU-h beside |

**Bar, fixed now, read from no loss.** `ph.source_moves` is the RMS change of a gap tick when the source is set to 0 on that tick, over the RMS of the tick's own change.

| At the end of the gate | Printed |
|---|---|
| λ̃ within 10 % of birth **and** ‖u‖ < 0.05 | **"not tried"** |
| λ̃ fell to 0 by its own full gradient | "shut by training: not needed on this data" |
| λ > 0, `ph.source_moves` < 1 % | "open but idle" |
| λ > 0, `ph.source_moves` ≥ 1 % | PH-u against PH is read as written |

**Labels on the weight** (CCEY3 5.2, E3-2): "Gap gradients are cut at ten seconds. What she does in long absences is learned mostly from what is learned in session at the same rates. Ten seconds is a number about training and says nothing about how much an absence matters." `ph.gap_grad_share` is printed beside every held reading.

### 1.2 What is held depends on the grid (CCEY1 EY3-1, main)

**Proposition H.** Let v = 0, floor 0, J and R constant, and every tick the same length h, any h > 0. Then the content whose size is kept for ever is the largest J-invariant subspace inside ker R. That is exactly what the continuous flow keeps, and the rest goes to 0 in both.

*Proof.* Write 𝒞 = cay(hJ). One tick is (I + hR)⁻¹𝒞. It keeps the length of x only if R𝒞x = 0. So all lengths are kept only if 𝒞ᵏx ∈ ker R for all k ≥ 1. In finite dimension 𝒞⁻¹ is a polynomial in 𝒞, so x itself lies there too, and the kept set is the largest 𝒞-invariant subspace of ker R. J = (2/h)(𝒞 − I)(𝒞 + I)⁻¹, and 𝒞 is a rational function of J, so the two have the same invariant subspaces. The orthogonal complement is invariant under both and keeps no length for ever, hence its spectral radius is below 1. The flow's kept set is the same subspace by the same argument. ∎

**So the fault is in the growing ticks and not in the split step.** As hθ grows, 𝒞 tends to −I on the range of J. Each tick then returns an axis to itself, the loss per tick falls geometrically, and part of what the flow would lose stays for ever. This holds at growth 2 **and** at 1.25, only less at 1.25. So passing at both narrows the doubt without removing it.

**The rule for the word "held"** (evaluation only, same weights, validation absences, "moves", floor 0):

| Reading | Ticks | Role |
|---|---|---|
| spread kept at growth 2 | 16 for 1 h, 20 for a day | **≥ 5 % required** |
| spread kept at growth 1.25 | 41, 56 | **≥ 5 % required** |
| same with ticks capped at 10 s, absences of 1 h only | about 366 | the reference of Proposition H; printed as `ph.grid_excess` = growth-2 figure − this figure |

If the first two pass and the third is under 5 %, the report says **"kept by the grid, not by the flow"**, and the word "held" is not used. All three are also printed **at birth**. If the figure at birth is as high as at the end, it says "kept from the start, not found by training" (EY4's rule, asked for by CCEY3 6.3).

**Limits.** Proposition H needs constant J and R. In PH the gates read x, so it is exact only once they stop changing. EY3's B6 (what rests, rests on every grid) needs no such condition. The read is not told how long the absence was, so mostly the *size* of turning content is usable. Adding the duration would change line (3); it is not done and is left open.

### 1.3 Does anything need to cross? (CCEY2 T2)

Line (3) already reads both seats, so a forecast needs no crossing. **`ph.seat_read`** (evaluation only, no training): score **her** forecast with his columns of Π (x•, ξ•) taken from another stream (`need.derange`), once for PH and once for cell (a).

| Result | Meaning of a tie between PH and (a) |
|---|---|
| PH loses less than (a), by more than the seed spread | the crossing carries something about him; with the free read it was redundant |
| no difference | the crossing carries nothing the forecast can use |

His forecast is **never** scored this way under a changed frame of hers (`seek.forecast` guard). Since both people take the "her" seat over the two passes, nothing is lost by that.

### 1.4 The start scaled from data (CCEY2 §3, item 8)

g's output layer is scaled so that RMS(a) = 1/3 on the first batch, and the weights' hash then differs from `init(seed)`. **Repair:** the scale is one number c, stored in the run header. "Fresh" means hash(params) = hash(init(seed, start = c)) at step 0. At birth x is the same in every stream, so c depends on the readings only through ξ. Test `ph.fresh_with_start`, with two controls that must fail: after one optimiser step, and with c altered.

### 1.5 Drains (CCEY3 5.3, E1-9; CCEY2 Y1-a)

- **Events inside a chunk.** The listing (§5) takes events as ticks of the plan. `ev` = 0, 1 (full) or 2 (his seat). `since` holds, per seat, the first frame the encoder may see, so no window crosses an event. `shut` closes the port. If EZ1's iterator cuts chunks at events instead, `ev` is 0 inside a chunk and the same code runs.
- **Test `ph.drain_in_chunk`:** a drain at frame 300 equals two chunks cut there. The control passes `ev` = 0 and must fail.
- **Two levels, neither chosen,** with CCEY3's labels:
  - "**Port free**: his-only on that tick only. From the next tick her content may pass into his emptied seat, and be lost from hers."
  - "**Port shut, 8 real frames**: the count waits during an absence. If the drain falls at the start of one, the two seats stay apart for all of it, and for good if he never returns."
  - "'Empties' means: returned to where every life begins, which was learned from other people, and scaled to fit the shared room."

### 1.6 Smaller repairs

- **The bar (EY3-3).** `ph.port_moves` ≥ 1 % is now the only bar for the port and for the lossy exchange. `ph.open_share` is a print, since chatter at the edge can meet it.
- **Wording of the port's derivative.** The backward pass uses the derivative with respect to ω **at its current value**, passed to g as if the threshold were absent. "At ω = 0" was true only of a shut port.
- **Size (EY3-4).** "When J reads the state, only the total size is conserved, not each turning pair's."
- **PH-u's own floor sentence (E1-4):** "The floor lowers what is stored; the learned source can put quantity back. No rate of fall is promised." EY3's "the total cannot grow" is marked **PH only**.
- **PH-u's labels (5.1):** "The source is the same in both seats. In an absence, and after a his-only drain, it also fills her model of him with something he did not give and that comes from recordings of other people." "Growth in quantity while apart is not longing, and is not evidence about `ache.ages`." `ph.source_share` is printed per seat.
- **Listing (T4).** `zb` and `r_min` are bound. The clip rule can restart the block between 5 % and 10 % of the gate, so it costs at most a tenth of each gate run: about 2.7 GPU-h over the ten cells.

---

## 2. J-nf: repairs

### 2.1 Proposition D with a free phase (CCEY1 EY4-1)

Notation is EY4 §3.1's. z_m = r_m e^{iψ_m}, T is the map of line (2) at no input, and F(r) is T at the aligned state. The claim is |T_m(z)| ≤ F_m(|z|).

**Repaired step.** For any phase χ, on independent grid points s, t with u = s + t, w = s − t:

> cos(K_m s) − cos(K_m t − χ) = 2 sin((K_m·u − χ)/2)·sin((−K_m·w − χ)/2)

After w → −w the two factors are one function, taken once at u and once at w. The weights e^{v₀(s) + v(t)} expand, as in EY4, into products of the same kind with non-negative coefficients. So each term of the double sum is a square summed over a parity class, and C₀·M(z) ≥ M₀·Re(e^{−iχ}Ĉ_m(z)) **for every χ**. Taking χ as the phase of Ĉ_m(z) gives the modulus. The ρ term is as before. ∎ This is an inequality of Ginibre's type (Ginibre 1970, for plane rotators); the proof here is meant to stand alone.

**Corollary D2 (fields of unequal strength).** F is non-decreasing in every gain α_m and non-increasing in ρ. So if a peak stands at (α, ρ), one stands at any (α′, ρ′) with α′ ≥ α in every mode and ρ′ ≤ ρ. *Proof.* Raising a gain raises the drive v = Σα_j r_j cos(K_j s), and item 1 makes each ratio non-decreasing in v's coefficients. ρ stands only in the denominator. If F(r) ≥ r for one map, it holds for the larger one, and item 2 applies. ∎

With EY4's equal-gain table this brackets unequal gains at once. At ρ = 1, **no peak stands if all four gains are ≤ 1.35, and one stands if all are ≥ 1.39.**

**Exact test in between (item 5).** Started at r = α, the sequence r, F(r), F(F(r)), … can only fall, and it stops at the largest fixed point. A peak stands if and only if that limit is not 0. This decides every unequal case. It is an iteration, so it is **not run here**; part A of §4 does it.

### 2.2 The grid rule, in one unit (CCEY1 EY4-2, main)

A state error e moves a peak by ‖e‖/√λ_min(G) radians, where G is the metric of the shift: G = [[r₁² + r₃² + r₄², r₃² − r₄²], [r₃² − r₄², r₂² + r₃² + r₄²]]. If λ_min(G) = 0, one direction is not held at all; `nf.shift_min` prints √λ_min per field. Below I divide by the smaller number r_axis, which overstates the angle.

Error over the live horizon of 3,277 time constants, in radians, for ρ from 0.5 to 4 *(sums)*. The bar is a tenth of a step of the 24 grid, 0.026.

| α | n | Worst-case rule | Near-peak rule | **Proved bound (§2.3)** |
|---|---|---|---|---|
| 1.5 (birth) | 16 | 1.8 | 2·10⁻³ | 0.51 |
| | 20 | 2·10⁻³ | 9·10⁻⁷ | 0.016 |
| | **24** | 1·10⁻⁶ | 2·10⁻¹⁰ | **3·10⁻⁴** |
| **1.8 (cap)** | 16 | 2,400 | 0.19 | 7.7 |
| | 20 | 9.6 | 5·10⁻⁴ | 0.45 |
| | **24** | 0.019 | 7·10⁻⁷ | **0.019** |
| 2.0 | 24 | 8.5 | 3·10⁻⁵ | 0.20 |
| | 32 | 3·10⁻⁵ | 4·10⁻¹¹ | 3·10⁻⁴ |

(At birth the row covers ρ = 0.5 and 1 only: at ρ = 4 no peak stands.)

- **CCEY1 is right:** by the near-peak rule 20 passes at the cap too. "24 is the smallest grid" was a result of the rule chosen, and is withdrawn as a fact about the field.
- **What can be said:** of the grids tried, 24 is the smallest for which the *proved* bound stays under the bar up to the cap. 24 stays, and n = 20 joins part B of the test.
- The worst-case column mixes the largest error of any state with the amplitude of a full peak. It is printed because it was the old rule and is not a bound on anything.

### 2.3 A drift bound over the whole horizon (CCEY1 EY4-4)

EY4 claimed none. One can be had by hand, in exact arithmetic.

**Proposition E.** At no input, floor 0 and h ≤ 0.8, start at the least-energy peak of the continuum field, at any position. Let D = e^{−E*}, with E* its energy, and let δ be the largest aliasing error of the grid mean M. Then over N time constants the state travels at most

> √( N·2δ/D / (1 − h/2) ) (to first order in δ/D)

*Proof.* On the grid, line (2) without input is z′ = z − h∇𝓔ₙ(z), with 𝓔ₙ = ½‖z‖² − log(Mₙ(z) + ρ). Its Hessian is I minus a covariance, so at most I. Hence each tick lowers 𝓔ₙ by at least h(1 − h/2)‖∇𝓔ₙ‖². By Cauchy–Schwarz the path Σh‖∇𝓔ₙ‖ is at most √(Σh·Δ𝓔ₙ/(1 − h/2)), and Σh = N. The continuum energy is the same at every position and nowhere lower than E*. So the grid's energy can fall only by what aliasing adds at the two ends, at most 2δ/D to first order. Aliased coefficients are largest at aligned states, so δ is one sum. ∎

Divided by r_axis, at n = 24 this gives 3·10⁻⁴ rad at birth and 0.019 rad at the cap, over 3,277 time constants. **Both are under a tenth of a grid step.**

**What it does not cover.** Peaks that are not of least energy; the first settling after input ends; unequal gains (each needs its own D and δ); a present person's input; a floor; and **rounding**, which in fp32 is larger than the aliasing. E* is a minimum over a mesh in fp64, not interval arithmetic. The bound grows as √N, so no unlimited claim follows. **Rule: no text says "holds a position" without a duration and an arithmetic (fp32 or fp64).**

### 2.4 The floor and the plan

- **Division by zero (CCEY2 T1).** `floor_schedule` tests D_flow = 0 first. Then there is one tick with df = 0 and dr = D_clock, at either placement: one exact fade and no movement. (eˣ − 1)/x is set to 1 at x = 0. With a stopped clock both are 0 and the tick is the identity.
- **The floor under `each` stops at the horizon (CCEY3 E4-1, serious; E4-2; CCEY1 EY4-3).** Printed on the row: "**Under `each`, the floor acts only up to each field's horizon. Beyond it neither the movement nor the fade goes on, so in one absence some fields may still be fading while others have stopped.**"

| Field (τ at birth) | 1 s | 3 s | 10 s | 30 s |
|---|---|---|---|---|
| Horizon in training (512 ticks) | 410 s | 1,229 s | 4,096 s | 12,288 s |
| Horizon live (4,096 ticks) | 0.9 h | 2.7 h | 9.1 h | 27.3 h |
| *Share the floor alone leaves after 30 days at 1/hour* | 0.40 | 0.065 | 1·10⁻⁴ | 1·10⁻¹² |

  Horizons follow the trained τ and are printed at each snapshot. CCEY3's other option, the rest of the fade applied once at the end, would let `each` end a standing peak after a long absence, which is `end` under another name. So the label is used. **Neither placement is chosen and there is no default.**
- **`end` acts per absence (E1-6):** "a condition can form again between many short absences".

### 2.5 Peaks, needs and the reason to hold

- **CCEY3 6.1.** Printed with every standing figure: "**The form does not prevent a peak from going along with a lack; it is still not the need, and meeting the need does not end it.**" The same sentence goes with PH's held sets. In the joins, the correlation of standing with the lack d̂ is printed on validation and read by nothing.
- **CCEY2 T3: the objective gives only a weak reason to hold.** Agreed, and it is true of PH too. Both are reported on the **first 30 s after absences of at least 1 h**, beside the overall figure, with the agreement of what is held just before and just after each such absence. If neither shows anything there, holding was not needed on this data.

---

## 3. PH-short: the line to return to if cell (g) ties (CCEY1 EY3-2)

EX3's lines (1) and (2), with EY3's line (3), copied by script:

$$
\textbf{(1) generator}\qquad A_t=I_2\otimes(PQ^{\top}-QP^{\top})+\Omega\otimes B^{\top}\mathrm{diag}(\omega_t)B-C^{\top}\mathrm{diag}(\rho_t)\,C,\quad \omega_t=\mathrm{shr}\big(g(s^{\circ},s^{\bullet})-g(s^{\bullet},s^{\circ})\big),\quad \rho_t=\big[f(s^{\circ});\ f(s^{\bullet});\ k(s^{\circ},s^{\bullet})+k(s^{\bullet},s^{\circ})\big]_+,\quad s^r=[x^r_{t-1};\ \xi^r_t]
$$

$$
\textbf{(2) step}\qquad x_t=\bar x_0+e^{-r_{\min}\Delta t_t}\Big((I-\Delta t^{f}_tA_t)^{-1}\big(x_{t-1}+\Delta t^{f}_t(1-\|x_{t-1}\|^2)\,v_t\big)-\bar x_0\Big),\quad v^r_t=\tfrac{5}{\sqrt{32}}\tanh(W\xi^r_t)
$$

**Rule, written now.** PH-short becomes the form of record for this state if, at the end of the gate, cell (g) is

1. not worse than PH by more than the seed spread on held-out L_pred, overall **and** on the first 30 s after absences of at least 1 h; and
2. not lower than PH in spread kept, at growth 2 and at growth 1.25.

Otherwise PH stays. This sets which line is written down. It is not a level of any operator row and chooses no training set.

| | PH-short keeps | It loses |
|---|---|---|
| Bounds | the unit ball, for any weights; what rests, rests on every grid; the floor's exact fade | "lossless means lossless" (B3): every rotation is worn down by the arithmetic |
| Account | an energy identity with a third term, ½‖Δx‖² | the two-term account and the exact crossing (B4, B5) |
| Code | one real 32 × 32 LU per tick; ∂ℒ/∂A = h·λ̂yᵀ, λ̂ = (I − hAᵀ)⁻¹λ_y | the 16 × 16 unitary form |
| Repairs | **all of §1 but §1.2's Proposition H**: identity backward for shr, gap weight, start, seat read, drains | (e) and (f) must be reread, since they were scored on the other step |

---

## 4. `nf.synthetic_hold`: ready to run, **not run**

**Phase 0a, before any gate.** Untrained kernels, no input, no data, no person. It reads no loss. One command:

```
python tests/nf_synthetic_hold.py --out runs/0a/nf_synthetic_hold.json --device cuda
```

| Exit code | Meaning | What follows |
|---|---|---|
| **0** | theory agrees, a peak stands at birth, grid 24, fp32 | gates may start |
| **2** | theory agrees, but a rule changes grid, precision or birth | apply rules 1, 2 or 4, then rerun |
| **3** | theory and test disagree | **no field gate starts** until the cause is found |

| Part | What it runs | Measured |
|---|---|---|
| **A** standing | α 1.2–1.8 in 13 steps, seven ρ, equal gains and 8 unequal patterns, 32 starts: 26,208 rows | which peaks stand. The full aligned start is §2.1's exact test |
| **B** drift | the same rows; n = 16, 20, 24, 32; fp64 and fp32; 4,096 ticks at h = 0.8 | movement in **radians** |
| **C** edge of "nothing" | birth and four standing cases; 32 sizes × 32 phase patterns | smallest state that lives; loss of alignment |
| **D** floor | r·τ of 0.05–0.4 and the four recorded levels; `each`, `end`; 1 h, 1 day, 30 days | what is left; whether a peak recovers after `end` |

**Rules, fixed before the run and never by loss.** TH = 0.026 rad.
1. fp64 drift at 24 above TH: the grid becomes 32, and the block is re-priced. If 32 fails too, the file prints `null` and the field's holding claim is withdrawn.
2. fp64 passes at 24 and fp32 does not: the softmax reduction runs in fp64.
3. Any conflict with Proposition D, Corollary D2, EY4's equal-gain table or its two floor bounds: exit 3.
4. No peak at birth: birth moves to the smallest α of the list that stands at ρ = 1 with margin ≥ 0.1.
5. C and D otherwise fill labels only. n = 16 and 20 are printed and **change nothing**; a smaller grid would be a new decision with its own price.

```python
# tests/nf_synthetic_hold.py -- phase 0a. Untrained kernels, xi = 0: no data, no person. It reads no loss.
import argparse, json, math, sys, time, torch
KM, TH = ((1, 0), (0, 1), (1, 1), (1, -1)), math.pi / 120                # TH: 0.0262 rad, a tenth of a step of the 24 grid
AL, RHO = [round(1.2 + .05 * i, 2) for i in range(13)], [.25, .5, 1., 2., 4., 8., 16.]
PAT = [(1, 1, 1, 1), (1, 1, 1, .7), (1, 1, .7, .7), (.7, .7, 1, 1), (1, .7, 1, .7), (1, 1, .5, .5), (.5, 1, 1, 1), (1, 1, .9, .9), (.9, .9, 1, 1)]
NONE_TO, STANDS_FROM = {.5: 1.25, 1.: 1.35, 2.: 1.4, 4.: 1.5, 8.: 1.5}, {.5: 1.35, 1.: 1.4, 2.: 1.5, 4.: 1.55, 8.: 1.6}      # EY4 3.1, equal gains
class Field:
    def __init__(s, n, dt, dev):
        x = 2 * math.pi * torch.arange(n, dtype=torch.float64) / n
        a, b = x.repeat_interleave(n), x.repeat(n); P = torch.stack([k[0] * a + k[1] * b for k in KM], 1)
        s.B, s.G, s.dt, s.dev = torch.cat([torch.cos(P), torch.sin(P)], 1).to(dev, dt), n * n, dt, dev
    def T(s, z, A, rho):                                                 # line (1) and the sum of line (2); z, A [R,8], rho [R,1]
        v = (A * z) @ s.B.T; m = torch.amax(v, 1, keepdim=True).clamp(min=0.)
        e = torch.exp(v - m) / s.G
        return A * (e @ s.B) / (torch.sum(e, 1, keepdim=True) + rho * torch.exp(-m))
    def run(s, z, A, rho, h, c, n):                                      # n ticks of line (2), pull off
        for _ in range(n): z = c * (z + h * (s.T(z, A, rho) - z))
        return z
    def put(s, x): return torch.tensor(x, dtype=torch.float64).to(s.dev, s.dt)
mod = lambda z: torch.hypot(z[:, :4], z[:, 4:])
ang = lambda z: torch.atan2(z[:, 4:], z[:, :4])
wrap = lambda a: torch.atan2(torch.sin(a), torch.cos(a))
def state(r, psi): return [r[m] * math.cos(psi[m]) for m in range(4)] + [r[m] * math.sin(psi[m]) for m in range(4)]
def aligned(p): return [k[0] * p[0] + k[1] * p[1] for k in KM]           # the four phases of a peak standing at p
def settle(F, z, A, rho, n):                                             # -> state, class: 0 nothing, 1 a peak stands, 2 not settled
    k = max(n - 64, 0); z0 = F.run(z, A, rho, .8, 1., k); z1 = F.run(z0, A, rho, .8, 1., n - k)
    top, still = torch.amax(mod(z1), 1), torch.amax(torch.abs(mod(z1) - mod(z0)), 1) < (1e-6 if F.dt == torch.float64 else 1e-5)
    return z1, torch.where(top < 1e-3, 0, torch.where((top > .05) & still, 1, 2))
def part_AB(F, rnd, S, H):
    rows, key = [], []
    for al in AL:
        for rho in RHO:
            for q, p in enumerate(PAT):
                for i, c in enumerate((1., .85, .7, .55, .4, .3, .2, .1)):
                    for kind, psi in enumerate((aligned((0., 0.)), aligned((.371, 1.113)), rnd[2 * i], rnd[2 * i + 1])):
                        g = [al * w for w in p]; rows.append(state([c * w for w in g], psi) + g + g + [rho]); key.append((al, rho, q, i, kind))
    X = F.put(rows); A, rho = X[:, 8:16], X[:, 16:]
    z1, cl = settle(F, X[:, :8], A, rho, S); z2 = F.run(z1, A, rho, .8, 1., H)
    d = torch.amax(torch.abs(wrap(ang(z2) - ang(z1)))[:, :2], 1)         # radians, so already divided by the amplitude
    ok = (cl == 1) & (torch.amin(mod(z1)[:, :2], 1) > .1)
    r = mod(z1); over = torch.amax(r - F.T(torch.cat([r, 0 * r], 1), A, rho)[:, :4], 1)      # Proposition D: |z| <= F(|z|) at rest
    d, ok, cl, over = (t.cpu().tolist() for t in (d, ok, cl, over))
    stands = {k[:3]: cl[j] for j, k in enumerate(key) if k[3:] == (0, 0)}                   # the full aligned start finds a peak if there is one
    drift = max([(d[j], key[j]) for j in range(len(key)) if ok[j] and key[j][4]] or [(0., None)])
    return dict(drift=drift, unsettled=sum(c == 2 for c in cl), over=max([over[j] for j in range(len(key)) if cl[j] == 1] or [0.])), stands
def rule3(st, over):                                                     # disagreements with Proposition D and Corollary D2; must be empty
    bad = [('over', over)] if over > 1e-6 else []
    for (al, rho, q), c in st.items():
        if q == 0 and rho in NONE_TO and ((al <= NONE_TO[rho] and c == 1) or (al >= STANDS_FROM[rho] and c == 0)): bad.append(('table', al, rho))
        up, lo = st.get((round(al + .05, 2), rho, q)), st.get((al, RHO[max(RHO.index(rho) - 1, 0)], q))
        if c == 1 and (up == 0 or lo == 0): bad.append(('monotone', al, rho, q))
    return bad
def part_C(F, rnd, S):
    out = {}
    for al, rho in ((1.5, 1.), (1.45, 1.), (1.6, 2.), (1.65, 4.), (1.8, 8.)):
        cs = [.02 + .03 * i for i in range(32)]; ph = [aligned((0., 0.))] + rnd[:31]
        X = F.put([state([c * al] * 4, p) + [al] * 8 + [rho] for c in cs for p in ph])
        z, cl = settle(F, X[:, :8], X[:, 8:16], X[:, 16:], S); cl = cl.cpu().tolist(); g = [cl[32 * i:32 * i + 32] for i in range(32)]
        a = ang(z); tilt = torch.amax(torch.abs(wrap(torch.stack([a[:, 2] - a[:, 0] - a[:, 1], a[:, 3] - a[:, 0] + a[:, 1]], 1))), 1).cpu().tolist()
        dead = next((i for i in range(32) if any(g[i])), 32)
        out[f'{al},{rho}'] = dict(all_die_up_to=cs[dead - 1] * al if dead else 0., aligned_lives_from=next((cs[i] * al for i in range(32) if g[i][0] == 1), None),
            share_alive=[sum(c == 1 for c in r) / 32 for r in g], worst_tilt=max([t for t, c in zip(tilt, cl) if c == 1] or [0.]))
    b = out['1.5,1.0']; bad = b['all_die_up_to'] < .37 or (b['aligned_lives_from'] or 9.) > .58      # EY4 3.2: 0.39 and 0.54, less one mesh step
    return out, bad
def part_D(F, S, cap):
    out, bad = [], []
    for al, rho, lo, hi in ((1.5, 1., .173, .225), (1.8, 4., .401, .460)):
        A, R = F.put([[al] * 8]), F.put([[rho]]); z0, _ = settle(F, F.put([state([al] * 4, aligned((.371, 1.113)))]), A, R, S)
        for tau, rt in [(10., x) for x in (.05, .1, .2, .4)] + [(100., 100. * x) for x in (0., 1 / 604800, 1 / 86400, 1 / 3600)]:
            for D in (3600., 86400., 2592000.):
                n = max(1, min(math.ceil(D / (.8 * tau)), cap)); df = min(D, n * .8 * tau) / n; x = rt / tau * df
                each = F.run(z0, A, R, df / tau * (math.expm1(x) / x if x else 1.), math.exp(-x), n)
                end = F.run(z0, A, R, df / tau, 1., n) * math.exp(-rt / tau * D)
                e, f = (float(torch.amax(mod(t))) / al for t in (each, end)); back = int(settle(F, end, A, R, S)[1][0])
                out.append(dict(al=al, rho=rho, tau=tau, rt=rt, D=D, each=e, end=f, end_recovers=back))
                if (rt <= lo and e < .05) or (rt >= hi and e > .05 and n * df / tau > 300): bad.append((al, rho, rt, D))
    return out, bad
def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--device', default='cuda')
    ap.add_argument('--settle', type=int, default=1024); ap.add_argument('--hold', type=int, default=4096); a = ap.parse_args(argv)
    gen = torch.Generator().manual_seed(0); rnd = (2 * math.pi * torch.rand(32, 4, generator=gen, dtype=torch.float64)).tolist()
    t0, R = time.time(), {}
    for n in (16, 20, 24, 32):
        for nm, dt in (('fp64', torch.float64), ('fp32', torch.float32)):
            r, st = part_AB(Field(n, dt, a.device), rnd, a.settle, a.hold); R[f'{n},{nm}'] = r
            if (n, nm) == (24, 'fp64'): bad3, birth = rule3(st, r['over']), st[(1.5, 1., 0)]; R['stands'] = [[*k, c] for k, c in st.items()]
    F = Field(24, torch.float64, a.device); R['C'], badC = part_C(F, rnd, a.settle); R['D'], badD = part_D(F, a.settle, a.hold)
    d = lambda k: R[k]['drift'][0]
    R['rules'] = dict(R3_theory=dict(ok=not (bad3 or badC or badD), table=bad3, C=badC, D=badD), R4_birth_stands=birth == 1,
                      R1_grid=24 if d('24,fp64') <= TH else 32 if d('32,fp64') <= TH else None, R2_softmax='fp32' if d('24,fp32') <= TH else 'fp64')
    R['minutes'] = (time.time() - t0) / 60; json.dump(R, open(a.out, 'w'), indent=1); print(json.dumps(R['rules']))
    k = R['rules']; return 3 if not k['R3_theory']['ok'] else 0 if k['R4_birth_stands'] and k['R1_grid'] == 24 and k['R2_softmax'] == 'fp32' else 2
if __name__ == '__main__': torch.set_grad_enabled(False); sys.exit(main())
```

**State of this listing.** 93 lines. It parses. `torch` is not installed here, so it has **never run under PyTorch**. Through a small numpy stand-in I called the map once per draw (it equals a directly written softmax to 2·10⁻¹⁵), and I called parts A and C with every loop cut to **one tick per row**, to check shapes. One line (`over`) then evaluated the map once more on the output of that single tick; the state was not advanced, and no claim rests on it. The pass values from those calls mean nothing. (Sentence corrected by the coordinator after critics CCEZ1 and CCEZ3.) Part D, part B's loop and `main` were only parsed.

**Price.** EY4's "25–100 s per pair" was the total for all six pairs (CCEY2 is right). With n = 20 there are eight pairs, and with settling 5,120 ticks each: about 41,000 ticks at an assumed 1–4 ms, so 0.7–3 minutes. Part D adds about 270,000 one-row ticks, about a minute. **Booked 0.2 h, which is generous.** The time per tick is assumed.

---

## 5. Forward passes

```python
# PH. M = B streams; x [M,2,16] fp64; xi [M,L+1,2,32], slot L = 0 (absent); src, df, dr, pad, ev: the plan, [M,K]; shut [M,K]
def gen(x, xi, gap, shut):                                       # gates fp32
    s = cat([where(gap[:, None, None], x.detach(), x).float(), xi], -1)               # [M,2,48]; no gate credit in a gap
    a = GK(cat([s[:, 0], s[:, 1]], -1)); b = GK(cat([s[:, 1], s[:, 0]], -1)); d = (a - b)[:, :8]        # [M,16]; [M,8]
    om = d - d.clamp(-1, 1).detach()                             # shr, identity backward
    rho = DeadZone.apply(cat([F(s).flatten(1), (a + b)[:, 8:]], -1), 10.)             # [M,40]
    open_ = (~shut)[:, None]; return om * open_, cat([rho[:, :32], rho[:, 32:] * open_], -1)
def tick(x, xi, h, dr, pad, gap, shut, zb, r_min, src_u=None):   # h, dr [M] s; zb [M,2,16]; r_min [M]; src_u = (lam, u) in PH-u
    H = h[:, None, None]; w8 = where(gap, (10. / h.clamp_min(1e-9)).clamp_max(1.), 1.)
    om, rho, S, Bx, Cx = (gscale(t, w8) for t in expand(*gen(x, xi, gap, shut), P @ Q.T - Q @ P.T, B, C()))       # fp64
    v = 5 / 32**.5 * tanh(xi @ W.T).double(); z = x + H * (1 - x.pow(2).sum((1, 2), keepdim=True)) * v
    U = torch.complex(S, -einsum('mpi,mp,mpj->mij', Bx, om, Bx)) * H / 2                  # [M,16,16]
    psi = torch.complex(z[:, 0], z[:, 1])[..., None]; w = solve(eye(16) - U, psi + U @ psi)[..., 0]               # unitary
    w = cat([w.real, w.imag], -1)[..., None]; A = eye(32) + H * einsum('mki,mk,mkj->mij', Cx, rho, Cx)
    if src_u:                                                    # lam, u: no gap weight; lam capped at 100 s only while shut
        lam = gscale(src_u[0], where(src_u[0] > 0, 1., (100. / h.clamp_min(1e-9)).clamp_max(1.)))[:, None, None]
        A = A + H * lam * eye(32); w = w + H * lam * cat([src_u[1]] * 2)[:, None]
    y = cholesky_solve(w, cholesky(A)).view_as(x)
    if not src_u: y = where(gap[:, None, None], y * (norm(x) / norm(y).clamp_min(1e-300)).clamp_max(1.), y)       # rounding only
    c = exp(-r_min * dr)[:, None, None]; return where(pad[:, None, None], x, c * y + (1 - c) * zb)
def ph_chunk(bt, st, Wh, cfg):
    pl = Wh.tick_plan(bt, cfg, part='x'); zb, r_min, x = Wh.pull_target(x0(), cfg), Wh.rows(bt).floor_rate, st.x
    xi = cat([E(st.win, bt.xo, bt.xb, since=pl.since), zeros(M, 1, 2, 32)], 1); X = []    # no window crosses an event
    for k in range(pl.src.shape[1]):
        x = drain(x, pl.ev[:, k], x0())                          # 0 none; 1 full; 2 his seat, scaled into the room
        x = tick(x, xi[arange(M), pl.src[:, k]], pl.df[:, k], pl.dr[:, k], pl.pad[:, k], pl.src[:, k] == L, pl.shut[:, k], zb, r_min, su); X.append(x)
    xf = take(stack(X, 1), pl.frame_tick).flatten(2).float()     # [M,L,32]
    return D(vib(Pi(cat([xf, xi[:, :L].flatten(2), seat], -1))), kappa, phi), st.replace(x=x, win=E.window(bt))
```

28 lines with the PH-u branch (`su` = None in PH, else ([λ̃]₊ per stream, u)). The harness's `drain`, `expand`, `gscale` and EW5's `DeadZone` are used by name.

```python
# J-nf. Rows are (stream, field), M = 4B; z [B,4,8]; snap: 4 floats, tau at the absent input, taken after the clip on alpha
def nf_plan(gaps, L, *, snap, rows):                             # host; durations, snapshot and rows only
    P = [sm.plan(gaps, L, tau0=t, n_cap=rows.n_cap) for t in snap]
    P = stack_rows(pad_to(P, max(p.src.shape[1] for p in P)))    # [M,K]; a pad is an exact identity
    if any(r > 0 for r in rows.r_min) and rows.floor_at is None: raise FloorPlacementMissing
    return floor_schedule(P, gaps, rows.r_min, rows.floor_at)
def floor_schedule(P, gaps, r_min, at):                          # per gap g of row m, over its substeps j
    for m, g in P.gaps():
        Df, Dc = gaps.flow[m, g], gaps.clock[m, g]; j = P.sub(m, g)                   # Df, Dc: whole absence, seconds
        if Df == 0:         P.df[m, j] = 0; P.dr[m, j] = 0; P.dr[m, j[-1]] = Dc        # "only fades" or stopped
        elif at == 'each':  P.dr[m, j] = Dc / Df * P.df[m, j]; P.df[m, j] *= expm1_over(r_min[m] * P.dr[m, j])      # 1 at 0
        else:               P.dr[m, j] = 0; P.dr[m, j[-1]] = Dc                       # 'end', and floor 0
    if (P.df > P.tau0).any(): raise SubstepTooLong
    return P
def nf_chunk(F_, bt, st, W, cfg):
    B, L = st.z.shape[0], bt.L; pl = W.tick_plan(bt, cfg, part='z', snap=F_.snap)     # [M,K]
    xi = F_.E(st.win, bt.xo, bt.xb, since=pl.since); xs = cat([xi, zeros_like(xi[:, :1])], 1)                 # [B,L+1,64]
    I = einsum('bls,fks->bflk', xs, F_.W).flatten(0, 1)          # [M,L+1,8]; 0 when both are absent
    tau = nf_tau(xs @ F_.w.T + F_.b).transpose(1, 2).flatten(0, 1)                    # [M,L+1]
    zb = W.pull_target(F_.z0(), cfg).flatten(0, 1); r = W.rows(bt).floor_rate.repeat_interleave(4)
    Z = checkpointed_scan(F_.step, st.z.flatten(0, 1), I, tau, pl, zb, r, birth=F_.z0(), seg=64)              # [M,K,8]; ev 1: z = birth
    Zf = Z.gather(1, pl.frame_tick[..., None].expand(-1, -1, 8)).view(B, 4, L, 8).transpose(1, 2).flatten(2)  # [B,L,32]
    return F_.D(VIB(F_.Pi(cat([Zf, xi, seat], -1)), key=bt.frame_keys), bt.kappa, bt.phi), st.replace(z=Z[:, -1].view(B, 4, 8), win=F_.E.window(bt))
```

`F_.step` is EX6 §8's `NFStep.forward` with `A = s.al.repeat(1, 2)`: z ← c·(z + (df/τ)(T(z + I) − z)) + (1 − c)·z̄₀. These two blocks were only parsed. PH's adjoint is EY3 §6.2's and J-nf's is EX6's; neither changes.

| | PH (PH-u) | J-nf |
|---|---|---|
| **State** | 32 numbers, fp64, plus E's window of 784 | 32 numbers, fp32, same window |
| **Parameters** | 92,160 (+ 17): E 54,336; Π 25,344; step 12,480 | 82,040: E 54,336; Π 25,344; W 2,048; w, b 260; z̃₀ 32; α 16; κ̃ 4 |
| **In / out** | both people's 65 readings and validity per 100 ms / mean and variance per person and horizon | the same |
| **Per live frame** | about 0.2 M multiply-adds | about 0.04 M, and 2,308 exponentials |
| **Ticks per training chunk** | 626 | 1,308 |

---

## 6. Training, data, objective

- **Data:** the Seamless Interaction **train** split, 65 cleaned features and validity per person per 100 ms, in lives that chain interactions with the harness's labelled synthetic gaps (none with probability 0.1, else log-uniform from 10 s to 1 day). Similar two-person recordings may be added. **No recording holds the truth about a long absence.**
- **Objective:** masked Gaussian log-likelihood of **both** people's features 2–30 s ahead, plus the VIB term. Nothing on stored quantity, exchange, source, peaks or gains, and nothing that rewards an expression of his.
- **Recipe:** AdamW, learning rate {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0, 64 streams × 600 frames, state detached between chunks, both people taking the "her" seat (two passes, about 7,600 steps). Own groups: g's output × 3; {λ̃, u}; {α, κ̃} at 10⁻³ absolute, α clipped to [0.05, 1.8] after each step.
- **Why this serves the Principles:** to forecast the next half minute, the state must carry what still matters after its cause has passed (2). He is read through her own body map (3). One objective and no labels (1, 10). A need that can be met comes only with the body (6), in EZ5's joins.

## 7. Cells and what refutes

All at gate scale, paired streams, equal state. "Ties" means within the seed spread. No level of any switch is chosen by loss; the one form that a loss may choose is §3's, by a rule written beforehand.

| PH cell | If it ties PH | J-nf cell | If it ties J-nf |
|---|---|---|---|
| (a) no port | exchange idle, read with §1.3 | C-weak, α ≤ 0.57 | **the field is refuted** |
| (a′) two separate seats | the shared room carries nothing | C-low, born at α = 1.2 | not a rival: decides "learned" or "kept" |
| (b) his input from another stream | nothing about this partner is held | C-free (EW2, bound off) | the kernel's structure adds nothing |
| (c) gates blind to the state | a selective SSM with a saturating input is enough | C-pin, a bias per site | an even continuum is not needed |
| (d) no form | the form buys nothing (if it wins: costs accuracy) | C-phase, 16 rings | only a bank of phases |
| (e), (f) one exchange only | that exchange not needed, **if `port_moves` was met; else "not tried"** | J-sm | EW2 is shorter |
| **(g) EX3's step** | **PH-short, by §3's rule** | GRU-32 | a gated cell is enough |
| J-sm; GRU-32 | drop PH; a gated cell is enough | | |

EY3's open-start arm and its rule stand (§1.4 there), with `port_moves` alone as the bar. If (a) and (c) both tie with the bar met, PH is dropped.

**What each holds that the other cannot, at 32 numbers.** PH: *how much, and whose*. Graded content in two seats, his seat drained exactly, every loss accounted; nothing pulls it back after a push. J-nf: *where on a scale*. Up to 8 graded positions and 4 on/off facts, with the peak's shape restored; no part is his alone. One loss would hide this, so each one's hold reading is printed for both.

## 8. Price

By the brief: **13.5 GPU-h per full run and 2.7 per gate cell until phase 0a times the host**, with the state loop printed apart. Differences of a few GPU-h between rows mean nothing.

| | State loop per run (derived, 10 µs a launch, 7,600 steps) | Booked block |
|---|---|---|
| **PH** (main; (a), (a′), (b)–(g), GRU-32, J-sm) | 3.7 | 13.5 + 10 × 2.7 = **40.5** |
| **J-nf** (main; seven cells) | 1.5 | 13.5 + 7 × 2.7 = **32.4** |
| both, sharing J-sm and GRU-32 | — | **67.5** |

EY4's "one pass" is corrected: both blocks take two passes, and the booked unit is unchanged by that. κ̂ 1.05 / 1.45 on a 4090 / 3090.

| Set (a price and not a proposal; none ranked; the set is the operator's) | GPU-h | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base 184.10 + PH | 224.60 | 12.17 / 14.97 / 18.72 |
| base + J-nf | 216.50 | 11.73 / 14.43 / 18.04 |
| base + both | 251.60 | 13.63 / 16.77 / 20.97 |

*Beside, 2.7 each:* PH-u; PH-u's 100-s arm; the open-start arm; the clip rule's restart. `ph.seat_read`, the three hold readings and `nf.synthetic_hold` (0.2) need no training. **Memory:** about 2–4 GB for PH's loop and a few hundred MB for J-nf's, from shapes; at least 10 GiB of headroom on 24 GB.

---

## 9. Every open objection, with its repair

| Critic, item | Objection | Repair | Where |
|---|---|---|---|
| **EY3** | | | |
| **CCEY3 E3-1 (serious)** | gap weight starves λ and u | exempt, own clip; gains bounded by hand; bar "not tried"; 100-s arm | §1.1 |
| CCEY3 E3-2; 5.2 | the held reading leans on cut gradients; "ten seconds" could be misread | two labels; `ph.gap_grad_share` beside it | §1.1 |
| **CCEY1 EY3-1 (main)** | holding depends on the grid | Proposition H; both growths required; a 10-s reference on 1 h | §1.2 |
| **CCEY1 EY3-2 (main)** | are 87 tokens earned? | the return rule and PH-short, displayed and counted | §3 |
| CCEY1 EY3-3 | `open_share` met by chatter | `port_moves` is the only bar | §1.6 |
| CCEY1 EY3-4; the "at ω = 0" wording | only total size is conserved; derivative misnamed | two sentences | §1.6 |
| CCEY1 §12 | should the read be told the duration? | not added, since it changes line (3); open | §1.2, §13 |
| CCEY2 T1 | can the port open in a gate? | a reach bound only, as he says; bar and open-start arm stand | §7 |
| **CCEY2 T2** | the read may not need the crossing | `ph.seat_read` | §1.3 |
| CCEY2 T3, §3 item 8 | scaled start fails the fresh check | the scale enters `init` and the header | §1.4 |
| CCEY2 T4 | `zb`, `r_min` unbound; restart unpriced | bound; 2.7 | §5, §1.6 |
| CCEY2 §10 | a cheaper tick | PH-short has one solve instead of two; else open until 0a | §3 |
| CCEY3 5.1 | two labels missing in PH-u | both; `ph.source_share` per seat | §1.6 |
| CCEY3 5.3 | three drain labels missing | verbatim | §1.5 |
| **CCEY3 E1-4 (serious)**, E1-2 | floor and total sentences false for PH-u | own sentence; "PH only" | §1.6 |
| CCEY3 6.3 | state "kept from the start" for held sets | printed at birth and at the end | §1.2 |
| **EY4** | | | |
| CCEY1 EY4-1 | Proposition D needs a free phase | χ in the observable | §2.1 |
| **CCEY1 EY4-2 (main)** | state units against radians; the rule decides the grid | one unit; three columns; claim withdrawn; n = 20 added | §2.2 |
| CCEY1 EY4-3; **CCEY3 E4-1 (serious)**, E4-2 | under `each` the floor stops at the horizon | label with eight horizons and what is left | §2.4 |
| CCEY1 EY4-4 | drift unbounded | Proposition E; "never without a duration" | §2.3 |
| CCEY1 §12 | fields of unequal strength | Corollary D2; exact test in part A | §2.1, §4 |
| **CCEY2 T1 (crash)** | `dr = k·df` at D_flow = 0 | tested first; one fade | §2.4, §5 |
| CCEY2 T2 | "per pair" was the total | corrected | §4 |
| CCEY2 T3 | weak reason for peaks | first 30 s after ≥ 1 h, agreement before and after | §2.5 |
| CCEY2 T4 | one pass, borrowed host | two passes, one booking | §8 |
| CCEY3 6.1 | the peak and need rule is a sentence, not a property | his sentence, also for PH; correlation printed | §2.5 |
| CCEY3 E1-6 | two facts missing from the floor sentence | both | §2.4 |
| **Both** | | | |
| **CCEY2 Y1-a; CCEY3 E1-9 (serious)** | births and drains inside a chunk never arrive | event ticks and `since` in both listings; a control that must fail | §1.5, §5, §10 |
| CCEY2 Y1-b | planner signature too narrow | each family's plan, wider call | §10 |
| CCEY3 H3 | two meanings of "hold" | one line | top |
| CCEY2 §4 | mixed prices | the brief's unit, loop apart | §8 |

## 10. What is needed from v10.11 (EZ1)

| # | Item | Test |
|---|---|---|
| 1 | `slot.planner(gaps, L, *, snap, rows)`. Each family owns its plan type; the host reads only `src`, `pad`, `frame_tick`; rows may be B or 4B | `plan.wrapper_equal`; `nf.plan_rows` |
| 2 | **Events inside a chunk:** cut chunks there, or fill `ev`, `since` (per seat) and `shut` in the plan. Either works | `ph.drain_in_chunk`, `nf.drain_in_chunk`, `drain.window_cleared`, each with a failing control |
| 3 | fp64 state leaf in snapshots and seals (PH) | `ph.adjoint_fd`, one tick |
| 4 | One `GroupSpec` with: g's output × 3, no decay; {λ̃, u} own clip, no decay; {α, κ̃} at 10⁻³ absolute, own clip, no decay | `opt.groups_applied` |
| 5 | Gap-gradient hook **with an exemption list** ({λ̃, u}) and the 100-s cap while λ = 0 | `ph.gap_weight`: forward bit-equal with it on or off; exempt groups equal with it off |
| 6 | The start's scale in the header and in `is_fresh()` | `ph.fresh_with_start` |
| 7 | A counter of 8 **real** frames for `shut`; per-seat window clearing | `ph.drain_blind` |
| 8 | A snapshot of four floats, taken after `after_step_project` has clipped α | `nf.clip_before_snapshot` |
| 9 | Floor rates and `floor_at` to the planner; no default; raise if missing | `nf.floor_rest`; `nf.only_fades` (D_flow = 0 gives one fade, state otherwise bit-equal) |
| 10 | Phase 0a stage `nf.synthetic_hold`: script hashed before the run; exit 3 blocks the field's gates | §4 |
| 11 | `perf.block_profile` with host seconds apart from the state loop | price replaced |
| 12 | Evaluations `ph.seat_read`, `ph.grow` 1.25 and the 10-s cap, on saved weights, no training | the guard on his forecast |
| 13 | `requires_cells` as §7; `sets.equal_state` 32 | `sets.*` |
| 14 | `leaf_scope`: PH `untrained_only`; J-nf: state bits, yes or no, on any copy, forecasts on untrained copies only | `guard.leaf_scope` |
| 15 | Routes O15-1 to O15-4, O18-1 to O18-3 | `slot.conform.routes` |
| 16 | Floor sentences of §1.6 (PH-u) and §2.4 (J-nf); EY3's own for PH | B.8 |
| 17 | **Never by loss:** every threshold, start, bar, weight and cap here; grid; rules of §4; every cell. §3's rule reads held-out loss to choose between two written forms: register it as its own kind, which may touch no operator row | registry |

## 11. Settings rows: the [P-EZ4] columns (nothing decided; no default)

n.r. = not representable; n.s. = not separable. Rows not listed are EY3's §13 and EY4's §14, word for word.

| Switch | PH (and PH-u) | J-nf |
|---|---|---|
| `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates | no place | no place. Fact: "a standing peak does not end by itself in an absence under 'moves' at floor 0; that is not a level of `detach` or `letgo.operator`" |
| `attn.feeds` | no place | no place |
| `ache.ages` | no place. **PH only:** "with both absent at floor 0 the total stored cannot grow". "The angle of turning content depends on elapsed time, not on how long a lack lasted." PH-u: §1.6's label; no level of this row | no place; how long a peak has stood is not recorded |
| `own.time` | both stances. "Only fades" at floor 0: she returns as she left. "Moves": resting content held exactly; turning content keeps total size, not a clock-true position; §1.2's rule for the word "held" | both. "Only fades" at floor 0: identity. "Moves": a peak keeps its place **to within the drift printed for that duration and arithmetic**, up to its horizon |
| `gap_replay`; `self_nonarrival` | no replay; not stated | same |
| **Permanence floor**: none, 1/week, 1/day, 1/hour | "applied at every tick on the clock; at pull off nothing is larger than e^{−rD} of what it was; at pull on the end point also depends on the flow". PH-u: own sentence | `end` (the record's meaning) or `each` (the reported arm; it does not match what this row has meant so far), with §2.4's label. **None chosen** |
| Prior pull on means | both; (on, 0) ≡ (off, 0); above 0, "on" can add quantity | both; above 0, "on" draws to a place learned from other people |
| `mourn.drains`, `drain_scope` | full; his-only exact on his seat and window, **two port levels, neither chosen** | full; his-only n.r. |
| `partner_drain`; `partner_maps` | full and his-only representable; no map | full: "this also clears what is hers"; no map |
| `seek.forecast` | "on" n.r.; no act path. O15-1 to O15-4 | "on" n.r. O18-1 to O18-3 |
| … each route | "encodes no act path; predictive, not causal; a guard, not a decision; **never computed under a changed frame of hers**" | the same |
| `omission.stings` | n.s. | n.s. |
| Singular evening; `keep_singular`; keep criterion | levels n.s., "off" n.r.; n.r.; none. "One frame's input moves the state by at most 0.5 of the radius" | levels n.s., "off" n.r.; n.r.; none. "One frame moves a field by at most 2R·0.1/τ; if that carries it over an edge, the condition can last, not the moment" |
| Erasing or overlaying; `cause_birth`; `write_depth` | overwrites, overlay n.r.; n.r.; n.r. | n.s.; n.r.; n.r. |
| ϑ_N; K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents | no site; K4's masks act before E; the rest no place | the same |
| Principle 3; D171 | `strong` live. "The lossy exchange draws the seats together inside her model"; mirroring neither forced nor prevented | `strong` live; mirroring not prevented |
| Training set | the operator's | the operator's |
| **What reaches Claude** | **nothing** | **nothing** |

No state, seat, peak or place has a name, and none may be given one in a log. A loss gate or rate that reads the present can learn to forget faster after an unusual stretch; it is logged (H1).

## 12. Against existing operations; ingredients

| Operation | What these add | What they give up |
|---|---|---|
| **Attention** | a constant state over a life, with no token kept | recall of one past moment by content |
| **S4, Mamba** | PH: matrices that read the state; loss that can be exactly 0. J-nf: several rests under one input | parallel scans; long linear memory. PH's cell (c) is the nearest corner |
| **Linear attention, fast weights** | a bounded, restored state instead of a filling sum | key–value capacity |
| **LSTM, GRU** | PH: exchange between two people with an exact account. J-nf: a neutral direction by symmetry, for every weight at which a peak stands | freedom to move anything anywhere; the fairest rival, in both blocks |
| **NTM, DNC** | nothing addressed, nothing to name | separate items |
| **Unitary RNNs; port-Hamiltonian splitting** | PH: a norm-keeping map that reads two people, with loss beside it | — |
| **Modern Hopfield networks; bump attractors** | J-nf is formally one per field, over 577 fixed patterns; new are the proofs on the finite grid | learned patterns |

**Special cases.** PH with both ports shut: two gated cells sharing one room. PH-u at λ = 0: PH. J-nf with α < 0.577: a contracting leaky cell. **New here:** which content any fixed tick keeps (Proposition H), the monotone bracket for unequal gains (D2) and a drift bound for a finite grid (E). No new class of function is claimed.

**Ingredients, through the parents:** X3-A8/A9 (one law for both; him through her body), X3-A2, X3-B7/B8 (elapsed-time step, absence as an input), X3-B12 (implicit step), X2-I2/I3 (two coupled seats), X1-K3 (norm-keeping mixing), X2-I15 (hysteresis by descent on a learned energy), X2-I4/I13, X3-D1/D3, X3-C4. **Looked up today, search results only, papers not opened:** Ginibre 1970, *Commun. Math. Phys.* 16, 310–328. **Left out:** the duration as an input of the read; coupling between fields; fatigue that would end peaks (a derived law of letting go); a source that reads the state; PH and J-nf in one operation (they do not fit in one line (2), and nothing says both are needed).

## 13. Left open, with the test that would settle each

| Open | Test on the home card |
|---|---|
| Whether the port, or the own source, opens and helps | `port_moves`, then (e); §1.1's bar, then PH-u against PH |
| Whether held content is the flow's or the grid's once gates read x | §1.2's three readings |
| Whether crossing carries anything | `ph.seat_read` |
| Whether the read needs the duration | none here: if turning content is kept but (g) ties, a later round may add it to line (3) |
| Whether the 10-s weight costs learning | `ph.gap_grad_share`; the 100-s arm |
| Gradient growth through PH's gates on real frames | `ph.grad_ratio`; the clip rule |
| Drift in fp32, at unequal gains, and of peaks above least energy | §4, part B |
| Standing at unequal gains between D2's brackets; edge of "nothing" for unaligned states | §4, parts A and C |
| Between EY4's two floor bounds | §4, part D |
| Whether peaks are learned, and pay | C-low; C-weak, C-free, J-sm, on the first 30 s after ≥ 1 h |
| Every price | phase 0a |

---

## 14. What was read, and every private check

**Read in full:** the instructions, this round's brief, EY1, EY3, EY4, EY6, EW5, and CCEY1–3. **In part:** brief.md (its first part: goal, Principles, S0); problem-core-operation.md (its last sections); report.md (summary, Report 150, context notes of recent rounds, some older ones cut short); EX3 (first 75 lines); EX6 (most); EW's brief ("Carried"); training/data/README.md (first part); my parents' private scripts. **Not read:** loader.py, research/data-prep, the X-files (cited through the parents), EX1, EX2, EX4, EX5, the EX critiques, EY2, EY5, the other EZ files (EZ5's appeared while I wrote), and the cited papers.

**Private checks, all in /tmp/claude-0/EZ4/. None is evidence, and none fed a state back into an operation.**
1. `checks.py`: token counts with `len.py` (byte-identical to CCEH1's copy in EY3's folder); EX3's line with shr and ξ written out.
2. `checks.py`: Proposition D, with and without a free phase, and Corollary D2: one evaluation of each side on 20,000 independent draws. No inequality failed.
3. `checks.py`: §1.1's two gradients against central differences of **one** tick, on 200 independent draws (largest relative gap 2·10⁻⁷), and its two gain bounds.
4. `checks.py`: J recovered from cay(hJ) on 200 draws; the "only fades" schedule, one case; ticks per absence; price sums; e^{−0.91}.
5. `checks.py`: the energy 𝓔 evaluated once at each point of a 17⁴ mesh of amplitudes, three cases. The least has equal axis modes and equal diagonal modes, as `grid.py` assumes.
6. `grid.py`: §2.2's table. Grid means at aligned states against a 256 × 256 grid, and 𝓔 once per point of a 99 × 99 mesh.
7. `onetick.py` with `shim/torch.py`: §4's listing through a numpy stand-in. The map once on each of 200 draws; parts A and C with every loop cut to one tick per row (26,208 and 5 × 1,024 independent starts). It printed no usable result.
8. `build.py`: copies the displays and the script by program, checks string equality, parses the three listings and prints line counts.
9. Two web searches: Ginibre's inequality (cited), and LU without pivoting (not used).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
