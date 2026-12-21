# Critic CCED2, round ED: trainability and implementability

Critic CCED2, 2026-12-21. Angle: shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24-GB desktop GPU, live parity of every input, key, value and target, whether each design fits the harness with the v2 and v3 amendments fairly, whether ED1's code base can be coded directly as written, and whether ED2 and ED3 keep ED1's fixed layout.

**Read:** 00-brief.md (ED), including its Rules and Critique sections; problem-core-operation.md (the 2026-12-21 section); Report 128; critic-CCEC2 (my EC critique, whose facts F1–F8 I build on); EB6 (§1–§6); the EC brief's harness v2 amendments; training/data/README.md and training/data/loader.py, for shapes only; ED1–ED6 in full.

**No data was opened. Nothing was trained, simulated or run. I made no private checks.** Memory and time figures below are my arithmetic from the designs' stated shapes. They are estimates, not measurements, and not evidence.

---

## 0. Facts that bind several designs (cited below as G1–G9)

**G1. ED2 and ED3 do not use ED1's fixed layout.** ED2 and ED3 were written before ED1 was fixed, and each assumed something else.

| | ED1 (the fixed layout) | ED2 | ED3 | ED4 (for J-B) |
|---|---|---|---|---|
| live channels F | 65 (`head_xyz` out of the rows) | 68 | 68 | 68 |
| rows P | 910 | 1,360 (10 bins) or 952 | 952 | 952 per seat |
| bins | edges (0, 0.1, 0.5, 1, 2, 5, 15, 60) s, tiling | EC1's late-half windows (b/2, b], numbers at 10 and 7 bins | ED1's edges | ED1's edges |
| K | 128 | 128 | 128 | 64 |
| keys | sparsemax of stored context logits | the same | **sparsemax of distances to column keys from φ(stream)**; stored logits only under `key_source = context` | from z |
| ring | 640 records (64 s), records never overwritten while pointed at | 514 records (51.2 s) | episode ring of pointers, `ring_seconds` ≥ 60 s | 600 records per seat |
| closings per bin and step | pooled by lived time, C_max = 4, bounded backlog | ≤ 2, each a separate observation (n_o = 4) | ≤ 3, split by lived time, a 4th asserted impossible | merged, any number |
| maps | one, seat-ordered rows | one | one, written by her moments only (his-order births an arm) | two, one per seat |
| `innovation_bound` | one level ℓ ∈ {∞, 8, 4, 2}: cap ℓ, clip ±2ℓ, ω_min = ℓ⁻² | a triple (ν_op, ω_min, clip) drawn jointly | four levels of (ν_cap, clip, ς_min) | five (cap, clip) pairs |

- ED1 §1.8 says what ED2 and ED3 must keep. ED2 breaks F, the bins, the ring and the closing rule. ED3 breaks F and the key source, and changes the closing rule.
- The `innovation_bound` difference matters to every entrant. Harness v3 asks that every entrant see the same per-stream draw (the data clip is data, H5).
- *Repair (no line changes anywhere):*
  - ED1's §1 is adopted as written by ED2 and ED3: F = 65, P = 910, its edges, a 64-s ring, the pooled closing rule.
  - The **harness** owns one `innovation_bound` draw per stream, with one data seed for every entrant: ℓ ∈ {∞, 8, 4, 2} with p = (0.4, 0.2, 0.2, 0.2), and the data clip at ±2ℓ on inputs, write targets and loss targets.
  - Each design maps ℓ to its own caps and floors (ED1's ω_min = ℓ⁻²; ED3's ς_min; ED2's ν_op) as a fixed function of ℓ, stated in its file. "The cap and the clip on one draw" (CCEC3 G1) then holds across the whole comparison.

**G2. Decimation changes at chunk boundaries close three or more moments per bin and step for a minute.**
- EB6 §4 draws the decimation k **per chunk**. A ring carries the previous chunk's 10-Hz moments into a chunk at k = 3. Each 0.3-s step then closes three moments per bin for up to 60 s. A jitter drop in that minute (a 0.6-s step) closes six.
- About 9 % of chunk boundaries switch from 1 to 3 (0.6 × 0.15). Almost all of them contain a jitter drop within the next 200 steps.
- Under that load:
  - ED1 is right: C_max = 4 with a bounded, written-back backlog;
  - ED2 is undefined (two positions per bin);
  - ED3's assert fires. Its §2.4 argument ("decimation switches only at chunk starts, and a chunk's first moments close only inside it") forgets the moments carried in from the previous chunk.
- *Repair, either one:*
  - (a) the harness draws k **per stream per epoch**, not per chunk (ED1's own objection 1). Then only jitter remains, and at most two moments close per bin and step;
  - (b) every map design uses ED1's pooled rule.

  I recommend (a) for the harness and (b) in the code. Then the backlog path is tested but almost never taken.

**G3. The closing schedule and the lived targets do not depend on θ.**
- Which ring records close which bin at which step (idx, w, ΔT, validity), and their pooled targets and presence (Y, m), depend only on dt, gap, reset, fidx and the cache. So they can be computed for the whole chunk, vectorised, before the forward pass, outside autograd.
  - For ED1 at B = 64 and L = 600, Y and m in fp16 are 64 × 600 × 2 × 2 × 7 × 65 × 2 × 2 B ≈ 0.28 GB per chunk.
- Only the key **logits** depend on θ. Within a chunk they can be an append-only tensor: the previous chunk's last 640 records, detached, then this chunk's logits as produced.
- This removes three problems from the compiled, checkpointed step at once:
  - a mutable ring object (`R.push`, pointer moves) inside activation checkpointing pushes twice when a segment is recomputed;
  - in-place writes into a buffer that later steps gather from can trip autograd's version checks;
  - float64 ring times sit inside the compiled step (ED1's own objection 4).
- It applies to ED1–ED4.

**G4. The evidence clock of a delayed bin.** Consecutive moments' windows of bin h overlap by w_h − Δt. ED1, ED2 and ED3 count the evidence of a window differently.

| Design | Evidence per write |
|---|---|
| ED1 (setting C) | ΔT/0.1 per write, whatever the window width w_h |
| ED2 | φ_h = min(1, ΔT/w_h): the new seconds the window adds |
| ED3 | a ZOH gain g, initialised near 1/(bin width in frames) |

- Under ED1's count, bin 6 (w = 45 s) takes about 450 times the evidence per lived second that ED2 gives it. Bin 0 at decimation 3 takes 3 units for 0.1 s of data. So ED1's certainty winds down in the far bins first, and its bin-0 evidence changes with the tick.
- A learned ω per row group can absorb the bin factor. It cannot absorb the tick factor, because k changes per chunk.
- *Repair:* ED2's φ_h = min(1, ΔT_h/w_h) becomes the evidence clock of the shared code base, with ED1's widths w = (0.1, 0.4, 0.5, 1, 3, 10, 45) s. ED1's ΔT/0.1 stays as the arm `evidence_clock = per_frame`, which ED2 already names.

**G5. The map designs are memory-bandwidth-bound, not launch-bound.**
- One [B, P, K] fp32 tensor at B = 64, P = 910, K = 128 is 30 MB.
- Setting S touches about 15 such tensors per step in the forward pass, setting C and ED2 about 28–30. With recomputation and backward, that is about 1.4 GB (S) and 2.6–3 GB (C) of traffic per step.
- At 0.9–1 TB/s that is at least 1.5–3 ms even when fully fused, and realistically 4–7 ms (S) and 6–11 ms (C).
- Per epoch (1.56·10⁶ steps at B = 64): **S ≈ 1.7–3.0 h and C ≈ 2.6–4.3 h**, against ED1's 1.7–2.2 and 2.1–2.6. GDN-κ runs `kalman2` and costs about 0.9 × C, not 0.8 × S.

**G6. Eager autograd keeps more than the designs count.**
- Three-operand einsums (`'bohcj,bhsj,bhtj->...'`, `'bhok,bnhfop,bhpk->...'`) are contracted pairwise and keep an [..., obs, K] intermediate for backward, one PK-sized tensor per observation.
- ED1 setting C keeps about 12–14 PK per stream-step in eager mode (≈ 5.5–6.5 MB, not 3.8). ED2 with n_o = 4 keeps about 18 PK (≈ 8.8 MB at P = 952).
- *Repair:* a hand-written backward for the 2 × 2 (or pooled) Kalman step that keeps only M̄, Λ̄, the per-row 2 × 2 quantities and the pooled keys, or `torch.compile` with the min-cut recompute partitioner. Then the designs' own figures hold. Without either, B = 64 still fits for ED1 (≈ 13–14 GB for setting C), and ED2 needs checkpointing every 10 steps or n_o = 2.

**G7. Her live text and word emissions have three different sources across the designs.**
- ED1, ED4 and ED5 run the live recogniser on her TTS audio, the same path as his, so the emission delay matches training.
- ED3 embeds her released text at its emission times. ED6 emits her TTS word timings "at the observed-form delay". Both are nearer `own_privileged` than to the trained distribution, and ED6's delay would have to be synthesised.
- *Repair:* the harness names the recogniser path for every entrant. It is the only one with training parity. This is an engineering choice, not an operator switch.

**G8. log δt at δt_gap = 0.** Harness v3 gives a zero-length gap with p = 0.1, and every design puts log δt into its inputs. *Repair (harness):* use log(δt + 0.01 s), with the gap flag carrying the rest.

**G9. Gate cost.**
- ED1 prices a gate run at 6 % of an epoch (three passes over 2 % of sessions), about 0.1–0.3 h. ED3, ED4 and ED6 price each gate entrant at its 1.5–2 h cap. So their budgets are about 8–10 h too high, and the family budgets cannot be added up.
- *Repair:* one rule for every entrant: three passes over 2 %, capped at 2 h. I use it in §5.

---

## 1. Per design

### ED1: one map code base, implement-ready

**Count and length.**
- Each setting has exactly three display lines and three assignments: (M, S, read) and (M, Λ, read). Line (3) is shared. M̄, U and Λ̄ are underbraced in place. The 2 × 2 solve is one Kalman step.
- **Against EC1:** the state lines are the same length, (1S) 44 against 43 and (2S) identical. The read is longer (61 against 51), all of it the state-spread term that lets one read line serve both settings. **About 10 % longer overall.**
- **Against EC6:** the state lines are the same. The read is longer because the shared head is written out, which is the same growth EC1 showed against EB3.
- The count is honest.

**Strongest form.**
- The first design in the search that is written as a code base:
  - modules (`layout`, `ring`, `lived`, `keys`, `context`, `second/{size,cert,none}`, `core`, `config`, `recipe`, `tests`);
  - 19 flags with their defaults;
  - one `OperatorRows` input of 8 numbers;
  - every tensor with shape and dtype;
  - a forward pass and two helpers that I traced line by line.
- Equal state between the settings: two P × K matrices each.
- Every EC repair under my angle is closed:
  - K̂ keeps the no-reflection bound (‖k‖₂² ≤ ‖k‖∞ on the simplex);
  - φ₁ makes ρ → 0 safe;
  - the ring is sized in seconds;
  - the closing rule pools any number of closings (the only map design that survives G2 as written);
  - one gap law;
  - the extras-off runs;
  - named live sources for her;
  - the bleed check;
  - an honest account of how slow rates get gradient (§4.6), mainly through gaps inside chunks.
- **Over a day-long gap both settings are stable in fp32.**
  - S: γ = e^{−24} underflows cleanly, φ₁ is safe, and the clip is idle because σ ≤ 1 and τ is static.
  - C: ρ → 0 gives Λ̄ = Λ₀ and M̄ = W₀ with no division by zero.
- I checked the shapes of x: 128 + 128 + 130 + 64 + 14 + 15 = 479. The read is 3 × 7 × 16 + 512 = 848. The einsums of the innovation, the write and the 2 × 2 terms are consistent.
- **One possible bug I checked and cleared:** the map is stored in self/other order and each seat reads it without flipping. That is right, because Y is in each seat's own order, so a seat's "self" rows are written by that seat's own future.

**Can ED1 be coded directly as written?** Almost. Two things in the pseudo-code fail on the first step of every stream (S1, S2), and one choice of units undermines setting C's own gate condition (S3). Each repair is a few lines.

**Objections, each with a repair.**

**S1. The forward pass produces NaN on the first step of every stream and after every gap.**
- In the first 60 s after a reset or a gap, the far bins have no closing moment, so their pooled key `Kd` is all zeros:
  - `Kd / Kd.amax(-1, keepdim=True)` (line 309) is 0/0, so U is NaN and M is NaN;
  - `lived`'s pooled target Ȳ_p = Σ w m Y / Σ w m is 0/0 wherever presence is 0 (no face) or nothing closed;
  - in setting C, `clamp(cfg.ell(u)/e2.sqrt(), max=1)` has the gradient 0 · ∞ = NaN where the innovation is exactly 0, which it is on rows with a zero key and a zero target.
- m = 0 on those rows does not help, because NaN · 0 = NaN.
- *Repair (code only):*
  - `Kd.amax(-1, keepdim=True).clamp_min(1e-12)`, as ED4 already writes;
  - Ȳ = where(Σwm > 0, Σ wmY / Σwm, 0);
  - `e2.clamp_min(1e-12).sqrt()`, or the Huber factor written as rsqrt with a floor;
  - a unit test "first step after reset is finite, gradients finite" in `tests/`.

**S2. The ring is a mutable object inside a checkpointed, compiled step.**
- `R.push`, the pointer moves inside `R.closing`, `R.now` and the float64 times all mutate in place.
- Under activation checkpointing every 25 steps, the recomputed segment pushes twice. In-place writes into the logit buffer that later steps gather from can fail autograd's version checks. `map_step` also has no `reset` argument, which EB6 §5.5 requires per slot.
- *Repair (G3):*
  - compute (idx, w, ΔT, valid, Y, m) for the whole chunk before the forward pass, outside autograd;
  - hold the logits as an append-only chunk tensor (the previous 640 records detached, then this chunk's attached);
  - make `map_step` a pure function of (inputs, state) with `reset` applied per slot by `torch.where`.
- This also removes float64 from the compiled step and makes the capacity assert a CPU-side check. ED4's functional `push` already has this form.

**S3. Setting C counts overlapping windows as independent evidence (G4).**
- With π ∝ ΔT/0.1, every 100-ms write of the 15–60-s bin counts a full window, so far-bin certainty grows about 450 times faster per lived second than the window's information warrants.
- That is the wind-down of CCEC2 EC6-S1, moved to the far bins. ED1's own gate condition (median gain on touched entries above 1/100) will fail first there, and it will fail differently at decimation 1 and 3.
- *Repair:* φ_h = min(1, ΔT_h/w_h) in π (ED2's), as the default of the shared code. Per-frame counting stays as the arm.

**Minor.**
1. **Time, memory and budget (G5, G6).**
   - Per epoch, S ≈ 1.7–3.0 h and C ≈ 2.6–4.3 h. GDN-κ costs about 0.9 × C.
   - Setting C keeps ≈ 13–14 GB in eager mode at B = 64.
   - The family costs **≈ 35–45 GPU-hours (central ≈ 38)**, not 27–34.
   - Phase 4 (extras off) can be folded in: make λ_• = 0 the default of the seeded runs and keep his-seat L_pred as a gate-scale arm with one full run. That saves 4–7 h.
2. **Pseudo-code details.**
   - `cfg.r_min(u)` has shape [B] and broadcasts against the slot axis. Write `[:, None, None, None, None]`.
   - The where-list has softplus(a^row ⊕ a^slot + b) + r_min; the code adds two rates without a joint softplus. Pick one; the code's form (sum of rates) is the cheaper.
   - `R.logit[idx]` needs a batched gather.
   - Π needs rk reshaped to [B, 2, 7, 130] before the per-bin projection.
3. **Evaluation at ℓ = ∞.** At ℓ = 2 the loss targets themselves are clipped, so L_pred is not comparable across levels. Report the headline metrics at ℓ = ∞ only, and the other levels as robustness.
4. **Far-bin key gradient.**
   - At decimation 1 a 60-s bin closes 600 steps after its moment, so only a chunk's first moment gets attached key gradient from bin 6. At k = 2 and 3 the share is a third to two thirds.
   - Log the far-bin encoder gradient per decimation, as listed. The L = 1,200 run and the trace arm are the right checks.
5. **log δt at a zero gap (G8).**

**Live parity.**
- Every row of Y is a live channel from `lived` (trailing sums of a 640-frame feature ring live).
- x reads E_in, the continuous κ, u and the role bit.
- Offline speech and onsets are in the loss only.
- Her sources are named per channel, through the recogniser path (G7).
- **Passes**, subject to the parity check and the bleed check.

**Fits harness v2 and v3 fairly?** Yes:
- the H1 path is L G_τ M k, with the variance path in C;
- H3 through `lived`;
- H4 at 60 s;
- H5 with the GRU paired at L = 1,200;
- one gap law;
- extras off;
- G2 handled by its own rule.

**Verdict: in.** Serious 3, minor 5. After S1–S3 it can be coded as written. It is the only map design whose closing rule survives decimation changes.

---

### ED2: certainty that counts confirmations

**Count and length.**
- Three display lines, three assignments (M, Λ, read). Λ̄ and M̄ are underbraced; G is underbraced in (1) and reused in (2).
- **Against EC6:** the lines are about 2 % shorter (137 against 140 characters). The where-list is about a quarter longer: the Student-t weight, φ, the per-slot surprise in ρ and r_min.
- Shorter by lines, longer by where-list, and the count is honest.

**Strongest form.**
- The best-founded certainty step of the round. The moment-matched line (2) is the exact marginal precision per step, never above mean-field. The Student-t weight makes certainty count confirmations, with a closed-form half-life. Both are elementwise on quantities line (1) already forms.
- The overlap factor φ is the right unit (G4).
- Under my angle the stability statements are the strongest of the map designs:
  - eigenvalues of the mean step in (0, 1] for any number of observations;
  - 1 − Σ̄q ∈ (0, 1] with a logged clamp;
  - a ceiling on Λ whenever r_min > 0;
  - a gap is exactly one step.
- The decision rule separates the Student-t weight, moment matching and "certainty decides how long" by arms.

**Objections, each with a repair.**

**S1. It is not in ED1's layout, and its jitter rule does not cover decimation changes (G1, G2).**
- F = 68 with `head_xyz` in the rows (rig-dependent: per-vendor normalised in training, an unknown scale live); EC1's bins; a 514-record ring; at most two closings.
- A 1 → 3 decimation change gives three closings per bin and step for a minute. The third has no position, and "nothing is backlogged" then means it is dropped silently.
- *Repair:*
  - adopt ED1 §1 unchanged;
  - take closings through ED1's pooled rule, so n_o = 2 per row (one pooled observation per seat), with the joint four-observation solve as the arm ED1 already names (`closing = split`, which in setting C needs the larger solve);
  - φ with ED1's widths;
  - then ED2 is exactly ED1's setting C with `cov_form = moment`, `evidence_clock = φ`, ν learned and the v head, a flag set and not a separate code.

**S2. The cost at n_o = 4 is about twice the estimate.**
- At n_o = 4 the map pass is about 60 PK per step (the file's own count). That is about 6 GB of traffic per step with backward at B = 64, so 8–15 ms and **≈ 3.5–6.5 h per epoch**, not 2–3.5 h.
- Eager memory is about 18 PK per stream-step (G6), ≈ 14 GB per 25-step segment plus boundaries: ≈ 18 GB.
- The padded half of the observations is non-zero only after jitter, about 2 % of steps, yet it is paid on every step.
- *Repair:* the pooled rule of S1 (n_o = 2) halves the 𝐊-terms. Then ED2 costs about C + 10 % (≈ 2.8–4.7 h per epoch) and fits at B = 64 with checkpointing every 25 steps, or every 10 in eager mode.

**Minor.**
1. **A pseudo-code index bug.** `eps[:, [0, 2], :, :, 0]` selects channel 0 of every bin. The bin-0 innovation is `eps[:, [0, 2], :, 0, :]`.
2. **Defaults that differ from ED1 in the same code:**
   - α_s = 1 here and 0 in ED1;
   - a read-noise head v here, against the decoder's residual variance in ED1.
   - With the variance on the H1 path, ED1's α_s = 0 default makes F2 cleaner. Pick one default for the code base and run the other as the arm.
3. **The `innovation_bound` triple** is not one draw (G1). Map ν_op and ω_min to the harness's ℓ.
4. **Budget.** "≈ 10 h" for five gate arms is about 1–1.5 h under G9. ED2's additions beyond ED1 are ≈ 8–12 GPU-hours, not 16–20.

**Live parity.** As ED1 (her sources named; the bleed check after AEC). `head_xyz` in the rows is the one live risk, and S1 removes it. **Passes** after S1.

**Fits the harness fairly?** Yes once in ED1's layout. The decisive baseline (Λ frozen, ν = ∞) carries the state-read term, and α_s = 0 is reported against the GRU.

**Verdict: in.** Serious 2, minor 4. After S1 it is a setting of ED1's code, not a separate implementation.

---

### ED3: store and map with certainty (J-C)

**Count and length.**
- Three display lines, three assignments (read returning two moments, M, Λ). M̄ and Λ̄ are underbraced. The pooled step has one denominator per row: no loop and no hidden recurrence.
- **About 20 % longer than EC2** (260 against 217 symbols) and **about 5 % shorter than EC6** (274). Against both parents side by side (491) it is about half.
- J-C holds at three lines. The count is honest.

**Strongest form.**
- The only design that keeps single moments exactly and lets replay raise certainty after the fact, with a guard that is learned (the drift weight) and structural (Σω ≤ g per step).
- Under my angle it is well built:
  - the pooled step is a matrix product over writers ([P, J] × [J, K]), so 29 writers cost about as much as one dense write, and no per-writer PK intermediate is formed;
  - it never reflects for any writer set;
  - rates are held over gap substeps, so substeps without replay compose exactly;
  - addresses are recomputed from the stream by φ, so a late write's address gets gradient even when its moment was born in an earlier chunk (φ gets it; E_in does not). That is better far-bin gradient than any ring-of-logits design.
- The `regrad` budget (top 16 per seat plus writers, bf16, checkpoint every 10) is what CCEC2 EC2-S1 asked for. A1′ keeps EB2's claim at attention cost.

**Objections, each with a repair.**

**S1. The closing assert fires in about one chunk boundary in ten (G2).**
- §2.4 pads late writers to three per bin and asserts that a fourth cannot occur. But the ring is carried across chunks. A chunk at k = 3 after a chunk at k = 1 closes three carried moments per bin and step for a minute, and six after a jitter drop.
- *Repair:* the split by lived time already handles any number of writers, and so does the pooled denominator. Pad to C_max = 6 per bin (42 late writers; the cost is in the [P, J] product, about +15 %), or take G2 (a) in the harness.

**S2. Arm A2 is not ED1's certainty setting, so the shared comparison and the shared budget are not exact (G1).**
- A2 differs from ED1's setting C in three ways:
  - keys from φ(stream) against column keys (ED1: stored context logits);
  - her moments only (ED1: both seats);
  - one pooled scalar denominator per row (ED1: the 2 × 2 joint solve).
- Add F = 68 and P = 952, and "A2 is ED1's certainty setting and shared" does not hold. The ≈ 10 GPU-hours of overlap with ED1 is not real, and J-C against map-only is not J-C against the family's pick.
- *Repair:*
  - adopt ED1's F = 65 and P = 910;
  - make A2 exactly ED1 setting C: `key_source = context`, `his_order_births` on, and with `pool = joint` for the two seats' pooled late writes, which is ED1's 2 × 2 solve;
  - keep φ-addresses as ED3's default only if they beat `key_source = context` on J-C itself at gate scale. Otherwise ED3 is ED1's code plus the store, the replay and the read, which is what ED1 §1.8 allows.

**Minor.**
1. **Time.** At 5–11 ms per step the file gives 2.5–5 h per epoch. With 256 gathered episode values per step, the regrad windows and the pooled step at P = 952, I expect 8–15 ms, so **≈ 3.5–6.5 h per epoch**.
2. **Memory not counted: the `history`/`lived` prefix sums for the whole session.** Replay targets of episodes born long before the chunk need them: 25 k frames × 2 × 68 × 2 sums ≈ 13–27 MB per stream, or ≈ 1–2 GB at B = 64. The peak is then ≈ 13–14 GB. It still fits.
3. **Per-stream gaps.** `rate = st.rate if gap else ...` and the ring update branch on a [B] tensor. Write them with `torch.where`, since gap substeps are iterator steps of individual streams.
4. **Two smaller differences from the other designs.**
   - Her live text source is her released text (G7). Use the recogniser path.
   - The gate budget of 12–15 h is ≈ 3–5 h under G9, so the design's runs cost ≈ 18–28 h, not 25–35.

**Live parity.**
- Values, write targets and ε come from `lived` (live channels).
- Keys come from φ over harness codes (live).
- The ring holds pointers into her recorded live stream.
- **Passes** after G7 and the F = 65 change.

**Fits the harness fairly?** Yes:
- equal truncation for every arm and the GRU, with the 1,208-step run paired;
- the v3 gap law;
- extras (L_○, L_state) off against the GRU;
- H3 `history` and `lived` in the leak test.

**Verdict: in.** Serious 2, minor 4. It is the costliest entrant, and its store, replay and regrad pipeline is the largest new code after ED5's tokenizers.

---

### ED4: the two-seat SSM made error-correcting

**Count and length.**
- Three display lines, each assigning one quantity (e, z, M). H, Γ and η are gates, and μ̂, ŝ and r are projections.
- **About 10 % longer than EC3** (385 against 350 in one convention): +10 for the map's rows in the guess, +2 for the presence gate, +21 for W₀ and the convex form. The ρ-term is gone.
- The count is honest.

**Strongest form.**
- The best-conditioned sequential design in the search.
- The default write is convex per entry, M ← (1 − h)[W₀ + Γ(M − W₀)] + hV with h = η m k/‖k‖∞ ∈ [0, 1]. So **the map stays inside the range of W₀ and what was lived for any floor, clock, gap length or order of steps** (|M| ≤ max(|W₀|, 2ℓ) under G1's clip), and z stays in a ball set by the data.
- That closes CCEC2 EC3-S1 (open-loop drift ~450 per session, an LN Jacobian that stalls) at its root, from the first step and without a learned sign.
- Values are data: no gradient into them, no ŝ inflation.
- The day-long gap is exact: π = 0 gates the whole bracket, the phase is reduced in float64, and substeps are no longer needed.
- `Kd.amax(...).clamp(min=1e-6)` is already guarded (contrast ED1 S1). `push` is functional.
- Cheapest map-bearing entrant: about 2.9 M multiply-adds per pair-step.
- **Its per-slot write is the same write family as ED6's line (2):** a tied erase-and-add with the address divided by its largest entry. One code flag covers both (§4).

**Objections, each with a repair.** I find no serious objection under my angle.

**Minor.**
1. **Memory at B = 256.**
   - The file counts 0.49 MB per stream-step (M once). In eager mode autograd also keeps H, (M − W₀), the decayed map and V − W₀, ≈ 4–5 maps, so ≈ 2–2.5 MB per stream-step. That is ≈ 16 GB per 25-step segment at B = 256 plus ≈ 4 GB of boundaries and rings: at the edge.
   - *Repair:* B = 128 by default (≈ 8–10 GB, 1.1–2 h per epoch), or a custom backward for line (3) that keeps M_{t−1} and the factor vectors (η m [R], k̃ [K], Γ [R]) and recomputes H. Then the file's B = 256 figure holds.
2. **ŝ has no floor.** With the cap off (ν = ∞, 25 % of streams) and no clip, e = (o − μ̂)·e^{−ŝ}, and L_next pushes ŝ down where the guess is good. A surprise there is multiplied by e^{−ŝ}, and z's ball bound d_max grows with it.
   - *Repair:* ŝ ≥ log σ_min with a learned floor (standard for heteroscedastic heads), or tanh-bounded ŝ. Neither is a cap on evidence; it is the scale's range.
3. **Far-bin key gradient** (as ED1 minor 4). Keys come from z and cannot be recomputed, so 15–60-s writes rarely give key gradient at L = 600. The file says so.
   - *Repair:* report the far-bin W_k gradient per decimation; the L = 1,200 run; EC1's trace arm, which ED1 has as a flag.
4. **Layout for J-B.**
   - The rows are F = 68 and K = 64, with two maps. ED1's J-B claim ("over this layout's rows") needs F = 65 and `seat_maps = shared` as an arm; ED4 already lists the arm.
   - Live, `head_xyz` in the rows has the rig scale problem of ED2 S1.

**Live parity.**
- e, V and the guess use live channels only.
- Scheduled sampling replaces her person only, from the decoder's 0.1-s mean, detached, which is her renderer path.
- Her sources are named per channel through the recogniser.
- The bleed effect on her own surprise is stated.
- **Passes.**

**Fits the harness fairly?** Yes:
- the no-map nesting is decisive and shares everything;
- L_next is off against the GRU;
- the v3 gap law;
- the L = 1,200 pair;
- ‖M − W₀‖ against stream length in the gate.

**Verdict: in.** Serious 0, minor 4. It is the most robust to train of the step-by-step designs.

---

### ED5: event time joined to a map (J-M)

**Count and length.**
- Three assignments (flow, fast jump, map jump). C̄ is a named sub-expression after a comma, which is accepted for EC2's M̄. Λ̂ is off by default, so the count is three without argument.
- **About 12 % longer than EC4** (218 against 195 characters): line (1) +6 %, line (2) the same, line (3) +25 %. All of the growth is the content-addressed write.

**Strongest form.**
- The sensor repairs I asked for are all here:
  - face samples resampled by timestamp to a fixed 30-Hz grid with a causal hold and a frame-age input;
  - 0–50 % frame dropout before tokenisation;
  - her rendered face through the same resampler;
  - coincident events merged into one event with one write, so jumps no longer need an order;
  - a 10-ms live reorder buffer;
  - chunks split at E_cap and never dropped;
  - the unit rate sampled over {1, 3, 10}/s with the middle rate named before training;
  - A1 decisive.
- **The cleanest day-gap treatment of the round.** A gap is censored time and one closed-form step. Gap time does not count toward a 60-s chunk, so ε gets gradient at the scale of a sampled day-long gap from a 60-s chunk.
- It is cheap: about 4–5 GB at B = 256, a 135-KB live state, and nothing computed while nothing changes.
- The write is non-reflecting (‖q‖∞ divisor), and the read after a write is convex in the old read and z.

**Objections, each with a repair.**

**S1. The decisive pairs are not truncated equally (H5).**
- ED5's chunks are 60 s of observed time. A0 and A1 (every frame an event) run under EB6's frame-rate dropout, which counts 600 processed steps, so 60–180 s per chunk.
- So A0 at decimation 3 sees three times ED5's span per chunk. The slow rates and the map's cross-chunk credit then differ for reasons that are not the event clock.
- *Repair:* chunks in observed seconds for the whole event family (ED5, A0, A1, A8 and the paired GRU): 60 s, with a 600-s pair under H5. Or ED5 matches the grid entrants' span per chunk. The shared event iterator is the place to fix it.

**Minor.**
1. **Ragged batches.**
   - Events per 60-s chunk vary across streams (about 840 on average at the middle rate, E_cap about 1,100). Padding every stream of a batch to the longest wastes about 20 %.
   - The per-chunk face tokenisation (after dropout, on the GPU) means event times, the merge and the padding are only known per chunk on the GPU. The leak test of §7.1 must cover that GPU path, not only the CPU caches.
   - *Repair:* bucket streams by event count per chunk. Price 1.1–2.5 h per epoch rather than 0.9–2.0.
2. **Entries of C are not bounded by the write** (the file says so). ε is learned and can approach 0, and over months entries orthogonal to the written keys only decay.
   - *Repair:* log the largest |C − C₀| against stream length in the gate under EB6's 10× rule, and report it on the longest evaluation chains. A live floor on ε (`slow_rate_bounds`) already exists.
3. **Pseudo-code shapes.** `exp(-eps*tau[...,0])[...,None]` lacks the seat axis against `S.C` [B, 2, D, K].
4. **Unmeasured cost.** The budget (≈ 24 h) depends on stage-0 rates, and rate 10 is about 3×. The file already books it only after measurement, which is right.

**Live parity.**
- Every event comes from a live stream: engine voice hops, the resampled face grid, recogniser emissions, live utterances.
- Offline speech and onsets are harness targets only.
- Her sources are named per modality.
- **Passes**, subject to F3/F4. ED5 does not read Mimi codes, which is why A1 and A7 are the fair comparisons.

**Fits the harness fairly?** After S1, yes:
- A6 (η_pp = 0) is reported against the GRU;
- A7 gives the point-process head to others;
- A8 is J-E inside ED1's code.

**Verdict: in.** Serious 1, minor 4. It still has the largest new pipeline: three tokenizer pairs, two native caches (≈ 55 GB of face, plus ≈ 63 GB of voice if A10 runs), and an event iterator on the GPU.

---

### ED6: two towers with a selective, correcting memory

**Count and length.**
- Three display lines per layer (o, M, F), with the standard residual block, in three layers, as for EC5. The write stream is the same lines on filtered inputs, not a fourth line.
- **Lines (1) and (3) are unchanged from EC5; line (2) is about the same length; the where-list is about 5 % longer** (the eviction gate, the address, the write stream).
- The count is honest.

**Strongest form.**
- The most directly trainable design of the round, and it now has a lasting memory that selects and corrects.
- Line (2) right-multiplies by a diagonal: M̄ diag(1 − βa) + β ṽ aᵀ.
  - So it is **exactly a GLA recurrence** with per-key-dimension decay λ_j = e^{ΔF}(1 − βa_j) and write ṽ(βa)ᵀ, plus a 64-vector scan for the prior.
  - λ and βa depend on write-stream tokens only, never on M. So it runs in flash-linear-attention's chunk kernel, in parallel over time. I checked the split M = P + M₀ diag(s) against the line.
- **The normaliser is bounded by construction.** Every column is a convex combination of the prior and written values, and ṽ's last entry is 1, so n_j ∈ [n₀, 1] for any amount of living. That closes CCEC2 EC5-S1 with no floor and no clip, and a 30-minute training stream reaches the range of months.
- Jitter is handled: one entry and one eviction per step, lags interpolated in time.
- The Mimi target is defined on stored native codes.
- `combine_lse` is written in fp32.
- At about 0.75–1.5 h per epoch and 2–3 GB, it is the cheapest entrant. `whole_session` gives slow rates full credit (F5).

**Objections, each with a repair.** I find no serious objection under my angle.

**Minor.**
1. **The pseudo-code materialises every step's memory.**
   - `Pt = gla_scan(...)` returns P_t for every t, then `mm(Pt, fq)`. At B = 128 and T = 600 that is ≈ 8 GB per layer.
   - The kernel's output form computes φ(q)ᵀP_t inside the chunk without storing states. The two seats' queries against one stream's memory go in as two query heads sharing k, v and gk.
   - *Repair:* write the read through the kernel's output. The file's 2–3 GB then holds.
2. **F is absolute in training.** F accumulates −δt·rate over gaps of up to a day (−8.6·10⁴ for a 1-s head per gap). In fp32, window logit differences F_t − F_i lose about 0.01–0.1 nats after a few gaps.
   - *Repair:* re-base F at each chunk start, subtracting from the ring's stored offsets, as the file already does live.
3. **Her word emissions and live text (G7).** "TTS word timings at the observed-form delay" needs a synthesised delay. Use the recogniser on her TTS audio, as ED1, ED4 and ED5 do.
4. **The write pass on half the streams** adds about 50 % compute and duplicates batch rows. Price it in the gate and full runs (≈ 1.1–1.9 h per epoch with it).

**Live parity.**
- Inputs are EB6's live set.
- Write-stream filtering acts only on what lasts.
- The Mimi target is a stored live stream.
- **Passes** after G7.

**Fits the harness fairly?** Yes. It is the fairest to its own envelope:
- N-window, N-lin, N-additive (EC5), N-gate1 and N-full (two-tower, under `whole_session`) share one code;
- the nesting claims are corrected (W = 0 is not GLA unless `memory_decay = per_feature`; EB6's one-tower model stays a separate baseline);
- L_code and L_ker are off against the GRU.

**Verdict: in.** Serious 0, minor 4.

---

## 2. Summary table

| Design | Equations | Against its EC parent | Serious / minor | Verdict (trainability) | h per epoch (my estimate) | Peak GPU memory (my estimate) |
|---|---|---|---|---|---|---|
| ED1 one map code base | 3 per setting | EC1: state lines same, read longer, **≈ +10 %**; EC6: state lines same | 3 / 5 | in; codable after S1–S3 | S 1.7–3.0; C 2.6–4.3 (B 64) | 9 (S), 13–14 (C, eager) GB |
| ED2 certainty that counts | 3 | EC6: lines **−2 %**, where-list ≈ +25 % | 2 / 4 | in; becomes ED1's C setting | 3.5–6.5 as written; 2.8–4.7 pooled | ≈ 18 GB as written; 11–13 pooled |
| ED3 store and certainty map | 3 | EC2: **+20 %**; EC6: −5 % | 2 / 4 | in; costliest | 3.5–6.5 (B 64) | 13–14 GB |
| ED4 SSM, error-correcting | 3 | EC3: **+10 %** | 0 / 4 | in; most robust sequential | 1.1–2 (B 128) | 8–10 GB (B 128) |
| ED5 event time + map | 3 | EC4: **+12 %** | 1 / 4 | in; largest new pipeline | 1.1–2.5 (B 256, middle rate) | 4–5 GB |
| ED6 two towers, correcting memory | 3 per layer | EC5: lines ≈ equal, where-list +5 % | 0 / 4 | in; most directly trainable | 0.75–1.5 (1.1–1.9 with write pass) | 2–3 GB |

**None is out.** Every objection has a repair that keeps the design at three equations, learned and unnamed. ED1 (read), ED3, ED4 and ED5 got longer than their EC parents, all from repairs the EC critics asked for. ED2 got shorter by lines. ED6 kept its lines.

**ED1's code base, the question asked directly.**
- The module layout, flags, tensors and forward pass are consistent and complete enough to code from.
- Three things must change first: NaN guards at zero closings and zero presence (S1); a functional step with the closing schedule and lived targets precomputed per chunk (S2, G3); and φ-evidence in setting C (S3).
- ED2 and ED3 must adopt ED1's layout (G1). The harness must own one `innovation_bound` draw and draw decimation per stream (G1, G2).

---

## 3. One most promising, one boldest

**Most promising: ED1, with ED2's certainty lines as its setting C.**
- After S1–S3 it is the only design that can be coded from its file as a code base. It answers the round's central question by flags at equal state: what decides what lasts, size (S), confirmed certainty (C) or time (GDN)? EB1 is its one-bin arm.
- It is the only map design whose closing rule survives decimation changes, and every input and write target is live.
- ED6 is the design most likely to train cleanly, and it is my second training pick. But its answer to "what lasts" is selection and replacement, not evidence, and what it settles is the price of a bounded state.

**Boldest: ED5.**
- It changes the clock of the state itself. Writes happen only at learned unit changes. A closed-form two-rate relaxation runs toward a lived map across any stillness or absence. A trained density says when each person acts next, at native resolution. Its exact flow gives slow rates gradient at the scale of a sampled day from a 60-s chunk.
- It still carries the most to build, and its A0/A1/A8 arms make it a fair test whichever way the test comes out.

---

## 4. Joins and nestings (each at most three equations)

- **ED2 ⊂ ED1:** ED1's setting C with (2C) replaced by ED2's moment-matched line, π with φ and the Student-t weight, and the v head. It is the same three lines and a flag set (`cov_form = moment`, `evidence_clock = φ`), not a fourth line.
  - **EC6 ⊂ ED2** (`meanfield`, ν = ∞, per-frame evidence).
  - **GDN-κ ⊂ both** (Λ frozen).
- **ED3 ⊃ ED1's setting C** once A2 is made exact (ED3 S2). J-C is then ED1's code with the store, replay and the episodic read as one further flag set, still three lines. Arm A8 (yield in place of certainty, store on) is ED1's setting S with the store.
- **ED4's line (3) and ED6's line (2) are one write rule:** each addressed slot moves toward the written value by its address weight over its largest entry, a convex, tied erase-and-add (NTM with erase = add weight; CIFG slots).
  - It is bounded by the data's range without a clip.
  - As a flag in ED1's code (`write = per_slot`, `second = none`), it is ED4's map on ED1's shared layout. That is a cheap third answer to "what lasts" (replacement, beside size and certainty), at equal state and in three lines.
  - ED4's delta arm is ED1's GDN-γ (CCEC1's J-B).
- **ED5:**
  - `fast_cells = off` is an event-time Gated DeltaNet;
  - A8 (J-E) is ED1 written only at events;
  - K = 1 is EC4.
  - ED5's map rows are its own cells, so ED1's layout enters only through A8.
- **ED6:**
  - W = ∞ is the two-tower FoX (its envelope only);
  - W = 0 is coupled-gate slot memory (GLA with `memory_decay = per_feature`);
  - the additive arm is EC5.
  - ED6 with a delta write is EC2's transfer at eviction (A5′ in ED3) in two towers.
- **Not joinable in three lines:** size and certainty together (four assignments; all designers agree); certainty on ED6's columns (a fourth line).

---

## 5. For training on the home desktop (proposed, not decided)

**Picks (from all rounds since EA):**

1. **The map code base: ED1 with ED2 as its setting C**, after S1–S3 and G1–G4. Arms: S, C (moment-matched, φ, Student-t), GDN-λ/γ, GDN-κ, the EB1 arm, plus ED2's ν = ∞ and mean-field arms and the per-slot write flag at gate scale.
   - It is EB3's lineage at its most mature, and one implementation answers size against certainty against time.
2. **ED6**, with N-window, N-lin, N-additive (EC5), N-gate1 and N-full under `whole_session`.
   - It is cheapest, parallel and bounded. It measures the price of a bounded state on its own code, and it is the safest sanity check on the harness.
3. **ED3 in a reduced form:** A0 (J-C), A1′ (EB2's claim at attention cost), A2 made exact (shared with pick 1), A4′ (no guard) at gate scale, and the better of A6/A8 at full scale.
   - It is EB4's lineage, and the only design that keeps single moments exactly.

**Second wave:**
- ED4, lean: ED4-60 s, the no-map nesting, ED4-2 s, and one extra seed. It is the first substitute if ED3 fails its gate.
- ED5: stage 0, then A0, A1, A8 and ED5 at the middle rate.

**GPU-hour budget** (one 24-GB GPU; my per-epoch estimates from §2; gate under G9):

| Phase | What | GPU-hours |
|---|---|---|
| 0 | cache, live-rebuilt text, leak tests (including `lived`/`history` and the precomputed closing schedule), ED1's unit tests; parity and bleed checks on the Mac (no GPU) | ~2 |
| 1 Gate | ED1 family ~26 runs (with ED2's arms); ED6 family ~12; ED3 six arms × 2 lr; GRU (2 seeds), Mamba-2, Gated DeltaNet, Transformer-XL, one-tower whole-session Transformer × 2 lr; the β check on the GRU | ~9–15 |
| 2 Full runs, 1 seed, 1 epoch | ED1: S, C, the better of GDN-λ/γ, GDN-κ, EB1 arm (8.5–14); ED6: ED6, N-window, N-lin, N-additive, N-full `whole_session` (4.5–6.5); ED3: A0, A1′, the better of A6/A8 (7.5–13.5); general baselines (3–4.5) | ~23–39 |
| 3 Seeds (2 more) | the two best candidates, their nesting baselines, the GRU and the best general baseline (priced as ED1-C with GDN-κ, and ED6 with N-window) | ~15–25 |
| 4 Extras off (F2) | λ_• = 0 as ED1's default, so only ED6 (L_code, L_ker off) and ED3 (L_○, L_state off) need extra runs | ~4.5–8 |
| 5 Paired long runs (H5) | ED1 S with its EB1 arm at L = 1,200; the GRU at 1,200; ED3 A0 at 1,208 | ~7–12 |
| 6 Evaluation | EB6 §6.1, plus calibration (C), memory share against stream length (ED6), replay share (ED3), the seven bin windows (ED1) | ~5 |
| **Total, first wave** | | **≈ 70–105 GPU-hours, central ≈ 85 (about 3½–4½ days)** |
| Second wave | ED4 lean (~8–10); ED5 stage 0 plus gate and full runs of ED5, A1, A0, A8 at the middle rate (~13–15) | ~22–25 |

It fits EB6's 80–120-hour envelope. Every harness change it assumes changes code, not equations: G1's single draw, G2's per-stream decimation, G3's precomputed schedule, G7's recogniser path, G8 and G9.

**Run order.**
1. Phase 0, then the leak test and ED1's unit tests. Nothing trains until "first step after reset is finite" and "gap = substeps" pass.
2. The GRU gate with the β check. It sets β for every entrant.
3. ED6 family gate. It uses existing kernels, gives the fastest end-to-end check of the harness, and reads the memory share against stream length.
4. ED1 family gate: S, C, GDN arms, EB1, ED2's arms, the per-slot flag. It reads the median gain per bin (S3) and the backlog histogram.
5. ED3 gate, then the general baselines' gates.
6. Full runs in the order ED6 → ED1's decisive arms → ED3 reduced → general baselines.
7. Extras-off runs, seeds, the paired long runs, evaluation. The second wave runs only if the first leaves budget, or ED4 replaces ED3 if ED3 fails its gate.

---

## 6. Slots for round EE (deepening)

**If EE starts before 2026-12-23 03:00 KST: 6 designers, 3 critics.**

| Slot | Kind | Task |
|---|---|---|
| EE1 | deepen ED1 + ED2 | **The map code base, frozen.** G1's layout, final; S1 (NaN guards and their unit tests); S2/G3 (a functional step, the closing schedule and `lived` targets precomputed per chunk, an append-only logit tensor, `reset` per slot); S3/G4 (φ evidence); ED2's moment-matched certainty as setting C's default with pooled n_o = 2 and the joint solve as an arm; `write = per_slot` (ED4's and ED6's convex write) as a third answer at equal state; one `OperatorRows`; the corrected time and memory table (G5, G6); λ_• = 0 as the default |
| EE2 | deepen ED3 | **J-C on the frozen layout, exact.** F = 65; A2 identical to EE1's setting C (`key_source = context`, both seats, the joint pooled step), with φ-addresses kept only as an arm that must earn the default; C_max = 6 or G2 (a); `history`/`lived` memory stated; a reduced first-wave arm set (A0, A1′, A2, A4′, the better of A6/A8) |
| EE3 | deepen ED6 | **Two towers, training-ready.** The read through the GLA kernel's output, with no stored states and two seats as query heads; F re-based per chunk; the write pass priced; her word source per G7. State plainly whether evidence counting can live in the coverage row within three lines, or that it cannot |
| EE4 | deepen ED4 | **The convex per-slot map on the shared layout.** One shared map in seat order (F = 65, K = 128) as the default or a paired default; a custom backward for line (3) so that B = 256 holds; a floor on ŝ; far-bin key gradient (the trace arm or L = 1,200) |
| EE5 | deepen ED5 | **Event time, fairly paired.** Chunks in observed seconds for ED5, A0, A1, A8 and the GRU (S1); bucketed ragged batches; a leak test of the GPU tokenisation path; A8 wired to EE1's code; the stage-0 measurement plan with budget booked only after rates are measured |
| EE6 | specification | **Harness v4.** One `innovation_bound` draw owned by the harness (G1); decimation per stream (G2); her live sources fixed, the recogniser path for words and text (G7); log δt at a zero gap (G8); one gate-cost rule (G9); the extras-off policy; the first-wave run order and budget of §5; the precomputed-schedule interface shared by the map designs |

**If EE starts after 2026-12-23 03:00 KST: 2 designers, 1 critic.**

| Slot | Kind | Task |
|---|---|---|
| EE1 | deepen ED1 + ED2 (+ ED3's map half) | **The map code base, frozen.** As EE1 above, plus ED3's store, replay and episodic read as one further flag set with its regrad budget, A2 identical to setting C, and harness v4's G1, G2, G3, G8 and G9 written into its recipe |
| EE2 | deepen ED6 | **Two towers, training-ready.** As EE3 above, with ED4's per-slot write noted as the same rule, ED5's point-process head as an optional harness module, and G7 written into its live sources |

The single critic should cover mathematics, trainability and the principles checklist together. The trainability items to carry are G1–G9, ED1's S1–S3 and the budget table of §5.

---

Nothing was trained or run, no data was opened, no switch is decided, and no fixed text for Claude is proposed. The harness choices proposed here (G1, G2, G7, G8, G9) are engineering choices for the build, not operator switches.
