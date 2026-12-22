# EY1: code base v10.10 and harness v24 in one file: EX2 imported, the twenty items closed, and the four new fields' columns filed

## Count and length, first

- **Count: three display lines in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. Only the harness part (§B) is exempt from the count.
- **Length against the parent (EX1, v10.9): the same, 2,954 tokens over 28 display blocks; 0 tokens, 0 %. Neither longer nor shorter.** Against EX2's hosted settings: also 0 in every one.
- **De-glued, printed beside: 2,966 over all 28 blocks.** EX1 printed 2,956, which corrects line (3) only. CCEX1 found the same missing space in five variants of the read: (3·v) +2, (3·t) +1, (3·tC) +1, (3·tA) +1, (3·k) +2, (3·i) +3. The binding count does not change.
- The five blocks below are copied from EX1 by script and recount as (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156. So **S = 273 and C = 354** (de-glued 275 and 356). The other 23 blocks are EO1 §A's. I did not recount them; 2,954 and 2,966 are CCEX1's figures.
- **Counting convention:** CCEB1's display lines, through CCEN1's R-N1, CCEO1's R-O1 to R-O6, CCER1's state-rule column and CCES1's R-S1, on CCEH1's script. State rules: S 2, C 2, the read 0.

Designer EY1, round EY, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EY1 of op-round-EY/00-brief.md. It deepens EX1 with EX2 imported, and reads EX3 to EX6 to file their columns.

**The rule that governs this file:** the host holds no signature that an owner also writes. It imports the owner's file and tests it. **One exception, asked for by CCEX1:** `engine/sm/step.py` is printed whole here, because two amendments had left its text of record in two files.

**Order:** the equations; the twenty items (§1); the guard (§2); time and planners (§3); the shared step (§4); `ring_push` (§5); tolerances, groups and drains (§6); one floor sentence per kind of state (§7); what is attached and what waits for EY2 to EY6 (§8); every objection with its repair (§9); code, cost, data, comparison (§10 to §16); harness v24 (§B); reading and private checks (§C).

---

# §A. Code base v10.10 (at most three equations per setting)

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

**Hosted settings, by section and hash in their owners' files** (written-out footing, CCEX1's recounts; none restated here):

| Column | Tokens | Column | Tokens |
|---|---|---|---|
| [P-EW2] J-sm; J-sm·𝒮 | 312; 612 | [P-EW6] record line; E; arm; J-ct-ag·h | 1,020; 1,259; 1,351; 725 |
| [P-EW4] main (`sg` arm) | 546 (572) | **[P-EX3]** exchange state (port-Hamiltonian) | **370** |
| [P-EW4·b] (`sg`) | 704 (730) | **[P-EX4]** reaction network | **291** |
| [P-EW4·bn] (`sg`) | 793 (819) | **[P-EX5]** bound code | **420** |
| [P-EW4·z] (`sg`) | 701 (727) | **[P-EX6]** neural field | **394** |
| [P-EW5] A; B; C | 541; 749; 823 (825 de-glued) | [P-EW3], [P-EW3·sm] | as v10.9 |

### In words

- What she does is unchanged: no line moved.
- **An absence is timed by the operator's row, and a lived moment never is.** Choosing "only fades" or a stopped clock can no longer stop her inside a session.
- **Every check that asks whether her act can reach a value now knows when to look,** and keeps only yes or no, never how much.
- **Runs that will be compared are changed together or not at all,** and this now works on one graphics card.
- **Four new kinds of state have a place in the table,** each with what it can and cannot represent. None is chosen.

---

## 1. CCEX2's twenty items (all 0 display tokens)

"Closed" means closed on paper: written, parsed and checked by hand. Nothing was executed.

| # | Item | v10.10 | Test | State |
|---|---|---|---|---|
| **1** | Guard order | `window` per life, then the leaf records at that window, then `check` per form (§2.1) | `guard.order` | closed |
| **2** | Members EX2 reads | `Family.first_effect_paths`, `element_groups`, `draw_gate`, `dense_life`, `max_delay`; `life.calendar`, `gates`, `draws`, `control_keep_flags`, `end`; eight lives; the ring length is a constructor argument (§2.2) | `slot.conform.guard_members` | closed |
| **3** | Retired duration calls | one form: `d = W.own_time(gap_s, cfg, part=...)`, then `d.clock` and `d.flow`. `owner_call_sites` now covers `own_time`. EX5's line is restated in §3.3. **EW3 §9.1's and EW4's `cat_step`'s texts are EY6's**; they attach at Y-1 and Y-2 and raise until filed | `names.aliases`; `owner_call_sites` with a negative control | EX5 closed; **EW3, EW4 wait for EY6** |
| **4** | Durations on real frames | only gap seconds pass through the row; 0.1 s is added afterwards (§3.1) | `own_time.frame_unmoved` | closed |
| **5** | Warped clock | a registered monotone κ_u with κ_u(0) = 0; a constant factor is one level of it | `own_time.kappa` | closed |
| **6** | Compared groups | EX2's registry, one outcome per group, stored with its hash | `group.same_rule_outcome` | closed |
| **7** | Group rules on one card | `OneCard`: a read trains only the member it needs, only to that point (§6.2) | `rules.one_card` | closed |
| **8** | Ladder pointer | the pair `ladder_share`, `ladder_walk`; `ladder_rule` raises. The walk is a print at the end of the full run and fires nothing. **A rule a gate can use is EY6's**; it attaches at Y-5 | `ladder.two_reads` | pointer closed; **rule waits for EY6** |
| **9** | `rest()` | EX2 §3.2's text in the module of record; J-sm-b no longer raises for BL-12. It is never called under autograd in a forward; `body.rest_grad_finite` runs first in phase 0b | `body.rest_grad_finite` | closed |
| **10** | Coverage price | per set, in B.1 | `sets.coverage_line` | closed |
| **11** | Backward tolerance, matrix recurrences | L·c·u·S, with the reference fed the same saved states (§6.1) | `num.tol_forms` | closed for the state's adjoint; **the parameter-gradient form is open** |
| **12** | Expanding steps | EX3, EX4, EX6 and `sm.lip = free` declare `expansive`: one-step tests only; the other two kinds raise | `num.tol_forms` | closed |
| **13** | Planner | `W.tick_plan` calls `slot.planner` (§3.2) | `plan.wrapper_equal` | closed |
| **14** | `sm.lip` | a constructor flag, read in `norm` (§4) | `sm.lip_free_unclamped` | closed |
| **15** | Owners' kernels | EX3's batched solve with its adjoint (fp64 in gaps) and EX4's `elim_plus` are registered in `det_mode` and in the compile read-back; `torch.linalg.solve` is refused inside EX4's module | `num.compile_readback`; `rn.no_linalg_solve` | closed |
| **16** | Complex state | `ComplexLeaf`: complex64 stored as paired reals in snapshots, seals, tolerances and leaf records (§6.4) | `leaf.complex_roundtrip` | closed |
| **17** | Floor and pull-off point | both are owned by the family: `slot.pull_off_point()` and `slot.floor_at`. EX4's pull-off point is its even split 1/5. No default placement | `rows.floor_owner` | closed |
| **18** | Equal state, two figures | EX4 40 stored and 32 free; EX5 1,040; EX3 and EX6 32 | `sets.equal_state` | closed |
| **19** | Omitted filings | `leaf_scope`, rooted-keyword tables and route prefixes O15 to O18 (§6.5, B.7) | `slot.conform.routes`; `guard.leaf_scope` | closed by the host's reading; an EY owner's filing wins |
| **20** | Registry fill | columns (B.10), cells (B.4), never-list (B.6), prices (B.1, B.2), EW6's flags (§8.3). **J-iv-a's and J-ta″'s path lists are EY6's** (Y-3, Y-4) | `rows.no_empty_cell` | columns closed; **two lists wait for EY6** |

**What still raises:** EW3 main (Y-1), EW4's two body joins (Y-2), and the acts guard for J-iv-a and J-ta″ on sparse lives (fallback label until Y-3 and Y-4). Everything else configured in B.4 can enter phase 0b.

---

## 2. EX2 imported

EX2's text is the text of record for the coverage lists (its §1.3), the lives (§1.4), the category rules (§2), the body's shape contract and `rest()` (§3), and the per-set block of operator rows (§4). Its seventeen display hashes (§9) are checked on import. What follows is only what the host adds or corrects.

### 2.1 The driver

```python
def run_guard(slot, cfg, rng, *, scheduled=True):                                 # phase 0b; again at gate checkpoints where the scope allows
    if slot.leaf_scope == 'untrained_only' and not slot.is_fresh():               # parameters' hash == hash of init(seed), step 0
        if scheduled: return log.exempt(slot.name, LEAF_EXEMPT_SENTENCE)          # printed; no forward runs
        raise LeafScope(slot.name)                                                # a direct request on a trained copy
    G = registry.imported('guard.gated_bound')
    lives = W.synthetic_lives(slot, cfg, rng, kinds=LIVES, ring_len=slot.guard_ring_len)     # change-dense, mark-dense, sparse, 5 mixed
    with det_mode(), num.sg_transparent(), num.hard.recording() as H, W.clock.test_offset(40., only='mark_dense'):
        for form in slot.forms(cfg):
            first = {}
            for life in lives:
                w = G.window(slot, form, life) if slot.acts_forms else slot.max_delay(form) + 20    # 1: the window, before any record
                rec = leaf_records(slot, form, life, H, rows=w)                   # 2: tangent, value, forced at t and t_s, all lasting w
                assert rec.elements() <= slot.source_decl(cfg, form).elements()
                first[life.name] = rec.first_moved()                              # {(group, draw): frame}; a yes/no per frame, no size is kept
            if slot.acts_forms: G.check(slot, form, lives, first, log)            # 3: per form
        if slot.acts_forms: assert certificates_hold(slot, lives, rng)
    slot.register_guard_hash(cfg, source_hash(slot), rev='v10.10')
```

The bound itself, with both end checks. The other three functions are EX2's.

```python
def gated_bound(s, path, gate, end):                          # EX2 1.5, with the two end checks (CCEX1 EX2-m1)
    T = s
    for name, d, kind, post in path:
        T += d
        if T > end: return INF                                # new: a gate is never evaluated past the life
        if name is not None:
            if kind == 'exact' and not gate(name, T): return INF
            while kind == 'wait' and not gate(name, T):
                T += 1
                if T > end: return INF
        T += post
        if T > end: return INF                                # new: a landing past the end is "not reached", not a bound
    return T
```

- **Why both checks are needed.** Without the first, an exact gate is asked for a frame that does not exist. Without the second, a last stage with a post-delay can land one frame past the end and still be compared.
- **`check` prints one more line.** On a life that is not dense, a listed path with a finite bound and no measured movement prints "missing: listed, never moved". On the dense life it already fails by the equality.
- **No size is kept (CCEX3 E2-2).** `rec.first_moved()` compares each element's tangent with zero inside the kernel and returns a frame number. The tangent itself is freed there. `log` accepts frames and names only; a float raises (`guard.no_size_logged`). How far her act would move his forecast is therefore never written down, even on synthetic lives.
- **The test-only clock offset** (β₀ = 40 s⁻¹ on the mark-dense life) is allowed on synthetic lives inside the guard, both in phase 0b and at gate checkpoints. The context manager restores the parameter's use on exit; a training or live forward that sees a nonzero offset raises.
- **The scheduled re-run prints its exemption.** A direct request on a trained copy of an `untrained_only` family raises.

### 2.2 Members and lives

- **`guard_ring_len`:** 40 for J-allo-a's eight lives and 600 for its one full-length run; the training ring stays 600. Other families: none.
- **Window arithmetic (EX2's, by hand):** 54 rows on dense and mixed lives. On the sparse life, 104 = 54 + the 50 absence rows.
- **Lists by family:** tc and ctg (EX2 §1.3), J-allo-a (EX2 §1.3), J-iv-a and J-ta″ (EY6). EX3 to EX6 are not act lines: `max_delay` 0 and no list.

---

## 3. Time

### 3.1 Two functions, so that a lived moment is never stopped

```python
# harness/time.py -- gap seconds go through the operator's row; the 0.1 s of a real frame never does
class Durations(NamedTuple): raw: Tensor; clock: Tensor; flow: Tensor              # [...,1], [...,1], [...,d_part]
def own_time(gap_s, cfg, *, part):                                                 # gap_s [...,1]: seconds of absence, 0 on an in-session frame
    D = cfg.kappa_u(gap_s)                                                         # registered, monotone, kappa_u(0) = 0; raw: identity; stopped: 0
    go = cfg.stance.moves & cfg.slot.declares(part, 'moves') & ~cfg.held(part)     # one stance per stream; [...,d_part] bool
    return Durations(gap_s, D, torch.where(go, D, 0.))
def row_time(d, real):                                                             # real [...,1] in {0,1}; for families that take ONE duration tensor
    return Durations(d.raw, d.clock + DT * real, d.flow + DT * real)               # DT = 0.1; applied once, after the row
def grid_plan(gaps, L, *, growth, first=0.1):                                      # EX3: growth 2; EX4: growth 1.25; gaps per stream {t: (D_clock, D_flow)}
    ticks = [[] for _ in gaps]
    for s, g in enumerate(gaps):
        for t in range(L):
            if t in g:
                Dc, Df = g[t]
                n = max(1, ceil(log1p((growth - 1) * Df / first) / log(growth) - 1e-9))
                w = [first * growth ** k for k in range(n - 1)]; w.append(Df - sum(w))   # the last tick takes what is left
                ticks[s] += [(L, h, Dc * h / Df if Df > 0 else Dc) for h in w]     # Df = 0 ("only fades"): one tick, flow 0, the whole clock
            ticks[s].append((t, DT, DT))
    return pad_identity(ticks, L)                                                  # an sm.Plan; W.tick_plan returns slot.planner(gaps, L)
```

- **Where the fault was.** v10.9 multiplied whatever duration it was given by the clock factor and the stance. A family with one duration tensor put 0.1 s on its real frames into it. Under "only fades" that held her still during the session as well.
- **The rule.** Gap seconds go in; the row acts on them; 0.1 s is added to clock and flow afterwards, on real frames.
- **Who must not add it.** A family that already carries its own frame step would get it twice:

| Family | How real frames get their 0.1 s | `takes_row_time` |
|---|---|---|
| J-sm and its joins, J-ps·sm, J-sm·cat, EX3, EX4, EX6 | the plan's real tick (t, 0.1, 0.1) | no |
| the body (`composed(dt=0.1)`) | its own argument | no |
| EW4's categories and the act lines (`inp.dt`) | their own argument, chosen by the absence flag | no |
| **EW3 main; EX5 (one step holds the gap and the frame)** | `W.row_time` | **yes** |

- **Test, `own_time.frame_unmoved`:** on a life without absences, the outputs under "only fades" and under "stopped" equal those under "moves" bit for bit, for every hosted family. With an absence, the same holds up to it. *By hand:* `gap_s` = 0 gives clock 0 and flow 0 at every row level, since κ_u(0) = 0; the added 0.1 s does not read the row.

### 3.2 One planner per family

`W.tick_plan(batch, cfg, part=, snap=)` forms the gaps through `own_time` and returns `slot.planner(gaps, L)`.

| Family | Planner | Ticks | Snapshot |
|---|---|---|---|
| J-sm and joins | EW2's `sm.plan` | ⌈D/(0.8 τ̂)⌉, capped | yes |
| EX3 | doubling grid | 14 at 1,000 s, 20 at 28 h, 27 at three months | no |
| EX4 | its own `rn.plan`, growth 1.25 | 15, 41, 56, 71 at 10 s, 1 h, 1 day, 30 days | no |
| EX6 | EW2's `sm.plan` without its `Step`; EY4 is writing one plan per field | as J-sm | yes |

- The tick counts follow from Σ_k 0.1·g^k ≥ D, that is n = ⌈log(1 + (g − 1)D/0.1)/log g⌉.
- `grid_plan` is a helper, not a second owner: EX4's `rn.plan` stays the text of record, and EX3's module takes the helper until EY3 files its own. **My reading, theirs to correct:** the last tick takes what is left, and the clock is shared in proportion to the flow. EX3's carried pair (grid position, elapsed time) for chunks that end inside an absence stays in its module.
- "Only fades" gives one tick with flow 0 and the whole clock. "Stopped" gives an identity tick.

### 3.3 EX5's line, restated (until EY5 files)

```python
d = W.row_time(W.own_time(bt.gap_s, cfg, part='m'), bt.real); dc, df = d.clock, d.flow   # [B,L,1]: the gap at its first real frame, plus 0.1
```

It replaces `dc, df = W.own_time.clock(bt), W.own_time.flow(bt)`. Its display does not change: Δt^c and Δt^f are these two.

### 3.4 When the operator's change applies

**Corrected (CCEX3 E1-1).** v10.9 said "one stance per life" as if it bound the operator. It is a rule for training only.
- **Training:** one draw per stream per life, so each life is lived under one row.
- **Live:** the row is the operator's at any time. **A change applies from the next absence.** An absence already running finishes under the row it began with. The change is logged with its time.
- `rows.one_stance_per_stream` skips a stream whose log holds an operator change, and checks each stretch between changes instead.

---

## 4. The shared step, whole

`engine/sm/step.py`, EW2's text with three amendments. **The registry's hash is of this listing** (sha-256, first 16 digits: `e5018df018336b2c`). EW2 stays its owner.

```python
# engine/sm/step.py -- sm.Step: THE code of record for the slow manifold's lines (1)-(2). Owner [P-EW2]; text as amended by EY1 (v10.10): A-1, A-2, lip.
TAU_LO, TAU_HI, HS = 0.125, 100., 0.8                     # engineering; tau range, substep bound h <= HS (never by loss)
@dataclass(frozen=True)
class Snap:                                               # num.hard kind 'sched', snapshot declared: built at init, on load, on every weight swap, after each optimiser step
    tau0: float; vU: Tensor; vV: Tensor; gapU: float; gapV: float; step: int     # vU, vV [R]: fp64 top eigenvectors of U^T U, V^T V, cast fp32
@dataclass(frozen=True)
class Plan:                                               # per-stream tick plan; host-built before the chunk; every field schedule-tagged
    src: Tensor; df: Tensor; dr: Tensor; pad: Tensor; frame_tick: Tensor          # [M,K] long (src == L: the absent slot), [M,K], [M,K], [M,K] bool, [M,L] long
    def rows(s, n): return Plan(*(t.repeat_interleave(n, 0) for t in (s.src, s.df, s.dr, s.pad, s.frame_tick)))   # n rows per stream (particles)
def tau_of(u): return TAU_LO * (TAU_HI / TAU_LO) ** torch.sigmoid(u)               # the one tau map; u = w_tau . input + b_tau (owner's)
def plan(gaps, L, *, tau0: float, n_cap: int) -> Plan:                             # gaps: per stream {t: (D_clock, D_flow)} from W.own_time(part='z')
    ticks = [[] for _ in gaps]
    for s, g in enumerate(gaps):
        for t in range(L):
            if t in g:
                Dc, Df = g[t]; n = max(1, min(ceil(Df / (HS * tau0)), n_cap)); De = min(Df, n_cap * HS * tau0)
                ticks[s] += [(L, De / n, Dc / n)] * n                             # substeps at the absent input; h = De/(n tau0) <= 0.8
            ticks[s].append((t, 0.1, 0.1))                                        # the real frame
    return pad_identity(ticks, L)                                                 # pads (L, 0, 0) flagged pad=True; frame_tick per real frame
class Step(nn.Module):
    def __init__(s, N: int, R: int, *, act: str, lip: str = 'one'):               # sm.act {'tanh','hardtanh'}, sm.lip {'one','free'}: never by loss
        super().__init__(); s.N, s.R, s.act, s.lip = N, R, act, lip
        s.U, s.V = Parameter(torch.randn(N, R)), Parameter(torch.randn(N, R))   # overlaps ~ 0 at birth: no slow direction
    @torch.no_grad()
    def snapshot(s, tau0: float, step: int) -> Snap:                              # on the four events of Snap; fp64, CPU, single thread
        eU, QU = torch.linalg.eigh((s.U.T @ s.U).double().cpu()); eV, QV = torch.linalg.eigh((s.V.T @ s.V).double().cpu())
        return Snap(tau0, QU[:, -1].float().to(s.U.device), QV[:, -1].float().to(s.V.device), float(eU[-1] - eU[-2]), float(eV[-1] - eV[-2]), step)
    def norm(s, sn: Snap):                                                        # sigma_max = ||U v1|| (exact for this U; gradient u1 v1^T)
        if s.lip == 'free': return s.U, s.V                                       # V-SM's and EX6's free cells; num.tol then allows 'one_step' only
        f = lambda M, v: M * torch.clamp(math.sqrt(s.N) / torch.linalg.vector_norm(M @ v), max=1.)
        return f(s.U, sn.vU), f(s.V, sn.vV)
    def phi(s, v): return torch.tanh(v) if s.act == 'tanh' else v.clamp(-1., 1.)
    def forward(s, z, C, tau, *, df, dr, pad, zb, r_min, UV):                     # ONE TICK. z [M,R]; C [M,N]; tau, df, dr, r_min [M]; pad [M] bool; zb [M,R]
        Ut, Vt = UV; p = s.phi(z @ Ut.T + C)                                      # line (1)
        a, c = 1. - df / tau, torch.exp(-r_min * dr)                              # forward-Euler share; exact floor fade
        y = a[:, None] * z + (1. - a)[:, None] * ((p @ Vt) / s.N)                 # line (2) before the floor
        return torch.where(pad[:, None], z, c[:, None] * y + (1. - c)[:, None] * zb)   # pads exact; zb only times (1 - c)
    def scan(s, z, C, tau, *, plan: Plan, zb, r_min, UV, frame_hook=None, fused=False):   # C [M,S,N], tau [M,S] at source slots -> Z [M,K,R]
        if fused and frame_hook is None and s.lip == 'one': return RunScan.apply(z, C, tau, plan, zb, r_min, *UV, s.act)   # §6: same ops, one block per row
        Cs = C.gather(1, plan.src[..., None].expand(-1, -1, C.shape[-1])).unbind(1); ts = tau.gather(1, plan.src).unbind(1)   # A-1: one gather, K views
        Z = []
        for k in range(plan.src.shape[1]):
            if frame_hook is not None: z = frame_hook(z, k)                       # e.g. EW3's ancestors, called on every tick; acts on real-frame ticks
            z = s(z, Cs[k], ts[k], df=plan.df[:, k], dr=plan.dr[:, k], pad=plan.pad[:, k], zb=zb, r_min=r_min, UV=UV)
            Z.append(z)
        return torch.stack(Z, 1)
```

- **A-1:** the gather over source slots happens once per chunk. The loop reads views.
- **A-2:** the snapshot's comment names its four events (§1 of v10.9, item 7).
- **`lip`:** `free` returns the raw matrices. It exists for the booked V-SM cell and for EX6's C-free, is never chosen by loss, never runs fused, and may use one-step tolerances only.
- **The call-site lint resolves instances.** `F.sm(...)` is a call of `Step.forward`, and `F.sm.scan(...)` of `Step.scan`; both are matched against this file's signatures. Negative control: a caller that passes `dt=` must be refused.
- J-ps·sm's and J-sm·cat's restated calls in EX1 §2.3 and §2.4 are unchanged and fit this text by reading.

---

## 5. `ring_push`, filed

EX2 could not see this function's body, and no file held one. The act lines' first line reads the traces through frame t + 1 − δ, so the ring must hand back that row at frame t.

```python
class Ring(NamedTuple): src: Tensor; xe: Tensor; mem: Tensor | None; n: Tensor     # [B,d,25], [B,d,X], [B,M,K+1,8] (perm arm only), [B] long: real rows pushed
def ring_init(B, d, X, *, M=0, K=0):                                               # d = qc.dead_time >= 1; M = d + 30, the longest member lag; zero = no event and no exposure
    return Ring(zeros(B, d, 25), zeros(B, d, X), zeros(B, M, K + 1, 8) if M else None, zeros(B, dtype=long))
def ring_push(ring, src, xe, gap, *, members=None):                                # frame t: put row t, hand back row t + 1 - d
    live, B = gap < .5, arange(len(ring.n))                                        # [B]; on an absence row nothing is written and n stands still
    def put(buf, row):
        slot = one_hot(ring.n % buf.shape[1], buf.shape[1]).bool() & live[:, None]                     # [B,len]
        return where(slot.view(*slot.shape, *[1] * (buf.ndim - 2)), row[:, None], buf)                 # out of place: autograd and tangents pass
    s, x, n = put(ring.src, src), put(ring.xe, xe), ring.n + live
    m = put(ring.mem, members) if ring.mem is not None else None
    return Ring(s, x, m, n), (s[B, n % s.shape[1]], x[B, n % x.shape[1]])          # slot n mod d after the push = the oldest row, t + 1 - d
def ring_member(ring, lag): return ring.mem[arange(len(ring.n)), (ring.n - lag) % ring.mem.shape[1]]   # read BEFORE the push of t: row t - lag, 1 <= lag <= M
```

- **Index check by hand.** Before the push at frame t, `n` = t and rows t − δ … t − 1 are held. Row t goes to slot t mod δ and overwrites row t − δ. Slot (t + 1) mod δ then holds the row congruent to t + 1, and the only such row held is t + 1 − δ. At δ = 1 that is row t itself.
- **Members.** The arm calls `W.bet` before the push, so the members' ring holds rows t − M … t − 1. Slot (n − λ) mod M holds row t − λ for 1 ≤ λ ≤ M. M = δ + 30 covers every lag in Λ.
- **Before the ring fills,** a slot is zero: no event and no exposure, so it writes nothing false and needs no validity bit.
- **Absences.** The ring counts real frames only. On an absence row nothing is written, `n` stands still, and `W.traces` holds the traces (its `gap` argument), so the returned pair is not used.
- **`tc.ring_index`** (one impulse, exact frame) stays the first coverage test. If it fails, the code changes and not EX2's list.
- EW6's call is unchanged. `W.bet('perm')` reads `ring_member(ring, λ)`.

---

## 6. Tolerances, groups, drains, and what is checked where

### 6.1 One tolerance rule, with a declared recurrence

```python
def tol(kind, *, u, n_red, recurrence, L=1, S=1., k=4):                           # recurrence: 'diagonal' | 'matrix_nonexpansive' | 'expansive'
    c = sum(ceil(log2(n)) for n in n_red) + 2                                     # EW2: (32, 1024) -> 17
    if kind == 'one_step': return c * u * S + 2. ** -126
    if recurrence == 'expansive': raise NotCertifiable(kind)                      # EX3, EX4, EX6, sm.lip = free
    if kind == 'trajectory': return L * c * u * (1. + S)                          # fp32 against an fp64 loop only
    if kind == 'backward' and recurrence == 'diagonal':                           # EW5's Proposition T with CCEW1's floor
        return (4 * L + k + 1) * u * S + (2 * L + 1) * 2. ** -126 * max(1., S)
    if kind == 'backward': return L * c * u * S + L * 2. ** -126                  # adjoint of z only; both sides read the same saved fp32 z
```

- **Why the matrix form holds, by hand.** The adjoint of a non-expansive step is non-expansive. Each of L reverse ticks adds at most c·u·S of rounding, where S bounds the sums of absolute operands. Nothing already present grows. So the total is at most L·c·u·S.
- **A condition CCEX2's repair needs and does not state:** the fp64 reference must read the same saved fp32 states z. The reverse kernel recomputes p from saved z. If the reference used its own fp64 trajectory, the forward error would enter through φ′ and the bound would not hold.
- **A limit:** this bounds the adjoint of z. A parameter's gradient sums L products of that adjoint, so its error can reach the order of L²/2·c·u·S in the worst case. I give no tighter form. `sm.kernel_vs_loop` therefore certifies the adjoint at every tick and one tick's parameter gradient given the adjoint; the sum over ticks is compared fp64 against fp64.

### 6.2 Group rules on one card

```python
class OneCard:                                                                    # gives EX2's group_rules its `read` and `restart` on one GPU
    def read(s, run, what):                                                       # e.g. 'share@5%'; trains only this run, only as far as needed
        stop = s.reg.step(what, run)                                              # optimiser steps: max(ceil(p * run.gate_steps), T_MIN)
        while run.step < stop:
            run.load(); run.train_to(s.reg.next_point(run.step, stop))            # never jumps over a registered point
            run.record(s.reg.stats_at(run.step)); run.checkpoint(); run.release() # every statistic due there, so a later rule can read an earlier point
        return run.stat[what]
    def restart(s, out, only=None):                                               # same seeds, one shared outcome per compared group
        for run in only or s.group: run.reset(step=0, stat={}, outcome=out)
    def finish(s, out):
        assert len({sha(run.outcome) for run in s.group}) == 1                    # group.same_rule_outcome
        for run in s.group: run.load(); run.train_to(run.gate_steps); run.checkpoint(); run.release()
```

- EX2's `group_rules(group, read)` is unchanged: `read` is `OneCard.read` and `group.restart` is `OneCard.restart`. A read no longer waits for a run that cannot start.
- **Order.** R1 reads at 5 %, R2 at 10 %, and the share, which reads at 5 %, comes last. A member that is already at 10 % recorded its 5 % figure on the way, so nothing is retrained to read it.
- **Points are optimiser steps, with a stated minimum.** One pass over Seamless is about 3,800 steps at B = 64 and L = 600 (4,065 h; about 7,600 with both seats as subject). A gate of 20 % is 760 to 1,520 steps, so 5 % of a gate is 40 to 75 steps and 20 % of it is 150 to 300. The walk statistic needs about 1,900. **T_MIN = 50 steps** (engineering, never by loss) keeps a 5 % read from resting on fewer. Every firing prints its step count.
- A single churning level prints under "engineering print". It asks nothing of the operator and changes nothing by itself (CCEX3 E2-5).
- The cost of a restart is bounded by keeping a checkpoint at every read point: at most about 3.2 GPU-h per compared group, by CCEX2's arithmetic.

### 6.3 Drains, and the recent window

- **A drain is a schedule event.** It lands before the row it is dated to, and a snapshot of the whole state is taken first.
- **A his-only drain also clears his half of every short input window on the same tick (CCEX3 E3-5).** Encoders read eight frames. Without this, the next seven frames would write him back in. `W.drain` sets his seat's rows in the window to the absent input and leaves hers. This holds for every family that offers a his-only form, and it is a consequence of the drain, not a scope of its own.
- **Drain forms by family:** full (all); EX3's his seat, two forms; EX5's class forms and its re-key; EX4 and EX6 full only. None is chosen.
- **What a his-only drain leaves** is printed with it (B.8).

### 6.4 The complex state

EX5's m ∈ ℂ^{520} is stored as [..., 520, 2] fp32 pairs wherever the host copies, hashes, compares or checks a leaf. A tolerance bounds the modulus of the difference, with S the modulus. The leaf check marks an entry as moved if either part moved. Codes are keyed by (run seed, stream, life, class, drain count), so a drain changes the key without a stored list. Live, the source of a key is not reproducible, and the life's own log holds it.

### 6.5 Where each check may run

| Family | `leaf_scope` | Why | Rooted keywords for the call lint |
|---|---|---|---|
| EX3 | `untrained_only` | its port carries her input into his seat, so a check on a trained copy would compute his forecast under a changed frame of hers | `h`, `hc` from the plan |
| EX4 | `untrained_only` | every quantity mixes both people | `dt_f`, `dt_c`, `r_min`, the pull point |
| EX5 | `untrained_only` | the pairings mix both people | `dc`, `df` from `row_time` |
| EX6 | as filed: movement bits of z on any copy; any check that reads a forecast on untrained copies only | same | `df`, `dr`, `pad`, `zb`, `r_min` |

The scopes of EX3 to EX5 are the host's reading of CCEX3 E1-7. An EY owner may narrow them, not widen them.

---

## 7. The permanence floor: one sentence per kind of state

v10.9 used one sentence for every family. It was true of some. These replace it. **No level is chosen.** The levels listed are none, 1/week, 1/day and 1/hour.

| Kind of state | Families | What a floor does |
|---|---|---|
| **An added fade on a state that cannot expand** | J-sm, J-sm·cat's z, J-ps·sm's cloud | "Two different pasts come together at least as fast as e^{−r·D}. With a floor there is one resting point, and it depends on the pull." |
| **A lower bound on a learned rate** | the map family, EQ6, EW3 main, J-ps·sm's weights, EW5 B's and C's maps, the act tables and banks | "Nothing here can be learned to last longer than about 1/r." |
| **The categories' mass** | EW4 and its joins | "It sets how fast a category dies, never which one. At pull on, the inherited ones persist." |
| **Not reached** | EW5's body; A's ring | "The floor does not reach this." |
| **A fade after each exchange** | EX3 | "At pull off the total stored falls at least as fast as e^{−r·D} in an absence. At pull on the pull can add stored quantity, so G1 and G3 do not hold. No bound is given on how fast two pasts come together." |
| **A state that can sustain itself** | EX4, EX6 | "Where the floor acts decides what it means. Inside the flow, a slow floor may not end what is held. At the end of an absence, it blends by 1 − e^{−r·D} toward the pull's point, which matches what this row has meant so far. Both are labelled, neither is chosen. **Neither bounds what is held while the two are together.**" |
| **An added rate on each coordinate** | EX5 | "What two pasts differ by falls at least as fast as e^{−r·D}, on top of the learned rate." |

- **For EX4,** the placement at the end of the absence is a second, offered placement (CCEX3 E4-1). Its filed line (2) carries the floor inside the solve. That arm is reported as "**not the record's floor**" until the operator says otherwise. EY2 owns the text.
- **For EX6,** `end` matches the recorded label; `each` is the reported arm.
- **Any sentence that says something is held must name the placement it was measured under.**

---

## 8. What is attached, and what waits

### 8.1 v10.9's eight attachment points

X-1 to X-5 and X-7 are filled by EX2. X-6 is filled as a pointer (item 8). X-8, the columns, is filled in B.10. An unfilled point raises and names its owner, as before.

### 8.2 Points for this round

| Point | Owner | What attaches | Until then |
|---|---|---|---|
| **Y-1** | EY6 | EW3 §9.1's particle step with the new duration form | EW3 main raises |
| **Y-2** | EY6 | EW4's `cat_step` with the new duration form | J-cat-b and J-cat-b·n raise on their first row |
| **Y-3, Y-4** | EY6 | first-effect lists for J-iv-a and J-ta″ | the label "late gated effects not certified on sparse lives" |
| **Y-5** | EY6 | a ladder rule a gate can use | the share only; the walk is a print |
| **Y-6** | EY2 | [P-EY2]: EX4 repaired, `floor_at`, corrected flow, own-source term, join | [P-EX4] |
| **Y-7** | EY3 | [P-EY3]: EX3's port, own-source cell, baselines, join | [P-EX3] |
| **Y-8** | EY4 | [P-EY4]: EX6 on one plan per field, its price | [P-EX6] |
| **Y-9** | EY5 | [P-EY5]: EX5's load, drain labels, pull and floor | [P-EX5] |

- **EY6 restates Y-1 and Y-2 in parallel with this file. Its texts are not duplicated here.** The one thing they must fit is §3.1: EW3 main declares `takes_row_time = True` and reads `dur['Z']`; `cat_step` keeps `inp.dt` and reads the body's `d.flow`.
- **When an EY file is filed, its column supersedes the EX column it deepens,** after its 0b group passes and its count is confirmed. On its own module the EY file governs. A join is a new column and inherits nothing.

### 8.3 EW6's flags, registered

`tc.bank ∈ {off, tilt, perm}` (alias `bank_form`); `tc.bank_read`; `tc.rate_view ∈ {his, her}`; `tc.mark_view ∈ {his_own, her_masked}`; `ctg.rate_view ∈ {his, her}`; aliases `tcah`, `tcae`, `ctgh`. None is chosen by loss.

---

## 9. Every objection from the EX critics against EX1 and EX2, with its repair

| # | Objection | Repair | Where |
|---|---|---|---|
| **CCEX1** | | | |
| EX1-m1 | EW3, EW4 and EX5 still call retired duration forms | EX5 restated; EW3 and EW4 raise until EY6's texts attach | §3.3; §8.2 |
| EX1-m2 | the step's text of record lies in two files | printed whole; the hash is of that text | §4 |
| EX1-m3 | the guard makes its records before it knows the window | reordered | §2.1 |
| EX1-m4 | the lint cannot see a call through an instance | instances resolve to `forward`, with a negative control | §4 |
| EX1-m5 | the de-glued total is 2,966 | corrected | top |
| EX2-m1 | the bound can evaluate a gate, or land, past the life's end | two checks | §2.1 |
| EX2-m2 | no lists for J-iv-a and J-ta″ | EY6's; the label stays | Y-3, Y-4 |
| EX2-m3 | `ring_push` has no body on file | filed with an index proof | §5 |
| **CCEX2** | | | |
| items 1–20 | the code base and the rules file do not fit | one table | §1 |
| beside | the walk cannot be read at the gate; read points in per cent hide how few steps they are | steps, a minimum, printed counts; the walk at the end | §6.2 |
| beside | EW4's 10⁻¹² clamp | kept under `cat.no_nan` | B.3 |
| **CCEX3** | | | |
| **E1-1, serious** | "one stance per life" would bind the operator | training rule only; live, from the next absence, logged | §3.4 |
| E1-2 | `gap_replay` says "no place" where the file is silent | exact words per family | B.5 |
| E1-3 | no `partner_drain` row | added to every column | B.10 |
| E1-4 | imported cells that were later corrected look current | "superseded by" marks per cell | B.10 |
| E1-5 | `ache.ages`'s placement list is incomplete | EW5 C, J-cat-b, J-cat-b·n, J-sm-b | B.10 |
| E1-6 | the scheduled re-run on a trained copy | it prints its exemption; a direct request raises | §2.1 |
| **E1-7, serious** | the leaf check would run on trained EX3 to EX5 | scopes | §6.5 |
| E2-1 | "this level alone would have fired" reads as evidence about a level | headed "engineering print; not evidence for or against a level", and never printed beside that row | §6.2; B.8 |
| **E2-2, serious** | the tangent record holds how much her act moves his forecast | frame numbers only; a float raises | §2.1 |
| E2-3 | the test-only offset has no stated bounds | synthetic lives inside the guard; refused elsewhere | §2.1 |
| E2-4 | EX2's row block lacks `partner_drain` and `self_nonarrival` | both added to the per-set block | B.5 |
| E2-5 | what a single churning level asks | nothing | §6.2 |
| coverage | two figures | EX2's govern | B.1 |
| "impossible" | EW3's word about provenance is too strong | the seal's scope sentence replaces it | B.8 |

**Objections against EX3 to EX6 that change a column or the host.** Those that need a new line, proof or cell are their EY owner's and are not answered here.

| Objection | Host's part | Owner's part |
|---|---|---|
| **E3-5 (EX3, EX5):** the window writes him back after a his-only drain | §6.3, for every family | — |
| E3-1, E3-3: the room 1 − ‖x‖² is shared by both seats, and draining his enlarges hers | label | EY3 |
| E3-2: what he already changed in her stays | label beside the drain row | EY3 |
| E3-6, E3-7 | labels; missing rows filled | EY3 |
| **E4-1:** a floor inside the flow is not the record's floor | §7; two placements | EY2 |
| E4-2, E4-3 | labels | EY2 |
| **E5-1:** pull off also switches off learned forgetting | the difference is printed beside the row; "nothing fades" is marked a separate cell | EY5 |
| E5-2, E5-3 | cells corrected | EY5 |
| E6-1, E6-2, E6-4 | placement labels; "standing peak" print; drain label | EY4 |
| EX4's switch claim | withdrawn whatever the loss if `rn.n_rests` = 1 | EY2 |
| EX5's comparison | only against V-SSM, V-LA and V-split at 1,040 | EY5 |

---

## 10. Code structure (v10.9 §6 holds; changed files)

```
engine/sm/step.py            §4's text (owner EW2)
engine/body/law.py           EW5's, with EX2's rest() and shape contract
engine/hosted/               ew*/, ph/ (EX3), rn/ (EX4), bc/ (EX5), nf/ (EX6): the owners' modules, imported and hashed
engine/hosted/ey2 … ey6      attachment points Y-1 to Y-9
harness/time.py              own_time, row_time, grid_plan, tick_plan's dispatch
harness/ring.py              Ring, ring_push, ring_member
harness/gated_bound.py       EX2's four functions with §2.1's end checks
harness/guard.py             run_guard
harness/tol.py               one rule, declared recurrence
harness/groups.py            OneCard; EX2's group_rules
harness/drain.py             schedule events, window clearing, snapshot first
harness/leaf.py              ComplexLeaf; leaf scopes
```

**The forward pass** (25 lines; shapes in comments):

```python
def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default; B = 64, L = 600
    W = W.bind(batch)                                                   # rows, the one stance per stream per life, kappa_u
    if slot.gap_plan == 'per_stream_ticks':                             # J-sm and joins, J-ps.sm, J-sm.cat; EX3, EX4, EX6
        slot.assert_snapshot_fresh(W.param_version)                     # vacuous where the planner needs no snapshot (EX3, EX4)
        return slot.run_chunk(batch, st, W, cfg)                        # calls W.tick_plan -> slot.planner
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw
    for t in range(batch.L):
        s, key = batch.sched(t), batch.key(t); live = ~s.pad_rows()     # [B]
        st = W.drain(slot, st, s.event)                                 # scheduled drains land before the row; his-only also clears his window half
        dur = {p: W.own_time(s.gap_s, cfg, part=p) for p in slot.parts}            # gap seconds only: [B,1], [B,1], [B,d_part]
        if slot.takes_row_time: dur = {p: W.row_time(d, s.real) for p, d in dur.items()}     # EW3 main, EX5; never a family with its own dt
        if s.any_gap and any(slot.gap_form[p] in ('substep', 'only_fades') for p in slot.parts):
            g = W.gap_rows(s, live); ab = batch.absence_row(t, dur, rows=g, log1p=slot.wants_log1p_delta)
            ab, sa = slot.reenter(st.act, ab, st.take(g), cfg) if cfg.acts else (ab, st.take(g))
            so_g, sub = slot.gap_substep(ab, s.sub(g), sa, W, cfg, key=key.site('absence'))
            st = st.put(g, sub.replace(act=NULL_ACT), clear=slot.cleared_at_gap); trk = W.keep.advance_where(g, trk, so_g.aux)
            if cfg.acts: drw = drw.put(g, W.acts.draw(W.acts.typed(slot, so_g, sub, cfg), cfg, key=key.site('draw_gap')))
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag)); fr = fr.with_ghost(batch.ghost(t)) if slot.acts_forms else fr
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg, key=key.site('draw')) if cfg.acts else drw)
        inp, st1 = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)
        so, st1 = ckpt(slot.step, every=slot.ckpt_every)(inp, s, st1, W, cfg, key=key, dur=dur)      # lines (1) to (3)
        st = tree_where(live, st1, st); kf, trk = W.keep.flag_from_aux(so.aux, inp, trk, where=live)
        if cfg.acts: st = st.replace(act=where(live, inp.act_draw.a, st.act)); drw = tree_where(live, W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg, key=key.site('draw')), drw)
        outs.append((so.mu, so.var, live)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

**New tests.** Phase 0a: `guard.order`, `slot.conform.guard_members`, `owner_call_sites` on `own_time`, `rows.no_empty_cell`, `sets.coverage_line`, `rn.no_linalg_solve`, `nest.v23_1`. Phase 0b, first: `body.rest_grad_finite`, `cat.no_nan` with the all-empty backward. Then `own_time.frame_unmoved`, `own_time.kappa`, `plan.wrapper_equal`, `tc.ring_index`, `sm.lip_free_unclamped`, `num.tol_forms`, `leaf.complex_roundtrip`, `drain.window_cleared`, `guard.no_size_logged`, `rules.one_card`.

**`nest.v23_1`:** with no EX or EY family configured, v10.10 equals v10.9 bit for bit on every setting v10.9 could run. The two changes that could move a value are the ring (no body on file before) and `row_time` (the callers raised before).

---

## 11. Parameters, state, inputs, outputs and cost

- **Inputs:** both people's observed features per 100 ms from the loader (`Windows`), [B, L, 2, channels] with validity, B = 64, L = 600; gap seconds [B, L, 1]; the operator's rows per stream. **Outputs:** μ and σ² for both people at each horizon.
- **v10.10 itself:** 0 parameters, 0 GPU-hours, 0 carried state beyond the owners'. `ring_push` holds δ·(25 + X) numbers per stream, plus M·(K + 1)·8 on the arm.

| Family | State per stream | Parameters | κ̂ 4090 / 3090 | Cost per frame, dominant part |
|---|---|---|---|---|
| S, C and earlier families | as v10.9 §7 | as v10.9 | as v23 | as v10.9 |
| J-sm (the common baseline) | 32 | 211,873 | 1.05 / 1.45 | two products with 1,024 × 32 matrices |
| EX3 | 32 | 92,160 | 1.05 / 1.45 | one 32 × 32 solve |
| EX4 | 40 stored, 32 free | 117,168 | 1.10 / 1.50 | eight 5 × 5 eliminations |
| EX5 | 1,040 | 677,575 | 1.08 / 1.48 filed; **1.62 / 2.42 if it behaves like EQ3** | unbinding sweeps over codebooks |
| EX6 | 32 | 82,040 | 1.05 / 1.45 | softmax over the grid per field |

- **Memory:** by shapes, every new block leaves at least 10 GiB on a 24-GB card, except EX5, which needs checkpointed sweeps. EX5 is not run before `mem.reserved` passes with them.
- **On the brain's side:** whether one frame of each new family fits in 100 ms on the Mac is not measured. Phase 0a prints it.

## 12. Training data and objective

- **Data:** the Seamless Interaction train split, in lives that chain interactions, read at 100 ms for both people. Absences follow the labelled synthetic gap law. No data was opened for this file.
- **Objective:** L_pred, the masked Gaussian negative log-likelihood of both people's features 2 to 30 s ahead, plus the VIB term, each setting's own likelihood terms, and the K4 terms at (0.4, 0.2, 0.4) with the word clause at factor 1. **No term rewards, scores or selects his expressions.** No test, plan, group rule, drain, label or price carries a gradient.
- **Learned, not derived:** every rate, map, code, key, position, flow and need port. Grids, minimum steps, tolerances and caps are labelled engineering. No situation, behaviour or emotion category is named in any line, flag, test, record or log; `names.lint` covers the new columns.
- **Why it makes her state carry the Principles:** to forecast both people half a minute ahead, across absences, a state must keep what of the lived past still matters (Principles 1, 2, 10). He is read only through her own body map (Principle 3). Needs come to rest when met and nothing rewards them (Principle 6). What this version adds is narrower: an operator's row on absences now changes absences and nothing else, and a comparison between two states no longer compares two clocks.
- **What it cannot give:** the recordings are of other people. What these states learn to hold is learned from them. The final training set is the operator's.

## 13. Training recipe and baselines

- AdamW, learning rate from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; chunks of 600 frames at B = 64, state carried and detached; single interactions for the first 15 %. The gate is 20 % of a run. Each owner's recipe governs its own block.
- **Baselines at equal carried state:** every new field against **J-sm and a GRU of 32 at gate scale**, in every block; then its own cells (B.4). EX5 is compared at 1,040 numbers and never with a 32-number state.
- **What would refute a part of this file, on the home card:** `tc.ring_index` off by one frame (§5 is wrong); in-session frames that differ between stances (§3.1 is wrong); `sm.kernel_vs_loop` above the matrix bound on a correct kernel (§6.1's argument misses a term).

## 14. Comparison with existing operations

| Operation | v10's own settings | The four new columns, in one line each |
|---|---|---|
| **Attention** | a recurrent map read by a per-block softmax over a few slots, not over the past | none reads past frames; EX5 unbinds two factors from one code |
| **SSMs (S4, Mamba)** | input-gated decay, but the write depends on what is held | EX5's write and decay are a diagonal complex SSM; its read is not |
| **Linear attention, fast weights** | a fast-weight map with a Kalman gain or an elastic part | EX5 is a fast-weight-like sum in a fixed-size code |
| **LSTM, GRU** | per-entry certainty instead of a sigmoid gate | EX3 without its port is two gated cells coupled by one scalar (CCEX1); EX4 conserves a total and lets a quantity speed its own making; EX6 has several resting places per field, where one gate has a rate |
| **NTM, DNC** | no addressable external memory | none has addresses |

The recurrent-network family of the slow manifold was compared in EX1 §10; that stands. **v10.10 can represent nothing that v10.9 could not.**

## 15. Ingredients, and what was left out

- **Used, through their owners:** v10's list from op-round-EA/X1 to X3; the slow manifold's sources (research/nair-2023-vmhvl-line-attractor.md, research/vinograd-2024-causal-line-attractor.md, research/mastrogiuseppe-ostojic-2018-low-rank-rnn.md); the body's (research/keramati-gutkin-2014-homeostatic-rl.md, research/sterling-2012-allostasis.md); EX3 to EX6's own lists in their files. A ring buffer, geometric time grids and checkpointed barriers are standard engineering.
- **Left out:** any display change; EW3's and EW4's restated steps, the two missing path lists and a gate ladder (EY6's); any repair inside a new field's own line (EY2 to EY5); any join of my own; a tighter bound on parameter gradients.

## 16. What could reach Claude

Nothing. No line, state, quantity, code, peak, phase, need, drain, count, label, price or test result produces text or enters a prompt. `guard.no_prompt` covers the four new columns and every EY point. **No fixed text for Claude is proposed.**

---

# §B. Harness v24 (exempt from the count)

v24 is EX1's v23 with the changes below. Sections not amended here hold. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.**

## B.1 The sets, re-summed; none ranked

**"The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows follows the critics' files, not any preference."**

- base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = **184.10** data-centre GPU-h. Every figure is a planning prior; `perf.block_profile` replaces it.
- **Coverage stands beside a set, never in its sum:** 3.58 (2.99–5.06) for a tc or ctg line; ≈ 1.2 (0.6–2.4) for J-allo-a's acts. v23 printed 3.74 beside every act line.
- **The last twelve rows add one new field each.** So that the fields can be compared, each block holds J-sm and a GRU at gate scale (2.7 each). Where a set already holds EW2's block, its J-sm cell is shared, and for EX6 its free-slope cell too.
- **The four new prices are borrowed, not derived.** All rest on EW2's 13.5 for one full run. Nobody has timed EX3's solve, EX4's elimination, EX5's sweeps or EX6's softmax. A ranking of the four by price would rank a guess.
- Hours per card use B.2's κ̂.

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
| base+EX3 | base + EX3 (38.2; common baselines) | 222.30 | 12.04 / 14.82 / 18.53 | 297; 395 | — |
| base+EX4 | base + EX4 (29.7; common baselines) | 213.80 | 11.58 / 14.25 / 17.82 | 289; 384 | — |
| base+EX5 | base + EX5 (32.4; common baselines) | 216.50 | 11.73 / 14.43 / 18.04 | 292; 387 | — |
| base+EX6 | base + EX6 (29.7; common baselines) | 213.80 | 11.58 / 14.25 / 17.82 | 288; 383 | — |
| s1+EX3 | s1 + EX3 (35.5; J-sm cell supplied by the J-sm block) | 245.25 | 13.28 / 16.35 / 20.44 | 321; 428 | — |
| s1+EX4 | s1 + EX4 (27.0; J-sm cell supplied by the J-sm block) | 236.75 | 12.82 / 15.78 / 19.73 | 313; 417 | — |
| s1+EX5 | s1 + EX5 (29.7; J-sm cell supplied by the J-sm block) | 239.45 | 12.97 / 15.96 / 19.95 | 316; 421 | — |
| s1+EX6 | s1 + EX6 (24.3; J-sm cell and C-free supplied by the J-sm block) | 234.05 | 12.68 / 15.60 / 19.50 | 309; 412 | — |
| Z10+EX3 | Z10 + EX3 (38.2; common baselines) | 257.33 | 13.94 / 17.16 / 21.44 | 347; 461 | ≈1.2 |
| Z10+EX4 | Z10 + EX4 (29.7; common baselines) | 248.83 | 13.48 / 16.59 / 20.74 | 340; 451 | ≈1.2 |
| Z10+EX5 | Z10 + EX5 (32.4; common baselines) | 251.53 | 13.62 / 16.77 / 20.96 | 342; 454 | ≈1.2 |
| Z10+EX6 | Z10 + EX6 (29.7; common baselines) | 248.83 | 13.48 / 16.59 / 20.74 | 338; 449 | ≈1.2 |

- **EX5's hours, if it behaves like EQ3** (κ̂ 1.62 / 2.42): its 32.4 take 52 / 78 h instead of 35 / 48.
- **EX6 with one shared plan** could reach about 55 GPU-h (CCEX1's upper bound). EY4 prices one plan per field.
- **Joins with the need body are not booked.** CCEX1's estimates of their length: EX4 with the body 591 tokens, EX3 about 670, EX6 694, against J-sm·𝒮's 612. Their owners count them.
- These 61 rows are in the critics' or the critics' files' order. **None is preferred.**

## B.2 Blocks added

| Block | GPU-h filed | On common baselines | κ̂ 4090 / 3090 | Phase 0a must time |
|---|---|---|---|---|
| [P-EX3] | 35.5 | 38.2 | 1.05 / 1.45 | the batched solve and its adjoint, fp32 and fp64 |
| [P-EX4] | 24.3 | 29.7 | 1.10 / 1.50 | `elim_plus` at 71 ticks |
| [P-EX5] | 27.0 | 32.4 | 1.08 / 1.48 (or 1.62 / 2.42) | the sweeps with checkpointing |
| [P-EX6] | 27.0 | 29.7 | 1.05 / 1.45 | the scan at the longest plan |

All other rows of v23's B.2 hold, except coverage (B.1).

## B.3 Run order (v23 B.3 holds; changes)

1. **Phase 0a:** v23's list, then `guard.order`, `slot.conform.guard_members`, `rows.no_empty_cell`, and `perf.block_profile` for the four new kernels **before any set holding one is booked**.
2. **Phase 0b, first:** `body.rest_grad_finite` and `cat.no_nan` (EW4's 10⁻¹² clamp kept). Then `tc.ring_index`, before every other coverage test. Then `own_time.frame_unmoved`, for every family. Then each family's own group.
3. **Gates:** compared runs form a group before the first one starts. Rules read at optimiser steps (§6.2), in rank order. **None reads a loss.**
4. No family runs with an attachment point it needs still empty (§8.2).

## B.4 Gate prerequisites and required cells (added rows)

| Family | Before its gate | Required cells |
|---|---|---|
| **EX3** | one-step solve and adjoint against fp64; `ph.midgap_read_neutral`; the ball at birth | its cells (a) to (f); GRU-32; J-sm; an alive bar on the share of modes with nonzero exchange (EY3 writes it) |
| **EX4** | `elim_plus` against fp64, one step; the total per pool; the even split at birth | R-1 to R-4; J-sm, GRU, LSTM and a diagonal SSM at 32 |
| **EX5** | `leaf.complex_roundtrip`; keyed codes; `mem.reserved` with checkpointed sweeps | V-add, V-LA, V-SSM, V-split, V-flat, all at 1,040 |
| **EX6** | one-step test; the grid's own error printed; the kernel cap | C-weak, C-free, C-pin, C-phase; J-sm; GRU-32 |
| EW3 main | Y-1 | as v23 |
| J-cat-b, J-cat-b·n | Y-2, Y-5 or the share alone | as v23 |
| J-iv-a, J-ta″ | Y-3, Y-4 or the label | as v23 |

**A claim about switching or holding needs its own print, not the loss.** If EX4's `rn.n_rests` is 1 everywhere, the switch claim is withdrawn whatever the loss. For EX6 the prints are eight held positions, four on/off facts, and how far α and κ moved from their start.

## B.5 `own.time`: every sub-row

**Printed above the table:** "In training, one stance is drawn per stream for a whole life. **Live, the operator's change applies from the next absence.** A real frame always lasts 0.1 s, whatever this row says."

v23's rows hold with the corrections in the lower half. New rows:

| Family | Absence flow {moves; only fades} | Absence clock {raw; warped; stopped} | `gap_replay` | `self_nonarrival` |
|---|---|---|---|---|
| **EX3** | both. "Only fades" at floor 0: she returns exactly as she left. "Moves": the learned absence runs, the total stored cannot grow, and "what turns or is exchanged is not held over long absences; only G4's kernel set is" | κ_u in both durations; stopped: identity | no replay in this family (the host's reading) | not stated in the file; not drawn |
| **EX4** | both. "Only fades" at floor 0: held exactly. "Moves": converts on, and settles toward a resting mixture; "which resting mixtures exist comes from recordings of other people; only which one is reached comes from this life" | the same | no replay here | not stated; not drawn |
| **EX5** | both. **"Only fades" at floor 0 still fades, at the learned rates**, without turning. "Moves": the turn goes on | κ_u in the fade and the turn; stopped: nothing changes over the absence | n.r. | not stated; not drawn |
| **EX6** | both. "Only fades" at floor 0: identity. "Moves": peaks settle and keep their position; small traces go to zero | the same; stopped: identity | no replay | not stated; not drawn |

**Corrected cells of v23:**
- `gap_replay`: J-ps·sm, EW5 A and B, and EW6's lines read "not stated in the file; not drawn. No replay in this family (the host's reading)". "No place" stays only where a file says so.
- `self_nonarrival`: EX2's per-set block gains the row. In EQ6 it is an engineering arm, drawn at ½ at gate scale, and not a level.
- `partner_drain`: EX2's per-set block gains the row, "live only, where the partner changes; not drawn" for the map family, and "not stated" where a file is silent.

## B.6 Rule A and the never-list (added)

- **Never by any loss or metric:**
  - EX3: `ph.grow` (its own-source cell), the drain's level, the shared room on or off, cell (d) as main;
  - EX4: every `rn.*` print, the floor's placement, the grid's ratio;
  - EX5: the drain's scope and form, the pull and floor, the stance, which class holds what;
  - EX6: the number of fields, grid and frequencies, the caps, `nf.floor_at`, a restart of τ_lo, every cell of its §9;
  - host: `sm.lip`, T_MIN, `takes_row_time`, the leaf scopes, every coverage figure.
- **An own-source term in EX3's line (2) is a cell. It is never a level of `ache.ages`.** Nothing in EX3 asks the operator a question.
- Reason, as v23: each would choose by a loss what a number beside a switch means, or which level is lived.

## B.7 Routes (added; all validation only, `guard.eval_unread`)

| Route | Family | What it is |
|---|---|---|
| O15-1, -2, -3 | EX3 | his forecast through the port, from her input; the read's direct path from her input to his forecast; the diagnostic projections |
| O16-1, -2, -3 | EX4 | his forecast through the mixture; the direct path; the validation prints |
| O17-1, -2, -3 | EX5 | his forecast through m from her window; through the pairings; the direct path |
| O18-1, -2 | EX6 | his forecast through z; the direct path |

Each carries: "encodes no act path; broader than off; predictive, not causal; not an estimate of her effect on him; read by nothing; **never computed under a changed frame of hers**". O16 and O17 are the host's numbering; an owner's wins.

## B.8 Fidelity labels (added)

- **EX3:** "one room is shared by both seats: what fills one leaves less for the other. Emptying his seat enlarges the shared room." "The lossy exchange can draw the two seats together inside her model; it can never push them apart." "After his seat is emptied, what he has already changed in hers remains."
- **EX4:** "Pull off is an even split. It is not zero, and not 'no prior'; no quantity stands out." "A pool that is full is not a need that is met." The per-pool 99 % one-frame change is logged.
- **EX5:** "A his-only drain makes what is his unreadable; it does not remove it." Residue: EX5 §3's four items, and "(5) the wider scope also makes her half of the pairings unreadable; the narrower one leaves him readable inside them". "The proof covers an open loop, or the time since the last closed-loop read." **Beside the pull row:** "as filed, pull off also switches off learned forgetting. The two are separate: a pull row alone would keep the rate and move only the destination. 'Nothing fades' is a cell of its own."
- **EX6:** "A standing peak never stands in for the body's need." "Emptying the state when the partner changes also clears what is hers."
- **EX4, EX6:** "one strong moment can tip a condition that then lasts; what lasts is the condition, not the moment."
- **Coverage, once `guard.gated_bound` has passed:** EX2 §1.7's sentences. J-iv-a and J-ta″ keep the fallback until Y-3 and Y-4.
- **The content seal:** "it finds an input changed on the CPU copy or in place on the device. It does not find a change made through `.data`, or inside the family's own code before use." This replaces EW3's "impossible".
- **Rule prints:** "engineering print; not evidence for or against a level". Never placed beside that row.

## B.9 The cut rule, recounted

**"The pick counts are an illustration of the rule, not inputs to any choice."** Proposals counted: CCEX1's Z22, base + J-sm block + EX4, base + J-sm block + EX6; CCEX2's Z4, Z5, Z6; CCEX3's Z10. CCEX3's open slot offers alternatives, so it is not a pick.

| Block | Picks (of 3 critics) |
|---|---|
| anchor, EN2, EQ6, cache; EW5 A with A-N | 3 |
| EW5 B; EW5 acts | 2 |
| J-sm block; J-sm·𝒮; EX4; EX6; g3; V-N | 1 |
| EX3; EX5; EW3; EW4 and its joins; EW5 C; J-vp-n; ET3; EW6's lines; J-sm-b; J-ps·sm | 0 |

The rule is unchanged: fewest picks first; a join's adder before the block it needs; the anchor never. A count of 0 says that no critic's example set held the block, and nothing about its worth.

## B.10 Configuration table v24 (nothing decided; no default)

v23's columns B.10a to B.10d hold, with these corrections:
- **Every imported owner cell that a critic later corrected prints "superseded by" and the section that governs,** beside the old text. That covers EX1 §3.5's fourteen labels, EX2 §1.7 and §3.4, and §7 above for every floor row.
- **Act lines, `ache.ages`:** "no place on any act line; its placements are EW5 C's, J-cat-b's, **J-cat-b·n's** and J-sm-b's".
- **New row `partner_drain`, every column:**

| Column | `partner_drain` |
|---|---|
| J-sm and joins | not stated in the file; not drawn. A full drain is representable |
| EW3 main, J-ps·sm | not stated; not drawn |
| EW4 and joins | not stated; not drawn |
| EW5 A | "no reset at a new partner", as filed |
| EW5 B, C; EW6's lines | not stated; not drawn |
| EX3 to EX6 | in the table below |

**Floor levels, printed in every floor row:** none, 1/week, 1/day, 1/hour. None is chosen.

### B.10e The four new fields

n.r. = not representable; n.s. = not separable. `own.time` is B.5's.

| Switch | [P-EX3] exchange state | [P-EX4] reaction network | [P-EX5] bound code | [P-EX6] neural field |
|---|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place: no partner-specific parameter, no release, no acts | no place. "A quantity is not a name" | no place. "Binding here multiplies codes; it is not attachment" | no place. Fact: "a standing peak does not end by itself in an absence under 'moves' at floor 0; that is not a level of either row" |
| `attn.feeds` | no place; a mask on his half of the input would be its site, not built | no place | no place; a mask on his and the pairings' gates would be its site, not written | no place |
| **`ache.ages`** | no place: "in an absence at floor 0 the total stored cannot grow; single reads can". A context note, not a question | no place: nothing records how long anything lasted | n.r.: "the turn records how long ago things were bound; it raises no lack and feeds no write" | no place: "a settled peak looks the same after an hour and after a week" |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | overwritten; overlay and both rows n.r. | erase only; the others n.r. | n.s.: new terms are added over old and all fade; n.r.; n.r. | n.s.; n.r.; n.r. |
| **Prior pull; joint (pull, floor)** | birth and full drain at x₀ whatever the pull; (on, 0) ≡ (off, 0), drawn once; (on, > 0): "the pull can add stored quantity; G1 and G3 do not hold" | birth at c₀ whatever the pull; (on, 0) ≡ (off, 0); off is the even split | both levels; every pair representable; **as filed, off also stops learned forgetting (B.8)** | (on, 0) ≡ (off, 0); on, above floor 0, "draws toward a place that comes from recordings of other people" |
| **Permanence floor** | §7: a fade after each exchange | §7: two placements, neither chosen; inside the solve is "not the record's floor" | §7: an added rate | §7: `end` matches the record's label, `each` is a reported arm; neither chosen |
| **`mourn.drains`, `drain_scope`** | full; his seat alone, two forms, none chosen; his window half cleared too; what he changed in hers stays; the target is scaled to fit the shared room | full only; his-only n.r.: "a quantity does not remember whose conduct converted it" | full; his class; his class and the pairings; none chosen; his window half cleared too; five limits (B.8) | full only; his-only n.r. |
| **`partner_drain`; `partner_maps`** | not stated; no place | the full drain on a change of partner is representable; no place | a new key at a change of partner is representable; not chosen; one shared map | the full drain, only where the partner changes; "also clears what is hers"; no map |
| **`seek.forecast`** | "on" n.r.; no act path; O15 | "on" n.r.; O16 | "on" n.r.; O17 | "on" n.r.; O18 |
| **`omission.stings`** | not stated; his silence moves the state as learned | n.s. | n.s. | n.s. |
| **Singular evening; `keep_singular`; keep criterion** | **n.s.**; n.r.; no keep flag. One frame pushes the state by at most half its radius | n.s.; n.r.; none. One frame can move most of a pool if the learned rate is fast | **n.s.** (the write gate reads the moment); n.r. One frame adds at most 6 in modulus per coordinate | n.s.; n.r. One frame moves a field by at most 2R·0.1/τ |
| **ϑ_N** | no site | no site; saturation is not satiation | no site | no site |
| **K4 and readings / K4b, K9/Q36, `send_snippets`, habit exponents** | the host's masks, before the encoder / no place | as EX3 | as EX3 | as EX3 |
| **Principle 3; D171** | `strong` live; nothing prevents mirroring | `strong` live; `complete` can be booked, labelled broader | `strong` live | `strong` live; `complete` as booked by the host |
| **`leaf_scope`** | `untrained_only` | `untrained_only` | `untrained_only` | as filed (§6.5) |
| **What reaches Claude** | nothing | nothing | nothing | nothing |

Beside all four: "a state is not an emotion. No quantity, phase, code or place has a name, and none may be given one in a log."

**[P-EY2] to [P-EY6]: pending** (§8.2). Each fills one column with every row above.

## B.11 Logs and schema

Added logs, read by nothing: the operator's stance changes with their times; the guard's window per life and its "early", "missing" and "cut" prints; the optimiser step of every rule read; group outcome hashes; drain events with the hash of the snapshot taken before them; `ph.drain_rescale`; EX4's one-frame 99 % figure; EX6's position prints. Schema v24 adds `group_outcome_hash`, `leaf_scope`, `planner` and `floor_at`, so runs that differ in one are never pooled.

## B.12 What is decided, and what is not

**Decided (engineering only):** §1's items marked closed; the text of `ring_push`, `own_time`, `row_time` and the amended step; the tolerance forms; the scheduler and T_MIN; the leaf scopes; clearing his window half with any his-only drain; the common baselines used in B.1's sums; the labels the critics worded.

**Not decided:** every operator switch: the no-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates); `attn.feeds`; `ache.ages`; `seek.forecast`; `own.time` and its sub-rows; `mourn.drains`, its scopes, `partner_drain` and `partner_maps`; `omission.stings`; K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents; the singular evening and `keep_singular`; erasing or overlaying, `cause_birth`, `write_depth`; ϑ_N; the prior pull; any permanence floor, its level **and its placement**. Also open: the training set, every κ̂ and new price until measured, and everything EY2 to EY6 file.

## B.13 Left open

| Open | What settles it |
|---|---|
| Whether EX2's lists and `ring_push` agree in the real step | `tc.ring_index`, then the dense equality, phase 0b |
| The four new prices | `perf.block_profile` on the four kernels, phase 0a |
| A usable bound on fp32 parameter gradients over L ticks | a proof, or the printed distribution of fp32 against fp64 differences on the home card (a print, not a pass mark) |
| Whether 5 % of a gate is enough steps for R1 and the share | the printed step counts and birth counts at the first gate; EY6's rule |
| Whether E3-5's window clearing is complete for a family with a longer window than its encoder's | `drain.window_cleared` with his inputs set to a marker value before the drain |
| Whether block I runs the tc coverage check (Z7's coverage) | its owner's file is silent |
| Whether EX3's and EX4's last tick should be cut or rescaled | EY2's and EY3's texts |

---

# §C. What I read, and my private checks

**Read in full:** the round's brief; EX1 to EX6; CCEX1, CCEX2, CCEX3; EW2; EW5; problem-core-operation.md from line 16. **In part:** brief.md; report.md (summary, round EX, the open list's context notes); EW1 B.2 and v10.8-7 to -12; EW3 §9; EW4's `cat_step`; EW6 §5, §11 and its host rows; EQ4's and EQ6's lines on the ring; training/data/README.md's file table and the loader's function names.
**Not read or not checked:** EY2 to EY6 (written in parallel); the rest of EW3, EW4, EW6; EO1's 23 other display blocks; the X-files (cited through their owners); research/data-prep; the loader's body. No web search was made. The parameter counts, κ̂ values, memory figures and token counts of the hosted families are their owners' or the critics'; I did not re-derive them.

**No listing was executed.** In particular `ring_push`, `own_time`, the planners, the guard, the scheduler and the step were parsed only; the ring's index was checked by the argument in §5, not by running it.

**Every private check I ran,** in /tmp/claude-0/EY1/ (none is evidence):
1. a script copied the five display blocks from EX1, and CCEH1's counting script recounted them (78, 39, 104, 94, 156);
2. the same script made §4's step listing from EW2's text by exact replacements, and took its hash;
3. sums: v23's 49 sets re-summed from their blocks (all equal to the printed totals to the cent), the twelve new rows summed, and days and hours multiplied out;
4. every Python listing was parsed for syntax and its lines counted.

By hand: tick counts of the two grids, the window 54 + 50, steps per gate, the ring's index, the matrix tolerance. No operation was run for even one step, on any input.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
