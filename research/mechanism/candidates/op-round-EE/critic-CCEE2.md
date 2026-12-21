# Critic CCEE2, round EE: trainability and implementability

Critic CCEE2, 2026-12-21 (written about 19:50 KST). Angle: whether EE1 can now be coded directly as written (modules, flags, tensors, the forward pass, the unit tests, the out-of-place ring and the precomputed closing schedule), and whether every defect CCED2 or the other ED critics found under this angle is truly fixed; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24-GB GPU, live parity; whether EE2–EE5 fit EE1's frozen layout and interfaces; whether EE6 (harness v4) is sufficient, fair and consistent with EE1–EE5; the total budget and the run order.

**Read:** 00-brief.md (EE), including its Rules and Critique sections; problem-core-operation.md (the 2026-12-21 section); Report 129; critic-CCED2 (my ED critique, whose facts G1–G9 and items S1–S3 I check here); the harness lineage (EB6 §3–§6, the v2 amendments in the EC brief, the v3 amendments in the ED brief); training/data/README.md and training/data/loader.py, for shapes only; EE1–EE6 in full.

**No data was opened. Nothing was trained, simulated or run. I made no private checks.** Memory and time figures below are my arithmetic from the designs' stated shapes. They are estimates, not measurements, and not evidence.

---

## 0. Facts that bind several designs (cited below as H1–H8)

**H1. `keep_singular` now exists in all five designs, in five parameterisations, and EE6's table says "none" for three of them.**

| | What is kept | Levels drawn | Drawn with a dilute level? |
|---|---|---|---|
| EE1 | evidence (C: the moment counts as n confirmations) or gain (S: 1 − (1 − β)^n) beyond a surprise κ | unset ½; (κ, n) ∈ {(4, 10), (4, 100), (6, 100)}, only inside the ℓ = ∞ mass | **never** |
| EE2 | ring records exempt from eviction | unset 0.4; {99th, 99.9th, 99.99th} percentile × N_keep {16, 64, 256}; plus **`ages`** {learned hazard, none} | yes (independent) |
| EE3 | map entries held (no overwrite, no decay) beyond λ_k SD | λ_k ∈ {∞, 8, 6, 4} with p (0.4, 0.2, 0.2, 0.2) × n_k ∈ {1, 4, 16} | yes |
| EE4 | slot-groups exempt from overwrite beyond a level in value units | unset ½; level {0.25, 0.5, 1} × N_keep {8, 32, 128} | yes |
| EE5 | 4 reserved columns per head, written only by flagged entries | λ_k ∈ {0, ½, 1} with p (0.5, 0.25, 0.25) × ℓ_k ∈ {4, 8} SD | yes |
| **EE6 §2.3** | "none" for EE1, EE4 and EE5; EE3 as a mask parameterised by percentile × N_keep; no `ages` | unset 0.4; percentile × N_keep | independent |

- Each keep side is design-internal, so the data stay identical across entrants. But EE6's single per-stream draw cannot be applied as written to any entrant except EE2. EE1's rule "never with a dilute level" also contradicts EE6's independent draw.
- *Repair (harness, no line changes):* EE6 owns **one keep code per stream** from the data seed: unset (0.4), else a level code {low, mid, high} × a budget code {small, mid, large}, plus EE2's `ages` bit. Each file states a fixed map from the codes to its own (κ, n), (λ_k, n_k) and so on, exactly as each maps ℓ. One joint rule for keep × ℓ for every entrant: either keep is allowed at dilute levels everywhere, or nowhere. I recommend "nowhere": one moment is either kept or diluted, never both. That matches EE1, and it is the reading CCED3 G1 gave. EE6's table is then written from the files.

**H2. The off/learned split and the "learned" mapping differ.**
- EE1 and EE3 split the ℓ = ∞ mass ½/½ (0.2 each). EE2 and EE6 use 0.25/0.15.
- At dilute levels EE1 uses the Huber factor only (ν unused). EE3 uses ν = ℓ² only. EE2 uses ν = ν_R = ι² **and** the Huber cap h_ι on the same writer, which is two bounds on one moment, against EE1's and CCED3's "no bound acts on top of another". EE6 §2.2's EE1-C row says "cap ℓ; ν = ℓ²", which is not EE1's map.
- *Repair:* one split, owned by EE6 (either is fine; the data are the same). At a dilute level each file uses one bound: EE1 Huber, EE3 ν = ℓ², EE2 the Huber factor alone with ν = ν_R neutral (or ν = ℓ² alone, but not both). EE6's table copies each file's map.

**H3. Two ring interfaces, and one of them stores a buffer per checkpoint boundary.**
- EE1 keeps a **fixed-size ring** [B, R, 2, K], written out of place by `torch.where` at position i mod R. Each step copies the ring once (21 MB at B = 64, about 0.05 ms at 1 TB/s), and a checkpoint boundary holds one 21-MB version. That is cheap and correct.
- EE2, EE3 and EE4 (and EE6 §3.5) use an **append-only tensor grown by concatenation** inside the chunk loop. Every activation-checkpoint boundary then keeps its own, ever larger, version as a segment input:
  - EE3 at B = 128: about 24 versions of [128, 640 + t, 2, 128] fp16, ≈ 2 GB not in its table (it counts 0.3 GB);
  - EE4 at B = 256 with keys stored dense in fp32 for the window prefix sums: about 26–34 versions of ≈ 0.35–0.45 GB, **≈ 9–14 GB** on top of its 9–10 GB (see EE4 S1);
  - EE2: a session-resident store, so the same holds per boundary unless the chunk's records are kept as a list.
- *Repair (one interface for every map and event entrant):* EE1's fixed ring written out of place, positions i mod R, the schedule emitting ring positions. Where a design needs a longer store (EE2) or windowed prefix sums (EE4), keep the chunk's records as a **list of fixed blocks** (no concatenation), with per-block prefix sums and a carried offset. A boundary then holds references, not copies. EE6 §3.5 adopts this form.

**H4. The primary metric over the training mixture handicaps candidates against baselines.**
- EE6 rule 3 computes the primary metric over evaluation streams that carry the training mixture of operator rows. Half of the streams have `k4_write` < 1 in some group, most have `self_write` < 1 at some draw, and 40–60 % carry a keep level. Candidates obey these rows. The GRU, Mamba-2, GDN, TXL and WST cannot represent them and always learn from him.
- Rule 2 (a candidate against its own nesting arm) is fair, because both carry the rows. Rule 5 (across families and against baselines) is not.
- *Repair:* cross-family and baseline comparisons are scored on the **baseline-representable slice**: `k4_write` = 1, `self_write` = 1, keep unset, K4 = D172, with the shared ℓ draw scored on unclipped targets (EE6 §3.1). Restrictive settings are reported within family. The files' "headline at ℓ = ∞" (EE1, EE2, EE3) is then replaced by EE6's unclipped scoring over the ℓ mixture, with every level beside it. That is what CCED2 ED1-minor 3 asked for, done better.

**H5. K4 readings (i) and (ii) need a write context that EE1 and EE3 do not build.**
- EE6 §2.4 reads "weight" in (i) as every gain, evidence, replay and eviction weight, so (i) and (ii) need a write context c_w with his covered groups masked.
- EE1's gains, ω, ν and keys are heads of one context c that reads both people's innovations. Its u (11 numbers) has no reading or scope code. EE3's gates read z, which integrates his inputs over time, so its c_w is a **shadow z**: about ×2, not EE6's "+30 %".
- *Repair:* EE1 adds `write_context` in `context.py`: a second LN + MLP pass on x with his covered groups and innovations masked, feeding the gain, evidence and (under (ii)) ring-logit heads; u gains the reading and scope codes. EE3 prices (i)/(ii) as a shadow z (×2 in the K4 phase). EE2 inherits EE1's. EE6 re-prices EE3's K4 phase.

**H6. Per-epoch figures, reconciled** (my estimates from the files' shapes; one 24-GB GPU):

| Entrant | B | File's figure | EE6's figure | Mine | Peak (mine) |
|---|---|---|---|---|---|
| EE1-S | 64 | 1.7–3.0 | 1.7–3.0 | 1.7–3.0 | ≈ 9 GB |
| EE1-C (moment-matched, pooled) | 64 | 2.8–4.7 | 2.6–4.3 | 2.8–4.7 | 10 (hand backward) – 14 (eager) |
| EE1 GDN-λ/γ, slot forms | 64 | 1.4–2.4 (S/slot 1.7–3.0) | 1.4–2.4 | as file | ≤ 9 |
| EE2 A0 (joint J = 10) | 64 | 3.9–6.9 | 3.5–6.5 (scalar gain assumed) | **4.5–8** | 16–18.5 |
| EE3 | 128 fused / 64 eager | 0.65–1.3 (fused) | 1.5–3 | **1.7–3.0 eager; 0.65–1.3 only once the kernel exists** | 9–10 (B 128 fused); ≈ 12 (B 64 eager, ckpt 10) |
| EE4 (middle rate) | 256 | 1.2–2.5 | 1.3–3 | 1.2–2.5, re-priced after stage 0 | 9–10 fused; **up to ≈ 20+ with H3 unrepaired** |
| EE5 (write pass on ~½) | 128 | 1.2–2.0 | 0.9–2.2 (B 256) | 1.0–2.2 | 2–4 |

**H7. Two GRU pairings.** EE4's family runs 60-s observed chunks (600/k steps), every other entrant 600 processed steps (60–180 s). H5 only asks equal truncation within a pair, so this is fair, but it needs two GRU runs. EE6 lists both. It adds about 0.4–1 h.

**H8. What CCED2 found in ED1 is fixed in EE1.** The ledger is §1.1 below. Two new code defects (EE1 S1 and a minor numerical one) are introduced by the new keep side.

---

## 1. Per design

### 1.1 EE1: the map code base, frozen

**Count and length.** Each setting and write form is three display lines and three assignments: (M, S, read) and (M, Λ, read). M̄, U, Λ̄ and G are underbraced, not stored. In the slot form of C, line (1C/slot) divides by Λ_t of (2C/slot), which is computed first; that is two assignments, not a hidden third.
- **Against ED1** (EE1's token count, one convention): (1S), (2S) and (3) identical; (1C) one token shorter with G named; (2C) two tokens longer (the moment-matched form). **S the same, C +1 %.** The slot line sets are 10–12 % shorter than their delta sets.
- **The where-list is four items longer** (φ, the singular-evening factor ς absorbing ED1's Student-t weight and Huber cap, n_eff^ψ in V, ē in the noise head). Each was asked for by an ED critic or the brief. §14 lists which leave once an arm is decided.
- The count is honest. **Same length as ED1 in its lines.**

**Strongest form.**
- The first file in the search that a person could open and start coding from: ten modules; **26 flags** (the §2.2 table has 26 rows, not 23); one `OperatorRows` of 11 numbers; every tensor with shape and dtype; a 27-line `map_step` plus seven helpers written out; 22 unit tests that each pin a nesting, an identity or a guard.
- I traced `map_step`, `forget`, `gain_S`, `write_S`, `evidence`, `kalman2_mm`, `slot_C` and `var_read` line by line. The shapes close: x = 128 + 128 + 130 + 64 + 14 + 18 = 482; r = 3 × 7 × 16 + 512 = 848; the 2 × 2 closed form G = Π(I + BΠ)⁻¹ matches its symbols, det ≥ 1 by Cauchy–Schwarz in exact arithmetic, and q and the certainty divisor match (2C); `slot_C`'s permutes give [B, 2, 7, 65, 2, K] as claimed.
- Equal state between settings and write forms (two P × K matrices). The slot forms are hull-bounded and nest X3 B2 and ED4's map exactly.
- **Day-long gaps are stable in fp32 in both settings.** S: γ underflows to 0, φ₁ is safe, and the clip is idle because σ ≤ 1 and τ is static. C: ρ → 0 gives Λ̄ = Λ₀ and M̄ = W₀, with no division by zero. Rates are held over the gap; a gap equals its substeps (T12).
- **Chained sessions:** S stays in a ball set by τ_max and the targets; C's Λ is bounded below by Λ₀ and above only with r_min > 0, which is the operator's `certainty_bounds` and is logged.

**Can EE1 be coded directly as written? Yes, after one serious repair and a handful of small ones.** Every ED defect under my angle is fixed:

| ED item | Status in EE1 |
|---|---|
| CCED2 S1: K/max(K) at 0/0 | **fixed** (`clamp_min(1e-12)`) |
| CCED2 S1: pooled target 0/0 at zero presence or no closing | **fixed** (Ȳ = 0 where Σwm = 0, in the schedule) |
| CCED2 S1: sqrt at 0 in the Huber gradient | **fixed in C** (ℓ·rsqrt(max(ε̃², ℓ²))). In S the factor is written "ℓ/max(\|δ\|, ℓ)" from `inn**2`; written as sqrt then max, its gradient at δ = 0 is 0 · ∞ = NaN. *Repair:* write S's factor in the same rsqrt form. T13 would catch it |
| CCED2 S2: mutable ring in a checkpointed step; no `reset`; float64 in the step | **fixed**: `map_step` is pure, reset per slot by `tree_where`; the ring is written out of place; the schedule and `lived` targets are precomputed outside autograd; float64 only in iterator metadata; T14 pins checkpointed = plain |
| CCED2 S3 / G4: per-frame evidence in far bins | **fixed**: φ_h = min(1, ΔT_h/w_h), widths named; T20 |
| CCED2 G2: decimation per chunk | **fixed**: per stream per epoch; the pooled rule and a bounded backlog kept as the safety; T15 |
| CCED2 G6: three-operand einsums | **specified, not written**: `kalman2_mm` gets a hand-written backward that saves M̄, Λ̄, K, π, δ. No test pins it (see minor 3) |
| CCED2 G7, G8, G9 | **fixed** (recogniser path; log(δt + 0.01 s); the gate rule) |
| CCED2 minors 1–5 | fixed (times, peaks, λ_• = 0 default, r_min broadcast, one rate form, batched gather, Π reshape, far-bin logging) |
| CCED2 ED2-minor 1 (bin-0 index) | **fixed** (`inn[:, :, :, 0, :]`) |

**Objections, each with a repair.**

**S1. The S keep level breaks Σ_r β^r ≤ 1, on which no-reflection (T11) and the slot hull bound (T9) rest.**
- The keep factor sets each seat's gain to 1 − (1 − β^r)^n independently. At n = 10 or 100 both seats' gains approach 1 when both seats' rows exceed κ at the same step, which happens (both people move at once; a shared capture glitch passes QC). Then Σ_r β^r → 2.
- Delta form: the error-path eigenvalue 1 − Σ_r β^r‖k‖²/‖k‖∞ can reach −1, so the step reflects (bounded, but T11's [0, 1] fails). Slot form: M ← (1 − h∘ − h•)M̄ + h∘Y∘ + h•Y• extrapolates beyond the hull, so T9 and EE3's reuse of this write lose their bound.
- *Repair (one line in `gain_S`):* after ς, β^r ← β^r / max(1, Σ_r β^r), or apply keep to the total gain and split it by the seat shares. Add keep levels to T9 and T11. C is unaffected (keep scales π, and the joint Kalman step stays exact).

**Minor.**
1. **Silent broadcast slips in two helpers.**
   - `forget` (S): T is [B, 1, 1, 1, 1] and `rt.g`, `rt.rho`, `rt.z` are [B, 2, 7, 65]. Right-aligned broadcasting gives [B, B, 2, 7, 65] with no error. Write `rt.g[..., None]`.
   - `forget` (C): `rt.row + W.w*E` adds [B, 14] to [B, 14, K]; it needs `rt.row[..., None]` and `W.w[:, None]`, then `rowexp` on axis −2.
   - `evidence`: `hd.om + W.v*eb` needs eb flattened from [B, 2, 2, 7] to [B, 2, 14].
   - *Repair:* a shape-assert test per helper (fold into T13).
2. **The write factor is applied twice in C.** `map_step` sets m = sch.m · write_factors(u), and `evidence` multiplies by `cfg.s(u)` again, so π carries s². `self_write = ½` then means ¼ in C and ½ in S, and the operator row has different meanings in the two settings. *Repair:* drop `cfg.s(u)` from `evidence` (EE2's π^L applies s once, correctly).
3. **Tests to add (code tests, not experiments).**
   - T23: `torch.autograd.gradcheck` of `kalman2_mm`'s hand-written backward in fp64, including π = 0 and empty seats.
   - T24: **live = training schedule.** The live step-by-step scheduler and trailing sums, run over a cached stream, reproduce the precomputed (pos, w, dT, Y, m) bit for bit. This is the live-parity test of the late write, and no test covers it now.
   - T25: keep levels in T9 and T11 (S1).
   - T26: `kalman2_mm` in fp32 with k∘ = k• and π up to 10⁶ (minor 4).
   - T15 says "under jitter ≤ 2". Two consecutive drops (p ≈ 4·10⁻⁴ per frame, ~10⁴ times an epoch) close three. Write "≤ 3 under jitter, ≤ C_max always".
4. **The determinant is computed by subtraction.** det = A00·A11 − B01²·p0·p1 equals 1 + B00p0 + B11p1 + p0p1(B00B11 − B01²) only in exact arithmetic. With near-collinear seat keys and large π (keep n = 100 with a small learned ω near ω_min = 10⁻⁶), fp32 cancellation can make it tiny or negative. *Repair:* det = 1 + B00p0 + B11p1 + p0p1·clamp_min(B00B11 − B01², 0), which keeps det ≥ 1 in floating point; T26.
5. **Eight of the 26 flags have no code path in §2.5:** `delay_source = trace`, `key_map = topk` (K = 1,024 changes every shape), `forget_form = kdn_drift`, `cert_scope = slot`, `context_clock`, `tau = context`, `maps = two`, `closing = split` in C. *Repair:* keep at the first gate only the arms with written code, plus `maps = two` (two M tensors indexed by seat; EE3 needs it) and `closing = split` (EE2's `kalman_joint` is the code). Move the other six to the second wave. The gate falls from ≈ 36 to ≈ 30 runs (≈ 3–7 h).
6. **Two semantics to pin.**
   - **Windows cut at an interaction's end.** §1.6 cuts each window at its moment's interaction end, and §1.4 says no record from before a gap is ever listed after it. So a cut window never closes, and the last minute of every interaction never writes its far bins. That is consistent, but it should be said, and the cut in the prefix sums is then unused. The alternative (flush at the last step) would hit C_max at once. *Repair:* state "dropped"; T17 covers it.
   - **`write_steps = events` (J-E, EE4's A8)** must mask **records** (moments that were events), not closing steps. Masking the step at which a bin closes writes the future of a non-event moment whenever a later event happens to close it. *Repair:* a validity bit on the record, set by the event iterator, which the schedule already carries.
7. **`inn0` reads the innovation where presence is 0.** There inn = −M̄k, not 0. *Repair:* multiply by m before x.

**Live parity.** Every row of Y is a live channel from `lived`; x reads E_in, the continuous κ, u and the role bit; offline speech and onsets are loss targets only; her sources are named per channel through the recogniser path. **Passes**, subject to T24, the Mac parity check and the bleed check.

**Fits the harness fairly?** Yes: the H1 path with the variance in C, H3 through `lived`, H4 at 60 s, H5 with the paired L = 1,200 run, the v3 gap law, λ_• = 0 so the main runs are the extras-off runs. Its "headline at ℓ = ∞" is replaced by EE6's unclipped scoring (H4).

**Verdict: in.** Serious 1, minor 7. After S1 and the minors, it can be coded directly. It is the only design whose every defect from the last round is closed in the text and pinned by a test.

---

### 1.2 EE2: the store and certainty map on the frozen layout

**Count and length.** Three display lines, three assignments (M, Λ, the read). M̄ and Λ̄ are underbraced in (1), G in (1) and reused in (2). **About 12 % longer than ED3** (250 against 224 in its convention; 3 % with the read kernel in the where-list), all of it the consistency repair (the moment-matched certainty line). The where-list and code are shorter (no `regrad`, no late-share split). Honest.

**Strongest form.**
- The joint J × J gain is the exact posterior mean and marginal certainty of every writer at a step, so certainty is credited exactly for the content moved, and replays do not tax living (the scalar gain moves a late writer 0.091 instead of 0.500 in EE2's own check). EE2 keeps the scalar gain as an arm and says why it deviates from the slot.
- No [P, J, K] tensor is formed: both J-contractions are matrix products against pair products [7, J², K]. That answers CCED2 G6 for J writers.
- Keys from stored logits (ED1's contract); `regrad` is gone. Replay evidence is bounded by one step's evidence clock. "Off" overrides ν and ν_R.

**Objections, each with a repair.**

**S1. As written, the store-off arm A2 is not EE1's setting C, so the identity the slot asks for, and its unit test 8.2-1, fail.**
- Line (3)'s map item divides the state variance by n_eff. That is EE1's `read_corr = div` arm, not its default n_eff^ψ on the lived part.
- At dilute levels both u_{ι²} and the Huber factor act (H2). EE1 uses Huber alone.
- The ω head lacks EE1's v_g ē feed; the forgetting rate is a sum of separately softplussed rates with w_ε log(1 + ē), not EE1's joint softplus with w_g E_{g,j}; ν is initialised at 5, not 8.
- x is 479 wide, not EE1's 482; the schedule fields are (idx, …) against EE1's (pos, …, head), over an append-only store rather than EE1's ring (H3).
- *Repair (no line changes):* EE2 §1 already says it inherits EE1's choices by calling EE1's modules. Make that literal: import `evidence`, `sing`, `forget`, `var_read`, `build_x` and `schedule.py` unchanged, extend `cert_write` to J observations (EE1 §14's `cert_write(..., n_o)`), and keep the store as list-of-blocks fields beside EE1's ring (H3). Test 8.2-1 then holds by construction.

**Minor.**
1. **Cost.** A batched Cholesky of 64 × 910 = 58,240 systems of 10 × 10 per step, with its backward; gathers of 2 × 128 read records and 8 replay records from session-resident prefix sums; n_gap substeps. I expect **4.5–8 h per epoch**, not 3.9–6.9, and its decisive runs at **≈ 28–48 GPU-hours** rather than 24–41. *Repair:* time both gains at the gate (already planned); if the joint solve is over 1.5× the scalar one, run R = 2 (J = 6) as the gate's speed arm before falling back to the scalar gain.
2. **Scoring the whole store.** With `ring_seconds = ∞` a stream's store reaches ~25 k records; three queries score all of them per step. *Repair:* say that scores are computed without gradient, top-k selected, and the selected scores recomputed with gradient. Then only 2 × 128 + 4 scores per seat are kept for backward.
3. **Gap substeps change the step count.** n_gap ∈ {0, 1, 8, 32} substeps per gap enter the iterator as steps. *Repair:* count substeps outside the L = 600 processed steps, so A0, A2 and the GRU are truncated equally (H5).
4. **Peak at L = 1,208 (17.5–18.5 GB)** leaves little room for allocator fragmentation. *Repair:* checkpoint every 10 steps on the long run (already the stated fallback); budget +15 % time there.

**Live parity.** Values, write targets and ε from `lived`; keys from stored logits; her words and text from the recogniser on her TTS audio (G7, fixed). **Passes.**

**Fits the harness fairly?** Yes, once A2 is EE1's code: equal truncation for A0, A2 and the GRU (after minor 3); no extra loss term of its own, so EE6's booking of EE2 "extras off" runs (3.5–6.5 h) is not needed.

**Verdict: in.** Serious 1, minor 4. Still the costliest entrant per epoch.

---

### 1.3 EE3: the two-seat SSM over the shared map

**Count and length.** Three display lines, each assigning one quantity (e, z, M). Lines (1) and (2) are identical to ED4's; line (3) is +19 symbols (+12 %; 148, shorter than ED4's 154, when keep is unset and the form is slot). **Lines ≈ +5 % longer than ED4; ≈ +24 % with the new where-items** (Ê's two forms, κ, σ). Honest, and it says which symbols leave once the write form is decided.

**Strongest form.**
- Still the best-conditioned sequential design: in the slot form every entry stays in the hull of W₀ and lived values at any floor, clock, gap, keep level or order; z stays in a ball set by the data; values are data with no gradient.
- The keep side adds no state (masks computed from M itself), and the delta form's recall is restricted to unkept entries so its Jacobian stays symmetric in [0, 1] (EE3's own check of the unrestricted form: norm 1.14).
- The ŝ floor (CCED2 ED4-m2) is in. Day gaps are exact (phase reduced in float64; π = 0 gates the drive). Decimation per stream; the schedule precomputed; the gain counts lived time ΔT.

**Objections, each with a repair.**

**S1. The memory and time figures, and so the 9–16-hour budget, rest on a fused Triton kernel with a hand-written backward that is not written.**
- The kernel's backward must handle the keep masks, the delayed pooled keys, the restricted recall of the delta form, and column reductions for the key gradients. That is several days of engineering on a new desktop. EE3 itself says eager autograd is about three times slower.
- Eager at B = 64 with checkpoints every 10 steps: ≈ 1.7–3.0 h per epoch (about ED1's S), so the family costs **≈ 20–35 GPU-hours**, not 9–16.
- *Repair:* book EE3 at eager figures. Run the reference `map_step` first; build the kernel only if EE3 enters the first wave, and swap it in after its equality test passes. The budget falls back to EE3's own figure once the kernel is measured.

**Minor.**
1. **`LG = cat(LG, lg[:, None], 1)` every step** keeps a growing buffer version at each checkpoint boundary (≈ 2 GB at B = 128, H3) and copies O(L²) data. *Repair:* EE1's fixed ring written out of place, or a block list.
2. **Interface with EE1.** EE1 §14 says EE3 "uses `map_step`'s write half and `schedule.py` unchanged". It does not: EE3's write has keep masks and a restricted recall, and its schedule indexes an appended tensor, not ring positions. *Repair:* put EE3's keep masks into EE1's `write_S` as an optional mask (they add no line in EE1's S/slot at τ = 0 either), and use EE1's ring positions. Then EE3's baseline 10 (EE1 with the same write form, other reader) is one code.
3. **Default `maps = two`** is a stated deviation (so `partner_drain` has his rows alone), but EE6's A1 assumes one map, and EE1 has no code for `maps = two` yet (EE1 minor 5). *Repair:* EE1 implements `maps = two`; EE6 corrects A1.
4. **Phase precision.** `cexp_phase64(omega*D, ...)` forms ω·Δ in fp32 before the float64 reduction. After a day's gap the product is ~10⁶ rad with an fp32 ulp of ~0.06 rad. Harmless (the magnitude has decayed), but write `omega.double()*D.double()`.

**Live parity.** e, V and the guess use the 65 live channels; scheduled sampling replaces her person only, from the decoder's detached 0.1-s mean (her renderer path); her sources named per channel. **Passes.**

**Fits the harness fairly?** Yes: no-map (η ≡ 0) and the scannable nesting decisive and sharing all code; L_next off against the GRU; the paired L = 1,200 run. The silent map (no H1 from M) is a stated deviation with the `map_h1 = on` arm; H1 comes from z, as for the GRU.

**Verdict: in.** Serious 1, minor 4.

---

### 1.4 EE4: the event-time map, bounded and reaching a minute

**Count and length.** Three assignments (flow, fast jump, map jump); C̄ a comma-named sub-expression as before; Λ̂ off. **The same length as ED5** (189 against 190 in one convention: lines (1) and (2) identical, line (3) one symbol shorter). The where-list is longer (window keys, φ, the keep mask, the value head), and the file says Q̃ is its heaviest item. Honest.

**Strongest form.**
- The per-entry convex write bounds every entry of C in [min(C₀, −1), max(C₀, 1)] at any ε, gap, clock or key spread, and the value is the event's own content, so the map no longer feeds on its own read (CCED1's ED5-S1 closed at the root).
- Four lag groups reach 60 s by ED1's pooled closing rule carried to event time: one write per group per event, keys pooled by lived time, φ counting each lived second once. Jitter changes at most one write per group.
- **My ED5 objection is fixed:** chunks are 60 s of observed time for EE4, A0, A1, A8 and the paired GRU; ragged batches are bucketed over a CPU state bank (≈ 5 % waste); the leak test covers the GPU tokenisation path and the window schedule. The K = 1 nesting is stated correctly (EC4 with tied gates; exactly EC4 under `write_form = ec4`).
- Day gaps remain the cleanest of the round: one closed-form step, gap time excluded from chunks and the compensator.

**Objections, each with a repair.**

**S1. The key buffer, grown by out-of-place concatenation, keeps one version per checkpoint boundary (H3), and at B = 256 that can exceed the card.**
- The window means need dense keys (K = 128) in a buffer of the carried 64 s (~900 records per seat) plus the chunk's events (up to E_cap ≈ 1,100), as fp32 prefix sums: [256, 2, ≈ 1,300–2,000, 128] ≈ 0.35–0.5 GB per version.
- `KB.append` commits a new tensor every 8 events. Checkpointing every 32 events keeps the version current at each of 26–34 boundaries as a segment input: **≈ 9–14 GB**, against the file's "key buffer and its gradient ≈ 1 GB". With its 9–10 GB, that is 19–24 GB at E_cap chunks.
- *Repair (no line changes):* keep the chunk's keys as a list of fixed 8-event blocks with per-block prefix sums and a running offset (two-level prefix sums), so a boundary holds references; store keys in bf16 (they are sparsemax outputs in [0, 1]); or run B = 128. Then the file's figure holds.

**Minor.**
1. **J-E (A8) mask semantics.** It must mask records whose moment was an event (EE1 minor 6), or it is not "EE1 written only at events".
2. **Budget.** EE4's own plan is 25–43 h (central 33) with two extra seeds; EE6 prices the second-wave share at 14–20. *Repair:* a lean second wave of stage 0 (≈ 3), gates (≈ 4), single-seed full runs of EE4, A1, A0 and A8 (≈ 6–12) and the H5 pair (≈ 3–5): **≈ 16–24**. Seeds only if EE4 beats A8 or A1 at the margin.
3. **`targets(S)` after every write** is a second map read per event for `hist` (≈ 2 D·K per seat). It is in the multiply-add count; say that it is recomputed in the backward rather than saved.
4. **Stage-0 caches** (≈ 55 GB of native face, plus voice) and three tokenizer pairs are the largest new pipeline of the round. The file books the budget only after measuring rates, which is right. Put stage 0 before the first wave ends, so the second wave is priced when it is needed.

**Live parity.** Every event from a live stream (engine voice hops, the 30-Hz resampled face grid, recogniser emissions, live utterances); offline speech and onsets as targets only; her sources named per modality; the 10-ms reorder buffer matches training order. **Passes**, subject to the parity and bleed checks.

**Fits the harness fairly?** Yes after my ED5 objection's repair, which it took: one chunk rule for the family, A6 (η_pp = 0) against the GRU, A7 giving the point-process head to others, A8 wired to EE1.

**Verdict: in.** Serious 1, minor 4.

---

### 1.5 EE5: two towers, training-ready

**Count and length.** Three display lines per layer (o, M, F), in three layers with the standard residual block, as accepted since EC5. Line (3) unchanged; line (1) ≈ +10 %; **line (2) ≈ +60 %** (a masked delta term and a masked convex term, and a row-group rate in M̄). **The lines are ≈ 25 % longer than ED6's.** A critic who counts the masked V and n as two stored quantities would count four; the file says so. I accept the masked one-matrix form, which is CCED1's own repair.

**Strongest form.**
- Still the design most likely to train cleanly. The value rows are **exactly Gated DeltaNet eq. 10** with value v − V₀â (D = V − V₀), so they run in flash-linear-attention's chunked kernel with **no per-step state stored** (my ED6-m1 fixed). The two reserved-column blocks decouple exactly, so `keep_singular` runs as two kernel calls.
- The coverage row is convex, so n ∈ [n₀, 1] at any age and the read's denominator is ≥ e^ω min n₀ > 0: **no 0/0 anywhere, by construction.** It now counts evidence-clocked writes, initialised slow.
- F is re-based per chunk with offsets in the ring (my ED6-m2 fixed); her words come from the recogniser (G7 fixed); filters are sampled per chunk and the write pass is priced (ED6-m4 fixed).
- ≈ 1.0–2.2 h per epoch and 2–4 GB: the cheapest candidate, on existing kernels.

**Objections, each with a repair.** I find no serious objection under my angle.

**Minor.**
1. **Value amplification is unbounded in principle.** Near-parallel keys written with conflicting values grow ‖V‖ as √(2/(1 − c)) (14× at c = 0.99; the file's own figure). Hedgehog-type features over 64 dimensions can be nearly parallel for many contexts. *Repair:* give the gate a number, not only a direction: ‖V − V₀‖_F per head must stay below 10× its value at 10 minutes over the longest chained stream (EB6's 10× rule), else `delta_norm = sum` at the gate, then N-slot.
2. **Five unit tests against EE1's 22.** *Repair:* add (a) `gdn_chunk` and `cov_scan` against a sequential reference of line (2), including the two-block column split and β = 0 steps; (b) a chunk boundary with F re-based equals one long chunk; (c) the row-compliance tests of EE6 §2.1 for the write stream; (d) the grouped-head path against the duplicated one.
3. **Batch and time differ from EE6** (B = 128, 1.2–2.0 h in EE5; B = 256, 0.9–2.2 h in EE6). *Repair:* EE5's B = 128 is the paired default (it fits easily); EE6's table follows.
4. **The `drain_trained` arm** (EE6 §2.7) is an EE5-only compensation test that EE5's own budget does not list. Book it at gate scale (≈ 0.1 h).

**Live parity.** Inputs are the live set; the exceedance flag is computed from standardised data before the clip with the same statistics live; her sources fixed. **Passes.**

**Fits the harness fairly?** Yes: N-window, N-lin, N-slot, N-count-off, N-additive, N-gate1 and N-full under `whole_session` in one code; L_code and L_ker off against the GRU.

**Verdict: in.** Serious 0, minor 4.

---

### 1.6 EE6: harness v4

**Count.** Exempt from the three-equation rule (a specification). It changes no entrant's equations.

**Strongest form.**
- One place for every operator row, every entrant, how each is drawn and whether it is an input; row-compliance tests that make every restrictive setting structural rather than learned (a real advance: a sampled row can be compensated by other paths, and these tests catch it); "off" replaces learned weights; one gate rule; a run order; decision rules fixed in advance; a cut order if step times are 30 % worse than estimated.
- **Two good engineering choices I endorse:** scoring every entrant on **unclipped** targets at every ℓ (better than CCED2's "headline at ℓ = ∞"), and the decoder's known inputs κ_D without the gap flag and log δt (so absence acts through the state, where `absence_clock` reaches it).
- The data path collects G1, G2, G3, G7 and G8 in one section.

**Assumptions A1–A8 against the files.**

| | Assumption | Holds? |
|---|---|---|
| A1 | EE1–EE3 on ED1's layout; EE3 one shared map by default | **partly.** Layout yes. EE3's default is **two maps** (per seat), with one map as the arm. Its map is also silent (no H1). Only §2.7's object for EE3 changes, as A1 foresees |
| A2 | learned bounds exposed for replacement; each file's ℓ map used | **yes, but §2.2's table misstates EE1-C** (EE1: Huber at ℓ, ν unused; not "ν = ℓ²"), and EE2 uses ν = ℓ² **and** a Huber cap (H2) |
| A3 | EE2 and EE3 have `keep_singular` | **yes, and so do EE1, EE4 and EE5**, which §2.3 lists as "none"; EE2 adds `ages`; all five parameterise it differently (H1) |
| A4 | EE4, EE5 have no learned evidence weight | **yes** (EE4's ῑ reads 1/ℓ; EE5's gate is overridden for flagged entries under keep) |
| A5 | every candidate has `k4_write` per group and a second write context | **`k4_write` yes; the write context no** in EE1 and EE3 (H5) |
| A6 | EE1 λ_• = 0 by default | **yes** (and α_s = 0) |
| A7 | EE4's event iterator with 60-s observed chunks shared with A0/A1/A8/GRU | **yes** |
| A8 | EE5's window is working context, not a store | **yes**; EE5's K4 table agrees ((ii-a) = (ii-b): no births) |

Also: EE6 describes EE2 with a scalar gain (EE2 chose the joint gain, scalar as the arm); lists EE2's full runs as A0, A1′ and the better of A6/A8 (EE2's are A0, A4, R-off and A1′; A6 is not budgeted, A8 is gate-only); books EE2 extras-off runs (EE2 adds no term); and lists "EC3 by flags" among EE3's gates (EE3 dropped it).

**Objections, each with a repair.**

**S1. The configuration table, which is EE6's main deliverable, does not match the files on the singular evening's keep side and dilute mapping (H1, H2).** As written, no entrant except EE2 could implement §2.3's draw, and §2.2's row for EE1-C is not EE1's.
- *Repair:* rewrite §2.2 and §2.3 from the files: one off/learned split; each file's own ℓ map (one bound per moment); one shared keep code (unset, level code × budget code, `ages`) with a per-entrant map column and one joint rule for keep × ℓ; EE2's joint gain and its four decisive arms; EE3's two maps and silent map. Re-derive §6 from the corrected arms.

**S2. The primary metric is unfair across families (H4).**
- *Repair:* cross-family and baseline comparisons on the baseline-representable slice (`k4_write` = 1, `self_write` = 1, keep unset, D172), scored on unclipped targets over the shared ℓ draw; the mixture and every level reported within family; the files' "headline at ℓ = ∞" replaced by this.

**Minor.**
1. **The write context for K4 (i)/(ii)** is assumed (A5) but not built in EE1 and EE3, and EE3's is a shadow z (×2 in the K4 phase, not +30 %) (H5).
2. **§3.5's append-only logit tensor** should be EE1's fixed out-of-place ring, or block lists (H3).
3. **§6.1's per-epoch table** is stale against the files (H6), and §6.3's EE4 share (14–20) against EE4's 25–43 (my lean 16–24).
4. **EE2's extras-off booking** (3.5–6.5 h) can be dropped: EE2 adds no term. That saves ≈ 5 h.

**Sufficient?** After S1, S2 and minor 1, yes: it covers every row on the standing checklist, every shared data-path item, the gate, the budget, the run order and the decision rules. **Fair?** After S2, yes. **Consistent with EE1–EE5?** Not as written (S1); the repair is a re-tabulation, not a redesign.

**Verdict: in (as a specification).** Serious 2, minor 4.

---

## 2. Summary table

| Design | Equations | Against its ED parent | Serious / minor | Verdict (trainability) | h per epoch (mine) | Peak GPU memory (mine) |
|---|---|---|---|---|---|---|
| EE1 map code base, frozen | 3 per setting and form | ED1: **S same; C +1 %**; slot forms 10–12 % shorter; where-list +4 items | 1 / 7 | in; codable after S1 | S 1.7–3.0; C 2.8–4.7 (B 64) | 9 (S); 10–14 (C) GB |
| EE2 store and certainty map | 3 | ED3: **+12 %** (+3 % with the kernel in the where-list) | 1 / 4 | in; costliest | 4.5–8 (B 64) | 16–18.5 GB |
| EE3 two-seat SSM, shared map | 3 | ED4: **lines +5 %; +24 % with where-items** | 1 / 4 | in; budget at eager until the kernel exists | 1.7–3.0 eager (B 64); 0.65–1.3 fused (B 128) | ≈ 12 (eager); 9–10 (fused) GB |
| EE4 event-time map to a minute | 3 | ED5: **same (−1 symbol)**; where-list longer | 1 / 4 | in; second wave | 1.2–2.5 (B 256, middle rate) | 9–10 GB after S1 |
| EE5 two towers, delta + counting coverage | 3 per layer | ED6: **lines ≈ +25 %** (line 2 +60 %) | 0 / 4 | in; most directly trainable | 1.0–2.2 (B 128, write pass) | 2–4 GB |
| EE6 harness v4 | specification | — | 2 / 4 | in after re-tabulation | — | — |

**None is out.** Every objection has a repair that keeps the design at three equations, learned and unnamed. EE1 and EE4 kept their parents' length; EE2, EE3 and EE5 grew, each from repairs the ED critics asked for (EE2 the consistent certainty line, EE3 the keep side, EE5 the delta and counting rows).

---

## 3. One most promising, one boldest

**Most promising: EE1, with setting C as written (ED2's lines).**
- It is now a code base, not a design: every CCED2 defect is fixed in the text and pinned by a test, and the one new defect (S1) is a one-line normalisation.
- One implementation answers "what decides what lasts" at equal state: time (GDN arms), size (S), certainty (C) and replacement (the slot forms), with EB1, X3 B2 and ED4's map as exact flags. EE2's store-off arm and EE3's map are its settings.
- Every input and write target is live, and the late write is the one thing in the search whose live and training paths are the same code (after T24).

**Boldest: EE4.** It changes the clock of the state and now reaches a minute: a closed-form two-rate flow toward a lived map in four lag groups, written only when something changes, with an intensity of when each person acts next and the cleanest day-gap treatment in the round. Its decisive arms (A1, A0, A8) make it a fair test whichever way the result goes. It still carries the largest new pipeline.

---

## 4. Joins and nestings (each at most three equations)

- **EE2 with the store off ≡ EE1-C** once EE2 S1 is repaired (same modules). EE2 with `gain = scalar` is CCED1's repaired ED3 line. **EE1-C ⊂ EE2 ⊂ (nothing larger in three lines).**
- **EE1 S/slot at τ = 0 ≡ EE3's line (3) with keep unset** and `maps = one`. EE3's keep masks fit in EE1's S/slot write as an optional mask without a line (EE3 minor 2). So **EE3 = EE1's map read by a two-seat SSM** (J-B), already at three lines; nothing more joins without a fourth assignment.
- **EE1 C/slot ≡ X3 B2 per association**; its Λ is an additive evidence count. **EE5's coverage row** is the same slot write with the constant value 1, made convex: a bounded count of writes. They are kin, not equal: B2's count responds to evidence π (and through ς to agreement); EE5's does not respond to agreement, as EE5 says.
- **EE4's line (3) is EE3's slot write per lag group**, with rows = cells and the value = the event's content. **EE4's A8 = EE1 written at events** (with the record-mask semantics, EE1 minor 6). EE4 at K = 1 = EC4 with tied gates; with `fast_cells = off` and `write_form = delta`, Gated DeltaNet at events.
- **EE5's value rows with `delta_norm = linf` = EE1's GDN-γ write rule** on a different value space; the `write_form = slot | delta` question is asked identically in EE1, EE3 and EE5 (EE5's L = 1 arm).
- **Not joinable in three lines:** S with C (four assignments); certainty on EE5's columns (a fourth stored quantity); EE2's store with EE3's SSM (e, z, M, Λ); EE4's flow with EE1's body-channel rows (EE4 §1.9: the rows must be the cells).

---

## 5. For training on the home desktop (proposed, not decided)

**Picks (from all rounds since EA):**

1. **EE1, the map code base** (with ED2's lines as setting C), after S1 and the minors. Full runs: S, C, the better of GDN-λ/γ, GDN-κ, the EB1 arm, and ν = ∞ (ED2's decisive baseline). Slot forms at the gate, with EE1's pre-registered trigger.
2. **EE5, the two towers**, with N-window, N-lin, N-slot, N-count-off and N-full (`whole_session`). It is cheapest, runs on existing kernels, checks the harness end to end first, and asks the slot-against-delta question inside attention's normaliser.
3. **EE2 reduced:** A0, A4 (replay without certainty) and A1′ (EB2's claim at attention cost) in full; R-off, A4′, A8, `gain = scalar` at the gate behind their triggers; A2 is EE1-C (shared, no cost).

**Second wave:** EE3 (the first substitute if EE2 fails its gate; booked at eager figures, ≈ 20–35 h, or its own 9–16 once the kernel is measured), and EE4 lean (≈ 16–24 h after stage 0).

**GPU-hour budget, first wave** (one 24-GB GPU; my per-epoch estimates of H6; gates under one rule):

| Phase | What | GPU-hours |
|---|---|---|
| 0 | cache, live-rebuilt text, statistics; leak test; unit tests (EE1 T1–T26, EE5's extended set, EE2's identity test); row-compliance tests; τ and T pre-runs | ≈ 2 |
| 1 | GRU gate: 2 seeds × 2 lr + the β check | ≈ 0.3–0.4 |
| 2 | Gates: EE5 ≈ 10 runs (0.7–1.2); EE1 ≈ 30 runs (3–7); EE2 ≈ 9 runs (2.4–4.3); one K4-phase gate per family (0.6–1.5); Mamba-2, GDN, TXL, WST at 2 lr (0.3–0.6) | ≈ 7–15 |
| 3 | Full runs, 1 seed, 1 epoch: GRU (0.4–1); EE1 S, C, GDN-λ/γ, GDN-κ, EB1, ν = ∞ (11.7–19.8); EE5 family (8–13); EE2 A0, A4, A1′ (9.5–16.8); general baselines (2.1–4.2) | ≈ 32–55 |
| 3′ | K4 phase (last 20 % of each candidate's full runs): +6–20 % | ≈ 2–8 |
| 4 | Extras off: EE5 only (EE1's and EE2's main runs are already extras-off) | ≈ 1.2–2 |
| 5 | Seeds (2 more): the two best candidates' main settings and nesting arms, the GRU, the best general baseline. EE1-C and EE5: ≈ 17–29; EE1-C and EE2: ≈ 21–38 | ≈ 17–38 |
| 6 | Paired long runs (H5, L = 1,200): EE1-S with its EB1 arm, the GRU (and its 60-s-chunk pair for the second wave), EE2 A0 at 1,208 | ≈ 8–15 |
| 7 | Evaluation: EB6 §6.1; unclipped scoring per ℓ; the representable slice; every row level within family; calibration by key support; bin windows; memory share; replay share | ≈ 5–8 |
| **Total, first wave** | | **≈ 75–140, central ≈ 100 GPU-hours (about 4 days)** |
| Lean form | seeds for the single best candidate, its nesting arm and the GRU only; drop EE2's long run | **≈ 60–115, central ≈ 85** |
| Second wave | EE3 (eager) ≈ 20–35; EE4 lean ≈ 16–24 | ≈ 36–59 |

**Against the files and EE6:** EE1 33–57, EE2 24–41 (mine ≈ 28–48), EE5 20–32, plus shared harness runs; EE6's 64–137 (central 95). The central figures agree to within ~5 %; the differences are EE2's joint gain (+), EE2's extras-off runs (−5 h), the K4 phase (+2–8 h) and EE3 booked at eager.

**Run order.**
1. Phase 0. Nothing trains until the leak test, every unit test (including T13 "first step after reset finite", T12 "gap = substeps", T23 gradcheck, T24 live = training schedule, EE2's store-off identity) and every row-compliance test pass.
2. The GRU gate with the β check. β is fixed for every entrant.
3. EE5's gate: existing kernels, the fastest end-to-end check of the harness.
4. EE1's gate (S, C, GDN arms, EB1, ν = ∞, the slot forms, the written design arms). It logs the backlog histogram and the median gain per bin.
5. EE2's gate (after EE1-C passes, since A2 is EE1-C), timing both gains. Then the general baselines' gates.
6. Full runs: GRU → EE1's decisive arms → EE5's family → EE2 reduced → Mamba-2, GDN, TXL, WST. Each candidate's last 20 % is its K4 phase.
7. Extras-off (EE5), seeds, paired long runs, evaluation on `eval_disjoint` test after all selection on dev.
8. Second wave under EE6's substitution rule: EE3 replaces EE2 if EE2 fails its gate; EE4's stage 0 can run on the CPU during phases 3–6.

---

## 6. Slots for round EF (a widening round: at least half the designers from new fields or viewpoints)

**If EF starts before 2026-12-23 03:00 KST: 6 designers, 3 critics.** (At the time of writing, 19:50 KST on 12-21, this is the case.)

| Slot | Kind | Task |
|---|---|---|
| EF1 | deepen EE1 (+ EE2's store, EE3's keep) | **The map code base, final.** EE1 S1 (seat-normalised keep gain) and minors 1–7; T23–T26; `write_context` for K4 (i)/(ii); `maps = two` coded; EE3's keep mask as an option of `write_S`; EE2's store, replay and joint `cert_write` as one flag set on list-of-blocks fields (H3), with A2 ≡ setting C by import; the gate pruned to arms with written code |
| EF2 | deepen EE5 | **Two towers, final.** A numeric gate on value amplification; the four added tests; B = 128 paired default; the `drain_trained` arm booked; state plainly what the coverage row counts against EE1's C/slot count |
| EF3 | specification | **Harness v5.** EE6 re-tabulated from the files: one keep code with per-entrant maps and one keep × ℓ rule (H1); one off/learned split and one bound per moment (H2); EE1's ring interface (H3); the representable slice for cross-family comparisons (H4); the write-context costs (H5); §6 re-derived from H6 and §5 above |
| EF4 | **new field: streaming sparse Gaussian processes** (online variational GPs with inducing points, as in Bui, Nguyen and Turner 2017; Kalman-filter views of GPs) | **Certainty in function space.** A map whose slots are inducing points with a learned **low-rank covariance per row group**, inside equal state, so confirmation counting knows slot correlations. This is the honest fix for the diagonal drift under spread keys that EE1's n_eff correction only patches. Three lines; trained under the harness; compared with EE1-C and GDN-κ |
| EF5 | **new field: latent-cause inference from animal learning theory** (Gershman, Blei and Niv 2010; Gershman and Niv on extinction and renewal) | **A state that opens a new cause rather than overwriting.** A learned "new slot" logit beside sparsemax keys (a Chinese-restaurant-type prior, learned, not set), so a surprising context can be filed apart instead of diluting what is held: the keep-or-dilute question answered by inference, with the operator's row still overriding. Three lines; no named situation |
| EF6 | **new field: differentiable neuromodulated plasticity** (Miconi et al. 2018 and 2019, "backpropamine"; three-factor rules and eligibility traces, e-prop) | **A delayed write by eligibility traces instead of a ring.** Learned Hebbian traces carry each moment forward, and a learned modulatory signal decides when they are written. That gives far-bin credit inside 60-s truncation without a ring of keys, and tests EE1's `delay_source = trace` arm from a different field. Three lines; compared with EE1's ring form at equal state |

Alternative new field if one of EF4–EF6 cannot be staffed: **Koopman operator learning** (online dynamic mode decomposition): a learned linear transition of lifted features as the lived map.

**If EF starts after 2026-12-23 03:00 KST: 2 designers, 1 critic, at least one from a new field.**

| Slot | Kind | Task |
|---|---|---|
| EF1 | deepen EE1 + harness | **The map code base, final, with harness v5 as its appendix.** EF1 and EF3 above in one file: EE1's repairs and tests, EE2's store as a flag set, EE3's keep mask, and the re-tabulated configuration table (H1–H5) with the budget of §5 |
| EF2 | **new field: latent-cause inference** (as EF5 above) | **A state that opens a new cause rather than overwriting.** Written on EE1's frozen layout so that it is one more setting of the code, comparable at equal state |

The single critic should cover mathematics, trainability and the principles checklist together. The trainability items to carry are H1–H6, EE1 S1 and T23–T26, and the budget table of §5.

---

Nothing was trained or run, no data was opened, no switch is decided, and no fixed text for Claude is proposed. The harness choices proposed here (one keep code, one off/learned split, one ring interface, the representable slice, the write-context path) are engineering choices for the build, not operator switches.
