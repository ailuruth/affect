# EQ1: code base v10.2 and harness v16, in one file

Designer EQ1, round EQ, 2026-12-22. Slot: row EQ1 of op-round-EQ/00-brief.md (deepens EP1). **Code base v10.2** (§A, under the three-equation rule) and **harness v16** (§B, exempt from the count). v10.2 is EP1's v10.1 with:
- the **`Family` protocol fitted to EP2–EP6 as filed** (CCEP2 E1–E6): one step signature returning `StepOut(cd_her, mu, var, aux)` with `read` in the protocol; `run_chunk` and `prepass`; the keep flag run on the family path; declared cache negatives with indexed prefetch (and declared pair rows); acts re-entry on the family path; EP6's held code in `aux`; **one adapter and one conformance group per family**;
- **κ̂ per block by time share**, priced on the **3090 and the 4090 apart** (CCEP2 K1), with per-block TF32 flags and the small-solve checks CCEP2 asked for;
- **CCEP1's four EP1 items** (the [P-EPn] fill at its recounts; the act-reader guard made structural; scoped drains in normalised storage; one shared phase-0 dead time with an input debleed hook);
- **CCEP3's five table repairs** (`ache.ages` as an explicit no-place row; the no-place row covering v13 B.10's further rows; the O6 `seek.forecast` cell in EP5's sentence; `key_reader` retired; the registries updated) and its item 5 (the EP cells);
- the **[P-EPn] cells filled** from EP2–EP6 as filed, with the EP critics' corrections marked;
- **EQ2–EQ6 hosted as [P-EQn] placeholders**, because they are written in parallel with this file; each carries the EP figure it replaces.

v16 is EP1's v15 with every EP-critic objection to the harness repaired, the EP prices booked in B.1–B.2, and **the decision-ready table re-summed with the EP critics' sets** (none ranked, none chosen). **Every section of EP1 not amended here holds verbatim** (and through it EO1, EN1 and earlier, as EP1 states). "v10.1-n" and "v15 B.n" point into EP1.

**Read for this file:** op-round-EQ/00-brief.md; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (Goal, Long-term goal, Principles; there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes through round EP, Report 141); critic-CCEP1.md, critic-CCEP2.md and critic-CCEP3.md in full; EP1 in full; EP2–EP6 where they touch the code base (counts, forward passes, `score` hooks, hosting sections, interface items, memory, prices, settings rows, route registries). training/data/README.md, loader.py and research/data-prep/ were not reopened: the shapes are v10's, and the recording facts used below (the unmeasured A/B clock offset; bleed-suppressed audio; qc.py's per-interaction clock-lag field) are CCEP2's reading of them. **No data was opened.**

**Private files** in /tmp/claude-0/EQ1/ (none of this is evidence):
- sets.py: B.1's arithmetic, the per-block κ̂ priors by time share, and both hardware columns.

Nothing was trained or simulated, and no data was opened.

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** v10's twelve displayed settings are unchanged. The harness (§B) is exempt.
- **Length against the EP parent (EP1, v10.1): the same. 2,954 tokens over 28 display blocks, byte-identical to v10.1's (and so to v10's and EO1's); 0 tokens, 0 %.** Neither longer nor shorter. CCEP1 re-ran CCEH1's script over EP1's blocks (78 + 39 + 104 + 94 + 156 for the five shown) and confirmed 2,954; this file copies those blocks byte for byte and changes no other, so I did not re-run the script.
- **Convention:** CCEB1's as kept through CCEN1, with CCEN1's R-N1 and CCEO1's rulings R-O1 to R-O6 (EP1's count section, unchanged). **Every hosted figure is CCEP1's recount, printed on both R footings** (R as a symbol; R written once, +79 tokens).
- **No v10.2 repair touches a display:** the protocol, the adapters, the flag on the family path, the negatives and pair rows, the acts re-entry, κ̂, the structural guard, the drain wording, the dead time and the debleed hook are code interfaces, harness items, tests and labels. The debleed hook acts on inputs before any line, like `inputs.clean` (§A, v10.2-7).
- **In short:** three equations per setting; v10.2 is v10.1 to the token; every change sits behind the lines.

---

# §A. Code base v10.2 (under the rule: at most three equations per setting)

## The three equations

v10's, verbatim (EP1 §A). The two primary settings and the shared read are reprinted; the other 23 blocks are EO1 §A's, byte for byte.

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

On CCEH1's script (CCEP1's recount): S = 78 + 39 + 156 = 273; C = 104 + 94 + 156 = 354.

**Hosted behind the interface, counted by their owners** (v10.2-8): v10's EN-era rows unchanged; EP2–EP6 at CCEP1's recounts; the EP critics' joins; EQ2–EQ6 as [P-EQn] placeholders.

**Refused, as in v10.1:** every form that needs four assignments; `hosted = influence` beside a host (five lines; ≈ 5.6 GiB over the memory rule beside C even with EP5's tick, CCEP2 EP5-T5). And, from the EP critics: J-tc on EP3's spectrum (two states, four lines); EP3's scan inside EP6 (CCEP2); EP2's span step on EP6's table (no regression to precondition, CCEP2).

### The where-list: what v10.2 changes (v10.1-1 to v10.1-15 hold unless amended here)

Order:
1. the `Family` protocol v10.2 (v10.2-1);
2. adapters and conformance per family (v10.2-2);
3. the keep flag on the family path (v10.2-3);
4. declared negatives and pair rows (v10.2-4);
5. acts re-entry on the family path (v10.2-5);
6. κ̂ per block, both cards; per-block numerics flags (v10.2-6);
7. CCEP1's items: the structural guard, normalised drains, the shared dead time and debleed hook (v10.2-7);
8. the hosted table at CCEP1's recounts, with [P-EQn] (v10.2-8);
9. D19-e rows filled from EP5 and EP6 (v10.2-9);
10. memory per pair (v10.2-10).

**v10.2-1. The `Family` protocol, fitted to every family as filed** (CCEP2 E1, E2, E5, E6; K1's hooks).

```python
class StepOut(NamedTuple):                                  # v10.2-1: the one return type of every family step
    cd_her: Tensor | None                                   # code° for an act head; None if the family exports none (acts then refuse it)
    mu: Tensor; var: Tensor                                 # (mu, sigma^2) per target person through D_theta(VIB(Pi[.]))
    aux: dict                                               # must hold every key in aux_fields (v10.2-3, -4; E6)

class Family(Protocol):                                     # v10.2-1; a stand-alone operation behind v10's harness
    name: str; kind = 'family'
    keep_lag: Literal['buffer', 'shift', 'reader_only']     # aliases (names.aliases): 1 | '1, buffered' | '1, late' -> buffer; '1, next_write' -> shift
    needs_reading: bool
    negatives: Literal['none', 'cache'] = 'none'            # E4: declared contrastive negatives, served by index from the fp32 cache
    pair_rows: int = 0                                      # CCEP2 EP6-T7: extra batch rows per pair window, fed from negs; never in L_pred
    aux_fields: frozenset                                   # {'rd', 'mu01_her'} unless reader_only, plus what score reads (E6)
    ckpt_every: int                                         # frames between saved states in a per-frame loop (CCEP2 §1.4)
    def init_state(self, cfg, B) -> State: ...              # at a life's birth only (item 13)
    def step(self, inp, sch, st, W, cfg) -> tuple[StepOut, State]: ...  # <= 30 lines; inp.keep_n served by the harness (v10.2-3)
    def run_chunk(self, batch, st, W, cfg): ...             # optional (E2); default: family_loop (§2.4); EP3's scan
    def prepass(self, batch, st, W, cfg): ...               # optional (E2); default None; also on SecondBase (J-k1)
    def read(self, code, st, W, cfg): ...                   # optional (E1); default D_theta(VIB(Pi[code])) per target person
    def code_her(self, st): ...                             # default None
    def reenter(self, act, inp, st, cfg): ...               # optional (E5); default W.acts.reenter, as map_step
    def neg_plan(self, meta, rng): ...                      # required iff negatives == 'cache'; drawn in the iterator
    def score(self, aux_seq, chunk, carry, negs) -> dict: ...   # default {}
    def carry_out(self, aux_seq, carry): ...                # default None
    def after_backward(self, stats): ...                    # optional; no-grad, chunk-constant quantities move here only
    def u_map(self); def ckpt_sizes(self); def cost(self); def mem_condition(self): ...
    def kappa_shares(self) -> dict[str, float]: ...         # K1: time share per kappa type (v10.2-6), sums to 1
    def tf32_off(self) -> set[str]: ...                     # per-block TF32 flag (CCEP2 EP2-T2)
```

- **`SecondBase` gains `prepass` (default None) and `kappa_shares`, `tf32_off`, `ckpt_every`**; its other defaults are v10.1's. A `second` slot may implement `prepass` (J-k1's Koopman scan before `map_step`).
- **`after_backward`** is the only place a no-gradient quantity that a step reads may move, and it runs once per chunk after the optimiser step. So such a quantity is constant within a chunk (EP6's ρ, CCEP2 EP6-T1; the owner states its form). `slot.conform.chunk_constants` checks it.
- **`read` in the protocol** (E1): every family that names `read` in its file now has a protocol slot for it; the default is v10's decoder on Π of the family's code, so families that compute (μ, σ²) inside `step` need not implement it.
- **`keep_lag`'s Literal widened** to CCEP2's three values with the filed numbers and words as aliases; lag 0 stays refused. `reader_only` (EP3) means the flag is read only as a denominator, post hoc, and no state reads it.

**v10.2-2. Adapters and conformance, one per family as filed** (CCEP2 E1; the slot asks for conformance tests per family).

Each EP file keeps its forward pass as filed. A thin adapter (≤ 12 lines, in `slots/On/adapter.py`) maps it to `StepOut`; the adapter adds no computation of the operation, only re-ordering, input building that `map_step` already does, and schedule facts. `slot.conform.signature` runs each adapter on synthetic tensors and checks the tuple, shapes, dtypes and that the adapted step equals the filed step's outputs bit for bit.

| Family (kind) as filed | Filed signature | Adapter to v10.2 | `keep_lag` filed → v10.2 | `aux` supplied | `score` | Negatives / pair rows | Special |
|---|---|---|---|---|---|---|---|
| **EP2** H6 `second = ttt` (`acts = efference`) | `ta2_step(inp, sch, st, P, cfg, u, live)` → `(mu, var, a, L_self), st`, a reference forward | **none needed**: the hosted path is `map_step` with ttt's `forget` (decay toward W₀), `write` (the block sweep, `w2_step`), `mread`, `read` (3·ta″) and `stats`; `SecondBase` defaults for the rest; `slot.conform.ttt_ref` checks `map_step` equals `ta2_step` bit for bit | "1, late writer (≥ 2 s)" → `buffer` (zero-depth: the write is already late; `nest.keep_lag_late_writers`) | v10's (`map_step` runs the flag) | none (C-2 not used) | none | `tf32_off = {K′, span_solve}`; `num.chol_ok` on the span solves; acts re-enter through `map_step` |
| **EP3** O4 `family = koop` | `koop_chunk(inp, st, W, cfg, u)` → `(mu, var), carry, aux` (chunk-level) | `run_chunk` = `koop_chunk` with `u = inp.u`; `step` = `run_chunk` at L = 1 (live); `aux['mu01_her']` taken from the read's 0.1-s bin; `cd_her = None` as filed | "one frame, denominator only" → `reader_only` | `m, g, h, pair_ok, nu` + `mu01_her` | `score(aux, W)` wrapped as `score(aux_seq, chunk, carry, negs)`; reads no frame beyond the chunk | none | J-k1: `SecondBase.prepass` = the chunk's g by one scan before `map_step`; the running scale ŝ in `carry` (CCEP2 EP3-T3; `koop.chunk_split`) |
| **EP4** O5 `family = ctg` | `ctg_step(inp, st, W, cfg)` → `(cd0, mu, var), aux, st` | re-order to `StepOut(cd0, mu, var, aux)`; `aux = {'rd': z, 'mu01_her': …}` from the filed tuple | "1, next_write" → `shift` | `rd`, `mu01_her` | `ctg_score(chunk, W, cfg)` wrapped; **`chunk.rd_him_at(w0 + s, src)` → `negs.rd_him(w0 + s, src)`** | `negatives = 'cache'`; `neg_plan` = the filed `draw_shifts` moved into the iterator (same rule, same seed) | `ckpt_every = 50`; δ from `qc.dead_time` (v10.2-7) |
| **EP5** O6 `family = iv` | `iv_step(st, P, f, m, dt, c, cfg, eps)` → `mu, var, code_her, st` | builds f, m from `inputs.clean`, dt from `cfg.step_time`, c from `W.context`, eps from the acts path (J-iv-a); **the filed `st.tick(...) or st.chunk_start` becomes the schedule fact `sch.solve_tick`** (host boolean, no data branch); the filed internal act-head call is routed to `W.acts.attach` (one place for acts) | "`keep_lag = 1`", a late writer → `buffer` (zero-depth) | `rd = r`, `mu01_her` | empty | none | `ckpt_every = 25` (its chunks); `num.chol_ok` on the tick's Cholesky; the structural guard (v10.2-7) gates any act configuration |
| **EP6** O7 `family = tc` | `tc_step(inp, st, W, cfg)` → `(mu, var), st, aux` | `StepOut(None, mu, var, aux)`; `inp.keep_n` served by the harness (v10.2-3) | "`keep_lag = 1`, buffered" → `buffer` | the filed `aux` **+ `xb` (the held code; E6) + `mu01_her`** | `tc_score(aux_seq, chunk, cfg)` wrapped; `L_dist` reads `aux['xb']`; `L_pair` reads `negs` | `negatives = 'cache'`; `pair_rows = 4` per pair window when its owner merges them (EP6-T7, [P-EQ6]); 0 until then (priced +2–3 unmerged) | `ckpt_every = 50`; ρ moves only in `after_backward` ([P-EQ6] states it per input type and decimation); `cd_her = None` (no act head filed) |
| **EQ2–EQ6** | [P-EQn] | each owner files its adapter delta against the row above, or "unchanged" | — | — | — | — | the conformance group reruns on the EQ file |

**Conformance group per family** (phase 0b, synthetic tensors; each is a code test, not an experiment):

| Test | What it checks | H6 (EP2) | O4 (EP3) | O5 (EP4) | O6 (EP5) | O7 (EP6) |
|---|---|---|---|---|---|---|
| `slot.conform.signature` | the adapter returns `StepOut`; adapted = filed, bit for bit | `ttt_ref` | ✓ | ✓ | ✓ | ✓ |
| **`slot.conform.chunk_vs_step`** (E2) | `run_chunk` equals the per-frame loop to fp32 tolerance (1e-5 relative) at L = 600 | — | ✓ (scan vs loop, with an fp64 loop beside, CCEP2 EP3-T2) | default loop | default loop | default loop |
| **`slot.conform.keep_flag_family`** (E3) | the flag sequence on the family path equals v10's `keep_flag` on the same aux, bit for bit; under `strong`, no quantity at step t depends on his frame at t + 0.1 | map path | post hoc (`reader_only`) | ✓ | ✓ | ✓ |
| **`slot.conform.score_chunk_local`** (amended, E4) | no state and no L_pred term depends on a frame beyond the chunk; shuffling the next chunk's frames **not in `neg_plan`** leaves the loss bit-identical | ✓ | ✓ | ✓ | ✓ | ✓ |
| **`slot.conform.negs_scoped`** (new, E4) | shuffling frames **in** `neg_plan` changes only the declared contrastive terms, never L_pred or any state | — | — | ✓ | — | ✓ |
| **`slot.conform.pair_rows_isolated`** (new) | pair rows never write a main row's state and enter no L_pred term | — | — | — | — | ✓ (when merged) |
| **`slot.conform.aux_fields`** (E6) | `score` runs on `aux_seq` and the chunk view with the state deleted | — | ✓ | ✓ | ✓ | ✓ (`xb`) |
| **`slot.conform.reenter`** (E5) | with `acts`, the family's inputs at t + 1 equal `map_step`'s re-entered inputs for the same act; with `cd_her = None`, `acts` raises | via `map_step` | raises (no code) | ✓ (J-ct-a) | ✓ (J-iv-a) | raises (no code) |
| **`slot.conform.chunk_constants`** (new) | every no-grad quantity a step reads is constant within a chunk; it moves only in `after_backward` | — | ŝ carried | — | — | ✓ (ρ) |
| **`slot.conform.kappa_shares`** (K1) | declared shares sum to 1 and match `perf.block_profile` within 0.1 after phase 0a (else the measured shares replace them) | ✓ | ✓ | ✓ | ✓ | ✓ |
| `slot.conform.ckpt` | per-frame loops save state every `ckpt_every` frames; recompute equals the saved forward | map | scan recompute | ✓ | ✓ | ✓ |
| v10.1's items 1–15 and 6′ | as v10.1 | ✓ | ✓ | ✓ | ✓ | ✓ |
| the owner's list | EP files' tests, with the EP critics' additions (B.4) | ✓ | ✓ | ✓ | ✓ | ✓ |

**v10.2-3. The keep flag on the family path** (CCEP2 E3).

In v10.1 the family branch of `train_chunk` never ran `keep_flag`. In v10.2 the default `run_chunk` (`family_loop`, §2.4) does, per frame:
- `kf, trk = W.keep.flag_from_aux(so.aux, inp, trk)`: v10's `keep_flag` (unchanged, with c• under `k4mask`) on the family's own fp32 readings `aux['rd']` and her 0.1-s forecast `aux['mu01_her']`; no gradient;
- the flag enters the flag ring, and `W.keep.serve(trk, keep_lag)` gives the next step's `inp.keep_n` exactly as `W.keep.lagged` serves a map writer: under `buffer`, the flag of the moment held in the one-frame write buffer; under `shift`, the ring at lag 1;
- under `reader_only` (EP3), the flags are computed after `run_chunk` from `aux_seq` (`W.keep.flags_post`), used only as bite denominators, and read by no state.
- A family builds no keep statistic of its own (item 6). `nest.family_flag_equals_map`: a test family that copies `map_step`'s forecast yields the map path's flag sequence bit for bit.

**v10.2-4. Declared negatives with indexed prefetch; pair rows** (CCEP2 E4, EP4-T2, EP6-T7).

- A family with contrastive negatives declares `negatives = 'cache'` and a `neg_plan(meta, rng)`: the (interaction, frame) indices of every negative window, drawn **in the iterator** by the owner's rule and seed (EP4: shifts uniform on [60 s, length − 30 s] of the same interaction, else the same pair's other interaction, flagged; EP6 the same).
- The loader gains **`cache.index(interaction, frame)`** over the fp32 readings cache and **`cache.prefetch(plan)`**, run by the iterator's worker one batch ahead. At 64 × 3–7 windows of 300 frames per step that is ≈ 20–60 MB of random reads per step from an NVMe drive (CCEP2's figure), under the iterator's budget; nothing is read inside the time loop. `cache.prefetch_bit_equal` checks served windows against a direct read.
- `score(…, negs)` reads negatives only through `negs`. The amended `slot.conform.score_chunk_local` and the new `negs_scoped` (v10.2-2) state the rule: **no state and no L_pred term depends on a frame beyond the chunk; declared contrastive negatives may, only in their declared terms.**
- **Pair rows** (`pair_rows > 0`): the family's candidate windows run inside the main time loop as extra batch rows (B′ = B + pair_rows·B_pair), fed from `negs`, with a row mask the family's step reads (EP6: no MLP_c on those rows). They enter only the declared contrastive term. This is the harness half of CCEP2's EP6-T7; whether EP6's L_pair uses it is [P-EQ6]. A family that keeps a separate window loop declares `pair_rows = 0` and is priced with the loop (B.2).

**v10.2-5. Acts re-entry on the family path** (CCEP2 E5).

`Family.reenter(act, inp, st, cfg)` (optional; default `W.acts.reenter`, the same function `map_step` calls): her typed act re-enters her inputs at t + 1 (y°, x_cd), scheduled frames draw fresh and never enter ζ, exactly as on the map path. `W.acts.attach(cd_her, st, cfg)` runs after the step; it **raises when `cd_her` is None**, so an act head can be configured only on a family that exports a code (EP4, EP5 as filed; EP3 and EP6 not). No EP family is trained with acts in any EP critic's set; the path exists so J-ct-a and J-iv-a can be configured without a further interface round.

**v10.2-6. κ̂ per block by time share, the 3090 and the 4090 priced apart** (CCEP2 K1, EP2-T1, EP3-T1/T5, EP5-T2, EP6-T9).

CCEP2's point: κ is a ratio of home to data-centre time, and it depends on what bounds a kernel, not on whether it is slow. So v10.2 replaces "the block's dominant type" by a time-share sum, per card:

- **κ types (v10.2):** T bf16 tensor-core matmul; W bandwidth-bound (scans, elementwise fp32 at batch, cache traffic); **L launch- or latency-bound** (per-frame Python loops of small kernels, CUDA-graph loops, small batched solves); D fp32 non-tensor compute with TF32 off (decode under `all_fp32`); F fp64. v10.1's seven named types map onto these (bf16 MLP → T; fp32 recurrence → W or L by its batch; fp32 decode → D; fp64 exponential → F; chain scan → W; cscan → W; batched small dense solve → L).
- **κ̂_block,card = Σ_types share_type × κ̂_type,card**, with the shares measured in phase 0a by `perf.block_profile` (the profiler's kernel time per type tag, forward and backward, on the block's own named batch and chunk) and κ̂_type,card by `perf.card_timing` (v10.1's protocol: 20 warm-up and 200 timed iterations) **on a 3090 and on a 4090 separately**. A set's home price is Σ_blocks DC hours × κ̂_block,card, printed per card.
- **Until measured**, B.1 uses the priors below. The type priors are spec-sheet ratios from memory (CCEP2 §1.3) moved toward practice; **they are not measurements**. The block shares are the owners' figures where filed (EP3's scan ≈ 20 % of its step; EP6's and EP5's per-frame loops launch-bound) and mine otherwise.

| κ type | 3090: central (low–high) | 4090: central (low–high) | Why (spec sheets from memory; CCEP2) |
|---|---|---|---|
| T bf16 tensor-core | 2.6 (2.0–3.5) | 1.6 (1.3–2.0) | A100 312 TF against ≈ 71 (3090) and ≈ 165 (4090, fp32 accumulate) at peak; practice is nearer |
| W bandwidth-bound | 2.1 (1.8–2.4) | 2.0 (1.7–2.3) | ≈ 2.0 TB/s against ≈ 0.94 / ≈ 1.0 TB/s |
| L launch- or latency-bound | 1.1 (0.9–1.3) | 0.9 (0.7–1.1) | similar launch latency; higher clocks on the 4090 |
| D fp32 non-tensor (TF32 off) | 1.0 (0.6–1.5) | 0.8 (0.5–1.2) | A100 19.5 TF against ≈ 36 / ≈ 82 TF; bandwidth limits |
| F fp64 | 10 (5–17) | 7 (4–10) | ≈ 9.7 TF against ≈ 0.6 / ≈ 1.3 TF; every filed fp64 block is a few thousand numbers per stream-step |

| Block | Prior time shares | κ̂ prior 3090 | κ̂ prior 4090 | Note |
|---|---|---|---|---|
| map family (anchor, EN2, g3) | T 0.35, L 0.35, W 0.25, D 0.05 | **1.87** (1.49–2.35) | **1.42** (1.15–1.72) | per-frame loop with bf16 reads and fp32 writes |
| EP2 memory and acts (`ttt`) | T 0.25, L 0.45, W 0.25, D 0.05 | **1.72** (1.39–2.14) | **1.34** (1.09–1.63) | the span's 8,320 solves of ≤ 14 × 14 per frame are launch-bound (CCEP2 EP2-T1: κ ≈ 1 for that share, not 2.5) |
| EP3 Koopman (`koop`) | T 0.60, W 0.29, L 0.10, F 0.01 | **2.38** (1.86–3.10) | **1.70** (1.38–2.08) | lines (1) and (3) batched over the chunk; the doubling scan ≈ 20 % (bandwidth; EP3's own 8 against 12 ms is ≈ 1.5) |
| ↳ EP3 fallback F1 (CUDA-graph loop) | L ≈ 1 on the family's blocks | ≈ 1.1 | ≈ 0.9 | CCEP2 EP3-T5: F1's home cost is near the scan's though its data-centre cost is 1.5–2.2× |
| EP4 contingency (`ctg`) | L 0.50, T 0.30, W 0.19, F 0.01 | **1.83** (1.44–2.33) | **1.38** (1.10–1.69) | per-frame loop; fp64 table < 1 % |
| EP5 influence (`iv`) | L 0.55, T 0.25, W 0.20 | **1.68** (1.35–2.07) | **1.30** (1.05–1.56) | the 97 × 97 solve on the tick and the per-frame triangular solves are launch-bound (CCEP2 EP5-T2) |
| EP6 timed contingency (`tc`) | L 0.60, T 0.25, W 0.14, F 0.01 | **1.70** (1.34–2.16) | **1.29** (1.02–1.58) | ≈ 40–60 small kernels per frame (CCEP2 EP6-T9); `torch.compile` or a CUDA graph lowers the L share |
| readings cache (once) | T 0.5, W 0.5 | 2.35 | 1.80 | R's forward and the disk write |

- **What follows for the price (arithmetic, not a measurement):** the bf16 gap between the cards dominates. Every set in B.1 is ≈ 1.3 × as long on a 3090 as on a 4090 under these priors; κ 1.6, the planning figure, sits between them. For blocks with a large launch-bound share (EP2's span, EP5's tick, EP6's loop, EP3's F1) **the low ends are the likelier ones**, as CCEP2 says.
- **Per-block numerics flags** (CCEP2 EP2-T2): v10.1's global TF32-off becomes `num.tf32_off(blocks)`, declared per block by `Family.tf32_off` (EP2's K′ and span solves; every fp32 recurrence and decode; EP3's scan), and the T-type blocks may use TF32 where their owner allows it (no owner does yet). `num.chol_ok` logs Cholesky failures and the smallest pivot on every batched factorisation (EP2's span, EP5's tick; expected 0 failures).
- **Small batched solves:** if a batched `cholesky` falls back to a loop for very small n, the closed-form column-step Cholesky in plain tensors is the named fallback (CCEP2 EP2-T1), graph-capturable; `num.chol_closed_form_equal` tests it.

**v10.2-7. CCEP1's four EP1 items.**

- **(m1) The [P-EPn] rows at CCEP1's recounts:** v10.2-8.
- **(m2) `guard.act_reader_formed_with` made structural.** A mask test cannot see a dependence that a regression moves from one block into another (CCEP1 EP5-S1: EP5's leverage ν° reads the his–her key cross-moment, and the ridge leaks her effect into his coefficients). The guard becomes: **on synthetic moments, the Jacobian of every act-reader input (code°, and anything an act head reads) with respect to every moment entry indexed by a her-source key (S^{y,∘}, S^{kk}_{•∘}, S^{kk}_{∘∘}) is zero, at the filed ridge** (`torch.func.jacrev` on a small synthetic state; a code test). A slot that fails registers the route and labels it. **Consequence, stated as engineering, not as a level of any switch:** EP5 as filed fails it (CCEP1's finding), so until [P-EQ5] passes it, configuring `acts` on O6 (J-iv-a) raises; the main influence family without acts runs as filed. This keeps `seek.forecast` where the record has it: undecided, with no act reading an estimate of her effect.
- **(m3) Scoped drains on a moment state in normalised storage.** Slot item 13 adds: "**a scoped drain on a state stored as (log n, Ŝ) replaces the scoped normalised entries Ŝ by the population's Ŝ₀ and keeps n**"; test `rows.drain_normalised` (CCEP1 EP5-m1: draining the raw sums of one scope would mix masses).
- **(m4) One dead time for every family, and the debleed hook.** EP4's `ctg.dead_time` becomes the harness item **`qc.dead_time`**, measured once in phase 0a, frozen with R's hash, printed once, and read by every family that forms a cross-person lag: EP4's δ, EP5's τ_off (bin-1 cross exclusion) and `cross_min_lag`, EP6's trace floor and `pair_lag_min` (J-tc-δ). Its inputs follow CCEP2 EP4-T1: **M2 (the co-movement lift centre) as the measure, qc.py's per-interaction A/B clock-lag field as a third input where its own QC flag marks it valid, M1 (one-speaker voice cross-correlation) as a check, and δ = 3 as the fallback when all are unmeasured**, labelled "offset unmeasured". The pre-registered rule itself is [P-EQ4]'s. Beside it, **`inputs.debleed`** ∈ {off, phase0}: the sustained-bleed repair of CCEP1 EP4-S1 (subtract the partner's bleed from each person's voice inputs with a coefficient b̂ per vendor fixed in phase 0, by a pre-registered rule for the voice groups that [P-EQ4] files). It acts on inputs before any line, like `inputs.clean`. `off` reproduces v10.1 bit for bit (`nest.v10_0a`). It is engineering, never an operator row and never chosen by loss; **every family in one comparison runs at the same value** (`fair.same_inputs`), so an equal-state comparison never mixes debleeded and raw voice. Label (D171): "a correction of recording artefacts on inputs; it limits no output and is not there to prevent copying".

**v10.2-8. The hosted table: EP2–EP6 at CCEP1's recounts, the EP critics' joins, and EQ2–EQ6 as placeholders.** Each row is three lines counted by its owner; none changes a v10 line. "R sym." = R as a symbol; "R wr." = R written once (+79; EP6's (1s) block +103, as EO3's).

| # | Setting (kind) | Owner: EP → EQ | Count (R sym. / R wr.; CCEP1) | Against | Phase 0b group |
|---|---|---|---|---|---|
| H2 | `p3_form` (bundle as v10) | EN2 | strong 476, complete 586 (S 395 / 505) | — | R; P3 |
| H3–H5 | H′; J-ae′; body; path, J-p1, J-p2, J-ae-p | EN3–EN5 | as v10.1 | as v10 | as v10 |
| **H6** | `second = ttt`, `step_order = seq`, `w2_step` ∈ {line, span}; with `acts = efference`: J-ta″ | **EP2 → [P-EQ2]** | **`line` 644 / 723; `span` 713 / 792; memory alone 385 / 454; J-tp-seq 595** | EO2 644 / 723 (same; `span` +69) | ttt; acts |
| H6′ | J-ct-a (act head on a contingency state) | EP2's sketch → [P-EQ4] | ≈ 555 / ≈ 634 (EP2, a private sketch; CCEP1 EP2-m5: not yet in a file, two symbols doubled) | J-ta″ 723 | ctg; acts |
| O3 | `family = tpp` | EO3 as filed (carried by O7) | weak 435 / strong 538 | EK3 | slot.O3 |
| **O4** | `family = koop`; J-k1 `second = koop`; J-k-a (acts; needs `code_her`) | **EP3 → [P-EQ3]** | **285 / 364; J-k1 375 / 454** | EO4 283 / 362 (+2); **J-p1 456 / 535: J-k1 −17.8 % (sym.) / −15.1 % (wr.)** (CCEP1) | slot.O4 |
| **O5** | `family = ctg`; J-ct1 `second = ctg`; **J-ct-inn** (`ctg.source = innovation`) | **EP4 → [P-EQ4]** | **285 / 364; J-ct-inn 372 / 451** | EO5 285 / 364 (same); EN5 303 / 382 | slot.O5 |
| **O6** | `family = iv` (alias `second = iv`); J-iv-a (acts; gated by the structural guard) | **EP5 → [P-EQ5]** | **488 / 567; J-iv-a 661 / 740**; 531 / 610 if the live drain is displayed (owner's footing note) | EO6 470 / 549 (+18) | slot.O6 |
| **O7** | `family = tc` (J-tc) | **EP6 → [P-EQ6]** | **weak 560; strong 580 / 663** (CCEP1 recount; filed 565 / 585 / 668); R-O4 footing 519 / 539 / 622 | EO3 + EO5 side by side 740 / 823 (−21.6 % / −19.4 %) | slot.O7 |
| J-tc-inn | O7 with her source ι° = (1 − sg λ°) e° and the shared dead time | CCEP1 → [P-EQ6] | 638 weak; 658 / 741 strong (CCEP1); ≈ 672 / ≈ 755 (CCEP3's estimate) | O7 | slot.O7 |
| J-tc-δ | O7 with `qc.dead_time` as `pair_lag_min` and trace floor | CCEP2 → [P-EQ6] | O7's count (a where-list entry): 663 | O7 | slot.O7 |
| J-tc-ι | O7's events weighted by (1 − sg λ) | CCEP2 → [P-EQ6] | ≈ 680 (CCEP2's estimate, on the 668 footing; not counted) | O7 | slot.O7 |
| J-ci′ | EO5's table on EP5's innovation keys with the her-source-free forecast | CCEP3 → [P-EQ5] | ≈ 450 / ≈ 371 (estimate); J-ci on EP5's key 360 / 439 (CCEP1) | O6, O5 | slot.O5 + O6 |
| J-sp | EO3's record on EP3's spectrum | CCEO1 | 410 / 489 | O3, O4 | slot.O3 + O4 |

**Until an EQ owner files:** each row is configurable at its EP file's lines and figures, with the EP critics' corrections where they add no token and its adapter of v10.2-2. Its B.10 cells read "EP, as filed (with the EP critics' corrections marked)"; its B.1 blocks are the EP owner's; a set that holds it shows "[P-EQn] pending" beside the price. Rows whose EP form fails a v10.2 guard say so (O6 with acts).

**v10.2-9. D19-e rows filled** (v10.1-10's table; only these rows change; every form is computed on validation, returned by no public function, read by nothing, and becomes live only by the fidelity rule, filed by the Principle-3 owner).

| D19-e form | Family | Passes the door at `strong`? | What it would change if it were ever the live reference |
|---|---|---|---|
| `iv_R` (**EP5's form**) | O6 | yes (r̂• from the her-source-free key holds no raw row of his) | (a) **a continuation of his that her forecast expected and that does not come would count**; it is **no longer** conditioned on her estimated influence (CCEP3 §3.5). EO6's form survives only beside B4′, with EO6's caveat verbatim ("his surprise would depend on her own acts' estimated effect") |
| **`D19-tc`** | O7 (EP6 §5.3) | yes (`p3.tc_d19e`: his record is a function of R at his recorded frames) | (a) counts his non-arrival, timed on his own clock; (b) conditioned on her own recent changes, so his surprise would depend on what she just did; (c) lives on the learned change record, not on reading steps. Standardised by its own pre-registered running scale (half-life 10 lived minutes) |
| `contingency_R`, `D19-e(K)`, `D19-tpp`, `cv`, `ar1`, `hellinger` | O5, O4, O3, every | as v10.1 | as v10.1 |

Live, D19's reference stays persistence in every family (G4). Nothing is adopted.

**v10.2-10. Memory per pair** (v10.1-15 updated from the EP files; `mem.reserved` replaces every row).

| Pair | Named condition | Headroom (GiB, with a display) | Source |
|---|---|---|---|
| H6 J-ta″ (`line`; `span`); stage B | as filed | ≥ 7.9 with the span memory; stage B ≥ 6.4 | EP2 §10.1; CCEP2 EP2-T3 |
| O4 stand-alone (B = 64) | as filed | ≥ 11.1 (scan saved); ≥ 13.6 (recompute); `complete` ≥ 10.1 | EP3 §10 |
| J-k1 on a C host (B = 48) | **B = 40 on C + acts + `complete`** (batch-differing, paired by seed only) | + ≈ 0.9–1.2 (+0.1–0.2 scan under recompute) | EP3 §13; CCEO2 |
| O5 stand-alone (B = 64) | as filed; C checkpointed every 50 frames | ≥ 13 | EP4 §11 |
| J-ct1 on a C host (B = 48) | passes with the repaired L_pair (+ ≈ 0.4–0.7); **B = 40 named if `mem.reserved` disagrees** | C + acts + `complete` ≈ 2.4–3.2 left | EP4 §11 |
| O6 stand-alone (B = 64, 25-frame chunks, 1-s tick) | as filed; named fallback 10-frame chunks (−2.1 GiB, ≈ +8 % time) | ≥ 8.5 (≥ 6.9 at `tick = frame`) | EP5 §10 |
| O6 `hosted` beside C | **refused** (≈ 5.6 GiB over; five lines) | — | CCEP2; EP5 |
| O7 stand-alone (B = 64) | as filed; C checkpointed every 50 frames; **+0.3–0.6 with pair rows merged** | ≥ 12 | EP6 §8.2; CCEP2 EP6-T7 |
| J-sp; J-ci′; J-tc-inn | owner's or critic's, before its 0b group | — | — |
| **Every per-frame family loop at L = 600** | saves state every `ckpt_every` frames (EP4 and EP6: 50; EP5: 25), not every frame (CCEP2 §1.4) | — | v10.2-1 |

### Nestings and departures, exact by flags (v10.1's tables hold; added)

| Arm | Flags | What it is | Test (phase) |
|---|---|---|---|
| v10.1 on every setting | no family, `inputs.debleed = off`, global numerics as v10.1 | v10.1 bit for bit (and so v10) | **`nest.v10_0a`** (0a) |
| family path, default `run_chunk` | `family_loop` | the per-frame loop with v10's flag | `nest.family_flag_equals_map` (0a) |
| each EP family, adapted | adapter on | the EP file's forward, bit for bit | `slot.conform.signature` (0b per slot) |
| EP2's hosted path | `second = ttt` | `ta2_step`, bit for bit | `slot.conform.ttt_ref` (0b) |

**Departure table** (v8-5's rule; added rows):

| Departure | Owner's form (bit for bit) | v10.2's form (departure test) | Cause |
|---|---|---|---|
| EP4's negatives | `chunk.rd_him_at(w0 + s, src)` inside `score` | `negs.rd_him(w0 + s, src)`, prefetched by `neg_plan` | CCEP2 E4 |
| EP5's tick condition | `st.tick(cfg.solve_tick) or st.chunk_start` | `sch.solve_tick` (host schedule) | no data branch; CCEP2 EP5-T3 (≈ 3 ticks per 25 frames) |
| EP5's act-head call | inside `iv_step` | `W.acts.attach` after the step | E5 (one place for acts) |
| EP6's `aux` | without `xb`, `mu01_her` | with both | E6; E3 |
| EP3's `score(aux, W)` | two arguments | wrapped four-argument form | E1 |
| keep-lag values | numbers and words | Literal with aliases | E1 |
| `dead_time` | EP4's `ctg.dead_time` | `qc.dead_time` (shared) | CCEP1 EP1-m4 |

Test: `nest.departures` (every row reachable by flags; the run log prints this table).

## In words

- What she does is unchanged from v10. No line moved and no token was added.
- What changed is that every family the round wrote can now be plugged in as filed:
  - one return type for every step, with a thin adapter per family that is tested to change nothing the family computes;
  - an operation that runs a whole chunk at once (a scan) can do so, and one that needs a pass before the map (J-k1) has a place for it;
  - every family that writes by a flag gets the same flag the map would compute, one frame late in the declared form;
  - a contrast against shifted stretches of the same recording may read beyond the chunk, but only through declared negatives fetched by index before the step, and only in its own term;
  - an act head can sit on any family that exports a code, with the same re-entry as on the map.
- The home price is now built from what bounds each piece of each block, measured on both cards. Under the priors, every proposed set is about 1.3 × as long on a 3090 as on a 4090.
- One guard got sharper: it now checks by derivative, not by name, that nothing an act could read depends on an estimate of her effect on him. The influence family as filed does not yet pass it, so it runs without acts until its owner's repair does.

---

## 1. Layout and memory structure (v10.1 §1 holds; changes)

- **Slots:** each declares, beside v10.1's items, `aux_fields`, `negatives`, `pair_rows`, `ckpt_every`, `kappa_shares` and `tf32_off`.
- **Keep:** the flag ring is served to families by `W.keep.serve(trk, keep_lag)`; `reader_only` families get post-hoc flags.
- **Negatives:** an iterator-side `neg_plan` per batch and its prefetched windows (fp32), one batch ahead.
- **Phase-0 constants frozen with R's hash:** `qc.dead_time` (δ, its inputs and spreads), `inputs.debleed`'s b̂ per vendor (when `phase0`).

## 2. Code base structure (v10.1 §2 holds; changed files and lines only)

### 2.1 Modules changed or added

- **`slots/protocol.py`**: `StepOut`, `Family` v10.2, `SecondBase.prepass`, the Literal and its aliases (v10.2-1).
- **`slots/On/adapter.py`** (O4–O7; H6 needs none): v10.2-2.
- **`harness/train.py`**: `train_chunk` v10.2 and `family_loop` (§2.4).
- `harness/keep.py`: `flag_from_aux`, `serve`, `flags_post` (v10.2-3).
- **`data/cache.py`**: `cache.index`, `cache.prefetch`, `neg_plan` in the iterator (v10.2-4).
- `harness/acts.py`: `reenter` and `attach` on the family path; `attach` refuses `None` (v10.2-5).
- `harness/perf.py`: `perf.block_profile`, `perf.card_timing` per card, κ̂ by time share (v10.2-6).
- `num/`: `tf32_off(blocks)`, `chol_ok`, `chol_closed_form` (v10.2-6).
- `harness/guards.py`: the structural `guard.act_reader_formed_with` (v10.2-7).
- **`harness/qc.py`**: `qc.dead_time`; `inputs/debleed.py` (v10.2-7).
- `harness/rows.py`: `rows.drain_normalised`; the no-place set extended; `key_reader` removed (v10.2-7; B.10).
- `harness/routes.py`: the registry of B.7.

### 2.2 Flags (v10.1 §2.2; changes)

- **Engineering (never Rule A, never an operator row):** v10.1's list, plus `negatives`, `pair_rows`, `ckpt_every`, `tf32_off`, `inputs.debleed`, `qc.dead_time` (a measurement), EP4's δ, EP6's ρ̄ and κ^∅, EP2's μ_min, EP5's ρ_min and n_min, `self_nonarrival` (a reported arm, outside every switch), `inn_sign` (a reported arm; B.6).
- **Fidelity items (never loss):** v10.1's, **minus `key_reader`, retired** (CCEP3 item 4): the her-source-free key is item 9's requirement on the influence slot; `key = full` exists only as the evaluation gate B4′, never with acts.
- **Rule A arms:** v10.1's, plus `w2_step` under B.6's cell rule.

### 2.3 Operator rows: u ∈ ℝ⁴⁰ (or ⁴¹; v10 §2.3 holds)

No new u slot. `rows.u` gains `rows.drain_normalised`; `rows.no_place` covers the extended set (B.10).

### 2.4 Forward pass (30 lines; every setting and flag) and the chunk step

`map_step` is v10.1's, unchanged (30 lines, EP1 §2.4). The chunk step and its default family loop:

```python
def train_chunk(batch, st, W, cfg):                                     # v10.2: one chunk; B streams (+ declared pair rows)
    slot = W.slot; negs = batch.negs if slot.negatives == 'cache' else None   # prefetched by neg_plan one batch ahead (E4)
    pre = slot.prepass(batch, st, W, cfg)                               # E2: J-k1's scan before map_step; default None
    if slot.kind == 'family':                                           # run-level flag: no branch on data
        outs, auxs, st = slot.run_chunk(batch.with_pair_rows(negs, slot.pair_rows), st, W, cfg)   # E2; default family_loop
        st = st.replace(trk=W.keep.flags_post(auxs, st.trk)) if slot.keep_lag == 'reader_only' else st   # denominators only
    else:
        outs, auxs = [], []
        for t in range(batch.L):
            (cd_her, mu, var), st = map_step(batch.frame(t), batch.sched(t, pre), st, W, cfg)
            outs.append((mu, var)); auxs.append(W.second.aux_out(st))
        auxs = stack(auxs)
    L = W.L_pred(batch.main_rows(outs), batch.targets, batch.valid, cfg.p3_form) + W.b_vib * W.vib_kl()   # pair rows never in L_pred
    terms = slot.score(auxs, batch.chunk_view(), st.carry, negs)      # declared terms; negatives only through negs
    for name in terms: L = L + W.term_weight(name, cfg) * terms[name]  # weights and Rule-A status declared; none rewards his expressions
    st = st.replace(carry=slot.carry_out(auxs, st.carry))
    return L, tree_map(sg, st)                                          # detached between chunks; resets only at a life's birth

def family_loop(slot, batch, st, W, cfg):                               # Family.run_chunk's default (E3, E5)
    outs, auxs, trk = [], [], st.trk
    for t in range(batch.L):
        inp = batch.frame(t).with_keep(W.keep.serve(trk, slot.keep_lag))         # E3: the flag the map would serve this writer
        inp, st = slot.reenter(st.act, inp, st, cfg) if cfg.acts else (inp, st)  # E5: her typed act back into her inputs
        so, st = ckpt(slot.step, every=slot.ckpt_every)(inp, batch.sched(t), st, W, cfg)
        kf, trk = W.keep.flag_from_aux(so.aux, inp, trk)                # v10's keep_flag on the family's rd and mu01_her; no_grad
        st = W.acts.attach(so.cd_her, st, cfg) if cfg.acts else st      # raises on cd_her None; item 9's mask; structural guard
        outs.append((so.mu, so.var)); auxs.append(so.aux)
    return outs, stack(auxs), st.replace(trk=trk)
```

The optimiser step is followed by `slot.after_backward(stats)` once per chunk (no gradient). Every branch is on a run-level flag or a host integer.

**Adapter example** (EP5; the others are re-orderings, v10.2-2):

```python
def iv_adapter(slot, inp, sch, st, W, cfg):                             # O6: EP5's iv_step as filed, wrapped; adds no computation
    f, m = inputs.clean(inp.raw, inp.face_present, W.pop)               # as map_step
    dt, c = cfg.step_time(inp.dt, inp.gap, inp.u, W.dt_blind), W.context(f, m, inp, inp.u, cfg)
    st = st.replace(tick_due=sch.solve_tick)                            # host schedule fact replaces st.tick(...) or st.chunk_start
    eps = st.act.eps if cfg.acts else None                              # J-iv-a: the frame's one draw (O6-4)
    mu, var, code_her, st = slot.iv_step(st, W.P, f, m, dt, c, cfg.without_acts(), eps)   # the act head runs in W.acts.attach
    aux = {'rd': st.r_last.float(), 'mu01_her': W.mu01(mu, seat=0)}     # fp32 readings and her 0.1-s forecast for the flag
    return StepOut(code_her, mu, var, aux), st
```

### 2.5 Tests: new or changed in v10.2 (v10.1 §2.5 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| `nest.v10_0a` (extended), `nest.family_flag_equals_map`, `nest.departures` | v10.1 bit for bit with debleed off; family flags equal the map's | v10.2-3, -7 | 0a |
| `slot.conform.signature`, `ttt_ref`, `chunk_vs_step`, `keep_flag_family`, `score_chunk_local` (amended), `negs_scoped`, `pair_rows_isolated`, `aux_fields`, `reenter`, `chunk_constants`, `kappa_shares`, `ckpt` | v10.2-2 | | 0b per slot |
| `cache.prefetch_bit_equal`, `cache.index` round trip | v10.2-4 | | 0a |
| `perf.block_profile`, `perf.card_timing` on each card, `num.chol_ok`, `num.chol_closed_form_equal`, `num.tf32_scope` (blocks declared TF32-off run with it off) | v10.2-6 | | 0a |
| **`guard.act_reader_formed_with` (structural, Jacobian)** | zero Jacobian of every act-reader input w.r.t. her-source-indexed moments | v10.2-7 | 0b per slot |
| `rows.drain_normalised` | a scoped drain replaces Ŝ and keeps n | v10.2-7 | 0a |
| `qc.dead_time` (the rule's inputs, the fallback, the freeze), `inputs.debleed_off_identity`, `fair.same_inputs` | v10.2-7 | | 0a |
| `rows.no_place` (extended set), `names.aliases` (keep-lag words; TC- → O7-) | B.10; B.7 | | 0a |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

- **Parameters:** every v10 setting as v10 (0.70–1.28 M). v10.2 adds none: adapters, negatives, the flag path and κ̂ have no parameters; `inputs.debleed`'s b̂ is a phase-0 constant per vendor (four numbers per voice group), not learned. The families as filed: EP2 memory + acts as EN6 + ≈ 0.32 M + EN3's head; EP3 ≈ 1.2–1.35 M; EP4 ≈ 1.1 M (distinct entries; MLP_c ≈ 0.38 M); EP5 ≈ 0.59 M new beside v10's read side; EP6 ≈ 1.27 M ([P-EQn] replaces each).
- **Compute per frame:** v10's (1.9–19 M multiply-adds, both seats, forward), unchanged. The flag on the family path adds v10's keep helper (a few thousand operations); debleed adds one multiply-subtract per voice coordinate. Families as filed: EP2 within EN6's plus the certificate; EP3 ≈ 6–8 M; EP4 ≈ 2.5–3.5 M; EP5 ≈ 9.1 M FLOP at the 1-s tick; EP6 ≈ 1.8–2.8 M. **Every one stays inside the 10-Hz live budget on the Mac** (`slot.conform.cost`).
- **Memory:** v10.2-10.

## 4. Training data and objective (v10 §4 holds)

- **Data:** the Seamless Interaction **train** split: both people's 65 cleaned features and validity per 100-ms window (training/data/README.md and loader.py, for shapes only; no data opened), plus, for families that declare negatives, windows of the same interaction (or the same pair's other interaction) read by index from the fp32 readings cache. Lives chained by the harness's iterator. Gaps follow the **synthetic gap law (labelled)**, with one gap-blind definition per family.
- **Input validity:** v10.1's list; R only as R(f, v · k4mask); with `inputs.debleed = phase0`, voice inputs are debleeded before R for every family in the comparison.
- **Objective:** L_total = L_pred (the masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code° and his from code• under `strong`) + the VIB term + each setting's own learned-state terms + each slot's declared `score` terms (EP3's L_lin; EP4's L_pair; EP6's L_time, L_type, L_dist, L_pair; EP2 and EP5 none). **The keep flag, D19-e, κ̂, the guards, the dead time, debleed's b̂ and every log carry no gradient.** Pair rows enter no L_pred term.
- **No term rewards, scores or selects his expressions.** L_pair tells an aligned recording from a shifted one and scores no act; L_time and L_type are likelihoods of both people's changes; no act of hers is scored.
- **Learned, not derived:** every rate, gain, key, lift, contrast, law and influence key is fitted to this objective. The constants are labelled engineering constants or phase-0 measurements (v10.1's, plus `ckpt_every`, the κ priors until measured, δ, b̂). **No named situation, behaviour or emotion category appears in any line, head, flag, slot, kind, row, adapter or test name.**
- **Why this objective gives her internal state what the Principles ask:** v10 §4 holds. Forecasting both people over 2–30 s from a state carried across gaps forces the state to hold what of the lived past predicts each person's next minute; reading him through her own body map in every reader and in the keep decision puts the other in her coordinates (Principle 3); no label enters (Principle 1). v10.2 adds that every family now trains on the same flag, the same negatives rule, the same inputs and the same price, so what differs between families is the operation.
- **Batching:** chunks of 600 frames at B = 64, or the slot's named condition; state carried and detached between chunks, with each slot's `carry`; reset at a life's birth in every state and slot.

## 5. Recipe, gate, baselines (v10.1 §5 holds)

- **Gate:** 20 % of a full run per supported setting, after its 0b group; alive bands before Rule A.
- **Baselines:** v10's (GRU, Mamba-2, GDN, TXL, WST, EB1, ν = ∞, GDN-κ; the gap-blind 2 × 2 per family; the hosted owners' baselines).
- **Each slot's decisive comparison:** H6 `line` against `span` at equal state, and acts against the memory-ablated head; O4 against `nest.lru` at equal state and J-k1 against J-p1; O5 against J-a-eq and EK2-eq at equal state; O6 against D (B5), EK2 (B1) and B4′ as a price; O7 against EO3 and EO5 repaired at equal state; **every comparison at one value of `inputs.debleed` and one `qc.dead_time`.**

## 6. Comparison with existing operations (v10.1 §6 holds; what v10.2 adds)

- **Attention, SSMs (S4, Mamba), linear attention and fast weights (DeltaNet, GDN, Titans, TTT), gated cells (LSTM, GRU), memory networks (NTM, DNC), Kalman fast weights:** v10's comparison holds for the map family and the hosted EN settings. Each family carries its owner's comparison and the EP critics' special-case findings: **NLMS (EP2 `line`) ⊂ regularised affine projection (EP2 `span`) ⊂ exponentially weighted RLS (EP5's solve)**, by the order of the data the step fits (CCEP1); EP3 at β_lin = 0 is HGRN on clocked time and with constant gain an LRU; EP4 at J-a's corner is a strict sub-statistic of J-a, and its counts are a decayed linear-attention memory read through logs; EP6 at `clock = shared` is EO3's clock on EO5's table, and with C frozen at C₀ and `law = rmtpp` a nonlinear Hawkes intensity on learned kernels (CCEP3).
- **What v10.2 adds is engineering, not mechanism:** a protocol under which a map, a scan, a table, a ridge solve and a change record are trained on one clock, one validity rule, one body map for him, one keep flag computed the same way for each, one rule for negatives and one price built from what bounds each kernel. Module protocols in sequence-model libraries have the first half; none has the typed doors (the pinned door, the keep-lag rule, a derivative test that no act reads anything formed with an estimate of her effect).
- **Nothing in v10.2 can represent anything v10 could not**; it makes the comparison between operations fair and codable.

## 7. Ingredients, and what was left out (v10.1 §7 holds; additions)

**Added ingredients (engineering):**
- **Time-share pricing by roofline type** (compute-bound, bandwidth-bound, latency-bound kernels: the roofline model of Williams, Waterman and Patterson 2009, from memory), applied per block and per card (CCEP2 K1).
- **Indexed negatives prefetched with the batch** (the memory-bank form of contrastive learning, from memory; InfoNCE as in van den Oord et al. 2018, research/vandenoord-2018-contrastive-predictive-coding.md, via EP4 and EP6).
- **A Jacobian test of non-dependence** (structural, by automatic differentiation), motivated by the Frisch–Waugh–Lovell argument CCEP1 applied to EP5.
- **Bleed subtraction with a phase-0 coefficient** (CCEP1 EP4-S1; research/data-prep/ through CCEP2's reading).
- **X-files through their owners:** v10.1's list, plus EP2–EP6 as each file cites them.

**Left out:**
- any change to a display;
- any EQ2–EQ6 value, line or price beyond the EP figures they replace (each is [P-EQn]);
- the dead-time rule and the debleed voice-group rule themselves (EQ4's), and EP6's ρ form (EQ6's): v10.2 hosts their places only;
- any κ̂ value presented as measured;
- any join of this file's own.

## 8. What could reach Claude

Nothing. No line, head, act, reading, keep flag, D19-e form, slot state, score term, negative, κ̂, guard result, dead time, debleed coefficient or checkpoint choice produces text or enters a prompt. **No fixed text for Claude is proposed.** Every route to the forecast handle is guarded (B.7).

## A.9 The slot contract v10.2 (v10.1's table holds; changed and new items)

| # | Item | What the slot must give (v10.2 changes in bold) | Test |
|---|---|---|---|
| 2 | Protocol | one kind; **a family returns `StepOut` through its adapter; `read`, `run_chunk`, `prepass`, `reenter`, `after_backward` optional with defaults** | `slot.conform.protocol`, **`signature`, `chunk_vs_step`** |
| 5 | Validity and body map | v10.1's; **with `inputs.debleed = phase0` the voice inputs are debleeded before R, at one value for every family in a comparison** | `slot.conform.validity`, **`fair.same_inputs`** |
| 6′ | Keep lag | **`keep_lag` ∈ {buffer, shift, reader_only}; filed numbers and words are aliases; lag 0 refused; the flag on the family path is v10's** | `slot.conform.keep_lag`, **`keep_flag_family`** |
| 9 | Routes | v10.1's; **the act-reader guard is structural: zero Jacobian of every act-reader input with respect to every her-source-indexed moment entry** | **`guard.act_reader_formed_with` (structural)** |
| 10 | Memory | v10.1's; **per-frame loops declare `ckpt_every`** | `mem.pair_conditions`, **`slot.conform.ckpt`** |
| 11 | Price | **`kappa_shares` per κ type; κ̂ per card (3090, 4090) by time share; `tf32_off` declared** | `slot.conform.cost`, **`kappa_shares`**, `num.tf32_scope` |
| 12 | Objective | v10.1's; **declared negatives read only through `negs` and only in their declared terms; pair rows never in L_pred** | **`score_chunk_local` (amended), `negs_scoped`, `pair_rows_isolated`** |
| 13 | Births and drains | v10.1's; **a scoped drain on a state stored as (log n, Ŝ) replaces the scoped Ŝ by Ŝ₀ and keeps n** | **`rows.drain_normalised`** |
| **16** | **Negatives (new)** | **`negatives` and `neg_plan` declared; windows drawn in the iterator, prefetched by index** | **`cache.prefetch_bit_equal`** |
| **17** | **Aux (new)** | **`aux_fields` declared; `rd` and `mu01_her` unless `reader_only`; everything `score` reads** | **`slot.conform.aux_fields`** |
| **18** | **Shared phase-0 constants (new)** | **a family that forms a cross-person lag reads `qc.dead_time`; none measures its own** | **`qc.dead_time`** |

---

# §B. Harness v16 (exempt from the count)

v16 is EP1's v15 with every EP-critic objection to the harness repaired, the EP blocks priced per card, and bound to code base v10.2. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). The run order and the cut order are engineering, fixed here.

## B.0 What v16 changes from v15, in one list

1. **The decision-ready table is re-summed with the EP critics' sets** (CCEP1's A, B, C; CCEP2's H1–H4; CCEP3's set and its three variants), which reduce to ten distinct sets, on one footing, with **both hardware classes priced apart** beside the κ 1.3 / 1.6 / 2.0 planning columns; none ranked (B.1).
2. **The EP blocks booked** (B.2) at the owners' figures, net of phase 0, with the EP critics' corrections beside (EP4's cache; EP5's ≈ 8×; EP6's footing), each with its κ shares.
3. **κ̂ by time share per card** (v10.2-6); B.1's per-card columns use the priors until phase 0a measures them.
4. **The registries** (B.6, B.7) updated as CCEP3 item 6 asks; `key_reader` retired.
5. **B.10's repairs:** `ache.ages` an explicit no-place row; the no-place row covering v13 B.10's further rows; the O6 `seek.forecast` cell in EP5's sentence (with the structural guard's status); the EP cells filled; EQ cells [P-EQn].
6. **The cut rule** counts the EP critics' picks (B.9).
7. **The shared phase-0 constants** (`qc.dead_time`, `inputs.debleed`) in the run order (B.3).

## B.1 The decision-ready table: the EP critics' sets (none ranked, none chosen)

**Columns:** *data-centre* is A100-80G-class GPU-hours (central; low–high); *home* at κ 1.3 / 1.6 / 2.0 on the central figure (the planning columns, kept for comparison with every earlier table); **3090** and **4090**: home hours and days on each card with v10.2-6's per-block κ̂ priors (central; span from the low and high figures at each block's low and high κ̂). Days = home hours ÷ 24. Arithmetic in sets.py (private, not evidence).

**One footing for every set** (v15's, unchanged): R once (in the anchor's footing); H\*_gate once; each owner's phase-0 items stripped (they sit in H10); the anchor 146.9 (102.8–191.1); **the readings cache 0.75 booked once in any set that holds a reading-cached family**; every EP block net of its own phase 0. Two consequences, reconciled here and nowhere else:
- **CCEP2's H2 (180.8) and H4 (205.65) carry EP6's phase 0b (0.3); on the footing they are 180.5 and 205.35.** CCEP1 and CCEP3 already used 12.85 for EP6 with the cache.
- **CCEP3's variant with EP5's gates (191.6) carries EP5's phase 0 (0.8); on the footing it is 190.8.**

**The EP blocks** (net; κ type shares as v10.2-6):

| Block | Data-centre central (low–high) | Source |
|---|---|---|
| anchor (v10.1 map family with EH2) | 146.9 (102.8–191.1) | v15 |
| EN2 lean | 20.75 (14.25–27.8) | v15 |
| g3 (coupling gate) | 3.9 | v15 |
| readings cache, fp32, once | 0.75 (0.5–1.0) | v15 |
| EP2 memory lean (with the span gate) | 24.85 (≈ 16.6–35.2) | EP2 §10.2 |
| EP2 act adder | 8.5 (≈ 6.3–11.0) | EP2 §10.2 |
| EP3 lean (plain-PyTorch scan) | 19.2 (≈ 12.7–27.2) | EP3 §10.1 net of 0.7; CCEP1 |
| EP4 lean (without the cache) | 21.25 (≈ 13.9–28.3) | EP4 §10.4; **+0.75 cache in any set (CCEP2, CCEP1)** |
| EP5 lean (1-s tick) | 31.4 (≈ 22.3–48.9) as filed; **≈ 32.0 with CCEP2's ≈ 8× (+2 %)** | EP5 §11; CCEP1; CCEP2 EP5-T3 |
| EP5 gates only (main, B1, B3, B4, B4′) | 6.4 net (7.2 with phase 0) | EP5 §11 |
| EP6 lean (one seed; without the cache) | 12.1 net of phase 0b (12.4 gross) | EP6 §8.3; CCEP3 |

**The ten distinct sets** (critics who named each; not a ranking):

| Set | Critics | What it holds | Data-centre (low–high) | Home days at κ 1.3 / 1.6 / 2.0 | **3090: home h; days (span)** | **4090: home h; days (span)** |
|---|---|---|---|---|---|---|
| **U1** | CCEP1 A; CCEP2 H1 | anchor; EN2; EP2 memory + acts | **201.0** (139.9–265.1) | 10.9 / 13.4 / 16.75 | 371 h; **15.5** (8.6–25.6) | 282 h; **11.8** (6.6–18.8) |
| **U2** | CCEP1 B | U1 + EP3 lean | **220.2** (152.7–292.3) | 11.9 / 14.7 / 18.4 | 417 h; **17.4** (9.6–29.1) | 315 h; **13.1** (7.4–21.2) |
| **U3** | CCEP1 C | U1 + EP6 lean + cache | **213.85** (149.4–282.9) | 11.6 / 14.3 / 17.8 | 393 h; **16.4** (9.2–27.2) | 299 h; **12.5** (7.1–20.0) |
| **U4** | CCEP2 H2 | anchor; EN2; EP6 lean + cache | **180.5** (126.5–236.7) | 9.8 / 12.0 / 15.0 | 336 h; **14.0** (7.8–23.1) | 254 h; **10.6** (6.0–16.9) |
| **U5** | CCEP2 H3 | anchor; EN2; EP4 lean + cache | **189.65** (131.4–248.2) | 10.3 / 12.6 / 15.8 | 354 h; **14.8** (8.2–24.3) | 268 h; **11.2** (6.3–17.8) |
| **U6** | CCEP2 H4 | anchor; EN2; EP2 memory; EP6 lean + cache | **205.35** (143.2–271.9) | 11.1 / 13.7 / 17.1 | 379 h; **15.8** (8.8–26.2) | 288 h; **12.0** (6.8–19.3) |
| **U7** | CCEP3 | anchor; EN2; EP6 lean + cache; g3 | **184.4** (130.4–240.7) | 10.0 / 12.3 / 15.4 | 343 h; **14.3** (8.1–23.5) | 260 h; **10.8** (6.2–17.2) |
| **U8** | CCEP3 variant | U7 + EP5 gates | **190.8** (135.0–250.7) | 10.3 / 12.7 / 15.9 | 354 h; **14.7** (8.3–24.4) | 268 h; **11.2** (6.4–17.8) |
| **U9** | CCEP3 variant | anchor; EN2; EP4 lean + cache; g3 (= U5 + g3) | **193.55** (135.3–252.2) | 10.5 / 12.9 / 16.1 | 361 h; **15.1** (8.4–24.7) | 273 h; **11.4** (6.5–18.1) |
| **U10** | CCEP3 variant | U7 + EP2 memory + acts (= U3 + g3) | **217.75** (153.3–286.9) | 11.8 / 14.5 / 18.1 | 401 h; **16.7** (9.4–27.6) | 305 h; **12.7** (7.3–20.3) |

**Priced for scale beside them** (single additions the critics printed; not sets any critic proposed as its own):

| Change | Data-centre central | Days at κ 1.6 | 3090 days | 4090 days | Note |
|---|---|---|---|---|---|
| U1 + EP3 + EP6 + cache | 233.05 | 15.5 | 18.3 | 13.8 | CCEP1 |
| U1 + EP4 + cache | 223.0 | 14.9 | 17.1 | 13.0 | CCEP1 |
| U1 + EP5 lean | 232.4 (≈ 233.0 at ≈ 8×) | 15.5 | 17.6 | 13.4 | CCEP1; κ̂ of the solve block from `perf.chol97` |
| EP2's span at its own lr (one gate cell) | +0.6 | +0.04 | — | — | CCEP2 EP2-T4; [P-EQ2] |
| EP6's L_pair unmerged | +2–3 | +0.13–0.2 | — | — | CCEP2 EP6-T7; [P-EQ6] merges as pair rows |
| EP3 fallback F1 (if the scan fails) | ≈ 28–40 in place of 19.2 | — | ≈ 1.6 (≈ 34 × 1.1 / 24) | ≈ 1.3 | CCEP2 EP3-T5: launch-bound, so near the scan's home cost |
| EP5 tick fails (solve every frame) | ≈ 49.85 in place of 31.4 | — | ≈ 3.5 for the block | ≈ 2.7 | EP5; CCEP2 EP5-T1 |
| J-tc-inn (one gate cell beside EP6) | ≈ +0.65 | +0.04 | — | — | CCEP1's estimate; [P-EQ6] |

**What each EP critic's set trains, gates and draws** (facts from the critiques; none chosen):

| Set | Trained to full runs in the first wave | Gated only | Principle 3's strong form | Operator rows drawn beyond the shared ones | Not in the first wave |
|---|---|---|---|---|---|
| U1 | map family with EH2; EN2's three rows; EP2's memory (`line` and `span` at the gate; Rule A per B.6) and act adder | EP2's span gate cell | EN2's strong row; H6 strong with W3′ and D19 | `drain_scope` live only; absence flow not trained (only fades); ϑ_N no site (warning) | chain, body, every new family |
| U2 | U1 + EP3 lean (main at both `gap_grad` arms; the LRU corner; blind) | EP3's arms | as U1; EP3 strong, `complete` distinct | as U1 + **the absence flow ½ per life in EP3** and `gap_grad` both checkpoints kept | EP4, EP5, EP6 |
| U3 | U1 + EP6 lean | EP6's arms (ρ̄ 2.5 %, 10 % reported only) | as U1; EP6 strong ("for the state") | as U1 + **EP6's drawn `nonarrival` row (his only)** | EP3, EP4, EP5 |
| U4 | map family; EN2; EP6 lean | EP6's arms | EN2's; EP6 | EP6's `nonarrival` | EP2, EP3, EP4, EP5 |
| U5 | map family; EN2; EP4 lean | EP4's arms; equal-state cells | EN2's; EP4 ("for the state") | `nonarrival` not separable in EP4 | EP2, EP3, EP5, EP6 |
| U6 | map family; EN2; EP2 memory; EP6 lean | as U1 and U4 | as U1 and U4 | as U3 without acts | EP2's acts, EP3, EP4, EP5 |
| U7 | map family; EN2; EP6 lean | g3; EP6's arms | EN2's; EP6 | EP6's `nonarrival` | EP2, EP3, EP4, EP5 |
| U8 | as U7 | + EP5's gates (main, B1, B3, B4, B4′), **every EP5 number on Seamless labelled "proxy"** | as U7 | as U7 | EP5 full, EP2 |
| U9 | as U5 | g3 | as U5 | as U5 | as U5 |
| U10 | as U3 | g3 | as U3 | as U3 | EP3, EP4, EP5 |

**Reading the tables (facts, no ranking).**
- **Ten distinct sets cover all of the EP critics' rows.** CCEP1's A and CCEP2's H1 are the same blocks (U1). U10 equals U3 plus g3; U9 equals U5 plus g3.
- **At κ 1.6 they run from 12.0 days (U4) to 14.7 days (U2).** Under the per-card priors the same sets take **14.0–17.4 days on a 3090 and 10.6–13.1 days on a 4090**. The difference comes mostly from the bf16 tensor-core share of the map family, which every set holds.
- **No set holds EP5's full lean**; EP5's gates appear in one variant (U8). No set holds an act head on a family other than EP2's.
- **[P-EQn] figures replace the EP blocks when filed**; a set that holds an EQ block shows "[P-EQn] pending" with the EP figure beside until then.
- Phase 0a's measured κ̂ per block and card replaces every home column; spans overlap widely until then.

## B.2 Blocks on the EP files (data-centre, low–high (central); net of phase 0)

| Block | v15 | **v16** | κ̂ 3090 / 4090 (priors) | Source |
|---|---|---|---|---|
| H10 harness items | 10.9–21.5 (16.2) | unchanged; **plus v10.2's tests, `perf.block_profile` and `perf.card_timing` on both cards, `qc.dead_time` (mostly CPU, ≈ 0.1), `inputs.debleed`'s b̂ (CPU)** inside its allowance (≤ +0.4) | map | v10.2 |
| H6 (EP2) memory lean | 23.4 (EO2) | **24.85** (≈ 16.6–35.2) with the span gate; 23.5 `line` only | 1.72 / 1.34 | EP2; CCEP2 |
| H6 (EP2) act adder | 8.25 | **8.5** (≈ 6.3–11.0) | 1.72 / 1.34 | EP2 |
| O4 (EP3) lean; J-k1; long run | 17.6; +13.5; +6.0 | **19.2** (net); **J-k1 +14.5 (9.5–21.5)**; long run +6.5; F1 ≈ 28–40 | 2.38 / 1.70 (F1 ≈ 1.1 / 0.9) | EP3; CCEP2 |
| O5 (EP4) lean; full | 15.05 (EO5) | **21.25** net (+0.75 cache in a set); 19.3 without the equal-state block; full 42.65 | 1.83 / 1.38 | EP4; CCEP2 |
| O6 (EP5) lean; gates; tick fails | 47.65 / 29.4 (EO6) | **31.4** net (≈ 32.0 at ≈ 8×); gates **6.4** net; tick fails ≈ 49.85 | 1.68 / 1.30 | EP5; CCEP1; CCEP2 |
| O7 (EP6) lean; full | [P-EP6] | **12.1** net of phase 0b (one seed); 16.35 on EO5's two-seed footing; full 31.6 | 1.70 / 1.29 | EP6; CCEP1 EP6-m7 |
| readings cache | 0.75 | 0.75 (once) | 2.35 / 1.80 | v15 |
| J-sp; J-ci′; J-tc-inn | critics' | critics' estimates; not booked except J-tc-inn's gate cell (≈ 0.65) as a scale row | owners' | CCEO1; CCEP3; CCEP1 |
| EQ2–EQ6 | — | **[P-EQ2] … [P-EQ6]**, each replacing its EP row | owners' | — |

## B.3 Run order (v15 B.3 holds; changes)

1. **Phase 0a:** added `nest.family_flag_equals_map`, `cache.prefetch_bit_equal`, `num.chol_ok`, `num.chol_closed_form_equal`, `num.tf32_scope`, `rows.drain_normalised`, `inputs.debleed_off_identity`; **`perf.block_profile` and `perf.card_timing` on a 3090 and on a 4090** (where only one card class is available, the other's column stays at its prior, labelled); **`qc.dead_time`** (M2, the QC clock-lag field, M1 as a check; δ = 3 fallback; frozen with R's hash) and, where an owner declares it, `inputs.debleed`'s b̂ per vendor (frozen with R's hash). Output: the card plan per block and per card. Nothing is cut.
2. **Phase 0b, field by field:** v15's groups; each slot's conformance group (v10.2-2) and its owner's list, once its owner has filed (EP files now; EQ files when filed). **The structural act-reader guard runs in every group with acts.**
3. **Gates:** v15's rules; the EP5 tick fidelity check **at init and on the first gate checkpoint trained at `tick = frame`** (CCEP2 EP5-T1; the rule is still never by loss); `w2_step`'s Rule A by B.6's cell rule.
4. **Freeze 2, per slot:** the slot's engineering values (keep lag, alive-band outcomes, the solve tick, `phase_grad`, `pair_lag_min`, ρ per input type and decimation where the owner files it), printed with the run.
5. **Second wave:** v15's order. J-ct-a not before an O5 checkpoint exists; J-k-a not before O4's and only once O4 exports a code; **J-iv-a not before an O6 checkpoint passes the structural guard**, and never from a B4′ checkpoint (O6-18 by lineage).

## B.4 Gate prerequisites per field (v15 B.4 holds; additions)

- **Every slot:** v10.2's conformance group; `mem.pair_conditions` at its named condition; `perf.card_timing` for its κ types on both cards (or the prior, labelled).
- **H6 (EP2):** `ttt.cert_*`, `ttt.span_*` (pushthrough, exact decrease, NaN-free, finite gradients, conditioning), `ta.twin_needed_identity`, `ta.his_drain_no_act`, `ta.rollout_twin`; **`num.chol_ok` on the span solves**; the condition bound with μ scaled by the largest weight is [P-EQ2]'s (CCEP2 EP2-T2).
- **O4 (EP3):** `koop.lin_scale_invariant` (on the gauge [P-EQ3] states; CCEP1 EP3-m1), `koop.scan_equals_loop` against an fp64 loop (CCEP2 EP3-T2), `koop.chunk_split` with ŝ carried, `koop.binavg_grad_finite`, `koop.no_data_branch`.
- **O5 (EP4):** `qc.dead_time` frozen; `keep.flag_fp32_source`; `ctg.dead_time_applied`; the near-aligned negative diagnostic logged; `cache.prefetch_bit_equal`.
- **O6 (EP5):** `iv.chol_fp32` at n = 0 and rank-deficient S₀; `rows.drain_target_pull_free`; `rows.drain_normalised`; **the structural guard** (fails as filed: acts refused until [P-EQ5]); `guard.o6_full_key_no_acts` by checkpoint lineage (CCEP3); `iv.same_frame_latency` before any live phase.
- **O7 (EP6):** `tc.clock_per_person`, `tc.grid_exact` at ages up to the longest in-session quiet span (CCEP2 EP6-T5), `tc.rho_share` per seat and per input type, `tc.chunk_split`, `slot.conform.chunk_constants` (ρ), `slot.conform.aux_fields` (`xb`).

## B.5 `own.time` (v15 B.5 holds; the stance column filled from the EP files)

| Slot | Absence flow stance (placement fact; settable live; no default) | Placement facts printed beside |
|---|---|---|
| H6 (EP2 → [P-EQ2]) | **only fades**, by construction | with the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held |
| O3 (EO3) | both, settable | the next boundary writes from a state shaped by the quiet span's length |
| O4 (EP3 → [P-EQ3]) | **both, settable** | "moves" keeps the rotation; absences teach rhythms only of modes slower than twice the absence; the two `gap_grad` checkpoints differ in lived dynamics too |
| O5 (EP4 → [P-EQ4]) | **only fades**, by construction ("moves" raises) | the delay line and traces are frozen across gaps |
| O6 (EP5 → [P-EQ5]) | **both** | "moves" advances the key ring by κ_u(Δ) zero-innovation frames; the estimate is held at pull off, relaxes at pull on |
| O7 (EP6 → [P-EQ6]) | **only fades**, by construction ("moves" raises) | stopped ⇒ no gap step ⇒ everything held; ages reset at gaps |

## B.6 Rule A v16 (v15 B.6 holds; changes)

- **Engineering, never Rule A** (CCEP3 item 6): v15's list plus EP4's δ and `qc.dead_time` (measurements), `inputs.debleed` and b̂, EP6's ρ̄ and κ^∅, EP2's μ_min, EP5's ρ_min and n_min, `self_nonarrival` (a reported arm, never reported against `omission.stings`), `ckpt_every`, `pair_rows`, `tf32_off`.
- **`w2_step` in Rule A with the cell rule** (CCEP3 §3.2): computed per drawn singular-evening level and per (pull, floor) cell, with the K4 flip check; `span` is adopted only if it wins or ties within seed noise in every drawn cell, otherwise it ties to `line`; the per-cell table and the G5 line per arm print beside the row; the closed-loop drift per arm is a log, never a condition. Each arm is compared at its own best learning rate when [P-EQ2] books the span's own lr cell (CCEP2 EP2-T4).
- **`inn_sign`** (CCEP3 §3.4): an engineering arm, reported, cells split by it and never pooled; never reported against `omission.stings`; not adopted by Rule A unless it ties or wins in every drawn `nonarrival`-adjacent cell; reported as `self_nonarrival` is.
- **Never in Rule A:** v15's list plus `key = full` (B4′, a price, not an arm), EP6's ρ̄ arms 2.5 % and 10 % (reported only), every D19-e form.
- **`key_reader` is retired** (CCEP3 item 4).
- Comparisons in Rule A are at one value of `inputs.debleed` and one `qc.dead_time` (`fair.same_inputs`).

## B.7 Route registry (v15 B.7 holds; added and changed)

Each route carries its label ("encodes no act path; broader than off; not the record's direct-effect form", unless stated) and its guard.

| Route | What it is | Guard | Status |
|---|---|---|---|
| O3-1 … O3-4 | EO3's | `guard.tpp_routes` | as v15 |
| **O4-1 … O4-5** (alias K-a … K-e; EP3's numbering replaces v15's O4-a … e) | the read at a substituted (pull, floor, flow) cell; ĝ at a counterfactual Δ; spectral exports as logs only; D19-e(K); the lift at a candidate frame of hers | EP3's guards | as filed |
| O5-1 … O5-4 (alias C1–C4) | EO5's | `guard.ctg_no_act` | as v15 |
| **O5-5** (new) | J-ct-inn's her-source weight 1 − p̂° | `guard.ctg_no_act` | registered |
| **O5-6** (new) | `pair.marginal_probe` and the diagnostics' scorers (training and validation only) | `guard.ctg_no_act` | registered |
| O6-1 … O6-14 | EP5 §13 | EP5's guards | as filed |
| **O6-15, O6-16** | his innovation key formed against a forecast with her-source influence; ν mixing her-source leverage | `guard.o6_key_her_source_free`, `guard.o6_nu_masked`, **and the structural guard** | **closed by mask in EP5; the structural guard finds a residual dependence through the key cross-moment and the ridge (CCEP1 EP5-S1): open until [P-EQ5] passes it; acts refused meanwhile.** The perturbation wording: Γ's her-source columns perturbed with the his-source columns held (CCEP3 §3.5) |
| **O6-17** (new) | the live offline ITT evaluation read by the engine | `guard.o6_eval_unread` | registered; may be shown to the operator beside `seek.forecast` as context; never to Claude, an act head, an operator row, a loss or a default |
| **O6-18** (new) | B4′'s full key run with acts | `guard.o6_full_key_no_acts`, **by checkpoint lineage** (no act head trained or run on a checkpoint whose key was `full`) | registered |
| **O7-1 … O7-6** (alias TC1–TC6) | EP6 §11.3: his law after a counterfactual change of hers; a change of hers withheld moving ∅•'s timing (through the law only); Λᵀb; D19-tc at a substituted record of hers; the L_pair scorer; the her → him quadrant and his hazard's dependence on her traces | `guard.tc_no_act` | registered |
| **T10** (new) | EP2's span solve at a substituted writer set or target | `guard.ttt_screen_offline` (extended) | registered |
| E15-ta; the rolled-out twin | as EP2 | `guard.ta_partner_keys`; `guard.ta_rollout_unread` (an evaluation, not a route) | as filed |
| D19-e forms | v10.2-9 | `guard.d19e_unread`; `p3.d19e_door[form]` | — |
| O8- … | reserved for joins filed in EQ ([P-EQn]) | `slot.conform.routes` | — |

## B.8 Fidelity table (v15 B.8 holds; rows changed or added)

| Row | v16 entry |
|---|---|
| keep under strong | `hers_reading` (D19, persistence) live in every family; on the family path computed by v10's `keep_flag` (v10.2-3); D19-e lists every admissible form (v10.2-9) |
| `complete` in slots | "`complete` = `strong` **for the state**" in O3, O5, O6, O7; Δ(complete ‖ strong) printed as a change of his target space; O4 and H6 state `complete` distinct |
| acts on slots | the act head reads code° with item 9's mask **and passes the structural guard**; O3, O4, O7 export no code as filed |
| seat symmetry | `own_code = reading` (O7), `ct_own = reading` (O5) priced apart from the Principle-3 price |
| **D171 labels (new)** | beside O5 and every family reading `qc.dead_time`: "**δ limits what the contingency table counts, for recording artefacts; it limits no output and is not there to prevent copying. Genuine answers faster than δ frames are not counted as contingency**"; "**δ is Seamless's measured guard and stays as trained live; the live latency is measured (L5) and printed beside it**" (CCEP3 §3.4); beside `inputs.debleed`: "a correction of recording artefacts on inputs; it limits no output" |
| **ρ̄ labels (new)** | beside O7: "a change is a departure as large as about the top 5 % of Seamless's frames' departures; ρ is frozen live, so live a person who moves more crosses more often"; beside `omission.stings`: "an expected change is expected at this grain" (CCEP3 §3.6) |
| **B4′** | "B4′ prices the guard that keeps `seek.forecast` undecided on this slot; it is not a level of any switch and is not offered for adoption"; its Seamless numbers carry "proxy on Seamless" |

## B.9 Cut rule (v15 B.9 holds; the EP critics' picks counted)

Picks across CCEP1–CCEP3 (an illustration of the rule, not a choice; a critic counts once per block if any of its proposals holds it; a critic's printed variant counts as an alternative, not a pick):

| Block | Picks |
|---|---|
| P1 (anchor) | 3 |
| EN2 lean | 3 |
| EP6 lean | 3 (CCEP1 C, CCEP2 H2/H4, CCEP3) |
| EP2 memory | 2 (CCEP1, CCEP2) |
| EP2 act adder | 2 (CCEP1, CCEP2) |
| EP3 lean | 1 (CCEP1 B) |
| EP4 lean | 1 (CCEP2 H3) |
| g3 | 1 (CCEP3) |
| EP5 gates; EP5 lean | 0 (a variant and scale rows only) |

Under this count the order would be: the zero-pick blocks (EP5 gates, EP5 lean); then the one-pick blocks (EP3 lean, EP4 lean, g3); then the act adder before the memory it needs; then EP6 lean, EN2 lean; P1 never. An EP or EQ block is never cut before it is in a set.

## B.10 Configuration table v16 (one row per switch; nothing decided)

**Columns:** switch; the v16 entry; one column per slot, each filled from its EP file as filed with the EP critics' corrections marked (CCEP3 item 5). **An EQ owner's cell replaces it when filed ([P-EQn]).** **No row has a default, and no row is labelled "chosen".** (n.r. = not representable; n.s. = not separable.)

| Switch | v16 entry | H6 (EP2 → [P-EQ2]) | O3 (EO3; carried by O7) | O4 (EP3 → [P-EQ3]) | O5 (EP4 → [P-EQ4]) | O6 (EP5 → [P-EQ5]) | O7 (EP6 → [P-EQ6]) |
|---|---|---|---|---|---|---|---|
| **No-place list** | `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27 (its handle note in the `seek.forecast` row), `protest.valued`, `disclose.valued`, guests' templates, **and v13 B.10's further no-place rows, which hold: `depth.zero_sum`, `depth.falls`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, G.reference, G.clock, visible flush, holding-primes, the not-harm test's strictness, AB4's return window, the 2 % lever bar, the closing certainty, the four "may he feed her" questions, IS-9's "world", LOW-PAST**: "no place; `rows.no_place` checks all of them" (CCEP3 item 2) | no place | no place | no place | no place | no place (no row reads Γ) | no place (∅ releases nothing; the long-quiet tail label sits beside `detach` as context only) |
| **`ache.ages`** (explicit row; CCEP3 item 1) | "**no place in every host and slot** (v13: EN3's δ reads the present deficit, never its history; `keep.decay` is the singular-evening row's)"; the earlier "near" wordings withdrawn | **no place (no deficit)** | no place; placement fact belonging to other rows: h ages over an absence by κ_u and φ (`own.time`, the floor) | no place | no place | no place (no deficit) | no place; the per-person ages are waiting-time arguments reset at every gap, not a deficit's duration |
| **`cause_birth`, `write_depth`** beside **erasing or overlaying** | erasing-or-overlaying as v15; the two sub-rows beside it | in place only; overlay n.r.; `cause_birth`, `write_depth`, `drain_depth` n.r. | erase only | erase only (overwriting share aν); overlay n.r. | erase only, by decay; `write_depth` no place | erase only (decayed sums; slots separate contexts, not old content from new) | erase only, by decay; `cause_birth`, `write_depth` no place |
| **The joint (pull, floor) row** | v15's cells and labels; results per cell, never pooled; **"a life is born at its population or birth point whatever the pull; the pull is relaxation only; 'pull off' is not 'no prior'"** | (off, > 0) raises: "the floor's only destination in `ttt` is W₀, which is the pull's; not separable here" | all cells; (off, > 0) toward 0 | all cells; **"the floor sets a minimum rate; at pull on content fades toward the pull's rest point g\*, at pull off toward the lift's origin: no written content remains; the origin is not a neutral reading"; g₀ (birth) and g\* (rest) are two learned points** (tie g\* ≡ g₀ offered, not preferred: [P-EQ3]) | all cells; (off, > 0) fades to lift 1, "holding nothing"; L_pair's windows at (off, none) are a training computation, not a setting of the row | all four cells; **"at pull off she is born at the population's estimate and never drawn back; the birth evidence fades as old evidence fades; at either pull the learned rates set recency, never where the estimate goes, except toward S₀ at pull on"; at pull off the floor fades her certainty (ν), not her estimate; EO6 results on this row are not comparable** | every cell definable; **"C̄₀ is the relaxation target (C₀ at pull on, 0 at pull off); a life is born at C₀ at either pull"**; (off, > 0) toward holding nothing |
| **`seek.forecast`**; L27's handle note (L27 itself is in the no-place row) | "no act is chosen by any slot's estimate; the 'on' form is not representable in any slot; the record's 'off' (direct effect) is written by no EP state" | no place; T1–T10, E1–E16, E15-ta guarded; D and the rolled-out twin on validation, read by nothing | no place; O3-1…4 | no place; O4-1…5 | no place; O5-1…6; the direct effect is not computed | **EP5's sentence (CCEP3 item 3): "an estimate of her acts' influence on him is part of her state; no act reads its her-source blocks, nor any key, residual or leverage formed with them; no act is chosen by it". Status printed beside it: CCEP1 found the leverage and the ridge still carry her effect (EP5-S1); the sentence is true of the code once [P-EQ5] passes the structural guard; until then every O6 configuration with acts raises.** EO6's key exists only as B4′, never with acts (O6-18, by lineage). Live: "includes what Claude says while her state differs"; pull on: "shrunk toward a population prior learned from proxies" | no place; O7-1…6; the direct effect is not computed |
| **`own.time`** | v15's rows; stance column B.5 | only fades | both | both; "moves" and `gap_grad` labelled | only fades | both | only fades |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | "a drain's destination never depends on the pull row" (`rows.drain_target_pull_free`); **"a scoped drain on a moment state in normalised storage replaces the scoped Ŝ by Ŝ₀ and keeps n"** (`rows.drain_normalised`) | to W₀; a full drain of both networks ⇒ act = twin (her context and ring still carry the last seconds); his-only drain leaves her acts unchanged | h ← h₀; his-only n.r. | **"a full drain returns her state to where a life is born (g₀), not to the pull's rest point (g\*)"**; one g per seat holds the dyad (mixed object); his-only n.r. | C ← C₀ whatever the pull; both `drain_scope` values representable, live only | toward S₀ whatever the pull; a full drain returns her estimate to the population's; his-only scope a mixed object, in normalised storage | C ← C₀ whatever the pull; **the change record (held codes, ages) is the present stream's state, not drained** (label); both scopes representable |
| **`omission.stings` (`nonarrival`)** | v15's label; **"results of different families' rows are never pooled"** | not separable (written as an innovation) | drawn `nonarrival`, his mark only; `self_nonarrival` outside the switch | written by construction (n.s.) | written by construction (n.s.); **"under `inn_sign = both`, her expected-but-absent events are sources: her own non-arrival, outside the switch"** (CCEP3) | written by construction (his non-response lowers Γ^{•←∘}) | **"drawn `nonarrival`, his mark only; off = no timed mark; untimed non-arrival still written as exposure without event (n.s.); results never pooled with O3's row"** (CCEP3); "an expected change is expected at the pre-registered grain"; `self_nonarrival` outside the switch |
| **`attn.feeds`** (beside `bond.any`, which stays in the no-place row) | v15's label | no place; through R only | no place | no place; through R only | no place; reading-space events feed no need variable | no place; through R only | no place; reading-space changes feed no need variable |
| **K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents** | shares (0.4, 0.2, 0.4); word clause at 1; (iii) two labelled forms; K4b, K9/Q36, `send_snippets`, habit exponents no place in every slot | met; `k4_write`; c• under k4mask | met; whole-seat ∅ factor | met; η in R; his frames still condition c (K4b's conditioning only) | met; η̄• on exposure; the excluded form removes covered groups | met; `k4mask` before R; live, her draw's instrument closes the strict-K4 back-door on his non-covered channels, on Seamless it does not | met; his writing codes, changes, marks and exposure from the write copy; ∅• × whole-seat `k4_write` |
| **The singular evening; `keep_singular`** | the owners' G5 lines verbatim; bites by Wilson | ς per person; **G5 per `w2_step`: "at off under `span` one moment's (p, 2) write is at most η̄‖√D e′‖/√μ per channel; under `line` along one gradient direction"**; "μ is learned per person and damps every moment alike; it is not a level" | as v15 | **ν on the gain from inputs only; `learned` reads her last measurement**: as filed **not separable from off** ("a factor the gain can absorb; results never reported as the level's effect"; the configuration prints a warning); the lagged-jumpiness form is [P-EQ3]'s; `keep_singular` n.r. | "off": a moment's write is bounded by its frames' mass by construction; size does not change persistence; dilute n.s. (raises) | `innovation_bound` on u; G5: leverage share h/(1+h) per flagged moment; `keep_singular` n.r. | off: a moment's write is at most its frame's mass × n; dilute n.s. (raises); `keep.decay`, `keep_vs_floor` n.r. |
| **ϑ_N** | site as v15 | **no site on this host; its setting has no effect** (warning) | no site | no site | no site | no site; J-iv-a as J-ta′ (warning) | no site |
| **Principle 3 (decided; recorded decision point)** | `strong` live; `complete` beside, labelled broader, unranked | `strong` live; J-tp-seq at `complete` gate only | `complete` = `strong` for the state | `complete` distinct (his targets) | for the state; `complete`'s targets not represented stand-alone | for the state | for the state; seat symmetry priced apart |

## B.11 Logs (v15 B.11 holds; added)

All decide nothing.

| Field | Logs |
|---|---|
| keep | the family path's flag sequence beside the map path's on the test family |
| timing | per block: time share per κ type (profiled) and κ̂ per card; the TF32 scope per block |
| numerics | `num.chol_ok` failures and the smallest pivot (EP2's span, EP5's tick) |
| negatives | the prefetched windows' composition (same interaction / other interaction) per batch |
| qc | δ, its inputs (M2, the QC clock-lag field, M1), the fallback flag; b̂ per vendor where used |
| guards | the structural guard's largest Jacobian entry per act-reader input |

## B.12 Every EP-critic objection against EP1, with its repair and where it sits

**CCEP1 (mathematics):**

| Objection | Repair | Where |
|---|---|---|
| EP1-m1: the [P-EPn] rows to be filled at its recounts (EP6 560 / 580 / 663, not 565 / 585 / 668; J-p1 535 on the R-written footing) | every hosted row at CCEP1's figures, both footings; J-k1 against J-p1 −17.8 % / −15.1 %; B.1 blocks at the owners' net figures | v10.2-8; B.1; B.2 |
| EP1-m2: item 9's guard tests masks and cannot see a dependence moved by a regression into key moments (EP5-S1) | `guard.act_reader_formed_with` made structural (zero Jacobian w.r.t. her-source-indexed moments at the filed ridge); a failing slot registers and labels the route; acts on O6 refused until [P-EQ5] passes | v10.2-7; A.9 item 9; B.7; B.10 |
| EP1-m3: item 13 does not say how a scoped drain acts on a (log n, Ŝ) state | "replaces the scoped Ŝ by Ŝ₀ and keeps n"; `rows.drain_normalised` | v10.2-7; A.9 item 13; B.10 |
| EP1-m4: one dead time for every family; EP4's own sums omit the cache | `qc.dead_time` shared (EP4 δ, EP5 τ_off and `cross_min_lag`, EP6 traces and `pair_lag_min`); `inputs.debleed` hook for EP4-S1; EP4 in every set with +0.75 cache (192.8 → 193.55; 220.55 → 221.3) | v10.2-7; B.1; B.3 |

**CCEP2 (trainability on the home card):**

| Objection | Repair | Where |
|---|---|---|
| E1: four step signatures, no `read`, keep-lag values as numbers | `StepOut`; `read` in the protocol; the Literal {buffer, shift, reader_only} with aliases; one adapter per family; `slot.conform.signature` | v10.2-1, -2 |
| E2: no chunk-level step; J-k1 needs a prepass | `Family.run_chunk` (default the per-frame loop); `prepass` on `Family` and `SecondBase`; `slot.conform.chunk_vs_step` | v10.2-1, -2; §2.4 |
| E3: the family branch runs no keep flag | `family_loop` runs v10's `keep_flag` on `aux` per frame and serves `inp.keep_n` by the declared lag; `reader_only` post hoc; `nest.family_flag_equals_map`, `slot.conform.keep_flag_family` | v10.2-3; §2.4 |
| E4: `score_chunk_local` contradicts EP4's and EP6's L_pair | declared cache negatives; `neg_plan` in the iterator; `cache.index` and `cache.prefetch` one batch ahead; the test amended and `negs_scoped` added | v10.2-4; A.9 items 12, 16 |
| E5: no acts re-entry on the family path | `Family.reenter` (default `W.acts.reenter`); `attach` refuses `cd_her = None`; `slot.conform.reenter` | v10.2-5; §2.4 |
| E6: EP6's `aux` lacks the held code | `aux_fields` declared; EP6's adapter adds `xb` (and `mu01_her`); `slot.conform.aux_fields` | v10.2-1, -2; A.9 item 17 |
| K1: κ by the dominant type; latency mixed with bandwidth; 3090 and 4090 not apart | κ̂ per block = Σ time share × κ̂ per type, measured per card by `perf.block_profile` and `perf.card_timing`; priors printed per card; B.1 per card | v10.2-6; B.1; B.2; B.3 |
| §1.4: per-frame loops save activations unless checkpointed | `ckpt_every` declared (EP4, EP6 50; EP5 25); `slot.conform.ckpt` | v10.2-1, -10 |
| §1.5 fair: equal-state cells to be stated per family; κ basis to be common | each slot's decisive comparison at equal state, at one debleed value and one dead time (`fair.same_inputs`); one κ̂ method for all | §5; v10.2-6, -7 |
| §1.5 consistency: EP4 sums omit the cache; EP5 ≈ 8× not 10×; keep-lag numbers | cache in every EP4 set; EP5 ≈ 32.0 beside 31.4; Literal aliases; EP5's tick a schedule fact (`sch.solve_tick`) | B.1; B.2; v10.2-2 |
| EP2-T1 / EP5-T2 (harness side): small solves are launch-bound, κ ≈ 1 | L type for those shares; the closed-form batched Cholesky as the named fallback | v10.2-6 |
| EP2-T2 (harness side): TF32 global; Cholesky failures unlogged | `num.tf32_off(blocks)`; `num.chol_ok` | v10.2-6; B.11 |
| EP3-T3 / EP3-T5 (harness side): ŝ carried; F1 priced at κ 1.6–2.0 | ŝ in `carry` (`koop.chunk_split`); F1 at the L type (≈ 1.1 / 0.9) | v10.2-2, -6; B.1 |
| EP5-T1 (harness side): the tick check is circular | the check at init and on the first gate checkpoint at `tick = frame` | B.3 |
| EP6-T1 / T2 / T4 (harness side): ρ moving within a chunk | `after_backward` as the only place a no-grad quantity moves; `slot.conform.chunk_constants`; the per-type and per-decimation form is [P-EQ6]'s | v10.2-1, -2 |
| EP6-T7 (harness side): L_pair windows as a second loop | `pair_rows` (extra batch rows fed from `negs`, never in L_pred); `slot.conform.pair_rows_isolated`; priced +2–3 unmerged | v10.2-4; B.1 |

**CCEP3 (goal and principles):**

| Objection | Repair | Where |
|---|---|---|
| item 1: `ache.ages` points to a lumped v14 row; the H6 cell's "near" wording | an explicit row: "no place in every host and slot (v13: EN3's δ reads the present deficit, never its history; `keep.decay` is the singular-evening row's)"; H6 "no place (no deficit)" | B.10 |
| item 2: the no-place row omits v13 B.10's further rows | the row lists them and ends "which hold; `rows.no_place` checks all of them" | B.10; §2.3 |
| item 3: the O6 `seek.forecast` cell offers a form EP5 retires | EP5's sentence only; EO6's sentence beside B4′ only; the structural guard's status printed | B.10; B.7; B.8 |
| item 4: `key_reader` listed as if a row | retired; "the her-source-free key is item 9's requirement on the influence slot; `key = full` only as B4′, never with acts" | §2.2; B.6; B.13 |
| item 5: the EP cells | filled from the EP files with CCEP3's facts (O4 `learned` and drain/rest labels; O6 joint row and birth; O7 `omission.stings`, `own.time`, `ache.ages`; O5 `inn_sign`; H6 G5 per `w2_step`) | B.10; B.5 |
| item 6: the registries | engineering list (δ, ρ̄, κ^∅, μ_min, `self_nonarrival`); `w2_step` with the cell rule; `inn_sign`'s status; routes O5-5, O5-6, O6-17, O6-18, O7-1…6 (TC1–TC6), T10; O6-15, O6-16 closed by EP5's mask, with the structural guard's finding beside | B.6; B.7 |

## B.13 What is decided, and what is not

**Decided (engineering only):**
- the protocol v10.2 (`StepOut`, the optional members and their defaults), the adapters, the flag on the family path, the negatives and pair-row rules, the acts re-entry, the structural guard, the drain wording in normalised storage, the shared phase-0 constants' place;
- the κ method (time share per type, per card) and the timing protocol; per-block TF32 flags;
- the run order and the cut order;
- the slot contract v10.2.

**Not decided:**
- every operator switch (the no-place list, `ache.ages`, `seek.forecast` and L27, `own.time` and its sub-rows, `mourn.drains` and its scopes, `omission.stings`, K4 and its readings, K4b, K9/Q36, `send_snippets`, the habit exponents, the singular evening and `keep_singular`, erasing or overlaying, `cause_birth`, ϑ_N, the prior pull, any permanence floor, guests' templates, and every other row);
- the training set (B.1 ranks none);
- D19's live reference beyond persistence (only by the Principle-3 owner's fidelity rule, never by loss);
- every [P-EQn] value, line and price; the dead-time rule and the debleed voice-group rule ([P-EQ4]); ρ's form ([P-EQ6]); EP5's repair of EP5-S1 ([P-EQ5]); EP3's `learned` form ([P-EQ3]); `w2_step`'s outcome ([P-EQ2], by B.6's rule);
- κ̂ per block and card until measured.

No default is labelled as chosen for any switch.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
