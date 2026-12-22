# EZ1: code base v10.11 and harness v25 in one file: events happen only at a chunk's head, every absence is counted once, and the EY columns are filed

## Count and length, first

- **Count: three display lines in every supported setting, write form and flag; two in the chain primary.** No displayed line changed. Only the harness part (§B) is exempt from the count.
- **Length against the parent (EY1, v10.10): the same, 2,954 tokens over 28 display blocks (2,966 de-glued). 0 tokens added. Neither longer nor shorter.**
- The five blocks below were copied from EY1 by script and recount as (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156, so **S = 273 and C = 354**. The other 23 blocks are EO1 §A's. I did not recount them; the two totals are CCEX1's and CCEY1's figures.
- **Counting convention:** CCEB1's display lines, through CCEN1's R-N1, CCEO1's R-O1 to R-O6, CCER1's state-rule column and CCES1's R-S1, on CCEH1's script.

Designer EZ1, round EZ, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EZ1 of op-round-EZ/00-brief.md. It deepens EY1 and files what EY2 to EY6 need.

**What governs what.** This file replaces EY1's text for time, planners, events, the chunk loop, groups, the scheduler, the leaf scopes, the floor sentences, the prices and the new fields' columns. These EY1 sections stand and are not reprinted: §2.1's `run_guard` (its revision string becomes v10.11; one case added in §4.3), §4 (`engine/sm/step.py`, sha-256 first digits `e5018df018336b2c`), §6.1 (tolerances), §6.4 (complex leaves). An owner's file governs its own module.

**Order:** the equations; CCEY2's seventeen rows (§1); time (§2); events (§3); planners, groups, scheduler, guard, scopes (§4); floor sentences (§5); where EZ2 to EZ6 attach (§6); every objection with its repair (§7); code, size, data, recipe, comparison (§8 to §14); harness v25 (§B); reading and private checks (§C).

---

# §A. Code base v10.11 (at most three equations per setting)

## The three equations

v10's, verbatim: the two primary settings and the shared read.

### Setting S: size decides

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

### Setting C: certainty decides

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

With `write_form = slot`, EF1's per-slot forms: Λ_t = Λ̄_t + Σ_i diag(π^i) Ǎ^i; M_t = M̄_t + Λ_t^{⊙−1} ⊙ Σ_i (diag(π^i) Ǎ^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Line (3), the read (shared by S, C, chain, both write forms, both store settings, and `events = channels`)

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

**Hosted settings, by section and hash in their owners' files.** Token counts on the written-out footing, from the EY critics; each has three display lines. None is restated here.

| Column | Tokens | Column | Tokens |
|---|---|---|---|
| [P-EY2] rn; rn·𝒮; cell `free` | 287; 587; 296 | [P-EY5] main; V-SSM; V-split (**parked**) | 343; 305; 359 |
| [P-EY3] PH; PH-u; ph·𝒮 | 457; 505; 751 | [P-EY6] A; B; J-iv-a; J-ta″ | 541; 749; 792; 723 |
| [P-EY4] J-nf; nf·𝒮 | 394; 694 | CCEY3 §4.5's one row of pools per person | 302, with its proofs unchecked (EZ3) |
| [P-EW2] J-sm; J-sm·𝒮 | 312; 612 | [P-EW3], [P-EW4], [P-EW6] | as EY1's table |

### In words

- What she does is unchanged: no line moved.
- **When a life begins, or when the operator empties something, it now really happens, in every family.** Before this version the slow manifold, the exchange state, the reaction network and the field would have ignored it.
- **An absence is counted once,** however many rows it is cut into and whichever clock the operator picks.
- **Every price says how much of it was derived and how much is a booking** that waits for one measurement.

---

## 1. CCEY2's seventeen rows (0 display tokens each)

"Closed" means closed on paper: written, parsed, and checked by hand. Nothing was executed.

| # | Row | v10.11 | Test | State |
|---|---|---|---|---|
| **1** | EW3's flag; one-row rule; EW5's `Dc`; `dur` to `gap_substep` | EW3 main `False`. **Only a family that folds the gap into its first real frame may take `row_time`; today that is EY5 alone** (§2.2). B reads `d.clock + DT·real`; C's `gap_substep` reads `d.clock` alone. The loop passes `dur` (§8) | `own_time.gap_once`, with two controls that must fail | closed |
| **2** | Events inside a chunk | the iterator cuts; the event is the first act of the next chunk (§3) | `event.two_chunks`, `drain.blind_after`, a dead-drain control | closed |
| **3** | Planner signature | `slot.planner(gaps, L, *, snap, rows)`; the plan type is the family's; the host reads `src`, `pad`, `frame_tick`; plan rows are k·B (§2.3) | `plan.wrapper_equal`, `plan.rows_multiple` | closed |
| **4** | EY4's four-value snapshot after the clip | one after-step order: optimiser, projection, weight average, snapshot (§4.1) | `nf.clip_before_snapshot` | closed |
| **5** | State leaves | `leaf_dtype` ∈ {fp32, fp64, complex64 as pairs}, declared per part; snapshots, seals, hashes and `tree_where` keep it | `leaf.fp64_roundtrip`, `leaf.complex_roundtrip` | closed |
| **6** | One `GroupSpec` | §4.1 | `opt.groups_applied` | closed |
| **7** | EY3's gap-gradient hook, clip-share rule, port-shut counter, alive bars | hook and bars are the owner's, registered by name; the counter is a state leaf that counts **real** rows only and is set by the event (§3.3) | `ph.gap_weight`, `ph.drain_blind`, `ph.cells_readable` | host side closed; text EZ4's |
| **8** | EY3's data-scaled start breaks `is_fresh()` | fresh means: optimiser step 0, and the weights' hash equals the one recorded right after `init(seed)` **and** the declared calibration batch. That batch's id and the scaled value are in the run header | `guard.fresh_after_calibration` | closed |
| **9** | EY5's needs | `W.step_time` is the registered name of `row_time(own_time(…))`, fp64. Its class keys never change inside a chunk, because events never do. Three seeds and the no-state corner are cells | `ey5.gap_split`, `event.two_chunks` | closed; the line is parked |
| **10** | A rule that reads a loss | a kind of its own, `parks_design` (§4.4) | `rules.kinds` | closed |
| **11** | Leaf scopes | three names (§4.3) | `guard.leaf_scope` | closed |
| **12** | `partner_drain` as an event | the same event, with the form the operator's row names, reaching state and window per seat (§3.2) | `drain.window_cleared` per family | closed |
| **13** | Scheduler | `finish` stops at every registered point; one restart rule (§4.2) | `rules.finish_points`, `group.same_rule_outcome` | closed |
| **14** | Guard | callable stage counts, `close_frame`, short closing ages, a `cancels` kind, J-iv-a's `max_delay` ≥ 642, a third outcome, `per_stream_grad` (§4.3) | `guard.gated_bound`'s own cases | host side closed; the lists are EZ6's |
| **15** | Routes and row texts | B.7, B.10; the owner's number wins | `slot.conform.routes`, `rows.no_empty_cell` | closed |
| **16** | Host time; `nf.synthetic_hold` | `perf.block_profile` prints three numbers per block (B.2); the stage is registered, its rules hashed before it runs | `perf.block_profile` | closed; every time unmeasured |
| **17** | Names and cells | `bt.Delta` retired for `bt.gap_s`; aliases raise | `names.aliases` | closed |

---

## 2. Time

### 2.1 The functions

```python
# harness/time.py
class Durations(NamedTuple): raw: Tensor; clock: Tensor; flow: Tensor               # [...,1], [...,1], [...,d_part]
def own_time(gap_s, cfg, *, part, since=0.):                                        # gap_s [...,1] fp64: seconds of absence run by THIS row; since: seconds already run before it
    D = cfg.kappa_u(since + gap_s) - cfg.kappa_u(since)                             # registered, monotone, kappa_u(0) = 0: pieces of one absence sum to the whole at every clock level
    go = cfg.stance.moves & cfg.slot.declares(part, 'moves') & ~cfg.held(part)      # one stance per stream; [...,d_part] bool
    return Durations(gap_s, D, torch.where(go, D, 0.))
def row_time(d, real):                                                              # ONLY for a family whose first real frame holds the gap and the frame in one step
    return Durations(d.raw, d.clock + DT * real, d.flow + DT * real)                # DT = 0.1; real [...,1] in {0,1}: a pad adds nothing
def step_time(bt, part): return row_time(own_time(bt.gap_s, bt.cfg, part=part, since=bt.gap_since), bt.real[..., None])     # EY5's name for the same thing
def tick_plan(bt, slot, cfg, *, part, snap=None):                                   # returns the OWNER's plan type; the host reads only src, pad, frame_tick
    rows = W.schedule_rows(bt, slot)                                                # per stream: floor rate, slot.floor_at, pull bit; schedule values, never learned ones
    d = own_time(bt.gap_s, cfg, part=part, since=bt.gap_since)
    gaps = [{t: (d.clock[s, t].item(), d.flow[s, t].max().item()) for t in bt.gap_rows(s)} for s in range(bt.B)]
    pl = slot.planner(gaps, bt.L, snap=snap, rows=rows)                             # plan rows M = k*B, in the order (stream, field)
    k, r = divmod(pl.src.shape[0], bt.B); assert r == 0 and k >= 1, slot.name
    real = bt.real.repeat_interleave(k, 0)                                          # [M,L] bool
    dead = (pl.src < bt.L) & ~real.gather(1, pl.src.clamp_max(bt.L - 1))            # the frame tick a planner appends for a row that holds no frame
    return replace(pl, pad=pl.pad | dead)                                           # pads are exact identities in every owner's step
```

- **`since` is new.** Two things can cut one absence into rows: the end of a chunk and an event inside the absence. With a warped clock, κ_u(D₁) + κ_u(D₂) is not κ_u(D₁ + D₂). So each piece takes the difference κ_u(since + piece) − κ_u(since), and the pieces add up exactly in real arithmetic. At `since` = 0 this is EY1's formula to the bit, because κ_u(0) = 0.
- **Planners used to add a real 0.1 s tick for every row, pads included.** That was harmless while pads came only at the end of a life. After a cut, a pad is followed by more of the same life. `dead` turns such a tick into a pad. No owner's step changes, and EY1 §4's text and hash hold.
- "Only fades" and "stopped" give what EY1 §3.1 states. Live, a change of the row applies from the next absence and is logged (EY1 §3.4).

### 2.2 Who gets its 0.1 s from where

A row can hold an absence, a real frame, or both. **Rule: each second is given to a part by exactly one row.**

| Family | Absence and frame are | The frame's 0.1 s comes from | `row_time` |
|---|---|---|---|
| J-sm and joins, J-ps·sm, J-sm·cat, EY2, EY3, EY4 | separate ticks of the plan | the plan's real tick | no |
| **EW3 main** | an absence row, then a frame row | `inp.dt`, chosen by `inp.absent` (EY6 §2.1) | **no (corrected)** |
| EW4's categories, act lines | an absence row, then a frame row | `inp.dt` | no |
| the body, wherever hosted | composed into one pair | `composed(dt = 0.1)` | no |
| **EW5 B's fades** | **one row; no absence row** | **its own line `Dc = d.clock + DT·real`** (EY6 §2.3) | no: the same sum, written by the owner |
| EW5 C's map | `gap_substep`, then the frame | `d.clock` alone in the substep; `DT` in the frame | no |
| **EY5** | folded into one row | `W.step_time` | **yes, the only one** |

**Test `own_time.gap_once`** (phase 0b, every hosted family and part). One stream, one absence of D seconds and one real frame. The test counts, at the point of use, the clock and flow seconds each part receives over all rows. They must be κ_u(D) + 0.1 of clock, and the row's flow share + 0.1 of flow. It repeats with the absence cut in two by a chunk's end and in two by an event.
*By hand, clock at κ_u = identity:* EW3 main gets D on the absence row and 0.1 on the frame. EW5 B gets D + 0.1 on one row. EY5 the same. A plan family gets ΣD_k + 0.1.
**Controls that must fail:** EW3 main with `row_time` applied (it receives 2D + 0.2), and EW5 B without `DT·real` (it receives D, and 0 on every in-session frame). EY1's `own_time.frame_unmoved` passes the second one, since a fade of 0 s does not depend on the stance. Both tests are therefore kept.

### 2.3 Planners

| Family | Planner | `rows` it reads | Snapshot | Plan rows |
|---|---|---|---|---|
| J-sm and joins | EW2's `sm.plan` | none | τ̂ at the absent input | B |
| EY2 | `rn.plan`, ratio 1.25 | floor rate, `rn.floor_at` | none | B |
| EY3 | doubling grid | none | none | B |
| EY4 | `nf_plan`, one plan per field | floor rate, `nf.floor_at` | **four** τ̂, after the clip | 4B |

The host asserts nothing else about a plan. EY1's `grid_plan` helper is withdrawn: both grids are now their owners' text. A floor above 0 without a placement raises, naming the row.

---

## 3. Births and drains: one rule for every family

### 3.1 The rule

> **An event happens only at the head of a chunk.** The host cuts a stream's chunk where an event is due and fills the rest of that chunk with pads. The next chunk opens with the event, applied by one function, before the family sees a single row.

An event is a birth, a drain in any form the family can represent, or a change of partner carrying the drain form the operator's row names (none is a form). EY5's new key is how that family carries out a drain; it is not a separate event.

**Why this and not an event tick inside the plan.** A tick would have to reach the encoder's window, the plan, the scan, the body's pair, the keys and the chunk-wise caches of every family separately. That is six places to forget. A chunk's head is one place, and all families already accept a carried state there.

**Dating.** An event has a frame and `at`, the seconds of the preceding absence that come before it.

| Dated to | What is run |
|---|---|
| between two frames | cut there |
| the start of an absence (`at` = 0) | event, then the absence, then the frame |
| a return (`at` = D), e.g. a change of partner | the absence as a **gap-only row** at the end of the old chunk; then the event; then the frame |
| inside an absence | the first piece as a gap-only row, the event, the second piece with `since` set |

Live, a chunk is one row, and the same function runs before it.

### 3.2 The code

```python
# harness/iterator.py -- host only, on the schedule; a stream is a chain of lives
def cut(s, pos, L):                                                # s: schedule of one stream; pos = (next frame t, seconds of its absence already run, index of the next event)
    (t, since, k), rows, head = pos, [], ()
    while len(rows) < L and t < s.T:
        e = s.events[k] if k < len(s.events) else None             # sorted by (e.frame, e.at); e.at = seconds into the absence that precedes e.frame, 0 if none
        if e is not None and e.frame == t:
            if e.at > since: rows.append(GapRow(t, since, e.at)); since = e.at      # the absence up to the event: a pad that carries seconds
            if rows: break                                         # an event never lies inside a chunk: it waits for the next chunk's head
            head, k = head + (e,), k + 1; continue
        rows.append(RealRow(t, since, s.gap[t])); t, since = t + 1, 0.              # what is left of the absence, then the frame
    return pad_rows(rows, L), head, (t, since, k)                  # pads: real = 0, gap_s = 0; targets, masks and keys are indexed by the frame t, never by the chunk row
# harness/events.py -- device side; the ONE place where a birth or a drain changes anything
FORMS = ('birth', 'full', 'his', 'his_wide')                       # his_wide: an owner's second his-only scope
def apply_events(slot, st, head, W, cfg):                          # called once per chunk, before the family sees a row; inside autograd, so a learned birth value gets its gradient
    for e in head:                                                 # collated over streams; usually none; schedule order; e.rows [B] bool, e.form in FORMS
        if e.form not in slot.event_forms: raise EventForm(slot.name, e.form)       # not representable: raises at configuration, never a silent no-op
        W.snapshot_before(slot, st, e)                             # live: the whole state, hashed; training: the event's id only
        new = slot.on_event(e.form, st, W.rows(e), cfg)            # the owner's values: birth point, his seat, a new key ...
        new = new.replace(win=W.clear_window(st.win, seats=(0, 1) if e.form in ('birth', 'full') else (1,)),      # values and validity
                          ring=W.clear_ring(st.ring, slot, e.form), late=W.clear_late(st.late, slot, e.form))     # rows still waiting to be written
        if e.form in ('birth', 'full'): new = new.replace(act=NULL_ACT, trk=W.keep.fresh(st.trk))
        st = tree_where(e.rows, new, st); W.log.event(slot, e)     # event.count reads this
    return st
def body_pair(body, x, bt, d):                                     # every chunk-wise body call; the module of record is unchanged
    A, B, l = body.composed(x, W.like(bt.gap, x), D_flow=d.flow)   # a real row: the owner's pair, bit for bit; shapes by EX2's contract
    one = ones_like(d.flow[..., :1]); Ag, Bg, _ = body.coef(body.x_abs.expand_as(x), one, D=d.flow)   # the absence alone
    r, g = W.like(bt.real, x), W.like(bt.gap, x)
    return where(r, A, where(g, Ag, 1.)), where(r, B, where(g, Bg, 0.)), l           # gap-only row: the absence; plain pad: identity
```

**Traced by hand,** birth at frame 300, L = 600: rows 0 to 299, then `rows` is not empty, so the loop stops and 300 pads follow. The next call finds the event with no rows yet, takes it to the head, and goes on from frame 300. If the event falls exactly on a chunk boundary there is no pad. A gap-only row and the rest of the same absence carry different keys, because a key holds (stream, life, frame, piece).

**Five things a cut would break if left alone,** all host-side:
1. *The last real row is no longer the last row.* `E.window` returns the last eight **real** rows; after a gap-only row it is the cleared window. Otherwise a his-only drain would keep eight pads as "her half".
2. *Plans tick on pads.* §2.1's `dead`.
3. *The body ages on pads, and misses a gap-only absence.* `W.body_pair` for chunk-wise calls; `W.body_tail` applies the same absence pair in the per-frame loop. On real rows both return the owner's own values.
4. *Rings and stores must not take a pad for a frame.* `ring_push` receives `gap | ~real`, not `gap`. `W.k4mask`, evidence and writes are zero where `real` is 0.
5. *The loss.* Its mask is `real` and the loader's validity. Targets are read from the recording by frame index, so a cut does not shorten the 2 to 30 s ahead. A target never crosses a birth.

**A birth value learns** (c₀, x₀, z̃₀, the body's rest and the others) because the event runs inside autograd at the head of a chunk that has a loss.

### 3.3 What each family does with a form

n.r. = not representable: the form **raises at configuration**. It is never a silent no-op.

| Family | birth, full | his-only |
|---|---|---|
| J-sm, EY2, EY4 | their birth value, whatever the pull | n.r. for the joint state |
| their body joins | as above; the body by its own row | on the body only, EU2's two forms, none chosen |
| **EY3, ph·𝒮** | x₀ | his seat, fitted to the room; the port free, or shut for 8 **real** rows by a counter in the state; none chosen |
| EY5 (parked) | m₀, new keys | new key for his class, or for his class and the pairs; none chosen |
| **[P-EZ3]** | its birth value | his row of pools, if EZ3's text holds |
| EW3 main, J-ps·sm | keyed draws from the population cloud | n.r. |
| EW4 and joins | Ξ₀; ring and buffer cleared | EX1 B.10b's form (ii), offered; form (i) n.r. |
| EW5 A, B, C; EW6's lines; J-iv-a, J-ta″ | as their owners file | as their owners file; none chosen |

**On the same event, in every family,** the seat's eight-frame input window is cleared (both seats for a birth or a full drain, his for a his-only one). So are the rows still waiting to be written:
- `W.clear_ring` empties a full ring at a birth or full drain. On a his-only drain it zeroes his typed row and every exposure he contributes to in the δ waiting rows. Without this his conduct from before the drain would be written up to δ frames after it.
- `W.clear_late` does the same for late writes waiting for their outcome window (J-iv-a, the record lines).

This is a consequence of the drain, not a scope of its own, and it is printed on the row.

**Label beside the drain row:** "In training, no gradient passes through an event, as at any chunk boundary. What a family learned before it is not undone."

### 3.4 Tests that fail on a dead drain

All in phase 0b, on untrained copies and synthetic inputs, **for every family and every form it declares**. A check that reads a forecast never runs on a trained copy.

| Test | Asserts |
|---|---|
| **`event.two_chunks`** | a stream with a birth at frame 300 gives the same outputs and state as two separate chunks. Bit for bit where batch shapes match, else `num.tol('one_step')` per row |
| **`drain.blind_after`** | two lives with different pasts, **first shown to differ on the frame before the event**. After a full drain, state and next output are equal to the bit. After a his-only drain the pasts differ only in his frames and what the owner declares as staying hers is copied from one to the other; his part, his window, his waiting rows and the next output are then equal |
| **`drain.window_cleared`** | his eight rows hold a marker value before the event and none of it after; her eight rows are untouched |
| **`event.count`** | events applied = events scheduled, per stream, over a schedule with two events on one frame, one at a return and one inside an absence |
| **`pad.identity_all`** | a chunk with 300 pads after a cut returns the state it had at its last real row, bit for bit, body included |
| `event.live_equal` | chunks of one row and chunks of 600 apply the same events at the same frames |

**Three controls must fail:** (1) EY1's loop order, with the drain inside the per-frame loop, on J-sm; (2) a slot whose `on_event` returns the state unchanged; (3) a slot that resets its state and keeps the window. If any of them passes, the tests are wrong and nothing starts. EY5's exact claim covers the open loop only; its `blind_after` reads "unreadable", with the sizes still present (its six-item label).

### 3.5 What cutting costs

*Sums, planning figures.* The mean interaction is about 2,237 frames (4,016 dyad-hours over 64,619 interactions). A birth wastes 300 rows on average. In the single-interaction first 15 % of training that is about 12 % of the rows; with chained lives of about 22 interactions it is about 0.6 %; over a run, about 2.3 %. Drains add 300 rows each only where the operator's training row draws them. The alternative that saves these rows is the event tick, with six places to maintain. If `perf.block_profile` shows more than 5 % pads over a run, the iterator may pack lives by length, which changes no value.

---

## 4. Groups, scheduler, guard, scopes, rules

### 4.1 Optimiser groups, and one order after each step

```python
# harness/groups.py
class GroupSpec(NamedTuple): name: str; params: tuple; lr_mult: float | None; lr_abs: float | None; wd: float; clip: float | None    # exactly one of lr_mult, lr_abs
def build_groups(slot, base):                                      # the schedule's shape (warm-up, cosine) multiplies both kinds of rate
    G = slot.groups() + [rest_of(slot, base)]; seen = [id(p) for g in G for p in g.params]
    assert len(seen) == len(set(seen)) == n_params(slot)           # opt.groups_applied: every parameter in exactly one group
    return G                                                       # a group with its own clip is left out of the global norm
def after_step(slot, opt, W):                                      # one order, for every family
    opt.step(); slot.after_step_project()                          # e.g. EY4's clip of alpha; identity elsewhere
    W.ema.update(slot); slot.snap = slot.snapshot() if slot.wants_snapshot else None     # last, so a plan never reads an unclipped value
class OneCard:
    def _to(s, run, stop):
        while run.step < stop:
            run.load(); run.train_to(s.reg.next_point(run.step, stop))               # never jumps over a registered point
            run.record(s.reg.stats_at(run.step)); run.checkpoint(); run.release()
    def read(s, run, what): s._to(run, s.reg.step(what, run)); return run.stat[what]
    def restart(s, out):                                           # one outcome for the whole compared group
        for run in s.group:
            run.outcome = out
            if out.group in run.group_names: run.reset(step=0, stat={}) # a twin without that group would only repeat itself: it keeps its checkpoint
    def finish(s):
        assert len({sha(run.outcome) for run in s.group}) == 1     # group.same_rule_outcome
        for run in s.group: s._to(run, run.gate_steps)             # still stops at every registered point
```

| Group | Rate | Weight decay | Own clip |
|---|---|---|---|
| EY2's ã | ×10 | none | yes |
| EY3's g output layer | ×3 | none | no |
| EY4's {α, κ̃} | 10⁻³, absolute | none | yes |
| EY5's gates; ω | 10⁻³, absolute; ×1 | none; as base | no; yes |
| the body's ladder | ×1, or ×10 after its one read | as base | no |
| the rest | ×1 | the record's | the global norm of 1.0 |

These are the owners' values, engineering, never chosen by loss.

### 4.2 The scheduler

`_to` is the only place that trains, so neither `read` nor `finish` can jump over a registered point. EY6's second read after a restart is therefore recorded. **One restart rule:** the whole compared group gets one outcome and one hash. Members that hold the group concerned restart from step 0 with the same seeds. A member that does not hold it (V-N, for the body's ladder) would repeat itself exactly, so it keeps its checkpoint and only its outcome record changes. EY6's text ("the whole group restarts") and EY1's assertion then agree.

### 4.3 Guard and leaf scopes

- **`gated_bound`:** EY1 §2.1's text with one line changed, `T += d(T) if callable(d) else d`. An infinite count ends the path as "not reached".
- **New members:** `life.sched.close_frame(T, h)`; `closing_ages` as an argument of `W.synthetic_lives` beside `ring_len`; group kinds `moves` and `cancels`. A `cancels` group has no yes/no claim, and a failure of `guard.act_reader` there prints **names only, never a size**.
- **J-iv-a's `max_delay` is at least 642** (CCEY1 EY6-3: β can first open at the last lag). Its 660-frame window covers it. **A third outcome, "gate did not open inside the window", is neither pass nor fail**; the row keeps "late gated effects not certified on sparse lives" where it occurs.
- **`W.body.per_stream_grad(steps)`** returns the ladder statistic's input. The unit of counting (life or person) is EZ6's; the host supplies both ids per stream.
- **`guard_ring_len`** and EY1 §5's `ring_push` hold, with three additions: `ring_init(..., device, dtype)`; every `arange`, `zeros` and `one_hot` takes them from `ring.src`; `assert gap.shape == (B,)`, since a [B, 1] gap would broadcast to [B, B].

**Leaf scopes: three names, one per family.** An owner declares; the host checks only that it is one of the three.

| Name | State bits (moved: yes or no, never how much) | Anything that reads a forecast | Families |
|---|---|---|---|
| `any_copy` | any copy | any copy | the map family and others whose certificates already run so |
| **`bits_any`** | any copy | **untrained copies only** | EY2, EY4, EY5: joint states, where no part is a model of him |
| **`untrained_only`** | untrained copies only | untrained copies only | **EY3** (his seat is her model of him), EW3 main and J-ps·sm |

On a trained copy of a `bits_any` family, `run_guard` runs with the state groups only: every group that reads a forecast is dropped before the forward pass, and no read is computed.

EY1 said an owner may narrow a scope and not widen it. That sentence is replaced: the split above is what CCEX3's E1-7 asked for.

### 4.4 Kinds of rule

| Kind | May read | May do |
|---|---|---|
| `engineering` | steps, gradients, counts | change a rate or restart a compared group, once |
| `reports` | anything | print to the operator |
| **`parks_design`** | a loss | withdraw a **designer's claim** or stop spending paper rounds on it. **It touches no operator row, no set, no level** |

`parks_design` holds EY5's table, EY2's N1 and EX6's older ending rules. Their closing words are one sentence everywhere: **"parked, untested. No paper round is spent on it. The operator can reopen it at any time. Nothing is asked."** Where the test did run, "untested" is replaced by its result. An admission rule never removes a part of a set the operator chose: for Z11's J-vp-n it reads "report to the operator; do not drop a part of a set he chose".

---

## 5. The permanence floor: one sentence per kind of state

Levels the record lists: none, 1/week, 1/day, 1/hour. **None is chosen, and no placement is chosen.** Changes from EY1 are marked ▲.

| Kind of state | Families | What a floor does |
|---|---|---|
| **An added fade on a state that cannot expand** | J-sm, J-sm·cat's z, J-ps·sm's cloud, ▲ **with `sm.lip` = one only** | "Two different pasts come together at least as fast as e^{−r·D}. With a floor there is one resting point, and it depends on the pull." |
| **A lower bound on a learned rate** | the map family, EQ6, EW3 main, J-ps·sm's weights, EW5 B's and C's maps, the act tables and banks | "Nothing here can be learned to last longer than about 1/r." |
| **The categories' mass** | EW4 and its joins | "It sets how fast a category dies, never which one. At pull on, the inherited ones persist." |
| **Not reached** | EW5's body, also inside every join; A's ring | "The floor does not reach this." |
| ▲ **A fade after each exchange** | EY3's PH | "Applied at every tick on the clock. At pull off, nothing is larger than e^{−r·D} of what it was. At pull on, the end point also depends on the flow between ticks." |
| ▲ **The same, with an own source** | **PH-u** | **"The floor lowers what is stored; the learned source can put quantity back. No rate of fall is promised."** |
| ▲ **A state that can sustain itself** | EY2, EY4, and J-sm's arm `sm.lip = free` | see the two placements below. "**Neither bounds what is held while the two are together.**" |
| ▲ **An added rate on each coordinate** | EY5 | "What two pasts differ by **in the state** falls at least as fast as e^{−r·D}, on top of the learned rate. **The read divides size out: the floor weakens old content against new content; it does not by itself weaken the read of old content.**" |

**The two placements, both real floors with different meanings:**

| | `solve` (EY2), `each` (EY4) | `end` (both) |
|---|---|---|
| Meaning | the floor competes with what sustains the condition | the floor acts once, when he returns |
| EY2 | "at exactly its rate. A condition that sustains itself faster than the floor fades it can outlast any absence" | "any two pasts differ by at most 2e^{−r·D} per pool" |
| EY4 | "a slow floor does not end a standing peak". **"The floor acts only up to each field's horizon"**: 3,277 time constants live, so at birth about **55 minutes, 2.7 h, 9.1 h and 27 h** for the 1, 3, 10 and 30 s fields. In a long absence some fields are still fading and others have stopped | "at reunion nothing differs from its point by more than e^{−r·D} of the radius" |
| Beside the record's words | "the reported arm; it does not match what this row has meant so far" | "matches what this row has meant so far, **for one absence**" |
| Printed limit | EY2 §4's condition | "**The floor acts once per absence. Between absences the condition can form again. Many short absences do not add up to one long one**" |

A sentence saying that something is held must name the placement it was measured under.

**Glossary, one line.** In EY2 to EY4 and their joins, "held" means *kept through a long absence under "moves"*. It is not the keep code's hold.

---

## 6. Where EZ2 to EZ6 attach

EY1's Y-1 to Y-5 are filled by EY6's texts (with §2.2's flag and §4.3's corrections), Y-6 to Y-9 by EY2 to EY5. **Y-6's "own-source term" was an error: the own source is EY3's.** An unfilled point raises and names its owner. I read none of the EZ files; they are written in parallel.

| Point | Owner | What attaches | What it must fit | Until then |
|---|---|---|---|---|
| **[P-EZ2]** | EZ2 | `engine/rn/`: step, adjoint, plan, birth, drain, read, loss, and rn·𝒮; supersedes [P-EY2] | §2.3; `on_event` for birth and full; `leaf_scope = bits_any`; fp64 leaf | [P-EY2] |
| **[P-EZ3]** | EZ3 | one row of pools per person; a his-only form | §3.3; its own scope, since his row may be a model of him; **no price in any set until filed** | raises |
| **[P-EZ4]** | EZ4 | EY3 and EY4 repaired; `nf.synthetic_hold` | §1 row 7; the port counter counts real rows; `nf_plan`'s 4B rows | [P-EY3], [P-EY4] |
| **[P-EZ5]** | EZ5 | **the one need-read text** for rn·𝒮, nf·𝒮 and ph·𝒮, with one sham, one hold test and the joins' cells | host side below | the owners' three texts, which must agree to the bit (`need.read_equal`) |
| **[P-EZ6]** | EZ6 | build map, one command per step, the list of gate numbers, stop and resume, both run orders by day, the two path-list rows, the ladder's units | `perf.block_profile`'s fields (B.2); §4.2's `_to`; §4.3 | EY6's text with §4.3's labels |

**The one need-read text: what the host does and does not hold.** There is one module, `engine/body/need_read.py`, owned by EZ5. The host imports it and tests three things: `need.module_of_record` (every join and J-sm·𝒮 call the same object), that it is called with the body's `lack` and one `need.derange` index per chunk, and that it returns the read unchanged to the bit when every need is met. This file writes no formula for it. A join's file that still holds its own copy raises once EZ5's is attached.

**The build map is EZ6's.** §8 lists only which files this version changes.

**When an EZ file is filed,** its column supersedes the EY column after its count is confirmed and its 0b group has passed. On its own module the EZ file governs. A join is a new column and inherits nothing.

---

## 7. Every objection from the EY critics against EY1, with its repair

| # | Objection | Repair | Where |
|---|---|---|---|
| **CCEY1** | | | |
| **EY1-1, serious** | EW3 main takes `row_time`, so it gets the gap twice | `False`; the one-row rule; `own_time.gap_once` | §2.2 |
| EY1-2 | an own-source term is credited to EY2 | it is EY3's | §6 |
| EY1-3 | columns, planner and prices are the EX ones | the EY ones filed | §2.3, B.1, B.10 |
| EY6-3 (host part) | `max_delay` 640 is two frames short; the context may carry longer | ≥ 642 and a third outcome | §4.3 |
| **CCEY2** | | | |
| **Y1-a, serious** | births and drains inside a chunk never reach plan families | events only at a chunk's head | §3 |
| **Y1-b, serious** | the planner's signature is too narrow | widened; family-owned plan types | §2.3 |
| Y1-c | `gap_substep` lacks `dur` | passed, on the gap rows | §8 |
| **Y1-d, serious** | `finish` skips registered points | one training function that cannot | §4.2 |
| Y1-e | restart contradicts the hash assertion | one outcome per group; only holders reset | §4.2 |
| Y1-f | two scope modes, three needed | three names | §4.3 |
| Y1-g | the ≈ 55 GPU-h bound on EX6 was credited to CCEX1 | **it is CCEX2's**; the line is dropped with EX6's price | B.1 |
| consumers | EW5 B's fades are missing | added, with a failing control | §2.2 |
| ring | shape of `gap`, device, waiting rows after a his-only drain | stated | §3.3, §4.3 |
| EW5's lead-in to prices | host time counted four ways | one booking; loop printed apart | B.2 |
| rows 1–17 | one list | one table | §1 |
| **CCEY3** | | | |
| E1-1 | EX4's "moves" label dropped; now known to hold only in part | EY2's ordered label; for `free`: "may cycle, and may depend on the tick length" | B.10 |
| E1-2 | "the total cannot grow" is false for PH-u | "PH only" | B.10 |
| E1-3 | EX5's pull sentence is superseded | EY5's: the pull moves the destination only | B.10 |
| **E1-4, serious** | PH-u needs its own floor sentence | added | §5 |
| E1-5 | `sm.lip = free` sits in the wrong kind | moved | §5 |
| E1-6 | EY4's horizon; an end floor acts per absence | both added | §5 |
| E1-7 | a phrase reads as a question to the operator | replaced | §5 |
| **E1-8, serious** | EX5's floor sentence is true of the state, not the read | reworded | §5 |
| **E1-9, serious** | dead drains look live | §3's rule, tests per family, three controls that must fail | §3 |
| **E1-10, serious** | EW3's gap counted twice | as EY1-1 | §2.2 |
| E1-11 | B's consumer line; the old test would pass the wrong program | line and control | §2.2 |
| E1-12 | none | kept | — |
| §3.2's merges | floor, `partner_drain`, labels, routes, scope, cells, one call name | all merged | §4.3, B.4, B.7, B.10 |
| H3 | "held" has two meanings | glossary line | §5 |
| **E4-1, serious (EY4's label)** | under `each` the floor stops at a horizon | the four horizons on the row | §5 |
| §7.1, E2-4, E6-1 | ending rules; a rule that drops part of a chosen set | `parks_design` and its wording | §4.4 |
| E6-2 to E6-5 | EY6's labels | B.8; names only | B.8, §4.3 |

**Found while writing, by no critic:** pads would tick in every plan family and age the body (§3.2, items 2 and 3); the encoder's window would hold pads after a cut (item 1); a warped clock is not additive over pieces of one absence (§2.1). All three are repaired above.

---

## 8. Code structure and the chunk loop

```
harness/time.py        own_time with since; row_time, step_time; tick_plan with dead ticks        (§2)
harness/iterator.py    cut; GapRow, RealRow, pad_rows; keys by (stream, life, frame, piece)       (§3)
harness/events.py      apply_events, body_pair, body_tail, clear_window, clear_ring, clear_late   (§3)
harness/groups.py      GroupSpec, build_groups, after_step, OneCard; EX2's group_rules            (§4)
harness/gated_bound.py EY1's text, one line changed;  harness/guard.py: scopes, third outcome     (§4)
harness/ring.py        EY1 §5 with device, dtype and the shape assertion                          (§4)
harness/rules.py       the three kinds                                                            (§4)
engine/hosted/         ey2 to ey6 as filed; attachment points ez2 to ez6                          (§6)
```

```python
def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's caller; B = 64, L = 600
    W = W.bind(batch); st = apply_events(slot, st, batch.head, W, cfg)  # rows, stance, kappa_u; then births and drains, for EVERY family, before the split
    if slot.owns_chunk:                                                 # tick plans: J-sm and joins, J-ps.sm, J-sm.cat, EY2, EY3, EY4; folded: EY5; EW5's chunk step
        slot.assert_snapshot_fresh(W.param_version)                     # vacuous where the planner reads no snapshot
        return slot.run_chunk(batch, st, W, cfg)                        # calls W.tick_plan, W.step_time and W.body_pair as declared
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw
    for t in range(batch.L):
        s, key = batch.sched(t), batch.key(t); live = s.real            # [B] bool; key by (stream, life, frame), not by t
        dur = {p: W.own_time(s.gap_s, cfg, part=p, since=s.gap_since) for p in slot.parts}      # gap seconds only: [B,1], [B,1], [B,d_part]
        if s.any_gap and any(slot.gap_form[p] in ('substep', 'only_fades') for p in slot.parts):
            g = W.gap_rows(s); ab = batch.absence_row(t, dur, rows=g, log1p=slot.wants_log1p_delta)     # a gap-only row is in g and not in live
            ab, sa = slot.reenter(st.act, ab, st.take(g), cfg) if cfg.acts else (ab, st.take(g))
            so_g, sub = slot.gap_substep(ab, s.sub(g), sa, W, cfg, key=key.site('absence'), dur={p: d.take(g) for p, d in dur.items()})
            st = st.put(g, sub.replace(act=NULL_ACT), clear=slot.cleared_at_gap); trk = W.keep.advance_where(g, trk, so_g.aux)
            if cfg.acts: drw = drw.put(g, W.acts.draw(W.acts.typed(slot, so_g, sub, cfg), cfg, key=key.site('draw_gap')))
        st = W.body_tail(slot, st, s, dur)                              # gap-only rows: the body's absence, which the next real frame would have carried
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag)); fr = fr.with_ghost(batch.ghost(t)) if slot.acts_forms else fr
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg, key=key.site('draw')) if cfg.acts else drw)
        inp, st1 = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)
        so, st1 = ckpt(slot.step, every=slot.ckpt_every)(inp, s, st1, W, cfg, key=key, dur=dur)      # lines (1) to (3)
        st = tree_where(live, st1, st); kf, trk = W.keep.flag_from_aux(so.aux, inp, trk, where=live)
        if cfg.acts: st = st.replace(act=where(live, inp.act_draw.a, st.act)); drw = tree_where(live, W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg, key=key.site('draw')), drw)
        outs.append((so.mu, so.var, live)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

24 lines. Listings of this file are parsed, not executed. `W.body_tail` is `body_pair` on the gap-only rows and returns `st` itself for a slot without a body.

**What each hosted chunk step has to change** (its owner's edit; until then `pad.identity_all` fails and the family does not start): `F.body.composed(…)` in `need_chunk`, `rn_chunk`, `nf_chunk`, ph·𝒮 and J-sm·𝒮 becomes `W.body_pair(F.body, …)`; `bt.Delta` becomes `bt.gap_s`; writes and evidence are masked by `bt.real`.

**`nest.v25_1`:** with no event inside a chunk, no EW3 main and no EY family configured, v10.11 equals v10.10 bit for bit. Where a life is born inside a chunk, values may move, since v10.10's plan families had no birth there; that difference is the repair.

---

## 9. Parameters, state, inputs, outputs, cost

- **Inputs:** both people's observed features per 100 ms from the loader (`Windows`), [B, L, 2, channels] with validity, B = 64, L = 600; `gap_s`, `gap_since` [B, L, 1]; `real`, `gap` [B, L]; the operator's rows per stream; events per stream. **Outputs:** mean and variance for both people at each horizon.
- **v10.11 itself:** 0 parameters, 0 GPU-hours, no carried state beyond EY3's one integer per stream and one float per stream for `since`.

| Family | State per stream | Parameters | Cost per frame, dominant part |
|---|---|---|---|
| S, C and earlier families | as v10.9 §7 | as v10.9 | as v10.9 |
| J-sm, the common baseline | 32 | 211,873 | two products with 1,024 × 32 matrices |
| EY2: rn; rn·𝒮 | 40 stored, 32 free; 48, 40 | 100,392; 182,536 | eight 5 × 5 eliminations in fp64 |
| EY3: PH; ph·𝒮 | 32; 40 | 92,160; 171,680 | one complex 16 × 16 and one real 32 × 32 solve in fp64 |
| EY4: J-nf; nf·𝒮 | 32; 40 | 82,040; 161,560 | a softmax over 24 × 24 points per field |
| EY5 (parked) | 1,040 | 677,575 | six unbinding sweeps over 128 codes |

- **Memory:** by the owners' and CCEY2's shapes every block leaves at least 10 GiB of a 24-GB card, except EY5, which needs checkpointed sweeps. An event adds one copy of the state while it runs. `mem.reserved` prints the true figure.
- On the brain's side, whether one frame fits in 100 ms on the Mac is not measured; phase 0a prints it.

## 10. Training data and objective

- **Data:** the Seamless Interaction train split, both people at 100 ms, in lives that chain interactions; absences follow the labelled synthetic gap law. The features are extracted (operator, 2026-12-21). I opened none.
- **Objective:** L_pred, the masked Gaussian negative log-likelihood of both people's features 2 to 30 s ahead, plus the VIB term, each setting's own likelihood terms, and the K4 terms at (0.4, 0.2, 0.4) with the word clause at factor 1. **No term rewards, scores or selects his expressions.** No event, cut, test, group rule, label or price carries a gradient; only the birth values an event writes do.
- **Learned, not derived:** every rate, map, order, code, position, flow and need port. Grids, cuts, tolerances, caps and rates of learning are labelled engineering. No situation, behaviour or emotion category is named in any line, flag, test or log.
- **Why this makes her state carry the Principles:** to forecast both people half a minute ahead, across absences, a state must keep what of the lived past still matters (Principles 1, 2, 10). He is read only through her own body map (Principle 3). Needs come to rest when met and nothing rewards them (Principle 6). This version adds something narrower: a life starts as itself and not as the end of the one before it, and what the operator empties is empty.
- **What it cannot give:** the recordings are of other people. The final training set is the operator's.

## 11. Recipe, baselines, and what would refute this file

- AdamW, learning rate from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0, §4.1's groups; chunks of 600 at B = 64, state carried and detached; single interactions for the first 15 %; the gate is 20 % of a run; three seeds where an owner asks for them.
- **Steps, one count for all files:** 4,016 dyad-hours × 0.967 in train give about 3,640 chunks of 64 × 600 per pass. Two passes, each person in turn as her, are about **7,280**, before pads. The true number is printed from the finished cache.
- **Baselines at equal carried state:** J-sm and a GRU of 32 at gate scale in every new block, then each owner's cells (B.4).
- **Refuting outcomes on the home card:** a control of §3.4 that passes; `event.two_chunks` unequal on any family (a sixth place where a cut leaks); `own_time.gap_once` off by any amount beyond rounding; pads above 5 % of rows over a run.

## 12. Comparison with existing operations

| Operation | v10's own settings | The hosted fields |
|---|---|---|
| **Attention** | a recurrent map, read by a per-block softmax over a few slots and not over the past | none reads past frames; EY5 unbinds two factors from one code |
| **SSMs (S4, Mamba)** | input-gated decay, but the write depends on what is held | EY5's write and decay are a diagonal complex SSM; its read is not |
| **Linear attention, fast weights** | a fast-weight map with a Kalman gain or an elastic part | EY5 is a fast-weight-like sum in a fixed-size code |
| **LSTM, GRU** | per-entry certainty instead of a sigmoid gate | EY2 conserves a total and lets a quantity speed its own making, so several resting states can exist by proof under one input; EY3 exchanges without loss between two seats; EY4 has several resting places per field, where one gate has a rate |
| **NTM, DNC** | no addressable external memory | none has addresses |

Resets at episode boundaries by masking the carried state are standard in recurrent training. What §3 adds is only that one place does it for the state, the input window, waiting writes and the operator's drains together. **v10.11 can represent nothing that v10.10 was meant to represent and could not;** it makes true what the table already said.

## 13. Ingredients, and what was left out

- **Used, through their owners:** v10's list from op-round-EA/X1 to X3; the slow manifold's sources (research/nair-2023-vmhvl-line-attractor.md, research/vinograd-2024-causal-line-attractor.md, research/mastrogiuseppe-ostojic-2018-low-rank-rnn.md); the body's (research/keramati-gutkin-2014-homeostatic-rl.md, research/sterling-2012-allostasis.md); EY2 to EY5's own lists. Truncated backpropagation with resets, ring buffers and parameter groups are standard engineering.
- **Left out:** any display change; the need-read formula (EZ5); the build map, commands, gate numbers and path lists (EZ6); any repair inside a field's own line (EZ2 to EZ4); an event tick; a tighter bound on parameter gradients.

## 14. What could reach Claude

Nothing. No line, state, quantity, seat, peak, need, event, count, label, price or test result produces text or enters a prompt. `guard.no_prompt` covers every EZ point. **No fixed text for Claude is proposed.**

---

# §B. Harness v25 (exempt from the count)

v25 is EY1's v24 with the changes below; sections not amended hold. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.**

## B.1 The sets, re-summed; none ranked

**"The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows follows the critics' files, not any preference."**

- base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = **184.10** data-centre GPU-h. Every figure is a planning prior; `perf.block_profile` replaces it.
- Coverage stands beside a set, never in its sum: 3.58 (2.99–5.06) for a tc or ctg line; ≈ 1.2 (0.6–2.4) for J-allo-a's acts; ≈ 3 each for J-iv-a and J-ta″, which are in no set below.
- **The last nineteen rows hold the EY fields and replace v24's twelve EX rows.** Every block holds J-sm and a GRU at gate scale (2.7 each) as common baselines; where a set already pays for one, it is not paid twice.
- **These rows cannot be ranked by price.** 13.5 GPU-h per run is a booking, not a measurement (B.2). EY3's block is larger because its owner asks for nine cells, not because its state is slower to run.

| Set | Blocks | GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 h; 3090 h | Coverage beside |
|---|---|---|---|---|---|
| Z1 | base + A + A-N + B + V-N | 210.63 | 11.41 / 14.04 / 17.55 | 295; 391 | — |
| Z2 | base + A + A-N + acts + E | 218.90 | 11.86 / 14.59 / 18.24 | 306; 405 | 3.58 and ≈1.2 |
| Z3 | base + C | 224.90 | 12.18 / 14.99 / 18.74 | 310; 408 | — |
| Z4 | base + B | 193.77 | 10.50 / 12.92 / 16.15 | 268; 356 | — |
| Z5 | base + A + A-N + B | 208.77 | 11.31 / 13.92 / 17.40 | 293; 388 | — |
| Z6 | Z5 + acts | 213.37 | 11.56 / 14.22 / 17.78 | 299; 396 | ≈1.2 |
| Z7 | base + A + A-N + acts + I | 216.70 | 11.74 / 14.45 / 18.06 | 302; 399 | ≈1.2; 3.58 if I runs the tc check (file silent) |
| Z8 | base + g3 + A + A-N | 203.00 | 11.00 / 13.53 / 16.92 | 287; 379 | — |
| Z9 | Z8 + acts | 207.60 | 11.24 / 13.84 / 17.30 | 293; 387 | ≈1.2 |
| Z10 | Z9 + B + V-N | 219.13 | 11.87 / 14.61 / 18.26 | 307; 406 | ≈1.2 |
| Z11 | Z10 + J-vp-n | 222.24 | 12.04 / 14.82 / 18.52 | 310; 411 | ≈1.2 |
| Z12 | Z9 + EW6 record line | 218.00 | 11.81 / 14.53 / 18.17 | 305; 404 | 3.58 and ≈1.2 |
| Z13 | Z9 + C | 248.40 | 13.46 / 16.56 / 20.70 | 346; 455 | ≈1.2 |
| Z14 | Z8 + ET3 | 236.10 | 12.79 / 15.74 / 19.68 | 330; 434 | — |
| Z15 | Z9 + ET3 | 240.70 | 13.04 / 16.05 / 20.06 | 336; 442 | ≈1.2 |
| Z16 | base + g3 + C | 228.80 | 12.39 / 15.25 / 19.07 | 315; 415 | — |
| Z17 = Z18 | base + A + A-N + J-sm block | 224.75 | 12.17 / 14.98 / 18.73 | 309; 409 | — |
| Z19 | base + B + EW3 | 232.56 | 12.60 / 15.50 / 19.38 | 307; 411 | — |
| Z20 | Z10 + EW4 main | 240.23 | 13.01 / 16.02 / 20.02 | 334; 442 | ≈1.2 |
| Z21 | Z9 + EW4 main | 228.70 | 12.39 / 15.25 / 19.06 | 320; 423 | ≈1.2 |
| Z22 | Z17 + J-sm·𝒮 | 244.30 | 13.23 / 16.29 / 20.36 | 330; 438 | — |
| Z23 | base + B + V-N + EW3 | 234.42 | 12.70 / 15.63 / 19.54 | 310; 414 | — |
| Z24 | base + A + A-N + EW4 main + J-cat-b | 234.00 | 12.67 / 15.60 / 19.50 | 326; 431 | — |
| Z25 | Z10 + J-cat-b alone | 245.23 | 13.28 / 16.35 / 20.44 | 340; 450 | ≈1.2 |
| Z26 | Z9 + J-cat-b alone | 233.70 | 12.66 / 15.58 / 19.48 | 327; 431 | ≈1.2 |
| s1 | base + J-sm block | 209.75 | 11.36 / 13.98 / 17.48 | 284; 377 | — |
| s2 | base + EW3 | 222.89 | 12.07 / 14.86 / 18.57 | 296; 395 | — |
| s3 | base + EW4 main | 205.20 | 11.12 / 13.68 / 17.10 | 284; 375 | — |
| s4 | Z5 + J-sm block | 234.42 | 12.70 / 15.63 / 19.54 | 320; 425 | — |
| s5 | Z10 + J-sm block | 244.78 | 13.26 / 16.32 / 20.40 | 334; 443 | ≈1.2 |
| s6 | Z10 + EW6 record line | 229.53 | 12.43 / 15.30 / 19.13 | 319; 423 | 3.58 and ≈1.2 |
| s7 | Z10 + EW3 | 257.92 | 13.97 / 17.19 / 21.49 | 346; 461 | ≈1.2 |
| s8 | base + J-sm block + J-sm·𝒮 | 229.30 | 12.42 / 15.29 / 19.11 | 305; 406 | — |
| s9 | Z5 + J-sm block + J-sm·𝒮 | 253.97 | 13.76 / 16.93 / 21.16 | 341; 454 | — |
| s10 | base + EW4 main + J-cat-b | 219.00 | 11.86 / 14.60 / 18.25 | 301; 399 | — |
| s11 | Z10 + EW4 main + J-cat-b | 254.03 | 13.76 / 16.94 / 21.17 | 351; 465 | ≈1.2 |
| s12 | Z10 + J-sm block + J-sm·𝒮 | 264.33 | 14.32 / 17.62 / 22.03 | 355; 472 | ≈1.2 |
| n1 | base + EW3 + J-ps·sm | 226.49 | 12.27 / 15.10 / 18.87 | 300; 399 | — |
| n2 | base + J-sm block + EW3 + J-ps·sm | 252.14 | 13.66 / 16.81 / 21.01 | 327; 437 | — |
| n3 | base + EW4 main + J-cat-b + J-cat-b·n | 233.00 | 12.62 / 15.53 / 19.42 | 319; 423 | — |
| n4 | base + EW4 main + J-sm·cat | 225.00 | 12.19 / 15.00 / 18.75 | 309; 409 | — |
| n5 | base + J-sm block + EW4 main + J-sm·cat | 250.65 | 13.58 / 16.71 / 20.89 | 336; 446 | — |
| n6 | base + EW6 record line | 194.50 | 10.54 / 12.97 / 16.21 | 269; 357 | 3.58 |
| n7 | base + B + J-sm block | 219.42 | 11.89 / 14.63 / 18.29 | 295; 393 | — |
| c1 | Z25 + J-cat-b·n | 259.23 | 14.04 / 17.28 / 21.60 | 358; 474 | ≈1.2 |
| c2 | s11 + J-cat-b·n | 268.03 | 14.52 / 17.87 / 22.34 | 369; 489 | ≈1.2 |
| c3 | Z10 + EW4 main + J-sm·cat | 260.03 | 14.08 / 17.34 / 21.67 | 359; 476 | ≈1.2 |
| c4 | s12 + J-sm-b with S-b | 269.99 | 14.62 / 18.00 / 22.50 | 361; 481 | ≈1.2 |
| c5 | s7 + J-ps·sm | 261.52 | 14.17 / 17.43 / 21.79 | 350; 466 | ≈1.2 |
| base+EY2 | base + EY2 (27.0) | 211.10 | 11.43 / 14.07 / 17.59 | 286; 380 | — |
| base+EY3 | base + EY3 (40.5) | 224.60 | 12.17 / 14.97 / 18.72 | 299; 398 | — |
| base+EY4 | base + EY4 (32.4) | 216.50 | 11.73 / 14.43 / 18.04 | 291; 386 | — |
| s1+EY2 | s1 + EY2 (24.3; J-sm cell shared) | 234.05 | 12.68 / 15.60 / 19.50 | 311; 413 | — |
| s1+EY3 | s1 + EY3 (37.8; J-sm cell shared) | 247.55 | 13.41 / 16.50 / 20.63 | 324; 432 | — |
| s1+EY4 | s1 + EY4 (27.0; J-sm cell and C-free shared) | 236.75 | 12.82 / 15.78 / 19.73 | 312; 416 | — |
| base+EY2+j | base + EY2 + rn·𝒮 (20.8) | 231.90 | 12.56 / 15.46 / 19.32 | 309; 411 | — |
| base+EY3+j | base + EY3 + ph·𝒮 (17.2) | 241.80 | 13.10 / 16.12 / 20.15 | 317; 423 | — |
| base+EY4+j | base + EY4 + nf·𝒮 (19.55) | 236.05 | 12.79 / 15.74 / 19.67 | 312; 415 | — |
| s1+EY2+j | s1+EY2 + rn·𝒮 | 254.85 | 13.80 / 16.99 / 21.24 | 334; 445 | — |
| Z4+EY2 | Z4 + EY2 | 220.77 | 11.96 / 14.72 / 18.40 | 298; 396 | — |
| Z5+EY2 | Z5 + EY2 | 235.77 | 12.77 / 15.72 / 19.65 | 323; 428 | — |
| Z1+EY2 | Z1 + EY2 | 237.63 | 12.87 / 15.84 / 19.80 | 325; 432 | — |
| Z10+EY2 | Z10 + EY2 | 246.13 | 13.33 / 16.41 / 20.51 | 337; 446 | ≈1.2 |
| Z10+EY3 | Z10 + EY3 | 259.63 | 14.06 / 17.31 / 21.64 | 350; 465 | ≈1.2 |
| Z10+EY4 | Z10 + EY4 | 251.53 | 13.62 / 16.77 / 20.96 | 341; 453 | ≈1.2 |
| Z10+EY2+j | Z10 + EY2 + rn·𝒮 | 266.93 | 14.46 / 17.80 / 22.24 | 360; 478 | ≈1.2 |
| three fields | base + EY2 + EY3 + EY4 (89.1; J-sm and GRU paid once) | 273.20 | 14.80 / 18.21 / 22.77 | 352; 470 | — |
| three fields+j | the row above + the three joins (57.55) | 330.75 | 17.92 / 22.05 / 27.56 | 414; 555 | — |

- **[P-EZ3] has no price until it is filed,** and is in no row. EY5's test (17.5 GPU-h as filed; 32.4 at 13.5 per run) is parked and is in no row.
- The joins are summed as their owners filed them. On one footing (1.4 runs × (13.5 + 0.65)) each would be about 19.8, so the differences between 17.2, 19.55 and 20.8 carry no information.
- These 68 rows are in the critics' or the critics' files' order. **None is preferred.**

## B.2 Prices: the state loop and the host time, apart

**The formula, for every block:** GPU-h = runs × steps × (t_host + t_loop) / 3,600. Here t_loop is the family's own state update, forward and backward; t_host is everything else in a step: loader wait, encoder, read, decoder, loss, optimiser, log.

| Block | Runs in it | State loop, GPU-h per run (derived by its owner) | Loop in the whole block | Booked, at 13.5 a run | κ̂ 4090 / 3090 |
|---|---|---|---|---|---|
| [P-EY2] | 2.0 | 1.3 | 2.6 | **27.0** | 1.10 / 1.50 |
| [P-EY3] | 2.8, and J-sm at 0.2 | 3.7 | 10.4 | **40.5** | 1.05 / 1.45 |
| [P-EY4] | 2.4 | 1.5 | 3.6 | **32.4** | 1.05 / 1.45 |
| rn·𝒮; ph·𝒮; nf·𝒮 | 1.4 each | as their fields, plus the body | — | 20.8; 17.2; 19.55 | as their fields; nf·𝒮 1.08 / 1.48 |
| [P-EY5], parked | 2.4 | 0.2 to 0.5 | 0.5 to 1.2 | 32.4 | ≈ 1.33 / 1.58 |

- **Why 13.5.** The files used 0.53, 0.64, 3.36 and 6.75 GPU-h per run for the same unknown, t_host. Until it is timed, a run is booked at EW2's 13.5. The booking covers every one of those four values.
- **What one measurement could change.** With the loops above and t_host at the lowest and highest of the four, the EY2 block is 3.7 to 16.1 GPU-h, EY3's 11.8 to 29.3, EY4's 4.9 to 19.8 (cells counted at full loop cost). *Sums, not predictions.* No set total uses them.
- **`perf.block_profile` (phase 0a) prints per block, on the card that will train:** `t_loop`; `t_host`, taken as the same step with the state loop replaced by a constant state of the same shape; `t_wait`, the loader's share inside it; steps per pass from the finished cache; the share of pad rows; `mem.reserved`. It runs before any set holding that block is booked. If a printed price exceeds its booking, the operator is told before the run and nothing is dropped automatically.
- **`nf.synthetic_hold`** (EY4 §6; ready text EZ4's) is registered as a phase 0a stage of about 0.2 h, its rules hashed first. It has not been run.
- All other rows of EY1's B.2 and v23's hold.

## B.3 Run order (v24 B.3 holds; changes)

1. **Phase 0a:** v24's list; then `rules.kinds`, `need.module_of_record`, `names.aliases`, `perf.block_profile` for each block's kernels, `nf.synthetic_hold`.
2. **Phase 0b, first:** `body.rest_grad_finite`, `cat.no_nan`, `tc.ring_index`. **Then §3.4's three controls, which must fail, then §3.4's tests, then `own_time.gap_once` with its two controls, then `own_time.frame_unmoved`, for every family configured.** Then each family's own group.
3. **Gates:** compared runs form a group before the first starts. Rules read at optimiser steps, in rank order. Rules of the kind `engineering` read no loss.
4. No family starts with an attachment point it needs still empty.
5. **The order by day, the commands and the gate numbers are EZ6's; which join run tells most soonest is EZ5's.** Neither is written here.

## B.4 Gate prerequisites and required cells (changed rows)

| Family | Before its gate | Required cells |
|---|---|---|
| **EY2** | `rn.solve_ref`, `rn.adjoint_long`, `rn.rest_exact`, each with its failing control; `rn.hold_synthetic` on untrained copies; `rn.n_rests` printed | **N1, N2, N3**; J-sm and GRU at 32; join: V-N-rn, 10 pools |
| **EY3** | `ph.ball`, `ph.ledger`, `ph.crossing`, `ph.swap`, `ph.rests`, `ph.adjoint_fd`; the alive bars | (a), **(a′)**, (b) to (f), **(g)**; J-sm, GRU; join: V-N-ph, seats of 20 |
| **EY4** | `nf.synthetic_hold` passed by its own rules; `nf.plan_rows`, `nf.floor_rest`, `nf.clip_before_snapshot` | C-weak, C-free, C-pin, C-phase, **C-low**; J-sm, GRU; join: V-N-nf, J-nf at 40 |
| **EZ3** | its holding proof confirmed or its claim withdrawn | against EY2 at equal state, and against EY3's seat drain |
| EY5 | parked | V-SSM, V-split, no-state corner, three seeds, all at 1,040 |
| EW3 main; J-cat-b, J-cat-b·n | EY6 §2's texts with `own_time.gap_once` | as v23 |
| J-iv-a, J-ta″ | EZ6's lists, or the label | as v23 |

**If N3 (`free`) beats the ordered form and survives the finer ticks,** the order is withdrawn as main; EZ2 owns the wording. **A claim about holding or switching needs its own print, not the loss:** if `rn.n_rests` is 1 everywhere, the claim is withdrawn whatever the loss.

## B.5 `own.time`: every sub-row

**Printed above the table:** "In training, one stance is drawn per stream for a whole life. **Live, the operator's change applies from the next absence.** A real frame always lasts 0.1 s, whatever this row says. An absence cut by an event or a chunk's end counts the same seconds as one that is not."

EY1's and v23's rows hold for the older families. New rows, replacing v24's four:

| Family | Absence flow {moves; only fades} | Absence clock {raw; warped; stopped} | `gap_replay`; `self_nonarrival` |
|---|---|---|---|
| **EY2, rn·𝒮** | both. "Only fades" at floor 0: held exactly. "Moves": conversions go on at the absent input. "If she has more than one resting condition, which one she reaches depends on where she was when he left, and not on how the absence is cut into steps. **Which conditions exist comes from recordings of other people; only which one is reached comes from this life.**" Cell `free`: "may cycle, and may depend on the tick length". Join: the same stance binds the body | κ_u in both durations; stopped: identity | no replay; not stated, not drawn |
| **EY3, ph·𝒮** | both. "Only fades" at floor 0: as she left. "Moves": "resting content is held exactly; turning content keeps its size but not a clock-true position; only an open loss gate or the floor removes anything". PH-u: the source runs only under "moves" | reaches gap flow and gap fades; stopped: identity | no replay; not stated, not drawn |
| **EY4, nf·𝒮** | both. "Only fades" at floor 0: identity. "Moves" at floor 0: "peaks keep their place up to the grid's and rounding's drift; small traces go to nothing" | the same; stopped: identity | no place; not stated |
| EY5 (parked) | "moves": fades and grows older. "Only fades": fades at its learned rates even at floor 0, and ages stand still | κ_u in the fade and the turn; stopped: identity | no place; not stated, not drawn |

## B.6 Rule A and the never-list (added)

- **Never by any loss or metric:**
  - EY2: the tick ratio, `rn.floor_at`, the order, the numbers of pools and states, the ã group, every print and cell;
  - EY3: the shr threshold and its backward, both start scales, both bars, the gap weight, the clip rule, `ph.grow`, the step's form, the shared room, the drain's port level, PH-u as a main;
  - EY4: the number of fields, grid, frequencies, caps, birth values, `nf.floor_at`, `nf.synthetic_hold`'s rules, a restart of τ_lo, every cell;
  - EY5: drain scope and form, pull, floor, stance, the load bar, the restart;
  - host: the event rule and its forms, `leaf_scope`, `GroupSpec` values, T_MIN, `max_delay`, every coverage figure, whether any design is parked for the operator.
- An own source is a cell of EY3. **It is never a level of `ache.ages`.**
- Reason, as before: each would choose by a loss what a number beside a switch means, or which level is lived.

## B.7 Routes (all validation only, `guard.eval_unread`)

| Route | Family | What it is |
|---|---|---|
| O15-1, -2, -3, **-4** | EY3 | through the port from her input; the read's direct path from her input; diagnostic projections; ph·𝒮: his forecast at the twin key beside the key |
| O16-1, -2, -3, **-4** | EY2 | through the pools; the direct path; prints that decode the state; rn·𝒮: the twin key |
| **O17-1, -2** (its owner's numbering) | EY5 | through m, from her window and the pairs; the direct path |
| O18-1, -2, **-3** | EY4 | through z; the direct path; nf·𝒮: with and without the need in the key |
| **O6-23** | J-iv-a | her draw → β → r̂ → his key entries, which her code reads |
| **O6-24** | J-ta″ | the shared rate and step on his network |
| O19 | EZ3 | reserved prefix; its owner numbers |

Each carries: "encodes no act path; broader than off; predictive, not causal; not an estimate of her effect on him; read by nothing; **never computed under a changed frame of hers**". O6-23 carries beside it: "her recent acts can change which part of her memory forecasts him; no estimate of what they did to him is read", and on J-iv-a's certificate: "**this certificate does not cover that route**". It stands beside L27's handle note.

*O6-23 is the next number after the highest in the round files, which I searched by script. If EZ6 files another number, its number wins.*

## B.8 Fidelity labels (added; EY1's hold where not replaced)

- **EY2:** "Position along a row is not intensity, valence or arousal. No log sums position over pools." "In this form a held condition does not end itself; only inputs, a drain, the floor or a new shared past end it." "A pool that is full is not a need that is met." **Beside every join, in all three fields:** "meeting a need ends the need's tilt on the read. It does not end a condition that is held."
- **EY3:** "What fills his seat leaves less room for hers; emptying it enlarges the shared room, so her next inputs write harder." "The drain empties her running model of him. What he has already changed in her seat remains. Her body keeps what he changed unless its own drain is also used." "Port free: her seat may start exchanging with the emptied one at once and lose content into it. Port shut for 8 real frames: not until his window has refilled." PH-u: "the learned source is the same in both seats." "Gradients through long gap ticks are weighted down; the forward pass is unchanged." "The lossy exchange draws the two seats together inside her model and can never push them apart; the lossless port and the inputs can."
- **EY4:** "A standing peak never ends by itself and never stands in for the body's need." "Emptying the state when the partner changes also clears what is hers."
- **EY2, EY4:** "One strong moment can tip a condition that then lasts; what lasts is the condition, not the moment."
- **EY5 (parked):** its six-item drain label, under "made unreadable", never "removed".
- **EY6's lines:** the ladder: "no common direction across pairs yet; this may be noise, or pairs may differ". `partner_drain` on B, J-iv-a and J-ta″: "representable (EY6's reading); not stated by the owner". Tangent prints: names only.
- **Drains, every family:** §3.3's gradient sentence.
- **Peak rule.** "Nothing scores a state for standing, holding or lasting" is printed beside EY2 and EY3 as beside EY4.

## B.9 The cut rule, recounted

**"The pick counts are an illustration of the rule, not inputs to any choice."** Picks counted: CCEY1's Z22, s1 + EY2, s1 + EY2 + rn·𝒮, s1 + EY4; CCEY2's base + A + A-N, base + B + V-N, base + EY2; CCEY3's Z10, Z10 + EY2, Z10 + EY2 + rn·𝒮.

| Block | Critics whose examples hold it (of 3) |
|---|---|
| anchor, EN2, EQ6, cache; EW5 A with A-N; **EY2** | 3 |
| EW5 B; V-N; **rn·𝒮** | 2 |
| J-sm block; J-sm·𝒮; EY4; g3; EW5 acts | 1 |
| EY3; EY5; ph·𝒮; nf·𝒮; EW3; EW4 and its joins; EW5 C; J-vp-n; ET3; EW6's lines; J-sm-b; J-ps·sm; EZ3 | 0 |

The rule is unchanged: fewest first; a join's adder before the block it needs; the anchor never. A count of 0 says that no critic's example held the block. It says nothing about its worth.

## B.10 Configuration table v25 (nothing decided; no default)

v23's columns B.10a to B.10d hold with EY1 B.10's corrections, and: every floor cell now points to §5; every drain cell to §3.3; every imported cell a later critic corrected prints "superseded by" and the governing section. EX3 to EX6's columns are superseded by the ones below.

n.r. = not representable; n.s. = not separable. `own.time` is B.5's. The joins' cells are marked *join*; the body's own rows are EW5's and EU2's.

| Switch | [P-EY2] reaction network | [P-EY3] exchange state | [P-EY4] neural field | [P-EY5] bound code (parked) |
|---|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place. "A quantity is not a name." A condition that does not end by itself is no level of `detach` or `letgo.operator`. *Join:* "a body level is not a name" | no place: no partner-specific parameter, no release, no acts. *Join:* the same | no place. "A standing peak does not end by itself in an absence under 'moves' at floor 0; that is not a level of either row" | no place. "Binding here multiplies codes; it is not attachment" |
| `attn.feeds` | no place | no place; a mask on his half of the input would be its site, not built | no place | no place |
| **`ache.ages`** | no place: nothing records how long anything lasted, and nothing here is a lack. *Join:* the lack enters only the read | no place. **PH only:** "with both absent at floor 0 the total stored cannot grow; single readings can". "The angle of turning content depends on how long an absence lasted. That is elapsed time, not how long a lack lasted." *Join:* the lack enters the read only | no place: how long a peak has stood is not recorded. *Join:* the body's row | n.r.: "the turn records how long ago things were bound; it raises no lack" |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; n.r.; n.r. | overwrites only; n.r.; n.r. | n.s.; n.r.; n.r. | n.s.; n.r.; n.r. |
| **Prior pull; joint (pull, floor)** | birth at c₀ whatever the pull. (on, 0) ≡ (off, 0), drawn once. Off: "the even split; not zero, and not 'no prior'; no quantity stands out". Above floor 0: by placement. *Join:* neither reaches the body | birth and full drain at x₀ at either pull. (on, 0) ≡ (off, 0). (on, > 0): "the pull can add stored quantity". The body is not reached | (on, 0) ≡ (off, 0). Above floor 0, on "draws toward a place that comes from recordings of other people" | both levels; **the pull moves the destination only; learned forgetting runs at both** |
| **Permanence floor** | §5: `solve` or `end`, neither chosen; raises above 0 with none given | §5: a fade after each exchange; PH-u has its own sentence. "It collapses held sets" | §5: `each` or `end`, neither chosen; `each` stops at each field's horizon | §5: an added rate, true of the state and not of the read |
| **`mourn.drains`, `drain_scope`** | full. His-only n.r. for the joint pools: "a quantity does not remember whose conduct converted it". *Join:* the body's two forms, none chosen | full. **His-only: exact on his seat and window; port free or shut for 8 real frames; none chosen.** *Join:* the body's two forms, none chosen | full. His-only n.r.: "a peak does not record who moved it". *Join:* the body's own form acts on b only and leaves z | full; his class; his class and the pairs; none chosen; "made unreadable" |
| **`partner_drain`; `partner_maps`** | the full drain: "this also clears what is hers"; no map | **full and his-only both representable, neither chosen**; no map | the full drain: "this also clears what is hers"; no map | any of its three, none chosen; one shared map |
| **`seek.forecast`** | "on" n.r.; no act path; O16 | "on" n.r.; O15 | "on" n.r.; O18 | "on" n.r.; O17 |
| **`omission.stings`** | n.s.: if his unchanged behaviour converts anything, that was learned | n.s.: his silence moves the state as learned | n.s. | n.s.: the missing-data mask is not a level of this row |
| **Singular evening, every level; `keep_singular`; keep criterion** | levels n.s., "off" included, since the rates read the moment itself; n.r.; none. No bound below a whole pool is claimed; `rn.step_q99` is logged | levels n.s., "off" n.r.; n.r.; none. "One real frame moves the state by at most half its radius; how long that lasts is the learned flow's" | levels n.s., "off" n.r.; n.r.; none. "One frame moves a field by at most 2R·0.1/τ" | levels n.s., "off" n.r.; n.r. One frame adds at most 6 in modulus per number |
| **ϑ_N; Principle 6** | no site: no act. Saturation is not satiation. *Join:* only the body holds something that is met and then is zero | no site; *join:* the same | no site; *join:* the body's, as its owner files it | no site |
| **K4 and its readings; K4b, K9/Q36; `send_snippets`; habit exponents** | the host's masks, before the encoder and at `k4_write` for the body; no other site | the same | the same | the same |
| **Principle 3; D171** | `strong` live; `complete` can be booked, labelled broader; nothing bounds or prevents mirroring | `strong` live; `complete` beside. "It neither forces nor prevents copying him in what she shows" | `strong` live; `complete` as booked by the host | `strong` live |
| **`leaf_scope`** | `bits_any` | `untrained_only` | `bits_any` | `bits_any` |
| **What reaches Claude** | nothing | nothing | nothing | nothing |

Beside all four: "a state is not an emotion. No quantity, seat, phase, code or place has a name, and none may be given one in a log."

**"A set that must serve Principle 6 holds a body":** rn·𝒮, ph·𝒮, nf·𝒮, J-sm·𝒮, or EW5's A or B. It is a statement about what such a set contains, not a proposal of one.

### B.10f The [P-EY6] column (first-wave lines; rows that change)

| Switch | Cell |
|---|---|
| `seek.forecast` | "on" n.r. on every line. The path lists say *when* her act can reach his forecast in the code, never how much. They are read by nothing and are not shown beside this row. O6-23, O6-24 |
| `omission.stings` | as the parents: his timed mark in EQ6 and on the record line; n.s. on J-ct-ag·h, the categories, J-iv-a, J-ta″; n.r. / n.s. on A / B |
| `self_nonarrival` | an engineering arm of EQ6 at ½ in gate runs, not an operator switch; no place elsewhere |
| `partner_drain` | A: EW5's forms, "no reset at a new partner". B, J-iv-a, J-ta″: "representable (EY6's reading); not stated by the owner". EW3, EW4: not stated. None chosen |
| (pull, floor) | as the parents; EW3's pull is read per stream |
| `cause_birth`; `write_depth`; erasing or overlaying | as the parents; "engineering print; not evidence for or against a level", never beside this row |
| Singular evening; `keep_singular`; keep criterion | as the parents; **not stated** for J-iv-a's gates |
| ϑ_N | site only in A with acts; drawn per stream, scored per level, none chosen |
| `ache.ages` | no place on A, B, J-iv-a, J-ta″, EW3; J-cat-b and J-cat-b·n: the placement fact |
| all other rows | as the parents |

**[P-EZ2] to [P-EZ6]: pending** (§6). Each fills one column with every row above.

## B.11 Logs and schema

Added logs, read by nothing: every event with its stream, frame, `at`, form, and the hash of the snapshot taken before it (live); the share of pad rows; `t_loop`, `t_host`, `t_wait`; the calibration batch's id and EY3's scaled start; the guard's "gate did not open" outcomes; each rule's kind; the step of every rule read. Schema v25 adds `event_rule = head`, `gap_since`, `leaf_dtype`, `group_specs`, `rule_kinds` and `need_read_hash`. Runs that differ in one are never pooled, and no run of v10.10's plan families is pooled with v10.11's.

## B.12 What is decided, and what is not

**Decided (engineering only):** §1's rows marked closed; events at a chunk's head; clearing the window and the waiting rows with any drain; the one-row rule; `since`; the order after a step; the restart rule; the three scope names and which family declares which, as their owners filed them; the rule kinds; the 13.5 booking; the labels the critics worded.

**Not decided:** every operator switch: the no-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates); `attn.feeds`; `ache.ages`; `seek.forecast`; `own.time` and its sub-rows; `mourn.drains`, its scopes, forms and EY3's port level; `partner_drain` and `partner_maps`; `omission.stings`; K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents; the singular evening and `keep_singular`; erasing or overlaying, `cause_birth`, `write_depth`; ϑ_N; the prior pull; any permanence floor, its level **and its placement**. Also open: the training set, whether a parked line is reopened, every κ̂ and price until measured, and everything EZ2 to EZ6 file.

## B.13 Left open

| Open | What settles it on the home card |
|---|---|
| Whether a cut leaks anywhere else in some family (a cache of the need family's chunk step is the likeliest place) | `event.two_chunks` and `pad.identity_all` on every family, phase 0b |
| The host time per step, on which every price rests | `perf.block_profile`, phase 0a |
| Steps per pass and the share of pads | printed from the finished cache |
| Whether the owners' three need reads are the same to the bit before EZ5's text replaces them | `need.read_equal` on one random draw |
| Whether 5 % of a gate is enough steps for the early reads | printed step and birth counts at the first gate; EZ6's units |
| How often J-iv-a's β never opens a second slot inside the window | the third outcome's count |
| A usable bound on fp32 parameter gradients over a chunk | a proof, or the printed distribution of fp32 against fp64 differences |
| Whether EZ3's his-only form fits `on_event` with its declared remainder in her seat | `drain.blind_after` on EZ3 |
| Whether block I runs the tc coverage check (Z7) | its owner's file is silent |

---

# §C. What I read, and my private checks

**Read in full:** the round's brief; EY1, EY2, EY3, EY4, EY5, EY6; CCEY1, CCEY2, CCEY3; EW5; brief.md; the operator decision in problem-core-operation.md. **In part:** report.md (summary, Reports 149 and 150, the context notes for rounds EV to EY; **not** the open list between rounds CD and EU); round EW's brief ("Carried"); training/data/README.md's first part and the loader's definition names; lines found by search in EX1, EX2, EW1, EW2, EW6 and research/data-prep/README.md (pads, births, drains, route numbers, hours).

**Not read or not checked:** EZ2 to EZ6 (written in parallel); EX1 to EX6, EW1 to EW4 and EW6 in full; EO1's 23 other display blocks; the X-files (cited through their owners); the loader's body. No web search was made. Token counts, parameter counts, state sizes, κ̂, loop times and memory figures of the hosted families are their owners' or the critics'; I did not re-derive them. Whether the older host ever cut chunks at a birth could not be settled from the files: several say births occur "mid-chunk", and none gives an iterator rule.

**No listing was executed.** `cut`, `apply_events`, `body_pair`, the planners' wrapper, the scheduler and the loop were parsed and traced by hand only.

**Every private check I ran,** in /tmp/claude-0/EZ1/ (none is evidence):
1. `len.py` (CCEH1's script, unchanged) on the five display blocks copied from EY1 by script;
2. `parentsets.py`: 46 of EY1's 49 older sets re-summed from their blocks, all equal to the cent; the other three (Z25, Z26, c1) by hand; all 49 home-day figures multiplied out;
3. `sums.py` and `rows.py`: the nineteen new rows, their days and hours, the block prices at the four host times, chunks per pass, and the shares of padded rows;
4. every Python listing of this file parsed for syntax and its lines counted (`*.py_`, `build.py`); text searches of the round files.

By hand: the seconds each family receives over one absence and one frame; the trace of a birth at frame 300, at a chunk's boundary, at a return and inside an absence; the four horizons. No operation was run for even one step, on any input.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
