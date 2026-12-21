# Critic CCEF2, round EF: trainability and implementability

Critic CCEF2, round EF, 2026-12-21. Angle: whether EF1 can be coded directly as written; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24-GB GPU, live parity; whether EF3 (harness v5) is sufficient, fair and consistent with the files; the budget and run order for two or three training picks.

**Read:** problem-core-operation.md (both decisions, the 2026-12-21 section in full); op-round-EF/00-brief.md (including its Critique section); EF1–EF6 in full; op-round-EE: EE1 (its recipe, budget and T22), EE2 (its ψ, its joint solve and its rules), EE6 (its harness settings), and critics CCEE1–CCEE3 (CCEE2 in full); report.md (the summary and Report 130); training/data/README.md, research/data-prep/seamless-spec.md and the signatures in training/data/loader.py, for shapes and interaction lengths only.

**No data was opened. Nothing was trained, simulated or run. I made no private checks.** Every memory, time and multiply-add figure below is my arithmetic from the shapes the files state. These figures are estimates, not measurements, and not evidence.

---

## 0. Equation count first

| Design | Count as written | Compared with | Longer or shorter | Honest? |
|---|---|---|---|---|
| **EF1** map code base, final | 3 display lines and 3 assignments per setting and write form: (M, S, read) or (M, Λ, read) | EE1 (its parent) | **Store off: identical** in S, C and S/slot; C/slot +1 % (the accent of Ǎ). **Store on: +22–31 %**, all of it line (3)'s episodic mixture, which is EE2's line symbol for symbol. The where-list is 4 items longer (ℍ, c_w, the writer list, the store's scores) | yes |
| **EF2** coverage as precision | 3 per layer (o, V, n), each assigning one stored quantity; the clock is a cumulative sum in the where-list | EE5 (its parent) | **Displayed lines ≈ 10 % shorter** (283 against 316). Counting the moved clock, **≈ 16 % longer**. The hidden fourth update CCEE1 found in EE5 is gone, so this count is the strict one | yes |
| **EF3** harness v5 | exempt (a specification) | — | — | — |
| **EF4** a new cause | 3 (a, η = (Λ, H), read) | EE1-C/slot, the shortest EE design covering the same ground | **≈ 19 % longer** (124 against 104). Line (2) is half the length of the two slot lines it replaces; line (1) carries all the growth | yes, with one convention point (below) |
| **EF5** changeability as state | 3 (M, A, read) | EE1-C/slot | **≈ 13–25 % longer**, all of it in line (2) | yes |
| **EF6** TD map | 3 (M, V, read) | EE1-C/slot; EE1-S/slot | **+8 % / +20 %** in the lines; the where-list is much shorter (no ring, schedule, φ or ω) | yes |

**EF4's convention point.** Line (2) assigns η = (Λ, H): two stored tensors of one shape, updated by one affine recurrence. Taken literally, CCEB1's rule that "a line that assigns two stored state variables counts twice" makes that four. The precedent that settles it in EF4's favour is EF2's own line (1), which reads [Vâ; 1], and linear attention's normaliser column. In both, a constant-1 channel appended to the values and updated by the same rule is one assignment. EF2's old defect was **two different rules** written in one line. EF4's line has one rule with inputs (π, πy). I count it as **three**; the ruling belongs to CCEF1.

No design got longer without a stated reason. **EF2 is the only one shorter than its parent in its displayed lines.**

---

## 1. Facts that bind several designs (cited below as F1–F8)

**F1. One τ_max is missing, and the files disagree on it.** EB6 and harness v4 set τ_max = 30 s ("Harness settings, not switches: τ_max = 30 s", EE6). EE6's H4 "60-s lookahead" concerns write targets, not the loss.
- EF1 trains the loss over "τ ∈ (0, 60] s" (§4), and EF2 states "τ_max = 60 s" (§6). EF4, EF5 and EF6 use [0.1, 30] s.
- EF3 never states τ_max. Two entrants trained to 60 s and three trained to 30 s are not one harness.
- *Repair (harness engineering, EF3's to write):* one τ_max for every entrant, stated in v5. I recommend **60 s**: EE1's bins already reach 60 s and the lookahead is 60 s anyway. The primary metric stays at 2–30 s. A 60–120-s band is reported only (F8).

**F2. Epochs: EF1's recipe says 3; every budget, EF1's own included, is priced at 1.**
- EF1 §5.1 says "3 epochs for full runs". The sums of §5.3 equal CCEE2's per-epoch figures × 1: S 1.7 + C 2.8 + C/slot 2.0 + GDN 1.4 + GDN-κ 2.5 + EB1 0.5 + ν = ∞ 2.8 + A0 4.5 + A4 4.5 + A1′ 0.5 ≈ 23.2, the file's lower figure.
- EE1, EF3, EF2, EF4, EF5 and EF6 all book 1 epoch.
- **At 3 epochs EF1 alone costs ≈ 167–290 GPU-hours, not 61–107.**
- *Repair:* 1 epoch (1.0·10⁸ processed steps) for every first-wave run, as all budgets assume. A pre-registered trigger allows a second epoch for the final pick only: its dev L_pred must fall by more than one seed SD over the last 20 % of epoch 1. EF3 states the epoch count explicitly.

**F3. Far-bin keys receive no filing gradient at decimation 1** (known since CCED2 ED1-minor 4; EF1 and EF3 still do not log it).
- EE1's T22 pins the ring's gradient at zero across a chunk boundary. At L = 600 and decimation 1 (60 s), bin 6 (15–60 s) closes exactly 600 steps after its moment, so it always closes in the next chunk. About a quarter of bin 5's closings do too.
- So at decimation 1 (60 % of streams) no write into the 60-s bin trains the key that filed it. Keys learn to **read** far rows; they learn to **file** far futures only on the 40 % of streams at decimation 2–3.
- The same holds for EF4's codes and EF5's eligibility, which use EE1's ring. EF6 avoids it by construction: its writes happen one frame later, with the key still attached.
- *Repair (no line changes):* an arm `key_regrad = head`. The ring stores the 512-d context c (fp16, 4× the logits, ≈ 1.8 M numbers per stream). At closing, the key logits are recomputed with the current key head, so the head (not the MLP) receives far-bin filing gradient. Also log the per-bin share of writes whose key carries gradient.

**F4. The K4 phase starts mid-life.**
- EF1 §5.1 and EF3 §4 switch to strict readings in the last 20 % of steps, and each says a row is a lifetime setting.
- But the streams that are alive when the phase begins carry state written under D172. For their remaining life, the test "the lasting state is invariant to his covered targets" fails, through no fault of the entrant.
- *Repair:* strict readings are drawn only for streams born after the phase starts, and the row-compliance test runs on those streams. Equivalently, reset every stream at the phase boundary. The same applies to keep codes, which start after the 15 % curriculum.

**F5. Sub-batching by reading is the wrong tool for the c_w entrants.**
- In EF1, EF4, EF5 and EF6, a strict reading costs one more LN + MLP pass. It needs no second map pass. Even EF1's (iii) is "every write quantity from c_w", with no shadow map (EF1 §8.2).
- *Repair:* in the phase, compute c_w for every stream and select per stream with `torch.where`. That costs about +25 % on the MLP share of the step (the step is bandwidth-bound on the map, so ≈ +10 % of the step), with full-batch utilisation.
- Sub-batching stays only for entrants with a shadow state (EE3; EE4 at (iii); EF2's write stream, if it is priced as a pass).
- EF3's factor of 1.45 for EF1 then falls to ≈ 1.1–1.3.

**F6. Peak memory.**

| Entrant (B, L) | Peak (mine) | Comment |
|---|---|---|
| EF1-S (64, 600) | ≈ 9 GB | as CCEE2 |
| EF1-C (64, 600) | 10–14 GB | hand-written backward / eager |
| EF1 A0 (64, 600) | 16–18.5 GB | **+1–2 GB in a strict reading means up to ≈ 20.5 GB in A0's K4-phase gate and in the last 20 % of A0's runs**, before allocator fragmentation |
| EF1 A0 (64, 1,208; checkpoint every 10) | 17.5–18.5 GB, ≈ 20 GB in the phase | |
| EF2 (128, 600) | 2–4 GB | |
| EF4 (64, 600 / 1,200) | 12–14 / 14–16 GB | eager |
| EF5 (64, 600) | 10 GB compiled, 15 GB eager; ≈ 20 GB eager at L = 1,200 (not booked) | six [B, 2, 2, 7, 65, K] per-seat tensors per step, ≈ 60 MB each |
| EF6 (64, 600 / 1,200) | 8–9 / 10–11 GB | |

*Repair for A0:* B = 48 in its K4 phase and long run, or checkpoint every 10 there, and the allocator's expandable segments. Every other entrant fits.

**F7. Per-epoch figures** (one 24-GB GPU, 1.0·10⁸ processed steps; EF1–EF3 figures are CCEE2's H6, the rest the files'): GRU 0.4–1.0; EF1-S 1.7–3.0; EF1-C 2.8–4.7; C/slot 2.0–3.5; GDN 1.4–2.4; GDN-κ 2.5–4.2; EB1 0.5–0.8; A0 and A4 4.5–8; A1′ 0.5–0.8; EF2 1.0–2.2; EF4 2.4–4.2; EF5 2.2–3.8; EF6 1.8–3.2. I find no reason to move the new designs' own figures. EF4's +20 % over C/slot for line (1) and EF6's "EE1-S plus a second map" match their multiply-add counts (≈ 32 PK and ≈ 30 PK against C/slot's ≈ 26 PK).

**F8. EF6's request for a 60–120-s loss band is feasible as a reported band, not in the primary metric.**
- **Data.** Mean interaction durations are 160–282 s by vendor and label (seamless-spec.md, measured on 400 interactions). Futures are cut at an interaction's end (harness v2).
  - A 120-s target therefore exists for roughly (D − 120)/D of frames: about 25–57 % of frames, ≈ 45 % at the mean.
  - 60 s exists for ≈ 73 %.
  - The eval_disjoint split has ≈ 1,666 interactions (≈ 100 dyad-hours), so the band has ample frames.
- **Bias.** Frames with a 2-minute future sit early in their interaction. So the band oversamples openings and middles. Its numbers are comparable **between entrants on the same frames**, not with the 2–30-s band.
- **Harness cost.**
  - The lookahead buffer grows from 600 to 1,200 frames per stream: CPU-side targets, negligible on the GPU.
  - Each step adds one horizon drawn in [60, 120] s, so n_τ goes from 4 to 5, with the four existing strata unchanged.
  - The decoder's share of the step grows by about a quarter: ≈ +2–4 % per run.
- **Fairness.**
  - EE1/EF1's G_τ is undefined beyond 60 s. The band would then reach EF1 only through the decoder, while it reaches EF6 through A(τ).
  - So the band must stay out of the primary metric and out of every cross-family rule. It is reported side by side.
  - Training on it would also move every entrant's gradients. My recommendation is to **score it, but train on it only in EF6's own nesting pair** (EF6 and N1, both with the fifth horizon), at ≈ +1 GPU-hour.
- **Verdict.** Feasible, about +1–3 GPU-hours in all, and EF3's to adopt. Without it, EF6's distinctive claim (reach beyond 60 s) is untested, as EF6 itself says (§14.2).

---

## 2. Per design

### 2.1 EF1: the map code base, final

**Strongest form.**
- The first file in the search from which one person could code the whole family.
- It has 14 modules, a 28-line pure step and eight helpers written out, 38 unit tests, one ring interface (fixed blocks, written out of place, by reference: CCEE2 H3 closed), and EE2 and EE3 entering as flags without a line (T27, T29).
- **Every CCEE2 item under my angle from round EE is answered in the text:** S1 (seat normalisation after ς, T25); the write factor once; det ≥ 1 in floating point (T26); Huber in rsqrt form; shape asserts (T30); gradcheck (T23); live = training schedule (T24); flags pruned to written code (30 map runs, counted and correct); `maps = two` coded; `write_steps = events` masking records; inn0 × m (T38).
- I traced `forget`, `gain_S`, `write_S`, `evidence`, `cert_write`, `kalman2`, `slot_C` and `var_read`. The shapes close: x = 556, r = 864, Bp [B, n_m, 2, 7, 65, J, J], and q = diag(AᵀGA) by the pair-product contraction.
- **Day-long gaps** are as stable as EE1's: γ and ρ underflow to 0, Λ̄ → Λ₀, held entries keep factor 1, and replay over a gap is one step depending only on Δt (T34).
- **Chained sessions:** the S state stays in τ's ball, Λ ≥ Λ₀, and the ceiling is stated with the factor 2.

**Can it be coded directly? Yes, after two serious repairs and two consistency repairs.** One of the serious repairs is a numerical defect that would stop every store-on run.

**Objections, each with a repair.**

**S1. `kalman_joint` produces NaN gradients at π = 0 and can fail to factorise at large π.** It is used for every J > 2: the store's A0/A4/A4′, `closing = split`, and T28.
- **The square root.** `s = pi.sqrt()` has derivative 1/(2√π), which is infinite at π = 0. G = s_i (C⁻¹)_ij s_j has a non-zero derivative in s_i at s_i = 0 whenever another writer has evidence, so ∂L/∂π_i = finite / 0. π = 0 is routine:
  - every replay slot while the store is empty, which is the first steps of **every** store-on stream after a reset;
  - unselected replays;
  - bins with nothing closing (φ = 0);
  - m = 0;
  - g_t = 0 under `gap_replay = off`.
  
  Even where π = 0 only through m (no gradient), dπ/dω · ∞ = 0 · ∞ = NaN. T23's own case "π = 0, J ∈ {2, 6, 10}" fails as written. The form comes from EE2 §8; nobody flagged it in round EE.
- **The conditioning.** π = ς/ω reaches n/ω_min = 100/10⁻⁶ = 10⁸ at a keep level beside a small learned ω. Then I + Π^½BΠ^½ has a condition number near 10⁸ in fp32, and `torch.linalg.cholesky` raises on a numerically indefinite matrix: a crashed run, not a NaN.
- *Repair (no line changes):* compute G = (I + ΠB)⁻¹Π with `torch.linalg.solve` (batched LU). ΠB is similar to Π^½BΠ^½, so every eigenvalue of I + ΠB is ≥ 1, and no square root appears. Do the J × J block in fp64: 58,240 systems of 10 × 10 per step is ≈ 0.1 GFLOP, well under a millisecond even at consumer fp64 rates.
- Keep `cholesky_ex` only as a checked fallback, with its failure share logged.
- Add to T28: π ∈ {0, 10⁸} in fp32, gradients finite. Also take the J = 2 closed form whenever only two writers carry evidence, so T27's bitwise store-off identity holds by construction.

**S2. The epoch count (F2).** "3 epochs" in §5.1 against a 1-epoch budget, a factor of about 2.7 in cost. *Repair:* F2.

**S3. `store_persistence` ψ means the opposite of EE2's, and EF1 marks it "live".**
- **EE2** (§2.3, l. 267): at each interaction start after the first, the store is **cleared with probability ψ**; ψ is in u and drawn {0, 0.1, 0.25, 0.5, 1}. EF3 follows EE2 (slice "ψ = 0, the store survives").
- **EF1:** ψ_s is "the share of the store carried across sessions (live)", and it is also in u (§2.3).
- **EF1's rule 4:** the store-loss test is "records deleted at mid-life", a third definition.
- Since EE2's decisive rule ("J-C must beat A2 and A1/A1′ under store loss") is the reason the store is trained at all, this has to be one thing.
- *Repair:* EF1 adopts EE2's definition: a per-interaction clear probability, drawn in training, in u. Rule 4 uses ψ = 1 at evaluation, as EE2 wrote it.

**S4. "Keep with a cap" is not implemented as v5 needs it, and EF1's "common" criterion is not EF3's.**
- **The clip.** Targets are clipped at ±2ℓ at dilute levels (EF1 §4), and `lived` returns clipped Y. A kept moment at a dilute level therefore writes clipped content, which fails EF3's compliance row "a moment that crosses the keep criterion writes its unclipped content".
- **The criterion on clipped targets.** EF1's keep criterion is computed on the in-step innovation of clipped targets. At ℓ = 2 (clip ±4 SD), a z beyond κ_k ∈ {6, 8} needs a small predicted spread, so keep is nearly inert there.
- **The hold mask's units.** ℍ compares |M − W₀| with the same κ_k ∈ {4, 6, 8} SD. Map entries are averages of clipped futures, so hold never fires at ℓ ≤ 4. Those draws are wasted.
- **The name "common".** EF1 calls its in-step map surprise z "common". EF3's common statistic is the shared decoder's 0.1-s surprise z̄², taken as a per-stream running percentile. Two different statistics share one name, and the whole point of a common column is comparability across entrants.
- *Repair:*
  - `lived` returns (Y_clipped, Y_raw); a writer uses Y_raw where the keep test fires, and the test reads the raw innovation;
  - ℍ's level is a running percentile of |M − W₀| (unit-free, as v5's level codes);
  - EF1's `common` becomes EF3's harness statistic, given to the step as a no-grad per-stream flag, and EF1's own in-step z becomes its `own` criterion beside EE3's.

**Minor (each with a repair).**
1. **u layout.**
   - EF1's u has 29 slots, with a K4 one-hot of 4 entries, while its §8.2 has 5 readings ((ii-a), (ii-b)). EF3's u has 28 slots with level and budget codes, n_gap and no hold bit.
   - *Repair:* EF3 owns the layout. EF1 states the map from the codes to (κ_k, n, n_k, N_keep, hold, `gap_replay`), and the one-hot grows to 5.
2. **`hw = … if cfg.strict(u) else hd`** is a Python branch on a per-stream row. *Repair:* a per-stream `where` over c_w computed for all streams in the phase (F5).
3. **The store's live cost grows without bound at `ring_seconds = ∞`, and the episodic read meets pools it never saw in training.**
   - EF1's 30–42 M multiply-adds per frame is for one lived hour; my count of the scan (3 queries × 36,000 records × ≈ 96 MACs, plus the per-block top-k masks) is ≈ 13–15 M, so the file's figure is a safe upper bound.
   - Both grow linearly: 10 lived hours ≈ 0.3–0.4 GMAC per frame (3–4 GMAC/s at 10 Hz) and ≈ 0.5 GB of store. That is fine on the desktop and heavy on a phone.
   - Training stores never exceed one session (≈ 35 min, ≈ 21 k records). Live, the top 64 of a pool 50× larger is a shift in score distribution that the standing and κ̄ never trained on.
   - *Repair:* a two-level scan (block summaries, then records in the top blocks), or the replay query at 1 Hz with cached scores. Report live behaviour beyond the trained pool size as untested, and give `ring_seconds` a live value inside the trained range as one of the operator's choices (named, not chosen).
4. **Live store parity is untested.** T24 covers the schedule only. Eviction and compaction at block boundaries can fall at a different phase live. *Repair:* T39, which runs a cached stream through live blocks at a random phase offset and checks the store's read set and replay picks against training's, bit for bit.
5. **Far-bin filing gradient (F3).** Log it; gate the arm `key_regrad = head`.
6. **`slot_C` forms [B, n_m, 2, 7, 65, J, K]**, ≈ 300 MB per tensor at J = 10. C/slot with the store on is in no plan. *Repair:* say it is unsupported, or loop over writers.
7. **A0's K4 phase peak** of ≈ 20.5 GB (F6). *Repair:* F6.
8. **EF1's own objection 1** books c_w on "15 % of steps". In a mixed batch every K4-phase step pays it. *Repair:* F5; the phase's +5–9 % then holds.

**Gradient flow.**
- `kalman2`'s hand-written backward is sound and recomputes B, G and q.
- `kalman_joint`'s autograd through Cholesky is the defect of S1.
- Huber in rsqrt form has no 0/0.
- The seat normalisation `b / b.sum().clamp_min(1)` has a subgradient at 1, which is fine.
- ℍ is boolean and carries no gradient, as intended.
- Ring logits are attached within a chunk only (F3).

**Live parity.** Passes after T24, T27 and T39: the step is pure, every input is live, and the schedule has a live twin. **Tests T23–T38:** all well aimed. T23 and T28 must include S1's cases, and T39 is missing.

**Verdict: in.** Serious 4, minor 8. After S1 (about a day of engineering) and the consistency repairs S2–S4, it can be coded directly.

---

### 2.2 EF2: two towers whose coverage is certainty

**Strongest form.**
- Still the cheapest and most directly trainable entrant: 2–4 GB at B = 128, 1.0–2.2 h per epoch, existing kernels.
- **The KDA change of variables is the round's best piece of engineering.** Line (2) becomes a per-key-channel gated delta rule on D̃ = D diag(√n̄) with keys â/√n̄ (checked to 4·10⁻¹⁵ privately). The coverage part of the log-gates telescopes within ±½ log(1/n₀) ≈ ±1.5, and n is scanned first because it does not depend on V.
- The gain's eigenvalue 1/(1 + μβs) ∈ (0, 1] is never a reflection, and its denominator is ≥ 1.
- Three exact nestings are pinned (EE5 by `gain_form = plain`; GDN at n₀ = 1; KDN by `precision_write = kdn`), with 18 tests including gradients against a sequential reference (T-K9).
- The amplification gate finally has numbers: ≤ 10× the 10-minute norm, and the 99th-percentile ρ_amp ≤ 3.

**Objections, each with a repair.**

**S1. K4 filters are "sampled per chunk"** (§7, batching), while v5 makes the reading a lifetime setting per stream.
- A reading that changes mid-stream leaves content written under another reading in V and n. The compliance test on the lasting state then fails, and the measured cost of a reading is contaminated.
- *Repair:* the reading is drawn per stream, for streams born in the phase (F4). The write pass then runs for the whole life of those streams, which is what EF3 prices (×1.5).

**Minor.**
1. **The installed kernel's assumptions.**
   - flash-linear-attention's delta kernels can L2-normalise q and k inside the kernel. That must be off here (‖k̃‖² = s ≤ 1/n₀).
   - Gates may be positive; keep them in fp32 inside the kernel's sub-chunk exponentials.
   - *Repair:* add both to T-K5, and fall back to the recurrent kernel otherwise (the file's own fallback).
2. **The keep map conflates level and decay.** Level {low, mid, high} → λ_k = ½, ½, 1, whereas v5 maps decay from the `keep.decay` bit and the level to a percentile threshold. *Repair:* level → ℓ_k as a percentile; `keep.decay` → λ_k ∈ {1 (exempt), ½ (ages)}.
3. **"The common criterion is not available in EF2"** holds only for an in-model statistic. v5's common criterion is computed by the harness from the shared decoder, without gradient. *Repair:* take it as a second precomputed flag array beside the exceedance flag; it is available at eviction time, 30 s after the moment.
4. **ρ_amp is defined "over the last hour's writes"**, but gate streams are often shorter than an hour. *Repair:* over the stream's whole history so far.
5. **Long run not booked** (H5 asks for a paired L = 1,200 run of every candidate). *Repair:* EF2 and N-plain at L = 1,200, +1.5–3 GPU-hours.

**Gradient flow.** Clean. cov_scan, kda_chunk and the read are differentiable with existing backward passes, and no hand-written backward is introduced. μ, κ_n and b_n get gradient through every in-chunk write's gain.

**Stability.**
- Over day gaps: F's increments over a gap use the slow ρ (≈ −24 per day at 1/h), with no fp32 trouble.
- Over chained sessions: n stays in [n₀, 1]; V is non-expansive in the n̄-metric but not bounded across metric drift. The file says so, and the gate watches it.

**Live parity.** Passes, through test (a) (chunk kernel against the sequential reference, which is the live path).

**Verdict: in.** Serious 1, minor 5.

---

### 2.3 EF3: harness v5

**Strongest form.**
- It catches up with everything round EE found:
  - one monotone dilute function, with "off" overriding everything;
  - one keep code mapped per entrant, with a joint keep × cap rule ("kept moments are written unclipped; the rest is capped"), which is better than CCEE2's "nowhere" because it trains both;
  - a keep-criterion column, and one common statistic owned by the harness and defined for every entrant, baselines included;
  - the erasing-or-overlaying row;
  - the K4 phase at equal shares, with a bias run that is never cut;
  - the representable slice (CCEE2 H4) with its values listed;
  - the ring interface;
  - row-compliance tests that make "not implemented" a reportable outcome;
  - an entry template for new designs.
- Its assumptions are marked [B1]–[B5], so they can be checked. That is the right form for a file written in parallel with the files it tabulates.

**[B1]–[B5] against the files.**

| | Assumption | Against the file | Holds? |
|---|---|---|---|
| B1 | EF1 imports EE1's modules; A2 ≡ EF1-C | T27 | **yes** |
| B1 | EE3's keep mask in `write_S` | `hold.py`; `write_S` masks ℍ | **yes**, but EF3's tables then **omit it for EF1**: §3.2 says "no hold" and "No protection from later overwrites"; §3.3 says `keep_vs_drain` is n/a; §3.4 says "erase only, overlay none". EF1 has a hold coordinate with `keep_vs_drain` exempt/reaches, and an overlay side (held entries and store records) |
| B1 | `maps = two` coded; c_w; seat-normalised S keep; `read_corr` per form; ν_d ≥ 1; one ς for EE2 | EF1 §2.2, §8.2, `gain_S`, where-list | **yes** |
| B1 | every keep × cap combination defined | EF1 where-list | **defined, but not as v5 needs**: the kept content is clipped (EF1 S4) |
| B1 (§3.7) | "if EF1 makes replay a function of the gap's length, this sentence is replaced" | EF1: a gap is one step, `gap_replay` bit, g(log Δt) | **EF1 did. So n_gap ∈ {0, 1, 8, 32} must leave §2.2, §3.7, §3.12 and §6;** the slice value becomes `gap_replay = off` |
| B1 (§3.10) | ψ as EE2's clear probability | EF1 ψ_s = share kept, "live" | **no** (EF1 S3; the file to change is EF1) |
| B1 (§7) | EF1 full runs S, C, GDN, GDN-κ, EB1, ν = ∞ | EF1 adds **C/slot** as a full run | **no**: +2.0–3.5 GPU-hours (EF3's own trigger already says so) |
| B1 (§7) | EE2's gate includes `key_source = stream`, `map_items = columns` | EF1 pruned both (no code path) | **no**: gating arms with no code |
| B1 (§5) | phase 0 runs EF1's T1–T26 | EF1 has T1–T38 | **no**: run all 38 (+ T39) |
| B1 (§3.5) | EF1's (iii) is a shadow at ×2 | EF1 (iii): every write quantity from c_w, no shadow map | **no**: ≈ ×1.1–1.3 (F5) |
| B2 | "learned ≡ off" in EF2 | EF2: at learned the eviction gate acts freely on flagged entries; at off it is overridden to 1 | **no**: learned ≠ off in EF2 |
| B2 | dilute = clip at ±ℓ on the write stream | EF2: the harness's data clip at ±2ℓ | **no** (one of the two must change; I recommend ±2ℓ, the data clip shared by everyone) |
| B2 | keep as reserved columns with unclipped value; drain not drawn; B = 128; (i) rates from the read stream; word clause at 1 | EF2 §5 | **yes** |
| B2 | K4 reading per stream lifetime | EF2: filters per chunk | **no** (EF2 S1) |
| B3 | EE3 as written, with repairs | EE3's map is now an EF1 setting; its SSM reader stays separate | **yes** |
| B4, B5 | EE4 unrevised; files' rules with the level clause replaced | — | **yes** |

**Is the first wave's ≈ 120 GPU-hours (central) consistent with EF1's 61–107 (central 82)? Yes, once scope is matched.**
- **EF3's share for EF1 + EE2:** gates 6–14 (EF1 3–7.5, EE2 2.7–4.8, part of the K4 gates), full 21–37, K4 phase ≈ 2.5–5, bias run 4–7, seeds 21–38, long runs 8–15. That is **≈ 60–115**, which agrees with EF1's 61–107 to within ≈ 5 % at the centre.
- **The other ≈ 38 central** is scope EF1 does not book: the third candidate's gate, full runs, extras-off and K4 share (≈ 12–20); the GRU and four general baselines with their gates (≈ 3–6); harness phase 0 (2–2.5 against EF1's 0.3–0.5); evaluation with the slice (6–9 against 1.5–2.5).
- **Both books are 1 epoch (F2).**
- **The new designs' own budgets** (EF4 23–40, central 31; EF5 17–30; EF6 19–34) each omit the K4 phase and, in EF5 and EF6, the H5 long run. Add ≈ 2–6 each.

**Objections, each with a repair.**

**S1. The configuration tables misdescribe EF1, and the code layouts do not meet** (the B1 rows above): no hold, n/a drain, erase only, n_gap, ψ, the u layout, EF1's "common" criterion against v5's, and keep levels in SD against percentiles. As written, EF1 cannot implement v5's keep draw or its compliance rows, which was CCEE2's EE6-S1 again.
- *Repair:* re-tabulate EF1's columns from EF1 as written: hold and its `keep_vs_drain`; overlay through hold and the store; `gap_replay` instead of n_gap. EF3 owns the codes, and EF1 states the map from the codes to its parameters (EF1 S4, minor 1).

**S2. τ_max and the epoch count are not stated (F1, F2).**
- A harness that does not fix the loss horizons or the length of a full run is not sufficient: two entrants as written train to 60 s and three to 30 s.
- *Repair:* state τ_max = 60 s for every entrant (the primary metric stays at 2–30 s) and 1 epoch with the second-epoch trigger. Adopt EF6's 60–120-s band as a reported fifth horizon (F8).

**Minor.**
1. **Mid-life K4 phase (F4).** Strict readings only for streams born in the phase.
2. **Sub-batching (F5).** Use c_w for every stream with a per-stream `where`, for entrants without a shadow state. The 1.45 factor falls to ≈ 1.1–1.3, and §9 risk 3 (utilisation at B/4 = 16) disappears for them.
3. **Gate arms without code.** Drop `key_source` and `map_items` from EE2's gate.
4. **Template (§10).** Add one row "own bounds rows", so that EF5's `volatility_bounds`, EF6's `retention_bounds`, EF4's `cause_birth` and EF1's `gap_replay` are tabled. Add one row for the entrant's keep statistic (EF4 `keep_stat`, EF6 `keep_statistic`).
5. **A0's peak in the phase** (≈ 20.5 GB; F6). §7.1's "16–18.5" should carry it, with the repair.

**Sufficient?**
- After S1 and S2, yes for EF1, EF2, EE2 and EE3.
- EF4–EF6 enter through §10 and fill it.
- The three new files each wrote "never with a dilute level" (EF4, EF5, EF6). EF3's joint rule replaces that, and each needs the unclipped-Y path of EF1 S4.

**Fair?** Yes. The slice, the every-level rule and the bias run are right. Their one residual lean is the slice value n_gap = 0, which becomes `gap_replay = off`. That still matches "a baseline carries its state across a gap without computing during it".

**Consistent with the files?** Not yet (S1). The repair is a re-tabulation again, not a redesign.

**Verdict: in, as a specification.** Serious 2, minor 5.

---

### 2.4 EF4: a new cause instead of overwriting

**Strongest form.**
- **For training, the best new design of the round.**
  - It is EE1-C/slot plus a responsibility: line (2) in natural parameters equals EE1's two slot lines (privately checked to 1.8·10⁻¹⁵), and T2 imports EE1's code for the nesting.
  - No solve and no hand-written backward: everything is einsums, softmax and elementwise operations.
  - Evidence is conserved (Σ_j a_j = 1), and every M_pj stays in the hull at any α, rate, gap or order.
  - A gap is one step.
  - Its state is smaller than EE1's (0.33 M numbers).
  - It peaks at 12–14 GB and costs 2.4–4.2 h per epoch.
- **Its distinctive claim is testable inside the 2–30-s band**: "keeps the old association beside the new and returns to it". The return slice is defined on frozen embeddings, identical for every entrant, and names nothing.
- It shares its decisive nesting run (C/slot) with EF1.

**Objections, each with a repair.**

**S1. Its slow, decisive quantities are trained mostly outside the 60-s window.**
- α, the count kernel and the temperatures decide births. Births pay off only when a context **returns** after something else, typically minutes later or across a gap.
- Within L = 600 the gradient reaches that payoff only through sampled gaps inside a chunk. The codes that file far bins lose their gradient at chunk boundaries at decimation 1 (F3). The same holds for EE1's rates, which the file cites, but EF4's claim rests entirely on it.
- *Repair (no line changes):*
  - book the paired L = 1,200 run of EF4 and C/slot in the first wave (already in EF4's own plan, 4.4–7.7 h), not as a reserve;
  - add the `key_regrad = head` arm for the code head (F3);
  - make the gate's alive condition "births per lived minute in (10⁻³, 10)" also report births **at returns**: births whose cause is chosen again after ≥ 60 s.

**Minor.**
1. **Keep and v5.** "Never with a dilute level", keep levels in absolute SD, and u in ℝ^13 all need v5's codes, the joint rule and unclipped Y for kept moments (EF1 S4's `lived` path).
2. **Missing budget items.** The K4 phase is not booked. (iii) is a shadow of the write half (≈ ×2 there, ≈ ×1.4 on the step), so book its phase share (≈ +1–2 h) and the bias sentence.
3. **`torch.compile` with CUDA graphs per chunk** unrolls 600 steps, which compiles slowly and can fail under checkpointing. *Repair:* compile `cause_step` only, with graphs per checkpoint segment of 25 steps.
4. **Pool exhaustion** is logged but not gated. *Repair:* add "fewer than K − 4 live causes" to the gate, as the alive condition already states, and log it per stream length.
5. **A sharp softmax over 194 squared terms.** The temperature start of about eight effective rows is right; also log the gradient norm reaching the code head per bin.

**Gradient flow and stability.**
- Gradients flow through the responsibilities into the codes, α, temperatures, ω, W₀, Λ₀ and rates.
- log(ñ + α/K) has derivative ≤ K/α at an unborn cause: large but finite.
- Λ ≥ min(Λ₀, Λ) > 0, so log Λ̃ and 1/Λ are safe.
- fp32 natural parameters are fine: H/Λ loses at most ulp × M.
- Day gaps: exact. Chained sessions: counts are bounded by forgetting, and unbounded only at r_min = 0, as EE1-C.

**Live parity.** EE1's schedule and ring, so it passes once T24 is imported (EF4's tests omit it). *Repair:* add T24 to EF4's list.

**Verdict: in.** Serious 1, minor 5. **My pick among the new designs for the first wave.**

---

### 2.5 EF5: changeability as state

**Strongest form.**
- A slot write whose gain is the steady-state Kalman gain at the association's own lived log-volatility. κ(x) is a closed form and named.
- The OU identity ties lifetime and spread to that volatility.
- A three-factor rule writes the volatility, with the ring as an exact eligibility.
- Everything is elementwise: no solve and no hand-written backward. The hull bound holds with the seat normalisation built in, `sqrt_safe` guards π = 0, and ∂κ/∂A → 0 smoothly.
- It is `second = vol` in EF1's code base.

**Objections, each with a repair.**

**S1. Under `off`, one unflagged glitch can wipe associations for minutes, and the loss's answer is to collapse μ everywhere.**
- At `off`, (ςZ)² − 1 is unbounded. A 20-SD frame that passes QC adds μ · e · K · 399 ≈ +20 to A at μ = 0.05, and up to the clamp of 30 for larger frames.
- Then e^A/2S₀ makes the OU factor ≈ 0 at the next step, so that association's content is erased. It stays erased until A relaxes at r_A ≈ 1/10 min.
- The cheapest way for the loss to avoid this is μ → 0, which is EF5's own O4 (collapse to VOL-off) for a trainability reason, not a modelling one. "Off" is drawn on a fifth of the streams.
- *Repair (a form, not a bound on one moment's content; CCEF3 should confirm the reading):* the arm `vol_pe = log`. The volatility prediction error becomes the centred log-χ² error, log((ςZ)² + ε) + 1.27. Its growth per moment is logarithmic (a 20-SD frame adds μ · 6), its expectation is still 0 at calibrated A, and the content write at "off" is untouched. Gate it against the squared form. Report "A at the clamp" per level.

**Minor.**
1. **Memory and the long run.** 15 GB eager at L = 600 and ≈ 20 GB at L = 1,200 (F6); the H5 long run is not booked. *Repair:* `torch.compile` (10 GB) or checkpoint every 10; book the pair (+4–7 h).
2. **Keep and K4.** "Never with a dilute level", absolute κ_keep and u in ℝ^11 must follow v5's codes and joint rule. The K4 phase is not booked (+1–2 h).
3. **The decisive VOL-off comparison** is made at 2–30 s within 60-s truncation, so changeability earns most of its gradient through the read V. That makes its second gradient (through later gains, §4.4) hard to tell from a calibrated spread. *Repair:* the arm `read = none` is decisive for that claim, not only a design arm.
4. **The ring:** EE1's functional ring [B, 640, 2, 128] is H3-compliant. It becomes EF1's blocks when hosted there.

**Live parity.** EE1's schedule; passes with T24 imported.

**Verdict: in.** Serious 1, minor 4.

---

### 2.6 EF6: a map of discounted futures

**Strongest form.**
- **The most trainable map in the search.**
  - It has no ring, no closing schedule, no gather, no `lived` buffer and no solve.
  - Its state is 0.23 M numbers; it peaks at 8–9 GB and costs 1.8–3.2 h per epoch.
  - In the slot form the step is an averager. The hull holds at any discount, V ≥ 0, and the one-step Jacobian is entrywise non-negative with row sums ≤ 1, **so backpropagation through the map cannot blow up** (T16).
- **Every write's key is attached** one frame later, so it removes F3 by construction.
- **Live parity is trivial** (nothing is precomputed), and a gap is one step.
- The non-detached bootstrap is the right call. The TD error is not the loss; the Monte-Carlo likelihood is, and it is what trains keys toward predictive sufficiency.

**Objections, each with a repair.**

**S1. Its decisive test cannot see its distinctive gain.**
- N1 compares at 2–30 s, where lived box targets are exact and bootstrapping is biased by aliasing. The file predicts a tie or a small loss there (§12).
- What EF6 adds (reach past 60 s, learned discounts beyond the loss) gets gradient only through Π into the decoder and through gaps. At τ_max = 30 s, A(τ) has essentially no use for τ_h ≥ 100 s, so those discounts are untrained.
- *Repair:* the 60–120-s reported band (F8), with EF6 and N1 trained on the fifth horizon (+≈ 1 GPU-hour), and a carry-across-gaps metric at the longest horizon. Until then, EF6 is booked in the second wave.

**Minor.**
1. **Unbounded variance under `off`.** V's target δ² is unbounded at "off": a 50-SD unflagged frame puts ≈ 2,500 into one slot's V, which then mutes later surprises there until retention returns it. *Repair:* log V's 99.9th percentile per row group per level. It is bounded by the hull of f, so nothing diverges.
2. **The fit of A(τ).** It is ill-conditioned (the file's own §14.3). *Repair:* the softmax-mixture arm at the gate, not only by trigger.
3. **K4 phase not booked;** (ii) also moves the bootstrap key into c_w. Book ≈ +1–2 h.
4. **`torch.compile` with CUDA graphs per chunk:** as EF4 minor 3.

**Verdict: in.** Serious 1, minor 4.

---

## 3. One most promising, one boldest

**Most promising: EF1.**
- It is the only design in the search that is a code base for others: EE1, EE2, EE3's map and, as settings, EF4 (`second = cause`), EF5 (`second = vol`) and EF6 (`target = td`, `rows = discounts`), each without a line added to the others.
- Its remaining defects are one numerical fix (S1), one budget sentence (S2) and two consistency fixes (S3, S4).
- One code base, frozen and tested, is what a single desktop can actually run.

**Boldest: EF6.**
- It removes the delay the whole map line was built around: no ring, writes at the next frame, learned horizons up to a day.
- It replaces the target itself with the memory's own next forecast.
- Its trainability is the best of the maps, and its claim is the one the current harness cannot score without F8.

---

## 4. Joins and special cases (each at most three equations)

- **EF1 hosts EF4, EF5 and EF6 as settings** of one code base: one layout, schedule, `lived`, ς, c_w and tests. This is an implementation join, not one operation. Each keeps its own three lines.
- **EF6-C: TD on EE1-C's slot lines** (M, Λ, read; EF6 §13). This is EF1's C/slot with `target = td` and k_{t−1} as the key. It is three lines and **the cheapest way to test bootstrapping with certainty**: one flag in EF1, sharing every C/slot run.
- **EF4 with a TD target.** EF4 line (2)'s y replaced by EF6's bootstrapped y (EF4 §13) is three lines: a latent-cause successor map. It is listed for EG; it is not a training pick.
- **EF2 ≈ EF1 C/delta with a bounded convex count** in place of the separately stored Λ. They are kin and do not join (a fourth state).
- **EE1-C/slot ⊂ EF4** (T2) and **⊂ EF5** at `vol_line = off` with A₀ as the rate (VOL-off, up to the gain map).
- **Refused (more than three assignments):** EF4 + EF5 (M, A, births, read); EF5 + EF6 (V and A); EF2's coverage inside EF1 (as in round EE).

---

## 5. For training on the home desktop (proposed, not decided)

**Picks from all rounds since EA:**

1. **EF1, map family** (EE1 as repaired): S, C, C/slot, the better of GDN-λ/γ, GDN-κ, EB1, ν = ∞. **The store arms (EE2 reduced: A0, A4, A1′) are gated in the first wave**; their full runs move to the second wave unless the gate shows A0 over A2 by more than the GRU's seed spread. A0 is the costliest entrant (4.5–8 h per epoch, ≈ 20 GB in the phase), and its decisive rule needs S3 fixed first.
2. **EF2** (EE5-K) with N-plain, N-kdn, N-window, N-lin, N-count-off and N-full. It is the cheapest, runs on existing kernels, and is the fastest end-to-end check of the harness.
3. **EF4**, run inside EF1's code base as `second = cause`, with no births and prior-only filing. It shares the C/slot nesting run.

**Why EF4 over EE2 reduced or EE3 as the third:**
- It is cheaper (7.2–12.6 against 9.5–16.8 for full runs), at a lower peak (14 GB against 20.5), with no J × J solve.
- It nests the shared C/slot run exactly.
- Its claim is testable at 2–30 s on a label-free slice.
- EE3 still needs its unwritten kernel (eager 20–35).

**Budget, first wave** (one 24-GB GPU; 1 epoch per full run; F7's figures; estimates):

| Phase | What | GPU-hours |
|---|---|---|
| 0 | caches, live-rebuilt text, statistics; leak test; EF1 T1–T39 (with S1's cases), EF2's 18, EF4's 14 (+ T24); row-compliance tests | ≈ 2–2.5 |
| 1 | GRU gate (2 seeds × 2 lr, β check) | ≈ 0.3–0.4 |
| 2 | Gates: EF2 ≈ 20 runs (1.5–2.8); EF1 map 30 runs (3–7.5); EF1 store 9 runs (2.7–4.5); EF4 ≈ 12 runs (1.8–3.0); K4-phase gates (0.6–1.5); general baselines (0.3–0.6) | ≈ 10–20 |
| 3 | Full, 1 seed: GRU (0.4–1); EF1 map 7 runs (13.7–23.3); EF2 family (9–15); EF4, no births, prior-only (7.2–12.6); Mamba-2, GDN, TXL, WST (2.1–4.2) | ≈ 32–56 |
| 3′ | K4 phase in the last 20 % (c_w per stream, F5; EF2 at its ×1.5) | ≈ 2–5 |
| 3″ | Bias run: EF1-C, K4 over the whole run | ≈ 3.5–6 |
| 4 | Extras off (EF2) | ≈ 1–2.2 |
| 5 | Seeds (2 more) for the two best candidates' main arms and nesting arms, the GRU and the best baseline | ≈ 17–30 |
| 6 | Paired long runs (L = 1,200): EF1-S with EB1; EF4 with C/slot; the GRU | ≈ 7–13 |
| 7 | Evaluation: every level of every row; the slice; the 60–120-s band; the return slice; the bias sentence | ≈ 6–9 |
| **Total** | | **≈ 81–144, central ≈ 110 (about 4.5 days)** |
| Lean | seeds for the single best candidate, its nesting arm and the GRU only; no store gate | **≈ 70–125, central ≈ 95** |
| Second wave | EE2 store full runs (A0, A4, A1′, a seed, the long run at L = 1,208) ≈ 19–34; EF6 with the band ≈ 21–37; EF5 with `vol_pe = log` ≈ 21–36; EE3 eager ≈ 20–35; EE4 lean ≈ 16–24 | as the first wave's results direct |

**Run order.**
1. **Phase 0.** Nothing trains until every unit test and row-compliance test passes, including:
   - EF1's T23 and T28 with π ∈ {0, 10⁸} in fp32, T27 bit for bit, T24 and T39;
   - EF2's T-K5 on the installed kernel;
   - EF4's T2 and T24.
2. **GRU gate.** It fixes β for every entrant.
3. **EF2's gate:** existing kernels, the harness end to end.
4. **EF1's map gate.** EF4's gate after EF1's C/slot passes, since T2 imports it. EF1's store gate after EF1-C passes, timing the LU solve. Then the general baselines' gates.
5. **Full runs:** GRU → EF1 (C, S, GDN-κ, the better GDN, C/slot, EB1, ν = ∞) → the bias run → EF2 family → EF4 (EF4, no births, prior-only) → baselines. The K4 phase applies to streams born in the last 20 %.
6. Extras off; seeds; paired long runs.
7. **Evaluation** on `eval_disjoint` test, after all selection on dev.
8. **Second wave by the first wave's results.**
   - EE2's store if its gate margin holds.
   - **EF6 after F8 is in the harness.**
   - EF5 with `vol_pe = log`.
   - EE3 when its kernel exists; EE4 lean.
   - Substitution: if EF4 fails its gate, EE2 reduced takes its place.

**Against EF1's 82 and EF3's 120 (central):** mine is ≈ 110, because EF4 replaces EE2's full runs (−≈ 4) and the K4 phase is cheaper without sub-batching (−≈ 2–3). It adds C/slot and EF4's long run. **At 3 epochs (F2) every figure here would nearly triple.**

---

## 6. Slots for round EG (a deepening round)

**If EG starts before 2026-12-23 03:00 KST: 6 designers, 3 critics.**

| Slot | Deepens | Task |
|---|---|---|
| EG1 | EF1 | **The code base, frozen for training:** S1 (LU solve, fp64 block, `cholesky_ex` fallback, T28 cases); 1 epoch with the trigger; ψ as EE2's clear probability; unclipped Y for kept moments, hold level as a percentile, v5's common flag; u by v5's layout; T39 live store parity; the `key_regrad = head` arm; A0's phase at B = 48; host EF4 (`second = cause`) and EF6-C (`target = td`) with their tests |
| EG2 | EF2 | **Two towers, training-ready:** K4 reading per stream lifetime; kernel flags in T-K5; keep map by v5's codes; the harness's common flag accepted; ρ_amp over the stream's history; the L = 1,200 pair |
| EG3 | EF3 | **Harness v6:** re-tabulated from EF1 and EF2 as written (hold, overlay, `gap_replay`, ψ); τ_max = 60 s and 1 epoch stated; the 60–120-s reported band; the K4 phase for streams born in it; c_w by per-stream `where`; EF4–EF6 entered through the template with their bounds rows; the budget of §5 |
| EG4 | EF4 | **A new cause, training-ready on EF1's code:** v5 keep with the unclipped path; K4 phase and (iii) priced; births at returns as an alive statistic; per-segment compile; the code head's `key_regrad`; a ruling-ready statement of the η count |
| EG5 | EF6 | **The TD map, scorable:** the band and a carry-across-gaps metric; the softmax-mixture A(τ) at the gate; EF6-C (TD on EE1-C/slot) as the main arm beside the averager; V logged per level; K4 phase priced |
| EG6 | EF5 | **Changeability, robust:** the `vol_pe = log` arm with its centring derived; `read = none` decisive for the gain claim; the L = 1,200 run and compile; v5 keep and K4 |

**If EG starts after 2026-12-23 03:00 KST: 2 designers, 1 critic.**

| Slot | Deepens | Task |
|---|---|---|
| EG1 | EF1 + EF3 | **The code base and harness v6 in one file:** EG1 and EG3 above (S1, F1–F5, the re-tabulation, the band, the budget) |
| EG2 | EF4 | **A new cause on EF1's code base:** EG4 above, written as `second = cause` with its tests imported from EG1 |

The single critic covers mathematics, trainability and the principles checklist together. The trainability items to carry are EF1 S1–S4, F1–F8 and the budget table of §5.

---

No experiments, training, simulations or data access were made for this review; every figure is arithmetic from the files' stated shapes. No operator switch is decided. The harness choices proposed here (τ_max, the epoch rule, the reported band, the K4 phase for newly born streams, c_w by per-stream selection, ψ's definition taken from EE2) are engineering choices for the build, not switches. No fixed text for Claude is proposed.
