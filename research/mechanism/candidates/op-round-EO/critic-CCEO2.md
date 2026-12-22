# Critic CCEO2: round EO, trainability and implementability on the home card

Angle (the brief's CCEO2 row): can EO1 be coded directly with every hosted setting, and does it fit a 24 GB card with headroom? Does each new field's operation train stably on Seamless's 100-ms windows, what does it learn across gaps, and what does it cost in both hardware classes? Is EO1's harness part sufficient, fair and consistent with the files as written?

Terms are CCEN2's:
- **Data-centre** = A100-80G-class GPU-hours.
- **Home** = one 24 GB RTX 3090/4090-class card. Home hours = data-centre × κ, with κ = 1.3 / 1.6 / 2.0 (1.6 central) until v10-15's per-block κ̂ replaces it.
- **Days** = home hours ÷ 24.
- **The memory rule** (v10): reserved headroom ≥ 1.8 GiB with a display, ≥ 2.0 headless. Reserved = allocated × 1.15, and allocated(B) = allocated(B₀) × (0.4 + 0.6 B/B₀), until `mem.reserved` measures it.

Every figure here is my arithmetic on the files as written. Private checks are in /tmp/claude-0/CCEO2/ (sets.py for the sums); they are not evidence. No data was opened. I read training/data/README.md, loader.py's docstrings and research/data-prep/ for shapes and recording facts only. Two of those facts matter below:
- the audio is "speaker-bleed denoised", and residual bleed could not be measured with an envelope correlation;
- the A/B clock offset between the two people's streams "could not be measured reliably".

---

## 0. Counts first: each design against its EN parent, or for new fields against the shortest earlier operation of comparable scope

These are the designers' own counts on CCEH1's script. I checked that each file states its convention and that the figures it quotes for earlier lines match the record. I did not re-run the script; CCEO1 re-derives the counts.

| Design | Equations | Tokens (main form) | Compared with | Change |
|---|---|---|---|---|
| EO1 code base v10 (+ harness v14, exempt) | 3 per setting (2 in the chain primary) | 2,954 over 28 blocks | EN1 2,963 | **shorter**, −0.3 % (R-N1 moves g_k = G_k(z₀) to the where-list) |
| EO2 J-ta″ | 3 | 723 (memory alone 385) | CCEN1's J-ta″ 722; EN3's J-ta′ 691; EN6 353 / seq 385 | **longer**: +0.1 % on the join; +4.6 % on J-ta′; memory identical to EN6's (2s) |
| EO3 point process | 3 | weak 435; strong 548 | EK3 268 (shortest of the events line) | **longer**: +62 % displayed; +17 % on EK3's footing (314) |
| EO4 Koopman | 3 | 283 (J-k1 hosted 373) | v9's chain primary 248; EN5 303 | **longer** than the shortest (+14.1 %); shorter than EN5 (−6.6 %) |
| EO5 contingency | 3 | 285 (J-ct1 ≈ 390) | EI3 307 (shortest of the coupling line) | **shorter**, −7.2 % |
| EO6 influence | 3 | 549 (J-iv-a 721) | EK2 with `regressor = inverse` 514 | **longer**, +6.8 % |

- **None is out on length.** Every design is three lines, learned and unnamed.
- **On this angle, tokens are not cost.** The shortest new field (EO5) carries the most hidden compute (its InfoNCE windows, §5). The longest (EO3) is the cheapest to train (§3). EO6's +35 tokens hide 28 Cholesky factorisations per frame (§6).

---

## 1. EO1: code base v10 and harness v14

### Strongest form
- v10 changes one display block, by the counting rule alone. Every other repair is a where-list item, a flag, a log, a label or a test.
- D19 in EN2's form is one helper (`keep_flag`) with no extra R pass. The flag of moment t − 0.1 is computed at t, so the step no longer receives the recorded frame t + 0.1. `keep.flag_lag` pins this bit for bit against v9 at `weak`.
- The v9.1 list is applied with types checked (`names.aliases` compares type and value set).
- One memory scaling rule, the conservative one. A0 + `complete` is named at B = 40 with a display, and `rdag_ckpt` is admitted at B = 48 only by measurement.
- One statistical rule (Wilson on ≥ 5,000 flagged moments) for every "1 % of flagged moments".
- Per-block κ̂.
- A 15-item slot contract with a conformance test per item.

**v10's own settings (map family, EN2–EN6 hosted) can be coded today from EO1 plus EN1.** The 30-line `map_step` and the new `keep_flag` helper are coherent, and every branch is on a run-level flag.

### 1.1 Are CCEN2's 14 items truly reconciled?

Checked item by item against v10-1 to v10-15 and B.12.

| # | CCEN2 item | v10 | Verdict |
|---|---|---|---|
| 1 | D19 source | v10-1: EN2's form; `keep_fc` retired to D19-e; 34″ | reconciled |
| 2 | keep vocabulary | v10-1 a; typed aliases | reconciled |
| 3 | masked LN in EN6 | v10-3; `slot.conform.validity` | reconciled |
| 4 | decode precision and scope | v10-4; κ̂_dec | reconciled |
| 5 | `rdag_jac` | fixed at z₀ | reconciled |
| 6 | body-map flag | aliases; `body_seats = em4` | reconciled |
| 7 | `read_at` | `current` added | reconciled |
| 8 | path numerics | EN5's I1–I14; chunk buckets; `s_pop_init` | reconciled |
| 9 | `ttt` ladder | EN6 §11; Wilson | reconciled. EO2 now moves (2s) to the setting, so v10-7's "ladder as predicted, 25.0" is superseded on H6 (§2) |
| 10–12 | hosted counts | 892 / 741 (732) / 690 / 722 / 624 / 353 / 563 / 385 | reconciled, except J-ta″, which is **723 as EO2 files it** (+1 by R-N1) |
| 13 | the Principle-3 grid | EN2's batching; full grid on every change | reconciled for the code base. **EO3 still writes v9's "covering design per change, full grid per hash"** (§3) |
| 14 | EN4's requests | reset-aware scan; birth bits; probe hook | reconciled |
| — | EN5 R without mask; EN6 plain LN | one R signature; mLN; static scan | reconciled, and all five EO files call R with the mask |
| — | memory rule; A0 + `complete` | conservative rule; B = 40 named | reconciled, more conservatively than CCEN2 asked: under the new rule B = 44 is marginal (1.5–2.0), so B = 40 is right |
| — | per-block κ | v10-15 | reconciled; the block types need two additions (§1.4) |

**So the 14 items are reconciled.** One new obligation is not reconciled with anything, because v10 created it.

**v10's flag timing is new, and no EO file follows it.** v10-1 c moves the flag of moment t − 0.1 to step t and removes the frame t + 0.1 from the step's inputs. As filed:
- **EO2** line 136 writes n for moment t at step t from "R at his recorded t, t + 0.1";
- **EO3** line 24 applies `keep_gain` at the boundary write of step t (and uses EN1's names `keep_ch`, `hers_R`);
- **EO4** and **EO5** call `W.keep.flag(inp.next_f, inp.next_v, …)`, the input v10 removed;
- **EO6** reads only through `keep_flag(keep_stat)`, with late writes.

For late writers (EO2's ring, EO6's bins, v10's writers at ≥ 2 s) the one-frame lag changes nothing. **For immediate writers it changes which write a flag weights:**
- EO3 writes at the boundary frame itself;
- EO5 writes every frame with m_t = ς·n_t, and already takes n "one step late", so its frame-t write is weighted by the flag of moment t − 0.1.

**Repair (no equation):**
- Add slot contract item 6′: an immediate writer declares `keep_lag ∈ {0 forbidden under strong, 1}`.
- With lag 1, the slot either applies the flag to its next write (labelled "keep applies one frame late"), or holds its write one frame in a one-frame buffer (a primitive).
- Test `slot.conform.keep_lag`: under `strong`, no slot quantity at step t depends on his frame at t + 0.1.
- EO2's `ring.append(n = keep_flag(…))` becomes "write n into the ring slot of t − 0.1 from v10's flag ring". The writers fire at ≥ 2 s, so `nest.ta_acts_off` still holds.

### 1.2 Can v10 host the five EO files as filed? The slot contract against EO2–EO6

| Item | EO2 (H6) | EO3 (O3) | EO4 (O4) | EO5 (O5) | EO6 (O6) |
|---|---|---|---|---|---|
| 1 lines | ✓ 723 | ✓ 435 / 548 | ✓ 283; J-k1 373 | ✓ 285; J-ct1 ≈ 390 | ✓ 549; J-iv-a 721 |
| 2 protocol | ✓ `Second` | **✗ stand-alone family; no slot kind** | partial: `family = koop` has no kind; J-k1 is a true `second` | partial: stand-alone `second = ctg` has no map line | **✗ files `second = iv`, but runs no map line; EO1 reserved `hosted = influence`** |
| 3 read | ✓ | ✓ (code° = code•) | ✓ (per-bin Π) | ✓ (code° = code•) | ✓ (χ mask) |
| 4 time | ✓ | ✓ | ✓ (+ `gap_grad` extended, I-K4) | ✓ | ✓ |
| 5 validity, R | ✓ | ✓; P3 test on v9's covering design | ✓ | ✓ | ✓ |
| 6 keep | timing (§1.1) | timing; old names | `inp.next_f` | `inp.next_f`; lag 1 | ✓ |
| 7 off | ✓ | ✓ | ✓ | ✓ | ✓ |
| 8 rows | ✓ | ✓ | ✓ | ✓ | ✓ |
| 9 routes | ✓ T-, E- | ✓ | prefix **K-a…K-e**, not O4- | prefix **C1–C4**, not O5- | ✓ O6-1…14 |
| 10 memory | ✓ ≥ 6.8 | ✓ stand-alone; hosted ✓ | ✓ stand-alone; J-k1 unstated | ✓ stand-alone; J-ct1 unstated | ✓ stand-alone; **hosted fails (§1.3)** |
| 11 price, κ type | ✓ | ✓ | "fused complex scan": **no κ type** | fp64 small: within "fp64 exponential"? | "small dense solve": **no κ type** |
| 12 objective | ✓ | **L_TPP, L_dist, c_ev need a chunk-level hook** | **L_lin needs m_{t+k}: chunk-level** | **L_pair needs extra windows: chunk-level** | ✓ (no new term) |
| 13 births | ✓ | ✓ | ✓ | ✓ | ✓ (no partner reset) |
| 14 comparison | ✓ | ✓ EK3 | ✓ EN5, LRU | ✓ EK2, J-a | ✓ D, EK2 at equal state |
| 15 Claude | ✓ | ✓ | ✓ | ✓ | ✓ |

**Five contract gaps, none changing a line:**

- **C-1. A third slot kind, `family = <name>`.** EO3, EO4 (primary), EO5 (stand-alone) and EO6 (as filed) are stand-alone operations with their own read and no map line. v9 already runs such families (EK3's `ctfamily/`, EN5's path family), but A.9 names only `second` and `hosted`. Under v10's `Second`, `map_step` still calls `W.target.writers`, `W.second.whiten`, `aux_step` and `update_fields`, and the map's line (1) still runs.
  - **Repair:** a `Family` protocol with `step`, `init_state`, `read`, `score`, `u_map`, `ckpt_sizes` and `needs_reading`. It shares `inputs.clean`, R, the flag ring, rows, the context build, D_θ and L_pred, and has its own 30-line step.
  - O3 becomes `family = tpp`; O4 `family = koop` (and J-k1 `second = koop`); O5 `family = ctg` (and J-ct1 `second = ctg`); O6 `family = iv`, with `second = iv` kept as an alias.
  - `slot.conform.protocol` checks that a `second` slot leaves the map's line (1) running, and that a `family` runs none of it.
- **C-2. A chunk-level loss hook.** `map_step` returns (cd_her, μ, σ²) per step. EO3's interval score needs a reverse cumulative minimum over the chunk. EO4's L_lin needs the lift k frames later. EO5's L_pair needs eight extra windows.
  - **Repair:** each slot returns `aux` per step and implements `score(aux_seq, chunk)`. Declared terms are summed into L_total with their declared weights.
  - Extend `slot.conform.objective`: no `score` reads his expressions as a reward, and `score` reads no future frame beyond the chunk.
- **C-3. The hosted export as a Π block.** A.9 says "the host's read takes its export as a Π block". But `map_step` line 24's `cat(Π₀(o), Π₁(ρ²), Π₂(mread), Π_k(kb), hd.c)` has no hosted block. The export reaches Π only through `build_x` and the key.
  - **Repair:** add `W.Ph(W.hosted.export(hs))` inside the `p3.mask_him` concat (the line widens; it is still 30 lines), so that W3′ per target masks it.
- **C-4. `Second` defaults.** `aux_step`, `whiten`, `update_fields` and the slot's own `read` are called by `map_step` but are not in the protocol list.
  - **Repair:** a `SecondBase` with identity defaults, and `read` in the protocol.
- **C-5. Two κ̂ block types.** Add "fused elementwise complex scan" (EO4) and "batched small dense solve" (EO6) to `perf.card_timing`. Neither behaves like the five types listed (§4, §6).

**Smaller items:**
- **Route prefixes:** EO4's K- and EO5's C- become aliases of O4- and O5- in B.7.
- **`R.step2_rms`:** EO2's constant-velocity reference standardises by a new `R.step2_rms`, while v10's D19-e `cv` reuses ŝ^{his}. Repair: one rule, EO2's (the second difference has its own scale), stored with R's hash.
- **c• under K4:** v10's helper counts c• = Σ v• over all 65 channels while his covered groups are zeroed in R. Repair: c• = Σ (v• ⊙ k4mask), or his part is over-weighted under strict K4 phases.
- **`needs_reading`:** `rd` is computed only `if cfg.uses_reading`. EO5 reads R under every form. A slot must be able to declare it.

**Verdict on "can EO1 be coded directly?"**
- **Yes for v10's own settings and for EO2.** EO2 runs as H6 with the §1.1 flag-timing repair.
- **Not yet for EO3–EO6.** Each needs C-1 and C-2, and EO6 needs its kind settled.
- These are harness code, not design. They belong in a v10.1, as v9.1 did.

### 1.3 Memory per hosted pair (my arithmetic under v10's scaling rule; `mem.reserved` replaces every row)

| Pair | Owner's figure | My check | Verdict and repair |
|---|---|---|---|
| H6 J-ta″ stage B (B = 64) | ≥ 6.8 GiB with a display | consistent with EN6's ≥ 7.5 minus the act head and EMA copy | pass |
| J-tp-seq (`complete`, `all_fp32`) | ≥ 7.2 | consistent | pass |
| O3 stand-alone (B = 128) | 9–12 reserved | ≈ 10–12 GiB headroom | pass |
| O3 hosted (`events = channels`, E\*) | EK3's 13–14.6 GB at B = 64 | ≥ 7 | pass |
| O4 stand-alone (B = 64) | ≥ 13.9 | consistent | pass |
| **J-k1** on a C host (B = 48) | not stated | + ≈ 0.9–1.2 GiB (lift activations, gain, per-bin propagation) | passes on every C row except C + acts + `complete` (3.1–3.6 → ≈ 2.0–2.6): name B = 40 there |
| O5 stand-alone (B = 64) | ≥ 12 | consistent | pass |
| **J-ct1** on a C host (B = 48) | not stated | + ≈ 1.2–1.6 GiB (MLP_c activations, L_pair windows, C saves) | C + acts + `complete` fails (≈ 1.5–2.4); name B = 40, or run L_pair only in stand-alone runs (labelled) |
| O6 stand-alone (B = 64, 25-frame chunks) | ≥ 6.9 | consistent (allocated 12–14) | pass |
| **O6 `hosted = influence`** beside C (B = 48) | none | + ≈ 6.7 GiB (checkpointed S 3.1 + in-chunk saves 4.8, scaled by 0.85) | **fails every C row.** Beside S only at B = 32 with 10-frame chunks (+ ≈ 3.5 GiB), labelled batch-differing. Book O6 as `family = iv` (C-1) |

### 1.4 Is the harness sufficient, fair and consistent?
- **Sufficient** for the first wave: phase 0a, freeze 1, the run order and the cut rule need nothing from EO3–EO6.
- **Consistent with the files as written:** not yet, for the gaps in §1.1–§1.2. B.1 also books H6 at 25.0 ("ladder as predicted"). EO2 makes (2s) the setting, removes the first rung, and prices the memory at 23.4 net; S1-type sets fall by 1.6 when EO2 fills H6 (§9).
- **Fair, with one repair:** per-block κ̂ needs C-5's two new types. Without them:
  - EO4's sequential kernel (latency-bound, κ likely ≥ 2 on a home card without a fused kernel);
  - and EO6's batched 97 × 97 Cholesky (throughput unknown on both classes)

  would be priced at a central 1.6 they may not have.

---

## 2. EO2: test-time memory with her acts (J-ta″)

### Strongest form
- EN6's memory with the ordered step as the setting. Variable-projection order removes the joint step's cross term, so the ladder's first rung (and most of CCEN2's +3.8) is gone.
- An exact, sufficient certificate of decrease from quantities the step already forms. The private check confirms its shape: proved safety at ε_a ≤ ½, observed safety above.
- D19 in EN2's form, with the constant-velocity reference beside it and read by nothing.
- EN3's act head reading code°, with its twin read at W₀.
- **Every row has ≥ 6.8 GiB of headroom with a display.** No fp64, no custom `Function`, no fused kernel.

On this angle it is the most implementable piece of the round.

### Trainability
- **Gradient flow** is EN6's, first-order through both blocks of the sweep. The added h′ recompute keeps the graph shallow, and `ttt.jac_norm` ≤ 1.05 stays the alive check.
- **The trust scale on the actual move** has zero gradient where it binds (CCEN2's EN6 objection). The η̄-gradient share at s^p < 1 is logged. Correct.
- **The certificate costs ≈ 0.35 M MACs, under no_grad, off live, 1 step in 10 in full runs.** Fine.
- **Per-person ε^p_a and τ^p** need no extra re-gate: one screening pass (T9) serves both networks on the same checkpoint.

### Objection 1: the twin's read at W₀ is computed on every training step
Line 134 forms `rb0` at W₀ whenever not live, including stage A and every υ ≡ 1 stream. That is ≈ 1.2 M MACs per frame, about 12 % of a training step, for a quantity used only when υ < 1 or for D.
- **Repair (engineering):** `twin_train = needed`. Compute r̆⁰ only on streams with υ < 1 (gather and scatter) and in D's evaluation. Test `ta.twin_needed_identity`: outputs bit-identical to computing it everywhere. This saves ≈ 0.2 data-centre hours on the act adder.

### Objection 2: flag timing (§1.1)
EO2 writes n for moment t at step t using t + 0.1. Under v10 that input no longer exists.
- **Repair:** write n into the ring slot of t − 0.1 from v10's flag ring. The writers fire at ≥ 2 s, so nothing downstream changes (`nest.ta_acts_off` unchanged).

### Objection 3: two definitions of the constant-velocity scale
EO2 introduces `R.step2_rms`; v10's D19-e `cv` reuses ŝ^{his}.
- **Repair:** one rule, EO2's, in R's hash bundle (§1.2).

### Across gaps
- (2s) is the decay alone on a gap step. The act drifts toward its twin at the learned rates ("only fades, by construction").
- Credit for what survives a gap reaches the write side only within the 60-s chunk (≤ 120 s in the long run).
- Correct and labelled.

### Budget (owner's, checked)
| Block | Data-centre central | Note |
|---|---|---|
| Memory lean | 23.4 net (15.8–34.0 gross) | +2.2 on EN6's 21.2: the predicted raise path as one screen plus one re-gate |
| Act adder | 8.25 net | −0.2 with Objection 1's repair |
| On its own (with R and tests) | 34.4 (23.75–47.35) | 2.3 home days at κ 1.6 |

The arithmetic inside each row is correct.

---

## 3. EO3: her state as a learned point process (new field)

### Strongest form
- A gated cell written only at learned boundaries: a change of either person's learned code past a learned tolerance (send-on-delta on a learned code), a presence change, a fired non-arrival mark, or a gap.
- Its read is the closed-form log-normal-mixture survival of each person's next change and a density of its content.
- The interval-censored score is exact on the grid, O(1) per interval, with no reverse decay scan.
- No fp64, ≈ 0.9 M parameters, ≈ 1 M MACs per frame, B = 128.
- **The cheapest new field to train (11.3 data-centre hours lean).**

### Objection 1 (serious for training): the change rate has two absorbing degenerate states, and Rule A pushes toward one of them
- **The surrogate.** The change bit is hard forward with the straight-through surrogate σ((q − 1)/0.1), q = ‖γ ⊙ (e − ē)‖². Its derivative is non-negligible only for q in about [0.6, 1.4].
  - If γ shrinks until q ≪ 1 on almost every frame ("never change"), σ′ ≈ 4.5·10⁻⁵ at q = 0, so no gradient brings changes back. Under `priced`, L_TPP is cut from E and γ, so only L_harness and L_dist could, and they reach γ through the same dead surrogate.
  - If γ grows until q ≫ 1.5 on most frames ("change every frame"), c_ev's penalty Σε̃ is saturated in the same way.
- **The pressure.** L_pred and L_dist both pay for more boundaries: the state is written only at boundaries, and the held code tracks the stream more closely. Only c_ev opposes them. **c_ev is chosen by Rule A on L_pred** among {0.5, 1, 2}, so Rule A will tend to pick the lowest price.
  - The expected drift is toward a high change share. There EO3 is a per-frame gated cell, and L_TPP scores one-frame intervals.
  - That is EO3's "Skip-RNN corner", not a point process.
- **Repair (engineering; no equation):**
  - Initialise γ from one no-gradient pass on the first batch, so the population change share per seat starts at a stated value (5 % per frame; labelled initialisation), as `s_pop_init` does for EN5.
  - An **alive band** on the change share per seat, [0.5 %, 30 %] of present frames, checked at the gate **before** Rule A, as EO5 does for its types. A c_ev level whose run leaves the band is not admissible to Rule A.
  - If every level leaves it, print "on this data EO3's change record degenerates to a per-frame gated cell" beside its results. Nothing is re-drawn.
  - Log the share of frames with σ′ > 10⁻³ (the surrogate's live band) per seat.

### Objection 2: a scale gauge, with E in bf16
- Scaling e by c and γ by 1/c changes nothing (EO3 says so). That is a flat direction. AdamW's weight decay on E then drifts e small and γ large.
- E runs in bf16. With e small, e − ē near the threshold is bf16 rounding noise (8-bit mantissa) amplified by γ. Change decisions at q ≈ 1 then flip on rounding.
- **Repair:**
  - compute E's last linear layer, e − ē and q in fp32 (32 numbers per seat; negligible);
  - fix the gauge with a parametrisation in the where-list: LayerNorm on e (fixed scale), or the geometric mean of γ pinned at 1 with a free global radius;
  - exclude γ from weight decay.

### Objection 3: NaN gradients at s = 0 and loss of precision in log(S_prev − S)
- **At s = 0.** `S(0) = 1` "by a `where` at s = 0". The other branch evaluates log 0 = −∞ inside log_ndtr, and `where` does not stop a NaN gradient from the unused branch.
  - `tpp.s0` tests the finite *value* only.
  - **Repair:** the safe-where pattern (clamp s to ≥ 10⁻⁶ before the log in the unused branch), and extend `tpp.s0` to finite *gradients*.
- **Long quiet spans with a small hazard.** log(S(jΔ − Δ) − S(jΔ)) is a difference of two fp32 logs of magnitude up to tens, whose true difference can be ≈ 10⁻⁵. Relative error then reaches about 10 %.
  - **Repair:** the score tensors are tiny ([B, L, 2]), so compute log S and the interval term in fp64 in the score only. This is not an fp64 kernel, and its cost is nil on either card.

### Objection 4: intervals that cross a chunk boundary lose their end
- The score starts an interval only at a boundary (`start_mask(b)`). The first frames of a chunk before its first boundary belong to an interval that began in the previous chunk. That interval gets a survival term at the old chunk's end, and **its change at the end is never scored.**
- Long quiet intervals are the ones most likely to cross a chunk end, so the loss is length-biased against exactly what EO3 is built to learn: long waits.
- **Repair:** carry the interval's law parameters (2 × 25 numbers) and its start offset across the chunk as detached state, and score the continuation as **left-truncated**: log[S(s_end − Δ) − S(s_end)] − log S(s_start). This is exact, O(1), and needs a test `tpp.chunk_truncation` (one long interval split anywhere gives the same total).

### Objection 5: a 32-dimensional mark density outweighs a scalar time term
- The mark NLL in ℝ³² is of order 32 times a scalar term, so at λ_PP the timing part of L_TPP is a small share of its gradient. No floor on the mark mixture's scales is stated.
- **Repair:** report L_time and L_mark separately. Give the mark a per-dimension normalisation (÷ 32) inside L_TPP, as engineering under the gate rule. Floor the mark scales (softplus + 0.05, as for ς).

### Interface
- Flag timing (§1.1). EO3's boundary write at t needs lag 1, labelled.
- EO3 uses EN1's names (`keep_ch`, `hers_R`) and v9's covering-design Principle-3 schedule. Under v10 these become `keep_stat = hers_reading` and the full batched grid on every change.
- C-1 (`family = tpp`) and C-2 (`score`).

### Across gaps
- The gap step is one fade (or one learned write under "moves"). The held codes ē persist. s resets at the gap boundary.
- Under the synthetic law, only "carry helps" is learnable; `gap_carry = blind` is the right baseline.
- What is genuinely learnable from Seamless is in-session: waiting-time shapes over 0.1 s to tens of seconds, and the history dependence of the tail inside sessions of 160–282 s.
- Beyond that the tail is memoryless at β, as EO3 labels.

### Budget
| Block | Owner | With repairs |
|---|---|---|
| Lean | 11.3 (8.4–15) | **≈ 11.7** (+0.4: γ initialisation, alive-band screening, one possible re-gate at a second c_ev level) |
| All | 48.4 | ≈ 49 |

Home lean ≈ 15 / 19 / 23 h (0.6 / 0.8 / 1.0 days) at κ 1.3 / 1.6 / 2.0. **MLPs run every frame masked by b.** Skipping non-boundary frames saves compute live only; in training the batched masked form is the right one. The owner's cost model is correct.

---

## 4. EO4: her state as coordinates of a learned Koopman lift (new field)

### Strongest form
- A deep lift into 128 complex coordinates, advanced by one diagonal generator over frames, absences and horizons alike.
- An innovations-form observer whose gain reads the previous frame only.
- Exact fixed points in every (pull, floor) cell, boundedness by convexity (P1), and a semigroup gap step (P2).
- fp32 elementwise transfer with no matrix exponential and no routing. 6–8 M MACs per frame, ≥ 13.9 GiB of headroom.
- **This is what CCEN2 asked for in its EO-a slot, and it is the cheapest exact-gap family in the record:** 18.0 data-centre hours lean, against EN5's 50.2 and ≈ 94–117 home hours.

### Objection 1 (serious for training): L_lin's no-gradient denominator does not stop the scale drift
- L_lin = Σ |m_{t+k} − ĝ_t(k)|² / ŝ²_m with ŝ²_m a no-gradient running variance. EO4 argues that "shrinking E leaves the term unchanged". That holds only at equilibrium.
- At every step ŝ²_m is a constant to the optimiser, so ∂L_lin/∂(scale of m) > 0 always. Adam takes steady relative steps toward smaller m, and the running variance chases with its half-life.
- L_pred does not oppose it, because C and W_a can grow to compensate (a gauge). The lift drifts toward small magnitudes, inside a bf16 MLP_ψ, until weight decay on C balances. This is CCC1's CC4-S1(b), slowed rather than removed.
- **Repair (no equation):** use a normaliser that carries gradient.
  - The in-chunk centred variance of m_j over the batch and chunk, with gradient (normalised MSE, exactly scale-invariant); or
  - a where-list parametrisation of E with unit row norms.
  - Either way, test `koop.lin_scale_invariant`: scaling E by 10 changes L_lin by less than 10⁻⁶ relative, *and* its gradient along the scale direction is zero.

### Objection 2: phase gradients across absences are aliased noise
- On an absence step, ∂(ωΔ)/∂ω = Δ. `gap_grad = through` scales this by w = min(1, 60 s/Δ), so its size is bounded (≤ 60 s against 0.1 s per lived frame).
- **Its direction is not.** After a day, the loss as a function of ω has period 2π/Δ ≈ 7·10⁻⁵ rad/s. Under the synthetic gap law the post-gap target does not depend on Δ at all (EO4's own label). So the phase part of `through` feeds ω up to 600 lived frames' worth of noise per absence.
- **Repair:** an engineering sub-flag under both `gap_grad` arms, `phase_grad = wrap_stop`. It stops ω's gradient on an absence step where |ω|Δ > π and lets ρ's pass. It is printed beside the `gap_grad` row as a placement fact and decides neither arm.
- Also parametrise ω below Nyquist, ω = (π/δ)·tanh(·), in the where-list. Above it, ω and ω + 2π/δ are indistinguishable on lived frames but differ on bin averages and absences.

### Objection 3: the sequential kernel, mixed batches, and a data-dependent Python branch
- **The scan is lost when levels are mixed.** P3: only ν = off is an associative scan. `learned` reads g_{t−1}, and `dilute` reads ŝ^e. The harness draws the singular-evening level **per stream**, so nearly every batch mixes levels and must run the sequential path for all streams.
- **The fused kernel is a real implementation item.** EO4 relies on a Triton kernel for a complex recurrence with the w(κ) hook and its backward. Without it, a 600-step Python loop of ≈ 8 elementwise kernels forward and ≈ 16 backward is launch-bound at ≈ 10–15 μs each: ≈ 0.15–0.25 s per chunk. On a home card that is plausibly more than the batched read's compute, so κ_koop would sit above 2.
- **A Python branch on data.** `if inp.absence.any()` (forward line 14) breaks "every branch on a run-level flag" and forces a host sync under compilation.
- **Repair (engineering):**
  - stratify batches by singular-evening level (each batch one level, levels cycled), labelled "paired by seed", so `off` batches use the parallel scan;
  - CUDA-graph the sequential loop as the fallback, and time both in phase 0a (`perf.card_timing`, new block type, C-5);
  - compute the fp64 phase reduction always and select it with `where` (it is 128 fp64 numbers per seat and step, nil on any card).

### Objection 4: NaN gradients in the bin average near λ° = 0
- The closed form (e^{bλ°} − e^{aλ°})/((b − a)λ°) is switched to a series below 10⁻³ by a `where`. As in EO3, the unused branch's division by zero sends NaN into the gradient in the (pull off, floor none, ω → 0) cell.
- **Repair:** a safe denominator in the unused branch. Extend `koop.binavg` to finite gradients in every cell.

### Smaller items
- L_lin at k = 30 s can use only the first half of each 600-frame chunk. That is fine, but label it ("the 30-s term sees chunk starts only").
- `W.keep.flag(inp.next_f, …)` is v10's flag ring at lag 1. EO4 uses it only as the bite denominator, so the lag is harmless.

### Across gaps
- What Seamless trains is the fast modes and "carry helps". Slow decay rates (`koop.rho_L` < 0.05) are set by initialisation, and phases after long absences by ω trained at the raw clock.
- EO4 labels all of this correctly. With Objection 2 repaired, the phase part simply learns nothing across absences, which is what the synthetic law can support.

### Budget
| Block | Owner | With repairs |
|---|---|---|
| Lean | 18.0 (13.1–24.8) | **≈ 18.4** (+0.4: kernel timing and the gradient-normaliser test in phase 0) |
| J-k1 | +13.5 | unchanged |

Home lean ≈ 24 / 29 / 37 h (1.0 / 1.2 / 1.5 days). **If neither the fused kernel nor the stratified scan lands, quote the lean at κ 2.0–2.5** until κ̂_koop exists.

---

## 5. EO5: contingency as the state (new field)

### Strongest form
- A per-lag table of co-occurrence counts of learned soft event types of both people, all read through her body map, kept beside pairwise exposure. It is exact under any mask by construction (chk2's lift 1.002 against 0.608).
- A learned contrast whose corners are the lift and Watson's two indices.
- A content-addressed bilinear read.
- 4,096 fp64 numbers per stream (negligible fp64 even on consumer cards), no inverse, ≥ 12 GiB of headroom.
- **Principle 3 by construction:** nothing raw of him exists in the state.

### Objection 1 (serious for what L_pair learns): InfoNCE with shifted streams can be won without contingency
Three routes, each cheap for the scorer.

- **(a) The shortest lag.** The trace time constants are learned from 0.3 s and have no floor, so α_ℓ → one frame is reachable.
  - The data-prep notes record that the A/B clock offset between the two streams could not be measured reliably, and that residual speaker bleed after Beryl suppression could not be measured either.
  - At a one-frame lag, an aligned pair is told from a 60-s shift by any residual bleed in the voice channels, or by contemporaneous co-movement displaced by a clock offset. Neither is contingency.
  - **Repair:**
    - floor each trace constant at 0.3 s in the where-list;
    - let L_pair's scorer read lags ℓ ≥ 2 only (`pair_lag_min`, engineering);
    - add two diagnostics, both read by nothing: L_pair on face-only against voice-only event types, and a near-aligned negative (his stream shifted by ±1–2 frames). If the near-aligned negative is as easy as the 60-s one, the label "short-lag alignment may reflect clock offset or bleed" prints beside every cross-quadrant result.
- **(b) The other-session negatives.** These differ in marginals (other person, other recording). The scorer reads Λ = Σ ω log C with ω **learned and shared with the read**, so L_pair can move ω toward the base-rate corners and detect "different recording" rather than alignment. That corrupts the contrast the read uses.
  - **Repair:** score L_pair at the fixed lift corner (ω_pair = (1, −1, −1, 1), no gradient to ω from L_pair), or use same-pair negatives only.
- **(c) Shifts longer than the recording.** Shifts of 60–600 s "within the same session" exceed most single interactions (160–282 s on average).
  - **Repair:** draw the shift uniformly in [60 s, length − 30 s] of the same interaction. Where that interval is empty, use the same pair's other interactions, labelled. Log the negatives' composition. No circular shift, because it creates a seam.

### Objection 2: L_pair's windows are likely under-priced
- L_pair runs lines (1)–(2) unchanged, from C₀, on 8 candidates × 300 frames per stream per 600-frame chunk. That is 2,400 extra frame-steps per 600, each with MLP_c (1.1 M MACs) and its backward.
- Per main frame that is ≈ 4.4 M MACs extra, against ≈ 2.5–3.5 M for the main step. The per-run figures (3.0 data-centre hours per full run) do not show this.
- **Correction:** if they omit it, the training blocks (≈ 15 of the 16.0) grow by up to ×2.5 on the per-frame lines. My central estimate is **≈ 24 lean (range 16–31)**.
- **Repair:** in the L_pair windows, evaluate MLP_c every 10 frames and hold the rate head between (a schedule fact inside a training-only pass, labelled). Or use 4 candidates (1 positive, 2 shifted, 1 other). Either returns ≈ 19.

### Objection 3: the readings cache in fp16 breaks D19's precision
- §7.2 caches R's readings in fp16 on disk (≈ 18 GB). D19's his-part is a 0.1-s *difference* of readings. At fp16's ≈ 5·10⁻⁴ relative precision, a step of about 1 % of a reading's magnitude carries ≈ 5 % rounding error.
- The pinned door stays bit-identical (it compares like with like), but the flag is then not EN2's fp32 statistic.
- **Repair:** cache in fp32 (≈ 36 GB, fine on a home disk), or cache fp16 values plus fp32 frame-to-frame deltas. `keep.flag_fp32_source` asserts that the flag reads fp32.

### Smaller items
- `inp.keep_n` one step late (§1.1): label it "keep applies one frame late" under slot item 6′.
- The alive band on type usage must be defined for soft events (mean e over valid frames). State it.
- **Gradient through the logs.** ∂ log(C + γ₀)/∂C = 1/(C + γ₀) is large for rare cells early in a life. γ₀'s floor of 0.1 frame of mass bounds it at 10. That is acceptable with global clipping; log the share of clipped steps in the first chunk of each life.

### Across gaps
- The traces are frozen, and the counts relax toward C₀ at the context-set rate over κ_u(Δ). Under the synthetic law only "carry helps" is learnable.
- What Seamless can train is the in-session lag structure (0.3–10 s) and the alphabet. Prediction 5 (a day's absence) tests only the construction.

### Budget
| Block | Owner | My figure |
|---|---|---|
| Lean | 16.0 (10.7–21.3) | ≈ 24 as filed if L_pair is not in it; **≈ 19 with Objection 2's repair** |
| Full | 36 | ≈ 45 / ≈ 40 |
| Readings cache | 0.75 once | in fp32, the same GPU time |

---

## 6. EO6: the influence state (new field)

### Strongest form
- Keys made only of what the other's past did not predict (live, her act head's draw: a true instrument). Late-written decayed moments per bin and slot. An exact ridge solve per bin and slot, giving local projections (impulse responses) of each person on the other's unpredicted acts.
- The responses' block magnitudes and the leverage enter her code, with her own-source blocks masked from everything she exports or acts from.
- ‖Γ‖ ≤ B_y/(2√ρ) at every setting. Decay is exact under pull off.
- **It is the only design this round that puts a causal estimand's ingredients into her state and still passes the pinned door.**

### Objection 1 (serious, a NaN at birth): the solve is undefined until a bin's first write under pull off
- P = (S^{kk} + ρ_b n I)⁻¹ with n = S^{kk}[0, 0]. Under pull off, S̄₀ = 0, so at a life's birth S = 0 and n = 0. The matrix is 0 and the fp32 Cholesky fails.
- This lasts until each bin's first valid late write: up to τ₇ = 60 s (600 frames, the whole first chunk) for the longest bin, and longer if ω = 0 (one seat invalid).
- With pull on, S₀'s kk block has rank ≤ 64 < 97 (64 pseudo-rows). It is conditioned only by the relative ridge, so a small learned ρ_b makes it near-singular.
- **Repair (where-list, no token):**
  - Γ := 0 and ν := ‖k‖²/ρ_min where n < n_min, via a safe `where`, with the factorised matrix replaced by I in masked entries so no NaN reaches the gradient;
  - floor ρ_b at ρ_min (softplus + floor);
  - log the smallest Cholesky pivot per (b, s).

  Above n_min, Γ's scale invariance under pull off is untouched. Extend `iv.chol_fp32` to n = 0 and to rank-deficient S₀.

### Objection 2: the per-frame solves dominate cost, and their home κ is unknown
- 28 Cholesky factorisations of 97 × 97 per stream per frame ≈ 8.5 M FLOP. At B = 64 that is ≈ 0.55 GFLOP per step, about 1.3 TFLOP per 600-frame chunk once forward, recompute and backward (≈ 2×) are counted.
- Batched potrf and trsm at n = 97 are latency-bound on every card. At an effective 1 TFLOP/s the solves take ≈ 1.3 s per chunk; at 0.2 TFLOP/s, ≈ 6.5 s. That spread is wider than the 7–16 h per full run EO6 books.
- **The κ type "small dense solve" exists nowhere in v10-15 (C-5).**
- **Repair:**
  - `perf.chol97`, a phase-0a micro-benchmark on both classes, before EO6 is priced into any set;
  - an engineering arm `iv.solve_tick` ∈ {frame, 1 s}. P is factorised on the same 1-s tick as ι and held between ticks; Γk uses the current S^{yk} and k with the held P. That is a schedule fact under R-N1, and it divides the solves by 10.
  - The arm is chosen by a fidelity check before any gate (the median relative change of Γk over one tick on validation below 1 %), never by loss. Label: "the solve is at most 1 s stale".
  - With it, my estimate of the lean is ≈ 30 data-centre hours instead of 48.25.

### Objection 3: bin 1's cross blocks are not interpretable as influence
- Bin 1 is one frame. The cross quadrants •←∘ and ∘←• at bin 1 relate each person's reading at t to the other's innovation at t − 1.
- With an unmeasured A/B clock offset and residual bleed (§5 Objection 1a), that is partly contemporaneous co-movement.
- **Repair:** `iv.cross_min_lag` ∈ {1, 2} frames (engineering). Bin 1's cross blocks stay in the forecast and, at 2, are masked from ι. Label beside every bin-1 cross result: "within the unmeasured A/B clock offset; not read as influence". It is reported both ways, never chosen by loss.

### Objection 4: write-side credit for long bins stops at the chunk
- Bin 7's write at t uses k_{t−600}, which always lies in the previous, detached chunk, so W_u, Conv_u and W_β get no gradient from bin-7 writes. Bins with τ_b near the chunk length get little.
- This is the same limit as v9's late writes, not a defect. **Label it**, and log the share of each bin's writes whose key carried gradient.

### Objection 5: the hosting kind
- EO1 reserved `hosted = influence`; EO6 files `second = iv` but runs no map line (§1.2). As `hosted` beside C it does not fit the card (§1.3).
- **Repair:** `family = iv` (C-1), with `second = iv` as an alias. `hosted = influence` is not booked unless a named condition is measured (beside S at B = 32 with 10-frame chunks).

### Across gaps
- λ_b, S₀ and the gate learn how much influence evidence to carry, under the synthetic law (labelled).
- Under pull off, Γ is unchanged by any absence; only the weight of old evidence moves. That is exact and a good property.
- No reset at a partner change, so S mixes partners within a life (EO6 labels it beside `mourn.drains`).

### Budget
| Block | Owner | My figure |
|---|---|---|
| Lean | 48.25 (31.9–73.1); home 77 h at κ 1.6 | as filed, κ unknown (Objection 2); **≈ 30 with `iv.solve_tick = 1 s`** |
| Memory | ≥ 6.9 GiB stand-alone | pass; `hosted` fails beside C |

---

## 7. What each operation learns across gaps, and what Seamless can train

| Design | Gap step | Learnable on Seamless | Set by construction (labelled) |
|---|---|---|---|
| EO2 | decay of W toward W₀ per hidden unit | rates within the 60-s chunk; "carry helps" | the Δt-shape; act fades toward the twin |
| EO3 | one fade (or one learned write under "moves"); held codes persist | in-session waiting-time shapes; history-dependent tail within sessions | tail beyond quiet spans in training; the Δt-shape of r̄ and φ |
| EO4 | one exact spectral step | fast modes; "carry helps" | slow ρ (initialisation); phases after long "moves" absences (with §4 Objection 2, none learned) |
| EO5 | counts relax toward C₀; traces frozen | in-session lag structure 0.3–10 s; the alphabet | the Δt-shape; long-absence lift |
| EO6 | moments decay toward S̄₀ (Γ invariant under pull off) | bin-wise responses within a session | the Δt-shape of λ_b; S₀'s role after absences |

None of the five learns how retention should depend on the gap's length from Seamless. The synthetic law forbids it, and every file says so.

---

## 8. Most promising and boldest (this angle)

- **Most promising: EO2 (J-ta″).** It is the one design of the round that codes against v10 today with only the flag-timing repair, and it has the most headroom of any act route (≥ 6.8 GiB). It needs no fp64 and no custom kernel, and it fixes its step rule before any run with a certificate beside the observed ratio. The act adder (8.25) needs no new host checkpoint.
  - **Runner-up on this angle: EO4.** It is the cheapest exact-gap family, but it depends on a fused kernel, or a stratified scan, and on the L_lin normaliser repair.
- **Boldest: EO6.** It puts an estimate of how each person's unpredicted acts move the other inside her state, with the instrument live and an exact ridge solve per bin and slot. It is also the most expensive and most numerically exposed design of the round (birth NaN; an unknown κ for its solves), and every one of those exposures has a repair that adds no line.

---

## 9. Joins and special cases (each ≤ 3 equations)

| Join or special case | Lines | Tokens (estimate) | Home-card status |
|---|---|---|---|
| **J-ta″** (EO2) | 3 | 723 | ≥ 6.8 GiB; the cheapest act route |
| **J-k1** (EO4 as v10's map address, `second = koop`) | 3 | 373 (owner) | +0.9–1.2 GiB on a C host; B = 40 on C + acts + `complete` |
| **J-ct-iv** (EO5's line (1) with her trace source replaced by her events' innovation against EO5's own expected event p̂ from line (2) of the step before; EO5's offer, written here as a reading) | 3: (1) with e° − sg(p̂°_{t−1}) as source; (2); (3) | ≈ 285 + 25–35 ≈ 315 | EO5's memory and cost. No solve, so it is the cheap route to an innovation-sourced contingency. Labelled a proxy on Seamless. It differs from EO6 by having no ridge solve and no live instrument |
| **J-k-a** (EN3's act head on EO4's read, as J-ta′ on EN6) | 3: (1), (2), (3) + act | ≈ 283 + ≈ 300 ≈ 590 | the act head reads code° of the Koopman read; twin at g₀ (pull on) or at the state decayed to the floor; ≥ 12 GiB |
| J-iv-a (EO6's own) | 3 | 721 | EO6's memory; stage B +0.3 run |
| EO4 at β_lin = 0, constant gain, π = ϖ = 1 ≡ LRU on the lift | — | — | **special case** (`nest.lru`) |
| EO5 at J-a's no-pull, full-validity corner: C a projection of J-a's statistics | — | — | **special case** (one corner only) |
| EO6 at `keys = raw` ≡ EK2's coupling at equal state | — | — | **special case** (B1) |
| EO2 with acts off ≡ EN6's (2s) | — | — | **special case** (`nest.ta_acts_off`) |
| EO3 with `law = rmtpp` | — | — | **special case** (exponential-hazard corner) |
| Refused | — | — | EO3's change record as EO5's alphabet (four assignments: ē is a held state); EO6 hosted in a map (five lines); EO4 inside `ttt` (four) |

---

## 10. The sets, re-summed on the EO files (both columns; none ranked)

**Footing:** v14's. The anchor is 146.9; EN2 lean 20.75. **EO2's memory (23.4 net) replaces EN6's 25.0-as-predicted** where H6 is booked, because EO2 is now H6's owner and its (2s) setting removes the first rung. Arithmetic in /tmp/claude-0/CCEO2/sets.py (private; not evidence).

| Set (not a ranking) | Data-centre central | DC days | Home h at κ 1.3 / 1.6 / 2.0 | **Home days at κ 1.3 / 1.6 / 2.0** |
|---|---|---|---|---|
| S1 as v14 books it (EN6 ladder as predicted) | 192.65 | 8.0 | 250 / 308 / 385 | 10.4 / 12.8 / 16.1 |
| **S1 with EO2's memory in H6** | **191.05** | 8.0 | 248 / 306 / 382 | **10.35 / 12.74 / 15.92** |
| **the same + EO2's act adder** (= EO2 whole) | **199.3** | 8.3 | 259 / 319 / 399 | **10.80 / 13.29 / 16.61** |
| S2 (EK2 coupling in place of H6) | 198.15 | 8.3 | 258 / 317 / 396 | 10.73 / 13.21 / 16.51 |
| S3; S3 without the J-ae′ gate | 221.4; 215.75 | 9.2; 9.0 | 288 / 354 / 443; 280 / 345 / 432 | 11.99 / 14.76 / 18.45; 11.69 / 14.38 / 17.98 |
| 199.3 + EO3 lean (≈ 11.7) | 211.0 | 8.8 | 274 / 338 / 422 | 11.43 / 14.07 / 17.58 |
| 199.3 + EO4 lean (≈ 18.4) | 217.7 | 9.1 | 283 / 348 / 435 | 11.79 / 14.51 / 18.14 |
| 199.3 + EO5 lean (≈ 24 as filed; ≈ 19 repaired) | 223.3; 218.3 | 9.3; 9.1 | 290 / 357 / 447; 284 / 349 / 437 | 12.10 / 14.89 / 18.61; 11.82 / 14.55 / 18.19 |
| 199.3 + EO6 lean (48.25 as filed; ≈ 30 with the tick solve) | 247.55; 229.3 | 10.3; 9.6 | 322 / 396 / 495; 298 / 367 / 459 | 13.41 / 16.50 / 20.63; 12.42 / 15.29 / 19.11 |
| 191.05 + EO4 lean (no acts) | 209.45 | 8.7 | 272 / 335 / 419 | 11.35 / 13.96 / 17.45 |

- **EO2 in H6 lowers S1-type sets by 1.6** and makes the act route an adder of 8.25 on them.
- **Each new field as a gate-and-lean block adds 0.8–3.2 home days at κ 1.6.** EO3 is the cheapest, then EO4, then EO5; EO6 is the most expensive and the most uncertain (its κ).
- The spans are wide until phase 0a's per-block κ̂ (with C-5's two new types) exists.

---

## 11. Designs proposed for training on the home desktop (from all rounds since EA)

These are prices and a proposal, not a decision. The final training set is the operator's, and no set above is ranked.

| # | Design | Data-centre central | Home h at κ 1.3 / 1.6 / 2.0 | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|---|
| 1 | **v10's map family with EH2** (S, C, C/slot; store gated; blind cells; R, H\*_gate, H10, E₃′, events gates, tests): the anchor | 146.9 | 191 / 235 / 294 | 8.0 / 9.8 / 12.2 |
| 2 | **EN2's lean** (weak; strong with W3′ and D19 by persistence; `complete` beside, labelled broader; `all_fp32`) | 20.75 | 27 / 33 / 42 | 1.1 / 1.4 / 1.7 |
| 3 | **EO2 (J-ta″)**: the memory lean on (2s) with the certificate log; the act adder on its checkpoint | 23.4 + 8.25 = 31.65 | 41 / 51 / 63 | 1.7 / 2.1 / 2.6 |

| Totals | Data-centre central | DC days | Home h at κ 1.3 / 1.6 / 2.0 | Home days |
|---|---|---|---|---|
| 1 + 2 + 3 | **199.3** | 8.3 | 259 / 319 / 399 | **10.8 / 13.3 / 16.6** |
| 1 + 2 + 3's memory only | 191.05 | 8.0 | 248 / 306 / 382 | 10.35 / 12.74 / 15.92 |
| 1 + 2 + 3 + EO4 lean as a second-wave gate (priced alternative) | 217.7 | 9.1 | 283 / 348 / 435 | 11.8 / 14.5 / 18.1 |

**Notes on the picks.**
- This replaces CCEN2's EN6 pick with EO2, which contains EN6's memory as its acts-off setting (bit for bit), prices it 1.6 lower, and adds the act route without a new host checkpoint.
- **Not picked for the first wave, each first in line for a second wave once its v10.1 gaps (C-1, C-2) and its repairs are in:**
  - EO4 (≈ 18.4; the cheapest exact-gap family; needs its kernel or the stratified scan);
  - EO3 (≈ 11.7; needs the alive band before Rule A);
  - EO5 (≈ 19 repaired; needs the L_pair guards);
  - EO6 (≈ 30–48; needs the birth repair, `perf.chol97` and the tick-solve arm).

---

## 12. Slots for round EP (a deepening round)

### Six-designer version (if EP starts before 2026-12-23 03:00 KST)

| Slot | Starts from | Task (≤ 3 equations per setting, learned, unnamed; home-card cost stated) |
|---|---|---|
| **EP1** | EO1 | **Code base v10.1 + harness v15:** the slot kinds (`family` beside `second` and `hosted`) and `Family` protocol (C-1); the chunk-level `score` hook (C-2); the hosted Π block (C-3); `SecondBase` defaults (C-4); κ̂ types for the complex scan and the small dense solve (C-5); keep-lag item 6′; `R.step2_rms` in R's bundle; c• under K4; route-prefix aliases; memory per hosted pair (J-k1, J-ct1, O6) measured or named; EO2–EO6 hosted against the contract as filed; sets re-summed with EO2 in H6 |
| **EP2** | EO2 | **J-ta″ final:** keep lag; `twin_train = needed`; one constant-velocity scale; the writer-span solve (`span_gn`) as an arm if it fits ≤ 3 lines; priced as the first-wave act route |
| **EP3** | EO4 | **Koopman final:** a gradient-carrying L_lin normaliser; ω below Nyquist; `phase_grad = wrap_stop`; safe bin average; stratified scan or CUDA-graph loop with timing; J-k1's memory row; J-k-a written out and counted |
| **EP4** | EO5 | **Contingency final:** trace floor and `pair_lag_min`; lift-corner scorer; in-interaction shifts; fp32 readings cache; L_pair priced with its windows; J-ct-iv written out and counted |
| **EP5** | EO6 | **Influence final:** the birth and ridge repair; `iv.solve_tick`; `iv.cross_min_lag`; `family = iv`; `perf.chol97` specified; the lean re-priced |
| **EP6** | EO3 | **Point process final:** γ initialisation and the alive band before Rule A; the fp32 change decision and gauge fix; left-truncated chunk carry; safe-where and fp64 score; L_time and L_mark split |

### Two-designer version (if EP starts after 2026-12-23 03:00 KST: 2 designers, 1 critic)

| Slot | Task |
|---|---|
| **EP-a** | **v10.1 + harness v15 with EO2 consolidated as H6** (C-1 to C-5, keep lag, J-ta″ final as the hosted act route, sets re-summed) |
| **EP-b** | **One new field deepened: EO4 (Koopman) final**, with this critique's four repairs, J-k1's memory row and a stated κ_koop plan. It is the cheapest exact-gap family on the card |

If only one critic runs, the trainability angle should be part of that critic's brief:
- the slot contract's fit to each file as filed;
- memory per hosted pair;
- per-block κ̂;
- each new field's degenerate fixed points (EO3's change rate, EO4's lift scale, EO5's L_pair shortcuts, EO6's empty solve).

These are what is most likely to block a first home run of any new field.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
