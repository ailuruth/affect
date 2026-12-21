# Critic CCEG2, round EG: trainability and implementability

Critic CCEG2, round EG, 2026-12-21. Angle: whether EG1 can be coded directly and whether its hosted settings can; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24-GB GPU, live parity; whether EG6 (harness v6) is sufficient, fair and consistent with EG1–EG5 as they were actually written; the budget and run order for two or three training picks.

**Read:** problem-core-operation.md (both decisions; the 2026-12-21 section in full); op-round-EG/00-brief.md (its Critique section followed as written); EG1–EG6 in full or in every section that bears on code, shapes, memory, budget, tests and rules; op-round-EF/critic-CCEF2.md in full, and EF1–EF6 and CCEF1/CCEF3 where the EG files cite them; report.md (the summary and Report 131).

**No data was opened. Nothing was trained, simulated or run. I made no private checks.** Every memory, time and multiply-add figure below is my arithmetic from the shapes and per-epoch figures the files state. These figures are estimates, not measurements, and not evidence.

---

## 0. Equation count first

| Design | Parent | Count as written | Longer or shorter than the parent | Honest? |
|---|---|---|---|---|
| **EG1** map code base v2 | EF1 | 3 display lines and 3 assignments per setting, write form and flag; each hosted setting (cause, vol, td, td-C) its own 3 | **S, S/slot, C/slot: identical. C (delta): +7 %** (253 against 237 tokens), all of it the additive certainty line (2C) with the leave-one-out gain written out. Hosted lines against their EF files: cause +0.4 %, vol +1 %, td +0.5 %; td-C (no parent) +10 % over C/slot. Where-list: +2 items net | yes |
| **EG2** one cause per moment | EF4 | 3 (a carried in a table, η = (Λ, H) as one rule on a stacked state, read) | **+9 %** (135 against 124), all in line (1): the carried prior and its start. The count rests on two rulings already made (stacked state, CCEF1; a ring buffer of a line's output is a primitive, as EE1's key ring) | yes |
| **EG3** TD futures, calibrated | EF6 | 3 per setting (M; Λ, V or A; read) | **Averager +1 %** (117 against 116); **main arm EG3-C +10 %** (128); arm EG3-A +19 % (138). Where-list +4 items | yes |
| **EG4** HGF step, keyed | EF5 | 3 (M, A, read) | **+3 %** (94 against 91, one convention for both); where-list +2 net (the interval τ and P⁺); τ is a selection over the ring stored in the record, accepted as a primitive | yes |
| **EG5** familiarity or precision | EF2 | 3 per arm (o, V, n) | **+3.3 % (count arm), +2.7 % (KDN arm)**, all in line (3). γ̄ is a second cumulative sum beside the clock; the file offers a free fallback if CCEG1 counts it | yes |
| **EG6** harness v6 | EF3 | exempt | — | — |

**Every operation got slightly longer; none got shorter; none added a line.** The largest growth in the first-wave candidates is EG2's +9 % and EG3-C's +10 %. Each file counted in its own token convention, so the percentages compare a file with its parent, not files with each other.

---

## 1. Facts that bind several designs (cited below as H1–H7)

**H1. The G1 repair moved per-moment weights into the ring, and so into the far-bin gradient cut (CCEF2 F3, extended).**
- EG1 (weight logits a_ρ, a_π, a_ω), EG2 (code, new-cause logit, a_ω) and EG4 (ω, μ, u and τ) now compute every per-moment weight from the moment's own context at birth and store it in its ring record. That is the right fix for "off".
- But ring records are attached to the graph within a chunk only (EE1's T22). At decimation 1 (60 % of streams) bin 6 (15–60 s) closes 600 steps after its moment, so always in the next chunk, and about a quarter of bin 5's closings do too.
- In EF1 these heads were evaluated at closing, so every closing trained them. **In EG1, EG2 and EG4, the heads that weigh the far bins (bin 6's ω row groups in C; bin 6's μ, the third factor, in EG4) train only on the 40 % of streams at decimation 2–3, and there only partly.** This is a regression introduced by the G1 repair, not by the parent.
- EG3 is free of it by construction (its weights come from c_{t−1} and the write happens one frame later).
- *Repair (no line changes; keeps G1 exactly):* make storing the moment's write context c_{w,s} (fp16, 512 per seat) the **default** record field, not the arm `key_regrad = head`, and recompute **both** the key logits and every per-moment weight logit from it at closing with the current head weights. c_{w,s} is still the moment's birth context, so T40, C18 and V6* hold unchanged. Cost ≈ 3.7 MB per stream (≈ 0.25 GB at B = 64) and one head pass per closing (7 × 4 × 2 × 512 × ~60 multiply-adds per stream-step, negligible). Under a strict K4 reading store c_w, not c. Log the per-bin share of weight-head gradient beside the key share.

**H2. The percentile trackers are state, and no file or harness specifies them as such.**
- G4 binds every entrant to "the stream's running percentile" of its own criterion statistic, and EG1's hold to a percentile of |M − W₀| per row group. These trackers read entrant-internal quantities (|z_raw|, |M − W₀|, |Z|, birth mass), so the harness cannot own them from outside.
- EG1's `levels.py` calls them "the harness's per-stream trackers" (128-bin log histogram over [10⁻³, 10³], warm after 10⁴ samples); EG6 never specifies one; EG2, EG3, EG4 and EG5 each say "running percentile" with no resolution, warm-up, reset or parity rule.
- For training they must be carried per stream across chunks, reset at a new life, checkpoint-safe and reproduced live. None of T24, T39, C21, V11 or T-L1 covers them as written.
- *Repair:* one tracker class in the harness's library, instantiated inside each entrant's state dict (no gradient, outside the three lines, as the clock and γ̄ are): 128 log bins over [10⁻⁴, 10⁴]; per stream × statistic × row group; reset at a life's start; a level code active only after ≥ 10/(1 − p) samples at its percentile p (10³, 10⁴, 10⁵); warm-up share logged per code; included in every live-parity test. EG1's frozen population table stays the fallback for a critic who counts the tracker as a recurrence.

**H3. The u layouts do not meet.** EG6 owns a 39-slot u. As written: EG1 ℝ³⁵ (K4 one-hot of 5 plus a (iii)-form bit; `cause_birth` in 2 slots); EG2 ℝ³² (EF1's 29 plus a 3-slot `cause_birth`); EG3 ℝ³² (v5's 28 plus 4); EG4 "v6's layout + 2 bits" for `keep_changeability` and `keep_vs_floor`, **both already slots in v6**; EG5 c ∈ ℝ¹⁷. u is an MLP input, so these are different networks. *Repair:* one `OperatorRows` class from v6, imported by every entrant; each file keeps only its code-to-parameter map, tested by its T45 equivalent against v6; EG4 drops its two duplicate bits.

**H4. A Python branch on a per-stream row survives in two forward passes.** EG2 (`hw = … if cfg.strict(u) else hd`) and EG4 (the same line) branch on a per-stream row, which CCEF2 EF1-minor 2 removed from EF1 and which EG1, EG3 and EG5 replace with a per-stream `where`. Their own recipes say per-stream selection. *Repair:* EG1's two lines (compute c_w for every stream in the phase; `tree_where` on the strict flag).

**H5. Long runs with the K4 phase.** Every first-wave long run (L = 1,200) also has the K4 phase in its last 20 %, which adds the second context pass (+1–2 GB). EG2's long run then peaks at ≈ 17–20.5 GB, EG4's eager at ≈ 22–23 GB. *Repair:* checkpoint every 10 steps by default in every long run of a map entrant (EG1 already does this for A0), with the allocator's expandable segments.

**H6. Every-level sign rules with three seeds.** The harness's rule 3 ("a sign flip at any level makes the result level-dependent") is right for reporting. Used to **choose an architecture** (EG5 §3 rule 2), it is evaluated over many cells (5 innovation levels × keep unset and 9 keep codes × 2 criteria × 2 decays), with 3 seeds per arm. Under a small true difference, some cell will show the opposite sign by noise alone, so the rule will almost always return "level-dependent". See EG5-S1.

**H7. EG3's band pair cannot share EG1's C/slot run.** EG3 trains the 60–120-s band in both pairs (EG3-C with N1-C, EG3-V with N1-V). N1-C trained on the fifth horizon is therefore not EG1's C/slot run, which costs +2.1–3.6 GPU-hours. EG6 books the band in one pair, with N1 shared.

---

## 2. Per design

### 2.1 EG1: the map code base v2

**Strongest form.**
- It is the first file in the search that closes every trainability item its parent's critic raised, line by line (§13's table). I checked each:
  - **S1:** G = (I + ΠB)⁻¹Π by fp64 batched LU, symmetrised, with `cholesky_ex` on the active set and a scalar last resort, each failure share logged, and J_eff = 2 dispatched to the closed form. Identity 1 is right: the denominator is ≥ 1, there is no √π, and row and column i vanish at π_i = 0 with a finite derivative.
  - **S2:** 1 epoch with a pre-registered trigger (T50); 3 epochs priced and refused.
  - **S3:** ψ is EE2's clear probability (T43); the exponent is renamed p_n.
  - **S4:** (Y_clip, Y_raw) from `lived`; the keep test on the raw innovation (T42); hold's level as a same-unit percentile; `common` is the harness flag and EF1's statistic becomes `own-surprise`.
  - **F1–F8:** τ_max = 60 s; streams born in the phase (T44); c_w by per-stream `where`; A0 at B = 48 in its phase and long run (13–15.5 GB, ≤ 17 GB with the strict pass; my scaling of EF1's 16–18.5 GB agrees); `key_regrad = head` (T49); the band reported in no rule.
  - **Minors 1–8:** the u map (T45); T39 live store parity; the two-level scan named as the live path; C/slot with the store refused at construction; c_w booked on every phase step.
- **The additive (2C) at J = 2 is exact and cancellation-free.** I re-derived it: the numerator is π₀a₀² + π₁a₁² + π₀π₁ Σ_k Σ̄_k(a₀a_{1k} − a₁a_{0k})², and the denominator is 1 + π₀b₀₀ + π₁b₁₁ + π₀π₁(b₀₀b₁₁ − b₀₁²), with the last term written as a Cauchy–Binet sum of squares. It is (Π⁻¹ + B^{(−j)})⁻¹ contracted with a_j, times π₀π₁/π₀π₁. Every term is non-negative.
- **The tests T23–T50 are the right tests**, and T26′/T28′ test the fp32 regime where the old form failed.
- **The hosted settings are real interfaces:** a `Second` protocol with 8 methods, a supported-combination table that raises on anything else, and TC1–TC9, TV1–TV9 and TT1–TT21.
- **The budget is honest and adds up:**
  - first wave 40.5–74.7 (central ≈ 57) by my sum of its rows;
  - 60–111 (central ≈ 86) with the store tier;
  - it agrees with EF1's 61–107 once the store tier is counted.

**Can EG1 be coded directly now? Yes, apart from one numerical defect in the store-on path (S1) and one regression from its own G1 repair (S2).** Both are repaired below without touching a line. The store-off first wave (S, C, C/slot and their nestings) can be coded from the file as it stands.

**Objections, each with a repair.**

**S1. The J > 2 certainty increment is not exact as coded, and can turn negative at the evidence the keep side produces.**
- Identity 2 says that at J > 2 the code takes q_j/(1 − Σ̄_jq_j) in fp64, with relative error ≲ 10⁻¹⁶·πΣ̄ ≤ 10⁻⁸. That holds only if B = 𝐀 diag(Σ̄) 𝐀ᵀ and the Σ̄_j in the subtraction are the same fp64 numbers.
- As coded, `cert_write` forms `Bp = pair_contract(Sb, A)` in **fp32** and `kalman_joint` casts it to fp64 afterwards, while the subtraction uses `Sb.double()`. The Σ̄_j a_j a_jᵀ part of Bp therefore carries fp32 rounding, ε ≈ 6·10⁻⁸ relative, that the subtraction does not.
- Take one dominant writer on one slot (b′ = 0). Then 1 − Σ̄_jq̃_j = (1 + πΣ̄ε)/(1 + πΣ̄(1 + ε)), so the increment is off by a factor of about 1 + πΣ̄ε.
  - At πΣ̄ = 10⁷ that is ≈ 1.6× too large.
  - At πΣ̄ = 10⁸ it is ≈ 7× too large, or negative when ε < 0, which fails the file's own assertion and stops the run.
- πΣ̄ = 10⁸ is exactly what the file says keep produces at n/ω_min. So **every store-on stream with keep set at "off"** is exposed.
- *Repair (no line change):* form the J > 2 contraction in fp64 from fp64 inputs, `pair_contract(Sb.double(), A.double())`, so that B and Σ̄_j are consistent. The bound of identity 2 then holds as stated. Cost: the contraction over ≤ 16 support slots for 58,240 rows × 100 pairs, ≈ 0.1 GFLOP fp64 per step. Also add a T28′ case: fp32 state, πΣ̄ ∈ {10⁶, 10⁷, 10⁸}, J = 10, the increment against a brute fp64 posterior to 10⁻⁶ relative.

**S2. H1: the weight heads moved to the ring lose far-bin gradient.** At decimation 1, bin 6's noise row groups in C, and bin 6's a_ρ and a_π in S, receive no gradient from 60 % of streams. That biases the certainty and the gain of the 15–60-s bin, which overlaps the primary 2–30-s band, and it does so differently in S and C, so it can leak into rule 1's C-against-S comparison.
- *Repair:* H1. Store c_{w,s} by default; recompute key and weight logits at closing; extend T49 to the weight heads. This also makes `key_regrad = head` the default rather than an arm, which it should be once the record carries c anyway.

**Minor (each with a repair).**
1. **fp64 LU timing is unmeasured, and "v2 costs under 5 %" may not hold on the store tier.**
   - Per step: 58,240 batched 10 × 10 solves with 10 right-hand sides (≈ 0.16 GFLOP forward), plus the backward (≈ 2×) and the checkpoint recompute.
   - Consumer GPUs run fp64 at 1/64 of fp32, and tiny batched LU runs well below peak. A plausible cost is 2–5 ms per step, i.e. **+0.9–2.2 GPU-hours per A0/A4 epoch** (+20–30 %).
   - Also, `J_eff == 2` is decided per batch, so once any stream's store carries evidence every row of the batch takes the fp64 path.
   - *Repair:* dispatch J_eff per row (rows where no replay carries evidence take `kalman2`, bit for bit); time the block in phase 0's throughput run at B = 48 and B = 64; book +2–4 GPU-hours of contingency inside the store tier.
2. **`cert_inc2`'s hand-written backward.** The file gives `kalman2` + `cert_inc2` a hand-written backward that "recomputes both". Exclusive prefix/suffix sums and an exclusive Cauchy–Binet pair sum are easy to get wrong by hand.
   - *Repair:* use autograd inside the checkpointed segment. The [B, n_m, 2, 7, 65, s, s] pair matrix is ≈ 60 MB per step in fp32 at s = 16, so it fits.
   - State the O(s²)-per-row algorithm: row suffix sums of the pair matrix, then a prefix over k. A naive exclusion per j is O(s³), about 0.24 GFLOP per step, which also fits but should not be implied away.
   - T23's gradcheck covers either choice.
3. **H2, the trackers** are state that EG1 attributes to the harness. *Repair:* H2; put them in `MapCore`'s state with reset and parity tests (T24, T39).
4. **H3, u.** 35 slots against v6's 39, and `cause_birth` in 2 slots against 3. EG1 says it follows v6, so T45 must test against v6's layout.
5. **The hosted td-C is not EG3-C** (see EG3-S1). EG1's td-C has π = mς/(ω + γ²v) and ε̃² = δ²/(ǩᵀΛ̄⁻¹ǩ + ω + γ²v); EG3-C has π = m(1 − γ)ς/ω and a KTD innovation variance Σ̄(k_{t−1} − γk_t)² + (1 − γ²)ω. EG1's TT20 pins the first, so EG3's module would fail an imported interface test. EG1 also lists vol × td as "refused (four assignments)", but EG3-A writes it in three (M, A, read). *Repair:* adopt EG3's forms and tests for td-C; move vol × td to "supported behind the interface, with EG3's T22".
6. **A0's K4 phase differs from every other entrant's.** A0 resets every stream at the boundary (100 % born streams, B = 48); others draw strict readings only on streams born naturally (≈ 19 % of phase steps). *Repair:* state that A0's strict-reading costs are compared within A0 only, with the learning rate unchanged at B = 48, and report its effective strict share beside the others'.

**Gradient flow.** Clean after S1 and S2: no √π; the LU solve has a finite derivative everywhere; Huber is in rsqrt form; ℍ is boolean; replay drift weights are G2's fixed d₁ at off. **Stability:** as EF1 over day gaps and chained sessions; the ceiling under r_min > 0 holds with the keep factor counted. **Live parity:** T24, T27 and T39, plus the trackers once H2 is applied.

**Verdict: in.** Serious 2, minor 6. It can be coded directly for the store-off first wave now. The store tier needs S1's one-line dtype change before it runs.

---

### 2.2 EG2: one cause per moment (on EG1's code base)

**Strongest form.**
- **The repair the parent's critic asked for, in the cheapest exact form.** The carried posterior is a forward filter over one moment's bins (C15: with frozen cause states it equals the joint posterior that one cause produced all bins). Bins are scored on disjoint rows, so nothing is self-scored (C19). The likelihood under `pool` is computed once per bin and seat and shared by the moments closing together, so the per-moment cost is one softmax over K.
- **No solve and no hand-written backward**: einsums, softmax and elementwise operations. Map cost is +10 % over EF4 (35 against 32 PK′).
- **The dense table is the right call, and its cost is small.**
  - The table is [640, 2, 128] bf16 per stream: 164 k numbers, 21 MB per step at B = 64 copied out of place.
  - Version boundaries hold ≈ 0.8 GB at L = 600 and ≈ 1.6 GB at L = 1,200.
  - chk 4's top-8 counter-case justifies keeping it dense.
- **The peaks check out** (my arithmetic):
  - the saved tensors of line (1) are dominated by Λ̃ per seat and its two products, ≈ 3 × 60 MB per step at B = 64;
  - so a 25-step segment holds ≈ 6–7.5 GB;
  - 13.5–16 GB at L = 600 and 15.5–18.5 GB at L = 1,200 are consistent.
- **Everything is booked:** the per-bin comparison (CCEF1's S1), the paired long run in the first wave, the K4 phase, every `cause_birth` level, births at recurrences and the capacity log. A short form (≈ 12–22, central 17) is given for running it as an arm of EG1. **Its own budget adds up:** 29.0–51.4, central ≈ 40.

**Objections, each with a repair.**

**S1. The decisive nesting C2 cannot pass "bit for bit" as specified, because the carry is stored in bf16.**
- C2 sets `prior = key`, `lik = off`. Then a_{i,h} = a_{i,−1} = sparsemax(ℓ_i/T) mathematically.
- But line (1) at h ≥ 1 reads log(post) from a **bf16** table: the bin-0 posterior is rounded to 8 mantissa bits before every later bin.
- EF1's C/slot recomputes the sparsemax key in fp32 from the stored logits at every closing. The two differ at the third significant digit on every bin h ≥ 1, so the test fails, and phase 0 blocks all training.
- Off the nesting, the bf16 carry costs ≈ 0.004 nats of log-prior per bin, which is harmless.
- *Repair (either):*
  - the table in fp32 (42 MB per step, +0.8–1.6 GB at the boundaries; still under the peaks above, except the long run with H5's checkpointing);
  - or under `lik = off`, bypass the table and recompute a_{i,−1} from the record at every bin (exact by C16).
  
  I prefer the second: it keeps the bf16 table in the main arm and makes C2 exact by construction.

**Minor (each with a repair).**
1. **Far-bin cut on the carried posterior (H1).**
   - At decimation 1 the bin-6 write's responsibility is computed in the next chunk from a detached prior, so the code head and the new-cause head never learn from bin 6 on 60 % of streams.
   - The file states this honestly and answers with logs and the long run. EG1's `key_regrad = head` cannot repair it, because the cause state at bin-0 time is gone.
   - *Repair:* pre-register that the "one cause per moment" comparison (EG2 against `cause_per = bin`) is reported separately at bins 5–6 from the L = 1,200 pair, where bin 6 closes inside the chunk for about half of moments, and that the per-bin gradient-share log is compared between L = 600 and L = 1,200.
2. **H4:** the Python branch on `cfg.strict(u)` in the forward pass; use EG1's per-stream `where`.
3. **H5:** the L = 1,200 run with the K4 phase can reach ≈ 20.5 GB; checkpoint every 10 there by default, not by trigger.
4. **Only a third of streams train the new-cause head.** `cause_birth` at ⅓ each, with the head's gradient zero at erase and overlay (C22), means the α head trains on a third of streams born after the curriculum. *Repair:* none needed for the design. Log the α head's gradient norm per level, and keep the gate's alive conditions on learned streams (as written). If births at recurrences are near zero on learned streams at the gate, run the gate once at a learned share of ½ to tell a dead head from a starved one (≈ 0.2 GPU-hours).
5. **H3:** u ∈ ℝ³² should be v6's 39.

**Gradient flow and stability.** Responsibilities pass gradient into codes, α, temperatures, ω, W₀, Λ₀ and rates. log(ñ + α/K) is finite since α ≥ α_floor. log Λ̃ is safe. A gap is one step (C7). Chained sessions keep the counts bounded by forgetting. **Live parity:** C21 extends T24 to the table, the `first` mask and chains, which is exactly what was missing in EF4.

**Verdict: in.** Serious 1, minor 5. With S1 repaired, my first-wave pick among the hosted settings.

---

### 2.3 EG3: TD futures, calibrated and guarded

**Strongest form.**
- **Still the most trainable map.** No ring, schedule, gather or solve; state 0.23 M numbers; 8.5–10 GB (C) at B = 64; 1.9–3.4 h per epoch (C).
- **Every write's key and every per-moment weight is attached.** The weights come from c_{t−1}, carried in the state, and the write happens one frame later, so **neither F3 nor H1 touches it**. It is the only map candidate whose far horizons train from every stream.
- **The calibration repair is exactly right for trainability.** With Var(δ) = (1 − γ²)V the dilute levels bind on slow rows, so the five levels are five different operations there (rather than four copies of "learned" on half the rows).
- **The evidence clock φ^TD = 1 − γ** (fresh data per step) keeps a slow row's certainty from rising about 4,000× too fast, which would otherwise freeze the map within seconds. That is a trainability repair the parent lacked.
- **The hull holds in C**, and the Jacobian is non-negative with row sums ≤ 1 (T16, T20), so BPTT cannot blow up.
- **The other repairs are written out:**
  - B(τ) is non-negative and initialised from a data-free kernel fit;
  - the compiled step is tested against eager (T29);
  - the `seek.forecast` guard is a graph test (T23), not a promise;
  - the carry metric is defined as a reset-against-carried difference, which isolates the state.
- **The budget adds up:** 33.0–57.7, central ≈ 44 (lean 37).

**Objections, each with a repair.**

**S1. EG3-C, the main arm, is not the td-C that EG1 hosts and tests, and EG3-A is a combination EG1 refuses.**
- EG3 is written "as settings of EF1's code base" with interfaces [E1]–[E4]. But its two key forms differ from EG1's hosted td-C:
  - the evidence: m(1 − γ)ς/ω here, against EG1's mς/(ω + γ²v);
  - the surprise: Σ̄(k_{t−1} − γk_t)² + (1 − γ²)ω here, against EG1's ǩᵀΛ̄⁻¹ǩ + ω + γ²v.
- EG1's TT20 pins its own form, so EG3's module fails an imported interface test, and phase 0 blocks.
- EG1 also refuses vol × td, which is EG3-A.
- These are two files written in parallel; the repair is one table, but until it is made, "EG3-C inside EG1's code base" is not one thing.
- *Repair:* EG3's forms govern (they are derived, calibrated by T17 and T30, and they fix the clock). EG1's td-C where-list and TT20 are replaced by EG3's §5.1/§5.5 forms and T17/T30. `second = vol, target = td` enters EG1's supported table with EG3's T22. EG3's tests are renumbered into EG1's TT namespace: EG3's T17–T30 collide with EG1's T17–T30, which mean other things.

**Minor (each with a repair).**
1. **H7: band training in both pairs.** It is right for the claim, but N1-C then cannot share EG1's C/slot run (+2.1–3.6 GPU-hours), and EG6 books it as shared. *Repair:* EG6 re-prices (below). If the budget binds, train the band in the C pair only and report the V pair's band through the decoder, labelled.
2. **The averager is a full run with seeds** (EG3-V and N1-V, 2 more seeds each), although EG3 itself makes C the main arm. *Repair:* the lean form (EG3-V seeds by trigger only) as the default when EG3 is not the third pick.
3. **The `nstep = ring` arm brings F3 back** (writes 64 s late cross chunks). The file says so and pairs it with `key_regrad`. *Repair:* none beyond H1's default storage of c in the ring when that arm runs.

**Verdict: in.** Serious 1, minor 3. The most trainable candidate in the round.

---

### 2.4 EG4: the HGF step, keyed and signed

**Strongest form.**
- **Elementwise throughout**: no solve and no hand-written backward. `sqrt_safe` and the floor keep the first step after a reset or a gap finite (V5, V12).
- **The HGF identity is pinned to the source's equations** (V8): δ₂ = κ(Z² − 1) and w₂ = κ at the Riccati fixed point.
- **The interval τ is a no-grad cumulative sum over records already written**, so live equals training bit for bit (V11).
- **The log1p arm bounds a 20-SD glitch** to |μ|κ²·5.5 (V10), against 399 for the squared form. That is exactly the trainability repair CCEF2 asked for, now with the right centring (0.5335, derived) and the efficiency stated (0.665 against 0.707).
- **Memory:** 10.5 GB compiled, 16 GB eager. **Time:** 2.3–4.0 h per epoch. **Budget:** 28–50, central ≈ 38 (adds up).
- **The ring records are 3.3× larger** (427 numbers per seat against 128). That is ≈ 0.2 GB at B = 64 over three blocks: harmless. The interval scan is ≈ 1.4 PK per step.

**Objections, each with a repair.**

**S1. H1 hits the design's distinctive quantity.**
- μ (the third factor), ω and u are decided at the moment and stored in the record (V6*, rightly). So at decimation 1, **bin 6's μ, and part of bin 5's, gets no gradient from 60 % of streams**.
- Those are the 5–60-s rows where changeability should matter most, and rule 2 (μ against MOD-const) is decided on them in part.
- The file has `key_regrad = head` as an arm that stores c instead of the head pre-activations. That is the repair, in the wrong place.
- *Repair:* H1. c_{t_i} (or c_w under a strict reading) is the default record field, and keys, ω, μ and u are recomputed at closing. The record then holds c (512) + log τ (128) + Δt (1) per seat, ≈ 1.6× the current 427, ≈ 0.33 GB at B = 64. V6* holds unchanged, because c is the birth context.

**Minor (each with a repair).**
1. **The interval is capped at the ring's 64 s** (the file's O2). The file refuses a per-association timestamp as a fourth state.
   - A cheaper repair exists without a new state type: a **key-only extended ring** for the interval alone. EE2's `ring_seconds` = 409.6 s holds 4,096 records × 2 seats × 128 key logits in bf16, ≈ 2 MB per stream and ≈ 134 MB at B = 64.
   - It is a ring buffer, the primitive the convention already accepts.
   - It makes τ exact up to about 7 minutes and reports the cap share beyond that. Offer it as the arm `interval_span = 409.6`.
2. **The interval recomputes sparsemax over 640 records each step** (`ring.interval(k, Tg)` reads stored logits). *Repair:* store the sparsemax key mass (bf16) in the record, or a running per-slot cumulative mass in fp32 at birth, and read τ by `searchsorted`. This removes 2 × 640 × 128 sorts per stream-step.
3. **H5:** the L = 1,200 run is ≈ 21 GB eager and ≈ 22–23 GB with the strict pass. *Repair:* checkpoint every 10 by default (≈ 13–15 GB), compiled where T29-style tests pass.
4. **H3 and H4,** plus names. v6 already has `keep_changeability` and `keep_vs_floor`, and EG4's two added bits duplicate them. The `keep_vs_floor` values are named `floor_first` / `keep_first` here and exempt / reaches in v6 and EG1. The Python branch on `strict(u)`. *Repair:* v6's names and slots, and a per-stream `where`.

**Verdict: in.** Serious 1, minor 4. A clean second-wave entrant; second in line after the first-wave picks.

---

### 2.5 EG5: familiarity or precision

**Strongest form.**
- **The cheapest family, on existing kernels:** 2–4 GB at B = 128, 1.0–2.2 h per epoch.
- **Arm K's Möbius scan** is KDN's own (eqs. 19–20) with renormalisation per sub-chunk. T-E6 checks it against the direct recurrence.
- **The log-gate range is stated per arm** (±1.5 for C; ±4.4 for K at a 10-h head), with chunk-maximum subtraction in T-K5 and the kernel flags fixed (q and k normalisation off; gates in fp32).
- **γ̄** is a no-grad running mean carried across chunks and included in T-L1, which is the cheapest exact way to give "an ordinary moment's gate".
- **K4 readings per stream lifetime:** the parent's one serious objection is closed.
- **Its budget adds up:** 22.5–45.4, central ≈ 32 (lean 18).
- **The per-head amplification probe** is honest: iterated from trained parameters, called a probe rather than a bound, kept out of every rule, with the data measures deciding.

**Objections, each with a repair.**

**S1. The rule that chooses between the arms is, in practice, a default to K.**
- Rule 2 needs the sign to agree in every cell: 5 innovation levels, keep unset and 9 keep codes, both criteria and both decays. Each cell is estimated from 3 seeds and a subset of streams.
- With a true difference near the margin, one or more cells will flip sign by noise alone with high probability. The rule then says "level-dependent".
- Rule 3 then runs on a single-seed long pair, whose margin "2 × the across-seed SD" has no seed SD of its own.
- Rule 4 then keeps K on a tie.
- So the brief's "a stated rule to choose between them by data" is met in form, but its likely output is fixed before training.
- *Repair (no switch decided; it changes only the statistics of an engineering choice):*
  - a cell counts as a sign flip only if its own paired bootstrap interval (streams resampled) excludes zero on the opposite side;
  - the number of cells and the stream count per cell are pre-registered, with the minimum detectable difference per cell computed from the gate's variance before the full runs;
  - rule 3's margin borrows the main runs' seed SD;
  - report how often rule 2 returned "level-dependent" by noise on a pre-registered permutation of arm labels inside the gate runs (zero extra training).

**Minor (each with a repair).**
1. **The seeds the rule needs are not guaranteed by the harness.** EG5 books 2 more seeds for arms C and K and N-plain; EG6's seed pool goes to "the two best candidates", which need not include EG5. *Repair:* EG6 books EG5's arm-C and arm-K seeds whenever EG5 is a first-wave pick (4–8.8 GPU-hours).
2. **The probe's length, "as many writes as the longest stream has",** is unbounded in principle. *Repair:* cap it at 10⁶ writes per head (seconds of CPU) and report whether |Vu|/x* had converged.
3. **The K4 write stream at ×1.5–1.9 is sub-batched.** EG5 prices it (1.5–3 h). *Repair:* none; note that its utilisation at B/4 = 32 is the one remaining sub-batch cost in the first wave.

**Verdict: in.** Serious 1, minor 3.

---

### 2.6 EG6: harness v6

**Strongest form.**
- It fixes what v5 left open: τ_max = 60 s, 1 epoch with one trigger, the 60–120-s band in no rule, lifetime rows only for streams born after their start, c_w by per-stream selection, G1–G5 as tests, one permanence-floor row with `keep_vs_floor`, the (iii) forms, and a 39-slot u owned by the harness.
- The [P-EGn] and [owed] discipline is the right form for a file written in parallel.
- **Its constants are consistent with every EG file:** all five state τ_max = 60 s, 1 epoch with the same trigger, the band reported only, streams born in the phase, and per-stream selection (two still branch in code; H4).
- **Its fairness rules are sound:** the slice, every level side by side, strict readings compared only between compliant entrants, and the bias run never cut.
- **The run order is right:** the third pick's gate first only when it runs on existing kernels; EF4's gate after C/slot passes; the store gate after EF1-C, timing the LU at B = 48.

**Objections, each with a repair.**

**S1. The pending column does not match EG1–EG5 as written.** I checked every [P-EGn] and [owed] cell against the files:

| Cell in v6 | v6 says | The file as written | Status |
|---|---|---|---|
| EF4, G1 (§4.1) | owed, not in EG2's row | EG2: code, ā and ω from the moment's own context at birth; C18 | **delivered** |
| EF4, G3 (§4.3) | owed: "never with a dilute level" | EG2 `lived.py`: flagged moments unclipped; keep first | **delivered** |
| EF4, K4 (i) codes (§5.6.2) | owed | EG2 C11: codes and ā from c under (i); "(i), codes masked" labelled | **delivered** |
| EF4, (iii) as a shadow (×1.18 sub-batch) | priced | EG2 has no shadow: every write quantity from c_w, per-stream selection | **stale**: (iii) is ≈ ×1.1 |
| EF4 nesting baselines and full runs | EF4, no births, prior-only | EG2 adds **`cause_per = bin`** as a full run (CCEF1 S1's test) and costs +10 % per epoch | **under-booked** |
| EF5, G3 and G4 (owed) | "never with dilute"; SD levels | EG4: v6 codes, unclipped kept targets, percentile levels | **delivered** |
| EF5, `keep_vs_floor` | [P-EG4] | EG4 codes both, named `floor_first` / `keep_first` | delivered, **renaming owed** |
| EF6, `keep_spread` (owed) | not in EG3's row | EG3: `keep_second` ∈ {once, n-fold} (T25) | **delivered under another name** |
| EF6, retention from c under (i) (owed) | not in EG3's row | EG3 T26 | **delivered** |
| EF6 band training | EF6 and N1 only, N1 shared | EG3 trains both pairs (C and V); N1-C cannot share C/slot (H7) | **under-booked** |
| EF6-C | made a main arm, nesting C/slot shared | EG3-C needs N1-C with the band, and differs from EG1's td-C (EG3-S1) | **stale** |
| EF2 nesting "N-kdn" | a nesting baseline | EG5: arm K is a main arm, decided against arm C by §3's rule with 3 seeds each | **stale**; seeds under-booked |
| EF1 floor map, `keep_vs_floor`, curriculum (owed) | owed | EG1: T47, both precedences, harness curriculum | **delivered** |
| u (§3.3) | EF1 ℝ²⁹, EF4 ℝ¹³, EF5 ℝ¹¹, EF6 ℝ¹² | EG1 35, EG2 32, EG3 32, EG4 v6 + 2 (duplicates), EG5 17 | **stale** (H3) |
| Carry metric (§2.3) | L_pred at the longest band over the first 5 min after a gap | EG3: L(reset) − L(carried) on the first 120 s, per gap decade | **inconsistent** |

- *Repair:* one pass re-tabulating the pending column from EG1–EG5 as written (v7, or EH's harness slot). Turn every delivered [owed] into "as written, tested by …". Adopt EG3's carry metric: the reset difference is the one that isolates the state, at ≈ one evaluation re-pass per gap, ≈ +0.5–1 GPU-hour.

**S2. The budget under-books the picks as their files wrote them.** v6's central ≈ 115 (EF2 third) or ≈ 117 (EF6 third) agrees with CCEF2 §5 for the EF files. Against the EG files:
- **EG2:** + the `cause_per = bin` full run (2.6–4.6) and +10 % per epoch on EG2's runs (≈ +1–1.5);
- **third = EG3:** N1-C trained on the band (+2.1–3.6) and the V pair's band;
- **seeds as the files book them:**
  - EG1 (S, C, the better GDN) 12–20.6;
  - EG2 (EG2, C/slot) 9.2–16.2;
  - EG5 (arms C, K, N-plain) 6–13, or EG3 (EG3-C, EG3-V, N1) 12–20.8;
  - the GRU ≈ 1–2.
  
  That is ≈ 28–52, against v6's pool of 17–30;
- **EG5's long pair** is three runs (2.2–4.5), against v6's 1.5–3.
- Summing the files' own plans plus the harness's items gives a central of ≈ 135–150, not 115.
- *Repair:* the re-priced plan of §5 below (≈ 99–180, central ≈ 135; lean central ≈ 118), with a cut order fixed in advance. Either re-price, or say in v6 which file-booked runs it cuts.

**S3. H2: G4 binds every entrant to a running percentile that v6 never specifies.** Without one tracker (bins, range, warm-up, reset, parity), "high = the 99.99th percentile" means different things in different entrants, and the level comparisons across families that v6 reports are not comparable. *Repair:* H2's tracker spec in the harness library, instantiated per entrant, and listed in §6's shared tests.

**Minor (each with a repair).**
1. **u:** the `gap_replay` bit and budget code are redundant (EG1: budget 0 = off), and combinations like "bit on, budget 0" are undefined. *Repair:* drop the bit, or define bit = 0 ⇔ budget 0 and test it.
2. **The run order has no slot for EG1's hosted interface smoke tests or for a td-C gate.** *Repair:* after EF1's C/slot gate passes, run the hosted smokes (cause, vol, td, td-C; ≈ 0.1 GPU-hours) and, if td-C is booked, its gate pair.
3. **§6's numerical row cites EF1's tests**, not EG1's T26′, T28′, T40–T50, and not S1's fp64-contraction case. *Repair:* cite EG1's list, plus H1's weight-regrad test and S1's case.
4. **The far-bin log (§10) covers keys only.** *Repair:* add the weight heads (H1).

**Sufficient?** After S1–S3, yes for EG1 (store off and on), EG2, EG3 and EG5; EG4 enters by the template. **Fair?** Yes. One residual: the band is trained in EG3's pairs only, so its 2–30-s margins carry the label (which v6 states) and a band-off gate run (which v6 books). **Consistent with the files as written?** Not yet (S1, S2). The fix is a re-tabulation and a re-pricing, not a redesign.

**Verdict: in, as a specification.** Serious 3, minor 4.

---

## 3. One most promising, one boldest

**Most promising: EG1.** It is the one code base a single desktop can run for every map candidate in the search: EE1, EE2's store, EE3's map, and now EF4/EG2, EF5/EG4 and EF6/EG3 behind one interface with tests. Every CCEF2 item is closed in the text. What remains is a dtype on one contraction (S1) and where the weight heads read their context (S2), each a day's work or less.

**Boldest: EG3 (its main arm EG3-C).** It writes each moment at the next frame by bootstrapping from its own forecast, so it has no ring and no wait. Alone among the maps it trains its far horizons from every stream (no F3 and no H1), and it is the only candidate whose state reaches past 60 s. Its calibration and evidence-clock repairs turn "TD in a fast-weight map" from a plausible idea into something one can train.

---

## 4. Joins and special cases (each at most three equations)

- **EG3-C ≡ EG1's td-C** once the where-lists agree (EG3-S1): the same three lines, (1) with H = Λ⁻¹ diag(π) Ǩ_{t−1}, (2C) and (3), on EG1's code. An implementation join; I recommend EG3's forms.
- **EG3-A (TD target, changeability second state) is three lines**: M, A, read. EG1's refusal of vol × td as "four assignments" is wrong for this form, and it should enter EG1's supported table.
- **EG2 at `prior = key`, `lik = off`, D = 0 ≡ EG1's C/slot** (C2). It is exact once the carry bypasses the bf16 table (EG2-S1).
- **EG4 ⊂ EG1** as `second = vol`. VOL-off (V2) is a slot write with a fixed gain map; EE1-C/slot is not nested exactly (a different gain map), so EG4's rule 6 against C/slot is a comparison, not a nesting.
- **EG5 arm K and EG1 C/delta are kin:** a diagonal precision row driving a delta step. They do not join (n beside Λ is a fourth state), as ruled in rounds EE and EF.
- **Listed, not proposed for training:** EG2 with EG3's TD target (latent-cause successor map, three lines).
- **Refused (more than three assignments):** EG2 + EG4 (M, A, births, read); EG2 or EG4 with the store; EG5's coverage inside EG1.

---

## 5. For training on the home desktop (proposed, not decided)

**Picks from all rounds since EA:**
1. **EG1, map family** (EE1/EF1 repaired): S, C, C/slot, the better of GDN-λ/γ, GDN-κ, EB1, ν = ∞. The store tier (EE2 reduced) is gated in the first wave and runs full only if A0 beats A2 at the gate by more than the GRU's seed spread. **Hosted inside it, booked:** the EG3-C pair (EG3-C and N1-C, both trained on the band). It is the cheapest test of bootstrapping with certainty, with EG3's forms (≈ 4–8 GPU-hours with its gate).
2. **EG2 inside EG1** (`second = cause`): EG2, `cause_per = bin`, no births, prior-only filing. It shares EG1's C/slot as its nesting arm and runs its paired long run in the first wave.
3. **EG5** with arms K and C, N-plain, N-window, N-lin, N-count-off and N-full. It is the cheapest family, runs on existing kernels, is the fastest end-to-end check of the harness, and is the only non-map family in the plan.

**Why not EG3 as the third pick, or EG4:**
- EG3's decisive comparison is one flag pair inside pick 1 at a fraction of its full plan (≈ 6 against 44). Its averager adds little that EG3-C does not test.
- EG4 is clean but its claim rests on the far bins that H1 cuts; it waits for H1's default, in the second wave.

**Budget, first wave** (one 24-GB GPU; 1 epoch per full run; the files' per-epoch figures; my arithmetic):

| Phase | What | GPU-hours |
|---|---|---|
| 0 | harness caches and tests; EG1 T1–T50 with S1's fp64-contraction case and H1's regrad test; TC/TV/TT (with EG3's forms); EG2 C1–C25 (C2 exact); EG5's T-E, T-K, T-G, T-L; trackers (H2); throughput incl. the fp64 LU at B = 48 and 64 | 2–3 |
| 1 | GRU gate (β) | 0.3–0.4 |
| 2 | Gates: EG5 29 runs (2.0–3.5); EG1 map 31 (3.1–7.8); EG1 store 9 (2.7–4.5); EG2 ≈ 15 (2.5–4.2); EG3-C pair (0.4–0.8); K4-phase gates (0.6–1.5); general baselines (0.3–0.6) | 12–23 |
| 3 | Full, 1 seed: GRU (0.4–1); EG1 7 runs (13.9–23.9); EG2 4 runs (10.4–18.4); EG5 7 runs (8–16); EG3-C + N1-C with the band (4.1–7.1); Mamba-2, GDN, TXL, WST (2.1–4.2) | 39–71 |
| 3′ / 3″ | K4 phase (2–5); bias run on EG1-C (3.2–6.4) | 5–11 |
| 4 | Extras off (EG5) | 1–2.2 |
| 5 | Seeds (2 more): EG1 S and C (9.2–15.6); C/slot (4–7, EG2's and EG1's slot nesting); EG2 (5.2–9.2); EG5 arms K and C (4–8.8); GRU (0.8–2) | 23–43 |
| 6 | Paired long runs (L = 1,200, checkpoint every 10): EG1-S with EB1 (2.2–3.8); EG2 with C/slot (4.6–8.1); EG5 C, K, N-plain (2.2–4.5); GRU (0.4–1) | 9–17 |
| 7 | Evaluation: every level of every row; the slice; the band; the carry metric with reset re-passes; the recurrence slice; EG5's §3 rule with S1's repair | 7–10 |
| **Total** | | **≈ 99–180, central ≈ 135 (about 5.6 days)** |
| **Lean** | GDN seeds by trigger only (already); EG2's prior-only and EG5's N-full and N-count-off at gate scale only; C/slot one more seed instead of two; EG3-C pair moved to the head of the second wave | **≈ 85–155, central ≈ 118 (about 4.9 days)** |
| Conditional | EG1 store tier (A0, A4, A1′, an A0 seed, the A0 long run at B = 48), with +2–4 of fp64 contingency | +22–40; first slot of the second wave |

**Against the record:**
- EG6 central ≈ 115/117: the gap is S2 above (EG2's per-bin run, the seeds the files book, EG5's long pair, the carry re-passes).
- CCEF2 central ≈ 110: same picks except EG5 for EF2, plus the EG3-C pair and the files' grown plans.
- EG1's own central ≈ 57 is its share here (≈ 55–60 after re-pricing the seeds).

**Cut order if measured step times exceed the files' tops by more than 30 %:**
1. the EG3-C pair (to the second wave);
2. EG5's N-full and N-count-off full runs;
3. EG2's prior-only full run;
4. the GRU's long run;
5. WST's full run.

**Never cut:** phase 0, the bias run, every-level evaluation, the slice, EG2's `cause_per = bin` run, and EG5's arm-C and arm-K seeds (the choice rule needs them).

**Run order.**
1. **Phase 0.** Nothing trains until every test passes, including EG1's T28′ with S1's case, T27 bit for bit, T24 and T39, C2 exact, EG5's T-K5 on the installed kernel, and the tracker tests.
2. **GRU gate** (fixes β).
3. **EG5's gate** (existing kernels; the harness end to end).
4. **EG1's map gate**, then the hosted smoke tests; **EG2's gate and the EG3-C pair's gate after C/slot passes** (C2 and the td-C nesting import it); **EG1's store gate after EG1-C passes**, timing the LU at B = 48; then the general baselines.
5. **Full runs:** GRU → EG1 (C, S, C/slot, GDN-κ, the better GDN, EB1, ν = ∞) → the bias run → EG2 (EG2, `cause_per = bin`, no births, prior-only) → EG5 (K, C, N-plain, N-window, N-lin, N-count-off, N-full) → the EG3-C pair → baselines. The K4 phase applies to streams born in each run's last 20 %.
6. Extras off; seeds; long runs; EG5's arm choice.
7. **Evaluation** on `eval_disjoint` test after all selection on dev.
8. **Second wave by the results:**
   - EG1's store tier if its gate margin holds;
   - EG3 in full (averager, EG3-A, `nstep`) if the EG3-C pair wins under rule 1, or else reports reach;
   - EG4 with H1's default and log1p;
   - EE3 when its kernel exists; EE4 lean.
   - **Substitution:** if EG2 fails its gate, EE2's store tier takes its place; if EG5 fails, EG3's plan replaces it (EG3-C, N1-C, EG3-V lean, seeds).

---

## 6. Slots for round EH (a deepening round)

**If EH starts before 2026-12-23 03:00 KST: 6 designers, 3 critics.**

| Slot | Deepens | Task |
|---|---|---|
| EH1 | EG1 | **The code base v3, frozen:** the fp64 contraction at J > 2 with its T28′ case (S1); c_{w,s} stored by default and every key and weight logit recomputed at closing (H1, S2); trackers as state with reset and parity tests (H2); per-row J_eff dispatch and the LU timing plan; autograd for `cert_inc2`; EG3's td-C forms and vol × td supported; u from v6/v7 |
| EH2 | EG2 | **One cause per moment, training-ready:** C2 exact (bypass the table under `lik = off`, or an fp32 table); the per-stream `where`; the long run with checkpoint every 10; the far-bin comparison reported from L = 1,200; the α head's gradient per `cause_birth` level; the short-form budget with seeds |
| EH3 | EG3 | **TD on EG1's code base, one form:** EG3-C's where-list and tests as EG1's td-C (renumbered TT); EG3-A as a supported setting; the band in the C pair as the default and the V pair by trigger; the carry metric as the harness's |
| EH4 | EG4 | **Changeability with its far bins trained:** H1 as the default; the key-only extended ring for τ (`interval_span = 409.6`); key mass stored for the interval; checkpoint every 10 at L = 1,200; v6's names and slots |
| EH5 | EG5 | **A choice rule that can choose:** significant-flip cells, pre-registered cell counts and minimum detectable differences, rule 3's borrowed seed SD, the label-permutation check; the probe capped; seeds booked |
| EH6 | EG6 | **Harness v7:** the pending column re-tabulated from EG1–EG5 as written (S1); the tracker spec (S3); EG3's carry metric; one `OperatorRows` class; the budget re-priced from the files with the cut order (S2, §5); EG1's test list in §6 |

**If EH starts after 2026-12-23 03:00 KST: 2 designers, 1 critic.**

| Slot | Deepens | Task |
|---|---|---|
| EH1 | EG1 + EG6 | **The code base v3 and harness v7 in one file:** EH1 and EH6 above, including EG3-C's forms as the hosted td-C, the tracker spec, the re-priced budget and run order of §5, and EG5's choice-rule repair written as a harness rule for any arm choice |
| EH2 | EG2 | **A new cause on the frozen code base:** EH2 above, written against EH1's interfaces and tests |

The single critic covers mathematics, trainability and the principles checklist together. The trainability items to carry are EG1-S1/S2, H1–H7, EG2-S1, EG6-S1–S3 and the budget of §5.

---

No experiments, training, simulations or data access were made for this review; every figure is arithmetic from the files' stated shapes and per-epoch times, not a measurement. No operator switch is decided. The repairs proposed here (an fp64 contraction, where ring records read their context, the tracker specification, the statistics of an arm choice, checkpoint intervals, the budget and run order) are engineering choices for the build, not switches. No fixed text for Claude is proposed.
