# EX1: code base v10.9 and harness v23, where the host imports each owner's file and tests it, the slow manifold's step has one interface, and the EW columns are filed

## Count and length, first

- **Count: three display lines in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. Only the harness part (§B) is exempt from the count.
- **Length against the EW parent (EW1, v10.8): the same. 2,954 tokens over 28 display blocks; 0 tokens, 0 %. Neither longer nor shorter.** De-glued, printed beside: 2,956.
  - The five blocks reprinted below are copied from EW1 by script. On CCEH1's script they recount as (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156, so S = 273 and C = 354 (de-glued 158; S 275; C 356). The other 23 blocks are EO1 §A's; I did not recount them, and 2,954 is CCEW1's figure.
- **The two restated joins change no display.** J-ps·sm stays EW3's (460 / 543, de-glued 552 in the written-out footing) and J-sm·cat stays EW4's (622 / 701). Only their code is restated.
- **Counting convention:** CCEB1's, through CCEN1's R-N1, CCEO1's R-O1 to R-O6, CCER1's state-rule column and CCES1's R-S1 flag, on CCEH1's script. State rules: S 2 (M, S); C 2 (M, Λ); the read 0.

Designer EX1, round EX, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EX1 of op-round-EX/00-brief.md; deepens EW1 together with EW2's step module and EW3's join.

**One rule governs this file (CCEW2 §1.5): the host holds no signature that an owner also writes. It imports the owner's file and tests it.** Where a call of an owner's function appears below, it is a call, checked by a lint against the signature read from the owner's module, not a second definition.

**Order of the file:** the equations; CCEW2's 24 items (§1); S-1 closed, with both joins restated (§2); CCEW3's repairs (§3); where EX2's file attaches (§4); the objections table (§5); the code base (§6–§13); harness v23 (§B).

**Read:** the brief; CCEW1, CCEW2, CCEW3, EW1 and EW2 in full; EW3 except §14, §15, §17; EW4 except §16 and part of §9–§10; EW5 §1–§12, §15, §16; EW6 §5, §6, §10–§13, §16; problem-core-operation.md's last section; brief.md; report.md's summary, Report 148 and part of the open list's context notes.
**Not read or not checked:** the sections just excepted; the rest of report.md; the X-files (cited through their owners); training/data (README.md, loader.py) and research/data-prep; EX2 to EX6, which are written in parallel. No PyTorch was available, so **no listing below was executed**: they were parsed and line-counted only.

**Primary sources opened for this file:** Triton's NVIDIA backend `compiler.py` on the main branch, and the PTX ISA's `add`, `mul` and `.ftz` text (§1, item 11). The other platform sources are CCEW2's citations.

**Private files** in /tmp/claude-0/EX1/ (not evidence): the display copy and recount; the set arithmetic of §B.1; a parse, line count and regular-expression check of the listings; an index check of the tick plan.

---

# §A. Code base v10.9 (at most three equations per setting)

## The three equations

v10's, verbatim. The two primary settings and the shared read; the other 23 blocks are EO1 §A's.

### Setting S: size decides (EF1's lines, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

### Setting C: certainty decides (EG1's lines, unchanged)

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

**Hosted behind the interface, counted by their owners (CCEW1's recounts):** [P-EW2], [P-EW3], [P-EW3·sm], [P-EW4], [P-EW4·b], [P-EW4·bn], [P-EW4·z], [P-EW5], [P-EW6]; and [P-EX3] to [P-EX6], pending (§4.2). The where-list of v10.3-1 to v10.8-12 holds unless amended below.

### In words
- What she does is unchanged: no line moved.
- **Each shared piece of code now has one text and one owner.** The code base calls it, reads its signature from it, and refuses to run a caller that does not fit.
- **The slow manifold's step is one interface.** The particles and the categories now call it as its owner wrote it, on one tick plan.
- **One stance per life:** over every absence of one life, she either moves or only fades, in every part that can move.
- **The check that asks "can her inputs reach this?" never runs on a trained particle state,** because there it would compute what she would believe had she done something else.

---

## 1. CCEW2's 24 items, in order (all 0 display tokens)

| # | Item | v10.9 | Test |
|---|---|---|---|
| **1** | Tick planner | `W.tick_plan(batch, cfg, part=, snap=)` is a host wrapper of one call: the owner's `plan` on `W.own_time.gaps(...)`. It returns the owner's `Plan` (with `frame_tick`; its `df` already sums to the capped duration). v10.8's (kind, src, dt_f, dt_c) is deleted; "real" is derived as `src < L & ~pad` | `plan.wrapper_equal` (field by field against the owner's call) |
| **2** | `W.own_time`'s return | One named tuple `(raw, clock, flow)`, plus the accessor `W.own_time.gaps`. The method forms `W.own_time.flow(inp, part=)` and `.clock(inp)` raise and name the attribute form. `part` may be omitted by a one-part family | `own_time.three`; `names.aliases` |
| **3** | Shapes | `raw` and `clock` are [..., 1] and `flow` is [..., d_part], with `Delta`'s leading dimensions. The body's own contract is EX2's (§4); the caller inserts any seat axis | `own_time.shapes`; `body.shape_contract` (EX2) |
| **4** | `body.call_sites` rejects valid calls | One lint for both modules (§2.2). It follows locals, tuple unpacking, conditionals, index arithmetic and shape methods. A sham index read from a row field is accepted if the field is on the family's `sham_fields` list and the host filled it from `need.derange` in this chunk (`W.perm.is_deranged`) | `body.call_sites` with three positive controls (EW2's `pBL`, EW4's `u.perm_d`, a conditional) and two negative (an unregistered index; the identity) |
| **5** | `gap_form` | One enumeration per part: `substep` (an absence row), `fold` (the absence composed into the first real frame's step; EW4's `gap_fold` and v10.8's `native` are aliases), `own_line`, `only_fades` | `slot.conform.gap_form` |
| **6** | `sm.Step`'s registered signature | The registry row is a pointer to engine/sm/step.py as [P-EW2] files it. `num.sigma_exact_forms` compares ‖U v₁‖ with √(v₁ᵀUᵀU v₁) through `num.tol` | `sm.module_of_record`; `sm.call_sites` |
| **7** | Snapshot life cycle | Built at **init, checkpoint load, every weight swap (into and out of averaged weights) and after each optimiser step**, never inside a forward. Every one of these events raises the slot's parameter version; the chunk refuses a snapshot whose version differs. Each family declares its absent τ (`slot.tau_absent()`, §2.3–§2.4) | `sm.snapshot_fresh` (version per chunk; hash of the read parameters in phase 0b) |
| **8** | One tolerance rule | `num.tol` (§1.1) | `num.tol_forms` |
| **9** | Body ladder | The host object **is** the owner's (`harness.ladder.rule is engine.body.law.ladder_rule`, or its split successor from EX2). The host adds only the raw-gradient hook (read before the optimiser), the path sums for the 16 no-decay parameters, and one registered walk statistic per family: `body.theta_walk`, or `body.rate_walk` for J-cat-b, where θ is unread. **The fixed 0.1 is deleted from v10.8, EW2 and EW4** | `opt.ladder_one` |
| **10** | Raising aliases | `step`, `port.key`, `ramp_st`, `run_fused` raise and name the record's member | `names.aliases` |
| **11** | Compile flags | §1.2 | `num.compile_readback` |
| **12** | Coverage on sparse lives | The host adopts `Family.first_effect_paths` and `guard.gated_bound`; `gate_events` is dropped. Their text is EX2's (§4). Until it is imported, act lines do not pass phase 0b | `guard.gated_bound` |
| **13** | Coverage price | **3.74 (3.08–5.38) beside every set holding an act line.** CCEW1 expects nearer 3.32, since the window is a maximum per life; both are printed until `perf.block_profile` measures it | B.2 |
| **14** | EW3's flags | `ps.resample ∈ {soft, ot}` (reported arm); `ps.grad ∈ {full, sg}` (never by loss; the alias `ps.resample = sg` maps to `ps.grad = sg` and prints so); `ps.exact_cell`; a second column [P-EW3·sm] | `nest.ps_sg_forward_equal`; `nest.ps_fivo` |
| **15** | Gap stance | **One draw per stream per life**, keyed (seed, stream, life), shared by every family on the stream; ½ each where a family trains both. The share is engineering; the operator's row is live | `rows.one_stance_per_stream` (§3.4) |
| **16** | Input provenance | EW3's six-field tag governs (seed, stream, interaction, real frame, seat, site); `iter.synthetic` is a value of `site`. Tags stay on the CPU and are checked once per chunk before launch, with the content seal of §3.2 | `guard.ps_provenance_keyed` |
| **17** | EW4's four settings | [P-EW4], ·b, ·bn, ·z registered; the two-pass scan form (§2.4); the empty-placement row as a `num.hard` step kind; `hard.force` to the fp64 run's branch; cells V-N-cat, L-z, C-z; routes O14-6 and O14-7 | `catz.two_pass_equal`; `sets.requires_cells`; `cat.branch_flips` |
| **18** | Rule registry | An ordered registry: each entry has an owner, a rank, a statistic, a read point, a pooling group and a one-shot action. It runs entries in rank order and never reads a loss. R1 → R2 → R3's contents are EX2's | `rules.order`; `rules.never_by_loss` |
| **19** | EW2's cells and rows | L-b **at gate scale on the same schedule and seeds as J-sm-b and S-b** (+2.83 beside); S-b; `max_delay` 1 for J-sm-b (its level is one frame old); O12-5; `rows.pull_floor0_equal`; `rest()` in the module contract as **BL-12: the balance is returned without forming exp(−∞·r)** (i/(i + l)) | `body.rest_grad_finite`; `sets.requires_cells` |
| **20** | EW5's first-wave tables | Hosted as §B.2a | `sets.block_sum` |
| **21** | Body tests | `body.lam_ref`, `body.forward_ftz_invariant`, the contraction canary; comparisons that claim value equality map −0.0 to +0.0 first, and say so | as named |
| **22** | EW6's names | `iter.interaction_end`, `ctg.count_null_cells`, `tc.count_null_cells`, `nest.c0_one_object`, `tc.long_gap_no_subnormal`; exactly three bank statistics (`bank.scale_q90`, `es4.read_sat`, `es4.null_calib_fixed_time`), one consumer | `bank.scale_only_consumer` |
| **23** | Memory sentence | "tightest: J-iv-a's first gate 2.1–2.6 GiB (its automatic step 2 follows), then C 5.2–5.5 and J-ps·sm 5.5"; all pass 1.8 with a display and 2.0 headless | `mem.reserved` |
| **24** | Retired columns | [P-EV2] to [P-EV6] raise and name [P-EW2] to [P-EW6]. A later owner that supersedes an EW column adds the EW name to the same stub table | `names.aliases` |

**The five W-items that contradicted an owner in v10.8** are closed by items 7 (W-10), 1 (W-11), 6 (W-16), 12 (W-18) and 5 (W-27).

### 1.1 `num.tol`: one rule (item 8)

```python
def tol(kind, *, u, n_red, L=1, S=1., k=4):                 # n_red: the owner's declared reductions in ONE step, a tuple, e.g. (32, 1024)
    c = sum(ceil(log2(n)) for n in n_red) + 2               # one reduction: ceil(log2 n) + 2; two equal ones: EW5's 2*ceil(log2 n) + 2
    if kind == 'one_step': return c * u * S + 2. ** -126    # teacher-forced; S = sum of absolute operands
    if kind == 'trajectory': return L * c * u * (1. + S)    # against an fp64 loop only; S = |state|; never fp32 against fp32
    if kind == 'backward':                                  # EW5's Proposition T, with CCEW1's floor
        return (4 * L + k + 1) * u * S + (2 * L + 1) * 2. ** -126 * max(1., S)
    raise KeyError(kind)                                    # no fixed 1e-6 form exists
```

- **The five constants the files used become one.** With a tuple, one reduction gives EW1's and CCEW2's ⌈log₂ n⌉ + 2, and two equal reductions give EW5's 2⌈log₂ n⌉ + 2. EW2's log₂N, EW4's log₂K and EW6's log₂ of the width are replaced by declarations.
- `kind = 'backward'` holds for a non-expansive recurrence of EW5's form. A family whose recurrence is not of that form declares `one_step` and `trajectory` only.
- v10.8's 10⁻⁶ + 10⁻⁶|g| over 32-frame chunks and its one-step 10⁻⁶ form are deleted (CCEW1 EW1-m2).

### 1.2 The compile switches and the read-back (item 11)

**Four switches, named in `det_mode()`:** (1) never `-ftz=true` under CUDA; (2) never `--use_fast_math`, which sets it; (3) `enable_reflect_ftz=False` under Triton; (4) `enable_fp_fusion=False` under Triton. CUDA kernels with a bit claim use the round-to-nearest intrinsics or `-fmad=false`. No fp32 atomic add on global memory appears in a kernel with a bit or subnormal test, because those always flush.

**What I confirmed on Triton's main branch:** `enable_reflect_ftz` defaults to `True` ("ftz in libdevice"); `enable_fp_fusion` defaults to `False` but is passed through a global knob; when it is off, `--fmad=false` goes to the assembler; the PTX is kept under the stage name `ptx`. **The pinned release is not checked.** The names are looked up by reflection, and a missing one raises.

**One addition to CCEW2's read-back.** Scanning for `.ftz` and `fma` is not enough. The PTX ISA says an `add` or `mul` with no rounding modifier "may be optimized aggressively" and that such mul/add sequences may be fused into fused multiply-adds *after* the PTX, by the assembler. So a kernel can show no `fma` in its PTX and still be contracted. The scan therefore also counts bare adds and multiplies, and records the assembler's arguments.

```python
def compile_readback(name, ptx, asm_args, *, bit_claim, calls_libm, subnormal_test):     # phase 0a, per compiled kernel
    p = re.sub(r'//[^\n]*', '', ptx)
    n = dict(ftz=len(re.findall(r'\.ftz\b', p)),
             fma=len(re.findall(r'\b(?:fma|mad)\.(?:r[nzmp]\.)?(?:ftz\.)?(?:sat\.)?f(?:16|32|64)', p)),
             bare=len(re.findall(r'(?<![\w.])(?:add|sub|mul)\.(?:ftz\.)?(?:sat\.)?f(?:16|32|64)', p)),       # no rounding modifier
             atom=len(re.findall(r'\b(?:atom|red)\S*\.global\S*\.add\.f32', p)))
    fused_late = n['bare'] > 0 and '--fmad=false' not in asm_args and '-fmad=false' not in asm_args
    ok_ftz = n['ftz'] == 0
    ok_bit = not bit_claim or (not fused_late and n['atom'] == 0 and (n['fma'] == 0 or calls_libm))
    log.kernel(name, sha256(ptx), asm_args, n, ok_ftz, ok_bit)                           # printed in the run header
    if bit_claim and not ok_bit: raise CompileFlag(name, n, asm_args)
    if subnormal_test and not ok_ftz: raise CompileFlag(name, n, asm_args)
```

- `calls_libm`: a library tanh or exp may contain an `fma` of its own by design, so for EW2's kernel the count is printed rather than failed (my inference, unverified). EW2's kernel makes no bit claim against eager mode; its tests use `num.tol`.
- If a platform cannot comply, EW5's Proposition D keeps the forward claim and the floor in `num.tol` keeps the backward test, both as **value** tests. The kernel is then registered with `subnormal_test = False` and prints "flushes subnormals". Nothing silent.
- `torch.set_flush_denormal` acts on the CPU only, so it is called for the CPU references and is never cited for the GPU.

---

## 2. S-1 closed: one step, one planner, one duration triple

### 2.1 The rule and its parts

| S-1 part | Closed by |
|---|---|
| (a) four call forms for `sm.Step` | engine/sm/step.py as [P-EW2] files it governs unconditionally, with the two amendments below. v10.8's positional form and EW3's `sm.step`, `drive`, `tau`, `normalised`, `tau_snapshot` are retired |
| (b) two planners | item 1 |
| (c) unnamed triple | item 2 |
| (d) EW3 §9.2 | restated in §2.3, on `forward`, tick by tick, in checkpointed segments |
| (e) no lint | `sm.call_sites`, §2.2 |
| (f) EW4's `u.perm_d` | EW4's `cat_step` binds the index where it is used: `perm_d = need.derange(n.shape[0], inp.key_sham) if u.sham == 'V-N-cat' else None`, then `perm=perm_d`; the same line for C-N. The key is per chunk, so the index is one per chunk. C-z is applied in §2.4 |

**Amendments to engine/sm/step.py (this slot deepens EW2's module; no value changes):**
- **A-1 (EW2-T3).** In `scan`'s unfused loop the drive is gathered once, before the loop: `Cs = C.gather(1, plan.src[..., None].expand(-1, -1, C.shape[-1])).unbind(1)` and the same for `tau`. The tick reads `Cs[k]`. The backward then allocates one gradient of [M, K, N] instead of one of the whole drive per tick. Cost: about 0.41 GB at 64 rows and 1,624 ticks, on unfused runs only.
- **A-2.** The comment on `Snap` reads "built at init, load, weight swap and after each optimiser step" (item 7).
- `sm.module_of_record`'s source scan for `1 - df / tau` exempts tests/sm_ref.py by path (EW2-T4), as `body.text_of_record` exempts tests/body_ref.py.

The amended file's hash is the one in the run header. `nest.sm_ew2`: every tick equals EW2's filed text, bit for bit under `det_mode()`.

### 2.2 The two host functions: durations and the lint

```python
class Durations(NamedTuple): raw: Tensor; clock: Tensor; flow: Tensor        # [...,1], [...,1], [...,d_part]
class OwnTime:                                                               # one object per chunk: W = W.bind(batch) sets rows and stance
    def __call__(s, Delta, cfg, part=None):                                  # Delta [...]: seconds; host tensor, schedule-tagged
        p = s.slot.part(part); u = s.rows                                    # part omitted: legal only for a one-part family
        k = where(u.clock_stopped, 0., where(u.clock_warped, u.kappa, 1.))   # [B]: {raw; warped; stopped}, the operator's row
        raw = Delta[..., None]; clock = raw * bcast(k, raw)                  # ages read raw; fades read clock
        move = ~u.only_fades & (p.stance == 'moves')                         # [B]: one stance per stream per life
        return Durations(raw, clock, clock * bcast(move, raw) * (1. - p.held))   # p.held [d_part]: variables an owner holds
    def gaps(s, batch, cfg, part=None):                                      # per stream {t: (D_clock, D_flow)}: python floats for the owner's plan
        d = s(batch.Delta, cfg, part)
        return [{int(t): (float(d.clock[b, t, 0]), float(d.flow[b, t, 0])) for t in batch.gap_frames(b)} for b in range(batch.B)]

def owner_call_sites(repo, mod, rules):                                      # phase 0a, first; run for engine.body.law and engine.sm.step
    sig, bad = signatures_from(import_module(mod)), []                       # read from the owner's module, never written here
    for f in repo.python_files(exclude=rules.references):                    # tests/body_ref.py, tests/sm_ref.py
        flow = def_use(f)                                                    # locals, tuples, conditionals, index arithmetic, shape methods
        for c in calls_into(f, mod, aliases=reexports(mod)):
            if c.member not in sig: bad.append((f, c.line, f'no such member {c.member}')); continue
            if not sig[c.member].binds(c): bad.append((f, c.line, 'signature mismatch'))
            for arg, roots in rules.rooted.get(c.member, {}).items():        # which host call a keyword's value must come from
                if arg in c.kw and not flow.reaches(c.kw[arg], roots, sham_fields=f.sham_fields):
                    bad.append((f, c.line, f'{arg} not from {roots}'))
        bad += [(f, d.line, 'redefines an owner name') for d in f.definitions if d.name in rules.owned_names]
        bad += [(f, x.line, 'restates the step') for x in f.expressions if matches(x, rules.forbidden)]   # 1 - df / tau
    assert not bad, format_table(bad)
    log.call_sites(mod, hash_of(mod), count_calls(repo, mod))
```

| Module | Keyword → where its value must come from |
|---|---|
| engine.body.law | `D_flow` → `W.own_time(...).flow`; `perm` → `need.derange` (or None) |
| engine.sm.step | `df`, `dr`, `pad`, `plan` → `W.tick_plan` or the owner's `plan` (through `.rows`); `UV` → `.norm`; `tau0` → `slot.tau_absent()` or the snapshot |

Shape rules of the body's calls are not in this table; they are EX2's contract (§4).

### 2.3 J-ps·sm restated on `forward` (replaces EW3 §9.2; display unchanged)

`slot.tau_absent()` = `tau_of(w_τᵀ E_φ(x_∅) + b_τ)`, with the log-duration column of x_∅ at 0. "The absent input is constant over a gap; 0 is the value used" (CCEW1 EW3-m2). `F.weigh` is line (1) as EW3 §9.1 writes it, reading `dr` as its clock.

```python
def psm_chunk(inp, st, W, F, cfg):                              # [P-EW3·sm]; F.sm is engine.sm.step.Step(1024, 64, act=cfg.sm_act)
    B, L, N, UV = inp.B, inp.L, F.N, F.sm.norm(F.snap)          # inp came through seal.launch (3.2); N = 16
    pl = W.tick_plan(inp, cfg, part='z', snap=F.snap)           # host; the owner's Plan, [B,K]; 'only fades' is already D_flow = 0 here
    pN, K, real = pl.rows(N), pl.src.shape[1], (pl.src < L) & ~pl.pad      # [B*N,K]; [B,K] schedule-tagged
    e = cat([F.E(inp.e_in), F.e_abs().expand(B, 1, -1)], 1)     # [B,L+1,128]; slot L = the absent input
    zb = (F.w0_ball() * inp.u.pull_on[:, None]).repeat_interleave(N, 0)    # [B*N,64]
    rf = inp.u.r_fl.repeat_interleave(N)                        # [B*N]
    def seg(Z, l, k0, k1):                                      # whole ticks only: weigh, draw, move
        es, out = e.gather(1, pl.src[:, k0:k1, None].expand(-1, -1, 128)).unbind(1), []
        for k, ek in zip(range(k0, k1), es):                    # ek [B,128]
            A, l1, a = F.weigh(Z, l, inp.evidence(pl.src[:, k], real[:, k]), dr=pl.dr[:, k], cfg=cfg)      # line (1)
            ep = inp.eps(pl.src[:, k]) * real[:, k, None, None]            # [B,N,64] keyed by real frame; 0 on substeps and pads
            r = cat([ek[:, None].expand(-1, N, -1), (0.5 * F.s(ek)).exp()[:, None] * ep], -1).flatten(0, 1)    # [B*N,192]
            C = r @ F.W.T + F.b                                 # [B*N,1024], formed per tick
            tau = tau_of(ek @ F.w_tau + F.b_tau).repeat_interleave(N)      # [B*N]
            Zp = Z.gather(1, A[..., None].expand_as(Z)).flatten(0, 1)      # identity ancestors off scheduled real ticks
            Zn = F.sm(Zp, C, tau, df=pN.df[:, k], dr=pN.dr[:, k], pad=pN.pad[:, k], zb=zb, r_min=rf, UV=UV)    # line (2.sm)
            Z, l = Zn.view_as(Z), where(pl.pad[:, k, None], l, l1)         # pads return z and l bit for bit
            out.append((Z, l, a))
        return Z, l, *(stack(c, 1) for c in zip(*out))
    Z, l, outs = st.Z, st.l, []                                 # [B,N,64], [B,N]
    for k0 in range(0, K, cfg.seg):                             # cfg.seg = 64 ticks; a cut falls only after a weight update and its move
        Z, l, *o = checkpoint(seg, Z, l, k0, min(k0 + cfg.seg, K), use_reentrant=False, preserve_rng_state=False)
        outs.append(o)
    Zr, lr, ar = (take(cat(c, 1), pl.frame_tick) for c in zip(*outs))      # [B,L,N,64], [B,L,N], [B,L,...] at real frames
    return F.read(Zr, lr, inp, cfg), ar, st.replace(Z=Z, l=l)   # line (3) in particle micro-batches of 4, as main
```

- **On a substep or pad**, `inp.evidence` returns zero masks and a zero resampling bit, so line (1) only fades the weights at `dr` and the ancestors are the identity.
- **Why recomputation is exact:** every draw is keyed by (site, stream, real frame), none by call order, so a segment replays the same ancestors and noise.
- **Memory (arithmetic from shapes):** saved states 1,624 × 1,024 × 64 × 4 B = 0.43 GB. Inside one live segment the drive and p take 64 × 1,024 × 1,024 × 4 B = 0.27 GB each. The precomputed drive (2.5 GB) and the unsegmented adjoints (13.6 GB) are never formed. At least 5.5 GiB headroom.
- **Logs:** pre-resampling effective sample size, log-mass and lineage are functions of the returned aux; `sm.trunc_move`, `sm.horizon_hit` and the clip share are functions of (Z, plan), computed on validation chunks only.
- **Tests:** `psm.segment_invariant` (segments of 1, 50, 64 and K: forward bit-equal, gradients through `num.tol`); `nest.psm_jsm` (N = 1, noise off, against J-sm on one plan); `ps.tick_fade_equal`; `psm.ball`; `psm.lip`; all on fresh instances and synthetic lives (§3.1).

### 2.4 J-sm·cat's first pass on `scan` (display unchanged)

`slot.tau_absent()` = `tau_of(w_τᵀ h_∅ + b_τ)`, h_∅ the convolution of the cleared buffer. By EW4's display both masks are 0 on an absence row, so x_∅ = 0 and h_∅ is the bias. EW4's code pushes `W.x_abs` into the cleared buffer, which agrees only because x_abs = 0; `catz.habs_is_bias` asserts it.

```python
def catz_prepass(inp, st, W, F, cfg):                                       # [P-EW4·z]; F.sm is Step(1024, 32, act='tanh'); st.z [B,32]
    B, L, u = inp.B, inp.L, inp.u
    x = F.readings(inp)                                                     # [B,L,260] both seats through her body map
    h = F.conv(windows(x, st.cbuf, clear=inp.gap).flatten(0, 1)).view(B, L, 260)     # 10-frame windows; rows from before a gap are 0
    hs = cat([h, F.conv.bias.expand(B, 1, -1)], 1)                          # [B,L+1,260]; slot L = h_abs
    C, tau = hs @ F.W.T + F.eta, tau_of(hs @ F.w_tau + F.b_tau)             # [B,L+1,1024], [B,L+1]
    pl = W.tick_plan(inp, cfg, part='z', snap=F.snap)                       # host; the owner's Plan
    zb = where(u.pull_on[:, None], F.z0(), zeros_like(F.z0()))              # [B,32]; one (pull, floor) draw binds z and the categories
    Z = F.sm.scan(st.z, C, tau, plan=pl, zb=zb, r_min=u.r_fl, UV=F.sm.norm(F.snap), fused=cfg.fused)     # [B,K,32]
    z = take(Z, pl.frame_tick)                                              # [B,L,32] after each real tick
    z_in = take(cat([st.z[:, None], Z], 1), pl.frame_tick)                  # just before each real tick: after any absence
    z_pre = cat([st.z[:, None], z[:, :-1]], 1)                              # after the previous real frame: read by the absence row
    if u.sham == 'C-z':                                                     # another stream's slow state, one index per chunk
        perm = need.derange(B, inp.key('sham'))
        z, z_in, z_pre = z[perm], z_in[perm], z_pre[perm]
    return inp.with_slow(h=h, h_abs=hs[:, L], z=z, z_prev=z_in, z_prev_abs=z_pre), st.replace(z=Z[:, -1])
```

- **`z_prev`:** the shift by one tick makes index `frame_tick` of [z_carried; Z] the state just before the real tick, which after a gap is the post-absence state, as EW4's label says.
- **Second pass:** EW4's `cat_step`, sequential, unchanged except for `perm` (§2.1 (f)). Its absence row reads `h_abs` and `z_prev_abs`.
- **Backward:** autograd runs the categories' scan first and hands ∂L/∂z per frame to `scan`'s returned states, fused or not. No injection hook is needed.
- **L-z** drops z from the embedding and the read by flag, with z carried unread. **`catz.two_pass_equal`** compares with a per-frame interleaved loop at `one_step`; `nest.catz_ev4` compares L-z with EW4 main.

J-sm, its arm, J-sm·𝒮 and J-sm-b already call the owner's form (EW2 §9). Their one change is `W.tick_plan` in place of the direct call.

---

## 3. CCEW3's repairs

### 3.1 The leaf check never runs on a trained particle state (serious objection 1)

**The defect.** The value-form and tangent checks re-draw her inputs and compare every state value. For the particle family that state includes the weights, so on a trained checkpoint the check computes "the weights after a substituted frame of hers", which is O13-3, on `names.never`.

**The rule.** For [P-EW3] and [P-EW3·sm]:
- `slot.leaf_scope = 'untrained_only'`. The tangent, value and forced runs execute **only on fresh instances**, on synthetic lives whose tags carry `site = iter.synthetic`.
- "Fresh" is a checked fact, not a flag: the instance's parameter hash equals the hash of `slot.init(seed)` and its optimiser step count is 0.
- The rerun "on every gate checkpoint of a family with a declared form" skips these two families **by name** and prints: "leaf check exempt on trained checkpoints: [P-EW3], [P-EW3·sm]; run on untrained instances only".
- What the check certifies is which elements her inputs can reach. That is a fact of the code, not of learned weights, so nothing is lost; the certificate is keyed by the source hash and lapses when the source changes.
- The sentence EW3 owes, hosted beside O13-3: **"the host's leaf check runs on untrained instances only".**

`guard.leaf_scope` (phase 0a) has a negative control: asking for the check on an instance one optimiser step old raises before any forward runs. `names.never` gains `ps.leaf_on_trained`. No other family withdrew such a route, so no other family is exempted.

### 3.2 The content seal (objection 2)

```python
def seal_of(tag, x, mask, r):                                             # CPU; tag [B,L,2,6] int64; x, mask [B,L,2,65] fp32; seat r
    return [blake2b(tag[b, :, r].numpy().tobytes() + x[b, :, r].numpy().tobytes() + mask[b, :, r].numpy().tobytes(),
                    digest_size=16).digest() for b in range(tag.shape[0])]
# the iterator writes batch.seal = [seal_of(tag, x, mask, r) for r in (0, 1)] after its last permitted input step
def launch(batch, step, W, dev):                                          # called once per chunk by run_chunk of [P-EW3] and [P-EW3·sm]
    assert W.iter.owns(batch.x) and batch.x.device.type == 'cpu'          # EV3's iterator-tensor check, kept
    want = step.expected_tags()                                           # (seed, stream, interaction, real frame, seat, site), [B,L,2,6]
    if not torch.equal(batch.tag, want): raise Provenance('tag', first_diff(batch.tag, want))
    if [seal_of(batch.tag, batch.x, batch.mask, r) for r in (0, 1)] != batch.seal: raise Provenance('content')
    x, mask = batch.x.to(dev), batch.mask.to(dev)
    return x, mask, (x._version, mask._version)
def after_chunk(x, mask, v):                                              # an in-place edit on the device between launch and the end of the chunk
    if (x._version, mask._version) != v: raise Provenance('edited on device')
```

| Control (`guard.ps_provenance_keyed`; all before any particle gate run, on fresh instances) | Must |
|---|---|
| (a) row b + 1's frame of hers fed into row b | raise |
| (b) her frame shifted by one real frame | raise |
| (c) her frame from another interaction of the same stream | raise |
| (d) a seat swap after the iterator | raise |
| (e) the unmodified batch | **pass** (the positive control) |
| (f) her frame's values edited in place under an unchanged tag, on the CPU; and again on the device after launch | raise, both |
| (g) his frame from another stream | raise |

- **Every control runs twice**, through the main line's step path and through `psm_chunk`.
- **Scope, printed beside `seek.forecast`:** "refused through this family's interface, for the substitutions the controls cover". `x.data` edits bypass PyTorch's version counter and are not covered; `lint.no_data_attr` forbids `.data` in the family's source.
- Cost: about 40 MB hashed twice per chunk on the CPU, tens of milliseconds (my estimate). Nothing is read back from the GPU.
- Live, the same check runs per frame at B = 1.

### 3.3 The `own.time` sub-rows

Every family column now carries: the absence flow {moves; only fades}; the absence clock {raw; warped; stopped}; `gap_replay` (and `gap_grad`); `self_nonarrival`. Each is filled from the owner's file or prints "not stated in the file; not drawn" (§B.5, §B.10). "Stopped" sets both D_clock and D_flow to 0, so on J-sm it is the identity.

### 3.4 One stance rule

`rows.one_stance_per_stream` asserts, for each stream and life:
1. one draw (or the operator's set level) for the whole life, never per gap;
2. **for parts declared `moves`:** D_flow is 0 on every variable exactly when the stream's stance is "only fades" (variables an owner holds are excluded by declaration);
3. **for parts declared `fades_only`** (the categories Ξ; EW5 B's projection; the count tables and banks): the part has no D_flow and must not ask for one; it is listed and printed "only fades by construction". The test does not raise on it.

**The sentence, used everywhere** (replacing "one stance binds Ξ and b"): "on a 'moves' stream only z (or the body) moves; the categories only fade, by construction. This is not a mixed level of the operator's row."

EW3's per-gap draw becomes one draw per life. Both stances are still seen in training, across lives.

### 3.5 Labels corrected

| Where | Label in v10.9 |
|---|---|
| J-ps·sm, "only fades", floor 0 | "the cloud is held exactly and the weights still fade at the learned rate: **she keeps every hypothesis but not which one was favoured**" (replaces "holds exactly" in B.5 and B.10) |
| [P-EW3] pull row | "on the weights and on the cloud's spread, pull on and off coincide **for a fade step from the same cloud and weights; over a life they differ through the moves and the evidence, which read the cloud's centre**" |
| J-sm-b, `ache.ages` | EW2's placement fact, plus: **"A level that has settled at its absent balance writes nothing, however long it stays there: z can hold how long her level stood away from that balance, not how long a settled lack lasted."** L-b and S-b are gate cells |
| J-sm-b, `own.time` | "the first real frame after an absence writes with the pre-gap level, under both stances; one frame old, but as stale as the absence is long" |
| J-sm, (moves, floor > 0) | "the state goes to the unique solution of z = μT_∅(z) + (1 − μ)z̄₀, with ‖z‖ ≤ μ at pull off, μ → 1/(1 + r_min τ_∅ D_clock/D_eff)" (CCEW3 (d); CCEW1 EW2-m1) |
| Act lines, common sentence and L27's | "… **and except the tied population rows of the record line and J-ct-ag·h, placed at birth at either pull; at pull on the rows relax toward them, at pull off they fade from birth**; they hold the population's her → him contingency equally in draw and ghost rows (inherited, read only by **her forecast of him**, never a contrast)" |
| Act lines, pull row | "the pull adds nothing to the contrast and cannot bias it toward the population; it can change how fast the contrast fades, through his own view" (replaces "the pull has no reach") |
| Act lines, coverage | "late gated effects not certified on sparse lives", beside the common sentence, L27's sentence **and every set with acts**, until `guard.gated_bound` and the path lists, J-allo-a's included, are imported (§4) |
| O12-5 | "… over the last minute" |
| Hard-tanh arm | A6 is printed only; which activation a set holds is declared before the run |
| EW2's hypotheses | printed as sm-H1 to sm-H3, so they are not read as the program's H1–H3 |
| J-cat-b·n | "the need selects only among categories the moment was placed in; the port does not read how long the lack lasted" |
| J-sm·cat | "all four (pull, floor) cells are drawn: at floor 0 the pull still reaches the categories, though not z"; P-Z3's bound "holds where the pre-norm spread is at least s₀" (CCEW1 EW4-m1) |
| EW5 §9 | **"'First wave' names what this table freezes. It does not say which set the operator should train first, and a set absent here is not placed later by it."** |

---

## 4. Where the other files attach

### 4.1 EX2 (the run-time rules and guards)

v10.9 names the attachment points and what the host hands over. **It writes none of EX2's signatures.** `harness.registry.import_owner(point, file)` reads them from the imported module; a point with no file behaves as the last column says.

| # | Attachment point | What the host supplies | Until EX2's file is imported |
|---|---|---|---|
| X-1 | the act lines' coverage guard: `Family.first_effect_paths` and `guard.gated_bound`, with its dense and sparse lives, their key rule and the tangent runs' scope | the slot, its declared `max_delay`, the synthetic-life generator, `det_mode()`, the leaf records per draw and element | every act line and act adder stays out of its gates: phase 0b raises "coverage guard pending". The §3.5 label is printed |
| X-2 | J-allo-a's path list | as X-1, `max_delay` 601 | as X-1, for S8 only |
| X-3 | the rule registry's three category entries (rank 1, 2, 3) | item 18's registry; the compared group (main, its joins, their cells) as one pooling key; per-level statistics | [P-EW4] and its joins do not pass phase 0b |
| X-4 | the all-empty placement's backward | `num.nan_scan` over forward **and** backward; a synthetic life at capacity | as X-3 |
| X-5 | `body.shape_contract` | `W.own_time`'s shapes (item 3); every configured call site from the lint | every setting that holds a body raises at configuration |
| X-6 | the split ladder rule | the raw-gradient hook at 5 %, the walk at 20 %, the number of window steps, the list of parameters a setting never reads | the ladder reads and prints; it fires nothing |
| X-7 | EW5's per-set block of operator rows | §B.1's sets and §B.10's cells | §B.2a prints the three rows EW5 filed and "row block pending" |
| X-8 | the displays and counts of J-cat-b·n and both `sg` arms | a registry slot for each count | the `sg` arms of the two joins do not run (rule of R-S1: nothing runs undisplayed) |

**Two requirements this file places on whichever file holds the body module's text** (EW5's, or EX2's if it re-files it): BL-12 (`rest()`, item 19) and `composed` broadcasting under X-5. Neither is assumed done.

**Precedence.** If EX2's text and a sentence here disagree about X-1 to X-8, EX2's governs.

### 4.2 [P-EX3] to [P-EX6]

Four new-field placeholders of kind `family`: port-Hamiltonian (EX3), reaction networks (EX4), vector symbolic computing (EX5), dynamic neural fields (EX6). **They are pending and inherit nothing.** Each raises at configuration until its owner files:
- its count and displays; its protocol member set (A.11) with `gap_form` per part, stance per part (`moves` or `fades_only`) and `max_delay`;
- its own module as the one text of any new primitive; if a hosted slot is to share it, `owner_call_sites` runs on it with a rooted-keyword table the owner gives;
- its B.10 column with every row and sub-row filled, including `own.time`'s four sub-rows, `gap_replay`, `self_nonarrival` and what a his-only drain does;
- its `leaf_scope`, and routes under a prefix. O15 to O18 are kept free for EX3 to EX6 in that order; a prefix the owner files wins;
- its never-list with reasons, required cells, memory row and price with card shares.

---

## 5. Every objection from the EW critics against EW1, EW2's step and EW3's join, with its repair

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEW1 S-1** (serious) | four forms of `sm.Step`, two planners, an unnamed triple | (a)–(f) | §2 |
| **CCEW1 S-2** (serious; EW1's share) | v10.8 asserts the bound "where every gate is open", which no life satisfies | v10.8's dense assertion is withdrawn for act lines; the replacement is EX2's | X-1; §6.2 |
| CCEW1 EW1-m1 | two ladder texts, fixed bar 0.1 | the host object is the owner's; 0.1 deleted in three files | item 9 |
| CCEW1 EW1-m2 | two backward tolerances | `num.tol('backward')` only, with the (2L + 1) floor | §1.1 |
| CCEW1 EW1-m3 | `ps.resample = sg` | alias of `ps.grad = sg` | item 14 |
| CCEW1 EW1-m4 | J-sm-b "recorded, not booked" | its own column, placement fact, lesions | §B.10; §3.5 |
| CCEW1 EW2-m1 | the limit of μ | corrected | §3.5 |
| CCEW1 EW2-m2 | "one frame old" hides a stale level | the critic's label option is taken, because the display reads b_{t−1} | §3.5 |
| CCEW1 EW2-m3 | equality claimed where rounding enters | "to rounding", through `num.tol` | §1.1 |
| CCEW1 EW3-m1 | the `sg` arm's proof skips linearity | the missing sentence, hosted beside `ps.sg_grad_unbiased`: "by backward induction from T, E[rest given cloud and weights v] = Σ_n v_n V_t(z_n), because each later resampling is conditionally unbiased whatever its law" | here |
| CCEW1 EW3-m2 | "must be 0" | "constant over a gap; 0 is used" | §2.3 |
| CCEW1 EW3-m3 | the frame hook carries z only | the per-tick `forward` loop | §2.3 |
| CCEW1 EW4-m1; m2 | P-Z3's scope; "transiently amplify" | labels: "where the pre-norm spread is at least s₀" (share of frames below it printed); "‖∂Ξ_T/∂z_0‖ ≤ Σ_t‖X_t‖: at most linear in length", with the sum printed | §3.5; here |
| CCEW1 EW4-m3; m4; EW5-m1 to m5 | the owners' wording and logs | `catbn.select_share` registered as a log; the rest are EX2's files' | §B.11; X-3, X-6 |
| **CCEW2 §1.2** | the 24 items | one by one | §1 |
| CCEW2 §1.4 | compile flags from memory | four switches; the read-back, extended to bare adds and multiplies | §1.2 |
| CCEW2 EW2-T1 | NaN in J-sm-b's first backward | BL-12 and its test; J-sm-b raises until the module meets it | item 19; §4.1 |
| CCEW2 EW2-T2 | snapshot missing at step 0 and stale after a load | life cycle by parameter version | item 7 |
| CCEW2 EW2-T3; T4; T5 | drive gradient per tick; the source scan; walk bar | A-1; path exemption; 2ρ_null | §2.1; item 9 |
| CCEW2 EW3-T1; T4 | retired names; where a segment may cut | restated; cuts at whole ticks | §2.3 |
| CCEW2 EW3-T2; T3 | stance per gap; a device read per tick | per life; CPU tags once per chunk | item 15; §3.2 |
| CCEW2 EW4-T4; T5 | `perm=u.perm_d`; one κ̂ for two kernels | lint and local binding; the split κ̂ printed beside the filed one | §2.1; §B.2 |
| CCEW2 EW4-T1 to T3; EW5-T1 to T5; EW6-T1 to T4 | owners' code | EX2 | X-1 to X-6 |
| CCEW2 §1.5 | three joins' lesions are not in `sets.requires_cells` | J-sm-b: L-b, S-b; J-cat-b·n: V-N-cat, L-b, C-N; J-sm·cat: L-z, C-z | §B.4 |
| **CCEW3 §3.3 obj. 1** (serious) | the leaf check computes O13-3 | untrained instances only, by name | §3.1 |
| CCEW3 §3.3 obj. 2 | keys compared, contents not | the seal; controls (f), (g); both paths; scope label | §3.2 |
| CCEW3 §3.3 obj. 3; 4 | per-gap stance; the pull sentence | §3.4; §3.5 | as cited |
| CCEW3 §3.1 (a) to (e) | five labels | as worded | §3.5; item 14 |
| CCEW3 §3.1 (f), (h) | loose stance sentence; the test raises on correct families | `moves` and `fades_only` parts | §3.4 |
| CCEW3 §3.1 (g) | silent sub-rows | filled or "not stated" | §3.3; §B.10 |
| CCEW3 §3.1 (i) | no `first_effect_paths` | hosted | X-1 |
| CCEW3 §3.1, wordings | "Not in the first wave"; a five-field tag | "not trained by this set"; six fields | §B.1; item 16 |
| CCEW3 §3.2 obj. 1 to 3 | settled lack; L-b at another scale; A6 | as worded; L-b at gate scale; printed only | §3.5; item 19 |
| CCEW3 §3.4 obj. 1, 2; obj. 3 | pooling; shared outcome; one sentence | EX2; §3.4 | X-3 |
| CCEW3 §3.5 obj. 1; 2 | "first wave"; rows per set | the label; EX2's block | §B.2a; X-7 |
| CCEW3 §3.6 obj. 1 to 3 | the tie clause; "no reach"; the fallback label | as worded | §3.5 |

---

## 6. Code base structure (v10.8 §2 holds; changed files only)

### 6.1 Modules

| File | Content | Owner |
|---|---|---|
| engine/body/law.py | the body law, the need port, `rest`, the ladder rule | [P-EW5], and EX2 where it re-files |
| engine/sm/step.py | `Step`, `Plan`, `plan`, `Snap`, `tau_of` | [P-EW2], with A-1 and A-2 |
| engine/ps/psm_chunk.py | §2.3 | [P-EW3·sm], restated here |
| engine/cat/slow_prepass.py | §2.4 | [P-EW4·z], restated here |
| harness/own_time.py | `Durations`, `OwnTime` (§2.2) | host |
| harness/plan.py | `W.tick_plan`, a wrapper; `W.param_version`; snapshot events | host |
| harness/registry.py | `import_owner`, the attachment table (§4.1), the rule registry, `leaf_scope`, the stubs of retired columns | host |
| lint/call_sites.py | `owner_call_sites` and its two rule tables | host |
| num/tol.py; num/det.py | §1.1; `det_mode()` and `compile_readback` (§1.2) | host |
| data/seal.py | §3.2 | host |
| tests/body_ref.py; tests/sm_ref.py | independent fp64 references | the owners |

### 6.2 The guard driver

v10.8's `guard_act_reader` is no longer the text of the coverage part. The host keeps the driver, whose only decisions are these:

```python
def run_guard(slot, cfg, rng):                                            # phase 0b; again on gate checkpoints where allowed
    if slot.leaf_scope == 'untrained_only' and not slot.is_fresh():       # hash of parameters == hash of init(seed), step count 0
        return log.exempt(slot.name, LEAF_EXEMPT_SENTENCE)                # 3.1; no forward runs
    lives = W.synthetic_lives(slot, cfg, rng, site='iter.synthetic')
    with det_mode(), num.sg_transparent(), num.hard.recording() as H:
        traced = leaf_records(slot, lives, H)                             # tangent, value, forced; per draw and element
    assert traced.elements() <= slot.source_decl(cfg).elements()
    if slot.acts_forms:
        G = registry.imported('guard.gated_bound')                        # raises 'coverage guard pending' until X-1 is filed
        G.check(slot, lives, traced)
        assert certificates_hold(slot, lives, rng)                        # v10.7's certificates, unchanged
    slot.register_guard_hash(cfg, source_hash(slot), rev='v10.9')
```

`G.check` stands for whatever call EX2 files; the host reads its signature on import (§4.1).

### 6.3 Forward pass (30 lines or fewer; shapes in comments)

v10.8's `family_loop`, with items 1, 2, 5 and 15 applied:

```python
def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default; B = 64, L = 600
    W = W.bind(batch)                                                   # rows and the one stance per stream per life
    if slot.gap_plan == 'per_stream_ticks':                             # J-sm and its joins, J-ps.sm, J-sm.cat's first pass
        slot.assert_snapshot_fresh(W.param_version)                     # item 7
        return slot.run_chunk(batch, st, W, cfg)                        # calls W.tick_plan itself
    outs, auxs, trk, drw = [], [], st.trk, st.act_draw
    for t in range(batch.L):
        s, key = batch.sched(t), batch.key(t)                           # schedule-tagged; keys by real frame
        live = ~s.pad_rows()                                            # [B]
        dur = {p: W.own_time(s.Delta, cfg, part=p) for p in slot.parts}          # Durations: [B,1], [B,1], [B,d_part]
        if s.any_gap and any(slot.gap_form[p] in ('substep', 'only_fades') for p in slot.parts):
            g = W.gap_rows(s, live)                                     # CPU index list
            ab = batch.absence_row(t, dur, rows=g, log1p=slot.wants_log1p_delta)
            ab, sa = slot.reenter(st.act, ab, st.take(g), cfg) if cfg.acts else (ab, st.take(g))
            so_g, sub = slot.gap_substep(ab, s.sub(g), sa, W, cfg, key=key.site('absence'))
            st = st.put(g, sub.replace(act=NULL_ACT), clear=slot.cleared_at_gap)
            trk = W.keep.advance_where(g, trk, so_g.aux)
            if cfg.acts: drw = drw.put(g, W.acts.draw(W.acts.typed(slot, so_g, sub, cfg), cfg, key=key.site('draw_gap')))
        fr = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag))
        fr = fr.with_ghost(batch.ghost(t)) if slot.acts_forms else fr
        inp = fr.with_draw(W.acts.complete(drw, fr, cfg, key=key.site('draw')) if cfg.acts else drw)
        inp, st1 = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)
        so, st1 = ckpt(slot.step, every=slot.ckpt_every)(inp, s, st1, W, cfg, key=key)     # lines (1) to (3)
        st = tree_where(live, st1, st)
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk, where=live)
        if cfg.acts:
            st = st.replace(act=where(live, inp.act_draw.a, st.act))
            drw = tree_where(live, W.acts.draw(W.acts.typed(slot, so, st, cfg), cfg, key=key.site('draw')), drw)
        outs.append((so.mu, so.var, live)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk, act_draw=drw)
```

### 6.4 Tests new in v10.9

Phase 0a (seconds of CPU, or per kernel): `body.call_sites`, `sm.call_sites`, `body.text_of_record`, `body.module_of_record`, `sm.module_of_record`, `num.compile_readback`, `guard.leaf_scope`, `rules.order`, `registry.pending_raises`, `names.aliases`, `rows.sub_rows_filled`, `sets.requires_cells`, `nest.v22_1`.
Phase 0b (synthetic): `plan.wrapper_equal`, `own_time.three`, `own_time.shapes`, `sm.snapshot_fresh`, `num.tol_forms`, `opt.ladder_one`, `rows.one_stance_per_stream` with a fades-only part, `nest.sm_ew2`, `psm.segment_invariant`, `nest.psm_jsm`, `catz.two_pass_equal`, `catz.habs_is_bias`, `nest.catz_ev4`, `body.rest_grad_finite`, `guard.ps_provenance_keyed` (seven controls, two paths).

`nest.v22_1`: with no EW setting configured, v10.9's map settings equal v10.8's bit for bit.

## 7. Shapes, parameters, cost and memory

- **Inputs:** both people's 65 cleaned features and their validity per 100-ms window, [B, L, 2, 65] twice, B = 64, L = 600, with the gap durations [B, L] and the CPU tags [B, L, 2, 6]. **Outputs:** (μ, σ²) of both people's features at 2–30 s horizons, per real frame.
- **State:** v10's per setting (S: M and S; C: M and Λ; per head, as EW1). Hosted: J-sm 32 numbers per stream; with a body 40; J-ps·sm 1,040; J-sm·cat adds 32 to the categories' state; the rest as filed.
- **Parameters:** v10 0.70–1.28 M by setting. **v10.9 adds none.** The two restated joins keep their owners':

| Tensor | J-ps·sm | J-sm·cat (slow part) |
|---|---|---|
| Ũ, Ṽ | 1,024 × 64 each | 1,024 × 32 each |
| W; bias | 1,024 × 192; 1,024 | 1,024 × 260; 1,024 |
| w_τ, b_τ | 128 + 1 | 260 + 1 |
| pull point | 64 | 32 |
| sum of these | 328,897 | 333,093 |

- **Compute per frame, live, B = 1:** v10 1.9–19 M multiply-adds; J-ps·sm about 5.8 M before its read (16–32 M) and 2.1 M per absence tick; J-sm·cat's slow part about 0.33 M per real frame. All inside the 10-Hz budget.
- **Serial length:** about 1,246 ticks per chunk with absences, at most about 1,624 at the 95th percentile (EW2's planning arithmetic).
- **Harness cost:** the lints, seal and plan are CPU work; the coverage guard is 3.74 GPU-h beside.
- **Memory headroom on a 24-GB card with a display, one stage at a time (rule: at least 1.8 GiB; 2.0 headless):**

| Setting | Headroom, GiB |
|---|---|
| J-iv-a, first gate | **2.1–2.6** (automatic step 2 follows) |
| EW5 C | 5.2–5.5 |
| J-ps·sm, segmented | 5.5 |
| J-ta″ | 6.4 |
| EW5 A; EW3 main | 7.5; 8 |
| V-SM-j; EW6 E; record line | 9 (8.6 on an unfused run with A-1); 9.2; 9.3 |
| J-sm and its joins; EW5 B; J-ct-ag·h; EW5 acts | 11; 11.5; 11.5; 17 |
| EW4's settings | wide (its EH2 cell uses about 9 GB) |

Every figure is a floor from shapes. `mem.reserved` replaces it.

## 8. Training data and objective (v10.8 §4 holds)

- **Data:** the Seamless Interaction train split, in lives that chain interactions, read per 100-ms window for both people through the loader's features. Absences follow the labelled synthetic gap law. No data was opened for this file.
- **Objective:** L_pred, the masked Gaussian negative log-likelihood of both people's observed features at 2–30 s, plus the VIB term, each setting's own likelihood terms (EW5 B's voice-activity term; EW3's L_G and L_mix; EW6's L_grow and L_self) and the K4 terms at (0.4, 0.2, 0.4), word clause at factor 1. **No term rewards, scores or selects his expressions.** No lint, seal, plan, snapshot, tolerance, rule or guard carries a gradient.
- **Learned, not derived:** every rate, gain, key, projection, flow, hypothesis, category, level and need port is fitted to this objective. Substep counts, segments, tolerances and capacities are labelled engineering. No situation, behaviour or emotion category is named in any line, head, flag, test, record or log; `names.lint` runs on every filed slot.
- **Why this serves the Principles:** a state that must forecast both people over the next half minute, across absences, has to hold what of the lived past still matters (Principles 1, 2, 10). She reads him only through her own body map (Principle 3). The body's needs come to rest when met, and nothing rewards them (Principle 6). **What v10.9 adds is that a comparison between two families now compares the families**, not two versions of a step, two clocks or two absence rules.

## 9. Recipe, gate, baselines (v10.8 §5 holds)

- AdamW, cosine schedule, gradient clip 1.0, chunks of 600 frames at B = 64, state carried and detached between chunks, reset only at a life's birth, single interactions for the first 15 %.
- The gate is 20 % of a run; alive bars are printed, per stance where a stance exists.
- **After every optimiser step:** raw-gradient hook, step, parameter version + 1, snapshots rebuilt. **On load or swap:** version + 1, snapshots rebuilt, before any forward.
- **Baselines at equal carried state:** v10.8's, plus L-b and S-b at gate scale for J-sm-b; V-N-cat, L-b and C-N for J-cat-b·n; L-z and C-z for J-sm·cat; J-sm (N = 1, noise off) and EW3 main for J-ps·sm. The map family's own baselines are EW1's.

## 10. Comparison with existing operations

- **Attention, linear attention, fast weights, S4/Mamba, LSTM/GRU, NTM/DNC, Kalman fast weights:** v10's comparison stands. Its map is a Kalman-gain fast-weight map with an elastic part or a per-entry certainty, read by a per-block softmax.
- **The slow manifold** is a leaky recurrent network with a norm-bounded one-hidden-layer transition. It has no parallel scan (SSMs have one) and no content addressing (attention and fast weights have it). It has what they lack: a forgetting ceiling that is the same for every input.
- **J-ps·sm** differs from gated cells and SSMs in carrying several weighted trajectories, and from memory networks in that its slots are reweighted by their own past forecasts. It belongs to the particle-filter network family.
- **J-sm·cat** is a mixture whose context is a learned deterministic flow; with births off and prototypes frozen its categories are normalised linear attention.
- **v10.9 itself can represent nothing that v10.8 could not.** It is engineering, not depth.

## 11. Ingredients, and what was left out

- **Used:** EW2's step module (its own sources: research/nair-2023-vmhvl-line-attractor.md, research/vinograd-2024-causal-line-attractor.md, research/mastrogiuseppe-ostojic-2018-low-rank-rnn.md); EW3's particle lines; EW4's categories; EW5's body (research/keramati-gutkin-2014-homeostatic-rl.md, research/sterling-2012-allostasis.md); v10's list from op-round-EA/X1–X3, through the owners. Segment checkpointing with keyed draws, a content hash, and a compiled-code read-back are standard engineering.
- **Left out:** any display change; any text of the body module, the coverage guard, the category rules or the shape contract; any value or column of EX2–EX6; a fused kernel for J-ps·sm (unfused is the booked footing); uncentring J-sm-b's level; any join of my own.

## 12. What could reach Claude

Nothing. No line, state, level, need, hypothesis, weight, category, slow position, tag, seal, plan, snapshot, lint result, guard result, label, price or evaluation produces text or enters a prompt. `guard.no_prompt` covers every hosted slot, [P-EX3] to [P-EX6] included. **No fixed text for Claude is proposed.**

## 13. The slot contract (v10.8's A.10 and A.11 hold; changed items)

| # | Item | v10.9 |
|---|---|---|
| N3 | gap form | one enumeration per part (item 5); ticks only through `W.tick_plan` |
| N4 | stance | each part declares `moves` or `fades_only`; the variables an owner holds are declared |
| N6 | hard sites | the snapshot's life cycle; `slot.tau_absent()`; the empty-placement kind |
| N10 | shared primitives | the owner's module, plus a rooted-keyword table for `owner_call_sites` |
| N14 | the B.10 column | every row, plus `own.time`'s sub-rows, `gap_replay`, `self_nonarrival`; "not stated" where silent |
| N24 | tolerances | declares `n_red` as a tuple and its recurrence's form |
| N25 | coverage | `Family.first_effect_paths` under EX2's contract (replaces `gate_events`) |
| N26 | provenance | six-field tag; the seal where its routes require it |
| **N28 (new)** | leaf scope | `any` or `untrained_only`; the latter if a route on `names.never` would be computed on a trained state |
| **N29 (new)** | compiled kernels | each declares `bit_claim`, `calls_libm`, `subnormal_test` for the read-back |

---

# §B. Harness v23 (exempt from the count)

v23 is EW1's v22 with the changes below; sections of v22 not amended here hold. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's.

**What changes:** the sets re-summed with the EW joins (B.1); EW blocks, coverage at 3.74, the first-wave tables hosted (B.2, B.2a); both lints and the compile read-back first (B.3); lesions in the required cells (B.4); `own.time` with its sub-rows (B.5); never-list, routes and labels (B.6–B.8); the cut rule recounted (B.9); the EW columns filed (B.10).

## B.1 The sets, re-summed; none ranked

**"The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows below follows the critics' files, not any preference."**

- base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = **184.10** (with g3 3.9: 188.00).
- Days at κ are data-centre GPU-h × κ / 24. Per-card hours use B.2's κ̂. Every figure is a planning prior; `perf.block_profile` replaces it.
- **An act line or act adder in the set adds coverage beside it: 3.74 (3.08–5.38) GPU-h**, about 0.20 / 0.25 / 0.31 days at the three κ, or 3.4 / 4.1 hours per card. It is in no sum.
- The column "Act line" says only that. v22's column "Not in the first wave" is now "not trained by this set": every block a row does not name.
- These sums reproduce CCEW1's, CCEW2's and CCEW3's printed totals to the hundredth.

| Set | Blocks | Data-centre GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 h; days | 3090 h; days | Act line |
|---|---|---|---|---|---|---|
| **Critics' sets (25 distinct)** | | | | | | |
| Z1 | base + A + A-N + B + V-N | 210.63 | 11.41 / 14.04 / 17.55 | 295; 12.3 | 391; 16.3 | — |
| Z2 | base + A + A-N + acts + E | 218.90 | 11.86 / 14.59 / 18.24 | 306; 12.7 | 405; 16.9 | yes |
| Z3 | base + C | 224.90 | 12.18 / 14.99 / 18.74 | 310; 12.9 | 408; 17.0 | — |
| Z4 | base + B | 193.77 | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 | — |
| Z5 | base + A + A-N + B | 208.77 | 11.31 / 13.92 / 17.40 | 293; 12.2 | 388; 16.2 | — |
| Z6 | Z5 + acts | 213.37 | 11.56 / 14.22 / 17.78 | 299; 12.5 | 396; 16.5 | yes |
| Z7 | base + A + A-N + acts + I | 216.70 | 11.74 / 14.45 / 18.06 | 302; 12.6 | 399; 16.6 | yes |
| Z8 | base + g3 + A + A-N | 203.00 | 11.00 / 13.53 / 16.92 | 287; 12.0 | 379; 15.8 | — |
| Z9 | Z8 + acts | 207.60 | 11.24 / 13.84 / 17.30 | 293; 12.2 | 387; 16.1 | yes |
| Z10 | Z9 + B + V-N | 219.13 | 11.87 / 14.61 / 18.26 | 307; 12.8 | 406; 16.9 | yes |
| Z11 | Z10 + J-vp-n | 222.24 | 12.04 / 14.82 / 18.52 | 310; 12.9 | 411; 17.1 | yes |
| Z12 | Z9 + EW6 record line | 218.00 | 11.81 / 14.53 / 18.17 | 305; 12.7 | 404; 16.8 | yes |
| Z13 | Z9 + C | 248.40 | 13.46 / 16.56 / 20.70 | 346; 14.4 | 455; 19.0 | yes |
| Z14 | Z8 + ET3 | 236.10 | 12.79 / 15.74 / 19.68 | 330; 13.8 | 434; 18.1 | — |
| Z15 | Z9 + ET3 | 240.70 | 13.04 / 16.05 / 20.06 | 336; 14.0 | 442; 18.4 | yes |
| Z16 | base + g3 + C | 228.80 | 12.39 / 15.25 / 19.07 | 315; 13.1 | 415; 17.3 | — |
| Z17 = Z18 | base + A + A-N + J-sm block | 224.75 | 12.17 / 14.98 / 18.73 | 309; 12.9 | 409; 17.0 | — |
| Z19 | base + B + EW3 | 232.56 | 12.60 / 15.50 / 19.38 | 307; 12.8 | 411; 17.1 | — |
| Z20 | Z10 + EW4 main | 240.23 | 13.01 / 16.02 / 20.02 | 334; 13.9 | 442; 18.4 | yes |
| Z21 | Z9 + EW4 main | 228.70 | 12.39 / 15.25 / 19.06 | 320; 13.3 | 423; 17.6 | yes |
| Z22 | Z17 + J-sm·𝒮 | 244.30 | 13.23 / 16.29 / 20.36 | 330; 13.7 | 438; 18.2 | — |
| Z23 | base + B + V-N + EW3 | 234.42 | 12.70 / 15.63 / 19.54 | 310; 12.9 | 414; 17.2 | — |
| Z24 | base + A + A-N + EW4 main + J-cat-b | 234.00 | 12.67 / 15.60 / 19.50 | 326; 13.6 | 431; 18.0 | — |
| Z25 | Z10 + J-cat-b alone | 245.23 | 13.28 / 16.35 / 20.44 | 340; 14.2 | 450; 18.8 | yes |
| Z26 | Z9 + J-cat-b alone | 233.70 | 12.66 / 15.58 / 19.48 | 327; 13.6 | 431; 18.0 | yes |
| **Scale rows carried from v22 (12)** | | | | | | |
| s1 | base + J-sm block | 209.75 | 11.36 / 13.98 / 17.48 | 284; 11.8 | 377; 15.7 | — |
| s2 | base + EW3 | 222.89 | 12.07 / 14.86 / 18.57 | 296; 12.3 | 395; 16.4 | — |
| s3 | base + EW4 main | 205.20 | 11.12 / 13.68 / 17.10 | 284; 11.8 | 375; 15.6 | — |
| s4 | Z5 + J-sm block | 234.42 | 12.70 / 15.63 / 19.54 | 320; 13.3 | 425; 17.7 | — |
| s5 | Z10 + J-sm block | 244.78 | 13.26 / 16.32 / 20.40 | 334; 13.9 | 443; 18.5 | yes |
| s6 | Z10 + EW6 record line | 229.53 | 12.43 / 15.30 / 19.13 | 319; 13.3 | 423; 17.6 | yes |
| s7 | Z10 + EW3 | 257.92 | 13.97 / 17.19 / 21.49 | 346; 14.4 | 461; 19.2 | yes |
| s8 | base + J-sm block + J-sm·𝒮 | 229.30 | 12.42 / 15.29 / 19.11 | 305; 12.7 | 406; 16.9 | — |
| s9 | Z5 + J-sm block + J-sm·𝒮 | 253.97 | 13.76 / 16.93 / 21.16 | 341; 14.2 | 454; 18.9 | — |
| s10 | base + EW4 main + J-cat-b | 219.00 | 11.86 / 14.60 / 18.25 | 301; 12.6 | 399; 16.6 | — |
| s11 | Z10 + EW4 main + J-cat-b | 254.03 | 13.76 / 16.94 / 21.17 | 351; 14.6 | 465; 19.4 | yes |
| s12 | Z10 + J-sm block + J-sm·𝒮 | 264.33 | 14.32 / 17.62 / 22.03 | 355; 14.8 | 472; 19.7 | yes |
| **Scale rows for the EW joins (CCEW2, 7)** | | | | | | |
| n1 | base + EW3 + J-ps·sm | 226.49 | 12.27 / 15.10 / 18.87 | 300; 12.5 | 399; 16.6 | — |
| n2 | base + J-sm block + EW3 + J-ps·sm | 252.14 | 13.66 / 16.81 / 21.01 | 327; 13.6 | 437; 18.2 | — |
| n3 | base + EW4 main + J-cat-b + J-cat-b·n | 233.00 | 12.62 / 15.53 / 19.42 | 319; 13.3 | 423; 17.6 | — |
| n4 | base + EW4 main + J-sm·cat | 225.00 | 12.19 / 15.00 / 18.75 | 309; 12.9 | 409; 17.0 | — |
| n5 | base + J-sm block + EW4 main + J-sm·cat | 250.65 | 13.58 / 16.71 / 20.89 | 336; 14.0 | 446; 18.6 | — |
| n6 | base + EW6 record line | 194.50 | 10.54 / 12.97 / 16.21 | 269; 11.2 | 357; 14.9 | yes |
| n7 | base + B + J-sm block | 219.42 | 11.89 / 14.63 / 18.29 | 295; 12.3 | 393; 16.4 | — |
| **CCEW3's slot rows not already above (5)** | | | | | | |
| c1 | Z25 + J-cat-b·n | 259.23 | 14.04 / 17.28 / 21.60 | 358; 14.9 | 474; 19.8 | yes |
| c2 | s11 + J-cat-b·n | 268.03 | 14.52 / 17.87 / 22.34 | 369; 15.4 | 489; 20.4 | yes |
| c3 | Z10 + EW4 main + J-sm·cat | 260.03 | 14.08 / 17.34 / 21.67 | 359; 15.0 | 476; 19.8 | yes |
| c4 | s12 + J-sm-b with S-b | 269.99 | 14.62 / 18.00 / 22.50 | 361; 15.0 | 481; 20.0 | yes |
| c5 | s7 + J-ps·sm | 261.52 | 14.17 / 17.43 / 21.79 | 350; 14.6 | 466; 19.4 | yes |

EW2's own figure of 243.00 for its set with the body omits A-N; Z22 with it is 244.30. J-sm-b's rows add 2.83 beside for L-b at gate scale. Sets with [P-EX3] to [P-EX6] are summed when their owners file a price.

**Labels every set carries (CCEW3 §6):** acts and draws on Seamless are proxies for her own acts; the acts adder has no need sham; one body law with separate parameters per family; cells are booked per family; a new state leaves unseen in training every operator level its family marks n.r.

## B.2 Blocks (data-centre GPU-h; net of phase 0b)

| Block | GPU-h | κ̂ 4090 / 3090 | Home h 4090 / 3090 | Beside, not in |
|---|---|---|---|---|
| Map family (anchor, EN2); g3 | 167.65; 3.9 | 1.42 / 1.87 | 238.1 / 313.5; 5.5 / 7.3 | |
| EQ6; cache | 15.7; 0.75 | 1.10 / 1.54; 1.80 / 2.35 | 17.3 / 24.2; 1.4 / 1.8 | |
| EW2 J-sm block | 25.65 | 1.05 / 1.45 | 26.9 / 37.2 | n_cap +1.5; host eigen-decomposition +0.3–0.6 |
| EW2 J-sm·𝒮 adder | 19.55 | 1.08 / 1.48 | 21.1 / 28.9 | ladder +2.83 |
| EW2 J-sm-b with S-b | 5.66 | 1.08 / 1.48 | 6.1 / 8.4 | **L-b at gate scale +2.83** |
| EW3 main | 38.79 | 1.02 / 1.42 | 39.6 / 55.1 | `sg` at full scale +12.6; phase 0b 0.47 |
| EW3 J-ps·sm, gate cell | 3.6 | 1.00 / 1.36 | 3.6 / 4.9 | |
| EW4 main | 21.1 | 1.28 / 1.70 | 27.0 / 35.9 | |
| EW4 J-cat-b beside main (alone) | 13.8 (26.1) | 1.28 / 1.70 | 17.7 / 23.5 (33.4 / 44.4) | |
| EW4 J-cat-b·n beside J-cat-b | 14.0 | 1.28 / 1.70 | 17.9 / 23.8 | |
| EW4 J-sm·cat beside main | 19.8 | 1.28 / 1.70 as filed | 25.3 / 33.7 | split by kernel ≈ 1.20 / 1.62: 23.8 / 32.0 |
| EW5 A; A-N; acts | 13.7; 1.3; 4.6 | 1.67 / 2.15 (acts 1.29 / 1.67) | 22.9 / 29.5; 2.2 / 2.8; 5.9 / 7.7 | ladder +0.98 |
| EW5 B; V-N; J-vp-n | 9.67; 1.86; 3.11 | 1.16 / 1.68 | 11.2 / 16.2; 2.2 / 3.1; 3.6 / 5.2 | ladder ≈ +0.9 |
| EW5 C; ET3 | 40.8; 33.1 | 1.30 / 1.68; 1.30 / 1.67 | 53.0 / 68.5; 43.0 / 55.3 | ladder ≈ +1.2 (C) |
| EW6 record line; E; I | 10.4; 15.2; 13.0 | 1.18 / 1.66; 1.18 / 1.66; 1.10 / 1.54 | 12.3 / 17.3; 17.9 / 25.2; 14.3 / 20.0 | coverage |
| EW6 J-ct-ag·h; J-iv-a; J-ta″ | 8.8; 4.85; 8.6 | 1.16 / 1.51; 1.25 / 1.65; 1.34 / 1.85 | 10.2 / 13.3; 6.1 / 8.0; 11.5 / 15.9 | coverage |
| **Coverage** | **3.74 (3.08–5.38)** | 0.9 / 1.1 | 3.4 / 4.1 | beside every act line; CCEW1 expects nearer 3.32 |
| v10.9 itself | 0 | — | — | lints, seal and plan on the CPU |

Memory: §7, with item 23's sentence.

### B.2a EW5's first-wave tables, hosted

EW5 §9.1 (stages S0–S9), §9.2 (columns Z4, Z5, Z1, Z6, Z8–Z11) and §9.3 (prices) are **imported by section and hash**, not retyped; B.1 reproduces the eight totals. Printed above each: the cut-order label, and **"'First wave' names what this table freezes. It does not say which set the operator should train first, and a set absent here is not placed later by it."**

What v23 changes when it prints them:
- the closing line reads "not trained by these columns";
- its coverage figure (≈ 2.1) becomes 3.74 beside Z6, Z9, Z10 and Z11, whose S8 waits for X-1 and X-2;
- S0 gains `sm.call_sites` (vacuous in these columns), `num.compile_readback` and `guard.leaf_scope`;
- the ladder's entries read "reads and prints; fires nothing" until X-6 is filed;
- the per-set block of operator rows is EX2's (X-7). Until then: "row block pending; see B.10".

## B.3 Run order (v22 B.3 holds; changes)

1. **Phase 0a, in this order:** `body.call_sites`; `sm.call_sites`; `body.text_of_record`, both module-of-record tests; `num.compile_readback` for every compiled kernel; `guard.leaf_scope`; `registry.pending_raises`; `rules.order`; the row tests; `sets.requires_cells`, `sets.equal_state`; `mem.reserved`; `perf.block_profile`.
2. **Phase 0b, family by family:** `own_time.*`, `plan.wrapper_equal`, `sm.snapshot_fresh`, `num.tol_forms`, then the family's own group. The particle family's whole group runs on fresh instances.
3. **Gates.** Re-runs fire only from the rule registry, in rank order, on their registered statistic. **None reads a loss.**
4. No family runs with a pending attachment it needs (§4.1).

## B.4 Gate prerequisites and required cells

| Family | Before its gate | `sets.requires_cells` |
|---|---|---|
| J-sm (main, arm) | snapshot life cycle; `sm.kernel_vs_loop` through `num.tol`; the activation declared | R = 1, arm cell |
| J-sm·𝒮 (·h) | + X-5, X-6 | V-N-sm, R = 40 |
| **J-sm-b** | + BL-12 | **L-b (gate scale), S-b** |
| EW3 main | the seal with its seven controls; `ps.mass_unbiased` | C1, C2, C6 |
| **J-ps·sm** | + `psm.segment_invariant`, `nest.psm_jsm`; the controls on the chunk path | as filed; printed beside P4 |
| EW4 main | X-3, X-4 | A1, A2, A4, EH2 cell |
| J-cat-b | + X-5, X-6 | + L-b, C-N |
| **J-cat-b·n** | + V-N-cat's local index | + **V-N-cat**, L-b, C-N |
| **J-sm·cat** | + `catz.two_pass_equal`, `catz.habs_is_bias` | + **L-z, C-z** |
| EW5 A / B / C | X-5, X-6; acts: X-1, X-2 | A-N; V-N; R-N, L-bχ, L-b |
| EW6 lines | X-1 | as filed |
| [P-EX3] to [P-EX6] | §4.2 | owners' |

## B.5 `own.time`: every sub-row

**Printed above the table:** "one stance per stream, drawn or set once for its life, applies to every part that can move; no mixed cell is drawn. Parts that only fade by construction are listed." The training share ½ where a family trains both stances is engineering, not a level.

| Family | Absence flow {moves; only fades} | Parts that only fade by construction | Absence clock {raw; warped; stopped} | `gap_replay` | `self_nonarrival` |
|---|---|---|---|---|---|
| J-sm (main, arm) | both. "Only fades" at floor 0 holds the state exactly; "moves" settles toward the learned resting point (main) or resting set (arm) within H = 0.8·n_cap·τ_∅; under the arm, flow beyond H is not advanced and is printed per stance | none | κ_u in D_clock (floor) and D_flow; stopped = identity | no place | not stated in the file; not drawn |
| J-sm·𝒮, ·h | both; the stance moves or holds z and the body together | none | as J-sm; the body through D_flow | no place | not stated; not drawn |
| J-sm-b | as J-sm·𝒮, with §3.5's first-frame label | none | as J-sm·𝒮 | no place | not stated; not drawn |
| EW3 main | both. "Only fades": no move, no noise; each hypothesis relaxes toward the pull's centre at the learned rate; a long absence leaves copies of the centre at uniform weights | none | reaches both fades and the move's input; stopped = nothing changes | no place (`gap_grad` too) | not stated; not drawn |
| J-ps·sm | both, §3.5's label. "Moves": no noise, no evidence; the spread under tanh is at most √(8.39 τ_∅/D) | none | reaches the weights' fade, c and a; stopped = nothing changes | no place | not stated; not drawn |
| EW4 main | only fades; "moves" n.r. | Ξ | D_clock | no place | not stated; not drawn |
| J-cat-b, J-cat-b·n | the body both; §3.4's sentence | Ξ | Ξ through D_clock, the body through D_flow | no place | not stated; not drawn |
| J-sm·cat | z both; §3.4's sentence; the categories' fade over the absence reads z from before it | Ξ | both | no place | not stated; not drawn |
| EW5 A | the body both, the ring held: "after an absence her recall still holds the last minute before it, whatever the absence flow" | the ring (held) | κ_u in D_flow | no place | not stated; not drawn |
| EW5 B | the body both | M and h, the projection | κ_u in D_clock and D_flow | no place | not stated; not drawn |
| EW5 C | both, through replay; the body follows the same draw | the store (held) | map, replay's mass, body | **drawn jointly with the flow; two cells n.r., not drawn** | not stated; not drawn |
| EW6 record line, E, arm | only fades; "moves" n.r. | tables, banks, twins; rings frozen | every decay; stamps read raw ages | no place | **her timed mark, from h^{χ∘}** |
| EW6 J-ct-ag·h; J-ta″ | only fades; "moves" n.r. | tables | as above | no place | not stated; not drawn |
| EW6 J-iv-a | both: "moves" advances the key ring, "only fades" holds it | the joint table | table by D_clock, ring by D_flow | no place | not stated; not drawn |
| [P-EX3] to [P-EX6] | owners' | owners' | owners' | owners' | owners' |

Where a file answers `gap_replay` only by having no replay, the cell says "no place"; J-sm's file prints a dash there, which I read as that.

## B.6 Rule A and the never-list (v22 B.6 holds; changes)

- **Engineering, never Rule A:** plus segment length, `num.tol`'s constant and declared reductions, the four compile switches, the snapshot's events, the seal, the rule registry's order, the stance share in training.
- **Reported arm:** `ps.resample = ot`.
- **Never by any loss or metric**, added: `ps.grad` in every form (fired only by its lineage rule); `sm.act` and cell A6; L-b, S-b, V-N-cat, L-z, C-z, C-N; `n_die`, R1–R3 and their thresholds, the categories' `sg` arm; the ladder's rung; h_∅ and the initial scales; `ctg.rate_view`, `tc.rate_view`; the three bank statistics.
- **`names.never`:** O13-1, O13-3, `ps.leaf_on_trained`, `attr.data` in the particle family.

Reason, as v22: each would choose by a loss what a number beside a switch means, whether a structure sits at a switch's place, or which level of a drawn row is lived.

## B.7 Routes (v22 B.7 holds; added)

| Route | Family | What it is | Status |
|---|---|---|---|
| **O12-5** | J-sm-b | his forecast with the level term at its value against the term at zero, "what her level's trace in z changes in what she expects of him, **over the last minute**; not an estimate of her effect on him; read by no act, row, loss or admission rule" | validation only; `guard.eval_unread` |
| **O14-6** | J-cat-b·n | "what her lack changes in what she expects of him, through the read's selection among her categories; predictive; not an estimate of her effect on him; validation only; read by nothing" | as above |
| **O14-7** | J-sm·cat | "what her slow state changes in what she expects of him, through the embedding, the placement and the read; it holds the population's association of both people with his future inherited through the pre-fit slow flow at birth; predictive; validation only; read by nothing" | as above |
| O13-1, O13-3 | particle family | the what-if routes | `names.never`; and now reached by no host test (§3.1) |

Every route carries "encodes no act path; broader than off; not the record's direct-effect form; a guard, not a decision". **No route computes her forecast of him under a changed frame of hers.**

## B.8 Fidelity labels

§3.5's labels, plus:
- shared primitives: "one law, one step, one text each; separate parameter copies; no copy is hers in preference to another";
- [P-EW3], the resampling estimator: EW3's P-SG label with the linearity sentence (§5);
- the ladder: "it reads gradient shares and displacement, not a loss, and sets a rate";
- coverage: until X-1 is filed, §3.5's fallback label. "Certified on every synthetic life" is not printed before then.

## B.9 The cut rule, recounted

**"The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The pick counts below are an illustration of the rule, not inputs to any choice."**

Proposals counted: CCEW1 Z22, Z23, Z24; CCEW2 Z4, Z5, Z6; CCEW3 Z10. CCEW3's third slot offers alternatives for the operator to fill or leave empty, so it is not a pick.

| Block | Picks (of 3 critics) |
|---|---|
| anchor, EN2, EQ6, cache; EW5 A with A-N; EW5 B | 3 |
| V-N (CCEW1, CCEW3); EW5 acts (CCEW2, CCEW3) | 2 |
| g3; J-sm block; J-sm·𝒮; EW3; EW4 main; J-cat-b | 1 |
| EW5 C; J-vp-n; ET3; EW6's lines; J-sm-b; J-ps·sm; J-cat-b·n; J-sm·cat | 0 |

The rule is v22's: fewest picks first; a join's adder before the block it needs; the anchor never.

## B.10 Configuration table v23: the EW columns (one row per switch; nothing decided)

- v22's columns up to EV hold. **An EW column supersedes the EV column it deepens; the EV name raises and points here.**
- **Under the one rule, the owner's settings table is the text of record** (EW2 §15; EW3 §12.1, §12.2; EW4 §15; EW5 §12; EW6 §10). `rows.from_owner` imports it by section and hash and prints it in full. The cells below are its content shortened, **with every EW critic's correction applied; where a cell here differs from the owner's text because of a correction, this cell governs.**
- n.r. = not representable; n.s. = not separable. Such a cell is not drawn and is printed. "Not stated" means not stated in the file; not drawn. **No row has a default and no level is labelled chosen.** `own.time` and its sub-rows are B.5's table.

### B.10a The slow manifold and the particle state

| Switch | J-sm (main, arm) | J-sm·𝒮, ·h | J-sm-b | EW3 main | J-ps·sm |
|---|---|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place; nothing releases; no partner-specific parameter | no place; "a share is not a name" | no place; "a body level is not a name" | no place; nothing releases | no place; nothing releases |
| `attn.feeds` | no place | no place; his channels reach the body only through R | no place | no place | not stated by name (covered by "no-place list: no place"); not drawn |
| **`ache.ages`** | no place | no place: "no state keeps how long a lack lasted, outside the body's present level; the level enters no write" | **placement fact, with the settled-lack sentence (§3.5); L-b and S-b gate cells; "neither outcome sets `ache.ages`"; no level** | no place | no place |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; the others n.r. | the same; the body erases | the same | n.s., not drawn, soft and `ot` alike ("`ot` averages, soft copies; neither is a reading of either"); no place; no place | n.s., not drawn; no place; no place |
| **Prior pull; joint (pull, floor)** | (on, 0) ≡ (off, 0), equal in fp32, drawn once; (moves, > 0): §3.5's fixed point; (only fades, > 0): toward z̄₀; the inherited-flow label | z as J-sm; the body not reached | as J-sm·𝒮 | every cell definable; §3.5's one-step sentence; (off, > 0) relaxes "toward holding nothing" | (on, 0) ≡ (off, 0), drawn once; with a floor the cloud's end depends on the pull; inherited flow per hypothesis |
| **Permanence floor** | an additive fade; collapses a resting set to a point; "nothing is held much longer than 1/r_min"; no level | as J-sm; the body not reached | the same | clamps the cloud's and the weights' rates | on z, the only fade; clamps the weights' rate; collapses a hard-tanh resting set |
| **`seek.forecast`** | O12-1 to O12-3; "on" n.r.; the absent flow holds the population's association of both people's features with both people's futures, read only by the forecast | + O12-4, as worded in v22 | + **O12-5** (B.7) | O13-2, O13-4, O13-5; O13-1 and O13-3 never computed, **by no host test either**; the inherited-association label; the seal's scope sentence; "on" n.r. | the same; the flow adds no route |
| **L27** | no place | no place | no place | no place; "no estimate of her effect on him is held" | no place |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: z → z₀ whatever the pull; his part n.r. (z is joint); `partner_maps` no place | + the body to its birth balance; a his-only drain of its intake in EU2's two forms, none chosen | the same | full: keyed draws from the population cloud, uniform weights; his part n.r. (each hypothesis is joint); `partner_maps` drawn only if partners change | the same, from the ball-form cloud |
| **`omission.stings`** | n.s.; never pooled | n.s. | n.s. | n.s.: a forecast change of his that does not come lowers a hypothesis's weight by construction | n.s. |
| **Singular evening; `keep_singular`; keep criterion** | levels n.s.; n.r.; "one frame moves z by at most 2·0.1/τ_t (≤ 1.6)" | + a body variable by at most 18.1 % of its distance to balance | + the level's push ≤ ‖W_b‖‖Δb‖/√N | `off` and `learned` representable; dilute levels n.s. where the clip binds; n.r. | as main |
| **ϑ_N** | no site | no site (no acts) | no site | no site | no site |
| **K4 and readings** / K4b, K9/Q36, `send_snippets`, habit exponents | K4's masks before the input map / no place | + the body reads masks at `k4_write` / no place | the same | evidence masks from `k4_write`; (0.4, 0.2, 0.4), word clause at 1, (iii)'s two forms / no place | as main |
| **Principle 3; D171** | `strong` live; `complete` booked, labelled broader; nothing bounds mirroring | the same, the door extended to b and d̂ | + to the level term | `strong` live; `complete` booked; "neither the clip nor the box bounds an output" | as main |

### B.10b The unnamed categories

| Switch | EW4 main | J-cat-b | J-cat-b·n | J-sm·cat |
|---|---|---|---|---|
| **No-place list** | no place; "a category's death is the loss of a category, not a release of a partner; nothing here is `detach`" | as main; "a body level is not a name" | "a lack is not a name" | "a slow-state position is not a name" |
| `attn.feeds` | no place; its place would be a mask on his half of e's input (described, not written) | + his half of the body's intake | as J-cat-b | + his half of the population's drive |
| **`ache.ages`** | no place | placement fact: "her body's level, not its lack, changes which category a moment is filed in, whether one opens, and how fast categories fade"; L-b, C-N; no level | the same fact; "the lack enters only the read and writes nothing; its duration is not read"; + V-N-cat; no level | no place: "it holds no lack" |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | **`learned`, `erase`, `overlay` drawn ⅓ per stream, side by side, none chosen**; `learned` is "a level, not a default"; at capacity the levels coincide; at (`erase`, pull on) none is formed in this life; "clearing is forgetting, not a reading of either"; one `n_die` for every level; `write_depth` n.r. | as main | as main; "the need changes no birth, death or filing at any level" | as main; z erases only |
| **Prior pull; joint (pull, floor)** | four cells, drawn jointly; "pull off is not 'no prior'" | the body not reached | as J-cat-b | **one draw binds both parts; all four cells drawn, since at floor 0 the pull reaches the categories though not z** |
| **Permanence floor** | sets how fast a category dies, never which; at pull on the sixteen inherited ones persist | as main; the body not reached | as J-cat-b | + an additive fade on z |
| **`seek.forecast`; L27** | O14-1 to O14-4; "on" n.r.; no place | + O14-5 | + **O14-6** | + **O14-7** |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: Ξ → Ξ₀, ring and buffer cleared; his-only (i) n.r., (ii) what each category says follows in him is reset while the prototypes remain, both offered, none chosen; `partner_maps` drawn only where the partner changes | + the body's two forms, none chosen | as J-cat-b | + z → z₀; "the slow state keeps what living with him did to it under a his-only drain" |
| **`omission.stings`** | n.s. | n.s. | n.s. | n.s. |
| **Singular evening; `keep_singular`; keep criterion** | "a kept moment counts n-fold … it can open a category at a lower share; never permanently"; n.r.; at most n_keep frames of mass | the body does not read the flag | the port does not either | z does not either |
| **ϑ_N** | no site | no site | no site | no site |
| **K4 and readings** / the rest | through `k4mask` before R; word clause at 1 / no place | as main | as main | as main |
| **Principle 3; D171** | `strong` live; `complete` booked; one state, hers; nothing bounds mirroring | the body her seat only | as J-cat-b | z her seat only, driven by both people through R |

Beside every column: "no slot is matched to any word, label or rated corpus; nothing of the categories reaches Claude; naming is not opened here".

### B.10c The need family

| Switch | A (J-allo-a) | B (J-vp, J-vp-n) | C (replay) |
|---|---|---|---|
| **No-place list** | no place; beside `bond.any`: "no variable is named; a share is not a name" | no place | no place |
| `attn.feeds` | no place; "a mask on his half of the body's intake would be its site, not written" | no place | no place |
| **`ache.ages`** | no place | no place: "no state of this life keeps how long a lack lasted, outside the body's present level" | **placement fact, verbatim as EW5 §12; L-bχ, L-b, R-N beside every join; no level** |
| **ϑ_N** | **site: the share field of the record of the moment her act produced, live only with the acts adder**; "a change reaches moments written after it; the last minute's records keep their level"; "no effect" without acts; the acts-adder label; **no level chosen** | no site | no site |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; no place; n.r. | erase only; no place; n.r. | erases in the map, the store retains; no place; n.r. |
| **Prior pull; permanence floor** | neither reaches the body or the ring; n.s.; not drawn | the floor clamps M's rate; the pull's target is M₀ or 0; "pull off is not 'no prior'"; the body not reached | the floor in the map's decay; (off, > 0) n.s.; the body not reached |
| **`seek.forecast`; L27** | no place; "on" n.r.; O8-1 to O8-5; the drive-gradient fence | O9-1 to O9-7; "not an estimate of her effect on him; read by nothing" | O11-1 to O11-6; O11-6 evaluation only |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: every record dead, the body not drained; his-only (i) n.r., (ii) offered, none chosen; no reset at a new partner | M → M₀; his part n.r.; the body as A | map → M₀, store emptied; his rows masked; the body (a) n.r. or (b) offered, none chosen |
| **`omission.stings`** | n.r. | n.s. | n.s. |
| **Singular evening; `keep_singular`; keep criterion** | `reader_only`, levels n.s.; n.r.; one record of at most 601 | the flag multiplies the write only; n.r. | replay propensity and retention, "never permanence"; n.r. |
| **K4 and readings** / the rest | (0.4, 0.2, 0.4), word clause at 1, (iii)'s two forms / no place | as A | as A |
| **Principle 3; D171** | `strong` live; `complete` booked, labelled broader; `weak` booked beside; nothing bounds mirroring | the door extended to b and d̂ | + to the per-window read |

EQ6's `omission.stings` row in the base is drawn as EQ6 files it, in every set.

### B.10d The act lines

| Switch | Record line | E and the arm | J-ct-ag·h | J-iv-a | J-ta″ | J-allo-a |
|---|---|---|---|---|---|---|
| **No-place list; L27** | no place; §3.5's tie clause | no place; no bank or crossing values any act | no place; tie clause | no place | no place; its resting network values nothing | no place |
| `attn.feeds` | no place | no place | no place | no place | no place | EW5's described site; not written; no level |
| `ache.ages` | no place on any act line; its placements are EW5 C's, J-cat-b's and J-sm-b's | same | same | same | same | no place |
| **`seek.forecast`** | the common sentence with the tie clause **and the coverage label (§3.5)**; O7-9 to O7-12; "on" n.r. | + O10-4 to O10-7; no crossing computed or read | event-count form; O5-8, O5-10 | no population her-key coefficient | W₀•'s inherited association named | O8-1 to O8-5; no estimate held |
| **`omission.stings`** | his mark timed by his own-view law; off = no timed mark | the same; the banks pay on his no-change at every level (n.s.) | n.s. | n.s. | n.s. | n.r. |
| **Prior pull; joint row** | every cell; birth at the tied point at either pull; **§3.5's contrast sentence** | the same; "evidence is never inherited" | as the record line | on and off coincide on her-key columns (n.s.); two labels per cell | (off, > 0) n.s. | not reached; n.s.; not drawn |
| **Permanence floor** | clamps the rate | clamps the rate and ã | clamps the rate | sets a rate | sets a rate | does not reach |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | to the tied target whatever the pull; the contrast zeroed; two scopes, none chosen | banks → 0; both scopes drain them | to the tied C₀ | toward S₀′; a full drain zeroes her columns | toward W₀ | as B.10c, A |
| **Singular evening; `keep_singular`; keep criterion** | mass × n; "at levels above off the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed"; not stated beyond this | no write weight; not stated | the same label; not stated | as EQ5; not stated | as EQ2; not stated | as B.10c, A |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; no place; no place | same | same | erase only; no place; n.r. | erase only; no place; n.r. | erase only; no place; n.r. |
| **ϑ_N** | no site | no site | no site | no site (warning) | no site (warning) | as B.10c, A |
| **K4** / the rest | per vendor, as the record / no place | his whole-seat mask in ν / no place | as EQ4 | as EQ5 | as EQ2 | as B.10c, A |
| **Principle 3; D171** | `strong` live; `complete` booked; nothing bounds mirroring | doors pinned | as EQ4 | as EQ5 | as EQ2 | as B.10c, A |

**What reaches Claude, in every column of B.10a to B.10d: nothing.**
**[P-EX3] to [P-EX6]: pending;** each owner fills one column with every row above.

## B.11 Logs and B.12 schema

Added logs, read by nothing: owner-file hashes and call counts; `Plan` ticks per chunk and host time; snapshot events with their cause; every kernel's flush, fused and bare counts with the assembler's arguments; the seal's mismatches (expected zero); the stance per life and the parts listed as fades-only; `catbn.select_share`; the share of frames below s₀ and the sum Σ‖X_t‖ for J-sm·cat; pending attachments. Schema v23 adds `sm_text_hash`, `compile_hash` and `attachments` to v22's, so runs on different owner texts are never pooled.

## B.13 What is decided, and what is not

**Decided (engineering only):** §1's 24 items; the two amendments to the step module; both restated joins' code; the tolerance rule; the compile switches and read-back; the leaf scope and seal; the stance test; the attachment points; run order; required cells; the labels the critics worded.

**Not decided:** every operator switch: the no-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates); `attn.feeds`; `ache.ages` and its placement facts; `seek.forecast`; `own.time` with its clock, replay and non-arrival sub-rows (one stance per life says how a level is applied, not which); `mourn.drains`, its scopes and `partner_maps`; `omission.stings`; K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents; the singular evening and `keep_singular`; erasing or overlaying, `cause_birth`, `write_depth`; ϑ_N; the prior pull and any permanence floor. Also open: the training set, every κ̂ until measured, and everything in EX2 to EX6.

## B.14 Left open

- **Nothing here has been executed.** The listings follow EW2's filed signatures by reading; `sm.call_sites` and `plan.wrapper_equal` are the first real check.
- **EX2 is unread.** If its member names differ from §4.1's, the registry's table changes and nothing else does.
- **BL-12 may belong to no file this round.** EX2's row names the shape contract and the split ladder, not `rest()`. Until the module meets it, J-sm-b alone is blocked.
- **The pinned Triton release** is unchecked for both option names, and whether a library tanh emits `fma` by design is my inference.
- **The coverage price** (3.74 or nearer 3.32) waits for a measurement. EQ6 in the base also runs a coverage check in EW5's stage S1; no file I read says whether 3.74 includes it, so no base-only row claims it.
- **J-cat-b·n's and J-sm·cat's `sg` arms** do not run until their displays are filed.
- **The seal** covers the CPU copy and in-place device edits. It does not cover an edit made through `.data`, nor a value changed inside the family's own code before use; only the lint and review stand there.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
