# Critic CCEP2, round EP: trainability and implementability on the home card

Critic CCEP2, round EP, 2026-12-22. Angle (brief, CCEP2 row): whether EP1 (code base v10.1, harness v15) can be coded directly with every hosted setting and stand-alone family and fits a 24-GB card with headroom; whether its `Family` protocol, loss hook, keep-flag lag and Π wiring fit EP2–EP6 as filed; whether each EP operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and what it costs in both hardware classes; whether EP1's harness is sufficient, fair and consistent.

**Read for this file:** 00-brief.md; problem-core-operation.md (the operator decision of 2026-12-21, last section); the repository root's brief.md (there is no research/mechanism/brief.md); report.md (summary, Report 140); critic-CCEO1/2/3.md; EP1–EP6 in full; training/data/README.md, training/data/loader.py and research/data-prep/ for shapes and QC field names only. **No data was opened.**

**Terms** (as CCEN2 and CCEO2): *data-centre* = A100-80G GPU-h; *home* = one 24-GB card, home h = data-centre GPU-h × κ (1.3 / 1.6 / 2.0, central 1.6), days = home h ÷ 24. Memory rule: reserved headroom ≥ 1.8 GiB with a display, ≥ 2.0 GiB headless; reserved = allocated × 1.15. Private arithmetic is in /tmp/claude-0/CCEP2/; none of it is evidence. Hardware figures below are vendor spec-sheet numbers from memory and are marked as such; they are not measurements.

---

## 0. Counts and length against the EO parents

| Design | Main count (footing) | EO parent (same footing) | Change |
|---|---|---|---|
| EP1 code base v10.1 / harness v15 | 2,954 tokens of interface text; no operation lines of its own | EO1 2,954 | **same** (0 %) |
| EP2 J-ta″ `line` | 723 | EO2's J-ta″ 723 | **same** (0 %) |
| EP2 J-ta″ `span` (writer-span step) | 792 | 723 | **longer** +69 (+9.5 %) |
| EP2 memory alone | 385 / 454 (R symbolic / written) | EO2 memory 385 / 454 | same |
| EP3 Koopman | 285 / 364 | EO4 283 / 362 | **longer** +2 (+0.7 %) |
| EP3 J-k1 | 375 / 454 | J-k1 373 / 452 | longer +2 |
| EP4 contingency | 285 / 364 | EO5 285 / 364 | **same** (0 %) |
| EP4 J-ct-inn | 372 / 451 | EO5 285 / 364 | longer (+30.5 % / +23.9 %); a join, not the main |
| EP5 influence | 567 written / 488 symbolic | EO6 549 / 470 | **longer** +18 (+3.3 %) |
| EP5 J-iv-a | 740 / 661 | J-iv-a 721 | longer +2.6 % |
| EP6 J-tc (`strong`, R written) | 668 | EO3 strong 538 | **longer** +24.2 % |
| EP6 J-tc (`weak`) | 565 | EO3 weak 435 | **longer** +29.9 % |
| EP6 J-tc (R symbolic) | 585 | EO5 285 (R symbolic) | **longer** +105 % |
| EP6 J-tc (R written) | 668 | EO5 364 (R written) | **longer** +83.5 % |
| EP6 against EO3 + EO5 side by side | 668 / 585 | 823 / 740 (six lines, R once) | **shorter** −18.8 % / −20.9 % |
| EP6 against CCEO3's estimate for J-tc | 565 weak; 668 strong | ≈ 600 | −6 % / +11 % |

Every design is at three equations or fewer. I reproduced the EP6 differences from its own figures; I did not recount tokens (counts are CCEP1's angle).

---

## 1. EP1: code base v10.1, harness v15

### 1.1 Strongest form

EP1 is the first code base in which a stand-alone family is a first-class slot kind (`Family` protocol, `kind = 'family'`), with a chunk-level loss hook (`score(aux_seq, chunk, carry)` + `carry_out`), the buffered keep-flag lag as slot item 6′ (`buffer` exact, `shift` labelled, lag 0 refused), the hosted export Π_h wired into map_step, per-family memory conditions, and κ block types that include a fused complex scan and a batched small solve. It closes CCEO2's C-1, C-2, C-3 and C-5. Its B.1 set sums are correct: I re-summed T1 191.05, T2 199.3, T3 216.9, T4 187.35, T5 195.75, T6 231.55 and their home days; all match.

### 1.2 The `Family` protocol against EP2–EP6 as filed

EP1's protocol:

```python
def step(self, inp, sch, st, W, cfg) -> tuple:   # ((cd_her, mu, var, aux), st)
def score(self, aux_seq, chunk, carry) -> dict
keep_lag: Literal['buffer', 'shift']
```

| Item | EP2 (ttt as `second`) | EP3 (Koopman family; J-k1 `second`) | EP4 (ctg family) | EP5 (iv family) | EP6 (tc family) |
|---|---|---|---|---|---|
| Step signature | SecondBase: fits | `koop_chunk(inp, st, W, cfg, u)` is **chunk-level**, returns `(mu,var), carry, aux`; no per-frame step | `ctg_step(inp, st, W, cfg)` → `(cd[0],mu,var), aux, state` | `iv_step(st, P, f, m, dt, c, cfg, eps)` → `mu, var, code['her'], st` | `tc_step(inp, st, W, cfg)` → `(mu,var), state, aux`; **no cd_her** |
| Score signature | none (no family score) | `score(aux, W)` | `ctg_score(aux_seq, chunk, …)`, reads frames **outside the chunk** (L_pair negatives) | empty | `tc_score(aux_seq, chunk, cfg)`; L_pair windows **outside the chunk**; `l_dist(chunk)` needs the held code, which `aux` does not carry |
| `read` | — | listed; not in protocol | listed; not in protocol | listed; not in protocol | listed (line 3); not in protocol |
| keep lag | written `keep_lag = 1` (late writer) | reader only ("one frame, denominator only") | "1, form next_write" | `keep_lag = 1` | `keep_lag = 1`, buffered |
| keep flag inside the loop | v10's map path: fits | post hoc only | needs v10's `keep_flag` run on its aux each frame | needs it | reads `inp.keep_n`, i.e. the flag of t − 0.1 must be computed from the family's own previous read and injected |
| Prepass | — | J-k1 computes g by one scan **before** map_step | — | P̂ tick at chunk start | — |
| Acts | J-ta″ acts reenter via map_step | — | — | — | — |

**CCEP2-E1 (serious for implementability, not for the designs): the protocol does not yet match any family as filed.** Four families use four different step signatures; none returns EP1's `((cd_her, mu, var, aux), st)` tuple; three name `read`, which the protocol lacks; and the keep-lag values are written as numbers or new words, not as EP1's Literal.
*Repair (no line changes anywhere):* EP1 adds
- `slot.conform.signature`: a thin adapter per family to EP1's tuple, tested on synthetic tensors; families that produce no her code return `cd_her = None`, and the acts path refuses them (`acts` requires a code);
- `read` as an optional protocol member (default: the decoder on Π of the family's code);
- the keep-lag Literal widened to `{'buffer', 'shift', 'reader_only'}`, with "1 (buffered)" an alias of `buffer`, "1, next_write" an alias of `shift`, and `reader_only` for EP3 (it reads the flag only in a denominator, post hoc). Lag 0 stays refused.

**CCEP2-E2: no chunk-level step.** EP3's doubling scan is a chunk operation; forcing it through a per-frame `step` would throw the scan away.
*Repair:* an optional `Family.run_chunk(batch, st, W, cfg) -> (outs, aux_seq, st)`, defaulting to the per-frame loop over `step`. EP3's `koop_chunk` is its `run_chunk`; its `step` is the L = 1 live case. `slot.conform.chunk_vs_step`: `run_chunk` equals the per-frame loop to fp32 tolerance on synthetic tensors. J-k1's prepass becomes `SecondBase.prepass(batch, st)`, default none.

**CCEP2-E3: the family branch of `train_chunk` runs no keep flag.** The map path runs `keep_flag` and `trk.update` inside map_step. The family branch calls `slot.step` and `W.acts.attach` only. EP4, EP5 and EP6 all write with the flag of the moment t − 0.1, which depends on her forecast of that moment (D19, EN2's `hers_reading` against persistence).
*Repair:* in the family branch, per frame, `kf, trk = W.keep.flag_from_aux(aux_t, trk)`, and the flag enters the next step's `inp.keep_n`. This is v10's flag function, called on the family's own forecast; no v10 line changes. EP3's reader-only use stays post hoc.

**CCEP2-E4: `slot.conform.score_chunk_local` contradicts EP4's and EP6's L_pair.** Both draw shifted partners from the same interaction 60 s or more away, or from the same pair's other interaction. As written the test fails both.
*Repair:* amend the test to "no state and no L_pred term depends on a frame beyond the chunk; declared contrastive negatives (`negatives_source = cache`) may", and give the loader indexed access to cached features and readings by (interaction, frame). The test then shuffles only the next chunk's frames that are not declared negatives.

**CCEP2-E5: the family path drops the acts re-entry.** `W.acts.attach(slot.code_her(st))` attaches, but map_step's `W.acts.reenter` (her typed act back into her inputs) has no family counterpart.
*Repair:* `Family.reenter(act, inp)` optional; default: the act enters `inp` as in map_step. No EP family uses acts today, so this is a gap in the harness, not in a design.

**CCEP2-E6: EP6's `aux` lacks the held code.** `l_dist(chunk)` scores f̃ given L ξ̄; ξ̄ is in the state, not in `aux`.
*Repair:* add `xb` (or L ξ̄ and B(0)) to `aux`. One line of code.

### 1.3 κ: what is latency, what is bandwidth

EP1 quotes the fused complex scan at κ 2.0 (1.6 / 2.5) and calls it "latency-bound"; CCEO2 (my predecessor) also tied slow blocks to high κ. That mixes two things. κ is a **ratio** of home to data-centre time:
- a **latency- or launch-bound** block (Python per-frame loops of small kernels, tiny batched solves) runs at roughly the same speed on both cards, so κ ≈ 1 (possibly < 1 on a 4090 with its higher clocks). Latency belongs in the data-centre wall-clock figure, not in κ;
- a **bandwidth-bound** block scales with memory bandwidth: A100-80G ≈ 2.0 TB/s against ≈ 1.0 TB/s (4090) or ≈ 0.94 TB/s (3090), so κ ≈ 2 (spec sheets, from memory);
- a **bf16 tensor-core-bound** block: A100 312 TF against ≈ 165 TF (4090, fp32 accumulate) or ≈ 71 TF (3090), so κ ≈ 1.9 (4090) to ≈ 4.4 (3090) at peak; in practice nearer 1.3–2.5;
- **fp32 non-tensor** elementwise (TF32 off): A100 19.5 TF against ≈ 82 TF (4090) or ≈ 36 TF (3090), so κ can be < 1;
- **fp64**: A100 9.7 TF against ≈ 1.3 TF (4090) or ≈ 0.6 TF (3090), κ ≈ 7–17, but every fp64 block filed in EP is a few thousand numbers per stream per frame and does not show in the total.

**CCEP2-K1.** A doubling scan is bandwidth-bound (EP3's own 8 ms against 12 ms is κ ≈ 1.5), so "latency" is the wrong reason for 2.0; the F1 fallback (a CUDA-graph loop) is the latency-bound one, near 1. And the scan is a small share of EP3's step (≈ 8–12 ms of ≈ 50 ms), so pricing the whole EP3 block at the scan's κ over-prices it.
*Repair:* EP1's phase 0a measures κ̂ per block as Σ over κ types of (time share × κ̂_type), from `perf.card_timing` on both cards where available, not "the dominant type"; and B.1 prints the 3090 and 4090 separately, since bf16-heavy blocks differ by up to ≈ 2× between them. The central κ 1.6 stays as the planning figure until then.

### 1.4 Memory on the home card

EP1's memory table holds for the families as filed (§2–§6 below give each). The one refusal stands: EO6/EP5 hosted beside C (≈ 5.6 GiB over budget at B = 64). One addition: **every stand-alone family that runs a Python per-frame loop at L = 600 saves per-frame activations unless checkpointed.** EP6 checkpoints C every 50 frames; EP4 and EP5 should state the same. `mem.reserved` on the real iterator settles all of them; the estimates below are from shapes.

### 1.5 Harness: sufficient, fair, consistent?

- **Sufficient,** once E1–E6 are added. All are interface items, none changes a v10 line.
- **Fair:** each family is compared at equal state to its parents at gate scale (EP6 does this explicitly; EP4 and EP5 should state equal-state comparison cells as EP4 does: J-a-eq 5,330 against ctg L = 16 at 5,184). Fair across κ only after K1: today a design with a scan is priced on a different κ basis from one with per-frame MLPs.
- **Consistent:** EP4's set sums omit the 0.75 readings cache (its CCEO3 set is 193.55, not 192.8; A + lean is 221.3, not 220.55). EP5's tick saving is ≈ 8× rather than 10× with 25-frame chunks and a tick at every chunk start. EP2 writes `keep_lag = 1` where EP1 has names. These are bookkeeping; the repairs are the corrected figures and the Literal aliases above.

---

## 2. EP2: J-ta″ with acts; the writer-span step

### 2.1 Strongest form

EP2 is v10's map with the test-time-memory second and its typed acts, unchanged at 723 tokens, plus a 69-token `span` setting that replaces the line arm's diagonal step by a writer-span step P = (JᵀJ + μI)⁻¹, implemented by push-through as 65 SPD solves of size J ≤ 14 per person per frame. It has a proved certificate (ε_a ≤ 2), a μ floor, fp32 solves, and is priced as a `second` inside the code base that already exists. It is the design that is closest to code that runs.

### 2.2 Objections, each with a repair

**EP2-T1: the solve count is launch-bound, not FLOP-bound.** At B = 64: 64 × 2 × 65 = 8,320 solves of ≤ 14 × 14 per frame, as one batched `cholesky` + `cholesky_solve` call ([B, 2, 65, 14, 14]). The FLOPs are trivial (≈ 0.3 M per frame per stream); the time is ≈ 2 kernel launches plus a backward of similar shape, ≈ 50–200 μs per frame per call pair on either card (my estimate). Over a 600-frame chunk that is ≈ 0.1–0.4 s, so EP2's +10–30 % (central +20 %) step time is plausible, and its κ is ≈ 1, not 2.5.
*Repair:* price the span block at κ̂ measured (K1), with 1.0 as the sensitivity low end, not only 2.5 high; keep `perf.chol97`. If the batched call ever falls back to a loop over the 65 (some PyTorch versions do for very small n), use the closed-form batched Cholesky written as 14 column steps in plain tensors, which is fused and graph-capturable.

**EP2-T2: the condition bound assumes weights ≤ 1.** EP2's bound cond ≤ 1 + 2688/0.1 takes h ∈ [−1, 1]^192, |W| ≤ 14 and weights ≤ 1. The singular-evening weight ς is a learned gain at "learned" and may exceed 1; then the bound breaks and fp32 Cholesky can fail on the worst frames.
*Repair:* scale μ by the frame's maximum weight (μ = (0.1 + softplus) · max(1, ς_max)), or clamp the weight entering JᵀJ at 1 and carry the rest outside the solve. Either keeps cond ≤ 2.7 × 10⁴, safe in fp32. `num.chol_ok` logs failures (expected 0). TF32 must be off for K′ (EP2 says so; EP1's global TF32 flag should be per block, `num.tf32_off(blocks)`).

**EP2-T3: span memory and stage B.** EP2 states ≥ 7.9 GiB headroom with the span memory, stage B with span ≥ 6.4 GiB. Both pass the 1.8 GiB rule with margin. J-ct-a's stage B is needed even in the lean set (EP2's own note), which adds a stage to every lean run.
*Repair:* none needed for memory; price the J-ct-a stage B inside the lean (EP2 does: adder 7.3 net, 5.9 beside J-ta″).

**EP2-T4: span gate fairness.** The span arm is gated at the line arm's trust constants. That favours the line arm if the span step wants a different step size.
*Repair:* one extra gate cell: span at its own lr from {3·10⁻⁴, 10⁻³} (≈ +0.6 GPU-h); Rule A then compares each arm at its own best lr.

**EP2-T5: J-ct-a's signed source** (EP2's sketch, 555 / 634): a signed source in a count table can drive entries negative. *Repair (EP2's own):* split into [u°]₊ and [u°]₋ columns; no line added.

**Across gaps.** The second's fast weights only fade by the absence clock; the span step changes nothing across a gap, since no write happens there. What it learns across gaps is v10's: the map's slow state and the memory's decay rate, scored on carry only.

**Trains stably on 100-ms windows?** Yes, with T2's μ scaling: the line arm is v10's own; the span step is a preconditioner with a floor.

### 2.3 Price

EP2 on its own 36.1 (home 46.9 / 57.8 / 72.2 h; 1.96 / 2.41 / 3.01 days); memory lean 24.85 net (with span gate +1.35), act adder 8.5 net; line only 34.75. With T1's κ ≈ 1 for the span share, the home figures are upper ends; nothing changes in data-centre GPU-h. T4 adds ≈ 0.6.

---

## 3. EP3: Koopman (complex scan)

### 3.1 Strongest form

EP3 is EO4 with every singular-evening level a gain read from inputs, so line (2) is a scan at every level; a scale-invariant L_lin normaliser with dead modes masked; ω = (π/δ) tanh with the phase-gradient stop; and a doubling scan in plain PyTorch with two fallbacks (F1 CUDA-graph loop, F2 Python loop). It is the only family whose whole state update can run as a parallel scan, so it is the cheapest per frame once the scan works, and the scan is fifteen lines of standard code.

### 3.2 Objections, each with a repair

**EP3-T1: the doubling scan's traffic.** Hillis–Steele does log₂ L passes, each reading and writing A and b: at L = 600 that is 10 passes, ≈ 4 GB forward and ≈ 12 GB with backward (EP3's own figures). It is bandwidth-bound: ≈ 8 ms data-centre, ≈ 12 ms home, of a ≈ 50-ms step. EP3's "κ may lie near 1" contradicts its own ratio (≈ 1.5) and the bandwidth ratio (≈ 2).
*Repair:* (a) price the scan at κ̂ by K1 (≈ 1.5–2 for its ≈ 20 % share, the rest at the step's own κ); (b) use the work-efficient Blelloch form or a chunked scan (scan within 32-frame blocks sequentially in registers via `torch.compile`, then a 19-step scan of block carries), which cuts traffic ≈ 5×; it is still plain PyTorch. Not needed for feasibility, only for price.

**EP3-T2: complex numerics.** Products of A over doubling steps in complex64 are stable when |A| ≤ 1, which EP3's ω and decay parametrisation keep. Gradient through the phase is stopped where |ω|Δc > π. *Repair:* `koop.scan_vs_loop` on synthetic tensors at L = 600 against an fp64 loop, tolerance 1e-5 relative; already implied by E2's `chunk_vs_step`.

**EP3-T3: the running scale ŝ is an EMA under no_grad,** computed by a real scan. Fine for training; at a chunk boundary it must be carried. *Repair:* put ŝ in the carried state and test `chunk_split`.

**EP3-T4: interface.** `koop_chunk` returns no cd_her; J-k1 needs a prepass. *Repair:* E1, E2 (run_chunk, prepass).

**EP3-T5: the fallback price.** F1 (graph loop) f ≈ 1.5–2.2 gives ≈ 28–40 GPU-h; F2 f ≈ 3–5. On the home card F1 is latency-bound and its κ ≈ 1, so F1's **home** cost is close to the scan's home cost even though its data-centre cost is higher. *Repair:* print F1 at κ 1.0–1.3, not 1.6–2.0.

**Across gaps.** The modes decay by the absence clock at their learned rates; phases advance only if the clocked rate is on. What crosses a gap is a set of decayed oscillation amplitudes; its carry is scored.

**Memory:** saved 2.4 GB (0.2 with recompute); headroom ≥ 11.1 GiB (≥ 13.6 with recompute). Passes.

### 3.3 Price

Lean 19.9 (13.4–27.9) at f_scan ∈ [1.0, 1.25]; 18.4 at f = 1. Home 25.9 / 31.8 / 39.8 h (1.08 / 1.33 / 1.66 days). J-k1 adder 14.5 (9.5–21.5): home 18.9 / 23.2 / 29.0 h.

---

## 4. EP4: contingency with a measured dead time

### 4.1 Strongest form

EP4 is EO5 at its filed count with L_pair scored at the lift corner on window-own counts, shifts within the same interaction, a distinct-entry fp64 table (1,296 numbers), proportional pseudo-counts, and a dead time δ measured in phase 0a rather than chosen by loss. Its cost is ≈ 20 k MAC per main frame for the table (≈ 2 % of the step).

### 4.2 Is the phase-0 dead time measurable on Seamless?

EP4 measures δ two ways per vendor (V00–V03): M1, a cross-correlation of 100-Hz voice energy over one-speaker spans at ±300 ms; M2, the centre of the co-movement lift peak at −5…+5 frames. From the shapes and QC documentation I read (no data): loader.py with `native=True` gives 100-Hz voice arrays (`energy_db`), `speech` (VAD ∪ timed words) and `vad`; qc.py records an A/B clock lag per interaction; the data-prep README says "Audio–video lip sync and the A/B clock offset could not be measured reliably", and that voice envelopes correlate weakly (r < 0.4) because the audio is bleed-suppressed and jaws move while listening.

**EP4-T1: M1 will likely return "unmeasured".** Bleed suppression removes exactly the cross-channel leakage M1 correlates. EP4 handles this (it returns "unmeasured" and falls back), but then δ rests on M2 alone, and M2's peak mixes the clock offset with per-file audio–video lags (the README's lip-sync caveat).
*Repair:* (a) treat M2 as the measure and M1 as a check; (b) add qc.py's per-interaction A/B clock-lag field as a third input where its own QC flag says it is valid; (c) keep δ = 2 + ⌈(max|ô| + 2·max ŝ)/0.1 s⌉ with the fallback δ = 3, which errs long. A long δ only drops the shortest lag from L_pair; it cannot create a contingency. All three run on CPU over a stratified sample (≈ 0.1 GPU-h equivalent), frozen with R's hash. The quantity is measurable in the sense that M2 has many frames per vendor; its bias is toward a longer δ, which is the safe side.

### 4.3 Objections, each with a repair

**EP4-T2: L_pair reads frames beyond the chunk** (`chunk.rd_him_at(w0+s, src)`). *Repair:* E4 (declared cache negatives, indexed access). The cache is fp32, ≈ 36 GB on disk; random access by (interaction, frame) from an NVMe drive at 64 × 3 windows per step is ≈ 20–60 MB per step, comfortably under the iterator's budget, but it must be **prefetched** with the batch, not read inside the time loop.

**EP4-T3: keep flag in the family loop.** `ctg_step` returns aux and relies on the harness to run `keep_flag`. *Repair:* E3.

**EP4-T4: set sums omit the cache.** *Repair:* add 0.75 (CCEO3 set 193.55; A + lean 221.3).

**Across gaps.** The table fades toward C₀ (pull on) or nothing (off) by the clocked rate; traces freeze. Learned: the rate's dependence on h, scored on carry only.

**Memory:** the table is tiny; J-ct1 on the C host adds 0.4–0.7 GiB and still passes.

### 4.4 Price

Lean 22.4 (15.05–29.85); net of cache and phase 0, 21.25; without the equal-state cells 19.3; full 42.65. Home 29.1 / 35.8 / 44.8 h (1.21 / 1.49 / 1.87 days).

---

## 5. EP5: influence with a solve tick

### 5.1 Strongest form

EP5 is EO6 with the her-source-free key repaired (χ̄ in r̂), a birth state with a floor, log-n storage, bin-1 cross blocks excluded via the shared dead time, and the P̂ factorisation done once per second ("tick") and at every chunk start, which brings the per-frame cost from 17.5 to 9.1 M FLOP. It is a stand-alone family with ≥ 8.5 GiB headroom at B = 64, L = 600, 25-frame chunks. It is the most ambitious state of the round: a learned estimate of how much each person's moves move the other's, held and updated live.

### 5.2 Objections, each with a repair

**EP5-T1: the tick fidelity check is circular.** "Median relative change of Γk over one tick < 1 % on validation, before any gate, never by loss" needs trained parameters, which exist only after a gate.
*Repair:* measure at init (a necessary check) and again on the first gate checkpoint trained at `tick = frame`; if it fails there, the gate's remaining cells run at `frame` and the price is EP5's own "tick fails" figure (50.65). The rule is still never by loss.

**EP5-T2: the 97 × 97 solve at a tick.** It is a batched dense solve once per 10 frames; latency-bound at B = 64, κ ≈ 1 (K1). Factorisation in fp32 with the birth floor ρ_b ≥ 10⁻³ keeps it well-posed. *Repair:* `num.chol_ok` as in EP2; price at κ̂.

**EP5-T3: the saving is ≈ 8×, not 10×,** with 25-frame chunks (ticks at 0, 10, 20 and every chunk start). *Repair:* restate the price with ≈ 3 ticks per 25 frames; the effect on the total is ≈ +2 %.

**EP5-T4: interface.** `iv_step` has its own signature and an empty score. *Repair:* E1, E3.

**EP5-T5: hosted.** Still refused beside C (≈ 5.6 GiB over); stand-alone passes. *Repair:* none needed; the stand-alone is the filed main.

**Across gaps.** The influence estimates fade toward the birth state by the clocked rate; no solve runs in a gap. Learned: how fast influence is forgotten; carry scored only.

### 5.3 Price

Lean 32.2 (23.1–49.7): home 41.9 / 51.5 / 64.4 h (1.74 / 2.15 / 2.68 days). If the tick fails: 50.65. Gates-only adder 7.2. CCEO2 set (199.3) + EP5 lean = 231.5 (12.5 / 15.4 / 19.3 days).

---

## 6. EP6: timed contingency (J-tc)

### 6.1 Strongest form

EP6 writes CCEO3's J-tc in three lines: EO3's change record with **one clock per person** (CCEO1's serious repair), written into EO5's distinct-entry contingency table, read by EO3's survival law conditioned on EO5's lift. It removes EO3's stuck states and every-frame pull by pinning the pooled change share with a no-gradient running quantile ρ (ρ̄ = 5 %), scores an exact per-frame discrete-time hazard on each person's own clock, and keeps EO5's lift-corner L_pair. It is a stand-alone family with ≈ 1.27 M parameters, ≈ 1.8–2.8 M MAC per frame and ≥ 12 GiB headroom by its estimate. It is shorter than its two parents side by side and the cheapest EP design to train (lean 12.4 net).

### 6.2 The running-quantile pin

**EP6-T1: ρ must be held fixed within a chunk, and its update order stated.** ρ is computed from q = ‖γ̂ ⊙ (ξ − ξ̄)‖², pooled over present frames of both seats and the batch (≈ 64 × 600 × 2 = 76,800 frames per step). If ρ moved inside a chunk, the change bits of early and late frames would be on different scales and `tc.chunk_split` would fail. And q depends on ξ̄, which depends on past changes, which depend on ρ: a fixed point.
*Repair:* (a) ρ is read at chunk start and held; (b) after the backward, the 95th percentile of ‖γ̂ ⊙ (ξ − ξ̄)‖ over the chunk's present frames is taken (`torch.kthvalue` on 76,800 numbers, negligible) and ρ's EMA (half-life 200 steps) moves toward its reciprocal; (c) the fixed point converges because the EMA is slow against one chunk; `tc.rho_share` (within 0.5 points of ρ̄ after warm-up) is the right check and should also log the share per seat and per input type.

**EP6-T2: under `own_code = raw` the pool mixes two code types.** Her raw-type code and his reading-type code have different E weights; one pooled ρ lets the type with larger spread take most of the 5 %.
*Repair:* one ρ per input type, each pinned at ρ̄, still pooled across people. No line changes (ρ is a where-list normaliser). At the main `own_code = reading` both seats share one type and the issue does not arise.

**EP6-T3: the surrogate's live band.** With the hard indicator forward and σ(log q / 0.25) backward, σ′ > 10⁻³ holds for q ∈ ≈ [0.13, 7.9]; EP6's stated band [0.47, 2.1] is the region where σ′ > ≈ 0.19 (my algebra on σ(log q / 0.25)). Either way, pinning the 95th percentile at q = 1 puts a non-vanishing share of frames in the band, so the gradient to E and γ̂ cannot die globally. This is the right repair of CCEO2's EO3-Obj 1. *No objection;* log the live share as EP6 says.

**EP6-T4: ρ is frozen live, so a person who moves more crosses more often.** That is intended (labelled). But at a new decimation k the per-frame distances change and the pinned share no longer means 5 % per 0.1 s. *Repair:* one frozen ρ per decimation level, each set by the same rule in training (k ∈ {1, 2, 3} are all trained).

### 6.3 The fp64 score

**EP6-T5: `.double()` is applied after the subtraction.** In `tc_score`, `d = (law.logS(lawp, s + Dt) - law.logS(lawp, s)).double()` computes both log-survivals in fp32 and casts their difference. At long ages log S is large and negative while d (≈ −λΔ) is small: with log S ≈ −20 and λΔ ≈ 10⁻³, fp32's ≈ 2 × 10⁻⁶ absolute error is ≈ 0.2 % of d; at log S ≈ −50 and λΔ ≈ 10⁻⁵ it is ≈ 50 %. The cast then preserves the error. `log(−expm1(d))` is fine in either precision once d is right.
*Repair:* cast `lawp` and `s` to fp64 **before** `law.logS` (the logsumexp over 8 components and `log_ndtr` both run in fp64 in PyTorch), or compute d in increment form: d = log1p(−[S(s) − S(s + Δ)]/S(s)) with the difference of the mixture CDFs taken component-wise. The fp64 work is [64, 600, 2, 8] × ≈ 30 operations ≈ 18 M FLOP per chunk: ≈ 15–30 μs even at the 3090's ≈ 0.6 TF fp64 (spec sheet, from memory). It does not show in the price. `tc.grid_exact` should test at ages up to the longest in-session quiet span.

**EP6-T6: the non-arrival threshold reads fp32 too.** `law.logS(lawp, s + W.Dt) <= log(0.05)` is a comparison near log 0.05 ≈ −3, where fp32 is ample. *No objection.*

### 6.4 Other objections

**EP6-T7: the L_pair windows are a second sequential loop.** 300-frame windows over 4 candidates run lines (1)–(2) frame by frame. If they run as a separate loop after the main chunk, that is 300 more sequential steps (≈ +50 % of the main loop's launches) at latency-bound speed, not EP6's +5 %.
*Repair:* run the windows **inside the main time loop as extra batch rows** (B′ = B + 4·B_pair, no MLP_c on those rows), fed from the prefetched cache (E4). Then the cost is the rows' share of E and the write, and +5 % holds. If not merged, price +25–50 % on the step, i.e. main 4.0–4.8 instead of 3.2.

**EP6-T8: interface.** `tc_step` returns no cd_her and expects `inp.keep_n`; `tc_score` reads beyond the chunk and lacks ξ̄ in aux. *Repair:* E1, E3, E4, E6.

**EP6-T9: per-frame Python loop at L = 600.** ≈ 40–60 small kernels per frame forward and as many backward, at B = 64: launch-bound, κ ≈ 1–1.3 (K1). EP6's price scales EO5's per-run figure by MACs, which over-states the effect of its smaller MAC count; the two loops have similar kernel counts.
*Repair:* price one full run at EO5's 3.0 rather than 3.2 × MAC ratio, i.e. take 3.2 (2.4–4.4) but read the low end as unlikely below 2.8; or `torch.compile` / CUDA-graph the step (the step is pure and its shapes are static), which reduces launches several-fold. Phase 0a's `perf.card_timing` settles it.

**Memory check.** C per stream is 1,600 fp64 = 12.8 KB; at B = 64 that is 0.82 MB per frame, ≈ 469 MiB over 600 frames if every frame's C were saved; EP6's checkpoint every 50 frames brings that to ≈ 40 MB plus one 50-frame segment at recompute. The estimate ≥ 12 GiB headroom holds; with merged L_pair rows (T7) add ≈ 0.3–0.6 GiB.

**Across gaps.** Ages reset at a gap; the table fades by κ_u and r_min (or toward C₀ with the pull on); traces freeze. Learned: the rate's dependence on h (clocked arms). Per EP6, only the carry is scored; the Δt shape is set by construction (labelled).

**Trains stably on 100-ms windows?** Yes after T1 and T5: ρ removes both absorbing states; the per-frame score is exact; all logs are safe at s = 0; the table is fp64. At ρ̄ = 5 %, each seat changes ≈ 30 times per 60-s chunk, so L_type sees ≈ 3,800 changes per chunk at B = 64: enough signal per step.

### 6.5 Price

Lean 12.4 (9.3–17.1) net of the cache: home 16.1 / 19.8 / 24.8 h (0.67 / 0.83 / 1.03 days); with the cache 13.15 (17.1 / 21.0 / 26.3 h). Full 31.6. I re-summed every row of its §8.3 and its set rows (212.45; 184.4); all match. T7 unmerged would add ≈ 2–3 to the lean.

---

## 7. Gaps table

| Gap | Owner | Repair |
|---|---|---|
| Family signatures differ (E1) | EP1 | `slot.conform.signature` adapters; `read` optional; Literal aliases |
| No chunk-level step (E2) | EP1 | `Family.run_chunk`, `SecondBase.prepass` |
| Family loop runs no keep flag (E3) | EP1 | `W.keep.flag_from_aux` per frame |
| score_chunk_local vs L_pair (E4) | EP1, EP4, EP6 | declared cache negatives; indexed prefetch |
| Acts re-entry on families (E5) | EP1 | `Family.reenter`, default as map_step |
| EP6 aux lacks ξ̄ (E6) | EP6 | add to aux |
| κ by dominant type (K1) | EP1, EP3 | time-share κ̂; 3090 / 4090 split |
| μ bound with ς > 1 (EP2-T2) | EP2 | μ scaled by max weight |
| M1 unmeasured (EP4-T1) | EP4 | M2 main, QC clock lag third, δ = 3 fallback |
| Tick check circular (EP5-T1) | EP5 | at init and first gate checkpoint |
| ρ order and per-type pool (EP6-T1, T2, T4) | EP6 | held per chunk; per input type; per decimation |
| fp64 cast after subtraction (EP6-T5) | EP6 | cast before logS, or increment form |
| L_pair windows as a second loop (EP6-T7) | EP6 | merge as extra batch rows |
| EP4 set sums omit cache | EP4 | +0.75 |

No design is out. Every repair keeps its design at three equations or fewer, learned and unnamed; none adds a displayed line.

---

## 8. Picks

- **Most promising (on this angle): EP2.** It is v10's map plus a `second` the code base already hosts, at an unchanged 723 tokens; its only new numerical block (the writer-span solve) is small, launch-bound, priced and floored, and with T2 its conditioning is bounded. It fits the card with ≥ 6.4 GiB headroom in every stage. It needs none of E1–E4.
- **Boldest: EP5.** A live, learned estimate of mutual influence, updated by a solve on a tick, stand-alone at ≥ 8.5 GiB headroom. Its risk is concentrated in one checkable place (tick fidelity, T1), with a priced fallback.

(EP6 is the cheapest to train and the one whose earlier stuck states are now unreachable by construction; it is named here as a price fact, not ranked.)

---

## 9. Joins (each ≤ 3 equations)

| Join | Lines | Count | Status on this angle | Price adder (data-centre) |
|---|---|---|---|---|
| J-k1 (EP3's modes inside the map) | 3 | 375 / 454 | filed by EP3; needs `prepass` (E2) | +14.5 (9.5–21.5) |
| J-ct-inn (EP4's source ι° = e° ⊙ (1 − sg p̂°)) | 3 | 372 / 451 | filed by EP4; non-negative source, fp64 table | within EP4's full |
| J-tc (EP6 itself) | 3 | 565 / 668 | filed; T1–T9 | 12.4 lean |
| **J-tc-δ**: EP6 with EP4's measured dead time δ as `pair_lag_min` and as the trace floor's lower bound | 3 (a where-list entry) | 668 | proposed here; shares phase 0a's measurement; no line added | ≈ 0 (measurement shared) |
| **J-tc-ι**: EP6's event vector e weighted by (1 − sg λ), the surprise of each change under the law held before the frame (EP4's surprise source on EP6's changes) | 3 (inside line (2)'s where-list) | ≈ 680 (estimate, not counted) | proposed; makes the table count unexpected changes; no extra pass (λ is in aux) | ≈ +0.6 (one gate cell) |
| EP5 hosted beside C | — | — | refused: memory (≈ 5.6 GiB over) | — |
| EP3's scan inside EP6 (modes between changes) | 4 | — | refused: the spectrum and the table are two states (EP6 §9 agrees) | — |
| EP2's span step on EP6's table | — | — | refused: EP6's write is a count outer product, not a regression; no step to precondition | — |

---

## 10. Home-desktop proposals (2–3 designs from all rounds since EA; prices only, not ranked)

Base: the anchor (v10's map family with EH2) 146.9 (102.8–191.1) + EN2 lean 20.75 (14.25–27.8) = 167.65 (9.08 / 11.18 / 13.97 days).

| Set (not a ranking; the final set is the operator's) | Designs | Data-centre GPU-h (central) | Home h at κ 1.3 / 1.6 / 2.0 | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|---|
| H1 | anchor, EN2, **EP2** memory lean 24.85 + acts 8.5 | 201.0 | 261.3 / 321.6 / 402.0 | 10.89 / 13.40 / 16.75 |
| H2 | anchor, EN2, **EP6** lean with cache 13.15 | 180.8 | 235.0 / 289.3 / 361.6 | 9.79 / 12.05 / 15.07 |
| H3 | anchor, EN2, **EP4** lean net 21.25 + cache 0.75 | 189.65 | 246.5 / 303.4 / 379.3 | 10.27 / 12.64 / 15.80 |
| H4 | anchor, EN2, **EP2** memory lean 24.85, **EP6** lean with cache 13.15 | 205.65 | 267.3 / 329.0 / 411.3 | 11.14 / 13.71 / 17.14 |

Adders for anyone composing another set: EP3 lean 19.9 (1.08 / 1.33 / 1.66 days); EP5 lean 32.2 (1.74 / 2.15 / 2.68); EP5 gates only 7.2; EP2 span gate +1.35, its own-lr cell +0.6; EP6 L_pair unmerged +2–3. All home figures are central κ; K1's measured κ̂ replaces them, and for launch-bound families (EP2's span, EP5's tick, EP6's loop, EP3's F1) the low end is the likelier one.

---

## 11. Slots for round EQ (deepening)

**Six designers** (if EQ starts before 2026-12-23 03:00 KST):
1. **EQ1, code base v10.2 / harness v16:** E1–E6 and K1 as code: adapters and conformance tests per family, `run_chunk`, `prepass`, `flag_from_aux`, declared cache negatives with indexed prefetch, `reenter`, per-block κ̂ with a 3090 / 4090 split, per-block TF32 flags; B.1 re-priced.
2. **EQ2, EP2 deepened:** μ scaled by the max weight with its bound restated; the span arm at its own lr; the J-ct-a stage B inside the lean, with the split source.
3. **EQ3, EP6 deepened:** ρ held per chunk, per input type and per decimation; the fp64 score in increment form with its age range; L_pair rows merged into the main loop; J-tc-δ and J-tc-ι written and counted.
4. **EQ4, EP4 deepened:** the dead time as M2 + QC clock lag + M1 check, with the expected "unmeasured" case written out; cache prefetch; corrected set sums.
5. **EQ5, EP5 deepened:** the tick fidelity rule at init and first gate checkpoint; the tick price at ≈ 8×; the solve's conditioning.
6. **EQ6, EP3 deepened:** a chunked or Blelloch scan in plain PyTorch with its traffic and its test against an fp64 loop; F1 priced at κ ≈ 1; ŝ carried.

**Two designers** (if EQ starts after 2026-12-23 03:00 KST; 2 designers, 1 critic):
1. **EQ1, code base v10.2 / harness v16** (as above, including every family's adapter, so that any design can be trained without a further interface round).
2. **EQ2, one family deepened, by the operator's choice among EP2, EP6 and EP5** (or, if none is chosen, the slot carries EP6's T1, T5 and T7 and EP2's T2, which are the repairs that bear on stable training).

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
