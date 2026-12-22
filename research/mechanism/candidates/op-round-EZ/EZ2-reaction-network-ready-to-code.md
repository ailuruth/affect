# EZ2: the reaction network, ready to code: both thresholds, the balance they need, the missing gradient, and the full listing

Designer EZ2, round EZ, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EZ2 row of op-round-EZ/00-brief.md. Deepens EY2 (op-round-EY/EY2-reaction-network-trainable.md). Hosted as **[P-EZ2]** on v10.11, which EZ1 writes in parallel and I have not read. Private checks are listed at the end; none is evidence.

## Count and length, first

- **Three display lines per setting, each one assignment. Same length as the parent: 0 tokens added, 0 removed.** The displays are EY2's, copied by script. Everything new here is proof, code, a rule or a label.
- Convention: CCEH1's token script, labels counted, CCEW1's footings (R as a symbol = weak + 20; R written out = that + 83; a join's weak figure is its displayed count less 27).

| Setting | Lines | weak / R sym. / R written out | Against EY2 | State rules |
|---|---|---|---|---|
| **rn (main)** | 56 / 71 / 57 | **184 / 204 / 287** | **same** | 1 |
| **rn·𝒮 (with EW5's body, need on the read)** | 276 / 71 / 137 | **457 / 504 / 587** | **same** | 2 (c, b) |
| cell `free` (EX4's rates) | 65 / 71 / 57 | 193 / 213 / 296 | same | 1 |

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

**rn·𝒮, the join with the body.** Line (2) is the one above.

$$
\textbf{(1·𝒮) rates and body}\qquad \big(K_t,\ b_t\big)=\Big(r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k[\xi^{\circ}_t;\ \xi^{\bullet}_t]\big)\odot\big(1+A\,c_{t-1}\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]+\Pi_d\big(c_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**Cell `free`**, line (1); its lines (2) and (3) are main's:

$$
\textbf{(1) rates}\qquad K_t=r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k[\xi^{\circ}_t;\ \xi^{\bullet}_t]\big)\odot\big(1+A\,c_{t-1}\big)\oslash\big(h+c_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

**In words.** Her state is 8 small pools. In each, a fixed total is divided among 5 unnamed quantities standing in a row. What both people do in the last 0.8 s sets how fast each quantity turns into its neighbour. What she already holds can speed these conversions, only in a direction that agrees with itself. In the join, eight body numbers sit beside this, and what they lack tilts how the mixture is read.

**What this file found, in four lines.**
1. **EY2's sentence "unequal base rates raise the threshold" is wrong.** Speeds do not matter at all. What matters is the *balance* of up against down, and an imbalance can raise the threshold or lower it (§2).
2. **Balance is the harder condition.** At twice the threshold strength, a common imbalance of 14 % between up and down already removes the switch at the absent input (§2, T3).
3. **One pool alone was a factor of 23 away at EY2's birth, not 16.** A different birth brings it to 2.25 without a second condition at birth (§3).
4. The missing gradient to c̄₀ is one line, and is now in the listing and checked for one tick (§5).

---

## 1. Symbols, shapes, parameters

| Symbol | Shape | What it is |
|---|---|---|
| c_t | [B, 8, 5], positive, each pool sums to 1, fp64 | **the state**: 40 stored, 32 free; joint, not one per person |
| x^r | [B, L, d] per person, 100 ms; d = 130 (weak: 65 features, 65 validity bits) or 49 (strong: her body map's reading) | input |
| E | 8 frames × d → 128, GELU, → 32; one learned seat offset | ξ = 0 for an absent person; nothing is read across a gap, a birth or a full drain |
| MLP_k | 64 → 128 GELU → 64 | outputs 0–31: up, pool g, link j; 32–63: down. K_t holds them at neighbour entries, 0 elsewhere. r_hi = 3 s⁻¹ (engineering) |
| A | [64, 40] ≥ 0, ordered | from ã ∈ ℝ^{64×8×4}: increments softplus(ã), summed upward from quantity 1 in an upward row, downward from quantity 5 in a downward row. The far entry is 0, the near one is the **ramp end** |
| c̃₀; c̄₀ | [8, 5] | c₀ = softmax(c̃₀), birth and full drain whatever the pull; c̄₀ = c₀ at pull on, the even split 1/5 at pull off |
| Δt^f, Δt, r_min | host | flow and clock seconds of a tick; the floor's rate on it. At r_min = 0 the fraction in (2) is Δt^f |
| b; W_k; W_d; Π_d | 8; 40 × 64; 40 × 8; 256 × 40 | `BodyLaw`; the base key; `NeedPort(40, 1)`; the need's own path |

| Parameters | weak, d = 130 | strong, d = 49 |
|---|---|---|
| E | 137,280 | 54,336 |
| MLP_k; A; c̃₀; Π (106 → 256) | 16,576; 2,048; 40; 27,392 | same |
| **rn** | **183,336** | **100,392** |
| Body, W_k, W_d, Π_d | 82,144 | 82,144 |
| **rn·𝒮** | **265,480** | **182,536** |
| Host: code head 256 → 128; decoder 94 → 256 → 256 → 130 | 156,418 | same, on 65 targets |

**Correction.** EY2 printed 100,392 beside weak inputs. That figure is the strong setting's.

**Outputs:** mean and variance of both people's 65 features at any horizon of 2–30 s. **Cost per frame, live:** state 5 k multiply-adds, rates 16 k, Π 54 k for two seats, E ≈ 0.11 M (strong) or 0.27 M (weak); the body adds ≈ 0.09 M. A 30-day absence is 71 ticks.

---

## 2. What it takes to hold two conditions

EY2's P1–P4 stand and are not repeated: totals and positivity are kept, the floor's rate is exact, one tick keeps the order of any two pasts (under equal inputs, floor and pull target), and a mark is a mark on every grid. A state is a *lower mark* if the flow there points up every row, an *upper mark* if down. Everything above a lower mark stays above it, everything below an upper mark below it, for any tick length.

**Words used below.** S = 5 quantities. For a link, **tilt** h = log(up rate / down rate) before catalysis. For a row of A, **α** = the sum of its ramp ends over all eight pools. An *even ramp* rises in equal steps. **In balance** means: every tilt is 0 *and* the up row and the down row of each link have the same α (it may differ between links). T2, T3 and T5 assume even ramps and equal α within a link; a trained A need satisfy neither, so for trained values only `drift` (§6.6) decides. All statements are for one steady input; the prints use the absent input.

**T1. Speeds drop out.** With no floor, a rest of a chain has no net traffic on any link. So c_{j+1}/c_j = e^h (1 + A↑c)/(1 + A↓c): only the tilt and A enter. A pool that converts once a day and one that converts once a second have the same conditions; they differ in how fast they reach them. ∎

**T2. The threshold in balance, exactly.** Balance and even ramps.
- *Reduce to one number.* Take states with the same ratio ρ along every row, mean position x(ρ) ∈ (0, 1). Such a state is a lower mark when R = (1 + αx)/(1 + α(1 − x)) ≥ ρ on every row, an upper mark when ≤.
- *Solve.* R = ρ is, after dividing by (1 − ρ) and by ρ², with y = ρ + 1/ρ: **y² + (1 − 3α/4)y − (1 + α) = 0**. It has one positive root, and that root exceeds 2 exactly when α > 2.
- *So:* **if α > 2 on every row there are at least three rests, and two sets of pasts are held apart. If α ≤ 2 on every row there is exactly one**, for any speeds, and with any floor toward the even split. (For the second part: take the least ρ ≥ 1 whose state lies above the highest rest. If ρ > 1 they touch in some tail sum, where the flow of the ρ-state points strictly down and so must the rest's, but a rest has none.) ∎
- With eight equal ramps α = 8a, so a = 0.25. With one pool alone and no other coupling, a = 2. EY2 proved "at least above"; this adds "not below".

**T3. The threshold out of balance.** Let β\*(α) be the largest value of log R(ρ) − log ρ over ρ ≥ 1.
- Even ramps, equal α within each link. **If every tilt lies in [−β\*, β\*] and every link has at least this α, two sets are still held apart.** At the ρ that attains it, the state is a lower mark and its mirror an upper mark. ∎
- If all tilts are equal and beyond β\*, with the same α on every row, there is one rest: the window is exact for a common tilt.

| α | 2 | 2.5 | 3 | 4 | 6 | 8 | 16 |
|---|---|---|---|---|---|---|---|
| β\* | 0 | 0.024 | 0.058 | 0.128 | 0.244 | 0.332 | 0.546 |
| **largest safe up/down ratio** | 1.00 | 1.02 | 1.06 | **1.14** | 1.28 | 1.39 | 1.73 |
| share in the end quantity at the outer rest, tilt 0 | 0.20 | 0.47 | 0.57 | 0.68 | 0.79 | 0.84 | 0.92 |

- **Reading.** Just over the threshold the window is a few per cent wide. She is born exactly balanced at the absent input, and training is free to leave that balance. So strength alone does not make a switch: **the up and down rates, and the up and down couplings, must also stay close at the input that is to hold it** (or lean outward, T4). This is the main new doubt. It is measured (`rn.tilt`, `rn.window`), not assumed away.
- During interaction the tilts move at every frame. That is how an input tips a condition. The window concerns what is held once the input is gone.

**T4. An imbalance can also lower the threshold, but never below α = 2/3.**
- *Lowering* (even ramps, equal pools, equal α). Let the tilts push content outward from the middle, mirror-symmetric in each pool. If V is the variance of position (1 to 5) at the middle rest without catalysis, three rests exist once **α > 2/(V − 1)**. Balance gives V = 2 and α = 2. Tilts (−½, −½, ½, ½) give 1.27; (−2, −2, 2, 2) give 0.77. Tilts that gather content in the middle raise it: (¼, ¼, −¼, −¼) gives 2.86.
- *The floor under all of them.* On log-ratios the rest equation is a map with non-negative derivatives. Its row sum is Σ_g a_g·Var_g/4·[1/(1 + αx) + 1/(1 + α(1 − x))]; with Var ≤ 16x(1 − x) and all ramps even and equal it stays below 1 when α ≤ 2/(S − 2) = 2/3. The map then contracts, so **there is one rest at every input, whatever the tilts.** For ordered ramps of any shape the same argument, with each row bounded by α alone, gives α ≤ 2/(S − 1) = ½. ∎
- For pools of two quantities the bound is infinite: they never hold two conditions.

**T5. With a floor inside the solve, speed returns.** In balance, pull off, two sets are held if **r_min < k(α − 2)/6**, with k the slowest base rate of any link. (At ρ = 1 + ε the traffic up is k·ε(α/2 − 1)/5 and the floor's pull on that link is at most 3·r_min·ε/5.) Sufficient, not necessary: a slow pool may lose its condition while quick ones keep theirs.

**T6. Conditions come as a lattice (CCEY1).** Take two rests p, q and in every pool the larger of their tail sums. Where the larger one is p's, the neighbours hold at least what they hold in p, and the rates push at least as far up. So the flow there points up or not at all: a lower mark, with a rest above it. The mirror gives a rest below both. ∎
- **There is always a highest and a lowest condition. Three or more that exclude one another, with nothing above or below, cannot be held.** Example: "pool 1 up, 2 and 3 down" and its two rotations force a rest with all three up, or higher.
- What can be held: two opposites (turn one pool's row round); and many combinations when pools hold alone, always with an all-up and an all-down among them.

**T7. Two couplings for three quantities, named (CCEY1).** If only the end quantity acts (1 + a c₃ up, 1 + a c₁ down) the threshold is 3. With the even ramp (0, a/2, a) it is 6. EY2 used both without saying so.

**T8. The cycle of EY2's P6** is proved for a pool of three alone in its plane. That it survives inside a pool of five with other small rates is **not proved**; `rn.hold_synthetic` holds the case.

---

## 3. Both thresholds, and where she is born

| Question | Formula, S = 5 | EY2's birth: every ramp end 0.125 | **This file: own pool 1, others 1/28** |
|---|---|---|---|
| α at birth (threshold 2) | own + 7·other | 1.00 | **1.25** |
| All pools together | α > 2 | ×2 | ×1.6 |
| **One pool alone, others at their middle** | own > 2 + 7·other | 2.875: **×23** | 2.25: **×2.25** |
| One pool alone, others answering freely, near the middle | own > 2 + 9·other | 3.125 | 2.32 |
| One pool up while the others are fully down | by T3's function | 7.4: ×59 | 3.9: ×3.9 |
| Move of ã for "alone, others at middle" | | 3.50 | **0.98** |
| Move of ã for "all together" | | 0.71 | 0.55 |

- **EY2's ×16 leaves out the other pools.** Their own push adds the same amount to up and down, which dilutes one pool's voice.
- **What a gate can move:** in ã's group (rate ×10) a steady push gives at most 1.25 at the lower learning rate over 760 steps, 4.2 at the higher, and 6.3 / 21 over one pass. So under EY2's birth no gate at the lower rate could reach a pool holding alone. Under the new one it can. This says what is possible, not what the gradient will do.
- **Still one condition at birth, proved:** α = 1.25 ≤ 2 in exact balance (T2), at the absent input, any floor, any speeds. EY2's jitter on ã is dropped so that the proof applies as it stands; the rows differ through MLP_k. At other inputs one rest is *not* proved for either birth, since both have α > 2/3.
- **Why not nearer.** Optimiser noise alone moves an entry of ã by about 0.05–0.18 over a gate and 0.12–0.39 over a pass (standard deviation if steps had random signs). From α = 1.25 a drift past 2 needs a common move of 0.55 in ã; a birth much nearer to 2 would need less, and a condition that drifted in would look learned. `rn.a_walk` is printed beside these figures.
- **What this choice is.** A starting point for training, never changed by a loss. It favours pools that hold separately over one that all hold together. The parent's birth stays as a labelled arm, `rn.birth = even`, booked beside.

---

## 4. The prints and the rules, fixed before any run

`rests` and `alone` (§6.6) run line (2) at the absent input from the lowest and the highest possible state. By P4 every rest lies between the two ends.

**`rn.n_rests` has three outcomes, never two:** `one`; `at least two` (certified by two marks); **`not settled`**. The third is printed as itself. It supports no claim, and it is not reported as "one".

| At the end of the run | What is written |
|---|---|
| `one`, and α ≤ 2 on every row | "the strength needed in balance was not reached": **the switch claim is withdrawn, whatever the loss** |
| `one`, and α > 2 on every row | "strength was reached; balance or the ramps' shape was not" (T3): claim withdrawn. Tilts, α up and down, and window printed |
| `not settled` | "not known": no claim; the run is repeated once with four times the ticks, and the result stands |
| `at least two`, N2 (A = 0) ties | the switch was learned and does not help the forecast: claim refuted on this data |
| `at least two`, all absences end on one side | "available, unused": claim not supported |
| `at least two`, both sides used, N2 loses | the claim stands on this data |

- **`rn.alone`**, per pool: `alone`, `moves others`, `does not hold`, `not settled`. **The sentence "she can hold several separate conditions" needs two or more pools that read `alone`.** With at least two rests and no such pool the text is: "her pools tip together: one shared either/or".
- **`rn.side_kept`:** for each validation absence of an hour or more, the share of pools on the same side before and after. Beside it, N2's result on the first 30 s after those absences.
- Also printed: α, ramp ends own and other, tilts, β\*(α), at the absent input for each floor level of the record's list. None is read by a loss, a row, an act or an admission.

**Cells** (0.2 of a run each; same encoder, read, batches, seeds; paired per-life interval on held-out families). "Wins" means the 95 % interval of the paired difference excludes 0.

| Cell | Change | What it can refute |
|---|---|---|
| **N1 independent** | 32 variables under EW5's body law, rates from the same MLP_k | "Conversion within a fixed total adds something." On a tie or a loss with at least two rests, **the search spends no further slot on this state. The idea is parked, not closed; reopening it is the operator's** |
| **N2 no catalysis** | A = 0 | "A held condition helps", by the table above |
| **N3 `free`** | EX4's line (1), full 5 × 5 graph, saturation | "The order costs nothing", by the rule below |
| **J-sm and a GRU at 32** | equal state; the GRU is given the elapsed time | "This form is worth its trouble" |

**What follows if `free` wins** (CCEY3's serious point). Before reading, both models are evaluated a second time with every tick cut finer: ratio 1.118 over absences, and two ticks of 0.05 s per frame. No training.

| N3 | Consequence |
|---|---|
| loses or ties | the order stays |
| wins, and the win disappears on the finer grid | "the gain belongs to the grid". The order stays |
| **wins on both grids** | **The order is withdrawn as main, without exception.** P3, P4 and T2–T6 are withdrawn for whatever replaces it. `rn.n_rests` may not be printed for the replacement, because it rests on the order; a held set must then be shown at two tick ratios. **N3b** runs to find out what won |

**N3b `unordered`** is main with A free to be any non-negative [64, 40]: same display, same kernels, 2.7 GPU-h, booked beside and run only then.
- *N3b also beats main on both grids:* the order was the cost. N3b becomes main (still 184 tokens). The first explanation to test is T6: did it learn alternatives that exclude one another? Label: "may turn for ever; what it holds may depend on the grid".
- *N3b does not:* the full graph or saturation was the gain. `free` becomes main, 193 tokens, with the same label.
- Either way the claim "holds on every grid" leaves the record until something new is proved.

---

## 5. The gradient EY2 left out (CCEY2, serious for the pull row)

The right side of line (2) is f·c_{t−1} + (1 − f)·c̄₀. With λ the adjoint of one solve, the gradient to c_{t−1} has the term fλ, and **the gradient to c̄₀ is (1 − f)λ, summed over ticks.** EY2 returned only the first. At pull on, c̄₀ = softmax(c̃₀), so where a floor was set the place she is drawn to learned only from births.

- *Repair:* `tick_adjoint` returns lam·(1 − f); `Scan.backward` sums it over real ticks; `where(pull_on, c0, 0.2)` sends it to c̃₀ on pull-on streams only.
- *At floor 0* f = 1 and the term is exactly 0, so (on, 0) ≡ (off, 0) holds in the backward pass too.
- *Births and full drains inside a chunk* set c to c₀ before the tick. Their gradient goes to c₀ and nothing passes back beyond the event.
- *Checked:* one tick, 60 independent draws, all four gradients of the filed text against finite differences: largest gap 1·10⁻⁹.

The rest of EY2's §5 stands: the differences of the adjoint are solved for directly, and the loop runs in fp64. What no arithmetic repairs also stands: once a condition is firmly held, the end of an absence hardly depends on its start, so learning which side to take happens near a threshold.

---

## 6. The full listing

PyTorch. Together these files are the operation, its training and its certificates. `W.` marks what the host supplies (§9). Imports, and `no_grad` around the in-place initialisation, are left out. **Not executed:** there is no PyTorch here. §6.1's three functions were run for single ticks through a numpy stand-in; everything was parsed.

### 6.1 One tick and its adjoint

```python
# engine/rn/step.py: lines (1)-(2), their adjoint, the scan. fp64 throughout. Only + * / are used on rates.
def split(N): return N[:, :32].reshape(-1, 8, 4), N[:, 32:].reshape(-1, 8, 4)   # up[g,j]: j -> j+1; dn[g,j]: j+1 -> j
def chain_solve(up, dn, b, v):                          # y with (diag(v + out) - rates) y = b; rates >= 0, v > 0
    n = b.shape[-1]; up, dn, b, v = (list(t.unbind(-1)) for t in (up, dn, b, v)); D = [None] * n
    for j in range(n - 1, 0, -1):                       # remove quantity j: what reaches it leaves by v or goes back down
        D[j] = v[j] + dn[j-1]
        b[j-1] = b[j-1] + dn[j-1] / D[j] * b[j]; v[j-1] = v[j-1] + up[j-1] / D[j] * v[j]
    y = [b[0] / v[0]]
    for j in range(1, n): y.append((b[j] + up[j-1] * y[-1]) / D[j])
    return stack(y, -1)
def tick(c, pk, A, f, cb):                              # c, cb [B,8,5]; pk = phi*k [B,64]; A [64,40]; f [B]
    up, dn = split(pk * (1 + c.flatten(1) @ A.T)); f = f[:, None, None]             # line (1)
    return chain_solve(up, dn, f * c + (1 - f) * cb, ones_like(c))                  # line (2); pk = 0, f = 1 returns c bit for bit
def tick_adjoint(c, pk, A, f, y, g):                    # g = dl/dy -> dl/dc, dl/d(cb), dl/d(pk), and the row for A's product
    cat_ = 1 + c.flatten(1) @ A.T; up, dn = split(pk * cat_); f = f[:, None, None]
    v = ones_like(up); v[..., 0] += up[..., 0]; v[..., -1] += dn[..., -1]
    e = chain_solve(dn[..., :-1], up[..., 1:], g[..., 1:] - g[..., :-1], v)         # e_j = lam_{j+1} - lam_j, solved for directly
    lam = cat([g[..., :1] + up[..., :1] * e[..., :1], e], -1).cumsum(-1)            # [B,8,5]
    Nb = cat([(y[..., :-1] * e).flatten(1), (-y[..., 1:] * e).flatten(1)], -1)      # [B,64] dl/dN
    row = pk * Nb
    return lam * f + (row @ A).reshape(lam.shape), lam * (1 - f), cat_ * Nb, row
```

No subtraction touches a rate, and no pivot is needed. `torch.linalg.solve` is refused on this path. An identity tick returns c bit for bit, so "only fades" at floor 0 holds her exactly.

### 6.2 The scan

```python
class Scan(torch.autograd.Function):                    # K ticks; one launch loop forward, one backward
    @staticmethod
    def forward(ctx, c, pk, A, cb, c0, f, ev, pad):     # c, cb [B,8,5]; pk [B,K,64]; c0 [8,5]; f [B,K]; ev, pad [B,K] bool
        P, C = [], []
        for n in range(pk.shape[1]):
            c = where(ev[:, n, None, None], c0, c); P.append(c)                     # birth or full drain: lands before the tick
            c = tick(c, pk[:, n], A, f[:, n], cb); C.append(c)
        P, C = stack(P, 1), stack(C, 1); ctx.save_for_backward(P, C, pk, A, f, ev, pad); return C
    @staticmethod
    def backward(ctx, G):                               # G [B,K,8,5]: nonzero at frame ticks and at the carried end
        P, C, pk, A, f, ev, pad = ctx.saved_tensors; g = zeros_like(G[:, 0]); gcb, gc0, gp, R = zeros_like(g), zeros_like(P[0, 0]), [], []
        for n in reversed(range(pk.shape[1])):
            g = g + G[:, n]
            dc, dcb, dp, row = tick_adjoint(P[:, n], pk[:, n], A, f[:, n], C[:, n], g)
            q, e = pad[:, n, None, None], ev[:, n, None, None]
            dc = where(q, g, dc); gcb = gcb + where(q, 0., dcb)                     # the gradient EY2 left out
            gc0 = gc0 + where(e, dc, 0.).sum(0); g = where(e, 0., dc)               # nothing crosses a birth or a full drain
            gp.append(dp); R.append(row)
        gA = stack(R[::-1], 1).flatten(0, 1).T @ P.flatten(2).flatten(0, 1)         # one product, fixed order
        return g, stack(gp[::-1], 1), gA, gcb, gc0, None, None, None
```

`tick_adjoint`'s results on a padded tick are 0 for `pk` after the product with φ = 0, 0 for A because pk = 0, and masked for c.

### 6.3 Encoder, birth values, read

```python
# engine/rn/model.py
def inv_softplus(x): return x + log(-expm1(-x))
class RN(nn.Module):
    def __init__(s, d_in, body=False, birth=(1.0, 1 / 28)):                         # d_in 130 weak, 49 strong; birth: ramp ends (own, other)
        s.W1, s.W2, s.off = Parameter(randn(8, d_in, 128) / sqrt(8 * d_in)), Linear(128, 32), Parameter(zeros(32))     # E
        s.K1, s.K2 = Linear(64, 128), Linear(128, 64); zeros_(s.K1.bias)
        base = logspace(log10(1 / 86400), 0, 8)                                     # 1/day .. 1/s, one per pool (engineering)
        s.K2.bias.copy_(logit(base / 3.0).repeat_interleave(4).repeat(2))           # up = down in every pair at xi = 0
        own = eye(8).repeat_interleave(4, 0).repeat(2, 1)                           # [64,8]: the row's own pool
        s.a_ = Parameter(inv_softplus((own * birth[0] + (1 - own) * birth[1]) / 4)[..., None].repeat(1, 1, 4))         # [64,8,4], no jitter
        s.c0_ = Parameter(zeros(8, 5)); s.Pi = Linear(106, 256); s.Pi.weight[:, :40] *= 10
        s.code, s.dec = Linear(256, 128), MLP(94, 256, 256, 130, act=GELU)          # the host's VIB and D_theta (its text governs)
        if body: s.body, s.port, s.Wk, s.Pi_d = BodyLaw(260), NeedPort(40, 1), Linear(64, 40, bias=False), Linear(40, 256, bias=False)
    def A(s):                                                                       # [64,40], ordered
        r = cat([zeros(64, 8, 1), softplus(s.a_.double()).cumsum(-1)], -1)          # 0 at one end, rising along the row
        return cat([r[:32], r[32:].flip(-1)], 0).flatten(1)                         # upward rows from quantity 1, downward rows from 5
    def E(s, win, x, pres, clear):                                                  # win [B,7,2,d], x [B,L,2,d], pres [B,L,2], clear [B,L]
        L = x.shape[1]; xs = cat([win, x], 1); seg = clear.long().cumsum(1); sg = cat([zeros_like(seg[:, :7]), seg], 1)
        w = xs.unfold(1, 8, 1) * (sg.unfold(1, 8, 1) == seg[..., None])[:, :, None, None]         # [B,L,2,d,8]: nothing from before a clear
        xi = s.W2(gelu(einsum('blrdt,tdo->blro', w, s.W1))) + s.off * tensor([0., 1.])[:, None]   # [B,L,2,32]
        return xi * pres[..., None], xs[:, L:] * (sg[:, L:] == seg[:, -1:])[..., None, None]      # xi = 0 for an absent person; next window
    def decode(s, z, kappa, tau, phi):                                              # z [B,L,2,64], kappa [B,L,14], tau [B,L,H] s, phi: 16 features
        o = lambda v: v[..., None, :].expand(-1, -1, 2, tau.shape[-1], -1)          # -> [B,L,2,H,*]
        q = cat([o(z), o(kappa[:, :, None]), phi(tau)[:, :, None].expand(-1, -1, 2, -1, -1)], -1)
        return s.dec(q).chunk(2, -1)                                                # mean and log-variance, [B,L,2,H,65] each
```

- With K1's bias 0 the rates at ξ = 0 are K2's bias alone, equal up and down: exact balance at birth.
- The GELU after Π follows from the alive bar's word "pre-activation"; I found no file that writes it. The widths of the code head and decoder are EB6's (64-number code, 14 known inputs, 16 horizon features, two layers of 256), with 65 targets per seat. **If the host's text differs, the host's wins.**

### 6.4 The tick plan

```python
def rn_plan(gaps, events, real, L, r, floor_at, ratio=1.25, first=0.1):                   # host, from durations only; per stream s:
    out = []                                                                        # gaps[s] {t: (D_clock, D_flow)}; events[s] {t}; r[s] in 1/s
    for s in range(len(gaps)):
        if r[s] > 0 and floor_at not in ('solve', 'end'): raise ValueError('rn.floor_at not given')
        phi = lambda d, q: -expm1(-q * d) / q if q > 0 else d                       # line (2)'s fraction: flow seconds
        T, first_tick = [], []
        for t in range(L):
            k0 = len(T)
            if t in gaps[s]:
                Dc, Df = gaps[s][t]; q = r[s] if floor_at == 'solve' else 0.; a = Dc / Df if Df > 0 else 0.     # a: clock seconds per flow second
                if Df > 0:
                    n = max(1, ceil(log1p((ratio - 1) * Df / first) / log(ratio) - 1e-9)); w = [first * ratio ** i for i in range(n - 1)]
                    for d in w + [Df - sum(w)]: T.append([L, phi(d, q), exp(-q * a * d), False])
                    if floor_at == 'end' and r[s] > 0: T.append([L, 0., exp(-r[s] * Dc), False])
                else: T.append([L, 0., exp(-r[s] * Dc), False])                     # "only fades", or a stopped clock (Dc = 0: identity)
            T.append([t, phi(0.1, r[s]), exp(-0.1 * r[s]), False] if real[s][t] else [L, 0., 1., False])       # a lived frame: always 0.1 s
            first_tick.append(len(T) - 1)                                           # a padded frame: identity
            if t in events[s]: T[k0][3] = True                                      # the event lands before the absence and the frame
        out.append((T, first_tick))
    K = max(len(T) for T, _ in out); pad = [[L, 0., 1., False]]
    rows = [T + pad * (K - len(T)) for T, _ in out]
    src, ph, f, ev = (tensor([[q[i] for q in R] for R in rows]) for i in range(4))
    return Plan(src, ph.double(), f.double(), ev, pad=arange(K) >= tensor([[len(T)] for T, _ in out]), frame_tick=tensor([x for _, x in out]))
```

The plan follows line (2) literally: flow seconds in the fraction, clock seconds in the fade. **P4's "on every grid" and T5 under `solve` need the two to agree on ticks that flow** (EY2's scope). If the host warps one and not the other, with a floor above 0, a mark may depend on the grid; at floor 0 and under `end` nothing changes. With a flow of 0 the fade is one tick with φ = 0.

| Absence | 10 s | 1 h | 1 day | 30 days |
|---|---|---|---|---|
| Ticks (`end` with a floor adds one) | 15 | 41 | 56 | 71 |

If v10.11 cuts chunks at events instead of passing them, `ev` is set only on a chunk's first tick and nothing else changes.

### 6.5 The chunk, the loss and one training step

The forward pass (20 lines):

```python
def rn_chunk(F, bt, st, W, cfg):                        # B = 64, L = 600; st.c [B,8,5] fp64, detached between chunks
    B, L = bt.x.shape[:2]; u = W.rows(bt); A, c0 = F.A(), softmax(F.c0_.double(), -1)
    xi, win = F.E(st.win, bt.x, bt.present, bt.is_gap | bt.event); xi2 = xi.flatten(2)              # [B,L,64]
    pl = W.tick_plan(bt, cfg, part='c')                 # -> rn_plan: src, phi, f, ev, pad [B,K]; frame_tick [B,L]
    k = 3.0 * sigmoid(F.K2(gelu(F.K1(cat([xi2, zeros_like(xi2[:, :1])], 1)))))                      # [B,L+1,64]; slot L = the absent input
    ks = where((pl.src == L)[..., None], k[:, L:], k.gather(1, pl.src.clamp(max=L-1)[..., None].expand(-1, -1, 64)))
    cb = where(u.pull_on[:, None, None], c0, 0.2)       # [B,8,5]: autograd carries gcb into c0_ on pull-on streams only
    C = Scan.apply(st.c, pl.phi[..., None] * ks.double(), A, cb, c0, pl.f, pl.ev, pl.pad)           # [B,K,8,5]
    c = C.gather(1, pl.frame_tick[..., None, None].expand(-1, -1, 8, 5)).flatten(2).float()         # [B,L,40]
    seat = eye(2).expand(B, L, 2, 2); up = lambda t: t[:, :, None].expand(-1, -1, 2, -1)
    h = F.Pi(cat([up(c), up(xi2), seat], -1))           # [B,L,2,256] line (3)
    b = None
    if F.body is not None:                              # rn.S
        gh = F.readings(bt)                             # [B,L,260], both people through her body map
        a, m, l = F.body.composed(gh, bt.is_gap[..., None], D_flow=W.own_time(bt.gap_s, cfg, part='body').flow)
        if bt.event.any(): a, m = W.body_event(F.body, a, m, bt)                    # birth: a -> 0, m -> a*rest + m; a drain: the row's form
        b = F.body.run(st.b, a, m); dn = F.body.lack(b, l)                          # [B,L,8]
        h = h + W.need_read(F.port, F.Wk(xi2), c, dn, F.Pi_d, perm=bt.sham)[:, :, None]             # Pi_d(c * (q - q0)); one text of record
    mu, ls = F.code(gelu(h)).chunk(2, -1); z = mu + ls.exp() * W.vib_noise(bt.frame_keys, mu) if F.training else mu    # [B,L,2,64]
    return (z, mu, ls), st.replace(c=C[:, -1].detach(), win=win, b=None if b is None else b[:, -1].detach())
```

```python
def targets(y, m, seg, n):                              # y, m [B,L+300,2,65]; seg [B,L+300] interaction id; n [B,L,H] frames, 20..300
    B, L, H = n.shape; t = arange(L)[None, :, None]; a, b = t + (n + 1) // 2, t + n                 # late half (tau/2, tau]
    cs = lambda v: cat([zeros(B, 1, 130), v.flatten(2).double().cumsum(1)], 1)
    at = lambda P, i: P.gather(1, (i + 1).flatten(1)[..., None].expand(-1, -1, 130)).view(B, L, H, 2, 65)
    Py, Pm = cs(m * y), cs(m); s, w = at(Py, b) - at(Py, a), at(Pm, b) - at(Pm, a)
    ok = seg.gather(1, b.flatten(1)).view(B, L, H) == seg[:, :L, None]              # no window crosses an absence
    return (s / w.clamp_min(1)).float(), ((w >= 0.5 * (b - a)[..., None, None]) & ok[..., None, None]).float()
def rn_loss(F, bt, st, W, cfg, beta=0.01):
    (z, mu, ls), st1 = rn_chunk(F, bt, st, W, cfg)
    e = (arange(4) + rand(*z.shape[:2], 4)) / 4; n = (20 * 15 ** e).round().long() # 4 horizons, log-uniform on 2-30 s
    y, m = targets(bt.y, bt.m, bt.seg, n); m = m * bt.real[:, :, None, None, None]
    out, lv = F.decode(z, bt.kappa, n * 0.1, W.phi); lv = lv.clamp(-6, 6)                                    # [B,L,2,H,65]: seat r forecasts person r
    nll = 0.5 * (log(2 * pi) + lv + (y.transpose(2, 3) - out) ** 2 * exp(-lv))
    L_pred = (nll * m.transpose(2, 3)).sum() / (4 * bt.real.sum())
    kl = (0.5 * (mu ** 2 + exp(2 * ls) - 1) - ls).clamp_min(0.01).sum(-1)           # free bits per code dimension
    return L_pred + beta * (kl * bt.real[..., None]).sum() / (2 * bt.real.sum()) + W.k4_terms(F, bt, cfg), st1
def train_step(F, opt, bt, st, W, cfg):                 # opt: AdamW, three groups
    loss, st = rn_loss(F, bt, st, W, cfg); loss.backward()
    clip_grad_norm_([F.a_], 1.0); clip_grad_norm_(F.other_params(), 1.0); W.body_clip(F)
    opt.step(); opt.zero_grad(); W.sched(opt); return st
```

- **Groups:** (i) ã: learning rate ×10, no weight decay, own clip; (ii) the rest of rn; (iii) the body, by its owner's `GroupSpec`. AdamW, base rate in {3·10⁻⁴, 10⁻³}, cosine to 10 %.
- **β = 0.01 and 0.01 free bits per dimension are EB6's.** K4's terms are the host's.
- **Drain.** A full drain is an event: c → c₀ whatever the pull, both people's halves of the window cleared (`clear`), the body as its row says. It lands before the absence and the frame it is dated to.

### 6.6 The certificates (phase 0b and gate prints only; no data)

```python
def tails(c): return c.flip(-1).cumsum(-1).flip(-1)[..., 1:]                        # [...,8,4]: content at quantity j+1 or beyond
def drift(k, A, c, cb, r):                              # sign test of P4: tail sums of the flow at c, per link; no tick length enters
    up, dn = split(k * (1 + c.flatten(1) @ A.T)); return up * c[..., :-1] - dn * c[..., 1:] + r * (tails(cb) - tails(c))
def run(c, k, A, cb, r, free=None, n=200):              # line (2) at the absent input on growing ticks; free: the only pool allowed to move
    c0, d = c, 0.1
    for _ in range(n):
        ph, f = (-expm1(-r * d) / r, exp(-r * d)) if r > 0 else (d, 1.)
        y = tick(c, ph * k, A, tensor([f]), cb); d = min(1.25 * d, 1e9)
        c = y if free is None else where((arange(8) == free)[:, None], y, c0)
    return c
def rests(k, A, cb, r, tol=1e-3, eps=1e-3):             # k [1,64] at xi = 0
    lo, hi = (run(eye(5)[q].expand(1, 8, 5), k, A, cb, r) for q in (0, 4))
    if (tails(hi) - tails(lo)).max() < tol: return 'one', lo, hi
    a, b = lo + eps * (hi - lo), hi + eps * (lo - hi)
    two = (drift(k, A, a, cb, r) <= 0).all() and (drift(k, A, b, cb, r) >= 0).all()
    return ('at least two' if two else 'not settled'), lo, hi
def alone(k, A, cb, r, lo, hi, g):                      # can pool g stand up while every other pool stays down?
    w = lo.clone(); w[0, g] = eye(5)[4]; w = run(w, k, A, cb, r, free=g)            # pool g's highest rest, the others held at lo
    if not (drift(k, A, w, cb, r) >= -1e-12).all(): return 'not settled'            # else w is a lower mark: what is above it stays above
    end = run(w, k, A, cb, r); up_ = ((tails(end) > 0.5 * (tails(lo) + tails(hi))).float().mean(-1) > 0.5)[0]       # [8], per pool
    return 'does not hold' if not up_[g] else 'alone' if up_.sum() == 1 else 'moves others'
```

`run` applies many ticks. **It has not been run here.**

---

## 7. The join rn·𝒮

- **State:** c and b side by side. Rates read ξ and c; the body reads ĝ and the gap flag; neither reads the lack or the key. So §2 holds for c word for word, EW5's U1–U4 for b, and each part can be lesioned alone.
- **One text for the need's read** (CCEY3), owned by the host, called by all three joins:

```python
def need_read(port, base, s, dn, Pi_d, perm=None):      # base, s [B,L,d]; dn [B,L,8]; perm: another stream's index for the sham, else None
    B, L, d = s.shape; idx = None if perm is None else (perm[:, None] * L + arange(L)).flatten()
    q, q0 = port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm=idx)           # key, and its twin at no lack
    return Pi_d(s * (q - q0).view(B, L, d))             # exactly 0 where nothing is lacking
```

- **At no lack** key and twin are equal bit for bit, and the read is rn's.
- **Birth of the body** inside a chunk: on that frame the composed pair (a, m) becomes (0, a·rest + m), rest detached. No change to `BodyLaw` is needed.
- **One stance per stream** binds both parts. The floor and the pull do not reach the body.
- **Cells:** V-N-rn (the lack taken from another stream); rn with 10 pools (40 free numbers against 32 + 8). *Admission, evaluation only:* rn·𝒮 beats V-N-rn by more than the seed spread on lives of at least 4 interactions. Otherwise "no need-keyed gain at equal state on rn" is printed.
- **Alive rule:** the owner's, with read group (W_k, Π_d). I set no threshold.
- **Labels:** "Meeting a need ends the need's tilt on the read. It does not end a condition held in c." "A condition may go along with a lack. It is still not the need." A set that must serve Principle 6 holds **a body**; rn·𝒮 is one such setting among several.

---

## 8. Data, objective, price

- **Data.** The Seamless Interaction **train** split through training/data/loader.py: both people's 65 cleaned features and validity per 100-ms window, after the host's input stage. Similar real interaction data can enter by the same loader. No data was opened.
- **Batches.** 64 streams, 600 frames, lives of 4–40 chained interactions of one pair, absences from the labelled synthetic law, state carried and detached between chunks, single interactions for the first 15 %.
- **Objective.** §6.5: the masked Gaussian log-likelihood of **both people's** features, averaged over the late half of windows 2–30 s ahead, plus the bottleneck term and K4's terms. **Nothing on c, K, A, tilts or the number of rests. No term rewards, scores or selects his expressions.**
- **Why this makes the state carry what the Principles ask.** The last 0.8 s of both people reach the read directly. So the state earns its place only by what it holds of the longer shared past, across absences too, and that is learned with no label (Principles 1, 2, 10). Under `strong` he is read through her body map (3). In rn·𝒮 a satiable body tilts the read and never the write (6).
- **The weak reason stays weak (CCEY2).** Absences in training are synthetic, and slow linear pools can already carry a pair's habits over most of them. N2 may tie.
- **Learned:** every rate, tilt, coupling, direction and rest. **Fixed by hand:** pools, quantities, neighbours, the sign pattern of A, the tick ratio, the birth values.
- **Alive bar at the gate:** more than 5 % of Π's pre-activation variance from c's columns; else "not alive", and no cell is read.

**Price.** Planning arithmetic; nothing was timed.

| | GPU-h |
|---|---|
| State loop, derived: ≈ 95 kernels × 667 ticks × 10 µs × 7,600 steps | **1.3** per run |
| Host time per run (encoder, read, decoder, loader) | **unknown**; 0.53 to 6.75 in four files |
| **Booked until phase 0a times both** | **13.5** per run |
| **rn block:** main 1.0; N1, N2, N3, J-sm, GRU at 0.2 | **27.0** |
| rn·𝒮, V-N-rn, 10 pools: 1.4 runs, body +10 % | 20.8 |
| *Beside, not in a sum:* `rn.birth = even` 2.7; N3b 2.7, only if `free` wins; the finer-grid evaluations | — |

| Contents, none ranked | GPU-h | Home days, κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base 184.10 + rn block | 211.10 | 11.43 / 14.07 / 17.59 |
| … + rn·𝒮 | 231.90 | 12.56 / 15.46 / 19.32 |

**Memory:** ≈ 0.1 GB of state history in fp64 (64 streams, 702 ticks) and ≈ 0.3 GB for the masked input windows in fp32; the read and decoder dominate. It fits 24 GB by these sums.

---

## 9. What [P-EZ2] needs from v10.11 (EZ1)

| # | Need |
|---|---|
| 1 | `slot.planner(gaps, L, *, snap, rows)` returning a family-owned plan: src, φ, f, ev, pad, frame_tick. `gap_s` in place of the retired `bt.Delta`; `takes_row_time = False`; the plan adds each frame's 0.1 s itself, outside the stance |
| 2 | **One event rule for births and drains inside a chunk.** Either form works (§6.4). Test: a birth at frame 300 equals two separate chunks. Control: a drain that is dropped must fail |
| 3 | The floor passed into the plan and never applied by the host as well; `rn.floor_at` a reading with no default, raising when a floor is above 0 and none is given |
| 4 | An fp64 leaf for c in snapshots and seals; one-step tolerances only |
| 5 | `GroupSpec` with a multiplier, weight decay and own clip per group |
| 6 | `W.need_read` (§7); `W.body_event`; `F.readings` |
| 7 | The host's code head, decoder, noise keyed by frame, 14 known inputs, horizon features, K4 terms |
| 8 | Batch fields: x, present, real, is_gap, event, gap_s, y and m and interaction id with 300 frames of look-ahead, kappa, frame_keys |
| 9 | Leaf scope: checks on trained copies read the state's bits only (moved or not, no size); checks that read a forecast run on untrained copies. `max_delay` 0 |
| 10 | Routes O16-1 to O16-4 as EY2 §12; required cells of §4; two state figures, 40 and 32 (48 and 40 with the body) |
| 11 | Never by loss: the tick ratio, `rn.floor_at`, the order, pools and quantities, `rn.birth`, ã's group, every print and cell |

**Phase 0b tests.** `rn.solve_ref`, `rn.adjoint_long`, `rn.rest_exact`, `rn.order_one_tick`, `rn.stance_frames`, `rn.pull_floor0_equal`, `rn.pad_identity` as EY2 files them, with their controls. **New:**
- `rn.adjoint_cbar`: c̃₀'s gradient on a pull-on stream with a floor equals finite differences. *Control:* EY2's adjoint must fail.
- `rn.event_mid_chunk` (item 2).
- `rn.window_clear`: his and her inputs before a gap or event are set to a marker value; nothing after it moves.
- `rn.birth_one`: §6.6 reads `one` at birth, for each floor level. *Control:* own ramp 3 must read `at least two`.

**`rn.hold_synthetic`, on the home card, untrained copies, no data, before the gate.** Set A and the tilts by hand; run absences of an hour to 30 days at ratios 1.25 and 1.118.

| Case | Predicted by §2 |
|---|---|
| Even ramps, balanced, α = 1.9 / 2.5 | one / two sides |
| α = 4, common up/down ratio 1.10 / 1.20 | two / one |
| α = 1.5, tilts (−½, −½, ½, ½) | two, below the balanced threshold |
| α = 4, slowest rate k, `solve`, r_min = k/4 | two (T5's bound is k/3) |
| Any of these, ratio 1.25 against 1.118 | the same side for states beyond a mark |
| The ring of EY2's P6, alone and inside a pool of five, in `free` | alone: the grids differ; inside five: open |

---

## 10. Every objection against EY2, with its repair

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEY1 EY2-1, main** | nearness at birth is for all pools together; one alone is a factor of 16 away | said; corrected to 23; a new birth at 2.25; per-pool threshold and `rn.alone` printed | §3, §4 |
| **CCEY1 EY2-2, main** | the order gives a lattice; no three exclusive conditions | stated and proved as the form's limit; first explanation if the order loses | T6, §4 |
| CCEY1 EY2-3 | two thresholds for three quantities | couplings named | T7 |
| CCEY1 EY2-4 | the cycle's survival argued in the plane | claim withdrawn beyond it; a test case | T8, §9 |
| CCEY1 EY2-5; brief | "not settled" counted as one rest | a third outcome with its own text | §4, §6.6 |
| CCEY1 EY2-6; CCEY2 §4 | two price footings | 13.5 booked; state loop printed apart | §8 |
| **CCEY2 T1, serious** | no gradient to c̄₀ | one line, checked for one tick | §5, §6.1–6.2 |
| **CCEY2 T2** | threshold at unequal rates open | T1, T3 (exact for a common tilt), T4 (lower bound), T5 (floor); printed at trained values | §2 |
| CCEY2 T3 | the objective gives a weak reason | conceded; `rn.side_kept` beside N2 | §4, §8 |
| CCEY2 Y1-a; CCEY3 E1-9 | births and drains inside a chunk never arrive | event ticks and window clears in the listing; either host rule fits | §6.2–6.5, §9 |
| CCEY2 §3, items 3, 5, 6, 17 | planner, fp64 leaf, groups, names | fitted | §9 |
| **CCEY3 E2-1, serious** | no consequence if `free` wins | written, with N3b | §4 |
| CCEY3 E2-2 | position read as intensity | label and lint | §11 |
| CCEY3 E2-3 | a held condition does not end itself | label | §11 |
| CCEY3 E2-4, §7.1 | N1 "ends this state" | "parked, not closed" | §4 |
| CCEY3 §4.4 | meeting a need does not end a condition; "holds a body" | labels | §7 |
| CCEY3 §6.1 | a held thing may go along with a lack | label; the correlation of side with lack printed on validation, read by nothing | §7 |
| CCEY3 §4.5 | a his-only drain is possible with a row of pools per person | EZ3's slot. In this joint form it stays not representable | §11 |
| CCEY3 §9 | one need-read text | `W.need_read` | §7 |
| CCEY3 H3 | "held" confused with the keep code's hold | "held means kept through a long absence under 'moves'" | §11 |

---

## 11. Labels and settings rows ([P-EZ2]; nothing decided, no level is a default)

**Labels printed with every result**
- "**A held condition does not end itself.** Only inputs, a drain, the floor or a new shared past end it. Nothing in c tires or is satisfied by its own effects."
- "**Position along a row is not intensity, valence or arousal.** Which end is which is arbitrary. No log adds or averages positions over pools." The lint refuses any sum or mean of positions over the pool axis (counting flags per pool is allowed), and refuses the three words, in any `rn.*` print. The highest and lowest rest are printed as numbers, never named.
- "Which conditions exist comes from recordings of other people. Only which one is reached comes from this life."
- "Held means kept through a long absence under 'moves'. It is not the keep code's hold."
- "Three or more conditions that exclude one another cannot be held in this form."

n.r. = not representable; n.s. = not separable. rn·𝒮 adds the body's cells as EW5 and EW2 file them.

| Switch | rn; what rn·𝒮 adds |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates); `attn.feeds` | no place. A condition that does not end by itself is no level of `detach` or `letgo.operator`. *Join:* no place; "a body level is not a name" |
| `ache.ages` | no place: nothing records how long anything lasted. *Join:* no place; the lack enters only the read |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only; n.r.; n.r. |
| `own.time`: absence flow | both stances, one per stream. "Only fades", floor 0: held bit for bit. "Moves": conversions go on at the absent input; which condition she reaches depends on where she was, not on how the absence is cut, for states beyond a mark. Live, a change applies from the next absence. *Join:* the same stance binds the body |
| — clock; `gap_replay`; `self_nonarrival` | raw, warped, stopped (identity); no replay in this family; not stated, not drawn |
| Prior pull; joint (pull, floor) | (on, 0) ≡ (off, 0), forward and backward. On with a floor: toward c₀, **which now also learns from the pull** and comes from recordings of other people. Off: the even split, "not zero, and not 'no prior'; no quantity stands out". *Join:* the body is not reached |
| Permanence floor | none, 1/week, 1/day, 1/hour. **Two placements, both labelled, neither chosen.** `solve`: "competes with her conversions at exactly its rate; a condition that sustains itself faster can outlast any absence". `end`: "on reunion, two pasts differ by at most 2e^{−r·D} per pool, for one absence; between absences a condition can restore itself". Neither bounds what is held while they are together |
| `mourn.drains`, `drain_scope` | full: c → c₀ whatever the pull; both halves of the window cleared. **His-only: n.r.** (a quantity does not remember whose conduct converted it). *Join:* the body's two forms offered, none chosen |
| `partner_drain`; `partner_maps` | the full drain is representable at a change of partner: "this also clears what is hers"; no partner map |
| `omission.stings` | n.s.: if his unchanged behaviour converts anything, that was learned |
| `seek.forecast` | no act path; "on" n.r.; O16-1 to O16-4 labelled "predictive, not causal; never computed under a changed frame of hers" |
| Singular evening, every level; `keep_singular`; keep criterion | n.s., "off" included, since the rates read the moment itself; n.r.; none. "One evening can tip a condition that may then last. What lasts is the condition, not the evening." `rn.step_q99` per pool; no bound below a whole pool |
| ϑ_N | no site: no act. *Join:* the same |
| K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents | the host's masks, before E; the rest no place |
| Principle 3; D171 | `strong` live, `complete` can be booked, labelled broader; nothing bounds or prevents mirroring |
| What reaches Claude | nothing |

---

## 12. Against other operations; sources; what is open

| Operation | Relation |
|---|---|
| Attention | recalls a moment by similarity, which rn cannot. rn holds a condition with no token kept |
| S4, Mamba | A = 0 is a selective linear model with fixed totals and one rest per input. Above T3's window rn has several, and loses the parallel scan |
| Linear attention, fast weights, Kalman fast weights | store associations by key, the last with a certainty; rn stores 32 free numbers, no key and no certainty |
| LSTM, GRU | can latch, and may win at equal state. Their gates have no duration, and nothing proves that what they hold is independent of the grid. They can also do what T6 forbids here |
| MC-LSTM | moves mass by normalised matrices per step, with no rate, duration or order |
| NTM, DNC | addressed external memory; not comparable |
| EW2's slow manifold; EX6's field | the first cannot hold one alternative instead of another; the second holds positions, which rn cannot |
| EW5's body law | the case S = 2, A = 0, as a law and not as a step |

**Special case of an earlier line?** The operation is EY2's. EY2 is EX4 with the graph restricted, saturation removed and the floor corrected.

**Ingredients,** through EY2 and EX4: X1-U8, X2-I12, X2-I15's aim, X3-B7, X3-B12, X3-D1, X1-R1; for the body X2-I25 and X2-I23 through EW5; the bottleneck X3-D3 through EB6. *Field, from memory, not reopened:* ordered (monotone) systems (Hirsch; Smith; Angeli and Sontag), Tarski's theorem that fixed points of an ordered map form a lattice, elimination without subtraction (Grassmann, Taksar and Heyman). No web search was made. *Left out:* free graphs in main, saturation, tying up to down rates to protect the balance (it would fix by hand what an absence does), a row of pools per person (EZ3), any join beyond the body.

**New here, as far as I know:** the exact threshold and balance window for coupled ordered rows, and their use as printed certificates of a learned cell.

| Open | Test |
|---|---|
| Does a 2–30 s forecast teach a switch at all? **The main doubt** | `rn.n_rests`, N2, §4 |
| **Does training keep up and down rates inside the window at the absent input?** | `rn.tilt` against `rn.window` at 5 %, at the gate and at the end |
| Does the new birth lead to pools that hold alone? | `rn.alone`; the arm `rn.birth = even` |
| What does the order cost? | N3, then N3b |
| Exact threshold for uneven ramps and mixed tilts (I have a lower bound, a sufficient window and one exact line) | `drift` at the trained values |
| Do states between two marks always settle? Proved only where α < ½, or ≤ 2/3 with equal ramps | `rn.settle` |
| How much does the gradient grow over a chunk near a threshold? | `rn.jac_chunk` at the gate |
| Is 8 × 5 the right split? | a cell, not booked |
| Real time per tick and per read | phase 0a |

---

**Read in full:** the round's brief; problem-core-operation.md; EY2; critiques CCEY1, CCEY2, CCEY3; training/data/loader.py; Report 150. **Nearly in full:** EY1, EY6 and EW5, each read in cuts (in EY1 §2–§5, one stretch only once and quickly). **In part:** brief.md (the first 15 KB, which is its whole length here); report.md (summary and the first part of the open list; **not its later context notes**); training/data/README.md (its first half); EB6 (loss, targets, shared parts); EW2 (§5–§11); EB1, EX2, EX4 by search. **Not read:** EZ1 and the other EZ files; EY3, EY4, EY5; the X-files; research/data-prep; any cited paper.

**Not verified:** whether v10.11 ever gives a flowing tick different clock and flow seconds; 667 / 702 ticks, 7,600 steps, 13.5 GPU-h, κ and every host time, all from the record; the host's decoder text; the listings beyond §6.1 as running code.

**Every private check run** (scripts in /tmp/claude-0/EZ2/; none is evidence):
1. `check.py`: §6.1's text, one tick and its adjoint on 60 independent draws: the gradients to c, c̄₀, φk and A against finite differences (largest gap 1·10⁻⁹); pool totals; the identity tick bit for bit. Nothing was fed back.
2. `thr.py`, `thr2.py`: closed-form scalar functions of §2 and §3 on a grid of ρ (the root of the quadratic, β\*, T4's variances, T5's bound, the lone-pool thresholds by bisection on one number), and sums (parameters, budgets, noise figures, home days). No state and no tick is involved.
3. `build.py`, `len.py`, `art.py`: the displays copied from EY2 and compared string for string, tokens counted, listings parsed for syntax and assembled into this file.

4. One inline line, not saved: §6.4's tick-count formula at the four durations.

By hand: T1–T7 and the adjoint of §5. `run`, `rests`, `alone`, `Scan` and `rn_plan` were never executed.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
