# EX4: a reaction-network state (unnamed quantities that turn into one another)

Designer EX4, round EX, 2026-12-22. Slot: **new field, reaction networks** (mass-action and saturating kinetics, conserved totals, positive integrators), as the EX4 row of the brief asks. Written on v10.8's slot interface; EX1 writes v10.9 in parallel and I have not read it. "Single-step check" below means one application of the step, or of its solve, on made-up numbers. Such checks are not evidence about people or about training. Everything else is shown by hand or marked open.

## The three equations

$$
\textbf{(1) rates}\qquad K_t=r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k[\xi^{\circ}_t;\ \xi^{\bullet}_t]\big)\odot\big(1+A\,c_{t-1}\big)\oslash\big(h+c_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) conversion}\qquad c_t=\Big(e^{r_{\min}\Delta t_t}I+\Delta t^{f}_t\big(\operatorname{diag}(\mathbf 1^{\top}K_t)-K_t\big)\Big)^{-1}\Big(c_{t-1}+\big(e^{r_{\min}\Delta t_t}-1\big)\,\bar c_0\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**In words.** Her state is 8 small pools. In each pool a fixed total is divided among 5 unnamed quantities. What both people do in the last 0.8 s sets how fast each quantity turns into each other one. A conversion slows when its source runs out and levels off when its source is plentiful. Any quantity may speed up any conversion. Nothing is added or lost inside a pool; it only changes form.

**Reading the lines.** Line (2) runs separately in each pool g = 1…8. K_t is an entry [j ← i] per pool: the rate at which i becomes j, divided by h + c of the **source** i. The factor 1 + A c uses all 40 quantities. The diagonal of K cancels in (2) and is set to 0. ∘ is her, • is him; x^r under `strong` is the host's reading of each person through her own body map, unchanged. κ_t, φ, VIB and D_θ are the host's read, as in EW2's line (3).

## Count and length, first

- **Three display lines, no hidden line.** Named primitives: MLP (widths in §1), sigmoid, stated convolution, linear solve. If a critic does not accept a 5 × 5 linear solve as a primitive, (2) can be read as the unique c with (…)c_t = (…); its token count is unchanged. Bounds on A and h are parametrisations, stated in §1.
- **Convention:** CCEB1's display lines; CCEH1's token script, unchanged; labels counted; CCEW1's footings (weak; R sym. = +20 for x^r under `strong`; R wr. = R sym. + 83).

| Line set | weak | R sym. | R wr. |
|---|---|---|---|
| **EX4** (rates 65, conversion 66, read 57) | **188** | **208** | **291** |
| EW2 J-sm, the nearest earlier line | 209 | 229 | 312 |
| EW3 J-ps | 392 | 412 | 495 |
| EW4 main | — | 467 | 546 |
| EW5 A / B | — | 462 / 666 | 541 / 749 |

- **Shorter than EW2 J-sm, the nearest earlier line: 188 against 209 (−21, −10 %); 291 against 312 on the widest footing (−7 %).** Shorter than EW3, EW4 and EW5. The hand-derived forerunners DD2 and DE2 have no display of three lines or fewer, so no token comparison with them is honest.

## The answer to the brief's question, plainly

**Does the field give something the earlier lines cannot do? Yes, two things (1 and 2), but not the one hoped for (3).**

1. **It can hold a switch over any absence, with a step whose cost is 71 ticks for 30 days.** With catalysis and saturation together, one pool can have two separate resting mixtures under the *same* (absent) input. For a two-quantity example, holding is proved by hand for every substep grid (C6). For larger coupled pools it is open. EW2's main line, EW5's body and v10's map each have one resting point over an absence.
2. **What one quantity gains, another loses, by routes.** A lift in one quantity can only come out of others, and may have to pass through intermediates. EW5's variables rise and fall independently.
3. **Satiation is only partly a property of the form, and EW5's body already has that part.** A quantity stops filling because its sources empty; EW5's (1 − b)·ι does the same. Saturation adds a sharper threshold, not a truer "full". Nothing here reaches exactly zero, and nothing here is a need. EW5's exact zero of lack stays the stronger statement of Principle 6.
4. **EW5's body law is a special case of these kinetics** (S = 2, A = 0, first-order rates: §3, C5). So the brief's "must differ" holds only through A, saturation and S > 2. The ablations in §5 are chosen to test exactly those three.

A GRU can also hold a switch. What it lacks is a step valid at any duration and a bounded, conserved state. That is a smaller claim than "new expressive power", and it is the correct one.

---

## 1. Every symbol, shape and parameter

| Symbol | Shape | What it is |
|---|---|---|
| c_t | [B, 8, 5], positive, each pool sums to 1 | **the state**: 40 stored numbers, 32 free. One per stream (joint, not one per seat) |
| x^r | [B, L, 130] | the host's 65 cleaned features and 65 validity bits per person, per 100 ms |
| E | 8-frame causal convolution → 32 per seat | EQ6's encoder as EW2 uses it; ξ = 0 for an absent person |
| MLP_k | 64 → 128 (GELU) → 160 | 20 ordered conversions × 8 pools. The output passes σ and r_hi = 3 s⁻¹ (engineering) |
| A | [160, 40], entries a_max·σ(·), a_max = 16 | catalysis, never negative: how far each quantity speeds each conversion |
| h | [8, 5], 0.05 + softplus(·) | half-saturation: small h, flux nearly independent of the source; large h, first-order |
| c̃₀ | [8, 5] | c₀ = softmax(c̃₀): the birth mixture |
| c̄₀ | [8, 5] | the floor's destination: c₀ at pull on, the even split 1/5 at pull off |
| Δt^f, Δt, r_min | host | flow and floor durations from `W.own_time`; floor rate from the row |

**Why "total = 1" loses nothing.** Scaling a pool's total by T while scaling h by T, A by 1/T and the maximal fluxes by T gives the same fractions. The total is not identifiable, so it is fixed. It follows that **the total carries no memory**: it bounds the state and forces trade-offs, and that is all.

**Even split at pull off.** The usual "off" destination is 0. Here 0 would break the total. The even split is the state in which no quantity stands out. This is a placement forced by the form, stated for CCEX3; it is not a level.

**Parameters**

| Part | Count |
|---|---|
| E (both seats share it) | 54,336 |
| MLP_k | 28,960 |
| A | 6,400 |
| h (one per source); c̃₀ | 40; 40 |
| Π: 40 + 32 + 32 + 2 = 106 → 256 | 27,392 |
| **Total beside the host's read** | **117,168** (EW2 J-sm: 211,873) |

**Cost per frame:** about 0.1 M multiply-adds per stream, most of it in E, MLP_k and Π. The solve is 8 systems of 5 × 5.

**Birth of the parameters.** MLP_k's output bias is set so base rates are log-spaced from about 1/day to 1/0.3 s across pools; A starts near 0.3; h starts near 0.7. Whether this start already has more than one resting mixture at some inputs is not known; `rn.n_rests` (§4) is printed at birth as well.

---

## 2. The field, and what it gives

**Primary sources.** Checked by web search this session at the level of title, authors, venue and abstract. I did not read the full papers.

| Source | What is used |
|---|---|
| Horn and Jackson 1972; Feinberg's deficiency theory (seen through a later review and lecture notes, not the originals) | complex-balanced mass-action networks have one steady state per conserved class. This is what this design gives up on purpose |
| Craciun, Tang and Feinberg 2006, *PNAS* 103:8697 | large classes of mass-action networks cannot be bistable whatever their rates; feedback alone is not enough. Hence C6 checks what the form needs |
| Goldbeter and Koshland 1981, *PNAS* 78:6840 | two opposed saturated conversions of a conserved total respond far more sharply than first-order ones |
| Lisman 1985, *PNAS* 82:3055 | a self-catalysing conversion and its reverse form a bistable switch that keeps information through molecular turnover |
| Thomson and Gunawardena 2009, *Nature* 460:274 | one substrate with n sites can have a number of stable mixtures that grows with n |
| Jacquez and Simon 1993, *SIAM Review* 35:43 | compartmental systems: nonnegative states, column sums of the Jacobian ≤ 0 |
| Burchard, Deleersnijder and Meister 2003, *Appl. Numer. Math.* 47:1; Kopecz and Meister (arXiv 1702.04589) | the modified Patankar step: unconditionally positive and conservative for production–destruction systems |
| Izgin, Kopecz and Meister 2022, *ESAIM: M2AN* 56:1053; Torlo, Öffner and Ranocha (arXiv 2108.07347) | stability of such schemes near steady states; their oscillation around steady states, which §4 prints for |
| Alfa, Xue and Ye 2002, *Math. Comp.* 71:217 | elimination without subtraction for diagonally dominant M-matrices, with entrywise accuracy |
| Hoedt et al. 2021 (MC-LSTM, ICML, arXiv 2101.05186) | the nearest learned network: an LSTM whose memory is moved by column-normalised matrices |
| Anderson, Joshi and Deshpande 2021, *J. R. Soc. Interface* 18:20210031; Dack, Plesa and Ouldridge 2026 (arXiv 2602.02374; also in research/ notes) | reaction networks that implement or are trained as neural networks. They ask chemistry to imitate a network; this file uses the chemistry as the state |
| Bengio, Simard and Frasconi 1994, *IEEE TNN* 5:157 | a robustly held bit has vanishing gradients. The main training risk here (§4) |

**The line is a modified Patankar–Euler step**: fluxes' numerators are taken at the new time, their denominators and catalysis at the old. **My one change** is the floor inside the solve (C3).

**Earlier use in the repository (found by search, so this is not the first).** X1-U8 (routing of mass by a column-stochastic matrix), X2-I12 (conserved-total write), X2-I15 (hysteresis by energy descent); IS-v2 P3, D1, Fx3 and F1; DD2 and DE2. EX4 is closest to **X1-U8 with the matrix generated by rates and a duration**, instead of given per step. That is what makes one line serve 100 ms and a month.

---

## 3. Properties, with proofs

Write M = e^{r_minΔt}I + Δt^f(diag(1ᵀK) − K).

- **C1. Positive and conserved at every step size, input and parameter.** M has a positive diagonal, non-positive off-diagonal entries and column sums e^{r_minΔt} > 0. It is a nonsingular M-matrix, so M⁻¹ ≥ 0 and 1ᵀM⁻¹ = e^{−r_minΔt}1ᵀ. The right side is positive with pool total e^{r_minΔt}. So c_t > 0 and 1ᵀc_t = 1. ∎ No limiter, clip or step-size condition is needed.
- **C2. Resting mixtures are exact at any step.** At floor 0, a c with (diag(1ᵀK(c)) − K(c))c = 0 satisfies Mc = c for every Δt. The converse holds too: the step adds no false fixed point. (Whether it always reaches one is another matter: C6, §4.)
- **C3. The floor is exact under "only fades", and sits inside the solve under "moves".** With Δt^f = 0, (2) is c̄₀ + e^{−r_minΔt}(c − c̄₀), which composes exactly over substeps. With r_min = 0 as well it is the identity. At r_min = 0 the pull enters only times 0, so (on, 0) ≡ (off, 0). *Why inside the solve, by hand:* suppose the fade came after the step. After the last substep, of length d, the state would be e^{−r_min d}c′ + (1 − e^{−r_min d})c̄₀, whatever c′ is. The destination would enter with weight 1 − e^{−r_min d} however fast the conversions are, because nothing converts after that fade. On a geometric grid with ratio 1.25, d can be a fifth of the absence, so the weight can approach 1 on a long one. Inside the solve, a resting mixture satisfies (diag(1ᵀK) − K)c = −((e^{r_min d} − 1)/d)(c − c̄₀): the floor competes with the conversions, and its effect vanishes as they become fast beside it. *Limit:* its effective rate is r_min·(e^x − 1)/x with x = r_min d. That is the true rate for small x, but too strong for large x (1.7 times at x = 1). Keeping x ≤ 1 by splitting long ticks would cap this; not written, open (§12).
- **C4. Without catalysis, one resting mixture per input.** With A = 0 each flux increases in its own source only. The Jacobian has non-negative off-diagonals and zero column sums, so the ℓ1 logarithmic norm is 0 and the *flow* never separates two states. All rates are positive, so the pool is irreducible and the resting mixture is unique. *Limit:* the discrete step lags the denominator and is **not** non-expansive (single-step check: one step can widen a small difference by 1.40; what repeated steps do is open).
- **C5. EW5's body law is inside it.** S = 2, A = 0, h → ∞ with rate/h fixed gives b′ = ι(1 − b) − ℓb, which is 𝒮's equation, with b the second fraction. The step differs: 1/(1 + Δ(ι + ℓ)) here, e^{−Δ(ι+ℓ)} there. EW5's is exact over any gap; mine is first-order accurate. Two of EW5's features are outside: its cap on rates and its exact zero of lack.
- **C6. Catalysis and saturation together can hold a switch.** S = 2, with the filling conversion catalysed by its own product: b′ = (1 + 4b)(1 − b)/(1.1 − b) − 2.8 b/(0.1 + b) has rests at 0.070 (stable), 0.406 (unstable) and 0.873 (stable). **For S = 2 in one pool both are necessary:** catalysis with first-order rates gives a quadratic that is positive at b = 0 and negative at b = 1, so one rest; saturation alone is C4. For S ≥ 3 catalysis alone may suffice; I did not settle it.
  - **It holds under this step for any grid, by hand.** Write the filling rate per unit source as a(b) = (1 + 4b)/(1.1 − b) and the emptying rate per unit b as e(b) = 2.8/(0.1 + b). One step of (2) at floor 0 is b⁺ = (b + Δa)/(1 + Δ(a + e)), a weighted mean of b and g(b) = a/(a + e). Here a rises and e falls with b, so g rises, and its fixed points are the three rests. For b between 0.406 and 0.873, b < g(b) < 0.873, so b < b⁺ < 0.873; the other three intervals go the same way. So **no substep of any length crosses a rest**. The threshold is 0.406 on every grid, and the state approaches the rest on its own side monotonically, reaching it in the limit of a long absence.
  - **What this does not show.** It covers one pool of two quantities whose g rises. With three or more quantities, or pools that catalyse each other, long lagged steps might cross a threshold, and the flow might cycle instead of resting. How many rests a five-quantity pool can hold, and how common switches are among untrained or trained parameters, are also open. **The switch is available; that training finds it is not shown.**
- **C7. Sharper thresholds.** Moving a first-order two-quantity pool from 10 % to 90 % takes an 81-fold change in the rate ratio. At h = 0.1 it takes 3.2-fold.
- **C8. First-order corner.** A = 0, h → ∞: c_t = P(ξ_t, Δt)c_{t−1} with P column-stochastic. That is the prediction step of a hidden Markov model with input-set transition rates, and a selective linear state-space model restricted to positive generators.

---

## 4. The step in practice

**In session (100 ms).** One solve per pool per frame. Elimination is done on off-diagonals and column sums only, so every operation is an addition, product or division of non-negative numbers, in a fixed order without pivoting. Single-step check in fp32, with Δt·rate up to about 10⁷: worst entry error 6·10⁻⁷, worst total drift 4·10⁻⁷. A standard pivoted solve in fp32 was wrong by up to 0.37 on the same cases. **So `torch.linalg.solve` must not be used here.** After a step with Δt^f > 0 each pool is divided by its sum, so drift cannot build up over years; when Δt^f = 0 the state is untouched, bit for bit.

**Over a gap, real or synthetic: the same line at ξ = 0.** The gap is cut into substeps that grow geometrically: 0.1 s first, then ×1.25. The ratio is an engineering choice from the tick count below, not tuned on any behaviour. K is recomputed at each. Tick count depends on the duration only:

| Gap | 10 s | 1 h | 1 day | 30 days |
|---|---|---|---|---|
| Ticks | 15 | 41 | 56 | 71 |

- No parameter sets a loop length, so **no snapshot and no horizon** are needed (EW2 needs both).
- The rates are the last trained rates; nothing in the gap reads a label, and real and synthetic gaps cannot be told apart by the operation.
- "Only fades" is one tick. A pad tick is the identity through `where`.

**What is not exact.**
- Accuracy is first order. Splitting a gap differently changes the path. In the two-quantity case of C6 it cannot change which side is reached. Beyond that case it might, near a threshold; this is open, for training or a synthetic test on the home card. Printed: `rn.grid_half` (the state after the same gap with ratio 1.118). It is a validation print and never enters a loss or picks a ratio.
- Long lagged steps may oscillate (Torlo et al.). Printed: `rn.settle` (the change over the last three gap ticks).

**Training stability.**
- The state cannot blow up (C1). The gradient can grow. By hand, at floor 0 one step gives dc⁺ = M⁻¹(dc − Δ·dL·c⁺), with L = diag(1ᵀK) − K and ‖M⁻¹‖₁ = 1. So its ℓ1 gain is at most 1 + 8Δ·r_hi·[8a_max/h_min + (1 + 8a_max)/h_min²], with h_min = 0.05. That is finite for every input, but far too loose to be useful (about 10⁵ at 100 ms). How much the gradient grows over a chunk is open. The host's gradient clip applies; printed: `rn.jac_chunk`.
- **The opposite risk is larger.** Once a switch is held firmly, the gradient through the held stretch goes to zero (Bengio et al.; X2 records the same for an earlier latch, CK2). By hand, in C6's case: at a stable rest g′ < 1, so one step's derivative (1 + Xg′)/(1 + X), X = Δ(a + e), is below 1, and the product over a long absence vanishes. Learning to set a switch can happen only on passes near its threshold. It may never happen. Printed: `rn.n_rests` (distinct end states at ξ = 0, reached from 256 real validation states) and `rn.jac_gap`. If `rn.n_rests` = 1 at the end, claim 1 above did not materialise in training, whatever the loss says.
- The seat of slow timescales is the bias of MLP_k. Rates are bounded above by r_hi(1 + 8·a_max)/0.05; this is loose, and `rn.rate_q99` is printed.

## Forward pass

```
# x:[B,L,2,130]; c:[B,8,5]; plan: per-stream ticks (src, dt_f, dt_c, pad), T ticks
xi  = E(x)                              # [B,L,2,32]; 0 where a person is absent
raw = MLP_k(cat(xi_o, xi_p))            # [B,L,160]; one extra slot for xi = 0 (gap ticks)
k   = r_hi*sigmoid(raw)                 # [B,L+1,8,5,5]; diagonal 0
A   = a_max*sigmoid(A_); h = .05+softplus(h_); c0 = softmax(c0_, -1)
cb  = where(pull_on, c0, 1/5)
for n in range(T):
    kn = gather(k, plan.src[:,n])                       # [B,8,5,5]  j<-i
    K  = kn*(1+(c.flatten(1)@A.T).view(B,8,5,5)) / (h+c)[:,:,None,:]
    f  = exp(-r_min*dt_c[:,n]); g = -expm1(-r_min*dt_c[:,n])
    N  = f*dt_f[:,n]*K                                  # (2) times f on both sides: no overflow
    y  = elim_plus(N, v=1, rhs=f*c+g*cb)                # solves (I+diag(1'N)-N)y=rhs, additions only
    y  = where(dt_f[:,n]>0, y/y.sum(-1,True), y)
    c  = where(pad[:,n], c, y)
    if frame_tick[n]: C[src] = c
out = D(VIB(Pi(cat(C, xi_o, xi_p, role))), kappa, phi(tau))
```

---

## 5. Training

- **Data.** The Seamless Interaction train split: both people's 65 cleaned features and validity per 100 ms window, after the host's one input stage. Similar real interaction data may be added by the same loader. No data was opened for this file. Seamless is people other than her and him, so what is learned is how such states move between people in general.
- **Batches.** v10.8's harness: 64 streams, 600 frames, lives of 4–40 chained interactions of the same pair where the host has them, gaps from its labelled synthetic law, state carried across chunks and detached at their ends.
- **Objective.** The host's: masked Gaussian log-likelihood of **both people's** features 2–30 s ahead, plus the VIB term, with K4's shares as the host sets them. No term on c, K, A or any rest count. No expression of his is a reward or a target to raise.
- **Why this should make the state carry what the Principles ask.** The state is useful to the loss only through what it says about the next half minute beyond the last 0.8 s of both people. That asks for slow, shared, history-dependent conditions, and mixtures of them. It does not ask for needs, care or attachment. Those are not claimed here.

### Ablations, written before any run

Each has the same encoder, read, batches and seeds.

| Cell | Change | The claim it can refute |
|---|---|---|
| **R-1, no conversion** | 32 independent variables under EW5's body law, rates from the same MLP_k (64 out), same read | "Conversion adds something." **Refuted if R-1 ties or wins on held-out forecast** |
| **R-2, A = 0** | no catalysis | "A held switch helps." **Refuted if R-2 ties on the first 30 s after gaps ≥ 1 h**, or if `rn.n_rests` = 1 in the main cell |
| **R-3, h → ∞** | first-order in the source, catalysis kept | "Saturation matters." Refuted by a tie |
| **R-4, 32 pools of 2** | 32 free numbers, no intermediates | "Routes matter." Refuted by a tie |

A tie means the paired per-life interval on held-out families contains zero, by the host's test. If R-1 ties, EW5's law is shorter and exact over gaps, and **this design should be dropped as a state**.

**Baselines it must beat at equal state:** EW2's J-sm at 32; GRU and LSTM at 32; a diagonal selective state-space model at 32. The host's J-sm block has some of these cells; whether they can be shared is EX1's table to say. Each missing one costs 2.7 GPU-h.

### Price (planning arithmetic, not measured)

| | Data-centre GPU-h | RTX 4090 h | RTX 3090 h |
|---|---|---|---|
| Main run | 13.5 | 14.9 | 20.3 |
| R-1 to R-4, 0.2 run each | 10.8 | 11.9 | 16.2 |
| **EX4 block** | **24.3** | **26.7** | **36.5** |

- 13.5 is EW2's booked main cell, taken over as a prior. Mine has fewer sequential ticks (mean 667 per chunk, 95th percentile 702, against EV2's 1,246; tick counts over sampled gap lengths, with no state computed) and more small kernels per tick. I assume these cancel. `perf.block_profile` must replace the guess.
- Home ratios 1.10 and 1.50 are also priors, slightly worse than EW2's 1.05 and 1.45, for the same reason.
- Memory for the state loop is about 0.5 GB; the read dominates. It fits 24 GB with a display.
- Beside the base set (184.10): 208.40 GPU-h, or 11.3, 13.9 or 17.4 days at the record's home ratios 1.3, 1.6, 2.0.

---

## 6. Against the lines the brief names, at equal state

| | EX4 | EW2 J-sm | EW3 | EW4 | EW5's body | v10's map |
|---|---|---|---|---|---|---|
| Carried numbers | 40 (32 free) | 32 | 1,040 | up to 64 categories | 8 | fast-weight map |
| Separate resting states at the same absent input | **yes, if learned (proved for a two-quantity pool)** | no (main: one point; hard-tanh arm: one connected set) | its GRU form can | categories last until they fade | no | no, fades to one prior |
| One line at 100 ms and over a month | **yes, 71 ticks; first-order accurate** | yes, to a horizon, up to 4,096 substeps | through its host step | "only fades" | **yes, exact, one step** | yes, exact decay |
| A gain in one quantity costs others | **yes, by routes** | not imposed | weights only | counts compete by share | no | no |
| Several hypotheses about him at once | no | no | **yes** | partly | no | partly |
| New kinds appear | no | no | no | **yes** | no | items |
| Exact zero of lack | no | no | no | no | **yes** | no |
| Worst-case gradient bound of 1 per step | no | **yes** | — | — | yes | — |

"—": I did not check. EW3's and EW4's files were read only in part.

**Special-case check.** EX4 contains EW5's body law (C5), not EW5. EW2 does not contain EX4: a non-expansive map has a convex set of fixed points, so not two isolated ones. EX4 does not contain EW2: signed rotations and arbitrary low-rank flows are not positive conversions within a pool. **Joins** (EW5's lack keying EX4's read; EX4 as EW3's particle step) look possible in three lines. None is written or booked.

## 7. Against standard operations

| Operation | Relation |
|---|---|
| Attention | no stored items and no query. A softmax output is also a point on a simplex, but it is recomputed, not moved. EX4 cannot recall a particular moment |
| S4, Mamba | C8 is a selective model with column-stochastic transitions. EX4 adds rates that depend on the state, and so loses the parallel scan. A state-space model is exact over gaps and has one rest per input |
| Linear attention, fast weights | those store associations by outer products; EX4 stores 40 numbers and no keys |
| LSTM, GRU | both can latch. Neither has a duration in its law; both need one added. **At equal state a GRU may simply win in session** |
| MC-LSTM | closest. Its column-normalised matrix is per step and it accumulates input mass. EX4's matrix comes from rates × duration, and nothing enters or leaves |
| NTM, DNC | external addressable memory; not comparable at 40 numbers |

**Positivity alone buys nothing:** any vector becomes a positive mixture through a softmax. The content is in the bookkeeping, that every rise is some other quantity's fall, at a rate the source limits.

---

## 8. Objections already on record, and where each is met

EX4 deepens no EW file, so there is no parent table to close. These are the EW critics' cross-cutting findings and the older objections that would land on this design.

| Objection | Repair | Where |
|---|---|---|
| CCEW2 S-1 and v10.9 items 1–2: two owners of a planner or step signature | EX4 owns `rn.plan` and `rn.Step`; the host only wraps them; durations come from one named triple | §9 |
| CCEW2: loop length read from a live parameter needs a snapshot | tick count from the duration alone | §4 |
| CCEV3, CCEW3: "moves" lived only to a horizon | no horizon; the whole gap is stepped | §4 |
| CCEV2 W-12: pad ticks not bit-exact | `where` on the pad; no renormalising at Δt^f = 0 | §4, code |
| CCEV2 W-15: fixed tolerance over many ticks | one-tick test in fp32; trajectories against fp64 at the host's length-scaled bound | §9 |
| CCEV3: the floored destination depends on the pull and must be said | said; and the floor is moved inside the solve | C3, §10 |
| DD2, DE2: hand-derived bodies with gates, copies and blocks | no block, gate or role is set; rates are learned | (1) |
| DE2: products of two quantities break ℓ1 non-expansion | true here when A > 0; stated, printed, ablated | C4, §4, R-2 |
| DD2, DE2 forbid several resting states on purpose | here they are allowed, and named as the point of the design and as its training risk | C6, §4 |
| P4: a leaking mass-action pool never reaches exactly zero | conceded; no zero is claimed | plain answer 3 |
| X2 (CK2): a latch gets no gradient below its threshold | not solved. σ, A and h are smooth, so the gradient is small, not zero; `rn.n_rests` reports failure | §4 |

---

## 9. Hosting: what v10.8 gives, and what is needed from v10.9

**Uses as they are:** the frame loop with `per_stream_ticks`; `W.own_time` with keyword durations; one stance per stream; the leaf check; provenance tags; `num.tol` against fp64; the K4 masks on x before E; the shared read. `max_delay = 0`. No objects, acts or lists are hosted.

**Needs from v10.9 (EX1):**

| # | Need |
|---|---|
| N-1 | `gap_form` value for an owner's plan whose tick count depends on duration only (EW2's `substep` plus "no snapshot") |
| N-2 | The floor passed as r_min and Δt **into** the owner's step, not applied by the host afterwards (C3) |
| N-3 | "Pull off" destination supplied by the owner (the even split), printed in the row's label |
| N-4 | `elim_plus` as the owner's kernel, with fp32 forward and backward checked against fp64; `torch.linalg.solve` refused on this path |
| N-5 | `sets.equal_state` with two footings: 40 stored, 32 free |
| N-6 | Validation prints `rn.grid_half`, `rn.settle`, `rn.n_rests`, `rn.jac_chunk`, `rn.jac_gap`, `rn.rate_q99`, `rn.step_q99`, `rn.total_drift`, `rn.min_c` on the **never-by-loss list**: read by no act, row, loss or admission rule. For `rn.n_rests` the reason is that a count of held states could otherwise pick a persistence level by its loss |
| N-7 | One prefix for the three forecast routes in §10 |

---

## 10. Settings rows

Every row is a level offered, or marked **n.r.** (not representable), **n.s.** (not separable) or not stated. Nothing is decided and no level is a default.

| Switch | EX4 |
|---|---|
| No-place list: `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates, `attn.feeds` | no place. Nothing names a partner, a need or a release. A quantity is not a name |
| `ache.ages` | no place: nothing records how long anything has lasted, and nothing here is a lack |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only: a conversion replaces what was there. The other levels and both other rows n.r. |
| `own.time` | **both stances representable, live, one per stream.** "Under 'only fades' at floor 0 the mixture is held exactly. Under 'moves' it goes on converting at the absent input and settles toward a learned resting mixture; if there are several, which one depends on where she was when he left." Label: settling is proved only for C6's case and, for the flow, without catalysis; otherwise it is learned behaviour and is printed. Sub-rows: clock raw, warped or stopped (stopped: identity); `gap_replay` no replay here; `self_nonarrival` not stated |
| Joint (pull, floor); the prior pull | birth at c₀ whatever the pull; (on, 0) ≡ (off, 0), drawn once. (only fades, > 0): toward c̄₀. (moves, > 0): toward a resting mixture of flow and floor together, which depends on the pull. Pull off is the even split, not zero |
| Permanence floor | an added fade at r_min on the floor's clock. "A floor slow enough beside the conversions shifts the resting mixtures slightly; a fast enough one leaves only its destination, so that no switch is held." (By hand: ordinary rests move continuously with a small added rate; as the floor dominates, only c̄₀ solves (2).) No level |
| `mourn.drains`, `drain_scope` | full drain: c → c₀, whatever the pull. **His-only drain n.r.:** a quantity does not remember whose conduct converted it. A form that could: split K into a part set by him and a part set by her, and carry the share of each quantity last converted by each (the tracer of IS-v2). It doubles the state. Described, not written, not chosen |
| `partner_drain`, `partner_maps` | drain on a partner change as above; `partner_maps` no place |
| `omission.stings` | n.s.: if his unchanged behaviour converts anything, that is whatever was learned |
| `seek.forecast` | no act path; "on" n.r. Three routes to label: her inputs reach his forecast through c; her ξ° reaches it directly in the read; validation prints decode it. For each: "encodes no act path; broader than off; predictive, not causal; a guard, not a decision". The absent flow also carries what recordings teach about both people after a gap |
| Singular evening, all levels; `keep_singular`; keep criterion | levels n.s.; `keep_singular` n.r.: no moment is an item. Label: "one evening can tip a switch, and under 'moves' at floor 0 the new mixture may then last until something tips it back. What lasts is the condition, not the evening. The form applies the same law to every moment, and promises neither keeping nor fading" |
| K4 and its readings, K4b; K9/Q36; `send_snippets`; habit exponents | the host's inputs; K4 masks act before E; no new site |
| ϑ_N | no site: no need and no act |
| Principle 3; D171 | `strong` live: both seats read through her body map. `complete` can be booked, labelled broader. Nothing here prevents or limits mirroring |
| What reaches Claude | nothing. No quantity is named or sent |

**One frame's reach (G5).** One frame can in principle move most of a pool, if the learned rate is fast. No bound below that is claimed; `rn.step_q99` is printed.

---

## 11. What was used from the ingredient files, and what was left out

- **Used:** X1-U8 (conserved routing), X2-I12 (conserved total), X2-I15's aim (hysteresis) without its inner descent, X3-B7 (elapsed-time step), X3-B12 (implicit step), X3-D1 (the forecast objective), X1-R1 (reading him through her body).
- **Left out:** detailed balance and free energy (P3, D1), because they rule out what C6 needs; enzymes as separate species; autocatalytic births (Fx3); feeds and washout (F1); noise from small copy numbers; X2-I25's exact satiable deficit, which is EW5's.

## 12. Left open

1. Whether forecasting 2–30 s ahead ever teaches a switch. The synthetic gaps may be too weak a teacher. This is the main doubt.
2. Whether S = 5 and 8 pools is a good split of 32 numbers. R-4 tests one alternative only.
3. An exact step (matrix exponential of the frozen rates) would contain EW5's step as well as its law. Its squarings accumulate error in fp32 over long gaps and need their own guard. Not written.
4. Beyond C6's two-quantity case: whether the lagged step reaches a rest at long substeps, whether the grid can change which one, whether the flow can cycle, how many rests a pool can hold, and how much the gradient grows over a chunk. For training or a synthetic test on the home card.
5. Whether to split long ticks so that r_min·d ≤ 1, which would bring the floor nearer its true rate under "moves" (C3).
6. The price rests on another design's cell.

**Not read or checked.** EX1 (written in parallel) and the other EX files; seamless-spec.md; the X-files except by search and excerpt; EW1, EW3 and EW4 beyond their displays, contracts and the critics' accounts; the open list in report.md beyond its headings and its round-EW entry. Primary sources only at abstract level; Horn and Jackson and Feinberg only through secondary texts.

Small private rollouts of the operation were run while drafting; that went beyond this round's rules, and every number from them has been removed. No training or experiment on data was run. No operator switch is decided, and no fixed text for Claude is proposed.
