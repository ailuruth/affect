# Critique CCEJ2: trainability and implementability on the home card (round EJ)

Critic CCEJ2, round EJ. My angle is whether each design can be trained end to end on Seamless Interaction on one 24 GB card. That covers four things: whether the code can be written as specified, memory, gradient flow and numerics, and budgets.

**Read:**
- `00-brief.md`, the last section of `problem-core-operation.md` (the decision of 2026-12-21), the repository `brief.md`, the summary of `report.md` and its report 134, and `op-round-EI/critic-CCEI2.md`;
- EJ1–EJ6 in full;
- `training/data/README.md`, `training/data/loader.py` and `training/data/index.py`, for shapes only. No data was opened.

**Private checks.** I ran two small checks in my scratch folder:
- an fp32/fp64 comparison of the two `expm_fixed` primitives on a 6×6 test ladder;
- the memory arithmetic for the coupling's fp64 block.

They are arithmetic on made-up matrices, not evidence about the model, and are reported only as sanity checks of what the files claim.

Terms used throughout:
- **"Data-centre"** means A100-80G hours.
- **"Home"** means 3090/4090 hours: data-centre hours × κ, with κ = 1.3–2.0 and 1.6 central (EJ6's convention).
- **Days** are home hours divided by 24 at full occupancy.

---

## 0. Equation counts (first, as the brief asks)

| Design | Equations | Tokens vs its EI parent | Verdict on length |
|---|---|---|---|
| EJ1 code base v5 | 3 per setting, 11 settings | S, C, cause, vol and td are identical to EI1. vol × td 303 → 297 (−2.0 %); cause × td −0.3 %; coupling 343 (+12 % vs EI3); chain primary identical, momentum +2 % | Same; two settings shorter |
| EJ2 coupling | 3 | 360 vs EI3 307 (+17 %). The `regressor = inverse` arm written out is 482 vs the main arm written the same way, 413 (+17 %) | Longer |
| EJ3 events | 3 | 268 vs EI4 283 (−5.3 %); +20 % vs EH4-C | **Shorter** |
| EJ4 model of the other | 3 | 401 vs EI5 384 (+4.4 %); +47 % vs EH1-S | Slightly longer |
| EJ5 chain | 3 | Primary form identical to EI6 (245); with momentum 315 (+2.6 %); chain × td 296 (+15.2 % vs td-spread) | Same, or slightly longer |
| EJ6 harness v9 | – (exempt) | – | – |

Every design stays at 3 equations, learned and unnamed. **No design is out.** Every objection below has a repair that keeps its design short, learned and unnamed.

---

## 1. Binding facts every design must face (K1–K7)

**K1. The gap law is synthetic, so the shape of carry-over in Δt cannot be identified from the data.**
- Gaps are drawn as: 0 with p = 0.1, else log-uniform from 10 s to 1 day, independently of the recordings.
- `index.py` carries vendor, session, persons and relationship. It carries no recording dates.
- Across a gap, the data can only show *whether* carrying state helps the next interaction's likelihood. They cannot show *how* retention should depend on Δt: no target depends on Δt except through the model's own state.
- EJ2 says this plainly. EJ5 (§ on the forgetting side "learned from all carried content") and EJ1's `s.long_gap` test imply more than the data can support.
- **Repair, generic and costing no equation:**
  1. label every Δt-shaped quantity across gaps as "shape set by construction; only the carry is scored";
  2. add one baseline arm, `gap_carry = blind`: a learned constant retention per gap step, independent of Δt;
  3. let Rule A see whether the Δt-shaped forms beat it.

  If they do not, the clocked forms are still allowed (they are the specified forms), but the report must not call their Δt-shape learned. Pricing: one extra cell per family, about 3–4 data-centre hours at the A0 scale.

**K2. The fixed-cost exponential: EJ1's fp32 path leaks; EJ5's increment form does not.**
- On a 6-level test ladder (ρ = 8, timescales from 1 s, deepest leak 1/(3 days)) at Δt = 0.1 s, compared with fp64 `scipy.linalg.expm`:
  - **EJ1's uniformised Taylor-8 in fp32 (s = 4).** Max absolute error 1.1 × 10⁻⁶. The deepest level's per-frame loss is 9.05 × 10⁻⁷ against the true 3.86 × 10⁻⁷, a **2.3× spurious leak**. With fast rates at 20 s⁻¹ the leak is 9.9 × 10⁻⁷.
  - **EJ5's increment form** (F = e^X − I by Horner, F ← 2F + F²). Error 9.8 × 10⁻⁹, and the deepest column's loss is exact to print precision.
- The reason: the uniformised form computes 1 − (something ≈ 1) in fp32, so its precision floor is about 6 × 10⁻⁸ per term. Squaring raises that floor to the power 2^s. The increment form never forms the near-identity.
- Over a session of 6,000 frames, EJ1's spurious leak erases about 0.3 % of the deepest store. This is the slowest level, the one meant to last days, so the error is not cosmetic: the slow end of the ladder learns a floor set by arithmetic.
- **Repair:** v5 adopts EJ5's increment form as its single `expm_fixed`:
  - fp32 on frames, fp64 on gap steps;
  - checkpointed;
  - a clamp of 0 on the off-diagonal entries after each doubling.

  One primitive serves both files. The test `expm.deep_leak` asserts that the deepest column's loss is within 1 % of the fp64 reference at Δt = 0.1 s and r = r_max.
- **Also reconcile r_max:** EJ1 uses 20 (scaled sigmoid), EJ5 uses 10 (tanh). Repair: one constant in v5, `r_max = 20` with EJ5's s rule s = ⌈log₂(10 r_max Δt)⌉ (s = 5 at Δt = 0.1). Per frame this costs one extra 6×6 squaring, which is negligible.

**K3. Coupling in fp64: saving packed Σ is mandatory for `group`.**
- Under plain autograd, the fp64 Σ update saves about three unpacked Σ tensors per step (Sx outer product, Sb, and the symmetrised result). At B = 64 and L = 600:

| Groups | Structure | Checkpoint per step (packed Σ saved) | Plain autograd |
|---|---|---|---|
| 2 (person) | single, 25 | 7.1 GB, total 11.3–14.1 GiB | 13.3 GB |
| 5 (EJ1's `group`) | two-level 100/25 | 8.5 GB, total 12.6–15.4 GiB | 25.2 GB: **does not fit** |
| 10 (EJ2's `group`) | two-level 100/10 | 12.6 GB, total 16.4–19.2 GiB | 24.8 GB: **does not fit** |
| 10 | two-level 50/7 | 12.9 GB, total 16.7–19.4 GiB | 20.7 GB |

- Neither EJ1's nor EJ2's forward pass shows the per-step checkpoint. Without it, `group` does not fit.
- **Repair:** wrap the fp64 block in one `torch.autograd.Function` (or a per-step `checkpoint`) that:
  - saves packed Σ (the upper triangle) and xt;
  - recomputes Sx and the leverage in the backward pass.

  The cost is about +8 % on the coupling step. Add test `coupling.saved_bytes`, which asserts that saved bytes per step are at most 1.1 × packed Σ.
- EJ1's `group` memory row (10.7–14.0) then rises to about 12.6–15.4.
- EJ2's main row (14–17) rises to about 16.4–19.2 allocated, which is about 17–22 GiB reserved at ×1.05–1.15. **On the home card the main arm should be expected to run at B = 48** under v5-9's reserved-memory rule.

**K4. One definition of `group`.**
- EJ1 has 5 groups (her; his × face/head/voice/words). EJ2 has 10 (person × validity class: face, head, f0, other voice, words, with an AND rule inside each class).
- They are the same idea at different granularity. EJ2's version is the one that matches the loader's validity structure: f0 is NaN on unvoiced frames while the rest of the voice block is not.
- **Repair:** v5 adopts EJ2's 10 groups under the name `group`, and keeps EJ1's 5 groups as `group5`, an un-hosted test path. The memory row is the 10-group row from K3.

**K5. Encodings and signatures drift between the code base and the harness.**

| Item | EJ1 v5 | EJ6 v9 | EJ3 asks | Repair |
|---|---|---|---|---|
| `zf` signature | four-argument (v8's) | six-argument (EI1's) | – | The harness follows the code base. v9 takes the four-argument form, with the two missing arguments given as where-list defaults; test `zf.signature` |
| chain `write_depth` overlay | "unused, set 0.5" | "fixed at 1, unused" | – | One value, 1 (the identity overlay), set in v5; harness lint `rows.overlay_const` |
| non-arrival code | – | sub-row 1 ∈ {½ off, 1 on} | u slot 41 ∈ {0, ½, 1} | u stays 40. Sub-row 1 becomes three-valued {⅓ off, ⅔ present-clock, 1 session-clock}; sub-row 2 (exposure) = 0 while unused; no new slot |

**K6. Inputs are valid by construction.** The loader leaves:
- f0 NaN where unvoiced;
- `voice[:, 1:]` NaN where a frame has no hop or the stream is missing;
- `face_bs`, `head_deg` and `face_ch` at 0 with identity pose where no face is present.

EJ1's `inputs.clean` (`where`, never multiplication by a mask) and EJ6's `build_channels` (x, v ∈ [0,1]) handle both kinds. Two points remain:
- the zeros for an absent face are values, not NaN. Every design must read `face_present` as validity, never the zeros as observations. EJ1 and EJ6 do; EJ2's F_α and EJ4's ψ head must take v from `build_channels`, not recompute it. Test `data.face_zero_is_invalid`;
- nothing NaN may reach an fp64 cast, because `where` must come before `.double()`. EJ1's `data.nan_free` covers this if it runs on the fp64 paths too. Add them to its list.

**K7. Timing κ̂ needs the real data path.**
- EJ6 times κ̂ after 10 minutes of sustained load on synthetic tensors.
- On a home machine the iterator, the session cache and the NVMe can be the bottleneck: 65 channels × 2 people × 600 frames × B = 64 per step, from sessions read in 4–40-interaction lives.
- **Repair:** `perf.card_timing` runs on the real iterator with the session cache warm. It reports GPU-busy share, so that T1 in the cut trigger compares like with like. Fold `perf.fp64_latency` into the same measurement, with the gap path's fp64 exponential and the coupling's fp64 step both live.

---

## 2. Design by design

### EJ1: code base v5

**Strongest form.**
- One codable base that hosts every setting from the EI round.
- A stable two-rate step: χ written with φ₁, finite at |a − d| → 0.
- A clocked vol × td that shortens two settings.
- Sliced leave-one-out at 0.23 GB per slice.
- A deterministic test suite with a drift check.
- A reserved-memory rule that chooses checkpointing and B before OOM rather than after.
- A memory table that, for A0, fits 24 GB (16.0–18.3 GiB allocated, reserved estimate 16.8–21.1).

It is directly codable with every hosted setting, and it is the right object to train.

**Objections and repairs.**
1. *The fp32 exponential leaks on the slow end* (K2). → Adopt EJ5's increment form. Use one r_max, with test `expm.deep_leak`.
2. *The coupling's `group` row cannot be met as written* (K3, K4). → Use a custom Function that saves packed Σ, adopt the 10-group definition, and state the memory row as 12.6–15.4 GiB (person row 9.8–13.0, unchanged).
3. *A0 headroom is 1.4 GiB at the top of the reserved estimate.* A display on the same card takes 0.3–0.8 GiB, and fragmentation under `expandable_segments` is not zero. → Make "headless" a stated precondition of the home run. Lower the trigger in v5-9 from 21.5 to 21.0 GiB for B = 48 when a display is detected (`nvidia-smi` lists a display process); test `mem.display_guard`.
4. *`zf` and the overlay constant cross with the harness* (K5). → As in K5.
5. *fp64 on consumer cards runs at 1/64 rate.* EJ1's fp64 uses are Σ in the coupling and, after repair 1, the gap-step exponential. Gap steps are about 1 in 600 frames, so their fp64 cost is negligible. Σ is not negligible: under the 10-group main arm it is about 4.7 M fp64 MACs per frame per stream, roughly 3.6 × 10¹¹ fp64 FLOP per optimiser step at B = 64 and L = 600. That is about 0.6–0.7 s per step at the 3090/4090 fp64 rate, before memory traffic. → Price it (§5, κ_coupling), and let EJ6's T1 trigger handle it.

**Verdict:** in, and the base for everything else.

### EJ2: coupling under masks

**Strongest form.** EJ2 is the first coupling design whose filter knows which channels are absent:
- one Σ per write group by validity class;
- an AND rule inside each class;
- a validity-weighted filter with a stated δ;
- the EH1-C setting as flags of one lattice (J1), so one code path serves both;
- the boldest piece: an inverse arm R(y) with its own tempering, k-means init, re-seed and alive condition, and a pair loss on her frames only.

It says honestly that only the carry is identifiable across gaps (K1).

**Objections and repairs.**
1. *Memory* (K3). The main arm needs the custom Function. Even with it, expect B = 48 on the home card. → State it, and price the main arm at κ × 1.15 for the smaller batch.
2. *Host sync inside the compiled step.* The partner stash (`W.partners.switch`, under `partner_maps = per`) does a host-side swap inside `ej2_step`. That breaks `torch.compile` graphs and forces a device sync at each partner change. → Swap at host-known boundaries only, between compiled segments (partner identity is known from the life index before the chunk starts). Under `per`, flush open ring moments at a tag change; test `coupling.stash_ring`. No gradient flows through the stash, so the semantics are unchanged.
3. *The inverse arm's temperature.* T = 1 + softplus, initialised at 4, does not scale with how many channels are present. With F̄ ≈ 40–65 present channels, the summed log-likelihood is sharp enough at T = 4 that the soft assignment collapses at init. The re-seed then fires repeatedly, which is visible as usage < 1/(4K) in the first few thousand steps. → Initialise T at the mean present-channel count, T₀ = F̄, or divide by the present count, as EJ4's ψ does. One line in the where-list, no new equation.
4. *fp64 rate on a 3090* (objection 5 under EJ1). At 10 groups the coupling step may run at κ ≈ 2.6–3.0 relative to the data centre. → If κ̂_coupling > 2.5 in phase 0, the lean arm (`cov_per = person`) becomes the home main arm. The 10-group arm keeps its cells but moves to the second wave. This is a cut rule, not a design change.
5. *`inverse_grad = self`* is correct (the inverse is trained only through its own pair loss). Add a guard test so that no gradient from the main NLL reaches R: `coupling.inverse_isolated`.

**Verdict:** in. **The most promising new field this round** in its lean form (23 data-centre, 38 home), which is cheap, small (9–12 GB) and directly hostable on v5.

### EJ3: event timing on the grid

**Strongest form.**
- The only design that got shorter (−5.3 %).
- An exact interval-censored cloglog likelihood, telescoped per frame.
- Gates that see only 4 bits.
- A fixed-edge tracker with a fixed bank law.
- A hosted arm (J2, `events = channels`) that puts event rows into the map with a stated target.

It is small (13–14 GB hosted) and trains fast.

**Objections and repairs.**
1. *Target scale.* The event-row target y = −log(1 − n/N)/Δ is clipped near 68 s⁻¹ in bin 7. It shares the map's Gaussian scale with rows of order 1. → Write the target in log-rate, log(ε + y), or in a variance-stabilised transform √y. The equation is unchanged; only the where-list target changes.
2. *Event-row variance is unscored* (L_EV replaces the NLL there). → Label it ("the read variance of event rows carries no likelihood"). Exclude those rows from any variance-based ablation and from the K4 phase's variance reads; lint `rows.ev_var_unscored`.
3. *The non-arrival code requests a new u slot* (K5). → Use the three-valued sub-row 1, with u kept at 40.
4. *The second backward pass costs ×1.7.* `mark_grad_every = 4` is the right default on the home card. Price at ×1.2 and run the ×1.7 form only in the confirmatory cell.
5. *B = 128 with its own fallback of 96* differs from v5-9's 64/48 rule. → Hosted: follow v5 (64/48). Standalone: B = 128 allowed, under the same reserved-memory rule scaled by B.

**Verdict:** in. A cheap, clean candidate for the first wave of the second set.

### EJ4: model of the other

**Strongest form.**
- A real generative model of the partner, with a tempered responsibility head.
- A function-preserving split, so that dead modules are revived without moving the loss.
- A write with bounded contraction (clip box 4, A^{Δt} = exp(−Δtλ) with gradient ≤ 1/e).
- An order-2+ form containing order 1 through zero initialisation.
- A complete list of the doors to the forecast handle (D1–D9) with guards.

Small memory (4–8 GB), stable gradients, and the cleanest numerics of the round.

**Objections and repairs.**
1. *The join's peak quotes stale EH1-C figures* (12.7–17.2). → Recompute against v5's EH1-C row. Price the join at v5's single-level EH1-C peak plus 0.25 M parameters and the key reading (≈ +0.4 GB).
2. *ψ may re-sharpen toward collapse* late in training, after the re-seed stops at 80 %. The N_eff ≥ 2 alive condition catches it, but only as a failure. → Freeze ψ's ceiling for the last 20 % together with the re-seed (the K4 phase), and log N_eff per 1,000 steps. No new equation.
3. *`ctx_other` {raw, inverse}, with no default and never chosen by loss,* is consistent with Rule A (EJ6) only if it appears in the Rule A list. It does not yet (see EJ6).

**Verdict:** in. **The boldest design that is also cheap to try.**

### EJ5: chain

**Strongest form.**
- The primary form is unchanged from EI6.
- The increment-form `expm_fixed` is the numerically correct primitive (K2), and should become the code base's.
- `gap_rates` {context, static} is the right question to put to Rule A.
- Probes are detached, with a gap-chunk gradient log.

**Objections and repairs.**
1. *The forgetting side across gaps is called "learned"* (K1). → Relabel, and add the `gap_carry = blind` baseline. `gap_rates = static` already comes close to it; make the blind cell the third value of that arm rather than a new arm.
2. *Small batched 6×6 matmuls* (m = 6, B = 64, 600 steps, s = 5 doublings) run far below peak on consumer cards, so launch overhead dominates. → Use a fused einsum over the doubling loop under `torch.compile`, or one CUDA graph per chunk. Time κ_chain in phase 0, expected at 1.5–2.0 (EJ5 says the same).
3. *The `floor_scope` note* (S's own floor does not reach its elastic part) is correct, and should be fixed in v5's S line rather than left as a test path.

**Verdict:** in. Its primitive goes into v5 now; the chain as a family stays in the second wave.

### EJ6: harness v9

**Strongest form.**
- A complete harness: κ from bandwidth tables with a measured κ̂, and a cut trigger (T1 measured, T2 calendar) armed after the first full run.
- A 175-cell Rule A grid, a 55-cell cut rung and a seeds table.
- Prices for every set, and run order steps 1–12.
- The cut trigger and run order are sound and fair: no design is favoured by position, and each family gets its full run before any cut.

**Objections and repairs.**
1. *New-field blocks are underpriced against the files as written:*

| Block | EJ6 v9 | As written in EJ2–EJ5 (central, data-centre) | Repair |
|---|---|---|---|
| N3 coupling | 40.4 (lean 23.0) | 56 (lean 23) | 56 / 23 |
| N4 events | 24.2 | 45 (standalone 20.5 + hosted 24.5, 3 hosted runs) | 45 |
| N5 model of the other | 44.3 | 70 (42 + join 28) | 70 |
| N6 chain | 71.8 (lean 35.0) | ≈ 78–85 (67 + Rule A passes) | 82 / 35 |

2. *The precision rule omits the fp64 gap path* of `expm_fixed` and the coupling's 10-group Σ. → Add both. Replace "EI3 Σ ≈ 0.5 M" with EJ2's 4.7 M fp64 MACs per frame (main) or about 1 M (lean).
3. *The EI3 peak and checkpoint cell is stale* (single). → Use two-level 100/10 for the main arm and single 25 for lean (K3).
4. *Rule A list is incomplete.* → Add:
   - EJ2: `pull_form` {sf, rw}, `key` {regressor, simplex}, `regressor` as a fidelity item;
   - EJ4: `psi_q`, `key` {encoder, inverse}, `key_inv`, `ctx_other`;
   - EJ5: `gap_rates` {context, static, blind};
   - EJ3: the `nonarrival` dimension ×3, not exposure ×2.

   The grid grows from 175 to about 190 cells. The 55-cell rung is unchanged.
5. *Signature, encodings and `group`* (K4, K5). → Follow the code base.
6. *κ̂ is timed on synthetic tensors* (K7). → Time it on the real iterator.

**Verdict:** in, as the harness, with the corrections above.

---

## 3. Most promising and boldest

- **Most promising: EJ1** (code base v5), with the K2 and K3 repairs. It is the only design that is a trainable whole: every hosted setting, one primitive per operation, a memory table that fits, and a test suite. Among the new fields, **EJ2 in its lean arm** is the most promising addition, because it is small, cheap and hosted.
- **Boldest: EJ4.** A generative model of the other with tempered responsibilities, function-preserving splits and an order-2+ form that contains order 1. It is the largest conceptual step this round, and it costs little memory. EJ2's inverse arm is the bold piece inside a less bold design. The join below lets the two share it.

---

## 4. Joins and special cases (each at most 3 equations)

1. **EJ2 ⊃ J1 ⊃ EH1-C/slot.** EH1-C is EJ2's lattice with flags set. That is a special case, not a join: 3 equations, one code path. Test `coupling.lattice_reduces`.
2. **EJ4's `KeyInverse.reading` ≡ EJ2's `regressor = inverse`.** One module, R(y), used by:
   - EJ2 as the pair regressor;
   - EJ4 (`key = inverse`) as EH1's key.

   3 equations each, unchanged. The shared module is a where-list function, so EJ4's join is token-identical. Shared tests: `coupling.inverse_isolated` and `guard.ej4_doors` (D7, D8).
3. **EJ3's J2 inside EH1** (`events = channels`). 3 lines, hosted by v5. Event rows join the map with the log-rate target (repair 1 under EJ3).
4. **Chain × td** (EJ5, written): 3 equations, 296 tokens, with the increment-form exponential shared with v5.
5. **Special case:** `gap_carry = blind` is the Δt → constant limit of every clocked form. It needs no new equation, only one constant replacing one clocked factor.

There is no join of EJ2-main with the chain: the two fp64 blocks together exceed the home card's fp64 budget (κ > 3 expected). This is a price, not a ban.

---

## 5. Training picks for the home desktop (from all rounds since EA)

I pick three. Hours are central, with ranges at κ 1.3–2.0.

| # | Pick | Data-centre | Home (κ 1.6) | Home range | Days (central) |
|---|---|---|---|---|---|
| 1 | **EI1/EJ1 map family + EH2 + EH4-C pair + EH3 arm** (CCEI2's set; EJ6's set A+) | 170 | 272 | 221–340 | 11.3 |
| 2 | **EJ2 lean, hosted on v5** (`cov_per = person`) | 23 | 38 | 30–46 | 1.6 |
| 3 | **EJ3 hosted J2** (`events = channels`, `mark_grad_every = 4`) | 24.5 | 40 | 32–49 | 1.7 |
| | Total | **≈ 218** | **≈ 350** | **283–436** | **≈ 14.6** (11.8–18.2) |

Alternatives at the same rung, priced but not decided:
- **EJ4 lean + join:** 22 + 28 = 50 data-centre, 80 home (3.3 days).
- **EJ5 lean:** 27 data-centre, 47 home (κ 1.5–2.0; 2.0 days).

Both stay on the second-wave list.

**Run order on the home card.**
1. Phase 0, about 6 hours:
   - `perf.card_timing` on the real iterator (K7), with fp64 latency for both fp64 paths;
   - `expm.deep_leak`, `coupling.saved_bytes`, `mem.display_guard`;
   - all of v5's deterministic tests.
2. Pick 1, A0 full run. This arms EJ6's cut trigger.
3. Pick 1, remaining Rule A cells, in EJ6's order.
4. Pick 2, if κ̂_coupling ≤ 2.5. Otherwise pick 2 runs as lean only, which is already the lean arm, so nothing changes. The 10-group arm moves to the second wave.
5. Pick 3.
6. The `gap_carry = blind` baseline cells for each family run inside their family's Rule A pass.

The final training set is the operator's choice. This table prices, and does not decide.

---

## 6. Slots for round EK (a deepening round)

### 6-designer version
- **EK1 code base v5.1:**
  - K2 (one `expm_fixed`, one r_max);
  - K3 (custom Function, packed Σ);
  - K4 (10-group `group`);
  - K5 (`zf`, overlay, non-arrival encoding);
  - the headless guard;
  - the blind baseline as a hosted arm.
- **EK2 harness v10:** re-priced N3–N6, the complete Rule A list (~190 cells), the precision rule with both fp64 paths, κ̂ on the real iterator, and a merged run order for §5's picks.
- **EK3 coupling lean, hosted:**
  - EJ2 lean on v5.1;
  - inverse temperature initialised at F̄;
  - stash at host boundaries;
  - the shared R(y) with EJ4.
- **EK4 events hosted:** EJ3 J2 with the log-rate target, the unscored-variance label and the B rule aligned.
- **EK5 model of the other plus join:** EJ4 with the re-priced peak, the ψ freeze in the K4 phase and the shared R(y).
- **EK6 chain deepening:** EJ5 with a fused doubling kernel plan, `gap_rates` three-valued, and the S floor fixed in v5.1.
- **Critic slots:** CCEK1 equations and Principles; CCEK2 home-card trainability, carrying this file's K1–K7 as checks; CCEK3 identification and gaps.

### 2-designer version (applies if EK starts after 2026-12-23 03:00 KST: 2 designers, 1 critic)
- **EK1 code base v5.1 + harness v10, merged:** K2–K5, the re-pricing, the Rule A list, κ̂ on the real iterator, the blind baseline, and the run order for §5.
- **EK2 new fields, hosted:** EJ2 lean and EJ3 J2 on v5.1, with the shared R(y) written so that EJ4's join can be added later without new equations.
- **One critic:** trainability and equations together. Check K1–K7 and the counts first.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
