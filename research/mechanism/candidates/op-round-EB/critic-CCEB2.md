# Critic CCEB2, round EB: trainability and implementability

Critic CCEB2, 2026-12-21. Angle: shapes, gradient flow, stability over chained sessions, cost per frame and GPU-hours, whether every input and target can be computed live-parity from the stated features and the loader, whether each forward pass and recipe can be implemented directly, and whether EB6's harness is sufficient and fair to every entrant and baseline.

Read: 00-brief.md (EB); the 2026-12-21 operator decision (problem-core-operation.md, last section); training/data/README.md, loader.py and words.py (shapes only); the EA parents EA1–EA3 and critiques CCEA1–CCEA3; EB1–EB6. No data was opened. No training or simulation was run. Parameter totals for EB1 and EB3 were recounted by hand from their tables and are correct (587,059; ≈ 0.85 M with the decoder at 234,556). Memory and time figures below are my arithmetic from the stated shapes, not measurements, and are not evidence.

---

## 0. Facts that bind several designs (cited below as G1–G8)

These come from the loader, from EB6's specification, or from the designs' own shapes.

- **G1. Write targets and stored values are inputs, not targets.** In EB1, EB3 and EB5 the map is written inside the forward pass; in EB2 and EB4 stored values are read inside the forward pass. Live, those quantities must be computed from live streams. So every channel that is **written into or read out of the state** must be live-parity, not only the encoder inputs. Offline `speech` (released VAD ∪ forced-aligned words) and `word_onsets` may be loss targets only.
  - EB2 stores `speech` and `word_onsets` in its values Y and uses them in the birth residual ε_t (its y_now is "the offline target frame"). **Breaks parity.**
  - EB3 puts "speech share" in f, which is both an encoder input and a write target Y. **Breaks parity.**
  - EB1, EB4 and EB5 write or store only face, head and voice (including `vad_live`). They pass.
  - Shared repair: the write/value table is built from live channels only (`vad_live` and `stt_word_emits` stand in for speech and onsets); the offline rows stay in the loss. No equation changes.
- **G2. A gap step must carry presence 0.** Every ZOH write gain 1 − e^{−Δt·rate} tends to 1 when Δt is minutes. If a gap step carried an observation, it would write the whole error at once, binding the last key of one interaction to the first frame of another. EB6 already specifies a gap step with zero inputs and all mask bits 0. EB1 (§8) and EB3 (§7) describe their own gap steps without saying so. Repair: adopt EB6's gap step as written.
- **G3. Delayed or stored futures must not cross an interaction boundary.** The next interaction in a chained stream is in random order and is not what followed (spec §1.3). EB6's `tgt_buf` applies this mask; EB2 states it; EB3 (its own box filter over its own ring) and EB4 (its "future table") do not. Repair: the harness supplies one **lived-value table** per interaction, masked at its end, and candidates take their values and delayed write targets from it.
- **G4. Noise inside the recurrence makes training differ from live.** EB3 samples its context c (its bottleneck) and uses the sample for keys, gates and the ring, so the map is written with noisy keys in training and clean keys live. EB1, EB2, EB4 and EB5 inject noise only on the read-out path. Repair for EB3: keys, gates and the ring use the mean; only the decoder input is sampled.
- **G5. Saved activations of matrix states dominate memory.** Autograd keeps the per-step state tensors. At 4 bytes per number:

  | Design | State per stream | Saved per stream-step (≈) | At the stated B and chunk, no checkpointing | Repair |
  |---|---|---|---|---|
  | EB1 | 16.4 k | ≈ 0.2 MB (M̄, U, M, S pre-clip, clip mask, τ) | B 256 × 600 ≈ 30 GB | checkpoint every 50 steps (≈ 2.5 GB) |
  | EB2 | store ≤ 78 MB | read weights [2, N] ≈ 0.1 MB at N ≈ 11 k | B 64: store 5 GB + reads | checkpoint every 50 (as stated) |
  | EB3 | 116 k map + ring | ≈ 1.2 MB (+ 30 MB per step at B = 64 if K^r is materialised as in the pseudo-code) | B 64 × 100-step segment ≈ 7.5 GB (+ 3 GB) — the file says 1.5 GB | checkpoint every 25 steps; never materialise K^r (contract by bin blocks) |
  | EB4 | 164 k map + pointers | ≈ 1.3 MB | B 64 × 50 ≈ 4 GB | as stated (every 50) |
  | EB5 | 65.5 k per pair | ≈ 0.26 MB | B 256 × 600 ≈ 40 GB | checkpoint every 50 steps, or B = 128 |

  All fit in EB6's assumed 24 GB with these checkpoint intervals.
- **G6. Sequential entrants are launch-bound, not FLOP-bound.** Each step is 20–40 small kernels. The 3–8 ms per fused step that EB6 assumes needs `torch.compile` or a short Triton step and CUDA graphs per chunk. With a plain Python loop expect 3–5× slower. This holds for EB1, EB3, EB4 and EB5; EB2 is memory-bound on its value read (§EB2).
- **G7. The harness must fix, for each candidate and its nesting baseline alike: the gap δt, the truncation length, and the lookahead.** The designs disagree:
  - gap: EB1 samples {0.1 s} ∪ [10 s, 1 h]; EB2, EB3, EB5 learn a scalar; EB4 learns it and splits it over 8 steps; EB6 samples [10, 600] s. A learned gap and the learned decay rates trade off (only their product enters a decay), so the learned scalar is poorly identified.
  - truncation: EB3 wants 1,200 steps with half the chunks straddling a gap; EB4 back-propagates 1,208 steps across one boundary; EB5 ends with 3,000-step chunks; EB6 fixes 600.
  - lookahead: EB3 writes to 60 s and EB2 stores to 51.2 s; EB6's Λ is 30 s.
- **G8. In-loop next-frame forecasts are core, not head.** EB2's birth residual and EB4's ε use "the decoder's" first-bin forecast from the previous step. Under EB6 the shared decoder reads a sampled 64-d code and κ; it is not meant to sit inside the recurrence. EB1 (M̄k), EB3 (M̄K) and EB5 (G) already have their own in-loop forecasts. Repair: EB2 and EB4 keep a small in-loop next-frame head of their own, counted in the core budget.

---

## EB1: the elastoplastic map, made exact

### Equation count and length

- **Three display lines, three assignments (M, S, read). Passes.** M̄, δ and U are underbraced sub-expressions of line (1), substituted in place, as QKᵀ in attention.
- **Against EA3: shorter.** Four strict assignments become three, and clip plus shrink become clip alone. In symbols it is about the same length (line 1 takes the decays; line 3 adds S k and e(h)). This is the cleanest count in the round.

### Strongest form

- The cheapest operation in the round that has a matrix state: ≈ 1.3 M multiply-adds per frame live, 17 k state numbers, 0.59 M parameters.
- Exact nestings of Gated DeltaNet (τ → ∞ or τ = 0) and of a linear two-timescale model (τ → ∞, κ learned). One training run answers "size decides" against "timescale decides" against "count decides".
- Stability is argued, not asserted: the seat softmax keeps the write Jacobian in (0, 1]; S is bounded by τ_max; each row of M moves by a convex combination of partial projections onto bounded targets.
- Every gate has its Δt, so the trained weights can be evaluated at other frame rates, and frame-rate dropout is in the recipe.
- The 22-line pseudo-code has correct shapes. I checked the 457-d encoder input and every parameter row.

### Objections, each with a repair

**S1. Gap steps (G2).** As written in §8, the gap step has Δt up to 1 h and nothing says m = 0. β → 1 would write the full error between two interactions. Repair: EB6's gap step (presence 0). Then δ = 0 at the gap, and only the decays and the κ transfer act. That is what §4.6 already describes.

**S2. A per-frame threshold lets τ ratchet the plastic part.** τ_t is a head of c_t. Whenever τ dips for one frame, (2) clips S to the lower τ and the excess passes to P permanently. Noise in c is therefore a write into P, and at 30 Hz there are three times as many dips per second. The "yield is rate-independent" claim then fails through τ rather than through β. Repair, no new line: make τ static by default (τ_max σ(a_τ) σ(ā_τ)ᵀ with a_τ, ā_τ as parameters, still per channel × per slot and still learned), and keep the context-dependent τ as an arm. Log "plastic write due to τ decrease" as a mechanism-alive statistic.

**S3. The chunkwise form is not Gated DeltaNet's kernel.** β is per body channel, so each of the 64 rows of M has its own transition I − Σβ_d kkᵀ. The WY/UT form then needs one triangular solve per row per chunk (64 heads of value width 1, with 2×2 blocks and two keys per step): about 0.35 M extra multiply-adds per frame, which is affordable but means a custom kernel, and the encoder sees reads up to 15 frames stale. Repair: drop the chunk form for the first comparison. The exact sequential step is ≈ 0.4–0.9 h per epoch at B = 256 (G6), so the form buys little. Keep it as a later speed option.

**Minor.**
1. **Double bottleneck under EB6.** EB1's own VIB and EB6's shared W_z code both pay KL. Repair: under the harness, EB1's read vector is [Mk; Sk; Mq; c] straight into W_z, and its own VIB is off. It stays on only in EB1's stand-alone runs.
2. **Memory (G5).** Checkpoint every 50 steps at B = 256.
3. **ReLU keys at init.** The file's own repair (bias so about half the slots are active; leaky ReLU if more than 5 % of frames have a zero key) is enough. Log it in the gate.
4. **Data-dependent τ initialisation** needs a τ = ∞ pre-run on 64 sessions. That is about one minute of GPU time. It is fine, but the harness must allow it before the gate.

**Implementable directly?** Yes. It is the most directly implementable design of the round, after S1 and minors 1–2. S2 is a one-token change.

---

## EB2: the store of lived futures, made trainable

### Equation count and length

- **Three. Passes.** Line (2) carries Δ's definition beside z's update, as EA2 did. Δ is one projection through softplus.
- **Against EA2: longer, about 32 % by symbols.** All of the growth is in line (1): the read written as three matrix products, the closed-form mass, and renormalisation over the known future. The file states this honestly. Writing the quadratic as ‖q − k_j‖²_{πλ_j} and leaving the expansion to the code would recover about a quarter of it. The equation does not need to show the implementation.

### Strongest form

- Every EA2 trainability objection is closed in principle. Records are raw data and every projection is recomputed under the current θ, so hazard, gate and recovery get gradient at any age. Mass is non-increasing and use is bounded by c̄. Eviction is by the largest reachable logit, with a stated total-variation bound. The mixture is factorised into 72 blocks with completion. The read never forms the 4-D tensor.
- One-shot recall of a whole 51-s future of both people, at a live cost of about 22 M multiply-adds per frame.
- The forward-mode sensitivity for ρ (one scalar per slot) is exact and is the right tool here.

### Objections, each with a repair

**S1. The masked value read is materialised every step.** `P = st.pres * (age >= bin_end)` forms a [B, N, 1242] tensor per step. At B = 64 and N ≈ 11 k on average that is about 0.9·10⁹ numbers per step, before the two products. Only records younger than 51.2 s (at most 512) have a partial mask. Repair, the same equation exactly: split the read into a **settled** part (age above the last bin end, so P = pres, which is static; keep P⊙Y and pres once per record in bf16) and a **filling** part (the last 512 records, masked per step). The settled part is then two plain matrix products over a static matrix, and its backward needs no recomputation of the mask. This is what makes EB6's 2–7 h per epoch reachable. As written, expect the file's own 8–15 h or worse.

**S2. Live parity of values and of the residual (G1).** Y holds offline `speech` and `word_onsets`, and ε_t is computed from the offline target frame. Live, both would come from the recogniser and the live VAD, about 0.5 s later and with different statistics. Repair: values and ε use live channels (`vad_live` share and `stt_word_emits` in the two timing rows). Offline speech and onsets stay in the loss.

**S3. Each person runs her own store in every pass.** "64 streams = 32 sessions × each person as her" doubles the cost against EB6's one random "her" per stream per epoch. Repair: follow EB6. Over epochs each person is "her" about half the time, at half the cost.

**Minor.**
1. **Prior records at T = −∞ with κ = 0** give 0 · ∞ = NaN in `kap*age`. Repair: give prior records a finite age of 0 and κ = 0, flagged; or a separate bias term.
2. **Records born inside a chunk** must be projected at birth (θ is constant inside the chunk) and appended to the cache. The pseudo-code reads `st.Ucache` "once per chunk" only.
3. **Interface (G8 and §EB6 H3).** EB2 needs an in-loop next-frame head of its own, and access to the session's past raw frames for re-encoding.
4. **Throughput is the round's highest.** At B = 64 with S1: about 1.6·10⁶ steps per epoch at 8–15 ms, so 3.5–7 h. The top-512 option in training is a reasonable fall-back, but it changes the operation; it must be reported as an ablation, as the file says.
5. **Gap.** A learned δt_gap is confounded with κ and ρ (G7). Use EB6's sampled gap.

**Implementable directly?** Yes, after S1–S3. It is no longer at risk of running away or out of memory. It remains the most expensive entrant, by 3–8× per epoch.

---

## EB3: the map of lived futures

### Equation count and length

- **Three. Passes.** Line (1) shows M̄_t after a comma. It is a substituted sub-expression, not state, but written that way it looks like a fourth assignment. Repair: underbrace it in place, as EB1 does.
- **Against EA3: shorter (four assignments to three). Against EA2: about the same length.** The one new thing in the write is the per-row delay, written as diag(·)K.

### Strongest form

- EA2's central idea ("values are what followed") at a fixed cost: 116 k state numbers, about 1.1 M multiply-adds per frame for the map, and 5.3 M including the decoder.
- The read M k is directly a forecast of both people from 0.1 s to 60 s, so the state is the forecast. It is the most interpretable state in the round.
- It nests EB1 exactly in form (n_H = 1) and Gated DeltaNet (τ → ∞ or τ = 0). One code base therefore trains EB3, EB1 and both Gated DeltaNet arms by flags.
- Recomputing delayed keys from a stored ring of contexts gives W_k gradient from every delayed write, even 60 s late.

### Objections, each with a repair

**S1. Live parity of the write target (G1).** f carries "speech share", which is offline, both in the encoder input and as a row of Y that line (1) writes. Repair: drop the speech row from f and Y (`vad_live` is already in voice), or replace it with the live VAD share. Keep offline speech as a Bernoulli loss row read from the decoder. F becomes 64 or stays 65 with a live row.

**S2. Noise in the recurrence (G4).** c = c_m + noise in training feeds keys, gates and the ring. Repair: keys, gates and the ring use c_m; the noise is added only to the decoder's c input. Under EB6 the shared W_z code is the bottleneck, and EB3's own KL term on c is dropped.

**S3. The ring is detached, so the encoder gets no gradient from where it writes.** Delayed keys are recomputed from detached contexts. W_k and T learn from writes; the MLP that makes c learns only from reads. Repair: keep ring entries from the current chunk attached (they are in the graph anyway) and detach only at the chunk boundary. The cost is the memory of up to 600 contexts × 256, which is small.

**S4. Delayed writes across a gap (G3).** The ring and the cumulative sums persist across a gap step, so rows of the 15–60-s bin of a moment late in one interaction would be written from frames of the next interaction. Repair: at a gap step, mark the ring entries invalid (m = 0 for every row whose moment precedes the gap and whose bin has not closed). That is EB6's interaction-end mask applied to the write.

**Minor.**
1. **Memory (G5).** It is about 5× the file's estimate. Checkpoint every 25 steps at B = 64, and contract M against the 7 delayed keys as blocks ([B, 2, 7, 65, K]), never forming K^r [B, 2, 910, 64].
2. **Lookahead (G7).** EB6's Λ = 30 s does not cover the 15–60-s bin. Either Λ = 60 s in the harness (the buffer grows from 300 to 600 frames per chunk, which is negligible), or EB3's `reach` set to 30 s for the comparison.
3. **Frame-rate dropout and bin edges.** At δt = 0.3 s the 0–0.1-s and 0.1–0.5-s bins do not fall on frames. Repair: define bin membership in seconds, with at least one processed step per bin, and let a bin that holds no processed step have presence 0.
4. **Chunks that "straddle a gap".** With carried state, chunks cannot be placed freely. Repair: choose each stream's first chunk offset at random, so that gaps fall at random positions inside chunks. The effect is the same. The 1,200-step truncation must also apply to EB3's nesting baselines (G7).
5. **Learned Δt_gap (G7).** Use EB6's sampled gap.

**Implementable directly?** Yes, after S1–S4. Each is a one-line change in the recipe or the pseudo-code. Cost: about 2–4.5 h per epoch at B = 64, and 1–2.5 h at B = 128 if memory allows (G5, G6).

---

## EB4: a store and a map joined by learned replay

### Equation count and length

- **Three: o, 𝓜, W. Passes.** Standing is a clipped closed form inline in (1), like EA2's ½ log λ. ρ and a are projections through softmax.
- **Against both parents: not longer.** EA2's present-state recurrence and its bias recurrence are gone. The store tuple shrinks to (τ, ε, R). EA3's elastic half is gone.

### Strongest form

- The fast/slow pair by construction, with transfer (which moments are replayed, how much, how long the map holds) entirely learned, and **input-free replay inside the forward pass**. Consolidation therefore continues live with θ frozen.
- Cheap for a store. Logits are 32-d cosines, so a step reads about 74 MB of keys at B = 64 and N = 18 k, against EB2's ≈ 1.8 GB of values. Values are gathered only for the top 64 and the top R = 8.
- Eviction by standing is exact because logits are bounded cosines plus standing (§1(i)).
- The map write is non-expansive: one replay stream, ρ on the simplex and a on the simplex (§1(ii)).
- Store dropout is a clean, equation-free way to give the transfer path a gradient that only consolidation can lower.

### Objections, each with a repair

**S1. The transfer path gets gradient from one boundary ahead, and only when columns are read.** η starts at about 0.05 per 100 ms. W_ρ, η and γ learn only from column reads inside the 1,208-step joint window, and only after store dropout makes the columns matter. The risk is a gate that passes with ‖W‖ ≈ 0. Repair, no new line: (a) store dropout on from the start of the chained stage, not only in stage 3; (b) a separate learned scale s_K on column logits, which the file mentions (objection 2) and should adopt by default; (c) report gradient norms on W_ρ and W_η per 1,000 steps in the gate (EB6 §6.2).

**S2. The interface cannot serve it as written (§EB6 H3).** Episodes are pointers into the session's past raw frames, keys are recomputed from 2-s windows per chunk, and values are gathered from a future table. EB6's `forward(e, x, mbits, kappa, dt, reset, S)` passes only the current chunk. Repair: the harness passes a causal **history handle** (the session's frames up to the current step, and the lived-value table of G3). Computing φ over the whole session as one causal convolution per chunk costs about 1.3 G multiply-adds per stream, which is cheap.

**S3. Births are per frame, and standing does not weight lived time.** Under frame-rate dropout fewer moments are born per second, so the read mass shifts with δt. Repair: add log(w_j / 0.1 s) to standing as a stored scalar, as EB2 does (it sits inside min(0, ·), so no line changes). Or train with `birth_ticks` on at every decimation.

**Minor.**
1. **Gap substeps.** EB4 needs 8 input-free steps per gap. The interface must let a candidate subdivide EB6's single gap step internally (same total δt, presence 0, no births). A learned δt_gap is confounded (G7); use the sampled one.
2. **Interaction-end masks of values (G3).** They are needed for both the episode values and the replay targets Y_j.
3. **W_0 "each column equal" plus random keys.** Columns start identical, and only the keys break the symmetry. That is fine, but log column-usage entropy in the gate.
4. **Cost.** About 2–3.5 h per epoch at B = 64, and possibly B = 128 (G5). The φ recompute per chunk is small.

**Implementable directly?** Yes, after S2 (a harness change) and S3. S1 is a recipe change. Its 30-line pseudo-code is faithful. `values` and `values_full` are the only helper functions, and they are gathers from G3's table.

---

## EB5: the two-seat SSM with a plastic surprise map

### Equation count and length

- **Three display lines, each with where-clauses (a, Δ; Γ, k; r). Passes under the projection convention.** Line (1) holds three assignments in a row (μ̂ and ŝ, e, r). r is an elementwise whitening and e is the line's own function, so this is honest.
- **Against EA1: longer by about a quarter** (234 against 187 characters, self-reported). Lines (2) and (3) got shorter. The growth is Γ and k, which the critics asked for.

### Strongest form

- The only vector-state design. Stability is the strongest in the round: an ∞-norm contraction of the coupled pair at every gate value, and a bounded invariant ball, from (1 − |a|) and row-bounded C̃.
- W is differentiable everywhere, with no clip and no straight-through estimator. It is read only through the drive, so the decoder cannot bypass the dynamics.
- D_θ is out of the loop, so the loop is 1.7 M multiply-adds per pair-frame. At B = 256 an epoch is ≈ 0.5–1 h (G6).
- Its scannable arm is a ready, parallel control that measures the price of state-set gates.

### Objections, each with a repair

**S1. Scheduled sampling needs her predicted act inside the loop, but D_θ is outside it.** "Scheduled sampling of each person's own input to 0.25, the same sample in both seats" has no source for the sample once D_θ leaves the loop. Repair, no new term: the sample of person A's next features is seat B's G output (μ̂^B, which is a forecast of A by construction), drawn with ŝ. It is in the loop already and is the same in both seats.

**S2. Memory (G5).** At B = 256 and 600 steps without checkpointing, the saved W tensors alone are about 40 GB. Repair: checkpoint every 50 steps (≈ 3.4 GB), or B = 128.

**Minor.**
1. **The closed loop e → z → G → e** can make the backward expansive (the file's objection 2). Its repair (smaller P init, spectral cap on P) is right. Add the gradient norm of the e path to the gate logs.
2. **The scannable arm's e "from the previous chunk's teacher-forced head"** is underspecified. Repair: in that arm, e comes from a G that reads only the current input (a linear one-step predictor of the other from the last frame), so the whole arm is a scan.
3. **The 3,000-step curriculum** must also be given to its nesting baseline and the GRU (G7).
4. **Learned α_gap (G7).** Use EB6's sampled gap; keep "learned" as a configuration.

**Implementable directly?** Yes, after S1 and S2. Its pseudo-code is complete and real-valued, with no complex dtype required.

---

## EB6: the shared harness, and whether it is sufficient and fair

### Strongest form

- It closes every shared EA gap I raised in CCEA2: F1–F3 (a 48 GB memory-mapped session cache, grouped by (vendor, session, persons); a B-slot stream iterator with resets; random order; gap steps), F4 (NaN after masking), F5 (live-parity inputs, including STT-rebuilt text with the engine's own segmentation and PCA, and a leak test), F6 (present-frame statistics) and F8 (decimation with aggregation and jitter, under the same seed for every entrant).
- Targets at continuous horizons from prefix sums are exact and cost O(1) per sample.
- β is chosen on the GRU only, so it cannot be tuned for a candidate.
- The decision rule is pre-registered and requires a margin over both seed spread and bootstrap width.
- The budget (≈ 80–120 GPU-hours) is consistent with my per-epoch estimates below.

### Objections, each with a repair

**H1. The shared 64-d stochastic code is unfair to the map designs.** EB1 and EB3 are built so that the map read is the forecast: μ = M k + Dec. EB3's M k is a 910-d forecast in target coordinates. EB6 forces every read through W_z into a 64-d sampled code with KL, which removes that skip and penalises exactly the property those designs claim, while a GRU loses nothing. Repair: give **every** entrant the same declared skip, a linear map from its read vector to the target means at the sampled horizon (D(z, κ, φ) + L(r) ⊙ g(φ), with L linear and g a horizon gate of 16 → 69·2). Baselines get it too. And make the nesting comparison of §6.5 use the candidate's **own** head as well: the candidate and its nesting baseline share the code, so that comparison is fair whatever head is used.

**H2. The decision rule needs a seed spread that single-seed entrants do not have.** Only the two best candidates get 3 seeds. Repair: for single-seed entrants, use the GRU's two-seed spread as the seed term, and say so in the report.

**H3. The entrant interface is too narrow for store designs and for delayed writes.** `forward(e, x, mbits, kappa, dt, reset, S)` sees one chunk. EB2 and EB4 need the session's past raw frames, to re-encode records and to gather values. EB2, EB3 and EB4 need a lived-value table. Repair: add two read-only handles:
- `history(slot, t)`: the session's processed frames up to step t;
- `lived(slot, t)`: the per-interaction future table of **live** channels (G1), masked at interaction ends (G3), and returned only for bins already closed at t.

Extend the leak test to both handles (permute everything after t and check the outputs).

**H4. The lookahead and the reach.** Λ = 30 s is shorter than EB3's 60 s and EB2's 51.2 s. Repair: Λ = the largest `reach` among the entrants (600 frames). The common loss keeps τ_max = 30 s, so the common comparison is unchanged.

**H5. Truncation and gap must be equal within each comparison (G7).** Repair: the harness fixes L = 600 and the sampled gap for every main run. A candidate that asks for longer truncation (EB3 1,200; EB4 1,208; EB5 3,000) gets it in a **paired** run with its nesting baseline and the GRU at the same L. Learned gap scalars become configurations, off by default.

**H6. Gap substeps.** EB4 needs to subdivide a gap. Repair: an entrant may run internal substeps on a gap step, with the same total δt and presence 0. Counted as one processed step in the budget.

**H7. Throughput figures need a per-design row.** EB6 puts all sequential entrants at 0.4–1 h per epoch. That holds for EB1 and EB5 at B = 256, but not for EB3 or EB4 at B = 64. My estimates, at about 1.0·10⁸ processed steps per epoch and the step times of G6:

| Entrant | B | Steps per epoch | ms per step (estimate) | h per epoch |
|---|---|---|---|---|
| EB1 | 256 | 3.9·10⁵ | 4–8 | 0.4–0.9 |
| EB5 | 256 (or 128) | 3.9·10⁵ | 4–8 | 0.4–0.9 |
| EB3 | 64 (128) | 1.6·10⁶ (0.8·10⁶) | 5–10 | 2–4.5 (1–2.5) |
| EB4 | 64 | 1.6·10⁶ | 4–8 | 2–3.5 |
| EB2 (with its S1) | 64 | 1.6·10⁶ | 8–15 | 3.5–7 |

The plan's total still fits, because only 2–3 candidates go to full runs.

**H8. The free-bits floor clamps the KL per dimension from below.** `clamp(kl, min=0.01)` gives no gradient below the floor. That is the intended free-bits behaviour, but with β chosen on the GRU it may leave most dimensions at the floor for entrants whose read is already compact. Repair: report the share of active dimensions per entrant (§6.1 already does) and do not compare entrants' rates.

**Minor.**
1. **κ in the decoder** makes turn phase free for the head. That is right. It also means L_pred differences at 0.1–1 s will be small for everyone. Report the 2–30-s bins first, as §6.5 does.
2. **The R1-habit and R2-code handle evaluations** are fine as label-free checks and decide nothing. No change.
3. **`text_target` on by default** adds 64 Gaussian coordinates. Report them as a separate group, as stated.

**Sufficient and fair?** Sufficient, after H3 (the interface) and H4 (the lookahead). Fair, after H1 (the shared skip) and H5 (equal truncation and gap). None of these changes a candidate's equations.

---

## Verdicts

| Design | Count | vs parent | Verdict |
|---|---|---|---|
| EB1 | 3 | shorter than EA3 | **In.** Directly implementable now; S1 and S2 are one-token repairs; drop the chunk form for the first comparison |
| EB2 | 3 | about 32 % longer than EA2 | **In.** Implementable after the settled/filling read split, live-parity values and one "her" per stream; costliest per epoch |
| EB3 | 3 | shorter than EA3 | **In.** Implementable after four recipe repairs (live speech row, noise-free state path, attached in-chunk ring, gap-invalidated ring) |
| EB4 | 3 | not longer than either parent | **In.** Implementable once the harness exposes a history handle; transfer gradient needs store dropout from the start |
| EB5 | 3 | about 25 % longer than EA1 | **In.** Implementable after the scheduled-sampling source and checkpointing |
| EB6 | (spec) | — | **Sufficient and fair after H1, H3, H4, H5** |

No design is out. Every repair above keeps it within three equations, learned and unnamed.

## One most promising, one boldest

- **Most promising: EB3, trained as one code base with EB1 as its n_H = 1 arm.**
  - It is three equations, shorter than its parent, and bounded.
  - Its state is directly a two-person forecast to a minute, written from what was actually lived, at a fixed cost.
  - One implementation trains four entrants by flags: EB3, EB1 (n_H = 1), and Gated DeltaNet with delayed values at both τ limits. Each GPU-hour therefore answers two yes/no questions: does the delayed write help, and does the yield help.
- **Boldest: EB4.** It runs consolidation by learned, content-addressed replay inside the forward pass, including during absence, with an exact episode and a consolidated expectation competing in one softmax. Nothing about what transfers is decided by hand. It is also the store design that is cheapest to train.

## Joins and nestings (each at most three equations)

- **EB1 ⊂ EB3.** With n_H = 1, EB3 is EB1 with simplex keys instead of ReLU-normalised keys and ζ after the clip instead of κ before it. Make the key family and the leak placement configurations of one code. That is still three lines.
- **EB3 without yield ⊂ EB4.** EB4's "map only" nesting (FIFO ring, replay fixed to the slot whose last bin just closed) is EB3 with τ = 0 and a single delay. EB4 says so.
- **EB2 ≈ EB4 store-only, plus extras.** EB4 with η ≡ 0 is EB2 without per-record precisions, the block mixture, the use trace or the present-state SSM. EB4's store-only run therefore tests EB2's core claim at about a third of EB2's cost.
- **A possible new join (for EC): EB5 lines (1)–(2) with EB3's delayed write as line (3).** Keys come from LN(z), values from lived futures, and there is no yield. That is three lines: an SSM present with a map of lived futures. Adding EB3's S as well would be four, and is not allowed.
- **Not joinable at three lines:** EB3's yield plus EB4's store and map (four assignments: read, store, map, elastic part). EB4 argues the store does the elastic part's job, and its "map only" nesting is the comparison.

## Proposed for training on the home desktop (2–3)

1. **The map family: EB3 with EB1 as its n_H = 1 arm** (one code base), plus its Gated DeltaNet arms. Full runs ≈ 4 entrants × 1–4.5 h.
2. **EB4**, with its nestings store-only (η ≡ 0) and map-only. ≈ 3 × 2–3.5 h.
3. **EB5**, with its scannable arm. It is the only vector-state lineage, the cheapest to run, and the strongest on stability. ≈ 2 × 0.5–1 h.

EB2 is not dropped. It waits for a second wave, to run if EB4's store-only nesting shows that recalled futures earn their cost. Its own cost is 3.5–7 h per epoch.

With EB6's baselines, the gate, and 3 seeds for the two best, this is about 80–100 GPU-hours, within EB6's plan. The harness repairs H1, H3, H4 and H5 come first.

## Slots for round EC (deepening; 6 designers, 3 critics; at least 3 starting from new fields or viewpoints)

| Slot | Kind | Task |
|---|---|---|
| EC1 | deepening | **The map family as one code base.** EB3 + EB1 as arms; key family and leak placement as configurations; the four EB3 repairs; static τ by default (EB1 S2); full forward pass and recipe under EB6's revised interface |
| EC2 | deepening | **EB4 deepened.** Transfer gradient reach (store dropout from the chained stage, s_K, a two-boundary window on a fraction of batches); lived-time weight in standing; gap substeps; the replay-collapse logs |
| EC3 | deepening (specification) | **Harness v2.** EB6 with H1 (a shared linear skip for every entrant), H3 (history and lived-value handles, leak-tested), H4 (Λ = 60 s), H5 (paired long-truncation runs), per-design throughput rows, and the EB5 × EB3 join as an optional entrant |
| EC4 | **new field: full-duplex spoken-dialogue modelling** | A short operation from two-stream dialogue models (dual-stream transformers and their synchronous variants), in which both people's streams are modelled jointly at each tick. Written in three equations, trained under the harness, compared with the whole-session Transformer and the map family |
| EC5 | **new field: neural temporal point processes** | Continuous-time intensity models (neural Hawkes and continuous-time recurrent cells) over learned, unnamed marks of both people. Irregular δt is native. The task is to say whether an event-time state carries what a 100-ms state cannot, in three equations |
| EC6 | **new field: continual learning and synaptic consolidation in machine learning** | Per-entry importance as a state that gates plasticity (importance-weighted consolidation and its online variants), learned rather than set, as a third answer next to "size decides" (EB1/EB3) and "replay decides" (EB4) |

Critics for EC: mathematics and depth; trainability and implementability (including harness v2); goal and principles.

---

## Summary for the coordinator

- **Counts.** All five operations have three equations. EB1 and EB3 are shorter than EA3. EB4 is not longer than either parent. EB2 is about 32 % longer than EA2, and EB5 about 25 % longer than EA1, both stated honestly.
- **Shared defects.**
  - Write targets and stored values must be live-parity (EB2 and EB3 use offline speech in the state path).
  - Gap steps must carry presence 0.
  - Delayed or stored futures must be masked at interaction ends.
  - EB3 injects bottleneck noise into its recurrence.
  - Memory needs checkpointing at 25–50 steps for every matrix state.
- **EB6** is sufficient and fair after four changes: a shared linear skip so that map-as-forecast designs are not penalised; history and lived-value handles for store and delayed-write designs; a 60-s lookahead; and equal truncation and gap within each comparison.
- **Picks.**
  - Most promising: EB3 with EB1 as its arm.
  - Boldest: EB4.
  - Train: the map family (EB3/EB1), EB4 and EB5; EB2 in a second wave.
  - EC: three deepening slots (map family, EB4, harness v2) and three new-field slots (full-duplex dialogue models, neural point processes, continual-learning consolidation).
