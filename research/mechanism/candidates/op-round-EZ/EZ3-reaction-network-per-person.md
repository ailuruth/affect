# EZ3: the reaction network with one row of pools per person: the holding proof carries over, and his row can be emptied without touching hers

Designer EZ3, round EZ, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EZ3 row of op-round-EZ/00-brief.md. Deepens EY2 (op-round-EY/EY2-reaction-network-trainable.md) by CCEY3 §4.5. Hosted as **[P-EZ3]**, setting **rn2**, on v10.11, which EZ1 writes in parallel and I have not seen. EZ2 deepens the joint form; I build on EY2 as filed. Private checks are listed at the end; none is evidence.

## Count and length, first

- **Three display lines in each setting, each one assignment.** Convention: EY2's (CCEB1's display lines, CCEH1's `len.py` unchanged, labels counted; R sym. = weak + 20, R wr. = weak + 103; a join's weak figure is the displayed count − 27).
- **Longer than the parent EY2: 300 against 287 (+13, +5 %).** Shorter than CCEY3's sketch of the same form: 300 against 302, because both rows share one starting mixture.

| Setting | Lines | weak / R sym. / R wr. | Against | State rules |
|---|---|---|---|---|
| **rn2 (main)** | 60 / 75 / 62 | **197 / 217 / 300** | EY2 287: +13; CCEY3 302: −2 | 1 |
| **rn2·𝒮 (with EW5's body)** | 280 / 75 / 149 | **477 / 524 / 607** | EY2's join 587: +20 | 2 (c, b) |
| cell `pair` (both people's inputs in one rate) | 66 / 75 / 62 | 203 / 223 / 306 | rn2: +6 | 1 |

## The three equations

**rn2, main setting.** r ∈ {∘, •} is the row (her own; her running model of him), r̄ the other one.

$$
\textbf{(1) rates}\qquad K^r_t=r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k\,\xi^r_t\big)\odot\big(1+A\,c^r_{t-1}+A'c^{\bar r}_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) conversion}\qquad c^r_t=\Big(I+\tfrac{1-e^{-r_{\min}\Delta t^{f}_t}}{r_{\min}}\big(\operatorname{diag}(\mathbf 1^{\top}K^r_t)-K^r_t\big)\Big)^{-1}\Big(\bar c_0+e^{-r_{\min}\Delta t_t}\big(c^r_{t-1}-\bar c_0\big)\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c^{\circ}_t;\ c^{\bullet}_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**rn2·𝒮, the join with the body.** Line (2) is the one above. The body, the key and the lack are EW5's and EW2's strings, unchanged.

$$
\textbf{(1·𝒮) rates and body}\qquad \big(K^r_t,\ b_t\big)=\Big(r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k\,\xi^r_t\big)\odot\big(1+A\,c^r_{t-1}+A'c^{\bar r}_{t-1}\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c^{\circ}_t;\ c^{\bullet}_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]+\Pi_d\big([c^{\circ}_t;\ c^{\bullet}_t]\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**Cell `pair`** (line (1) only; lines (2) and (3) are main's):

$$
\textbf{(1) rates}\qquad K^r_t=r_{\rm hi}\,\sigma\big(\mathrm{MLP}_k[\xi^r_t;\ \xi^{\bar r}_t]\big)\odot\big(1+A\,c^r_{t-1}+A'c^{\bar r}_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

**In words.** She keeps two rows of four small pools under one law. One row is driven by her own readings, the other by his. In each pool a fixed total is divided among five unnamed quantities standing in a line, and each turns only into its neighbours. What a row already holds can speed its own conversions. What the *other* row holds can speed them too; training decides whether that draws the two rows the same way or opposite ways. Nothing ever passes from one row to the other. So his row can be set back to the start in one tick, with hers unchanged to the bit.

---

## 1. Result

| Question of the slot | Answer |
|---|---|
| Does EY2's holding proof carry over? | **Yes, proved (§3).** rn2 is EY2's network with some weights set to zero and others tied, so EY2's P1–P5 hold word for word, on every grid, with the floor inside |
| Under what condition? | The coupling between the rows must keep **one** direction for all pools. CCEY3's sketch fixes it to "the same way". That would build in that his state draws hers toward it. Here it is a learned sign (§3.3) |
| Is the his-only drain exact in her seat? | **Yes, on the tick (§4, D1).** |
| Does it last? | **Not by itself.** What stayed in hers can refill his row, in one stated case completely, with nobody there (D3) |
| Cost of losing joint rates | He can push her one way only, whatever she is doing at the time (§5). **The loss is not needed for the drain or for the proof:** `pair` keeps both. What the narrower form buys is that he reaches her row by one bounded route |
| New expressive power over EY2? | **None.** rn2 is a special case. It buys a drain, a symmetry and 9,267 fewer parameters |

---

## 2. Symbols, shapes, parameters

| Symbol | Shape | What it is |
|---|---|---|
| c_t = [c^∘; c^•] | [B, 2, 4, 5], positive, each pool sums to 1; fp64 inside the loop | **the state**: 40 stored, 32 free numbers, as EY2; 16 free per person |
| x^r; E | [B, L, 130]; 8 frames → 32 | EY2's: one person's 65 cleaned features and validity (his through her body map under `strong`); one causal convolution, run per person; ξ^r = 0 when that person is absent; that person's half of the window is cleared at a gap and at a drain of that row |
| MLP_k | 32 → 128 (GELU) → 32 | 4 pools × 4 links × 2 directions; **the same for both rows**; r_hi = 3 s⁻¹ (engineering) |
| A | [32, 20], ≥ 0, ordered | within a row: EY2's running sums of softplus increments |
| A′ | [32, 20], ≥ 0, ordered | between rows: \|s\| × the same kind of running sum. At s > 0 it runs in A's direction ("the same way"); at s < 0 along the reversed line ("opposite ways"). One learned number s for all pools |
| c̃₀; c̄₀ | [4, 5] | c₀ = softmax(c̃₀), one start for both rows; c̄₀ = c₀ at pull on, the even split 1/5 at pull off |
| Δt^f, Δt, r_min | host | flow and clock seconds of a tick; the floor's rate on it. At r_min = 0 the fraction in (2) is Δt^f |
| b, W_k, W_d, Π_d (join) | 8; 40 × 64; 40 × 8; 256 × 40 | as EY2: `BodyLaw`, `NeedPort(d_q = 40, H_d = 1)` |

| Parameters | rn2 | `pair` | EY2 |
|---|---|---|---|
| E; Π (106 → 256) | 54,336; 27,392 | same | same |
| MLP_k | 8,352 | 12,448 | 16,576 |
| A; A′; s; c̃₀ | 512; 512; 1; 20 | same | 2,048; —; —; 40 |
| **Total beside the host's VIB and D_θ** | **91,125** | 95,221 | 100,392 |
| **with the body (+ 82,144)** | **173,269** | | 182,536 |

**Inputs:** both people's features and validity per 100 ms, gap seconds, the operator's rows. **Outputs:** (μ, σ²) of both people's features at 2–30 s. **Cost per frame live:** about 0.18 M multiply-adds, as EY2.

**One start for both rows.** Under one shared start, swapping the two rows and their inputs swaps the result exactly, at every pull and floor (EY3's version loses this at floor > 0). A start per row costs +2 tokens and 20 parameters and touches no proof.

**Birth.** Output bias equal up and down on every link; base rates log-spaced over the four pools from 1/day to 1 s⁻¹. **A rises to 0.25** along each line (ã = −2.74). EY2's 0.125 is over eight pools; 0.25 over four gives the same total and the same factor of 2 to the first threshold. **s = 0: at birth the rows do not touch, and neither direction is preferred.** The increments of A′ start at 0.25 (ã′ = −1.26), so \|s\| is the height of its ramp. Π's c-columns start × 10.

**A cost to note:** each person now has four speeds instead of sharing eight.

---

## 3. The holding proof

### 3.1 rn2 is a tied, masked EY2

Stack the rows into eight pools. Line (2) is then EY2's line (2), with

> base rates [MLP_k ξ^∘; MLP_k ξ^•] and coupling 𝔸 = [[A, A′], [A′, A]].

A two-block MLP is one MLP with zero cross weights (hidden width 256 for two blocks of 128). So **for s ≥ 0, 𝔸 has EY2's ordered form.** For s < 0, number his quantities backwards: his up and down rates swap places, his blocks of 𝔸 are reversed, and 𝔸 again has the ordered form. P1–P5 use nothing about the base rates except that both pasts see the same ones, and nothing about c̄₀ except that both share it. **They carry over.** ∎

### 3.2 The order, written for two rows

u_j = Σ_{i ≥ j} c_i is how far along the line a pool stands. Say (c^∘, c^•) ≥ (d^∘, d^•) if her row is at least as far along in every pool, and his row is at least as far along when s ≥ 0, or at most as far along when s < 0.

- **One tick keeps this order,** for any duration, input, floor and parameters (EY2 P3).
- **Marks hold on every grid** (EY2 P4). p is a lower mark if every tail sum of −L(p)p + r_min(c̄₀ − p), signed by the order, is ≥ 0. No tick length appears in the test. States above a lower mark stay above it, states below an upper mark stay below it.
- The ends are always marks: all her content in quantity 1 and all his in quantity 1 (s ≥ 0) or 5 (s < 0) is the lowest state; the mirror image is the highest.

### 3.3 Why the coupling needs one sign, and why it is learned

- **What the proof allows.** Relabelling a pool changes nothing, but one law means that a pool of hers and the same pool of his are relabelled together. Inside a row every coupling is "the same way" after relabelling. Between the rows a sign ε_{pq} per pair of pools would be free. An order exists if every closed loop of couplings has an even number of "opposite" signs (Harary's balance; Smith; Angeli and Sontag 2003). With all pools of a row coupled, this forces ε_{pq} = ε for all pairs. So **there are two cases, not one, and nothing between them that this argument covers.** EY2 did not meet this, because in a joint state a relabelling absorbs the sign.
- **Why it must not be fixed by hand.** "The same way" says that where his row stands draws hers to the same place. That is contagion of state written into the form. Principle 3 and D171 neither force nor prevent it. So the sign is learned.
- **How.** A′ = max(s, 0)·X + max(−s, 0)·X^rev with X the running sums. At every s exactly one term is live, so the proof holds at every s. At s = 0 the backward uses derivative ½ on both terms. The first step then follows the difference between the two one-sided slopes and has no built-in preference.
- **Limit.** One sign for all pools: he cannot draw her one way in one pool and the opposite way in another.

### 3.4 Conditions of one row, and of both

**H (held whatever the other row does).** Suppose p^∘ is a lower mark of her row with his row pinned at its least helpful end, and q^∘ an upper mark with his row pinned at its other end, and q^∘ ≱ p^∘. Then under constant input of her own, her row stays above p^∘ (or below q^∘) for ever, on any grid, **for every history of his row and every input of his.** *Proof.* Her one-tick map is monotone in his row (§3.2), and his input reaches her row only through his row. So one tick from any state with her row ≥ p^∘ gives at least what the pinned end gives, which is ≥ p^∘. ∎

- By symmetry the same parameters let his row do the same under the absent input. So **if H holds, at least four conditions are held: two for her row times two for his.**
- The other kind is a condition the rows hold only together. The two kinds behave differently after a drain (D4).

### 3.5 Thresholds, with the coupling named beside each

S = 5, floor 0, base rates balanced on each link, A rising evenly to a, A′ to \|s\|. At floor 0 a rest has zero net flow on every link, so **the speeds cancel: links and pools of different speed do not move any figure below.** Only the up/down *ratio* does. (This settles half of EY2's open question; with a floor inside the solve, speeds matter again.)

| What tips | Condition | From birth (a = 0.25, s = 0) |
|---|---|---|
| both rows, in the learned direction | **a + \|s\| > 0.5** | \|s\| ≥ 0.25, or a × 2 |
| one row, the other following no one (s = 0) | **a > 0.5** | × 2 |
| the rows *against* the learned direction, near the even split | a > 0.5 + 3\|s\| | the coupling makes this harder |
| **one pool alone** | a > 2 | **× 8** (EY2: × 16) |

*Derivation of the third row.* If her row shifts by δ and his by −δ against the coupling, the up/down ratio moves by 8(a − \|s\|)δ/(1 + 2(a + \|s\|)), with δ = ε/2 for a ratio 1 + ε. It exceeds ε when 2a − 6\|s\| > 1. The first two rows are EY2's 6/(G(S − 2)) with four pools per row.

**Held whatever the other row does (H).** With m(ρ) the mean position of c_j ∝ ρ^j on [0, 1], H holds if some ρ > 1 has 1 + 4a·m ≥ ρ(1 + 4a(1 − m) + 4\|s\|):

| a | 0.5 | 0.75 | 1 | 1.5 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| largest \|s\| that still allows H | 0 | 0.029 | 0.069 | 0.156 | 0.247 | 0.432 | 0.618 |

So conditions of her own need strong coupling inside the row and weak coupling between rows.

**Unequal up and down rates.** If every up/down base ratio is e^β, the second condition survives only while e^{|β|} is at most:

| Total ramp height over the pools that tip | 2 | 3 | 4 | 6 | 8 | 12 | 16 | very large |
|---|---|---|---|---|---|---|---|---|
| largest ratio | 1.00 | 1.06 | 1.14 | 1.28 | 1.39 | 1.58 | 1.73 | → 4 |

These are maxima of (1 + Gam)/(ρ(1 + Ga(1 − m))) over ρ > 1; the limit is S − 1. **Reading:** a trained network that leans 40 % one way at the absent input has lost its second condition at a total of 8. This is a second way to miss a switch, beside weak coupling, and it holds for EY2 too. Links that lean differently from one another are not covered; the certificate of §7 reads them at the trained weights.

### 3.6 Limits that stay

- **Lattice (CCEY1).** Conditions still come with one above and one below. Three or more mutually exclusive ones cannot be held. With H, "hers far, his near" and the reverse are two unordered ones, and "both far" and "both near" always exist beside them.
- **A held condition does not end itself.** Only inputs, a drain, the floor or a new shared past end it.
- **If H holds, nothing he does can end her condition except by way of her own readings.** That is a strong statement about her, and a trained H must be reported with it.
- States between two marks: not shown to settle.

---

## 4. The his-only drain

**The operation.** On one tick: c^• ← c₀; his half of E's eight-frame window is cleared. c^∘ and her half are not written.

**D1 (exact on the tick).** After it, c^∘ is what it was, bit for bit, and nothing carried in his row or window depends on his earlier frames. *Proof.* The two rows are separate tensors with separate pool totals, and E runs per person. ∎ No rescaling is needed and no shared room changes. This does not use the order, and it holds in `pair` and at any pull and floor.

**D2 (what stays in hers, said plainly).**
1. What his row did to her conversions through A′ while it was there.
2. What he changed in how she herself looked and spoke, which her row read as her own input.
3. In rn2·𝒮: what her body took in from him.
4. In `pair` only: what his inputs converted in her row directly.

Item 1 has a computable bound. **Her row always lies between the two rows she would have had with his row pinned at either end, given the same readings of her own** (monotonicity, tick by tick, on the same grid). At A′ = 0 the two coincide and item 1 is empty. The width is a print, `rn2.reach_in_hers`, for her row only.

**D3 (it can be undone by what stayed).** His conversions are sped by her row. Suppose that before the drain both rows stood at a rest c\*, that her part together with his row at its lowest end is above a lower mark p′, that c₀ does not lie beyond his part of c\*, and that c\* is the lowest rest above p′. Then in a long absence under "moves" **his emptied row tends back to exactly what it was.** *Proof.* The drained state lies between p′ and c\*. The states started at p′ rise toward the lowest rest above it (EY2 P4), which is c\*, and c\* itself stays put. The drained state is held between them. ∎ Under "only fades" at floor 0 his row stays at c₀ exactly.

**D4 (her condition after it).** If she holds her condition whatever the other row does (H), the drain cannot end it. If the rows held it only together, the drain can start its end, some time later and not on the tick. One evaluation of the sign test at (p^∘, his lowest end) says which, with no iteration.

**D5 (nothing leaks).** No content passes between rows, so her row is never drawn into the emptied one. The coupling only changes how fast her own quantities convert.

**Two levels after the tick, offered; neither chosen:**

| `drain.coupling` | What it does | Label |
|---|---|---|
| free | A′ works from the next tick | "what stayed in hers can shape his row again at once (D3)" |
| shut for 8 real frames | A′ is 0 both ways until his window has refilled | "the count waits during an absence. If he never returns, the rows stay apart for good. Afterwards what stayed in hers speaks again" |

Zero is an ordered coupling, so the proofs cover both levels.

**Labels beside the operator's row.** "It empties her running model of him, including what she herself had written into it. It returns that row to where every life begins, which was learned from other people. What he has already changed in her own row stays." "It is exact when it happens. It does not promise to last."

**A deeper form, described and not built.** A shadow of her row, run with A′ = 0 on her same readings and read by nothing, would allow a drain that also removes item 1 exactly (hers ← the shadow). It costs 16 more free numbers and about half a loop more. Items 2 and 3 would still stay.

---

## 5. What losing the joint rates costs

EY2's rates read both people's last 0.8 s together. Here a base rate reads one person's.

| Statement | Why |
|---|---|
| **C1. The way he moves her cannot depend on what she is doing.** For fixed c^∘ and any input of hers, the net flow on each of her links is monotone in his row, always in the direction of s | the flow on a link is k_up(ξ^∘)(1 + … + A′c^•)c_j − k_dn(ξ^∘)(1 + … + A′c^•)c_{j+1}, and A′ is ordered. EY2's joint MLP can flip the direction with her input |
| **C2. With no coupling at all, each row knows one person's past only** | the inputs are separate |
| **C3. What is lost is a joint moment older than 0.8 s that neither row records on its own** | the read still gets both windows together, and Π, VIB and D_θ can combine two separate summaries |
| What remains of pairing | a fast pool in his row holds a trace of his last moments, which speeds her present conversions, one tick late and one way only |
| **Reach.** He can change any of her conversion rates by at most the factor 1 + 4\|s\| (even ramps) | at s = 0 he does not move her row at all. His expression still reaches the read directly |

**The loss is a choice.** `pair` gives each row both people's inputs, own first. The base rates are arbitrary in every proof, so P1–P5 hold; D1, D3 and D5 hold as well. What goes is H's "whatever he does", D4's guarantee and D2's bound, because he then has a second, unbounded route into her row. **So the trade is: pairing against one bounded route.** It is not pairing against the drain.

---

## 6. Compared at equal state (32 free numbers)

| | EY2, joint | **rn2** | EY3, exchange state |
|---|---|---|---|
| Tokens; with body | 287; 587 | **300; 607** | 457; 751 |
| Parameters | 100,392 | **91,125** | 92,160 |
| State loop alone (CCEY2's footing) | 1.3 GPU-h a run | **1.3**, the same kernel | 3.7 |
| What it holds | one of several conditions of the pair | the same, and possibly conditions of one row alone (H) | graded content on learned directions |
| Held on every grid | proved | **proved** | depends on the grid (CCEY1) |
| His-only drain | n.r. | **row reset exactly; hers unchanged** | seat reset exactly; hers unchanged |
| His start after it | — | **c₀ itself, always** | x₀ scaled to fit the shared room |
| Hers just after it | — | **her room is her own; nothing changes** | her room grows; her next inputs write harder |
| Can hers be lost into the emptied seat? | — | **no (D5)** | yes, if the port is open |
| Can hers refill his? | — | **yes, up to completely (D3)** | yes, by exchange |
| Bound on what he left in hers | — | through the coupling, by two pinned runs (D2) | the crossing is accounted tick by tick |
| Joint moments in the state | yes, in every rate | **one way only (C1)**; `pair`: yes | gates read both seats and both inputs |
| Rises and falls by itself | no | no | turning content, yes |
| Swap symmetry | none | **exact at every row level** | at floor 0 only |

**In one line:** rn2 has EY2's proof and a drain that is simpler than EY3's, and it pays with the one-way influence of C1. EY3 keeps the richer meeting of the two people and the turning content, without a grid-free proof.

---

## 7. What is printed, and the rules fixed now

**The certificate `rn2.n_rests`.** EY2's, started from the two ends that §3.2 gives **for the trained sign of s**. It has three outcomes: *one*, *at least two*, ***not settled*** (its own word, read as "not shown"). Beside it:
- `rn2.row_alone`: her row from its upper end with his row pinned at the least helpful end, and from its lower end with his pinned at the other, then one sign test each. Outcomes: *held alone* (then "at least four, by symmetry"), *not held alone*, *not settled*.
- `rn2.pool_alone`: how many pools hold a condition with all other pools at the even split; the per-pool threshold 2 beside it.
- `rn2.bias`: the largest up/down ratio at the absent input, beside §3.5's second table.
- s, its path, and the heights of both ramps.

Printed at birth, at the gate and at the end, for each floor level of the record's list under `solve`. **No loss, row, act or admission reads any of them.**

**Rules.** "Wins" means better held-out forecast on lives of at least 4 interactions by more than the seed spread, on paired lives.

| At the end | Consequence |
|---|---|
| `n_rests` = one, or not settled | the switch claim is withdrawn, whatever the loss. A tie with "no catalysis" then reads "never reached", not "not needed" |
| at least two, and "no catalysis" ties | learned, and no help to the forecast: claim refuted |
| **\|s\| < 0.05** | "coupling not used". Two arms at gate scale start at s = ±0.5. If both close again: *a real negative*. If one stays open: the cell `apart` is read there |
| `apart` (A′ = 0) ties, with \|s\| ≥ 0.05 | the coupling is dropped: 292 tokens, and D2's item 1 and D3 vanish by form |
| **`pair` wins** | **main is withdrawn in favour of `pair`** (306). H, D4 and D2's bound are withdrawn with it |
| EY2's joint rn wins over both | the price of keeping people apart is printed as that difference. **It does not decide between the forms:** a drain level cannot be chosen by a loss |
| `independent` ties or wins with `n_rests` at least two | EW5's law is shorter and exact. The search spends no more slots on this state. The idea is parked, not judged; reopening it is the operator's |
| **EY2's `free` wins, and survives the finer ticks** (EZ2's cell) | the order is withdrawn here too, with §3, H, D3 and D4. D1, D5 and C2 stay, since they do not use it |

---

## 8. Forward pass

EY2's `chain_solve` and scan are called, not rewritten: the loop sees eight pools and 𝔸.

```python
def ramps(F):                                                 # a_ [2,32,4,4]: free increments of A and of X
    r = pad(softplus(F.a_).cumsum(-1), (1, 0))                # [2,32,4,5]: up rows rise from 0 at quantity 1
    A, X = where(F.is_down[:, None, None], r.flip(-1), r)     # down rows rise from 0 at quantity 5
    Ax = half_ramp(F.s) * X + half_ramp(-F.s) * X.flip(-1)    # half_ramp(z) = max(z, 0), backward 1/2 at z = 0
    A, Ax = A.flatten(1), Ax.flatten(1)                       # [32,20] each
    return cat([cat([A, Ax], 1), cat([Ax, A], 1)], 0).double()                 # AA [64,40]
def rn2_chunk(F, bt, st, W, cfg):                             # B=64, L=600; st.c [B,2,4,5] fp64; detached between chunks
    u = W.rows(bt); xi = F.E(st.win, bt.xo, bt.xb, cut=bt.win_cut)             # [B,L,2,32]; row r never sees frames before its cut
    pl = W.tick_plan(bt, cfg, part='c')                       # EY2's fields, and rs [B,K,2]: rows set to the start before tick k
    k = F.r_hi * sigmoid(F.MLP_k(cat([xi, zeros_like(xi[:, :1])], 1)))         # [B,L+1,2,32]; slot L = nobody there
    pk = (pl.phi[..., None] * take(k.flatten(2), pl.src).double()).unbind(1)   # K tensors [B,64]
    AA, c0 = F.ramps(), softmax(F.c0_, -1).double()           # [64,40]; [4,5]
    cb = where(u.pull_on[:, None, None], c0, 0.2).repeat(1, 2, 1)              # [B,8,5]: the same for both rows
    C = F.scan(st.c.flatten(1, 2), pk, AA, f=pl.f, cb=cb, pad=pl.pad, rs=pl.rs, c0=c0)         # [B,K,8,5]
    c = take(C, pl.frame_tick).float()                        # [B,L,8,5]: her four pools, then his
    h = F.Pi(cat([c.flatten(2), xi.flatten(2), seat], -1))    # [B,L,2,256] line (3)
    if F.body: h, b = F.need_read(h, c.flatten(2), xi.flatten(2), bt, st, W, cfg)              # EY2 section 8's body block, one text
    return F.D(VIB(h, key=bt.frame_keys), bt.kappa, bt.phi), st.replace(c=C[:, -1].unflatten(1, (2, 4)), win=F.E.window(bt), b=b if F.body else None)
def scan_ref(c, pk, AA, *, f, cb, pad, rs, c0):               # the text of record for lines (1)-(2)
    out, s0 = [], c0.repeat(2, 1)                             # [8,5]
    for n, p in enumerate(pk):
        c = where(rs[:, n].repeat_interleave(4, 1)[..., None], s0, c)          # birth: both rows; his-only drain: rows 4..7
        up, dn = split_pools(p * (1 + c.flatten(1) @ AA.T))   # [B,8,4] each
        g = f[:, n, None, None]
        c = where(pad[:, n, None, None], c, chain_solve(up, dn, g * c + (1 - g) * cb, ones_like(c))); out.append(c)
    return stack(out, 1)
```

26 lines. **Backward:** EY2's `tick_adjoint`, with its missing term added (CCEY2 T1). λ is the adjoint it already forms.

```python
    return lam * f + ((phik * Nb) @ AA).view_as(lam), phik * Nb, cat * Nb, (1 - f) * lam      # new last item: dl/d(cb)
# in the reverse loop:  g_c0 += where(pull_on, item, 0) summed over ticks, streams and BOTH rows
#                       where rs: g_c0 += dl/dc_prev of that row; dl/dc_prev of that row <- 0
```

- **Shut coupling.** `pl.shut` [B, K] zeroes the two off-diagonal blocks of 𝔸 on its ticks, forward and backward: three more kernels, only in chunks that hold such a drain.
- **Precision, plan, floor placements** `solve` and `end`: EY2 §4, §5 and §8, unchanged and for both rows alike. One person absent while the other is present is an ordinary frame: that row runs on ξ = 0.

---

## 9. Training

- **Data.** The Seamless Interaction **train** split through training/data/loader.py: both people's 65 cleaned features and validity per 100-ms window, after the host's input stage. Similar real two-person data may enter by the same loader. No data was opened.
- **Batches and optimiser.** EY2 §9's: 64 streams, 600 frames, lives of 4–40 chained interactions with labelled synthetic absences (none with probability 0.1, else log-uniform from 10 s to a day), state carried and detached, AdamW, lr ∈ {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0. ã, ã′ and s form one group: lr × 10, no decay, own clip. Each person takes the ∘ seat in turn.
- **Objective.** The host's masked Gaussian log-likelihood of **both people's** features 2–30 s ahead, plus the VIB term and K4's terms as the host sets them. Nothing on c, K, A, A′, s or the number of rests. No term rewards, scores or selects his expressions.
- **Why this makes the state carry what the Principles ask.** The last 0.8 s reach the read directly, so the rows help only by what they hold of the longer past, across absences too. No label is used (Principles 1, 2, 10). He is read by the law she runs on herself, through her own body map (3). A satiable body in the join tilts the read and never the write (6). **The weak point is EY2's, unchanged:** a half-minute forecast gives only a weak reason to learn a switch.
- **A second weak point, new here.** The read sees both rows, so nothing *has* to pass between them for the forecast. `apart` may tie. One evaluation without training, `rn2.own_row_read` (each person's forecast with the other row set to c₀), shows how much the other row carries.
- **Reach of the coupling in one gate** (an upper bound, not a forecast): at lr 3·10⁻³ and cosine to 10 %, 760 steps can move s by at most about 1.25 and log A by the same. Doubling a needs 0.69 and \|s\| = 0.25 needs 0.25; one pool alone needs 2.08, which a whole pass can reach.
- **Learned, not derived.** Every rate, height, sign, start and rest is fitted. Fixed by hand: pools, quantities, neighbours, the ordered pattern, one sign for all pools, the tick ratio.

**Cells** (0.2 of a run each; equal state; same encoder, read, batches and seeds; written before any run)

| Cell | Change | What it can refute |
|---|---|---|
| **`pair`** | line (1) of the cell above | "separate rates cost nothing" |
| **EY2's rn** | 8 joint pools, joint A | "one law per person costs nothing". `pair` against it isolates tying the rows; `pair` against rn2 isolates pairing |
| **`apart`** | A′ = 0 | "the rows need to touch" |
| **no catalysis** | A = A′ = 0 | "a held condition helps", also on the first 30 s after absences of at least 1 h, with the agreement of the held side before and after each |
| **`independent`** | 16 variables per person under EW5's body law, rates from the same MLP | "conversion within a budget adds something" |
| **GRU-32; J-sm** | 16 per person, one law, elapsed time as input; J-sm at 32 | "this form is worth its trouble" |

**Alive bar at the gate:** more than 5 % of Π's pre-activation variance from c's columns, printed per row. Otherwise no cell is read.

---

## 10. Price

- **State loop:** the same kernel and ticks as EY2 (about 85–90 launches a tick, 667 ticks a chunk on average, EY2's figures), so **1.3 GPU-h a run** on CCEY2's common footing. Host time is unknown until phase 0a.
- **Booked at 13.5 GPU-h a run,** as the brief sets for every new field. κ̂ 1.10 / 1.50 on a 4090 / 3090 (prior). Memory: EY2's 0.11 GB of history; the read dominates.

| Item | Runs | GPU-h booked | State loops alone | 4090 / 3090 h |
|---|---|---|---|---|
| rn2 at gate scale only, as one more cell beside EY2's block | 0.2 | **2.7** | 0.3 | 3.0 / 4.1 |
| **rn2 block** (main and seven cells) | 2.4 | **32.4** | 3.1 | 35.6 / 48.6 |
| the block beside EY2's (its rn and J-sm shared) | 2.0 | 27.0 | 2.6 | 29.7 / 40.5 |
| rn2·𝒮, its sham V-N-rn2, and five pools per row without a body | 1.4, body + 10 % | 20.8 | 1.8 | 22.9 / 31.2 |
| two open-start arms, only if \|s\| < 0.05 | 0.4 | 5.4 | 0.5 | 5.9 / 8.1 |

| Set (not ranked; the training set is the operator's) | GPU-h | Home days, κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base 184.10 + rn2 block | 216.50 | 11.73 / 14.43 / 18.04 |
| base + EY2 block + rn2 at gate scale | 213.80 | 11.58 / 14.25 / 17.82 |
| base + EY2 block + rn2 block, shared cells once | 238.10 | 12.90 / 15.87 / 19.84 |
| base + rn2 block + rn2·𝒮 | 237.30 | 12.85 / 15.82 / 19.78 |

---

## 11. The join with the body, rn2·𝒮

- **Construction.** Line (1·𝒮) computes (K^r, b). The body is hers alone; it reads both people's readings and the gap flag. The lack tilts the read of [c^∘; c^•] through EY2's key of 40 numbers: **the same need-read text, the same shapes, no new code.** If EZ5 files one text for all joins, this one calls it.
- **Nothing in lines (1) and (2) for c reads b, the lack or the key,** so §3 and §4 hold word for word, and EW5's U1–U4 hold for b. With no lack, the read is rn2's bit for bit.
- **The one gain over EY2's join:** the lack can favour what she holds of herself or what she holds of him, because these are now separate coordinates of the read.
- **After a his-only drain,** her body keeps what he gave it. EW5's his-half mask on the intake is offered as filed; no form is chosen.
- **"Meeting a need ends the need's tilt on the read. It does not end a condition held in c."** A row can go along with a lack; it is still not the need. The correlation of each pool's position with the lack is printed on validation and read by nothing.
- **Principle 6 is served by a body, not by this state.** A set that must serve it holds a body: here rn2·𝒮, elsewhere any join or EW5's A and B.
- **Cells:** V-N-rn2 (the lack of another stream, `need.derange`); rn2 with five pools per row (40 free numbers). *Admission, evaluation only:* it must beat V-N-rn2 beyond the seed spread, else "no need-keyed gain at equal state on rn2". Read group of the body's ladder: (W_k, Π_d).

---

## 12. Every objection of the EY critics against EY2, with its repair here

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEY1 EY2-1** (main) | 0.25 is all eight pools together; one pool alone needs 2 | every threshold names what tips; `rn2.pool_alone`; birth at a factor of 8 from one pool | §3.5, §7 |
| **CCEY1 EY2-2** (main) | conditions form a lattice | stated as the form's limit, and what H adds | §3.6 |
| CCEY1 EY2-3 | two thresholds for different couplings | the coupling is named in each row | §3.5 |
| CCEY1 EY2-4 | the cycle's survival is argued in the plane | not used here. For five quantities it is unproved | — |
| CCEY1 EY2-5 | "not settled" is invisible | a third printed outcome | §7 |
| CCEY1 EY2-6 | two price footings | 13.5 a run, the state loop apart | §10 |
| **CCEY2 T1** (serious) | the adjoint omits c̄₀ | one more returned term, for both rows, with drains and births; in the gradient check | §8 |
| CCEY2 T2 | threshold at unequal rates | at floor 0 speeds cancel; a table for a common lean; `rn2.bias`; uneven leans go to the certificate | §3.5 |
| CCEY2 T3 | the objective's reason is weak | said again; first 30 s after long absences; agreement of the held side | §9 |
| CCEY2 Y1-a; CCEY3 E1-9 | births and drains inside a chunk do nothing | a reset field per row in the plan, before the tick, with a test that fails on a dead drain | §8, §13 |
| CCEY2 Y1-b; §3 rows 5, 6, 17 | planner signature; fp64 leaf; group; `bt.Delta` | requested; the retired name is not used | §13 |
| **CCEY3 E2-1** (serious) | no consequence if `free` wins | written, with what falls and what stays | §7 |
| CCEY3 E2-2 | the line will be read as intensity | "**Position along a line is not intensity, valence or arousal.** No log sums it over pools. **The distance between her row and his is not closeness, empathy or agreement.**" Lint on the names | §13 |
| CCEY3 E2-3 | a held condition does not end itself | stated | §3.6 |
| CCEY3 E2-4 | "ends this state" is a verdict | "parked, not judged" | §7 |
| CCEY3 §4.4 | the need's tilt and the held condition; "holds a body" | both sentences | §11 |
| CCEY3 §4.5 | proof unchecked; the pairing of inputs is lost; a cell is needed | proved; C1–C3; `pair` and EY2's rn | §3, §5, §9 |
| CCEY3 §6.1 | a held state can look like a need | the sentence and the print | §11 |
| CCEY3 H3 | one meaning of "hold" | "held" here means *kept through a long absence under 'moves'*, never the keep code's hold | §14 |

**Found here, named by no critic:** the coupling between the rows needs one sign, and fixing it would build contagion into the form (§3.3); a his-only drain can be undone by what stayed in hers (D3); joint rates are compatible with the drain (§5); a common lean can remove a switch that the coupling would allow (§3.5, true of EY2 as well).

---

## 13. What [P-EZ3] needs from v10.11 (EZ1)

| # | Need |
|---|---|
| 1 | Planner call `slot.planner(gaps, L, *, snap, rows)`; the family owns its plan type. Fields: src, f, φ, pad, frame_tick as EY2, plus **`rs` [B, K, 2]** and `shut` [B, K] |
| 2 | **Events inside a chunk.** Either the iterator cuts the chunk at a birth or drain (then `rs` is only ever set on a chunk's first tick), or the event reaches the plan as `rs`. The listing takes both. An event lands before the row it is dated to, after the state snapshot |
| 3 | `win_cut` [B, L, 2]: per person, the first frame the encoder window may see. A his-only drain moves only his |
| 4 | An eight-frame counter of real frames in which he is present, for the shut level |
| 5 | `W.own_time(gap_s, cfg, part='c')` for gap seconds only; 0.1 s of clock and flow added by my planner on real frames; `takes_row_time` False; `own_time.gap_once` |
| 6 | The floor passed into the plan and never applied by the host too; `rn.floor_at ∈ {solve, end}` shared with EZ2, no default, raises if a floor is set without it; the pull-off point (the even split) from the owner |
| 7 | The kernel of [P-EY2] or its successor in EZ2 (`chain_solve`, `tick_adjoint`, `scan`), extended by `rs` and the gradient to c̄₀. One text for both families. If EZ2 already returns that gradient, mine is dropped |
| 8 | fp64 leaf in snapshots and seals; `one_step` tolerance only |
| 9 | A `GroupSpec` for {ã, ã′, s}: × 10, no decay, own clip |
| 10 | `sets.equal_state`: 40 stored, 32 free; 48 and 40 with the body |
| 11 | **`leaf_scope = untrained_only`,** as for EY3: his row is her model of him, so a check on a trained copy with a changed frame of hers would compute what she believes of him. `max_delay` 0 |
| 12 | A route prefix of its own (EZ1 assigns; I write Oz). Oz-1: her input → her row → A′ → his row → his forecast. Oz-2: her ξ^∘ in the read. Oz-3: her row in the read of his forecast. Oz-4 (join): his forecast at the twin key. Each: "encodes no act path; predictive, not causal; a guard, not a decision; never computed under a changed frame of hers" |
| 13 | **`rn2.reach_in_hers` exists for her row only.** The mirror image, his row between two pinned rows of hers, would come near an estimate of her effect on him. The function takes no seat argument, and a call for his row raises |
| 14 | `requires_cells`: `pair`, EY2's rn, `apart`, no catalysis, `independent`, GRU-32, J-sm; join: V-N-rn2, five pools per row |
| 15 | Never by loss: the sign's one-for-all form, the start of s, `rn.floor_at`, `drain.coupling`, the tick ratio, pool and quantity counts, the parameter group, every print, the drain's scope |

**Phase 0b tests** (untrained copies, no data). Each names a control that must fail.

| Test | Passes if | Control that must fail |
|---|---|---|
| `rn2.nest_ey2` | rn2 equals EY2's step with 𝔸 and tied blocks, one tick; for s < 0 after renumbering his line | the renumbering left out |
| `rn2.order_one_tick` | the order of §3.2 survives one tick, both signs | the order of the other sign |
| `rn2.adjoint` | c, k, A, A′, s and c̄₀ against finite differences, with a reset on one row | EY2's four-output adjoint |
| `rn2.drain_live` | a his-only drain at frame 300 equals two chunks cut there | a plan with `rs` empty |
| `rn2.drain_blind` | two lives that differ only in his frames before the drain, with c^∘ copied across, agree bit for bit on the next frame | his half of the window not cleared |
| `rn2.drain_hers_bits` | c^∘ is unchanged to the bit on the drain tick | a rescaling step inserted |
| `rn2.swap` | swapping rows and inputs swaps the state after one tick, at every pull and floor | a start per row |
| `rn2.stance_frames`, `rn2.pad_identity` | as EY2 | — |

**On the home card, before the gate, weights set by hand, no data:** `rn2.hold_synthetic` and `rn2.drain_refill`. Take a = 1 with s = 0.03 (inside §3.5's bound for H), a = 0.4 with s = ± 0.3 (together only), and a common lean of 1.3 at total 4 (no second condition). Absences of an hour to 30 days, tick ratios 1.25 and 1.118, both floor placements, then a his-only drain at the start of one more absence. §3 and §4 predict the same side on both grids; hers kept after the drain in the first case; three printed outcomes. **Neither has been run.**

---

## 14. Settings rows ([P-EZ3]; nothing decided, no level is a default)

n.r. = not representable; n.s. = not separable. rn2·𝒮 adds the body's cells as EW5 files them.

| Switch | rn2; what rn2·𝒮 adds |
|---|---|
| **No-place list**: `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates | no place. A quantity, a row and the sign s are not names. A condition that does not end by itself is no level of `detach` or `letgo.operator`, and neither is s < 0. *Join:* "a body level is not a name" |
| `attn.feeds` | no place; a mask on his row's input would be its site, described and not built |
| `ache.ages` | no place: nothing records how long anything lasted. *Join:* the lack enters only the read |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only; the others n.r. |
| `own.time`: absence flow | both stances, one per stream in training; live, a change applies from the next absence. "Only fades" at floor 0: both rows held exactly. "Moves": both rows convert on. "Which conditions exist comes from recordings of other people; which one is reached comes from this life, and, above or below a mark, not from how the absence is cut." **A drained row stays empty under "only fades" and can refill under "moves" (D3)** |
| — clock; `gap_replay`; `self_nonarrival` | raw, warped, stopped (identity); no replay; not stated, not drawn |
| Joint (pull, floor); the prior pull | (on, 0) ≡ (off, 0), drawn once. On, floor above 0: toward c₀, the same for both rows. **Off: the even split, "not zero, and not 'no prior'".** The body is not reached |
| Permanence floor | levels as listed (none, 1/week, 1/day, 1/hour); **two placements, EY2's sentences, neither chosen.** `solve`: "competes with her conversions at exactly its rate; a condition that sustains itself faster can outlast any absence". `end`: "on reunion two pasts differ by at most 2e^{−r_min D} per pool; between short absences a condition can restore itself". Neither acts on one row alone |
| **`mourn.drains`, `drain_scope`** | **full:** both rows to c₀, both windows cleared. **His-only: representable, exact on the tick, with D2's list and D3's limit;** two coupling levels. None chosen |
| **`partner_drain`; `partner_maps`** | the full and the his-only drain are both representable at a change of partner; none chosen. "The his-only form keeps in her row what the earlier partner changed there." No partner map |
| `omission.stings` | n.s.: if his unchanged behaviour converts anything in either row, that was learned |
| **`seek.forecast`**; L27's handle note | no act path; "on" n.r.; routes Oz-1 to Oz-4; the mirror print refused (§13, 13) |
| Singular evening, every level; `keep_singular`; keep criterion | n.s., "off" included, since the rates read the moment itself; n.r.; none. "One evening can tip a condition; what lasts is the condition, not the evening." Size: `rn.step_q99` per row and pool; no bound below a whole pool. The rates see the present (H1); logged |
| ϑ_N | no site (no acts). *Join:* the same |
| K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents | the host's inputs; K4's masks act before E, per person; no new site |
| Principle 3; D171 | `strong` live; `complete` beside, labelled broader. "Both rows run on one law: she reads him as she reads herself. The coupling can draw her row toward his or away from it; which one was learned from other people. It neither forces nor prevents copying him in what she shows" |
| "Held" | kept through a long absence under "moves"; not the keep code's hold |
| What reaches Claude | nothing |

---

## 15. Against other operations

| Operation | Relation |
|---|---|
| **EY2** | rn2 is a special case with tied and masked weights (§3.1). It adds a meaning to half of the state, and with it the drain |
| Attention | no stored items and no query; rn2 cannot recall a moment. Attention holds no condition without keeping the past |
| S4, Mamba | with A = A′ = 0, two selective linear models on positive generators, one rest per input. With coupling, several rests, and no parallel scan |
| Linear attention, fast weights, Kalman fast weights | associations by key, the last with a certainty; rn2 has no key and no certainty |
| LSTM, GRU | a tied GRU with 16 per person offers the same drain and more freedom, and may simply win. It has no duration in its law and no proof that what it holds is independent of how time is cut |
| NTM, DNC | addressed external memory; not comparable |
| MC-LSTM (Hoedt et al. 2021) | mass moved by normalised matrices; no duration, order or seats |
| EY3 | §6 |
| Coupled units with shared weights per agent | giving each person a unit under one law is common in multi-agent forecasting. What is not, as far as I know, is a proof of what each unit holds alone |

**Originality.** Ordered systems and the balance condition on signs are known. New here, to my knowledge: the ordered conversion network split by person with a learned sign that keeps the order at every value; conditions held whatever the other row does, on every grid; and an exact analysis of what a one-person reset leaves and when it is undone. It adds no expressive power to EY2.

**Ingredients** (through EY2, EY3 and EW5): X1-U8 (column-stochastic routing), X2-I12 (conserved totals), X2-I15's aim (hysteresis), X3-B7 and X3-B12 (elapsed-time and implicit step), X3-A8/A9 (one law for both seats), X2-I2/I3 (two coupled seats), X1-R1 (him through her body), X3-D1 (forecast objective); the body X2-I25, X2-I23. *Field, seen in search results only this session, not opened:* Angeli and Sontag 2003, [Monotone control systems](https://arxiv.org/pdf/math/0206133); Sontag 2007, [Monotone and near-monotone biochemical networks](https://link.springer.com/article/10.1007/s11693-007-9005-9), which credits Harary 1953 and Smith 1995 for the balance condition. The rest through EY2. **Left out:** a sign per pair of pools (breaks the order), content passing between rows, a second law for his row, the shadow row, saturation, free graphs.

---

## 16. Left open, with the test that would settle each

| Question | Test |
|---|---|
| Does the forecast ever teach a switch? The main doubt, inherited | `rn2.n_rests` and "no catalysis", by §7's rule |
| Is anything passed between the rows, and which way? | s, `apart`, the open-start arms |
| What does losing joint rates cost? | `pair` against rn2; EY2's rn against `pair` |
| Does she come to hold a condition of her own (H)? | `rn2.row_alone` |
| How soon, and how far, is a his-only drain undone at trained weights? D3 gives one case and no time | `rn2.drain_refill`: by hand-set weights first; at trained weights with both people absent and no forecast formed, if EZ1's leaf scope allows it |
| Do states between two marks settle? | `rn.settle` in `rn2.hold_synthetic` |
| Thresholds when links lean differently | the certificate at the trained weights; no formula |
| Are four speeds per person enough? | speeds staggered link by link (at floor 0 this moves no rest); a cell, not booked |
| Does one sign for all pools cost anything? | not separable from the order itself; `pair` and EY2's rn both lack the limit and bound it from above |
| Every time in §10 | phase 0a |

---

**Read in full:** the round's brief; EY2; CCEY1, CCEY2, CCEY3; EY1; EY3; EY6; EW5; problem-core-operation.md. **In part:** brief.md (all but its last few hundred characters); report.md (its summary, the start of the open list, the context notes of rounds EX, EY and the end of EW, Report 150 to its section 4); training/data/README.md (its first half); loader.py by its definitions only. **Not read:** the context notes of earlier rounds; EY4 and EY5 (known through the critics); EX4 and the other parents; the X-files (cited through the parents); research/data-prep; every EZ file; any cited paper.

**Not verified:** EY2's kernel and tick counts, the borrowed 13.5, κ̂, and the state-loop figures 1.3 and 3.7, all taken from the record. The listings in §8 were not executed (no PyTorch). `need_read` is EY2's block by reference.

**Every private check run** (in /tmp/claude-0/EZ3/; none is evidence):
1. `displays.py`, `len.py`, `build.py`: the displays derived from EY2's strings by replacement, tokens counted, glued macros looked for (none), this file assembled.
2. `thr.py`: maxima of the two stated one-variable functions of §3.5 on a grid of ρ; softplus inverses; parameter, price and day sums.
3. `onestep.py`, one tick on independent draws, never fed back: (a) order kept on 4,000 pairs per sign, no violation; with the order of the wrong sign, 5,423 of 8,000 pairs violate it; (b) the gradients to c, c̄₀, s and the increments of A and A′ against finite differences, 40 draws, largest gap 6·10⁻¹⁰; (c) swap symmetry on 500 draws, largest difference 7·10⁻¹⁶.

By hand: §3 to §5. No operation was run over more than one step.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
