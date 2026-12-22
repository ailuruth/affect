# FA1: the motor synergy state: a few learned movement patterns per person, how far along each is, and how each was last carried out

Designer FA1, round FA, 2026-12-22, under the operator decision of 2026-12-21. Slot: the FA1 row of op-round-FA/00-brief.md (**new field: motor synergies and movement primitives**). Hosted as **[P-FA1]**, setting name **ms**, on v10.11's slot interface (EZ1); §9 states what v10.12 must offer. Private checks are listed at the end; none is evidence.

## Count and length, first

- **Three equations, three display lines.** Line (2) carries both parts of one state s = [q; u]: a joint assignment of a progress and its settings, in one bracket.
- **Convention:** CCEB1's display lines, counted with CCEH1's `len.py` unchanged, labels included; R sym. = weak + 20, R written = weak + 103.
- **A new field has no parent. It is longer than both nearest earlier lines:** 377 against EZ3's rn2 at 300 (+77, +26 %) and EZ2's rn at 287 (+90, +31 %). It is shorter than EZ4's PH (457) and slightly shorter than its J-nf (394).

| Setting | Lines | weak / R sym. / R written | State numbers |
|---|---|---|---|
| **ms (main)** | 78 / 107 / 89 | **274 / 294 / 377** | 32 (16 per person) |

## The three equations

r ∈ {∘, •} is the person (∘ herself; • him, in her running model of him); r̄ is the other one. k = 1…4 indexes the patterns; line (2) acts on each pattern separately.

$$
\textbf{(1) start}\qquad g^r_t=m^r_t\big(1-e^{-[a^r_t]_+}\big),\quad \big(a^r_t,\,w^r_t\big)=\mathrm{MLP}_s\big[\xi^r_t;\ \xi^{\bar r}_t;\ s^r_{t-1};\ s^{\bar r}_{t-1}\big],\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) run}\qquad s^r_t=\bar s_0+e^{-r_{\min}\Delta t_t}\Big(\Big[\min\big(1,\,(1-g^r_t)\odot q^r_{t-1}+\Delta t^{f}_t\,\varrho_{\rm lo}(\varrho_{\rm hi}/\varrho_{\rm lo})^{(1+u^r_{t,1})/2}\big);\ u^r_t\Big]-\bar s_0\Big),\quad u^r_t=(1-g^r_t)\odot u^r_{t-1}+g^r_t\odot\tanh w^r_t
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^{\circ}_t;\ o^{\bullet}_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\big[\cos(\pi jq^r_t)\big]_{j=0}^{3}\otimes\big[1;\ u^r_t\big]
$$

**In words.** For each person she keeps four unnamed movement patterns. Each has a *progress* q, from 0 (just begun) to 1 (finished; nothing under way), and three *settings* u, the way it was last begun, the first of which sets how fast it runs. What both people are doing, together with what is already under way in both, can begin a pattern again: the same gate g puts its progress back and writes its settings. Between starts, a pattern runs to its end at its own pace and stops there. The read turns progress into a learned time course, scaled by the settings.

---

## 1. Result, plainly

| Question of the slot | Answer |
|---|---|
| What does it carry across an absence? | **The settings, not the movement.** Under "moves" everything under way is finished within 60 s of flow; the 24 settings stay, exactly at floor "none" (§3, P2, P3). |
| Is that a state of hers? | **It is built so that it can be one, and whether it is one is open.** What starts next depends on both people *and* on how the last patterns were carried out in both. So the same movement of his can begin a different pattern in her after a different past. If the cell `apart` ties, it was only a compression of each person's motion (§5). |
| Can it do something the named lines cannot? | **By form, a little; in power, nothing I can prove.** By form: a run that ends completely, at a time fixed when it began, whatever the way time is cut, and that leaves its settings behind; and a one-person drain that cannot refill while nobody is there. A GRU, an LSTM or EW3's particles can approximate all of it within a session. **Progress is an inductive bias, not new expressive power** (§4). |
| Does the objective ask for it? | **Weakly.** Forecasts of 2–30 s average over seconds, so only slow or long runs can pay (§6). A tie with a plain cell is my expected first result. |

**This is close to the brief's "valid result" of a field that yields little.** I file it because three points are exact and testable: the finite end, the drain, and the held settings. I would not put it ahead of EZ2's block.

---

## 2. Symbols, shapes, parameters

| Symbol | Shape | What it is |
|---|---|---|
| s_t = [q; u] | q [B, 2, 4] in [0, 1]; u [B, 2, 4, 3] in [−1, 1]; fp32 | **the state**, 32 numbers |
| x^r; E; ξ^r | [B, L, 130]; 8 frames → 32 | one person's 65 cleaned features and validity (his through her body map under `strong`); one causal convolution over 8 real frames, d → 128 (GELU) → 32, plus a seat offset; the record's encoder. ξ^r = 0 while that person is absent; that half of the window is cleared at a gap and at that person's drain |
| m^r_t | [B, L, 2] | 1 on a real frame where person r is present, else 0 |
| MLP_s | 96 → 128 (GELU) → 16 | **the start law, one for both seats.** Its outputs: a (4, one per pattern) and w (4 × 3) |
| [·]₊ | — | the rectifier, exact forward. Backward it uses the record's `DeadZone` ramp σ(10a), so the gradient at a < 0 is a stated surrogate and not the true derivative |
| ϱ_lo, ϱ_hi | 1/60, 2.5 s⁻¹ | engineering, not learned: a run lasts between 0.4 and 60 s |
| s̄₀; ũ₀ | ũ₀ [4, 3] | s̄₀ = (1, tanh ũ₀) at pull on, (1, 0) at pull off. Birth and drains go to (1, tanh ũ₀) whatever the pull; the same for both seats |
| Δt^f_t, Δt_t | [B, L] | flow and clock seconds of the row, from `own.time`; 0.1 on every real frame under both stances |
| r_min | host | the permanence floor's rate on the clock; 0 at "none" |
| o^r | [B, L, 2, 16] | cosines of progress (j = 0…3) times [1; settings], for each of 4 patterns: 4 × 16 = 64 per person after flattening |
| Π, VIB, D_θ, κ, φ | 194 → 256; host | the host's read. κ_t's 14 known inputs contain the gap flag and log δt |

| Parameters | strong | weak |
|---|---|---|
| E (the record's figure) | 54,336 | 137,280 |
| MLP_s | 14,480 | 14,480 |
| ũ₀ | 12 | 12 |
| Π | 49,920 | 49,920 |
| **ms** | **118,748** | **201,692** |
| host (code head, decoder) | 156,418 | 156,418 |

**Outputs:** mean and variance of both people's 65 features at any horizon from 2 to 30 s. **Cost per frame, live:** start law 29 k multiply-adds for two seats, Π 99 k, E about 0.11 M (strong) or 0.27 M (weak). An absence of any length is one tick.

**Birth values.** a's bias −0.1, small output weights, so that the backward ramp is about 0.27 and starts can both appear and disappear; w's bias 0; ũ₀ = 0. Engineering.

---

## 3. What can be shown by hand

All statements are for line (2) as written, for any weights. "Absence" means a row with m = 0 for both, hence g = 0 exactly.

**P1 (bounds).** q ∈ [0, 1] and u ∈ [−1, 1] always. *Proof.* (1 − g)q ≥ 0, the pace is positive and the cap is 1; u is a convex mixture of values in [−1, 1]; the fade is a convex mixture with s̄₀, which lies in the same box. ∎

**P2 (an absence is one tick, exactly).** At floor "none", after flow D: **q(D) = min(1, q + Dϱ(u)), u(D) = u.**
- *Independent of how it is cut.* Since u does not move, min(1, min(1, q + D₁ϱ) + D₂ϱ) = min(1, q + (D₁ + D₂)ϱ). ∎
- *It ends.* ϱ ≥ 1/60 s⁻¹, so after 60 s of flow q = 1 for every pattern.
- *With a floor above none*, u fades by e^{−r_min D}, independently of the cut. q can depend on the cut, but only while a run is unfinished: the pace then uses a fading u₁. Every cut has finished by 60 s of flow, because the lower pace holds for every u. After that all cuts agree.

**P3 (what crosses).** After more than 60 s of flow the state is (1, u). Eight numbers are lost, 24 are kept. Any two pasts that differ in u stay apart, by exactly what they differed (times e^{−r_min D} with a floor). **This is held, not defended:** at floor "none" every u is a rest, so a disturbance is kept as faithfully as a habit. EZ2 defends its conditions and ms does not.

**P4 (gradient through an absence, floor "none").** ∂u′/∂u = I; ∂q′/∂q is 0 or 1. Where the run is unfinished, Dϱ ≤ 1, so |∂q′/∂u₁| = Dϱ · ½ ln(ϱ_hi/ϱ_lo) ≤ ½ ln 150 ≈ 2.51 **at any duration**. ∎ So no gap weighting is needed. Two things are not covered: the product of steps *within* a session goes through MLP_s's reading of s, and nothing bounds it (`ms.jac_chunk` prints it); and once a run has finished, q and the pace get no gradient through it.

**P5 (the his-only drain).** Set his row to (1, tanh ũ₀) and clear his half of the window.
- Her row is unchanged to the bit on that tick: no term of line (2) for ∘ contains s^•.
- **His row cannot refill while nobody is there, at any weights:** g = 0, so q^• stays 1, and u^• stays (or, at pull off with a floor, fades towards 0). EZ3's row can refill under "moves".
- *What it leaves.* What he had already changed in **her** row stays. When he returns, line (1) reads her row to restart his, so that trace can shape his new row. While she alone is present, her starts read the emptied row.

**P6 (pace).** Between starts, a run at pace cϱ passes through the same values of q as one at pace ϱ, at c times the speed. One learned time course therefore serves all tempi. This is the field's temporal scaling and holds up to the cap.

**A graded start.** g lies in [0, 1), so a weak start puts q back only part of the way, and "a pattern under way" is then a mixture. Nothing forces g to be nearly 0 or nearly 1. The `ms.start_rate` print and its rule (§5) say when the words "pattern" and "run" must be withdrawn.

---

## 4. What it can do that the named lines cannot

**The strongest objection, granted.** One gate that resets q and writes u is a minimal gated unit (Zhou et al. 2016) with a ramp attached. Two ordinary coordinates already carry the same information: one holding e^{aT}, one decaying as e^{−at}; their product read by a nonlinear function gives the time left. So a selective linear model with an MLP read, a GRU or an LSTM can represent "how far along" on sessions of bounded length. And *any* family holds exactly over an absence once the stance is "only fades" at floor "none". What remains is a property of form:

> **Claim F.** At floor "none" and for any weights, a pattern's run, once no new start touches it, (i) ends completely after a finite flow time fixed when it began, (ii) independently of how time is cut, and (iii) leaves its settings unchanged afterwards.

| Line | What it does instead, as far as I read it | Which part of F it lacks by form |
|---|---|---|
| EW2 (J-sm) | relaxes towards a point set by the input, one time constant reading only the input; its hard-tanh arm can hold | (i): the approach is exponential; no pace stored in the state |
| EW3 (J-ps, J-ps·sm) | hypotheses moved by a GRU (or by EW2's step) | (i) to (iii) by guarantee. **It can approximate all three** |
| EW4 | category slots with mass that decays | (i), (iii): a slot's content and its fading go together |
| EW5's body | levels relaxing at rates that read the input | (i), (iii) |
| EZ2 (rn) | holds one of several conditions and defends it | (i): a condition never ends by itself. **ms lacks the defence** |
| EZ4 PH; J-nf | turning content under a leak; a peak that holds a place | PH: (ii) over growing ticks; J-nf: (i) |
| v10 map family | keyed associations with a learned decay | (i), (iii); **ms has no key and recalls no moment** |

**The ablations that would refute it, fixed before any run** (each has the same 32 numbers, encoder and read; "beats" means by more than the seed spread on the host's held-out 2–30 s score):

| Cell | Change | If it is as good as ms |
|---|---|---|
| `no-progress` | q removed, four settings per pattern | "how far along helps" is refuted; the field adds a gated cell |
| `one pace` | the pace is a learned constant per pattern, not stored | "the pace a run was begun with matters" is refuted |
| `apart` | line (1) reads only that person's own ξ and row | **"a state of hers" is refuted:** each row is a compression of one person's motion |
| `J-sm`, `GRU` | EW2's line and a GRU at 32, each given the elapsed time | the named lines suffice |

- **Wording rule, fixed now.** Printed on held-out data: `ms.start_rate` (share of frames with a > 0, per pattern) and `ms.run_share` (share of runs that reach q = 1). If fewer than 5 % of runs reach their end, or a > 0 on more than half the frames, the words "pattern" and "how far along" are withdrawn and the label becomes "a gated cell".
- **Alive bar:** more than 5 % of Π's pre-activation variance from the o columns; else "not alive" and no cell is read.
- **Limits of replacement (CCEZ3).** ms's drain row differs from EZ3's. No loss may therefore remove either form; both stay available.

---

## 5. Why this is a state of hers, and not only a compression of motion

1. **It is not trained to reproduce motion.** There is no reconstruction term. The last 0.8 s reach the read directly, so the state earns its place only by what it tells about the next seconds beyond them.
2. **It changes what begins.** The start law reads both rows. Two pasts with the same present movement can lead to different starts in her row. That is a readiness, carried in the settings over a gap in which nobody moves. A codebook of movement has no such effect.
3. **She has one repertoire.** The same four patterns, start law and birth serve both rows (Principle 3): she follows him with the patterns she moves with.
4. **What it is not.** It is not a condition she defends, a lack, a wish or a memory of an event. When finished and unread, it is a manner. A set that must serve Principle 6 needs a body beside it.

**How it would be decided.** `apart` (§4). And, evaluation only: the held-out loss on the first 30 s after absences of at least 1 hour, with the settings kept against both rows drained. If the two tie, "nothing carried across the absence helps" is printed. Absences in training are synthetic, so even a gain says only that a pair's manner persists between recordings joined by a labelled gap law.

**Against EI3.** EI3 holds *which relation* holds between the two people's features at several lags, with a certainty for it. It cannot say whether anything is under way, and ms stores no lag, no slope and no certainty. A steady coupling with no onset is EI3's and appears in ms only as repeated starts. **Against ER2.** ER2 forecasts *who will be vocalising* on a fixed 2-s grid from voice activity. ms has no turn, no grid and no voice class; faces and heads enter as voices do. A pattern that happens to follow the turns would be a finding about the data. **Against DI4 and DJ2** (history): those derived her gestures by hand as attractors released by a planning clock, to drive her acts. ms derives no gesture, has no clock and produces no act.

---

## 6. Data, objective, and what pushes towards the ability

- **Data.** The Seamless Interaction **train** split through training/data/loader.py: both people's 65 cleaned features and validity per 100-ms window. Similar real interaction data can enter by the same loader. No data was opened.
- **Batches.** The host's: 64 streams, 600 frames, lives of 4–40 chained interactions of one pair, absences from the labelled synthetic law, state carried and detached between chunks.
- **Loss.** The host's: the masked Gaussian negative log-likelihood of **both people's** features, averaged over the late half (τ/2, τ] at four horizons drawn log-uniformly from 2–30 s, plus 0.01 × the bottleneck's KL (0.01 free bits per dimension), plus K4's terms. **Nothing on g, q, u or the number of starts. No term rewards, scores or selects his expressions.**
- **Why this can carry what the Principles ask.** The state is learned with no label and must be useful for the shared next seconds (1, 2, 10). He is read through her body map under `strong` (3).

**What pushes towards the ability, and how hard:**

| Part | The push | Its weakness |
|---|---|---|
| progress | pays where what follows depends on how long ago something began | the nearest target window starts 1 s ahead, so a run with under about 1 s left tells it nothing. Runs of roughly 2–60 s are the only ones paid; most facial and head movements are shorter |
| pace | pays where tempo at the start predicts the end | same; and a run restarted at every frame needs no pace |
| settings | pay wherever a person's manner beats the last 0.8 s, across absences too | slow linear pools can carry this as well |
| few, distinct starts | **nothing** | the gate can settle at a small constant value: a leaky average |

*Beside, never summed or compared across scores:* `short`, with extra horizons of 0.3–2 s in training, compared on the 2–30 s score only. If progress lives only there, the honest reading is that the project's horizon is the wrong one for this field.

---

## 7. The step: 100 ms, real gaps, synthetic gaps

- **A real frame** is one tick with Δt^f = Δt = 0.1 s under every stance. Starts are per frame: the host resamples live input to 100 ms. In session, line (1) is not rate-invariant.
- **An absence** is one gap-only row: real = 0, m = 0, its seconds from `own_time`. The next real frame is its own row. The same arithmetic serves 3 s, 30 days, and real and synthetic gaps.
- **"Moves":** she finishes what was under way, then rests; nothing new begins with nobody there. **"Only fades":** progress stands still too, and a run resumes on reunion where it stopped; at floor "none" the row is held to the bit. **A stopped clock** is an identity.
- **One person absent, the other present:** the absent one's row starts nothing and runs on.
- **Tracking loss** is absence only if the host's presence says so; validity masks reach E.

### Forward pass (26 lines of code)

```python
# B streams, L rows (real frames, gap-only rows, pads); seats 0 her, 1 him
def rest(F, B): return ones(B, 2, 4), tanh(F.u0_).expand(B, 2, 4, 3)
def tick(F, q, u, xi, m, Df, c, ub):                     # q [B,2,4]  u [B,2,4,3]  xi [B,2,32]  m [B,2]  Df, c [B]
    s = cat([q, u.flatten(2)], -1)                       # [B,2,16]
    a, w = F.S(cat([xi, xi.flip(1), s, s.flip(1)], -1)).split([4, 12], -1)        # line (1)
    g = m[..., None] * -expm1(-DeadZone.apply(a)); G = g[..., None]               # exactly 0 where m = 0
    u1 = (1 - G) * u + G * tanh(w.unflatten(-1, (4, 3)))                          # line (2)
    pace = LO * (HI / LO) ** ((1 + u1[..., 0]) / 2)
    q1 = ((1 - g) * q + Df[:, None, None] * pace).clamp(max=1.)
    cq, cu = c[:, None, None], c[:, None, None, None]    # c = 1 leaves both bit for bit
    return (cq * q1 + (1 - cq)).clamp(max=1.), cu * u1 + (1 - cu) * ub, g
def ms_chunk(F, bt, st, W, cfg):
    B, L = bt.x.shape[:2]; rows = W.rows(bt); T = W.own_time(bt.gap_s, cfg, part='ms', since=bt.gap_since)
    xi, win = F.E(st.win, bt.x, bt.present, bt.is_gap | bt.event)                 # [B,L,2,32]; last 8 real rows
    Df = T.flow + 0.1 * bt.real; c = exp(-rows.r_min[:, None] * (T.clock + 0.1 * bt.real))      # pads: Df = 0, c = 1
    m = bt.present * bt.real[..., None]                  # [B,L,2]
    q0, u0 = rest(F, B); ub = where(rows.pull_on[:, None, None, None], u0, 0.)
    q, u, Q, U = st.q, st.u, [], []
    for t in range(L):
        k = bt.clear[:, t]                               # [B,2]: birth and full drain (1,1); his-only (0,1); else (0,0)
        q, u = where(k[..., None], q0, q), where(k[..., None, None], u0, u)
        q, u, _ = tick(F, q, u, xi[:, t], m[:, t], Df[:, t], c[:, t], ub); Q.append(q); U.append(u)
    q, u = stack(Q, 1), stack(U, 1)                      # [B,L,2,4], [B,L,2,4,3]
    wave = cos(pi * arange(4) * q[..., None])            # [B,L,2,4,4]
    o = einsum('blrkj,blrki->blrkji', wave, cat([ones_like(u[..., :1]), u], -1)).flatten(2)     # [B,L,128]
    h = F.Pi(cat([W.up(o), W.up(xi.flatten(2)), W.seat(B, L)], -1))                             # [B,L,2,256], line (3)
    return W.code(F, gelu(h), bt), st.replace(q=Q[-1].detach(), u=U[-1].detach(), win=win)
```

Not executed (no PyTorch here). `T.flow` and `T.clock` are 0 on real frames. The loss and training step are the host's. AdamW at the host's base rates, clip 1.0; no own parameter group.

---

## 8. Price

Planning arithmetic; nothing was timed.

| | GPU-h |
|---|---|
| State loop: about 35 kernels × 612 rows × 10 µs × 2.7 (with backward) × 7,600 steps | **1.2** per run (EZ2's: 1.3) |
| Host time per run | unknown; hence the record's booking of **13.5** per run until phase 0a times it |
| **ms block:** main 1.0; `no-progress`, `one pace`, `apart`, `J-sm`, `GRU` at 0.2 | 2.0 runs = **27.0** |
| base 184.10 + ms block | **211.10** = 11.43 / 14.07 / 17.59 home days at κ 1.3 / 1.6 / 2.0 |
| *Beside:* `short`; `K8` (8 patterns with one setting each, also 32 numbers) | 2.7 each |

- **Per card.** Base plus a 27.0 block is EZ1's own row base+EY2: 286 h on a 4090, 380 h on a 3090. Borrowed, not derived. Pro rata, the block is about 37 h and 49 h.
- **Memory.** About 1 to 1.5 GB of loop history in fp32 (35 tensors a tick), estimated; the read dominates. It fits 24 GB by these sums. No planner is needed, and there is no scan: line (1) reads the state, so the loop is sequential. EZ2 books a sequential loop too.

---

## 9. What [P-FA1] needs from v10.12 (FA4)

| # | Need |
|---|---|
| 1 | One public entry point; `slot.on_event(form, …)` for birth, full and his-only, landing **before** the row it is dated to, in or at the head of a chunk (`bt.clear` per seat) |
| 2 | Rows as in v10.11: gap-only rows with real = 0; pads as exact identities; `own_time(…, part='ms', since=…)` with `.flow` and `.clock`; `takes_row_time = False` (the slot adds 0.1 s itself); `owns_chunk = True` |
| 3 | Presence **per seat**, and a window of real rows that can be cleared per seat |
| 4 | fp32 leaves q, u; `leaf_scope = untrained_only` (his row is a model of him); `act_draw` cleared; `DeadZone` re-exported |
| 5 | κ_t's entries printed, since it carries the gap flag and log δt to every cell |
| 6 | The rule kind that keeps two forms where an operator row changes meaning; gate rows that report and wait |

**Home-card tests, none run:** `ms.absence_exact` (one row against the same seconds in two: equal within rounding at floor "none"; with a floor, equal after 60 s of flow); `ms.drain_no_refill` (after a his-only drain and an absence under "moves", his row is the start row and hers equals the undrained twin's); `ms.pad_identity` (bit-equal); `ms.adjoint_fd` (autograd of one tick; the rectifier's surrogate excluded); `event.two_chunks`. **Controls that must fail:** m left out of line (1); the drain dropped.

---

## 10. Settings rows (nothing decided; no level is a default)

n.r. = not representable; n.s. = not separable.

| Switch | ms |
|---|---|
| **No-place list**: `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates | no place. A pattern is not a name, and a finished run is no level of `detach` or `letgo.operator` |
| `attn.feeds`; `ache.ages` | no place; no place (nothing records the length of an absence; κ_t's log δt is the host's) |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only: a new start overwrites the settings; n.r.; n.r. |
| `own.time`: absence flow | both stances offered (§7). "Under 'moves' she finishes what was under way and begins nothing. Under 'only fades' it waits where it was" |
| — clock; `gap_replay`; `self_nonarrival` | raw, warped, stopped (identity); no replay; not stated |
| Joint (pull, floor); prior pull | (on, 0) ≡ (off, 0). With a floor: on, the settings go to tanh ũ₀; off, to 0. Both offered |
| Permanence floor | none, 1/week, 1/day, 1/hour, all offered. Placements `solve` and `end` give the same settings under both stances, since no setting sustains itself in an absence: "**under 'moves' and under 'only fades'**, the settings of two pasts differ after an absence by e^{−r_min D} times what they did" |
| **`mourn.drains`, `drain_scope`** | full: both rows to the start, both windows cleared. His-only: exact in her row, **cannot refill in an absence** (P5). Label: "what he already changed in hers stays, and can shape his row when he returns". Neither chosen. A copy from before a drain may lie in the log; nothing reads it |
| `partner_drain`; `partner_maps` | full and his-only representable, neither chosen; no partner map |
| `omission.stings` | n.s.: if his not moving begins anything in her, that was learned |
| `seek.forecast` | "on" n.r.: no act path. Own route prefix; guards score **her** forecast only |
| Singular evening, every level; `keep_singular`; keep criterion | n.s., "off" included; n.r.; none. "One frame can overwrite a pattern's settings; how they were before is then gone" |
| ϑ_N | no site |
| K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents | the host's inputs; K4's masks act before E; no new site |
| Principle 3; D171 | `strong` live; `complete` beside, labelled broader. "One repertoire for both. Mirroring is neither forced nor prevented" |
| What reaches Claude | nothing |

---

## 11. Against other operations

| Operation | Relation |
|---|---|
| Attention | recalls any stored moment by content; ms recalls none and keeps 32 numbers. Attention needs the past kept, and has no run that ends |
| S4, Mamba | their exponential modes compose in parallel; ms cannot. Two such modes and a nonlinear read give progress (§4). Mamba's step size reads the input; ms's pace is stored, as a state-dependent step would be |
| Linear attention, fast weights | associations by key; ms has no key |
| LSTM, GRU, minimal gated unit | the closest relatives. ms = one gate per pattern, plus a ramp that the same gate resets. They have more freedom and may simply win. Tallec and Ollivier 2018 show that learned gates already give quasi-invariance to time warping, so P6 is not a new kind of ability |
| Phased LSTM | an oscillating time gate opens updates; ms's ramp runs once and ends |
| Switching models with explicit durations (RED-SDS, Ansari et al. 2021) | **the closest in idea.** A count of time in the regime grows or resets and enters the switch. ms has several graded patterns at once, two coupled people, no discrete inference, and stores a pace in place of a duration law. It gives no probability for the time that is left |
| NTM, DNC | addressed external memory; not comparable |

**The field.**
- *Time-varying synergies* (d'Avella, Saltiel and Bizzi 2003): each has a learned waveform, scaled by an amplitude and shifted by an onset. In ms the waveform is Π's columns over the cosines, the amplitude is a setting, and the onset is the moment q was put back.
- *Dynamical movement primitives* (Ijspeert et al. 2013): a phase of its own, separate from clock time, with a time-scale parameter. *Probabilistic movement primitives* (Paraschos et al. 2013) allow any phase that increases in time, from 0 at the beginning to 1 at the end, and change speed by its rate; this is q. *Interaction primitives* (Ben Amor et al. 2014) couple two agents through a distribution over such parameters. In ms the coupling is the start law and there is no distribution.
- *Faces:* Chiovetto et al. 2018 found two primitives enough for 11 recorded expressions. The recordings are posed ones from one actor, so this supports "few", not the number 4.
- *Timing set at the start:* in monkeys producing intervals, frontal activity runs at a speed set by input and initial condition (Remington et al. 2018), and its profiles stretch with the interval (Wang et al. 2018). That supports a stored pace as plausible, no more.
- *Against the field:* whether synergies are units of control or a product of the task and the body is disputed (Tresch and Jarc 2009). ms needs no claim about this. Its features are faces, heads and voices, not muscles.

**Originality.** Nothing here is new as a part. New to my knowledge is only the joint form: one gate that restarts a run and writes its pace, one law for two coupled people, with an exact absence. I did not search for exactly this combination.

**Ingredients** (X-files): X1-U6 and X2-I32 (a time scale that depends on the state, here stored); X3-B7 (an absence is one step); X3-B8 (absence is missing data: m on the gate); X2-I2 and X3-A8 (two coupled seats under one law); X1-R1 (him through her body); X3-D1 (forecast objective); X3-D3 through EB6 (the bottleneck). **Left out on purpose:** oscillator banks (X2-I7: they never end and would assume a rhythm); a hazard for the next start (X3-C3: a natural extension, but an added output and loss); attractor dynamics towards a goal (derived, and an act); a sparsity term on starts (it would create the patterns it is meant to find); a key; noise.

---

## 12. The strongest objections I can find

A new field has no parent, so there is no critic's list to answer. The EZ critics' general rules are met where shown.

| # | Objection | Answer | Where |
|---|---|---|---|
| 1 | It is a gated cell with a ramp | granted; `GRU` and `no-progress` decide; the wording rule fixes the label | §4 |
| 2 | "Under way" is lost after a minute, so the field's own idea does not cross an absence | granted; only the settings cross | P3 |
| 3 | The exact hold comes from forbidding starts with nobody there, not from the field | granted; "only fades" gives any family the same | §4 |
| 4 | It holds noise as well as habit | granted; EZ2 defends, ms does not | P3 |
| 5 | The objective does not reward runs | granted; `ms.run_share`, `short` | §6 |
| 6 | A pace of 60 s is not a movement | granted: at slow paces a pattern is "how long ago", and is labelled so | §6 |
| 7 | A floor makes q depend on the cut | only within 60 s of flow; proved and tested | P2 |
| 8 | A drain that arrives inside a chunk is lost (CCEZ2) | `bt.clear` is applied before the row; a control must fail | §7, §9 |
| 9 | Floor sentences must name the stance; a loss may not remove a form (CCEZ1, CCEZ3) | done; both drains' forms stay | §10, §4 |
| 10 | The gradient through a session is unbounded | open; printed | P4 |

## 13. Left open, with the test that would settle each

| Question | Test |
|---|---|
| Do distinct starts and completed runs appear at all? | `ms.start_rate`, `ms.run_share` |
| Does progress help at 2–30 s? | `no-progress` |
| Is it a state of hers? | `apart`; the post-absence loss with rows kept against drained |
| Does the carried manner survive real absences? | not answerable on Seamless; the operator's own logs, if ever |
| Is the sequential loop stable over 600 frames? | `ms.jac_chunk` |
| Four patterns with three settings, or eight with one? | `K8` |
| Every time in §8 | phase 0a |

---

**Sources.** *Checked by web search this session* (bibliography and the point used; abstracts or search extracts unless marked): d'Avella, Saltiel and Bizzi 2003, Nat. Neurosci. 6:300–308 (the model as described in a [2007 review by the same group](https://pmc.ncbi.nlm.nih.gov/articles/PMC4295773)); [Ijspeert et al. 2013](https://infoscience.epfl.ch/record/185437), Neural Comput. 25:328–373; [Paraschos et al. 2013](https://proceedings.neurips.cc/paper/2013/hash/e53a0a2978c28872a4505bdb51db06dc-Abstract.html), NIPS (its paragraph on temporal modulation read); [Ben Amor et al. 2014](https://www.ri.cmu.edu/publications/interaction-primitives-for-human-robot-cooperation-tasks), ICRA, 2831–2837; [Chiovetto et al. 2018](https://is.mpg.de/publications/ecdm2018), J. Vision 18(4):13 (abstract and scattered method lines read); [Tresch and Jarc 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2818278), Curr. Opin. Neurobiol.; [Remington et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6009852), Neuron 98:1005–1019; [Wang et al. 2018](https://link.springer.com/10.1038/s41593-017-0028-6), Nat. Neurosci. 21:102–110; [Tallec and Ollivier 2018](https://arxiv.org/pdf/1804.11188), ICLR; [Zhou et al. 2016](https://www.arxiv.org/pdf/1603.09420), arXiv; [Neil et al. 2016](https://ar5iv.labs.arxiv.org/html/1610.09513), NIPS; [Ansari et al. 2021](https://arxiv.org/abs/2110.13878), NeurIPS (its count variable read). *From memory:* S4, Mamba, LSTM, GRU, NTM, DNC.

**Read in full:** the round's brief; problem-core-operation.md's last section; CCEZ1, CCEZ3, EZ1, EZ2. **Almost in full:** CCEZ2 (not the end of its §13 or its reading list); brief.md. **In part:** report.md (summary, Report 151, the start of Report 150, the open list through about round CG); EZ3, EZ4, EW2, EW3, EW4, EW5, EI3, ER2 (the opening 13–29 KB of each, some with later passages); EB6 (single passages); DI4, DJ2 (openings); the notes riley-2011 and fusaroli-2014 (openings); training/data/README.md and loader.py (most of it); X1, X2, X3 (headings and the entries cited, except X3-D1 and X3-D3, by heading only). **Not read:** the rest of report.md's open list; EZ5 and EZ6 (known through the critics); every other FA design; research/data-prep beyond its file list; no cited paper in full. What §4 says of EW3, EW4, EW5 and EZ4 rests on those partial readings.

**Not verified:** the encoder's and host's parameter counts, 7,600 steps, 612 rows, 10 µs a kernel, the 13.5 booking, base 184.10 and EZ1's per-card row, all taken from the record; the kernel count of 35 and the memory figure are my estimates.

**Every private check run** (in /tmp/claude-0/FA1/; none is evidence):
1. `len.py` (CCEH1's, unchanged) on `displays.md`: 78 / 107 / 89 tokens. `build.py` assembles this file from the same strings.
2. `onestep.py`: one application of lines (1)–(2) after the MLP (a and w drawn, not computed), on 400 independent draws, never fed back. (a) no value outside its bounds; (b) a hand-written reverse step against central differences in q, u, a, w, at least 10⁻³ from the cap and the rectifier's corner, long absences skipped for u: 1,553 comparisons, largest gap 1.2·10⁻⁷; the exact rectifier derivative was used, not the surrogate; (c) largest |∂q′/∂u₁| before the fade 2.07, under the bound 2.51.
3. `sums.py` and one inline sum: parameters, loop time, price, days, cost per frame.

By hand: P1 to P6. No operation was run over more than one step.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
